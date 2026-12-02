"""生成 DTOntology 主导调研报告的流程图与 Word 文档。"""

from pathlib import Path

import build_ontology_summary_assets as base

BASE = Path(__file__).resolve().parent
DIAGRAM_DIR = BASE / "diagrams" / "dtontology"
DIAGRAM_DIR.mkdir(parents=True, exist_ok=True)
MD_FILE = BASE / "DTOntology为主的本体平台调研报告.md"
DOCX_FILE = BASE / "DTOntology为主的本体平台调研报告.docx"


def save(im, name):
    path = DIAGRAM_DIR / name
    im.save(path, dpi=(160, 160))
    print(f"Diagram: {path}")


def platform_position():
    im, d = base.canvas("DTOntology：连接企业业务与 AI", "向下连接数据、规则与业务系统，向上支撑分析、Agent 与应用")
    base.box(d, (90, 185, 1620, 145), "业务应用层",
             "分析与决策系统   ·   AI / Agent 平台   ·   业务应用与工作流",
             base.BLUE, title_size=28, body_size=23)
    base.box(d, (90, 390, 1620, 260), "DTOntology  本体平台层",
             "实体  +  属性  +  业务关系  +  函数  +  行动定义  +  规则与约束\n\n数据接入  ·  本体建模  ·  本体开放  ·  智能工作台  ·  用户与权限",
             base.CYAN, fill="#ECF9F7", title_size=32, body_size=22)
    base.box(d, (90, 715, 1620, 145), "企业基础层",
             "数据库 / 数仓 / 文档 / IoT   ·   指标 / 规则 / 模型   ·   ERP / CRM / MES / API / 工单",
             base.ORANGE, title_size=28, body_size=21)
    base.arrow(d, (900, 335), (900, 385), base.CYAN)
    base.arrow(d, (900, 710), (900, 655), base.CYAN)
    d.rounded_rectangle((490, 655, 1310, 705), radius=12, fill="#F2EEFC", outline=base.PURPLE, width=2)
    base.centered(d, (500, 655, 800, 50), "OSDK  ·  OMCP  ·  Open API", base.font(24, True), base.PURPLE)
    save(im, "01-平台定位.png")


def open_services():
    im, d = base.canvas("DTOntology 对外开放服务", "OSDK、OMCP、Open API 共享 Token、主题域与安全治理")
    channels = [
        ("OSDK", "TypeScript / Python / Java\n按主题域生成 SDK\n类型安全对象查询与遍历", base.CYAN),
        ("OMCP", "POST /api/mcp\nStreamable HTTP / JSON-RPC\nAgent 工具与进度通知", base.BLUE),
        ("Open API", "OpenAPI 3.0.3 / Swagger\n当前 28 个路径\n业务系统与自动化集成", base.PURPLE),
    ]
    for i, (title, body, color) in enumerate(channels):
        x = 85 + i * 575
        base.box(d, (x, 200, 500, 235), title, body, color, title_size=34, body_size=22)
        base.arrow(d, (x + 250, 440), (x + 250, 505), base.CYAN)
    base.box(d, (85, 510, 1650, 155), "统一本体运行与安全治理",
             "对象 / 指标 / 关系 / SQL / 知识 / 图谱 / 推理 / 规则 / Action\nBearer Token  ·  主题域  ·  行列权限  ·  只读 SQL  ·  审计与版本",
             base.CYAN, fill="#ECF9F7", title_size=30, body_size=22)
    base.box(d, (85, 745, 1650, 115), "本体资产与企业事实源",
             "模型 / 维度 / 指标 / 术语 / 业务实体 / 数据集  |  CMDB / 监控 / 变更 / 工单 / 数据库",
             base.ORANGE, title_size=26, body_size=20)
    base.arrow(d, (900, 670), (900, 740), base.CYAN)
    save(im, "02-开放服务架构.png")


