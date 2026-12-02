# DTOntology 官方用户文档摘要

> **原文入口**：https://dtontology.antdigital.com/user-guide  
> **整理方式**：登录后只读阅读与归纳，非原文逐字复制。  
> **整理日期**：2026-12-02  
> **原文结构**：概览、核心功能、运维管理、实战案例四组，共 12 个章节。  
> **注意**：平台功能和文档可能随版本变化，以下以调研时所见内容为准。

---

## 1. 文档整体内容

DTOntology 用户文档覆盖以下主题：

| 分组 | 章节 | 核心内容 |
|---|---|---|
| 概览 | 平台概览 | 平台定位、架构、核心能力和快速开始 |
| 核心功能 | 本体建模 | 正向、逆向、AI、OKF 建模，核心概念与版本 |
| 核心功能 | AI 本体建模 | 文档抽取、Agent 模式、置信度与提案审核 |
| 核心功能 | 智能体赋能 | 平台自带推理、MCP/OpenAPI、Token 和主题域 |
| 核心功能 | 时空推理 | 地图、3D 图谱、时间轴、关联探索和 AI 沙盘 |
| 核心功能 | 事理图谱 | 事件、逻辑关系、因果链、演化树和跨域网络 |
| 核心功能 | 反事实因果推断 | NL2SQL、Ontology-RAG、三类反事实推断方法 |
| 核心功能 | OSDK | TS/Python/Java SDK 生成与使用 |
| 运维管理 | 数据源管理 | 数据源注册、元数据同步和数据集 |
| 运维管理 | 系统设置 | LLM 配置、用户、角色和权限组 |
| 运维管理 | 安全规范 | SQL 只读、参数替换、审计、行列权限和版本 |
| 实战案例 | 家居零售案例 | 从建域、建模到外部 Agent 接入的完整示例 |

文档推荐的上手路径是：

```text
连接数据源
  → 使用 AI 建模抽取本体
  → 在反事实因果推断页面验证查询
  → 通过 MCP / OpenAPI 接入外部智能体
```

---

## 2. 平台概览摘要

### 2.1 官方定位

文档将 DTOntology 描述为：

> 企业级本体建模与安全语义查询平台，对齐 Palantir Foundry 本体理念，面向中文业务场景设计。

目标是覆盖从数据到语义、从建模到 Agent、从 SDK 到问数的完整链路。

### 2.2 文档展示的技术分层

- **应用层**：智能体赋能、因果推断、反事实分析、OSDK。
- **AI 层**：MCP 接入、AI 建模、文档抽取、QueryEngine、多轮 Tool-use、Ontology-RAG、NL2SQL。
- **语义层**：Ontology Engine，管理模型、维度、指标、术语、关系、业务实体和版本。
- **数据层**：MySQL、PostgreSQL、GaussDB、HybirdDB、ClickHouse、SQL Server 等。

### 2.3 核心能力

- 主题域与本体目录。
- AI 文档建模。
- 通过 MCP + 本体/数据/知识能力接入外部智能体。
- 反事实因果推断。
- OSDK 自动生成。
- 数据模型、元数据同步和正/逆向建模。

---

## 3. 本体建模摘要

### 3.1 核心概念

| 概念 | 文档含义 | 示例 |
|---|---|---|
| Model / 模型 | 业务对象，对应物理表或逻辑视图 | 客户、订单、商品 |
| Dimension / 维度 | 模型的描述性属性字段 | 客户名称、订单日期、区域 |
| Metric / 指标 | 可计算的量化值，支持聚合表达式 | 销售金额、订单数量 |
| Term / 术语 | 标准化业务词汇 | GMV = 成交总额 |
| Link Type / 关系 | 模型之间的关联 | 客户 → 订单，1:N |
| Biz Entity / 业务实体 | 多个模型的上层抽象 | 客户主数据 + 客户行为 |
| Dataset / 数据集 | 数据层与业务层之间的桥梁 | 关联多张物理表 |
| Version / 版本 | 管理本体快照、差异与回滚 | 版本 v1、v2 |

### 3.2 四种建模方式

