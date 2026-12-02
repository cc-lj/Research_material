# 面向电站运维智能体的本体平台调研报告

> **调研重点**：业界本体使用案例、蚂蚁数科 DTOntology 的功能与对外服务方式、本体对 Agent 的量化价值，以及对电站运维智能体本体平台的参考建议。  
> **报告日期**：2026-12-02  
> **调研方式**：国内外官方资料研究 + DTOntology 登录后只读调研。  
> **阅读提示**：不同案例的数据、模型、工具和评测方法不同，量化结果不能直接横向比较，也不构成项目收益承诺。  
> **配套 PPT**：[面向电站运维智能体的本体平台调研报告（19 页）](presentations/面向电站运维智能体的本体平台调研报告.pptx)

---

## 1. 调研目标与核心结论

### 1.1 调研目标

本报告回答四个问题：

1. 业界如何将本体用于业务系统和 AI Agent，有哪些实际案例。
2. 蚂蚁数科 DTOntology 提供哪些功能，如何对外开放服务。
3. 能否从公开案例中提取本体对 Agent 的量化收益。
4. 这些做法如何用于电站运维智能体本体平台。

### 1.2 核心结论

- **本体不是单纯的知识图谱**：它统一业务对象、关系、指标、术语、规则和行动契约，为 Agent 提供可查询、可治理、可执行的业务语义。
- **DTOntology 已形成较完整的服务化能力**：覆盖数据接入、正/逆向/AI 建模、对象查询、知识检索、推理、规则、Action，并通过 OSDK、OMCP、Open API 对外开放。
- **量化价值已有公开证据**：国内外案例在特定任务中出现准确率提升、Token 下降、时延缩短和建设周期压缩，但大多是厂商工程实验或综合项目收益。
- **电站运维应优先建设排障闭环**：统一设备与测点 ID，连接告警、缺陷、检修和工单，先提供只读证据与影响分析，再逐步开放工单、巡检等低风险 Action。
- **本体效果必须自己实测**：通过相同模型和任务的 A/B 对照，衡量根因召回、证据完整性、MTTR、Token、工具调用和安全指标。

---

## 2. 本体对电站运维 Agent 的作用

电站运维数据通常分散在 DCS、SCADA、SIS、EAM/CMMS、缺陷管理、工作票/操作票、巡检系统、设备台账和运行规程中。Agent 如果直接面对这些异构系统，容易出现对象错认、指标口径不一致、关系猜测和动作越界。

本体可在中间提供以下能力：

| 作用 | 电站运维示例 |
|---|---|
| 统一对象与 ID | 将不同系统中的机组、设备、测点、告警和缺陷归一到同一对象 |
| 统一指标与术语 | 明确振动、温度、可用率、缺陷闭环率、MTTR 等定义与适用范围 |
| 显式业务关系 | 设备属于机组、测点监测设备、告警关联测点、缺陷关联设备、工单处理缺陷 |
| 受约束检索 | Agent 只能沿已声明关系查询，减少虚构关联 |
| 证据组织 | 回答同时携带实时数据、历史缺陷、规程条款、来源与更新时间 |
| 规则与行动约束 | 明确哪些条件可生成工单、创建巡检或进入人工审批 |
| 跨 Agent 复用 | 巡检、诊断、检修和报告 Agent 共享同一套业务语义 |

![电站运维业务闭环](assets/01-电站运维业务闭环.png)

---

## 3. 业界本体的典型使用方式

### 3.1 统一语义与业务对象

将数据库字段、接口和文档翻译为业务对象，解决“同名字段不同含义”“同一对象多个 ID”“同名指标多种口径”等问题。

### 3.2 跨系统关联查询与多跳分析

沿对象关系开展路径查询和影响分析，例如：

```text
告警 → 测点 → 设备 → 所属机组 → 最近缺陷 → 历史工单 → 责任班组
```

### 3.3 规则、推理与决策支持

将业务规则、指标公式、层级、事件和因果关系结构化，支持约束校验、影响传播、候选原因分析和 What-If 推演。

