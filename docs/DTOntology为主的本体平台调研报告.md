# 以蚂蚁数科 DTOntology 为主的本体平台调研报告

> **主调研对象**：蚂蚁数科 DTOntology  
> **参考对象**：Palantir Foundry、TopQuadrant TQ Data Foundation、Stardog、Graphwise PoolParty/GraphDB  
> **调研重点**：平台定位、核心功能、对外服务方式、Agent 接入、业务行动、实战案例与运维场景适配  
> **报告日期**：2026-12-02  
> **调研方式**：DTOntology 登录后只读调研，结合其他平台官方文档进行对照。未创建 Token，未修改平台数据。

---

## 1. 调研背景与目标

当前工作重心由运维智能体 Skill 开发转向企业本体建设。为了明确本体平台的建设范围和服务方式，本报告以蚂蚁数科 DTOntology 为主要调研对象，重点回答：

1. DTOntology 如何定位本体在企业业务与 AI 中的作用。
2. 平台提供哪些建模、数据、查询、推理、治理和行动能力。
3. 本体通过 REST API、SDK、MCP 还是其他方式对外服务。
4. DTOntology 当前已经具备什么，哪些能力仍待开放或验证。
5. 其他业界平台有哪些做法可作为补充参考。
6. 这些能力如何映射到运维本体和排障场景。

---

## 2. 核心结论

### 2.1 DTOntology 不只是本体建模工具

DTOntology 已覆盖数据接入、正/逆向建模、AI 辅助建模、对象查询、指标聚合、关系遍历、知识检索、规则、Action 以及多种推理分析能力，整体定位更接近“企业业务语义与安全查询服务平台”。

### 2.2 对外开放采用 OSDK、OMCP、Open API 三条通道

- **OSDK**面向应用开发者，提供 TypeScript、Python、Java SDK。
- **OMCP**面向外部 AI Agent，采用 MCP Streamable HTTP。
- **Open API**面向业务系统与程序化集成，提供 OpenAPI 3.0.3 和 Swagger UI。

三种方式共享 Token、主题域与安全治理，不是三套独立业务逻辑。

### 2.3 平台已覆盖从查询到行动的接口链路

OpenAPI 当前列出 28 个路径，Action 已覆盖预检、Dry-run、执行、恢复、审批、执行记录和回滚。这说明 DTOntology 的设计目标不只是“看懂数据”，还包括“在约束下执行动作”。

### 2.4 AI 负责生成候选，人负责审核发布

AI 建模以提案和置信度形式输出，采纳后才进入正式本体。该模式适合企业知识持续生产，但 AI 当前不会自动生成全部规则、Action、函数和数据集。

### 2.5 对我们的价值在“参考架构”，不是简单复制功能

我们应重点借鉴 DTOntology 的对象模型、AI 提案审核、多协议开放和 Action 生命周期，同时优先补齐运维场景需要的统一 ID、证据溯源、最小必要上下文和分层评测。

---

## 3. DTOntology 的平台定位与整体架构

DTOntology 用户文档将其定义为：

> 企业级本体建模与安全语义查询平台，对齐 Palantir Foundry 本体理念，面向中文业务场景设计。

首页给出的平台定位是：

> 向下连接数据、规则与业务系统，向上支撑分析、Agent 与应用；让每次理解和行动都有业务依据。

![DTOntology 平台定位](../diagrams/dtontology/01-平台定位.png)

### 3.1 三层业务架构

| 层级 | 主要内容 | 作用 |
|---|---|---|
| 业务应用层 | 分析与决策系统、AI/Agent 平台、业务应用与工作流 | 使用本体完成分析、决策、工具调用和业务执行 |
| 本体平台层 | 数据接入、本体建模、本体开放、智能工作台、权限和系统管理 | 统一业务语义、逻辑、规则与行动 |
| 企业基础层 | 数据库、数仓、文档、IoT、指标、规则、算法模型、ERP/CRM/MES 等 | 提供真实数据、业务知识和执行系统 |

### 3.2 本体在企业中的位置

DTOntology 并不是替代底层业务系统，而是在其上增加一层统一语义与受控运行能力：

- 底层系统继续承担权威数据与真实业务执行。
- 本体负责统一对象、关系、指标、规则和动作语义。
- 上层应用和 Agent 通过 OSDK、OMCP、Open API 使用这些能力。
- 执行结果和业务状态再反馈到平台，支持持续优化。

---

## 4. 核心本体模型

DTOntology 首页将本体模型概括为：

