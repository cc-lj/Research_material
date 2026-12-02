"""生成《业界本体平台调研分析》汇报 PPT。"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT_DIR = Path(__file__).resolve().parent
OUT_FILE = OUT_DIR / "业界本体平台调研分析.pptx"

W, H = 13.333, 7.5
FONT = "Microsoft YaHei"
MONO = "Consolas"

BG = "0B1220"
PANEL = "111C30"
PANEL_2 = "16243B"
WHITE = "F4F7FB"
TEXT = "D7E0EC"
MUTED = "91A0B5"
CYAN = "39D5C5"
BLUE = "6B9BFF"
ORANGE = "FFB86B"
PURPLE = "B99CFF"
GREEN = "70D6A4"
RED = "FF8E9E"
LINE = "263751"


def rgb(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def add_rect(slide, x, y, w, h, fill=PANEL, line=None, radius=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(fill)
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(0.8)
    else:
        shp.line.fill.background()
    if radius:
        try:
            shp.adjustments[0] = 0.08
        except (IndexError, ValueError):
            pass
    return shp


def add_line(slide, x1, y1, x2, y2, color=LINE, width=1.2, arrow=False):
    line = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    line.line.color.rgb = rgb(color)
    line.line.width = Pt(width)
    if arrow:
        from pptx.oxml.xmlchemy import OxmlElement

        ln = line.line._get_or_add_ln()
        tail = OxmlElement("a:tailEnd")
        tail.set("type", "triangle")
        tail.set("w", "sm")
        tail.set("len", "sm")
        ln.append(tail)
    return line


def add_text(
    slide,
    x,
    y,
    w,
    h,
    text,
    size=16,
    color=TEXT,
    bold=False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    font=FONT,
    margin=0,
    line_spacing=1.08,
):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    return box


def add_paragraphs(slide, x, y, w, h, items, size=14, color=TEXT, bullet=True, gap=5):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        p.line_spacing = 1.08
        if isinstance(item, tuple):
            lead, body = item
            r = p.add_run()
            r.text = ("• " if bullet else "") + lead
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = True
            r.font.color.rgb = rgb(WHITE)
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(size)
            r2.font.color.rgb = rgb(color)
        else:
            r = p.add_run()
            r.text = ("• " if bullet else "") + item
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = rgb(color)
    return box


def add_pill(slide, x, y, w, text, color=CYAN, fill=PANEL_2, size=10.5):
    add_rect(slide, x, y, w, 0.3, fill=fill, line=color)
    add_text(slide, x, y + 0.005, w, 0.28, text, size=size, color=color, bold=True,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def add_card(slide, x, y, w, h, title, body=None, accent=CYAN, number=None,
             title_size=16, body_size=12.5):
    add_rect(slide, x, y, w, h, fill=PANEL, line=LINE)
    add_rect(slide, x, y, 0.055, h, fill=accent, radius=False)
    tx = x + 0.22
    if number is not None:
        add_text(slide, tx, y + 0.15, 0.48, 0.4, str(number), size=21, color=accent, bold=True)
        tx += 0.52
    add_text(slide, tx, y + 0.17, w - (tx - x) - 0.18, 0.38, title,
             size=title_size, color=WHITE, bold=True)
    if body:
        if isinstance(body, list):
            add_paragraphs(slide, x + 0.22, y + 0.68, w - 0.43, h - 0.8, body,
                           size=body_size, color=MUTED, gap=3)
        else:
            add_text(slide, x + 0.22, y + 0.67, w - 0.43, h - 0.8, body,
                     size=body_size, color=MUTED)


def new_slide(prs, title=None, kicker=None, source=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, W, H, fill=BG, radius=False)
    if title:
        add_rect(slide, 0.62, 0.47, 0.06, 0.55, fill=CYAN, radius=False)
        if kicker:
            add_text(slide, 0.83, 0.33, 5.8, 0.25, kicker.upper(), size=9.5, color=CYAN, bold=True)
        add_text(slide, 0.82, 0.57, 11.8, 0.52, title, size=27, color=WHITE, bold=True)
        add_line(slide, 0.65, 1.19, 12.68, 1.19, color=LINE, width=0.8)
    if source:
        add_text(slide, 0.65, 7.08, 11.6, 0.2, source, size=8, color=MUTED)
    add_text(slide, 12.2, 7.08, 0.48, 0.2, f"{len(prs.slides):02d}", size=8.5,
             color=MUTED, align=PP_ALIGN.RIGHT)
    return slide


def add_table(slide, x, y, w, h, data, col_widths, font_size=10.5):
    rows, cols = len(data), len(data[0])
    shape = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    table = shape.table
    for i, cw in enumerate(col_widths):
        table.columns[i].width = Inches(cw)
    table.rows[0].height = Inches(0.48)
    for r in range(1, rows):
        table.rows[r].height = Inches((h - 0.48) / (rows - 1))
    for r, row in enumerate(data):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.text = value
            cell.margin_left = cell.margin_right = Inches(0.1)
            cell.margin_top = cell.margin_bottom = Inches(0.06)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(PANEL_2 if r == 0 else (PANEL if r % 2 else "0F192B"))
            cell.border_left = None
            for p in cell.text_frame.paragraphs:
                p.line_spacing = 1.0
                for run in p.runs:
                    run.font.name = FONT
                    run.font.size = Pt(font_size if r else font_size + 0.5)
                    run.font.bold = r == 0 or c == 0
                    run.font.color.rgb = rgb(WHITE if r == 0 or c == 0 else TEXT)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    return table


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "业界本体平台调研分析"
    prs.core_properties.subject = "功能版图、服务方式、蚂蚁参考与运维落地建议"
    prs.core_properties.author = "OpenCode"
    prs.core_properties.keywords = "Ontology, 本体, 知识图谱, MCP, REST, Agent"

    # 01 封面
    slide = new_slide(prs)
    add_rect(slide, 0, 0, W, H, fill=BG, radius=False)
    add_rect(slide, 0.7, 0.65, 1.35, 0.34, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.7, 0.67, 1.35, 0.28, "调研汇报", size=11, color=CYAN,
             bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.72, 1.55, 10.9, 0.82, "业界本体平台调研分析", size=38, color=WHITE, bold=True)
    add_text(slide, 0.75, 2.55, 10.8, 0.45, "功能版图  ·  服务方式  ·  蚂蚁参考  ·  运维落地建议",
             size=19, color=TEXT)
    add_rect(slide, 0.75, 3.35, 11.75, 1.55, fill=PANEL, line=LINE)
    add_text(slide, 1.03, 3.65, 11.1, 0.42,
             "从“运维智能体 Skill 开发”转向“企业业务本体底座”",
             size=22, color=CYAN, bold=True)
    add_text(slide, 1.03, 4.22, 10.95, 0.34,
             "核心问题：业界有哪些能力？本体怎样对业务系统与 Agent 提供服务？",
             size=14, color=MUTED)
    add_text(slide, 0.75, 6.56, 5.5, 0.25, "2026.11  |  调研与架构建议", size=11, color=MUTED)
    # 装饰性语义网络
    nodes = [(10.6, 0.75, CYAN), (11.75, 1.05, BLUE), (12.25, 0.45, PURPLE),
             (11.25, 5.75, BLUE), (12.2, 6.25, CYAN), (10.45, 6.45, ORANGE)]
    for a, b in [(0, 1), (1, 2), (3, 4), (3, 5), (4, 5)]:
        add_line(slide, nodes[a][0] + 0.12, nodes[a][1] + 0.12,
                 nodes[b][0] + 0.12, nodes[b][1] + 0.12, color=LINE, width=1.2)
    for x, y, c in nodes:
        shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.24), Inches(0.24))
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(c); shp.line.fill.background()

    # 02 核心结论
    slide = new_slide(prs, "先给结论：本体不是“另一张图”", "EXECUTIVE SUMMARY")
    add_card(slide, 0.65, 1.5, 3.85, 2.15, "本体 ≠ 知识图谱",
             ["知识图谱偏事实存储与查询", "企业本体还承载规则、动作与权限", "目标是形成可运行的业务语义层"], CYAN, "01")
    add_card(slide, 4.74, 1.5, 3.85, 2.15, "服务 ≠ 只有 REST",
             ["业务应用：REST / GraphQL / SDK", "语义查询：SPARQL", "AI Agent：MCP / CLI / Skill"], BLUE, "02")
    add_card(slide, 8.83, 1.5, 3.85, 2.15, "价值 ≠ 只做问答",
             ["从统一语义到跨系统关联", "从证据查询到规则推理", "从理解业务到受控执行"], ORANGE, "03")
    add_rect(slide, 0.65, 4.02, 12.03, 2.28, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.96, 4.32, 11.4, 0.36, "推荐的总体形态", size=14, color=CYAN, bold=True)
    add_text(slide, 0.96, 4.87, 11.25, 0.78,
             "统一本体模型 + 数据源映射 + 版本与权限治理\n+ 对象/关系/函数/动作运行服务 + 多协议接入",
             size=22, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.96, 5.85, 11.25, 0.25,
             "REST、SPARQL、MCP 应是同一套底层能力的适配器，而不是三套独立系统。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 03 业界使用方式
    slide = new_slide(prs, "业界本体怎么用：五类典型场景", "HOW ONTOLOGY IS USED")
    cards = [
        ("统一业务语义", "把数据库字段、系统概念翻译成应用、服务、订单、客户等业务对象。", CYAN),
        ("跨系统关联查询", "按统一 ID 和关系连接 CMDB、监控、变更、工单等系统，支持多跳分析。", BLUE),
        ("规则约束与推理", "校验必填、状态和基数约束；基于已声明关系推导影响范围与候选根因。", PURPLE),
        ("Agent 业务上下文", "提供可发现、可查询、可追溯的对象、关系、证据、定义与版本。", GREEN),
        ("受控业务执行", "将重启、回滚、审批、工单等封装为 Action，带前置条件、权限与审计。", ORANGE),
    ]
    positions = [(0.65, 1.48, 3.85), (4.74, 1.48, 3.85), (8.83, 1.48, 3.85),
                 (2.70, 4.05, 3.85), (6.79, 4.05, 3.85)]
    for i, ((title, body, color), (x, y, w)) in enumerate(zip(cards, positions), 1):
        add_card(slide, x, y, w, 2.12, title, body, color, f"{i:02d}", body_size=12.2)
    add_text(slide, 0.75, 6.45, 11.85, 0.35,
             "演进方向：语义描述  →  数据连接  →  推理决策  →  业务行动",
             size=16, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 04 分工
    slide = new_slide(prs, "本体与 RAG、Memory、Skill、Tool 的分工", "BOUNDARIES")
    add_rect(slide, 4.5, 2.35, 4.3, 2.2, fill=PANEL_2, line=CYAN)
    add_text(slide, 4.8, 2.7, 3.7, 0.45, "Ontology  本体", size=24, color=CYAN, bold=True,
             align=PP_ALIGN.CENTER)
    add_text(slide, 4.88, 3.35, 3.55, 0.7,
             "业务世界是什么\n对象如何关联 · 允许做什么", size=16, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER)
    around = [
        (0.65, 1.48, "RAG", "检索非结构化证据\n解决“资料里怎么说”", BLUE),
        (9.03, 1.48, "Memory", "保存用户、会话与历史状态\n解决“之前发生过什么”", PURPLE),
        (0.65, 4.75, "Skill", "沉淀完成某类任务的方法\n解决“这类任务怎么做”", GREEN),
        (9.03, 4.75, "Tool / Action", "调用系统、写回与执行\n解决“如何真正完成动作”", ORANGE),
    ]
    for x, y, title, body, color in around:
        add_card(slide, x, y, 3.65, 1.65, title, body, color, title_size=18, body_size=12)
    add_text(slide, 4.45, 5.18, 4.45, 0.8,
             "Agent 负责理解目标、规划与选择\n本体为多个 Agent 提供共享业务底座",
             size=13, color=MUTED, align=PP_ALIGN.CENTER)
    for x1, y1, x2, y2 in [(4.5, 2.85, 4.05, 2.3), (8.8, 2.85, 9.03, 2.3),
                            (4.5, 4.1, 4.05, 5.0), (8.8, 4.1, 9.03, 5.0)]:
        add_line(slide, x1, y1, x2, y2, color=LINE, width=1.2)

    # 05 平台对比
    slide = new_slide(prs, "代表平台对比：两条路线正在汇合", "PLATFORM LANDSCAPE",
                      source="来源：各产品官方文档；DTOntology 信息来自登录后用户文档、MCP 服务文档与 OpenAPI 3.0.3。")
    data = [
        ["平台", "主要定位", "核心能力", "对外服务"],
        ["Palantir Foundry", "业务操作本体 / 数字孪生", "对象、关系、接口、Action、Function、动态权限、流程与写回", "REST、OSDK、OpenAPI\nOntology MCP、WebSocket"],
        ["TQ Data Foundation", "标准化本体与数据治理", "RDF/OWL/SKOS/SHACL、版本审核、约束、血缘、协作", "REST、SPARQL、GraphQL\nMCP、Python SDK"],
        ["Stardog", "知识图谱 / 语义层", "虚拟图、数据联邦、推理、可视化建模、图探索", "SPARQL、GraphQL、REST\nSQL、Python、Java、CLI"],
        ["Graphwise\nPoolParty / GraphDB", "词表、本体与知识图谱", "SKOS、多语言词表、审核、文本挖掘、GraphRAG", "SPARQL、平台 API\nGraphDB MCP、导入导出"],
        ["蚂蚁数科\nDTOntology", "企业本体建模与安全语义查询", "正/逆向/AI 建模、OKF、指标、规则、Action、事理图谱、反事实推理", "OSDK（TS/Py/Java）、OMCP\nOpenAPI / Swagger"],
    ]
    add_table(slide, 0.65, 1.42, 12.03, 4.95, data, [2.0, 2.25, 4.55, 3.23], font_size=10.2)
    add_text(slide, 0.72, 6.55, 11.9, 0.32,
             "传统语义治理平台正在补 Agent 接入；业务操作本体正在强化知识生产与持续评测。",
             size=13, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 06 功能版图
    slide = new_slide(prs, "本体平台功能版图：不仅是建模和展示", "CAPABILITY MAP")
    modules = [
        ("01  本体建模", ["对象 / 属性 / 关系", "状态 / 事件 / 接口", "规则 / Function / Action"], CYAN),
        ("02  数据连接", ["DB / API / 文档 / 代码", "映射与实体 ID 对齐", "虚拟查询 / 物化 / CDC"], BLUE),
        ("03  AI 辅助构建", ["候选对象与关系发现", "SQL / 文档语义萃取", "证据保留 + 专家审核"], PURPLE),
        ("04  质量与推理", ["Schema 与 SHACL 校验", "一致性 / 冲突检测", "关系推理 / 影响分析"], GREEN),
        ("05  治理与发布", ["Owner / 审核 / 版本", "权限 / 审计 / 血缘", "差异比较 / 回滚"], ORANGE),
        ("06  运行与查询", ["对象搜索 / 关系遍历", "聚合 / 函数 / 动作", "事件订阅 / 写回"], CYAN),
        ("07  Agent 接入", ["Schema 发现 / 上下文包", "MCP / SDK / CLI / Skill", "最小必要 + 引用证据"], BLUE),
        ("08  评测与运维", ["语义 / 多跳 / 动作测试", "Trace 与失败归因", "性能 / 回归 / 监控"], PURPLE),
    ]
    for i, (title, body, color) in enumerate(modules):
        row, col = divmod(i, 4)
        add_card(slide, 0.65 + col * 3.04, 1.45 + row * 2.52, 2.83, 2.2,
                 title, body, color, title_size=14.5, body_size=11.4)
    add_text(slide, 0.7, 6.57, 11.9, 0.28,
             "建议按“模型—连接—治理—运行—接入—评测”验收，而不是只验收图谱页面。",
             size=13, color=MUTED, align=PP_ALIGN.CENTER)

    # 07 Palantir
    slide = new_slide(prs, "Palantir：从语义本体走向业务操作本体", "DEEP DIVE · PALANTIR",
                      source="来源：Palantir Foundry Ontology、Functions、Ontology SDK 与 Ontology MCP 官方文档。")
    add_card(slide, 0.65, 1.48, 3.85, 2.25, "Semantic  语义",
             ["Object / Property / Link", "Interface 支持对象多态", "连接数据集、虚拟表与模型"], CYAN)
    add_card(slide, 4.74, 1.48, 3.85, 2.25, "Kinetic  行动",
             ["Action 定义受控业务变更", "Function 承载业务逻辑", "写回本体或外部业务系统"], ORANGE)
    add_card(slide, 8.83, 1.48, 3.85, 2.25, "Dynamic Security  安全",
             ["对象、属性与行动权限", "按用户与应用范围裁剪", "治理、血缘和审计贯穿运行"], PURPLE)
    add_text(slide, 0.72, 4.08, 4.0, 0.3, "值得借鉴的闭环", size=14, color=CYAN, bold=True)
    steps = ["数据接入", "对象与关系", "函数与动作", "应用 / Agent", "反馈写回"]
    for i, label in enumerate(steps):
        x = 0.72 + i * 2.39
        add_rect(slide, x, 4.65, 1.95, 0.72, fill=PANEL_2, line=LINE)
        add_text(slide, x, 4.82, 1.95, 0.3, label, size=13, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER)
        if i < len(steps) - 1:
            add_text(slide, x + 1.98, 4.79, 0.36, 0.32, "→", size=20, color=CYAN,
                     align=PP_ALIGN.CENTER)
    add_rect(slide, 0.72, 5.78, 11.88, 0.66, fill=PANEL, line=LINE)
    add_text(slide, 0.93, 5.95, 11.45, 0.3,
             "关键启发：如果 Agent 需要“办事”，Action、权限、审批和写回应进入平台的一等模型。",
             size=13.5, color=TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 08 服务方式
    slide = new_slide(prs, "本体如何对外服务：多协议、同一套运行内核", "SERVICE CHANNELS")
    channels = [
        ("REST / OpenAPI", "业务系统、后端服务", "对象 CRUD、搜索、遍历、Action", CYAN),
        ("SPARQL", "语义开发、图分析", "标准化复杂图查询与推理", BLUE),
        ("GraphQL", "前端与应用开发", "按需返回对象结构，减少过度取数", PURPLE),
        ("SDK", "Python / Java / TS", "类型安全、封装鉴权与分页", GREEN),
        ("MCP Server", "AI Agent / Coding Agent", "工具发现、受控查询与动作", ORANGE),
        ("CLI / Skill", "运维人员、任务型 Agent", "固定任务入口与使用方法沉淀", CYAN),
        ("事件订阅", "自动化系统", "WebSocket / Webhook / 消息通知", BLUE),
        ("批量交换", "数据平台与迁移", "RDF / OWL / JSON-LD / CSV", PURPLE),
    ]
    for i, (title, consumer, body, color) in enumerate(channels):
        row, col = divmod(i, 4)
        x, y = 0.65 + col * 3.04, 1.45 + row * 2.47
        add_card(slide, x, y, 2.83, 2.12, title, None, color, title_size=14)
        add_text(slide, x + 0.22, y + 0.68, 2.4, 0.3, consumer, size=10.5, color=color, bold=True)
        add_text(slide, x + 0.22, y + 1.12, 2.38, 0.7, body, size=11.2, color=MUTED)
    add_text(slide, 0.72, 6.47, 11.85, 0.35,
             "不要为每种协议重复实现业务逻辑；协议层只负责适配，权限、版本、审计统一下沉。",
             size=13, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 09 架构
    slide = new_slide(prs, "推荐参考架构：管理面、数据面、Agent 面分离", "REFERENCE ARCHITECTURE")
    # consumers
    consumers = [("业务应用", 0.7), ("语义 / 数据人员", 3.65), ("AI Agent", 6.6), ("自动化系统", 9.55)]
    for label, x in consumers:
        add_rect(slide, x, 1.42, 2.55, 0.56, fill=PANEL_2, line=LINE)
        add_text(slide, x, 1.56, 2.55, 0.25, label, size=12.5, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 2.1, 2.0, 0.25, "接入适配层", size=11, color=CYAN, bold=True)
    add_rect(slide, 0.7, 2.42, 11.4, 0.65, fill=PANEL, line=LINE)
    add_text(slide, 0.85, 2.59, 11.1, 0.28,
             "REST / OpenAPI     SPARQL / GraphQL     SDK     MCP / CLI / Skill     事件订阅",
             size=13.5, color=TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 3.2, 2.0, 0.25, "统一运行服务", size=11, color=CYAN, bold=True)
    add_rect(slide, 0.7, 3.52, 11.4, 0.84, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.9, 3.69, 11.0, 0.42,
             "对象查询  ·  关系遍历  ·  规则推理  ·  Function  ·  Action  ·  上下文包",
             size=15, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    # governance rail
    add_rect(slide, 12.28, 1.42, 0.42, 4.9, fill="182A3E", line=PURPLE)
    add_text(slide, 12.36, 1.62, 0.22, 4.5, "版\n本\n·\n权\n限\n·\n审\n计\n·\n血\n缘",
             size=10, color=PURPLE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 4.5, 2.0, 0.25, "存储与索引", size=11, color=CYAN, bold=True)
    add_rect(slide, 0.7, 4.82, 11.4, 0.63, fill=PANEL, line=LINE)
    add_text(slide, 0.9, 4.98, 11.0, 0.28,
             "对象库  /  图存储  /  搜索与向量索引  /  缓存  /  查询路由",
             size=13, color=TEXT, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 5.58, 2.0, 0.25, "权威数据源", size=11, color=CYAN, bold=True)
    add_rect(slide, 0.7, 5.9, 11.4, 0.63, fill=PANEL, line=LINE)
    add_text(slide, 0.9, 6.07, 11.0, 0.28,
             "CMDB  ·  监控  ·  变更  ·  工单  ·  数据库  ·  API  ·  文档与代码",
             size=13, color=TEXT, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.7, 11.3, 0.25,
             "数据策略：热数据物化，冷数据按需虚拟查询；明确每个字段的权威来源与更新时间。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 10 REST API
    slide = new_slide(prs, "面向业务应用：REST API 参考设计", "API DESIGN · APPLICATION")
    add_card(slide, 0.65, 1.45, 5.7, 1.25, "模型与管理面", None, CYAN, title_size=15)
    add_text(slide, 0.9, 1.98, 5.2, 0.55,
             "GET   /v1/ontologies/{ns}/schema\nPOST  /v1/ontologies/{ns}/versions:publish",
             size=12, color=TEXT, font=MONO)
    add_card(slide, 0.65, 2.88, 5.7, 1.52, "对象与关系数据面", None, BLUE, title_size=15)
    add_text(slide, 0.9, 3.42, 5.2, 0.78,
             "POST  /v1/ontologies/{ns}/objects/{type}:search\nGET   /v1/.../objects/{type}/{id}\nPOST  /v1/.../objects/{type}/{id}/links:traverse",
             size=11.3, color=TEXT, font=MONO)
    add_card(slide, 0.65, 4.58, 5.7, 1.52, "函数与动作", None, ORANGE, title_size=15)
    add_text(slide, 0.9, 5.12, 5.2, 0.78,
             "POST  /v1/functions/{name}:execute\nPOST  /v1/actions/{name}:validate\nPOST  /v1/actions/{name}:execute",
             size=11.5, color=TEXT, font=MONO)
    add_rect(slide, 6.65, 1.45, 6.03, 3.2, fill=PANEL, line=LINE)
    add_text(slide, 6.92, 1.68, 5.45, 0.35, "响应不仅返回 data", size=17, color=CYAN, bold=True)
    contract = [
        ("ontologyVersion", "答案使用哪版定义"),
        ("evidence / source", "事实来自哪里，可引用"),
        ("sourceTimestamps", "判断知识是否过期"),
        ("appliedPermissions", "记录裁剪与授权结果"),
        ("traceId / nextCursor", "审计、排障与分页"),
    ]
    add_paragraphs(slide, 6.92, 2.22, 5.3, 2.15, contract, size=12.2, color=MUTED, gap=5)
    add_rect(slide, 6.65, 4.87, 6.03, 1.23, fill=PANEL_2, line=LINE)
    add_text(slide, 6.92, 5.08, 5.45, 0.3, "Action 必须具备", size=14, color=ORANGE, bold=True)
    add_text(slide, 6.92, 5.52, 5.4, 0.4,
             "前置校验 · Dry-run · 幂等 · 审批 · 异步状态 · 审计",
             size=12.5, color=WHITE, bold=True)
    add_text(slide, 0.72, 6.46, 11.85, 0.35,
             "复杂对象过滤建议用 POST :search；不要直接把底层图查询语言暴露给所有业务调用方。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 11 Agent
    slide = new_slide(prs, "面向 Agent：MCP 是接入层，上下文契约更关键", "API DESIGN · AGENT",
                      source="参考：Palantir Ontology MCP、TopQuadrant MCP Server 官方文档。")
    add_rect(slide, 0.65, 1.45, 5.75, 3.25, fill=PANEL, line=LINE)
    add_text(slide, 0.92, 1.7, 5.15, 0.35, "建议提供的 MCP Tools", size=17, color=CYAN, bold=True)
    tools = [
        "ontology_search_schema",
        "ontology_get_object",
        "ontology_traverse_links",
        "ontology_run_governed_query",
        "ontology_build_context",
        "ontology_validate_action / execute_action",
    ]
    add_paragraphs(slide, 0.92, 2.25, 5.1, 2.15, tools, size=12.1, color=TEXT, gap=5)
    add_rect(slide, 6.67, 1.45, 6.01, 3.25, fill=PANEL, line=LINE)
    add_text(slide, 6.94, 1.7, 5.45, 0.35, "上下文包：最小必要 + 可追溯", size=17, color=BLUE, bold=True)
    add_text(slide, 6.94, 2.25, 5.25, 1.9,
             "输入：根对象、任务目的、遍历深度、证据开关\n\n输出：对象、关系、证据、定义版本、来源时间、\n权限裁剪结果、traceId",
             size=13, color=TEXT)
    add_rect(slide, 0.65, 4.98, 12.03, 1.12, fill=PANEL_2, line=ORANGE)
    add_text(slide, 0.92, 5.18, 11.5, 0.3, "安全边界", size=14, color=ORANGE, bold=True)
    add_text(slide, 0.92, 5.6, 11.45, 0.3,
             "先只读，后受控写；不开放任意 SPARQL Update；按 Agent 身份鉴权；高风险动作必须审批。",
             size=13, color=WHITE, bold=True)
    add_text(slide, 0.72, 6.43, 11.85, 0.4,
             "本体提供事实与关系，Skill 提供任务方法，Action 负责执行——三者组合而非互相替代。",
             size=13, color=CYAN, bold=True, align=PP_ALIGN.CENTER)

    # 12 蚂蚁 DTOntology 能力
    slide = new_slide(prs, "DTOntology：已确认的核心能力", "DEEP DIVE · DT ONTOLOGY",
                      source="来源：DTOntology 登录后用户文档《平台概览》《本体建模》《AI 本体建模》《安全规范》等章节。")
    add_card(slide, 0.65, 1.45, 5.85, 2.05, "建模与数据连接", [
        "正向手动 / 数据库逆向 / 文档 AI 建模",
        "OKF 导入；模型、指标、术语、关系、业务实体",
        "MySQL、PG、GaussDB、SQL Server、ClickHouse 等",
    ], CYAN, title_size=16, body_size=11.6)
    add_card(slide, 6.77, 1.45, 5.91, 2.05, "查询与知识增强", [
        "对象查询、指标聚合、关系遍历、图探索",
        "NL2SQL + QueryEngine 多轮 Tool-use",
        "Ontology-RAG：向量 + 图谱检索",
    ], BLUE, title_size=16, body_size=11.6)
    add_card(slide, 0.65, 3.75, 5.85, 2.05, "推理与业务行动", [
        "时空推理、事理图谱、反事实因果推断",
        "规则求值、Action 预检 / Dry-run / 执行 / 恢复",
        "审批列表、执行记录与执行回滚接口",
    ], ORANGE, title_size=16, body_size=11.6)
    add_card(slide, 6.77, 3.75, 5.91, 2.05, "治理与安全", [
        "版本快照、差异、回滚；AI 提案人工审核",
        "用户角色、数据行列级权限、Bearer Token",
        "只读 SQL、参数替换、执行日志与安全网关",
    ], PURPLE, title_size=16, body_size=11.6)
    add_rect(slide, 0.65, 6.06, 12.03, 0.55, fill=PANEL_2, line=ORANGE)
    add_text(slide, 0.9, 6.18, 11.55, 0.3,
             "当前边界：本体评测、本体运营显示待开放；自定义 Agent 编排不是当前产品重点。",
             size=12, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)

    # 13 DTOntology 开放服务
    slide = new_slide(prs, "DTOntology 对外开放：OSDK + OMCP + Open API", "DEEP DIVE · OPEN SERVICES",
                      source="来源：DTOntology《智能体赋能》《OSDK》、/mcp-docs 与 /api/docs（OpenAPI 3.0.3）。")
    add_card(slide, 0.65, 1.45, 3.85, 3.72, "OSDK", [
        "TypeScript / Python / Java",
        "按主题域生成类型与元数据包",
        "对象查询、聚合、关系遍历、图探索",
        "baseUrl + ontologyId + token 初始化",
    ], CYAN, title_size=19, body_size=12)
    add_card(slide, 4.74, 1.45, 3.85, 3.72, "OMCP", [
        "POST /api/mcp",
        "Streamable HTTP · JSON-RPC 2.0",
        "对象 / SQL / 本体 / 知识 / 推理工具",
        "规则、Action、审批与执行工具",
        "ask / generate_sql 支持进度通知",
    ], BLUE, title_size=19, body_size=11.7)
    add_card(slide, 8.83, 1.45, 3.85, 3.72, "Open API", [
        "OpenAPI 3.0.3：/api/docs",
        "Swagger UI：/docs",
        "当前文档列出 28 个路径",
        "对象、图、规则、Action、审批、知识",
        "Bearer Token + 主题域请求头",
    ], PURPLE, title_size=19, body_size=11.7)
    add_rect(slide, 0.65, 5.45, 12.03, 0.85, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.9, 5.61, 11.55, 0.45,
             "Action 接口已覆盖：preflight  ·  dry-run  ·  execute  ·  resume  ·  approvals  ·  executions  ·  rollback",
             size=12.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER, font=MONO)
    add_text(slide, 0.75, 6.52, 11.8, 0.3,
             "三种接入方式共享 Token、主题域与安全治理，不是三套独立业务逻辑。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 13 运维场景
    slide = new_slide(prs, "运维落地示例：一条告警如何走通闭环", "OPERATIONS WALKTHROUGH")
    flow = [
        ("01", "告警进入", "Alert 关联 Service", CYAN),
        ("02", "实体解析", "统一跨系统对象 ID", BLUE),
        ("03", "上下文构建", "依赖、Owner、运行环境", PURPLE),
        ("04", "证据关联", "近期变更、日志、历史工单", GREEN),
        ("05", "Skill 规划", "按排障方法生成候选路径", CYAN),
        ("06", "受控动作", "回滚 / 重启需校验与审批", ORANGE),
    ]
    for i, (num, title, body, color) in enumerate(flow):
        row, col = divmod(i, 3)
        x, y = 0.65 + col * 4.08, 1.45 + row * 2.08
        add_card(slide, x, y, 3.85, 1.75, title, body, color, num, title_size=15, body_size=11.8)
    add_rect(slide, 0.65, 5.78, 12.03, 0.7, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.9, 5.95, 11.5, 0.32,
             "最终写回：执行结果、有效证据、失败原因与新增知识候选 → 进入审核与回归评测。",
             size=13.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 0.75, 6.67, 11.8, 0.25,
             "先用一个高价值排障场景证明闭环，再扩展对象域与动作范围。",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 14 路线
    slide = new_slide(prs, "分阶段建设路线：先可用，再可执行，后自进化", "ROADMAP")
    phases = [
        ("P0", "可查询 · 可治理", ["核心对象、关系与 ID 对齐", "数据源映射与权威来源", "对象搜索、遍历、上下文包", "REST + SDK + 只读 MCP", "版本、权限、审计、测试集"], CYAN),
        ("P1", "可推理 · 可执行", ["规则约束与影响分析", "Function 与指标计算", "受控 Action、Dry-run、审批", "事件订阅与结果写回", "Skill 与本体联动"], ORANGE),
        ("P2", "可持续演进", ["代码 / SQL / 文档辅助构建", "候选知识证据与专家审核", "冲突口径与版本治理", "失败轨迹识别知识缺口", "本体 / Skill / Action 分层回归"], PURPLE),
    ]
    for i, (phase, title, body, color) in enumerate(phases):
        x = 0.65 + i * 4.08
        add_rect(slide, x, 1.48, 3.85, 4.85, fill=PANEL, line=color)
        add_pill(slide, x + 0.25, 1.75, 0.65, phase, color=color)
        add_text(slide, x + 0.25, 2.27, 3.35, 0.45, title, size=20, color=WHITE, bold=True)
        add_paragraphs(slide, x + 0.25, 3.0, 3.32, 2.65, body, size=12.5, color=TEXT, gap=9)
        add_text(slide, x + 0.25, 5.85, 3.3, 0.25,
                 ["先支撑排障查询闭环", "再开放低风险动作", "最后扩大自动化范围"][i],
                 size=11, color=color, bold=True)
    add_text(slide, 0.72, 6.57, 11.85, 0.3,
             "避免一开始建设“大而全”的全域本体；每个阶段都要绑定场景、验收指标和回归测试。",
             size=12.5, color=MUTED, align=PP_ALIGN.CENTER)

    # 15 原则与下一步
    slide = new_slide(prs, "建设原则与下一步", "DECISIONS & NEXT STEPS")
    principles = [
        ("权威来源优先", "明确谁是真值，避免对象库与源系统双写失控。", CYAN),
        ("权限运行时下沉", "不在 Prompt 里做权限；每次请求按真实身份裁剪。", BLUE),
        ("知识带版本和证据", "回答可复现、可引用、可判断是否过期。", PURPLE),
        ("读写分阶段开放", "先只读与治理查询，再开放白名单 Action。", ORANGE),
    ]
    for i, (title, body, color) in enumerate(principles):
        row, col = divmod(i, 2)
        add_card(slide, 0.65 + col * 4.05, 1.45 + row * 2.1, 3.82, 1.78,
                 title, body, color, title_size=15, body_size=11.8)
    add_rect(slide, 8.95, 1.45, 3.73, 3.88, fill=PANEL_2, line=CYAN)
    add_text(slide, 9.2, 1.72, 3.2, 0.35, "建议立即开展", size=17, color=CYAN, bold=True)
    add_paragraphs(slide, 9.2, 2.28, 3.15, 2.65, [
        "选定一个排障场景",
        "梳理 8–10 类核心对象",
        "用真实数据做接口 PoC",
        "定义 API / MCP 契约草案",
        "建立首批语义与多跳评测集",
    ], size=12.2, color=TEXT, gap=7)
    add_rect(slide, 0.65, 5.72, 12.03, 0.78, fill=PANEL_2, line=CYAN)
    add_text(slide, 0.95, 5.91, 11.45, 0.36,
             "目标不是“建一张图”，而是让业务系统与 Agent 共享一套可查询、可治理、可执行的业务语义。",
             size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    # 16 参考资料
    slide = new_slide(prs, "主要参考资料", "REFERENCES")
    refs_left = [
        "Palantir Foundry — Ontology Overview",
        "palantir.com/docs/foundry/ontology/overview",
        "Palantir — Foundry REST API / Ontology SDK",
        "palantir.com/docs/foundry/ontology-sdk/overview",
        "Palantir — Ontology MCP (OMCP)",
        "palantir.com/docs/foundry/ontology-mcp/overview",
        "TopQuadrant — Integration Points / GraphQL / SPARQL",
        "docs.topquadrant.com/latest/edg_integration_points",
        "TopQuadrant — MCP Server",
        "docs.topquadrant.com/latest/mcp_server",
    ]
    refs_right = [
        "Stardog — Product / HTTP API Reference",
        "stardog.com/product  |  cooper.stardog.com/docs",
        "Graphwise — PoolParty SPARQL / GraphDB MCP",
        "help.graphwise.ai  |  graphwise.ai",
        "蚂蚁数科 DTOntology — 用户文档",
        "dtontology.antdigital.com/user-guide",
        "DTOntology — MCP 服务文档 / OpenAPI",
        "dtontology.antdigital.com/mcp-docs  |  /api/docs",
        "说明：DTOntology 信息来自登录后只读调研，以文档当前版本为准。",
    ]
    add_rect(slide, 0.65, 1.45, 5.85, 4.95, fill=PANEL, line=LINE)
    add_rect(slide, 6.77, 1.45, 5.91, 4.95, fill=PANEL, line=LINE)
    add_paragraphs(slide, 0.93, 1.78, 5.3, 4.35, refs_left, size=11.3, color=TEXT, bullet=False, gap=6)
    add_paragraphs(slide, 7.05, 1.78, 5.35, 4.35, refs_right, size=11.3, color=TEXT, bullet=False, gap=7)
    add_text(slide, 0.72, 6.62, 11.85, 0.28,
             "调研时间：2026-11  |  建议后续以产品演示和真实场景 PoC 验证能力差异。",
             size=11.5, color=MUTED, align=PP_ALIGN.CENTER)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_FILE)
    return OUT_FILE, len(prs.slides)


if __name__ == "__main__":
    path, count = build_deck()
    print(f"Generated: {path}")
    print(f"Slides: {count}")
    print(f"Size: {path.stat().st_size} bytes")