### 3.4 为 Agent 提供业务上下文

通过 SDK、API 或 MCP，让 Agent 获取可发现、可查询、可追溯的对象、关系、指标、定义和证据。

### 3.5 从分析走向受控执行

将创建工单、生成巡检任务、发起审批等封装为 Action，并配置参数、前置条件、权限、执行记录和回滚。

---

## 4. 国内外量化案例：可以提取哪些本体收益

### 4.1 国内案例

| 平台 / 案例 | 量化结果 | 证据边界 |
|---|---|---|
| **蚂蚁集团金融数据知识本体** | 覆盖数千张表；交叉机会识别从 **3–5 天缩至小时级**；异动归因准确率 **85% 以上** | DACon 官方日程披露；极端同名字段自动合并准确率约 **60%–70%**，约 **20%–30%** 冲突仍需人工 |
| **云器 AI Lakehouse / 小红书** | 口径正确率 **38.1% → 73.4%**；每条正确口径的 Token 消耗降低 **52%** | 云器官方客户案例；主要衡量指标口径和 Token 效率 |
| **数新智能 × 某头部高端零售厂商** | 数据交付效率提升约 **70%**；Agent 任务诊断准确率提升 **50%**；代码生成准确率 **30% → 90%** | DACon 案例二次报道；属于多云底座、语义知识库和 Agent 工程综合收益 |
| **快手 Data Agent** | 核心资产知识覆盖率 **80%+**；知识服务准确率 **83%**；累计评测 **60 万+**；电商取数准确率 **40%–50% → 90%+** | 官方技术沙龙；知识体系包含物理层、语义层和本体层，不是本体单变量实验 |
| **网易智企数帆业务本体 + Harness** | 制造业订单分析问题排查效率提升 **90%**，产销计划达成率提升 **15%** | 网易智企官方 DACon 分享；属于本体、数据、权限和验证的综合效果 |
| **新华三 Cloudnet 排障 Agent** | GraphRAG+KG 相比 RAG，排障时延缩短 **60% 以上**，排障准确度提升 **10% 以上** | 厂商技术文章；数百测试例；属于 KG+GraphRAG，不是严格的本体单独对照 |
| **神州泰岳电信运维 Agent** | 故障识别响应提速 **80%+**；恢复效率提升 **70%**；根因定位准确率 **95%+**；故障复现率低于 **3%** | 厂商方案案例；采用业务认知图谱、多 Agent 和 MCP |
| **创新奇智工业本体平台** | 本体与工作流搭建从 **数天缩短至数分钟** | 厂商发布数据；主要衡量建设效率 |
| **用友 LOM 本体大模型** | 官方论文解读称 LOM-4B 图推理平均准确率 **93%**、LOM-32B **94%** | 属于模型/图推理实验，不是企业 Agent 业务 ROI |

### 4.2 国外对照实验与案例

| 案例 | 量化结果 | 证据边界 |
|---|---|---|
| **Databricks Genie + Genie Ontology** | 通过率 **91%**，两个对比 Agent 为 **45%/58%**；Token 不到对方一半；速度快约 **3–4 倍** | Databricks 与 Turing 企业基准；每项任务运行 5 次；Harness 和工具入口不同，不是严格单变量实验 |
| **AgentOnto** | 606 个请求；域平均准确率 **87.5%**；两个数据域分别领先最强基线 **32.6/30.3 个百分点** | 学术预印本；结果限于 WDI/AQS 数据集和方法配置 |
| **Snowflake Cortex Agents** | 22 题中，语义视图基线 **50%**；知识图谱 **60%**；GraphRAG **70%**；加术语映射 **78.2%** | 官方工程博客；样本较小，最终方案包含人工术语映射 |
| **Microsoft Foundry IQ** | 结构化实体问题正确率 **93.5% vs RAG 26.1%**，Token 减少 **64.3%**；组合检索事实召回 **92% vs 64.2%** | 官方工程实验；简单事实直查中两者接近，不能泛化为所有任务 |
| **Palantir 客服 Agent** | 超过 **90%** 查询由系统处理；调查解决从平均 **20 分钟降至 10 秒内**并提交人工校验；重复查询减少 **75%+** | 厂商匿名客户案例，属于运营本体与多 Agent 综合收益 |
| **Panasonic Energy 设备维护** | 每月数万工单中，每张工单维修时间减少 **10%–15%** | 本体整合维护、传感器、告警和文档，AIP 提供建议，客户影响报告 |

