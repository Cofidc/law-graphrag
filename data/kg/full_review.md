# 阶段 2C 全量图谱抽取核对

共 40 条法条。

## 20 题标准法条两跳连通性

边可双向遍历，箭头标记原始方向。路径最多两条边。可经全语料的法条或试点图谱中间节点。
纯引用基线在同一口径下只用 CITES。扩充图使用 CITES、ELABORATES、SANCTIONS 及同类中间节点边。

| 题号 | 标准法条对 | 仅 CITES | 扩充图 | 增加 |
|---|---:|---:|---:|---:|
| C01 | 6 | 2 | 6 | 4 |
| C02 | 6 | 0 | 6 | 6 |
| C03 | 3 | 3 | 3 | 0 |
| C04 | 3 | 3 | 3 | 0 |
| C05 | 1 | 0 | 1 | 1 |
| C06 | 6 | 5 | 6 | 1 |
| C07 | 6 | 2 | 6 | 4 |
| C08 | 3 | 0 | 3 | 3 |
| C09 | 6 | 5 | 5 | 0 |
| C10 | 6 | 0 | 6 | 6 |
| C11 | 3 | 0 | 2 | 2 |
| C12 | 3 | 3 | 3 | 0 |
| C13 | 3 | 0 | 1 | 1 |
| C14 | 3 | 1 | 1 | 0 |
| C15 | 6 | 0 | 5 | 5 |
| C16 | 3 | 1 | 3 | 2 |
| C17 | 3 | 3 | 3 | 0 |
| C18 | 6 | 0 | 4 | 4 |
| C19 | 1 | 0 | 1 | 1 |
| C20 | 6 | 6 | 6 | 0 |
| 合计 | 83 | 34 | 74 | 40 |

### C01

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:21` ↔ `ldhtf:39` | `ldhtf:21 —CITES→ ldhtf:39` | `ldhtf:21 —CITES→ ldhtf:39`<br>`ldhtf:21 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:39`<br>`ldhtf:21 —PROVIDES→ Consequence:用人单位解除劳动合同 ←PROVIDES— ldhtf:39`<br>`ldhtf:21 ←SANCTIONS— ldhtf:87 —SANCTIONS→ ldhtf:39` |
| `ldhtf:21` ↔ `ldhtf:87` | — | `ldhtf:21 ←SANCTIONS— ldhtf:87`<br>`ldhtf:21 —CITES→ ldhtf:39 ←SANCTIONS— ldhtf:87`<br>`ldhtf:21 —CITES→ ldhtf:40 ←SANCTIONS— ldhtf:87` |
| `ldhtf:21` ↔ `ldhtf:47` | — | `ldhtf:21 ←SANCTIONS— ldhtf:87 —CITES→ ldhtf:47` |
| `ldhtf:39` ↔ `ldhtf:87` | — | `ldhtf:39 ←SANCTIONS— ldhtf:87`<br>`ldhtf:39 ←CITES— jieshi1:47 ←SANCTIONS— ldhtf:87`<br>`ldhtf:39 ←CITES— ldhtf:21 ←SANCTIONS— ldhtf:87` |
| `ldhtf:39` ↔ `ldhtf:47` | — | `ldhtf:39 ←SANCTIONS— ldhtf:87 —CITES→ ldhtf:47` |
| `ldhtf:87` ↔ `ldhtf:47` | `ldhtf:87 —CITES→ ldhtf:47` | `ldhtf:87 —CITES→ ldhtf:47`<br>`ldhtf:87 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf:47` |

### C02

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:19` ↔ `ldhtf:83` | — | `ldhtf:19 ←SANCTIONS— ldhtf:83`<br>`ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:83`<br>`ldhtf:19 —ELABORATES→ ldf:21 ←SANCTIONS— ldhtf:83` |
| `ldhtf:19` ↔ `ldhtf_ssl:15` | — | `ldhtf:19 ←ELABORATES— ldhtf_ssl:15`<br>`ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf_ssl:15` |
| `ldhtf:19` ↔ `ldhtf:20` | — | `ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20`<br>`ldhtf:19 ←ELABORATES— ldhtf_ssl:15 —ELABORATES→ ldhtf:20` |
| `ldhtf:83` ↔ `ldhtf_ssl:15` | — | `ldhtf:83 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf_ssl:15`<br>`ldhtf:83 —SANCTIONS→ ldhtf:19 ←ELABORATES— ldhtf_ssl:15` |
| `ldhtf:83` ↔ `ldhtf:20` | — | `ldhtf:83 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20` |
| `ldhtf_ssl:15` ↔ `ldhtf:20` | — | `ldhtf_ssl:15 —ELABORATES→ ldhtf:20`<br>`ldhtf_ssl:15 —ABOUT→ Concept:最低工资标准 ←ABOUT— ldhtf:20`<br>`ldhtf_ssl:15 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20`<br>`ldhtf_ssl:15 —APPLIES_WHEN→ Situation:劳动者在试用期提供劳动 ←APPLIES_WHEN— ldhtf:20`<br>`ldhtf_ssl:15 —ELABORATES→ ldf:48 ←ELABORATES— ldhtf:20` |

### C03

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:42` ↔ `ldhtf:45` | `ldhtf:42 ←CITES— ldhtf:45` | `ldhtf:42 ←CITES— ldhtf:45`<br>`ldhtf:42 ←CITES— jieshi2:8 —ELABORATES→ ldhtf:45`<br>`ldhtf:42 ←SANCTIONS— ldhtf:87 —SANCTIONS→ ldhtf:45` |
| `ldhtf:42` ↔ `jieshi2:8` | `ldhtf:42 ←CITES— jieshi2:8` | `ldhtf:42 ←CITES— jieshi2:8`<br>`ldhtf:42 ←CITES— ldhtf:45 ←ELABORATES— jieshi2:8` |
| `ldhtf:45` ↔ `jieshi2:8` | `ldhtf:45 —CITES→ ldhtf:42 ←CITES— jieshi2:8` | `ldhtf:45 ←ELABORATES— jieshi2:8`<br>`ldhtf:45 —ABOUT→ Concept:劳动合同续延 ←ABOUT— jieshi2:8`<br>`ldhtf:45 —APPLIES_WHEN→ Situation:劳动合同期满 ←APPLIES_WHEN— jieshi2:8`<br>`ldhtf:45 —CITES→ ldhtf:42 ←CITES— jieshi2:8` |

### C04

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:14` ↔ `jieshi2:10` | `ldhtf:14 ←CITES— jieshi2:10` | `ldhtf:14 ←CITES— jieshi2:10`<br>`ldhtf:14 —ABOUT→ Concept:固定期限劳动合同 ←ABOUT— jieshi2:10`<br>`ldhtf:14 ←CITES— ldhtf_ssl:11 ←ELABORATES— jieshi2:10` |
| `ldhtf:14` ↔ `ldhtf_ssl:11` | `ldhtf:14 ←CITES— ldhtf_ssl:11` | `ldhtf:14 ←CITES— ldhtf_ssl:11`<br>`ldhtf:14 —ABOUT→ Concept:劳动者与用人单位协商一致 ←ABOUT— ldhtf_ssl:11`<br>`ldhtf:14 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf_ssl:11`<br>`ldhtf:14 ←CITES— jieshi2:10 —ELABORATES→ ldhtf_ssl:11`<br>`ldhtf:14 —GOVERNS→ Procedure:协商 ←GOVERNS— ldhtf_ssl:11` |
| `jieshi2:10` ↔ `ldhtf_ssl:11` | `jieshi2:10 —CITES→ ldhtf:14 ←CITES— ldhtf_ssl:11` | `jieshi2:10 —ELABORATES→ ldhtf_ssl:11`<br>`jieshi2:10 —CITES→ ldhtf:14 ←CITES— ldhtf_ssl:11` |

### C05

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:42` ↔ `jieshi2:17` | — | `ldhtf:42 ←ELABORATES— jieshi2:17` |

### C06

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:47` ↔ `ldhtf:87` | `ldhtf:47 ←CITES— ldhtf:87` | `ldhtf:47 ←CITES— ldhtf:87`<br>`ldhtf:47 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf:87` |
| `ldhtf:47` ↔ `ldhtf_ssl:25` | `ldhtf:47 ←CITES— ldhtf:87 ←CITES— ldhtf_ssl:25` | `ldhtf:47 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:25`<br>`ldhtf:47 ←CITES— ldhtf:87 ←CITES— ldhtf_ssl:25` |
| `ldhtf:47` ↔ `ldhtf_ssl:27` | `ldhtf:47 ←CITES— ldhtf_ssl:27` | `ldhtf:47 ←CITES— ldhtf_ssl:27`<br>`ldhtf:47 —ABOUT→ Concept:月工资 ←ABOUT— ldhtf_ssl:27`<br>`ldhtf:47 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:27`<br>`ldhtf:47 —ELABORATES→ ldf:28 ←ELABORATES— ldhtf_ssl:27` |
| `ldhtf:87` ↔ `ldhtf_ssl:25` | `ldhtf:87 ←CITES— ldhtf_ssl:25` | `ldhtf:87 ←CITES— ldhtf_ssl:25`<br>`ldhtf:87 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:25`<br>`ldhtf:87 —ABOUT→ Concept:赔偿金 ←ABOUT— ldhtf_ssl:25`<br>`ldhtf:87 —APPLIES_WHEN→ Situation:用人单位违反规定解除或终止劳动合同 ←APPLIES_WHEN— ldhtf_ssl:25`<br>`ldhtf:87 ←CITES— ldhtf:48 ←ELABORATES— ldhtf_ssl:25`<br>`ldhtf:87 —SANCTIONS→ ldhtf:46 ←ELABORATES— ldhtf_ssl:25` |
| `ldhtf:87` ↔ `ldhtf_ssl:27` | `ldhtf:87 —CITES→ ldhtf:47 ←CITES— ldhtf_ssl:27` | `ldhtf:87 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:27`<br>`ldhtf:87 —CITES→ ldhtf:47 ←CITES— ldhtf_ssl:27`<br>`ldhtf:87 —SANCTIONS→ ldhtf:46 ←ELABORATES— ldhtf_ssl:27` |
| `ldhtf_ssl:25` ↔ `ldhtf_ssl:27` | — | `ldhtf_ssl:25 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:27`<br>`ldhtf_ssl:25 —ELABORATES→ ldhtf:46 ←ELABORATES— ldhtf_ssl:27` |

### C07

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:82` ↔ `ldhtf_ssl:7` | `ldhtf:82 ←CITES— ldhtf_ssl:7` | `ldhtf:82 ←CITES— ldhtf_ssl:7`<br>`ldhtf:82 —ABOUT→ Concept:二倍工资 ←ABOUT— ldhtf_ssl:7`<br>`ldhtf:82 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:6 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:7 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:9 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 —PROVIDES→ Consequence:二倍工资按月计算 ←PROVIDES— ldhtf_ssl:7`<br>`ldhtf:82 —SANCTIONS→ ldhtf:10 ←ELABORATES— ldhtf_ssl:7` |
| `ldhtf:82` ↔ `jieshi2:9` | — | `ldhtf:82 ←ELABORATES— jieshi2:9`<br>`ldhtf:82 —ABOUT→ Concept:二倍工资 ←ABOUT— jieshi2:9`<br>`ldhtf:82 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— jieshi2:9`<br>`ldhtf:82 ←CITES— ldhtf_ssl:7 ←ELABORATES— jieshi2:9`<br>`ldhtf:82 —SANCTIONS→ ldhtf:14 ←CITES— jieshi2:9` |
| `ldhtf:82` ↔ `ldhtf:14` | — | `ldhtf:82 —SANCTIONS→ ldhtf:14`<br>`ldhtf:82 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf:14`<br>`ldhtf:82 ←ELABORATES— jieshi2:9 —CITES→ ldhtf:14` |
| `ldhtf_ssl:7` ↔ `jieshi2:9` | — | `ldhtf_ssl:7 ←ELABORATES— jieshi2:9`<br>`ldhtf_ssl:7 —ABOUT→ Concept:二倍工资 ←ABOUT— jieshi2:9`<br>`ldhtf_ssl:7 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— jieshi2:9`<br>`ldhtf_ssl:7 —CITES→ ldhtf:82 ←ELABORATES— jieshi2:9` |
| `ldhtf_ssl:7` ↔ `ldhtf:14` | — | `ldhtf_ssl:7 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf:14`<br>`ldhtf_ssl:7 —APPLIES_WHEN→ Situation:用人单位自用工之日起满一年未订立书面劳动合同 ←APPLIES_WHEN— ldhtf:14`<br>`ldhtf_ssl:7 —CITES→ ldhtf:82 —SANCTIONS→ ldhtf:14`<br>`ldhtf_ssl:7 ←ELABORATES— jieshi2:9 —CITES→ ldhtf:14`<br>`ldhtf_ssl:7 —PROVIDES→ Consequence:用人单位与劳动者订立无固定期限劳动合同 ←PROVIDES— ldhtf:14` |
| `jieshi2:9` ↔ `ldhtf:14` | `jieshi2:9 —CITES→ ldhtf:14` | `jieshi2:9 —CITES→ ldhtf:14`<br>`jieshi2:9 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf:14`<br>`jieshi2:9 —ELABORATES→ ldhtf:82 —SANCTIONS→ ldhtf:14` |

### C08

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:47` ↔ `ldhtf_ssl:10` | — | `ldhtf:47 ←ELABORATES— ldhtf_ssl:10`<br>`ldhtf:47 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf_ssl:10` |
| `ldhtf:47` ↔ `jieshi1:46` | — | `ldhtf:47 —ABOUT→ Concept:经济补偿 ←ABOUT— jieshi1:46`<br>`ldhtf:47 ←ELABORATES— ldhtf_ssl:10 ←ELABORATES— jieshi1:46` |
| `ldhtf_ssl:10` ↔ `jieshi1:46` | — | `ldhtf_ssl:10 ←ELABORATES— jieshi1:46`<br>`ldhtf_ssl:10 —ABOUT→ Concept:工作年限合并计算 ←ABOUT— jieshi1:46`<br>`ldhtf_ssl:10 —ABOUT→ Concept:经济补偿 ←ABOUT— jieshi1:46`<br>`ldhtf_ssl:10 —APPLIES_WHEN→ Situation:劳动者非因本人原因被安排到新用人单位工作 ←APPLIES_WHEN— jieshi1:46` |

### C09

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:65` ↔ `ldhtf:40` | `ldhtf:65 —CITES→ ldhtf:40` | `ldhtf:65 —CITES→ ldhtf:40`<br>`ldhtf:65 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:40` |
| `ldhtf:65` ↔ `ldhtf_ssl:31` | — | — |
| `ldhtf:65` ↔ `ldhtf:46` | `ldhtf:65 —CITES→ ldhtf:36 ←CITES— ldhtf:46`<br>`ldhtf:65 —CITES→ ldhtf:38 ←CITES— ldhtf:46`<br>`ldhtf:65 —CITES→ ldhtf:40 ←CITES— ldhtf:46` | `ldhtf:65 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:46`<br>`ldhtf:65 —CITES→ ldhtf:36 ←CITES— ldhtf:46`<br>`ldhtf:65 —CITES→ ldhtf:38 ←CITES— ldhtf:46`<br>`ldhtf:65 —CITES→ ldhtf:40 ←CITES— ldhtf:46` |
| `ldhtf:40` ↔ `ldhtf_ssl:31` | `ldhtf:40 ←CITES— ldhtf:46 ←CITES— ldhtf_ssl:31` | `ldhtf:40 ←CITES— ldhtf:46 ←CITES— ldhtf_ssl:31` |
| `ldhtf:40` ↔ `ldhtf:46` | `ldhtf:40 ←CITES— ldhtf:46` | `ldhtf:40 ←CITES— ldhtf:46`<br>`ldhtf:40 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:46`<br>`ldhtf:40 ←SANCTIONS— ldhtf:87 —SANCTIONS→ ldhtf:46` |
| `ldhtf_ssl:31` ↔ `ldhtf:46` | `ldhtf_ssl:31 —CITES→ ldhtf:46` | `ldhtf_ssl:31 —CITES→ ldhtf:46`<br>`ldhtf_ssl:31 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf:46` |

### C10

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:63` ↔ `ldhtf:66` | — | `ldhtf:63 ←SANCTIONS— ldhtf:92 —SANCTIONS→ ldhtf:66`<br>`ldhtf:63 ←SANCTIONS— ldhtf_ssl:35 —SANCTIONS→ ldhtf:66` |
| `ldhtf:63` ↔ `ldhtf_ssl:35` | — | `ldhtf:63 ←SANCTIONS— ldhtf_ssl:35` |
| `ldhtf:63` ↔ `ldhtf:92` | — | `ldhtf:63 ←SANCTIONS— ldhtf:92` |
| `ldhtf:66` ↔ `ldhtf_ssl:35` | — | `ldhtf:66 ←SANCTIONS— ldhtf_ssl:35`<br>`ldhtf:66 —ABOUT→ Concept:劳务派遣用工 ←ABOUT— ldhtf_ssl:35` |
| `ldhtf:66` ↔ `ldhtf:92` | — | `ldhtf:66 ←SANCTIONS— ldhtf:92` |
| `ldhtf_ssl:35` ↔ `ldhtf:92` | — | `ldhtf_ssl:35 —ABOUT→ Concept:连带赔偿责任 ←ABOUT— ldhtf:92`<br>`ldhtf_ssl:35 —APPLIES_WHEN→ Situation:用工单位给被派遣劳动者造成损害 ←APPLIES_WHEN— ldhtf:92`<br>`ldhtf_ssl:35 —APPLIES_WHEN→ Situation:用工单位违反劳务派遣规定 ←APPLIES_WHEN— ldhtf:92`<br>`ldhtf_ssl:35 —GOVERNS→ Procedure:劳动保障监察 ←GOVERNS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:57 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:58 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:59 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:60 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:61 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:62 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:63 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:65 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:66 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:67 ←SANCTIONS— ldhtf:92` |

### C11

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldf:41` ↔ `ldf:44` | — | `ldf:41 —ABOUT→ Concept:延长工作时间 ←ABOUT— ldf:44` |
| `ldf:41` ↔ `jieshi1:42` | — | — |
| `ldf:44` ↔ `jieshi1:42` | — | `ldf:44 —ABOUT→ Concept:加班费 ←ABOUT— jieshi1:42`<br>`ldf:44 —ELABORATES→ ldhtf:31 ←ELABORATES— jieshi1:42` |

### C12

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:30` ↔ `ldzytjzcf:16` | `ldhtf:30 ←CITES— jieshi1:13 —CITES→ ldzytjzcf:16` | `ldhtf:30 ←ELABORATES— ldzytjzcf:16`<br>`ldhtf:30 ←CITES— jieshi1:13 —CITES→ ldzytjzcf:16`<br>`ldhtf:30 —GOVERNS→ Procedure:支付令 ←GOVERNS— ldzytjzcf:16`<br>`ldhtf:30 —PROVIDES→ Consequence:人民法院依法发出支付令 ←PROVIDES— ldzytjzcf:16` |
| `ldhtf:30` ↔ `jieshi1:13` | `ldhtf:30 ←CITES— jieshi1:13` | `ldhtf:30 ←CITES— jieshi1:13`<br>`ldhtf:30 ←ELABORATES— ldzytjzcf:16 ←CITES— jieshi1:13`<br>`ldhtf:30 —GOVERNS→ Procedure:支付令 ←GOVERNS— jieshi1:13` |
| `ldzytjzcf:16` ↔ `jieshi1:13` | `ldzytjzcf:16 ←CITES— jieshi1:13` | `ldzytjzcf:16 ←CITES— jieshi1:13`<br>`ldzytjzcf:16 —ELABORATES→ ldhtf:30 ←CITES— jieshi1:13`<br>`ldzytjzcf:16 —GOVERNS→ Procedure:支付令 ←GOVERNS— jieshi1:13` |

### C13

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldf:50` ↔ `ldhtf:85` | — | `ldf:50 ←SANCTIONS— ldhtf:85`<br>`ldf:50 ←ELABORATES— ldhtf:30 ←SANCTIONS— ldhtf:85` |
| `ldf:50` ↔ `jieshi1:15` | — | — |
| `ldhtf:85` ↔ `jieshi1:15` | — | — |

### C14

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `gsbxtl:14` ↔ `gsbxtl:16` | `gsbxtl:14 ←CITES— gsbxtl:16` | `gsbxtl:14 ←CITES— gsbxtl:16`<br>`gsbxtl:14 —PROVIDES→ Consequence:认定为工伤 ←PROVIDES— gsbxtl:16` |
| `gsbxtl:14` ↔ `gsbxtl:17` | — | — |
| `gsbxtl:16` ↔ `gsbxtl:17` | — | — |

### C15

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `gsbxtl:33` ↔ `gsbxtl:37` | — | — |
| `gsbxtl:33` ↔ `shbxf:38` | — | `gsbxtl:33 —GOVERNS→ Procedure:劳动能力鉴定 ←GOVERNS— shbxf:38` |
| `gsbxtl:33` ↔ `shbxf:39` | — | `gsbxtl:33 ←ELABORATES— shbxf:39`<br>`gsbxtl:33 —ABOUT→ Concept:停工留薪期 ←ABOUT— shbxf:39` |
| `gsbxtl:37` ↔ `shbxf:38` | — | `gsbxtl:37 ←ELABORATES— shbxf:38`<br>`gsbxtl:37 —ABOUT→ Concept:一次性工伤医疗补助金 ←ABOUT— shbxf:38` |
| `gsbxtl:37` ↔ `shbxf:39` | — | `gsbxtl:37 —ABOUT→ Concept:一次性伤残就业补助金 ←ABOUT— shbxf:39`<br>`gsbxtl:37 —PROVIDES→ Consequence:用人单位支付一次性伤残就业补助金 ←PROVIDES— shbxf:39` |
| `shbxf:38` ↔ `shbxf:39` | — | `shbxf:38 —ABOUT→ Concept:工伤保险待遇 ←ABOUT— shbxf:39`<br>`shbxf:38 —APPLIES_WHEN→ Situation:劳动者终止或解除劳动合同 ←APPLIES_WHEN— shbxf:39` |

### C16

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `shbxf:41` ↔ `shbxf:63` | `shbxf:41 —CITES→ shbxf:63` | `shbxf:41 —CITES→ shbxf:63`<br>`shbxf:41 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— shbxf:63` |
| `shbxf:41` ↔ `gsbxtl:62` | — | `shbxf:41 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— gsbxtl:62` |
| `shbxf:63` ↔ `gsbxtl:62` | — | `shbxf:63 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— gsbxtl:62` |

### C17

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:38` ↔ `ldhtf:46` | `ldhtf:38 ←CITES— ldhtf:46` | `ldhtf:38 ←CITES— ldhtf:46`<br>`ldhtf:38 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:46`<br>`ldhtf:38 ←CITES— jieshi1:46 —ELABORATES→ ldhtf:46`<br>`ldhtf:38 ←CITES— jieshi2:19 —ELABORATES→ ldhtf:46`<br>`ldhtf:38 ←ELABORATES— jieshi1:45 —ELABORATES→ ldhtf:46` |
| `ldhtf:38` ↔ `jieshi2:19` | `ldhtf:38 ←CITES— jieshi2:19` | `ldhtf:38 ←CITES— jieshi2:19`<br>`ldhtf:38 —APPLIES_WHEN→ Situation:用人单位未依法为劳动者缴纳社会保险费 ←APPLIES_WHEN— jieshi2:19`<br>`ldhtf:38 ←CITES— ldhtf:46 ←ELABORATES— jieshi2:19` |
| `ldhtf:46` ↔ `jieshi2:19` | `ldhtf:46 —CITES→ ldhtf:38 ←CITES— jieshi2:19` | `ldhtf:46 ←ELABORATES— jieshi2:19`<br>`ldhtf:46 —ABOUT→ Concept:经济补偿 ←ABOUT— jieshi2:19`<br>`ldhtf:46 —CITES→ ldhtf:38 ←CITES— jieshi2:19` |

### C18

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `shbxf:45` ↔ `shbxf:46` | — | `shbxf:45 —ABOUT→ Concept:失业保险金 ←ABOUT— shbxf:46` |
| `shbxf:45` ↔ `shbxf:50` | — | `shbxf:45 —ABOUT→ Concept:失业保险金 ←ABOUT— shbxf:50`<br>`shbxf:45 —APPLIES_WHEN→ Situation:劳动者已进行失业登记并有求职要求 ←APPLIES_WHEN— shbxf:50`<br>`shbxf:45 —GOVERNS→ Procedure:失业保险金申领 ←GOVERNS— shbxf:50`<br>`shbxf:45 —GOVERNS→ Procedure:失业登记 ←GOVERNS— shbxf:50` |
| `shbxf:45` ↔ `ldhtf:50` | — | — |
| `shbxf:46` ↔ `shbxf:50` | — | `shbxf:46 —ABOUT→ Concept:失业保险金 ←ABOUT— shbxf:50`<br>`shbxf:46 —ABOUT→ Concept:失业保险金领取期限 ←ABOUT— shbxf:50` |
| `shbxf:46` ↔ `ldhtf:50` | — | — |
| `shbxf:50` ↔ `ldhtf:50` | — | `shbxf:50 —ABOUT→ Concept:劳动合同解除或终止证明 ←ABOUT— ldhtf:50`<br>`shbxf:50 —ABOUT→ Concept:解除或终止劳动合同证明 ←ABOUT— ldhtf:50`<br>`shbxf:50 —APPLIES_WHEN→ Situation:用人单位解除或终止劳动合同 ←APPLIES_WHEN— ldhtf:50`<br>`shbxf:50 —PROVIDES→ Consequence:用人单位出具解除或终止劳动合同证明 ←PROVIDES— ldhtf:50`<br>`shbxf:50 ←SANCTIONS— shbxf:85 —SANCTIONS→ ldhtf:50` |

