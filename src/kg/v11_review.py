import math
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import islice

from src.kg.api import prompt
from src.kg.extraction import PARTIES, SPECS, normalize_number, valid_text, validate_extraction

BUCKETS = ("situations", "consequences")
CATEGORIES = {"situations": "适用情形", "consequences": "法律后果"}
RELATIONS = {bucket: SPECS[bucket][1] for bucket in BUCKETS}
NORMATIVE = re.compile(
    r"应当|可以|不得|应[予由]|应(?=认定|支付|依法|承担|补缴)|[不予]予?以支持|不予支持|"
    r"视为|视同|认定|有权|必须|有义务|不[得能]享受|依法追究|应支持"
)
PROVIDES_HEAD = re.compile(
    r"具备以下条款|履行下列(?:义务|职责)|应当载明下列事项|下列标准支付|"
    r"下列费用.*支付|享受以下待遇|按照下列规定.*领取|提交下列材料|"
    r"采取下列措施|可以到下列调解组织"
)
LOWER_LAWS = {"gsbxtl", "ldhtf_ssl", "jieshi1", "jieshi2"}
STATUTES = {"ldhtf", "ldf", "ldzytjzcf", "shbxf"}
REVIEWED_MISMATCHES = {
    ("ldhtf:4", "ldf:3"): "《劳动法》第三条列举基本权利义务，规章制度具体对应第四条。",
    ("ldhtf_ssl:11", "ldhtf:3"): "无固定期限劳动合同的签订依据是第十四条，第三条仅给出合同订立原则。",
    ("jieshi1:46", "ldhtf:46"): "工作年限计算对应第四十七条，第四十六条规定是否应付经济补偿。",
}


def indexed_edges(edges):
    index = defaultdict(list)
    for edge in edges:
        index[edge["src"], edge["type"]].append(edge)
    return index


def item_coverage(edges, paragraph):
    covered = set()
    for edge in edges:
        if edge.get("paragraph") != paragraph["no"]:
            continue
        item = edge.get("item")
        evidence = edge.get("evidence")
        if type(item) is int:
            covered.add(item)
        elif isinstance(evidence, str) and evidence not in paragraph["text"]:
            matches = [i for i, line in enumerate(paragraph["items"], 1) if evidence in line]
            if len(matches) == 1:
                covered.add(matches[0])
    return covered & set(range(1, len(paragraph["items"]) + 1))


def list_jobs(articles, index):
    jobs, plans = [], []
    for article in articles.values():
        key = article["id"]
        if article["status"] == "repealed":
            continue
        listed = [p for p in article["paragraphs"] if p["status"] == "valid" and len(p["items"]) >= 3]
        for p in listed:
            coverage = {bucket: item_coverage(index[key, RELATIONS[bucket]], p) for bucket in BUCKETS}
            if PROVIDES_HEAD.search(p["text"]):
                bucket = "consequences"
            elif "情形" in p["text"] or len(coverage["situations"]) >= len(coverage["consequences"]):
                bucket = "situations"
            else:
                bucket = "consequences"
            missing = set(range(1, len(p["items"]) + 1)) - coverage[bucket]
            locations = [(p["no"], item) for item in sorted(missing)]
            focus = "各指定项的独立含义"
            if key == "gsbxtl:15" and p["no"] == 1 and 1 not in missing and not any(
                ("48" in e["dst"] or "四十八" in e["dst"]) for e in index[key, "APPLIES_WHEN"]
            ):
                locations.insert(0, (1, 1))
                focus = "第1款第1项只补48小时内抢救无效死亡；其他指定项补其完整条件"
            plans.append({"article": key, "paragraph": p["no"], "bucket": bucket,
                          "item_count": len(p["items"]), "before": sorted(coverage[bucket]),
                          "requested": [item for _, item in locations]})
            if locations:
                jobs.append(make_list_job(article, bucket, locations, focus))
        if key == "gsbxtl:15":
            jobs.append(make_list_job(article, "consequences", [(2, None)],
                                      "只补第2款第（三）项排除一次性伤残补助金的待遇差异"))
    return jobs, plans


def make_list_job(article, bucket, locations, focus, *, stage="v11_list"):
    attributes = "actors" if bucket == "situations" else "bearers、polarity（positive 或 negative）"
    location_text = "、".join(
        f"第{paragraph}款第{item}项" if item is not None else f"第{paragraph}款（item=null）"
        for paragraph, item in locations
    )
    content = prompt(stage, bucket=bucket, category=CATEGORIES[bucket], locations=location_text,
                     attributes=attributes, focus=focus, parties="、".join(PARTIES), text=valid_text(article))
    return (stage, f"{article['id']}--{bucket}--{locations[0][0]}", content,
            article["id"], (bucket,), frozenset(locations))