### 4.3 量化优点归纳

公开案例主要支持以下价值方向：

1. **准确率**：减少对象、指标和关系猜测，提高复杂业务问题正确率。
2. **证据完整性**：结构化关系有助于跨文档、跨表收齐事实并保留引用。
3. **Token 与成本**：减少无效探索、重复检索和冗余上下文。
4. **时延与 MTTR**：通过业务对象和关系快速收敛排查范围。
5. **建设效率**：AI 辅助生成初始本体，人工从从零建模转为审核修订。
6. **治理与行动安全**：通过结构化权限、规则、Action 和版本提高可控性。

这些数字不能合并成“本体平均提升多少”的统一结论，正式汇报必须保留来源和实验条件。

---

## 5. 一个重要的反例：本体并非总是更准确

AWS Builder Center 对 Ontology 与 Wiki 做了对照实验，使用 BIRD Formula 1 数据集的 66 个问题，运行 3 次：

| 模型档位 | Wiki 准确率 | Ontology 准确率 |
|---|---:|---:|
| Opus 4.8 高推理 | 68.2 | 67.7 |
| Opus 4.8 低推理 | 64.7 | 63.1 |
| Sonnet 4.6 中推理 | 62.1 | 59.1 |
| Sonnet 5 中推理 | 58.6 | 53.5 |

本体每次知识响应更重，总知识载荷约 **3,900 Token/题**，Wiki 约 **3,300 Token/题**；本体调用次数略少，但并没有带来更高准确率。

**对电站运维的启示**：

- 简单查询和问答不必强行使用复杂本体工具。
- 应提供少量、清晰的受控工具，避免 Agent 在大量图工具中选择困难。
- 本体的核心价值还包括跨系统复用、权限、硬约束和行动治理，不应只看答题分数。
- 必须通过 PoC 验证，而不是根据其他厂商的数字直接立项承诺。

---

## 6. DTOntology 平台调研：定位与核心功能

### 6.1 平台定位

DTOntology 用户文档将其定义为“企业级本体建模与安全语义查询平台”，对齐 Palantir Foundry 本体理念，面向中文业务场景。

首页的定位是：

> 向下连接数据、规则与业务系统，向上支撑分析、Agent 与应用；让每次理解和行动都有业务依据。

### 6.2 核心功能总览

| 功能组 | 已确认能力 |
|---|---|
| 本体建模 | 正向手动、数据库逆向、文档 AI 建模、OKF 导入 |
| 本体对象 | 主题域、模型、维度、指标、术语、关系、业务实体、数据集、版本 |
| 数据连接 | MySQL、PostgreSQL、GaussDB、HybirdDB、SQL Server、ClickHouse |
| AI 建模 | 文本/PDF/DOCX/XLSX/MD/TXT/语雀；术语库、已有本体、Agent 模式、置信度提案 |
| 对象查询 | 对象实例查询、指标聚合、关系遍历、图谱探索 |
| 问数与知识 | NL2SQL、SQL 生成与执行、Ontology-RAG、QueryEngine 多轮 Tool-use |
| 推理分析 | 时空推理、事理图谱、反事实因果推断 |
| 规则与行动 | 规则求值、Action 预检、Dry-run、执行、恢复、审批、执行记录、回滚 |
| 治理安全 | 版本快照与回滚、AI 提案审核、用户角色、行列权限、Token、只读 SQL、执行日志 |
| 开放服务 | OSDK、OMCP、Open API、Swagger UI |

