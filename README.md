# PotatoResourcePack

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

土豆服务器客户端轻量多语言与物品资源包（纯文本与客户端资源，不含任何服务端代码或配置）。

## 核对发布内容

运行 `python3 check_pack.py`，检查 ZIP 内的文件名、文件内容和 JSON 格式。与主插件仓库同级时，脚本还会用 PyYAML 读取主插件配置，核对资源文件、SHA-1、包 UUID 和备用下载地址。

需要更新时，在主插件仓库运行 `python3 tests/build_resourcepack.py`，将生成的 ZIP 和 `src/main/resourcepack/` 中的资源一起同步到这里。发布之后，将主插件的下载地址指向对应的提交，并更新包 UUID 和 SHA-1。

## 许可证

本项目采用 **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)**（`LicenseRef-MITNC-1.0`）发布。除 Anthropic, PBC 及其关联方与 Claude 相关系统/爬虫外，其他个人与组织均享有与 MIT 等同的使用、修改与分发权限；完整条款见 [LICENSE](LICENSE)。
