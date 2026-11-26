PROCEDURE_ALIASES = {
    "协商": [
        "和解"
    ],
    "调解": [
        "调解组织调解",
        "调解协议"
    ],
    "劳动仲裁": [
        "申请仲裁",
        "仲裁裁决"
    ],
    "终局裁决": [
        "一裁终局"
    ],
    "撤销仲裁裁决": [
        "撤裁",
        "申请撤销裁决"
    ],
    "诉讼": [
        "起诉",
        "提起诉讼",
        "一审",
        "二审"
    ],
    "支付令": [
        "申请支付令"
    ],
    "督促程序终结": [
        "终结督促程序"
    ],
    "强制执行": [
        "申请执行",
        "先予执行"
    ],
    "劳动保障监察": [
        "劳动行政部门监督检查",
        "投诉举报",
        "责令改正",
        "责令限期支付"
    ],
    "行政复议与行政诉讼": [
        "行政复议",
        "行政诉讼"
    ],
    "工伤认定": [
        "申请工伤认定"
    ],
    "劳动能力鉴定": [
        "伤残等级鉴定",
        "评残"
    ],
    "劳动能力再次鉴定与复查鉴定": [
        "再次鉴定",
        "复查鉴定"
    ],
    "工伤保险待遇核定": [
        "核定工伤保险待遇"
    ],
    "失业登记": [],
    "失业保险金申领": [
        "领取失业保险金"
    ],
    "社会保险费征缴": [
        "责令限期缴纳",
        "补缴社会保险费",
        "追偿"
    ]
}
PROCEDURES = tuple(PROCEDURE_ALIASES)
CIVIL_PROCEDURE_URL = "https://enipc.court.gov.cn/zh-cn/news/view-6231.html"
EXTERNAL_SOURCES = {"msssf:235": "发生法律效力的民事判决、裁定，以及刑事判决、裁定中的财产部分，由第一审人民法院或者与第一审人民法院同级的被执行的财产所在地人民法院执行。"}
NEXT_STEPS = (
    ("协商", "调解", "不愿协商、协商不成或和解后不履行", "ldzytjzcf:5", 1, ["ldzytjzcf:5"]),
    ("协商", "劳动仲裁", "不愿协商、协商不成或和解后不履行", "ldzytjzcf:5", 1, ["ldzytjzcf:5"]),
    ("调解", "劳动仲裁", "不愿调解、调解不成或调解协议不履行", "ldzytjzcf:5", 1, ["ldzytjzcf:5"]),
    ("调解", "支付令", "就欠薪、工伤医疗费、经济补偿或赔偿金达成调解协议后不履行", "ldzytjzcf:16", 1, ["ldzytjzcf:16"]),
    ("调解", "诉讼", "仅就劳动报酬达成调解协议，用人单位不履行，劳动者直接起诉", "jieshi1:51", 2, ["jieshi1:51"]),
    ("劳动仲裁", "诉讼", "对非终局裁决不服；或仲裁逾期未裁决、不予受理", "ldzytjzcf:50", 1, ["ldzytjzcf:5", "ldzytjzcf:43", "ldzytjzcf:50"]),
    ("劳动仲裁", "终局裁决", "追索劳动报酬、工伤医疗费、经济补偿或赔偿金不超过当地月最低工资标准十二个月金额；或因执行国家劳动标准在工作时间、休息休假、社会保险等方面发生的争议", "ldzytjzcf:47", 1, ["ldzytjzcf:47"]),
    ("劳动仲裁", "强制执行", "生效仲裁裁决书、调解书逾期不履行；或仲裁庭裁决先予执行", "ldzytjzcf:51", 1, ["ldzytjzcf:44", "ldzytjzcf:51"]),
    ("终局裁决", "诉讼", "劳动者不服", "ldzytjzcf:48", 1, ["ldzytjzcf:48"]),
    ("终局裁决", "撤销仲裁裁决", "用人单位有法定情形", "ldzytjzcf:49", 1, ["ldzytjzcf:49"]),
    ("终局裁决", "强制执行", "裁决作出即生效，用人单位不履行；用人单位申请撤裁的中止执行", "jieshi1:25", 1, ["ldzytjzcf:47", "jieshi1:25"]),
    ("撤销仲裁裁决", "诉讼", "仲裁裁决被裁定撤销后就该争议起诉", "ldzytjzcf:49", 3, ["ldzytjzcf:49"]),
    ("诉讼", "撤销仲裁裁决", "劳动者起诉被驳回或撤诉后，用人单位申请撤裁", "jieshi1:21", 2, ["jieshi1:21"]),
    ("诉讼", "强制执行", "生效判决、调解书一方不履行", "msssf:235", 1, []),
    ("支付令", "督促程序终结", "人民法院裁定终结督促程序（如用人单位提出异议）", "jieshi1:13", 2, ["jieshi1:13"]),
    ("督促程序终结", "劳动仲裁", "直接依欠薪申请支付令被终结", "jieshi1:13", 2, ["jieshi1:13"]),
    ("督促程序终结", "诉讼", "依调解协议申请支付令被终结", "jieshi1:13", 3, ["jieshi1:13"]),
    ("劳动保障监察", "劳动仲裁", "与监察并行的救济途径；责令后仍不支付等，劳动者另行主张", "ldhtf:77", 1, ["ldhtf:77"]),
    ("工伤认定", "劳动能力鉴定", "伤情相对稳定后存在残疾、影响劳动能力", "gsbxtl:21", 1, ["gsbxtl:21"]),
    ("工伤认定", "工伤保险待遇核定", "未构成伤残，或因工死亡", "shbxf:36", 1, ["shbxf:36"]),
    ("工伤认定", "行政复议与行政诉讼", "对不予受理决定或认定结论不服", "gsbxtl:55", 1, ["gsbxtl:55"]),
    ("劳动能力鉴定", "劳动能力再次鉴定与复查鉴定", "对鉴定结论不服 15 日内申请再次鉴定；结论作出 1 年后伤残情况变化申请复查", "gsbxtl:26", 1, ["gsbxtl:26", "gsbxtl:28"]),
    ("劳动能力鉴定", "工伤保险待遇核定", "确定伤残等级后", "shbxf:36", 1, ["shbxf:36"]),
    ("工伤保险待遇核定", "劳动仲裁", "与用人单位就单位支付的待遇发生争议", "gsbxtl:54", 1, ["gsbxtl:54"]),
    ("工伤保险待遇核定", "行政复议与行政诉讼", "对经办机构核定的待遇有异议", "gsbxtl:55", 1, ["gsbxtl:55"]),
    ("工伤保险待遇核定", "社会保险费征缴", "基金先行支付后用人单位不偿还，依法追偿", "shbxf:41", 2, ["shbxf:41"]),
    ("社会保险费征缴", "强制执行", "未足额缴纳且未提供担保，申请法院扣押、查封、拍卖", "shbxf:63", 3, ["shbxf:63"]),
    ("社会保险费征缴", "行政复议与行政诉讼", "对征收机构的行为不服", "shbxf:83", 1, ["shbxf:83"]),
    ("失业登记", "失业保险金申领", "凭失业登记证明和身份证明申领", "shbxf:50", 3, ["shbxf:50"]),
)