### 6.3 本体模型对电站运维的映射

| DTOntology 概念 | 电站运维映射示例 |
|---|---|
| Domain / 主题域 | 电站运维域、某个电厂或专业域 |
| Model / 模型 | Plant、Unit、Equipment、SensorPoint、Alert、Defect、WorkOrder |
| Dimension / 维度 | 电厂、机组、设备类型、专业、状态、责任班组 |
| Metric / 指标 | 可用率、缺陷闭环率、MTTR、误报率、振动与温度统计 |
| Term / 术语 | 重大缺陷、关键设备、运行限额、检修窗口 |
| Link Type / 关系 | 属于、监测、关联、影响、处理、负责 |
| Biz Entity / 业务实体 | 将设备台账、实时状态、缺陷和检修历史组合为统一设备视图 |
| Rule / 规则 | 关键设备告警必须关联处置流程，高风险动作必须审批 |
| Action | 创建工单、生成巡检任务、发起审批、归档证据 |
| Version | 设备语义、指标口径、规则和 Action 的版本管理 |

### 6.4 AI 建模的限制

DTOntology 文档明确：AI 不自动生成 Rule、Action、Term、AIP Function 或数据集，这些需要对应管理页面或 OKF 导入。

对电站运维而言，AI 可用于从运行规程、缺陷记录和故障复盘生成候选对象与关系，但安全规则、操作约束和 Action 必须由领域专家确认。

---

## 7. DTOntology 的查询与推理能力

### 7.1 QueryEngine 问数流程

```text
复杂问题拆解
  → 本体匹配与歧义消解
  → SQL 生成
  → SQL 对抗审查
  → 执行查询
  → 结果验证
  → 失败修复与重新生成
```

文档说明部分流程属于 Prompt 级约束，不是代码级硬强制，因此复杂问数可靠性需要实测。

### 7.2 时空推理

- 地图、3D 实体图谱和时间轴。
- 最多 5 跳关联探索。
- 调查图层、AI 沙盘和 OSINT。
- 快照与结果导出。

电站运维可借鉴“设备位置 + 时间轴 + 关系图 + 事件回放”，但 OSINT 和复杂沙盘不是第一阶段重点。

### 7.3 事理图谱

以事件为节点，以因果、顺承、条件、阻碍为关系，形成：

- 因果链：适用于故障传播与排障。
- 演化树：适用于不同处置方案的比较。
- 跨域网络：适用于设备、电气、热控、结构等专业间影响分析。

### 7.4 反事实因果推断

支持 SQL 改写、LLM 估算和本体因果链推理三种方式，并通过 API/MCP 输出。电站场景可以用于辅助比较假设工况，但必须明确其估算性质，不能将 LLM 估算直接作为设备控制依据。

---

## 8. DTOntology 如何对外提供服务

![DTOntology 开放服务架构](assets/02-DTOntology开放服务.png)

### 8.1 OSDK

- 支持 TypeScript、Python、Java。
- 按主题域生成 SDK ZIP。
- 由固定 Client 运行时和本域元数据包组成。
- 支持 Filter 查询、对象聚合、关系遍历和图探索。
- 通过 `baseUrl`、`ontologyId`、`token` 初始化。

### 8.2 OMCP

| 项目 | 内容 |
|---|---|
| 端点 | `POST /api/mcp` |
| 协议 | MCP Streamable HTTP，JSON-RPC 2.0 over HTTP，stateless |
| 认证 | `Authorization: Bearer <token>` |
| 主题域 | Token 绑定，或参数提供 `domain_id` |
| 工具文档 | `/mcp-docs` |
| 进度反馈 | `ask`、`generate_sql` 支持 MCP 进度通知与 SSE 过程事件 |

主要工具覆盖：

- 对象查询、指标聚合、关系遍历和图探索。
- SQL 生成与执行。
- 本体查询和语义检索。
- 知识检索与推理。
- 规则、Action、审批和执行管理。
- 本体构建、提案审核、版本、Release 和 OKF 导入。

