"""生成《DTOntology 平台资料清单与调研报告》PPT。"""

from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from build_ontology_research_ppt import (
    BG, BLUE, CYAN, GREEN, LINE, MONO, MUTED, ORANGE, PANEL, PANEL_2,
    PURPLE, TEXT, W, H, WHITE, add_card, add_line, add_paragraphs,
    add_pill, add_rect, add_table, add_text, new_slide, rgb,
)

OUT_FILE = Path(__file__).resolve().parent / "DTOntology平台资料清单与调研报告.pptx"


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "DTOntology 平台资料清单与调研报告"
    prs.core_properties.subject = "登录后只读调研：资料入口、平台功能、开放接口与实战案例"
    prs.core_properties.author = "OpenCode"

    # 01 封面
    slide = new_slide(prs)
    add_rect(slide, 0, 0, W, H, fill=BG, radius=False)
    add_pill(slide, 0.72, 0.65, 2.15, "登录后 · 只读调研", color=CYAN)
    add_text(slide, 0.72, 1.45, 11.4, 0.75, "DTOntology 平台", size=39, color=WHITE, bold=True)
    add_text(slide, 0.72, 2.28, 11.4, 0.62, "资料清单与调研报告", size=31, color=CYAN, bold=True)
    add_text(slide, 0.75, 3.18, 10.8, 0.38,
             "资料入口  ·  核心功能  ·  OSDK / OMCP / Open API  ·  实战案例",
             size=17, color=TEXT)
    add_rect(slide, 0.75, 4.02, 11.78, 1.18, fill=PANEL, line=LINE)
    add_text(slide, 1.03, 4.28, 11.2, 0.35,
             "回答一个问题：从这个平台链接，能够拿到哪些本体平台相关资料？",
             size=19, color=WHITE, bold=True)
    add_text(slide, 1.03, 4.75, 11.1, 0.25,
             "基于用户文档、MCP 服务文档与 OpenAPI 3.0.3 当前版本整理",
             size=11.5, color=MUTED)
    add_text(slide, 0.75, 6.55, 5.8, 0.25, "2026.12.01  |  调研资料汇编", size=11, color=MUTED)
    for x, y, c in [(10.85, 0.72, CYAN), (11.85, 1.15, BLUE), (12.25, 0.42, PURPLE),
                    (11.1, 5.85, BLUE), (12.1, 6.25, CYAN)]:
        shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.22), Inches(0.22))
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(c); shp.line.fill.background()

    # 02 资料全景
    slide = new_slide(prs, "能拿到什么：八类资料已经形成完整链路", "CONTENT INVENTORY")
    cards = [
        ("平台定位与架构", "业务应用、本体平台、企业基础三层关系", CYAN),
        ("完整用户文档", "建模、Agent、推理、OSDK、安全与案例", BLUE),
        ("MCP 接入文档", "端点、Token、客户端配置、工具与示例", PURPLE),
        ("OpenAPI 规范", "OpenAPI 3.0.3，当前列出 28 个路径", GREEN),
        ("Swagger UI", "REST 接口的可视化浏览与测试入口", ORANGE),
        ("OSDK 生成说明", "TS / Python / Java，按主题域生成", CYAN),
        ("业务实战案例", "家居零售从建域到外部 Agent 调用", BLUE),
        ("安全与产品边界", "行列权限、SQL 只读、待开放模块", PURPLE),
    ]
    for i, (title, body, color) in enumerate(cards):
        row, col = divmod(i, 4)
        add_card(slide, 0.65 + col * 3.04, 1.45 + row * 2.43, 2.83, 2.08,
                 title, body, color, f"{i+1:02d}", title_size=14, body_size=11.3)
    add_text(slide, 0.72, 6.48, 11.85, 0.32,
             "资料覆盖：怎么建本体 → 怎么连接数据 → 怎么开放服务 → 怎么接入 Agent → 怎么做安全治理",
             size=13, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 03 入口地图
    slide = new_slide(prs, "资料入口地图：六个关键入口", "WHERE TO FIND IT")
    data = [
        ["入口", "地址 / 位置", "可获取资料"],
        ["平台首页", "/", "定位、三层架构、核心模型、模块状态"],
        ["用户文档", "/user-guide", "12 个章节：建模、推理、OSDK、安全、案例"],
        ["MCP 服务文档", "/mcp-docs", "端点、Token、mcp.json、工具参考、Curl"],
        ["OpenAPI", "/api/docs", "机器可读 OpenAPI 3.0.3，28 个路径"],
        ["Swagger UI", "/docs", "REST API 交互式文档与测试入口"],
        ["OSDK / 开放中心", "平台内 OSDK 页面", "SDK 生成、访问令牌、主题域绑定"],
    ]
    add_table(slide, 0.65, 1.45, 12.03, 4.95, data, [2.0, 2.5, 7.53], font_size=12)
    add_text(slide, 0.72, 6.58, 11.85, 0.25,
             "实际业务资产还可在数据管理、本体建模、时空推理等功能模块中按权限查看。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 04 文档目录
    slide = new_slide(prs, "用户文档：十二个章节分别回答什么", "USER GUIDE MAP")
    groups = [
        ("概览", ["平台概览\n定位 · 架构 · 快速开始"], CYAN),
        ("核心功能", ["本体建模 / AI 本体建模\n智能体赋能 / 时空推理\n事理图谱 / 反事实因果推断\nOSDK"], BLUE),
        ("运维管理", ["数据源管理\n系统设置\n安全规范"], PURPLE),
        ("实战案例", ["家居零售案例\n建域 → 建模 → MCP → 分析"], ORANGE),
    ]
    widths = [2.1, 4.6, 2.25, 2.55]
    x = 0.65
    for (title, items, color), w in zip(groups, widths):
        add_rect(slide, x, 1.48, w, 4.55, fill=PANEL, line=color)
        add_text(slide, x + 0.22, 1.78, w - 0.44, 0.4, title, size=18, color=color, bold=True)
        add_paragraphs(slide, x + 0.22, 2.48, w - 0.44, 3.0, items,
                       size=12.2 if w > 3 else 11.5, color=TEXT, bullet=False, gap=12)
        x += w + 0.18
    add_rect(slide, 0.65, 6.25, 12.03, 0.48, fill=PANEL_2, line=LINE)
    add_text(slide, 0.85, 6.35, 11.65, 0.25,
             "建议阅读顺序：平台概览 → 本体建模 → 智能体赋能 → OSDK → 安全规范 → 实战案例",
             size=12, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 05 模型与建模
    slide = new_slide(prs, "核心模型与四种建模方式", "MODELING")
    concepts = ["主题域", "模型", "维度", "指标", "术语", "关系", "业务实体", "数据集", "版本"]
    for i, label in enumerate(concepts):
        row, col = divmod(i, 5)
        x, y = 0.67 + col * 2.42, 1.45 + row * 0.65
        add_rect(slide, x, y, 2.2, 0.48, fill=PANEL_2, line=LINE)
        add_text(slide, x, y + 0.1, 2.2, 0.25, label, size=12, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 2.95, 11.8, 0.28,
             "首页模型公式：实体 + 属性 + 业务关系 + 函数 + 行动定义 + 规则与约束",
             size=12.5, color=CYAN, bold=True, align=PP_ALIGN.CENTER)
    modes = [
        ("正向建模", "手动创建实体、属性与关系\n适合精确控制", CYAN),
        ("逆向建模", "物理表 → 模型 / 维度 / 指标\n数据集 → 业务实体", BLUE),
        ("AI 建模", "文档抽取实体、属性与关系\n提案审核后写入", PURPLE),
        ("OKF 导入", "批量迁移已有本体资产\n支持规则、Action、函数等", ORANGE),
    ]
    for i, (title, body, color) in enumerate(modes):
        add_card(slide, 0.65 + i * 3.04, 3.52, 2.83, 2.28, title, body, color,
                 f"{i+1:02d}", title_size=14.5, body_size=11.5)
    add_text(slide, 0.72, 6.15, 11.85, 0.55,
             "业务实体是多个模型的上层抽象；版本管理支持快照、差异与回滚。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 06 AI 与数据源
    slide = new_slide(prs, "AI 建模与数据接入：自动发现，人工发布", "AI MODELING & DATA")
    add_rect(slide, 0.65, 1.45, 5.85, 4.65, fill=PANEL, line=CYAN)
    add_text(slide, 0.93, 1.72, 5.25, 0.35, "AI 本体建模", size=18, color=CYAN, bold=True)
    add_paragraphs(slide, 0.93, 2.28, 5.2, 1.85, [
        "文本 / PDF / DOCX / XLSX / MD / TXT / 语雀链接",
        "企业术语库 + 参考已有本体 + 场景选择",
        "Agent 模式：QueryEngine 多轮工具调用与自评估",
        "实体：object / activity / attribute",
        "关系：ER / temporal / dependency",
    ], size=11.8, color=TEXT, gap=6)
    add_rect(slide, 0.93, 4.45, 5.25, 1.15, fill=PANEL_2, line=LINE)
    add_text(slide, 1.12, 4.66, 4.9, 0.7,
             "AI 抽取 → 置信度提案 → 人工采纳 / 忽略 → 正式本体",
             size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_rect(slide, 6.77, 1.45, 5.91, 4.65, fill=PANEL, line=BLUE)
    add_text(slide, 7.05, 1.72, 5.35, 0.35, "数据源与元数据", size=18, color=BLUE, bold=True)
    add_text(slide, 7.05, 2.25, 5.25, 0.28, "已上线", size=12, color=GREEN, bold=True)
    add_text(slide, 7.05, 2.67, 5.25, 0.75,
             "MySQL · PostgreSQL · GaussDB\nHybirdDB · SQL Server · ClickHouse",
             size=13, color=WHITE, bold=True)
    add_text(slide, 7.05, 3.65, 5.25, 0.28, "规划中", size=12, color=ORANGE, bold=True)
    add_text(slide, 7.05, 4.05, 5.25, 0.65,
             "Hive · Oracle · MongoDB · ES\nPresto · Trino · Kyuubi 等",
             size=12, color=MUTED)
    add_text(slide, 7.05, 5.08, 5.25, 0.55,
             "注册 → 测试连接 → 同步元数据 → 生成模型",
             size=12.5, color=TEXT, bold=True)
    add_text(slide, 0.72, 6.38, 11.85, 0.42,
             "边界：AI 建模不自动生成 Rule、Action、Term、AIP Function 或数据集。",
             size=12, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)

    # 07 查询与推理
    slide = new_slide(prs, "查询与推理：从事实查询到 What-If", "QUERY & REASONING")
    add_rect(slide, 0.65, 1.45, 12.03, 0.82, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.85, 1.64, 11.63, 0.42,
             "问题拆解 → 本体匹配 / 消歧 → SQL 生成 → 对抗审查 → 执行 → 结果验证",
             size=15, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 2.38, 11.85, 0.25,
             "Ontology-RAG 贯穿查询过程；QueryEngine 支持多轮 Tool-use 与失败修复循环。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    add_card(slide, 0.65, 2.93, 3.85, 2.95, "时空推理", [
        "地图 + 3D 实体图谱 + 时间轴",
        "关联探索最多 5 跳",
        "AI 沙盘、调查图层与 OSINT",
    ], CYAN, title_size=17, body_size=12)
    add_card(slide, 4.74, 2.93, 3.85, 2.95, "事理图谱", [
        "事件为节点，逻辑关系为边",
        "因果 / 顺承 / 条件 / 阻碍",
        "因果链 / 演化树 / 跨域网络",
    ], BLUE, title_size=17, body_size=12)
    add_card(slide, 8.83, 2.93, 3.85, 2.95, "反事实因果推断", [
        "SQL 改写 / LLM 估算 / 本体推理",
        "因果图展示方向与影响量级",
        "仅 SELECT，可通过 API / MCP 调用",
    ], PURPLE, title_size=16, body_size=11.8)
    add_text(slide, 0.72, 6.22, 11.85, 0.5,
             "注意：文档说明部分查询工作流属于 Prompt 级约束，可靠性需要真实任务 PoC 验证。",
             size=12, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)

    # 08 开放总览
    slide = new_slide(prs, "对外服务：OSDK + OMCP + Open API", "OPEN SERVICES")
    add_card(slide, 0.65, 1.45, 3.85, 3.65, "OSDK", [
        "TypeScript / Python / Java",
        "按主题域生成 SDK ZIP",
        "固定运行时 + 本域元数据包",
        "对象查询 / 聚合 / 遍历 / 图探索",
        "baseUrl + ontologyId + token",
    ], CYAN, title_size=22, body_size=12)
    add_card(slide, 4.74, 1.45, 3.85, 3.65, "OMCP", [
        "POST /api/mcp",
        "Streamable HTTP / JSON-RPC 2.0",
        "客户端 mcp.json + Curl 示例",
        "对象 / SQL / 知识 / 图谱 / 推理",
        "规则 / Action / 审批 / 构建工具",
    ], BLUE, title_size=22, body_size=12)
    add_card(slide, 8.83, 1.45, 3.85, 3.65, "Open API", [
        "OpenAPI 3.0.3：/api/docs",
        "Swagger UI：/docs",
        "当前规范列出 28 个路径",
        "Bearer Token 认证",
        "Token 或请求头指定主题域",
    ], PURPLE, title_size=22, body_size=12)
    add_rect(slide, 0.65, 5.42, 12.03, 0.72, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.9, 5.6, 11.55, 0.34,
             "共享 Token、主题域、安全与权限治理；面向不同消费者，而非三套独立业务逻辑。",
             size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.43, 11.8, 0.3,
             "业务集成优先 OSDK / REST；外部 Agent 优先 OMCP；接口自动化可直接使用 OpenAPI。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 09 MCP 工具
    slide = new_slide(prs, "OMCP 工具版图：先分清核心工具与管理工具", "MCP TOOL LANDSCAPE",
                      source="来源：/mcp-docs 当前工具参考页；实际可用范围以当前 Token 的 tools/list 返回为准。")
    groups = [
        ("查询与数据", "query_objects\nquery_object_metrics\ntraverse_objects / query_graph", CYAN),
        ("SQL 与问数", "generate_sql / execute_sql\ngenerate_sql_flash / ask", BLUE),
        ("知识与推理", "retrieve_knowledge\nreason_with_knowledge\nanalyze_counterfactual", PURPLE),
        ("规则与 Action", "evaluate_rules / list_actions\nexecute_action / resume_action\napprovals / executions", ORANGE),
        ("建模与发布", "实体 / 属性 / 关系管理\n构建 / 提案 / 版本 / Release\n逆向建模 / OKF 导入", GREEN),
        ("主题域与数据集", "list_domains / create_domain\nlist_datasets\nentity_data_binding", CYAN),
    ]
    for i, (title, body, color) in enumerate(groups):
        row, col = divmod(i, 3)
        add_card(slide, 0.65 + col * 4.08, 1.45 + row * 2.1, 3.85, 1.8,
                 title, body, color, title_size=14.5, body_size=10.8)
    add_rect(slide, 0.65, 5.82, 12.03, 0.7, fill=PANEL_2, line=ORANGE)
    add_text(slide, 0.9, 5.94, 11.55, 0.42,
             "口径差异：工具参考页列出 78 个名称；实战案例写“自动发现 28 个工具”。",
             size=13, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.66, 11.8, 0.22,
             "不要把 78 个都视为应对外开放；建议只向 Agent 暴露任务必需的白名单工具。",
             size=10.8, color=MUTED, align=PP_ALIGN.CENTER)

    # 10 OpenAPI
    slide = new_slide(prs, "Open API：28 个路径与 Action 生命周期", "OPENAPI BREAKDOWN",
                      source="来源：https://dtontology.antdigital.com/api/docs，OpenAPI 3.0.3，DTOntology SDK API。")
    groups = [
        ("问数与 SQL", "ask / ask-stream\ngenerate-sql-flash", CYAN),
        ("对象与图", "objects/query / metrics\nobjects/traverse / graph", BLUE),
        ("本体与知识", "ontology/metadata / lookup\nknowledge/retrieve / documents", PURPLE),
        ("推理与搜索", "counterfactual/analyze\nsearch", GREEN),
    ]
    for i, (title, body, color) in enumerate(groups):
        add_card(slide, 0.65 + i * 3.04, 1.45, 2.83, 1.8,
                 title, body, color, title_size=14, body_size=10.8)
    add_text(slide, 0.72, 3.58, 4.0, 0.3, "Action 闭环接口", size=16, color=ORANGE, bold=True)
    steps = ["preflight", "dry-run", "execute", "resume", "approvals", "executions", "rollback"]
    for i, label in enumerate(steps):
        x = 0.65 + i * 1.72
        add_rect(slide, x, 4.1, 1.5, 0.68, fill=PANEL_2, line=ORANGE if i in (0, 1, 6) else LINE)
        add_text(slide, x, 4.28, 1.5, 0.28, label, size=10.5, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER, font=MONO)
        if i < len(steps) - 1:
            add_text(slide, x + 1.48, 4.25, 0.24, 0.28, "→", size=14, color=ORANGE,
                     align=PP_ALIGN.CENTER)
    add_rect(slide, 0.65, 5.18, 12.03, 0.88, fill=PANEL, line=LINE)
    add_text(slide, 0.92, 5.36, 11.5, 0.48,
             "接口层已覆盖：前置校验 → 预演 → 执行 → 恢复 → 审批 → 执行记录 → 回滚",
             size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.35, 11.8, 0.35,
             "实际事务边界、外部系统写回和补偿机制，仍需结合具体 Action 做测试。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 11 案例
    slide = new_slide(prs, "实战案例：家居零售销售智能体", "END-TO-END CASE")
    steps = [
        ("01", "创建主题域", "销售分析"),
        ("02", "注册数据源", "产品 + 业绩表"),
        ("03", "AI 本体建模", "6 实体 / 15 术语"),
        ("04", "定义指标", "GMV / 客单价 / 退货率"),
        ("05", "外部 Agent 接入", "MCP + Bearer Token"),
        ("06", "业务分析", "查询 / 归因 / 反事实"),
    ]
    for i, (num, title, body) in enumerate(steps):
        x = 0.65 + i * 2.0
        add_rect(slide, x, 1.45, 1.78, 1.55, fill=PANEL, line=CYAN if i < 4 else BLUE)
        add_text(slide, x + 0.15, 1.62, 0.4, 0.3, num, size=15, color=CYAN, bold=True)
        add_text(slide, x + 0.15, 2.02, 1.48, 0.3, title, size=11.8, color=WHITE, bold=True)
        add_text(slide, x + 0.15, 2.48, 1.48, 0.25, body, size=9.8, color=MUTED)
        if i < 5:
            add_text(slide, x + 1.76, 2.03, 0.25, 0.3, "→", size=13, color=CYAN)
    data = [
        ["业务问题", "典型工具调用路径"],
        ["查 GMV / 退货率 / 排名", "ontology_lookup → generate_sql → execute_sql"],
        ["分析爆款产品", "retrieve_knowledge → generate_sql → execute_sql"],
        ["折扣变化对 GMV 的影响", "analyze_counterfactual"],
        ["业绩下滑与促销建议", "generate_sql → reason_with_knowledge"],
    ]
    add_table(slide, 0.65, 3.35, 12.03, 2.85, data, [4.0, 8.03], font_size=11.5)
    add_text(slide, 0.72, 6.43, 11.85, 0.3,
             "架构结论：DTOntology 提供本体与数据能力；外部 Agent 负责规划、任务组织与最终回答。",
             size=12, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 12 安全与边界
    slide = new_slide(prs, "安全治理与当前产品边界", "SECURITY & LIMITS")
    add_card(slide, 0.65, 1.45, 5.85, 4.45, "安全与治理", [
        "用户、角色、权限组；数据行级 / 列级权限",
        "Bearer Token / JWT 身份认证",
        "问数仅 SELECT；模板变量替换防注入",
        "AI 提案人工审核；本体版本快照与回滚",
        "执行日志追踪；MCP / REST 经过安全治理网关",
    ], CYAN, title_size=18, body_size=12.5)
    add_card(slide, 6.77, 1.45, 5.91, 4.45, "当前边界 / 待验证", [
        "本体评测、本体运营显示待开放",
        "自定义 Agent 编排不是当前产品重点",
        "部分数据源仍属规划中",
        "MCP 工具数量存在 78 / 28 两种文档口径",
        "SLA、并发、部署、价格、事务与补偿需确认",
    ], ORANGE, title_size=18, body_size=12.5)
    add_text(slide, 0.72, 6.18, 11.85, 0.55,
             "安全声明需要通过越权、注入、行列权限、Action 审批与回滚测试验证，不能只依据文档验收。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 13 对我们的启示
    slide = new_slide(prs, "对我们本体平台建设的启示", "IMPLICATIONS")
    add_text(slide, 0.72, 1.43, 5.6, 0.32, "值得直接借鉴", size=17, color=CYAN, bold=True)
    add_card(slide, 0.65, 1.92, 5.85, 4.18, "平台设计", [
        "对象、关系、指标、术语、规则、函数、Action 一等建模",
        "手动 + 逆向 + AI + OKF 的多种知识生产路径",
        "OSDK / MCP / OpenAPI 共享权限与安全内核",
        "Action 预检、预演、审批、恢复与回滚",
        "外部 Agent 解耦，平台专注本体能力供给",
    ], CYAN, title_size=16, body_size=12)
    add_text(slide, 6.85, 1.43, 5.6, 0.32, "我们需要补齐", size=17, color=ORANGE, bold=True)
    add_card(slide, 6.77, 1.92, 5.91, 4.18, "运维场景", [
        "跨系统统一 ID、权威来源与证据溯源",
        "面向 Agent 的最小必要上下文包",
        "本体、Skill、Action 分层评测与回归",
        "高风险运维动作的审批与补偿机制",
        "明确的数据时效、性能与可用性指标",
    ], ORANGE, title_size=16, body_size=12)
    add_text(slide, 0.72, 6.38, 11.85, 0.35,
             "不要复制全部功能；优先复用“对象查询 + 关系遍历 + 知识检索 + 受控 Action”支撑排障。",
             size=12, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 14 下一步
    slide = new_slide(prs, "下一步：把资料调研转成可验证的方案", "NEXT STEPS")
    items = [
        ("01", "功能矩阵", "已上线 / 待开放 / 规划中 / 待验证", CYAN),
        ("02", "接口清单", "OpenAPI 28 路径 + 实测 tools/list", BLUE),
        ("03", "模型映射", "DTOntology 概念 ↔ 运维对象与动作", PURPLE),
        ("04", "运维 PoC", "告警 → 服务 → 依赖 → 变更 → 工单", GREEN),
        ("05", "安全测试", "越权 / 注入 / 权限 / 审批 / 回滚", ORANGE),
        ("06", "能力测试", "实体 / 多跳 / NL2SQL / 引用 / 推理", CYAN),
    ]
    for i, (num, title, body, color) in enumerate(items):
        row, col = divmod(i, 3)
        add_card(slide, 0.65 + col * 4.08, 1.45 + row * 2.05, 3.85, 1.72,
                 title, body, color, num, title_size=15, body_size=11.2)
    add_rect(slide, 0.65, 5.8, 12.03, 0.65, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.9, 5.95, 11.55, 0.34,
             "推荐 PoC：一条告警关联服务与最近变更，生成排障证据包，再执行一个可回滚的受控动作。",
             size=12.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    # 15 来源
    slide = new_slide(prs, "资料来源与使用说明", "SOURCES")
    sources = [
        ("平台首页", "https://dtontology.antdigital.com/"),
        ("用户文档", "https://dtontology.antdigital.com/user-guide"),
        ("MCP 服务文档", "https://dtontology.antdigital.com/mcp-docs"),
        ("OpenAPI 3.0.3", "https://dtontology.antdigital.com/api/docs"),
        ("Swagger UI", "https://dtontology.antdigital.com/docs"),
    ]
    for i, (name, url) in enumerate(sources):
        y = 1.45 + i * 0.85
        add_rect(slide, 0.65, y, 12.03, 0.66, fill=PANEL, line=LINE)
        add_text(slide, 0.93, y + 0.16, 2.4, 0.28, name, size=13, color=CYAN, bold=True)
        add_text(slide, 3.25, y + 0.16, 9.05, 0.28, url, size=12, color=TEXT, font=MONO)
    add_rect(slide, 0.65, 5.93, 12.03, 0.63, fill=PANEL_2, line=ORANGE)
    add_text(slide, 0.9, 6.07, 11.55, 0.35,
             "调研时间：2026-11-30；PPT 制作：2026-12-01。功能与接口以当前环境、版本和权限为准。",
             size=11.5, color=ORANGE, align=PP_ALIGN.CENTER)

    prs.save(OUT_FILE)
    print(f"Generated: {OUT_FILE}")
    print(f"Slides: {len(prs.slides)}")
    print(f"Size: {OUT_FILE.stat().st_size} bytes")


if __name__ == "__main__":
    build()