> 实体 + 属性 + 业务关系 + 函数 + 行动定义 + 规则与约束

用户文档进一步给出了较完整的对象体系：

| 概念 | 说明 | 运维场景映射示例 |
|---|---|---|
| Domain / 主题域 | 按业务领域组织本体 | 运维本体域、某个业务系统域 |
| Model / 模型 | 业务对象，对应物理表或逻辑视图 | Service、Application、Alert、Change |
| Dimension / 维度 | 描述性属性字段 | 环境、地域、负责人、服务等级 |
| Metric / 指标 | 可计算的量化值，支持聚合表达式 | 可用性、错误率、MTTR、变更失败率 |
| Term / 术语 | 标准化业务词汇 | 核心应用、生产事故、重大变更 |
| Link Type / 关系 | 模型之间的业务关联 | 服务依赖、部署于、告警关联、变更影响 |
| Biz Entity / 业务实体 | 多个模型的上层业务抽象 | 将应用主数据、运行状态和指标组合为“应用” |
| Dataset / 数据集 | 数据层与业务层之间的桥梁 | 告警数据集、变更数据集、CMDB 数据集 |
| Version / 版本 | 管理本体快照、差异和回滚 | 本体 v1、排障语义 v2 |

### 关键参考点

- **业务实体抽象**使上层用户不必直接理解每张物理表。
- **指标与术语进入本体**，使问数和 Agent 不只做实体关系查询。
- **规则与 Action 进入模型**，使本体从静态语义扩展到业务运行。
- **版本进入一等模型**，使定义变化可追踪、可回滚。

---

## 5. 数据接入与本体建模

### 5.1 四种建模与迁移方式

| 方式 | 过程 | 适用场景 |
|---|---|---|
| 正向建模 | 手动创建实体、属性、关系和业务定义 | 业务语义清晰、要求精确控制 |
| 逆向建模 | 物理表生成模型、维度、指标，再映射为业务实体 | 已有大量数据库和数据仓库资产 |
| AI 建模 | 从文本或文档中抽取实体、属性和关系 | 业务文档丰富、希望降低建模成本 |
| OKF 导入 | 批量导入本体定义及相关资产 | 外部本体迁移、批量交付和版本导入 |

### 5.2 已上线数据源

- MySQL
- PostgreSQL
- GaussDB
- HybirdDB
- SQL Server
- ClickHouse

Hive、Kyuubi、Oracle、Phoenix、MongoDB、Elasticsearch、Presto、Trino 等仍属于规划中。

### 5.3 数据接入流程

```text
注册数据源
  → 测试连接
  → 同步元数据
  → 扫描表与列
  → 生成模型 / 维度 / 指标
  → 建立数据集与业务实体映射
  → 版本发布
```

### 5.4 对我们的参考

运维场景可复用这一路径接入 CMDB、监控、变更和工单数据，但必须先解决：

- 应用、服务、主机、集群等对象的统一 ID。
- 每个属性的权威数据源。
- 数据更新时间和同步频率。
- 源系统不可用时的降级策略。
- 热数据物化与冷数据按需查询的边界。

---

## 6. AI 本体建模

### 6.1 输入与配置

DTOntology AI 建模支持：

- 文本直接输入。
- PDF、DOCX、XLSX、MD、TXT 文件上传。
- 语雀在线文档链接。
- 单文件 30MB、整批 100MB。
- 企业术语库。
- 参考已有本体，减少重复创建。
- 按业务流程、组织角色、制度规则等场景选择抽取侧重。
- Agent 模式，通过 QueryEngine 多轮工具调用先查询再抽取，并进行自评估修正。

### 6.2 抽取类型

实体类型：

- `object`：业务对象，如客户、订单。
- `activity`：业务活动，如下单、支付。
- `attribute`：独立属性，如标签集、字典。

关系类型：

- `er`：ER 关联。
- `temporal`：时序关系。
- `dependency`：依赖关系。

### 6.3 提案审核

```text
业务文档
  → AI 识别实体与关系
  → 生成带置信度的候选提案
  → 查看证据与细节
  → 人工采纳 / 忽略
  → 写入正式本体
  → 版本管理
```

支持按 high / medium / low 置信度和类型筛选，并进行批量采纳或忽略。

### 6.4 能力边界

文档明确说明：AI 建模不自动生成 Rule、Action、Term、AIP Function 或数据集。这些需要对应管理页面或 OKF 导入。

