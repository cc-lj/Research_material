# DTOntology 平台调研补充（登录后只读调研）

调研时间：2026-11-30  
信息来源：DTOntology 登录后首页、用户文档、MCP 服务文档与 OpenAPI 3.0.3 文档。

## 1. 平台定位

DTOntology 官方文档将其定义为“企业级本体建模与安全语义查询平台”，对齐 Palantir Foundry 本体理念，面向中文业务场景，覆盖数据接入、语义建模、Agent 接入、SDK 与问数。

首页将本体模型定义为：

> 实体 + 属性 + 业务关系 + 函数 + 行动定义 + 规则与约束

平台通过 **OSDK、OMCP、Open API** 向分析与决策系统、AI/Agent 平台、业务应用与工作流提供能力。

## 2. 已确认核心功能

### 本体与数据建模

- 三种建模方式：正向手动建模、数据库表结构逆向建模、文档 AI 建模。
- 支持 OKF 文件批量导入。
- 核心概念：主题域、模型、维度、指标、术语、关系类型、业务实体、数据集、版本。
- 业务实体可作为多个模型的上层业务抽象。
- 版本管理：创建快照、版本差异、历史回滚。

### AI 本体建模

- 输入：文本、PDF、DOCX、XLSX、MD、TXT、语雀链接。
- 支持企业术语库、参考已有本体、分析场景选择。
- Agent 模式使用 QueryEngine 多轮工具调用，并包含自评估修正。
- 抽取对象类型：业务对象、业务活动、独立属性。
- 关系类型：ER 关联、时序关系、依赖关系。
- 抽取结果形成带置信度的提案，经人工采纳后写入正式本体。
- 文档明确指出：AI 建模不自动生成 Rule、Action、Term、AIP Function 或数据集，这些由对应管理页面或 OKF 导入。

### 数据源与查询

已上线数据源：MySQL、PostgreSQL、GaussDB、HybirdDB、SQL Server、ClickHouse。  
Hive、Kyuubi、Oracle、Phoenix、MongoDB、ES、Presto、Trino 等仍属规划中。

查询能力包括：

- 对象查询、指标聚合、关系遍历、图探索。
- NL2SQL、SQL 生成与执行。
- Ontology-RAG、向量 + 图谱检索。
- QueryEngine 多轮 Tool-use。
- 问数过程包含问题拆解、歧义消解、SQL 生成、审查、执行和结果验证。

### 推理与分析

- 时空推理：地图、3D 实体图谱、时间轴、关联探索、AI 沙盘、OSINT。
- 关联探索支持最多 5 跳。
- 事理图谱：以事件为节点，以因果、顺承、条件、阻碍等逻辑关系为边。
- 反事实因果推断：SQL 改写、LLM 估算、本体因果链推理三种方法。
- 反事实模块只执行 SELECT，不修改数据。

### 治理与安全

- 用户、角色、权限组。
- 数据行级、列级权限。
- API Bearer Token 认证。
- 本体版本管理与 AI 提案人工审核。
- SQL 仅 SELECT、模板变量替换、防 SQL 注入。
- AIP Agent 执行日志可追溯。
- 官方文档声明 MCP/REST 外部接入同样受安全治理网关约束。

### 当前边界

- 首页显示“本体评测”“本体运营”待开放。
- 智能体赋能文档明确：平台内暂不提供一个完整的自定义 Agent 管理/编排 Studio，主要作为 MCP Server/OpenAPI 提供方，由外部 Agent 平台构建智能体。
- 产品文档中的部分“工作流”属于 Prompt 级约束，并非代码级硬强制，需要在 PoC 中验证可靠性。

## 3. 对外开放方式

### OMCP

- 端点：`POST /api/mcp`
- 协议：MCP Streamable HTTP，JSON-RPC 2.0 over HTTP，stateless。
- 认证：`Authorization: Bearer <token>`。
- 工具文档：`/mcp-docs`。
- Token 可绑定主题域；未绑定时需通过参数提供 `domain_id`。
- `ask` 与 `generate_sql` 支持 MCP `notifications/progress` 进度通知，使用 SSE 返回过程事件。