1. **正向建模**：手动创建和维护实体、属性与关系。
2. **逆向建模**：从数据库表结构生成模型、维度和指标，再基于数据集映射业务实体。
3. **AI 建模**：上传文档或输入文本，自动识别实体和关系。
4. **OKF 导入**：批量导入已有本体定义，支持资产迁移。

### 3.3 版本管理

- 创建版本快照。
- 对比两个版本的差异。
- 回滚到历史版本。

---

## 4. AI 本体建模摘要

### 4.1 输入方式

- 文本输入。
- PDF、DOCX、XLSX、MD、TXT 文件上传。
- 语雀在线文档链接。
- 单文件 30MB，整批 100MB。

### 4.2 配置选项

- 使用企业术语库，优先采用标准命名。
- 参考已有本体，避免重复创建。
- 按业务流程、组织角色、制度规则等场景选择抽取侧重。
- Agent 模式：通过 QueryEngine 多轮工具调用，先查询再抽取，包含自评估修正和 OKF 抽取模式技能。

### 4.3 抽取类型

| 类型 | 含义 | 示例 |
|---|---|---|
| object | 业务对象 | 客户、订单、商品 |
| activity | 业务活动 | 下单、支付、发货 |
| attribute | 独立属性 | 标签集、字典 |

关系包括：

- `er`：ER 关联。
- `temporal`：时序关系。
- `dependency`：依赖关系。

### 4.4 提案审核

AI 结果以提案形式展示，并标注 high / medium / low 置信度。用户查看细节后采纳或忽略，采纳后才写入正式本体。支持按置信度和类型筛选后批量操作。

### 4.5 文档明确的限制

AI 建模不自动生成 Rule、Action、Term、AIP Function 或数据集；这些需要使用对应管理页面或通过 OKF 导入。

---

## 5. 智能体赋能摘要

### 5.1 平台与外部 Agent 的分工

文档明确：当前平台内不提供完整的自定义 Agent 管理、Console 或 Studio 编排能力，主要提供：

1. 平台自带的问数、反事实和时空推理等开页即用能力。
2. 作为 MCP Server / OpenAPI 提供方，向外部 Agent 平台输出本体、数据、知识与推理能力。

外部 Agent 平台负责 Agent 角色、任务规划和最终回答。

### 5.2 对外能力分类

| 能力 | 代表 MCP 工具 |
|---|---|
| objects | `query_objects`、`query_object_metrics`、`traverse_objects`、`list_datasets` |
| sql | `generate_sql`、`execute_sql` |
| ontology | `ontology_lookup`、`search_ontology` |
| knowledge | `retrieve_knowledge`、`reason_with_knowledge` |
| graph | `query_graph` |
| reasoning | `ask`、`analyze_counterfactual` |
| search | `search_ontology` |
| domains | `list_domains`、`create_domain` |

### 5.3 接入要素

- MCP 端点：`/api/mcp`。
- 协议：Streamable HTTP，JSON-RPC 2.0 over HTTP，stateless。
- 工具文档：`/mcp-docs`。
- OpenAPI：`/api/docs`。
- Swagger UI：`/docs`。
- 认证：`Authorization: Bearer <token>`。
- Token 可绑定主题域；未绑定时需在参数中指定 `domain_id`。

---

## 6. 时空推理摘要

时空推理是一个综合分析工作台，包含：

- 基于 MapLibre GL 的地图和可选 3D 地物。
- 3D 力导向实体关系图谱。
- 时间轴过滤和事件回放。
- 可停靠的关联探索、OSINT、对象详情、地理标注和调查笔记面板。

两种主要分析方式：

| 模式 | 做法 | 用途 |
|---|---|---|
| 关联探索 | 沿本体关系逐跳查询，最多 5 跳 | 查找关联对象、路径和调查图层 |
| AI 沙盘 | 调整场景参数并计算假设结果 | 比较排查半径、库存等方案 |

关联路径可保存为调查图层，沙盘结果可保存快照或导出。OSINT 支持互联网检索、AI 情报摘要和结果关联到调查笔记。

---

## 7. 事理图谱摘要