因此，AI 建模更适合作为知识生产加速器，而不是无人值守的全自动建模替代品。

---

## 7. 查询、知识与推理能力

### 7.1 对象与数据查询

平台提供：

- 对象实例查询。
- 指标聚合查询。
- 关系遍历。
- 图谱探索。
- SQL 生成与执行。
- 全文与语义检索。
- 知识检索与 Ontology-RAG。

### 7.2 QueryEngine 问数流程

```text
复杂问题拆解
  → ontology_lookup 获取本体并消歧
  → generate_sql 生成 SQL
  → SQL 对抗审查
  → execute_sql 执行
  → 结果验证
  → 必要时修复并重新生成
```

文档说明，部分工作流是 Prompt 级指令约束，并非代码级硬强制。因此，复杂查询准确率、修复成功率和安全边界仍需通过真实任务验证。

### 7.3 时空推理

- 地理空间地图与 3D 地物。
- 3D 实体关系图谱。
- 时间轴筛选和事件回放。
- 最多 5 跳的关联探索。
- 调查图层、AI 沙盘和 OSINT 开源情报。
- 快照与结果导出。

### 7.4 事理图谱

事理图谱以事件为节点，以因果、顺承、条件、阻碍等逻辑关系为边，用于表达动态演化。

三种形态：

- 因果链：风险分析、故障排查。
- 演化树：条件分叉与 What-If 分析。
- 跨域网络：跨领域影响传播与战略预警。

### 7.5 反事实因果推断

| 方法 | 说明 | 适用场景 |
|---|---|---|
| `sql_modification` | 改写 SQL 表达反事实条件并重新查询 | 假设可以直接转成 SQL 条件 |
| `llm_estimation` | LLM 估算假设条件下的指标变化 | 无法直接改 SQL 的推断 |
| `ontology_reasoning` | 基于本体因果链推导影响 | 多跳因果传导 |

该能力可通过 Open API 和 MCP 对外提供。文档明确其仅执行 SELECT 查询，不修改数据。

---

## 8. DTOntology 如何对外提供服务

![DTOntology 开放服务架构](../diagrams/dtontology/02-开放服务架构.png)

### 8.1 三种服务通道

| 通道 | 主要消费者 | 核心内容 |
|---|---|---|
| OSDK | 应用开发者 | TS/Python/Java SDK、类型与元数据、对象查询和图遍历 |
| OMCP | 外部 AI Agent | MCP 工具、主题域、Token、进度通知 |
| Open API | 业务系统和自动化程序 | OpenAPI 3.0.3、Swagger UI、对象/规则/Action/知识等 REST 接口 |

### 8.2 统一接入要素

- **Token**：通过 Bearer Token 认证。
- **主题域**：Token 可绑定 `ontologyId`，未绑定时通过参数或请求头指定。
- **安全治理**：外部 MCP/REST 调用仍受只读 SQL、数据权限和安全网关约束。
- **同一运行能力**：对象、SQL、知识、规则、Action 等不是为每种协议分别实现。

### 8.3 对业界的回答

DTOntology 的实际做法说明：本体平台并非只提供 REST API，也不是只用 MCP。更合理的形态是：

> **统一本体运行服务 + OSDK/OMCP/Open API 多协议适配 + 统一 Token、权限和主题域治理。**

---

## 9. OMCP：面向 Agent 的服务方式

### 9.1 接入规范

| 项目 | 内容 |
|---|---|
| 端点 | `POST /api/mcp` |
| 协议 | MCP Streamable HTTP |
| 消息格式 | JSON-RPC 2.0 over HTTP |
| 状态模式 | Stateless |
| 认证 | `Authorization: Bearer <token>` |
| 工具文档 | `/mcp-docs` |
| 主题域 | Token 绑定，或工具参数提供 `domain_id` |

`ask` 与 `generate_sql` 支持通过 MCP `notifications/progress` 推送执行阶段进度，使用 SSE 返回过程事件。

### 9.2 能力分类

| 能力 | 代表工具 |
|---|---|
| 对象与指标 | `query_objects`、`query_object_metrics`、`traverse_objects` |
| SQL | `generate_sql`、`generate_sql_flash`、`execute_sql` |
| 本体 | `ontology_lookup`、`search_ontology` |
| 知识 | `retrieve_knowledge`、`reason_with_knowledge` |
| 图谱 | `query_graph` |
| 推理 | `ask`、`analyze_counterfactual` |
| 规则 | `search_rules`、`evaluate_rules`、`test_ontology_rules` |
| Action | `list_actions`、`evaluate_action_constraints`、`execute_action`、`resume_action` |
| 审批与执行 | `manage_approvals`、`manage_executions` |
| 构建与发布 | 实体、属性、关系、版本、Release、逆向建模和 OKF 导入等工具 |

