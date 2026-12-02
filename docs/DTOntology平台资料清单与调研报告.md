# DTOntology 平台资料清单与调研报告

> 调研对象：https://dtontology.antdigital.com/  
> 调研时间：2026-11-30  
> 调研方式：登录后的只读浏览与文档提取；未创建 Token、未生成或下载 SDK、未修改平台数据。  
> 文档目的：说明从该平台链接能够获取哪些本体平台相关资料，并整理已确认的功能、开放接口、案例和待验证事项。

---

## 一、结论摘要

登录 DTOntology 后，目前能够获取的资料不只是产品介绍，还包括：

1. **平台定位与整体架构**：本体在企业业务、数据、AI Agent 之间的位置。
2. **完整用户文档**：覆盖本体建模、AI 建模、智能体接入、时空推理、事理图谱、反事实因果推断、OSDK、数据源、安全和实战案例。
3. **MCP 接入文档**：服务地址、认证方式、客户端配置、Curl 示例、进度通知和工具参考。
4. **OpenAPI 3.0.3 机器可读接口规范**：当前文档列出 28 个 API 路径。
5. **Swagger UI**：可交互浏览 REST API。
6. **OSDK 生成说明**：支持 TypeScript、Python、Java，按主题域生成 SDK。
7. **业务实战案例**：家居零售销售分析智能体的完整接入过程。
8. **安全和权限说明**：SQL 只读、行列权限、Token、版本、审核与执行追踪。
9. **平台当前边界**：本体评测、本体运营显示待开放；自定义 Agent 编排不是当前产品重点。

总体判断：**DTOntology 已不仅是“本体建模工具”，而是具备数据连接、语义建模、对象查询、知识检索、规则、Action 和多协议开放能力的本体服务平台。**

---

## 二、可获取资料的入口清单

| 入口 | 地址/位置 | 能获取的内容 | 资料形态 |
|---|---|---|---|
| 平台首页 | `/` | 平台定位、三层架构、核心模型、功能入口、模块开放状态 | 产品架构与功能导航 |
| 用户文档 | `/user-guide` | 平台概览、建模、AI 建模、Agent 接入、推理、OSDK、数据源、安全、案例 | 分章节使用指南 |
| MCP 服务文档 | `/mcp-docs` | MCP 端点、Token 配置、客户端 JSON、工具参考、Curl、进度通知 | 接入文档与配置生成器 |
| OpenAPI 规范 | `/api/docs` | REST API 的路径、方法、摘要、请求与响应模型 | OpenAPI 3.0.3 JSON |
| Swagger UI | `/docs` | REST API 交互式浏览和测试入口 | 可视化接口文档 |
| OSDK / 开放中心 | 平台内 OSDK 页面 | SDK 语言选择、主题域选择、访问令牌、SDK 生成说明 | SDK 生成与凭证管理 |
| 数据管理 | 平台功能模块 | 数据源、元数据、数据集、物理表与业务模型映射 | 实际数据资产与配置 |
| 本体建模 | 平台功能模块 | 主题域、对象、属性、关系、指标、术语、版本等 | 实际本体资产 |
| 推理与分析模块 | 时空推理、问数等入口 | 图探索、时空分析、反事实分析等实际交互能力 | 功能页面与分析结果 |

### 可直接保存或后续导出的资料

- 用户文档内容。
- OpenAPI JSON 规范。
- MCP 客户端 `mcp.json` 配置。
- MCP 工具名称与参数说明。
- OSDK 使用说明。
- 在具备权限并主动操作后，可生成 TypeScript / Python / Java SDK ZIP。
- 在实际主题域中，可进一步获得本体对象、关系、指标、术语、版本和数据源映射等业务资产。

---

## 三、用户文档目录及可回答的问题

