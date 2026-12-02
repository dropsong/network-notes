# Phase 1 提取记录

逐页提取稿位于 `extracted/<Source ID>.md`。每页可直达原 PDF，并引用在同一页生成的裁图。对应的 `extracted/assets/<Source ID>/index.json` 记录从页面左上角起算的 PDF 点坐标、裁图及 LaTeX 来源。资料编号、正文标题、可确认的作者和链接、原文件路径、页数及校验值见 [资料索引](../sources/catalog.yml)。

## 试样与策略

- 用《网络的稳定收敛先于性能》第 7 页比较 Poppler 的普通布局提取和 PyMuPDF。原页的公式有矢量轮廓，纯文本中缺失了变量、分式及其他符号。正文使用 PDF 结构标签及坐标恢复阅读顺序、标题、段落和引用，保留源页的换行。
- 以原有 SVG 裁剪边界定位数学区域，并用已知字形的路径和基线匹配能够可靠转写的符号、上下标和分式。整块公式采用图文混排、特殊括号、根号或多行推导时，按原图逐一转写或复核。手工转写与原裁图的 SHA-256 配对，重提取时可复用。
- 图表、截图和插图用原页坐标裁图。含跨页内容的裁图按各页记录，图内文字与图例仍在图上。对于以图为主的页面，在提取稿加了读图说明。
- 批次检查包括原 PDF 的哈希与页数、逐页链接、文本字符保留及裁图像素对照。另查了紧靠分页边界的公式、混合文字和矢量符号的区域，以及图表密集页面。编译检查只验证 LaTeX 转写的语法。

可确认的原文链接来自本地 PDF 的同名链接。来源导出中缺少的元数据在索引留空。图表内文字、被原 PDF 裁切的内容及原有记号疑点，可查 [审核问题](issues.md)。

## 2026-12-02 增量批次

- 提交 `abf8005` 新增的 27 份 PDF 对应 ZH042–ZH068，共 110 页。试样选择 ZH061 的公式和 ZH052 的代码块，对照 PDF 页面、Poppler 文本和 PyMuPDF 结构化结果。修复了 ActualText 连字展开后的字符错序，保留原文的拼写与代码缩进。
- 增量稿保留 89 处公式与数学符号及其原图。对照了 65 处字形匹配结果，另外转写了 24 处复杂或混排公式。每处都有页内坐标和裁图，转写通过 XeLaTeX 语法检查。另保存 298 处图表及其他附图，图内标注可对照裁图。
- 原文元数据来自本地证据。10 份的署名由评论区作者标记确认，4 份的原文链接由同名引用确认，其中含一条跨行标题链接。其余字段留空，PDF 和页序仍可定位。

## 复查与按需重提取

当前产物可直接供 Phase 2 使用。若新增资料或要复核一份提取稿，可用项目的 Python 虚拟环境运行以下命令。

```sh
.venv/bin/python scripts/register_sources.py
.venv/bin/python scripts/process_source_batches.py --mathjax-fonts /tmp/mathjax-3.2.2.tgz
.venv/bin/python scripts/check_extraction.py
```

需要重提取单份时，可给 `scripts/extract_sources.py` 指定 Source ID 和 `--mathjax-fonts`。手工公式和页级说明分别读取 [formulas.json](../extracted/formulas.json) 和 [page-notes.json](../extracted/page-notes.json)。字形匹配使用 MathJax 3.2.2 的 [上游分发包](https://registry.npmjs.org/mathjax-full/-/mathjax-full-3.2.2.tgz)，保存为 `/tmp/mathjax-3.2.2.tgz` 后核对 SHA-256 `d8f080d2e4bdfb75284aac34d5eff155002eca47798b1d4e4bde31453e653f87`。