### 9.3 工具数量口径差异

- `/mcp-docs` 当前工具参考页列出 **78 个工具名称**。
- 家居零售案例写的是“自动发现 **28 个 MCP 工具**”。

两者可能对应完整工具清单与核心/旧版清单，也可能与版本或权限有关。实际接入必须以当前 Token 调用 `tools/list` 的结果为准。

对我们而言，不应把全部管理工具直接暴露给运维 Agent，而应建立白名单：

- 优先开放对象查询、关系遍历、证据检索和只读诊断。
- 写操作按场景逐项开放。
- 高风险 Action 必须预检和审批。

---

## 10. Open API：面向业务系统的服务方式

### 10.1 文档与认证

- OpenAPI 3.0.3：`/api/docs`
- Swagger UI：`/docs`
- 文档标题：DTOntology SDK API。
- 认证：Bearer Token。
- 主题域：Token 绑定，或 `x-ontosafesql-ontology-id` 请求头。

### 10.2 当前 28 个路径分组

| 类别 | 代表接口 |
|---|---|
| 问数与 SQL | `POST /api/sdk/v1/ask`、`ask-stream`、`generate-sql-flash` |
| 对象与指标 | `POST /api/sdk/v1/objects/query`、`objects/metrics` |
| 关系与图 | `POST /api/sdk/v1/objects/traverse`、`/graph` |
| 本体元数据 | `GET /ontology/object-types`、`link-types`、`metadata`、`lookup` 等 |
| 数据绑定 | `POST /api/sdk/v1/ontology/entity-bindings` |
| 规则 | `POST /api/sdk/v1/rules/evaluate` |
| Action | `POST /action`、`action/dry-run`、`action/preflight`、`action/resume` |
| 审批与执行 | `GET /approvals`、批准/驳回、`GET /executions`、执行回滚 |
| 知识 | `POST /knowledge/retrieve`、`knowledge/documents` |
| 反事实 | `POST /api/sdk/v1/counterfactual/analyze` |
| 搜索 | `GET /api/sdk/v1/search` |

### 10.3 参考判断

Open API 适合业务系统集成和自动化程序调用；OMCP 适合 Agent 工具发现与调用；OSDK 适合类型安全开发。三者是互补关系。

---

## 11. Action：从本体查询走向业务行动

![DTOntology Action 生命周期](../diagrams/dtontology/03-Action闭环.png)

DTOntology OpenAPI 已展示以下 Action 生命周期接口：

1. **Preflight**：检查前置规则和约束。
2. **Dry-run**：预演动作，评估将发生的变化。
3. **Execute**：执行 Action。
4. **Resume**：恢复已有执行。
5. **Approvals**：审批列表、批准和驳回。
6. **Executions**：查询执行记录。
7. **Rollback**：回滚执行。

### 对运维场景的意义

运维本体如果只提供 CMDB 查询，价值主要在信息聚合；将 Action 纳入后，才可以支撑：

- 服务重启。
- 版本回滚。
- 告警认领与关闭。
- 工单创建和流转。
- 变更审批关联。
- 排障证据归档。

但接口存在不代表生产可靠性已经得到证明。仍需验证外部系统写回、事务边界、超时补偿、重复执行和回滚语义。

---

## 12. 安全与治理

### 12.1 平台文档中的安全机制

- 用户、角色和权限组。
- 数据行级和列级权限。
- Bearer Token / JWT 身份认证。
- 问数与数据查询仅执行 SELECT。
- SQL 参数通过模板变量替换，降低注入风险。
- AIP Agent 执行日志可追溯。
- AI 提案需要人工审核。
- 本体变更通过版本管理追溯。
- 禁止通过 API 直接删除底层数据和表。
- 文档声明外部 MCP/REST 调用也无法绕过安全治理网关。

### 12.2 需要实测的内容

正式选型或参考实现时，应验证：

- 不同角色是否得到正确的行列级数据。
- Token 绑定主题域后是否无法跨域访问。
- MCP 与 REST 是否得到一致权限结果。
- SQL 注入和只读约束是否真正生效。
- Action 是否可以绕过预检或审批。
- 执行记录是否包含操作者、参数、版本、结果和 Trace。

---