| 文档章节 | 主要内容 | 能回答的调研问题 |
|---|---|---|
| 平台概览 | 平台定位、四层架构、核心能力、快速开始 | 平台是什么，覆盖哪些环节 |
| 本体建模 | 正向、逆向、AI、OKF 导入，核心对象模型，版本管理 | 本体怎么建、如何与物理数据关联 |
| AI 本体建模 | 文档抽取、Agent 模式、置信度、提案审核 | AI 如何辅助建模，人工审核在哪里 |
| 智能体赋能 | MCP/OpenAPI、能力清单、认证、主题域、调用示例 | 本体怎样向外部 Agent 提供服务 |
| 时空推理 | 地图、3D 图谱、时间轴、关联探索、AI 沙盘、OSINT | 如何开展时空与多跳关联分析 |
| 事理图谱 | 事件节点、因果/顺承/条件/阻碍关系、三种图谱形态 | 如何表达事件演化和因果传导 |
| 反事实因果推断 | NL2SQL、Ontology-RAG、三类反事实推断方法 | 如何回答“如果……会怎样” |
| OSDK | TS/Python/Java SDK 生成、运行时与元数据包、查询示例 | 如何把本体能力集成到代码中 |
| 数据源管理 | 数据源注册、元数据同步、数据集 | 支持哪些数据源，如何同步 Schema |
| 系统设置 | LLM 配置、用户、角色、权限组 | 模型和 IAM 如何配置 |
| 安全规范 | SQL 只读、参数替换、审计、行列权限、版本追溯 | 外部调用是否受安全治理约束 |
| 家居零售案例 | 从建域、建模到外部 Agent 接入和典型问题 | 如何完成一个端到端业务场景 |

---

## 四、已确认的平台功能

### 4.1 本体模型

首页将本体模型描述为：

> 实体 + 属性 + 业务关系 + 函数 + 行动定义 + 规则与约束

用户文档进一步给出以下概念：

| 概念 | 作用 | 示例 |
|---|---|---|
| 主题域 Domain | 按业务领域组织本体 | 销售、运维、供应链 |
| 模型 Model | 业务对象，对应物理表或逻辑视图 | 客户、订单、商品 |
| 维度 Dimension | 描述性属性字段 | 客户名称、区域、订单日期 |
| 指标 Metric | 可计算的量化值，支持聚合表达式 | GMV、订单数量 |
| 术语 Term | 标准化业务词汇 | GMV、客单价 |
| 关系 Link Type | 模型之间的业务关联 | 客户 → 订单，1:N |
| 业务实体 Biz Entity | 多个模型的上层业务抽象 | 客户主数据 + 客户行为 |
| 数据集 Dataset | 数据层与业务层之间的桥梁 | 一组相关物理表 |
| 版本 Version | 管理本体变更、差异与回滚 | 本体 v1、v2 |

### 4.2 四种建模与导入方式

1. **正向建模**：手动创建实体、属性、关系，适合精确控制。
2. **逆向建模**：从数据库表结构生成模型、维度和指标；再将数据集映射为业务实体。
3. **AI 建模**：从文本或业务文档中抽取实体、属性和关系。
4. **OKF 导入**：批量导入已有本体定义，支持本体资产迁移。

### 4.3 AI 建模细节

- 支持文本输入和文件上传。
- 文件类型：PDF、DOCX、XLSX、MD、TXT。
- 单文件 30MB，整批 100MB。
- 支持语雀在线文档链接。
- 可使用企业术语库和已有本体减少重复与命名漂移。
- 可按业务流程、组织角色、制度规则等场景调整抽取侧重。
- Agent 模式使用 QueryEngine 多轮工具调用，并包含自评估修正。
- 抽取结果以提案形式展示，带 high / medium / low 置信度。
- 支持按置信度和类型筛选，批量采纳或忽略。
- 只有审核采纳后才写入正式本体。

**边界**：文档明确说明，AI 建模不自动生成 Rule、Action、Term、AIP Function 或数据集，这些需要使用对应管理页面或 OKF 导入。

### 4.4 数据源支持

已上线：

- MySQL
- PostgreSQL
- GaussDB
- HybirdDB
- SQL Server
- ClickHouse

规划中：

- Hive、Kyuubi、Oracle、Phoenix、MongoDB、Elasticsearch、Presto、Trino 等。

数据接入过程为：注册数据源 → 测试连接 → 同步元数据 → 扫描表和列 → 生成本体模型 → 建立数据集和业务实体映射。

### 4.5 查询与知识增强

- 对象实例查询。
- 指标聚合查询。
- 关系遍历和图谱探索。
- NL2SQL。
- SQL 生成、审查、执行和结果验证。
- Ontology-RAG：向量检索与图谱检索结合。
- QueryEngine 多轮 Tool-use。
- 复杂问题拆解、歧义检测与消歧。
- SQL 执行失败后的修复循环。

