# 隐私说明

这套配置的设计原则是本地优先：

- 不调用云输入接口。
- 不上传输入内容。
- 不要求账号登录。
- 本地学习数据写在 Rime 用户目录。
- 安装脚本默认从官方 GitHub Release 下载万象 LTS 语法模型和 librime-predict 的 `predict.db`，并校验哈希；这是安装期资产下载，不是输入内容上传。安装完成后的日常输入不调用这些站点。

需要特别注意：Rime 的用户目录会自然积累个人输入习惯。以下文件可能含个人信息，不应公开：

- `custom_phrase.txt`
- `smart_chat_phrases.txt`
- `context_boost.tsv`
- `context_boost.journal.tsv`
- `context_boost*.bak.*`
- `pin_by_select.tsv`
- `pin_by_select_v2.tsv`
- `pin_by_select_v2.journal.tsv`
- `lua/cold_word_drop/drop_words.lua`
- `lua/cold_word_drop/hide_words.lua`
- `lua/cold_word_drop/reduce_freq_words.lua`
- `predict.db`
- `*.userdb/`
- `sync/`
- `installation.yaml`
- `user.yaml`
- `*.gram`

公开 fork 或发 PR 前，请先运行：

```bash
rg -n -i "email|phone|token|secret|password|api[_-]?key|/Users/|@[A-Z0-9.-]+\\.[A-Z]{2,}" .
```
