# network-notes

本项目整理计算机网络的概念、协议、模型与工程实践，逐步写成中文 LaTeX 学习笔记。拥塞控制是重点主题之一，其他关注方向包括传输协议、高速网络与 RDMA，以及时延、抖动和流量特性。

项目最初的构想和工作流讨论见本地存档。[初始方案](sources/initial-plan.md)

| 路径 | 用途 |
| --- | --- |
| `sources/zhihu/`、`sources/wechat/`、`sources/papers/`、`sources/rfc/` | 原始资料 |
| [sources/catalog.yml](sources/catalog.yml) | 来源编号、元数据及处理状态 |
| `extracted/` | 按来源和 PDF 页序组织的提取稿 |
| `knowledge/` | 概念笔记、暂定目录、知识依赖、符号约定和待学数学 |
| `review/` | 核查问题与订正依据 |
| `book/` | LaTeX 入口、章节、附录、图片和参考文献 |
| `scripts/` | 后续需要的提取和检查脚本 |
| `build/` | 本地 LaTeX 编译产物 |

首次登记从 [项目计划](PLAN.md) 开始。接续整理前查阅 [当前进度](PROGRESS.md) 和 [项目指引](AGENTS.md)。

## 本地环境

PDF 检查使用 Poppler 的 `pdfinfo`、`pdftotext` 和 `pdftoppm`。本工作区使用 `.venv/bin/python` 运行 PDF 和 YAML 工具，依赖版本见 [requirements.txt](requirements.txt)。

用支持 `venv` 和 `ensurepip` 的 Python 重建虚拟环境时，运行以下命令。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## LaTeX 编译

从项目根目录执行以下命令生成 `build/main.pdf`。排版使用 XeLaTeX、`ctexbook` 和 Fandol 中文字体。

```sh
latexmk -cd -xelatex -synctex=1 -interaction=nonstopmode -file-line-error -halt-on-error -outdir=../build book/main.tex
```

在 VS Code 中打开整个项目，再打开 [book/main.tex](book/main.tex)。工作区设置为 LaTeX Workshop 指定了 XeLaTeX 配方和 `build/` 输出目录。
