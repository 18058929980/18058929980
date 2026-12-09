# 学术论文写作技能集

面向论文选题、文献综述、写作修改、引用核验、同行评审和投稿准备的精选 Agent Skills。技能是工作流指南，不代替作者判断、学科专家审查或期刊的最新要求。

## 已收录技能

| 技能 | 用途 |
|---|---|
| [scientific-writing](skills/scientific-writing/SKILL.md) | 论文规划与起草、证据溯源、方法和结果一致性、研究诚信 |
| [empirical-study-design](skills/empirical-study-design/SKILL.md) | 实证研究问题、设计、抽样、测量、偏差控制、伦理和分析计划 |
| [statistical-power](skills/statistical-power/SKILL.md) | 样本量与检验效能的前瞻性论证、敏感性分析及模拟思路 |
| [survey-research](skills/survey-research/SKILL.md) | 问卷研究的构念、抽样、题项、预测试、隐私和报告 |
| [qualitative-research](skills/qualitative-research/SKILL.md) | 访谈、观察和文本研究的抽样、分析、反思性及证据呈现 |
| [manuscript-generation](skills/manuscript-generation/SKILL.md) | 基于作者提供的真实材料构建论文草稿，并保留缺失信息占位符 |
| [literature-review](skills/literature-review/SKILL.md) | 叙述性/整合性文献综述的检索规划、主题综合与研究空白分析 |
| [systematic-review-prisma](skills/systematic-review-prisma/SKILL.md) | 系统综述协议、可复现检索、筛选记录和 PRISMA 报告 |
| [citation-verification](skills/citation-verification/SKILL.md) | 核验参考文献元数据、出版状态及正文引文是否支持论断 |
| [bibtex-hygiene](skills/bibtex-hygiene/SKILL.md) | 清理 BibTeX/BibLaTeX 重复项、键值、字段与排版问题 |
| [unslop-academic-writing](skills/unslop-academic-writing/SKILL.md) | 去除空泛冗词，提升准确性，同时保留原意、证据边界和作者风格 |
| [abstract-and-title](skills/abstract-and-title/SKILL.md) | 撰写和修改标题、摘要、关键词及投稿摘要 |
| [peer-review](skills/peer-review/SKILL.md) | 对论文进行有证据依据、可操作且建设性的评阅 |
| [rebuttal-and-response-to-reviewers](skills/rebuttal-and-response-to-reviewers/SKILL.md) | 整理审稿意见、拟定逐点回复并检查回应覆盖情况 |
| [reproducibility-statement](skills/reproducibility-statement/SKILL.md) | 撰写可复现性、数据/代码可用性和开放科学声明 |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | 研究数据分析规划、假设与诊断、效应量、不确定性和结果报告 |
| [scientific-visualization](skills/scientific-visualization/SKILL.md) | 制作和审查准确、可访问、可追溯的论文图表 |
| [paper-corpus-rag](skills/paper-corpus-rag/SKILL.md) | 在获准使用的论文库中做本地检索问答，并给出页码/段落依据 |
| [academic-workflow-tools](skills/academic-workflow-tools/SKILL.md) | 合理使用 Zotero、BibTeX、学术索引、LaTeX/Pandoc、Git 等工具 |

## 论文项目脚手架

仓库提供一个 Python 标准库脚本，可创建论文、研究方案、分析计划、数据字典和文献证据台账的空白项目结构：

```bash
python3 tools/scaffold_paper.py --output ./my-paper --title "Working title" --study-type observational
```

脚本只创建新目录；若目标目录已存在就拒绝覆盖。生成的是带明确占位符的草稿模板，不会生成研究结果、引用、数据或伦理审批。运行后请依据真实设计和目标期刊修改。

## 使用

把需要的技能目录复制到 Agent 支持的 Skills 目录，然后用自然语言提出任务。例如：

- “用 `empirical-study-design` 帮我检查研究问题、抽样单位和可能的混杂因素。”
- “用 `statistical-power` 做样本量敏感性分析；不要猜测效应量。”
- “用 `survey-research` 审核问卷题项是否中性、可理解且对应研究构念。”
- “用 `manuscript-generation` 根据我提供的结果和核验过的文献搭建论文初稿。”
- “用 `citation-verification` 核对这份 BibTeX 参考文献；查找失败和未找到请分开报告。”

具体 Skills 目录因工具平台而异；请确认对应 Agent 的技能发现规则。各技能也可直接作为提示词指南阅读。

## 选择与可靠性原则

优先收录跨学科、可执行、明确边界并强调证据核验的技能。对于规范、期刊格式和软件命令，使用时应核对最新版官方文档。学术数据库覆盖并不完整；检索不到不代表文献不存在。AI 输出、格式检查和自动化工具均不能代替作者核实。涉及统计方法选择、复杂设计或高风险结论时，应寻求合格统计顾问。

## 来源和许可

部分技能参考并改编自采用 MIT 许可的 [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)；来源和许可条款见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。本仓库技能经过精选和重写，未复制上游脚本。
