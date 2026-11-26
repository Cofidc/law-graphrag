"""阶段 3F：前 K 重排（设计 v0.3 第 ⑤′ 步）的评估与测试集事后计算。

只读评测输出文件，不导入 src/ 下的检索或 API 模块，不重跑检索。

  tune  ：读 eval_recall.py --order-compare 的输出，对比 @v0.2 / @v0.3，并用同一近似方法验证误差。
  test  ：读 data/eval/test_v1/eval_test.txt，用 A（hybrid）的已保存前 10 对各模式前 10 事后重排，
          混合名次 > 10 的法条名次未保存，给出 MRR@10 / Recall@5 / 第 1 名命中的上下界。

用法：
  python scripts/analysis/stage3f_order.py tune <tune 输出文件>
  python scripts/analysis/stage3f_order.py test [--eval data/eval/test_v1/eval_test.txt]
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODES = ("hybrid_graph_rrf", "hybrid_kg_rrf", "hybrid_dynamic_rrf", "hybrid_dynamic_oracle",
         "hybrid_dynamic_no_layers", "hybrid_dynamic_no_intent", "hybrid_dynamic_no_degree_cap",
         "hybrid_dynamic_no_budget")
SHORT = {"hybrid": "A", "hybrid_graph_rrf": "B", "hybrid_kg_rrf": "C", "hybrid_dynamic_rrf": "D",
         "hybrid_dynamic_oracle": "D*", "hybrid_dynamic_no_layers": "D−分层",
         "hybrid_dynamic_no_intent": "D−意图", "hybrid_dynamic_no_degree_cap": "D−度数",
         "hybrid_dynamic_no_budget": "D−预算"}


def load_rows(path):
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.startswith('{"qid"')]


def metrics(ids, gold):
    gold = set(gold)
    first = next((rank for rank, a in enumerate(ids[:10], 1) if a in gold), None)
    return {"r10": len(gold & set(ids[:10])) / len(gold), "r5": len(gold & set(ids[:5])) / len(gold),
            "mrr": 1 / first if first else 0.0, "top1": int(bool(ids) and ids[0] in gold)}


def posthoc(top, hybrid_top, gold):
    """按 A 的已保存前 10 事后重排。返回 (近似排序, 最好情况排序, 最坏情况排序)。

    在 A 前 10 内的按 A 名次排前面；不在 A 前 10 的排在后面（真实混合名次未保存）：
    近似 = 保持原相对顺序；最好 / 最坏 = 标准法条全部排在这一段最前 / 最后。
    带 superseded_by 的旧条文按 v0.3 流程在重排后仍移到前 K 末尾。
    """
    position = {a: i for i, a in enumerate(hybrid_top)}
    demoted = [row["id"] for row in top if "superseded_by" in row]
    rest = [row["id"] for row in top if "superseded_by" not in row]
    head = sorted((a for a in rest if a in position), key=position.__getitem__)
    tail = [a for a in rest if a not in position]
    gold = set(gold)
    best = [a for a in tail if a in gold] + [a for a in tail if a not in gold]
    worst = [a for a in tail if a not in gold] + [a for a in tail if a in gold]
    return head + tail + demoted, head + best + demoted, head + worst + demoted


def average(values):
    values = list(values)
    return sum(values) / len(values) if values else None


def run_tune(path):
    rows = [r for r in load_rows(path) if r["gold_articles"]]
    print(f"调参集计分题 {len(rows)} 道（来源 {path}）\n")
    print("| 模式 | Recall@10 v0.2 | Recall@10 v0.3 | 逐题相同 | Recall@5 v0.2 | Recall@5 v0.3 | "
          "MRR@10 v0.2 | MRR@10 v0.3 | 第 1 名为标准法条 v0.2 | v0.3 |")
    print("|---|---:|---:|---|---:|---:|---:|---:|---:|---:|")
    a = [metrics([x["id"] for x in r["hybrid"]["top"]], r["gold_articles"]) for r in rows]
    print(f"| A | {average(m['r10'] for m in a):.4f} | — | — | {average(m['r5'] for m in a):.4f} | — | "
          f"{average(m['mrr'] for m in a):.4f} | — | {sum(m['top1'] for m in a)} | — |")
    for mode in MODES:
        pre = [metrics([x["id"] for x in r[f"{mode}@v0.2"]["top"]], r["gold_articles"]) for r in rows]
        post = [metrics([x["id"] for x in r[f"{mode}@v0.3"]["top"]], r["gold_articles"]) for r in rows]
        same = all(set(r[f"{mode}@v0.2"]["hits"]) == set(r[f"{mode}@v0.3"]["hits"])
                   and {x["id"] for x in r[f"{mode}@v0.2"]["top"]} == {x["id"] for x in r[f"{mode}@v0.3"]["top"]}
                   for r in rows)
        print(f"| {SHORT[mode]} | {average(m['r10'] for m in pre):.4f} | {average(m['r10'] for m in post):.4f} | "
              f"{'是' if same else '否'} | {average(m['r5'] for m in pre):.4f} | {average(m['r5'] for m in post):.4f} | "
              f"{average(m['mrr'] for m in pre):.4f} | {average(m['mrr'] for m in post):.4f} | "
              f"{sum(m['top1'] for m in pre)} | {sum(m['top1'] for m in post)} |")
    print("\n近似方法验证（用 A 前 10 对 @v0.2 事后重排，与真实 @v0.3 对比）：\n")
    print("| 模式 | 真实 MRR@10 | 近似 | 下界 | 上界 | 近似与真实前 10 顺序不同的题 | 真实值落在上下界内 |")
    print("|---|---:|---:|---:|---:|---|---|")
    for mode in MODES:
        real, approx, low, high, differ, inside = [], [], [], [], [], True
        for r in rows:
            gold = r["gold_articles"]
            hybrid_top = [x["id"] for x in r["hybrid"]["top"]]
            app, best, worst = posthoc(r[f"{mode}@v0.2"]["top"], hybrid_top, gold)
            truth = [x["id"] for x in r[f"{mode}@v0.3"]["top"]]
            real.append(metrics(truth, gold)["mrr"])
            approx.append(metrics(app, gold)["mrr"])
            low.append(metrics(worst, gold)["mrr"])
            high.append(metrics(best, gold)["mrr"])
            if app != truth:
                differ.append(r["qid"])
            inside &= low[-1] - 1e-12 <= real[-1] <= high[-1] + 1e-12
        print(f"| {SHORT[mode]} | {average(real):.4f} | {average(approx):.4f} | {average(low):.4f} | "
              f"{average(high):.4f} | {len(differ)} {differ if differ else ''} | {'是' if inside else '否'} |")


def run_test(path):
    rows = [r for r in load_rows(path) if r["gold_articles"]]
    print(f"测试集计分题 {len(rows)} 道（来源 {path.relative_to(ROOT).as_posix()}，只读）\n")
    a = [metrics([x["id"] for x in r["hybrid"]["top"]], r["gold_articles"]) for r in rows]
    print("| 模式 | Recall@10（不变） | Recall@5 原 | Recall@5 重排（下界～上界） | MRR@10 原 | "
          "MRR@10 重排 近似 | 下界 | 上界 | 第 1 名为标准法条 原 | 重排（下界～上界） |")
    print("|---|---:|---:|---|---:|---:|---:|---:|---:|---|")
    print(f"| A | {average(m['r10'] for m in a):.4f} | {average(m['r5'] for m in a):.4f} | — | "
          f"{average(m['mrr'] for m in a):.4f} | — | — | — | {sum(m['top1'] for m in a)} | — |")
    affected = {}
    for mode in MODES:
        orig, app, low, high = [], [], [], []
        uncertain = []
        for r in rows:
            gold = r["gold_articles"]
            hybrid_top = [x["id"] for x in r["hybrid"]["top"]]
            top = r[mode]["top"]
            approx, best, worst = posthoc(top, hybrid_top, gold)
            assert set(approx) == {x["id"] for x in top}
            orig.append(metrics([x["id"] for x in top], gold))
            app.append(metrics(approx, gold))
            low.append(metrics(worst, gold))
            high.append(metrics(best, gold))
            if any(low[-1][k] != high[-1][k] for k in ("mrr", "r5", "top1")):
                uncertain.append(r["qid"])
        affected[mode] = uncertain
        print(f"| {SHORT[mode]} | {average(m['r10'] for m in orig):.4f} | {average(m['r5'] for m in orig):.4f} | "
              f"{average(m['r5'] for m in low):.4f}～{average(m['r5'] for m in high):.4f} | "
              f"{average(m['mrr'] for m in orig):.4f} | {average(m['mrr'] for m in app):.4f} | "
              f"{average(m['mrr'] for m in low):.4f} | {average(m['mrr'] for m in high):.4f} | "
              f"{sum(m['top1'] for m in orig)} | {sum(m['top1'] for m in low)}～{sum(m['top1'] for m in high)} |")
    print("\n近似有不确定性（上下界不同）的题：\n")
    print("| 模式 | 题数 | 题号 |\n|---|---:|---|")
    for mode, qids in affected.items():
        print(f"| {SHORT[mode]} | {len(qids)} | {' '.join(qids) or '—'} |")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("part", choices=("tune", "test"))
    parser.add_argument("path", nargs="?", type=Path)
    parser.add_argument("--eval", type=Path, default=ROOT / "data" / "eval" / "test_v1" / "eval_test.txt")
    args = parser.parse_args()
    if args.part == "tune":
        if args.path is None:
            parser.error("tune 需要给出 eval_recall.py --order-compare 的输出文件。")
        run_tune(args.path)
    else:
        run_test(args.eval.resolve())


if __name__ == "__main__":
    main()