### C19

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldzytjzcf:27` ↔ `jieshi2:20` | — | `ldzytjzcf:27 ←ELABORATES— jieshi2:20`<br>`ldzytjzcf:27 —GOVERNS→ Procedure:劳动仲裁 ←GOVERNS— jieshi2:20` |

### C20

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldzytjzcf:47` ↔ `ldzytjzcf:48` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48`<br>`ldzytjzcf:47 ←ELABORATES— jieshi1:20 —ELABORATES→ ldzytjzcf:48` |
| `ldzytjzcf:47` ↔ `ldzytjzcf:49` | `ldzytjzcf:47 ←CITES— ldzytjzcf:49` | `ldzytjzcf:47 ←CITES— ldzytjzcf:49`<br>`ldzytjzcf:47 ←ELABORATES— jieshi1:25 —ELABORATES→ ldzytjzcf:49` |
| `ldzytjzcf:47` ↔ `jieshi1:21` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48 ←CITES— jieshi1:21`<br>`ldzytjzcf:47 ←CITES— ldzytjzcf:49 ←CITES— jieshi1:21` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48 ←CITES— jieshi1:21`<br>`ldzytjzcf:47 ←CITES— ldzytjzcf:49 ←CITES— jieshi1:21` |
| `ldzytjzcf:48` ↔ `ldzytjzcf:49` | `ldzytjzcf:48 ←CITES— jieshi1:21 —CITES→ ldzytjzcf:49`<br>`ldzytjzcf:48 —CITES→ ldzytjzcf:47 ←CITES— ldzytjzcf:49` | `ldzytjzcf:48 —ABOUT→ Concept:仲裁裁决书 ←ABOUT— ldzytjzcf:49`<br>`ldzytjzcf:48 ←CITES— jieshi1:21 —CITES→ ldzytjzcf:49`<br>`ldzytjzcf:48 —CITES→ ldzytjzcf:47 ←CITES— ldzytjzcf:49`<br>`ldzytjzcf:48 —GOVERNS→ Procedure:诉讼 ←GOVERNS— ldzytjzcf:49` |
| `ldzytjzcf:48` ↔ `jieshi1:21` | `ldzytjzcf:48 ←CITES— jieshi1:21` | `ldzytjzcf:48 ←CITES— jieshi1:21`<br>`ldzytjzcf:48 —GOVERNS→ Procedure:诉讼 ←GOVERNS— jieshi1:21` |
| `ldzytjzcf:49` ↔ `jieshi1:21` | `ldzytjzcf:49 ←CITES— jieshi1:21` | `ldzytjzcf:49 ←CITES— jieshi1:21`<br>`ldzytjzcf:49 —GOVERNS→ Procedure:撤销仲裁裁决 ←GOVERNS— jieshi1:21`<br>`ldzytjzcf:49 —GOVERNS→ Procedure:诉讼 ←GOVERNS— jieshi1:21` |

## 《劳动合同法》第四条 · `ldhtf:4`

入样依据：原 40 条抽样。

### 原文

> 第四条 用人单位应当依法建立和完善劳动规章制度，保障劳动者享有劳动权利、履行劳动义务。
> 用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时，应当经职工代表大会或者全体职工讨论，提出方案和意见，与工会或者职工代表平等协商确定。
> 在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的，有权向用人单位提出，通过协商予以修改完善。
> 用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者。

### 节点与边

- `ELABORATES` `ldhtf:4` → `ldf:4` · `{"source_article": "ldhtf:4", "reason": "《劳动合同法》第四条在《劳动法》第四条要求用人单位依法建立和完善规章制度的基础上，进一步细化了直接涉及劳动者切身利益的规章制度的制定程序（职工代表大会或全体职工讨论、与工会或职工代表平等协商确定）、实施中的修改完善机制以及公示或告知义务，属于对基础条文的具体化执行，且两条不冲突。", "confidence": 0.9}`
- `SANCTIONS` `ldf:89` → `ldhtf:4` · `{"source_article": "ldf:89", "reason": "《劳动法》第八十九条规定用人单位制定的劳动规章制度违反法律、法规规定时的行政责任（警告、责令改正）和赔偿责任，指向《劳动合同法》第四条关于用人单位应当依法建立和完善劳动规章制度、制定涉及劳动者切身利益规章制度须经民主程序并公示告知的义务规范，属于对违反规章制度合法性义务的罚则。", "confidence": 0.82}`
- `ELABORATES` `ldhtf:4` → `ldf:3` · `{"source_article": "ldhtf:4", "reason": "《劳动合同法》第四条要求用人单位依法建立和完善劳动规章制度，并通过民主程序制定、协商修改及公示告知涉及劳动者切身利益的规章制度，为《劳动法》第三条所确立的劳动者劳动权利和履行劳动义务提供具体制度保障与程序细化，二者不冲突且无显式引用，属于细化执行关系。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:80` → `ldhtf:4` · `{"source_article": "ldhtf:80", "reason": "第八十条针对用人单位规章制度违反法律、法规规定的行为，规定劳动行政部门责令改正、警告及损害赔偿责任；第四条则规定用人单位依法建立和完善规章制度、制定涉及切身利益规章须经民主程序并公示告知等义务。第八十条的罚则指向第四条所设的规章制度合法性及程序义务，属于对违反该行为规范的法律责任规定。", "confidence": 0.93}`
- `ABOUT` `ldhtf:4` → `Concept:劳动规章制度` · `{"source_article": "ldhtf:4", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动规章制度」
  - 节点 `{"label": "Concept", "name": "劳动规章制度", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位制定直接涉及劳动者切身利益的规章制度` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位制定直接涉及劳动者切身利益的规章制度", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位修改直接涉及劳动者切身利益的规章制度` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位修改直接涉及劳动者切身利益的规章制度", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位决定直接涉及劳动者切身利益的重大事项` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位决定直接涉及劳动者切身利益的重大事项", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:工会认为规章制度不适当向用人单位提出` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的，有权向用人单位提出」
  - 节点 `{"label": "Situation", "name": "工会认为规章制度不适当向用人单位提出", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:职工认为规章制度不适当向用人单位提出` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的，有权向用人单位提出」
  - 节点 `{"label": "Situation", "name": "职工认为规章制度不适当向用人单位提出", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `GOVERNS` `ldhtf:4` → `Procedure:协商` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null}`
  - 证据「与工会或者职工代表平等协商确定」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`
- `GOVERNS` `ldhtf:4` → `Procedure:协商` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null}`
  - 证据「通过协商予以修改完善」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`

### 法条对候选判定

- A `ldhtf:4` · B `ldf:4` · ldhtf:4 cross 第 1 位（0.8582）、ldf:4 cross 第 1 位（0.8582） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。《劳动合同法》第四条在《劳动法》第四条要求用人单位依法建立和完善规章制度的基础上，进一步细化了直接涉及劳动者切身利益的规章制度的制定程序（职工代表大会或全体职工讨论、与工会或职工代表平等协商确定）、实施中的修改完善机制以及公示或告知义务，属于对基础条文的具体化执行，且两条不冲突。
- A `ldhtf:4` · B `ldzytjzcf:4` · ldhtf:4 cross 第 2 位（0.7666） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位建立规章制度及民主程序、公示义务；B条规定劳动争议发生后劳动者协商和解的权利。两者主题不同，无显式引用，且不存在细化、替代或罚则关系。
- A `ldhtf:4` · B `ldf:33` · ldhtf:4 cross 第 3 位（0.7658） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位制定直接涉及劳动者切身利益的规章制度或重大事项时须经职工代表大会或全体职工讨论、与工会或职工代表平等协商确定，并须公示或告知；B条规定企业职工一方与企业可签订集体合同，草案须提交职工代表大会或全体职工讨论通过。两者主题相近但规范对象不同：A针对用人单位内部劳动规章制度的制定程序，B针对集体合同的签订程序，二者不构成同一事项上新旧法或特别法与一般法的替代关系，B也未细化或执行A，且无违反A义务的罚则规定，故无法确立所列关系。
- A `ldhtf:4` · B `ldf:89` · ldhtf:4 cross 第 4 位（0.7603） · `SANCTIONS` `B->A` · 置信度 0.82 · `accepted`。《劳动法》第八十九条规定用人单位制定的劳动规章制度违反法律、法规规定时的行政责任（警告、责令改正）和赔偿责任，指向《劳动合同法》第四条关于用人单位应当依法建立和完善劳动规章制度、制定涉及劳动者切身利益规章制度须经民主程序并公示告知的义务规范，属于对违反规章制度合法性义务的罚则。
- A `ldhtf:4` · B `ldf:30` · ldhtf:4 cross 第 5 位（0.7538） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位建立规章制度及制定、修改涉及劳动者切身利益事项的民主程序和公示告知义务；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不构成细化或替代；B条并非针对违反A条行为的罚则或赔偿责任，故无法确立连边。
- A `ldf:3` · B `ldhtf:4` · ldf:3 cross 第 3 位（0.7301） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第四条要求用人单位依法建立和完善劳动规章制度，并通过民主程序制定、协商修改及公示告知涉及劳动者切身利益的规章制度，为《劳动法》第三条所确立的劳动者劳动权利和履行劳动义务提供具体制度保障与程序细化，二者不冲突且无显式引用，属于细化执行关系。
- A `ldf:8` · B `ldhtf:4` · ldf:8 cross 第 3 位（0.7479） · `NONE` `A->B` · 置信度 0.9 · `model_none`。《劳动法》第八条规定劳动者参与民主管理或与用人单位平等协商的权利；《劳动合同法》第四条则规定用人单位建立规章制度、制定涉及劳动者切身利益事项须经职工代表大会或全体职工讨论并与工会或职工代表平等协商、实施中可提出修改、以及公示告知义务。两者主题相关但规范对象和内容不同，不存在一条细化另一条的程序或要件关系，也不构成替代或罚则关系。
- A `ldf:47` · B `ldhtf:4` · ldf:47 cross 第 2 位（0.7408） · `NONE` `A->B` · 置信度 0.95 · `model_none`。《劳动法》第四十七条赋予用人单位自主确定工资分配方式和工资水平的权利，而《劳动合同法》第四条规范劳动规章制度的建立、民主程序与公示告知，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:52` · B `ldhtf:4` · ldf:52 cross 第 5 位（0.7002） · `NONE` `A->B` · 置信度 0.9 · `model_none`。《劳动法》第五十二条要求用人单位建立劳动安全卫生制度并执行国家规程标准，属于劳动安全卫生方面的实体义务；《劳动合同法》第四条则规定用人单位制定、修改涉及劳动安全卫生等切身利益的规章制度时须经民主程序并公示告知，属于规章制度制定程序。两者主题相关但规范内容不同，不存在一条对另一条的替代、细化或罚则关系，且无显式引用或冲突。
- A `ldf:53` · B `ldhtf:4` · ldf:53 cross 第 2 位（0.6543） · `NONE` `A->B` · 置信度 0.9 · `model_none`。《劳动法》第五十三条规定劳动安全卫生设施必须符合国家标准及'三同时'要求，属于劳动安全卫生设施的建设标准与程序义务；《劳动合同法》第四条第二款虽将'劳动安全卫生'列为需经民主程序制定规章制度的重大事项，但这是关于规章制度制定程序的规定，并非对第五十三条设施标准义务的细化或执行，二者主题相关但规范内容不同，不存在显式引用或冲突，也不构成罚则与行为规范的关系。
- A `ldf:68` · B `ldhtf:4` · ldf:68 cross 第 4 位（0.6774） · `NONE` `A->B` · 置信度 0.95 · `model_none`。《劳动法》第六十八条要求用人单位建立职业培训制度并提取使用经费、对技术工种上岗前培训；《劳动合同法》第四条规范劳动规章制度的建立及涉及职工培训等重大事项的民主程序与公示。两者主题相关但规范对象不同，前者是职业培训义务，后者是规章制度制定程序，不存在替代、细化或罚则关系。
- A `ldf:76` · B `ldhtf:4` · ldf:76 cross 第 1 位（0.6885） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定国家发展社会福利事业、用人单位改善集体福利；B条规定用人单位建立规章制度及涉及保险福利等事项的民主程序。两者主题相关但规范内容不同，B未细化或执行A的福利提供义务，A也未规定违反B程序义务的罚则，且无显式引用或冲突，无法确立任一关系。
- A `ldhtf:80` · B `ldhtf:4` · ldhtf:80 模型候选：该条规定用人单位应当依法建立和完善劳动规章制度，且制定直接涉及劳动者切身利益的规章制度须经民主程序并公示或告知，是规章制度合法性的义务规范 · `SANCTIONS` `A->B` · 置信度 0.93 · `accepted`。第八十条针对用人单位规章制度违反法律、法规规定的行为，规定劳动行政部门责令改正、警告及损害赔偿责任；第四条则规定用人单位依法建立和完善规章制度、制定涉及切身利益规章须经民主程序并公示告知等义务。第八十条的罚则指向第四条所设的规章制度合法性及程序义务，属于对违反该行为规范的法律责任规定。
- A `ldhtf:88` · B `ldhtf:4` · ldhtf:88 模型候选：该条要求用人单位依法建立和完善劳动规章制度、保障劳动者享有劳动权利，并须将直接涉及劳动者切身利益的规章制度公示或告知劳动者，为用人单位设定保障劳动者权益的一般义务，可作为第八十八条第四项劳动条件恶劣、损害劳动者身心健康的规范基础。 · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十八条针对强迫劳动、违章指挥、侮辱体罚等具体侵害行为规定行政处罚、刑事责任和赔偿责任；第四条是制定和完善劳动规章制度的程序性义务，二者规范对象不同，第八十八条并非违反第四条的法律后果，也不构成对第四条的细化或替代。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:4", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "直接涉及劳动者切身利益的规章制度或者重大事项", "role": "define", "paragraph": 2, "item": null, "evidence": "直接涉及劳动者切身利益的规章制度或者重大事项"}}`
- `{"article": "ldhtf:4", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位公示直接涉及劳动者切身利益的规章制度", "bearers": ["用人单位"], "paragraph": 4, "item": null, "evidence": "用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示", "polarity": "positive"}}`
- `{"article": "ldhtf:4", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位告知劳动者直接涉及劳动者切身利益的规章制度", "bearers": ["用人单位"], "paragraph": 4, "item": null, "evidence": "用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者", "polarity": "positive"}}`

## 《劳动合同法》第二十六条 · `ldhtf:26`

入样依据：原 40 条抽样。

### 原文

> 第二十六条 下列劳动合同无效或者部分无效：
> （一）以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的；
> （二）用人单位免除自己的法定责任、排除劳动者权利的；
> （三）违反法律、行政法规强制性规定的。
> 对劳动合同的无效或者部分无效有争议的，由劳动争议仲裁机构或者人民法院确认。

### 节点与边

- `ELABORATES` `ldhtf_ssl:18` → `ldhtf:26` · `{"source_article": "ldhtf_ssl:18", "reason": "实施条例第十八条第八至十项将劳动合同法第二十六条第一款所列欺诈、胁迫、乘人之危及用人单位免责、违法等导致合同无效的情形，具体转化为劳动者可据以解除劳动合同的法定情形，增添了行使解除权的程序与条件，属于对第二十六条无效事由的具体化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldhtf:26` → `Concept:劳动合同无效` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「下列劳动合同无效或者部分无效」
  - 节点 `{"label": "Concept", "name": "劳动合同无效", "aliases": []}`
- `ABOUT` `ldhtf:26` → `Concept:劳动合同部分无效` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「下列劳动合同无效或者部分无效」
  - 节点 `{"label": "Concept", "name": "劳动合同部分无效", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:以欺诈手段使对方违背真实意思订立或变更劳动合同` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的」
  - 节点 `{"label": "Situation", "name": "以欺诈手段使对方违背真实意思订立或变更劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:以胁迫手段使对方违背真实意思订立或变更劳动合同` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的」
  - 节点 `{"label": "Situation", "name": "以胁迫手段使对方违背真实意思订立或变更劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:乘人之危使对方违背真实意思订立或变更劳动合同` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的」
  - 节点 `{"label": "Situation", "name": "乘人之危使对方违背真实意思订立或变更劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:用人单位免除法定责任排除劳动者权利` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 2, "actors": ["用人单位"]}`
  - 证据「用人单位免除自己的法定责任、排除劳动者权利的」
  - 节点 `{"label": "Situation", "name": "用人单位免除法定责任排除劳动者权利", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:劳动合同违反法律、行政法规强制性规定` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「违反法律、行政法规强制性规定的」
  - 节点 `{"label": "Situation", "name": "劳动合同违反法律、行政法规强制性规定", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:26` → `Consequence:人民法院确认劳动合同无效或部分无效` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Consequence", "name": "人民法院确认劳动合同无效或部分无效", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `ldhtf:26` → `Procedure:劳动仲裁` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
- `GOVERNS` `ldhtf:26` → `Procedure:诉讼` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldhtf:26` · B `ldf:18` · ldhtf:26 cross 第 1 位（0.9241）、ldf:18 cross 第 1 位（0.9241） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条规定均为劳动合同无效的情形及确认主体，内容高度平行且相似，但A并未明确引用B，且二者在无效情形范围上存在差异（A增加用人单位免责条款无效、乘人之危等），不构成一条对另一条的细化或执行；亦无罚则指向行为规范，故无法确立连边。
- A `ldhtf:26` · B `ldhtf_ssl:18` · ldhtf:26 cross 第 2 位（0.8140） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十八条第八至十项将劳动合同法第二十六条第一款所列欺诈、胁迫、乘人之危及用人单位免责、违法等导致合同无效的情形，具体转化为劳动者可据以解除劳动合同的法定情形，增添了行使解除权的程序与条件，属于对第二十六条无效事由的具体化执行，二者不冲突。
- A `ldhtf:26` · B `ldhtf_ssl:19` · ldhtf:26 cross 第 3 位（0.8129） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动合同无效的情形及确认机制，B条列举用人单位可解除劳动合同的情形；B条第(六)项虽涉及欺诈、胁迫、乘人之危订立或变更劳动合同，但属于解除权行使条件，并非对A条无效规则的程序细化或罚则，两条不存在替代、细化或制裁关系。
- A `ldhtf:26` · B `ldf:25` · ldhtf:26 cross 第 4 位（0.8098） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同无效的情形及确认程序，B条规定用人单位可解除劳动合同的法定情形，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:26` · B `ldf:26` · ldhtf:26 cross 第 5 位（0.8059） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同无效的情形及确认程序，B条规定用人单位提前三十日通知解除劳动合同的三种情形，二者主题不同，不存在替代、细化或罚则关系，也无显式引用或冲突。
- A `jieshi1:35` · B `ldhtf:26` · jieshi1:35 cross 第 3 位（0.7886） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对解除或终止劳动合同后就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力认定及可撤销情形；B条规定劳动合同无效或部分无效的情形及确认机构。两者规范对象不同（协议效力与劳动合同效力），A未细化B的无效情形，B也未规定违反A的法律责任，且无显式引用或冲突，不能确立替代、细化或制裁关系。
- A `jieshi1:43` · B `ldhtf:26` · jieshi1:43 cross 第 4 位（0.7778） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对口头变更劳动合同已实际履行超一个月且内容合法的情形，规定不得以未采用书面形式主张变更无效；B条规定劳动合同无效或部分无效的法定情形及确认机构。两者主题不同，A未细化B的无效情形，B也未对A的口头变更规则设定罚则或替代关系，无显式引用且不冲突，无法确立所列关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:26", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动争议仲裁机构确认劳动合同无效或部分无效", "bearers": ["仲裁机构"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "由劳动争议仲裁机构或者人民法院确认"}}`

## 《劳动合同法》第七十二条 · `ldhtf:72`

入样依据：原 40 条抽样。

### 原文

> 第七十二条 非全日制用工小时计酬标准不得低于用人单位所在地人民政府规定的最低小时工资标准。
> 非全日制用工劳动报酬结算支付周期最长不得超过十五日。

### 节点与边

- `SANCTIONS` `ldhtf:85` → `ldhtf:72` · `{"source_article": "ldhtf:85", "reason": "第八十五条第一款规定用人单位低于当地最低工资标准支付工资时，由劳动行政部门责令限期支付差额，逾期不支付须加付赔偿金；第七十二条第一款为非全日制用工设定小时计酬不得低于最低小时工资标准的义务，第八十五条的罚则针对违反该最低工资义务的情形，构成对行为规范的法律责任。", "confidence": 0.82}`
- `ABOUT` `ldhtf:72` → `Concept:非全日制用工` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「非全日制用工」
  - 节点 `{"label": "Concept", "name": "非全日制用工", "aliases": []}`
- `ABOUT` `ldhtf:72` → `Concept:最低小时工资标准` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「最低小时工资标准」
  - 节点 `{"label": "Concept", "name": "最低小时工资标准", "aliases": []}`
- `ABOUT` `ldhtf:72` → `Concept:劳动报酬结算支付周期` · `{"source_article": "ldhtf:72", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「劳动报酬结算支付周期」
  - 节点 `{"label": "Concept", "name": "劳动报酬结算支付周期", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:72` → `Situation:用人单位采用非全日制用工` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「非全日制用工」
  - 节点 `{"label": "Situation", "name": "用人单位采用非全日制用工", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:72` → `Situation:用人单位结算支付非全日制用工劳动报酬` · `{"source_article": "ldhtf:72", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「非全日制用工劳动报酬结算支付周期」
  - 节点 `{"label": "Situation", "name": "用人单位结算支付非全日制用工劳动报酬", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:72` → `Consequence:用人单位小时计酬不低于最低小时工资标准` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「非全日制用工小时计酬标准不得低于用人单位所在地人民政府规定的最低小时工资标准」
  - 节点 `{"label": "Consequence", "name": "用人单位小时计酬不低于最低小时工资标准", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:72` → `Consequence:用人单位劳动报酬结算支付周期不超过十五日` · `{"source_article": "ldhtf:72", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「非全日制用工劳动报酬结算支付周期最长不得超过十五日」
  - 节点 `{"label": "Consequence", "name": "用人单位劳动报酬结算支付周期不超过十五日", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:72` · B `ldf:44` · ldhtf:72 cross 第 1 位（0.7498） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定非全日制用工的小时最低工资标准和报酬结算支付周期上限；B条规定加班工资的支付标准。两者主题不同，不存在替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:72` · B `ldf:41` · ldhtf:72 cross 第 2 位（0.7230）、ldf:41 cross 第 3 位（0.7230） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定非全日制用工的小时最低工资和报酬结算周期，B条规定标准工时下延长工作时间的上限；两者主题不同、无引用关系，也不存在替代、细化或罚则指向关系。
- A `ldhtf:72` · B `ldhtf_ssl:27` · ldhtf:72 cross 第 3 位（0.7201） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定非全日制用工的最低小时工资标准和报酬结算支付周期；B条解释经济补偿月工资的计算口径及低于最低工资标准时的处理。两者主题不同，B条未细化或执行A条，A条也非B条所违反的行为规范，且无替代关系。
- A `ldhtf:72` · B `ldhtf_ssl:15` · ldhtf:72 cross 第 4 位（0.7191） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定非全日制用工的小时最低工资和结算周期，B条规定试用期工资下限，二者针对不同用工情形和不同工资事项，不存在替代、细化或罚则关系。
- A `ldhtf:72` · B `jieshi1:19` · ldhtf:72 cross 第 5 位（0.7085） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定非全日制用工的最低小时工资标准和报酬结算支付周期上限；B条规定仲裁裁决书未载明终局或非终局时，如何按调解仲裁法第四十七条第一项认定终局裁决。两者主题不同，B未细化或执行A，A也未规定违反B的法律责任，不存在替代、细化或罚则关系。
- A `ldf:36` · B `ldhtf:72` · ldf:36 cross 第 2 位（0.7040） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定标准工时制度（每日不超过八小时、每周不超过四十四小时），B条规定非全日制用工的最低小时工资标准和报酬结算支付周期。两者主题不同，不存在替代、细化或罚则关系，也无显式引用或冲突。
- A `ldhtf:85` · B `ldhtf:72` · ldhtf:85 模型候选：该条规定非全日制用工小时计酬不得低于当地最低小时工资标准，属最低工资法定限度，对应第八十五条第二项低于最低工资标准支付工资的罚则。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第八十五条第一款规定用人单位低于当地最低工资标准支付工资时，由劳动行政部门责令限期支付差额，逾期不支付须加付赔偿金；第七十二条第一款为非全日制用工设定小时计酬不得低于最低小时工资标准的义务，第八十五条的罚则针对违反该最低工资义务的情形，构成对行为规范的法律责任。
- A `ldhtf:94` · B `ldhtf:72` · ldhtf:94 模型候选：该条规定非全日制用工小时计酬不得低于最低标准且支付周期不得超过十五日，个人承包经营招用劳动者违反该限度造成损害的，适用连带赔偿责任 · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定个人承包经营违法招用劳动者的连带赔偿责任，B条规定非全日制用工的最低小时工资标准和报酬结算支付周期，二者主题不同，不存在替代、细化或罚则指向行为规范的关系。

## 《劳动合同法》第八十四条 · `ldhtf:84`

入样依据：原 40 条抽样。

### 原文

> 第八十四条 用人单位违反本法规定，扣押劳动者居民身份证等证件的，由劳动行政部门责令限期退还劳动者本人，并依照有关法律规定给予处罚。
> 用人单位违反本法规定，以担保或者其他名义向劳动者收取财物的，由劳动行政部门责令限期退还劳动者本人，并以每人五百元以上二千元以下的标准处以罚款；给劳动者造成损害的，应当承担赔偿责任。
> 劳动者依法解除或者终止劳动合同，用人单位扣押劳动者档案或者其他物品的，依照前款规定处罚。

### 节点与边

- `SANCTIONS` `ldhtf:84` → `ldhtf:9` · `{"source_article": "ldhtf:84", "reason": "第八十四条针对违反第九条禁止性义务（扣押证件、收取财物、扣押档案物品）的行为，规定了责令退还、罚款及赔偿责任等法律后果，属于对同一行为规范的罚则。", "confidence": 0.97}`
- `SANCTIONS` `ldhtf:84` → `ldhtf:50` · `{"source_article": "ldhtf:84", "reason": "第八十四条第三款规定，劳动者依法解除或终止劳动合同时，用人单位扣押其档案或其他物品的，依照前款处罚；这直接指向第五十条第一款规定的用人单位在解除或终止时办理档案转移手续的义务，属于对违反该义务的罚则。", "confidence": 0.9}`
- `ABOUT` `ldhtf:84` → `Concept:扣押劳动者证件` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「扣押劳动者居民身份证等证件」
  - 节点 `{"label": "Concept", "name": "扣押劳动者证件", "aliases": []}`
- `ABOUT` `ldhtf:84` → `Concept:向劳动者收取财物` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「以担保或者其他名义向劳动者收取财物」
  - 节点 `{"label": "Concept", "name": "向劳动者收取财物", "aliases": []}`
- `ABOUT` `ldhtf:84` → `Concept:扣押劳动者档案或其他物品` · `{"source_article": "ldhtf:84", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「扣押劳动者档案或者其他物品」
  - 节点 `{"label": "Concept", "name": "扣押劳动者档案或其他物品", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位扣押劳动者证件` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位违反本法规定，扣押劳动者居民身份证等证件的」
  - 节点 `{"label": "Situation", "name": "用人单位扣押劳动者证件", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位向劳动者收取财物` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位违反本法规定，以担保或者其他名义向劳动者收取财物的」
  - 节点 `{"label": "Situation", "name": "用人单位向劳动者收取财物", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位扣押劳动者档案或其他物品` · `{"source_article": "ldhtf:84", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者依法解除或者终止劳动合同，用人单位扣押劳动者档案或者其他物品的」
  - 节点 `{"label": "Situation", "name": "用人单位扣押劳动者档案或其他物品", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:84` → `Consequence:劳动行政部门责令用人单位限期退还证件` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "bearers": ["劳动行政部门", "用人单位"], "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令用人单位限期退还证件", "aliases": [], "bearers": ["劳动行政部门", "用人单位"]}`
- `PROVIDES` `ldhtf:84` → `Consequence:用人单位依照有关法律规定受处罚` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「依照有关法律规定给予处罚」
  - 节点 `{"label": "Consequence", "name": "用人单位依照有关法律规定受处罚", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:84` → `Consequence:劳动行政部门责令用人单位限期退还财物` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "bearers": ["劳动行政部门", "用人单位"], "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令用人单位限期退还财物", "aliases": [], "bearers": ["劳动行政部门", "用人单位"]}`
- `PROVIDES` `ldhtf:84` → `Consequence:劳动行政部门对用人单位按每人标准处以罚款` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "bearers": ["劳动行政部门", "用人单位"], "polarity": "positive"}`
  - 证据「以每人五百元以上二千元以下的标准处以罚款」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门对用人单位按每人标准处以罚款", "aliases": [], "bearers": ["劳动行政部门", "用人单位"]}`
- `GOVERNS` `ldhtf:84` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`
- `GOVERNS` `ldhtf:84` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`

### 法条对候选判定

- A `ldhtf:84` · B `ldf:98` · ldhtf:84 cross 第 1 位（0.7540）、ldhtf:84 liability 第 3 位（0.7540） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对扣押证件、收取财物、扣押档案物品等行为设定行政处罚与赔偿责任；B条针对违反法定条件解除劳动合同或故意拖延不订立劳动合同设定责令改正与赔偿责任。两者规范的行为不同，A并非对B行为规范的罚则，B也非A的基础条文，不存在替代、细化或制裁关系。
- A `ldhtf:84` · B `ldhtf_ssl:33` · ldhtf:84 cross 第 2 位（0.7501）、ldhtf:84 liability 第 4 位（0.7501）、ldhtf_ssl:33 cross 第 5 位（0.7501）、ldhtf_ssl:33 liability 第 6 位（0.7501） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对扣押证件、收取财物、扣押档案等行为的法律责任，B条针对未建立职工名册的责令改正与罚款，二者行为规范不同，不存在替代、细化或罚则指向关系。
- A `ldhtf:84` · B `ldf:96` · ldhtf:84 cross 第 3 位（0.7339） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制扣押证件、收取财物及扣押档案物品并规定行政处罚与赔偿；B条规制强迫劳动及侮辱体罚等行为并规定拘留、罚款或刑事责任。两者行为规范不同，A并非对B行为规范设定的罚则，B亦非A的细化或替代，无法确立连边。
- A `ldhtf:84` · B `ldf:102` · ldhtf:84 cross 第 4 位（0.7308） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是用人单位扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条是劳动者违法解除或违反保密约定造成损失的赔偿责任。两者义务主体与行为规范不同，A并非B的法律责任罚则，B也非A的行为规范，且无显式引用或替代关系。
- A `ldhtf:84` · B `ldf:25` · ldhtf:84 cross 第 5 位（0.7277） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条（第八十四条）规定用人单位违法扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条（第二十五条）规定用人单位可以解除劳动合同的法定情形。二者规范对象不同，A条并非针对违反B条行为规范的罚则，也不构成对B条的细化或替代。
- A `ldhtf:84` · B `ldhtf:9` · ldhtf:84 liability 第 1 位（0.7627）、ldhtf:84 模型候选：该条明确禁止用人单位招用劳动者时扣押居民身份证和其他证件、要求提供担保或以其他名义收取财物，是第八十四条第一、二款罚则所制裁的行为规范 · `SANCTIONS` `A->B` · 置信度 0.97 · `accepted`。第八十四条针对违反第九条禁止性义务（扣押证件、收取财物、扣押档案物品）的行为，规定了责令退还、罚款及赔偿责任等法律后果，属于对同一行为规范的罚则。
- A `ldhtf:84` · B `ldhtf:89` · ldhtf:84 liability 第 2 位（0.7613） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定罚则，第八十九条针对未出具解除或终止劳动合同书面证明设定责任；两者规范的行为不同，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:88` · ldhtf:84 liability 第 5 位（0.7495） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚与赔偿责任；第八十八条针对强迫劳动、危险作业、侮辱体罚、恶劣劳动条件等情形设定行政处罚、刑事责任与赔偿责任。两条均为独立的法律责任条款，各自指向不同的行为规范，彼此之间不存在罚则指向行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:48` · ldhtf:84 liability 第 6 位（0.7439） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚和赔偿责任；第四十八条针对违法解除或终止劳动合同规定继续履行或支付赔偿金。两者行为规范不同，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:90` · ldhtf:84 liability 第 7 位（0.7435） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是用人单位违法扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条是劳动者违法解除劳动合同或违反保密、竞业限制约定造成损失的赔偿责任。两者规范主体与行为均不同，B并非对A所定义务的罚则，A也不细化B，且无替代关系。
- A `ldhtf:84` · B `ldhtf:87` · ldhtf:84 liability 第 8 位（0.7401） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚与赔偿责任；第八十七条针对违法解除或终止劳动合同设定二倍经济补偿的赔偿金。两者行为规范不同，第八十七条并非对第八十四条所定义务的罚则，也不存在替代或细化关系。
- A `ldf:94` · B `ldhtf:84` · ldf:94 cross 第 3 位（0.6911） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制非法招用未满十六周岁未成年人的行政责任，B条规制扣押证件、收取财物、扣押档案等行为的行政与赔偿责任，二者行为规范不同，不存在罚则指向对方行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:50` · ldhtf:84 模型候选：该条要求用人单位在解除或终止劳动合同时出具证明并在十五日内办理档案转移手续，第八十四条第三款对扣押档案等物品的行为予以处罚，对应此档案转移义务 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第八十四条第三款规定，劳动者依法解除或终止劳动合同时，用人单位扣押其档案或其他物品的，依照前款处罚；这直接指向第五十条第一款规定的用人单位在解除或终止时办理档案转移手续的义务，属于对违反该义务的罚则。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:84", "bucket": "consequences", "reason": "article_limit", "term": {"name": "用人单位向劳动者承担赔偿责任", "bearers": ["用人单位", "劳动者"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "给劳动者造成损害的，应当承担赔偿责任"}}`

## 《劳动合同法》第九十二条 · `ldhtf:92`

入样依据：原 40 条抽样、C10。

### 原文

> 第九十二条 违反本法规定，未经许可，擅自经营劳务派遣业务的，由劳动行政部门责令停止违法行为，没收违法所得，并处违法所得一倍以上五倍以下的罚款；没有违法所得的，可以处五万元以下的罚款。
> 劳务派遣单位、用工单位违反本法有关劳务派遣规定的，由劳动行政部门责令限期改正；逾期不改正的，以每人五千元以上一万元以下的标准处以罚款，对劳务派遣单位，吊销其劳务派遣业务经营许可证。用工单位给被派遣劳动者造成损害的，劳务派遣单位与用工单位承担连带赔偿责任。

### 节点与边

- `SANCTIONS` `ldhtf:92` → `ldhtf:57` · `{"source_article": "ldhtf:92", "reason": "第九十二条第一款规定未经许可擅自经营劳务派遣业务的法律责任（责令停止、没收违法所得、罚款），直接指向第五十七条第二款关于经营劳务派遣业务须经行政许可、未经许可不得经营的义务规范，属于罚则对行为规范的制裁关系。", "confidence": 0.95}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:65` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十五条关于被派遣劳动者解除劳动合同及用工单位退回、劳务派遣单位解除劳动合同的规范，罚则指向该行为规范。", "confidence": 0.78}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:58` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第五十八条明确了劳务派遣单位的用人单位义务及订立二年以上固定期限劳动合同、按月支付报酬等具体义务，罚则指向该行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:59` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及连带赔偿责任，而第五十九条为劳务派遣单位与用工单位设定了订立劳务派遣协议及不得分割订立短期协议的义务，罚则指向该行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:62` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反劳务派遣规定的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第六十二条明确规定了用工单位在劳务派遣中的具体义务（劳动条件、告知、支付加班费等）及禁止再派遣，罚则指向该行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:60` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时，由劳动行政部门责令限期改正、逾期罚款，并对劳务派遣单位吊销许可证；用工单位造成损害的连带赔偿责任。第六十条第二款、第三款设定了劳务派遣单位不得克扣劳动报酬、不得向被派遣劳动者收费的义务，属于“有关劳务派遣规定”的义务规范，第九十二条为此类违反行为配置了行政处罚和赔偿责任，构成罚则对行为规范的制裁关系。", "confidence": 0.86}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:61` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十一条关于跨地区派遣按用工单位所在地标准执行劳动报酬和劳动条件的规定，罚则指向该行为规范。", "confidence": 0.72}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:63` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“有关劳务派遣规定”涵盖第六十三条关于同工同酬的义务规范，罚则指向该行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:66` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令限期改正、罚款、吊销许可证）及连带赔偿责任，而第六十六条设定了劳务派遣只能在临时性、辅助性或替代性岗位实施并控制用工数量的行为规范，罚则指向该行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:67` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及连带赔偿责任，第六十七条第一款是禁止用人单位自我派遣的行为规范，属于劳务派遣规定；罚则指向该行为规范。", "confidence": 0.82}`
- `ABOUT` `ldhtf:92` → `Concept:劳务派遣经营许可` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「未经许可，擅自经营劳务派遣业务」
  - 节点 `{"label": "Concept", "name": "劳务派遣经营许可", "aliases": ["劳务派遣业务经营许可"]}`
- `ABOUT` `ldhtf:92` → `Concept:劳务派遣业务经营许可证` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「吊销其劳务派遣业务经营许可证」
  - 节点 `{"label": "Concept", "name": "劳务派遣业务经营许可证", "aliases": []}`
- `ABOUT` `ldhtf:92` → `Concept:连带赔偿责任` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「承担连带赔偿责任」
  - 节点 `{"label": "Concept", "name": "连带赔偿责任", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:单位未经许可经营劳务派遣业务` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "actors": ["劳务派遣单位"]}`
  - 证据「未经许可，擅自经营劳务派遣业务的」
  - 节点 `{"label": "Situation", "name": "单位未经许可经营劳务派遣业务", "aliases": [], "actors": ["其他", "劳务派遣单位"]}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:劳务派遣单位违反劳务派遣规定` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "actors": ["劳务派遣单位"]}`
  - 证据「劳务派遣单位、用工单位违反本法有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "劳务派遣单位违反劳务派遣规定", "aliases": [], "actors": ["劳务派遣单位"]}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:用工单位违反劳务派遣规定` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "actors": ["用工单位"]}`
  - 证据「劳务派遣单位、用工单位违反本法有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "用工单位违反劳务派遣规定", "aliases": [], "actors": ["用工单位"]}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:用工单位给被派遣劳动者造成损害` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "actors": ["用工单位"]}`
  - 证据「用工单位给被派遣劳动者造成损害的」
  - 节点 `{"label": "Situation", "name": "用工单位给被派遣劳动者造成损害", "aliases": [], "actors": ["劳动者", "用工单位"]}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门责令停止违法行为` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「由劳动行政部门责令停止违法行为」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令停止违法行为", "aliases": [], "bearers": ["劳动行政部门"]}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门没收违法所得` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「没收违法所得」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门没收违法所得", "aliases": [], "bearers": ["劳动行政部门"]}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门对劳务派遣单位处以罚款` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「并处违法所得一倍以上五倍以下的罚款；没有违法所得的，可以处五万元以下的罚款」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门对劳务派遣单位处以罚款", "aliases": [], "bearers": ["劳动行政部门"]}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门责令限期改正` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期改正」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令限期改正", "aliases": [], "bearers": ["劳动行政部门"]}`
- `GOVERNS` `ldhtf:92` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令停止违法行为」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`
- `GOVERNS` `ldhtf:92` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null}`
  - 证据「由劳动行政部门责令限期改正」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`

### 法条对候选判定

- A `ldhtf:92` · B `ldhtf_ssl:35` · ldhtf:92 cross 第 1 位（0.8893）、ldhtf:92 liability 第 1 位（0.8893）、ldhtf_ssl:35 cross 第 1 位（0.8893）、ldhtf_ssl:35 liability 第 1 位（0.8893） · `NONE` `A->B` · 置信度 0.85 · `model_none`。A第2款与B第1款均规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，但二者为不同法规对同一事项的平行罚则规定，B未细化A的程序或要件，A亦非针对B行为规范的罚则（B本身即为罚则），且无显式引用或替代关系，无法确立SUPERSEDES、ELABORATES或SANCTIONS连边。
- A `ldhtf:92` · B `ldhtf_ssl:32` · ldhtf:92 cross 第 2 位（0.7953）、ldhtf:92 liability 第 3 位（0.7953）、ldhtf_ssl:32 cross 第 2 位（0.7953） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第92条）规定的是未经许可经营劳务派遣及违反劳务派遣规定的行政责任与连带赔偿责任；B条（实施条例第32条）规定的是劳务派遣单位违法解除或终止劳动合同时依照劳动合同法第48条执行。B条指向的是劳动合同法第48条（违法解除的赔偿与继续履行规则），并非指向A条所规定的行为规范；A条也未规定违法解除劳动合同的责任。两条规范对象不同，不存在罚则指向行为规范的连接，也不构成替代或细化关系。
- A `ldhtf:92` · B `ldhtf_ssl:31` · ldhtf:92 cross 第 3 位（0.7758）、ldhtf:92 liability 第 5 位（0.7758） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第九十二条）规定违反劳务派遣规定的行政责任及连带赔偿责任，B条（实施条例第三十一条）规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同时经济补偿的适用依据。二者主题不同，B条并非对A条行为规范的罚则，A条也未细化B条的经济补偿规则，且无显式引用或替代关系。
- A `ldhtf:92` · B `ldf:98` · ldhtf:92 cross 第 4 位（0.7599） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣违法经营及违反劳务派遣规定的行政责任与连带赔偿责任，B条针对违法解除劳动合同或故意拖延不订立劳动合同的责令改正与赔偿责任，二者规范的行为类型不同，不存在罚则指向该行为规范的制裁关系，也无替代或细化关系。
- A `ldhtf:92` · B `ldf:92` · ldhtf:92 cross 第 5 位（0.7473） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条针对劳务派遣违法行为的行政处罚及连带赔偿责任，B条针对劳动安全卫生条件不符合规定的行政处罚及刑事责任，二者规范对象与行为义务不同，不存在替代、细化或罚则指向行为规范的关系。
- A `ldhtf:92` · B `ldhtf:57` · ldhtf:92 liability 第 2 位（0.8151）、ldhtf:92 模型候选：该条规定经营劳务派遣业务须经行政许可，未经许可不得经营，对应第1款擅自经营劳务派遣业务的罚则。 · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第九十二条第一款规定未经许可擅自经营劳务派遣业务的法律责任（责令停止、没收违法所得、罚款），直接指向第五十七条第二款关于经营劳务派遣业务须经行政许可、未经许可不得经营的义务规范，属于罚则对行为规范的制裁关系。
- A `ldhtf:92` · B `ldhtf:65` · ldhtf:92 liability 第 4 位（0.7796） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十五条关于被派遣劳动者解除劳动合同及用工单位退回、劳务派遣单位解除劳动合同的规范，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:58` · ldhtf:92 liability 第 6 位（0.7724）、ldhtf:92 模型候选：该条规定劳务派遣单位应履行用人单位义务、订立二年以上固定期限合同并按月支付报酬，属劳务派遣强制性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第五十八条明确了劳务派遣单位的用人单位义务及订立二年以上固定期限劳动合同、按月支付报酬等具体义务，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:59` · ldhtf:92 liability 第 7 位（0.7709）、ldhtf:92 模型候选：该条规定劳务派遣协议应约定法定事项且不得分割订立短期协议，属劳务派遣强制性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及连带赔偿责任，而第五十九条为劳务派遣单位与用工单位设定了订立劳务派遣协议及不得分割订立短期协议的义务，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:62` · ldhtf:92 liability 第 8 位（0.7681）、ldhtf:92 模型候选：该条规定用工单位法定义务并禁止将被派遣劳动者再派遣，属劳务派遣强制性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反劳务派遣规定的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第六十二条明确规定了用工单位在劳务派遣中的具体义务（劳动条件、告知、支付加班费等）及禁止再派遣，罚则指向该行为规范。
- A `ldf:94` · B `ldhtf:92` · ldf:94 cross 第 1 位（0.7028）、ldf:94 liability 第 4 位（0.7028） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条针对非法招用未满十六周岁未成年人的法律责任，B条针对擅自经营劳务派遣业务及违反劳务派遣规定的法律责任，二者行为规范与罚则均指向不同事项，不存在替代、细化或制裁关系。
- A `ldhtf:92` · B `ldhtf:60` · ldhtf:92 模型候选：该条规定派遣单位告知义务、不得克扣劳动报酬、不得向被派遣劳动者收费，属劳务派遣禁止性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.86 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时，由劳动行政部门责令限期改正、逾期罚款，并对劳务派遣单位吊销许可证；用工单位造成损害的连带赔偿责任。第六十条第二款、第三款设定了劳务派遣单位不得克扣劳动报酬、不得向被派遣劳动者收费的义务，属于“有关劳务派遣规定”的义务规范，第九十二条为此类违反行为配置了行政处罚和赔偿责任，构成罚则对行为规范的制裁关系。
- A `ldhtf:92` · B `ldhtf:61` · ldhtf:92 模型候选：该条规定跨地区派遣按用工单位所在地标准执行劳动报酬和劳动条件，属劳务派遣强制性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.72 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十一条关于跨地区派遣按用工单位所在地标准执行劳动报酬和劳动条件的规定，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:63` · ldhtf:92 模型候选：该条规定被派遣劳动者同工同酬及劳动报酬分配办法，属劳务派遣强制性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“有关劳务派遣规定”涵盖第六十三条关于同工同酬的义务规范，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:66` · ldhtf:92 模型候选：该条规定劳务派遣仅限临时性、辅助性、替代性岗位并控制用工比例，属劳务派遣法定限度，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令限期改正、罚款、吊销许可证）及连带赔偿责任，而第六十六条设定了劳务派遣只能在临时性、辅助性或替代性岗位实施并控制用工数量的行为规范，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:67` · ldhtf:92 模型候选：该条禁止用人单位设立劳务派遣单位向本单位或所属单位派遣劳动者，属劳务派遣禁止性规定，违反可适用第2款责任。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及连带赔偿责任，第六十七条第一款是禁止用人单位自我派遣的行为规范，属于劳务派遣规定；罚则指向该行为规范。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:92", "bucket": "consequences", "reason": "article_limit", "term": {"name": "劳动行政部门对劳务派遣单位按每人标准处以罚款", "bearers": ["劳动行政部门"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "以每人五千元以上一万元以下的标准处以罚款"}}`
- `{"article": "ldhtf:92", "bucket": "consequences", "reason": "article_limit", "term": {"name": "劳动行政部门吊销劳务派遣业务经营许可证", "bearers": ["劳动行政部门"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "吊销其劳务派遣业务经营许可证"}}`
- `{"article": "ldhtf:92", "bucket": "consequences", "reason": "article_limit", "term": {"name": "劳务派遣单位与用工单位承担连带赔偿责任", "bearers": ["劳务派遣单位", "用工单位"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "劳务派遣单位与用工单位承担连带赔偿责任"}}`

## 《劳动法》第十二条 · `ldf:12`

入样依据：原 40 条抽样。

### 原文

> 第十二条 劳动者就业，不因民族、种族、性别、宗教信仰不同而受歧视。

### 节点与边

- `ABOUT` `ldf:12` → `Concept:就业歧视` · `{"source_article": "ldf:12", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「劳动者就业，不因民族、种族、性别、宗教信仰不同而受歧视」
  - 节点 `{"label": "Concept", "name": "就业歧视", "aliases": []}`

### 法条对候选判定

- A `ldf:12` · B `ldhtf:8` · ldf:12 cross 第 1 位（0.6469） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条禁止就业歧视，B条规定用人单位招用时的告知义务和劳动者的说明义务，二者主题不同，不存在替代、细化或罚则关系。
- A `ldf:12` · B `ldhtf:11` · ldf:12 cross 第 2 位（0.6455） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条禁止就业歧视，B条规定未订立书面劳动合同时劳动报酬的确定标准，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `ldf:12` · B `ldhtf:42` · ldf:12 cross 第 3 位（0.6373） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是就业反歧视的一般原则，B条是用人单位不得解除劳动合同的特定情形限制，二者主题不同且无引用或冲突，不能构成替代、细化或罚则关系。
- A `ldf:12` · B `ldhtf:12` · ldf:12 cross 第 4 位（0.6364） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条禁止就业歧视，B条对劳动合同类型进行分类，二者主题不同且无引用或冲突，无法构成替代、细化或罚则关系。
- A `ldf:12` · B `ldhtf:62` · ldf:12 cross 第 5 位（0.6342） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是劳动者就业不受歧视的一般原则，B条规定用工单位对被派遣劳动者的具体义务及禁止再派遣，二者主题不同，无显式引用，也不存在细化、替代或罚则关系。

## 《劳动法》第二十八条 · `ldf:28`

入样依据：原 40 条抽样。

### 原文

> 第二十八条 用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同的，应当依照国家有关规定给予经济补偿。

### 节点与边

- `ELABORATES` `ldhtf:46` → `ldf:28` · `{"source_article": "ldhtf:46", "reason": "《劳动合同法》第四十六条在《劳动法》第二十八条概括规定用人单位解除劳动合同应给予经济补偿的基础上，具体列举了应当支付经济补偿的七类情形，细化了经济补偿的适用条件，属于对基础条文的执行性细化。", "confidence": 0.82}`
- `ELABORATES` `ldhtf:47` → `ldf:28` · `{"source_article": "ldhtf:47", "reason": "《劳动法》第二十八条仅规定依第二十四、二十六、二十七条解除时应依国家有关规定给予经济补偿，未明确补偿标准；《劳动合同法》第四十七条具体规定了经济补偿的计算标准（按工作年限、月工资基数、高薪封顶及年限上限），属于对经济补偿支付规则的具体化，细化执行上位法的一般性规定，二者不冲突。", "confidence": 0.85}`
- `ELABORATES` `ldhtf_ssl:27` → `ldf:28` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。", "confidence": 0.82}`
- `SANCTIONS` `ldf:91` → `ldf:28` · `{"source_article": "ldf:91", "reason": "A条（第九十一条）规定用人单位侵害劳动者合法权益情形（含解除劳动合同后未依法给予经济补偿）时，由劳动行政部门责令支付工资报酬、经济补偿并可责令支付赔偿金，属于对违反B条（第二十八条）所定给予经济补偿义务的法律责任与罚则，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `ABOUT` `ldf:28` → `Concept:经济补偿` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`
- `ABOUT` `ldf:28` → `Concept:劳动合同解除` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `APPLIES_WHEN` `ldf:28` → `Situation:用人单位依照本法第二十四条解除劳动合同` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位依照本法第二十四条解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldf:28` → `Situation:用人单位依照本法第二十六条解除劳动合同` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位依照本法第二十六条解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldf:28` → `Situation:用人单位依照本法第二十七条解除劳动合同` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位依照本法第二十七条解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldf:28` → `Consequence:用人单位向劳动者支付经济补偿` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当依照国家有关规定给予经济补偿」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者支付经济补偿", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:28` · B `ldf:28` · ldhtf:28 cross 第 1 位（0.8142） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同无效但劳动者已付出劳动时的劳动报酬支付及数额确定；B条规定用人单位依据特定解除情形解除劳动合同时应给予经济补偿。两者主题不同，A不细化B的补偿程序或要件，B也不构成对A报酬义务的罚则，且无显式引用或冲突，无法确立连边。
- A `ldhtf:29` · B `ldf:28` · ldhtf:29 cross 第 5 位（0.7533） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求按劳动合同约定全面履行义务，B条规定特定法定解除情形下应给予经济补偿；二者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldhtf:46` · B `ldf:28` · ldhtf:46 cross 第 2 位（0.8814）、ldf:28 cross 第 1 位（0.8814） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《劳动合同法》第四十六条在《劳动法》第二十八条概括规定用人单位解除劳动合同应给予经济补偿的基础上，具体列举了应当支付经济补偿的七类情形，细化了经济补偿的适用条件，属于对基础条文的执行性细化。
- A `ldhtf:47` · B `ldf:28` · ldhtf:47 cross 第 4 位（0.7548） · `ELABORATES` `A->B` · 置信度 0.85 · `accepted`。《劳动法》第二十八条仅规定依第二十四、二十六、二十七条解除时应依国家有关规定给予经济补偿，未明确补偿标准；《劳动合同法》第四十七条具体规定了经济补偿的计算标准（按工作年限、月工资基数、高薪封顶及年限上限），属于对经济补偿支付规则的具体化，细化执行上位法的一般性规定，二者不冲突。
- A `ldf:28` · B `ldhtf:48` · ldhtf:48 cross 第 3 位（0.8444）、ldf:28 cross 第 5 位（0.8444） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动法第28条）规定用人单位依据第24、26、27条合法解除时支付经济补偿；B条（劳动合同法第48条）规定违法解除或终止时劳动者可要求继续履行或主张赔偿金。二者分别针对合法解除的经济补偿与违法解除的法律后果，规范对象不同，B条并非对A条行为规范设定罚则，A条也不细化B条，且无显式引用或替代关系。
- A `ldhtf:87` · B `ldf:28` · ldhtf:87 cross 第 1 位（0.8784）、ldhtf:87 liability 第 1 位（0.8784）、ldf:28 cross 第 2 位（0.8784） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第八十七条）规定违法解除或终止劳动合同的赔偿金责任，其行为规范指向的是本法内部的解除、终止规则；B条（劳动法第二十八条）规定依据第二十四、二十六、二十七条合法解除时给予经济补偿，二者针对合法解除与违法解除的不同情形，A条并未规定违反B条的法律责任，B条也不是A条所指向的行为规范，故不构成SANCTIONS。二者主题相关但无替代或细化关系。
- A `ldf:28` · B `ldhtf_ssl:23` · ldf:28 cross 第 3 位（0.8522）、ldhtf_ssl:23 cross 第 1 位（0.8522） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定依据第24、26、27条解除劳动合同时应给予经济补偿；B条规定依法终止工伤职工劳动合同时，除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金。两者分别针对解除与终止情形及不同补偿项目，B未细化或执行A，A也非B的行为规范罚则，不存在替代、细化或制裁关系。
- A `ldf:28` · B `ldhtf_ssl:22` · ldf:28 cross 第 4 位（0.8445）、ldhtf_ssl:22 cross 第 2 位（0.8445） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定依劳动法第24、26、27条解除合同时应给予经济补偿；B条规定以完成一定工作任务为期限的劳动合同因任务完成终止时应依劳动合同法第47条支付经济补偿。两者针对的解除/终止情形不同，B未引用A，也不构成对A的替代、细化或罚则，无法确立连边。
- A `ldhtf_ssl:20` · B `ldf:28` · ldhtf_ssl:20 cross 第 2 位（0.7948） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条细化的是《劳动合同法》第四十条代通知金（额外一个月工资）的计算标准，B条规定的是依据《劳动法》第二十四、二十六、二十七条解除合同时的经济补偿义务；两者针对不同解除情形、不同给付项目，A未引用B，内容不冲突也不构成对B的细化或罚则，无法确立连边。
- A `ldhtf_ssl:25` · B `ldf:28` · ldhtf_ssl:25 cross 第 4 位（0.8135） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对违法解除或终止后已支付赔偿金时不再支付经济补偿及赔偿金年限计算，B条规定依特定条款合法解除时应给予经济补偿；两者适用情形不同，A未规定违反B的法律责任，也不构成对B的细化或替代。
- A `ldhtf_ssl:27` · B `ldf:28` · ldhtf_ssl:27 cross 第 4 位（0.7893） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。
- A `ldhtf_ssl:31` · B `ldf:28` · ldhtf_ssl:31 cross 第 2 位（0.8399） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣单位或被派遣劳动者依法解除、终止劳动合同的经济补偿，指引适用劳动合同法第四十六条、第四十七条；B条针对用人单位依据劳动法第二十四、二十六、二十七条解除劳动合同应给予经济补偿。两者适用主体和情形不同，A未明确指向B条，也不存在替代或罚则关系，无法确立连边。
- A `ldhtf_ssl:32` · B `ldf:28` · ldhtf_ssl:32 cross 第 3 位（0.7753） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣单位违法解除或终止被派遣劳动者劳动合同的情形，指引依照劳动合同法第四十八条执行；B条规定用人单位依据劳动法第二十四、二十六、二十七条解除劳动合同时应给予经济补偿。两者规范对象、适用情形和法律后果均不同，A条并非对B条行为规范设定罚则或赔偿，B条也未细化A条，且不存在替代关系。
- A `ldhtf_ssl:38` · B `ldf:28` · ldhtf_ssl:38 cross 第 5 位（0.6960） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条仅规定条例施行日期，属于附则生效条款；B条规定用人单位依据特定解除情形应给予经济补偿。两者主题不同，A未对B的行为规范设定罚则或赔偿，也未细化B的程序或要件，且不存在同一事项的新旧法替代关系。
- A `jieshi1:41` · B `ldf:28` · jieshi1:41 cross 第 5 位（0.8211） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳动合同无效情形下的劳动报酬、经济补偿及损害赔偿，B条针对依据第二十四、二十六、二十七条合法解除劳动合同的经济补偿；两者适用情形不同，A未细化或替代B，也不构成对B行为规范的罚则。
- A `jieshi2:18` · B `ldf:28` · jieshi2:18 cross 第 4 位（0.8285） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法解除后继续履行期间工资支付及双方过错责任，B条规定合法解除情形下的经济补偿。两者针对不同解除情形（违法解除与合法解除）和不同责任类型（工资支付与经济补偿），不存在替代、细化或罚则关系。
- A `ldf:91` · B `ldf:28` · ldf:91 模型候选：该条规定用人单位依第二十四、二十六、二十七条解除劳动合同应给予经济补偿，对应罚则第（四）项解除后未依法给予经济补偿的行为。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条（第九十一条）规定用人单位侵害劳动者合法权益情形（含解除劳动合同后未依法给予经济补偿）时，由劳动行政部门责令支付工资报酬、经济补偿并可责令支付赔偿金，属于对违反B条（第二十八条）所定给予经济补偿义务的法律责任与罚则，方向为罚则条文指向行为规范条文。

## 《劳动法》第三十条 · `ldf:30`

入样依据：原 40 条抽样。

### 原文

> 第三十条 用人单位解除劳动合同，工会认为不适当的，有权提出意见。如果用人单位违反法律、法规或者劳动合同，工会有权要求重新处理；劳动者申请仲裁或者提起诉讼的，工会应当依法给予支持和帮助。

### 节点与边

- `ELABORATES` `ldhtf:43` → `ldf:30` · `{"source_article": "ldhtf:43", "reason": "《劳动合同法》第四十三条在《劳动法》第三十条工会监督解除的基础上，增设了用人单位单方解除前事先通知工会理由、研究工会意见并书面反馈处理结果的程序性义务，属于对工会监督解除程序的细化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldf:30` → `Concept:工会监督解除劳动合同` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会认为不适当的，有权提出意见」
  - 节点 `{"label": "Concept", "name": "工会监督解除劳动合同", "aliases": []}`
- `ABOUT` `ldf:30` → `Concept:工会要求重新处理` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会有权要求重新处理」
  - 节点 `{"label": "Concept", "name": "工会要求重新处理", "aliases": []}`
- `ABOUT` `ldf:30` → `Concept:工会支持帮助劳动者` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会应当依法给予支持和帮助」
  - 节点 `{"label": "Concept", "name": "工会支持帮助劳动者", "aliases": []}`
- `APPLIES_WHEN` `ldf:30` → `Situation:用人单位解除劳动合同工会认为不适当` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "actors": ["其他", "用人单位"]}`
  - 证据「用人单位解除劳动合同，工会认为不适当的」
  - 节点 `{"label": "Situation", "name": "用人单位解除劳动合同工会认为不适当", "aliases": [], "actors": ["其他", "用人单位"]}`
- `APPLIES_WHEN` `ldf:30` → `Situation:用人单位违反法律法规或劳动合同` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位违反法律、法规或者劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位违反法律法规或劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldf:30` → `Situation:劳动者申请仲裁、提起诉讼` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者申请仲裁或者提起诉讼的」
  - 节点 `{"label": "Situation", "name": "劳动者申请仲裁、提起诉讼", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldf:30` → `Consequence:工会提出意见` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "bearers": ["其他"], "polarity": "positive"}`
  - 证据「有权提出意见」
  - 节点 `{"label": "Consequence", "name": "工会提出意见", "aliases": [], "bearers": ["其他"]}`
- `PROVIDES` `ldf:30` → `Consequence:工会要求用人单位重新处理` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "bearers": ["其他"], "polarity": "positive"}`
  - 证据「工会有权要求重新处理」
  - 节点 `{"label": "Consequence", "name": "工会要求用人单位重新处理", "aliases": [], "bearers": ["其他"]}`
- `PROVIDES` `ldf:30` → `Consequence:工会给予劳动者支持和帮助` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "bearers": ["其他"], "polarity": "positive"}`
  - 证据「工会应当依法给予支持和帮助」
  - 节点 `{"label": "Consequence", "name": "工会给予劳动者支持和帮助", "aliases": [], "bearers": ["其他"]}`
- `GOVERNS` `ldf:30` → `Procedure:劳动仲裁` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「申请仲裁」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
- `GOVERNS` `ldf:30` → `Procedure:诉讼` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldhtf:4` · B `ldf:30` · ldhtf:4 cross 第 5 位（0.7538） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位建立规章制度及制定、修改涉及劳动者切身利益事项的民主程序和公示告知义务；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不构成细化或替代；B条并非针对违反A条行为的罚则或赔偿责任，故无法确立连边。
- A `ldhtf:6` · B `ldf:30` · ldhtf:6 cross 第 4 位（0.7672） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工会帮助、指导劳动者订立和履行劳动合同并建立集体协商机制；B条规定工会对用人单位解除劳动合同的监督、要求重新处理及对劳动者的支持帮助。两条虽均涉及工会职责，但规范事项不同（订立履行阶段的一般帮助指导 vs. 解除劳动合同的监督救济），不存在细化、替代或罚则关系，且无显式引用或冲突。
- A `ldhtf:32` · B `ldf:30` · ldhtf:32 cross 第 2 位（0.7313） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者拒绝违章指挥、强令冒险作业不视为违反劳动合同，并有权批评检举危害健康的劳动条件；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两条主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldhtf:34` · B `ldf:30` · ldhtf:34 cross 第 5 位（0.7445） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定用人单位合并分立时原劳动合同继续有效并由承继单位履行；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持。两者主题不同，无显式引用，不存在替代、细化或罚则关系。
- A `ldhtf:36` · B `ldf:30` · ldhtf:36 cross 第 5 位（0.8181） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定协商一致解除劳动合同，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不冲突，也不构成一方对另一方的程序细化或违反义务的罚则，无法确立连边。
- A `ldhtf:41` · B `ldf:30` · ldhtf:41 cross 第 5 位（0.7640） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定经济性裁员的实体条件、优先留用和重新招用通知义务；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:30` · B `ldhtf:43` · ldhtf:43 cross 第 1 位（0.8860）、ldf:30 cross 第 1 位（0.8860） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第四十三条在《劳动法》第三十条工会监督解除的基础上，增设了用人单位单方解除前事先通知工会理由、研究工会意见并书面反馈处理结果的程序性义务，属于对工会监督解除程序的细化执行，二者不冲突。
- A `ldf:30` · B `ldhtf:56` · ldhtf:56 cross 第 2 位（0.8314）、ldf:30 cross 第 2 位（0.8314） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范用人单位解除劳动合同时工会的监督权及对劳动者的支持帮助；B条规范用人单位违反集体合同时工会要求承担责任及申请仲裁、提起诉讼的权利。两者主题不同，无显式引用，且不构成细化、替代或罚则关系。
- A `ldhtf:64` · B `ldf:30` · ldhtf:64 cross 第 4 位（0.7045） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定被派遣劳动者参加或组织工会的权利，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不构成细化或替代；B条并非针对违反A条行为的罚则或赔偿规则，故无法确立所列关系。
- A `ldf:30` · B `ldhtf:78` · ldhtf:78 cross 第 2 位（0.8243）、ldf:30 cross 第 4 位（0.8243） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条规定均为工会对用人单位解除或履行劳动合同的监督权及对劳动者的支持帮助，内容高度平行相似，但《劳动合同法》第78条并未明确指向《劳动法》第30条，且二者不构成冲突或程序细化关系，无法确立 SUPERSEDES、ELABORATES 或 SANCTIONS 连边。
- A `ldf:30` · B `jieshi1:47` · ldf:30 cross 第 3 位（0.8299）、jieshi1:47 cross 第 1 位（0.8299） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条赋予工会对用人单位解除劳动合同提出意见、要求重新处理及支持劳动者的权利，属于工会监督与帮助规范；B条规定用人单位解除劳动合同未事先通知工会时，劳动者可主张违法解除赔偿金，属于解除程序违法的法律后果。B条虽涉及工会程序，但并未明确规定违反A条所设义务的法律责任，A条也未设定具体行为规范供B条作为罚则指向，二者不构成罚则与行为规范的对应关系，亦非替代或细化关系。
- A `ldf:30` · B `ldhtf:38` · ldf:30 cross 第 5 位（0.8230） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助；B条规定劳动者可单方解除劳动合同的情形。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldf:30` · jieshi1:35 cross 第 5 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议的有效性认定及撤销条件，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助，二者主题不同，无显式引用，也不存在一方细化另一条程序或要件、或规定违反另一条行为规范的法律责任的情形。
- A `jieshi1:53` · B `ldf:30` · jieshi1:53 cross 第 1 位（0.8084） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是法院对用人单位错误解除劳动合同可判决撤销、对给付数额不当可变更的司法处理规则；B条是工会在用人单位解除劳动合同时提出意见、要求重新处理及支持劳动者仲裁诉讼的权利。二者主题相关但规范对象不同，A未细化B的工会程序，B也未规定违反A的法律责任，且无显式引用或替代关系。

## 《劳动法》第六十五条 · `ldf:65`

入样依据：原 40 条抽样。

### 原文

> 第六十五条 用人单位应当对未成年工定期进行健康检查。

### 节点与边

- `SANCTIONS` `ldf:95` → `ldf:65` · `{"source_article": "ldf:95", "reason": "第九十五条规定用人单位违反女职工和未成年工保护规定（包括第六十五条定期健康检查义务）的行政责任与赔偿责任，罚则指向具体行为规范。", "confidence": 0.9}`
- `ABOUT` `ldf:65` → `Concept:未成年工健康检查` · `{"source_article": "ldf:65", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「对未成年工定期进行健康检查」
  - 节点 `{"label": "Concept", "name": "未成年工健康检查", "aliases": []}`

### 法条对候选判定

- A `ldf:65` · B `ldhtf:42` · ldf:65 cross 第 1 位（0.6431） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务；B条规定特定情形下不得依第四十条、第四十一条解除劳动合同。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:65` · B `ldhtf:75` · ldf:65 cross 第 2 位（0.6384） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务；B条规定劳动行政部门监督检查时的查阅、实地检查权及出示证件等程序要求。两者主题不同，B并非对A的细化或执行，也不构成对违反A义务的罚则，且无显式引用或冲突，无法确立连边。
- A `ldf:65` · B `jieshi2:17` · ldf:65 cross 第 3 位（0.6373） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用人单位对未成年工定期进行健康检查；B条针对从事接触职业病危害作业的劳动者，规定未组织离岗前职业健康检查时劳动者请求继续履行劳动合同的处理规则。两者适用对象（未成年工与职业病危害作业劳动者）和规范内容（定期检查义务与解除后继续履行的司法处理）均不同，B条并非对A条的具体化、罚则或替代，无法确立连边。
- A `ldf:65` · B `shbxf:77` · ldf:65 cross 第 4 位（0.6363） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务，B条规定社保行政部门对社保法律法规遵守情况的监督检查及被检查人配合义务。两者主题不同，无引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:65` · B `ldhtf:74` · ldf:65 cross 第 5 位（0.6285） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定用人单位对未成年工定期健康检查的义务，B规定劳动行政部门对劳动合同制度实施情况的监督检查事项，二者主题不同，B的监察事项未明确涵盖未成年工健康检查，也无罚则或细化关系，无法确立连边。
- A `ldf:94` · B `ldf:65` · ldf:94 liability 第 7 位（0.6956） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是用人单位非法招用未满十六周岁未成年人的行政法律责任（责令改正、罚款、吊销营业执照），B条是用人单位对未成年工定期进行健康检查的义务。二者规范对象不同：A针对招用童工行为，B针对已合法招用的未成年工的健康检查义务，A并非对违反B行为的罚则，也不构成替代或细化关系。
- A `ldf:95` · B `ldf:65` · ldf:95 模型候选：规定用人单位应当对未成年工定期进行健康检查 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十五条规定用人单位违反女职工和未成年工保护规定（包括第六十五条定期健康检查义务）的行政责任与赔偿责任，罚则指向具体行为规范。

## 《劳动法》第七十八条 · `ldf:78`

入样依据：原 40 条抽样。

### 原文

> 第七十八条 解决劳动争议，应当根据合法、公正、及时处理的原则，依法维护劳动争议当事人的合法权益。

### 节点与边

- `ABOUT` `ldf:78` → `Concept:劳动争议处理` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解决劳动争议」
  - 节点 `{"label": "Concept", "name": "劳动争议处理", "aliases": ["解决劳动争议"]}`
- `ABOUT` `ldf:78` → `Concept:合法、公正、及时处理原则` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「合法、公正、及时处理的原则」
  - 节点 `{"label": "Concept", "name": "合法、公正、及时处理原则", "aliases": []}`
- `ABOUT` `ldf:78` → `Concept:劳动争议当事人合法权益` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议当事人的合法权益」
  - 节点 `{"label": "Concept", "name": "劳动争议当事人合法权益", "aliases": []}`

### 法条对候选判定

- A `ldf:78` · B `ldhtf:77` · ldhtf:77 cross 第 3 位（0.8088）、ldf:78 cross 第 2 位（0.8088） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益，属于劳动争议处理的一般原则；B条规定劳动者权益受侵害时的救济途径（要求有关部门处理、申请仲裁、提起诉讼）。两条主题相关但内容不同，B未细化A的程序或要件，A也未规定违反B的责任，且无显式引用或冲突，不能确立替代、细化或罚则关系。
- A `ldf:78` · B `ldhtf:78` · ldhtf:78 cross 第 5 位（0.7709）、ldf:78 cross 第 4 位（0.7709） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立劳动争议处理的合法、公正、及时原则及维护当事人权益的一般原则；B条规定工会监督用人单位履行合同并支持劳动者仲裁诉讼，属工会监督检查职责。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:78` · B `ldzytjzcf:3` · ldf:78 cross 第 1 位（0.8808）、ldzytjzcf:3 cross 第 1 位（0.8808） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条均为解决劳动争议的原则性规定，内容高度平行且相似，B 仅增加“根据事实”“着重调解”等表述，属于一般性差异和主题重复，不构成一条对另一条的替代、细化或罚则关系。
- A `ldf:78` · B `ldzytjzcf:1` · ldf:78 cross 第 3 位（0.7913）、ldzytjzcf:1 cross 第 3 位（0.7913） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益；B条是立法目的条款，说明制定该法的宗旨。二者主题相近但均为原则性/目的性宣示，B未对A增添具体程序、要件或标准，A也未规定违反B的法律责任，不构成替代、细化或罚则关系。
- A `ldf:78` · B `ldhtf_ssl:37` · ldf:78 cross 第 5 位（0.7675） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条确立劳动争议处理的合法、公正、及时原则，B条仅指引劳动合同争议依照《劳动争议调解仲裁法》处理，二者主题相关但无替代、细化或罚则关系，且B条未明确指向A条或增添A条的具体程序要件。
- A `ldzytjzcf:13` · B `ldf:78` · ldzytjzcf:13 cross 第 4 位（0.7587） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定调解劳动争议时听取陈述、耐心疏导并帮助达成协议的具体程序；B条是解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人权益的一般原则。二者主题相关但无显式引用，且A条未细化或执行B条的具体要件，B条也未规定违反A条的法律责任，不构成ELABORATES或SANCTIONS；亦无同一事项上新旧法不一致的替代关系。
- A `ldzytjzcf:18` · B `ldf:78` · ldzytjzcf:18 cross 第 5 位（0.7488） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，属于仲裁组织管理事项；B条确立解决劳动争议应遵循合法、公正、及时处理的原则。两者主题不同，A未细化B的程序或要件，B也非A的行为规范，不存在替代、细化或罚则关系。

## 《劳动合同法实施条例》第十五条 · `ldhtf_ssl:15`

入样依据：原 40 条抽样、C02。

### 原文

> 第十五条 劳动者在试用期的工资不得低于本单位相同岗位最低档工资的80%或者不得低于劳动合同约定工资的80%，并不得低于用人单位所在地的最低工资标准。

### 节点与边

- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:19` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条细化了劳动合同法第十九条所设试用期制度中的工资保障标准，明确试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于当地最低工资标准，属于对试用期条款的具体执行性规定，二者不冲突。", "confidence": 0.86}`
- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:20` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条对劳动合同法第二十条的试用期工资下限作出更明确的执行性表述，将“本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十”细化为两个并列的80%标准，属于对基础条文的细化执行，二者不冲突。", "confidence": 0.9}`
- `ELABORATES` `ldhtf_ssl:15` → `ldf:48` · `{"source_article": "ldhtf_ssl:15", "reason": "《劳动合同法实施条例》第十五条在《劳动法》第四十八条最低工资保障义务基础上，针对试用期工资这一具体情形细化了不得低于最低工资标准的要求，并增设80%的参照标准，属于对基础最低工资条款的具体化执行，二者不冲突。", "confidence": 0.86}`
- `ABOUT` `ldhtf_ssl:15` → `Concept:试用期` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「试用期」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `ABOUT` `ldhtf_ssl:15` → `Concept:最低工资标准` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「最低工资标准」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:15` → `Situation:劳动者在试用期提供劳动` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者在试用期的工资」
  - 节点 `{"label": "Situation", "name": "劳动者在试用期提供劳动", "aliases": [], "actors": ["劳动者"]}`

### 法条对候选判定

- A `ldhtf:19` · B `ldhtf_ssl:15` · ldhtf:19 cross 第 3 位（0.7697）、ldhtf_ssl:15 cross 第 4 位（0.7697） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。实施条例第十五条细化了劳动合同法第十九条所设试用期制度中的工资保障标准，明确试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于当地最低工资标准，属于对试用期条款的具体执行性规定，二者不冲突。
- A `ldhtf:20` · B `ldhtf_ssl:15` · ldhtf:20 cross 第 1 位（0.9257）、ldhtf_ssl:15 cross 第 1 位（0.9257） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。实施条例第十五条对劳动合同法第二十条的试用期工资下限作出更明确的执行性表述，将“本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十”细化为两个并列的80%标准，属于对基础条文的细化执行，二者不冲突。
- A `ldhtf_ssl:15` · B `ldhtf:55` · ldhtf:55 cross 第 2 位（0.7873）、ldhtf_ssl:15 cross 第 2 位（0.7873） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限（同岗位最低档工资或约定工资的80%，且不低于当地最低工资），B条规定集体合同及劳动合同标准不得低于当地最低标准、劳动合同不得低于集体合同标准。两者主题不同，A未细化或执行B，B也未规定违反A的责任，且无显式引用或冲突，无法确立连边。
- A `ldhtf:70` · B `ldhtf_ssl:15` · ldhtf:70 cross 第 4 位（0.6805） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条禁止非全日制用工约定试用期，B条规定试用期工资下限标准，二者规范对象不同（前者为试用期约定的禁止，后者为试用期工资待遇），不存在替代、细化或罚则关系。
- A `ldhtf:72` · B `ldhtf_ssl:15` · ldhtf:72 cross 第 4 位（0.7191） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定非全日制用工的小时最低工资和结算周期，B条规定试用期工资下限，二者针对不同用工情形和不同工资事项，不存在替代、细化或罚则关系。
- A `ldhtf:83` · B `ldhtf_ssl:15` · ldhtf:83 cross 第 1 位（0.7762）、ldhtf:83 liability 第 4 位（0.7762）、ldhtf_ssl:15 cross 第 3 位（0.7762） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法约定试用期的行政责任与赔偿金，B条规定试用期工资下限标准，二者规范对象不同：A针对试用期约定本身的违法性，B针对试用期工资待遇。A的罚则并不指向B的工资义务规范，B也未细化A的赔偿规则，不存在替代、细化或制裁关系。
- A `ldf:15` · B `ldhtf_ssl:15` · ldf:15 cross 第 2 位（0.6358） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条禁止招用未满十六周岁未成年人并规定特殊单位例外，B条规定试用期工资下限，二者主题不同，无引用、冲突或罚则指向关系，无法确立所列任一关系。
- A `ldhtf_ssl:15` · B `ldf:21` · ldf:21 cross 第 5 位（0.7685）、ldhtf_ssl:15 cross 第 5 位（0.7685） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限，B条规定试用期可约定及最长六个月上限，二者主题不同且不冲突，A未细化B的试用期期限规则，B也未规定违反A工资义务的罚则，无法确立替代、细化或制裁关系。
- A `ldf:36` · B `ldhtf_ssl:15` · ldf:36 cross 第 5 位（0.6399） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定工时制度（每日不超过八小时、平均每周不超过四十四小时），B条规定试用期工资下限标准，二者主题不同，不存在替代、细化或罚则关系。
- A `ldf:48` · B `ldhtf_ssl:15` · ldf:48 cross 第 4 位（0.7514） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。《劳动合同法实施条例》第十五条在《劳动法》第四十八条最低工资保障义务基础上，针对试用期工资这一具体情形细化了不得低于最低工资标准的要求，并增设80%的参照标准，属于对基础最低工资条款的具体化执行，二者不冲突。
- A `ldf:49` · B `ldhtf_ssl:15` · ldf:49 cross 第 2 位（0.7221） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定确定和调整最低工资标准应综合参考的因素，属于最低工资标准制定的考量依据；B条规定试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于用人单位所在地最低工资标准，属于试用期工资的具体下限规则。两者主题相关但规范对象不同：A针对最低工资标准的确定与调整，B针对试用期工资的构成与下限，B并非对A的细化执行，也未规定违反A的法律责任，且不存在同一事项上新旧法不一致的替代关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于同岗位最低档工资80%", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于本单位相同岗位最低档工资的80%", "polarity": "positive"}}`
- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于约定工资80%", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于劳动合同约定工资的80%", "polarity": "positive"}}`
- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于当地最低工资标准", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于用人单位所在地的最低工资标准", "polarity": "positive"}}`

## 《劳动合同法实施条例》第二十七条 · `ldhtf_ssl:27`

入样依据：原 40 条抽样、C06。

### 原文

> 第二十七条 劳动合同法第四十七条规定的经济补偿的月工资按照劳动者应得工资计算，包括计时工资或者计件工资以及奖金、津贴和补贴等货币性收入。劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的，按照当地最低工资标准计算。劳动者工作不满12个月的，按照实际工作的月数计算平均工资。

### 节点与边

- `ELABORATES` `ldhtf_ssl:27` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。", "confidence": 0.9}`
- `ELABORATES` `ldhtf_ssl:27` → `ldf:28` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。", "confidence": 0.82}`
- `ABOUT` `ldhtf_ssl:27` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`
- `ABOUT` `ldhtf_ssl:27` → `Concept:月工资` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「经济补偿的月工资按照劳动者应得工资计算」
  - 节点 `{"label": "Concept", "name": "月工资", "aliases": []}`
- `ABOUT` `ldhtf_ssl:27` → `Concept:最低工资标准` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「低于当地最低工资标准的」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:27` → `Situation:劳动者工作不满十二个月` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者工作不满12个月的」
  - 节点 `{"label": "Situation", "name": "劳动者工作不满十二个月", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf_ssl:27` → `Consequence:用人单位按当地最低工资标准计算月工资` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「按照当地最低工资标准计算」
  - 节点 `{"label": "Consequence", "name": "用人单位按当地最低工资标准计算月工资", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf_ssl:27` → `Consequence:用人单位按实际工作月数计算平均工资` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「按照实际工作的月数计算平均工资」
  - 节点 `{"label": "Consequence", "name": "用人单位按实际工作月数计算平均工资", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:72` · B `ldhtf_ssl:27` · ldhtf:72 cross 第 3 位（0.7201） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定非全日制用工的最低小时工资标准和报酬结算支付周期；B条解释经济补偿月工资的计算口径及低于最低工资标准时的处理。两者主题不同，B条未细化或执行A条，A条也非B条所违反的行为规范，且无替代关系。
- A `ldhtf_ssl:27` · B `ldhtf:97` · ldhtf:97 cross 第 5 位（0.7943）、ldhtf_ssl:27 cross 第 3 位（0.7943） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条细化经济补偿月工资的计算口径（应得工资范围、低于最低工资标准时按最低工资计算、不满12个月按实际月数计算），属于对《劳动合同法》第四十七条经济补偿计算基数的具体化；B条是《劳动合同法》附则中的过渡条款，规定施行前订立合同继续履行、书面合同补订期限及经济补偿年限分段计算，并未规定经济补偿月工资的计算方法。两条主题不同，B条未指向A条所细化的第四十七条计算规则，A条也未细化B条的过渡适用规则，不存在细化或替代关系；A条亦非针对B条行为规范的罚则，故无法确立连边。
- A `ldf:46` · B `ldhtf_ssl:27` · ldf:46 cross 第 5 位（0.6774） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工资分配原则和工资水平宏观调控，B条细化经济补偿月工资的计算口径，二者主题不同且无引用或冲突，不能确立替代、细化或罚则关系。
- A `ldf:49` · B `ldhtf_ssl:27` · ldf:49 cross 第 4 位（0.7208） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定确定和调整最低工资标准应综合参考的因素；B条规定经济补偿月工资的计算方式及低于当地最低工资标准时的处理。二者主题不同，B条虽提及最低工资标准，但未细化或执行A条所列参考因素，也不存在替代或罚则关系。
- A `ldf:50` · B `ldhtf_ssl:27` · ldf:50 cross 第 4 位（0.7262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工资应以货币形式按月支付且不得克扣或无故拖欠；B条仅细化《劳动合同法》第47条经济补偿的月工资计算口径（应得工资范围、最低工资兜底、不满12个月按实际月数计算），并未规定违反A条支付义务的法律责任或罚则，也不构成对A条的替代或程序性细化，二者主题不同且无显式引用或冲突。
- A `ldhtf_ssl:27` · B `jieshi1:36` · ldhtf_ssl:27 cross 第 1 位（0.8248）、jieshi1:36 cross 第 1 位（0.8248） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条细化《劳动合同法》第47条经济补偿月工资的计算口径（应得工资范围、低于最低工资标准及不满12个月的处理），B条则规定竞业限制未约定补偿时按解除或终止前十二个月平均工资30%支付且不低于履行地最低工资标准。两者虽都涉及“月平均工资”概念，但分别服务于经济补偿计算与竞业限制补偿确定，主题不同、无显式引用、不存在冲突或替代关系，也不构成对同一行为规范的罚则，故无法确立所列关系。
- A `ldhtf_ssl:27` · B `ldhtf:46` · ldhtf_ssl:27 cross 第 2 位（0.8209） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。
- A `ldhtf_ssl:27` · B `ldf:28` · ldhtf_ssl:27 cross 第 4 位（0.7893） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。
- A `ldhtf_ssl:27` · B `ldhtf:85` · ldhtf_ssl:27 cross 第 5 位（0.7760） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定经济补偿月工资的计算口径（应得工资、最低工资兜底、不满12个月按实际月数），属于计算标准；B条规定用人单位未依法支付经济补偿等情形的行政责任与加付赔偿金，属于罚则。B条虽涉及未支付经济补偿，但A条并非设定支付经济补偿义务的行为规范，而是计算基数规则，二者不构成罚则指向行为规范的关系；亦无替代或细化关系。
- A `gsbxtl:64` · B `ldhtf_ssl:27` · gsbxtl:64 cross 第 4 位（0.7194） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条界定工伤保险待遇计算中的工资总额与本人工资，B条界定劳动合同法经济补偿的月工资计算标准，二者分属不同制度、不同计算基数，主题相似但无引用、无冲突，也不构成程序或要件的细化，无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:27", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者解除或终止前十二个月平均工资低于最低工资标准", "actors": ["劳动者"], "paragraph": 1, "item": null, "evidence": "劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的"}}`

## 《劳动合同法实施条例》第二十九条 · `ldhtf_ssl:29`

入样依据：原 40 条抽样。

### 原文

> 第二十九条 用工单位应当履行劳动合同法第六十二条规定的义务，维护被派遣劳动者的合法权益。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf_ssl:29` · `{"source_article": "ldhtf_ssl:35", "reason": "第三十五条对用工单位违反劳动合同法和本条例有关劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第二十九条明确用工单位应当履行劳动合同法第六十二条规定的义务，属于劳务派遣中的行为规范，罚则指向该义务规范。", "confidence": 0.9}`
- `ABOUT` `ldhtf_ssl:29` → `Concept:劳务派遣用工` · `{"source_article": "ldhtf_ssl:29", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「被派遣劳动者」
  - 节点 `{"label": "Concept", "name": "劳务派遣用工", "aliases": []}`
- `PROVIDES` `ldhtf_ssl:29` → `Consequence:用工单位履行劳动合同法第六十二条义务` · `{"source_article": "ldhtf_ssl:29", "paragraph": 1, "item": null, "bearers": ["用工单位"], "polarity": "positive"}`
  - 证据「用工单位应当履行劳动合同法第六十二条规定的义务」
  - 节点 `{"label": "Consequence", "name": "用工单位履行劳动合同法第六十二条义务", "aliases": [], "bearers": ["用工单位"]}`
- `PROVIDES` `ldhtf_ssl:29` → `Consequence:用工单位维护被派遣劳动者合法权益` · `{"source_article": "ldhtf_ssl:29", "paragraph": 1, "item": null, "bearers": ["用工单位"], "polarity": "positive"}`
  - 证据「维护被派遣劳动者的合法权益」
  - 节点 `{"label": "Consequence", "name": "用工单位维护被派遣劳动者合法权益", "aliases": [], "bearers": ["用工单位"]}`

### 法条对候选判定

- A `ldhtf_ssl:29` · B `ldhtf:29` · ldhtf:29 cross 第 1 位（0.7876）、ldhtf_ssl:29 cross 第 1 位（0.7876） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条的义务（劳务派遣中用工单位的特定义务），B条是一般规定，要求用人单位与劳动者按约定全面履行义务。两者主体不同（用工单位 vs 用人单位与劳动者），规范内容不同，A条虽引用劳动合同法第六十二条，但并非对B条的细化或执行，也不构成替代或罚则关系。
- A `ldhtf_ssl:29` · B `ldhtf:58` · ldhtf:58 cross 第 4 位（0.7645）、ldhtf_ssl:29 cross 第 4 位（0.7645） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条义务，B条规定劳务派遣单位的用人单位义务及合同内容、期限和报酬，二者主体不同、规范内容不同，无替代、细化或罚则关系。
- A `ldhtf_ssl:29` · B `ldhtf:59` · ldhtf:59 cross 第 4 位（0.7661）、ldhtf_ssl:29 cross 第 3 位（0.7661） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行《劳动合同法》第六十二条义务，B条规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定规则，二者规范主体与事项不同，A未细化或替代B，B亦非A的罚则，无法确立所列关系。
- A `ldhtf:60` · B `ldhtf_ssl:29` · ldhtf:60 cross 第 2 位（0.7397） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳务派遣单位的告知、不得克扣及不得收费义务；B条要求用工单位履行劳动合同法第六十二条义务。二者规范主体与义务内容不同，B条未细化A条，亦非对A条行为规范的罚则，且无替代关系。
- A `ldhtf:61` · B `ldhtf_ssl:29` · ldhtf:61 cross 第 2 位（0.7403） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A规定跨地区派遣时劳动报酬和劳动条件按用工单位所在地标准执行；B要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者权益。两者主题相关但规范内容不同，B未细化A的执行标准，A也未规定违反B的责任，且无显式引用或冲突，无法确立所列关系。
- A `ldhtf:63` · B `ldhtf_ssl:29` · ldhtf:63 cross 第 1 位（0.7636）、ldhtf_ssl:29 cross 第 5 位（0.7636） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定被派遣劳动者同工同酬权利及劳动报酬分配办法，B条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者合法权益。B条指向第六十二条而非第六十三条，且未就同工同酬事项增添程序、要件或标准，二者不构成细化；亦无罚则或替代关系。
- A `ldhtf_ssl:29` · B `ldhtf:64` · ldhtf:64 cross 第 2 位（0.7784）、ldhtf_ssl:29 cross 第 2 位（0.7784） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者权益，B条规定被派遣劳动者参加或组织工会的权利；两者主题相关但无显式引用、无程序或要件细化关系，也不存在违反行为规范的法律责任规定，无法确立所给三类关系。
- A `ldhtf:67` · B `ldhtf_ssl:29` · ldhtf:67 cross 第 2 位（0.6865） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条禁止用人单位自设劳务派遣单位向本单位或所属单位派遣劳动者；B条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者权益。两者规范对象与内容不同，B条未细化A条，A条也非B条罚则，且无替代关系。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:29` · ldhtf_ssl:35 模型候选：该条明确要求用工单位履行劳动合同法第六十二条规定的义务，属用工单位劳务派遣义务的明确规定。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第三十五条对用工单位违反劳动合同法和本条例有关劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第二十九条明确用工单位应当履行劳动合同法第六十二条规定的义务，属于劳务派遣中的行为规范，罚则指向该义务规范。