**口径注意**：MCP 工具参考页列出 78 个工具名称，而配置案例写“自动发现 28 个工具”。实际可用范围应以当前 Token 的 `tools/list` 为准，且不应将全部管理工具暴露给运维 Agent。

### 8.3 Open API

- OpenAPI 3.0.3：`/api/docs`
- Swagger UI：`/docs`
- Bearer Token 认证。
- 主题域可由 Token 或 `x-ontosafesql-ontology-id` 请求头指定。
- 当前文档列出 28 个路径。

| 类别 | 代表接口 |
|---|---|
| 问数 | `/api/sdk/v1/ask`、`ask-stream`、`generate-sql-flash` |
| 对象与指标 | `/objects/query`、`objects/metrics` |
| 关系与图 | `/objects/traverse`、`/graph` |
| 本体元数据 | `/ontology/object-types`、`link-types`、`metadata`、`lookup` |
| 规则 | `/rules/evaluate` |
| Action | `/action`、`action/dry-run`、`action/preflight`、`action/resume` |
| 审批与执行 | `/approvals`、`/executions`、批准/驳回、执行回滚 |
| 知识与推理 | `/knowledge/retrieve`、`/counterfactual/analyze` |
| 搜索 | `/api/sdk/v1/search` |

### 8.4 对电站运维平台的回答

本体对外服务不应只选 REST 或 MCP，而应采用：

> **统一对象/关系/规则/Action 运行内核 + REST 服务业务系统 + SDK 服务开发者 + MCP 服务运维 Agent。**

---

## 9. DTOntology 的 Action 与治理参考

DTOntology 的 OpenAPI 已展示 Action 的预检、Dry-run、执行、恢复、审批、执行记录和回滚接口。

电站运维平台可借鉴该生命周期，但应控制开放顺序：

1. **只读诊断**：对象查询、证据检索、影响分析。
2. **低风险写入**：创建工单、生成巡检任务、归档证据。
3. **审批后执行**：需要业务确认的流程动作。
4. **设备控制类动作**：不作为初期 PoC 范围，必须另行进行安全论证、联锁约束和现场验证。

需要验证的安全事项：

- Token 与电厂/专业域隔离。
- 数据行列权限和对象级权限。
- MCP 与 REST 的权限结果一致。
- Action 不可绕过预检与审批。
- 参数、操作者、版本、结果和 Trace 完整记录。
- 超时、重复执行、恢复、回滚和补偿行为明确。

---

## 10. DTOntology 当前边界

- 本体评测、本体运营显示待开放。
- 当前更偏向外部 Agent 的能力提供方，而不是内置 Agent 编排 Studio。
- 部分数据源仍属规划中。
- 部分文档存在模板文案未完全渲染的情况。
- MCP 工具数量存在不同文档口径。
- 公开文档未提供 Agent 准确率、时延或 ROI 的前后对照。
- 性能、SLA、私有化部署、价格、Action 事务和补偿机制需要进一步确认。
- 未确认其支持 RDF/OWL/SHACL/SPARQL，不应根据“本体”名称自行推断。

---

## 11. 其他业界平台的补充参考

| 平台 | 可借鉴点 | 对电站运维的意义 |
|---|---|---|
| Palantir Foundry | 业务操作本体、Action、Function、动态权限、流程和写回 | 参考从设备状态理解到受控行动的闭环 |
| Databricks Genie Ontology | 从 SQL、Notebook、Dashboard 等现有资产提取业务上下文 | 利用已有报表、SQL 和分析经验降低建模成本 |
| TopQuadrant | RDF/OWL/SHACL、审核、版本、约束和血缘 | 参考标准语义、约束校验与知识治理 |
| Stardog | 虚拟图、数据联邦、SPARQL 和推理 | 参考不搬迁全部数据的虚拟化查询 |
| Graphwise | 词表、GraphRAG、GraphDB MCP | 参考术语统一、证据检索和 Agent 接入 |
| Snowflake Cortex | 语义视图、层级、同义词和 GraphRAG 的渐进增强 | 参考从简单语义层逐步增加关系与术语映射 |