文档同时说明，部分工作流属于 **Prompt 级指令约束**，不是代码级硬强制。因此，复杂查询准确率、修复成功率和权限边界仍需要 PoC 验证。

### 4.6 时空推理

- MapLibre GL 地理空间地图，可切换 3D 地物。
- 3D 实体关系图谱。
- 时间轴筛选与事件回放。
- 关联探索最多 5 跳。
- 关联路径可保存为调查图层。
- AI 沙盘按场景参数计算假设结果。
- 支持快照与导出。
- 集成 OSINT 互联网检索、情报摘要和调查笔记。

### 4.7 事理图谱

事理图谱以事件为节点，以逻辑关系为边，补充传统知识图谱对动态演化表达的不足。

关系类型包括：

- 因果
- 顺承
- 条件
- 阻碍

三种形态：

1. **因果链**：适用于风险分析、故障排查。
2. **演化树**：适用于条件分叉和 What-If 分析。
3. **跨域网络**：适用于跨领域影响传播与战略预警。

### 4.8 反事实因果推断

反事实分析支持三种方法：

| 方法 | 做法 | 适用情况 |
|---|---|---|
| `sql_modification` | 改写 SQL 条件并重新查询 | 假设能转成 SQL 条件 |
| `llm_estimation` | LLM 估算指标变化 | 无法直接改写 SQL |
| `ontology_reasoning` | 沿本体因果链推导影响 | 多跳因果传导 |

结果通过因果图展示传导方向和影响量级，并可通过 API 与 MCP 对外调用。该模块仅执行 SELECT 查询，不修改数据。

---

## 五、本体如何对外提供服务

DTOntology 首页和文档明确了三种主要方式：**OSDK、OMCP、Open API**。

### 5.1 OSDK

- 支持 TypeScript、Python、Java。
- 按主题域生成 SDK ZIP。
- SDK 由两层组成：
  1. 固定 Client 运行时：HTTP 调用、关系遍历、图探索等。
  2. 本域元数据包：由当前主题域生成的类型常量与接口。
- 初始化参数：`baseUrl`、`ontologyId`、`token`。
- 支持对象 Filter 查询、聚合、关系遍历、图探索和 MCP 能力集成。
- Filter 包括 `$eq`、`$ne`、`$gt`、`$gte`、`$lt`、`$lte`、`$in`、`$contains`，文档说明不支持 `$like`。

### 5.2 OMCP

| 项目 | 内容 |
|---|---|
| 端点 | `POST /api/mcp` |
| 协议 | MCP Streamable HTTP |
| 消息格式 | JSON-RPC 2.0 over HTTP |
| 状态模式 | Stateless |
| 认证 | `Authorization: Bearer <token>` |
| 工具文档 | `/mcp-docs` |
| 主题域 | Token 绑定，或调用参数提供 `domain_id` |
| 进度反馈 | `ask`、`generate_sql` 支持 MCP progress notification 与 SSE 过程事件 |

核心能力映射：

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
| 构建与发布 | 本体构建、提案审核、版本、Release、逆向建模、OKF 导入等工具 |

**工具数量口径需注意**：

- `/mcp-docs` 当前工具参考页列出 **78 个工具名称**，覆盖读取、构建、管理、规则、Action 等较完整范围。
- 家居零售案例章节写的是“自动发现 **28 个 MCP 工具**”。

两者可能分别对应完整工具清单与核心/旧版工具清单，也可能随版本或权限变化。**实际接入时应以当前 Token 调用的 `tools/list` 返回为准，不应直接把 78 个工具都视为已开放、可用或适合暴露给 Agent。**

### 5.3 Open API

| 项目 | 内容 |
|---|---|
| 规范 | OpenAPI 3.0.3 |
| 机器可读地址 | `/api/docs` |
| Swagger UI | `/docs` |
| 文档标题 | DTOntology SDK API |
| 认证 | Bearer Token |
| 主题域 | Token 绑定，或 `x-ontosafesql-ontology-id` 请求头 |
| 当前路径数 | 28 |

#### 28 个 API 路径分组

