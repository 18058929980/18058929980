# 学术论文写作技能集

面向论文选题、文献综述、写作修改、引用核验、同行评审和投稿准备的精选 Agent Skills。技能是工作流指南，不代替作者判断、学科专家审查或期刊的最新要求。

## 已收录技能

| 技能 | 用途 |
|---|---|
| [scientific-writing](skills/scientific-writing/SKILL.md) | 论文规划与起草、证据溯源、方法和结果一致性、研究诚信 |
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

## 使用

把需要的技能目录复制到 Agent 支持的 Skills 目录，然后用自然语言提出任务。例如：

- “用 `literature-review` 帮我根据现有文献做主题综合，先列检索范围和证据缺口。”
- “用 `citation-verification` 核对这份 BibTeX 参考文献；查找失败和未找到请分开报告。”
- “用 `peer-review` 审阅这篇稿件，只报告能在稿件中定位的问题。”
- “用 `paper-corpus-rag` 在我的本地论文库中回答问题，并给出原文页码。”
- “用 `statistical-analysis` 检查分析计划、假设和报告内容；不要为追求显著性更换检验。”

具体 Skills 目录因工具平台而异；请确认对应 Agent 的技能发现规则。各技能也可直接作为提示词指南阅读。

## 选择与可靠性原则

优先收录跨学科、可执行、明确边界并强调证据核验的技能。对于规范、期刊格式和软件命令，使用时应核对最新版官方文档。学术数据库覆盖并不完整；检索不到不代表文献不存在。AI 输出、格式检查和自动化工具均不能代替作者核实。涉及统计方法选择、复杂设计或高风险结论时，应寻求合格统计顾问。

## 来源和许可

部分技能参考并改编自采用 MIT 许可的 [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)；来源和许可条款见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。本仓库技能经过精选和重写，未复制上游脚本。