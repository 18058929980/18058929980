# 学术论文写作技能集

面向论文选题、文献综述、写作修改、引用核验、同行评审和投稿准备的精选 Agent Skills。技能是工作流指南，不代替作者判断、学科专家审查或期刊的最新要求。

## Stata 与 `.dta` 数据

| 技能/工具 | 用途 |
|---|---|
| [stata-data-cleaning](skills/stata-data-cleaning/SKILL.md) | 清理、编码、标签、缺失值、重复值、跨期 harmonize、验证和隐私保护 |
| [stata-data-workflow](skills/stata-data-workflow/SKILL.md) | 管理 `.dta` 项目结构、ID/面板键、merge/append/reshape 和可复现 do-file |
| [stata-econometrics](skills/stata-econometrics/SKILL.md) | Stata 回归、面板、DiD、IV、RDD、推断和结果报告的设计约束 |
| [dta_inventory.py](tools/dta_inventory.py) | 只读生成 `.dta` 数据集/变量清单，不导出行级观测值 |

DTA 清单工具需要 `pandas` 和 `pyreadstat`：

```bash
python -m pip install pandas pyreadstat
python tools/dta_inventory.py ./data/raw --output ./data_inventory
```

工具拒绝覆盖已有输出目录。请注意：变量名、变量标签和文件路径本身也可能包含敏感信息，分享前先审查。它只做元数据盘点，不清洗或改写原始 `.dta`。

## 已收录学术技能

| 技能 | 用途 |
|---|---|
| [scientific-writing](skills/scientific-writing/SKILL.md) | 论文规划与起草、证据溯源、方法和结果一致性、研究诚信 |
| [empirical-study-design](skills/empirical-study-design/SKILL.md) | 实证研究问题、设计、抽样、测量、偏差控制、伦理和分析计划 |
| [statistical-power](skills/statistical-power/SKILL.md) | 样本量与检验效能的前瞻性论证、敏感性分析及模拟思路 |
| [survey-research](skills/survey-research/SKILL.md) | 问卷研究的构念、抽样、题项、预测试、隐私和报告 |
| [qualitative-research](skills/qualitative-research/SKILL.md) | 访谈、观察和文本研究的抽样、分析、反思性及证据呈现 |
| [manuscript-generation](skills/manuscript-generation/SKILL.md) | 基于作者提供的真实材料构建论文草稿，并保留缺失信息占位符 |
| [manuscript-code-audit](skills/manuscript-code-audit/SKILL.md) | 对照代码、配置、结果与来源核验论文主张，并明确审查范围和未解决项 |
| [literature-review](skills/literature-review/SKILL.md) | 叙述性/整合性文献综述的检索规划、主题综合与研究空白分析 |
| [systematic-review-prisma](skills/systematic-review-prisma/SKILL.md) | 系统综述协议、可复现检索、筛选记录和 PRISMA 报告 |
| [citation-verification](skills/citation-verification/SKILL.md) | 核验参考文献元数据、出版状态及正文引文是否支持论断 |
| [bibtex-hygiene](skills/bibtex-hygiene/SKILL.md) | 清理 BibTeX/BibLaTeX 重复项、键值、字段与排版问题 |
| [unslop-academic-writing](skills/unslop-academic-writing/SKILL.md) | 去除空泛冗词，提升准确性，同时保留原意、证据边界和作者风格 |
| [language-quality-check](skills/language-quality-check/SKILL.md) | 使用 LanguageTool / textidote 等检查语法与文风；不用于规避查重或 AI 检测 |
| [abstract-and-title](skills/abstract-and-title/SKILL.md) | 撰写和修改标题、摘要、关键词及投稿摘要 |
| [peer-review](skills/peer-review/SKILL.md) | 对论文进行有证据依据、可操作且建设性的评阅 |
| [rebuttal-and-response-to-reviewers](skills/rebuttal-and-response-to-reviewers/SKILL.md) | 整理审稿意见、拟定逐点回复并检查回应覆盖情况 |
| [reproducibility-statement](skills/reproducibility-statement/SKILL.md) | 撰写可复现性、数据/代码可用性和开放科学声明 |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | 研究数据分析规划、假设与诊断、效应量、不确定性和结果报告 |
| [scientific-visualization](skills/scientific-visualization/SKILL.md) | 制作和审查准确、可访问、可追溯的论文图表 |
| [paper-corpus-rag](skills/paper-corpus-rag/SKILL.md) | 在获准使用的论文库中做本地检索问答，并给出页码/段落依据 |
| [academic-workflow-tools](skills/academic-workflow-tools/SKILL.md) | 合理使用 Zotero、BibTeX、学术索引、LaTeX/Pandoc、Git 等工具 |

## 论文项目脚手架

```bash
python3 tools/scaffold_paper.py --output ./my-paper --title "Working title" --study-type observational
```

脚本只创建新目录；目标存在时拒绝覆盖。生成的是带占位符的空白模板，不会生成研究结果、引用、数据或伦理审批。

## 使用

把需要的技能目录复制到 Agent 支持的 Skills 目录，按自然语言提出任务。例如：

- “用 `stata-data-cleaning` 先盘点这个 DTA，确认键和缺失值规则后再给我清洗 do-file。”
- “用 `stata-econometrics` 检查这个 DiD 设计的处理时点、识别假设和聚类层级。”
- “用 `dta_inventory.py` 生成数据字典草稿，不要输出样本行。”
- “用 `manuscript-generation` 根据核验过的结果和来源搭建论文初稿。”

Skills 目录因 Agent 平台而异，请查阅对应工具的技能发现规则。Stata 命令和用户编写的 ado 包版本应以本机 `help` 和官方文档为准。

## 可靠性与隐私原则

原始数据只读；不静默删除、去重、改码或合并；缺失值编码须先依据问卷/数据字典确认。不要把含个人信息、保密或受限的 `.dta` 文件、日志或代码本提交到公开仓库。工具输出的元数据也需检查隐私。所有结果由研究者核实，复杂设计应咨询合格的统计/计量专家。

## 来源和许可

部分技能参考并改编自采用 MIT 许可的 [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)；部分 Stata 数据管理和回归技能参考并改编自 [JonasWeinert/EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills)，该仓库以 CC0 1.0 将作品奉献至公有领域。详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。