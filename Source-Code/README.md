# SIESTA 使用手册与改动记录

[手册首页](https://yihui-l.github.io/SIESTA-websites/) · [使用手册](https://yihui-l.github.io/SIESTA-websites/Source-Code/) · [SIESTA-lyh 改动记录](https://yihui-l.github.io/SIESTA-websites/Source-Code/changes.html) · [算例](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/)

- [版本记录](SOURCE_VERSION.md)列出上游基线与[维护版源码快照](https://github.com/Yihui-L/SIESTA-websites/tree/main/Source-Code/SIESTA-lyh)。源码及其 MIT 许可证保存在主分支。
- [Markdown 技术说明](docs-data/README.md)提供便于对照的原理与改动条目。网页正文保存在各章 HTML 的 `main` 元素中，编辑时保留标题锚点与 MathML。
- [构建脚本](tools/build_book.py)统一生成首页、栏目入口、搜索页、各章导航和搜索索引。使用 Python 3.9 或更高版本并安装 lxml 后，在仓库根目录执行 `python3 Source-Code/tools/build_book.py`。构建仅访问当前仓库。
- `assets/` 存放全站样式、脚本、字体及[字体许可](assets/fonts/LICENSES.txt)。
