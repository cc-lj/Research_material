"""生成汇总报告的流程图，并将 Markdown 转换为带图片的 Word 文档。"""

from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = Path(__file__).resolve().parent
MD_FILE = BASE / "业界本体应用与平台调研汇总报告.md"
DOCX_FILE = BASE / "业界本体应用与平台调研汇总报告.docx"
DIAGRAM_DIR = BASE / "diagrams"
DIAGRAM_DIR.mkdir(exist_ok=True)

FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

NAVY = "#13243A"
TEXT = "#42546A"
MUTED = "#6B7C93"
CYAN = "#139E95"
BLUE = "#3478F6"
PURPLE = "#8064C9"
ORANGE = "#DF8A35"
GREEN = "#2B9B68"
BORDER = "#D5E0EA"
LIGHT = "#F4F7FB"
WHITE = "#FFFFFF"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def text_size(draw, text, f, spacing=8):
    box = draw.multiline_textbbox((0, 0), text, font=f, spacing=spacing, align="center")
    return box[2] - box[0], box[3] - box[1]


def centered(draw, xy, text, f, fill=TEXT, spacing=8, align="center"):
    x, y, w, h = xy
    tw, th = text_size(draw, text, f, spacing)
    draw.multiline_text((x + (w - tw) / 2, y + (h - th) / 2), text, font=f,
                        fill=fill, spacing=spacing, align=align)


def box(draw, xy, title, body="", accent=CYAN, fill=LIGHT, title_size=30, body_size=22,
        center_body=True):
    x, y, w, h = xy
    draw.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=fill, outline=BORDER, width=2)
    draw.rounded_rectangle((x, y, x + 8, y + h), radius=4, fill=accent)
    draw.text((x + 26, y + 22), title, font=font(title_size, True), fill=NAVY)
    if body:
        if center_body:
            centered(draw, (x + 22, y + 72, w - 44, h - 90), body, font(body_size), TEXT, 9)
        else:
            draw.multiline_text((x + 28, y + 82), body, font=font(body_size), fill=TEXT, spacing=13)


def arrow(draw, start, end, color=CYAN, width=5):
    x1, y1 = start
    x2, y2 = end
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    import math
    angle = math.atan2(y2 - y1, x2 - x1)
    size = 16
    p1 = (x2 - size * math.cos(angle - 0.55), y2 - size * math.sin(angle - 0.55))
    p2 = (x2 - size * math.cos(angle + 0.55), y2 - size * math.sin(angle + 0.55))
    draw.polygon([(x2, y2), p1, p2], fill=color)


def canvas(title, subtitle=""):
    im = Image.new("RGB", (1800, 1000), WHITE)
    d = ImageDraw.Draw(im)
    d.text((70, 45), title, font=font(42, True), fill=NAVY)
    d.rounded_rectangle((70, 112, 155, 120), radius=4, fill=CYAN)
    if subtitle:
        d.text((70, 140), subtitle, font=font(22), fill=MUTED)
    return im, d


def save(im, name):
    path = DIAGRAM_DIR / name
    im.save(path, dpi=(160, 160))
    print(f"Diagram: {path}")


def diagram_business_loop():
    im, d = canvas("本体驱动的业务闭环", "数据进入本体，决策与行动回到业务，反馈驱动持续更新")
    items = [
        ("企业事实源", "数据库 / 数仓\n文档 / 代码\n业务与运维系统", CYAN),
        ("连接与映射", "Schema 映射\n统一 ID / 数据集\n指标与来源", BLUE),
        ("本体模型", "对象 / 关系 / 术语\n规则 / 函数\nAction 契约", PURPLE),
        ("消费与决策", "业务应用 / BI\nAgent / 工作流\n分析与模拟", GREEN),
        ("受控执行", "预检 / Dry-run\n审批 / 执行 / 写回\n回滚 / 审计", ORANGE),
    ]
    for i, (title, body, color) in enumerate(items):
        x = 60 + i * 345
        box(d, (x, 285, 290, 285), title, body, color, title_size=28, body_size=21)
        if i < len(items) - 1:
            arrow(d, (x + 292, 425), (x + 335, 425), CYAN)
    box(d, (420, 685, 960, 145), "反馈驱动持续优化",
        "执行结果 · 业务变化 · 失败轨迹 → 知识缺口 → 更新本体与 Skill → 回归验证",
        CYAN, fill="#ECF9F7", title_size=28, body_size=20)
    d.line((1570, 570, 1570, 755, 1385, 755), fill=CYAN, width=5)
    arrow(d, (1385, 755), (1378, 755), CYAN)
    d.line((420, 755, 270, 755, 270, 580), fill=CYAN, width=5)
    arrow(d, (270, 580), (270, 570), CYAN)
    save(im, "01-业务闭环.png")


