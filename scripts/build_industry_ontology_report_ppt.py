"""生成《业界本体应用与平台调研汇报》正式汇报版 PPT。"""

from pathlib import Path

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from build_ontology_research_ppt import (
    BG, BLUE, CYAN, GREEN, LINE, MONO, MUTED, ORANGE, PANEL, PANEL_2,
    PURPLE, TEXT, W, H, WHITE, add_card, add_line, add_paragraphs,
    add_pill, add_rect, add_table, add_text, new_slide,
)

OUT_FILE = Path(__file__).resolve().parent / "业界本体应用与平台调研汇报.pptx"


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "业界本体应用与平台调研汇报"
    prs.core_properties.subject = "业界使用方式、平台功能、开放服务、应用现状与落地建议"
    prs.core_properties.author = "OpenCode"

    # 01 封面
    slide = new_slide(prs)
    add_rect(slide, 0, 0, W, H, fill=BG, radius=False)
    add_pill(slide, 0.72, 0.68, 1.55, "调研汇报", color=CYAN)
    add_text(slide, 0.72, 1.52, 11.6, 0.82, "业界本体应用与平台调研", size=37, color=WHITE, bold=True)
    add_text(slide, 0.75, 2.57, 11.2, 0.42,
             "使用方式  ·  平台功能  ·  对外服务  ·  应用现状",
             size=19, color=CYAN, bold=True)
    add_rect(slide, 0.75, 3.48, 11.78, 1.55, fill=PANEL, line=LINE)
    add_text(slide, 1.03, 3.78, 11.2, 0.38,
             "从“本体是什么”转向“本体如何进入业务系统与 Agent 运行链路”",
             size=20, color=WHITE, bold=True)
    add_text(slide, 1.03, 4.4, 11.0, 0.28,
             "调研对象：Palantir、TopQuadrant、Stardog、Graphwise、蚂蚁数科 DTOntology",
             size=12.5, color=MUTED)
    add_text(slide, 0.75, 6.56, 5.5, 0.25, "2026.12  |  正式汇报版", size=11, color=MUTED)

    # 02 任务与结构
    slide = new_slide(prs, "本次调研回答四个问题", "OBJECTIVES & AGENDA")
    tasks = [
        ("01", "业界本体怎么使用？", "统一语义、关联查询、规则推理、Agent 上下文与业务执行。", CYAN),
        ("02", "业界平台有哪些功能？", "建模、数据连接、AI 构建、治理、运行、开放与评测。", BLUE),
        ("03", "本体如何对外服务？", "REST、SPARQL、GraphQL、SDK、MCP、CLI 与事件订阅。", PURPLE),
        ("04", "业界应用现状如何？", "两条技术路线汇合，Agent 接入加速，但治理与评测仍不均衡。", ORANGE),
    ]
    for i, (num, title, body, color) in enumerate(tasks):
        row, col = divmod(i, 2)
        add_card(slide, 0.65 + col * 6.12, 1.48 + row * 2.3, 5.9, 1.95,
                 title, body, color, num, title_size=17, body_size=12.5)
    add_text(slide, 0.72, 6.35, 11.85, 0.35,
             "最终输出：业界判断 + 参考架构 + 我们平台的建设优先级。",
             size=13, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 03 核心结论
    slide = new_slide(prs, "核心结论：本体正在成为企业 AI 的运行底座", "EXECUTIVE SUMMARY")
    conclusions = [
        ("从“描述知识”到“支撑行动”", "领先平台不仅管理对象和关系，还承载规则、函数、Action、权限与写回。", CYAN),
        ("从单一 API 到多协议服务", "业务应用使用 REST/SDK，语义人员使用 SPARQL，Agent 越来越多使用 MCP。", BLUE),
        ("从人工建模到人机协同", "AI 从文档、SQL、Schema 中产生候选知识，专家审核后发布，强调证据与版本。", PURPLE),
        ("从项目建设到持续运营", "本体需要随业务变化持续更新，并通过语义、多跳任务和动作安全评测验证效果。", ORANGE),
    ]
    for i, (title, body, color) in enumerate(conclusions):
        row, col = divmod(i, 2)
        add_card(slide, 0.65 + col * 6.12, 1.45 + row * 2.2, 5.9, 1.88,
                 title, body, color, title_size=16, body_size=12)
    add_rect(slide, 0.65, 6.02, 12.03, 0.55, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.88, 6.14, 11.55, 0.3,
             "建设重点不是“画一张图”，而是形成可查询、可治理、可执行、可持续演进的业务语义层。",
             size=12.8, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    # 04 使用方式
    slide = new_slide(prs, "一、业界本体怎么使用：六类应用模式", "PART 1 · USAGE")
    usage = [
        ("统一语义", "统一对象、指标、术语和跨系统标识，减少“同名不同义”。", CYAN),
        ("关联查询", "沿已声明关系进行对象检索、多跳遍历和影响分析。", BLUE),
        ("规则推理", "执行业务约束、分类、因果传播与决策支持。", PURPLE),
        ("分析与决策", "支撑 BI、问数、经营分析、数字孪生和模拟推演。", GREEN),
        ("Agent 上下文", "提供可发现、可查询、可追溯的业务事实与证据。", CYAN),
        ("受控业务行动", "通过 Action 调用业务系统，带权限、审批、写回和审计。", ORANGE),
    ]
    for i, (title, body, color) in enumerate(usage):
        row, col = divmod(i, 3)
        add_card(slide, 0.65 + col * 4.08, 1.45 + row * 2.35, 3.85, 2.02,
                 title, body, color, f"{i+1:02d}", title_size=15, body_size=11.8)
    add_text(slide, 0.72, 6.35, 11.85, 0.32,
             "本体既可以作为“语义翻译层”，也可以进一步成为“业务操作层”。",
             size=13, color=MUTED, align=PP_ALIGN.CENTER)

    # 05 业务闭环
    slide = new_slide(prs, "典型使用闭环：数据进入本体，行动回到业务", "BUSINESS LOOP")
    steps = [
        ("企业事实", "数据库 / 文档 / 代码\nERP / CRM / 运维系统", CYAN),
        ("本体建模", "对象 / 关系 / 指标\n规则 / 函数 / Action", BLUE),
        ("消费与决策", "业务应用 / BI\nAgent / 工作流", PURPLE),
        ("受控执行", "预检 / 审批 / 执行\n写回 / 回滚 / 审计", ORANGE),
    ]
    for i, (title, body, color) in enumerate(steps):
        x = 0.65 + i * 3.04
        add_card(slide, x, 1.65, 2.83, 2.25, title, body, color, f"{i+1:02d}",
                 title_size=15, body_size=11.5)
        if i < 3:
            add_text(slide, x + 2.78, 2.5, 0.32, 0.3, "→", size=18, color=CYAN,
                     align=PP_ALIGN.CENTER)
    add_rect(slide, 0.65, 4.35, 12.03, 1.45, fill=PANEL_2, line=LINE)
    add_text(slide, 0.95, 4.62, 11.45, 0.32, "反馈驱动持续优化", size=16, color=CYAN, bold=True,
             align=PP_ALIGN.CENTER)
    add_text(slide, 0.95, 5.15, 11.45, 0.35,
             "执行结果、业务变化、失败轨迹 → 发现知识缺口 → 更新本体与 Skill → 回归验证",
             size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 6.2, 11.85, 0.45,
             "价值闭环取决于：本体是否连接真实数据、是否约束行动、是否保留反馈证据。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 06 与其他能力边界
    slide = new_slide(prs, "本体不替代 RAG、Memory、Skill 与 Tool", "BOUNDARIES")
    data = [
        ["能力", "主要负责", "与本体的关系"],
        ["Ontology", "业务对象、关系、规则与行动契约", "共享、可治理的业务语义底座"],
        ["RAG", "非结构化资料检索与证据召回", "为本体事实补充文档证据"],
        ["Memory", "用户、会话、历史状态", "保存个体上下文，不定义企业统一语义"],
        ["Skill", "完成某类任务的方法与步骤", "使用本体知识，指导 Agent 如何执行"],
        ["Tool / Action", "系统调用与业务执行", "落实本体定义的行动，受权限与审批约束"],
    ]
    add_table(slide, 0.65, 1.45, 12.03, 4.55, data, [2.0, 4.4, 5.63], font_size=12)
    add_rect(slide, 0.65, 6.2, 12.03, 0.48, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.85, 6.3, 11.65, 0.25,
             "Agent 负责理解、规划与选择；本体让不同 Agent 共享同一套业务世界。",
             size=12, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 07 平台类型
    slide = new_slide(prs, "二、业界平台格局：四类平台，边界正在融合", "PART 2 · PLATFORM TYPES")
    types = [
        ("业务操作本体", "Palantir Foundry\nDTOntology", "对象 + 关系 + 规则 + 函数 + Action\n强调业务运行与写回", CYAN),
        ("本体与知识治理", "TQ Data Foundation\nPoolParty", "RDF / OWL / SKOS / SHACL\n强调标准、审核、版本与术语", BLUE),
        ("知识图谱与语义层", "Stardog\nGraphDB", "虚拟化、图查询、推理、GraphRAG\n强调数据联邦与复杂关联", PURPLE),
        ("指标语义层 / 目录", "BI / 数据目录 / 指标平台", "指标口径、数据目录与血缘\n逐步补充 Agent 和关系语义", ORANGE),
    ]
    for i, (title, products, body, color) in enumerate(types):
        x = 0.65 + i * 3.04
        add_rect(slide, x, 1.45, 2.83, 4.65, fill=PANEL, line=color)
        add_text(slide, x + 0.22, 1.75, 2.4, 0.55, title, size=16, color=color, bold=True)
        add_text(slide, x + 0.22, 2.55, 2.4, 0.75, products, size=13, color=WHITE, bold=True)
        add_line(slide, x + 0.22, 3.52, x + 2.58, 3.52, color=LINE)
        add_text(slide, x + 0.22, 3.85, 2.38, 1.45, body, size=11.7, color=TEXT)
    add_text(slide, 0.72, 6.37, 11.85, 0.35,
             "趋势：传统语义治理平台补 MCP / Agent；业务操作本体补 AI 建模、知识生产与持续评测。",
             size=12.5, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 08 平台对比
    slide = new_slide(prs, "代表平台功能与服务方式对比", "PLATFORM COMPARISON",
                      source="来源：各产品官方文档；DTOntology 为登录后用户文档、MCP 文档与 OpenAPI 当前版本。")
    data = [
        ["平台", "定位", "代表功能", "服务方式"],
        ["Palantir Foundry", "业务操作本体", "对象、链接、接口、Action、Function、动态权限、流程与写回", "REST、OSDK、OMCP\nWebSocket"],
        ["TQ Data Foundation", "本体与数据治理", "RDF/OWL/SKOS/SHACL、审核、版本、约束、血缘", "REST、SPARQL、GraphQL\nMCP、Python SDK"],
        ["Stardog", "知识图谱 / 语义层", "虚拟图、数据联邦、推理、建模与图探索", "SPARQL、GraphQL、REST\nSQL、SDK、CLI"],
        ["Graphwise", "词表 / 本体 / 图", "SKOS、文本挖掘、GraphRAG、多语言词表", "SPARQL、平台 API\nGraphDB MCP"],
        ["DTOntology", "本体建模与安全语义查询", "正/逆向/AI 建模、OKF、规则、Action、事理图谱、反事实", "OSDK、OMCP\nOpenAPI / Swagger"],
    ]
    add_table(slide, 0.65, 1.42, 12.03, 5.05, data, [2.0, 2.25, 5.0, 2.78], font_size=10.2)
    add_text(slide, 0.72, 6.65, 11.85, 0.22,
             "不能仅用“是否有图”比较平台；更应比较数据连接、运行服务、权限、Action 和持续治理。",
             size=10.8, color=MUTED, align=PP_ALIGN.CENTER)

    # 09 功能版图
    slide = new_slide(prs, "本体平台的八类核心功能", "CAPABILITY MAP")
    modules = [
        ("本体建模", "对象 / 属性 / 关系\n状态 / 事件 / 规则 / Action", CYAN),
        ("数据连接", "DB / API / 文档 / 代码\n映射、ID 对齐、CDC", BLUE),
        ("AI 辅助构建", "候选知识发现\n证据、置信度、人工审核", PURPLE),
        ("质量与推理", "约束校验 / 冲突检测\n分类、关系与影响推理", GREEN),
        ("治理与发布", "Owner / 版本 / 审核\n权限 / 审计 / 血缘 / 回滚", ORANGE),
        ("运行与查询", "对象 / 遍历 / 聚合\n函数 / Action / 写回", CYAN),
        ("开放与 Agent", "REST / GraphQL / SDK\nMCP / CLI / Skill / 事件", BLUE),
        ("评测与运营", "语义 / 多跳 / 动作测试\nTrace / 监控 / 回归", PURPLE),
    ]
    for i, (title, body, color) in enumerate(modules):
        row, col = divmod(i, 4)
        add_card(slide, 0.65 + col * 3.04, 1.45 + row * 2.47, 2.83, 2.12,
                 title, body, color, f"{i+1:02d}", title_size=14.5, body_size=11.3)
    add_text(slide, 0.72, 6.5, 11.85, 0.3,
             "成熟平台 = 模型 + 数据 + 治理 + 运行 + 开放 + 评测，而非只有建模编辑器。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 10 关键架构取舍
    slide = new_slide(prs, "两个关键架构取舍：数据放在哪里，动作由谁执行", "KEY DESIGN CHOICES")
    add_text(slide, 0.72, 1.43, 5.7, 0.3, "数据连接：虚拟化还是物化", size=17, color=CYAN, bold=True)
    add_card(slide, 0.65, 1.9, 2.82, 2.05, "虚拟查询", "上线快、源系统为真值；多跳性能与可用性受源系统影响。", CYAN, title_size=15, body_size=11.5)
    add_card(slide, 3.68, 1.9, 2.82, 2.05, "物化对象库", "查询与遍历快；需要解决同步、一致性、存储和真值来源。", BLUE, title_size=15, body_size=11.5)
    add_rect(slide, 0.65, 4.2, 5.85, 1.1, fill=PANEL_2, line=GREEN)
    add_text(slide, 0.9, 4.42, 5.35, 0.62,
             "常见实践：混合模式\n热数据物化，冷数据按需查询",
             size=14, color=GREEN, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 6.85, 1.43, 5.7, 0.3, "业务行动：描述、委托还是原生执行", size=17, color=ORANGE, bold=True)
    add_card(slide, 6.77, 1.9, 5.91, 2.05, "能力成熟度并不一致", [
        "部分平台只读，提供语义和查询",
        "部分平台声明动作，由外部 Agent / 流程执行",
        "Palantir 等将 Action、权限与写回纳入本体运行层",
    ], ORANGE, title_size=15, body_size=11.5)
    add_rect(slide, 6.77, 4.2, 5.91, 1.1, fill=PANEL_2, line=ORANGE)
    add_text(slide, 7.02, 4.42, 5.4, 0.62,
             "涉及生产变更时：预检、Dry-run、审批、\n幂等、审计、回滚缺一不可",
             size=13, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 5.85, 11.85, 0.65,
             "选型建议：先明确本体是“查询语义层”还是“业务操作层”，再决定数据与 Action 架构。",
             size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    # 11 服务方式矩阵
    slide = new_slide(prs, "三、本体如何对外服务：不是 REST 与 MCP 二选一", "PART 3 · SERVICE CHANNELS")
    data = [
        ["方式", "主要消费者", "适用场景", "业界例子"],
        ["REST / OpenAPI", "业务系统、后端", "对象、关系、规则、Action", "Palantir / TQ / DTOntology"],
        ["SPARQL", "语义与图分析人员", "标准复杂图查询与推理", "TQ / Stardog / GraphDB"],
        ["GraphQL", "前端与应用", "按需要返回对象结构", "TQ / Stardog"],
        ["SDK", "应用开发者", "类型安全、鉴权与分页封装", "Palantir OSDK / DTOntology OSDK"],
        ["MCP", "AI Agent", "工具发现、受控查询与动作", "Palantir OMCP / TQ / GraphDB / DTOntology"],
        ["CLI / Skill", "运维与任务型 Agent", "固定任务入口与方法复用", "企业 Agent 工程实践"],
        ["事件 / 批量", "自动化与数据平台", "变更通知、RDF/OKF 等迁移", "WebSocket / 消息 / 导入导出"],
    ]
    add_table(slide, 0.65, 1.4, 12.03, 5.35, data, [1.8, 2.35, 4.15, 3.73], font_size=9.8)
    add_text(slide, 0.72, 6.83, 11.85, 0.18,
             "同一套底层本体能力，通过不同协议服务不同消费者。",
             size=10.5, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 12 服务架构
    slide = new_slide(prs, "推荐服务架构：协议适配与运行内核分离", "SERVICE ARCHITECTURE")
    layers = [
        ("消费者", "业务应用     数据 / 语义人员     AI Agent     自动化系统", PANEL_2, BLUE),
        ("接入适配层", "REST / OpenAPI     SPARQL / GraphQL     SDK     MCP / CLI / Skill     事件", PANEL, CYAN),
        ("统一运行内核", "对象查询 · 关系遍历 · 规则推理 · Function · Action · 上下文包", PANEL_2, CYAN),
        ("存储与连接", "对象库 / 图存储 / 搜索索引 / 缓存 / 查询路由 / 数据源连接器", PANEL, BLUE),
        ("企业事实源", "CMDB · 监控 · 变更 · 工单 · 数据库 · API · 文档与代码", PANEL, PURPLE),
    ]
    for i, (name, body, fill, color) in enumerate(layers):
        y = 1.42 + i * 1.0
        add_rect(slide, 0.65, y, 11.38, 0.75, fill=fill, line=color)
        add_text(slide, 0.88, y + 0.18, 1.75, 0.3, name, size=12.5, color=color, bold=True)
        add_text(slide, 2.55, y + 0.18, 9.15, 0.32, body, size=11.8, color=WHITE,
                 bold=(i == 2), align=PP_ALIGN.CENTER)
    add_rect(slide, 12.2, 1.42, 0.48, 4.75, fill="182A3E", line=PURPLE)
    add_text(slide, 12.32, 1.68, 0.22, 4.25, "版\n本\n·\n权\n限\n·\n审\n计\n·\n血\n缘",
             size=10, color=PURPLE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 6.55, 11.85, 0.25,
             "不要在 REST、MCP、SDK 中分别实现权限和业务逻辑；治理必须统一下沉到运行内核。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 13 API 与 MCP
    slide = new_slide(prs, "接口设计：应用调用领域 API，Agent 调用受控工具", "API & MCP DESIGN")
    add_rect(slide, 0.65, 1.45, 5.85, 4.55, fill=PANEL, line=CYAN)
    add_text(slide, 0.93, 1.72, 5.25, 0.35, "REST / OpenAPI", size=18, color=CYAN, bold=True)
    add_text(slide, 0.93, 2.28, 5.25, 1.55,
             "GET  /v1/ontologies/{ns}/schema\nPOST /v1/objects/{type}:search\nPOST /v1/objects/{type}/{id}/links:traverse\nPOST /v1/actions/{name}:validate\nPOST /v1/actions/{name}:execute",
             size=11.8, color=TEXT, font=MONO)
    add_text(slide, 0.93, 4.22, 5.25, 0.3, "响应应同时携带", size=13, color=WHITE, bold=True)
    add_text(slide, 0.93, 4.67, 5.25, 0.85,
             "本体版本 · 数据来源与时间 · 证据\n权限裁剪结果 · traceId · 分页游标",
             size=12.2, color=MUTED)
    add_rect(slide, 6.77, 1.45, 5.91, 4.55, fill=PANEL, line=BLUE)
    add_text(slide, 7.05, 1.72, 5.3, 0.35, "MCP / Agent Tools", size=18, color=BLUE, bold=True)
    add_text(slide, 7.05, 2.28, 5.25, 1.55,
             "ontology_search_schema\nontology_get_object\nontology_traverse_links\nontology_build_context\nontology_validate_action / execute_action",
             size=11.8, color=TEXT, font=MONO)
    add_text(slide, 7.05, 4.22, 5.25, 0.3, "开放原则", size=13, color=WHITE, bold=True)
    add_text(slide, 7.05, 4.67, 5.25, 0.85,
             "先只读，后受控写；工具白名单\n高风险动作审批；不开放任意图更新",
             size=12.2, color=MUTED)
    add_text(slide, 0.72, 6.3, 11.85, 0.35,
             "MCP 是 Agent 接入协议，不替代 REST，更不替代权限、审计与运行治理。",
             size=12.5, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 14 DTOntology 实例
    slide = new_slide(prs, "国内平台实例：DTOntology 的服务化实践", "CASE · DT ONTOLOGY",
                      source="来源：DTOntology 登录后用户文档、/mcp-docs 与 /api/docs，2026-11-30 只读调研。")
    add_card(slide, 0.65, 1.45, 3.85, 3.62, "OSDK", [
        "TypeScript / Python / Java",
        "按主题域生成 SDK",
        "对象查询、聚合、关系遍历、图探索",
        "Token + ontologyId 初始化",
    ], CYAN, title_size=20, body_size=12)
    add_card(slide, 4.74, 1.45, 3.85, 3.62, "OMCP", [
        "POST /api/mcp",
        "Streamable HTTP / JSON-RPC 2.0",
        "对象、SQL、知识、推理、规则与 Action",
        "支持进度通知；工具按权限开放",
    ], BLUE, title_size=20, body_size=12)
    add_card(slide, 8.83, 1.45, 3.85, 3.62, "Open API", [
        "OpenAPI 3.0.3：/api/docs",
        "Swagger UI：/docs",
        "当前文档列出 28 个路径",
        "Action 预检 / 预演 / 执行 / 恢复 / 回滚",
    ], PURPLE, title_size=20, body_size=12)
    add_rect(slide, 0.65, 5.35, 12.03, 0.8, fill=PANEL_2, line=ORANGE)
    add_text(slide, 0.92, 5.52, 11.5, 0.45,
             "当前边界：本体评测、本体运营待开放；MCP 工具文档存在 78 / 28 两种数量口径，应实测 tools/list。",
             size=11.8, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.42, 11.8, 0.3,
             "启示：国内平台已从建模展示走向“对象 + 规则 + Action + 多协议开放”，但成熟度仍需场景验证。",
             size=11.8, color=MUTED, align=PP_ALIGN.CENTER)

    # 15 现状与趋势
    slide = new_slide(prs, "四、业界应用现状：五个趋势与三个不均衡", "PART 4 · STATE & TRENDS")
    trends = [
        "本体从知识表示走向业务操作与数字孪生",
        "AI 从文档、Schema、SQL 中辅助生产本体",
        "MCP 成为 Agent 消费本体的主流新增通道之一",
        "权限、血缘、版本与证据成为企业落地前提",
        "本体与指标语义层、知识图谱、GraphRAG 加速融合",
    ]
    add_card(slide, 0.65, 1.45, 5.85, 4.65, "五个趋势", trends, CYAN, title_size=18, body_size=12.5)
    gaps = [
        "平台能力不均衡：有的只读，有的声明动作，有的原生执行",
        "标准与可迁移性不均衡：W3C 路线较标准，业务操作模型仍高度平台化",
        "运营评测不均衡：本体上线后如何更新、度量和回归，仍是常见短板",
    ]
    add_card(slide, 6.77, 1.45, 5.91, 4.65, "三个不均衡", gaps, ORANGE, title_size=18, body_size=12.5)
    add_text(slide, 0.72, 6.37, 11.85, 0.35,
             "行业已证明本体有价值，但尚未形成“建一次、到处运行”的统一业务操作标准。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 16 落地难点
    slide = new_slide(prs, "落地难点：真正困难的不是建模页面", "ADOPTION CHALLENGES")
    challenges = [
        ("大而全", "一次性铺开全域，容易陈旧；应按高价值场景迭代。", CYAN),
        ("真值来源", "对象库与源系统并存，必须明确权威来源和同步策略。", BLUE),
        ("语义冲突", "同名指标和概念可能合理并存，需要保留口径与适用范围。", PURPLE),
        ("性能与时效", "虚拟化多跳慢，物化又有一致性和成本问题。", GREEN),
        ("权限与行动风险", "Agent 不能绕过数据权限，高风险动作必须可控、可回滚。", ORANGE),
        ("效果难评估", "需要语义、多跳、推理、动作和端到端任务的分层评测。", CYAN),
    ]
    for i, (title, body, color) in enumerate(challenges):
        row, col = divmod(i, 3)
        add_card(slide, 0.65 + col * 4.08, 1.45 + row * 2.32, 3.85, 2.0,
                 title, body, color, f"{i+1:02d}", title_size=15, body_size=11.6)
    add_text(slide, 0.72, 6.35, 11.85, 0.32,
             "建设失败通常源于数据、治理和运营机制，而不是图模型本身不够复杂。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 17 我们的路线
    slide = new_slide(prs, "我们的建设建议：先跑通运维闭环，再逐步平台化", "RECOMMENDED ROADMAP")
    phases = [
        ("P0", "可查询 · 可治理", ["核心对象、关系与统一 ID", "数据源映射与权威来源", "对象查询、遍历、上下文包", "REST + SDK + 只读 MCP", "版本、权限、审计与测试集"], CYAN),
        ("P1", "可推理 · 可执行", ["规则约束与影响分析", "Function 与指标计算", "Action 预检 / Dry-run / 审批", "执行写回、回滚与事件", "Skill 与本体联动"], ORANGE),
        ("P2", "可持续演进", ["代码 / SQL / 文档辅助构建", "候选知识证据与专家审核", "失败轨迹识别知识缺口", "本体 / Skill / Action 分层回归", "扩展跨域对象与场景"], PURPLE),
    ]
    for i, (phase, title, body, color) in enumerate(phases):
        x = 0.65 + i * 4.08
        add_rect(slide, x, 1.45, 3.85, 4.85, fill=PANEL, line=color)
        add_pill(slide, x + 0.25, 1.72, 0.65, phase, color=color)
        add_text(slide, x + 0.25, 2.23, 3.35, 0.4, title, size=19, color=WHITE, bold=True)
        add_paragraphs(slide, x + 0.25, 2.95, 3.35, 2.8, body, size=12, color=TEXT, gap=8)
        add_text(slide, x + 0.25, 5.85, 3.3, 0.25,
                 ["支撑排障查询闭环", "开放低风险受控动作", "形成持续运营机制"][i],
                 size=11, color=color, bold=True)
    add_text(slide, 0.72, 6.53, 11.85, 0.28,
             "保留现有 Skill 资产：本体提供业务事实与关系，Skill 提供任务方法，Action 负责执行。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 18 汇报结论
    slide = new_slide(prs, "汇报结论与建议决策", "CONCLUSION")
    add_rect(slide, 0.65, 1.45, 12.03, 1.18, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.95, 1.72, 11.45, 0.65,
             "建议将本体定位为“企业业务语义与受控行动底座”，\n而不是单纯知识图谱或 Agent 的附属知识库。",
             size=20, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    decisions = [
        ("架构决策", "统一运行内核，多协议适配；管理面、数据面与 Agent 面分离。", CYAN),
        ("场景决策", "选择一个运维排障场景做闭环，不先建设全域大本体。", BLUE),
        ("安全决策", "只读先行；动作带预检、审批、审计和回滚。", ORANGE),
        ("验证决策", "以真实任务建立语义、多跳、推理、Action 与端到端评测。", PURPLE),
    ]
    for i, (title, body, color) in enumerate(decisions):
        row, col = divmod(i, 2)
        add_card(slide, 0.65 + col * 6.12, 2.98 + row * 1.65, 5.9, 1.4,
                 title, body, color, title_size=14.5, body_size=11.2)
    add_text(slide, 0.72, 6.48, 11.85, 0.28,
             "下一步输出：运维本体 MVP 范围、对象模型草案、REST/MCP 接口契约与 PoC 评测集。",
             size=12, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 19 来源
    slide = new_slide(prs, "主要参考资料", "REFERENCES")
    refs = [
        ("Palantir Foundry", "Ontology / REST API / OSDK / Ontology MCP 官方文档"),
        ("TopQuadrant", "TQ Data Foundation：Integration Points、GraphQL、SPARQL、MCP"),
        ("Stardog", "Product 与 HTTP API Reference"),
        ("Graphwise", "PoolParty SPARQL、GraphDB MCP 与 GraphRAG 文档"),
        ("DTOntology", "/user-guide、/mcp-docs、/api/docs、/docs（登录后只读调研）"),
        ("蚂蚁集团技术议题", "AICon 北京 2026：AntOntology 的设计与实践"),
    ]
    for i, (name, body) in enumerate(refs):
        y = 1.42 + i * 0.82
        add_rect(slide, 0.65, y, 12.03, 0.64, fill=PANEL, line=LINE)
        add_text(slide, 0.93, y + 0.15, 2.6, 0.28, name, size=12.5, color=CYAN, bold=True)
        add_text(slide, 3.45, y + 0.15, 8.85, 0.3, body, size=11.5, color=TEXT)
    add_text(slide, 0.72, 6.55, 11.85, 0.25,
             "调研截至 2026-12-01；功能与接口以各平台当前版本和实际权限为准。",
             size=11, color=MUTED, align=PP_ALIGN.CENTER)

    prs.save(OUT_FILE)
    print(f"Generated: {OUT_FILE}")
    print(f"Slides: {len(prs.slides)}")
    print(f"Size: {OUT_FILE.stat().st_size} bytes")


if __name__ == "__main__":
    build()