不需要复制所有平台功能。电站运维的首要问题是对象、数据、证据和动作能否形成可靠闭环。

---

## 12. 电站运维本体平台建议架构

### 12.1 数据源层

- DCS、SCADA、SIS。
- EAM/CMMS、设备台账、缺陷管理。
- 工作票、操作票、巡检系统。
- 历史工单、故障复盘、运行规程和检修文档。
- 备件、人员、班组和专业信息。

### 12.2 本体层

核心对象：

```text
Plant / Unit / Equipment / SensorPoint
Alert / Defect / Inspection / WorkOrder / Ticket
MaintenanceAction / Approval / Execution
SparePart / Team / Person / Document / Rule / Metric
```

核心关系：

```text
Unit 包含 Equipment
SensorPoint 监测 Equipment
Alert 关联 SensorPoint / Equipment
Defect 关联 Equipment
WorkOrder 处理 Defect
Inspection 覆盖 Equipment
Action 需要 Approval
Execution 记录 Action 结果
Document 为结论提供 Evidence
```

### 12.3 运行服务层

- 对象解析与统一 ID。
- 对象查询、指标聚合和关系遍历。
- 证据检索与最小必要上下文包。
- 影响分析、规则校验和只读诊断 Function。
- 低风险 Action 的预检、审批、执行和回滚。
- 版本、权限、审计和 Trace。

### 12.4 服务层

- 运维业务系统使用 REST/OpenAPI。
- 开发者使用 Python/Java/TypeScript SDK。
- 运维 Agent 使用白名单 MCP 工具。
- 固定排障方法继续使用 Skill。

---

## 13. 推荐 PoC：设备告警排障闭环

### 13.1 场景流程

以某设备异常告警为例：

```text
告警进入
  → 解析设备、测点、机组和工况
  → 查询设备关系、责任班组和运行环境
  → 关联近期操作、缺陷、检修和历史工单
  → 检索适用规程与相似案例
  → 生成带证据的候选原因和排查建议
  → 人工确认
  → 创建工单或巡检任务
  → 执行结果与证据写回
```

PoC 初期建议只开放创建工单、生成巡检任务等低风险动作，不直接进行设备控制。

### 13.2 A/B 对照

| 方案 | 上下文与工具 |
|---|---|
| A | 同一模型 + 原始 Schema / 文档 RAG / 通用查询工具 |
| B | 同一模型 + 本体对象 / 关系 / 指标 / 受控查询工具 |

保持任务、数据、模型和工具权限一致，每个任务运行 3–5 次并保留 Trace。

### 13.3 量化指标

| 维度 | 指标 |
|---|---|
| 正确性 | 对象解析准确率、答案准确率、根因召回率、多跳路径正确率 |
| 证据 | 证据完整率、引用正确率、来源和更新时间覆盖率 |
| 效率 | 端到端时延、MTTR、人工操作步骤、人工介入时长 |
| 成本 | 输入/输出 Token、工具调用次数、数据库调用次数、单任务成本 |
| 稳定性 | 多次运行方差、工具失败率、结果可复现率 |
| 安全 | 越权拦截率、预检覆盖率、审批覆盖率、回滚成功率 |
| 资产化 | 本体覆盖率、定义复用次数、跨 Agent 复用率、知识更新周期 |

---

## 14. 分阶段建设路线

![电站运维建设路线](assets/03-电站运维建设路线.png)

### P0：可查询、可治理

- 完成核心对象、关系和统一 ID。
- 接入必要的设备、告警、缺陷、检修和工单数据。
- 提供对象查询、关系遍历和证据包。
- 提供 REST、Python SDK 和只读 MCP。
- 建立权限、版本、审计和测试集。

### P1：可推理、可执行