def remaining_list_jobs(articles, index, plans):
    jobs = []
    for plan in plans:
        key, number, bucket = (plan[field] for field in ("article", "paragraph", "bucket"))
        if not plan["requested"]:
            continue
        article = articles[key]
        paragraph = next(p for p in article["paragraphs"] if p["no"] == number)
        missing = set(plan["requested"]) - item_coverage(index[key, RELATIONS[bucket]], paragraph)
        if missing:
            jobs.append(make_list_job(article, bucket, [(number, item) for item in sorted(missing)],
                                      "每项尽量概括完整，可用精简并列短语", stage="v11_list_retry"))
    key = "gsbxtl:15"
    if key in articles and not any(e.get("paragraph") == 2 and "一次性伤残补助金" in e["dst"]
                                   for e in index[key, "PROVIDES"]):
        jobs.append(make_list_job(
            articles[key], "consequences", [(2, None)],
            "用肯定式名写职工领取一次性伤残补助金，并用 negative 表示旧伤复发待遇排除该项。"
            "evidence 包含第2款后半句的待遇排除，item 为 null",
            stage="v11_list_retry",
        ))
    key = "ldzytjzcf:49"
    if key in articles and not any("索贿受贿" in e["dst"] and "枉法裁决" in e["dst"]
                                   for e in index[key, "APPLIES_WHEN"]):
        jobs.append(make_list_job(
            articles[key], "situations", [(1, 6)],
            "第（六）项用一条情形并列概括仲裁员索贿受贿、徇私舞弊或枉法裁决",
            stage="v11_list_retry",
        ))
    return jobs


def missing_jobs(articles, index):
    jobs = []
    for key, article in articles.items():
        if article["status"] == "repealed" or not NORMATIVE.search(valid_text(article)):
            continue
        buckets = tuple(bucket for bucket in BUCKETS if not index[key, RELATIONS[bucket]])
        if buckets:
            content = prompt("v11_missing", categories="、".join(CATEGORIES[b] for b in buckets),
                             buckets="、".join(buckets), parties="、".join(PARTIES), text=valid_text(article))
            jobs.append(("v11_missing", key, content, key, buckets, None))
    return jobs


def extraction_terms(job, value, article):
    *_, buckets, locations = job
    if any(not isinstance(value.get(bucket), list) for bucket in buckets):
        raise ValueError("补抽响应缺少指定类别的数组。")
    if locations is None:
        return validate_extraction(article, {bucket: value[bucket] if bucket in buckets else [] for bucket in SPECS})
    verified, discarded = [], []
    for bucket in buckets:
        for term in value[bucket]:
            if isinstance(term, dict):
                paragraph = normalize_number(term.get("paragraph"), "paragraph")
                item = normalize_number(term.get("item"), "item")
                if (type(paragraph) is not int or (item is not None and type(item) is not int)
                        or (paragraph, item) not in locations):
                    discarded.append({"article": article["id"], "reason": "outside_requested_location", "term": term})
                    continue
            accepted, rejected = validate_extraction(article, {name: [term] if name == bucket else [] for name in SPECS})
            verified.extend(accepted)
            discarded.extend(rejected)
    return verified, discarded


def normalized_pair(edge, articles):
    src, dst = edge["src"], edge["dst"]
    if articles[src]["slug"] in STATUTES and articles[dst]["slug"] in LOWER_LAWS:
        return {**edge, "src": dst, "dst": src, "source_article": dst}
    return edge


def principle_candidate(article):
    return "总则" in (article.get("chapter") or "") or bool(re.search(
        r"为了[^。]{0,160}(?:制定本[法条例]|制定本规定)|遵循[^。]{0,100}原则|"
        r"坚持[^。]{0,100}原则|国家鼓励和支持", valid_text(article)
    ))


def pair_jobs(articles, edges):
    jobs = []
    for edge in edges:
        if edge["type"] != "ELABORATES":
            continue
        pair = normalized_pair(edge, articles)
        a, b = (articles[pair[field]] for field in ("src", "dst"))
        if (a["id"], b["id"]) not in REVIEWED_MISMATCHES and not (
            principle_candidate(b) or principle_candidate(articles[edge["dst"]])
        ):
            continue
        content = prompt("v11_elaborates", a_cite=a["cite"], b_cite=b["cite"],
                         a_chapter=a.get("chapter") or "", b_chapter=b.get("chapter") or "",
                         a_text=valid_text(a), b_text=valid_text(b))
        jobs.append(("v11_elaborates", f"{a['id']}--{b['id']}", content, edge["id"], pair))
    return jobs


def keep_elaboration(value, pair):
    confidence = value.get("confidence")
    reason = value.get("reason")
    relation = value.get("relation")
    if (type(confidence) not in (int, float) or not math.isfinite(confidence)
            or not 0 <= confidence <= 1 or relation not in ("ELABORATES", "NONE")
            or not isinstance(reason, str) or not reason.strip()):
        raise ValueError("ELABORATES 复核响应字段无效。")
    reviewed = REVIEWED_MISMATCHES.get((pair["src"], pair["dst"]))
    return relation == "ELABORATES" and confidence >= 0.8 and reviewed is None, reviewed or reason


def execute_jobs(jobs, api, calls):
    def request(job):
        stage, key, content, *_ = job
        return api.call(stage, key, content)

    pending = iter(jobs)
    first = next(pending, None)
    if first is None:
        return
    result = request(first)
    calls.append((first[0], first[1], result))
    yield first, result
    with ThreadPoolExecutor(max_workers=8) as pool:
        while not api.billing_blocked and (batch := list(islice(pending, 8))):
            for job, result in zip(batch, pool.map(request, batch)):
                calls.append((job[0], job[1], result))
                yield job, result
