# 学术论文工具箱：实用软件与资源目录

这是一份面向论文全流程的精选清单，涵盖文献、PDF、Word、Excel、数据整理、统计分析、制图和可复现写作。它收录的是工具说明、工作流技能和官方链接，不复制第三方软件源码，也不代表对某个商业产品或云服务的背书。

> **许可说明：** 下列许可指项目软件/源码常见许可，不等于允许把软件打包进本仓库。具体版本、依赖、插件、商标、在线服务条款可能不同；使用或再分发前请在官方页面核验。免费使用不一定等于开源，免费额度和功能也可能变化。清单不构成学术、统计或法律建议。

## 文献发现与引用管理

| 工具 | 用途 | 获取方式 / 许可线索 |
|---|---|---|
| [Zotero](https://www.zotero.org/) | 文献收集、PDF 管理、标签、引用和 Word/LibreOffice 插件 | 桌面端开源；核心代码 AGPL-3.0。官网也提供同步服务。 |
| [JabRef](https://www.jabref.org/) | BibTeX/BibLaTeX 文献管理，适合 LaTeX 工作流 | 开源，GPL-3.0；以项目当前 LICENSE 为准。 |
| [Crossref](https://www.crossref.org/) / [OpenAlex](https://openalex.org/) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | DOI/学术元数据及学科文献发现 | 在线数据/API 服务；分别遵守各自数据使用政策。数据库检索不等同于引用核验。 |
| [Citation Gecko](https://citationgecko.azurewebsites.net/) / [Inciteful](https://inciteful.xyz/) | 沿引用网络发现相关研究 | 在线服务；查证论文版本、来源及结论时仍应阅读原文。 |

## 语言与文风检查

| 工具 | 用途 | 获取方式 / 使用边界 |
|---|---|---|
| [LanguageTool](https://github.com/languagetool-org/languagetool) | 多语言语法、拼写和文风检查 | 开源项目；检查当前版本的语言支持。优先本地或机构批准的部署，不要未经授权上传未发表稿件。 |
| [textidote](https://github.com/sylvainhalle/textidote) | LaTeX 文稿的拼写、语法和文风检查 | 开源项目；适用于 LaTeX 工作流。逐条审阅建议，保留原意和学科术语。 |

这类检查器只能提示可能的语言问题，不验证原创性、事实或引文，也不能可靠判断作者身份。不要将其用于规避查重或 AI 写作检测。

## PDF、Word 与 Excel

| 工具 | 适用场景 | 获取方式 / 许可线索 |
|---|---|---|
| [pypdf](https://pypdf.readthedocs.io/) | Python 读取、合并、拆分、旋转 PDF 页面及元数据 | BSD-3-Clause。 |
| [pdfplumber](https://github.com/jsvine/pdfplumber) | 从有文本层的 PDF 提取文本和表格布局信息 | MIT；扫描件通常需要另行 OCR。 |
| [PDF Arranger](https://github.com/pdfarranger/pdfarranger) | 桌面端合并、拆分、旋转和重排 PDF 页面 | GPL-3.0。 |
| [python-docx](https://python-docx.readthedocs.io/) | Python 读取/创建 `.docx` 文档结构、段落和表格 | MIT；不负责完整渲染 Word 排版。 |
| [LibreOffice](https://www.libreoffice.org/) | 桌面办公套件：Writer、Calc，可处理多种 Office 格式 | 开源，主要为 MPL-2.0/LGPL-3.0+；核对发行版和组件许可。 |
| [openpyxl](https://openpyxl.readthedocs.io/) | Python 读取/编辑 `.xlsx`/`.xlsm` 工作簿和单元格结构 | MIT；不会计算 Excel 公式。宏请勿在不可信文件上执行。 |
| [pandas](https://pandas.pydata.org/) | 读取 CSV/Excel、整理表格数据、合并和汇总 | BSD-3-Clause；Excel 引擎可能需另装。 |
| [OpenRefine](https://openrefine.org/) | 本地交互式脏数据清理、聚类和转换 | BSD-3-Clause；清理前保留原始数据并导出操作历史。 |

## 数据分析与制图

| 工具 | 用途 | 获取方式 / 许可线索 |
|---|---|---|
| [Jupyter](https://jupyter.org/) | 可执行笔记本，结合代码、说明、表格和图形 | BSD 系许可；具体组件许可见各子项目。 |
| [R](https://www.r-project.org/) 与 [RStudio / Posit](https://posit.co/products/open-source/rstudio/) | 统计分析与可复现计算；RStudio 是开发环境之一 | R 为 GPL 系许可；IDE 版本/组件许可按 Posit 项目说明核验。 |
| [SciPy](https://scipy.org/) / [statsmodels](https://www.statsmodels.org/) | 科学计算、统计模型、回归和诊断 | BSD-3-Clause。 |
| [jamovi](https://www.jamovi.org/) / [JASP](https://jasp-stats.org/) | 图形界面统计分析，适合探索和常用模型 | 开源项目；按官方当前发行版和模块许可核验。 |
| [Matplotlib](https://matplotlib.org/) / [seaborn](https://seaborn.pydata.org/) | Python 静态图表和统计图形 | Matplotlib License；seaborn 为 BSD 系许可。 |
| [ggplot2](https://ggplot2.tidyverse.org/) | R 声明式统计图形 | MIT。 |
| [Gephi](https://gephi.org/) | 网络数据分析和网络图可视化 | GPL-3.0。 |

## 可复现论文与格式转换

| 工具 | 用途 | 获取方式 / 许可线索 |
|---|---|---|
| [Quarto](https://quarto.org/) | 从 Markdown、代码和数据生成报告/论文等文档 | 开源；Quarto CLI 采用 GPL-2.0-or-later，核验当前版本许可。 |
| [Pandoc](https://pandoc.org/) | Markdown、Word、LaTeX 等格式转换 | GPL-2.0-or-later。转换后应检查引用、表格、公式和版式。 |
| [Overleaf](https://www.overleaf.com/) / [TeXstudio](https://www.texstudio.org/) | 在线协作 LaTeX / 桌面 LaTeX 编辑 | Overleaf 是服务（计划和功能可能变化）；TeXstudio 为 GPL-2.0-or-later。 |
| [Git](https://git-scm.com/) | 版本管理文字、代码和分析脚本 | GPL-2.0-or-later；不要把受限数据或未审查个人信息推送到远程仓库。 |

## 本仓库内的新增 Agent Skills

- [`skills/document-workflow/SKILL.md`](skills/document-workflow/SKILL.md)：PDF、Word、Excel 文档处理、格式检查和转换选择。
- [`skills/spreadsheet-audit/SKILL.md`](skills/spreadsheet-audit/SKILL.md)：电子表格数据字典、公式、缺失、重复、校验和安全审查。
- [`skills/research-data-cleaning/SKILL.md`](skills/research-data-cleaning/SKILL.md)：研究数据的只读盘点、清理决策、验证和可追溯输出。
- [`skills/reproducible-analysis/SKILL.md`](skills/reproducible-analysis/SKILL.md)：统计分析计划、诊断、稳健性和可复现结果报告。
- [`skills/scientific-visualization/SKILL.md`](skills/scientific-visualization/SKILL.md)：已有技能，指导准确、可读、可追溯的论文图表。
- [`skills/citation-verification/SKILL.md`](skills/citation-verification/SKILL.md)：已有技能，指导来源和引文核验。
- [`skills/language-quality-check/SKILL.md`](skills/language-quality-check/SKILL.md)：使用语言检查器辅助校对，并审慎处理误报和隐私。

## 本地只读文档盘点工具

`tools/office_inventory.py` 为 PDF、DOCX、XLSX/XLSM 输出**仅元数据/计数**清单，不导出文档正文、单元格值或公式内容，也不修改输入文件。安装依赖：

```bash
python -m pip install pypdf python-docx openpyxl
python tools/office_inventory.py ./papers ./data --output ./inventory.csv
```

脚本只扫描给定目录的直接子文件；对压缩包不解包。输出包含路径和文件名，可能仍属敏感元数据；分享前审查。Excel 工作表维度可能受格式或生成器影响，公式不执行。盘点不替代人工检查，也不能保证文件安全。

## 使用建议

1. 先保留原始文件，使用副本做转换和清理；记录软件版本、转换选项和数据排除规则。
2. 文献元数据由 DOI/出版商/数据库核对；模型生成的参考文献不可未经验证直接引用。
3. Excel/Word/PDF 可能包含隐藏工作表、修订、批注、宏、个人信息或受限材料；本地处理并按授权控制访问。
4. 统计方法依研究设计和学科而定；检查假设、缺失机制、抽样单位、效应量及不确定性，不能只报告显著性。
5. 在提交前以目标期刊最新官方模板和指南检查文件格式、图表尺寸、引用样式和补充材料。
6. 不要上传未发表稿件、审稿意见、个人数据或受限数据至未经授权的云端/AI 服务。
