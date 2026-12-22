#include <rime_api.h>

#include <cstdio>
#include <cstring>

namespace {

int fail(const char* message) {
  std::fprintf(stderr, "Rime smoke failed: %s\n", message);
  return 1;
}

}  // namespace

struct ProbeCase {
  const char* input;
  const char* expected;
};

static int run_case(RimeApi* api, RimeSessionId session, const ProbeCase& probe) {
  if (!api->set_input(session, probe.input)) {
    std::fprintf(stderr, "Rime smoke failed: could not set input %s\n", probe.input);
    return 1;
  }

  RIME_STRUCT(RimeContext, context);
  if (!api->get_context(session, &context)) {
    std::fprintf(stderr, "Rime smoke failed: could not read context for %s\n", probe.input);
    return 1;
  }

  bool found = false;
  std::printf("input=%s candidates=", probe.input);
  for (int index = 0; index < context.menu.num_candidates; ++index) {
    const char* text = context.menu.candidates[index].text;
    if (index) std::printf("|");
    std::printf("%s", text ? text : "");
    if (text && std::strcmp(text, probe.expected) == 0) found = true;
  }
  std::printf("\n");
  api->free_context(&context);
  if (!found) {
    std::fprintf(stderr, "Rime smoke failed: expected %s for %s on first page\n",
                 probe.expected, probe.input);
    return 1;
  }
  return 0;
}

int main(int argc, char** argv) {
  if (argc < 4) {
    std::fprintf(stderr,
                 "Usage: %s <user-data-dir> <shared-data-dir> "
                 "<input> <expected-candidate> [<input> <expected-candidate> ...]\n",
                 argv[0]);
    return 2;
  }

  if ((argc - 3) % 2 != 0) {
    std::fprintf(stderr, "Rime smoke failed: input/expected arguments must be pairs\n");
    return 2;
  }

  const char* user_data_dir = argv[1];
  const char* shared_data_dir = argv[2];
  RimeApi* api = rime_get_api();
  if (!api) return fail("rime_get_api returned null");

  RIME_STRUCT(RimeTraits, traits);
  traits.shared_data_dir = shared_data_dir;
  traits.user_data_dir = user_data_dir;
  traits.distribution_name = "Rime Smart Simplified smoke";
  traits.distribution_code_name = "rime-smart-simplified-smoke";
  traits.distribution_version = "1";
  traits.app_name = "rime.rime-smart-simplified-smoke";
  traits.min_log_level = 2;
  traits.log_dir = user_data_dir;

  api->setup(&traits);
  api->initialize(&traits);

  int result = 1;
  RimeSessionId session = api->create_session();
  if (!session) {
    result = fail("could not create a librime session");
    api->finalize();
    return result;
  }

  if (!api->select_schema(session, "rime_ice")) {
    result = fail("could not select rime_ice");
  } else {
    result = 0;
    for (int index = 3; index < argc; index += 2) {
      ProbeCase probe{argv[index], argv[index + 1]};
      if (run_case(api, session, probe) != 0) {
        result = 1;
        break;
      }
    }
  }

  api->destroy_session(session);
  api->finalize();
  return result;
}