def diagram_service_architecture():
    im, d = canvas("本体对外服务参考架构", "多协议适配，共享统一运行内核与治理能力")
    consumers = [("业务应用", CYAN), ("语义 / 数据人员", BLUE), ("AI Agent", PURPLE), ("自动化系统", ORANGE)]
    for i, (name, color) in enumerate(consumers):
        x = 80 + i * 430
        box(d, (x, 195, 370, 105), name, "", color, title_size=27)
    layers = [
        (340, "接入适配层", "REST / OpenAPI   ·   SPARQL / GraphQL   ·   SDK   ·   MCP / CLI / Skill   ·   事件订阅", CYAN),
        (480, "统一运行内核", "对象查询  ·  关系遍历  ·  规则推理  ·  Function  ·  Action  ·  上下文包", BLUE),
        (620, "存储与连接层", "对象库 / 图存储 / 搜索索引 / 缓存 / 查询路由 / 数据源连接器", PURPLE),
        (760, "企业事实源", "CMDB  ·  监控  ·  变更  ·  工单  ·  数据库  ·  API  ·  文档与代码", ORANGE),
    ]
    for y, title, body, color in layers:
        box(d, (80, y, 1640, 105), title, body, color, title_size=25, body_size=21)
    for y in [300, 445, 585, 725]:
        arrow(d, (900, y), (900, y + 35), CYAN, 4)
    d.rounded_rectangle((80, 900, 1720, 960), radius=14, fill="#F2EEFC", outline=PURPLE, width=2)
    centered(d, (100, 900, 1600, 60), "横切治理：版本  ·  权限  ·  审计  ·  血缘  ·  限流  ·  安全策略",
             font(23, True), PURPLE)
    save(im, "02-对外服务架构.png")


def diagram_boundaries():
    im, d = canvas("本体与相关能力的分工", "本体是共享业务语义底座，不替代其他 Agent 能力")
    box(d, (640, 390, 520, 210), "Ontology  本体",
        "业务对象 · 关系 · 指标 · 规则\n行动契约 · 权限 · 版本", CYAN, fill="#ECF9F7", title_size=34, body_size=24)
    box(d, (710, 185, 380, 105), "Agent：理解、规划与选择", "", NAVY, title_size=24)
    cards = [
        ((80, 300, 400, 180), "RAG", "非结构化资料检索\n提供文档证据", BLUE),
        ((1320, 300, 400, 180), "Memory", "用户 / 会话 / 历史状态\n保存个体上下文", PURPLE),
        ((80, 660, 400, 180), "Skill", "任务方法与步骤\n指导 Agent 怎么做", GREEN),
        ((1320, 660, 400, 180), "Tool / Action", "系统调用与业务执行\n落实受控行动", ORANGE),
    ]
    for xy, title, body, color in cards:
        box(d, xy, title, body, color, title_size=30, body_size=22)
    for start, end in [((480, 390), (640, 455)), ((1320, 390), (1160, 455)),
                       ((480, 710), (640, 555)), ((1320, 710), (1160, 555)),
                       ((900, 290), (900, 385))]:
        arrow(d, start, end, CYAN, 4)
    centered(d, (460, 880, 880, 60),
             "本体：业务是什么  |  Skill：任务怎么做  |  Action：真正执行",
             font(23, True), NAVY)
    save(im, "03-能力分工.png")


