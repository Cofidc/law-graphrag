# 测试集说明

## 正式测试集 `testset_v1.jsonl`（110 题，2026-11-26 定稿）

由两批题合并而成：
- `C01`～`C20`：阶段 1 的跨条题（`cross_draft.jsonl`，Gemini 出题，Claude 修订）。
- `N001`～`N090`：阶段 3 新出的题（`draft_v2.jsonl`，Gemini 出题）。

标准法条和答案要点由 Claude 对照法条原文逐题核定（出题的 Gemini 不参与定稿）。核定时对 `draft_v2` 未改动标准法条；对 `cross_draft` 的修改见 `cross_draft_notes.md` 第四节。

### 字段

| 字段 | 说明 |
|---|---|
| `qid` | 题号 |
| `question` | 问题 |
| `type` | `single` 单条 / `cross` 跨条 / `procedure` 程序 / `insufficient` 证据不足。优先级：先判证据不足，再判程序，其余按所需法条数 |
| `intents` | 问题意图（多选）：`consequence` 后果 / `condition` 条件 / `procedure` 程序 / `calculation` 计算 / `definition` 定义 |
| `gold_articles` | 标准法条 id；证据不足题为空 |
| `related_articles` | 仅部分证据不足题有：语料中只有授权或原则性规定、答不了核心问题的相关条文，不计入检索指标 |
| `answer_points` | 答案要点，每条对应标准法条 |
| `topic` | 话题（11 类） |
| `case_id` | 同一案情的改写题共享 `case_id`；没有改写的等于自己的 `qid` |
| `has_ref_edge` | 标准法条两两之间是否在显式引用边（`edges_refs.jsonl`）两跳内连通；单条题为 `null` |
| `split` | `tune` 调参集 / `test` 测试集 |
| `source` | 来自哪一批 |

### 划分

| | single | cross | procedure | insufficient | 合计 |
|---|---:|---:|---:|---:|---:|
| tune 调参集 | 3 | 17 | 7 | 3 | 30 |
| test 测试集 | 20 | 30 | 20 | 10 | 80 |

- `C01`～`C20` 在阶段 1～2 已多次用于设计和调参，**全部放入调参集**。
- 新题按案情（`case_id`）整组划分，固定随机种子 42 按题型抽取，同一案情的改写题不跨集合。为让意图识别有“定义”类示例，把 `N012` 换入调参集、`N019` 换入测试集。
- 测试集只在参数冻结后跑一次；调参集可反复使用。

### 历史文件
- `cross_draft.jsonl`、`cross_draft_notes.md`：阶段 1 初稿和修订记录。
- `draft_v2.jsonl`、`draft_v2_notes.md`：阶段 3 初稿和出题说明。

## 拒答调参题 `refusal_tune.jsonl`（15 题，2026-11-26 定稿）

只用于确定拒答策略的阈值（`docs/生成与拒答设计.md` 第 5 节），不参与任何检索或答案评测，也不并入 `testset_v1.jsonl`。Gemini 出题，Claude 逐题核对“语料确实答不了核心问题”，并核对与测试集无重复话题。其中 10 题属于劳动领域但答案在语料外的规定（`in_domain`），5 题核心法律关系不属于劳动法（`out_of_domain`）。R07、R13 与测试集题目有字面相近处（`ldf:51`、“法定代表人”），核心问题不同，作为检验“字面相似但答不了”的样本保留。