## 《劳动合同法实施条例》第三十五条 · `ldhtf_ssl:35`

入样依据：原 40 条抽样、C10。

### 原文

> 第三十五条 用工单位违反劳动合同法和本条例有关劳务派遣规定的，由劳动行政部门和其他有关主管部门责令改正；情节严重的，以每位被派遣劳动者1000元以上5000元以下的标准处以罚款；给被派遣劳动者造成损害的，劳务派遣单位和用工单位承担连带赔偿责任。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:57` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及造成损害时劳务派遣单位与用工单位的连带赔偿责任，其行为规范指向A条（劳动合同法第57条）设定的劳务派遣经营许可及条件等义务，属于对违反该行为规范的罚则。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:58` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）规定用工单位违反劳动合同法有关劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，A条（劳动合同法第58条）明确劳务派遣单位的用人单位义务及对被派遣劳动者的合同与报酬义务，属于劳务派遣规定中的行为规范，B条罚则指向该行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:59` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的，由劳动行政部门责令改正、罚款，并承担连带赔偿责任；B条（劳动合同法第59条）规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定等义务，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣义务，方向为罚则→行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:60` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及造成损害时劳务派遣单位与用工单位的连带赔偿责任，其中违反劳务派遣规定涵盖A条（劳动合同法第60条）设定的劳务派遣单位告知义务、不得克扣劳动报酬和不得收取费用的行为规范，属于对违反A条义务的罚则与赔偿责任规定。", "confidence": 0.85}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:61` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）规定用工单位违反劳务派遣规定（包括A条关于跨地区派遣劳动报酬和劳动条件按用工单位所在地标准执行的要求）时的行政责任与连带赔偿责任，属于对违反A条行为规范的法律责任规定，方向为罚则→行为规范。", "confidence": 0.72}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:62` · `{"source_article": "ldhtf_ssl:35", "reason": "A条规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，B条明确用工单位在劳务派遣中的具体义务（劳动保护、告知、支付加班费等）及禁止再派遣，A的罚则指向B所设定的行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:63` · `{"source_article": "ldhtf_ssl:35", "reason": "实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:66` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:65` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。", "confidence": 0.78}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf_ssl:32` · `{"source_article": "ldhtf_ssl:35", "reason": "A条规定用工单位违反劳务派遣规定（包括违法解除或终止被派遣劳动者劳动合同）的行政责任（责令改正、罚款）及连带赔偿责任，属于对违反B条所涉违法解除/终止行为规范的法律责任追究，罚则指向行为规范。", "confidence": 0.72}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:67` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法有关劳务派遣规定（包括B条禁止用人单位设立劳务派遣单位向本单位或所属单位派遣劳动者的义务）时，由劳动行政部门责令改正、罚款，并承担连带赔偿责任，属于对违反B条行为规范的法律责任与罚则，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf_ssl:29` · `{"source_article": "ldhtf_ssl:35", "reason": "第三十五条对用工单位违反劳动合同法和本条例有关劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第二十九条明确用工单位应当履行劳动合同法第六十二条规定的义务，属于劳务派遣中的行为规范，罚则指向该义务规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf_ssl:30` · `{"source_article": "ldhtf_ssl:35", "reason": "第三十五条对用工单位违反劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第三十条正是劳务派遣单位不得以非全日制用工形式招用被派遣劳动者的具体行为规范，属于劳务派遣规定中的义务性条款，罚则可指向该行为规范。", "confidence": 0.78}`
- `ABOUT` `ldhtf_ssl:35` → `Concept:劳务派遣用工` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳务派遣规定」
  - 节点 `{"label": "Concept", "name": "劳务派遣用工", "aliases": []}`
- `ABOUT` `ldhtf_ssl:35` → `Concept:连带赔偿责任` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「承担连带赔偿责任」
  - 节点 `{"label": "Concept", "name": "连带赔偿责任", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:35` → `Situation:用工单位违反劳务派遣规定` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "actors": ["用工单位"]}`
  - 证据「用工单位违反劳动合同法和本条例有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "用工单位违反劳务派遣规定", "aliases": [], "actors": ["用工单位"]}`
- `APPLIES_WHEN` `ldhtf_ssl:35` → `Situation:用工单位给被派遣劳动者造成损害` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "actors": ["劳动者", "用工单位"]}`
  - 证据「给被派遣劳动者造成损害的」
  - 节点 `{"label": "Situation", "name": "用工单位给被派遣劳动者造成损害", "aliases": [], "actors": ["劳动者", "用工单位"]}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:劳动行政部门责令用工单位改正` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "bearers": ["劳动行政部门", "用工单位"], "polarity": "positive"}`
  - 证据「由劳动行政部门和其他有关主管部门责令改正」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令用工单位改正", "aliases": [], "bearers": ["劳动行政部门", "用工单位"]}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:劳动行政部门对用工单位按每人标准处以罚款` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "bearers": ["劳动行政部门", "用工单位"], "polarity": "positive"}`
  - 证据「情节严重的，以每位被派遣劳动者1000元以上5000元以下的标准处以罚款」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门对用工单位按每人标准处以罚款", "aliases": [], "bearers": ["劳动行政部门", "用工单位"]}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:劳务派遣单位与用工单位承担连带赔偿责任` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "bearers": ["劳务派遣单位", "用工单位"], "polarity": "positive"}`
  - 证据「劳务派遣单位和用工单位承担连带赔偿责任」
  - 节点 `{"label": "Consequence", "name": "劳务派遣单位与用工单位承担连带赔偿责任", "aliases": [], "bearers": ["劳务派遣单位", "用工单位"]}`
- `GOVERNS` `ldhtf_ssl:35` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门和其他有关主管部门责令改正」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`