def diagram_roadmap():
    im, d = canvas("分阶段建设路线", "先跑通运维闭环，再开放受控行动，最后形成持续演进机制")
    phases = [
        ("P0  可查询 · 可治理", "• 核心对象、关系与统一 ID\n• 数据源映射与权威来源\n• 对象查询、遍历、上下文包\n• REST + SDK + 只读 MCP\n• 版本、权限、审计、测试集", CYAN),
        ("P1  可推理 · 可执行", "• 规则约束与影响分析\n• Function 与指标计算\n• Action 预检 / Dry-run / 审批\n• 执行写回、恢复与回滚\n• Skill 与本体联动", ORANGE),
        ("P2  可持续演进", "• 代码 / SQL / 文档辅助构建\n• 证据、置信度与专家审核\n• 失败轨迹识别知识缺口\n• 本体 / Skill / Action 分层回归\n• 扩展更多对象域与场景", PURPLE),
    ]
    for i, (title, body, color) in enumerate(phases):
        x = 75 + i * 575
        box(d, (x, 215, 500, 540), title, body, color, title_size=29, body_size=22, center_body=False)
        if i < 2:
            arrow(d, (x + 505, 485), (x + 560, 485), CYAN, 5)
    box(d, (270, 825, 1260, 95), "阶段验收",
        "P0 排障查询闭环   →   P1 低风险受控动作   →   P2 持续运营与评测",
        GREEN, fill="#EEF8F2", title_size=25, body_size=21)
    save(im, "04-建设路线.png")


def set_run_font(run, size=None, bold=None, color=None, name="Microsoft YaHei"):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def add_inline(paragraph, text, size=10.5):
    parts = re.split(r"(\*\*.*?\*\*|`.*?`|\[.*?\]\(.*?\))", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2]); set_run_font(run, size, True)
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1]); set_run_font(run, size - 0.5, name="Consolas")
            run.font.color.rgb = RGBColor.from_string("2456A6")
        elif part.startswith("["):
            m = re.match(r"\[(.*?)\]\((.*?)\)", part)
            label, url = m.groups() if m else (part, "")
            run = paragraph.add_run(f"{label}（{url}）" if url else label)
            set_run_font(run, size, color="2456A6")
        else:
            run = paragraph.add_run(part); set_run_font(run, size)


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_page_field(paragraph):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, end])


def configure_document(doc, report_title="业界本体应用与平台调研汇总报告"):
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.9)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.5)
    normal.paragraph_format.line_spacing = 1.35
    normal.paragraph_format.space_after = Pt(6)

    for name, size, color in [("Title", 28, NAVY), ("Heading 1", 18, NAVY),
                              ("Heading 2", 14, "136F70"), ("Heading 3", 12, "2456A6")]:
        style = doc.styles[name]
        style.font.name = "Microsoft YaHei"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color.replace("#", ""))
        style.font.bold = True
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(7)

    header = section.header.paragraphs[0]
    header.text = report_title
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        set_run_font(run, 8.5, color="6B7C93")
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("—  "); set_run_font(r, 9, color="6B7C93")
    add_page_field(footer)
    r = footer.add_run("  —"); set_run_font(r, 9, color="6B7C93")


def add_cover(
    doc,
    main_title="业界本体应用与平台调研",
    sub_title="汇总报告",
    tagline="使用方式 · 平台功能 · 对外服务 · 应用现状 · 落地建议",
    scope="调研对象：Palantir / TopQuadrant / Stardog / Graphwise / DTOntology",
    method="调研方式：官方文档研究 + DTOntology 登录后只读调研",
    report_date="报告日期：2026-12-02",
):
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(main_title); set_run_font(r, 27, True, NAVY.replace("#", ""))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(sub_title); set_run_font(r, 27, True, "139E95")
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(tagline)
    set_run_font(r, 13, color="42546A")
    for _ in range(5):
        doc.add_paragraph()
    for line in [scope, method, report_date]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(line); set_run_font(r, 10.5, color="6B7C93")
    doc.add_page_break()
    doc.add_heading("目录", level=1)
    p = doc.add_paragraph()
    run = p.add_run()
    begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-3" \\h \\z \\u'
    separate = OxmlElement("w:fldChar"); separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t"); text.text = "打开 Word 后右键此处选择“更新域”生成目录"
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, text, end])
    doc.add_page_break()