**问数与 SQL**

```text
POST /api/sdk/v1/ask
POST /api/sdk/v1/ask-stream
POST /api/sdk/v1/generate-sql-flash
```

**对象、指标与关系**

```text
POST /api/sdk/v1/objects/query
POST /api/sdk/v1/objects/metrics
POST /api/sdk/v1/objects/traverse
POST /api/sdk/v1/graph
```

**Action 生命周期**

```text
POST /api/sdk/v1/action
POST /api/sdk/v1/action/dry-run
POST /api/sdk/v1/action/preflight
POST /api/sdk/v1/action/resume
```

**规则、审批与执行**

```text
POST /api/sdk/v1/rules/evaluate
GET  /api/sdk/v1/approvals
POST /api/sdk/v1/approvals/{id}/approve
POST /api/sdk/v1/approvals/{id}/reject
GET  /api/sdk/v1/executions
POST /api/sdk/v1/executions/{id}/rollback
```

**本体元数据与数据绑定**

```text
GET  /api/sdk/v1/ontology/object-types
GET  /api/sdk/v1/ontology/actions
GET  /api/sdk/v1/ontology/link-types
GET  /api/sdk/v1/ontology/shared-property-types
GET  /api/sdk/v1/ontology/metadata
GET  /api/sdk/v1/ontology/lookup
POST /api/sdk/v1/ontology/entity-bindings
```

**知识、反事实与搜索**

```text
POST /api/sdk/v1/knowledge/retrieve
POST /api/sdk/v1/knowledge/documents
POST /api/sdk/v1/counterfactual/analyze
GET  /api/sdk/v1/search
```

### 5.4 Action 闭环已具备的接口要素

从 OpenAPI 可以确认以下接口能力：

- `preflight`：执行前检查前置规则。
- `dry-run`：预演动作。
- `execute`：执行 Action。
- `resume`：恢复已有执行。
- `approvals`：审批列表、批准、驳回。
- `executions`：执行记录。
- `rollback`：执行回滚。

这说明平台在接口层面已经覆盖“校验—预演—审批—执行—恢复—回滚—追踪”的关键环节。其实际可靠性、事务边界和外部系统写回方式仍需结合具体 Action 做测试。

---

## 六、治理与安全资料

平台文档明确描述：

- 用户、角色、权限组管理。
- 数据行级、列级权限。
- Bearer Token / JWT 身份认证。
- 问数和数据查询仅执行 SELECT。
- SQL 参数使用模板变量替换，防止 SQL 注入。
- AIP Agent 执行日志写入执行步骤记录，可追溯。
- 本体版本快照、差异和回滚。
- AI 提案必须人工审核后才成为正式本体。
- 禁止通过 API 直接删除底层数据和表。
- 文档声明 MCP / REST 外部调用也无法绕过安全治理网关。

**调研判断**：这些说明适合作为平台设计参考，但“无法绕过”“防止注入”等属于产品文档声明，正式选型时仍需通过越权、注入、行列权限和 Action 审批测试验证。

---

## 七、实战案例能获取什么

用户文档提供“某家居零售销售智能体”案例，覆盖完整链路：

1. 创建销售分析主题域。
2. 注册产品维度表和零售业绩宽表。
3. 使用 AI 建模抽取 6 个业务实体和 15 个术语。
4. 建立产品、门店、订单、客户、导购员、促销活动等实体。
5. 定义 GMV、客单价、退货率、首单率、坪效、人效等指标和术语。
6. 创建绑定主题域的 Token。
7. 在外部 Agent 平台配置 MCP 端点与 Bearer Token。
8. 外部 Agent 按任务调用本体、SQL、知识、图谱和反事实工具。

案例给出的典型调用路径：

| 业务问题 | 调用路径 |
|---|---|
| 查询 GMV、退货率和渠道排名 | `ontology_lookup → generate_sql → execute_sql` |
| 分析爆款产品 | `retrieve_knowledge → generate_sql → execute_sql` |
| 同比增长分析 | 多次 SQL 查询后由外部 Agent 对比 |
| 折扣变化对 GMV 的影响 | `analyze_counterfactual` |
| 业绩下滑与促销建议 | `generate_sql → reason_with_knowledge` |

