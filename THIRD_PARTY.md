# 第三方来源与许可证

本仓库聚合了多个 Rime 生态项目和词库。发布日期前请保留原始来源、作者信息与许可证文本。

| 来源 | 本仓库用途 | 许可证 | 官方链接 |
|---|---|---|---|
| rime-ice | 雾凇拼音方案、基础配置、部分词库与 Lua 组件 | GPL-3.0 | https://github.com/iDvel/rime-ice |
| RIME-LMDG | 安装期下载的万象 LTS 语法模型 | CC-BY-4.0 | https://github.com/amzxyz/RIME-LMDG |
| rime-wanxiang | `cn_dicts_wanxiang/` 简体词典与更新源 | CC-BY-4.0 | https://github.com/amzxyz/rime-wanxiang |
| librime-predict | 预测插件接口与安装期下载的 `predict.db` 来源 | BSD-3-Clause | https://github.com/rime/librime-predict |
| rime-radical-pinyin | 部件拆字反查（方案与词库按 GPL-3.0，lua/search.lua 头部标注 CC BY-SA 4.0） | GPL-3.0 / CC BY-SA 4.0 | https://github.com/mirtlecn/rime-radical-pinyin |
| plum | Rime 配方管理工具，许可证文本归档 | LGPL-3.0 | https://github.com/rime/plum |
| 搜狗公开细胞词库（词条补充） | `cn_dicts/sogou_public_supplement.dict.yaml` 独立补充词条（已去重与温和权重校准，不含原始 `.scel` 二进制文件与个人数据） | 第三方公开词表（仅作独立可选补充，不涵盖在商业许可范围内） | https://pinyin.sogou.com/dict/ |

许可证文本位于：

- `third_party/licenses/rime-ice-GPL-3.0.txt`
- `third_party/licenses/RIME-LMDG-CC-BY-4.0.txt`（RIME-LMDG 与 rime-wanxiang 采用的 CC-BY-4.0 通用文本）
- `third_party/licenses/librime-predict-BSD-3-Clause.txt`
- `third_party/licenses/rime-radical-pinyin-GPL-3.0.txt`
- `third_party/licenses/plum-LGPL-3.0.txt`

特定文件许可证注解：

- `lua/search.lua`：由上游作者 Mirtle 在文件头部显式声明为 **CC BY-SA 4.0** 许可证（Creative Commons 官方仅将其列为单向兼容至 GPLv3，未包含 AGPLv3）。在使用或再分发时，该文件需遵循 CC BY-SA 4.0 及其兼容条件，不涵盖在本项目所有者的商业独占许可免除范围内。

注意：这不是法律意见。公开发布前如果要包装成“商业输入法平替”并做大范围传播，建议避免夸大兼容性，保留“基于 Rime 生态的开源配置方案”这个表述。