### 7.1 与知识图谱的区别

| 维度 | 知识图谱 | 事理图谱 |
|---|---|---|
| 节点 | 实体 | 事件 |
| 边 | 语义关系 | 因果、顺承、条件、阻碍等逻辑关系 |
| 时间性 | 偏静态快照 | 带方向和时序 |
| 核心问题 | 是什么 | 会怎样 |
| 推理方向 | 实体检索、路径查询 | 事件预测、影响传播 |

### 7.2 三种形态

- **因果链**：适用于风险分析和故障排查。
- **演化树**：适用于条件分叉和 What-If 决策。
- **跨域网络**：适用于跨领域影响传播和战略预警。

文档说明，深度推理模式会按因果链、演化树或跨域网络输出结构化推演，并标注逻辑关系类型。

---

## 8. 反事实因果推断摘要

### 8.1 基本流程

```text
用户问题
  → 语义解析
  → 本体匹配与消歧
  → SQL 生成
  → 安全检查与对抗审查
  → 执行查询
  → 结果验证
  → 回答 / 因果图展示
```

Ontology-RAG 用于增强整个过程。Engine 模式使用 QueryEngine 多轮 Tool-use，包含问题拆解、理解澄清、SQL 生成、审查、执行和结果验证。

文档说明，上述部分流程属于 Prompt 级指令约束，不是代码级硬强制；SQL 失败时按指令进入修复循环。

### 8.2 三种推断方法

| 方法 | 做法 | 适用情况 |
|---|---|---|
| `sql_modification` | 改写 SQL 表达反事实条件并重查 | 假设可转换为 SQL 条件 |
| `llm_estimation` | LLM 估算指标变化 | 无法直接修改 SQL |
| `ontology_reasoning` | 沿本体因果链推理 | 多跳因果传导 |

反事实分析提供 `/api/sdk/v1/counterfactual/analyze`，也可通过 MCP `analyze_counterfactual` 调用。文档明确仅执行 SELECT，不修改数据。

---

## 9. OSDK 摘要

### 9.1 生成方式

选择主题域 → 选择 TypeScript / Python / Java → 下载 SDK ZIP → 引入运行时和本域元数据。

### 9.2 两层结构

1. 固定 Client 运行时：HTTP 调用、关系遍历和图探索。
2. 本域 Domain 元数据包：由当前主题域生成类型常量与接口。

Client 通过 `baseUrl`、`ontologyId`、`token` 初始化。

### 9.3 主要能力

- Filter：`$eq`、`$ne`、`$gt`、`$gte`、`$lt`、`$lte`、`$in`、`$contains`，不支持 `$like`。
- `objects.query / aggregate`：对象查询与聚合。
- 关系遍历和 `graph.explore`。
- 与 MCP 能力集成。
- REST 文档通过 Swagger UI `/docs` 查看，OpenAPI 位于 `/api/docs`。

---

## 10. 数据源与系统管理摘要

### 10.1 数据源

已上线：

- MySQL、PostgreSQL。
- GaussDB、HybirdDB。
- SQL Server、ClickHouse。

规划中：

- Hive、Kyuubi、Oracle、Phoenix、MongoDB、ES、Presto、Trino 等。

操作步骤：注册连接信息 → 测试连接 → 保存 → 同步元数据 → 查看表和列 → 生成模型。

### 10.2 数据集

数据集是一组相关表的业务抽象，可关联来自不同数据源的多个模型。业务实体通过模型间接关联数据集。

### 10.3 系统设置

- LLM 配置：OpenAI 兼容或 Anthropic，配置 API Key、Base URL 和 Model。
- IAM：用户管理、角色管理、权限组。
- 权限组支持数据行级、列级控制。

---

## 11. 安全规范摘要

文档列出：

- 问数和数据查询仅执行 SELECT。
- SQL 参数通过模板变量替换，防止 SQL 注入。
- AIP Agent 执行日志写入执行步骤表，支持追踪。
- 数据权限精确到行和列。
- 用户角色控制功能模块访问。
- API 通过 Token/JWT 验证身份。
- 本体版本可追溯，AI 提案需人工审核。
- 禁止通过 API 直接删除底层数据和表。
- 文档声明外部 MCP/REST 调用同样受安全治理网关约束。

