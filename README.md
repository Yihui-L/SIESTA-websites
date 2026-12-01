# SIESTA 三维 MHD 平衡手册

[进入手册首页](https://yihui-l.github.io/SIESTA-websites/)

| 栏目 | 内容 |
| --- | --- |
| [源码知识](https://yihui-l.github.io/SIESTA-websites/Source-Code/) | 从 VMEC 参考网格出发，说明力平衡方程、理想位移、人工电阻及固定或自由边界的处理。 |
| [输入与输出](https://yihui-l.github.io/SIESTA-websites/Source-Code/io.html) | 按边界模式准备 SIESTA 的 namelist、VMEC 平衡与外场文件，区分最佳理想步和最终接受态的 NetCDF 检查点。 |
| [SIESTA-lyh 改动记录](https://yihui-l.github.io/SIESTA-websites/Source-Code/changes.html) | 按计算环节查阅平衡迭代、网格、输入输出和混合并行的源码改动，以及各项定向检查的覆盖范围。 |
| [W7-X EIM 算例总览](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/) | 对照四次 100 步运行的输入、力残差和停止原因。各例提供检查点、庞加莱截面、压力与电流分布。 |
| **0.8% β** · [固定边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta008-fixed.html) · [自由边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta008-free.html) | 使用为目标 β 生成的 VMEC 平衡。固定边界算例沿用自由边界 VMEC 计算给出的最外闭合磁面。 |
| **约 5% β** · [固定边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta5-fixed.html) · [自由边界](https://yihui-l.github.io/SIESTA-websites/SIESTA-lyh-example/beta5-free.html) | 两例均读取历史归档的 W7-X EIM WOUT。随附的 VMEC 输入依据这份 WOUT 重建。 |

网页位于 `Source-Code/` 和 `SIESTA-lyh-example/`。GitHub Pages 从 `gh-pages` 分支发布。主分支保存[维护版源码及 MIT 许可证](Source-Code/SIESTA-lyh/)、[版本记录](Source-Code/SOURCE_VERSION.md)和[四组算例的原始文件](SIESTA-lyh-example/W7X/)。