- 增加影响分析、规则校验和只读诊断 Function。
- 打通创建工单、生成巡检任务等低风险 Action。
- 实现预检、Dry-run、审批、执行记录和回滚。
- 打通 Skill 与本体。

### P2：持续演进

- 从规程、缺陷和故障复盘中辅助生成候选知识。
- 建立证据、置信度和专家审核机制。
- 从失败轨迹识别知识、工具和规划问题。
- 建立本体、Skill、Action 和端到端任务的分层评测。
- 验证后扩展到多电站和跨专业场景。

---

## 15. 最终建议

1. **以 DTOntology 为主要产品参考**：重点参考对象模型、AI 提案审核、OSDK/OMCP/Open API 和 Action 生命周期。
2. **以业界量化案例作为价值佐证，而非收益承诺**：保留来源、任务条件和综合工程口径。
3. **以设备告警排障作为电站运维首个闭环**：先证明对象、关系、证据和统一 ID 的价值。
4. **采用 REST + SDK + MCP 多协议服务**：共享同一运行与安全内核，不重复建设。
5. **Action 从严开放**：先只读，再工单和巡检等低风险动作，设备控制不进入初期 PoC。
6. **通过 A/B 实测形成自己的量化依据**：重点衡量根因召回、证据完整性、MTTR、Token、工具调用和安全指标。

一句话总结：

> 电站运维本体平台的目标不是建一张设备关系图，而是让 Agent 在统一、可追溯、受权限约束的业务语义上完成查询、诊断、协作和受控行动。

---

## 16. 主要资料来源

### DTOntology

- 首页：https://dtontology.antdigital.com/
- 用户文档：https://dtontology.antdigital.com/user-guide
- MCP 文档：https://dtontology.antdigital.com/mcp-docs
- OpenAPI：https://dtontology.antdigital.com/api/docs
- Swagger UI：https://dtontology.antdigital.com/docs

### 国内量化案例

- 蚂蚁金融数据知识本体（DACon 官方日程）：https://www.bagevent.com/event/9196611?aId=1861087&moduleId=
- 云器 AI Lakehouse / 小红书：https://www.yunqi.tech/
- 数新智能高端零售案例（二次报道）：http://www.ebrun.com/20261014/714395.shtml
- 快手 Data Agent：https://cn.chinadaily.com.cn/a/202609/22/WS6ab1fd39e4b09a165c78bc9e.html
- 网易智企：https://zhiqi.163.com/cms/RKQnceeW.html
- 新华三 Cloudnet：https://newitnavi.h3c.com/2026/01/Catalog/AI_in_ALL/202604/2826345_233453_0.htm
- 神州泰岳：https://www.ultrapower.com.cn/solution/1/723549641887813.html
- 创新奇智：https://www.36kr.com/p/3964455493885442
- 用友 LOM：http://www.yonyou.com/news/4872

### 国外量化案例与参考

- Databricks Genie Ontology：https://www.databricks.com/blog/genie-genie-ontology-delivers-16-accuracy-less-half-tokens
- AgentOnto：https://arxiv.org/html/2610.23317v1
- Snowflake Cortex Agents：https://www.snowflake.com/en/blog/engineering/ontology-grounded-cortex-agents
- Microsoft Foundry IQ：https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/knowledge-graphs-in-foundry-iq-improve-evidence-recall-with-fewer-tokens/4573663
- Palantir Customer Service Engine：https://blog.palantir.com/a-better-conversation-palantir-cse-1-8c6fb00ba5be
- Panasonic Energy Maintenance：https://www.hannovermesse.de/apollo/hannover_messe_2024/obs/Binary/A1354173/Impact%20Study%20-AI-Powered%20Maintenance%20Assist.pdf
- AWS Ontology vs Wiki：https://builder.aws.com/content/3GwuZd6tH6AI84GfuFJCIX9lO6W/two-tales-of-knowledge

> 本报告基于截至 2026-12-02 获取的资料。产品功能、接口与开放状态可能随版本、租户和权限变化，正式建设应以实际环境测试为准。