**关键架构结论**：DTOntology 当前主要充当外部 Agent 的本体、数据、知识和推理服务提供方；最终 Agent 的角色、任务规划和回答组织由外部 Agent 平台完成。

---

## 八、平台当前边界与待验证事项

### 已明确的产品边界

- 首页显示“本体评测”待开放。
- 首页显示“本体运营”待开放。
- 不以内置自定义 Agent 管理/编排 Studio 为当前重点。
- 部分数据源仍属规划中。
- AI 建模不自动生成所有类型的本体资产。

### 文档之间需要核实的口径

1. MCP 工具参考页列出 78 个工具名称，实战案例写 28 个工具。
2. 智能体赋能章节对 Action、Execution、Approval 的公开介绍较谨慎，但 `/mcp-docs` 和 OpenAPI 已展示相关接口。
3. 部分 QueryEngine 工作流为 Prompt 级约束，不应直接等同于确定性的代码工作流。

### 目前无法仅从文档确定的内容

- 生产环境 SLA、并发、吞吐和查询延迟。
- 大规模本体与多跳查询的性能上限。
- 私有化部署架构、资源需求与高可用方案。
- 具体版本、租户和 Token 对每个 MCP 工具的实际权限。
- Action 与外部系统之间的事务、一致性和补偿机制。
- 本体评测和运营模块的开放时间。
- 产品价格和授权模式。
- 平台是否提供完整事件订阅/Webhook，以及其接口形式。
- 是否支持标准 RDF/OWL/SHACL/SPARQL；当前文档主要呈现自有对象模型、OKF、OSDK、MCP 和 OpenAPI，不能据此推断其支持这些 W3C 标准。

---

## 九、对我们本体平台建设的参考价值

### 值得直接借鉴

1. **完整对象模型**：不只建实体关系，还包括指标、术语、规则、函数和 Action。
2. **三种建模路径**：手动、数据库逆向、文档 AI 抽取，再加 OKF 批量迁移。
3. **AI 提案审核**：AI 只生成候选，人审核后发布。
4. **统一开放内核**：OSDK、MCP、OpenAPI 共享 Token、主题域和安全治理。
5. **Action 生命周期**：预检、Dry-run、审批、执行、恢复、回滚、追踪。
6. **业务实体抽象**：将多个物理模型组合成面向业务的统一对象。
7. **Ontology-RAG**：结合向量检索和图谱关系，而非只做文档向量检索。
8. **外部 Agent 解耦**：本体平台提供能力，Agent 平台负责规划和任务执行。

### 我们需要补齐或提前设计

- 本体评测和持续回归机制。
- 运维对象跨系统统一 ID 与证据溯源。
- 本体变更的影响分析。
- 面向 Agent 的最小必要上下文包。
- 高风险运维 Action 的人工审批与补偿。
- 查询、动作、知识和 Skill 的分层评测。
- 明确的性能、可用性与数据时效指标。

---

## 十、建议形成的下一步调研材料包

为了将本次资料调研转为可实施的方案，建议下一步准备：

1. **DTOntology 功能矩阵**：已上线、待开放、规划中、待验证。
2. **接口清单**：OpenAPI 28 路径 + 当前 Token 实测的 MCP `tools/list`。
3. **对象模型映射表**：DTOntology 概念与我们的运维对象、关系、指标、Action 的对应关系。
4. **一个运维 PoC**：告警 → 服务 → 依赖 → 最近变更 → 工单 → 受控动作。
5. **安全测试集**：越权、行列权限、SQL 注入、只读约束、Action 审批和回滚。
6. **能力测试集**：实体识别、关系遍历、多跳分析、NL2SQL、知识引用和反事实推理。

---

## 十一、资料来源

- DTOntology 首页：https://dtontology.antdigital.com/
- 用户文档：https://dtontology.antdigital.com/user-guide
- MCP 服务文档：https://dtontology.antdigital.com/mcp-docs
- OpenAPI 3.0.3：https://dtontology.antdigital.com/api/docs
- Swagger UI：https://dtontology.antdigital.com/docs

> 本报告反映 2026-11-30 登录后所见文档和页面内容。平台功能、工具数量和接口可能随版本、租户及权限变化，正式使用应以实际环境和 `tools/list`、OpenAPI 当前版本为准。