## 13. 实战案例：家居零售销售智能体

DTOntology 用户文档提供了从建模到外部 Agent 的完整案例。

### 13.1 建设过程

1. 创建“家居零售销售分析”主题域。
2. 注册产品维度表和零售业绩宽表。
3. 使用 AI 建模抽取 6 个业务实体和 15 个术语。
4. 建立产品、门店、零售订单、客户、导购员和促销活动等实体。
5. 定义 GMV、客单价、退货率、首单率、坪效和人效等术语与指标。
6. 创建绑定主题域的 Token。
7. 在外部 Agent 平台配置 MCP 端点与 Bearer Token。
8. 外部 Agent 按任务调用本体、SQL、知识和推理工具。

### 13.2 典型调用路径

| 业务问题 | 调用路径 |
|---|---|
| 查询 GMV、退货率和排名 | `ontology_lookup → generate_sql → execute_sql` |
| 分析爆款产品 | `retrieve_knowledge → generate_sql → execute_sql` |
| 同比增长分析 | 多次 SQL 查询后由外部 Agent 对比 |
| 折扣变化对 GMV 的影响 | `analyze_counterfactual` |
| 业绩下滑与促销建议 | `generate_sql → reason_with_knowledge` |

### 13.3 案例说明的架构分工

- DTOntology：提供本体、数据、知识、图谱和推理能力。
- 外部 Agent 平台：负责角色、规划、工具选择、任务组织和最终回答。
- 业务数据库：继续作为实际事实来源。

这与我们“本体 + 运维 Skill + 受控 Action + Agent”的目标架构具有较强可参考性。

---

## 14. 其他业界平台的补充参考

本报告以 DTOntology 为主，其他平台仅用于补充判断其设计所处的行业位置。

| 参考平台 | 可补充借鉴的能力 | 与 DTOntology 调研的关系 |
|---|---|---|
| Palantir Foundry | 业务操作本体、Interface、Action、Function、动态权限、流程与写回 | 用于对照业务操作本体的完整闭环 |
| TQ Data Foundation | RDF/OWL/SKOS/SHACL、审核、版本、约束和血缘 | 用于补充标准语义与知识治理视角 |
| Stardog | 虚拟图、数据联邦、SPARQL、GraphQL、推理和图探索 | 用于补充虚拟化和复杂图查询视角 |
| Graphwise PoolParty/GraphDB | SKOS、多语言词表、文本挖掘、GraphRAG、GraphDB MCP | 用于补充术语管理与 GraphRAG 视角 |

### 综合判断

- DTOntology 与 Palantir 的业务操作本体理念更接近，但不能据此认定两者功能完全对等。
- DTOntology 当前文档主要呈现自有对象模型、OKF、OSDK、OMCP 和 OpenAPI，不能据此推断其支持 RDF/OWL/SHACL/SPARQL。
- 对运维平台而言，W3C 标准、业务 Action、虚拟化和 GraphRAG 是否需要引入，应由实际场景决定，而不是追求功能全覆盖。

---

## 15. 对运维本体平台的适配分析

![DTOntology 能力到运维场景的映射](../diagrams/dtontology/04-运维映射.png)

### 15.1 概念映射

| DTOntology 能力 | 运维平台中的对应设计 |
|---|---|
| 主题域 | 运维业务域或某一产品线本体域 |
| 模型 | Service、Application、Alert、Change、Ticket、Cluster |
| 维度 | 环境、地域、等级、Owner、状态 |
| 指标 | 可用性、错误率、延迟、MTTR、变更失败率 |
| 术语 | 核心服务、生产事故、重大变更 |
| 关系 | 部署于、依赖、负责、影响、关联 |
| 业务实体 | 聚合应用主数据、运行状态、告警和变更 |
| 规则 | 生产变更必须审批、核心服务必须有 Owner |
| Function | 影响分析、根因候选计算、SLO 计算 |
| Action | 重启、回滚、工单创建、告警认领 |
| 版本 | 运维语义、指标和动作定义的版本与回滚 |

### 15.2 推荐优先复用的能力

1. 对象查询与统一 ID 解析。
2. 关系遍历与多跳影响分析。
3. 证据检索和排障上下文包。
4. 规则预检与受控 Action。
5. 版本、权限和审计。
6. AI 候选知识与人工审核。

时空分析、OSINT、复杂反事实等能力不是运维第一阶段的重点，可在后续按场景评估。

---

## 16. 建设建议与 PoC 路线

### P0：可查询、可治理