已展示的工具覆盖：

- 对象与数据：`query_objects`、`query_object_metrics`、`traverse_objects`、`query_graph`。
- SQL：`generate_sql`、`generate_sql_flash`、`execute_sql`。
- 本体：`ontology_lookup`、`search_ontology`。
- 知识：`retrieve_knowledge`、`reason_with_knowledge`。
- 推理：`ask`、`analyze_counterfactual`。
- 规则：`search_rules`、`evaluate_rules`、`test_ontology_rules`、`manage_ontology_rules`。
- Action：`list_actions`、`evaluate_action_constraints`、`execute_action`、`resume_action`。
- 治理：`manage_approvals`、`manage_executions`。
- 建模与版本：实体、属性、关系、术语、版本、发布、逆向建模、OKF 导入等工具。

### Open API

- OpenAPI 3.0.3：`/api/docs`
- Swagger UI：`/docs`
- 文档标题：DTOntology SDK API。
- 认证：Bearer Token。
- 主题域：Token 绑定，或通过 `x-ontosafesql-ontology-id` 请求头指定。

OpenAPI 当前列出 28 个路径，主要包括：

| 类别 | 代表接口 |
|---|---|
| 问数 | `POST /api/sdk/v1/ask`、`POST /api/sdk/v1/ask-stream` |
| 对象与指标 | `POST /api/sdk/v1/objects/query`、`POST /api/sdk/v1/objects/metrics` |
| 关系与图 | `POST /api/sdk/v1/objects/traverse`、`POST /api/sdk/v1/graph` |
| 本体元数据 | `GET /api/sdk/v1/ontology/metadata`、`object-types`、`link-types`、`lookup` |
| Action | `POST /api/sdk/v1/action`、`action/dry-run`、`action/preflight`、`action/resume` |
| 审批与执行 | `GET /api/sdk/v1/approvals`、批准/驳回、执行记录、执行回滚 |
| 规则 | `POST /api/sdk/v1/rules/evaluate` |
| 知识 | `POST /api/sdk/v1/knowledge/retrieve`、文档上传 |
| 推理 | `POST /api/sdk/v1/counterfactual/analyze` |
| 搜索 | `GET /api/sdk/v1/search` |

### OSDK

- 支持 TypeScript、Python、Java。
- 从主题域本体定义生成 SDK ZIP。
- SDK 分为固定 client 运行时和本域 domain 元数据包。
- 支持 Filter 查询、对象聚合、关系遍历、图谱探索和 MCP 能力集成。
- 客户端通过 `baseUrl`、`ontologyId`、`token` 初始化。

## 4. 对原调研结论的修正

原先公开首页只能确认“企业 AI 本体建模与推理平台”，功能和接口标记为待确认。登录后文档已明确：

1. DTOntology 不只是建模和查询，也包含规则、Action、审批、执行记录和回滚接口。
2. 对外服务明确为 OSDK + OMCP + Open API，三者共享 Bearer Token 和主题域上下文。
3. 本体评测、本体运营仍显示待开放，不应写成已完整提供。
4. 自定义 Agent 编排不是平台当前重点；平台更偏向外部 Agent 的本体能力提供方。
5. AI 抽取采用“提案 + 置信度 + 人工审核”，与蚂蚁集团 AntOntology 公开技术议题思路一致，但仍不能把两个产品规格混写。

## 5. 对我们平台的直接启示

- 把对象、关系、指标、规则、函数、Action 都纳入一等模型。
- 管理面与运行面分离；MCP 与 REST 共用权限、安全和审计内核。
- Token 应支持主题域绑定和最小权限范围。
- Action 需要 dry-run、preflight、审批、恢复、执行记录和回滚。
- AI 建模只产出候选提案，人工审核后发布。
- 本体评测应尽早补齐，而不是等全域建模完成后再验证。
- 运维场景可优先复用对象查询、关系遍历、知识检索、规则求值与受控 Action。