### 法条对候选判定

- A `ldhtf:57` · B `ldhtf_ssl:35` · ldhtf:57 cross 第 2 位（0.7186） · `SANCTIONS` `B->A` · 置信度 0.82 · `accepted`。B条（实施条例第35条）规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及造成损害时劳务派遣单位与用工单位的连带赔偿责任，其行为规范指向A条（劳动合同法第57条）设定的劳务派遣经营许可及条件等义务，属于对违反该行为规范的罚则。
- A `ldhtf:58` · B `ldhtf_ssl:35` · ldhtf:58 cross 第 2 位（0.7703） · `SANCTIONS` `B->A` · 置信度 0.82 · `accepted`。B条（实施条例第35条）规定用工单位违反劳动合同法有关劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，A条（劳动合同法第58条）明确劳务派遣单位的用人单位义务及对被派遣劳动者的合同与报酬义务，属于劳务派遣规定中的行为规范，B条罚则指向该行为规范。
- A `ldhtf_ssl:35` · B `ldhtf:59` · ldhtf:59 cross 第 2 位（0.7738）、ldhtf_ssl:35 cross 第 4 位（0.7738）、ldhtf_ssl:35 liability 第 6 位（0.7738）、ldhtf_ssl:35 模型候选：该条规定用工单位应根据岗位实际需要确定派遣期限，不得将连续用工期限分割订立数个短期劳务派遣协议，属用工单位应遵守的劳务派遣义务。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的，由劳动行政部门责令改正、罚款，并承担连带赔偿责任；B条（劳动合同法第59条）规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定等义务，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣义务，方向为罚则→行为规范。
- A `ldhtf:60` · B `ldhtf_ssl:35` · ldhtf:60 cross 第 1 位（0.7659） · `SANCTIONS` `B->A` · 置信度 0.85 · `accepted`。B条（实施条例第35条）规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及造成损害时劳务派遣单位与用工单位的连带赔偿责任，其中违反劳务派遣规定涵盖A条（劳动合同法第60条）设定的劳务派遣单位告知义务、不得克扣劳动报酬和不得收取费用的行为规范，属于对违反A条义务的罚则与赔偿责任规定。
- A `ldhtf:61` · B `ldhtf_ssl:35` · ldhtf:61 cross 第 3 位（0.7370） · `SANCTIONS` `B->A` · 置信度 0.72 · `accepted`。B条（实施条例第35条）规定用工单位违反劳务派遣规定（包括A条关于跨地区派遣劳动报酬和劳动条件按用工单位所在地标准执行的要求）时的行政责任与连带赔偿责任，属于对违反A条行为规范的法律责任规定，方向为罚则→行为规范。
- A `ldhtf_ssl:35` · B `ldhtf:62` · ldhtf:62 cross 第 1 位（0.7833）、ldhtf_ssl:35 cross 第 3 位（0.7833）、ldhtf_ssl:35 liability 第 5 位（0.7833）、ldhtf_ssl:35 模型候选：该条明确列举用工单位应履行的各项义务，并禁止将被派遣劳动者再派遣，属用工单位的劳务派遣行为规范。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，B条明确用工单位在劳务派遣中的具体义务（劳动保护、告知、支付加班费等）及禁止再派遣，A的罚则指向B所设定的行为规范。
- A `ldhtf:63` · B `ldhtf_ssl:35` · ldhtf:63 cross 第 2 位（0.7465）、ldhtf_ssl:35 模型候选：该条规定用工单位应按同工同酬原则对待被派遣劳动者，属用工单位在劳务派遣中的法定义务。 · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。
- A `ldhtf:66` · B `ldhtf_ssl:35` · ldhtf:66 cross 第 2 位（0.7294）、ldhtf_ssl:35 模型候选：该条规定劳务派遣只能在临时性、辅助性或替代性岗位实施，并要求用工单位控制派遣用工数量，属用工单位的派遣限制。 · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。
- A `ldhtf:92` · B `ldhtf_ssl:35` · ldhtf:92 cross 第 1 位（0.8893）、ldhtf:92 liability 第 1 位（0.8893）、ldhtf_ssl:35 cross 第 1 位（0.8893）、ldhtf_ssl:35 liability 第 1 位（0.8893） · `NONE` `A->B` · 置信度 0.85 · `model_none`。A第2款与B第1款均规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，但二者为不同法规对同一事项的平行罚则规定，B未细化A的程序或要件，A亦非针对B行为规范的罚则（B本身即为罚则），且无显式引用或替代关系，无法确立SUPERSEDES、ELABORATES或SANCTIONS连边。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:33` · ldhtf_ssl:33 liability 第 2 位（0.7706）、ldhtf_ssl:35 liability 第 8 位（0.7706） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用工单位违反劳务派遣规定的罚则，B条针对用人单位违反建立职工名册规定的罚则，二者规范对象与义务内容不同，不存在替代、细化或罚则指向同一行为规范的关系。
- A `ldhtf_ssl:35` · B `ldhtf:65` · ldhtf_ssl:35 cross 第 2 位（0.7882）、ldhtf_ssl:35 liability 第 3 位（0.7882） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。
- A `ldhtf_ssl:35` · B `ldf:95` · ldhtf_ssl:35 cross 第 5 位（0.7717）、ldhtf_ssl:35 liability 第 7 位（0.7717） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用工单位违反劳务派遣规定的行政责任与连带赔偿责任，B条针对用人单位违反女职工和未成年工保护规定的行政责任与赔偿责任，二者规范的行为主体与义务领域不同，不存在同一行为规范的罚则指向关系，也无替代或细化关系。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:31` · ldhtf_ssl:35 liability 第 2 位（0.7972） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，B条规定劳务派遣单位或被派遣劳动者解除、终止劳动合同时经济补偿的适用依据。二者主题不同，A并非针对违反B所定义务的罚则，B也未细化A的处罚要件，且无显式引用或替代关系。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:32` · ldhtf_ssl:35 liability 第 4 位（0.7877） · `SANCTIONS` `A->B` · 置信度 0.72 · `accepted`。A条规定用工单位违反劳务派遣规定（包括违法解除或终止被派遣劳动者劳动合同）的行政责任（责令改正、罚款）及连带赔偿责任，属于对违反B条所涉违法解除/终止行为规范的法律责任追究，罚则指向行为规范。
- A `ldhtf_ssl:35` · B `ldhtf:67` · ldhtf_ssl:35 模型候选：该条禁止用人单位设立劳务派遣单位向本单位或所属单位派遣劳动者，属劳务派遣禁止性规范。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法有关劳务派遣规定（包括B条禁止用人单位设立劳务派遣单位向本单位或所属单位派遣劳动者的义务）时，由劳动行政部门责令改正、罚款，并承担连带赔偿责任，属于对违反B条行为规范的法律责任与罚则，方向为罚则条文指向行为规范条文。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:29` · ldhtf_ssl:35 模型候选：该条明确要求用工单位履行劳动合同法第六十二条规定的义务，属用工单位劳务派遣义务的明确规定。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第三十五条对用工单位违反劳动合同法和本条例有关劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第二十九条明确用工单位应当履行劳动合同法第六十二条规定的义务，属于劳务派遣中的行为规范，罚则指向该义务规范。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:30` · ldhtf_ssl:35 模型候选：该条禁止劳务派遣单位以非全日制用工形式招用被派遣劳动者，属劳务派遣禁止性规范。 · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。第三十五条对用工单位违反劳务派遣规定的行为规定了责令改正、罚款及连带赔偿责任等法律后果，而第三十条正是劳务派遣单位不得以非全日制用工形式招用被派遣劳动者的具体行为规范，属于劳务派遣规定中的义务性条款，罚则可指向该行为规范。

## 《劳动合同法实施条例》第三十八条 · `ldhtf_ssl:38`

入样依据：原 40 条抽样。

### 原文

> 第三十八条 本条例自公布之日起施行。

### 节点与边

- 无新增关联。

### 法条对候选判定

- A `ldhtf_ssl:38` · B `ldhtf:98` · ldhtf:98 cross 第 1 位（0.8207）、ldhtf_ssl:38 cross 第 1 位（0.8207） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例和本法自何时施行，属于平行重复的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `ldf:107` · ldf:107 cross 第 5 位（0.7168）、ldhtf_ssl:38 cross 第 2 位（0.7168） · `NONE` `A->B` · 置信度 0.98 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例自公布之日起施行和本法自1995年1月1日起施行，属于不同法规的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `shbxf:98` · ldhtf_ssl:38 cross 第 3 位（0.6972）、shbxf:98 cross 第 4 位（0.6972） · `NONE` `A->B` · 置信度 0.98 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例自公布之日起施行和本法自2011年7月1日起施行，属于不同法规的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `ldhtf:97` · ldhtf_ssl:38 cross 第 4 位（0.6970） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定条例自公布之日起施行，属于生效时间条款；B条规定劳动合同法施行前后劳动合同履行、书面合同订立及经济补偿年限的过渡规则。两者主题不同，A未细化或替代B的任何具体规定，也不构成对B行为规范的罚则，无法确立连边。
- A `ldhtf_ssl:38` · B `ldf:28` · ldhtf_ssl:38 cross 第 5 位（0.6960） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条仅规定条例施行日期，属于附则生效条款；B条规定用人单位依据特定解除情形应给予经济补偿。两者主题不同，A未对B的行为规范设定罚则或赔偿，也未细化B的程序或要件，且不存在同一事项的新旧法替代关系。

## 《劳动争议调解仲裁法》第一条 · `ldzytjzcf:1`

入样依据：原 40 条抽样。

### 原文

> 第一条 为了公正及时解决劳动争议，保护当事人合法权益，促进劳动关系和谐稳定，制定本法。

### 节点与边

- `ABOUT` `ldzytjzcf:1` → `Concept:劳动争议处理` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解决劳动争议」
  - 节点 `{"label": "Concept", "name": "劳动争议处理", "aliases": ["解决劳动争议"]}`
- `ABOUT` `ldzytjzcf:1` → `Concept:劳动争议当事人合法权益` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「保护当事人合法权益」
  - 节点 `{"label": "Concept", "name": "劳动争议当事人合法权益", "aliases": []}`
- `ABOUT` `ldzytjzcf:1` → `Concept:劳动关系和谐稳定` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「促进劳动关系和谐稳定」
  - 节点 `{"label": "Concept", "name": "劳动关系和谐稳定", "aliases": ["和谐稳定的劳动关系"]}`

### 法条对候选判定

- A `ldzytjzcf:1` · B `ldhtf:1` · ldhtf:1 cross 第 3 位（0.8549）、ldzytjzcf:1 cross 第 1 位（0.8549） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法律的立法目的条款，主题相似但属于平行重复的宗旨宣示，不存在程序、要件或标准的细化，也无替代或罚则关系。
- A `ldzytjzcf:1` · B `ldf:1` · ldf:1 cross 第 2 位（0.8426）、ldzytjzcf:1 cross 第 2 位（0.8426） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为立法目的条款，主题相似但无显式引用、无程序或要件细化，也不存在冲突或替代关系，无法确立任一关系。
- A `ldf:78` · B `ldzytjzcf:1` · ldf:78 cross 第 3 位（0.7913）、ldzytjzcf:1 cross 第 3 位（0.7913） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益；B条是立法目的条款，说明制定该法的宗旨。二者主题相近但均为原则性/目的性宣示，B未对A增添具体程序、要件或标准，A也未规定违反B的法律责任，不构成替代、细化或罚则关系。
- A `ldzytjzcf:1` · B `ldhtf_ssl:1` · ldhtf_ssl:1 cross 第 4 位（0.7430）、ldzytjzcf:1 cross 第 5 位（0.7430） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法律的立法目的条款，A 规定劳动争议调解仲裁法的宗旨，B 规定实施条例为贯彻劳动合同法而制定；二者主题不同、无显式引用、无程序或要件细化关系，也不存在替代或罚则关系。
- A `ldzytjzcf:1` · B `ldf:77` · ldzytjzcf:1 cross 第 4 位（0.7513） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条是《劳动争议调解仲裁法》的立法目的宣示，B条规定劳动争议的解决途径及调解原则适用，二者主题相关但无显式引用、无程序或要件的细化关系，也不存在替代或罚则关系，无法确立连边。

## 《劳动争议调解仲裁法》第十一条 · `ldzytjzcf:11`

入样依据：原 40 条抽样。

### 原文

> 第十一条 劳动争议调解组织的调解员应当由公道正派、联系群众、热心调解工作，并具有一定法律知识、政策水平和文化水平的成年公民担任。

### 节点与边

- `ABOUT` `ldzytjzcf:11` → `Concept:劳动争议调解组织调解员` · `{"source_article": "ldzytjzcf:11", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议调解组织的调解员」
  - 节点 `{"label": "Concept", "name": "劳动争议调解组织调解员", "aliases": []}`

### 法条对候选判定

- A `ldf:11` · B `ldzytjzcf:11` · ldf:11 cross 第 2 位（0.6692） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条规定地方政府发展职业介绍机构并提供就业服务，B条规定劳动争议调解组织调解员的任职条件，二者主题不同、无引用或冲突，无法构成替代、细化或罚则关系。
- A `ldzytjzcf:11` · B `ldf:80` · ldzytjzcf:11 cross 第 1 位（0.7844） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定调解员的任职资格条件，B条规定劳动争议调解委员会的设立与组成及调解协议履行，二者主题不同且无引用或冲突，A并非对B的细化或替代，也不构成对B行为规范的罚则。
- A `ldzytjzcf:11` · B `ldf:81` · ldzytjzcf:11 cross 第 2 位（0.7467） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职条件，B条规定劳动争议仲裁委员会的组成及主任人选，二者分别规范不同机构的不同事项，不存在替代、细化或罚则关系。
- A `ldzytjzcf:11` · B `jieshi1:51` · ldzytjzcf:11 cross 第 3 位（0.7462） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职资格条件；B条规定当事人在调解仲裁法第十条规定的调解组织主持下达成的调解协议的效力及特定情形下的受理规则。两者主题不同，B未细化或执行A的调解员资格要求，A也非B所违反的行为规范，不存在替代、细化或罚则关系。
- A `ldzytjzcf:11` · B `ldf:79` · ldzytjzcf:11 cross 第 4 位（0.7358） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织调解员的任职资格条件，B条规定劳动争议发生后当事人可申请调解、仲裁及诉讼的程序路径。两条虽同属劳动争议处理领域，但A条并未细化或执行B条的程序规定，B条也未规定违反A条任职资格的法律责任，二者主题相关但无显式引用、无程序细化关系、无罚则指向，不构成SUPERSEDES、ELABORATES或SANCTIONS。
- A `ldzytjzcf:11` · B `ldf:77` · ldzytjzcf:11 cross 第 5 位（0.7274） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职资格条件，B条规定劳动争议的解决途径及调解原则的适用范围。两条主题不同，A未细化B的调解程序或要件，B也未规定违反A任职资格的法律责任，且无显式引用或冲突，无法确立所给三种关系。
- A `gsbxtl:27` · B `ldzytjzcf:11` · gsbxtl:27 cross 第 5 位（0.6346） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定劳动能力鉴定的客观公正原则及回避义务，B条规定劳动争议调解员的任职条件，二者主题不同、无引用或冲突，不存在替代、细化或罚则关系。

## 《劳动争议调解仲裁法》第十八条 · `ldzytjzcf:18`

入样依据：原 40 条抽样。

### 原文

> 第十八条 国务院劳动行政部门依照本法有关规定制定仲裁规则。省、自治区、直辖市人民政府劳动行政部门对本行政区域的劳动争议仲裁工作进行指导。

### 节点与边

- `ABOUT` `ldzytjzcf:18` → `Concept:仲裁规则` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「制定仲裁规则」
  - 节点 `{"label": "Concept", "name": "仲裁规则", "aliases": []}`
- `ABOUT` `ldzytjzcf:18` → `Concept:劳动争议仲裁工作指导` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「对本行政区域的劳动争议仲裁工作进行指导」
  - 节点 `{"label": "Concept", "name": "劳动争议仲裁工作指导", "aliases": []}`
- `APPLIES_WHEN` `ldzytjzcf:18` → `Situation:国务院劳动行政部门制定仲裁规则` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "actors": ["劳动行政部门"]}`
  - 证据「国务院劳动行政部门依照本法有关规定制定仲裁规则」
  - 节点 `{"label": "Situation", "name": "国务院劳动行政部门制定仲裁规则", "aliases": [], "actors": ["劳动行政部门"]}`
- `APPLIES_WHEN` `ldzytjzcf:18` → `Situation:省级劳动行政部门指导本区域仲裁工作` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "actors": ["劳动行政部门"]}`
  - 证据「省、自治区、直辖市人民政府劳动行政部门对本行政区域的劳动争议仲裁工作进行指导」
  - 节点 `{"label": "Situation", "name": "省级劳动行政部门指导本区域仲裁工作", "aliases": [], "actors": ["劳动行政部门"]}`

### 法条对候选判定

- A `ldf:9` · B `ldzytjzcf:18` · ldf:9 cross 第 2 位（0.7441） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动行政部门主管劳动工作，B条规定国务院劳动行政部门制定仲裁规则及省级部门指导仲裁工作。两者主题相关但无显式引用，且不构成细化或执行关系：B并非对A主管职责的具体程序、要件或标准细化，而是另行规定仲裁规则制定与指导职责；亦无冲突或替代关系。
- A `ldf:11` · B `ldzytjzcf:18` · ldf:11 cross 第 4 位（0.6559） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条规定地方政府发展职业介绍机构并提供就业服务，B条规定劳动行政部门制定仲裁规则并指导劳动争议仲裁工作，二者分属就业促进与劳动争议仲裁两个不同事项，无引用、无冲突、无细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:81` · ldf:81 cross 第 5 位（0.7919）、ldzytjzcf:18 cross 第 1 位（0.7919） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，B条规定劳动争议仲裁委员会的组成和主任人选，二者主题不同且无引用或冲突，不能确立替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:80` · ldzytjzcf:18 cross 第 2 位（0.7741） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则并指导仲裁工作，B条规定用人单位内劳动争议调解委员会的设立、组成及调解协议履行，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:79` · ldzytjzcf:18 cross 第 3 位（0.7737） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，B条规定劳动争议的调解、仲裁与诉讼程序，二者主题不同且无引用或冲突，A未细化B的程序要件，不构成ELABORATES；亦无替代或罚则关系。
- A `ldzytjzcf:18` · B `ldf:82` · ldzytjzcf:18 cross 第 4 位（0.7548） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则和进行工作指导，B条规定当事人申请仲裁的六十日期限及裁决期限，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:78` · ldzytjzcf:18 cross 第 5 位（0.7488） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，属于仲裁组织管理事项；B条确立解决劳动争议应遵循合法、公正、及时处理的原则。两者主题不同，A未细化B的程序或要件，B也非A的行为规范，不存在替代、细化或罚则关系。

## 《劳动争议调解仲裁法》第四十九条 · `ldzytjzcf:49`

入样依据：原 40 条抽样、C20。

### 原文

> 第四十九条 用人单位有证据证明本法第四十七条规定的仲裁裁决有下列情形之一，可以自收到仲裁裁决书之日起三十日内向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决：
> （一）适用法律、法规确有错误的；
> （二）劳动争议仲裁委员会无管辖权的；
> （三）违反法定程序的；
> （四）裁决所根据的证据是伪造的；
> （五）对方当事人隐瞒了足以影响公正裁决的证据的；
> （六）仲裁员在仲裁该案时有索贿受贿、徇私舞弊、枉法裁决行为的。
> 人民法院经组成合议庭审查核实裁决有前款规定情形之一的，应当裁定撤销。
> 仲裁裁决被人民法院裁定撤销的，当事人可以自收到裁定书之日起十五日内就该劳动争议事项向人民法院提起诉讼。

### 节点与边

- `NEXT_STEP` `Procedure:终局裁决` → `Procedure:撤销仲裁裁决` · `{"condition": "用人单位有法定情形", "source_article": "ldzytjzcf:49", "source_articles": ["ldzytjzcf:49"], "paragraph": 1, "item": null}`
  - 证据「用人单位有证据证明本法第四十七条规定的仲裁裁决有下列情形之一，可以自收到仲裁裁决书之日起三十日内向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决： ⏎ （一）适用法律、法规确有错误的； ⏎ （二）劳动争议仲裁委员会无管辖权的； ⏎ （三）违反法定程序的； ⏎ （四）裁决所根据的证据是伪造的； ⏎ （五）对方当事人隐瞒了足以影响公正裁决的证据的； ⏎ （六）仲裁员在仲裁该案时有索贿受贿、徇私舞弊、枉法裁决行为的。」
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": ["一裁终局"]}`
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": ["撤裁", "申请撤销裁决"]}`
- `NEXT_STEP` `Procedure:撤销仲裁裁决` → `Procedure:诉讼` · `{"condition": "仲裁裁决被裁定撤销后就该争议起诉", "source_article": "ldzytjzcf:49", "source_articles": ["ldzytjzcf:49"], "paragraph": 3, "item": null}`
  - 证据「仲裁裁决被人民法院裁定撤销的，当事人可以自收到裁定书之日起十五日内就该劳动争议事项向人民法院提起诉讼。」
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": ["撤裁", "申请撤销裁决"]}`
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `ELABORATES` `jieshi1:25` → `ldzytjzcf:49` · `{"source_article": "jieshi1:25", "reason": "A条规定用人单位可申请撤销终局裁决的情形及撤销后劳动者可起诉；B条进一步细化终局裁决撤销程序与执行程序的衔接，包括申请撤销时中止执行、撤回或驳回后恢复执行、裁决被撤销后终结执行，以及驳回后不得以相同理由抗辩，属于对A条撤销制度在执行环节的程序性细化，且两条分属不同法规、无冲突。", "confidence": 0.86}`
- `ELABORATES` `jieshi1:18` → `ldzytjzcf:49` · `{"source_article": "jieshi1:18", "reason": "B条针对仲裁裁决书未载明裁决类型的情形，细化了用人单位不服裁决时的处理程序：区分终局与非终局裁决，并明确终局裁决情形下应告知用人单位可依A条第四十九条向中级人民法院申请撤销。这为A条撤销申请程序增添了适用前提与衔接规则，属于程序性细化，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `jieshi1:23` → `ldzytjzcf:49` · `{"source_article": "jieshi1:23", "reason": "A条细化了B条撤销终局裁决案件的审理程序：明确中级法院应组成合议庭开庭审理，并规定在无新事实、证据或理由且合议庭认为不需要时可不开庭，同时补充调解及调解书强制执行程序，属于对B条撤销裁决审查程序的具体执行性规定，二者不冲突。", "confidence": 0.9}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:用人单位申请撤销终局裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位有证据证明本法第四十七条规定的仲裁裁决有下列情形之一，可以自收到仲裁裁决书之日起三十日内向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决」
  - 节点 `{"label": "Situation", "name": "用人单位申请撤销终局裁决", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:仲裁裁决适用法律法规确有错误` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": 1, "actors": ["仲裁机构"]}`
  - 证据「适用法律、法规确有错误的」
  - 节点 `{"label": "Situation", "name": "仲裁裁决适用法律法规确有错误", "aliases": [], "actors": ["仲裁机构"]}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:劳动争议仲裁委员会无管辖权` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": 2, "actors": ["仲裁机构"]}`
  - 证据「劳动争议仲裁委员会无管辖权的」
  - 节点 `{"label": "Situation", "name": "劳动争议仲裁委员会无管辖权", "aliases": [], "actors": ["仲裁机构"]}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:仲裁违反法定程序` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": 3, "actors": ["仲裁机构"]}`
  - 证据「违反法定程序的」
  - 节点 `{"label": "Situation", "name": "仲裁违反法定程序", "aliases": [], "actors": ["仲裁机构"]}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:裁决所根据的证据是伪造` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": 4, "actors": ["其他"]}`
  - 证据「裁决所根据的证据是伪造的」
  - 节点 `{"label": "Situation", "name": "裁决所根据的证据是伪造", "aliases": [], "actors": ["其他"]}`
- `APPLIES_WHEN` `ldzytjzcf:49` → `Situation:对方当事人隐瞒足以影响公正裁决的证据` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": 5, "actors": ["劳动者", "用人单位"]}`
  - 证据「对方当事人隐瞒了足以影响公正裁决的证据的」
  - 节点 `{"label": "Situation", "name": "对方当事人隐瞒足以影响公正裁决的证据", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldzytjzcf:49` → `Consequence:人民法院裁定撤销仲裁裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 2, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院经组成合议庭审查核实裁决有前款规定情形之一的，应当裁定撤销」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定撤销仲裁裁决", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `ldzytjzcf:49` → `Consequence:当事人就劳动争议事项提起诉讼` · `{"source_article": "ldzytjzcf:49", "paragraph": 3, "item": null, "bearers": ["劳动者", "用人单位"], "polarity": "positive"}`
  - 证据「当事人可以自收到裁定书之日起十五日内就该劳动争议事项向人民法院提起诉讼」
  - 节点 `{"label": "Consequence", "name": "当事人就劳动争议事项提起诉讼", "aliases": [], "bearers": ["劳动者", "用人单位"]}`
- `GOVERNS` `ldzytjzcf:49` → `Procedure:撤销仲裁裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": null}`
  - 证据「向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决」
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": ["撤裁", "申请撤销裁决"]}`
- `GOVERNS` `ldzytjzcf:49` → `Procedure:诉讼` · `{"source_article": "ldzytjzcf:49", "paragraph": 3, "item": null}`
  - 证据「就该劳动争议事项向人民法院提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `ABOUT` `ldzytjzcf:49` → `Concept:仲裁裁决书` · `{"source_article": "ldzytjzcf:49", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「仲裁裁决书」
  - 节点 `{"label": "Concept", "name": "仲裁裁决书", "aliases": ["劳动争议仲裁裁决书"]}`

### 法条对候选判定

- A `ldzytjzcf:49` · B `jieshi1:24` · ldzytjzcf:49 cross 第 1 位（0.8401）、jieshi1:24 cross 第 1 位（0.8401） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定仲裁裁决的撤销程序（向中院申请撤销），B条规定仲裁裁决的执行程序（申请执行时不予执行），二者针对不同司法程序，主题相似但无显式引用且不冲突，B并非对A的细化或执行，也不构成替代或罚则关系。
- A `ldzytjzcf:49` · B `ldf:83` · ldzytjzcf:49 cross 第 2 位（0.8316） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位对第四十七条终局裁决申请撤销的程序及撤销后起诉，B条规定当事人对仲裁裁决不服的起诉与强制执行。两者适用对象和程序不同，A未明确替代B的十五日起诉规则，也不构成对B的细化或罚则，无法确立连边。
- A `ldzytjzcf:49` · B `jieshi1:25` · ldzytjzcf:49 cross 第 3 位（0.8314）、jieshi1:25 cross 第 1 位（0.8314） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。A条规定用人单位可申请撤销终局裁决的情形及撤销后劳动者可起诉；B条进一步细化终局裁决撤销程序与执行程序的衔接，包括申请撤销时中止执行、撤回或驳回后恢复执行、裁决被撤销后终结执行，以及驳回后不得以相同理由抗辩，属于对A条撤销制度在执行环节的程序性细化，且两条分属不同法规、无冲突。
- A `ldzytjzcf:49` · B `ldf:82` · ldzytjzcf:49 cross 第 4 位（0.8216） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定的是用人单位申请撤销仲裁裁决的情形、程序及撤销后的起诉权，B条规定的是当事人申请仲裁的六十日期限及裁决作出期限。两者主题不同，A未对B的仲裁申请时效作出替代或细化，也不构成对B行为规范的罚则，无法确立连边。
- A `ldzytjzcf:49` · B `jieshi1:18` · ldzytjzcf:49 cross 第 5 位（0.8076）、jieshi1:18 cross 第 1 位（0.8076） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对仲裁裁决书未载明裁决类型的情形，细化了用人单位不服裁决时的处理程序：区分终局与非终局裁决，并明确终局裁决情形下应告知用人单位可依A条第四十九条向中级人民法院申请撤销。这为A条撤销申请程序增添了适用前提与衔接规则，属于程序性细化，且两条不冲突。
- A `jieshi1:8` · B `ldzytjzcf:49` · jieshi1:8 cross 第 5 位（0.7582） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理仲裁机构纠正原裁决错误后重新裁决、当事人不服起诉的受理问题；B条规定用人单位申请撤销终局裁决的情形、审查及撤销后起诉。两者主题不同，无显式引用，且不构成一方细化或执行另一方，也无罚则与行为规范关系。
- A `jieshi1:16` · B `ldzytjzcf:49` · jieshi1:16 cross 第 5 位（0.7499） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定仲裁裁决后部分事项起诉则裁决整体不生效，B条规定用人单位申请撤销终局裁决的情形及撤销后起诉程序。两者分别涉及起诉对裁决效力的影响与撤销裁决的申请条件，主题相关但无显式引用，且不构成一方细化或执行另一方，也不存在罚则与行为规范的关系。
- A `jieshi1:19` · B `ldzytjzcf:49` · jieshi1:19 cross 第 4 位（0.7437） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条解决仲裁裁决书未载明终局/非终局性质时如何按调解仲裁法第47条认定终局裁决；B条规定用人单位申请撤销第47条终局裁决的情形、程序及撤销后起诉。二者分别涉及终局裁决的认定与撤销救济，主题相关但无显式引用，且不构成程序细化或罚则关系，无法确立所列关系。
- A `jieshi1:23` · B `ldzytjzcf:49` · jieshi1:23 cross 第 1 位（0.7785） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。A条细化了B条撤销终局裁决案件的审理程序：明确中级法院应组成合议庭开庭审理，并规定在无新事实、证据或理由且合议庭认为不需要时可不开庭，同时补充调解及调解书强制执行程序，属于对B条撤销裁决审查程序的具体执行性规定，二者不冲突。
- A `jieshi1:49` · B `ldzytjzcf:49` · jieshi1:49 cross 第 4 位（0.7184） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动争议解释一第49条）规定诉讼中劳动者申请财产保全的担保减免及保全裁定告知强制执行申请期限、逾期解除保全；B条（劳动争议调解仲裁法第49条）规定用人单位申请撤销终局仲裁裁决的法定情形、审查撤销及撤销后起诉期限。两条分别涉及财产保全程序与仲裁裁决撤销程序，主题不同，无显式引用，亦不存在细化、替代或罚则指向行为规范的关系。
- A `jieshi1:53` · B `ldzytjzcf:49` · jieshi1:53 cross 第 3 位（0.7856） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（法院对用人单位开除、除名、辞退等处理或解除劳动合同确有错误的可判决撤销，对给付数额不当的可变更）与B条（用人单位申请撤销仲裁裁决的法定情形、程序及撤销后起诉）分别规范法院对实体处理错误的司法救济和仲裁裁决的撤销程序，主题不同、无显式引用且不冲突，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:49", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "撤销仲裁裁决", "role": "main", "paragraph": 1, "item": null, "evidence": "申请撤销裁决"}}`
- `{"article": "ldzytjzcf:49", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "终局裁决", "role": "main", "paragraph": 1, "item": null, "evidence": "本法第四十七条规定的仲裁裁决"}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "article_limit", "term": {"name": "仲裁员索贿受贿徇私舞弊枉法裁决", "actors": ["仲裁机构"], "paragraph": 1, "item": 6, "evidence": "仲裁员在仲裁该案时有索贿受贿、徇私舞弊、枉法裁决行为的"}}`

## 《劳动争议调解仲裁法》第五十二条 · `ldzytjzcf:52`

入样依据：原 40 条抽样。

### 原文

> 第五十二条 事业单位实行聘用制的工作人员与本单位发生劳动争议的，依照本法执行；法律、行政法规或者国务院另有规定的，依照其规定。

### 节点与边

