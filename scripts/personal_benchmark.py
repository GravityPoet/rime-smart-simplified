#!/usr/bin/env python3
"""Run a private, local-first candidate benchmark from a TSV corpus.

Corpus format:
    id<TAB>pinyin<TAB>expected<TAB>category

Only the explicitly supplied corpus is read. The benchmark builds an isolated
Rime directory from this repository and never opens the user's live userdb.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import tempfile


def parse_corpus(path: pathlib.Path) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    for number, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = raw.split("\t")
        if len(fields) not in (2, 4):
            raise ValueError(f"{path}:{number}: expected 2 or 4 tab-separated fields")
        if len(fields) == 2:
            identifier, pinyin, expected, category = str(number), fields[0], fields[1], "custom"
        else:
            identifier, pinyin, expected, category = fields
        if not pinyin or not expected:
            raise ValueError(f"{path}:{number}: pinyin and expected text are required")
        rows.append((identifier, pinyin, expected, category or "custom"))
    if not rows:
        raise ValueError(f"{path}: corpus is empty")
    return rows


def run_checked(command: list[str], *, cwd: pathlib.Path, env: dict[str, str]) -> None:
    subprocess.run(command, cwd=cwd, env=env, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--corpus",
        type=pathlib.Path,
        default=pathlib.Path.home() / "Library/Rime/personal_benchmark.tsv",
    )
    parser.add_argument("--keep-fixture", action="store_true")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parents[1]
    rows = parse_corpus(args.corpus.expanduser())
    fixture = pathlib.Path(tempfile.mkdtemp(prefix="rime-personal-benchmark."))
    try:
        user_dir = fixture / "user"
        env = os.environ.copy()
        env["RIME_USER_DIR"] = str(user_dir)
        run_checked(
            [str(root / "scripts/install.sh"), "--no-download-gram", "--no-download-predict"],
            cwd=root,
            env=env,
        )
        deployer = shutil.which("rime_deployer")
        compiler = shutil.which("c++") or shutil.which("clang++")
        pkg_config = shutil.which("pkg-config")
        if not deployer or not compiler or not pkg_config:
            raise RuntimeError("rime_deployer, c++/clang++, and pkg-config are required")
        run_checked([deployer, "--build", str(user_dir), str(user_dir), str(user_dir / "build")], cwd=root, env=env)
        libs = subprocess.check_output([pkg_config, "--cflags", "--libs", "rime"], text=True).split()
        smoke = fixture / "rime-smoke"
        run_checked([compiler, "-std=c++17", str(root / "tests/rime_smoke.cpp"), *libs, "-o", str(smoke)], cwd=root, env=env)

        print("id\tcategory\tpinyin\texpected\trank\tfirst_page")
        for identifier, pinyin, expected, category in rows:
            completed = subprocess.run(
                [str(smoke), str(user_dir), str(user_dir), pinyin, expected],
                cwd=root,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            line = next((item for item in completed.stdout.splitlines() if item.startswith("input=")), "")
            candidates = line.split("candidates=", 1)[1].split("|") if "candidates=" in line else []
            rank = candidates.index(expected) + 1 if expected in candidates else 0
            status = "present" if rank else "missing"
            print(f"{identifier}\t{category}\t{pinyin}\t{expected}\t{rank}\t{status}\t{' | '.join(candidates)}")
        print(f"\ncorpus={args.corpus.expanduser()} cases={len(rows)} accuracy_claim=false isolated=true")
        if args.keep_fixture:
            print(f"fixture={fixture}")
            return 0
        return 0
    finally:
        if not args.keep_fixture:
            shutil.rmtree(fixture, ignore_errors=True)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"personal benchmark failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