- 建设 Service、Application、Alert、Change、Ticket、Team 等核心对象。
- 建立部署于、依赖、负责、影响和关联关系。
- 接入 CMDB、监控、变更和工单数据。
- 提供对象查询、关系遍历和排障上下文包。
- 提供 REST、Python SDK 和只读 MCP。
- 建立版本、权限、审计和测试集。

### P1：可推理、可执行

- 增加影响分析、规则校验和只读诊断 Function。
- 选择一个低风险 Action，打通预检、Dry-run、审批、执行和回滚。
- 打通 Skill 与本体，保留现有排障方法资产。
- 将执行结果与证据写回。

### P2：持续演进

- 从代码、SQL、Runbook 和故障复盘中发现候选知识。
- 建立提案审核和发布流程。
- 从失败轨迹识别知识、工具和规划问题。
- 建立本体、Skill、Action 与端到端任务的分层评测。

### 推荐 PoC

```text
生产告警
  → 关联服务与应用
  → 查询依赖、Owner 和运行环境
  → 关联最近变更与历史工单
  → 生成带证据的候选根因
  → 人工确认
  → 执行一个可回滚的低风险 Action
  → 结果与证据写回
```

---

## 17. 待验证事项与风险

| 事项 | 当前状态 | 建议验证方式 |
|---|---|---|
| MCP 工具实际开放范围 | 文档存在 78/28 两种口径 | 使用测试 Token 调用 `tools/list` |
| 本体评测与运营 | 首页显示待开放 | 确认版本计划，并先自建评测集 |
| 查询工作流可靠性 | 部分为 Prompt 级约束 | 用复杂问数与失败修复任务测试 |
| Action 生产可靠性 | 接口已展示，事务细节未知 | 测试超时、重复执行、恢复、回滚与补偿 |
| 行列权限与跨域隔离 | 文档有安全声明 | 做越权、跨域和协议一致性测试 |
| 性能与 SLA | 公开文档不足 | 进行多跳、并发、数据时效和容量测试 |
| 标准语义兼容 | 未确认 RDF/OWL/SHACL/SPARQL | 根据是否涉及外部标准互操作再评估 |
| 私有化部署与成本 | 文档未覆盖完整规格 | 获取部署架构、资源需求与授权报价 |

---

## 18. 最终结论

DTOntology 的主要参考价值可以概括为四点：

1. **完整业务模型**：对象、关系、指标、术语、规则、函数和 Action 共同构成本体。
2. **多路径知识生产**：手动、逆向、AI 和 OKF 结合，AI 提案经过人工审核。
3. **多协议服务化**：OSDK、OMCP、Open API 共享统一本体能力和安全治理。
4. **从查询到行动**：Action 预检、预演、审批、执行、恢复和回滚构成业务闭环。

对我们的落地建议是：

> 以 DTOntology 的“对象模型 + 多协议开放 + 受控 Action”作为主要参考，以 Palantir 的业务操作闭环和其他平台的标准治理、虚拟化、GraphRAG 作为补充；先跑通一个运维排障闭环，再逐步扩大本体范围。

---

## 19. 主要参考资料

### DTOntology 主资料

- 平台首页：https://dtontology.antdigital.com/
- 用户文档：https://dtontology.antdigital.com/user-guide
- MCP 服务文档：https://dtontology.antdigital.com/mcp-docs
- OpenAPI 3.0.3：https://dtontology.antdigital.com/api/docs
- Swagger UI：https://dtontology.antdigital.com/docs

### 其他业界参考

- Palantir Foundry Ontology：https://www.palantir.com/docs/foundry/ontology/overview
- Palantir Ontology SDK：https://www.palantir.com/docs/foundry/ontology-sdk/overview
- Palantir Ontology MCP：https://www.palantir.com/docs/foundry/ontology-mcp/overview
- TopQuadrant Integration Points：https://docs.topquadrant.com/latest/edg_integration_points/index.html
- TopQuadrant MCP Server：https://docs.topquadrant.com/latest/mcp_server/index.html
- Stardog Product：https://www.stardog.com/product/
- Stardog HTTP API：https://cooper.stardog.com/docs/developing/http-api-reference
- Graphwise 文档：https://help.graphwise.ai/

> 本报告反映 2026-11-30 登录后所见 DTOntology 页面和文档，并结合截至 2026-12-02 的其他平台官方资料。实际功能、接口和工具范围可能随版本、租户和权限变化，应以当前环境和 PoC 测试为准。