- `APPLIES_WHEN` `ldzytjzcf:52` → `Situation:事业单位聘用制工作人员与本单位发生劳动争议` · `{"source_article": "ldzytjzcf:52", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「事业单位实行聘用制的工作人员与本单位发生劳动争议的」
  - 节点 `{"label": "Situation", "name": "事业单位聘用制工作人员与本单位发生劳动争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`

### 法条对候选判定

- A `ldzytjzcf:52` · B `ldhtf:96` · ldhtf:96 cross 第 1 位（0.8286）、ldzytjzcf:52 cross 第 1 位（0.8286） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为事业单位聘用制工作人员劳动争议的附则性法律适用指引，内容平行且互补：A规定依照本法执行并保留特别规定优先，B规定特别规定优先、未作规定时依照本法执行。二者不存在同一事项上新旧法不一致的替代关系，也无程序、要件或标准的细化关系，更非违反行为规范的法律责任或罚则。
- A `ldzytjzcf:52` · B `ldhtf_ssl:37` · ldzytjzcf:52 cross 第 2 位（0.7781） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定事业单位聘用制工作人员劳动争议的法律适用及例外，B条规定劳动合同争议依照《劳动争议调解仲裁法》处理。两者主题相关但规范对象不同：A针对事业单位聘用制人员的特别适用规则，B针对一般劳动合同争议的指引条款，二者不冲突、不构成替代，B也未细化A的具体程序或要件，A亦非B的罚则。
- A `ldzytjzcf:52` · B `ldf:77` · ldzytjzcf:52 cross 第 3 位（0.7417） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对事业单位聘用制工作人员劳动争议的法律适用及例外，B条是一般劳动争议解决途径与调解原则；二者主题相关但规范对象和内容不同，A未细化或替代B，也不构成对B行为规范的罚则。
- A `ldzytjzcf:52` · B `jieshi1:32` · ldzytjzcf:52 cross 第 4 位（0.7375） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定事业单位聘用制工作人员劳动争议的法律适用及例外，B条规定特定停薪留职、内退、下岗待岗等人员与新的用人单位发生用工争议时按劳动关系处理。两者规范对象和事项不同，B并非对A的细化或执行，也不存在替代或罚则关系。
- A `ldzytjzcf:52` · B `jieshi1:1` · ldzytjzcf:52 cross 第 5 位（0.7340） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定事业单位聘用制工作人员劳动争议的法律适用及例外，B条列举法院应予受理的劳动争议纠纷类型，二者主题相关但规范对象不同，无显式引用且不冲突，B条并非对A条的程序细化或执行，A条也未规定违反B条的法律责任，无法确立所给三种关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:52", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "事业单位聘用制工作人员劳动争议", "role": "main", "paragraph": 1, "item": null, "evidence": "事业单位实行聘用制的工作人员与本单位发生劳动争议"}}`
- `{"article": "ldzytjzcf:52", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "依照本法执行", "bearers": ["仲裁机构", "人民法院"], "paragraph": 1, "item": null, "evidence": "依照本法执行"}}`
- `{"article": "ldzytjzcf:52", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "依照法律行政法规或国务院规定执行", "bearers": ["仲裁机构", "人民法院"], "paragraph": 1, "item": null, "evidence": "法律、行政法规或者国务院另有规定的，依照其规定"}}`

## 《劳动争议解释（一）》第七条 · `jieshi1:7`

入样依据：原 40 条抽样。

### 原文

> 第七条 劳动争议仲裁机构以申请仲裁的主体不适格为由，作出不予受理的书面裁决、决定或者通知，当事人不服依法提起诉讼，经审查确属主体不适格的，人民法院不予受理；已经受理的，裁定驳回起诉。

### 节点与边

- `ELABORATES` `jieshi1:7` → `ldzytjzcf:29` · `{"source_article": "jieshi1:7", "reason": "B条规定仲裁委对不予受理应书面通知并说明理由，且申请人对不予受理可向法院起诉；A条进一步细化该起诉进入法院后的处理程序与标准，即法院审查确属主体不适格则不予受理或驳回起诉，属于对B条不予受理后诉讼救济的程序性细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi1:7` → `Concept:主体不适格` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「主体不适格」
  - 节点 `{"label": "Concept", "name": "主体不适格", "aliases": []}`
- `ABOUT` `jieshi1:7` → `Concept:不予受理` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「不予受理」
  - 节点 `{"label": "Concept", "name": "不予受理", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:7` → `Situation:仲裁机构以主体不适格不予受理` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "actors": ["仲裁机构"]}`
  - 证据「劳动争议仲裁机构以申请仲裁的主体不适格为由，作出不予受理的书面裁决、决定或者通知」
  - 节点 `{"label": "Situation", "name": "仲裁机构以主体不适格不予受理", "aliases": [], "actors": ["仲裁机构"]}`
- `APPLIES_WHEN` `jieshi1:7` → `Situation:当事人对不予受理提起诉讼` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「当事人不服依法提起诉讼」
  - 节点 `{"label": "Situation", "name": "当事人对不予受理提起诉讼", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi1:7` → `Consequence:人民法院裁定驳回起诉` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「已经受理的，裁定驳回起诉」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定驳回起诉", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi1:7` → `Procedure:诉讼` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「依法提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `jieshi1:7` · B `ldf:83` · jieshi1:7 cross 第 1 位（0.7943） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对仲裁机构以主体不适格为由不予受理后的诉讼受理与驳回规则，B条规定对仲裁裁决不服的起诉期限及强制执行，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi1:7` · B `ldzytjzcf:29` · jieshi1:7 cross 第 2 位（0.7943） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。B条规定仲裁委对不予受理应书面通知并说明理由，且申请人对不予受理可向法院起诉；A条进一步细化该起诉进入法院后的处理程序与标准，即法院审查确属主体不适格则不予受理或驳回起诉，属于对B条不予受理后诉讼救济的程序性细化，二者不冲突。
- A `jieshi1:7` · B `ldzytjzcf:50` · jieshi1:7 cross 第 3 位（0.7679） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理仲裁机构以主体不适格为由不予受理后当事人起诉时法院的受理与驳回规则；B条规定对第四十七条以外仲裁裁决不服的十五日起诉期限及期满裁决生效。两者分别涉及起诉受理条件与起诉期限，主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi1:7` · B `ldzytjzcf:48` · jieshi1:7 cross 第 4 位（0.7667） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理仲裁机构以主体不适格为由不予受理后的法院受理与驳回起诉问题；B条规定劳动者对第四十七条仲裁裁决不服的十五日起诉期限。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi1:7` · B `ldzytjzcf:5` · jieshi1:7 cross 第 5 位（0.7660） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条处理仲裁机构以主体不适格为由不予受理后当事人起诉时法院的受理与驳回规则，属于对仲裁不予受理后续诉讼程序的具体规定；B条是劳动争议处理途径的一般性规定，涵盖协商、调解、仲裁、诉讼的递进关系。两条虽同属劳动争议处理领域，但A条并未细化或执行B条的具体程序要件，B条也未规定违反义务的法律责任，二者不构成ELABORATES或SANCTIONS；A条亦非对B条的替代，故无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:7", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "人民法院不予受理", "bearers": ["人民法院"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "人民法院不予受理"}}`

## 《劳动争议解释（一）》第九条 · `jieshi1:9`

入样依据：原 40 条抽样。

### 原文

> 第九条 劳动争议仲裁机构仲裁的事项不属于人民法院受理的案件范围，当事人不服依法提起诉讼的，人民法院不予受理；已经受理的，裁定驳回起诉。

### 节点与边

- `ABOUT` `jieshi1:9` → `Concept:不予受理` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「人民法院不予受理」
  - 节点 `{"label": "Concept", "name": "不予受理", "aliases": []}`
- `ABOUT` `jieshi1:9` → `Concept:驳回起诉` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「裁定驳回起诉」
  - 节点 `{"label": "Concept", "name": "驳回起诉", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:9` → `Situation:仲裁事项不属于法院受理范围` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "actors": ["人民法院", "仲裁机构"]}`
  - 证据「劳动争议仲裁机构仲裁的事项不属于人民法院受理的案件范围」
  - 节点 `{"label": "Situation", "name": "仲裁事项不属于法院受理范围", "aliases": [], "actors": ["人民法院", "仲裁机构"]}`
- `PROVIDES` `jieshi1:9` → `Consequence:人民法院裁定驳回起诉` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「已经受理的，裁定驳回起诉」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定驳回起诉", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi1:9` → `Procedure:诉讼` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null}`
  - 证据「当事人不服依法提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `jieshi1:9` · B `ldzytjzcf:29` · jieshi1:9 cross 第 1 位（0.8032） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条处理仲裁事项不属于法院受理范围时的起诉处理（不予受理或驳回起诉），B条规定仲裁委员会受理审查及不予受理后当事人可向法院起诉。两者主题相关但规范对象不同：A针对法院对超范围仲裁事项的诉讼处理，B针对仲裁受理程序及诉权保障，无显式引用、无冲突，也不构成程序细化或罚则关系。
- A `jieshi1:9` · B `ldf:83` · jieshi1:9 cross 第 2 位（0.7794） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理仲裁事项不属于法院受理范围时的起诉受理与驳回规则，B条规定不服仲裁裁决的十五日起诉期限及裁决执行，二者主题不同且无显式引用或冲突，A未细化B的起诉程序，B也未规定违反A的法律责任，无法确立所列关系。
- A `jieshi1:9` · B `ldf:79` · jieshi1:9 cross 第 3 位（0.7705） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条处理仲裁事项不属于法院受理范围时的起诉处理（不予受理或驳回起诉），B条规定劳动争议调解、仲裁与诉讼的基本程序衔接。两者主题相关但规范内容不同，A未细化B的调解或仲裁前置程序，B也未规定法院对非受理范围仲裁事项的处理，不存在替代、细化或罚则关系。
- A `jieshi1:9` · B `ldzytjzcf:41` · jieshi1:9 cross 第 4 位（0.7640） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定仲裁事项不属于法院受理范围时的起诉处理（不予受理或驳回起诉），B条规定申请仲裁后当事人可自行和解并撤回仲裁申请。两者主题不同，无显式引用，也不存在细化、替代或罚则关系。
- A `jieshi1:9` · B `ldzytjzcf:5` · jieshi1:9 cross 第 5 位（0.7590） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定仲裁事项不属于法院受理范围时法院不予受理或驳回起诉，属于法院受理范围的程序性限制；B条规定劳动争议协商、调解、仲裁、诉讼的递进程序。两者主题相关但无显式引用，且不构成细化或替代关系：A并非对B的程序细化，也未与B冲突或替代B的适用。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:9", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "人民法院不予受理起诉", "bearers": ["人民法院"], "polarity": "positive", "paragraph": 1, "item": null, "evidence": "人民法院不予受理"}}`

## 《劳动争议解释（一）》第三十五条 · `jieshi1:35`

入样依据：原 40 条抽样。

### 原文

> 第三十五条 劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议，不违反法律、行政法规的强制性规定，且不存在欺诈、胁迫或者乘人之危情形的，应当认定有效。
> 前款协议存在重大误解或者显失公平情形，当事人请求撤销的，人民法院应予支持。

### 节点与边

- `ABOUT` `jieshi1:35` → `Concept:解除或终止劳动合同协议` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议」
  - 节点 `{"label": "Concept", "name": "解除或终止劳动合同协议", "aliases": []}`
- `ABOUT` `jieshi1:35` → `Concept:协议撤销` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「当事人请求撤销的」
  - 节点 `{"label": "Concept", "name": "协议撤销", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:劳动者与用人单位达成解除或终止劳动合同协议` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议」
  - 节点 `{"label": "Situation", "name": "劳动者与用人单位达成解除或终止劳动合同协议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议存在重大误解` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「前款协议存在重大误解」
  - 节点 `{"label": "Situation", "name": "协议存在重大误解", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议显失公平` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「显失公平情形」
  - 节点 `{"label": "Situation", "name": "协议显失公平", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi1:35` → `Consequence:人民法院认定协议有效` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「应当认定有效」
  - 节点 `{"label": "Consequence", "name": "人民法院认定协议有效", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi1:35` → `Consequence:人民法院支持当事人撤销协议` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「当事人请求撤销的，人民法院应予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持当事人撤销协议", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi1:35` → `Procedure:诉讼` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null}`
  - 证据「人民法院应予支持」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `ABOUT` `jieshi1:35` → `Concept:加班费` · `{"source_article": "jieshi1:35", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「加班费」
  - 节点 `{"label": "Concept", "name": "加班费", "aliases": ["高于劳动者正常工作时间工资的工资报酬"]}`
- `ABOUT` `jieshi1:35` → `Concept:经济补偿` · `{"source_article": "jieshi1:35", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`

### 法条对候选判定

- A `jieshi1:35` · B `jieshi2:18` · jieshi1:35 cross 第 1 位（0.7911） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止协议的有效性及撤销条件，B条规定违法解除、终止后继续履行期间的工资支付及双方过错责任，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldhtf:38` · jieshi1:35 cross 第 2 位（0.7906） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止协议的有效性认定及撤销条件，B条列举劳动者可单方解除劳动合同的法定情形，二者主题不同且无显式引用或冲突，A未细化B的程序或要件，B也未规定违反A的法律责任，无法确立所列关系。
- A `jieshi1:35` · B `ldhtf:26` · jieshi1:35 cross 第 3 位（0.7886） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对解除或终止劳动合同后就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力认定及可撤销情形；B条规定劳动合同无效或部分无效的情形及确认机构。两者规范对象不同（协议效力与劳动合同效力），A未细化B的无效情形，B也未规定违反A的法律责任，且无显式引用或冲突，不能确立替代、细化或制裁关系。
- A `jieshi1:35` · B `jieshi2:19` · jieshi1:35 cross 第 4 位（0.7848）、jieshi2:19 cross 第 3 位（0.7848） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议（工资、经济补偿等）的效力与撤销，B条规范不缴社保约定或承诺的无效及据此解除劳动合同、经济补偿和返还社保费补偿，二者主题与规范对象不同，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldf:30` · jieshi1:35 cross 第 5 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议的有效性认定及撤销条件，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助，二者主题不同，无显式引用，也不存在一方细化另一条程序或要件、或规定违反另一条行为规范的法律责任的情形。

## 《劳动争议解释（一）》第四十四条 · `jieshi1:44`

入样依据：原 40 条抽样。

### 原文

> 第四十四条 因用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算劳动者工作年限等决定而发生的劳动争议，用人单位负举证责任。

### 节点与边

- `ELABORATES` `jieshi1:44` → `ldzytjzcf:6` · `{"source_article": "jieshi1:44", "reason": "A条针对用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定引发的争议，明确由用人单位负举证责任，细化了B条中“与争议事项有关的证据属于用人单位掌握管理的，用人单位应当提供”的一般举证规则，属于对举证责任分配的具体化，且两条不冲突。", "confidence": 0.86}`
- `ABOUT` `jieshi1:44` → `Concept:劳动争议举证责任` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位负举证责任」
  - 节点 `{"label": "Concept", "name": "劳动争议举证责任", "aliases": []}`
- `ABOUT` `jieshi1:44` → `Concept:用人单位决定举证责任` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「因用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算劳动者工作年限等决定而发生的劳动争议」
  - 节点 `{"label": "Concept", "name": "用人单位决定举证责任", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出开除决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「因用人单位作出的开除」
  - 节点 `{"label": "Situation", "name": "用人单位作出开除决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出除名决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「除名」
  - 节点 `{"label": "Situation", "name": "用人单位作出除名决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出辞退决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「辞退」
  - 节点 `{"label": "Situation", "name": "用人单位作出辞退决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出解除劳动合同决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位作出解除劳动合同决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出减少劳动报酬决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「减少劳动报酬」
  - 节点 `{"label": "Situation", "name": "用人单位作出减少劳动报酬决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出计算工作年限决定发生争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「计算劳动者工作年限」
  - 节点 `{"label": "Situation", "name": "用人单位作出计算工作年限决定发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi1:44` → `Consequence:用人单位负举证责任` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位负举证责任」
  - 节点 `{"label": "Consequence", "name": "用人单位负举证责任", "aliases": ["用人单位承担举证责任"], "bearers": ["用人单位"]}`
- `ABOUT` `jieshi1:44` → `Concept:用人单位负举证责任` · `{"source_article": "jieshi1:44", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「用人单位负举证责任」
  - 节点 `{"label": "Concept", "name": "用人单位负举证责任", "aliases": ["用人单位承担举证责任"]}`

### 法条对候选判定

- A `jieshi1:44` · B `ldzytjzcf:6` · ldzytjzcf:6 cross 第 3 位（0.7830）、jieshi1:44 cross 第 1 位（0.7830） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条针对用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定引发的争议，明确由用人单位负举证责任，细化了B条中“与争议事项有关的证据属于用人单位掌握管理的，用人单位应当提供”的一般举证规则，属于对举证责任分配的具体化，且两条不冲突。
- A `jieshi1:44` · B `ldhtf:89` · jieshi1:44 cross 第 2 位（0.7286） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是劳动争议中用人单位对开除、解除、减少劳动报酬等决定负举证责任的规定；B条是用人单位未出具解除或终止劳动合同书面证明的行政责任与赔偿责任。两者主题不同，B条并非针对违反A条举证责任的行为设定罚则，A条也未细化B条的责任要件，不存在替代、细化或制裁关系。
- A `jieshi1:44` · B `ldzytjzcf:2` · jieshi1:44 cross 第 3 位（0.7277） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、除名、辞退、解除劳动合同等决定负举证责任，属于举证责任分配规则；B条界定劳动争议调解仲裁法的受案范围，列举可适用该法的争议类型。二者主题相关但规范内容不同：A条未细化或执行B条的受案范围，B条也未规定违反A条举证责任的法律后果，且不存在同一事项上新旧法不一致的替代关系，故无法确立所列关系。
- A `jieshi1:44` · B `ldhtf:43` · jieshi1:44 cross 第 4 位（0.7276） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、解除劳动合同等决定负举证责任，属于劳动争议中的举证责任分配；B条规定用人单位单方解除劳动合同应事先通知工会并研究工会意见，属于解除程序义务。两者主题相关但规范内容不同，A未细化或执行B的程序要求，B也未规定违反A举证责任的法律后果，不存在替代、细化或罚则关系。
- A `jieshi1:44` · B `ldhtf_ssl:24` · jieshi1:44 cross 第 5 位（0.7260） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、解除劳动合同等决定负举证责任，属于劳动争议中的举证责任分配；B条规定用人单位出具解除、终止劳动合同证明应写明的内容，属于证明文件的形式要求。两者主题不同，不存在替代、细化或罚则关系，且无显式引用或冲突。

## 《劳动争议解释（一）》第四十八条 · `jieshi1:48`

入样依据：原 40 条抽样。

### 原文

> 第四十八条 劳动合同法施行后，因用人单位经营期限届满不再继续经营导致劳动合同不能继续履行，劳动者请求用人单位支付经济补偿的，人民法院应予支持。

### 节点与边

- `ABOUT` `jieshi1:48` → `Concept:经济补偿` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`
- `ABOUT` `jieshi1:48` → `Concept:劳动合同不能继续履行` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动合同不能继续履行」
  - 节点 `{"label": "Concept", "name": "劳动合同不能继续履行", "aliases": []}`

### 法条对候选判定

- A `ldf:39` · B `jieshi1:48` · ldf:39 cross 第 2 位（0.6933） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定企业经批准可实行其他工时休息办法，属工时制度；B条规定经营期限届满致劳动合同不能履行时劳动者可请求经济补偿，属解除终止后的补偿。二者主题不同，无引用、替代或罚则关系。
- A `ldhtf_ssl:12` · B `jieshi1:48` · ldhtf_ssl:12 cross 第 3 位（0.7025） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定公益性岗位劳动合同不适用无固定期限劳动合同及经济补偿规定，属于适用除外；B条规定经营期限届满导致劳动合同不能继续履行时劳动者可请求经济补偿，属于具体情形下的经济补偿支持规则。两者主题不同、适用对象不同，B并非对A的罚则，A也未细化B的程序或要件，且不存在替代关系。
- A `jieshi1:48` · B `ldhtf_ssl:22` · ldhtf_ssl:22 cross 第 5 位（0.8186）、jieshi1:48 cross 第 3 位（0.8186） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位经营期限届满导致劳动合同不能继续履行时的经济补偿请求，B条针对以完成一定工作任务为期限的劳动合同因任务完成而终止时的经济补偿，二者适用情形不同，不存在替代、细化或罚则关系。
- A `jieshi1:48` · B `jieshi2:16` · jieshi1:48 cross 第 1 位（0.8340） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时劳动者可请求经济补偿；B条列举违法解除或终止后认定劳动合同已不能继续履行的具体情形。两者主题不同，A涉及经济补偿，B涉及不能继续履行的认定标准，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi1:48` · B `ldhtf:48` · jieshi1:48 cross 第 2 位（0.8232） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定经营期限届满致合同不能履行时劳动者可请求经济补偿，属解除或终止后的补偿情形；B条规定违法解除或终止时继续履行或支付赔偿金的责任。二者规范对象不同：A针对合法终止情形下的经济补偿，B针对违法解除或终止的赔偿金，A并非对B行为规范设定罚则，也未细化B的适用要件，且无显式引用或冲突，故不能确立所列关系。
- A `jieshi1:48` · B `jieshi2:11` · jieshi1:48 cross 第 4 位（0.8075） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时的经济补偿请求；B条第1款针对劳动合同期满后劳动者继续工作、单位未表示异议超过一个月时请求按原条件续订劳动合同，第2款针对无固定期限劳动合同订立请求，第3款针对解除劳动合同法律后果。两者规范事项不同，B条未细化或执行A条，A条也非B条罚则所指向的行为规范，且无显式引用或冲突，无法确立连边。
- A `jieshi1:48` · B `ldhtf_ssl:25` · jieshi1:48 cross 第 5 位（0.7919） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时劳动者请求经济补偿的情形；B条规定违法解除或终止并支付赔偿金后不再支付经济补偿及赔偿金计算年限。两者主题不同，B并非对A行为规范设定罚则，A也未细化B，且无替代关系。
- A `jieshi2:1` · B `jieshi1:48` · jieshi2:1 cross 第 5 位（0.6942） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范承包人违法转包、分包情形下用工主体责任（劳动报酬、工伤保险待遇等）的承担；B条规范用人单位经营期限届满不再经营导致劳动合同不能继续履行时的经济补偿。二者主题不同，既非同一事项的新旧替代，也无程序或要件的细化关系，更不存在罚则与行为规范的对应，无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:48", "bucket": "situations", "reason": "invalid_name", "term": {"name": "用人单位经营期限届满不再继续经营致劳动合同不能继续履行", "actors": ["用人单位"], "paragraph": 1, "item": null, "evidence": "因用人单位经营期限届满不再继续经营导致劳动合同不能继续履行"}}`
- `{"article": "jieshi1:48", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院支持劳动者请求用人单位支付经济补偿", "bearers": ["人民法院"], "polarity": "positive", "paragraph": 1, "item": null, "evidence": "劳动者请求用人单位支付经济补偿的，人民法院应予支持"}}`

## 《劳动争议解释（二）》第一条 · `jieshi2:1`

入样依据：原 40 条抽样。

### 原文

> 第一条 具备合法经营资格的承包人将承包业务转包或者分包给不具备合法经营资格的组织或者个人，该组织或者个人招用的劳动者请求确认承包人为承担用工主体责任单位，承担支付劳动报酬、认定工伤后的工伤保险待遇等责任的，人民法院依法予以支持。

### 节点与边

- `ABOUT` `jieshi2:1` → `Concept:用工主体责任` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「承担用工主体责任单位」
  - 节点 `{"label": "Concept", "name": "用工主体责任", "aliases": []}`
- `ABOUT` `jieshi2:1` → `Concept:工伤保险待遇` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:1` → `Situation:承包人转包分包给无资格组织或个人` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "actors": ["其他", "发包或被挂靠单位"]}`
  - 证据「具备合法经营资格的承包人将承包业务转包或者分包给不具备合法经营资格的组织或者个人」
  - 节点 `{"label": "Situation", "name": "承包人转包分包给无资格组织或个人", "aliases": [], "actors": ["其他", "发包或被挂靠单位"]}`
- `APPLIES_WHEN` `jieshi2:1` → `Situation:无资格组织或个人招用劳动者` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "actors": ["其他", "劳动者"]}`
  - 证据「该组织或者个人招用的劳动者」
  - 节点 `{"label": "Situation", "name": "无资格组织或个人招用劳动者", "aliases": [], "actors": ["其他", "劳动者"]}`

### 法条对候选判定

- A `jieshi2:1` · B `ldhtf:94` · ldhtf:94 cross 第 3 位（0.7544）、ldhtf:94 liability 第 5 位（0.7544）、jieshi2:1 cross 第 2 位（0.7544） · `NONE` `A->B` · 置信度 0.2 · `model_none`。A条针对承包人将业务转包/分包给无合法经营资格主体时，由承包人承担用工主体责任（支付劳动报酬、工伤保险待遇等）；B条针对个人承包经营违法招用劳动者造成损害时，发包组织与个人承包经营者承担连带赔偿责任。两者规范的主体情形与责任形态不同，A未明确指向B条，亦非对B的罚则或程序细化，且不存在同一事项上新旧法不一致的替代关系，故无法确立连边。
- A `ldf:55` · B `jieshi2:1` · ldf:55 cross 第 3 位（0.6069） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定特种作业人员须经专门培训并取得资格，属于劳动安全卫生领域的义务规范；B条规定承包业务转包、分包情形下用工主体责任的认定及责任承担，属于劳动争议中的责任主体规则。两者主题不同，B未细化A的培训或资格要求，A也未规定违反B行为的罚则，不存在替代、细化或制裁关系。
- A `jieshi2:1` · B `jieshi1:28` · jieshi1:28 cross 第 2 位（0.7547）、jieshi2:1 cross 第 1 位（0.7547） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对承包人违法转包/分包给无合法经营资格主体时，劳动者请求确认承包人为用工主体责任单位并承担支付劳动报酬、工伤保险待遇等责任；B条针对承包经营期间劳动争议诉讼中发包方与承包方的当事人列明。两者主题不同，A未细化B的程序规则，B也未规定A的责任承担，且无显式引用或冲突，不能确立替代、细化或罚则关系。
- A `jieshi2:1` · B `ldhtf:93` · jieshi2:1 cross 第 3 位（0.7181） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对承包人将业务转包/分包给无合法经营资格主体时，由承包人承担用工主体责任（支付劳动报酬、工伤保险待遇等）；B条针对无合法经营资格用人单位自身及其出资人对劳动者的支付与赔偿责任。两者规范对象和责任主体不同，A并非对B同一事项的替代，也未细化B的程序或要件，更非对违反B行为规范的罚则，故无法确立连边。
- A `jieshi2:1` · B `gsbxtl:43` · jieshi2:1 cross 第 4 位（0.6944） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对承包人违法转包/分包给无合法经营资格主体时，由承包人承担用工主体责任（含支付劳动报酬、工伤保险待遇等）；B条第2款针对用人单位实行承包经营时，工伤保险责任由职工劳动关系所在单位承担。两者适用情形不同，A并非对B同一事项的替代，也未明确指向B条，且不存在罚则与行为规范的对应关系，无法确立SUPERSEDES、ELABORATES或SANCTIONS。
- A `jieshi2:1` · B `jieshi1:48` · jieshi2:1 cross 第 5 位（0.6942） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范承包人违法转包、分包情形下用工主体责任（劳动报酬、工伤保险待遇等）的承担；B条规范用人单位经营期限届满不再经营导致劳动合同不能继续履行时的经济补偿。二者主题不同，既非同一事项的新旧替代，也无程序或要件的细化关系，更不存在罚则与行为规范的对应，无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "承包人承担用工主体责任", "bearers": ["发包或被挂靠单位"], "paragraph": 1, "item": null, "evidence": "请求确认承包人为承担用工主体责任单位"}}`
- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "承包人支付劳动报酬", "bearers": ["发包或被挂靠单位"], "paragraph": 1, "item": null, "evidence": "承担支付劳动报酬"}}`
- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "承包人承担工伤保险待遇", "bearers": ["发包或被挂靠单位"], "paragraph": 1, "item": null, "evidence": "认定工伤后的工伤保险待遇等责任"}}`
- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "人民法院支持劳动者请求", "bearers": ["人民法院"], "paragraph": 1, "item": null, "evidence": "人民法院依法予以支持"}}`

## 《劳动争议解释（二）》第二条 · `jieshi2:2`

入样依据：原 40 条抽样。

### 原文

> 第二条 不具备合法经营资格的组织或者个人挂靠具备合法经营资格的单位对外经营，该组织或者个人招用的劳动者请求确认被挂靠单位为承担用工主体责任单位，承担支付劳动报酬、认定工伤后的工伤保险待遇等责任的，人民法院依法予以支持。

### 节点与边

- `ELABORATES` `jieshi2:2` → `jieshi1:30` · `{"source_article": "jieshi2:2", "reason": "解释（二）第二条在解释（一）第三十条仅规定将用人单位与营业执照出借方列为当事人的基础上，进一步明确被挂靠单位应承担用工主体责任，包括支付劳动报酬、认定工伤后的工伤保险待遇等实体责任，属于对挂靠经营情形下责任主体规则的具体细化，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:2` → `ldhtf:93` · `{"source_article": "jieshi2:2", "reason": "《劳动争议解释（二）》第二条针对挂靠经营情形，细化了不具备合法经营资格主体招用劳动者的用工主体责任认定，明确被挂靠单位承担支付劳动报酬、工伤保险待遇等责任，属于对《劳动合同法》第九十三条关于不具备合法经营资格用人单位责任规定的具体化执行，二者不冲突且无显式引用。", "confidence": 0.72}`
- `ABOUT` `jieshi2:2` → `Concept:用工主体责任` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「承担用工主体责任单位」
  - 节点 `{"label": "Concept", "name": "用工主体责任", "aliases": []}`
- `ABOUT` `jieshi2:2` → `Concept:挂靠经营` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「挂靠具备合法经营资格的单位对外经营」
  - 节点 `{"label": "Concept", "name": "挂靠经营", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:2` → `Situation:无资格组织或个人招用劳动者` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "actors": ["其他", "劳动者"]}`
  - 证据「该组织或者个人招用的劳动者」
  - 节点 `{"label": "Situation", "name": "无资格组织或个人招用劳动者", "aliases": [], "actors": ["其他", "劳动者"]}`

### 法条对候选判定

- A `jieshi2:2` · B `jieshi1:30` · jieshi1:30 cross 第 1 位（0.7579）、jieshi2:2 cross 第 1 位（0.7579） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。解释（二）第二条在解释（一）第三十条仅规定将用人单位与营业执照出借方列为当事人的基础上，进一步明确被挂靠单位应承担用工主体责任，包括支付劳动报酬、认定工伤后的工伤保险待遇等实体责任，属于对挂靠经营情形下责任主体规则的具体细化，二者不冲突且无显式引用。
- A `jieshi2:2` · B `ldhtf:93` · jieshi2:2 cross 第 2 位（0.7460） · `ELABORATES` `A->B` · 置信度 0.72 · `accepted`。《劳动争议解释（二）》第二条针对挂靠经营情形，细化了不具备合法经营资格主体招用劳动者的用工主体责任认定，明确被挂靠单位承担支付劳动报酬、工伤保险待遇等责任，属于对《劳动合同法》第九十三条关于不具备合法经营资格用人单位责任规定的具体化执行，二者不冲突且无显式引用。
- A `jieshi2:2` · B `jieshi1:6` · jieshi2:2 cross 第 3 位（0.7271） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范挂靠经营中用工主体责任的认定，B条规范仲裁机构不予受理后当事人起诉时法院的处理程序，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则关系。
- A `jieshi2:2` · B `jieshi1:51` · jieshi2:2 cross 第 4 位（0.7216） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范挂靠经营中用工主体责任的认定，B条规范调解组织主持下达成的调解协议的效力及受理方式，二者主题不同，无显式引用，也不存在细化、替代或罚则关系。
- A `jieshi2:2` · B `jieshi1:10` · jieshi2:2 cross 第 5 位（0.7184） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理挂靠经营中用工主体责任的认定，B条处理对预先支付裁决不服的起诉受理及强制执行问题，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:2", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "被挂靠单位承担支付劳动报酬责任", "bearers": ["发包或被挂靠单位"], "paragraph": 1, "item": null, "evidence": "承担支付劳动报酬"}}`
- `{"article": "jieshi2:2", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "被挂靠单位承担工伤保险待遇责任", "bearers": ["发包或被挂靠单位"], "paragraph": 1, "item": null, "evidence": "认定工伤后的工伤保险待遇等责任"}}`
- `{"article": "jieshi2:2", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院支持确认被挂靠单位为用工主体责任单位", "bearers": ["人民法院"], "paragraph": 1, "item": null, "evidence": "请求确认被挂靠单位为承担用工主体责任单位"}}`

## 《劳动争议解释（二）》第三条 · `jieshi2:3`

入样依据：原 40 条抽样。

### 原文

> 第三条 劳动者被多个存在关联关系的单位交替或者同时用工，其请求确认劳动关系的，人民法院按照下列情形分别处理：
> （一）已订立书面劳动合同，劳动者请求按照劳动合同确认劳动关系的，人民法院依法予以支持；
> （二）未订立书面劳动合同的，根据用工管理行为，综合考虑工作时间、工作内容、劳动报酬支付、社会保险费缴纳等因素确认劳动关系。
> 劳动者请求符合前款第二项规定情形的关联单位共同承担支付劳动报酬、福利待遇等责任的，人民法院依法予以支持，但关联单位之间依法对劳动者的劳动报酬、福利待遇等作出约定且经劳动者同意的除外。

### 节点与边

- `ABOUT` `jieshi2:3` → `Concept:关联单位交替或同时用工` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者被多个存在关联关系的单位交替或者同时用工」
  - 节点 `{"label": "Concept", "name": "关联单位交替或同时用工", "aliases": []}`