def markdown_to_docx(
    md_file=MD_FILE,
    docx_file=DOCX_FILE,
    report_title="业界本体应用与平台调研汇总报告",
    subject="使用方式、平台功能、对外服务、应用现状与落地建议",
    cover_options=None,
):
    doc = Document()
    configure_document(doc, report_title)
    doc.core_properties.title = report_title
    doc.core_properties.subject = subject
    doc.core_properties.author = "OpenCode"
    add_cover(doc, **(cover_options or {}))

    lines = md_file.read_text(encoding="utf-8").splitlines()
    # 封面已包含首屏标题与元数据，从首个分隔线后开始正文。
    start = next((i + 1 for i, line in enumerate(lines) if line.strip() == "---"), 0)
    lines = lines[start:]
    i = 0
    in_code = False
    code_lines = []

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        if line.startswith("```"):
            if in_code:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.4)
                p.paragraph_format.right_indent = Cm(0.4)
                p.paragraph_format.space_after = Pt(8)
                p_pr = p._p.get_or_add_pPr()
                shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), "F2F5F8"); p_pr.append(shd)
                for n, code in enumerate(code_lines):
                    if n:
                        p.add_run("\n")
                    r = p.add_run(code); set_run_font(r, 8.3, name="Consolas")
                code_lines = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code_lines.append(raw)
            i += 1
            continue
        if not line or line == "---":
            i += 1
            continue

        image = re.match(r"!\[(.*?)\]\((.*?)\)", line)
        if image:
            alt, rel = image.groups()
            path = BASE / rel
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(); run.add_picture(str(path), width=Cm(16.6))
            cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cap.add_run(f"图：{alt}"); set_run_font(r, 9, color="6B7C93")
            i += 1
            continue

        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip()); i += 1
            rows = []
            for tl in table_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
                    continue
                rows.append(cells)
            if rows:
                cols = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=cols)
                table.style = "Table Grid"
                table.autofit = True
                for r_idx, row in enumerate(rows):
                    for c_idx in range(cols):
                        cell = table.cell(r_idx, c_idx)
                        cell.text = ""
                        p = cell.paragraphs[0]
                        add_inline(p, row[c_idx] if c_idx < len(row) else "", size=8.3)
                        if r_idx == 0:
                            shade_cell(cell, "DCEBEA")
                            for run in p.runs:
                                run.bold = True
                        elif r_idx % 2 == 0:
                            shade_cell(cell, "F5F8FA")
                doc.add_paragraph().paragraph_format.space_after = Pt(1)
            continue

        h = re.match(r"^(#{1,3})\s+(.*)", line)
        if h:
            level = len(h.group(1))
            doc.add_heading(h.group(2), level=level)
            i += 1
            continue
        if line.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            add_inline(p, line[2:].replace("  ", " "), size=10)
            for run in p.runs:
                run.italic = True
                run.font.color.rgb = RGBColor.from_string("52677D")
            i += 1
            continue
        if re.match(r"^[-*]\s+", line):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, re.sub(r"^[-*]\s+", "", line), size=10.5)
            i += 1
            continue
        if re.match(r"^\d+\.\s+", line):
            p = doc.add_paragraph(style="List Number")
            add_inline(p, re.sub(r"^\d+\.\s+", "", line), size=10.5)
            i += 1
            continue

        p = doc.add_paragraph()
        add_inline(p, line.replace("  ", " "), size=10.5)
        i += 1

    doc.save(docx_file)
    print(f"Word: {docx_file}")
    print(f"Size: {docx_file.stat().st_size} bytes")


if __name__ == "__main__":
    diagram_business_loop()
    diagram_service_architecture()
    diagram_boundaries()
    diagram_roadmap()
    markdown_to_docx()