这些属于产品文档声明，生产选型仍需通过越权、注入、审批和回滚测试验证。

---

## 12. 家居零售配置案例摘要

### 12.1 案例性质

该案例标题为“配置案例：某家居零售销售智能体”，用于演示平台配置和外部 Agent 接入过程。它不是第三方测评，也没有给出 Agent 准确率、时延或业务 ROI 的对照结果。

### 12.2 配置过程

1. 创建销售分析主题域。
2. 注册产品维度表和零售业绩宽表。
3. 上传业务建模说明，使用 AI 抽取 **6 个业务实体和 15 个术语**。
4. 建立产品、门店、零售订单、客户、导购员和促销活动实体。
5. 定义 GMV、客单价、退货率、首单率、坪效、人效等术语。
6. 创建绑定主题域的 Token。
7. 在外部 Agent 平台配置 `/api/mcp` 和 Bearer Token。

### 12.3 六个实体

| 实体 | 类型 |
|---|---|
| 产品 Product | object |
| 门店 Store | object |
| 零售订单 RetailOrder | activity |
| 客户 Customer | object |
| 导购员 SalesRep | object |
| 促销活动 Campaign | object |

### 12.4 典型调用路径

| 业务问题 | 调用路径 |
|---|---|
| 查询 GMV、退货率和排名 | `ontology_lookup → generate_sql → execute_sql` |
| 分析爆款产品 | `retrieve_knowledge → generate_sql → execute_sql` |
| 同比增长 | 今年与去年分别查询，再由外部 Agent 对比 |
| 折扣变化对 GMV 的影响 | `analyze_counterfactual` |
| 业绩下滑与促销建议 | `generate_sql → reason_with_knowledge` |

---

## 13. 文档中需要注意的口径与成熟度问题

### 13.1 MCP 工具数量存在两种口径

- `/mcp-docs` 当前工具参考页列出 **78 个工具名称**。
- 家居零售案例写“自动发现 **28 个 MCP 工具**”。

实际使用应以当前 Token 的 `tools/list` 返回为准，不能假设全部 78 个工具都对 Agent 开放。

### 13.2 部分功能仍待开放

首页显示：

- 本体评测：待开放。
- 本体运营：待开放。

### 13.3 部分文档存在模板文案残留

调研时部分段落出现 `t('page.xxx')` 等未完全渲染的文本，不影响核心功能判断，但说明文档仍在持续完善。

### 13.4 文档能力不等于生产效果

对象、规则、Action、推理和安全能力已在文档中展示，但性能、SLA、权限绕过、Action 事务与补偿、复杂问数准确率等仍需 PoC 验证。

---

## 14. 对我们运维本体建设的启示

1. **模型范围**：除对象和关系外，纳入指标、术语、规则、函数和 Action。
2. **知识生产**：手动、逆向、AI 和批量导入结合，AI 只生成候选。
3. **开放服务**：REST、SDK、MCP 共享同一权限与运行内核。
4. **Agent 解耦**：本体平台提供能力，Agent 平台负责规划与任务组织。
5. **行动闭环**：Action 需要预检、Dry-run、审批、恢复、执行记录和回滚。
6. **持续评测**：即使平台评测模块尚未开放，也应先建设自己的语义、多跳和任务测试集。
7. **运维优先级**：先做对象查询、关系遍历、证据检索和低风险受控动作，不必第一阶段复制时空沙盘或 OSINT。

---

## 15. 资料来源

- DTOntology 首页：https://dtontology.antdigital.com/
- DTOntology 用户文档：https://dtontology.antdigital.com/user-guide
- DTOntology MCP 服务文档：https://dtontology.antdigital.com/mcp-docs
- DTOntology OpenAPI：https://dtontology.antdigital.com/api/docs
- DTOntology Swagger UI：https://dtontology.antdigital.com/docs

> 本文是对官方用户文档的归纳摘要，不替代原文。涉及具体配置、参数和接口调用时，应回到当前在线文档核对。