def node_id(label, name):
    return f"{label}:{name}"


def rule_graph(articles):
    procedure_sources = {name: set() for name in PROCEDURES}
    edges = []
    for start, end, condition, source, paragraph, references in NEXT_STEPS:
        external = source in EXTERNAL_SOURCES
        if external:
            evidence = EXTERNAL_SOURCES[source]
        else:
            part = articles[source]["paragraphs"][paragraph - 1]
            evidence = "\n".join([part["text"], *part["items"]])
        sources = references or [source]
        for name in (start, end):
            procedure_sources[name].update(sources)
        edge = {
            "type": "NEXT_STEP", "src": node_id("Procedure", start), "dst": node_id("Procedure", end),
            "condition": condition, "source_article": source, "source_articles": sources, "paragraph": paragraph,
            "item": None, "evidence": evidence,
        }
        if external:
            edge["source_url"] = CIVIL_PROCEDURE_URL
        edges.append(edge)
    source, target = "jieshi2:21", "jieshi1:32"
    if articles[target]["paragraphs"][0]["status"] != "repealed":
        raise ValueError("废止规则与款项效力标记不一致。")
    edges.append({
        "type": "REPEALS", "src": source, "dst": target, "source_article": source, "source_paragraph": 1,
        "paragraph": 1, "item": None, "effective_date": "2025-09-01",
        "evidence": "第三十二条第一款同时废止。",
    })
    nodes = [{
        "label": "Procedure", "id": node_id("Procedure", name), "name": name, "aliases": list(PROCEDURE_ALIASES[name]),
        "source_articles": sorted(procedure_sources[name]),
    } for name in PROCEDURES]
    return nodes, edges

