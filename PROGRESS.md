# 项目进度

## 当前阶段

2026-11-28 完成 Phase 0 初始化。首批 PDF 已存入 `sources/zhihu/` 和 `sources/wechat/`，下一步是登记和试提取。

## 已完成

- [x] 建立本地 Git 仓库、资料与提取目录、项目指引、知识索引及审核记录。
- [x] 归档项目的初始对话。[初始方案](sources/initial-plan.md)
- [x] 将样文讨论中的整理建议固化为适用于各作者的审核方法。[资料整理与主张审核](review/source-review.md)
- [x] 将项目说明更新为 `network-notes`，以计算机网络为范围，保留拥塞控制作为重点主题之一。
- [x] 安装项目虚拟环境依赖，核验 `requirements.txt` 与 YAML 索引可读性。
- [x] 编译中文 LaTeX 骨架并检查封面和目录页。LaTeX Workshop 已配置相应配方。
- [x] 对临时公式 PDF 执行页数识别、文本提取和原页渲染。

## 本地环境与验证

| 组件 | 实测结果 |
| --- | --- |
| Python 3.13.5，`.venv/` | PyMuPDF 1.28.2 和 PyYAML 6.0.4 已验证，`pip check` 通过 |
| Poppler 25.03.0 | `pdfinfo`、`pdftotext`、`pdftoppm` 测试通过 |
| XeLaTeX（TeX Live 2025/dev）、latexmk 4.86 | 中文入口 `book/main.tex` 可生成 `build/main.pdf` |

临时单页样本含中文、分式、根号、求和上下限与时移参数。`pdftotext -layout` 和 PyMuPDF 都提取出了中文正文，PyMuPDF 可读取文本块坐标。两种纯文本结果均丢失了分式线和部分上下标结构，求和项的摆放也出现变化。实际整理时据原页恢复公式再核对。

## 下次任务入口

首批 PDF 放入原始资料目录后，先登记来源、页数和内容范围。选一篇公式较多的实际资料对比提取与原页，按试提取质量确认批次大小和逐页复核范围。具体步骤见 [项目计划](PLAN.md)。
