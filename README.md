# SIESTA 三维 MHD 平衡手册

[进入 SIESTA 手册与算例](https://yihui-l.github.io/SIESTA-websites/)

| 栏目 | 内容 |
| --- | --- |
| [使用手册](https://yihui-l.github.io/SIESTA-websites/Source-Code/) | 从 VMEC 参考网格出发，说明三维力平衡、理想位移与人工电阻。按边界条件查阅输入、运行和检查点。 |
| [输入参数表](https://yihui-l.github.io/SIESTA-websites/Source-Code/parameters.html) | 按名称或用途筛选 `&SIESTA_INFO` 的 46 个参数，查阅类型、默认值、约束与源码。 |
| [SIESTA-lyh 改动记录](https://yihui-l.github.io/SIESTA-websites/Source-Code/changes.html) | 34 项改动按平衡演化、网格、输入输出、混合并行和测试工具归类，另列验证范围。 |
| [算例](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/) | 对照 W7-X EIM 的四组归档计算。各例提供输入、日志、检查点、庞加莱截面、压强和电流图。 |
| 0.8% β · [固定边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta008-fixed.html) · [自由边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta008-free.html) | 目标 β 对应的 VMEC 平衡。两例终态 F² 分别为 2.14 × 10⁻¹¹ 和 2.07 × 10⁻⁷。 |
| 约 5% β · [固定边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta5-fixed.html) · [自由边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta5-free.html) | 两例读取同一份历史 WOUT。终态 F² 分别为 8.46 × 10⁻¹⁰ 和 4.18 × 10⁻⁶。 |

四例均在第 100 步达到迭代上限。F² 是 SIESTA 内部归一化平方力残差。归档结果保留[原计算版本与数据说明](SIESTA-lyh-example/W7X/README.md)，与[当前源码快照](Source-Code/SOURCE_VERSION.md)分开记录。自由边界计算所需的外场网格须按算例说明生成。

GitHub Pages 从 `gh-pages` 分支的根目录发布。主分支的 [Source-Code/](Source-Code/) 提供维护版源码、MIT 许可证和手册，[SIESTA-lyh-example/](SIESTA-lyh-example/) 保存算例页面和数据。

在仓库根目录运行以下命令后，打开[本机预览](http://127.0.0.1:8765/)。

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```