def action_lifecycle():
    im, d = base.canvas("DTOntology Action 生命周期", "接口覆盖预检、预演、执行、恢复、审批、执行记录与回滚")
    top = [("01  Preflight", "前置规则与约束检查", base.CYAN),
           ("02  Dry-run", "预演将发生的变化", base.BLUE),
           ("03  Approval", "批准或驳回", base.PURPLE),
           ("04  Execute", "执行受控业务动作", base.ORANGE)]
    for i, (title, body, color) in enumerate(top):
        x = 65 + i * 430
        base.box(d, (x, 235, 360, 180), title, body, color, title_size=27, body_size=21)
        if i < 3:
            base.arrow(d, (x + 365, 325), (x + 420, 325), base.CYAN)
    bottom = [("05  Executions", "记录参数、状态和结果", base.GREEN),
              ("06  Resume", "恢复已有执行", base.BLUE),
              ("07  Rollback", "回滚或补偿", base.ORANGE)]
    for i, (title, body, color) in enumerate(bottom):
        x = 280 + i * 460
        base.box(d, (x, 575, 390, 170), title, body, color, title_size=27, body_size=21)
        if i < 2:
            base.arrow(d, (x + 395, 660), (x + 450, 660), base.CYAN)
    base.arrow(d, (1630, 420), (1630, 660), base.CYAN)
    base.arrow(d, (1630, 660), (1620, 660), base.CYAN)
    d.rounded_rectangle((270, 830, 1530, 910), radius=14, fill="#FFF6EB", outline=base.ORANGE, width=2)
    base.centered(d, (290, 830, 1220, 80),
                  "生产验证重点：权限 · 幂等 · 超时 · 事务边界 · 外部写回 · 补偿与审计",
                  base.font(23, True), base.ORANGE)
    save(im, "03-Action闭环.png")


def operations_mapping():
    im, d = base.canvas("DTOntology 能力到运维场景的映射", "优先复用对象、关系、证据、规则与受控 Action")
    items = [
        ("模型 / 业务实体", "Service · Application\nAlert · Change · Ticket", base.CYAN),
        ("关系 / 图遍历", "部署于 · 依赖 · 负责\n影响 · 关联", base.BLUE),
        ("指标 / 术语", "可用性 · 错误率 · MTTR\n核心服务 · 重大变更", base.PURPLE),
        ("规则 / Function", "变更前置校验\n影响分析与根因候选", base.GREEN),
        ("Action / 审批", "重启 · 回滚 · 工单\n预检 · 审批 · 审计", base.ORANGE),
    ]
    for i, (title, body, color) in enumerate(items):
        x = 55 + i * 345
        base.box(d, (x, 205, 295, 230), title, body, color, title_size=25, body_size=20)
    base.box(d, (70, 545, 1660, 260), "推荐 PoC：生产告警排障闭环",
             "告警 → 服务 / 应用 → 依赖与 Owner → 最近变更 / 历史工单 → 候选根因与证据\n→ 人工确认 → 可回滚的低风险 Action → 执行结果与证据写回",
             base.CYAN, fill="#ECF9F7", title_size=30, body_size=23)
    d.rounded_rectangle((370, 855, 1430, 925), radius=14, fill="#F4F7FB", outline=base.BORDER, width=2)
    base.centered(d, (390, 855, 1020, 70),
                  "第一阶段不优先：OSINT · 复杂时空沙盘 · 全域自动建模",
                  base.font(22, True), base.MUTED)
    save(im, "04-运维映射.png")


if __name__ == "__main__":
    platform_position()
    open_services()
    action_lifecycle()
    operations_mapping()
    base.markdown_to_docx(
        md_file=MD_FILE,
        docx_file=DOCX_FILE,
        report_title="以蚂蚁数科 DTOntology 为主的本体平台调研报告",
        subject="DTOntology 核心功能、开放服务、Action、案例与运维适配",
        cover_options={
            "main_title": "以蚂蚁数科 DTOntology 为主",
            "sub_title": "本体平台调研报告",
            "tagline": "平台功能 · OSDK / OMCP / Open API · Action · 运维适配",
            "scope": "主调研对象：蚂蚁数科 DTOntology；其他业界平台作为参考",
            "method": "调研方式：DTOntology 登录后只读调研 + 官方文档对照",
            "report_date": "报告日期：2026-12-02",
        },
    )
