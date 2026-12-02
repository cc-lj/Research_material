# 业界本体应用与平台调研资料

本仓库汇总本体（Ontology）在业界的使用方式、代表平台功能、对外服务模式、行业应用现状，以及面向运维场景的建设建议。

调研范围包括 Palantir Foundry、TopQuadrant TQ Data Foundation、Stardog、Graphwise PoolParty/GraphDB、蚂蚁数科 DTOntology 等。

## 推荐优先查看

1. **DTOntology 主导调研报告 Word**：[`docs/DTOntology为主的本体平台调研报告.docx`](docs/DTOntology为主的本体平台调研报告.docx)
2. **DTOntology 主导调研报告 Markdown**：[`docs/DTOntology为主的本体平台调研报告.md`](docs/DTOntology为主的本体平台调研报告.md)
3. **正式汇报 PPT**：[`presentations/业界本体应用与平台调研汇报.pptx`](presentations/业界本体应用与平台调研汇报.pptx)
4. **汇总报告 Word**：[`docs/业界本体应用与平台调研汇总报告.docx`](docs/业界本体应用与平台调研汇总报告.docx)
5. **汇总报告 Markdown**：[`docs/业界本体应用与平台调研汇总报告.md`](docs/业界本体应用与平台调研汇总报告.md)
6. **逐页汇报讲稿**：[`docs/业界本体应用与平台调研汇报_讲稿.md`](docs/业界本体应用与平台调研汇报_讲稿.md)
7. **DTOntology 官方用户文档摘要**：[`docs/DTOntology官方用户文档摘要.md`](docs/DTOntology官方用户文档摘要.md)
8. **本体对 Agent 的量化价值与案例**：[`docs/本体对Agent的量化价值与案例.md`](docs/本体对Agent的量化价值与案例.md)

## 仓库结构

```text
Research_material/
├── docs/             # 汇总报告、专项调研、汇报讲稿（Markdown / Word）
├── presentations/    # 正式汇报与专项分析 PPT，以及已生成的 PDF
├── diagrams/         # 业务闭环、能力分工、服务架构、建设路线图
├── previews/         # PPT 最新版页面总览图
├── scripts/          # PPT、流程图与 Word 文档生成脚本
└── README.md
```

## 文档清单

| 文件 | 内容 |
|---|---|
| `DTOntology为主的本体平台调研报告.md / .docx` | 以 DTOntology 为主线，覆盖功能、OSDK/OMCP/OpenAPI、Action、案例与运维适配，含 4 张专项图 |
| `业界本体应用与平台调研汇总报告.md / .docx` | 最完整的汇总报告，覆盖全部调研问题，并含 4 张流程图 |
| `业界本体应用与平台调研汇报_讲稿.md` | 19 页正式汇报 PPT 的逐页讲稿，附 3 分钟精简版 |
| `DTOntology官方用户文档摘要.md / .docx` | 对官方用户文档 12 个章节的结构化摘要，包含家居零售配置案例、功能边界与文档口径问题 |
| `本体对Agent的量化价值与案例.md / .docx` | 国内外量化实验与客户案例，新增蚂蚁、云器、数新、快手、网易智企等国内数据，并含反例与 PoC 指标 |
| `DTOntology平台资料清单与调研报告.md` | DTOntology 可获取资料、功能、MCP、OpenAPI、案例与边界 |
| `DTOntology平台调研补充.md` | DTOntology 登录后只读调研的补充记录 |

## PPT 清单

| 文件 | 页数 | 用途 |
|---|---:|---|
| `业界本体应用与平台调研汇报.pptx` | 19 | 正式任务汇报，推荐优先使用 |
| `业界本体平台调研分析.pptx / .pdf` | 17 | 业界平台、功能、服务方式与蚂蚁参考的综合分析 |
| `DTOntology平台资料清单与调研报告.pptx / .pdf` | 15 | DTOntology 专项调研汇报 |

## 流程图

- `01-业务闭环.png`：企业事实源 → 数据映射 → 本体模型 → 消费决策 → 受控执行 → 反馈优化。
- `02-对外服务架构.png`：REST、SPARQL、GraphQL、SDK、MCP 共享统一运行内核。
- `03-能力分工.png`：本体与 RAG、Memory、Skill、Tool/Action 的职责边界。
- `04-建设路线.png`：P0 可查询可治理 → P1 可推理可执行 → P2 持续演进。
- `dtontology/01-平台定位.png`：DTOntology 连接业务应用、本体平台与企业基础层。
- `dtontology/02-开放服务架构.png`：DTOntology OSDK、OMCP、Open API 与统一安全治理。
- `dtontology/03-Action闭环.png`：Action 预检、预演、审批、执行、恢复与回滚。
- `dtontology/04-运维映射.png`：DTOntology 能力到运维对象、指标、规则、Action 与 PoC 的映射。

## 调研边界

- 资料整理时间：2026-11-30 至 2026-12-02。
- DTOntology 内容来自登录后的只读页面、用户文档、MCP 文档和 OpenAPI 当前版本。
- 未创建访问令牌，未修改平台数据，本仓库不包含账号、Token 或其他凭据。
- 产品功能和接口可能随版本、租户与权限变化，正式选型应以实际环境 PoC 和测试为准。
