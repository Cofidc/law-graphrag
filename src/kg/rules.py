PROCEDURES = (
    "协商", "调解", "劳动仲裁", "终局裁决", "撤销仲裁裁决", "一审诉讼", "二审诉讼", "支付令", "督促程序终结",
    "强制执行", "劳动保障监察", "工伤认定", "劳动能力鉴定", "工伤保险待遇核定", "失业登记",
    "社会保险费征缴", "社会保险争议处理",
)
CIVIL_PROCEDURE_URL = "https://enipc.court.gov.cn/zh-cn/news/view-6231.html"
EXTERNAL_SOURCES = {
    "msssf:171": "当事人不服地方人民法院第一审判决的，有权在判决书送达之日起十五日内向上一级人民法院提起上诉。",
    "msssf:228": "人民法院收到债务人提出的书面异议后，经审查，异议成立的，应当裁定终结督促程序，支付令自行失效。",
    "msssf:235": "发生法律效力的民事判决、裁定，以及刑事判决、裁定中的财产部分，由第一审人民法院或者与第一审人民法院同级的被执行的财产所在地人民法院执行。",
}
# The first reference locates the verbatim evidence. Further references add context.
NEXT_STEPS = (
    ("协商", "调解", "不愿协商、协商不成或和解后不履行", "ldzytjzcf:5", 1, ("ldzytjzcf:4",)),
    ("协商", "劳动仲裁", "不愿协商或协商不成", "ldf:79", 1, ("ldzytjzcf:4", "ldzytjzcf:5")),
    ("调解", "劳动仲裁", "不愿调解、调解不成或调解协议不履行", "ldzytjzcf:5", 1, ()),
    ("调解", "支付令", "就欠薪、工伤医疗费、经济补偿或赔偿金达成调解协议后不履行", "ldzytjzcf:16", 1, ()),
    ("劳动仲裁", "一审诉讼", "对非终局裁决不服；或仲裁逾期未裁决、不予受理", "ldzytjzcf:50", 1,
     ("ldzytjzcf:43", "ldzytjzcf:29")),
    ("劳动仲裁", "终局裁决", "小额或标准明确的争议", "ldzytjzcf:47", 1, ()),
    ("终局裁决", "一审诉讼", "劳动者不服", "ldzytjzcf:48", 1, ()),
    ("终局裁决", "撤销仲裁裁决", "用人单位有法定情形", "ldzytjzcf:49", 1, ()),
    ("一审诉讼", "二审诉讼", "不服一审判决", "msssf:171", 1, ()),
    ("支付令", "督促程序终结", "用人单位提出书面异议且经人民法院审查异议成立", "msssf:228", 1, ("jieshi1:13",)),
    ("督促程序终结", "劳动仲裁", "直接依欠薪申请支付令被终结", "jieshi1:13", 2, ()),
    ("督促程序终结", "一审诉讼", "依调解协议申请支付令被终结", "jieshi1:13", 3, ()),
    ("劳动仲裁", "强制执行", "生效裁决一方不履行", "ldzytjzcf:51", 1, ()),
    ("一审诉讼", "强制执行", "生效判决一方不履行", "msssf:235", 1, ()),
    ("工伤认定", "劳动能力鉴定", "伤情相对稳定、存在残疾影响劳动能力", "gsbxtl:21", 1, ("gsbxtl:20",)),
    ("劳动能力鉴定", "工伤保险待遇核定", "确定伤残等级后", "gsbxtl:35", 1, ("gsbxtl:22",)),
    ("劳动保障监察", "劳动仲裁", "责令后仍不支付等，劳动者另行主张权利", "ldhtf:85", 1,
     ("ldzytjzcf:2", "ldzytjzcf:5", "ldzytjzcf:9", "jieshi1:1")),
)
STANDALONE_PROCEDURE_SOURCES = {
    "失业登记": ["shbxf:50"],
    "社会保险费征缴": ["shbxf:63"],
    "社会保险争议处理": ["shbxf:83"],
}


def node_id(label, name):
    return f"{label}:{name}"


def rule_graph(articles):
    procedure_sources = {name: set(STANDALONE_PROCEDURE_SOURCES.get(name, [])) for name in PROCEDURES}
    edges = []
    for start, end, condition, source, paragraph, additional in NEXT_STEPS:
        external = source in EXTERNAL_SOURCES
        if external:
            evidence = EXTERNAL_SOURCES[source]
        else:
            part = articles[source]["paragraphs"][paragraph - 1]
            evidence = "\n".join([part["text"], *part["items"]])
        sources = [source, *additional]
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
        "label": "Procedure", "id": node_id("Procedure", name), "name": name, "aliases": [],
        "source_articles": sorted(procedure_sources[name]),
    } for name in PROCEDURES]
    return nodes, edges