- `ABOUT` `jieshi2:3` → `Concept:确认劳动关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「请求确认劳动关系」
  - 节点 `{"label": "Concept", "name": "确认劳动关系", "aliases": []}`
- `ABOUT` `jieshi2:3` → `Concept:书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「已订立书面劳动合同」
  - 节点 `{"label": "Concept", "name": "书面劳动合同", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:关联单位交替或同时用工已订立书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「已订立书面劳动合同，劳动者请求按照劳动合同确认劳动关系的」
  - 节点 `{"label": "Situation", "name": "关联单位交替或同时用工已订立书面劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:关联单位交替或同时用工未订立书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「未订立书面劳动合同的，根据用工管理行为」
  - 节点 `{"label": "Situation", "name": "关联单位交替或同时用工未订立书面劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:劳动者请求关联单位共同承担支付劳动报酬责任` · `{"source_article": "jieshi2:3", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者请求符合前款第二项规定情形的关联单位共同承担支付劳动报酬、福利待遇等责任的」
  - 节点 `{"label": "Situation", "name": "劳动者请求关联单位共同承担支付劳动报酬责任", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:关联单位约定劳动报酬福利待遇经劳动者同意` · `{"source_article": "jieshi2:3", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「关联单位之间依法对劳动者的劳动报酬、福利待遇等作出约定且经劳动者同意的」
  - 节点 `{"label": "Situation", "name": "关联单位约定劳动报酬福利待遇经劳动者同意", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi2:3` → `Consequence:人民法院按劳动合同确认劳动关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 1, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院按劳动合同确认劳动关系", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi2:3` → `Consequence:人民法院综合因素确认劳动关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 2, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「综合考虑工作时间、工作内容、劳动报酬支付、社会保险费缴纳等因素确认劳动关系」
  - 节点 `{"label": "Consequence", "name": "人民法院综合因素确认劳动关系", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi2:3` → `Consequence:关联单位共同承担支付劳动报酬责任` · `{"source_article": "jieshi2:3", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「关联单位共同承担支付劳动报酬、福利待遇等责任」
  - 节点 `{"label": "Consequence", "name": "关联单位共同承担支付劳动报酬责任", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `jieshi2:3` → `Consequence:关联单位不共同承担支付劳动报酬责任` · `{"source_article": "jieshi2:3", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「但关联单位之间依法对劳动者的劳动报酬、福利待遇等作出约定且经劳动者同意的除外」
  - 节点 `{"label": "Consequence", "name": "关联单位不共同承担支付劳动报酬责任", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `jieshi2:3` · B `jieshi1:26` · jieshi1:26 cross 第 4 位（0.7692）、jieshi2:3 cross 第 2 位（0.7692） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范关联单位交替或同时用工情形下的劳动关系确认及共同责任，B条规范用人单位合并、分立后劳动争议的诉讼当事人确定，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi2:3` · B `jieshi1:27` · jieshi1:27 cross 第 3 位（0.7570）、jieshi2:3 cross 第 5 位（0.7570） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B条规范招用未解除劳动合同劳动者的诉讼第三人及共同被告列明，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。
- A `jieshi1:33` · B `jieshi2:3` · jieshi1:33 cross 第 2 位（0.7278） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规范外国人未取得就业证件时的劳动关系认定及持特定证件外国人的认定；B条规范关联单位交替或同时用工情形下的劳动关系确认及责任承担。两者主题不同、适用主体与情形不同，无显式引用，也不存在细化、替代或罚则关系。
- A `jieshi2:3` · B `jieshi1:1` · jieshi2:3 cross 第 1 位（0.7788） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理关联单位交替或同时用工时劳动关系确认及共同责任，B条列举属于劳动争议的受案范围；两者主题不同，无显式引用，且不构成程序细化、替代或罚则关系。
- A `jieshi2:3` · B `jieshi1:46` · jieshi2:3 cross 第 3 位（0.7635） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B条处理非因本人原因被安排到新单位后工作年限合并计算，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi2:3` · B `jieshi1:14` · jieshi2:3 cross 第 4 位（0.7605） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条处理关联单位交替或同时用工时劳动关系确认及共同责任，B条规定劳动争议诉讼中增加诉讼请求的合并审理与仲裁前置，二者主题不同，无显式引用，也不存在细化、替代或罚则关系。

## 《劳动争议解释（二）》第十四条 · `jieshi2:14`

入样依据：原 40 条抽样。

### 原文

> 第十四条 用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款，劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效的，人民法院不予支持。

### 节点与边

- `ELABORATES` `jieshi2:14` → `ldhtf:24` · `{"source_article": "jieshi2:14", "reason": "A条针对B条所限定的竞业限制人员范围，进一步明确用人单位与这些人员约定在职期间竞业限制条款的效力，即劳动者以不得约定在职期间竞业限制、未支付经济补偿为由主张无效时法院不予支持，属于对B条竞业限制主体规则的具体细化，且两条不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi2:14` → `Concept:竞业限制条款` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「竞业限制条款」
  - 节点 `{"label": "Concept", "name": "竞业限制条款", "aliases": ["竞业限制约定"]}`
- `ABOUT` `jieshi2:14` → `Concept:在职期间竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「在职期间竞业限制」
  - 节点 `{"label": "Concept", "name": "在职期间竞业限制", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:14` → `Situation:用人单位与负有保密义务人员约定在职竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款」
  - 节点 `{"label": "Situation", "name": "用人单位与负有保密义务人员约定在职竞业限制", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `ABOUT` `jieshi2:14` → `Concept:经济补偿` · `{"source_article": "jieshi2:14", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`

### 法条对候选判定

- A `jieshi2:14` · B `ldhtf:24` · ldhtf:24 cross 第 2 位（0.7694）、jieshi2:14 cross 第 5 位（0.7694） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条针对B条所限定的竞业限制人员范围，进一步明确用人单位与这些人员约定在职期间竞业限制条款的效力，即劳动者以不得约定在职期间竞业限制、未支付经济补偿为由主张无效时法院不予支持，属于对B条竞业限制主体规则的具体细化，且两条不冲突。
- A `jieshi2:14` · B `jieshi1:37` · jieshi1:37 cross 第 4 位（0.8139）、jieshi2:14 cross 第 1 位（0.8139） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对在职期间竞业限制条款的效力认定，明确不得以未支付经济补偿为由否定其效力；B条针对劳动合同解除后竞业限制义务履行与经济补偿支付的处理。两者规范阶段不同、内容不冲突且无显式引用，A未细化或执行B，B亦非A的罚则，故无法确立所列关系。
- A `jieshi2:14` · B `jieshi1:38` · jieshi1:38 cross 第 3 位（0.8059）、jieshi2:14 cross 第 2 位（0.8059） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对在职期间竞业限制条款的效力，B条针对离职后因用人单位原因三个月未付经济补偿时劳动者解除竞业限制约定的权利，二者规范对象与适用阶段不同，不存在替代、细化或罚则关系。
- A `jieshi2:14` · B `jieshi1:39` · jieshi1:39 cross 第 3 位（0.7979）、jieshi2:14 cross 第 3 位（0.7979） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范在职期间竞业限制条款的效力认定，B条规范竞业限制期限内用人单位解除协议及劳动者请求额外补偿的规则，二者主题不同、无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi2:14` · B `jieshi1:40` · jieshi1:40 cross 第 2 位（0.7831）、jieshi2:14 cross 第 4 位（0.7831） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范在职期间竞业限制条款的效力（不得以未支付经济补偿为由主张无效），B条规范违反竞业限制约定支付违约金后是否仍需继续履行。两者主题相关但规范对象不同，不存在替代、细化或罚则指向行为规范的关系，且无显式引用或冲突。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:14", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院不支持劳动者确认竞业限制条款无效请求", "bearers": ["人民法院"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效的，人民法院不予支持"}}`

## 《劳动争议解释（二）》第十九条 · `jieshi2:19`

入样依据：原 40 条抽样、C17。

### 原文

> 第十九条 用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的，人民法院应当认定该约定或者承诺无效。用人单位未依法缴纳社会保险费，劳动者根据劳动合同法第三十八条第一款第三项规定请求解除劳动合同、由用人单位支付经济补偿的，人民法院依法予以支持。
> 有前款规定情形，用人单位依法补缴社会保险费后，请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持。

### 节点与边

- `ELABORATES` `jieshi2:19` → `ldhtf:46` · `{"source_article": "jieshi2:19", "reason": "A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:19` → `shbxf:60` · `{"source_article": "jieshi2:19", "reason": "A条规定用人单位应当按时足额缴纳社会保险费的法定义务；B条针对用人单位与劳动者约定或劳动者承诺无需缴纳社会保险费的情形，明确该约定或承诺无效，并规定未依法缴纳时劳动者可解除劳动合同并主张经济补偿，属于对A条缴纳义务在司法认定与救济程序上的具体细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi2:19` → `Concept:社会保险费补偿返还` · `{"source_article": "jieshi2:19", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「请求劳动者返还已支付的社会保险费补偿」
  - 节点 `{"label": "Concept", "name": "社会保险费补偿返还", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位与劳动者约定无需缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位与劳动者约定无需缴纳社会保险费", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:劳动者向用人单位承诺无需缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "劳动者向用人单位承诺无需缴纳社会保险费", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位未依法为劳动者缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位未依法缴纳社会保险费」
  - 节点 `{"label": "Situation", "name": "用人单位未依法为劳动者缴纳社会保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位依法补缴社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依法补缴社会保险费后」
  - 节点 `{"label": "Situation", "name": "用人单位依法补缴社会保险费", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院认定约定或承诺无效` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应当认定该约定或者承诺无效」
  - 节点 `{"label": "Consequence", "name": "人民法院认定约定或承诺无效", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院支持劳动者请求解除劳动合同` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "bearers": ["人民法院", "劳动者"], "polarity": "positive"}`
  - 证据「劳动者根据劳动合同法第三十八条第一款第三项规定请求解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者请求解除劳动合同", "aliases": [], "bearers": ["人民法院", "劳动者"]}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院支持劳动者请求支付经济补偿` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "bearers": ["人民法院", "劳动者"], "polarity": "positive"}`
  - 证据「由用人单位支付经济补偿的，人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者请求支付经济补偿", "aliases": [], "bearers": ["人民法院"]}`
- `ABOUT` `jieshi2:19` → `Concept:经济补偿` · `{"source_article": "jieshi2:19", "source": "rule", "role": "main", "paragraph": 1, "item": null}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": []}`

### 法条对候选判定

- A `jieshi1:35` · B `jieshi2:19` · jieshi1:35 cross 第 4 位（0.7848）、jieshi2:19 cross 第 3 位（0.7848） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议（工资、经济补偿等）的效力与撤销，B条规范不缴社保约定或承诺的无效及据此解除劳动合同、经济补偿和返还社保费补偿，二者主题与规范对象不同，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi1:49` · B `jieshi2:19` · jieshi1:49 cross 第 2 位（0.7277） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条规范诉讼中财产保全的担保减免与保全解除程序，B条规范社会保险费缴纳约定无效及劳动者解除权、经济补偿和费用返还，二者主题与规范内容均无交集，不存在替代、细化或罚则指向关系。
- A `jieshi2:19` · B `jieshi1:47` · jieshi2:19 cross 第 1 位（0.7884） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范社保约定无效及劳动者据此解除并获经济补偿、补缴后返还补偿；B条规范解除劳动合同未事先通知工会的赔偿金问题。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi2:19` · B `jieshi1:45` · jieshi2:19 cross 第 2 位（0.7883） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范的是约定不缴社保的效力及劳动者据此解除并主张经济补偿、以及补缴后返还补偿的问题；B条列举的是迫使劳动者解除劳动合同的若干情形及相应责任。二者主题相关但规范对象不同，A未细化B的具体情形，B也未规定违反A的法律责任，且无显式引用或冲突，无法确立所给三种关系。
- A `jieshi2:19` · B `ldhtf:48` · jieshi2:19 cross 第 4 位（0.7799） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范的是社会保险费缴纳约定无效及劳动者据此解除合同并主张经济补偿、以及补缴后返还补偿的问题；B条规范的是用人单位违法解除或终止劳动合同时继续履行与赔偿金责任。二者主题不同，A未细化B的违法解除赔偿规则，B也不是对A行为规范的罚则，且无显式引用或冲突，无法确立所列关系。
- A `jieshi2:19` · B `ldhtf:46` · jieshi2:19 cross 第 5 位（0.7791） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。
- A `shbxf:60` · B `jieshi2:19` · shbxf:60 cross 第 4 位（0.7682） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条规定用人单位应当按时足额缴纳社会保险费的法定义务；B条针对用人单位与劳动者约定或劳动者承诺无需缴纳社会保险费的情形，明确该约定或承诺无效，并规定未依法缴纳时劳动者可解除劳动合同并主张经济补偿，属于对A条缴纳义务在司法认定与救济程序上的具体细化，二者不冲突。
- A `shbxf:62` · B `jieshi2:19` · shbxf:62 cross 第 5 位（0.7667） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位未申报社保费数额时按上月缴费额110%确定应缴数额的征缴处理规则；B条规定约定不缴社保无效、劳动者可据此解除并获经济补偿及补缴后返还补偿。两者主题相关但规范内容不同，B未细化A的申报数额确定程序，A也非B所违反的行为规范（B指向依法缴纳社保费义务），不构成替代、细化或罚则关系。
- A `shbxf:63` · B `jieshi2:19` · shbxf:63 cross 第 4 位（0.7412） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未按时足额缴纳社保费时征收机构的责令补缴、查询划拨、担保及强制执行措施；B条规定约定不缴社保无效及劳动者据此解除合同并主张经济补偿、补缴后返还补偿。二者主题相关但规范内容不同，B未细化A的征缴执行程序，A也未规定违反B所涉约定的法律责任，不构成替代、细化或罚则关系。
- A `shbxf:83` · B `jieshi2:19` · shbxf:83 cross 第 2 位（0.7730） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定社会保险争议的救济途径（行政复议、行政诉讼、调解仲裁、行政处理），B条规定无需缴纳社保费约定无效及劳动者据此解除合同并获经济补偿、补缴后返还补偿。两者主题相关但规范内容不同，B未细化A的救济程序，A也未规定违反B义务的罚则，不存在替代、细化或制裁关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:19", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "社会保险费缴纳约定或承诺无效", "role": "define", "paragraph": 1, "item": null, "evidence": "用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的，人民法院应当认定该约定或者承诺无效"}}`
- `{"article": "jieshi2:19", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院支持用人单位请求返还社会保险费补偿", "bearers": ["人民法院", "用人单位"], "paragraph": 2, "item": null, "evidence": "请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持", "polarity": "positive"}}`

## 《社会保险法》第二十条 · `shbxf:20`

入样依据：原 40 条抽样。

### 原文

> 第二十条 国家建立和完善新型农村社会养老保险制度。
> 新型农村社会养老保险实行个人缴费、集体补助和政府补贴相结合。

### 节点与边

- `ABOUT` `shbxf:20` → `Concept:新型农村社会养老保险制度` · `{"source_article": "shbxf:20", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「新型农村社会养老保险制度」
  - 节点 `{"label": "Concept", "name": "新型农村社会养老保险制度", "aliases": []}`
- `ABOUT` `shbxf:20` → `Concept:新型农村社会养老保险` · `{"source_article": "shbxf:20", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「新型农村社会养老保险」
  - 节点 `{"label": "Concept", "name": "新型农村社会养老保险", "aliases": []}`

### 法条对候选判定

- A `shbxf:20` · B `ldf:70` · shbxf:20 cross 第 1 位（0.7042） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条具体规定新型农村社会养老保险制度的建立及筹资方式，B条概括规定国家发展社会保险事业、建立社会保险制度。二者为不同层次、不同侧重的规定，A条并非对B条的替代，也未明确引用B条或为其增设程序、要件、标准以细化执行，不构成SUPERSEDES或ELABORATES；B条亦非对A条行为规范的罚则，不构成SANCTIONS。
- A `shbxf:20` · B `ldf:72` · shbxf:20 cross 第 2 位（0.6842） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定新型农村社会养老保险制度的建立及筹资方式，B条规定社会保险基金资金来源确定原则和用人单位、劳动者的参保缴费义务，二者主题相关但规定内容不同，不存在替代、细化或罚则关系。
- A `shbxf:20` · B `ldf:75` · shbxf:20 cross 第 3 位（0.6552） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定新型农村社会养老保险制度的建立及筹资方式，B条鼓励用人单位建立补充保险、提倡个人储蓄性保险，两者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `shbxf:20` · B `ldhtf:49` · shbxf:20 cross 第 4 位（0.6239） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定新型农村社会养老保险制度的建立及筹资方式，B条规定劳动者社会保险关系跨地区转移接续制度，二者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `shbxf:20` · B `ldf:73` · shbxf:20 cross 第 5 位（0.6237） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定新型农村社会养老保险制度的建立及筹资方式，B条规定劳动者享受社会保险待遇的情形、条件标准及支付要求。两者主题相关但规范内容不同，A未细化B的具体程序或要件，B也未规定违反A的法律责任，且不存在同一事项上新旧法不一致的替代关系。

## 《社会保险法》第三十六条 · `shbxf:36`

入样依据：原 40 条抽样。

### 原文

> 第三十六条 职工因工作原因受到事故伤害或者患职业病，且经工伤认定的，享受工伤保险待遇；其中，经劳动能力鉴定丧失劳动能力的，享受伤残待遇。
> 工伤认定和劳动能力鉴定应当简捷、方便。

### 节点与边

- `NEXT_STEP` `Procedure:工伤认定` → `Procedure:工伤保险待遇核定` · `{"condition": "未构成伤残，或因工死亡", "source_article": "shbxf:36", "source_articles": ["shbxf:36"], "paragraph": 1, "item": null}`
  - 证据「职工因工作原因受到事故伤害或者患职业病，且经工伤认定的，享受工伤保险待遇；其中，经劳动能力鉴定丧失劳动能力的，享受伤残待遇。」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": ["申请工伤认定"]}`
  - 节点 `{"label": "Procedure", "name": "工伤保险待遇核定", "aliases": ["核定工伤保险待遇"]}`
- `NEXT_STEP` `Procedure:劳动能力鉴定` → `Procedure:工伤保险待遇核定` · `{"condition": "确定伤残等级后", "source_article": "shbxf:36", "source_articles": ["shbxf:36"], "paragraph": 1, "item": null}`
  - 证据「职工因工作原因受到事故伤害或者患职业病，且经工伤认定的，享受工伤保险待遇；其中，经劳动能力鉴定丧失劳动能力的，享受伤残待遇。」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["伤残等级鉴定", "评残"]}`
  - 节点 `{"label": "Procedure", "name": "工伤保险待遇核定", "aliases": ["核定工伤保险待遇"]}`
- `ELABORATES` `shbxf:36` → `ldf:73` · `{"source_article": "shbxf:36", "reason": "《劳动法》第七十三条概括规定劳动者在因工伤残或患职业病等情形下依法享受社会保险待遇，并授权由法律法规规定条件和标准；《社会保险法》第三十六条则具体细化工伤保险待遇的享受要件，即因工作原因受到事故伤害或患职业病且经工伤认定，并在丧失劳动能力时享受伤残待遇，属于对第七十三条第三款所指条件和标准的程序性、要件性细化，二者不冲突。", "confidence": 0.86}`
- `ELABORATES` `gsbxtl:15` → `shbxf:36` · `{"source_article": "gsbxtl:15", "reason": "《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。", "confidence": 0.82}`
- `ELABORATES` `gsbxtl:21` → `shbxf:36` · `{"source_article": "gsbxtl:21", "reason": "《社会保险法》第三十六条规定经劳动能力鉴定丧失劳动能力的工伤职工享受伤残待遇，但未明确何时应当进行劳动能力鉴定；《工伤保险条例》第二十一条补充规定了启动劳动能力鉴定的具体条件（经治疗伤情相对稳定后存在残疾、影响劳动能力），细化了社会保险法第三十六条中劳动能力鉴定环节的适用要件，二者不冲突且无显式引用。", "confidence": 0.78}`
- `ELABORATES` `gsbxtl:14` → `shbxf:36` · `{"source_article": "gsbxtl:14", "reason": "《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。", "confidence": 0.85}`
- `ELABORATES` `gsbxtl:35` → `shbxf:36` · `{"source_article": "gsbxtl:35", "reason": "《社会保险法》第三十六条规定经工伤认定并丧失劳动能力的职工享受伤残待遇，属基础性权利规定；《工伤保险条例》第三十五条针对一级至四级伤残具体规定保留劳动关系、一次性伤残补助金、伤残津贴、养老保险衔接及医疗保险缴费等标准与程序，是对该伤残待遇的具体细化，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ELABORATES` `gsbxtl:23` → `shbxf:36` · `{"source_article": "gsbxtl:23", "reason": "A条规定劳动能力鉴定的申请主体（用人单位、工伤职工或其近亲属）及申请材料（工伤认定决定和工伤医疗资料），细化了B条中'经劳动能力鉴定丧失劳动能力的，享受伤残待遇'所依赖的劳动能力鉴定程序，为B条规定的伤残待遇享受条件提供了具体操作要件，且两法不同、无冲突、无显式引用。", "confidence": 0.82}`
- `SANCTIONS` `shbxf:88` → `shbxf:36` · `{"source_article": "shbxf:88", "reason": "A条（第八十八条）规定骗取社会保险待遇的，责令退回并处骗取金额二倍以上五倍以下罚款，属于对骗取社保待遇行为的法律责任；B条（第三十六条）规定职工经工伤认定后享受工伤保险待遇，确立了享受待遇的法定条件，骗取待遇即违反该待遇享受规范。罚则指向行为规范，方向为A->B。", "confidence": 0.82}`
- `ABOUT` `shbxf:36` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `ABOUT` `shbxf:36` → `Concept:伤残待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受伤残待遇」
  - 节点 `{"label": "Concept", "name": "伤残待遇", "aliases": []}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工因工作遭受事故伤害` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工因工作原因受到事故伤害」
  - 节点 `{"label": "Situation", "name": "职工因工作遭受事故伤害", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者患职业病` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「患职业病」
  - 节点 `{"label": "Situation", "name": "劳动者患职业病", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者经工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「经工伤认定」
  - 节点 `{"label": "Situation", "name": "劳动者经工伤认定", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者经劳动能力鉴定丧失劳动能力` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「经劳动能力鉴定丧失劳动能力」
  - 节点 `{"label": "Situation", "name": "劳动者经劳动能力鉴定丧失劳动能力", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:36` → `Consequence:工伤保险基金支付工伤保险待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「享受工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付工伤保险待遇", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:36` → `Consequence:工伤保险基金向劳动者支付伤残待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「享受伤残待遇」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金向劳动者支付伤残待遇", "aliases": [], "bearers": ["工伤保险基金"]}`
- `GOVERNS` `shbxf:36` → `Procedure:工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经工伤认定」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": ["申请工伤认定"]}`
- `GOVERNS` `shbxf:36` → `Procedure:劳动能力鉴定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经劳动能力鉴定」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["伤残等级鉴定", "评残"]}`

### 法条对候选判定

- A `ldf:62` · B `shbxf:36` · ldf:62 cross 第 5 位（0.6225） · `NONE` `A->B` · 置信度 0.98 · `model_none`。《劳动法》第六十二条规定女职工生育产假的最低天数，属于女职工特殊保护；《社会保险法》第三十六条规定工伤认定后享受工伤保险待遇及劳动能力鉴定的程序要求，属于工伤保险待遇。两者主题不同，不存在替代、细化或罚则关系，也无显式引用或冲突。
- A `ldf:66` · B `shbxf:36` · ldf:66 cross 第 5 位（0.6534） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条是发展职业培训事业的一般性国家职责条款，B条规定工伤认定后享受工伤保险待遇及鉴定程序要求，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `ldf:69` · B `shbxf:36` · ldf:69 cross 第 5 位（0.6937） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定职业分类、职业技能标准及职业资格证书制度与考核鉴定机构；B条规定工伤认定后享受工伤保险待遇及劳动能力鉴定程序。两者主题分别为职业培训与工伤保险，无显式引用、无程序或要件细化关系，也不存在违反行为规范的法律责任或替代关系。
- A `ldf:73` · B `shbxf:36` · ldf:73 cross 第 1 位（0.8040） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。《劳动法》第七十三条概括规定劳动者在因工伤残或患职业病等情形下依法享受社会保险待遇，并授权由法律法规规定条件和标准；《社会保险法》第三十六条则具体细化工伤保险待遇的享受要件，即因工作原因受到事故伤害或患职业病且经工伤认定，并在丧失劳动能力时享受伤残待遇，属于对第七十三条第三款所指条件和标准的程序性、要件性细化，二者不冲突。
- A `shbxf:36` · B `gsbxtl:15` · shbxf:36 cross 第 1 位（0.8589）、gsbxtl:15 cross 第 1 位（0.8589） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。
- A `shbxf:36` · B `gsbxtl:21` · shbxf:36 cross 第 2 位（0.8466）、gsbxtl:21 cross 第 1 位（0.8466） · `ELABORATES` `B->A` · 置信度 0.78 · `accepted`。《社会保险法》第三十六条规定经劳动能力鉴定丧失劳动能力的工伤职工享受伤残待遇，但未明确何时应当进行劳动能力鉴定；《工伤保险条例》第二十一条补充规定了启动劳动能力鉴定的具体条件（经治疗伤情相对稳定后存在残疾、影响劳动能力），细化了社会保险法第三十六条中劳动能力鉴定环节的适用要件，二者不冲突且无显式引用。
- A `shbxf:36` · B `gsbxtl:14` · shbxf:36 cross 第 3 位（0.8369）、gsbxtl:14 cross 第 1 位（0.8369） · `ELABORATES` `B->A` · 置信度 0.85 · `accepted`。《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。
- A `shbxf:36` · B `gsbxtl:45` · shbxf:36 cross 第 4 位（0.8340）、gsbxtl:45 cross 第 1 位（0.8340） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工享受工伤保险待遇及伤残待遇的一般条件，并要求工伤认定和劳动能力鉴定简捷方便；B条规定职工再次发生工伤时按新认定的伤残等级享受伤残津贴。两者主题相关但规范对象不同：A为待遇享受的一般性前提与程序要求，B为再次工伤情形下伤残津贴的具体计算依据，B未细化或执行A的具体程序、要件或标准，A也未规定违反B的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `shbxf:36` · B `gsbxtl:35` · shbxf:36 cross 第 5 位（0.8321）、gsbxtl:35 cross 第 2 位（0.8321） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十六条规定经工伤认定并丧失劳动能力的职工享受伤残待遇，属基础性权利规定；《工伤保险条例》第三十五条针对一级至四级伤残具体规定保留劳动关系、一次性伤残补助金、伤残津贴、养老保险衔接及医疗保险缴费等标准与程序，是对该伤残待遇的具体细化，二者不冲突且无显式引用。
- A `gsbxtl:1` · B `shbxf:36` · gsbxtl:1 cross 第 1 位（0.8037） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条是《工伤保险条例》的立法目的条款，仅宣示保障工伤职工救治补偿、促进预防康复、分散用人单位风险等宗旨；B条规定工伤认定后享受待遇及鉴定程序应简捷方便。二者主题相关但无显式引用，且A为原则性目的宣示，未设定具体义务或行为规范，B也未细化或执行A的具体内容，不构成替代、细化或罚则关系。
- A `gsbxtl:4` · B `shbxf:36` · gsbxtl:4 cross 第 3 位（0.7516） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定工伤认定后享受待遇及认定鉴定应简捷方便。两者主题相关但无显式引用，且不构成程序细化、要件补充或罚则关系，无法确立连边。
- A `gsbxtl:6` · B `shbxf:36` · gsbxtl:6 cross 第 3 位（0.7273） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定制定工伤保险政策标准时应征求工会和用人单位代表意见，属于程序性要求；B条规定工伤认定后享受待遇及鉴定应简捷方便，属于待遇享受条件和程序原则。两者主题不同，无显式引用，不冲突，也不构成细化或罚则关系。
- A `gsbxtl:16` · B `shbxf:36` · gsbxtl:16 cross 第 2 位（0.8079） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除情形；B条规定经工伤认定后享受工伤保险待遇及劳动能力鉴定程序要求。两者主题相关但规范内容不同，A未细化B的待遇或鉴定程序，B也未规定违反A排除情形的法律后果，不存在替代、细化或罚则关系。
- A `gsbxtl:17` · B `shbxf:36` · gsbxtl:17 cross 第 1 位（0.8182） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请的主体、时限及逾期费用负担，B条规定经工伤认定后享受待遇及认定鉴定应简捷方便；两者主题相关但无显式引用，且A未细化B的程序要件或标准，B也未规定违反A义务的法律责任，不构成ELABORATES或SANCTIONS，亦无替代关系。
- A `gsbxtl:18` · B `shbxf:36` · gsbxtl:18 cross 第 1 位（0.7754） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请的材料与补正受理程序，B条规定经工伤认定后享受待遇及认定应简捷方便，二者主题相关但无显式引用，且A未细化B的待遇条件或简捷要求，B也未规定违反A材料义务的罚则，不构成替代、细化或制裁关系。
- A `gsbxtl:19` · B `shbxf:36` · gsbxtl:19 cross 第 1 位（0.7913） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定中的调查核实与举证责任分配，B条规定工伤认定及劳动能力鉴定后的待遇享受与程序便捷要求。两者主题相关但规范内容不同，无显式引用，且不构成一方对另一方的程序细化或执行关系，也不存在替代或罚则关系。
- A `gsbxtl:20` · B `shbxf:36` · gsbxtl:20 cross 第 1 位（0.7675） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定决定的作出时限、时限中止及回避程序；B条规定享受工伤保险待遇的条件及工伤认定、劳动能力鉴定应简捷方便。二者主题相关但无显式引用，且不冲突，B条未增添A条时限或回避的具体内容，A条亦非B条待遇条件的罚则或替代条文，无法确立所给三类关系。
- A `gsbxtl:22` · B `shbxf:36` · gsbxtl:22 cross 第 1 位（0.7493） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条界定劳动能力鉴定的定义、伤残等级与生活自理障碍等级划分及标准制定主体；B条规定工伤认定后享受待遇、经劳动能力鉴定丧失劳动能力享受伤残待遇，并要求鉴定简捷方便。二者主题相关但无显式引用，且不构成细化执行关系：A未增添B的程序或要件，B亦未细化A的等级标准，属平行规定，无法确立连边。
- A `gsbxtl:23` · B `shbxf:36` · gsbxtl:23 cross 第 1 位（0.7986） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条规定劳动能力鉴定的申请主体（用人单位、工伤职工或其近亲属）及申请材料（工伤认定决定和工伤医疗资料），细化了B条中'经劳动能力鉴定丧失劳动能力的，享受伤残待遇'所依赖的劳动能力鉴定程序，为B条规定的伤残待遇享受条件提供了具体操作要件，且两法不同、无冲突、无显式引用。
- A `gsbxtl:24` · B `shbxf:36` · gsbxtl:24 cross 第 2 位（0.6764） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动能力鉴定委员会的组成及专家库条件，B条规定工伤认定与劳动能力鉴定后享受待遇及程序应简捷方便。两者主题相关但无显式引用，且A未细化或执行B的待遇或程序要求，B也未规定违反A的法律责任，不构成替代、细化或罚则关系。
- A `gsbxtl:25` · B `shbxf:36` · gsbxtl:25 cross 第 1 位（0.7304） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动能力鉴定的专家组组成、鉴定结论作出及期限等程序；B条仅原则性规定经劳动能力鉴定丧失劳动能力者享受伤残待遇，并要求鉴定简捷方便。二者无显式引用，内容不冲突，A条并非对B条的程序细化或执行，B条也未规定违反A条的法律责任，故不能确立所给关系。
- A `gsbxtl:26` · B `shbxf:36` · gsbxtl:26 cross 第 1 位（0.7251） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定对市级劳动能力鉴定结论不服的再次鉴定申请程序及省级结论的终局性；B条规定享受工伤保险待遇及伤残待遇的条件，并要求工伤认定和劳动能力鉴定简捷方便。两者主题相关但规范内容不同，A未细化或执行B的具体要件，B也未规定违反A的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `gsbxtl:27` · B `shbxf:36` · gsbxtl:27 cross 第 2 位（0.6615） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动能力鉴定工作的客观公正原则及回避制度，B条规定工伤认定和劳动能力鉴定应简捷方便，二者均为劳动能力鉴定的原则性要求，主题相近但互不冲突、无程序或要件的细化关系，也不构成替代或罚则。
- A `gsbxtl:28` · B `shbxf:36` · gsbxtl:28 cross 第 1 位（0.7547） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动能力复查鉴定的申请条件（结论作出1年后、伤残情况变化），B条规定工伤认定和劳动能力鉴定后享受待遇及鉴定应简捷方便。两者主题相关但无显式引用，且不构成程序细化或执行关系：A的复查鉴定程序并非对B待遇享受条件或简捷方便要求的细化，B也未规定复查鉴定的具体程序。无替代或罚则关系。
- A `gsbxtl:29` · B `shbxf:36` · gsbxtl:29 cross 第 2 位（0.6633） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款；B条规定工伤职工享受待遇的条件及工伤认定和劳动能力鉴定应简捷方便。两者主题相关但无显式引用，A未细化B的程序要件，B也未细化A的期限规则，且不存在替代或罚则关系。
- A `gsbxtl:30` · B `shbxf:36` · gsbxtl:30 cross 第 3 位（0.8232） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条具体规定工伤医疗待遇的享受条件、就医机构、费用支付范围及非工伤疾病处理等；B条规定享受工伤保险待遇及伤残待遇的前提（工伤认定、劳动能力鉴定）并要求认定鉴定简捷方便。二者主题相关但规范内容不同，B条并非对A条的细化或执行，A条也未规定违反B条的法律责任，且无显式引用或冲突，不能确立所给三种关系。
- A `gsbxtl:32` · B `shbxf:36` · gsbxtl:32 cross 第 3 位（0.7676） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工经劳动能力鉴定委员会确认后可配置辅助器具并由基金支付费用，属于工伤保险待遇中的辅助器具配置规则；B条规定享受工伤保险待遇及伤残待遇的一般条件，并原则性要求工伤认定和劳动能力鉴定简捷方便。两条虽同属工伤保险待遇主题，但A未细化B的待遇享受条件或鉴定程序，B也未规定辅助器具配置的具体内容，二者不构成细化或执行关系；A亦非对违反B行为规范的罚则，故无法确立所列关系。
- A `gsbxtl:33` · B `shbxf:36` · gsbxtl:33 cross 第 2 位（0.7983） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停工留薪期待遇、期限及护理责任，B条规定享受工伤保险待遇及伤残待遇的前提条件，二者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也无罚则或替代关系。
- A `gsbxtl:34` · B `shbxf:36` · gsbxtl:34 cross 第 3 位（0.7643） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定生活护理费的支付条件与标准，B条规定工伤认定及劳动能力鉴定后享受待遇的一般原则。二者主题相关但无显式引用，且不冲突；A未细化B的程序或要件，B也未规定违反A的法律责任，不构成ELABORATES或SANCTIONS。
- A `gsbxtl:36` · B `shbxf:36` · gsbxtl:36 cross 第 2 位（0.8273） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残的具体待遇标准与支付安排，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同事项的并列规定，无程序细化、替代或罚则关系。
- A `gsbxtl:37` · B `shbxf:36` · gsbxtl:37 cross 第 2 位（0.7982） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定七级至十级伤残的具体待遇标准与支付主体，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同层级的一般与具体规定，但B条未明示引用A条，且A条并非对B条的程序、要件或标准的细化执行，亦不构成替代或罚则关系。
- A `gsbxtl:38` · B `shbxf:36` · gsbxtl:38 cross 第 1 位（0.8231） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对工伤复发确认需治疗时享受第30、32、33条待遇，B条规定工伤认定后享受工伤保险待遇及劳动能力鉴定后享受伤残待遇，二者主题相关但无显式引用、不冲突，且A未细化或执行B的具体程序要件，B亦非A的罚则，无法确立所列关系。
- A `gsbxtl:41` · B `shbxf:36` · gsbxtl:41 cross 第 5 位（0.7441） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定因工外出事故或抢险救灾中下落不明时的工资发放、供养亲属抚恤金及宣告死亡后的处理；B条规定工伤认定后享受工伤保险待遇及劳动能力鉴定丧失劳动能力后享受伤残待遇。两者主题相关但规范对象不同，A未细化或执行B，B也未替代A，且无罚则指向行为规范，无法确立所列关系。
- A `gsbxtl:42` · B `shbxf:36` · gsbxtl:42 cross 第 2 位（0.8288） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停止享受工伤保险待遇的情形，B条规定享受工伤保险待遇及伤残待遇的条件，二者主题相关但无显式引用，且A的停止情形与B的享受条件并不冲突，A也未增添程序、要件或标准以细化B，不构成ELABORATES；A亦非对违反B行为规范的罚则或赔偿，不构成SANCTIONS；无替代关系。
- A `gsbxtl:43` · B `shbxf:36` · gsbxtl:43 cross 第 4 位（0.7389） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范用人单位主体变动、承包经营、借调、破产等情形下工伤保险责任的承担主体及变更登记、费用拨付，B条规定享受工伤保险待遇及伤残待遇的条件并要求认定鉴定简捷方便。二者主题相关但内容不重叠、不冲突，A未细化B的待遇条件或程序，B也未规定违反A责任承担规则的法律后果，无法确立任一关系。
- A `gsbxtl:44` · B `shbxf:36` · gsbxtl:44 cross 第 3 位（0.7253） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定职工被派遣出境工作时的工伤保险关系处理（参加当地保险则国内关系中止，不能参加则国内关系不中止）；B条规定享受工伤保险待遇及伤残待遇的条件，并要求工伤认定和劳动能力鉴定简捷方便。两条主题不同，无显式引用，内容不冲突，也不构成一方对另一方的程序细化或违反义务的罚则，无法确立连边。
- A `gsbxtl:46` · B `shbxf:36` · gsbxtl:46 cross 第 4 位（0.7561） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定经办机构承办工伤保险事务的具体职责，B条规定职工享受工伤保险待遇的实体条件及认定鉴定应简捷方便；两者主题相关但无显式引用，且不构成一方细化或执行另一方，也不存在罚则与行为规范的关系。
- A `gsbxtl:50` · B `shbxf:36` · gsbxtl:50 cross 第 1 位（0.7295） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求社保部门与经办机构定期听取意见，属监督管理程序；B条规定工伤认定后享受待遇及鉴定应简捷方便，属待遇资格与程序原则。两者主题不同，无显式引用，不构成细化、替代或罚则关系。
- A `gsbxtl:55` · B `shbxf:36` · gsbxtl:55 cross 第 4 位（0.7326） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定对工伤认定、缴费费率、服务协议、待遇核定等不服可申请行政复议或提起行政诉讼，属于救济程序；B条规定工伤认定后享受待遇及认定鉴定应简捷方便，属于实体权利与原则。二者主题相关但无显式引用，且不构成程序细化或罚则关系，无法确立连边。
- A `gsbxtl:57` · B `shbxf:36` · gsbxtl:57 cross 第 4 位（0.7799） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定社保行政部门工作人员违法履职的处分与刑事责任，B条规定工伤认定后享受待遇及认定鉴定应简捷方便，二者主题不同，A并非对B行为规范的罚则，B也未细化A，无法确立所列关系。
- A `gsbxtl:58` · B `shbxf:36` · gsbxtl:58 cross 第 4 位（0.7709） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定经办机构未按规定保存记录、不按规定核定待遇、收受财物等行为的法律责任；B条规定职工享受工伤保险待遇的实体条件及工伤认定、劳动能力鉴定应简捷方便。B条并非A条罚则所指向的具体行为规范，二者不构成罚则与行为规范的关系，也不存在替代或细化关系。
- A `gsbxtl:61` · B `shbxf:36` · gsbxtl:61 cross 第 1 位（0.7425） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动能力鉴定组织或个人提供虚假鉴定意见、虚假诊断证明、收受财物等行为的行政罚款和刑事责任；B条规定工伤认定及劳动能力鉴定后享受待遇的条件和程序要求。A的罚则并非针对B所设的待遇享受条件或程序义务，二者不构成罚则与行为规范的对应关系，也不存在替代或细化关系。
- A `gsbxtl:65` · B `shbxf:36` · gsbxtl:65 cross 第 3 位（0.7909） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定公务员及参照公务员法管理人员的工伤费用由所在单位支付，属于特定人员范围的费用负担安排；B条规定职工经工伤认定后享受工伤保险待遇的一般条件。两者适用对象和规范内容不同，A并非对B的替代、细化或罚则，无法确立所给关系。
- A `gsbxtl:66` · B `shbxf:36` · gsbxtl:66 cross 第 2 位（0.7640） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定无照单位、童工情形下的一次性赔偿及争议处理，B条规定工伤认定后享受待遇及鉴定程序应简捷方便；两者主题相关但无显式引用，且不构成一方细化或执行另一方，也无罚则指向行为规范的关系。
- A `gsbxtl:67` · B `shbxf:36` · gsbxtl:67 cross 第 1 位（0.7348） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是《工伤保险条例》的施行时间及施行前未完成工伤认定案件适用新条例的过渡规定；B条规定工伤认定后享受待遇及鉴定程序应简捷方便。两者主题不同，无显式引用，也不存在细化、替代或罚则关系。
- A `shbxf:88` · B `shbxf:36` · shbxf:88 模型候选：该条规定享受工伤保险待遇须经工伤认定、丧失劳动能力须经劳动能力鉴定，骗取待遇违反该法定条件 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。A条（第八十八条）规定骗取社会保险待遇的，责令退回并处骗取金额二倍以上五倍以下罚款，属于对骗取社保待遇行为的法律责任；B条（第三十六条）规定职工经工伤认定后享受工伤保险待遇，确立了享受待遇的法定条件，骗取待遇即违反该待遇享受规范。罚则指向行为规范，方向为A->B。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:36", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "工伤认定", "role": "define", "paragraph": 1, "item": null, "evidence": "经工伤认定"}}`

## 《社会保险法》第四十四条 · `shbxf:44`

入样依据：原 40 条抽样。

### 原文

> 第四十四条 职工应当参加失业保险，由用人单位和职工按照国家规定共同缴纳失业保险费。

### 节点与边

- `ELABORATES` `shbxf:44` → `ldf:72` · `{"source_article": "shbxf:44", "reason": "《社会保险法》第四十四条针对失业保险这一具体险种，明确职工参加失业保险及用人单位与职工共同缴费的义务，细化了《劳动法》第七十二条关于按保险类型确定资金来源、用人单位和劳动者依法参加社会保险并缴费的一般性规定，属于具体险种对一般社保义务的细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `shbxf:44` → `Concept:失业保险` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「失业保险」
  - 节点 `{"label": "Concept", "name": "失业保险", "aliases": []}`
- `APPLIES_WHEN` `shbxf:44` → `Situation:职工参加失业保险` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工应当参加失业保险」
  - 节点 `{"label": "Situation", "name": "职工参加失业保险", "aliases": [], "actors": ["劳动者"]}`

### 法条对候选判定

- A `shbxf:44` · B `ldf:72` · shbxf:44 cross 第 1 位（0.7756） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《社会保险法》第四十四条针对失业保险这一具体险种，明确职工参加失业保险及用人单位与职工共同缴费的义务，细化了《劳动法》第七十二条关于按保险类型确定资金来源、用人单位和劳动者依法参加社会保险并缴费的一般性规定，属于具体险种对一般社保义务的细化，二者不冲突。
- A `shbxf:44` · B `gsbxtl:10` · shbxf:44 cross 第 2 位（0.7534） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定职工与用人单位共同缴纳失业保险费，B条规定用人单位缴纳工伤保险费且职工个人不缴纳。二者分属失业保险与工伤保险两个不同险种，义务主体和缴费规则不同，不存在替代、细化或罚则关系。
- A `shbxf:44` · B `gsbxtl:62` · shbxf:44 cross 第 3 位（0.7422） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定职工参加失业保险及缴费义务，B条规定用人单位未参加工伤保险的法律责任与后果，二者分属不同险种，B并非对A所设行为规范的罚则，也不构成对A的细化或替代。
- A `shbxf:44` · B `gsbxtl:4` · shbxf:44 cross 第 4 位（0.7422）、gsbxtl:4 cross 第 4 位（0.7422） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定失业保险的参保与缴费义务，B条规定工伤保险的公示、安全生产遵守及工伤救治义务，二者分属不同险种和不同事项，无显式引用、无冲突，也不构成程序细化或罚则，无法确立连边。
- A `shbxf:44` · B `gsbxtl:2` · shbxf:44 cross 第 5 位（0.7346） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定职工参加失业保险并共同缴费，B条规定用人单位参加工伤保险并缴费及职工享受工伤保险待遇。二者分属不同险种（失业保险与工伤保险），规范对象和义务内容不同，不存在替代、细化或罚则关系，且无显式引用或冲突。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:44", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "用人单位与职工共同缴纳失业保险费", "bearers": ["用人单位", "劳动者"], "paragraph": 1, "item": null, "evidence": "由用人单位和职工按照国家规定共同缴纳失业保险费"}}`

## 《社会保险法》第五十五条 · `shbxf:55`

入样依据：原 40 条抽样。

### 原文

> 第五十五条 生育医疗费用包括下列各项：
> （一）生育的医疗费用；
> （二）计划生育的医疗费用；
> （三）法律、法规规定的其他项目费用。

### 节点与边

- `ABOUT` `shbxf:55` → `Concept:生育医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「生育医疗费用包括下列各项」
  - 节点 `{"label": "Concept", "name": "生育医疗费用", "aliases": ["生育的医疗费用"]}`
- `ABOUT` `shbxf:55` → `Concept:生育医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「生育的医疗费用」
  - 节点 `{"label": "Concept", "name": "生育医疗费用", "aliases": ["生育的医疗费用"]}`
- `ABOUT` `shbxf:55` → `Concept:计划生育的医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「计划生育的医疗费用」
  - 节点 `{"label": "Concept", "name": "计划生育的医疗费用", "aliases": []}`

### 法条对候选判定

- A `shbxf:55` · B `gsbxtl:30` · shbxf:55 cross 第 1 位（0.6114） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条界定生育医疗费用的范围，B条规定工伤医疗待遇及基金支付规则，二者分属生育保险与工伤保险不同事项，无显式引用、无程序或要件上的细化关系，亦无罚则与行为规范的对应，无法确立连边。
- A `shbxf:55` · B `gsbxtl:3` · shbxf:55 cross 第 2 位（0.6071） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条列举生育医疗费用的具体项目，B条规定工伤保险费征缴参照社保费征缴规定执行，二者主题不同、无引用或冲突，不存在替代、细化或罚则关系。
- A `shbxf:55` · B `gsbxtl:65` · shbxf:55 cross 第 3 位（0.6071） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定生育医疗费用的具体项目，B条规定公务员等工作人员工伤费用的支付主体和办法制定权限，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `shbxf:55` · B `gsbxtl:31` · shbxf:55 cross 第 4 位（0.6013） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条界定生育医疗费用的范围，B条规定工伤认定后行政复议、行政诉讼期间不停止支付工伤医疗费用，二者分属生育保险与工伤保险的不同事项，无引用、替代、细化或罚则关系。
- A `shbxf:55` · B `gsbxtl:34` · shbxf:55 cross 第 5 位（0.5977） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定生育医疗费用的范围，B条规定工伤职工生活护理费的支付条件与标准，二者分属生育保险与工伤保险的不同待遇项目，主题不同且无引用或冲突，无法构成替代、细化或罚则关系。

## 《社会保险法》第九十条 · `shbxf:90`

入样依据：原 40 条抽样。

### 原文

> 第九十条 社会保险费征收机构擅自更改社会保险费缴费基数、费率，导致少收或者多收社会保险费的，由有关行政部门责令其追缴应当缴纳的社会保险费或者退还不应当缴纳的社会保险费；对直接负责的主管人员和其他直接责任人员依法给予处分。

### 节点与边

- `SANCTIONS` `shbxf:90` → `shbxf:61` · `{"source_article": "shbxf:90", "reason": "第九十条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收社会保险费的行为，规定责令追缴或退还及对责任人员处分的法律后果；第六十一条规定征收机构应依法按时足额征收并定期告知的义务，第九十条正是对违反该征收义务行为的罚则。", "confidence": 0.9}`
- `SANCTIONS` `shbxf:90` → `shbxf:60` · `{"source_article": "shbxf:90", "reason": "第九十条针对社会保险费征收机构擅自更改缴费基数、费率的行为规定行政责任（追缴/退还及处分），该行为直接违反第六十条确立的按时足额征缴、不得擅自变更缴费义务的规范，属于对违反征缴义务的罚则。", "confidence": 0.82}`
- `ABOUT` `shbxf:90` → `Concept:社会保险费缴费基数` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「社会保险费缴费基数」
  - 节点 `{"label": "Concept", "name": "社会保险费缴费基数", "aliases": []}`
- `ABOUT` `shbxf:90` → `Concept:社会保险费费率` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「费率」
  - 节点 `{"label": "Concept", "name": "社会保险费费率", "aliases": []}`
- `APPLIES_WHEN` `shbxf:90` → `Situation:社会保险费征收机构擅自更改缴费基数或费率` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "actors": ["社会保险费征收机构"]}`
  - 证据「社会保险费征收机构擅自更改社会保险费缴费基数、费率」
  - 节点 `{"label": "Situation", "name": "社会保险费征收机构擅自更改缴费基数或费率", "aliases": [], "actors": ["社会保险费征收机构"]}`

### 法条对候选判定

- A `shbxf:90` · B `ldf:100` · ldf:100 liability 第 7 位（0.7622）、shbxf:90 cross 第 1 位（0.7622） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的情形，罚则为责令追缴或退还并对责任人员处分；B条规制用人单位无故不缴纳社会保险费的情形，罚则为责令限期缴纳及逾期加收滞纳金。两条行为主体、违法行为和法律责任均不同，不存在罚则指向另一条行为规范的关系，也不构成替代或细化。
- A `shbxf:90` · B `shbxf:86` · shbxf:86 liability 第 8 位（0.7862）、shbxf:90 liability 第 3 位（0.7862） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率的行为并规定追缴/退还及处分；B条规制用人单位未按时足额缴费并规定滞纳金和罚款。两条行为主体与义务内容不同，A并非B的法律责任罚则，B也非A的罚则，且无替代或细化关系。
- A `shbxf:87` · B `shbxf:90` · shbxf:87 liability 第 8 位（0.7377） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十七条针对骗取社会保险基金支出的欺诈行为设定罚则，第九十条针对征收机构擅自更改缴费基数、费率导致少收或多收的行为设定追缴、退还及处分责任；两者规范对象与行为类型不同，不存在罚则指向另一条行为规范的关系，也不构成替代或细化。
- A `shbxf:88` · B `shbxf:90` · shbxf:88 liability 第 5 位（0.7342） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制骗取社会保险待遇的欺诈行为并设定退回、罚款责任；B条规制征收机构擅自更改缴费基数、费率的行为并设定追缴、退还及处分责任。两条为不同主体、不同违法行为的独立罚则，不存在一条为另一条行为规范设定罚则的指向关系，也无替代或细化关系。
- A `shbxf:90` · B `shbxf:89` · shbxf:89 liability 第 4 位（0.8196）、shbxf:90 liability 第 1 位（0.8196） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收费用的追缴、退还及处分责任；B条针对社会保险经办机构及其工作人员未履行职责、未存入财政专户、克扣待遇、丢失篡改记录等行为的责令改正、赔偿及处分责任。两条均为同一法规中的法律责任条款，规制主体和行为类型不同，不存在罚则指向另一条行为规范的制裁关系，也不构成替代或细化关系。
- A `shbxf:90` · B `gsbxtl:57` · shbxf:90 cross 第 2 位（0.7336） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴/退还及处分责任；B规定社会保险行政部门工作人员在工伤认定中的违法情形及处分/刑事责任。两者主体、行为领域和规范内容均不同，不存在替代、细化或罚则指向行为规范的关系。
- A `shbxf:90` · B `gsbxtl:58` · shbxf:90 cross 第 3 位（0.7312） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率的行为并规定追缴/退还及处分；B条规制经办机构未保存记录、不按规定核定待遇、收受财物等行为并规定责令改正、处分、刑事责任及赔偿责任。两者行为主体与行为类型不同，B并非对A所定义务的罚则，A亦非B的行为规范，且无显式引用或替代关系。
- A `shbxf:90` · B `gsbxtl:63` · shbxf:90 cross 第 4 位（0.7201） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；B规定用人单位拒不协助事故调查核实的责令改正与罚款。两者行为主体、义务内容和法律责任均不同，不存在替代、细化或罚则指向行为规范的关系。
- A `shbxf:90` · B `gsbxtl:60` · shbxf:90 cross 第 5 位（0.7198） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；B规定骗取工伤保险待遇或基金支出的退还、罚款及刑事责任。两者行为主体与违法行为不同，不存在罚则指向对方行为规范的关系，也无替代或细化关系。
- A `shbxf:90` · B `shbxf:62` · shbxf:90 liability 第 2 位（0.8037） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第九十条针对征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；第六十二条针对用人单位未申报时按上月缴费额110%确定应缴数额及补办结算。两者行为主体与规范内容不同，第九十条并非对第六十二条行为规范的法律责任规定，也不构成替代或细化关系。
- A `shbxf:90` · B `shbxf:91` · shbxf:90 liability 第 4 位（0.7823）、shbxf:91 liability 第 5 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第九十条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的行为及后果；第九十一条规制隐匿、转移、侵占、挪用社会保险基金或违规投资运营的行为及后果。两条均为同一法规中的法律责任条款，各自对应不同的行为规范，彼此之间不存在罚则指向行为规范的关系，也不构成替代或细化关系。
- A `shbxf:90` · B `shbxf:84` · shbxf:90 liability 第 5 位（0.7816） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的责任，B条规制用人单位不办理社会保险登记的责任，二者行为主体与义务内容均不同，不存在罚则指向行为规范的关系，也无替代或细化关系。
- A `shbxf:90` · B `shbxf:59` · shbxf:90 liability 第 6 位（0.7705） · `SANCTIONS` `A->B` · 置信度 0.55 · `low_confidence`。第九十条针对社会保险费征收机构擅自更改缴费基数、费率的行为规定了追缴、退还及处分等法律责任，而第五十九条第二款确立社会保险费统一征收的制度框架，擅自更改缴费基数、费率属于违反统一征收职责的行为，罚则指向该行为规范。
- A `shbxf:90` · B `shbxf:61` · shbxf:90 liability 第 7 位（0.7703）、shbxf:90 模型候选：该条规定社会保险费征收机构应当依法按时足额征收社会保险费，擅自更改缴费基数、费率导致少收或多收即违反该征收义务。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收社会保险费的行为，规定责令追缴或退还及对责任人员处分的法律后果；第六十一条规定征收机构应依法按时足额征收并定期告知的义务，第九十条正是对违反该征收义务行为的罚则。
- A `shbxf:90` · B `shbxf:63` · shbxf:90 liability 第 8 位（0.7693） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的责任，B条规定用人单位未按时足额缴费的征缴措施；两者行为主体与规范事项不同，A并非对B行为规范的罚则，B也未细化A，且无替代关系。
- A `shbxf:90` · B `shbxf:60` · shbxf:90 模型候选：该条规定用人单位应按时足额缴纳、职工缴费由用人单位代扣代缴，缴费基数和费率是依法确定征收数额的基础，擅自更改导致少收多收违反依法征收要求。 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十条针对社会保险费征收机构擅自更改缴费基数、费率的行为规定行政责任（追缴/退还及处分），该行为直接违反第六十条确立的按时足额征缴、不得擅自变更缴费义务的规范，属于对违反征缴义务的罚则。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:90", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "有关行政部门责令征收机构追缴应缴社会保险费", "bearers": ["社会保险费征收机构"], "paragraph": 1, "item": null, "evidence": "由有关行政部门责令其追缴应当缴纳的社会保险费", "polarity": "positive"}}`
- `{"article": "shbxf:90", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "有关行政部门责令征收机构退还多收社会保险费", "bearers": ["社会保险费征收机构"], "paragraph": 1, "item": null, "evidence": "退还不应当缴纳的社会保险费", "polarity": "positive"}}`
- `{"article": "shbxf:90", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "对直接负责主管人员和其他直接责任人员给予处分", "bearers": ["其他"], "paragraph": 1, "item": null, "evidence": "对直接负责的主管人员和其他直接责任人员依法给予处分", "polarity": "positive"}}`

## 《工伤保险条例》第四条 · `gsbxtl:4`

入样依据：原 40 条抽样。

### 原文

> 第四条 用人单位应当将参加工伤保险的有关情况在本单位内公示。
> 用人单位和职工应当遵守有关安全生产和职业病防治的法律法规，执行安全卫生规程和标准，预防工伤事故发生，避免和减少职业病危害。
> 职工发生工伤时，用人单位应当采取措施使工伤职工得到及时救治。

### 节点与边

- `ABOUT` `gsbxtl:4` → `Concept:工伤保险` · `{"source_article": "gsbxtl:4", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「参加工伤保险」
  - 节点 `{"label": "Concept", "name": "工伤保险", "aliases": []}`
- `ABOUT` `gsbxtl:4` → `Concept:安全生产` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「安全生产」
  - 节点 `{"label": "Concept", "name": "安全生产", "aliases": []}`
- `ABOUT` `gsbxtl:4` → `Concept:职业病防治` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「职业病防治」
  - 节点 `{"label": "Concept", "name": "职业病防治", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:用人单位将参加工伤保险情况公示` · `{"source_article": "gsbxtl:4", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位应当将参加工伤保险的有关情况在本单位内公示」
  - 节点 `{"label": "Situation", "name": "用人单位将参加工伤保险情况公示", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:用人单位和职工遵守安全生产法律法规` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位和职工应当遵守有关安全生产和职业病防治的法律法规」
  - 节点 `{"label": "Situation", "name": "用人单位和职工遵守安全生产法律法规", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:用人单位和职工执行安全卫生规程和标准` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「执行安全卫生规程和标准」
  - 节点 `{"label": "Situation", "name": "用人单位和职工执行安全卫生规程和标准", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:职工发生工伤` · `{"source_article": "gsbxtl:4", "paragraph": 3, "item": null, "actors": ["劳动者"]}`
  - 证据「职工发生工伤时」
  - 节点 `{"label": "Situation", "name": "职工发生工伤", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:4` → `Consequence:用人单位采取措施使工伤职工得到及时救治` · `{"source_article": "gsbxtl:4", "paragraph": 3, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位应当采取措施使工伤职工得到及时救治」
  - 节点 `{"label": "Consequence", "name": "用人单位采取措施使工伤职工得到及时救治", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldf:52` · B `gsbxtl:4` · ldf:52 cross 第 4 位（0.7034） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条要求用人单位建立劳动安全卫生制度、执行规程标准并进行教育；B条第2款要求用人单位和职工遵守安全生产和职业病防治法律法规、执行安全卫生规程标准。两者主题相似且内容平行，B条并未在A条基础上增添具体程序、要件或标准，也无显式引用或冲突，不构成细化或替代；B条其他款涉及工伤保险公示和工伤救治，与A条义务不同，亦无罚则指向A条行为规范。
- A `ldf:54` · B `gsbxtl:4` · ldf:54 cross 第 3 位（0.7148） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位提供劳动安全卫生条件和防护用品、定期健康检查的义务；B条涉及工伤保险情况公示、遵守安全生产法规预防工伤及工伤救治措施。两者主题相关但规定不同事项，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:57` · B `gsbxtl:4` · ldf:57 cross 第 4 位（0.7169） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定国家建立伤亡事故和职业病统计报告和处理制度，并规定行政部门和用人单位的统计、报告、处理义务；B条规定用人单位公示工伤保险情况、遵守安全生产和职业病防治法规、预防工伤及救治工伤职工。两者主题相关但规范内容不同，B未细化或执行A的统计报告处理制度，A也未规定违反B义务的罚则，不存在替代、细化或制裁关系。
- A `shbxf:44` · B `gsbxtl:4` · shbxf:44 cross 第 4 位（0.7422）、gsbxtl:4 cross 第 4 位（0.7422） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定失业保险的参保与缴费义务，B条规定工伤保险的公示、安全生产遵守及工伤救治义务，二者分属不同险种和不同事项，无显式引用、无冲突，也不构成程序细化或罚则，无法确立连边。
- A `gsbxtl:4` · B `shbxf:33` · gsbxtl:4 cross 第 1 位（0.7694） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规及工伤救治义务；B条规定职工参保及用人单位缴费义务。两者主题相关但规范内容不同，无显式引用，不构成细化或替代；B条未规定违反A条义务的法律责任，不构成罚则关系。
- A `gsbxtl:4` · B `shbxf:41` · gsbxtl:4 cross 第 2 位（0.7532） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制。两者主题相关但规范内容不同，B并非对A某具体义务的罚则或赔偿，也未细化A的程序或要件，且无显式引用或冲突，不能确立所给关系。
- A `gsbxtl:4` · B `shbxf:36` · gsbxtl:4 cross 第 3 位（0.7516） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定工伤认定后享受待遇及认定鉴定应简捷方便。两者主题相关但无显式引用，且不构成程序细化、要件补充或罚则关系，无法确立连边。
- A `gsbxtl:4` · B `shbxf:23` · gsbxtl:4 cross 第 5 位（0.7355） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（工伤保险条例第四条）规定用人单位工伤保险公示、安全生产与职业病防治义务及工伤及时救治义务；B条（社会保险法第二十三条）规定职工基本医疗保险的参保与缴费。两者分属工伤保险与基本医疗保险不同事项，无显式引用、无替代关系、无细化执行关系，B条亦未规定违反A条义务的法律责任，故无法确立连边。

## 《工伤保险条例》第十五条 · `gsbxtl:15`

入样依据：原 40 条抽样。

### 原文

> 第十五条 职工有下列情形之一的，视同工伤：
> (一)在工作时间和工作岗位，突发疾病死亡或者在48小时之内经抢救无效死亡的；
> (二)在抢险救灾等维护国家利益、公共利益活动中受到伤害的；
> (三)职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发的。
> 职工有前款第(一)项、第(二)项情形的，按照本条例的有关规定享受工伤保险待遇；职工有前款第(三)项情形的，按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇。

### 节点与边

- `ELABORATES` `gsbxtl:15` → `ldf:73` · `{"source_article": "gsbxtl:15", "reason": "《劳动法》第七十三条规定劳动者在因工伤残或患职业病等情形下依法享受社会保险待遇，属于基础性权利规定；《工伤保险条例》第十五条进一步细化工伤认定标准，将特定情形视同工伤，并明确其享受工伤保险待遇的具体范围，是对第七十三条中因工伤残享受社会保险待遇规定的具体化执行，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ELABORATES` `gsbxtl:15` → `shbxf:36` · `{"source_article": "gsbxtl:15", "reason": "《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `gsbxtl:15` → `Concept:视同工伤` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「视同工伤」
  - 节点 `{"label": "Concept", "name": "视同工伤", "aliases": []}`
- `ABOUT` `gsbxtl:15` → `Concept:工伤保险待遇` · `{"source_article": "gsbxtl:15", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:15` → `Situation:劳动者在工作时间和工作岗位突发疾病死亡` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「在工作时间和工作岗位，突发疾病死亡」
  - 节点 `{"label": "Situation", "name": "劳动者在工作时间和工作岗位突发疾病死亡", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:15` → `Consequence:劳动者享受工伤保险待遇` · `{"source_article": "gsbxtl:15", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「按照本条例的有关规定享受工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "劳动者享受工伤保险待遇", "aliases": [], "bearers": ["劳动者"]}`

### 法条对候选判定

- A `ldf:73` · B `gsbxtl:15` · ldf:73 cross 第 2 位（0.7970） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动法》第七十三条规定劳动者在因工伤残或患职业病等情形下依法享受社会保险待遇，属于基础性权利规定；《工伤保险条例》第十五条进一步细化工伤认定标准，将特定情形视同工伤，并明确其享受工伤保险待遇的具体范围，是对第七十三条中因工伤残享受社会保险待遇规定的具体化执行，二者不冲突且无显式引用。
- A `shbxf:16` · B `gsbxtl:15` · shbxf:16 cross 第 3 位（0.6599） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条规定基本养老保险按月领取养老金的条件及缴费不足十五年的处理；B条规定视同工伤的情形及相应待遇。两者分属养老保险与工伤保险不同事项，无显式引用、无程序或要件细化关系，亦无罚则指向对方行为规范，不能确立连边。
- A `shbxf:17` · B `gsbxtl:15` · shbxf:17 cross 第 4 位（0.7577） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定基本养老保险中因病或非因工死亡遗属可领丧葬补助金和抚恤金、病残津贴；B条规定视同工伤的情形及相应工伤保险待遇。两者分属不同社会保险制度，调整不同情形，无显式引用，亦无程序、要件细化或罚则指向关系，不构成 SUPERSEDES、ELABORATES 或 SANCTIONS。
- A `shbxf:27` · B `gsbxtl:15` · shbxf:27 cross 第 4 位（0.7063） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定职工基本医疗保险退休后缴费年限及待遇，B条规定视同工伤的情形及待遇，二者主题不同、无引用或冲突，不存在替代、细化或罚则关系。
- A `shbxf:36` · B `gsbxtl:15` · shbxf:36 cross 第 1 位（0.8589）、gsbxtl:15 cross 第 1 位（0.8589） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。
- A `gsbxtl:15` · B `shbxf:37` · shbxf:37 cross 第 3 位（0.8024）、gsbxtl:15 cross 第 5 位（0.8024） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇，B条规定不得认定为工伤的排除情形；两者分别从正反两面界定工伤认定范围，内容互补且无冲突，不存在一条细化另一条的程序或要件，也无罚则指向行为规范，故不能确立所给关系。
- A `shbxf:38` · B `gsbxtl:15` · shbxf:38 cross 第 2 位（0.8131）、gsbxtl:15 cross 第 4 位（0.8131） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付的具体费用项目，B条规定视同工伤的情形及相应待遇享受规则；两者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也不存在罚则与行为规范的关系，无法确立连边。
- A `shbxf:40` · B `gsbxtl:15` · shbxf:40 cross 第 3 位（0.7910） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工符合领取基本养老金条件时停发伤残津贴并补足差额，涉及工伤保险待遇与基本养老保险待遇的衔接；B条规定视同工伤的情形及相应待遇范围。两者主题不同，无显式引用，且不存在程序、要件或标准的细化关系，也不构成对同一事项的替代或罚则，故无法确立连边。
- A `gsbxtl:15` · B `shbxf:43` · shbxf:43 cross 第 2 位（0.8262）、gsbxtl:15 cross 第 2 位（0.8262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇范围，B条规定停止享受工伤保险待遇的情形，二者主题相关但规范内容不同：A设定待遇享有资格，B设定待遇停止条件，不存在替代、细化或罚则关系，且无显式引用或冲突。
- A `shbxf:45` · B `gsbxtl:15` · shbxf:45 cross 第 4 位（0.6906） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条规定失业保险金领取条件，B条规定视同工伤的情形及待遇，二者分属不同社会保险事项，无引用、替代或罚则关系，主题与规范内容均不相关。
- A `shbxf:49` · B `gsbxtl:15` · shbxf:49 cross 第 4 位（0.7185） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定失业保险丧葬补助金和抚恤金的支付及与养老保险、工伤保险丧葬补助金的选择适用；B条规定视同工伤的情形及相应待遇。两者主题不同，A未细化B的工伤认定或待遇程序，B也未规定违反A义务的法律责任，且无显式引用或冲突，无法确立所列关系。
- A `shbxf:51` · B `gsbxtl:15` · shbxf:51 cross 第 3 位（0.7173） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定停止领取失业保险金的情形，B条规定视同工伤的情形及相应待遇，二者分属失业保险与工伤保险不同事项，无引用、细化或罚则关系。
- A `gsbxtl:15` · B `shbxf:39` · gsbxtl:15 cross 第 3 位（0.8251） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇范围，B条规定因工伤由用人单位支付的费用项目；两者主题相关但无显式引用，且不构成一方细化另一方的程序、要件或标准，也无罚则与行为规范的对应关系。
- A `gsbxtl:57` · B `gsbxtl:15` · gsbxtl:57 liability 第 6 位（0.7860）、gsbxtl:57 模型候选：该条规定视同工伤的法定情形，对应罚则中弄虚作假将不符合工伤条件的人员认定为工伤职工的行为 · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定的是社会保险行政部门工作人员在工伤认定等事项中的违法失职行为及其处分、刑事责任，B条规定的是视同工伤的情形及相应待遇。A条并未针对违反B条所定义务设定罚则，B条也未细化A条的程序或要件，二者主题不同且无明确指向关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在工作时间和工作岗位突发疾病48小时内经抢救无效死亡", "actors": ["劳动者"], "paragraph": 1, "item": 1, "evidence": "在48小时之内经抢救无效死亡"}}`
- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在抢险救灾等维护国家利益、公共利益活动中受到伤害", "actors": ["劳动者"], "paragraph": 1, "item": 2, "evidence": "在抢险救灾等维护国家利益、公共利益活动中受到伤害"}}`
- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者原在军队服役因战、因公负伤致残取得革命伤残军人证后旧伤复发", "actors": ["劳动者"], "paragraph": 1, "item": 3, "evidence": "职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发"}}`
- `{"article": "gsbxtl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动者享受除一次性伤残补助金以外的工伤保险待遇", "bearers": ["劳动者"], "paragraph": 2, "item": null, "evidence": "按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇", "polarity": "positive"}}`

## 《工伤保险条例》第二十九条 · `gsbxtl:29`

入样依据：原 40 条抽样。

### 原文

> 第二十九条 劳动能力鉴定委员会依照本条例第二十六条和第二十八条的规定进行再次鉴定和复查鉴定的期限，依照本条例第二十五条第二款的规定执行。

### 节点与边

- `GOVERNS` `gsbxtl:29` → `Procedure:劳动能力再次鉴定与复查鉴定` · `{"source_article": "gsbxtl:29", "paragraph": 1, "item": null}`
  - 证据「进行再次鉴定和复查鉴定」
  - 节点 `{"label": "Procedure", "name": "劳动能力再次鉴定与复查鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`

### 法条对候选判定

- A `gsbxtl:29` · B `ldf:69` · gsbxtl:29 cross 第 1 位（0.6677） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条关于劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用规则，B条关于国家职业分类、职业技能标准及职业资格证书制度，二者主题不同，无引用、替代或罚则关系。
- A `gsbxtl:29` · B `shbxf:36` · gsbxtl:29 cross 第 2 位（0.6633） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款；B条规定工伤职工享受待遇的条件及工伤认定和劳动能力鉴定应简捷方便。两者主题相关但无显式引用，A未细化B的程序要件，B也未细化A的期限规则，且不存在替代或罚则关系。
- A `gsbxtl:29` · B `ldhtf_ssl:23` · gsbxtl:29 cross 第 3 位（0.6627） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款，属于鉴定程序期限规则；B条规定用人单位依法终止工伤职工劳动合同时除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金，属于工伤职工劳动合同终止的待遇义务。两者主题不同，既无替代关系，也无程序细化或罚则指向行为规范的连接，无法确立连边。
- A `gsbxtl:29` · B `ldhtf:45` · gsbxtl:29 cross 第 4 位（0.6459） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款，属于鉴定程序期限规则；B条规定劳动合同期满遇第四十二条情形时续延终止，并指向工伤保险规定处理丧失劳动能力劳动者的终止问题。两者主题不同，无显式引用、无程序细化或罚则关系，不能确立连边。
- A `gsbxtl:29` · B `ldf:29` · gsbxtl:29 cross 第 5 位（0.6443） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定劳动能力再次鉴定和复查鉴定的期限适用第二十五条第二款，属于鉴定程序期限规则；B条规定用人单位不得解除劳动合同的法定情形，属于解除权限制。两者主题不同，A未细化或替代B，B也未规定违反A的责任，无法确立所列关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:29", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "劳动能力再次鉴定与复查鉴定", "role": "main", "paragraph": 1, "item": null, "evidence": "再次鉴定和复查鉴定"}}`
- `{"article": "gsbxtl:29", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "劳动能力鉴定", "role": "main", "paragraph": 1, "item": null, "evidence": "劳动能力鉴定委员会"}}`

## 《工伤保险条例》第三十二条 · `gsbxtl:32`

入样依据：原 40 条抽样。

### 原文

> 第三十二条 工伤职工因日常生活或者就业需要，经劳动能力鉴定委员会确认，可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具，所需费用按照国家规定的标准从工伤保险基金支付。

### 节点与边

- `ELABORATES` `shbxf:38` → `gsbxtl:32` · `{"source_article": "shbxf:38", "reason": "《社会保险法》第三十八条列举工伤保险基金支付费用，其中第（四）项涵盖安装配置伤残辅助器具费用；《工伤保险条例》第三十二条具体规定辅助器具的安装配置条件、种类及费用按国家规定标准从基金支付，属于对基金支付范围中辅助器具费用项目的细化执行，二者不冲突。", "confidence": 0.82}`
- `SANCTIONS` `gsbxtl:60` → `gsbxtl:32` · `{"source_article": "gsbxtl:60", "reason": "A条规定骗取工伤保险待遇或基金支出的法律责任（责令退还、罚款、刑事责任），B条规定工伤职工配置辅助器具的费用从工伤保险基金支付，属于基金支出的合法情形；A的罚则针对骗取基金支出的行为，可指向B所确立的基金支付规范，构成对违反该行为规范的处罚。", "confidence": 0.7}`
- `ABOUT` `gsbxtl:32` → `Concept:工伤保险待遇` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「所需费用按照国家规定的标准从工伤保险基金支付」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `ABOUT` `gsbxtl:32` → `Concept:伤残辅助器具配置` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具」
  - 节点 `{"label": "Concept", "name": "伤残辅助器具配置", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:32` → `Situation:劳动者安装配置伤残辅助器具` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「工伤职工因日常生活或者就业需要，经劳动能力鉴定委员会确认，可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具」
  - 节点 `{"label": "Situation", "name": "劳动者安装配置伤残辅助器具", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:32` → `Consequence:工伤保险基金支付伤残辅助器具费用` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「所需费用按照国家规定的标准从工伤保险基金支付」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付伤残辅助器具费用", "aliases": [], "bearers": ["工伤保险基金"]}`
- `GOVERNS` `gsbxtl:32` → `Procedure:劳动能力鉴定` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null}`
  - 证据「经劳动能力鉴定委员会确认」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["伤残等级鉴定", "评残"]}`

### 法条对候选判定

- A `shbxf:28` · B `gsbxtl:32` · shbxf:28 cross 第 3 位（0.6948） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定基本医疗保险基金支付符合目录标准的医疗费用，B条规定工伤保险基金支付工伤职工辅助器具费用。两者分属不同险种、不同支付范围，主题相近但无替代、细化或罚则关系，无法确立连边。
- A `shbxf:38` · B `gsbxtl:32` · shbxf:38 cross 第 3 位（0.8093）、gsbxtl:32 cross 第 1 位（0.8093） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付费用，其中第（四）项涵盖安装配置伤残辅助器具费用；《工伤保险条例》第三十二条具体规定辅助器具的安装配置条件、种类及费用按国家规定标准从基金支付，属于对基金支付范围中辅助器具费用项目的细化执行，二者不冲突。
- A `gsbxtl:32` · B `shbxf:39` · gsbxtl:32 cross 第 2 位（0.7847） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付，B条规定用人单位支付治疗工伤期间工资福利、五级六级伤残津贴及一次性伤残就业补助金。两条分属基金支付与用人单位支付的不同费用项目，主题相关但无替代、细化或罚则关系，无法确立连边。
- A `gsbxtl:32` · B `shbxf:36` · gsbxtl:32 cross 第 3 位（0.7676） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工经劳动能力鉴定委员会确认后可配置辅助器具并由基金支付费用，属于工伤保险待遇中的辅助器具配置规则；B条规定享受工伤保险待遇及伤残待遇的一般条件，并原则性要求工伤认定和劳动能力鉴定简捷方便。两条虽同属工伤保险待遇主题，但A未细化B的待遇享受条件或鉴定程序，B也未规定辅助器具配置的具体内容，二者不构成细化或执行关系；A亦非对违反B行为规范的罚则，故无法确立所列关系。
- A `gsbxtl:32` · B `shbxf:42` · gsbxtl:32 cross 第 4 位（0.7311） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工辅助器具费用的基金支付，B条规定第三人原因工伤医疗费用的基金先行支付及追偿，二者主题不同、无引用或冲突，不构成替代、细化或罚则关系。
- A `gsbxtl:32` · B `shbxf:41` · gsbxtl:32 cross 第 5 位（0.7252） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付；B条规定用人单位未依法缴费时由用人单位支付待遇、基金先行支付及追偿。两者主题相关但规范对象不同，B未细化A的辅助器具支付程序或标准，A也未规定违反B的法律责任，不存在替代、细化或罚则指向关系。
- A `gsbxtl:60` · B `gsbxtl:32` · gsbxtl:60 模型候选：该条规定辅助器具费用按国家规定标准从基金支付，骗取基金支出即违反据实配置、按标准支付的规定 · `SANCTIONS` `A->B` · 置信度 0.7 · `accepted`。A条规定骗取工伤保险待遇或基金支出的法律责任（责令退还、罚款、刑事责任），B条规定工伤职工配置辅助器具的费用从工伤保险基金支付，属于基金支出的合法情形；A的罚则针对骗取基金支出的行为，可指向B所确立的基金支付规范，构成对违反该行为规范的处罚。

## 《工伤保险条例》第三十六条 · `gsbxtl:36`

入样依据：原 40 条抽样。

### 原文

> 第三十六条 职工因工致残被鉴定为五级、六级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：五级伤残为18个月的本人工资，六级伤残为16个月的本人工资；
> (二)保留与用人单位的劳动关系，由用人单位安排适当工作。难以安排工作的，由用人单位按月发给伤残津贴，标准为：五级伤残为本人工资的70%，六级伤残为本人工资的60%，并由用人单位按照规定为其缴纳应缴纳的各项社会保险费。伤残津贴实际金额低于当地最低工资标准的，由用人单位补足差额。
> 经工伤职工本人提出，该职工可以与用人单位解除或者终止劳动关系，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

### 节点与边

- `ELABORATES` `gsbxtl:36` → `shbxf:39` · `{"source_article": "gsbxtl:36", "reason": "《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:23` → `gsbxtl:36` · `{"source_article": "ldhtf_ssl:23", "reason": "《劳动合同法实施条例》第二十三条规定用人单位依法终止工伤职工劳动合同的，除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金，细化了《工伤保险条例》第三十六条关于五级、六级伤残职工经本人提出解除或终止劳动关系时由基金和用人单位分别支付两项补助金的待遇安排，补充了终止情形下的支付义务与衔接程序，二者不冲突。", "confidence": 0.78}`
- `ABOUT` `gsbxtl:36` → `Concept:伤残待遇` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受以下待遇」
  - 节点 `{"label": "Concept", "name": "伤残待遇", "aliases": []}`
- `ABOUT` `gsbxtl:36` → `Concept:一次性伤残补助金` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「一次性伤残补助金」
  - 节点 `{"label": "Concept", "name": "一次性伤残补助金", "aliases": []}`
- `ABOUT` `gsbxtl:36` → `Concept:伤残津贴` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「伤残津贴」
  - 节点 `{"label": "Concept", "name": "伤残津贴", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:劳动者五级、六级伤残` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工因工致残被鉴定为五级、六级伤残的」
  - 节点 `{"label": "Situation", "name": "劳动者五级、六级伤残", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:用人单位难以安排工作` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "actors": ["用人单位"]}`
  - 证据「难以安排工作的」
  - 节点 `{"label": "Situation", "name": "用人单位难以安排工作", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:工伤职工本人提出解除或终止劳动关系` · `{"source_article": "gsbxtl:36", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「经工伤职工本人提出，该职工可以与用人单位解除或者终止劳动关系」
  - 节点 `{"label": "Situation", "name": "工伤职工本人提出解除或终止劳动关系", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:36` → `Consequence:工伤保险基金支付一次性伤残补助金` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 1, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「从工伤保险基金按伤残等级支付一次性伤残补助金」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付一次性伤残补助金", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位安排适当工作` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位安排适当工作」
  - 节点 `{"label": "Consequence", "name": "用人单位安排适当工作", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位按月支付五级、六级伤残津贴` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位按月发给伤残津贴」
  - 节点 `{"label": "Consequence", "name": "用人单位按月支付五级、六级伤残津贴", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位补足伤残津贴差额` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位补足差额」
  - 节点 `{"label": "Consequence", "name": "用人单位补足伤残津贴差额", "aliases": [], "bearers": ["用人单位"]}`
- `ABOUT` `gsbxtl:36` → `Concept:一次性工伤医疗补助金` · `{"source_article": "gsbxtl:36", "source": "rule", "role": "main", "paragraph": 2, "item": null}`
  - 证据「一次性工伤医疗补助金」
  - 节点 `{"label": "Concept", "name": "一次性工伤医疗补助金", "aliases": ["一次性医疗补助金"]}`

### 法条对候选判定

- A `shbxf:16` · B `gsbxtl:36` · shbxf:16 cross 第 5 位（0.6449） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定基本养老保险按月领取养老金的条件及缴费不足十五年的处理方式；B条规定五级、六级工伤职工的工伤保险待遇（一次性伤残补助金、伤残津贴、一次性工伤医疗补助金和伤残就业补助金）。两者主题不同，不存在替代、细化或罚则指向关系。
- A `shbxf:17` · B `gsbxtl:36` · shbxf:17 cross 第 5 位（0.7416） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定基本养老保险中因病或非因工死亡遗属待遇及病残津贴，B条规定工伤保险中五至六级伤残待遇，两者分属不同险种、不同情形，无替代、细化或罚则指向关系。
- A `shbxf:38` · B `gsbxtl:36` · shbxf:38 cross 第 5 位（0.8027）、gsbxtl:36 cross 第 3 位（0.8027） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付项目，B条规定五六级伤残待遇及基金支付一次性伤残补助金、一次性工伤医疗补助金等，二者为不同法规对工伤保险待遇的分别规定，无显式引用且不冲突，B未细化或执行A的具体程序要件，A亦非B的罚则或行为规范，不构成SUPERSEDES、ELABORATES或SANCTIONS。
- A `shbxf:39` · B `gsbxtl:36` · shbxf:39 cross 第 1 位（0.8689）、gsbxtl:36 cross 第 1 位（0.8689） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。
- A `shbxf:46` · B `gsbxtl:36` · shbxf:46 cross 第 2 位（0.6947） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取期限与缴费年限的关系，B条规定五级、六级工伤职工的伤残待遇及解除劳动关系后的补助，二者分属失业保险与工伤保险不同事项，无引用、替代或罚则关系。
- A `shbxf:56` · B `gsbxtl:36` · shbxf:56 cross 第 4 位（0.6917） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定生育津贴的享受情形与计发标准，B条规定五级、六级工伤职工的伤残待遇，二者分属生育保险与工伤保险的不同事项，无显式引用、无程序或要件上的细化关系，也不存在违反行为规范的罚则，无法确立连边。
- A `gsbxtl:36` · B `shbxf:36` · gsbxtl:36 cross 第 2 位（0.8273） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残的具体待遇标准与支付安排，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同事项的并列规定，无程序细化、替代或罚则关系。
- A `gsbxtl:36` · B `shbxf:40` · gsbxtl:36 cross 第 4 位（0.7708） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残职工的伤残津贴等待遇，B条规定工伤职工符合领取基本养老金条件时停发伤残津贴并享受基本养老保险待遇及差额补足。两条主题相关但规范不同情形，B条未细化A条的程序或要件，A条也未规定违反B条的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `gsbxtl:36` · B `ldhtf_ssl:23` · gsbxtl:36 cross 第 5 位（0.7703） · `ELABORATES` `B->A` · 置信度 0.78 · `accepted`。《劳动合同法实施条例》第二十三条规定用人单位依法终止工伤职工劳动合同的，除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金，细化了《工伤保险条例》第三十六条关于五级、六级伤残职工经本人提出解除或终止劳动关系时由基金和用人单位分别支付两项补助金的待遇安排，补充了终止情形下的支付义务与衔接程序，二者不冲突。

## 法条对关系分层抽样

在已入图关系中按类型比例抽样，固定随机种子 42。

### SUPERSEDES · ldhtf:91 → ldf:99

- A `ldhtf:91` · B `ldf:99` · ldhtf:91 cross 第 1 位（0.9206）、ldhtf:91 liability 第 1 位（0.9206）、ldf:99 cross 第 1 位（0.9206）、ldf:99 liability 第 1 位（0.9206） · `SUPERSEDES` `A->B` · 置信度 0.85 · `accepted`。《劳动合同法》第91条与《劳动法》第99条针对同一事项（用人单位招用未解除劳动合同劳动者致原单位损失的连带赔偿责任）作出规定，二者不一致：第91条将适用情形扩展为“尚未解除或者终止劳动合同”，并明确赔偿对象为“其他用人单位”，而第99条仅限“尚未解除劳动合同”且针对“原用人单位”。在《劳动合同法》施行后，就该连带赔偿责任事项应优先适用第91条，第99条在重合范围内被替代，但在第91条未覆盖的情形（如仅涉及‘原用人单位’表述的特定解释空间）仍可能保留适用。 范围：用人单位招用与其他用人单位尚未解除或者终止劳动合同的劳动者，给其他用人单位造成损失的连带赔偿责任情形

**《劳动合同法》第九十一条**

> 第九十一条 用人单位招用与其他用人单位尚未解除或者终止劳动合同的劳动者，给其他用人单位造成损失的，应当承担连带赔偿责任。

**《劳动法》第九十九条**

> 第九十九条 用人单位招用尚未解除劳动合同的劳动者，对原用人单位造成经济损失的，该用人单位应当依法承担连带赔偿责任。

### ELABORATES · jieshi1:4 → ldf:83

- A `jieshi1:4` · B `ldf:83` · jieshi1:4 cross 第 2 位（0.7940） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条细化了B条中当事人不服仲裁裁决向法院起诉后的程序处理，包括双方均起诉时并案审理、互为原被告、一并裁决、一方撤诉后继续审理以及分别起诉时的移送规则，属于对起诉程序的具体化，且两条不冲突。

**《劳动争议解释（一）》第四条**

> 第四条 劳动者与用人单位均不服劳动争议仲裁机构的同一裁决，向同一人民法院起诉的，人民法院应当并案审理，双方当事人互为原告和被告，对双方的诉讼请求，人民法院应当一并作出裁决。在诉讼过程中，一方当事人撤诉的，人民法院应当根据另一方当事人的诉讼请求继续审理。双方当事人就同一仲裁裁决分别向有管辖权的人民法院起诉的，后受理的人民法院应当将案件移送给先受理的人民法院。

**《劳动法》第八十三条**

> 第八十三条 劳动争议当事人对仲裁裁决不服的，可以自收到仲裁裁决书之日起十五日内向人民法院提起诉讼。一方当事人在法定期限内不起诉又不履行仲裁裁决的，另一方当事人可以申请人民法院强制执行。

### ELABORATES · ldhtf_ssl:23 → gsbxtl:37

- A `gsbxtl:37` · B `ldhtf_ssl:23` · gsbxtl:37 cross 第 4 位（0.7500） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法实施条例》第二十三条细化了用人单位依法终止工伤职工劳动合同时的支付义务，明确在依《劳动合同法》第四十七条支付经济补偿之外，还应依国家工伤保险规定支付一次性工伤医疗补助金和伤残就业补助金，为《工伤保险条例》第三十七条规定的七级至十级伤残职工在合同终止或本人提出解除时享受上述两项补助金增添了执行性内容，二者不冲突。

**《劳动合同法实施条例》第二十三条**

> 第二十三条 用人单位依法终止工伤职工的劳动合同的，除依照劳动合同法第四十七条的规定支付经济补偿外，还应当依照国家有关工伤保险的规定支付一次性工伤医疗补助金和伤残就业补助金。

**《工伤保险条例》第三十七条**

> 第三十七条 职工因工致残被鉴定为七级至十级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：七级伤残为13个月的本人工资，八级伤残为11个月的本人工资，九级伤残为9个月的本人工资，十级伤残为7个月的本人工资；
> (二)劳动、聘用合同期满终止，或者职工本人提出解除劳动、聘用合同的，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

### ELABORATES · jieshi1:26 → ldzytjzcf:22

- A `ldzytjzcf:22` · B `jieshi1:26` · ldzytjzcf:22 cross 第 1 位（0.8340）、jieshi1:26 cross 第 1 位（0.8340） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。第二十六条细化了第二十二条关于劳动争议仲裁当事人的确定规则，针对用人单位合并、分立情形具体规定当事人如何承继或承担，属于对当事人主体确定规则的执行性细化，且两条不冲突。

**《劳动争议解释（一）》第二十六条**

> 第二十六条 用人单位与其它单位合并的，合并前发生的劳动争议，由合并后的单位为当事人；用人单位分立为若干单位的，其分立前发生的劳动争议，由分立后的实际用人单位为当事人。
> 用人单位分立为若干单位后，具体承受劳动权利义务的单位不明确的，分立后的单位均为当事人。

**《劳动争议调解仲裁法》第二十二条**

> 第二十二条 发生劳动争议的劳动者和用人单位为劳动争议仲裁案件的双方当事人。
> 劳务派遣单位或者用工单位与劳动者发生劳动争议的，劳务派遣单位和用工单位为共同当事人。

### ELABORATES · shbxf:11 → ldf:72

- A `ldf:72` · B `shbxf:11` · ldf:72 cross 第 5 位（0.7925）、shbxf:11 cross 第 1 位（0.7925） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第十一条具体规定了基本养老保险实行社会统筹与个人账户相结合，并明确基金由用人单位和个人缴费及政府补贴组成，细化了《劳动法》第七十二条关于社会保险基金按保险类型确定资金来源、逐步实行社会统筹的原则性规定，属于对基本养老保险资金来源和社会统筹方式的具体化，二者不冲突。

**《社会保险法》第十一条**

> 第十一条 基本养老保险实行社会统筹与个人账户相结合。
> 基本养老保险基金由用人单位和个人缴费以及政府补贴等组成。

**《劳动法》第七十二条**

> 第七十二条 社会保险基金按照保险类型确定资金来源，逐步实行社会统筹。用人单位和劳动者必须依法参加社会保险，缴纳社会保险费。

### ELABORATES · ldhtf:11 → ldf:46

- A `ldf:46` · B `ldhtf:11` · ldf:46 cross 第 2 位（0.7177） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第十一条在劳动报酬约定不明时，将“同工同酬”作为兜底执行标准，细化了《劳动法》第四十六条同工同酬原则在劳动合同订立场景中的具体适用，属于增添适用要件与程序的具体化规定，二者不冲突。

**《劳动合同法》第十一条**

> 第十一条 用人单位未在用工的同时订立书面劳动合同，与劳动者约定的劳动报酬不明确的，新招用的劳动者的劳动报酬按照集体合同规定的标准执行；没有集体合同或者集体合同未规定的，实行同工同酬。

**《劳动法》第四十六条**

> 第四十六条 工资分配应当遵循按劳分配原则，实行同工同酬。
> 工资水平在经济发展的基础上逐步提高。国家对工资总量实行宏观调控。

### ELABORATES · ldhtf:4 → ldf:3

- A `ldf:3` · B `ldhtf:4` · ldf:3 cross 第 3 位（0.7301） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第四条要求用人单位依法建立和完善劳动规章制度，并通过民主程序制定、协商修改及公示告知涉及劳动者切身利益的规章制度，为《劳动法》第三条所确立的劳动者劳动权利和履行劳动义务提供具体制度保障与程序细化，二者不冲突且无显式引用，属于细化执行关系。

**《劳动合同法》第四条**

> 第四条 用人单位应当依法建立和完善劳动规章制度，保障劳动者享有劳动权利、履行劳动义务。
> 用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时，应当经职工代表大会或者全体职工讨论，提出方案和意见，与工会或者职工代表平等协商确定。
> 在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的，有权向用人单位提出，通过协商予以修改完善。
> 用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者。

**《劳动法》第三条**

> 第三条 劳动者享有平等就业和选择职业的权利、取得劳动报酬的权利、休息休假的权利、获得劳动安全卫生保护的权利、接受职业技能培训的权利、享受社会保险和福利的权利、提请劳动争议处理的权利以及法律规定的其他劳动权利。
> 劳动者应当完成劳动任务，提高职业技能，执行劳动安全卫生规程，遵守劳动纪律和职业道德。

### ELABORATES · jieshi1:46 → ldhtf:46

- A `jieshi1:46` · B `ldhtf:46` · jieshi1:46 cross 第 2 位（0.7818） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。《劳动争议解释（一）》第四十六条细化了《劳动合同法》第四十六条经济补偿计算中工作年限的认定规则：当劳动者非因本人原因被安排到新用人单位、原单位未支付经济补偿，且发生该条所列解除或终止情形时，明确将原单位工作年限合并计算为新单位工作年限，并列举了‘非因本人原因’的具体情形，属于对经济补偿支付中工作年限计算这一具体内容的细化，不构成冲突或替代。

**《劳动争议解释（一）》第四十六条**

> 第四十六条 劳动者非因本人原因从原用人单位被安排到新用人单位工作，原用人单位未支付经济补偿，劳动者依据劳动合同法第三十八条规定与新用人单位解除劳动合同，或者新用人单位向劳动者提出解除、终止劳动合同，在计算支付经济补偿或赔偿金的工作年限时，劳动者请求把在原用人单位的工作年限合并计算为新用人单位工作年限的，人民法院应予支持。
> 用人单位符合下列情形之一的，应当认定属于“劳动者非因本人原因从原用人单位被安排到新用人单位工作”：
> （一）劳动者仍在原工作场所、工作岗位工作，劳动合同主体由原用人单位变更为新用人单位；
> （二）用人单位以组织委派或任命形式对劳动者进行工作调动；
> （三）因用人单位合并、分立等原因导致劳动者工作调动；
> （四）用人单位及其关联企业与劳动者轮流订立劳动合同；
> （五）其他合理情形。

**《劳动合同法》第四十六条**

> 第四十六条 有下列情形之一的，用人单位应当向劳动者支付经济补偿：
> （一）劳动者依照本法第三十八条规定解除劳动合同的；
> （二）用人单位依照本法第三十六条规定向劳动者提出解除劳动合同并与劳动者协商一致解除劳动合同的；
> （三）用人单位依照本法第四十条规定解除劳动合同的；
> （四）用人单位依照本法第四十一条第一款规定解除劳动合同的；
> （五）除用人单位维持或者提高劳动合同约定条件续订劳动合同，劳动者不同意续订的情形外，依照本法第四十四条第一项规定终止固定期限劳动合同的；
> （六）依照本法第四十四条第四项、第五项规定终止劳动合同的；
> （七）法律、行政法规规定的其他情形。

### ELABORATES · jieshi1:5 → ldzytjzcf:21

- A `ldzytjzcf:21` · B `jieshi1:5` · ldzytjzcf:21 cross 第 4 位（0.8023）、jieshi1:5 cross 第 4 位（0.8023） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条细化了仲裁机构以无管辖权为由不予受理后当事人的诉讼处理程序，为A条确立的仲裁管辖规则增添了司法救济与审查衔接的具体操作标准，属于对基础管辖条文的程序性细化。

**《劳动争议解释（一）》第五条**

> 第五条 劳动争议仲裁机构以无管辖权为由对劳动争议案件不予受理，当事人提起诉讼的，人民法院按照以下情形分别处理：
> （一）经审查认为该劳动争议仲裁机构对案件确无管辖权的，应当告知当事人向有管辖权的劳动争议仲裁机构申请仲裁；
> （二）经审查认为该劳动争议仲裁机构有管辖权的，应当告知当事人申请仲裁，并将审查意见书面通知该劳动争议仲裁机构；劳动争议仲裁机构仍不受理，当事人就该劳动争议事项提起诉讼的，人民法院应予受理。

**《劳动争议调解仲裁法》第二十一条**

> 第二十一条 劳动争议仲裁委员会负责管辖本区域内发生的劳动争议。
> 劳动争议由劳动合同履行地或者用人单位所在地的劳动争议仲裁委员会管辖。双方当事人分别向劳动合同履行地和用人单位所在地的劳动争议仲裁委员会申请仲裁的，由劳动合同履行地的劳动争议仲裁委员会管辖。

### ELABORATES · jieshi1:39 → ldhtf:23

- A `jieshi1:39` · B `ldhtf:23` · jieshi1:39 cross 第 4 位（0.7770） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了B条竞业限制条款在解除时的具体处理规则：明确用人单位可请求解除竞业限制协议，并规定劳动者可请求额外三个月经济补偿，属于对B条竞业限制约定制度在解除情形下的程序与补偿标准的具体化，二者不冲突。

**《劳动争议解释（一）》第三十九条**

> 第三十九条 在竞业限制期限内，用人单位请求解除竞业限制协议的，人民法院应予支持。
> 在解除竞业限制协议时，劳动者请求用人单位额外支付劳动者三个月的竞业限制经济补偿的，人民法院应予支持。

**《劳动合同法》第二十三条**

> 第二十三条 用人单位与劳动者可以在劳动合同中约定保守用人单位的商业秘密和与知识产权相关的保密事项。
> 对负有保密义务的劳动者，用人单位可以在劳动合同或者保密协议中与劳动者约定竞业限制条款，并约定在解除或者终止劳动合同后，在竞业限制期限内按月给予劳动者经济补偿。劳动者违反竞业限制约定的，应当按照约定向用人单位支付违约金。

### ELABORATES · jieshi2:9 → ldhtf_ssl:7

- A `ldhtf_ssl:7` · B `jieshi2:9` · ldhtf_ssl:7 cross 第 5 位（0.8014）、jieshi2:9 cross 第 4 位（0.8014） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条规定满一年未订立书面合同即视为已订立无固定期限劳动合同并应补订；B条针对该'视为已订立'情形，细化劳动者请求订立书面合同的司法支持，并明确视为已订立期间二倍工资请求不予支持，属于对A条所设'视为订立+补订'规则的具体适用标准与后果的细化，二者不冲突。

**《劳动争议解释（二）》第九条**

> 第九条 有证据证明存在劳动合同法第十四条第三款规定的“视为用人单位与劳动者已订立无固定期限劳动合同”情形，劳动者请求与用人单位订立书面劳动合同的，人民法院依法予以支持；劳动者以用人单位未及时补订书面劳动合同为由，请求用人单位支付视为已与劳动者订立无固定期限劳动合同期间二倍工资的，人民法院不予支持。

**《劳动合同法实施条例》第七条**

> 第七条 用人单位自用工之日起满一年未与劳动者订立书面劳动合同的，自用工之日起满一个月的次日至满一年的前一日应当依照劳动合同法第八十二条的规定向劳动者每月支付两倍的工资，并视为自用工之日起满一年的当日已经与劳动者订立无固定期限劳动合同，应当立即与劳动者补订书面劳动合同。

### ELABORATES · gsbxtl:36 → shbxf:39

- A `shbxf:39` · B `gsbxtl:36` · shbxf:39 cross 第 1 位（0.8689）、gsbxtl:36 cross 第 1 位（0.8689） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。

**《工伤保险条例》第三十六条**

> 第三十六条 职工因工致残被鉴定为五级、六级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：五级伤残为18个月的本人工资，六级伤残为16个月的本人工资；
> (二)保留与用人单位的劳动关系，由用人单位安排适当工作。难以安排工作的，由用人单位按月发给伤残津贴，标准为：五级伤残为本人工资的70%，六级伤残为本人工资的60%，并由用人单位按照规定为其缴纳应缴纳的各项社会保险费。伤残津贴实际金额低于当地最低工资标准的，由用人单位补足差额。
> 经工伤职工本人提出，该职工可以与用人单位解除或者终止劳动关系，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

**《社会保险法》第三十九条**

> 第三十九条 因工伤发生的下列费用，按照国家规定由用人单位支付：
> （一）治疗工伤期间的工资福利；
> （二）五级、六级伤残职工按月领取的伤残津贴；
> （三）终止或者解除劳动合同时，应当享受的一次性伤残就业补助金。

### ELABORATES · ldhtf_ssl:36 → ldhtf:73

- A `ldhtf:73` · B `ldhtf_ssl:36` · ldhtf:73 cross 第 5 位（0.7839）、ldhtf_ssl:36 cross 第 4 位（0.7839） · `ELABORATES` `B->A` · 置信度 0.78 · `accepted`。B条细化了A条所规定的县级以上地方劳动行政部门对劳动合同制度实施的监督管理职责，明确了对违反劳动合同法和实施条例行为的投诉、举报应依照《劳动保障监察条例》处理的具体程序，属于对A条监督管理职责的程序性细化，且两条无冲突。

**《劳动合同法实施条例》第三十六条**

> 第三十六条 对违反劳动合同法和本条例的行为的投诉、举报，县级以上地方人民政府劳动行政部门依照《劳动保障监察条例》的规定处理。

**《劳动合同法》第七十三条**

> 第七十三条 国务院劳动行政部门负责全国劳动合同制度实施的监督管理。
> 县级以上地方人民政府劳动行政部门负责本行政区域内劳动合同制度实施的监督管理。
> 县级以上各级人民政府劳动行政部门在劳动合同制度实施的监督管理工作中，应当听取工会、企业方面代表以及有关行业主管部门的意见。

### ELABORATES · jieshi1:23 → ldzytjzcf:49

- A `jieshi1:23` · B `ldzytjzcf:49` · jieshi1:23 cross 第 1 位（0.7785） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。A条细化了B条撤销终局裁决案件的审理程序：明确中级法院应组成合议庭开庭审理，并规定在无新事实、证据或理由且合议庭认为不需要时可不开庭，同时补充调解及调解书强制执行程序，属于对B条撤销裁决审查程序的具体执行性规定，二者不冲突。

**《劳动争议解释（一）》第二十三条**

> 第二十三条 中级人民法院审理用人单位申请撤销终局裁决的案件，应当组成合议庭开庭审理。经过阅卷、调查和询问当事人，对没有新的事实、证据或者理由，合议庭认为不需要开庭审理的，可以不开庭审理。
> 中级人民法院可以组织双方当事人调解。达成调解协议的，可以制作调解书。一方当事人逾期不履行调解协议的，另一方可以申请人民法院强制执行。

**《劳动争议调解仲裁法》第四十九条**

> 第四十九条 用人单位有证据证明本法第四十七条规定的仲裁裁决有下列情形之一，可以自收到仲裁裁决书之日起三十日内向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决：
> （一）适用法律、法规确有错误的；
> （二）劳动争议仲裁委员会无管辖权的；
> （三）违反法定程序的；
> （四）裁决所根据的证据是伪造的；
> （五）对方当事人隐瞒了足以影响公正裁决的证据的；
> （六）仲裁员在仲裁该案时有索贿受贿、徇私舞弊、枉法裁决行为的。
> 人民法院经组成合议庭审查核实裁决有前款规定情形之一的，应当裁定撤销。
> 仲裁裁决被人民法院裁定撤销的，当事人可以自收到裁定书之日起十五日内就该劳动争议事项向人民法院提起诉讼。

### ELABORATES · jieshi1:46 → ldhtf_ssl:10

- A `ldhtf_ssl:10` · B `jieshi1:46` · ldhtf_ssl:10 cross 第 1 位（0.8774）、jieshi1:46 cross 第 1 位（0.8774） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。B条在A条工作年限合并计算规则基础上，进一步细化了适用情形：明确原单位未支付经济补偿时劳动者可请求合并计算，并列举了‘非因本人原因’的具体认定标准，属于对A条基础规则的具体化与执行性细化，二者不冲突。

**《劳动争议解释（一）》第四十六条**

> 第四十六条 劳动者非因本人原因从原用人单位被安排到新用人单位工作，原用人单位未支付经济补偿，劳动者依据劳动合同法第三十八条规定与新用人单位解除劳动合同，或者新用人单位向劳动者提出解除、终止劳动合同，在计算支付经济补偿或赔偿金的工作年限时，劳动者请求把在原用人单位的工作年限合并计算为新用人单位工作年限的，人民法院应予支持。
> 用人单位符合下列情形之一的，应当认定属于“劳动者非因本人原因从原用人单位被安排到新用人单位工作”：
> （一）劳动者仍在原工作场所、工作岗位工作，劳动合同主体由原用人单位变更为新用人单位；
> （二）用人单位以组织委派或任命形式对劳动者进行工作调动；
> （三）因用人单位合并、分立等原因导致劳动者工作调动；
> （四）用人单位及其关联企业与劳动者轮流订立劳动合同；
> （五）其他合理情形。

**《劳动合同法实施条例》第十条**

> 第十条 劳动者非因本人原因从原用人单位被安排到新用人单位工作的，劳动者在原用人单位的工作年限合并计算为新用人单位的工作年限。原用人单位已经向劳动者支付经济补偿的，新用人单位在依法解除、终止劳动合同计算支付经济补偿的工作年限时，不再计算劳动者在原用人单位的工作年限。

### ELABORATES · ldhtf_ssl:11 → ldhtf:3

- A `ldhtf:3` · B `ldhtf_ssl:11` · ldhtf:3 cross 第 5 位（0.8170） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。实施条例第十一条在无固定期限劳动合同订立协商中，明确要求双方按劳动合同法第三条的合法、公平、平等自愿、协商一致、诚实信用原则确定合同内容，并将协商不一致的处理指向第十八条，属于对第三条原则在具体订立程序中的细化执行，且两条不冲突。

**《劳动合同法实施条例》第十一条**

> 第十一条 除劳动者与用人单位协商一致的情形外，劳动者依照劳动合同法第十四条第二款的规定，提出订立无固定期限劳动合同的，用人单位应当与其订立无固定期限劳动合同。对劳动合同的内容，双方应当按照合法、公平、平等自愿、协商一致、诚实信用的原则协商确定；对协商不一致的内容，依照劳动合同法第十八条的规定执行。

**《劳动合同法》第三条**

> 第三条 订立劳动合同，应当遵循合法、公平、平等自愿、协商一致、诚实信用的原则。
> 依法订立的劳动合同具有约束力，用人单位与劳动者应当履行劳动合同约定的义务。

### ELABORATES · gsbxtl:39 → ldf:73

- A `gsbxtl:39` · B `ldf:73` · gsbxtl:39 cross 第 5 位（0.7422） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《劳动法》第七十三条规定劳动者因工伤残或患职业病依法享受社会保险待遇，并规定待遇条件和标准由法律法规规定；《工伤保险条例》第三十九条则具体细化了因工死亡情形下近亲属可领取的丧葬补助金、供养亲属抚恤金和一次性工亡补助金及其计算标准，属于对基础性社会保险待遇规定的具体化执行，二者不冲突且无显式引用。

**《工伤保险条例》第三十九条**

> 第三十九条 职工因工死亡，其近亲属按照下列规定从工伤保险基金领取丧葬补助金、供养亲属抚恤金和一次性工亡补助金：
> (一)丧葬补助金为6个月的统筹地区上年度职工月平均工资；
> (二)供养亲属抚恤金按照职工本人工资的一定比例发给由因工死亡职工生前提供主要生活来源、无劳动能力的亲属。标准为：配偶每月40%，其他亲属每人每月30%，孤寡老人或者孤儿每人每月在上述标准的基础上增加10%。核定的各供养亲属的抚恤金之和不应高于因工死亡职工生前的工资。供养亲属的具体范围由国务院社会保险行政部门规定；
> (三)一次性工亡补助金标准为上一年度全国城镇居民人均可支配收入的20倍。
> 伤残职工在停工留薪期内因工伤导致死亡的，其近亲属享受本条第一款规定的待遇。
> 一级至四级伤残职工在停工留薪期满后死亡的，其近亲属可以享受本条第一款第(一)项、第(二)项规定的待遇。

**《劳动法》第七十三条**

> 第七十三条 劳动者在下列情形下，依法享受社会保险待遇：
> （一）退休；
> （二）患病、负伤；
> （三）因工伤残或者患职业病；
> （四）失业；
> （五）生育。
> 劳动者死亡后，其遗属依法享受遗属津贴。
> 劳动者享受社会保险待遇的条件和标准由法律、法规规定。
> 劳动者享受的社会保险金必须按时足额支付。

### ELABORATES · shbxf:38 → gsbxtl:37

- A `gsbxtl:37` · B `shbxf:38` · gsbxtl:37 cross 第 3 位（0.7955） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付项目，其中明确包含一次性伤残补助金和终止或解除劳动合同时的一次性医疗补助金，为《工伤保险条例》第三十七条规定的七至十级伤残待遇中基金支付部分提供上位法依据和项目细化，二者不冲突且无显式引用，构成细化关系。

**《社会保险法》第三十八条**

> 第三十八条 因工伤发生的下列费用，按照国家规定从工伤保险基金中支付：
> （一）治疗工伤的医疗费用和康复费用；
> （二）住院伙食补助费；
> （三）到统筹地区以外就医的交通食宿费；
> （四）安装配置伤残辅助器具所需费用；
> （五）生活不能自理的，经劳动能力鉴定委员会确认的生活护理费；
> （六）一次性伤残补助金和一至四级伤残职工按月领取的伤残津贴；
> （七）终止或者解除劳动合同时，应当享受的一次性医疗补助金；
> （八）因工死亡的，其遗属领取的丧葬补助金、供养亲属抚恤金和因工死亡补助金；
> （九）劳动能力鉴定费。

**《工伤保险条例》第三十七条**

> 第三十七条 职工因工致残被鉴定为七级至十级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：七级伤残为13个月的本人工资，八级伤残为11个月的本人工资，九级伤残为9个月的本人工资，十级伤残为7个月的本人工资；
> (二)劳动、聘用合同期满终止，或者职工本人提出解除劳动、聘用合同的，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

### SANCTIONS · ldf:102 → ldf:22

- A `ldf:102` · B `ldf:22` · ldf:102 模型候选：该条规定劳动合同当事人可以约定保守用人单位商业秘密的有关事项，为保密义务提供依据，违反约定保密事项即对应本条罚则。 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条规定劳动者违反劳动合同约定保密事项造成用人单位经济损失的赔偿责任，B条规定劳动合同可约定保守商业秘密事项，A为违反B所设保密约定义务提供赔偿罚则。

**《劳动法》第一百零二条**

> 第一百零二条 劳动者违反本法规定的条件解除劳动合同或者违反劳动合同中约定的保密事项，对用人单位造成经济损失的，应当依法承担赔偿责任。

**《劳动法》第二十二条**

> 第二十二条 劳动合同当事人可以在劳动合同中约定保守用人单位商业秘密的有关事项。

### SANCTIONS · ldf:95 → ldf:65

- A `ldf:95` · B `ldf:65` · ldf:95 模型候选：规定用人单位应当对未成年工定期进行健康检查 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十五条规定用人单位违反女职工和未成年工保护规定（包括第六十五条定期健康检查义务）的行政责任与赔偿责任，罚则指向具体行为规范。

**《劳动法》第九十五条**

> 第九十五条 用人单位违反本法对女职工和未成年工的保护规定，侵害其合法权益的，由劳动行政部门责令改正，处以罚款；对女职工或者未成年工造成损害的，应当承担赔偿责任。

**《劳动法》第六十五条**

> 第六十五条 用人单位应当对未成年工定期进行健康检查。

### SANCTIONS · ldf:98 → ldf:16

- A `ldf:98` · B `ldf:16` · ldf:98 模型候选：该条第二款规定建立劳动关系应当订立劳动合同，是不得故意拖延不订立劳动合同的义务来源 · `SANCTIONS` `A->B` · 置信度 0.86 · `accepted`。A条规定用人单位违反本法规定条件解除劳动合同或故意拖延不订立劳动合同的法律责任（责令改正、赔偿责任），其中“故意拖延不订立劳动合同”的罚则指向B条“建立劳动关系应当订立劳动合同”的义务规范，属于对违反订立劳动合同义务的制裁。

**《劳动法》第九十八条**

> 第九十八条 用人单位违反本法规定的条件解除劳动合同或者故意拖延不订立劳动合同的，由劳动行政部门责令改正；对劳动者造成损害的，应当承担赔偿责任。

**《劳动法》第十六条**

> 第十六条 劳动合同是劳动者与用人单位确立劳动关系、明确双方权利和义务的协议。
> 建立劳动关系应当订立劳动合同。

### SANCTIONS · ldhtf_ssl:34 → ldhtf_ssl:6

- A `ldhtf_ssl:34` · B `ldhtf_ssl:6` · ldhtf_ssl:34 liability 第 6 位（0.8065） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条规定用人单位未按劳动合同法支付双倍工资或赔偿金时，劳动行政部门应责令支付，属于对未履行支付义务的行政责令后果；B条明确用人单位超过一个月不满一年未订立书面劳动合同应支付双倍工资的义务，A的责令支付罚则指向该义务规范。

**《劳动合同法实施条例》第三十四条**

> 第三十四条 用人单位依照劳动合同法的规定应当向劳动者每月支付两倍的工资或者应当向劳动者支付赔偿金而未支付的，劳动行政部门应当责令用人单位支付。

**《劳动合同法实施条例》第六条**

> 第六条 用人单位自用工之日起超过一个月不满一年未与劳动者订立书面劳动合同的，应当依照劳动合同法第八十二条的规定向劳动者每月支付两倍的工资，并与劳动者补订书面劳动合同；劳动者不与用人单位订立书面劳动合同的，用人单位应当书面通知劳动者终止劳动关系，并依照劳动合同法第四十七条的规定支付经济补偿。
> 前款规定的用人单位向劳动者每月支付两倍工资的起算时间为用工之日起满一个月的次日，截止时间为补订书面劳动合同的前一日。

### SANCTIONS · shbxf:87 → shbxf:64

- A `shbxf:87` · B `shbxf:64` · shbxf:87 模型候选：该条规定社会保险基金专款专用，任何组织和个人不得侵占或者挪用，骗取基金支出属于违反基金专款专用禁止的行为 · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。A条（第八十七条）规定骗取社会保险基金支出的法律责任，包括责令退回、罚款、解除服务协议及吊销执业资格；B条（第六十四条第二款）确立社会保险基金专款专用、任何组织和个人不得侵占或挪用的行为规范。A条针对骗取基金支出的违法行为设定罚则，可指向B条关于基金专款专用和不得侵占挪用的义务规范，构成罚则对行为规范的制裁关系。

**《社会保险法》第八十七条**

> 第八十七条 社会保险经办机构以及医疗机构、药品经营单位等社会保险服务机构以欺诈、伪造证明材料或者其他手段骗取社会保险基金支出的，由社会保险行政部门责令退回骗取的社会保险金，处骗取金额二倍以上五倍以下的罚款；属于社会保险服务机构的，解除服务协议；直接负责的主管人员和其他直接责任人员有执业资格的，依法吊销其执业资格。

**《社会保险法》第六十四条**

> 第六十四条 社会保险基金包括基本养老保险基金、基本医疗保险基金、工伤保险基金、失业保险基金和生育保险基金。除基本医疗保险基金与生育保险基金合并建账及核算外，其他各项社会保险基金按照社会保险险种分别建账，分账核算。社会保险基金执行国家统一的会计制度。
> 社会保险基金专款专用，任何组织和个人不得侵占或者挪用。
> 基本养老保险基金逐步实行全国统筹，其他社会保险基金逐步实行省级统筹，具体时间、步骤由国务院规定。

### SANCTIONS · gsbxtl:59 → gsbxtl:48

- A `gsbxtl:59` · B `gsbxtl:48` · gsbxtl:59 liability 第 2 位（0.7803）、gsbxtl:59 模型候选：该条规定经办机构应按时足额结算费用，是经办机构按时足额结算义务的明确规定 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第五十九条第二款规定经办机构不按时足额结算费用的，由社会保险行政部门责令改正，并赋予医疗机构、辅助器具配置机构解除服务协议的权利；这直接针对第四十八条第一款规定的经办机构按时足额结算费用的义务，属于违反该义务的法律责任与救济后果。

**《工伤保险条例》第五十九条**

> 第五十九条 医疗机构、辅助器具配置机构不按服务协议提供服务的，经办机构可以解除服务协议。
> 经办机构不按时足额结算费用的，由社会保险行政部门责令改正；医疗机构、辅助器具配置机构可以解除服务协议。

**《工伤保险条例》第四十八条**

> 第四十八条 经办机构按照协议和国家有关目录、标准对工伤职工医疗费用、康复费用、辅助器具费用的使用情况进行核查，并按时足额结算费用。

### SANCTIONS · shbxf:84 → shbxf:57

- A `shbxf:84` · B `shbxf:57` · shbxf:84 liability 第 6 位（0.8097）、shbxf:84 模型候选：该条第1款规定用人单位应当自成立之日起三十日内向社会保险经办机构申请办理社会保险登记，第2款规定变更或终止时的登记义务，是不办理社会保险登记罚则所制裁的登记义务规范。 · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。A条（第八十四条）规定用人单位不办理社会保险登记的法律责任（责令改正、罚款），其行为规范正是B条（第五十七条）规定的用人单位应在成立后三十日内申请办理社会保险登记的登记义务，罚则指向该义务规范。

**《社会保险法》第八十四条**

> 第八十四条 用人单位不办理社会保险登记的，由社会保险行政部门责令限期改正；逾期不改正的，对用人单位处应缴社会保险费数额一倍以上三倍以下的罚款，对其直接负责的主管人员和其他直接责任人员处五百元以上三千元以下的罚款。

**《社会保险法》第五十七条**

> 第五十七条 用人单位应当自成立之日起三十日内凭营业执照、登记证书或者单位印章，向当地社会保险经办机构申请办理社会保险登记。社会保险经办机构应当自收到申请之日起十五日内予以审核，发给社会保险登记证件。
> 用人单位的社会保险登记事项发生变更或者用人单位依法终止的，应当自变更或者终止之日起三十日内，到社会保险经办机构办理变更或者注销社会保险登记。
> 市场监督管理部门、民政部门和机构编制管理机关应当及时向社会保险经办机构通报用人单位的成立、终止情况，公安机关应当及时向社会保险经办机构通报个人的出生、死亡以及户口登记、迁移、注销等情况。

### SANCTIONS · ldf:95 → ldf:60

- A `ldf:95` · B `ldf:60` · ldf:95 模型候选：规定不得安排女职工经期从事高处、低温、冷水作业和第三级体力劳动强度劳动 · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十五条规定用人单位违反女职工和未成年工保护规定应承担责令改正、罚款及赔偿责任，属于对第六十条所设禁止安排女职工经期从事特定作业这一行为规范的法律责任追究，罚则指向行为规范。

**《劳动法》第九十五条**

> 第九十五条 用人单位违反本法对女职工和未成年工的保护规定，侵害其合法权益的，由劳动行政部门责令改正，处以罚款；对女职工或者未成年工造成损害的，应当承担赔偿责任。

**《劳动法》第六十条**

> 第六十条 不得安排女职工在经期从事高处、低温、冷水作业和国家规定的第三级体力劳动强度的劳动。

### SANCTIONS · shbxf:94 → shbxf:69

- A `shbxf:94` · B `shbxf:69` · shbxf:94 模型候选：该条规定社会保险基金不得违规投资运营、不得用于平衡其他政府预算等禁止性义务，违反可能构成犯罪。 · `SANCTIONS` `A->B` · 置信度 0.72 · `accepted`。第九十四条规定违反本法构成犯罪的刑事责任，属于法律责任条款；第六十九条第二款明确禁止社会保险基金违规投资运营、平衡其他政府预算、挪作其他用途等行为规范，第九十四条的刑事罚则可指向该禁止性行为规范。

**《社会保险法》第九十四条**

> 第九十四条 违反本法规定，构成犯罪的，依法追究刑事责任。

**《社会保险法》第六十九条**

> 第六十九条 社会保险基金在保证安全的前提下，按照国务院规定投资运营实现保值增值。
> 社会保险基金不得违规投资运营，不得用于平衡其他政府预算，不得用于兴建、改建办公场所和支付人员经费、运行费用、管理费用，或者违反法律、行政法规规定挪作其他用途。

### SANCTIONS · shbxf:89 → shbxf:68

- A `shbxf:89` · B `shbxf:68` · shbxf:89 模型候选：该条规定社会保险基金存入财政专户，对应罚则第二项未将基金存入财政专户。 · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第八十九条对未将社会保险基金存入财政专户的行为规定了责令改正、赔偿责任和处分等法律后果，该行为规范由第六十八条设定（社会保险基金存入财政专户），罚则指向行为规范。

**《社会保险法》第八十九条**

> 第八十九条 社会保险经办机构及其工作人员有下列行为之一的，由社会保险行政部门责令改正；给社会保险基金、用人单位或者个人造成损失的，依法承担赔偿责任；对直接负责的主管人员和其他直接责任人员依法给予处分：
> （一）未履行社会保险法定职责的；
> （二）未将社会保险基金存入财政专户的；
> （三）克扣或者拒不按时支付社会保险待遇的；
> （四）丢失或者篡改缴费记录、享受社会保险待遇记录等社会保险数据、个人权益记录的；
> （五）有违反社会保险法律、法规的其他行为的。

**《社会保险法》第六十八条**

> 第六十八条 社会保险基金存入财政专户，具体管理办法由国务院规定。

### SANCTIONS · shbxf:93 → shbxf:79

- A `shbxf:93` · B `shbxf:79` · shbxf:93 模型候选：该条规定社会保险行政部门对社会保险基金收支、管理和投资运营的监督检查职责及措施，监督中滥用职权、玩忽职守、徇私舞弊违反该职责 · `SANCTIONS` `A->B` · 置信度 0.72 · `accepted`。第九十三条对国家工作人员在社保管理、监督工作中的滥用职权、玩忽职守、徇私舞弊行为规定处分责任，而第七十九条为社会保险行政部门设定监督检查职责与措施；前者是对后者所涉监督职责违反的纪律法律责任，属于罚则指向行为规范。

**《社会保险法》第九十三条**

> 第九十三条 国家工作人员在社会保险管理、监督工作中滥用职权、玩忽职守、徇私舞弊的，依法给予处分。

**《社会保险法》第七十九条**

> 第七十九条 社会保险行政部门对社会保险基金的收支、管理和投资运营情况进行监督检查，发现存在问题的，应当提出整改建议，依法作出处理决定或者向有关行政部门提出处理建议。社会保险基金检查结果应当定期向社会公布。
> 社会保险行政部门对社会保险基金实施监督检查，有权采取下列措施：
> （一）查阅、记录、复制与社会保险基金收支、管理和投资运营相关的资料，对可能被转移、隐匿或者灭失的资料予以封存；
> （二）询问与调查事项有关的单位和个人，要求其对与调查事项有关的问题作出说明、提供有关证明材料；
> （三）对隐匿、转移、侵占、挪用社会保险基金的行为予以制止并责令改正。

### SANCTIONS · ldf:104 → shbxf:69

- A `shbxf:69` · B `ldf:104` · shbxf:69 cross 第 4 位（0.7198） · `SANCTIONS` `B->A` · 置信度 0.82 · `accepted`。A条禁止违规投资运营及挪用社会保险基金等行为；B条针对国家工作人员和社会保险基金经办机构工作人员挪用社会保险基金构成犯罪的情形规定刑事责任，属于对违反A条禁止性义务的罚则。

**《劳动法》第一百零四条**

> 第一百零四条 国家工作人员和社会保险基金经办机构的工作人员挪用社会保险基金，构成犯罪的，依法追究刑事责任。

**《社会保险法》第六十九条**

> 第六十九条 社会保险基金在保证安全的前提下，按照国务院规定投资运营实现保值增值。
> 社会保险基金不得违规投资运营，不得用于平衡其他政府预算，不得用于兴建、改建办公场所和支付人员经费、运行费用、管理费用，或者违反法律、行政法规规定挪作其他用途。
