# 阶段 2B 试点抽取核对

共 95 条法条。

## 20 题标准法条两跳连通性

边可双向遍历，箭头标记原始方向。路径最多两条边。可经全语料的法条或试点图谱中间节点。
纯引用基线在同一口径下只用 CITES。扩充图使用 CITES、ELABORATES、SANCTIONS 及同类中间节点边。

| 题号 | 标准法条对 | 仅 CITES | 扩充图 | 增加 |
|---|---:|---:|---:|---:|
| C01 | 6 | 2 | 2 | 0 |
| C02 | 6 | 0 | 6 | 6 |
| C03 | 3 | 3 | 3 | 0 |
| C04 | 3 | 3 | 3 | 0 |
| C05 | 1 | 0 | 1 | 1 |
| C06 | 6 | 5 | 6 | 1 |
| C07 | 6 | 2 | 6 | 4 |
| C08 | 3 | 0 | 3 | 3 |
| C09 | 6 | 5 | 5 | 0 |
| C10 | 6 | 0 | 4 | 4 |
| C11 | 3 | 0 | 1 | 1 |
| C12 | 3 | 3 | 3 | 0 |
| C13 | 3 | 0 | 1 | 1 |
| C14 | 3 | 1 | 2 | 1 |
| C15 | 6 | 0 | 5 | 5 |
| C16 | 3 | 1 | 3 | 2 |
| C17 | 3 | 3 | 3 | 0 |
| C18 | 6 | 0 | 4 | 4 |
| C19 | 1 | 0 | 1 | 1 |
| C20 | 6 | 6 | 6 | 0 |
| 合计 | 83 | 34 | 68 | 34 |

### C01

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:21` ↔ `ldhtf:39` | `ldhtf:21 —CITES→ ldhtf:39` | `ldhtf:21 —CITES→ ldhtf:39`<br>`ldhtf:21 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:39`<br>`ldhtf:21 —PROVIDES→ Consequence:用人单位解除劳动合同 ←PROVIDES— ldhtf:39` |
| `ldhtf:21` ↔ `ldhtf:87` | — | — |
| `ldhtf:21` ↔ `ldhtf:47` | — | — |
| `ldhtf:39` ↔ `ldhtf:87` | — | — |
| `ldhtf:39` ↔ `ldhtf:47` | — | — |
| `ldhtf:87` ↔ `ldhtf:47` | `ldhtf:87 —CITES→ ldhtf:47` | `ldhtf:87 —CITES→ ldhtf:47`<br>`ldhtf:87 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf:47` |

### C02

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:19` ↔ `ldhtf:83` | — | `ldhtf:19 ←SANCTIONS— ldhtf:83`<br>`ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:83`<br>`ldhtf:19 —ELABORATES→ ldf:21 ←SANCTIONS— ldhtf:83` |
| `ldhtf:19` ↔ `ldhtf_ssl:15` | — | `ldhtf:19 ←ELABORATES— ldhtf_ssl:15`<br>`ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf_ssl:15` |
| `ldhtf:19` ↔ `ldhtf:20` | — | `ldhtf:19 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20`<br>`ldhtf:19 ←ELABORATES— ldhtf_ssl:15 —ELABORATES→ ldhtf:20` |
| `ldhtf:83` ↔ `ldhtf_ssl:15` | — | `ldhtf:83 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf_ssl:15`<br>`ldhtf:83 —SANCTIONS→ ldhtf:19 ←ELABORATES— ldhtf_ssl:15` |
| `ldhtf:83` ↔ `ldhtf:20` | — | `ldhtf:83 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20` |
| `ldhtf_ssl:15` ↔ `ldhtf:20` | — | `ldhtf_ssl:15 —ELABORATES→ ldhtf:20`<br>`ldhtf_ssl:15 —ABOUT→ Concept:最低工资标准 ←ABOUT— ldhtf:20`<br>`ldhtf_ssl:15 —ABOUT→ Concept:试用期 ←ABOUT— ldhtf:20`<br>`ldhtf_ssl:15 —APPLIES_WHEN→ Situation:劳动者在试用期提供劳动 ←APPLIES_WHEN— ldhtf:20` |

### C03

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:42` ↔ `ldhtf:45` | `ldhtf:42 ←CITES— ldhtf:45` | `ldhtf:42 ←CITES— ldhtf:45`<br>`ldhtf:42 ←CITES— jieshi2:8 —ELABORATES→ ldhtf:45` |
| `ldhtf:42` ↔ `jieshi2:8` | `ldhtf:42 ←CITES— jieshi2:8` | `ldhtf:42 ←CITES— jieshi2:8`<br>`ldhtf:42 ←CITES— ldhtf:45 ←ELABORATES— jieshi2:8` |
| `ldhtf:45` ↔ `jieshi2:8` | `ldhtf:45 —CITES→ ldhtf:42 ←CITES— jieshi2:8` | `ldhtf:45 ←ELABORATES— jieshi2:8`<br>`ldhtf:45 —ABOUT→ Concept:劳动合同续延 ←ABOUT— jieshi2:8`<br>`ldhtf:45 —APPLIES_WHEN→ Situation:劳动合同期满 ←APPLIES_WHEN— jieshi2:8`<br>`ldhtf:45 —CITES→ ldhtf:42 ←CITES— jieshi2:8` |

### C04

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:14` ↔ `jieshi2:10` | `ldhtf:14 ←CITES— jieshi2:10` | `ldhtf:14 ←CITES— jieshi2:10`<br>`ldhtf:14 —ABOUT→ Concept:固定期限劳动合同 ←ABOUT— jieshi2:10`<br>`ldhtf:14 ←CITES— ldhtf_ssl:11 ←ELABORATES— jieshi2:10` |
| `ldhtf:14` ↔ `ldhtf_ssl:11` | `ldhtf:14 ←CITES— ldhtf_ssl:11` | `ldhtf:14 ←CITES— ldhtf_ssl:11`<br>`ldhtf:14 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf_ssl:11`<br>`ldhtf:14 ←CITES— jieshi2:10 —ELABORATES→ ldhtf_ssl:11`<br>`ldhtf:14 —GOVERNS→ Procedure:协商 ←GOVERNS— ldhtf_ssl:11` |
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
| `ldhtf:82` ↔ `ldhtf_ssl:7` | `ldhtf:82 ←CITES— ldhtf_ssl:7` | `ldhtf:82 ←CITES— ldhtf_ssl:7`<br>`ldhtf:82 —ABOUT→ Concept:二倍工资 ←ABOUT— ldhtf_ssl:7`<br>`ldhtf:82 —ABOUT→ Concept:无固定期限劳动合同 ←ABOUT— ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:6 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:7 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 ←ELABORATES— jieshi2:9 —ELABORATES→ ldhtf_ssl:7`<br>`ldhtf:82 —PROVIDES→ Consequence:用人单位向劳动者每月支付二倍工资 ←PROVIDES— ldhtf_ssl:7`<br>`ldhtf:82 —SANCTIONS→ ldhtf:10 ←ELABORATES— ldhtf_ssl:7` |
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
| `ldhtf:40` ↔ `ldhtf:46` | `ldhtf:40 ←CITES— ldhtf:46` | `ldhtf:40 ←CITES— ldhtf:46`<br>`ldhtf:40 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:46` |
| `ldhtf_ssl:31` ↔ `ldhtf:46` | `ldhtf_ssl:31 —CITES→ ldhtf:46` | `ldhtf_ssl:31 —CITES→ ldhtf:46`<br>`ldhtf_ssl:31 —ABOUT→ Concept:经济补偿 ←ABOUT— ldhtf:46` |

### C10

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:63` ↔ `ldhtf:66` | — | `ldhtf:63 ←SANCTIONS— ldhtf_ssl:35 —SANCTIONS→ ldhtf:66` |
| `ldhtf:63` ↔ `ldhtf_ssl:35` | — | `ldhtf:63 ←SANCTIONS— ldhtf_ssl:35` |
| `ldhtf:63` ↔ `ldhtf:92` | — | — |
| `ldhtf:66` ↔ `ldhtf_ssl:35` | — | `ldhtf:66 ←SANCTIONS— ldhtf_ssl:35`<br>`ldhtf:66 —ABOUT→ Concept:劳务派遣用工 ←ABOUT— ldhtf_ssl:35` |
| `ldhtf:66` ↔ `ldhtf:92` | — | — |
| `ldhtf_ssl:35` ↔ `ldhtf:92` | — | `ldhtf_ssl:35 —ABOUT→ Concept:连带赔偿责任 ←ABOUT— ldhtf:92`<br>`ldhtf_ssl:35 —APPLIES_WHEN→ Situation:用工单位给被派遣劳动者造成损害 ←APPLIES_WHEN— ldhtf:92`<br>`ldhtf_ssl:35 —APPLIES_WHEN→ Situation:用工单位违反劳务派遣规定 ←APPLIES_WHEN— ldhtf:92`<br>`ldhtf_ssl:35 —GOVERNS→ Procedure:劳动保障监察 ←GOVERNS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:59 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:62 ←SANCTIONS— ldhtf:92`<br>`ldhtf_ssl:35 —SANCTIONS→ ldhtf:65 ←SANCTIONS— ldhtf:92` |

### C11

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldf:41` ↔ `ldf:44` | — | `ldf:41 —ABOUT→ Concept:延长工作时间 ←ABOUT— ldf:44` |
| `ldf:41` ↔ `jieshi1:42` | — | — |
| `ldf:44` ↔ `jieshi1:42` | — | — |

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
| `gsbxtl:14` ↔ `gsbxtl:17` | — | `gsbxtl:14 —APPLIES_WHEN→ Situation:职工患职业病 ←APPLIES_WHEN— gsbxtl:17` |
| `gsbxtl:16` ↔ `gsbxtl:17` | — | — |

### C15

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `gsbxtl:33` ↔ `gsbxtl:37` | — | — |
| `gsbxtl:33` ↔ `shbxf:38` | — | `gsbxtl:33 —GOVERNS→ Procedure:劳动能力鉴定 ←GOVERNS— shbxf:38` |
| `gsbxtl:33` ↔ `shbxf:39` | — | `gsbxtl:33 ←ELABORATES— shbxf:39` |
| `gsbxtl:37` ↔ `shbxf:38` | — | `gsbxtl:37 ←ELABORATES— shbxf:38` |
| `gsbxtl:37` ↔ `shbxf:39` | — | `gsbxtl:37 —ABOUT→ Concept:一次性伤残就业补助金 ←ABOUT— shbxf:39`<br>`gsbxtl:37 —PROVIDES→ Consequence:用人单位支付一次性伤残就业补助金 ←PROVIDES— shbxf:39` |
| `shbxf:38` ↔ `shbxf:39` | — | `shbxf:38 —ABOUT→ Concept:工伤保险待遇 ←ABOUT— shbxf:39`<br>`shbxf:38 —APPLIES_WHEN→ Situation:劳动者终止或解除劳动合同 ←APPLIES_WHEN— shbxf:39` |

### C16

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `shbxf:41` ↔ `shbxf:63` | `shbxf:41 —CITES→ shbxf:63` | `shbxf:41 —CITES→ shbxf:63`<br>`shbxf:41 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— shbxf:63` |
| `shbxf:41` ↔ `gsbxtl:62` | — | `shbxf:41 —APPLIES_WHEN→ Situation:用人单位未参加工伤保险职工发生工伤 ←APPLIES_WHEN— gsbxtl:62`<br>`shbxf:41 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— gsbxtl:62` |
| `shbxf:63` ↔ `gsbxtl:62` | — | `shbxf:63 —GOVERNS→ Procedure:社会保险费征缴 ←GOVERNS— gsbxtl:62` |

### C17

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldhtf:38` ↔ `ldhtf:46` | `ldhtf:38 ←CITES— ldhtf:46` | `ldhtf:38 ←CITES— ldhtf:46`<br>`ldhtf:38 —ABOUT→ Concept:劳动合同解除 ←ABOUT— ldhtf:46`<br>`ldhtf:38 ←CITES— jieshi1:46 —ELABORATES→ ldhtf:46`<br>`ldhtf:38 ←CITES— jieshi2:19 —ELABORATES→ ldhtf:46` |
| `ldhtf:38` ↔ `jieshi2:19` | `ldhtf:38 ←CITES— jieshi2:19` | `ldhtf:38 ←CITES— jieshi2:19`<br>`ldhtf:38 —APPLIES_WHEN→ Situation:用人单位未依法为劳动者缴纳社会保险费 ←APPLIES_WHEN— jieshi2:19`<br>`ldhtf:38 ←CITES— ldhtf:46 ←ELABORATES— jieshi2:19` |
| `ldhtf:46` ↔ `jieshi2:19` | `ldhtf:46 —CITES→ ldhtf:38 ←CITES— jieshi2:19` | `ldhtf:46 ←ELABORATES— jieshi2:19`<br>`ldhtf:46 —CITES→ ldhtf:38 ←CITES— jieshi2:19` |

### C18

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `shbxf:45` ↔ `shbxf:46` | — | `shbxf:45 —ABOUT→ Concept:失业保险金 ←ABOUT— shbxf:46` |
| `shbxf:45` ↔ `shbxf:50` | — | `shbxf:45 —APPLIES_WHEN→ Situation:劳动者已进行失业登记并有求职要求 ←APPLIES_WHEN— shbxf:50`<br>`shbxf:45 —GOVERNS→ Procedure:失业保险金申领 ←GOVERNS— shbxf:50`<br>`shbxf:45 —GOVERNS→ Procedure:失业登记 ←GOVERNS— shbxf:50` |
| `shbxf:45` ↔ `ldhtf:50` | — | — |
| `shbxf:46` ↔ `shbxf:50` | — | `shbxf:46 —ABOUT→ Concept:失业保险金领取期限 ←ABOUT— shbxf:50` |
| `shbxf:46` ↔ `ldhtf:50` | — | — |
| `shbxf:50` ↔ `ldhtf:50` | — | `shbxf:50 —ABOUT→ Concept:劳动合同解除或终止证明 ←ABOUT— ldhtf:50`<br>`shbxf:50 —APPLIES_WHEN→ Situation:用人单位解除或终止劳动合同 ←APPLIES_WHEN— ldhtf:50`<br>`shbxf:50 —PROVIDES→ Consequence:用人单位出具解除或终止劳动合同证明 ←PROVIDES— ldhtf:50` |

### C19

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldzytjzcf:27` ↔ `jieshi2:20` | — | `ldzytjzcf:27 ←ELABORATES— jieshi2:20`<br>`ldzytjzcf:27 —GOVERNS→ Procedure:劳动仲裁 ←GOVERNS— jieshi2:20` |

### C20

| 法条对 | 仅 CITES 路径 | 扩充图路径 |
|---|---|---|
| `ldzytjzcf:47` ↔ `ldzytjzcf:48` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48` |
| `ldzytjzcf:47` ↔ `ldzytjzcf:49` | `ldzytjzcf:47 ←CITES— ldzytjzcf:49` | `ldzytjzcf:47 ←CITES— ldzytjzcf:49` |
| `ldzytjzcf:47` ↔ `jieshi1:21` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48 ←CITES— jieshi1:21`<br>`ldzytjzcf:47 ←CITES— ldzytjzcf:49 ←CITES— jieshi1:21` | `ldzytjzcf:47 ←CITES— ldzytjzcf:48 ←CITES— jieshi1:21`<br>`ldzytjzcf:47 ←CITES— ldzytjzcf:49 ←CITES— jieshi1:21` |
| `ldzytjzcf:48` ↔ `ldzytjzcf:49` | `ldzytjzcf:48 ←CITES— jieshi1:21 —CITES→ ldzytjzcf:49`<br>`ldzytjzcf:48 —CITES→ ldzytjzcf:47 ←CITES— ldzytjzcf:49` | `ldzytjzcf:48 ←CITES— jieshi1:21 —CITES→ ldzytjzcf:49`<br>`ldzytjzcf:48 —CITES→ ldzytjzcf:47 ←CITES— ldzytjzcf:49`<br>`ldzytjzcf:48 —GOVERNS→ Procedure:诉讼 ←GOVERNS— ldzytjzcf:49` |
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

- A `ldhtf:4` · B `ldf:4` · ldhtf:4 cross 第 1 位（0.8582） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。《劳动合同法》第四条在《劳动法》第四条要求用人单位依法建立和完善规章制度的基础上，进一步细化了直接涉及劳动者切身利益的规章制度的制定程序（职工代表大会或全体职工讨论、与工会或职工代表平等协商确定）、实施中的修改完善机制以及公示或告知义务，属于对基础条文的具体化执行，且两条不冲突。
- A `ldhtf:4` · B `ldzytjzcf:4` · ldhtf:4 cross 第 2 位（0.7666） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位建立规章制度及民主程序、公示义务；B条规定劳动争议发生后劳动者协商和解的权利。两者主题不同，无显式引用，且不存在细化、替代或罚则关系。
- A `ldhtf:4` · B `ldf:33` · ldhtf:4 cross 第 3 位（0.7658） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位制定直接涉及劳动者切身利益的规章制度或重大事项时须经职工代表大会或全体职工讨论、与工会或职工代表平等协商确定，并须公示或告知；B条规定企业职工一方与企业可签订集体合同，草案须提交职工代表大会或全体职工讨论通过。两者主题相近但规范对象不同：A针对用人单位内部劳动规章制度的制定程序，B针对集体合同的签订程序，二者不构成同一事项上新旧法或特别法与一般法的替代关系，B也未细化或执行A，且无违反A义务的罚则规定，故无法确立所列关系。
- A `ldhtf:4` · B `ldf:89` · ldhtf:4 cross 第 4 位（0.7603） · `SANCTIONS` `B->A` · 置信度 0.82 · `accepted`。《劳动法》第八十九条规定用人单位制定的劳动规章制度违反法律、法规规定时的行政责任（警告、责令改正）和赔偿责任，指向《劳动合同法》第四条关于用人单位应当依法建立和完善劳动规章制度、制定涉及劳动者切身利益规章制度须经民主程序并公示告知的义务规范，属于对违反规章制度合法性义务的罚则。
- A `ldhtf:4` · B `ldf:30` · ldhtf:4 cross 第 5 位（0.7538） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位建立规章制度及制定、修改涉及劳动者切身利益事项的民主程序和公示告知义务；B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助。两者主题不同，无显式引用，不构成细化或替代；B条并非针对违反A条行为的罚则或赔偿责任，故无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:4", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "直接涉及劳动者切身利益的规章制度或者重大事项", "role": "define", "paragraph": 2, "item": null, "evidence": "直接涉及劳动者切身利益的规章制度或者重大事项"}}`
- `{"article": "ldhtf:4", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位公示直接涉及劳动者切身利益的规章制度", "bearers": ["用人单位"], "paragraph": 4, "item": null, "evidence": "用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示", "polarity": "positive"}}`
- `{"article": "ldhtf:4", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位告知劳动者直接涉及劳动者切身利益的规章制度", "bearers": ["用人单位"], "paragraph": 4, "item": null, "evidence": "用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者", "polarity": "positive"}}`

## 《劳动合同法》第十四条 · `ldhtf:14`

入样依据：C04、C07。

### 原文

> 第十四条 无固定期限劳动合同，是指用人单位与劳动者约定无确定终止时间的劳动合同。
> 用人单位与劳动者协商一致，可以订立无固定期限劳动合同。有下列情形之一，劳动者提出或者同意续订、订立劳动合同的，除劳动者提出订立固定期限劳动合同外，应当订立无固定期限劳动合同：
> （一）劳动者在该用人单位连续工作满十年的；
> （二）用人单位初次实行劳动合同制度或者国有企业改制重新订立劳动合同时，劳动者在该用人单位连续工作满十年且距法定退休年龄不足十年的；
> （三）连续订立二次固定期限劳动合同，且劳动者没有本法第三十九条和第四十条第一项、第二项规定的情形，续订劳动合同的。
> 用人单位自用工之日起满一年不与劳动者订立书面劳动合同的，视为用人单位与劳动者已订立无固定期限劳动合同。

### 节点与边

- `SUPERSEDES` `ldhtf:14` → `ldf:20` · `{"source_article": "ldhtf:14", "reason": "《劳动合同法》第十四条第二款放宽并细化了无固定期限劳动合同的强制订立情形，其中连续工作满十年的情形不再以双方同意续延为前提，与《劳动法》第二十条第二款就同一事项的规定不一致；依新法优于旧法，在该范围内优先适用第十四条，第二十条第二款在范围外仍可适用。", "confidence": 0.82, "scope": "用人单位与劳动者连续订立二次固定期限劳动合同后续订、以及用工满一年未订立书面劳动合同的情形下应当订立无固定期限劳动合同；就劳动者在同一用人单位连续工作满十年且双方同意续延劳动合同的情形，A第十四条第二款第（一）项以劳动者提出或同意续订即应订立无固定期限劳动合同替代B第二十条第二款要求双方同意续延且劳动者提出的条件"}`
- `ELABORATES` `jieshi2:11` → `ldhtf:14` · `{"source_article": "jieshi2:11", "reason": "解释（二）第十一条第二款针对符合订立无固定期限劳动合同情形，明确劳动者可请求以原条件订立无固定期限劳动合同并获法院支持，为劳动合同法第十四条规定的应当订立无固定期限劳动合同情形增添了司法救济程序与'原条件'标准，属细化执行，且无冲突。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:82` → `ldhtf:14` · `{"source_article": "ldhtf:82", "reason": "第八十二条第二款规定用人单位违反本法规定不订立无固定期限劳动合同的，应自应订立之日起每月支付二倍工资，这是对第十四条第二款、第三款所设应当订立无固定期限劳动合同义务的法定赔偿责任，罚则指向行为规范。", "confidence": 0.93}`
- `ABOUT` `ldhtf:14` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「无固定期限劳动合同，是指用人单位与劳动者约定无确定终止时间的劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `ABOUT` `ldhtf:14` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「应当订立无固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `ABOUT` `ldhtf:14` → `Concept:固定期限劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「劳动者提出订立固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "固定期限劳动合同", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:14` → `Situation:用人单位与劳动者协商一致订立无固定期限劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与劳动者协商一致，可以订立无固定期限劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位与劳动者协商一致订立无固定期限劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:14` → `Situation:劳动者在该用人单位连续工作满十年` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者在该用人单位连续工作满十年的」
  - 节点 `{"label": "Situation", "name": "劳动者在该用人单位连续工作满十年", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:14` → `Situation:连续订立二次固定期限劳动合同后续订劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「连续订立二次固定期限劳动合同，且劳动者没有本法第三十九条和第四十条第一项、第二项规定的情形，续订劳动合同的」
  - 节点 `{"label": "Situation", "name": "连续订立二次固定期限劳动合同后续订劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:14` → `Situation:用人单位自用工之日起满一年未订立书面劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位自用工之日起满一年不与劳动者订立书面劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位自用工之日起满一年未订立书面劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:14` → `Consequence:用人单位与劳动者订立无固定期限劳动合同` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当订立无固定期限劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位与劳动者订立无固定期限劳动合同", "aliases": [], "bearers": ["劳动者", "用人单位"]}`
- `GOVERNS` `ldhtf:14` → `Procedure:协商` · `{"source_article": "ldhtf:14", "paragraph": 2, "item": null}`
  - 证据「用人单位与劳动者协商一致」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`

### 法条对候选判定

- A `ldhtf:14` · B `ldf:20` · ldhtf:14 cross 第 1 位（0.8994） · `SUPERSEDES` `A->B` · 置信度 0.82 · `accepted`。《劳动合同法》第十四条第二款放宽并细化了无固定期限劳动合同的强制订立情形，其中连续工作满十年的情形不再以双方同意续延为前提，与《劳动法》第二十条第二款就同一事项的规定不一致；依新法优于旧法，在该范围内优先适用第十四条，第二十条第二款在范围外仍可适用。 范围：用人单位与劳动者连续订立二次固定期限劳动合同后续订、以及用工满一年未订立书面劳动合同的情形下应当订立无固定期限劳动合同；就劳动者在同一用人单位连续工作满十年且双方同意续延劳动合同的情形，A第十四条第二款第（一）项以劳动者提出或同意续订即应订立无固定期限劳动合同替代B第二十条第二款要求双方同意续延且劳动者提出的条件
- A `ldhtf:14` · B `ldhtf_ssl:19` · ldhtf:14 cross 第 2 位（0.8378） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定无固定期限劳动合同的定义及应当订立的情形，B条列举用人单位可解除各类劳动合同的法定情形，二者主题分别为合同订立与合同解除，不存在替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:14` · B `jieshi2:11` · ldhtf:14 cross 第 3 位（0.8313） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。解释（二）第十一条第二款针对符合订立无固定期限劳动合同情形，明确劳动者可请求以原条件订立无固定期限劳动合同并获法院支持，为劳动合同法第十四条规定的应当订立无固定期限劳动合同情形增添了司法救济程序与'原条件'标准，属细化执行，且无冲突。
- A `ldhtf:14` · B `ldhtf_ssl:18` · ldhtf:14 cross 第 4 位（0.8248） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定无固定期限劳动合同的定义、应当订立的情形及视为订立规则；B条列举劳动者可以解除各类劳动合同的情形。二者主题不同，B条未细化A条，A条也未规定违反B条的法律责任，且无显式引用或替代关系。
- A `ldhtf:14` · B `jieshi2:8` · ldhtf:14 cross 第 5 位（0.8178） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定无固定期限劳动合同的定义及应当订立的情形，B条规定劳动合同期满时特定情形下期限自动续延且不属于未订立书面劳动合同，二者主题不同，B未细化或替代A，也不构成对A行为规范的罚则。
- A `ldhtf:82` · B `ldhtf:14` · ldhtf:82 liability 第 8 位（0.8102） · `SANCTIONS` `A->B` · 置信度 0.93 · `accepted`。第八十二条第二款规定用人单位违反本法规定不订立无固定期限劳动合同的，应自应订立之日起每月支付二倍工资，这是对第十四条第二款、第三款所设应当订立无固定期限劳动合同义务的法定赔偿责任，罚则指向行为规范。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "用人单位初次实行劳动合同制度时劳动者连续工作满十年且距退休不足十年", "actors": ["用人单位", "劳动者"], "paragraph": 2, "item": 2, "evidence": "用人单位初次实行劳动合同制度或者国有企业改制重新订立劳动合同时，劳动者在该用人单位连续工作满十年且距法定退休年龄不足十年的"}}`
- `{"article": "ldhtf:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "国有企业改制重新订立劳动合同时劳动者连续工作满十年且距退休不足十年", "actors": ["用人单位", "劳动者"], "paragraph": 2, "item": 2, "evidence": "用人单位初次实行劳动合同制度或者国有企业改制重新订立劳动合同时，劳动者在该用人单位连续工作满十年且距法定退休年龄不足十年的"}}`
- `{"article": "ldhtf:14", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "视为用人单位与劳动者已订立无固定期限劳动合同", "bearers": ["用人单位", "劳动者"], "polarity": "positive", "paragraph": 3, "item": null, "evidence": "视为用人单位与劳动者已订立无固定期限劳动合同"}}`

## 《劳动合同法》第十九条 · `ldhtf:19`

入样依据：C02。

### 原文

> 第十九条 劳动合同期限三个月以上不满一年的，试用期不得超过一个月；劳动合同期限一年以上不满三年的，试用期不得超过二个月；三年以上固定期限和无固定期限的劳动合同，试用期不得超过六个月。
> 同一用人单位与同一劳动者只能约定一次试用期。
> 以完成一定工作任务为期限的劳动合同或者劳动合同期限不满三个月的，不得约定试用期。
> 试用期包含在劳动合同期限内。劳动合同仅约定试用期的，试用期不成立，该期限为劳动合同期限。

### 节点与边

- `ELABORATES` `ldhtf:19` → `ldf:21` · `{"source_article": "ldhtf:19", "reason": "《劳动合同法》第十九条在《劳动法》第二十一条“试用期最长不得超过六个月”的基础上，按劳动合同期限分档设定具体上限，并补充约定次数限制、禁止约定情形及试用期与合同期限关系等要件，属于对试用期规则的具体细化，二者不冲突。", "confidence": 0.9}`
- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:19` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条细化了劳动合同法第十九条所设试用期制度中的工资保障标准，明确试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于当地最低工资标准，属于对试用期条款的具体执行性规定，二者不冲突。", "confidence": 0.86}`
- `SANCTIONS` `ldhtf:83` → `ldhtf:19` · `{"source_article": "ldhtf:83", "reason": "第八十三条规定了用人单位违反本法关于试用期约定规定的法律责任：责令改正，并对已履行的超过法定试用期的期间支付赔偿金。第十九条设定了试用期上限、次数限制及禁止约定试用期的情形等行为规范。第八十三条的罚则正指向违反第十九条这些试用期约定限制的行为，属于对违反行为规范的赔偿责任规定。", "confidence": 0.95}`
- `ABOUT` `ldhtf:19` → `Concept:试用期` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「试用期不得超过一个月」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `ABOUT` `ldhtf:19` → `Concept:固定期限劳动合同` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「三年以上固定期限」
  - 节点 `{"label": "Concept", "name": "固定期限劳动合同", "aliases": []}`
- `ABOUT` `ldhtf:19` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「无固定期限的劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:劳动合同期限三个月以上不满一年` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同期限三个月以上不满一年的」
  - 节点 `{"label": "Situation", "name": "劳动合同期限三个月以上不满一年", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:劳动合同期限一年以上不满三年` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同期限一年以上不满三年的」
  - 节点 `{"label": "Situation", "name": "劳动合同期限一年以上不满三年", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:三年以上固定期限或无固定期限劳动合同` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「三年以上固定期限和无固定期限的劳动合同」
  - 节点 `{"label": "Situation", "name": "三年以上固定期限或无固定期限劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:同一用人单位与同一劳动者约定试用期` · `{"source_article": "ldhtf:19", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「同一用人单位与同一劳动者只能约定一次试用期」
  - 节点 `{"label": "Situation", "name": "同一用人单位与同一劳动者约定试用期", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:以完成一定工作任务为期限的劳动合同` · `{"source_article": "ldhtf:19", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「以完成一定工作任务为期限的劳动合同」
  - 节点 `{"label": "Situation", "name": "以完成一定工作任务为期限的劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:19` → `Situation:劳动合同期限不满三个月` · `{"source_article": "ldhtf:19", "paragraph": 3, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同期限不满三个月的」
  - 节点 `{"label": "Situation", "name": "劳动合同期限不满三个月", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:19` → `Consequence:用人单位约定试用期超过一个月` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「试用期不得超过一个月」
  - 节点 `{"label": "Consequence", "name": "用人单位约定试用期超过一个月", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:19` → `Consequence:用人单位约定试用期超过二个月` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「试用期不得超过二个月」
  - 节点 `{"label": "Consequence", "name": "用人单位约定试用期超过二个月", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:19` → `Consequence:用人单位约定试用期超过六个月` · `{"source_article": "ldhtf:19", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「试用期不得超过六个月」
  - 节点 `{"label": "Consequence", "name": "用人单位约定试用期超过六个月", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:19` → `Consequence:用人单位与同一劳动者再次约定试用期` · `{"source_article": "ldhtf:19", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「只能约定一次试用期」
  - 节点 `{"label": "Consequence", "name": "用人单位与同一劳动者再次约定试用期", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:19` · B `ldf:21` · ldhtf:19 cross 第 1 位（0.9105） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。《劳动合同法》第十九条在《劳动法》第二十一条“试用期最长不得超过六个月”的基础上，按劳动合同期限分档设定具体上限，并补充约定次数限制、禁止约定情形及试用期与合同期限关系等要件，属于对试用期规则的具体细化，二者不冲突。
- A `ldhtf:19` · B `ldf:20` · ldhtf:19 cross 第 2 位（0.7889） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期上限、次数限制及试用期与合同期限关系；B条规定劳动合同期限种类及满十年可订无固定期限合同的条件。两者主题不同，无显式引用，内容不冲突也不构成程序或要件的细化，无法确立所给三种关系。
- A `ldhtf:19` · B `ldhtf_ssl:15` · ldhtf:19 cross 第 3 位（0.7697）、ldhtf_ssl:15 cross 第 4 位（0.7697） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。实施条例第十五条细化了劳动合同法第十九条所设试用期制度中的工资保障标准，明确试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于当地最低工资标准，属于对试用期条款的具体执行性规定，二者不冲突。
- A `ldhtf:19` · B `ldhtf_ssl:19` · ldhtf:19 cross 第 4 位（0.7677） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期期限上限、次数限制及禁止约定情形；B条列举用人单位可解除劳动合同的法定情形，其中仅第(二)项提及试用期不符合录用条件，属于解除条件，并未细化或执行A条的试用期约定规则，二者不构成替代、细化或罚则关系。
- A `ldhtf:19` · B `ldf:19` · ldhtf:19 cross 第 5 位（0.7634） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期期限上限、次数限制及试用期与合同期限关系；B条规定劳动合同书面形式及必备条款。两者主题不同，无显式引用，内容不冲突也不互补细化，无法确立替代、细化或罚则关系。
- A `ldhtf:83` · B `ldhtf:19` · ldhtf:83 liability 第 2 位（0.7871） · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第八十三条规定了用人单位违反本法关于试用期约定规定的法律责任：责令改正，并对已履行的超过法定试用期的期间支付赔偿金。第十九条设定了试用期上限、次数限制及禁止约定试用期的情形等行为规范。第八十三条的罚则正指向违反第十九条这些试用期约定限制的行为，属于对违反行为规范的赔偿责任规定。
- A `ldf:41` · B `ldhtf:19` · ldf:41 cross 第 4 位（0.7180） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定延长工作时间的上限（每日一般不超过一小时、特殊原因每日不超过三小时且每月不超过三十六小时），B条规定试用期的期限上限及约定规则。两者主题不同，既无替代关系，也无程序或要件上的细化关系，更不存在罚则指向行为规范的关系。

## 《劳动合同法》第二十条 · `ldhtf:20`

入样依据：C02。

### 原文

> 第二十条 劳动者在试用期的工资不得低于本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十，并不得低于用人单位所在地的最低工资标准。

### 节点与边

- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:20` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条对劳动合同法第二十条的试用期工资下限作出更明确的执行性表述，将“本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十”细化为两个并列的80%标准，属于对基础条文的细化执行，二者不冲突。", "confidence": 0.9}`
- `ELABORATES` `ldhtf:20` → `ldf:48` · `{"source_article": "ldhtf:20", "reason": "《劳动合同法》第二十条在《劳动法》第四十八条确立的最低工资保障制度基础上，针对试用期工资这一具体情形细化了不得低于最低工资标准的要求，并增添了不得低于本单位相同岗位最低档工资或劳动合同约定工资百分之八十的具体标准，属于对基础最低工资条款的细化执行，二者不冲突。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:14` → `ldhtf:20` · `{"source_article": "ldhtf_ssl:14", "reason": "实施条例第十四条细化了劳动合同法第二十条中“用人单位所在地最低工资标准”的适用规则：当履行地与注册地不一致时，明确按履行地标准执行，并规定注册地标准更高且双方约定时从其约定的例外，为第二十条最低工资标准的适用增添了具体的地域判断标准与程序。", "confidence": 0.82}`
- `ABOUT` `ldhtf:20` → `Concept:试用期` · `{"source_article": "ldhtf:20", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「试用期」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `ABOUT` `ldhtf:20` → `Concept:最低工资标准` · `{"source_article": "ldhtf:20", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「最低工资标准」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:20` → `Situation:劳动者在试用期提供劳动` · `{"source_article": "ldhtf:20", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者在试用期的工资」
  - 节点 `{"label": "Situation", "name": "劳动者在试用期提供劳动", "aliases": [], "actors": ["劳动者"]}`

### 法条对候选判定

- A `ldhtf:20` · B `ldhtf_ssl:15` · ldhtf:20 cross 第 1 位（0.9257）、ldhtf_ssl:15 cross 第 1 位（0.9257） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。实施条例第十五条对劳动合同法第二十条的试用期工资下限作出更明确的执行性表述，将“本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十”细化为两个并列的80%标准，属于对基础条文的细化执行，二者不冲突。
- A `ldhtf:20` · B `ldf:21` · ldhtf:20 cross 第 2 位（0.8257） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限，B条规定试用期可约定及最长六个月上限，二者规范对象不同（工资待遇 vs. 试用期期限），不存在替代、细化或罚则关系。
- A `ldhtf:20` · B `ldf:48` · ldhtf:20 cross 第 3 位（0.7586） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《劳动合同法》第二十条在《劳动法》第四十八条确立的最低工资保障制度基础上，针对试用期工资这一具体情形细化了不得低于最低工资标准的要求，并增添了不得低于本单位相同岗位最低档工资或劳动合同约定工资百分之八十的具体标准，属于对基础最低工资条款的细化执行，二者不冲突。
- A `ldhtf:20` · B `ldhtf_ssl:14` · ldhtf:20 cross 第 4 位（0.7271） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十四条细化了劳动合同法第二十条中“用人单位所在地最低工资标准”的适用规则：当履行地与注册地不一致时，明确按履行地标准执行，并规定注册地标准更高且双方约定时从其约定的例外，为第二十条最低工资标准的适用增添了具体的地域判断标准与程序。
- A `ldhtf:20` · B `ldf:25` · ldhtf:20 cross 第 5 位（0.7166） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限，B条规定用人单位可解除劳动合同的法定情形，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:20", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资低于同岗位最低档工资", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于本单位相同岗位最低档工资", "polarity": "negative"}}`
- `{"article": "ldhtf:20", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资低于约定工资百分之八十", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "劳动合同约定工资的百分之八十", "polarity": "negative"}}`
- `{"article": "ldhtf:20", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资低于当地最低工资标准", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于用人单位所在地的最低工资标准", "polarity": "negative"}}`

## 《劳动合同法》第二十一条 · `ldhtf:21`

入样依据：C01。

### 原文

> 第二十一条 在试用期中，除劳动者有本法第三十九条和第四十条第一项、第二项规定的情形外，用人单位不得解除劳动合同。用人单位在试用期解除劳动合同的，应当向劳动者说明理由。

### 节点与边

- `ABOUT` `ldhtf:21` → `Concept:试用期` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「在试用期中」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:21` → `Situation:劳动者有本法第三十九条规定情形` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者有本法第三十九条」
  - 节点 `{"label": "Situation", "name": "劳动者有本法第三十九条规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:21` → `Situation:劳动者有本法第四十条第一项规定情形` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「第四十条第一项」
  - 节点 `{"label": "Situation", "name": "劳动者有本法第四十条第一项规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:21` → `Situation:劳动者有本法第四十条第二项规定情形` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「第二项」
  - 节点 `{"label": "Situation", "name": "劳动者有本法第四十条第二项规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:21` → `Situation:用人单位在试用期解除劳动合同` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位在试用期解除劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位在试用期解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:21` → `Consequence:用人单位解除劳动合同` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「用人单位不得解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位解除劳动合同", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:21` → `Consequence:用人单位向劳动者说明理由` · `{"source_article": "ldhtf:21", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当向劳动者说明理由」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者说明理由", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:21` · B `ldf:25` · ldhtf:21 cross 第 1 位（0.8969） · `NONE` `A->B` · 置信度 0.85 · `model_none`。A条（劳动合同法第21条）规定试用期解除的限制及说明理由义务，B条（劳动法第25条）列举用人单位可解除劳动合同的情形，包括试用期不符合录用条件。两者主题相关但规定内容不同：A条是对试用期解除的额外限制和程序要求，B条是解除权的实体情形列举。A条未明确引用B条，且两者不存在新法替代旧法、细化执行或罚则与行为规范的关系。A条的限制与B条的许可并存，属于不同层面的规定，不构成SUPERSEDES（无同一事项的不一致替代）、ELABORATES（无显式引用且非细化执行）或SANCTIONS（无罚则）。
- A `ldhtf:21` · B `ldf:32` · ldhtf:21 cross 第 2 位（0.8848） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条限制用人单位在试用期解除劳动合同并规定说明理由义务；B条规定劳动者在试用期等情形下可随时通知解除劳动合同。二者分别规范解除主体与权利方向，内容不冲突、不互补，也不存在罚则或细化关系。
- A `ldhtf:21` · B `ldhtf_ssl:18` · ldhtf:21 cross 第 3 位（0.8611） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范用人单位在试用期解除劳动合同的限制及说明理由义务；B条列举劳动者可以解除劳动合同的情形，包括试用期内提前3日通知解除。二者分别规范不同主体的解除权，主题相关但无替代、细化或罚则关系，无法确立连边。
- A `ldhtf:21` · B `ldf:29` · ldhtf:21 cross 第 4 位（0.8581） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（试用期解除限制及说明理由）与B条（特定情形下不得依第二十六、二十七条解除）针对的解除依据和适用情形不同，二者为并列的限制性规定，不存在一条替代另一条、细化另一条或规定违反另一条罚则的关系。
- A `ldhtf:21` · B `ldf:26` · ldhtf:21 cross 第 5 位（0.8471） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条为试用期解除的限制及说明理由义务，B条为一般情形下用人单位提前三十日书面通知解除的法定情形；两者适用场景不同，B条并非对A条同一事项的替代，A条也未细化或执行B条，且无罚则指向对方行为规范，故无法确立所列关系。
- A `ldhtf:83` · B `ldhtf:21` · ldhtf:83 liability 第 3 位（0.7772） · `SANCTIONS` `A->B` · 置信度 0.2 · `low_confidence`。第八十三条规定了用人单位违反本法规定约定试用期的法律责任（责令改正、支付赔偿金），其行为规范包括试用期约定必须合法；第二十一条规定了试用期内解除劳动合同的限制及说明理由义务，属于试用期内的行为规范。第八十三条的罚则针对违反试用期法律规定（包括违法约定试用期）的行为，与第二十一条的试用期解除限制在规范对象上存在关联，但第八十三条直接指向的是“违反本法规定与劳动者约定试用期”的行为，而非试用期解除行为。因此，第八十三条的赔偿规则不能直接指向第二十一条的解除限制，二者不构成罚则与行为规范的对应关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:21", "bucket": "concepts", "reason": "generic_or_numeric_name", "term": {"name": "解除劳动合同", "role": "main", "paragraph": 1, "item": null, "evidence": "用人单位不得解除劳动合同"}}`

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
- `APPLIES_WHEN` `ldhtf:26` → `Situation:用人单位免除自己法定责任、排除劳动者权利` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 2, "actors": ["用人单位"]}`
  - 证据「用人单位免除自己的法定责任、排除劳动者权利的」
  - 节点 `{"label": "Situation", "name": "用人单位免除自己法定责任、排除劳动者权利", "aliases": [], "actors": ["用人单位"]}`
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

- A `ldhtf:26` · B `ldf:18` · ldhtf:26 cross 第 1 位（0.9241） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条规定均为劳动合同无效的情形及确认主体，内容高度平行且相似，但A并未明确引用B，且二者在无效情形范围上存在差异（A增加用人单位免责条款无效、乘人之危等），不构成一条对另一条的细化或执行；亦无罚则指向行为规范，故无法确立连边。
- A `ldhtf:26` · B `ldhtf_ssl:18` · ldhtf:26 cross 第 2 位（0.8140） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十八条第八至十项将劳动合同法第二十六条第一款所列欺诈、胁迫、乘人之危及用人单位免责、违法等导致合同无效的情形，具体转化为劳动者可据以解除劳动合同的法定情形，增添了行使解除权的程序与条件，属于对第二十六条无效事由的具体化执行，二者不冲突。
- A `ldhtf:26` · B `ldhtf_ssl:19` · ldhtf:26 cross 第 3 位（0.8129） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动合同无效的情形及确认机制，B条列举用人单位可解除劳动合同的情形；B条第(六)项虽涉及欺诈、胁迫、乘人之危订立或变更劳动合同，但属于解除权行使条件，并非对A条无效规则的程序细化或罚则，两条不存在替代、细化或制裁关系。
- A `ldhtf:26` · B `ldf:25` · ldhtf:26 cross 第 4 位（0.8098） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同无效的情形及确认程序，B条规定用人单位可解除劳动合同的法定情形，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:26` · B `ldf:26` · ldhtf:26 cross 第 5 位（0.8059） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同无效的情形及确认程序，B条规定用人单位提前三十日通知解除劳动合同的三种情形，二者主题不同，不存在替代、细化或罚则关系，也无显式引用或冲突。
- A `jieshi1:35` · B `ldhtf:26` · jieshi1:35 cross 第 3 位（0.7886） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对解除或终止劳动合同后就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力认定及可撤销情形；B条规定劳动合同无效或部分无效的情形及确认机构。两者规范对象不同（协议效力与劳动合同效力），A未细化B的无效情形，B也未规定违反A的法律责任，且无显式引用或冲突，不能确立替代、细化或制裁关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:26", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动争议仲裁机构确认劳动合同无效或部分无效", "bearers": ["仲裁机构"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "由劳动争议仲裁机构或者人民法院确认"}}`

## 《劳动合同法》第三十条 · `ldhtf:30`

入样依据：C12。

### 原文

> 第三十条 用人单位应当按照劳动合同约定和国家规定，向劳动者及时足额支付劳动报酬。
> 用人单位拖欠或者未足额支付劳动报酬的，劳动者可以依法向当地人民法院申请支付令，人民法院应当依法发出支付令。

### 节点与边

- `ELABORATES` `ldzytjzcf:16` → `ldhtf:30` · `{"source_article": "ldzytjzcf:16", "reason": "B条针对因支付拖欠劳动报酬等事项达成调解协议后用人单位不履行的情况，具体规定了劳动者可持调解协议书申请支付令的程序，细化了A条第2款关于拖欠劳动报酬可申请支付令的一般性规定，增添了调解协议这一具体适用情形和程序要件，且两条不冲突。", "confidence": 0.82}`
- `SANCTIONS` `ldf:91` → `ldhtf:30` · `{"source_article": "ldf:91", "reason": "《劳动法》第九十一条规定用人单位克扣或无故拖欠工资等侵害劳动者合法权益情形时，由劳动行政部门责令支付工资报酬、经济补偿并可责令支付赔偿金，属于对违反《劳动合同法》第三十条第一款及时足额支付劳动报酬义务的法律责任与罚则，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:85` → `ldhtf:30` · `{"source_article": "ldhtf:85", "reason": "第八十五条为用人单位未按约定或国家规定及时足额支付劳动报酬（第三十条第一款规定的义务）设定了责令限期支付、补足差额及逾期加付赔偿金的法律责任，属于对违反该支付义务的罚则。", "confidence": 0.9}`
- `ELABORATES` `ldhtf:30` → `ldf:50` · `{"source_article": "ldhtf:30", "reason": "《劳动合同法》第三十条在《劳动法》第五十条工资支付义务基础上，进一步明确按劳动合同约定和国家规定及时足额支付，并增设劳动者申请支付令的程序性救济，属于对工资支付义务的具体细化与执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldhtf:30` → `Concept:及时足额支付劳动报酬` · `{"source_article": "ldhtf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「及时足额支付劳动报酬」
  - 节点 `{"label": "Concept", "name": "及时足额支付劳动报酬", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:30` → `Situation:用人单位拖欠劳动报酬` · `{"source_article": "ldhtf:30", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位拖欠或者未足额支付劳动报酬的」
  - 节点 `{"label": "Situation", "name": "用人单位拖欠劳动报酬", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:30` → `Situation:用人单位未足额支付劳动报酬` · `{"source_article": "ldhtf:30", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位拖欠或者未足额支付劳动报酬的」
  - 节点 `{"label": "Situation", "name": "用人单位未足额支付劳动报酬", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:30` → `Consequence:用人单位及时足额支付劳动报酬` · `{"source_article": "ldhtf:30", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位应当按照劳动合同约定和国家规定，向劳动者及时足额支付劳动报酬」
  - 节点 `{"label": "Consequence", "name": "用人单位及时足额支付劳动报酬", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:30` → `Consequence:人民法院依法发出支付令` · `{"source_article": "ldhtf:30", "paragraph": 2, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应当依法发出支付令」
  - 节点 `{"label": "Consequence", "name": "人民法院依法发出支付令", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `ldhtf:30` → `Procedure:支付令` · `{"source_article": "ldhtf:30", "paragraph": 2, "item": null}`
  - 证据「劳动者可以依法向当地人民法院申请支付令」
  - 节点 `{"label": "Procedure", "name": "支付令", "aliases": ["申请支付令"]}`

### 法条对候选判定

- A `ldhtf:30` · B `ldzytjzcf:9` · ldhtf:30 cross 第 1 位（0.8538） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位及时足额支付劳动报酬的义务及劳动者申请支付令的救济；B条规定劳动者对拖欠劳动报酬等可向劳动行政部门投诉。两者分别提供司法与行政救济途径，属互补性规定，无显式引用、无冲突，B未细化A的支付令程序，A亦非B投诉处理的行为规范罚则，不构成替代、细化或制裁关系。
- A `ldhtf:30` · B `ldzytjzcf:16` · ldhtf:30 cross 第 2 位（0.8459）、ldzytjzcf:16 cross 第 1 位（0.8459） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对因支付拖欠劳动报酬等事项达成调解协议后用人单位不履行的情况，具体规定了劳动者可持调解协议书申请支付令的程序，细化了A条第2款关于拖欠劳动报酬可申请支付令的一般性规定，增添了调解协议这一具体适用情形和程序要件，且两条不冲突。
- A `ldhtf:30` · B `ldf:91` · ldhtf:30 cross 第 3 位（0.8250） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。《劳动法》第九十一条规定用人单位克扣或无故拖欠工资等侵害劳动者合法权益情形时，由劳动行政部门责令支付工资报酬、经济补偿并可责令支付赔偿金，属于对违反《劳动合同法》第三十条第一款及时足额支付劳动报酬义务的法律责任与罚则，方向为罚则条文指向行为规范条文。
- A `ldhtf:30` · B `ldhtf_ssl:34` · ldhtf:30 cross 第 4 位（0.8235） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位及时足额支付劳动报酬的义务及劳动者申请支付令的程序；B条规定劳动行政部门对未支付双倍工资或赔偿金的责令支付，二者规范对象不同，B并非针对违反A条支付义务的罚则，也不构成对A条的细化或替代。
- A `ldhtf:30` · B `ldf:44` · ldhtf:30 cross 第 5 位（0.8224）、ldf:44 cross 第 2 位（0.8224） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位及时足额支付劳动报酬的义务及劳动者申请支付令的程序；B条规定加班工资的支付标准。二者主题不同，B并非对A的细化或执行，A也不构成对B行为规范的罚则，且无显式引用或冲突，无法确立连边。
- A `ldhtf:85` · B `ldhtf:30` · ldhtf:85 liability 第 2 位（0.8555） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第八十五条为用人单位未按约定或国家规定及时足额支付劳动报酬（第三十条第一款规定的义务）设定了责令限期支付、补足差额及逾期加付赔偿金的法律责任，属于对违反该支付义务的罚则。
- A `ldf:50` · B `ldhtf:30` · ldf:50 cross 第 1 位（0.7715） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第三十条在《劳动法》第五十条工资支付义务基础上，进一步明确按劳动合同约定和国家规定及时足额支付，并增设劳动者申请支付令的程序性救济，属于对工资支付义务的具体细化与执行，二者不冲突。
- A `jieshi1:15` · B `ldhtf:30` · jieshi1:15 cross 第 1 位（0.8035） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定劳动者以工资欠条为证据直接起诉且不涉及其他劳动争议时，按普通民事纠纷受理，属于程序性受理规则；B条规定用人单位及时足额支付劳动报酬的义务及劳动者可申请支付令。二者主题相关但无显式引用，A未细化B的支付义务或支付令程序，B也未规定违反A受理规则的责任，不构成替代、细化或罚则关系。
- A `jieshi1:42` · B `ldhtf:30` · jieshi1:42 cross 第 5 位（0.7360） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动争议解释一第42条）规定加班费举证责任分配及用人单位不提供证据的不利后果，属于证据规则；B条（劳动合同法第30条）规定及时足额支付劳动报酬义务及拖欠时劳动者可申请支付令。二者主题不同，A未细化B的支付义务或支付令程序，B也未规定违反A举证规则的法律责任，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:30", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "支付令", "role": "main", "paragraph": 2, "item": null, "evidence": "支付令"}}`

## 《劳动合同法》第三十八条 · `ldhtf:38`

入样依据：C17。

### 原文

> 第三十八条 用人单位有下列情形之一的，劳动者可以解除劳动合同：
> （一）未按照劳动合同约定提供劳动保护或者劳动条件的；
> （二）未及时足额支付劳动报酬的；
> （三）未依法为劳动者缴纳社会保险费的；
> （四）用人单位的规章制度违反法律、法规的规定，损害劳动者权益的；
> （五）因本法第二十六条第一款规定的情形致使劳动合同无效的；
> （六）法律、行政法规规定劳动者可以解除劳动合同的其他情形。
> 用人单位以暴力、威胁或者非法限制人身自由的手段强迫劳动者劳动的，或者用人单位违章指挥、强令冒险作业危及劳动者人身安全的，劳动者可以立即解除劳动合同，不需事先告知用人单位。

### 节点与边

- `ELABORATES` `ldhtf_ssl:18` → `ldhtf:38` · `{"source_article": "ldhtf_ssl:18", "reason": "实施条例第十八条以列举方式细化劳动合同法第三十八条规定的劳动者解除劳动合同情形，并补充协商一致、提前通知等程序性情形，属于对基础条文的执行性细化，二者不冲突。", "confidence": 0.9}`
- `ABOUT` `ldhtf:38` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者可以解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `ABOUT` `ldhtf:38` → `Concept:劳动合同无效` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": 5, "role": "main"}`
  - 证据「致使劳动合同无效」
  - 节点 `{"label": "Concept", "name": "劳动合同无效", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位未按约定提供劳动保护或劳动条件` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": 1, "actors": ["用人单位"]}`
  - 证据「未按照劳动合同约定提供劳动保护或者劳动条件的」
  - 节点 `{"label": "Situation", "name": "用人单位未按约定提供劳动保护或劳动条件", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位未及时足额支付劳动报酬` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": 2, "actors": ["用人单位"]}`
  - 证据「未及时足额支付劳动报酬的」
  - 节点 `{"label": "Situation", "name": "用人单位未及时足额支付劳动报酬", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位未依法为劳动者缴纳社会保险费` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": 3, "actors": ["用人单位"]}`
  - 证据「未依法为劳动者缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位未依法为劳动者缴纳社会保险费", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位规章制度违法损害劳动者权益` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": 4, "actors": ["用人单位"]}`
  - 证据「用人单位的规章制度违反法律、法规的规定，损害劳动者权益的」
  - 节点 `{"label": "Situation", "name": "用人单位规章制度违法损害劳动者权益", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位以暴力威胁或非法限制人身自由强迫劳动` · `{"source_article": "ldhtf:38", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位以暴力、威胁或者非法限制人身自由的手段强迫劳动者劳动的」
  - 节点 `{"label": "Situation", "name": "用人单位以暴力威胁或非法限制人身自由强迫劳动", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:38` → `Situation:用人单位违章指挥强令冒险作业危及人身安全` · `{"source_article": "ldhtf:38", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位违章指挥、强令冒险作业危及劳动者人身安全的」
  - 节点 `{"label": "Situation", "name": "用人单位违章指挥强令冒险作业危及人身安全", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:38` → `Consequence:劳动者解除劳动合同` · `{"source_article": "ldhtf:38", "paragraph": 1, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「劳动者可以解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "劳动者解除劳动合同", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `ldhtf:38` → `Consequence:劳动者立即解除劳动合同` · `{"source_article": "ldhtf:38", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「劳动者可以立即解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "劳动者立即解除劳动合同", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `ldhtf:38` → `Consequence:劳动者不需事先告知用人单位` · `{"source_article": "ldhtf:38", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「不需事先告知用人单位」
  - 节点 `{"label": "Consequence", "name": "劳动者不需事先告知用人单位", "aliases": [], "bearers": ["劳动者"]}`

### 法条对候选判定

- A `ldhtf:38` · B `ldhtf_ssl:18` · ldhtf:38 cross 第 1 位（0.9411） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。实施条例第十八条以列举方式细化劳动合同法第三十八条规定的劳动者解除劳动合同情形，并补充协商一致、提前通知等程序性情形，属于对基础条文的执行性细化，二者不冲突。
- A `ldhtf:38` · B `ldf:25` · ldhtf:38 cross 第 2 位（0.9278） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者可解除劳动合同的情形，B条规定用人单位可解除劳动合同的情形，二者分别规范不同主体的解除权，主题平行且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:38` · B `ldf:32` · ldhtf:38 cross 第 3 位（0.9179） · `NONE` `A->B` · 置信度 0.85 · `model_none`。两条均为劳动者单方解除权的规定，内容平行且部分重叠（如强迫劳动、未按约支付报酬或提供劳动条件），但《劳动合同法》第三十八条并未明确指向《劳动法》第三十二条，二者不存在细化执行关系；同时《劳动合同法》第三十八条未明文废止或替代《劳动法》第三十二条，且《劳动法》第三十二条仍保留试用期内随时解除等《劳动合同法》第三十八条未涵盖的情形，不构成同一事项上的替代关系。
- A `ldhtf:38` · B `ldf:26` · ldhtf:38 cross 第 4 位（0.9088） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者可解除劳动合同的情形，B条规定用人单位可解除劳动合同的情形，二者分别规范不同主体的解除权，主题虽同属劳动合同解除但无替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:38` · B `ldhtf_ssl:19` · ldhtf:38 cross 第 5 位（0.8988） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者可解除劳动合同的情形，B条列举用人单位可解除劳动合同的情形，二者分别规范不同主体的解除权，主题平行且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:30` · B `ldhtf:38` · ldf:30 cross 第 5 位（0.8230） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助；B条规定劳动者可单方解除劳动合同的情形。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldhtf:38` · jieshi1:35 cross 第 2 位（0.7906） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止协议的有效性认定及撤销条件，B条列举劳动者可单方解除劳动合同的法定情形，二者主题不同且无显式引用或冲突，A未细化B的程序或要件，B也未规定违反A的法律责任，无法确立所列关系。
- A `jieshi2:17` · B `ldhtf:38` · jieshi2:17 cross 第 3 位（0.7733） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未组织离岗前职业健康检查时，劳动者在解除后可请求继续履行劳动合同及例外情形；B条规定劳动者可单方解除劳动合同的法定情形。两者主题不同，A并非对B的罚则，B也非A的基础行为规范；A未细化B的解除程序或要件，B亦未规定违反A的法律后果，且无显式引用或替代关系。

## 《劳动合同法》第三十九条 · `ldhtf:39`

入样依据：C01。

### 原文

> 第三十九条 劳动者有下列情形之一的，用人单位可以解除劳动合同：
> （一）在试用期间被证明不符合录用条件的；
> （二）严重违反用人单位的规章制度的；
> （三）严重失职，营私舞弊，给用人单位造成重大损害的；
> （四）劳动者同时与其他用人单位建立劳动关系，对完成本单位的工作任务造成严重影响，或者经用人单位提出，拒不改正的；
> （五）因本法第二十六条第一款第一项规定的情形致使劳动合同无效的；
> （六）被依法追究刑事责任的。

### 节点与边

- `SUPERSEDES` `ldhtf:39` → `ldf:25` · `{"source_article": "ldhtf:39", "reason": "《劳动合同法》第39条与《劳动法》第25条规范同一事项（用人单位可即时解除劳动合同的情形），但新法对旧法情形作了调整：将“严重违反劳动纪律或者用人单位规章制度”限缩为“严重违反用人单位的规章制度”，将“对用人单位利益造成重大损害”改为“给用人单位造成重大损害”，并新增第（四）（五）项情形。两法规定不一致且新法未明文废止旧条，依新法优于旧法原则，在用人单位解除劳动合同情形范围内优先适用第39条，替代第25条的相应规定。", "confidence": 0.85, "scope": "用人单位单方解除劳动合同的法定情形（试用期不符合录用条件、严重违纪、严重失职营私舞弊、被追究刑事责任等）"}`
- `ELABORATES` `ldhtf_ssl:19` → `ldhtf:39` · `{"source_article": "ldhtf_ssl:19", "reason": "实施条例第十九条在列举可解除情形时纳入并细化劳动合同法第三十九条的解除条件，明确这些情形同样适用于固定期限、无固定期限及以完成一定工作任务为期限的劳动合同，并补充协商一致、欺诈胁迫等情形，属于对第三十九条解除规则的具体化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldhtf:39` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位可以解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `ABOUT` `ldhtf:39` → `Concept:试用期` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「在试用期间」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `ABOUT` `ldhtf:39` → `Concept:劳动规章制度` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「用人单位的规章制度」
  - 节点 `{"label": "Concept", "name": "劳动规章制度", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:39` → `Situation:劳动者在试用期被证明不符合录用条件` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「在试用期间被证明不符合录用条件的」
  - 节点 `{"label": "Situation", "name": "劳动者在试用期被证明不符合录用条件", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:39` → `Situation:劳动者严重违反用人单位规章制度` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「严重违反用人单位的规章制度的」
  - 节点 `{"label": "Situation", "name": "劳动者严重违反用人单位规章制度", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:39` → `Situation:劳动者严重失职营私舞弊造成重大损害` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「严重失职，营私舞弊，给用人单位造成重大损害的」
  - 节点 `{"label": "Situation", "name": "劳动者严重失职营私舞弊造成重大损害", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:39` → `Situation:劳动者被依法追究刑事责任` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": 6, "actors": ["劳动者"]}`
  - 证据「被依法追究刑事责任的」
  - 节点 `{"label": "Situation", "name": "劳动者被依法追究刑事责任", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf:39` → `Consequence:用人单位解除劳动合同` · `{"source_article": "ldhtf:39", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位可以解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位解除劳动合同", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:39` · B `ldf:25` · ldhtf:39 cross 第 1 位（0.9630） · `SUPERSEDES` `A->B` · 置信度 0.85 · `accepted`。《劳动合同法》第39条与《劳动法》第25条规范同一事项（用人单位可即时解除劳动合同的情形），但新法对旧法情形作了调整：将“严重违反劳动纪律或者用人单位规章制度”限缩为“严重违反用人单位的规章制度”，将“对用人单位利益造成重大损害”改为“给用人单位造成重大损害”，并新增第（四）（五）项情形。两法规定不一致且新法未明文废止旧条，依新法优于旧法原则，在用人单位解除劳动合同情形范围内优先适用第39条，替代第25条的相应规定。 范围：用人单位单方解除劳动合同的法定情形（试用期不符合录用条件、严重违纪、严重失职营私舞弊、被追究刑事责任等）
- A `ldhtf:39` · B `ldhtf_ssl:18` · ldhtf:39 cross 第 2 位（0.9192） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位可解除劳动合同的情形，B条规定劳动者可解除劳动合同的情形，二者分别规范不同主体的解除权，主题平行且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:39` · B `ldhtf_ssl:19` · ldhtf:39 cross 第 3 位（0.9130） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十九条在列举可解除情形时纳入并细化劳动合同法第三十九条的解除条件，明确这些情形同样适用于固定期限、无固定期限及以完成一定工作任务为期限的劳动合同，并补充协商一致、欺诈胁迫等情形，属于对第三十九条解除规则的具体化执行，二者不冲突。
- A `ldhtf:39` · B `ldf:32` · ldhtf:39 cross 第 4 位（0.9057） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位可解除劳动合同的情形，B条规定劳动者可随时通知解除劳动合同的情形，二者分别规范不同主体的解除权，主题虽相关但无替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:39` · B `ldf:26` · ldhtf:39 cross 第 5 位（0.8966） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位可即时解除劳动合同的六种过失性情形，B条规定需提前三十日书面通知的三种非过失性解除情形，二者适用条件不同、相互补充，不存在同一事项上新法替代旧法、细化程序要件或罚则指向行为规范的关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:39", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者同时与其他用人单位建立劳动关系严重影响本单位工作任务", "actors": ["劳动者", "用人单位"], "paragraph": 1, "item": 4, "evidence": "劳动者同时与其他用人单位建立劳动关系，对完成本单位的工作任务造成严重影响"}}`
- `{"article": "ldhtf:39", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者同时与其他用人单位建立劳动关系经提出拒不改正", "actors": ["劳动者", "用人单位"], "paragraph": 1, "item": 4, "evidence": "经用人单位提出，拒不改正的"}}`

## 《劳动合同法》第四十条 · `ldhtf:40`

入样依据：C09。

### 原文

> 第四十条 有下列情形之一的，用人单位提前三十日以书面形式通知劳动者本人或者额外支付劳动者一个月工资后，可以解除劳动合同：
> （一）劳动者患病或者非因工负伤，在规定的医疗期满后不能从事原工作，也不能从事由用人单位另行安排的工作的；
> （二）劳动者不能胜任工作，经过培训或者调整工作岗位，仍不能胜任工作的；
> （三）劳动合同订立时所依据的客观情况发生重大变化，致使劳动合同无法履行，经用人单位与劳动者协商，未能就变更劳动合同内容达成协议的。

### 节点与边

- `SUPERSEDES` `ldhtf:40` → `ldf:26` · `{"source_article": "ldhtf:40", "reason": "《劳动合同法》第四十条与《劳动法》第二十六条规范同一事项（用人单位非过失性解除劳动合同），但新法在旧法基础上增加了“额外支付一个月工资”的代通知金选择，并将“原劳动合同”“当事人协商”等表述调整为“劳动合同”“用人单位与劳动者协商”，属于同一事项上规定不一致且新法优先适用，旧法在未覆盖范围内仍可保留适用。", "confidence": 0.86, "scope": "用人单位因劳动者患病或非因工负伤医疗期满后不能从事原工作及另行安排工作、不能胜任工作经培训或调岗仍不能胜任、客观情况重大变化致合同无法履行且协商变更不成而单方解除劳动合同的情形，包括解除条件与提前通知或代通知金规则"}`
- `ELABORATES` `ldhtf_ssl:19` → `ldhtf:40` · `{"source_article": "ldhtf_ssl:19", "reason": "实施条例第十九条列举用人单位可解除劳动合同的情形，其中第(八)(九)(十)项对应并具体化劳动合同法第四十条规定的三类解除情形，属于对第四十条解除条件与适用范围的细化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldhtf:40` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「可以解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `ABOUT` `ldhtf:40` → `Concept:医疗期` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「在规定的医疗期满后」
  - 节点 `{"label": "Concept", "name": "医疗期", "aliases": []}`
- `ABOUT` `ldhtf:40` → `Concept:不能胜任工作` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「劳动者不能胜任工作」
  - 节点 `{"label": "Concept", "name": "不能胜任工作", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:劳动者患病医疗期满不能从事原工作` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「劳动者患病或者非因工负伤，在规定的医疗期满后不能从事原工作」
  - 节点 `{"label": "Situation", "name": "劳动者患病医疗期满不能从事原工作", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:劳动者非因工负伤医疗期满不能从事原工作` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「劳动者患病或者非因工负伤，在规定的医疗期满后不能从事原工作」
  - 节点 `{"label": "Situation", "name": "劳动者非因工负伤医疗期满不能从事原工作", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:劳动者医疗期满不能从事另行安排工作` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「也不能从事由用人单位另行安排的工作的」
  - 节点 `{"label": "Situation", "name": "劳动者医疗期满不能从事另行安排工作", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:劳动者不能胜任工作经培训仍不能胜任` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者不能胜任工作，经过培训或者调整工作岗位，仍不能胜任工作的」
  - 节点 `{"label": "Situation", "name": "劳动者不能胜任工作经培训仍不能胜任", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:劳动者不能胜任工作经调岗仍不能胜任` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者不能胜任工作，经过培训或者调整工作岗位，仍不能胜任工作的」
  - 节点 `{"label": "Situation", "name": "劳动者不能胜任工作经调岗仍不能胜任", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:40` → `Situation:客观情况重大变化致合同无法履行` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同订立时所依据的客观情况发生重大变化，致使劳动合同无法履行」
  - 节点 `{"label": "Situation", "name": "客观情况重大变化致合同无法履行", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:40` → `Consequence:用人单位提前三十日书面通知劳动者` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位提前三十日以书面形式通知劳动者本人」
  - 节点 `{"label": "Consequence", "name": "用人单位提前三十日书面通知劳动者", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:40` → `Consequence:用人单位额外支付劳动者一个月工资` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「额外支付劳动者一个月工资」
  - 节点 `{"label": "Consequence", "name": "用人单位额外支付劳动者一个月工资", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:40` → `Consequence:用人单位解除劳动合同` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「可以解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位解除劳动合同", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `ldhtf:40` → `Procedure:协商` · `{"source_article": "ldhtf:40", "paragraph": 1, "item": 3}`
  - 证据「经用人单位与劳动者协商」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`

### 法条对候选判定

- A `ldhtf:40` · B `ldf:26` · ldhtf:40 cross 第 1 位（0.9414） · `SUPERSEDES` `A->B` · 置信度 0.86 · `accepted`。《劳动合同法》第四十条与《劳动法》第二十六条规范同一事项（用人单位非过失性解除劳动合同），但新法在旧法基础上增加了“额外支付一个月工资”的代通知金选择，并将“原劳动合同”“当事人协商”等表述调整为“劳动合同”“用人单位与劳动者协商”，属于同一事项上规定不一致且新法优先适用，旧法在未覆盖范围内仍可保留适用。 范围：用人单位因劳动者患病或非因工负伤医疗期满后不能从事原工作及另行安排工作、不能胜任工作经培训或调岗仍不能胜任、客观情况重大变化致合同无法履行且协商变更不成而单方解除劳动合同的情形，包括解除条件与提前通知或代通知金规则
- A `ldhtf:40` · B `ldhtf_ssl:18` · ldhtf:40 cross 第 2 位（0.8963） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位在特定情形下可解除劳动合同的条件与程序，B条列举劳动者可以解除劳动合同的情形，二者分别规范不同主体的解除权，主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:40` · B `ldf:25` · ldhtf:40 cross 第 3 位（0.8724） · `NONE` `A->B` · 置信度 0.95 · `model_none`。《劳动合同法》第四十条规定的是用人单位提前通知或额外支付一个月工资后可解除劳动合同的三种情形（医疗期满不能工作、不能胜任工作经培训或调岗仍不能胜任、客观情况重大变化协商不成），《劳动法》第二十五条规定的是用人单位可即时解除劳动合同的四种情形（试用期不符合录用条件、严重违纪、严重失职营私舞弊、被追究刑事责任）。两条分别规定不同的解除情形，属于并列互补关系，不存在同一事项上新法替代旧法、一条细化另一条程序要件、或罚则指向行为规范的关系。
- A `ldhtf:40` · B `ldhtf_ssl:19` · ldhtf:40 cross 第 4 位（0.8654） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十九条列举用人单位可解除劳动合同的情形，其中第(八)(九)(十)项对应并具体化劳动合同法第四十条规定的三类解除情形，属于对第四十条解除条件与适用范围的细化执行，二者不冲突。
- A `ldhtf:40` · B `ldf:31` · ldhtf:40 cross 第 5 位（0.8624） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位在特定情形下解除劳动合同的程序和条件，B条规定劳动者单方解除劳动合同的提前通知义务，二者主体不同、规范事项不同，不存在替代、细化或罚则关系。
- A `ldf:41` · B `ldhtf:40` · ldf:41 cross 第 2 位（0.7351） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规范延长工作时间的协商程序与每日/每月上限，B条规定用人单位提前通知或额外支付工资后解除劳动合同的三种情形，二者主题不同、无引用或冲突，不构成替代、细化或罚则关系。

## 《劳动合同法》第四十二条 · `ldhtf:42`

入样依据：C03、C05。

### 原文

> 第四十二条 劳动者有下列情形之一的，用人单位不得依照本法第四十条、第四十一条的规定解除劳动合同：
> （一）从事接触职业病危害作业的劳动者未进行离岗前职业健康检查，或者疑似职业病病人在诊断或者医学观察期间的；
> （二）在本单位患职业病或者因工负伤并被确认丧失或者部分丧失劳动能力的；
> （三）患病或者非因工负伤，在规定的医疗期内的；
> （四）女职工在孕期、产期、哺乳期的；
> （五）在本单位连续工作满十五年，且距法定退休年龄不足五年的；
> （六）法律、行政法规规定的其他情形。

### 节点与边

- `SUPERSEDES` `ldhtf:42` → `ldf:29` · `{"source_article": "ldhtf:42", "reason": "《劳动合同法》第四十二条与《劳动法》第二十九条均规定用人单位不得解除劳动合同的劳动者情形，但前者将禁止解除的法定情形扩展至离岗前职业健康检查、疑似职业病诊断观察期、连续工作满十五年且距退休不足五年等，并对应不同的解除依据条款；两者对同一事项规定不一致，新法在更广范围内优先适用，构成对旧条相应范围的替代。", "confidence": 0.86, "scope": "用人单位不得依照《劳动合同法》第四十条、第四十一条解除劳动合同的情形范围，替代《劳动法》第二十九条关于不得依据该法第二十六条、第二十七条解除劳动合同的情形范围"}`
- `ELABORATES` `jieshi2:17` → `ldhtf:42` · `{"source_article": "jieshi2:17", "reason": "A条细化了B条第42条第1项关于未进行离岗前职业健康检查时解除限制的后果：B条仅禁止用人单位依第40、41条解除，A条进一步规定劳动者在解除后请求继续履行劳动合同的，法院予以支持，并明确两种例外情形，属于对基础解除限制的程序与要件细化。", "confidence": 0.82}`
- `ABOUT` `ldhtf:42` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位不得依照本法第四十条、第四十一条的规定解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:劳动者未进行离岗前职业健康检查` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「从事接触职业病危害作业的劳动者未进行离岗前职业健康检查」
  - 节点 `{"label": "Situation", "name": "劳动者未进行离岗前职业健康检查", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:疑似职业病病人在诊断或医学观察期间` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「疑似职业病病人在诊断或者医学观察期间的」
  - 节点 `{"label": "Situation", "name": "疑似职业病病人在诊断或医学观察期间", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:劳动者患职业病被确认丧失劳动能力` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「在本单位患职业病或者因工负伤并被确认丧失或者部分丧失劳动能力的」
  - 节点 `{"label": "Situation", "name": "劳动者患职业病被确认丧失劳动能力", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:劳动者非因工负伤在医疗期内` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「患病或者非因工负伤，在规定的医疗期内的」
  - 节点 `{"label": "Situation", "name": "劳动者非因工负伤在医疗期内", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:女职工在孕期产期哺乳期` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 4, "actors": ["劳动者"]}`
  - 证据「女职工在孕期、产期、哺乳期的」
  - 节点 `{"label": "Situation", "name": "女职工在孕期产期哺乳期", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:42` → `Situation:劳动者连续工作满十五年且距退休不足五年` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": 5, "actors": ["劳动者"]}`
  - 证据「在本单位连续工作满十五年，且距法定退休年龄不足五年的」
  - 节点 `{"label": "Situation", "name": "劳动者连续工作满十五年且距退休不足五年", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf:42` → `Consequence:用人单位解除劳动合同` · `{"source_article": "ldhtf:42", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「用人单位不得依照本法第四十条、第四十一条的规定解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位解除劳动合同", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:42` · B `ldf:29` · ldhtf:42 cross 第 1 位（0.9333） · `SUPERSEDES` `A->B` · 置信度 0.86 · `accepted`。《劳动合同法》第四十二条与《劳动法》第二十九条均规定用人单位不得解除劳动合同的劳动者情形，但前者将禁止解除的法定情形扩展至离岗前职业健康检查、疑似职业病诊断观察期、连续工作满十五年且距退休不足五年等，并对应不同的解除依据条款；两者对同一事项规定不一致，新法在更广范围内优先适用，构成对旧条相应范围的替代。 范围：用人单位不得依照《劳动合同法》第四十条、第四十一条解除劳动合同的情形范围，替代《劳动法》第二十九条关于不得依据该法第二十六条、第二十七条解除劳动合同的情形范围
- A `ldhtf:42` · B `ldf:25` · ldhtf:42 cross 第 2 位（0.8843） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位不得依第四十条、第四十一条解除的六种情形，B条规定用人单位可解除劳动合同的四种情形，二者分属禁止解除与允许解除的不同规则，主题相关但无替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:42` · B `ldhtf_ssl:18` · ldhtf:42 cross 第 3 位（0.8762） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位不得依第40、41条解除劳动合同的禁止性情形（针对用人单位解除权），B条规定劳动者可依劳动合同法条件程序解除劳动合同的情形（针对劳动者解除权）。两者分别规范不同主体的解除权，主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:42` · B `ldf:26` · ldhtf:42 cross 第 4 位（0.8731） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是对用人单位依据第四十条、第四十一条解除劳动合同的限制（禁止性规定），B条规定的是用人单位提前三十日书面通知即可解除的三种情形。两者主题相关但规范内容不同：A并未细化或执行B，B也未规定违反A的法律责任或罚则，且不存在同一事项上新旧规定不一致的替代关系。
- A `ldhtf:42` · B `ldhtf_ssl:19` · ldhtf:42 cross 第 5 位（0.8665） · `NONE` `A->B` · 置信度 0.9 · `model_none`。第四十二条是对用人单位依据第四十条、第四十一条解除劳动合同的限制（禁止性情形），实施条例第十九条列举的是用人单位可以解除劳动合同的情形，二者主题相关但规范方向不同：前者设定解除限制，后者列举可解除情形，并非对同一事项作出不一致规定，也不构成程序或要件的细化，更非罚则。
- A `ldf:12` · B `ldhtf:42` · ldf:12 cross 第 3 位（0.6373） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是就业反歧视的一般原则，B条是用人单位不得解除劳动合同的特定情形限制，二者主题不同且无引用或冲突，不能构成替代、细化或罚则关系。
- A `ldf:65` · B `ldhtf:42` · ldf:65 cross 第 1 位（0.6431） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务；B条规定特定情形下不得依第四十条、第四十一条解除劳动合同。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi2:17` · B `ldhtf:42` · jieshi2:17 cross 第 1 位（0.8312） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了B条第42条第1项关于未进行离岗前职业健康检查时解除限制的后果：B条仅禁止用人单位依第40、41条解除，A条进一步规定劳动者在解除后请求继续履行劳动合同的，法院予以支持，并明确两种例外情形，属于对基础解除限制的程序与要件细化。

## 《劳动合同法》第四十五条 · `ldhtf:45`

入样依据：C03。

### 原文

> 第四十五条 劳动合同期满，有本法第四十二条规定情形之一的，劳动合同应当续延至相应的情形消失时终止。但是，本法第四十二条第二项规定丧失或者部分丧失劳动能力劳动者的劳动合同的终止，按照国家有关工伤保险的规定执行。

### 节点与边

- `SUPERSEDES` `ldhtf:45` → `ldf:23` · `{"source_article": "ldhtf:45", "reason": "《劳动合同法》第四十五条针对合同期满终止设置了法定续延规则，与《劳动法》第二十三条“合同期满即行终止”的一般规则在同一事项上不一致，且未明文废止后者，属于新法在特定情形范围内优先适用、替代旧法一般规定的关系。", "confidence": 0.9, "scope": "劳动合同期满时，存在《劳动合同法》第四十二条规定情形（丧失或部分丧失劳动能力者按工伤保险规定除外）的，劳动合同不即行终止，而应续延至相应情形消失时终止；在此范围内替代《劳动法》第二十三条关于合同期满即行终止的规定"}`
- `ELABORATES` `jieshi2:8` → `ldhtf:45` · `{"source_article": "jieshi2:8", "reason": "A条在B条基础上，将劳动合同期满自动续延的具体情形细化为劳动合同法第四十二条禁止解除情形、实施条例第十七条服务期未到期、工会法第十九条任期未届满三类，并明确此类情形不属于未订立书面劳动合同，属于对B条续延规则的细化执行，二者不冲突。", "confidence": 0.86}`
- `ABOUT` `ldhtf:45` → `Concept:劳动合同续延` · `{"source_article": "ldhtf:45", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动合同应当续延至相应的情形消失时终止」
  - 节点 `{"label": "Concept", "name": "劳动合同续延", "aliases": []}`
- `ABOUT` `ldhtf:45` → `Concept:丧失或者部分丧失劳动能力` · `{"source_article": "ldhtf:45", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「丧失或者部分丧失劳动能力」
  - 节点 `{"label": "Concept", "name": "丧失或者部分丧失劳动能力", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:45` → `Situation:劳动者有本法第四十二条规定情形` · `{"source_article": "ldhtf:45", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「有本法第四十二条规定情形之一的」
  - 节点 `{"label": "Situation", "name": "劳动者有本法第四十二条规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:45` → `Situation:劳动合同期满` · `{"source_article": "ldhtf:45", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同期满」
  - 节点 `{"label": "Situation", "name": "劳动合同期满", "aliases": [], "actors": ["劳动者", "用人单位"]}`

### 法条对候选判定

- A `ldhtf:45` · B `ldf:23` · ldhtf:45 cross 第 1 位（0.8449） · `SUPERSEDES` `A->B` · 置信度 0.9 · `accepted`。《劳动合同法》第四十五条针对合同期满终止设置了法定续延规则，与《劳动法》第二十三条“合同期满即行终止”的一般规则在同一事项上不一致，且未明文废止后者，属于新法在特定情形范围内优先适用、替代旧法一般规定的关系。 范围：劳动合同期满时，存在《劳动合同法》第四十二条规定情形（丧失或部分丧失劳动能力者按工伤保险规定除外）的，劳动合同不即行终止，而应续延至相应情形消失时终止；在此范围内替代《劳动法》第二十三条关于合同期满即行终止的规定
- A `ldhtf:45` · B `jieshi2:16` · ldhtf:45 cross 第 2 位（0.8377） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动合同期满时因第四十二条情形应续延至情形消失，属于终止的法定续延规则；B条列举法院认定违法解除或终止后“劳动合同已经不能继续履行”的具体情形，其中第一项涉及期满且不存在应续订、续延情形，但B条是对劳动合同法第四十八条的解释性细化，并非针对A条第四十五条的替代或罚则，两条也不构成同一事项上的新旧替代或程序细化关系。
- A `ldhtf:45` · B `jieshi1:34` · ldhtf:45 cross 第 3 位（0.8360） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动合同期满遇第四十二条情形应续延至情形消失时终止，属终止时点的特殊规则；B条规定合同期满后劳动者继续工作且单位无异议时视为按原条件继续履行，并可视为无固定期限关系，属事实劳动关系认定规则。两者主题相关但规范对象与法律效果不同，B未细化A的续延程序或要件，A也未规定违反B的责任，且无显式引用或冲突，不能确立替代、细化或制裁关系。
- A `ldhtf:45` · B `ldhtf_ssl:17` · ldhtf:45 cross 第 4 位（0.8333） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同期满遇第四十二条情形时续延至情形消失，B条规定服务期未满时续延至服务期满，二者针对不同续延事由，属并列补充关系，不存在替代或细化关系，也不构成罚则。
- A `ldhtf:45` · B `ldhtf_ssl:18` · ldhtf:45 cross 第 5 位（0.8255） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动合同期满时因第四十二条情形而续延终止，B条列举劳动者可解除劳动合同的情形，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `jieshi2:8` · B `ldhtf:45` · jieshi2:8 cross 第 5 位（0.8223） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条在B条基础上，将劳动合同期满自动续延的具体情形细化为劳动合同法第四十二条禁止解除情形、实施条例第十七条服务期未到期、工会法第十九条任期未届满三类，并明确此类情形不属于未订立书面劳动合同，属于对B条续延规则的细化执行，二者不冲突。
- A `shbxf:46` · B `ldhtf:45` · shbxf:46 cross 第 5 位（0.6844） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取期限与缴费年限的对应关系，B条规定劳动合同期满时因第四十二条情形而续延终止。两者主题不同，无引用、无冲突，也不构成罚则或细化关系。
- A `gsbxtl:29` · B `ldhtf:45` · gsbxtl:29 cross 第 4 位（0.6459） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款，属于鉴定程序期限规则；B条规定劳动合同期满遇第四十二条情形时续延终止，并指向工伤保险规定处理丧失劳动能力劳动者的终止问题。两者主题不同，无显式引用、无程序细化或罚则关系，不能确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:45", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "用人单位续延劳动合同至情形消失时终止", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "劳动合同应当续延至相应的情形消失时终止"}}`
- `{"article": "ldhtf:45", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "按工伤保险规定执行劳动合同终止", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "按照国家有关工伤保险的规定执行"}}`

## 《劳动合同法》第四十六条 · `ldhtf:46`

入样依据：C09、C17。

### 原文

> 第四十六条 有下列情形之一的，用人单位应当向劳动者支付经济补偿：
> （一）劳动者依照本法第三十八条规定解除劳动合同的；
> （二）用人单位依照本法第三十六条规定向劳动者提出解除劳动合同并与劳动者协商一致解除劳动合同的；
> （三）用人单位依照本法第四十条规定解除劳动合同的；
> （四）用人单位依照本法第四十一条第一款规定解除劳动合同的；
> （五）除用人单位维持或者提高劳动合同约定条件续订劳动合同，劳动者不同意续订的情形外，依照本法第四十四条第一项规定终止固定期限劳动合同的；
> （六）依照本法第四十四条第四项、第五项规定终止劳动合同的；
> （七）法律、行政法规规定的其他情形。

### 节点与边

- `ELABORATES` `jieshi1:45` → `ldhtf:46` · `{"source_article": "jieshi1:45", "reason": "《劳动争议解释（一）》第四十五条细化了《劳动合同法》第四十六条第一项所引用的劳动者依第三十八条解除劳动合同情形，明确用人单位以暴力威胁、未按约支付报酬或提供劳动条件、克扣拖欠工资、拒付加班费、低于最低工资支付等迫使劳动者解除时，应支付经济补偿，为第四十六条经济补偿义务增添具体认定情形，二者不冲突。", "confidence": 0.82}`
- `ELABORATES` `ldhtf:46` → `ldf:28` · `{"source_article": "ldhtf:46", "reason": "《劳动合同法》第四十六条在《劳动法》第二十八条概括规定用人单位解除劳动合同应给予经济补偿的基础上，具体列举了应当支付经济补偿的七类情形，细化了经济补偿的适用条件，属于对基础条文的执行性细化。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:22` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:22", "reason": "实施条例第二十二条针对以完成一定工作任务为期限的劳动合同因任务完成而终止的情形，明确用人单位应依照劳动合同法第四十七条支付经济补偿，细化了劳动合同法第四十六条经济补偿适用情形中未直接列明的任务完成终止类型，属于对经济补偿支付义务具体适用情形的补充规定。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:23` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:23", "reason": "实施条例第二十三条在劳动合同法第四十六条经济补偿义务基础上，针对工伤职工劳动合同依法终止的情形，补充规定用人单位还须依工伤保险规定支付一次性工伤医疗补助金和伤残就业补助金，属于对经济补偿相关规定的具体细化，且两条不冲突。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:85` → `ldhtf:46` · `{"source_article": "ldhtf:85", "reason": "第八十五条为用人单位未依法支付经济补偿等行为设定了加付赔偿金等法律后果，而第四十六条正是规定用人单位应当支付经济补偿的行为规范，罚则指向该义务规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:87` → `ldhtf:46` · `{"source_article": "ldhtf:87", "reason": "第八十七条规定用人单位违反本法规定解除或终止劳动合同时的赔偿金责任（按第四十七条经济补偿标准二倍支付），属于对违法解除/终止行为的法律后果；第四十六条列举了用人单位应支付经济补偿的合法解除或终止情形，构成解除和终止的行为规范框架。第八十七条的赔偿金以“违反本法规定解除或者终止”为前提，指向第四十六条等解除终止规范所确立的合法条件，属于罚则对行为规范的制裁关系。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:25` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:25", "reason": "A条针对用人单位违法解除或终止劳动合同并已依《劳动合同法》第八十七条支付赔偿金的情形，明确不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，细化了违法解除后果与第四十六条经济补偿支付规则之间的衔接与排除适用，属于对B条经济补偿制度的具体执行性规定。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:27` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。", "confidence": 0.9}`
- `ELABORATES` `jieshi1:46` → `ldhtf:46` · `{"source_article": "jieshi1:46", "reason": "《劳动争议解释（一）》第四十六条细化了《劳动合同法》第四十六条经济补偿计算中工作年限的认定规则：当劳动者非因本人原因被安排到新用人单位、原单位未支付经济补偿，且发生该条所列解除或终止情形时，明确将原单位工作年限合并计算为新单位工作年限，并列举了‘非因本人原因’的具体情形，属于对经济补偿支付中工作年限计算这一具体内容的细化，不构成冲突或替代。", "confidence": 0.86}`
- `ELABORATES` `jieshi2:19` → `ldhtf:46` · `{"source_article": "jieshi2:19", "reason": "A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。", "confidence": 0.82}`
- `ABOUT` `ldhtf:46` → `Concept:经济补偿` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf:46` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `ABOUT` `ldhtf:46` → `Concept:固定期限劳动合同` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "固定期限劳动合同", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:劳动者依第三十八条解除劳动合同` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「劳动者依照本法第三十八条规定解除劳动合同的」
  - 节点 `{"label": "Situation", "name": "劳动者依第三十八条解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:用人单位提出解除并与劳动者协商一致解除` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位依照本法第三十六条规定向劳动者提出解除劳动合同并与劳动者协商一致解除劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位提出解除并与劳动者协商一致解除", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:用人单位依照本法第四十条解除劳动合同` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 3, "actors": ["用人单位"]}`
  - 证据「用人单位依照本法第四十条规定解除劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位依照本法第四十条解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:用人单位依照本法第四十一条第一款解除劳动合同` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 4, "actors": ["用人单位"]}`
  - 证据「用人单位依照本法第四十一条第一款规定解除劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位依照本法第四十一条第一款解除劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:用人单位不续订固定期限劳动合同而终止` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 5, "actors": ["用人单位"]}`
  - 证据「依照本法第四十四条第一项规定终止固定期限劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位不续订固定期限劳动合同而终止", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:依照本法第四十四条第四项终止劳动合同` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 6, "actors": ["用人单位"]}`
  - 证据「依照本法第四十四条第四项、第五项规定终止劳动合同的」
  - 节点 `{"label": "Situation", "name": "依照本法第四十四条第四项终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:46` → `Situation:法律、行政法规规定的其他情形` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": 7, "actors": ["其他"]}`
  - 证据「法律、行政法规规定的其他情形」
  - 节点 `{"label": "Situation", "name": "法律、行政法规规定的其他情形", "aliases": [], "actors": ["其他"]}`
- `PROVIDES` `ldhtf:46` → `Consequence:用人单位向劳动者支付经济补偿` · `{"source_article": "ldhtf:46", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位应当向劳动者支付经济补偿」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者支付经济补偿", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:46` · B `jieshi1:45` · ldhtf:46 cross 第 1 位（0.8857） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动争议解释（一）》第四十五条细化了《劳动合同法》第四十六条第一项所引用的劳动者依第三十八条解除劳动合同情形，明确用人单位以暴力威胁、未按约支付报酬或提供劳动条件、克扣拖欠工资、拒付加班费、低于最低工资支付等迫使劳动者解除时，应支付经济补偿，为第四十六条经济补偿义务增添具体认定情形，二者不冲突。
- A `ldhtf:46` · B `ldf:28` · ldhtf:46 cross 第 2 位（0.8814）、ldf:28 cross 第 1 位（0.8814） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《劳动合同法》第四十六条在《劳动法》第二十八条概括规定用人单位解除劳动合同应给予经济补偿的基础上，具体列举了应当支付经济补偿的七类情形，细化了经济补偿的适用条件，属于对基础条文的执行性细化。
- A `ldhtf:46` · B `ldhtf_ssl:22` · ldhtf:46 cross 第 3 位（0.8598） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第二十二条针对以完成一定工作任务为期限的劳动合同因任务完成而终止的情形，明确用人单位应依照劳动合同法第四十七条支付经济补偿，细化了劳动合同法第四十六条经济补偿适用情形中未直接列明的任务完成终止类型，属于对经济补偿支付义务具体适用情形的补充规定。
- A `ldhtf:46` · B `ldhtf_ssl:23` · ldhtf:46 cross 第 4 位（0.8452） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第二十三条在劳动合同法第四十六条经济补偿义务基础上，针对工伤职工劳动合同依法终止的情形，补充规定用人单位还须依工伤保险规定支付一次性工伤医疗补助金和伤残就业补助金，属于对经济补偿相关规定的具体细化，且两条不冲突。
- A `ldhtf:46` · B `ldhtf_ssl:18` · ldhtf:46 cross 第 5 位（0.8403） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位应支付经济补偿的情形，B条列举劳动者可解除劳动合同的情形，二者主题不同且无显式引用或冲突，B条并非细化A条，A条也非B条行为的罚则，无法确立所列关系。
- A `ldhtf:85` · B `ldhtf:46` · ldhtf:85 liability 第 6 位（0.8312） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第八十五条为用人单位未依法支付经济补偿等行为设定了加付赔偿金等法律后果，而第四十六条正是规定用人单位应当支付经济补偿的行为规范，罚则指向该义务规范。
- A `ldhtf:87` · B `ldhtf:46` · ldhtf:87 liability 第 2 位（0.8509） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第八十七条规定用人单位违反本法规定解除或终止劳动合同时的赔偿金责任（按第四十七条经济补偿标准二倍支付），属于对违法解除/终止行为的法律后果；第四十六条列举了用人单位应支付经济补偿的合法解除或终止情形，构成解除和终止的行为规范框架。第八十七条的赔偿金以“违反本法规定解除或者终止”为前提，指向第四十六条等解除终止规范所确立的合法条件，属于罚则对行为规范的制裁关系。
- A `ldf:44` · B `ldhtf:46` · ldf:44 cross 第 5 位（0.7870） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定加班工资支付标准，B条规定用人单位支付经济补偿的情形，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf_ssl:10` · B `ldhtf:46` · ldhtf_ssl:10 cross 第 4 位（0.7488） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工作年限合并计算及已付经济补偿后不再重复计算，属于经济补偿年限计算规则；B条列举用人单位应支付经济补偿的情形，属于支付义务的触发条件。二者主题相关但规范内容不同，A未细化B的适用情形，B也未规定违反A的责任，且无显式引用或冲突，不能确立所给关系。
- A `ldhtf_ssl:25` · B `ldhtf:46` · ldhtf_ssl:25 cross 第 2 位（0.8143） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条针对用人单位违法解除或终止劳动合同并已依《劳动合同法》第八十七条支付赔偿金的情形，明确不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，细化了违法解除后果与第四十六条经济补偿支付规则之间的衔接与排除适用，属于对B条经济补偿制度的具体执行性规定。
- A `ldhtf_ssl:27` · B `ldhtf:46` · ldhtf_ssl:27 cross 第 2 位（0.8209） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。
- A `jieshi1:46` · B `ldhtf:46` · jieshi1:46 cross 第 2 位（0.7818） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。《劳动争议解释（一）》第四十六条细化了《劳动合同法》第四十六条经济补偿计算中工作年限的认定规则：当劳动者非因本人原因被安排到新用人单位、原单位未支付经济补偿，且发生该条所列解除或终止情形时，明确将原单位工作年限合并计算为新单位工作年限，并列举了‘非因本人原因’的具体情形，属于对经济补偿支付中工作年限计算这一具体内容的细化，不构成冲突或替代。
- A `jieshi2:19` · B `ldhtf:46` · jieshi2:19 cross 第 5 位（0.7791） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。

## 《劳动合同法》第四十七条 · `ldhtf:47`

入样依据：C01、C06、C08。

### 原文

> 第四十七条 经济补偿按劳动者在本单位工作的年限，每满一年支付一个月工资的标准向劳动者支付。六个月以上不满一年的，按一年计算；不满六个月的，向劳动者支付半个月工资的经济补偿。
> 劳动者月工资高于用人单位所在直辖市、设区的市级人民政府公布的本地区上年度职工月平均工资三倍的，向其支付经济补偿的标准按职工月平均工资三倍的数额支付，向其支付经济补偿的年限最高不超过十二年。
> 本条所称月工资是指劳动者在劳动合同解除或者终止前十二个月的平均工资。

### 节点与边

- `ELABORATES` `ldhtf_ssl:10` → `ldhtf:47` · `{"source_article": "ldhtf_ssl:10", "reason": "实施条例第十条细化了劳动合同法第四十七条经济补偿计算中'在本单位工作年限'的认定规则：规定非因本人原因被安排到新用人单位时原单位工作年限合并计算，并明确原单位已支付经济补偿后新单位不再重复计算该年限，为第四十七条的年限计算增添了具体适用标准，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `ldhtf:47` → `ldf:28` · `{"source_article": "ldhtf:47", "reason": "《劳动法》第二十八条仅规定依第二十四、二十六、二十七条解除时应依国家有关规定给予经济补偿，未明确补偿标准；《劳动合同法》第四十七条具体规定了经济补偿的计算标准（按工作年限、月工资基数、高薪封顶及年限上限），属于对经济补偿支付规则的具体化，细化执行上位法的一般性规定，二者不冲突。", "confidence": 0.85}`
- `ABOUT` `ldhtf:47` → `Concept:经济补偿` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf:47` → `Concept:月工资` · `{"source_article": "ldhtf:47", "paragraph": 3, "item": null, "role": "define"}`
  - 证据「本条所称月工资是指劳动者在劳动合同解除或者终止前十二个月的平均工资」
  - 节点 `{"label": "Concept", "name": "月工资", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:47` → `Situation:劳动者在本单位工作满一年` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「每满一年」
  - 节点 `{"label": "Situation", "name": "劳动者在本单位工作满一年", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:47` → `Situation:劳动者在本单位工作六个月以上不满一年` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「六个月以上不满一年的」
  - 节点 `{"label": "Situation", "name": "劳动者在本单位工作六个月以上不满一年", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:47` → `Situation:劳动者在本单位工作不满六个月` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「不满六个月的」
  - 节点 `{"label": "Situation", "name": "劳动者在本单位工作不满六个月", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:47` → `Situation:劳动者月工资高于本地区上年度职工月平均工资三倍` · `{"source_article": "ldhtf:47", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者月工资高于用人单位所在直辖市、设区的市级人民政府公布的本地区上年度职工月平均工资三倍的」
  - 节点 `{"label": "Situation", "name": "劳动者月工资高于本地区上年度职工月平均工资三倍", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf:47` → `Consequence:用人单位按一年计算支付经济补偿` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「六个月以上不满一年的，按一年计算」
  - 节点 `{"label": "Consequence", "name": "用人单位按一年计算支付经济补偿", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:47` → `Consequence:用人单位向劳动者支付半个月工资的经济补偿` · `{"source_article": "ldhtf:47", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「不满六个月的，向劳动者支付半个月工资的经济补偿」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者支付半个月工资的经济补偿", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:47` · B `jieshi1:36` · ldhtf:47 cross 第 1 位（0.7959） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定解除或终止劳动合同时经济补偿的一般计算标准（按工作年限、月工资基数及三倍封顶），B条规定竞业限制未约定经济补偿时劳动者履行义务后可按月平均工资30%主张补偿。二者针对不同事项（一般解除经济补偿与竞业限制补偿），B未细化A的计算规则，A也未规定违反B义务的罚则，不存在替代、细化或制裁关系。
- A `ldhtf:47` · B `ldhtf_ssl:25` · ldhtf:47 cross 第 2 位（0.7808） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定经济补偿的计算标准与月工资口径，B条规定支付赔偿金后不再支付经济补偿及赔偿金计算年限，二者主题相关但规范内容不同，B未明确指向A条的经济补偿计算规则，也不存在替代或罚则指向行为规范的关系。
- A `ldhtf:47` · B `ldhtf_ssl:10` · ldhtf:47 cross 第 3 位（0.7669）、ldhtf_ssl:10 cross 第 3 位（0.7669） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十条细化了劳动合同法第四十七条经济补偿计算中'在本单位工作年限'的认定规则：规定非因本人原因被安排到新用人单位时原单位工作年限合并计算，并明确原单位已支付经济补偿后新单位不再重复计算该年限，为第四十七条的年限计算增添了具体适用标准，且两条不冲突。
- A `ldhtf:47` · B `ldf:28` · ldhtf:47 cross 第 4 位（0.7548） · `ELABORATES` `A->B` · 置信度 0.85 · `accepted`。《劳动法》第二十八条仅规定依第二十四、二十六、二十七条解除时应依国家有关规定给予经济补偿，未明确补偿标准；《劳动合同法》第四十七条具体规定了经济补偿的计算标准（按工作年限、月工资基数、高薪封顶及年限上限），属于对经济补偿支付规则的具体化，细化执行上位法的一般性规定，二者不冲突。
- A `ldhtf:47` · B `ldf:44` · ldhtf:47 cross 第 5 位（0.7526） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定解除或终止劳动合同时经济补偿的计算标准，B条规定加班工资的支付标准，二者规范对象不同，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:47", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位按每满一年支付一个月工资标准向劳动者支付经济补偿", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "经济补偿按劳动者在本单位工作的年限，每满一年支付一个月工资的标准向劳动者支付", "polarity": "positive"}}`
- `{"article": "ldhtf:47", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位按职工月平均工资三倍数额支付经济补偿且年限最高不超过十二年", "bearers": ["用人单位"], "paragraph": 2, "item": null, "evidence": "向其支付经济补偿的标准按职工月平均工资三倍的数额支付，向其支付经济补偿的年限最高不超过十二年", "polarity": "positive"}}`

## 《劳动合同法》第五十条 · `ldhtf:50`

入样依据：C18。

### 原文

> 第五十条 用人单位应当在解除或者终止劳动合同时出具解除或者终止劳动合同的证明，并在十五日内为劳动者办理档案和社会保险关系转移手续。
> 劳动者应当按照双方约定，办理工作交接。用人单位依照本法有关规定应当向劳动者支付经济补偿的，在办结工作交接时支付。
> 用人单位对已经解除或者终止的劳动合同的文本，至少保存二年备查。

### 节点与边

- `ELABORATES` `ldhtf_ssl:24` → `ldhtf:50` · `{"source_article": "ldhtf_ssl:24", "reason": "《劳动合同法实施条例》第二十四条细化了《劳动合同法》第五十条第一款中用人单位出具解除、终止劳动合同证明的义务，明确该证明应当写明劳动合同期限、解除或终止日期、工作岗位、在本单位的工作年限等具体内容，属于对基础条文的具体化执行，且两条规定不冲突。", "confidence": 0.9}`
- `ABOUT` `ldhtf:50` → `Concept:经济补偿` · `{"source_article": "ldhtf:50", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf:50` → `Concept:劳动合同解除或终止证明` · `{"source_article": "ldhtf:50", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解除或者终止劳动合同的证明」
  - 节点 `{"label": "Concept", "name": "劳动合同解除或终止证明", "aliases": []}`
- `ABOUT` `ldhtf:50` → `Concept:劳动合同文本保存` · `{"source_article": "ldhtf:50", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「劳动合同的文本，至少保存二年备查」
  - 节点 `{"label": "Concept", "name": "劳动合同文本保存", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:50` → `Situation:用人单位解除或终止劳动合同` · `{"source_article": "ldhtf:50", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位应当在解除或者终止劳动合同时」
  - 节点 `{"label": "Situation", "name": "用人单位解除或终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:50` → `Situation:劳动者办理工作交接` · `{"source_article": "ldhtf:50", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者应当按照双方约定，办理工作交接」
  - 节点 `{"label": "Situation", "name": "劳动者办理工作交接", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:50` → `Situation:用人单位应支付经济补偿` · `{"source_article": "ldhtf:50", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依照本法有关规定应当向劳动者支付经济补偿的」
  - 节点 `{"label": "Situation", "name": "用人单位应支付经济补偿", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:50` → `Consequence:用人单位出具解除或终止劳动合同证明` · `{"source_article": "ldhtf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位应当在解除或者终止劳动合同时出具解除或者终止劳动合同的证明」
  - 节点 `{"label": "Consequence", "name": "用人单位出具解除或终止劳动合同证明", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:50` → `Consequence:用人单位办理档案和社会保险关系转移手续` · `{"source_article": "ldhtf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「并在十五日内为劳动者办理档案和社会保险关系转移手续」
  - 节点 `{"label": "Consequence", "name": "用人单位办理档案和社会保险关系转移手续", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:50` → `Consequence:用人单位在办结工作交接时支付经济补偿` · `{"source_article": "ldhtf:50", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「在办结工作交接时支付」
  - 节点 `{"label": "Consequence", "name": "用人单位在办结工作交接时支付经济补偿", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:50` → `Consequence:用人单位保存劳动合同文本二年备查` · `{"source_article": "ldhtf:50", "paragraph": 3, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位对已经解除或者终止的劳动合同的文本，至少保存二年备查」
  - 节点 `{"label": "Consequence", "name": "用人单位保存劳动合同文本二年备查", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:50` · B `ldhtf_ssl:5` · ldhtf:50 cross 第 1 位（0.8105） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定解除或终止劳动合同时出具证明、办理档案社保转移、工作交接及经济补偿支付、合同文本保存等义务；B条规定用工一个月内经书面通知劳动者不订立书面合同时用人单位可终止劳动关系且无需支付经济补偿。两者主题不同，B条并非对A条的具体化或程序细化，A条也未规定违反B条行为的法律责任或罚则，无法确立所给三种关系。
- A `ldhtf:50` · B `shbxf:50` · ldhtf:50 cross 第 2 位（0.7871）、shbxf:50 cross 第 1 位（0.7871） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位解除或终止劳动合同时出具证明并办理档案和社保转移，B条规定用人单位出具终止或解除劳动关系证明并告知社保经办机构、失业人员办理失业登记及领取失业保险金手续。两条虽均涉及解除或终止劳动关系证明，但分别服务于劳动合同管理和失业保险待遇，内容互补而非冲突，不存在替代关系；B条未明确指向A条，也未增添A条的程序、要件或标准以细化执行A条，故不构成ELABORATES；B条未规定违反A条义务的法律责任或罚则，故不构成SANCTIONS。
- A `ldhtf:50` · B `ldhtf_ssl:24` · ldhtf:50 cross 第 3 位（0.7852） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。《劳动合同法实施条例》第二十四条细化了《劳动合同法》第五十条第一款中用人单位出具解除、终止劳动合同证明的义务，明确该证明应当写明劳动合同期限、解除或终止日期、工作岗位、在本单位的工作年限等具体内容，属于对基础条文的具体化执行，且两条规定不冲突。
- A `ldhtf:50` · B `ldf:31` · ldhtf:50 cross 第 4 位（0.7827） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定解除或终止时用人单位出具证明、办理档案社保转移、劳动者交接及合同文本保存等程序义务；B条规定劳动者单方解除需提前三十日书面通知。二者规范对象与事项不同，无替代、细化或罚则指向关系。
- A `ldhtf:50` · B `ldf:26` · ldhtf:50 cross 第 5 位（0.7799） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定解除或终止时出具证明、办理档案社保转移、工作交接及文本保存等程序性义务；B条规定用人单位提前三十日书面通知解除的三种实体情形。二者主题不同，无显式引用，不冲突，也不构成细化或罚则关系。

## 《劳动合同法》第六十三条 · `ldhtf:63`

入样依据：C10。

### 原文

> 第六十三条 被派遣劳动者享有与用工单位的劳动者同工同酬的权利。用工单位应当按照同工同酬原则，对被派遣劳动者与本单位同类岗位的劳动者实行相同的劳动报酬分配办法。用工单位无同类岗位劳动者的，参照用工单位所在地相同或者相近岗位劳动者的劳动报酬确定。
> 劳务派遣单位与被派遣劳动者订立的劳动合同和与用工单位订立的劳务派遣协议，载明或者约定的向被派遣劳动者支付的劳动报酬应当符合前款规定。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:63` · `{"source_article": "ldhtf_ssl:35", "reason": "实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。", "confidence": 0.9}`
- `ELABORATES` `ldhtf:63` → `ldf:46` · `{"source_article": "ldhtf:63", "reason": "《劳动合同法》第六十三条针对劳务派遣场景，将《劳动法》第四十六条同工同酬原则细化为用工单位对派遣劳动者与同类岗位劳动者实行相同劳动报酬分配办法的具体义务，并规定无同类岗位时的参照标准，属于对基础同工同酬原则的细化执行，二者不冲突。", "confidence": 0.86}`
- `ABOUT` `ldhtf:63` → `Concept:同工同酬` · `{"source_article": "ldhtf:63", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「同工同酬」
  - 节点 `{"label": "Concept", "name": "同工同酬", "aliases": []}`
- `ABOUT` `ldhtf:63` → `Concept:劳动报酬分配办法` · `{"source_article": "ldhtf:63", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「相同的劳动报酬分配办法」
  - 节点 `{"label": "Concept", "name": "劳动报酬分配办法", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:63` → `Situation:用工单位无同类岗位劳动者` · `{"source_article": "ldhtf:63", "paragraph": 1, "item": null, "actors": ["用工单位"]}`
  - 证据「用工单位无同类岗位劳动者的」
  - 节点 `{"label": "Situation", "name": "用工单位无同类岗位劳动者", "aliases": [], "actors": ["用工单位"]}`
- `PROVIDES` `ldhtf:63` → `Consequence:用工单位实行相同劳动报酬分配办法` · `{"source_article": "ldhtf:63", "paragraph": 1, "item": null, "bearers": ["用工单位"], "polarity": "positive"}`
  - 证据「对被派遣劳动者与本单位同类岗位的劳动者实行相同的劳动报酬分配办法」
  - 节点 `{"label": "Consequence", "name": "用工单位实行相同劳动报酬分配办法", "aliases": [], "bearers": ["用工单位"]}`
- `PROVIDES` `ldhtf:63` → `Consequence:劳务派遣单位约定劳动报酬符合同工同酬规定` · `{"source_article": "ldhtf:63", "paragraph": 2, "item": null, "bearers": ["劳务派遣单位"], "polarity": "positive"}`
  - 证据「载明或者约定的向被派遣劳动者支付的劳动报酬应当符合前款规定」
  - 节点 `{"label": "Consequence", "name": "劳务派遣单位约定劳动报酬符合同工同酬规定", "aliases": [], "bearers": ["劳务派遣单位"]}`

### 法条对候选判定

- A `ldhtf:63` · B `ldhtf_ssl:29` · ldhtf:63 cross 第 1 位（0.7636）、ldhtf_ssl:29 cross 第 5 位（0.7636） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定被派遣劳动者同工同酬权利及劳动报酬分配办法，B条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者合法权益。B条指向第六十二条而非第六十三条，且未就同工同酬事项增添程序、要件或标准，二者不构成细化；亦无罚则或替代关系。
- A `ldhtf:63` · B `ldhtf_ssl:35` · ldhtf:63 cross 第 2 位（0.7465） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。
- A `ldhtf:63` · B `ldf:44` · ldhtf:63 cross 第 3 位（0.7378） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动合同法第63条）规定被派遣劳动者同工同酬权利及用工单位实行相同劳动报酬分配办法的义务；B条（劳动法第44条）规定加班工资的法定标准。两者主题不同，A不细化B的加班工资标准，B也不是对违反A同工同酬义务的罚则，且无显式引用或冲突，无法确立任一关系。
- A `ldhtf:63` · B `ldf:46` · ldhtf:63 cross 第 4 位（0.7370） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。《劳动合同法》第六十三条针对劳务派遣场景，将《劳动法》第四十六条同工同酬原则细化为用工单位对派遣劳动者与同类岗位劳动者实行相同劳动报酬分配办法的具体义务，并规定无同类岗位时的参照标准，属于对基础同工同酬原则的细化执行，二者不冲突。
- A `ldhtf:63` · B `ldhtf_ssl:31` · ldhtf:63 cross 第 5 位（0.7310） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定被派遣劳动者同工同酬权利及劳动报酬分配办法，B条规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同的经济补偿适用劳动合同法第四十六条、第四十七条。两者主题不同，B未细化A的同工同酬规则，A也未规定违反B的法律责任，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:63", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用工单位参照所在地相同或相近岗位确定劳动报酬", "bearers": ["用工单位"], "paragraph": 1, "item": null, "evidence": "参照用工单位所在地相同或者相近岗位劳动者的劳动报酬确定", "polarity": "positive"}}`

## 《劳动合同法》第六十五条 · `ldhtf:65`

入样依据：C09。

### 原文

> 第六十五条 被派遣劳动者可以依照本法第三十六条、第三十八条的规定与劳务派遣单位解除劳动合同。
> 被派遣劳动者有本法第三十九条和第四十条第一项、第二项规定情形的，用工单位可以将劳动者退回劳务派遣单位，劳务派遣单位依照本法有关规定，可以与劳动者解除劳动合同。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:32` → `ldhtf:65` · `{"source_article": "ldhtf_ssl:32", "reason": "B条规定劳务派遣单位违法解除或终止被派遣劳动者劳动合同的法律后果（依照劳动合同法第四十八条执行），指向A条中劳务派遣单位解除劳动合同的规范（含第2款退回后解除的情形），属于对违反解除规范的责任规定。", "confidence": 0.72}`
- `SANCTIONS` `ldhtf:92` → `ldhtf:65` · `{"source_article": "ldhtf:92", "reason": "第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十五条关于被派遣劳动者解除劳动合同及用工单位退回、劳务派遣单位解除劳动合同的规范，罚则指向该行为规范。", "confidence": 0.78}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:65` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。", "confidence": 0.78}`
- `ABOUT` `ldhtf:65` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:65", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `ABOUT` `ldhtf:65` → `Concept:劳动合同解除` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Concept", "name": "劳动合同解除", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:65` → `Situation:被派遣劳动者依照本法第三十六条解除劳动合同` · `{"source_article": "ldhtf:65", "paragraph": 1, "item": null, "actors": ["劳务派遣单位", "劳动者"]}`
  - 证据「被派遣劳动者可以依照本法第三十六条、第三十八条的规定与劳务派遣单位解除劳动合同」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者依照本法第三十六条解除劳动合同", "aliases": [], "actors": ["劳务派遣单位", "劳动者"]}`
- `APPLIES_WHEN` `ldhtf:65` → `Situation:被派遣劳动者依照本法第三十八条解除劳动合同` · `{"source_article": "ldhtf:65", "paragraph": 1, "item": null, "actors": ["劳务派遣单位", "劳动者"]}`
  - 证据「被派遣劳动者可以依照本法第三十六条、第三十八条的规定与劳务派遣单位解除劳动合同」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者依照本法第三十八条解除劳动合同", "aliases": [], "actors": ["劳务派遣单位", "劳动者"]}`
- `APPLIES_WHEN` `ldhtf:65` → `Situation:被派遣劳动者有本法第三十九条规定情形` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「被派遣劳动者有本法第三十九条和第四十条第一项、第二项规定情形的」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者有本法第三十九条规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:65` → `Situation:被派遣劳动者有本法第四十条第一项规定情形` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「被派遣劳动者有本法第三十九条和第四十条第一项、第二项规定情形的」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者有本法第四十条第一项规定情形", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldhtf:65` → `Situation:被派遣劳动者有本法第四十条第二项规定情形` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「被派遣劳动者有本法第三十九条和第四十条第一项、第二项规定情形的」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者有本法第四十条第二项规定情形", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf:65` → `Consequence:用工单位将劳动者退回劳务派遣单位` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "bearers": ["用工单位"], "polarity": "positive"}`
  - 证据「用工单位可以将劳动者退回劳务派遣单位」
  - 节点 `{"label": "Consequence", "name": "用工单位将劳动者退回劳务派遣单位", "aliases": [], "bearers": ["用工单位"]}`
- `PROVIDES` `ldhtf:65` → `Consequence:劳务派遣单位解除劳动合同` · `{"source_article": "ldhtf:65", "paragraph": 2, "item": null, "bearers": ["劳务派遣单位"], "polarity": "positive"}`
  - 证据「劳务派遣单位依照本法有关规定，可以与劳动者解除劳动合同」
  - 节点 `{"label": "Consequence", "name": "劳务派遣单位解除劳动合同", "aliases": [], "bearers": ["劳务派遣单位"]}`

### 法条对候选判定

- A `ldhtf:65` · B `ldhtf_ssl:31` · ldhtf:65 cross 第 1 位（0.8440）、ldhtf_ssl:31 cross 第 1 位（0.8440） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定被派遣劳动者解除劳动合同及用工单位退回、派遣单位解除的情形；B条规定劳务派遣中解除或终止劳动合同的经济补偿适用劳动合同法第四十六条、第四十七条。两者主题相关但规范内容不同，B未细化A的解除条件或程序，A也未规定违反B的责任，不存在替代、细化或罚则关系。
- A `ldhtf:65` · B `ldhtf_ssl:32` · ldhtf:65 cross 第 2 位（0.8402） · `SANCTIONS` `B->A` · 置信度 0.72 · `accepted`。B条规定劳务派遣单位违法解除或终止被派遣劳动者劳动合同的法律后果（依照劳动合同法第四十八条执行），指向A条中劳务派遣单位解除劳动合同的规范（含第2款退回后解除的情形），属于对违反解除规范的责任规定。
- A `ldhtf:65` · B `ldhtf_ssl:18` · ldhtf:65 cross 第 3 位（0.8296） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对被派遣劳动者的解除与退回机制，B条列举劳动者可解除劳动合同的一般情形；两者主题相关但无显式引用，且A条未细化或执行B条，B条也未规定违反A条的法律责任，不构成ELABORATES或SANCTIONS，亦无替代关系。
- A `ldhtf:65` · B `ldf:25` · ldhtf:65 cross 第 4 位（0.8280） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第65条）规定被派遣劳动者解除劳动合同及用工单位退回的情形，其中第2款援引本法第39条和第40条第一、二项作为退回和解除的条件；B条（劳动法第25条）规定用人单位可解除劳动合同的四种情形。两者虽在解除事由上有主题关联，但A条并未明确指向B条，且A条针对劳务派遣这一特别用工形式，B条为一般解除规则，二者不构成同一事项上新法替代旧法的关系，也不存在一条为另一条增设程序、要件或罚则的细化或制裁关系，故无法确立连边。
- A `ldhtf:65` · B `ldf:26` · ldhtf:65 cross 第 5 位（0.8257） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对被派遣劳动者的解除与退回机制，B条是一般用人单位解除劳动合同的提前通知情形；两者主题相关但无显式引用，且A第2款援引的是《劳动合同法》第三十九条、第四十条第一项第二项，并非B条，不构成细化或替代，也无罚则指向行为规范。
- A `ldhtf:92` · B `ldhtf:65` · ldhtf:92 liability 第 4 位（0.7796） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十五条关于被派遣劳动者解除劳动合同及用工单位退回、劳务派遣单位解除劳动合同的规范，罚则指向该行为规范。
- A `ldhtf_ssl:35` · B `ldhtf:65` · ldhtf_ssl:35 cross 第 2 位（0.7882）、ldhtf_ssl:35 liability 第 3 位（0.7882） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。

## 《劳动合同法》第六十六条 · `ldhtf:66`

入样依据：C10。

### 原文

> 第六十六条 劳动合同用工是我国的企业基本用工形式。劳务派遣用工是补充形式，只能在临时性、辅助性或者替代性的工作岗位上实施。
> 前款规定的临时性工作岗位是指存续时间不超过六个月的岗位；辅助性工作岗位是指为主营业务岗位提供服务的非主营业务岗位；替代性工作岗位是指用工单位的劳动者因脱产学习、休假等原因无法工作的一定期间内，可以由其他劳动者替代工作的岗位。
> 用工单位应当严格控制劳务派遣用工数量，不得超过其用工总量的一定比例，具体比例由国务院劳动行政部门规定。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:66` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。", "confidence": 0.9}`
- `ABOUT` `ldhtf:66` → `Concept:劳务派遣用工` · `{"source_article": "ldhtf:66", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳务派遣用工是补充形式」
  - 节点 `{"label": "Concept", "name": "劳务派遣用工", "aliases": []}`
- `ABOUT` `ldhtf:66` → `Concept:临时性工作岗位` · `{"source_article": "ldhtf:66", "paragraph": 2, "item": null, "role": "define"}`
  - 证据「临时性工作岗位是指存续时间不超过六个月的岗位」
  - 节点 `{"label": "Concept", "name": "临时性工作岗位", "aliases": []}`
- `ABOUT` `ldhtf:66` → `Concept:辅助性工作岗位` · `{"source_article": "ldhtf:66", "paragraph": 2, "item": null, "role": "define"}`
  - 证据「辅助性工作岗位是指为主营业务岗位提供服务的非主营业务岗位」
  - 节点 `{"label": "Concept", "name": "辅助性工作岗位", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:66` → `Situation:用工单位在临时性工作岗位使用劳务派遣` · `{"source_article": "ldhtf:66", "paragraph": 1, "item": null, "actors": ["用工单位"]}`
  - 证据「只能在临时性、辅助性或者替代性的工作岗位上实施」
  - 节点 `{"label": "Situation", "name": "用工单位在临时性工作岗位使用劳务派遣", "aliases": [], "actors": ["用工单位"]}`
- `APPLIES_WHEN` `ldhtf:66` → `Situation:用工单位在辅助性工作岗位使用劳务派遣` · `{"source_article": "ldhtf:66", "paragraph": 1, "item": null, "actors": ["用工单位"]}`
  - 证据「只能在临时性、辅助性或者替代性的工作岗位上实施」
  - 节点 `{"label": "Situation", "name": "用工单位在辅助性工作岗位使用劳务派遣", "aliases": [], "actors": ["用工单位"]}`
- `APPLIES_WHEN` `ldhtf:66` → `Situation:用工单位在替代性工作岗位使用劳务派遣` · `{"source_article": "ldhtf:66", "paragraph": 1, "item": null, "actors": ["用工单位"]}`
  - 证据「只能在临时性、辅助性或者替代性的工作岗位上实施」
  - 节点 `{"label": "Situation", "name": "用工单位在替代性工作岗位使用劳务派遣", "aliases": [], "actors": ["用工单位"]}`
- `PROVIDES` `ldhtf:66` → `Consequence:用工单位控制劳务派遣用工数量` · `{"source_article": "ldhtf:66", "paragraph": 3, "item": null, "bearers": ["用工单位"], "polarity": "positive"}`
  - 证据「用工单位应当严格控制劳务派遣用工数量」
  - 节点 `{"label": "Consequence", "name": "用工单位控制劳务派遣用工数量", "aliases": [], "bearers": ["用工单位"]}`

### 法条对候选判定

- A `ldhtf:66` · B `ldhtf_ssl:30` · ldhtf:66 cross 第 1 位（0.7304） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳务派遣的适用岗位范围及用工数量控制，B条禁止劳务派遣单位以非全日制形式招用被派遣劳动者，二者规范对象不同，不存在替代、细化或罚则关系。
- A `ldhtf:66` · B `ldhtf_ssl:35` · ldhtf:66 cross 第 2 位（0.7294） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。
- A `ldhtf:66` · B `ldhtf_ssl:28` · ldhtf:66 cross 第 3 位（0.7230） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳务派遣的适用岗位范围及用工比例控制，B条界定用人单位自设劳务派遣单位向本单位派遣的情形属于劳动合同法第六十七条禁止情形。两条主题不同，B条未细化A条，A条也未规定违反B条的法律责任，无法确立所给三种关系。
- A `ldhtf:66` · B `ldf:21` · ldhtf:66 cross 第 4 位（0.7119） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规范劳务派遣用工的岗位性质与数量控制，B条规定劳动合同试用期上限，二者主题不同，无引用、冲突或罚则关系，无法确立连边。
- A `ldhtf:66` · B `ldf:16` · ldhtf:66 cross 第 5 位（0.7089） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范劳务派遣用工的岗位性质与数量控制，B条确立劳动合同的定义及订立义务，二者主题不同且无引用或冲突，不能构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"stage": "extract", "key": "ldhtf:66", "failure": null, "request_errors": ["URLError"]}`

## 《劳动合同法》第七十二条 · `ldhtf:72`

入样依据：原 40 条抽样。

### 原文

> 第七十二条 非全日制用工小时计酬标准不得低于用人单位所在地人民政府规定的最低小时工资标准。
> 非全日制用工劳动报酬结算支付周期最长不得超过十五日。

### 节点与边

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

## 《劳动合同法》第八十二条 · `ldhtf:82`

入样依据：C07。

### 原文

> 第八十二条 用人单位自用工之日起超过一个月不满一年未与劳动者订立书面劳动合同的，应当向劳动者每月支付二倍的工资。
> 用人单位违反本法规定不与劳动者订立无固定期限劳动合同的，自应当订立无固定期限劳动合同之日起向劳动者每月支付二倍的工资。

### 节点与边

- `ELABORATES` `jieshi2:6` → `ldhtf:82` · `{"source_article": "jieshi2:6", "reason": "《劳动争议解释（二）》第六条针对《劳动合同法》第八十二条二倍工资支付义务，细化了计算标准：按月计算，不满一个月按该月实际工作日计算，属于对基础条文的具体执行规则，且两条不冲突。", "confidence": 0.9}`
- `ELABORATES` `jieshi2:9` → `ldhtf:82` · `{"source_article": "jieshi2:9", "reason": "B条针对《劳动合同法》第十四条第三款视为已订立无固定期限劳动合同的情形，明确劳动者请求补订书面合同的应予支持，但请求该期间二倍工资的不予支持，从而细化了A条第八十二条第二款关于未订立无固定期限劳动合同二倍工资责任的适用边界，属于对基础条文的具体化。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:7` → `ldhtf:82` · `{"source_article": "jieshi2:7", "reason": "B条针对A条第1款二倍工资请求，补充规定法院支持该请求的例外情形（不可抗力、劳动者故意或重大过失、其他法定情形），为A条二倍工资责任的适用增添具体要件和抗辩标准，属于细化执行关系，且两条分属不同法规、无冲突。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:82` → `ldhtf:10` · `{"source_article": "ldhtf:82", "reason": "第八十二条针对违反第十条关于建立劳动关系应订立书面劳动合同及一个月内订立义务的行为，规定用人单位应支付二倍工资的法律责任，属于罚则指向行为规范。", "confidence": 0.95}`
- `SANCTIONS` `ldhtf:82` → `ldhtf:14` · `{"source_article": "ldhtf:82", "reason": "第八十二条第二款规定用人单位违反本法规定不订立无固定期限劳动合同的，应自应订立之日起每月支付二倍工资，这是对第十四条第二款、第三款所设应当订立无固定期限劳动合同义务的法定赔偿责任，罚则指向行为规范。", "confidence": 0.93}`
- `ABOUT` `ldhtf:82` → `Concept:二倍工资` · `{"source_article": "ldhtf:82", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「应当向劳动者每月支付二倍的工资」
  - 节点 `{"label": "Concept", "name": "二倍工资", "aliases": ["两倍的工资", "二倍的工资"]}`
- `ABOUT` `ldhtf:82` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf:82", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「无固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `PROVIDES` `ldhtf:82` → `Consequence:用人单位向劳动者每月支付二倍工资` · `{"source_article": "ldhtf:82", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当向劳动者每月支付二倍的工资」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者每月支付二倍工资", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:82` · B `jieshi2:6` · ldhtf:82 cross 第 1 位（0.8847）、ldhtf:82 liability 第 1 位（0.8847） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。《劳动争议解释（二）》第六条针对《劳动合同法》第八十二条二倍工资支付义务，细化了计算标准：按月计算，不满一个月按该月实际工作日计算，属于对基础条文的具体执行规则，且两条不冲突。
- A `ldhtf:82` · B `ldhtf_ssl:5` · ldhtf:82 cross 第 2 位（0.8387）、ldhtf:82 liability 第 2 位（0.8387） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定未订立书面劳动合同或无固定期限劳动合同的二倍工资责任；B条规定用工一个月内经书面通知劳动者仍不订立书面合同时，用人单位可终止劳动关系且无需支付经济补偿。二者针对不同情形，B并非对A行为规范的法律责任或罚则，A也不细化B的程序要件，且不存在替代关系。
- A `ldhtf:82` · B `jieshi2:9` · ldhtf:82 cross 第 3 位（0.8263）、ldhtf:82 liability 第 3 位（0.8263）、jieshi2:9 cross 第 2 位（0.8263） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对《劳动合同法》第十四条第三款视为已订立无固定期限劳动合同的情形，明确劳动者请求补订书面合同的应予支持，但请求该期间二倍工资的不予支持，从而细化了A条第八十二条第二款关于未订立无固定期限劳动合同二倍工资责任的适用边界，属于对基础条文的具体化。
- A `ldhtf:82` · B `jieshi2:7` · ldhtf:82 cross 第 4 位（0.8221）、ldhtf:82 liability 第 4 位（0.8221） · `ELABORATES` `B->A` · 置信度 0.9 · `accepted`。B条针对A条第1款二倍工资请求，补充规定法院支持该请求的例外情形（不可抗力、劳动者故意或重大过失、其他法定情形），为A条二倍工资责任的适用增添具体要件和抗辩标准，属于细化执行关系，且两条分属不同法规、无冲突。
- A `ldhtf:82` · B `ldhtf_ssl:11` · ldhtf:82 cross 第 5 位（0.8138）、ldhtf:82 liability 第 6 位（0.8138） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（第八十二条）规定未订立书面劳动合同及违法不订立无固定期限劳动合同的二倍工资罚则；B条（实施条例第十一条）规定劳动者依劳动合同法第十四条第二款提出订立无固定期限劳动合同时用人单位应订立及合同内容协商规则。B条并未明确指向A条所罚的违反行为，A条罚则针对的是不订立无固定期限劳动合同的后果，而B条是订立程序与内容协商的细化，二者不构成罚则对行为规范的指向关系；亦无替代或细化关系。
- A `ldhtf:82` · B `ldhtf:11` · ldhtf:82 liability 第 5 位（0.8161） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十二条规定未订立书面劳动合同或无固定期限劳动合同的二倍工资罚则；第十一条规定未同时订立书面合同且劳动报酬约定不明时的报酬确定标准。二者主题相关但规范对象不同：前者是违法不订约的赔偿责任，后者是报酬不明的补充确定规则，第十一条并非第八十二条所违反的行为规范，也不存在替代或细化关系。
- A `ldhtf:82` · B `ldhtf:10` · ldhtf:82 liability 第 7 位（0.8107） · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第八十二条针对违反第十条关于建立劳动关系应订立书面劳动合同及一个月内订立义务的行为，规定用人单位应支付二倍工资的法律责任，属于罚则指向行为规范。
- A `ldhtf:82` · B `ldhtf:14` · ldhtf:82 liability 第 8 位（0.8102） · `SANCTIONS` `A->B` · 置信度 0.93 · `accepted`。第八十二条第二款规定用人单位违反本法规定不订立无固定期限劳动合同的，应自应订立之日起每月支付二倍工资，这是对第十四条第二款、第三款所设应当订立无固定期限劳动合同义务的法定赔偿责任，罚则指向行为规范。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:82", "bucket": "situations", "reason": "invalid_name", "term": {"name": "用人单位自用工之日起超过一个月不满一年未订立书面劳动合同", "actors": ["用人单位", "劳动者"], "paragraph": 1, "item": null, "evidence": "用人单位自用工之日起超过一个月不满一年未与劳动者订立书面劳动合同的"}}`
- `{"article": "ldhtf:82", "bucket": "situations", "reason": "invalid_name", "term": {"name": "用人单位违反本法规定不与劳动者订立无固定期限劳动合同", "actors": ["用人单位", "劳动者"], "paragraph": 2, "item": null, "evidence": "用人单位违反本法规定不与劳动者订立无固定期限劳动合同的"}}`
- `{"article": "ldhtf:82", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位自应当订立无固定期限劳动合同之日起向劳动者每月支付二倍工资", "bearers": ["用人单位"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "自应当订立无固定期限劳动合同之日起向劳动者每月支付二倍的工资"}}`

## 《劳动合同法》第八十三条 · `ldhtf:83`

入样依据：C02。

### 原文

> 第八十三条 用人单位违反本法规定与劳动者约定试用期的，由劳动行政部门责令改正；违法约定的试用期已经履行的，由用人单位以劳动者试用期满月工资为标准，按已经履行的超过法定试用期的期间向劳动者支付赔偿金。

### 节点与边

- `SANCTIONS` `ldhtf:83` → `ldf:21` · `{"source_article": "ldhtf:83", "reason": "A条规定用人单位违反本法规定约定试用期的法律责任（责令改正、支付赔偿金），其中“违反本法规定与劳动者约定试用期”涵盖违反试用期法定限度；B条设定试用期最长不得超过六个月的行为规范。A条罚则指向B条试用期上限规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:83` → `ldhtf:19` · `{"source_article": "ldhtf:83", "reason": "第八十三条规定了用人单位违反本法关于试用期约定规定的法律责任：责令改正，并对已履行的超过法定试用期的期间支付赔偿金。第十九条设定了试用期上限、次数限制及禁止约定试用期的情形等行为规范。第八十三条的罚则正指向违反第十九条这些试用期约定限制的行为，属于对违反行为规范的赔偿责任规定。", "confidence": 0.95}`
- `ABOUT` `ldhtf:83` → `Concept:试用期` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「试用期」
  - 节点 `{"label": "Concept", "name": "试用期", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:83` → `Situation:用人单位违反本法规定约定试用期` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位违反本法规定与劳动者约定试用期」
  - 节点 `{"label": "Situation", "name": "用人单位违反本法规定约定试用期", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldhtf:83` → `Situation:违法约定的试用期已经履行` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「违法约定的试用期已经履行的」
  - 节点 `{"label": "Situation", "name": "违法约定的试用期已经履行", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf:83` → `Consequence:劳动行政部门责令用人单位改正` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「由劳动行政部门责令改正」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令用人单位改正", "aliases": [], "bearers": ["劳动行政部门"]}`
- `PROVIDES` `ldhtf:83` → `Consequence:用人单位向劳动者支付赔偿金` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位以劳动者试用期满月工资为标准，按已经履行的超过法定试用期的期间向劳动者支付赔偿金」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者支付赔偿金", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `ldhtf:83` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:83", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令改正」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`

### 法条对候选判定

- A `ldhtf:83` · B `ldhtf_ssl:15` · ldhtf:83 cross 第 1 位（0.7762）、ldhtf:83 liability 第 4 位（0.7762）、ldhtf_ssl:15 cross 第 3 位（0.7762） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法约定试用期的行政责任与赔偿金，B条规定试用期工资下限标准，二者规范对象不同：A针对试用期约定本身的违法性，B针对试用期工资待遇。A的罚则并不指向B的工资义务规范，B也未细化A的赔偿规则，不存在替代、细化或制裁关系。
- A `ldhtf:83` · B `ldf:98` · ldhtf:83 cross 第 2 位（0.7752）、ldhtf:83 liability 第 5 位（0.7752） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对违法约定试用期的行政责任与赔偿金，B条针对违法解除劳动合同或故意拖延不订立劳动合同的行政责任与赔偿责任，二者规范的行为不同，不存在罚则指向另一条行为规范的关系，也不构成替代或细化。
- A `ldhtf:83` · B `ldf:21` · ldhtf:83 cross 第 3 位（0.7745）、ldhtf:83 liability 第 6 位（0.7745） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。A条规定用人单位违反本法规定约定试用期的法律责任（责令改正、支付赔偿金），其中“违反本法规定与劳动者约定试用期”涵盖违反试用期法定限度；B条设定试用期最长不得超过六个月的行为规范。A条罚则指向B条试用期上限规范。
- A `ldhtf:83` · B `ldf:89` · ldhtf:83 cross 第 4 位（0.7726） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位违法约定试用期的行政责任与赔偿金，B条针对劳动规章制度违法的警告、责令改正及赔偿责任，二者规范的行为不同，不存在替代、细化或罚则指向关系。
- A `ldhtf:83` · B `ldhtf_ssl:26` · ldhtf:83 cross 第 5 位（0.7679） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法约定试用期的行政责任与赔偿金，B条规定服务期违约金的支付与免除情形，二者主题不同，无引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf:83` · B `ldhtf:22` · ldhtf:83 liability 第 1 位（0.7914） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第八十三条）规定违法约定试用期的行政责任与赔偿金，其行为规范指向试用期约定规则；B条（第二十二条）规定专项培训服务期及违约金，二者规范事项不同，A并非对B行为规范的法律责任规定，也不构成替代或细化关系。
- A `ldhtf:83` · B `ldhtf:19` · ldhtf:83 liability 第 2 位（0.7871） · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第八十三条规定了用人单位违反本法关于试用期约定规定的法律责任：责令改正，并对已履行的超过法定试用期的期间支付赔偿金。第十九条设定了试用期上限、次数限制及禁止约定试用期的情形等行为规范。第八十三条的罚则正指向违反第十九条这些试用期约定限制的行为，属于对违反行为规范的赔偿责任规定。
- A `ldhtf:83` · B `ldhtf:21` · ldhtf:83 liability 第 3 位（0.7772） · `SANCTIONS` `A->B` · 置信度 0.2 · `low_confidence`。第八十三条规定了用人单位违反本法规定约定试用期的法律责任（责令改正、支付赔偿金），其行为规范包括试用期约定必须合法；第二十一条规定了试用期内解除劳动合同的限制及说明理由义务，属于试用期内的行为规范。第八十三条的罚则针对违反试用期法律规定（包括违法约定试用期）的行为，与第二十一条的试用期解除限制在规范对象上存在关联，但第八十三条直接指向的是“违反本法规定与劳动者约定试用期”的行为，而非试用期解除行为。因此，第八十三条的赔偿规则不能直接指向第二十一条的解除限制，二者不构成罚则与行为规范的对应关系。
- A `ldhtf:83` · B `ldhtf:85` · ldhtf:83 liability 第 7 位（0.7732） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十三条针对违法约定试用期的行政责任与赔偿金，第八十五条针对未及时足额支付劳动报酬、低于最低工资、不付加班费或未付经济补偿的行政责任与加付赔偿金，二者规范不同违法行为，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:83` · B `ldhtf:48` · ldhtf:83 liability 第 8 位（0.7730） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十三条针对违法约定试用期的行政责任与赔偿金，第四十八条针对违法解除或终止劳动合同的继续履行与赔偿金，二者规范不同行为，不存在罚则指向对方行为规范的关系，也不构成替代或细化。

## 《劳动合同法》第八十四条 · `ldhtf:84`

入样依据：原 40 条抽样。

### 原文

> 第八十四条 用人单位违反本法规定，扣押劳动者居民身份证等证件的，由劳动行政部门责令限期退还劳动者本人，并依照有关法律规定给予处罚。
> 用人单位违反本法规定，以担保或者其他名义向劳动者收取财物的，由劳动行政部门责令限期退还劳动者本人，并以每人五百元以上二千元以下的标准处以罚款；给劳动者造成损害的，应当承担赔偿责任。
> 劳动者依法解除或者终止劳动合同，用人单位扣押劳动者档案或者其他物品的，依照前款规定处罚。

### 节点与边

- `SANCTIONS` `ldhtf:84` → `ldhtf:9` · `{"source_article": "ldhtf:84", "reason": "第八十四条针对违反第九条禁止性义务（扣押证件、收取财物、扣押档案物品）的行为，规定了责令退还、罚款及赔偿责任等法律后果，属于对同一行为规范的罚则。", "confidence": 0.97}`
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
- A `ldhtf:84` · B `ldhtf_ssl:33` · ldhtf:84 cross 第 2 位（0.7501）、ldhtf:84 liability 第 4 位（0.7501） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对扣押证件、收取财物、扣押档案等行为的法律责任，B条针对未建立职工名册的责令改正与罚款，二者行为规范不同，不存在替代、细化或罚则指向关系。
- A `ldhtf:84` · B `ldf:96` · ldhtf:84 cross 第 3 位（0.7339） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制扣押证件、收取财物及扣押档案物品并规定行政处罚与赔偿；B条规制强迫劳动及侮辱体罚等行为并规定拘留、罚款或刑事责任。两者行为规范不同，A并非对B行为规范设定的罚则，B亦非A的细化或替代，无法确立连边。
- A `ldhtf:84` · B `ldf:102` · ldhtf:84 cross 第 4 位（0.7308） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是用人单位扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条是劳动者违法解除或违反保密约定造成损失的赔偿责任。两者义务主体与行为规范不同，A并非B的法律责任罚则，B也非A的行为规范，且无显式引用或替代关系。
- A `ldhtf:84` · B `ldf:25` · ldhtf:84 cross 第 5 位（0.7277） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条（第八十四条）规定用人单位违法扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条（第二十五条）规定用人单位可以解除劳动合同的法定情形。二者规范对象不同，A条并非针对违反B条行为规范的罚则，也不构成对B条的细化或替代。
- A `ldhtf:84` · B `ldhtf:9` · ldhtf:84 liability 第 1 位（0.7627） · `SANCTIONS` `A->B` · 置信度 0.97 · `accepted`。第八十四条针对违反第九条禁止性义务（扣押证件、收取财物、扣押档案物品）的行为，规定了责令退还、罚款及赔偿责任等法律后果，属于对同一行为规范的罚则。
- A `ldhtf:84` · B `ldhtf:89` · ldhtf:84 liability 第 2 位（0.7613） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定罚则，第八十九条针对未出具解除或终止劳动合同书面证明设定责任；两者规范的行为不同，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:88` · ldhtf:84 liability 第 5 位（0.7495） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚与赔偿责任；第八十八条针对强迫劳动、危险作业、侮辱体罚、恶劣劳动条件等情形设定行政处罚、刑事责任与赔偿责任。两条均为独立的法律责任条款，各自指向不同的行为规范，彼此之间不存在罚则指向行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:48` · ldhtf:84 liability 第 6 位（0.7439） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚和赔偿责任；第四十八条针对违法解除或终止劳动合同规定继续履行或支付赔偿金。两者行为规范不同，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:84` · B `ldhtf:90` · ldhtf:84 liability 第 7 位（0.7435） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是用人单位违法扣押证件、收取财物、扣押档案等行为的行政责任与赔偿责任；B条是劳动者违法解除劳动合同或违反保密、竞业限制约定造成损失的赔偿责任。两者规范主体与行为均不同，B并非对A所定义务的罚则，A也不细化B，且无替代关系。
- A `ldhtf:84` · B `ldhtf:87` · ldhtf:84 liability 第 8 位（0.7401） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚与赔偿责任；第八十七条针对违法解除或终止劳动合同设定二倍经济补偿的赔偿金。两者行为规范不同，第八十七条并非对第八十四条所定义务的罚则，也不存在替代或细化关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:84", "bucket": "consequences", "reason": "article_limit", "term": {"name": "用人单位向劳动者承担赔偿责任", "bearers": ["用人单位", "劳动者"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "给劳动者造成损害的，应当承担赔偿责任"}}`

## 《劳动合同法》第八十五条 · `ldhtf:85`

入样依据：C13。

### 原文

> 第八十五条 用人单位有下列情形之一的，由劳动行政部门责令限期支付劳动报酬、加班费或者经济补偿；劳动报酬低于当地最低工资标准的，应当支付其差额部分；逾期不支付的，责令用人单位按应付金额百分之五十以上百分之一百以下的标准向劳动者加付赔偿金：
> （一）未按照劳动合同的约定或者国家规定及时足额支付劳动者劳动报酬的；
> （二）低于当地最低工资标准支付劳动者工资的；
> （三）安排加班不支付加班费的；
> （四）解除或者终止劳动合同，未依照本法规定向劳动者支付经济补偿的。

### 节点与边

- `SANCTIONS` `ldhtf:85` → `ldf:44` · `{"source_article": "ldhtf:85", "reason": "A条（劳动合同法第85条）规定用人单位安排加班不支付加班费时，由劳动行政部门责令限期支付加班费，逾期不支付的加付赔偿金；这属于对违反B条（劳动法第44条）加班工资支付标准这一行为规范所设的法律责任/罚则，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `ELABORATES` `ldhtf_ssl:34` → `ldhtf:85` · `{"source_article": "ldhtf_ssl:34", "reason": "实施条例第三十四条针对劳动合同法第八十五条中用人单位应支付两倍工资或赔偿金而未支付的情形，补充规定劳动行政部门应当责令支付，细化了第八十五条的行政责令执行程序，二者不冲突且无显式引用。", "confidence": 0.72}`
- `SANCTIONS` `ldhtf:85` → `ldhtf:30` · `{"source_article": "ldhtf:85", "reason": "第八十五条为用人单位未按约定或国家规定及时足额支付劳动报酬（第三十条第一款规定的义务）设定了责令限期支付、补足差额及逾期加付赔偿金的法律责任，属于对违反该支付义务的罚则。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:85` → `ldhtf:46` · `{"source_article": "ldhtf:85", "reason": "第八十五条为用人单位未依法支付经济补偿等行为设定了加付赔偿金等法律后果，而第四十六条正是规定用人单位应当支付经济补偿的行为规范，罚则指向该义务规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf:85` → `ldf:50` · `{"source_article": "ldhtf:85", "reason": "《劳动合同法》第八十五条规定用人单位未及时足额支付劳动报酬等情形时，由劳动行政部门责令限期支付并加付赔偿金，属于对《劳动法》第五十条“工资应当以货币形式按月支付、不得克扣或无故拖欠”这一支付义务的违反所设法律责任，罚则指向行为规范。", "confidence": 0.9}`
- `ABOUT` `ldhtf:85` → `Concept:及时足额支付劳动报酬` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「及时足额支付劳动者劳动报酬」
  - 节点 `{"label": "Concept", "name": "及时足额支付劳动报酬", "aliases": []}`
- `ABOUT` `ldhtf:85` → `Concept:最低工资标准` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「当地最低工资标准」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": []}`
- `ABOUT` `ldhtf:85` → `Concept:经济补偿` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `APPLIES_WHEN` `ldhtf:85` → `Situation:用人单位未及时足额支付劳动报酬` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": 1, "actors": ["用人单位"]}`
  - 证据「未按照劳动合同的约定或者国家规定及时足额支付劳动者劳动报酬的」
  - 节点 `{"label": "Situation", "name": "用人单位未及时足额支付劳动报酬", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:85` → `Situation:用人单位低于当地最低工资标准支付工资` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": 2, "actors": ["用人单位"]}`
  - 证据「低于当地最低工资标准支付劳动者工资的」
  - 节点 `{"label": "Situation", "name": "用人单位低于当地最低工资标准支付工资", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:85` → `Situation:用人单位安排加班不支付加班费` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": 3, "actors": ["用人单位"]}`
  - 证据「安排加班不支付加班费的」
  - 节点 `{"label": "Situation", "name": "用人单位安排加班不支付加班费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldhtf:85` → `Situation:用人单位解除或终止劳动合同未支付经济补偿` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": 4, "actors": ["用人单位"]}`
  - 证据「解除或者终止劳动合同，未依照本法规定向劳动者支付经济补偿的」
  - 节点 `{"label": "Situation", "name": "用人单位解除或终止劳动合同未支付经济补偿", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:85` → `Consequence:用人单位支付低于最低工资标准的差额部分` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「劳动报酬低于当地最低工资标准的，应当支付其差额部分」
  - 节点 `{"label": "Consequence", "name": "用人单位支付低于最低工资标准的差额部分", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf:85` → `Consequence:劳动行政部门责令用人单位加付赔偿金` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null, "bearers": ["劳动行政部门"], "polarity": "positive"}`
  - 证据「逾期不支付的，责令用人单位按应付金额百分之五十以上百分之一百以下的标准向劳动者加付赔偿金」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令用人单位加付赔偿金", "aliases": [], "bearers": ["劳动行政部门"]}`
- `GOVERNS` `ldhtf:85` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:85", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令限期支付劳动报酬、加班费或者经济补偿」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": ["劳动行政部门监督检查", "投诉举报", "责令改正", "责令限期支付"]}`

### 法条对候选判定

- A `ldhtf:83` · B `ldhtf:85` · ldhtf:83 liability 第 7 位（0.7732） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十三条针对违法约定试用期的行政责任与赔偿金，第八十五条针对未及时足额支付劳动报酬、低于最低工资、不付加班费或未付经济补偿的行政责任与加付赔偿金，二者规范不同违法行为，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:85` · B `ldf:91` · ldhtf:85 cross 第 1 位（0.9001）、ldhtf:85 liability 第 1 位（0.9001） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条均为法律责任条款，分别规定用人单位侵害劳动者权益时劳动行政部门的责令支付及加付赔偿金后果，内容平行重复，A 未细化 B 的程序或要件，B 也未规定违反 A 的行为规范，且无显式引用或替代关系。
- A `ldhtf:85` · B `ldf:44` · ldhtf:85 cross 第 2 位（0.8543）、ldhtf:85 liability 第 3 位（0.8543）、ldf:44 cross 第 1 位（0.8543） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条（劳动合同法第85条）规定用人单位安排加班不支付加班费时，由劳动行政部门责令限期支付加班费，逾期不支付的加付赔偿金；这属于对违反B条（劳动法第44条）加班工资支付标准这一行为规范所设的法律责任/罚则，方向为罚则条文指向行为规范条文。
- A `ldhtf:85` · B `jieshi1:45` · ldhtf:85 cross 第 3 位（0.8497）、ldhtf:85 liability 第 4 位（0.8497） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第85条）规定用人单位未及时足额支付劳动报酬、低于最低工资标准支付工资、不支付加班费、解除或终止劳动合同未依法支付经济补偿时，劳动行政部门责令限期支付并加付赔偿金的行政责任；B条（劳动争议解释一第45条）规定用人单位以强迫劳动、未按约支付报酬或提供劳动条件、克扣或无故拖欠工资、拒不支付加班费、低于最低工资标准支付工资等情形迫使劳动者解除劳动合同时，用人单位应支付劳动报酬、经济补偿并可支付赔偿金。两条虽涉及部分相同违法行为（如低于最低工资标准支付工资、不支付加班费），但A条是行政责令与加付赔偿金规则，B条是劳动者被迫解除后的民事支付责任规则，二者规范对象、责任性质和适用程序不同，不构成同一行为规范的罚则与行为规范对应关系，也不存在一条细化另一条的程序或要件关系，故无法确立所列任一关系。
- A `ldhtf:85` · B `ldhtf_ssl:34` · ldhtf:85 cross 第 4 位（0.8323）、ldhtf:85 liability 第 5 位（0.8323） · `ELABORATES` `B->A` · 置信度 0.72 · `accepted`。实施条例第三十四条针对劳动合同法第八十五条中用人单位应支付两倍工资或赔偿金而未支付的情形，补充规定劳动行政部门应当责令支付，细化了第八十五条的行政责令执行程序，二者不冲突且无显式引用。
- A `ldhtf:85` · B `ldf:98` · ldhtf:85 cross 第 5 位（0.8189）、ldhtf:85 liability 第 8 位（0.8189） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第85条）规定未及时足额支付劳动报酬、低于最低工资标准支付、不支付加班费、解除或终止劳动合同未依法支付经济补偿的行政责令与加付赔偿金责任；B条（劳动法第98条）规定违反法定条件解除劳动合同或故意拖延不订立劳动合同的责令改正与损害赔偿责任。两条规制的违法行为不同，A条并未针对B条所列的违法解除或拖延订立劳动合同行为设定罚则，B条也未指向A条的具体行为规范，二者不构成罚则与行为规范的对应关系，亦非替代或细化关系。
- A `ldhtf:85` · B `ldhtf:30` · ldhtf:85 liability 第 2 位（0.8555） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第八十五条为用人单位未按约定或国家规定及时足额支付劳动报酬（第三十条第一款规定的义务）设定了责令限期支付、补足差额及逾期加付赔偿金的法律责任，属于对违反该支付义务的罚则。
- A `ldhtf:85` · B `ldhtf:46` · ldhtf:85 liability 第 6 位（0.8312） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第八十五条为用人单位未依法支付经济补偿等行为设定了加付赔偿金等法律后果，而第四十六条正是规定用人单位应当支付经济补偿的行为规范，罚则指向该义务规范。
- A `ldhtf:85` · B `ldhtf:87` · ldhtf:85 liability 第 7 位（0.8265） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十五条针对未及时足额支付劳动报酬、低于最低工资标准支付工资、不支付加班费、解除或终止劳动合同未依法支付经济补偿等情形，规定劳动行政部门责令限期支付及逾期加付赔偿金；第八十七条针对违法解除或终止劳动合同，规定按经济补偿标准二倍支付赔偿金。两者规制不同违法行为、适用不同法律后果，不存在罚则指向另一条行为规范的制裁关系，也不构成替代或细化关系。
- A `ldf:41` · B `ldhtf:85` · ldf:41 cross 第 5 位（0.7150） · `SANCTIONS` `B->A` · 置信度 0.62 · `low_confidence`。《劳动合同法》第八十五条第一款第（三）项规定，安排加班不支付加班费的，由劳动行政部门责令限期支付加班费，逾期不支付则加付赔偿金。该罚则针对用人单位安排加班后不支付加班费的行为；《劳动法》第四十一条规定了用人单位延长工作时间的协商程序及每日、每月上限，属于加班安排的行为规范。第八十五条为违反加班工资支付义务设定行政责任与赔偿金，可指向第四十一条所规范的加班安排行为。
- A `ldf:50` · B `ldhtf:85` · ldf:50 cross 第 3 位（0.7407） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。《劳动合同法》第八十五条规定用人单位未及时足额支付劳动报酬等情形时，由劳动行政部门责令限期支付并加付赔偿金，属于对《劳动法》第五十条“工资应当以货币形式按月支付、不得克扣或无故拖欠”这一支付义务的违反所设法律责任，罚则指向行为规范。
- A `ldhtf_ssl:27` · B `ldhtf:85` · ldhtf_ssl:27 cross 第 5 位（0.7760） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定经济补偿月工资的计算口径（应得工资、最低工资兜底、不满12个月按实际月数），属于计算标准；B条规定用人单位未依法支付经济补偿等情形的行政责任与加付赔偿金，属于罚则。B条虽涉及未支付经济补偿，但A条并非设定支付经济补偿义务的行为规范，而是计算基数规则，二者不构成罚则指向行为规范的关系；亦无替代或细化关系。
- A `jieshi1:15` · B `ldhtf:85` · jieshi1:15 cross 第 5 位（0.7465） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动者凭工资欠条直接起诉时按普通民事纠纷受理的程序规则，B条规定用人单位未及时足额支付劳动报酬等情形的行政责任与加付赔偿金，二者主题相关但无程序细化、无替代关系，B条罚则也并非针对A条受理规则所设的行为规范，无法确立所列关系。
- A `jieshi1:42` · B `ldhtf:85` · jieshi1:42 cross 第 3 位（0.7427） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定加班费举证责任分配及用人单位不提供证据的不利后果，属于证据规则；B条规定用人单位安排加班不支付加班费时由劳动行政部门责令支付并加付赔偿金，属于行政责任。二者主题相关但规范内容不同，A未细化B的罚则要件，B也未针对A的举证义务设定法律责任，不构成替代、细化或制裁关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf:85", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动行政部门责令用人单位限期支付劳动报酬、加班费或经济补偿", "bearers": ["劳动行政部门"], "paragraph": 1, "item": null, "evidence": "由劳动行政部门责令限期支付劳动报酬、加班费或者经济补偿", "polarity": "positive"}}`

## 《劳动合同法》第八十七条 · `ldhtf:87`

入样依据：C01、C06。

### 原文

> 第八十七条 用人单位违反本法规定解除或者终止劳动合同的，应当依照本法第四十七条规定的经济补偿标准的二倍向劳动者支付赔偿金。

### 节点与边

- `ELABORATES` `ldhtf_ssl:34` → `ldhtf:87` · `{"source_article": "ldhtf_ssl:34", "reason": "实施条例第三十四条规定了用人单位未按劳动合同法第八十七条支付赔偿金时的行政救济程序（劳动行政部门责令支付），为第八十七条的赔偿金责任增添了执行程序，属于细化执行关系，且两者不冲突。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:87` → `ldhtf:46` · `{"source_article": "ldhtf:87", "reason": "第八十七条规定用人单位违反本法规定解除或终止劳动合同时的赔偿金责任（按第四十七条经济补偿标准二倍支付），属于对违法解除/终止行为的法律后果；第四十六条列举了用人单位应支付经济补偿的合法解除或终止情形，构成解除和终止的行为规范框架。第八十七条的赔偿金以“违反本法规定解除或者终止”为前提，指向第四十六条等解除终止规范所确立的合法条件，属于罚则对行为规范的制裁关系。", "confidence": 0.82}`
- `ABOUT` `ldhtf:87` → `Concept:经济补偿` · `{"source_article": "ldhtf:87", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿标准」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf:87` → `Concept:赔偿金` · `{"source_article": "ldhtf:87", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「赔偿金」
  - 节点 `{"label": "Concept", "name": "赔偿金", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:87` → `Situation:用人单位违反规定解除或终止劳动合同` · `{"source_article": "ldhtf:87", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位违反本法规定解除或者终止劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位违反规定解除或终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf:87` → `Consequence:用人单位向劳动者支付赔偿金` · `{"source_article": "ldhtf:87", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当依照本法第四十七条规定的经济补偿标准的二倍向劳动者支付赔偿金」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者支付赔偿金", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:84` · B `ldhtf:87` · ldhtf:84 liability 第 8 位（0.7401） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十四条针对扣押证件、收取财物、扣押档案等行为设定行政处罚与赔偿责任；第八十七条针对违法解除或终止劳动合同设定二倍经济补偿的赔偿金。两者行为规范不同，第八十七条并非对第八十四条所定义务的罚则，也不存在替代或细化关系。
- A `ldhtf:85` · B `ldhtf:87` · ldhtf:85 liability 第 7 位（0.8265） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十五条针对未及时足额支付劳动报酬、低于最低工资标准支付工资、不支付加班费、解除或终止劳动合同未依法支付经济补偿等情形，规定劳动行政部门责令限期支付及逾期加付赔偿金；第八十七条针对违法解除或终止劳动合同，规定按经济补偿标准二倍支付赔偿金。两者规制不同违法行为、适用不同法律后果，不存在罚则指向另一条行为规范的制裁关系，也不构成替代或细化关系。
- A `ldhtf:87` · B `ldf:28` · ldhtf:87 cross 第 1 位（0.8784）、ldhtf:87 liability 第 1 位（0.8784）、ldf:28 cross 第 2 位（0.8784） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第八十七条）规定违法解除或终止劳动合同的赔偿金责任，其行为规范指向的是本法内部的解除、终止规则；B条（劳动法第二十八条）规定依据第二十四、二十六、二十七条合法解除时给予经济补偿，二者针对合法解除与违法解除的不同情形，A条并未规定违反B条的法律责任，B条也不是A条所指向的行为规范，故不构成SANCTIONS。二者主题相关但无替代或细化关系。
- A `ldhtf:87` · B `ldhtf_ssl:23` · ldhtf:87 cross 第 2 位（0.8483）、ldhtf:87 liability 第 3 位（0.8483） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法解除或终止劳动合同的赔偿金责任（经济补偿标准的二倍），B条规定依法终止工伤职工劳动合同时除经济补偿外还需支付一次性工伤医疗补助金和伤残就业补助金。B条针对的是合法终止情形下的工伤保险待遇补充，并非对A条违法解除赔偿规则的罚则，也未细化A条要件；两条规范对象与法律后果不同，无法确立所列关系。
- A `ldhtf:87` · B `ldhtf_ssl:34` · ldhtf:87 cross 第 3 位（0.8406）、ldhtf:87 liability 第 4 位（0.8406） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第三十四条规定了用人单位未按劳动合同法第八十七条支付赔偿金时的行政救济程序（劳动行政部门责令支付），为第八十七条的赔偿金责任增添了执行程序，属于细化执行关系，且两者不冲突。
- A `ldhtf:87` · B `ldf:98` · ldhtf:87 cross 第 4 位（0.8362）、ldhtf:87 liability 第 5 位（0.8362） · `NONE` `A->B` · 置信度 0.82 · `model_none`。A条（劳动合同法第八十七条）规定违法解除或终止劳动合同的赔偿金计算标准，指向第四十七条经济补偿标准；B条（劳动法第九十八条）规定违反法定条件解除或故意拖延不订立劳动合同的行政责任与赔偿责任。二者虽均涉及违法解除劳动合同的后果，但A条并非对B条行为规范的罚则细化，B条也未明确指向A条所规制的具体行为规范；两条分属不同法规且无显式引用，赔偿金计算标准与责令改正、赔偿责任之间不存在罚则指向行为规范的明确连接，故无法确立所列关系。
- A `ldhtf:87` · B `jieshi2:18` · ldhtf:87 cross 第 5 位（0.8351）、ldhtf:87 liability 第 6 位（0.8351） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法解除或终止的赔偿金（经济补偿标准的二倍），B条规定违法解除、终止后劳动合同继续履行期间工资的支付标准及双方过错责任。两者针对不同法律后果（赔偿金与继续履行期间工资），不存在罚则指向行为规范的关系，也不构成替代或细化关系。
- A `ldhtf:87` · B `ldhtf:46` · ldhtf:87 liability 第 2 位（0.8509） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第八十七条规定用人单位违反本法规定解除或终止劳动合同时的赔偿金责任（按第四十七条经济补偿标准二倍支付），属于对违法解除/终止行为的法律后果；第四十六条列举了用人单位应支付经济补偿的合法解除或终止情形，构成解除和终止的行为规范框架。第八十七条的赔偿金以“违反本法规定解除或者终止”为前提，指向第四十六条等解除终止规范所确立的合法条件，属于罚则对行为规范的制裁关系。
- A `ldhtf:87` · B `ldhtf:89` · ldhtf:87 liability 第 7 位（0.8340） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第八十七条针对违法解除或终止劳动合同的赔偿金，第八十九条针对未出具书面证明的责令改正与赔偿责任，二者规范不同行为，不存在罚则指向另一条行为规范的关系，也无替代或细化关系。
- A `ldhtf:87` · B `ldhtf:90` · ldhtf:87 liability 第 8 位（0.8265） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条是用人单位违法解除或终止劳动合同的赔偿金责任，B条是劳动者违法解除劳动合同或违反保密、竞业限制造成损失的赔偿责任。两者分别规制不同主体的不同违法行为，A并非B行为规范的罚则，B也非A的罚则，不存在替代或细化关系。
- A `ldhtf_ssl:31` · B `ldhtf:87` · ldhtf_ssl:31 cross 第 3 位（0.8245） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同时的经济补偿依照劳动合同法第四十六条、第四十七条执行，属于经济补偿适用指引；B条规定用人单位违法解除或终止劳动合同的赔偿金责任，二者规范对象与法律后果不同，A未细化B的赔偿金规则，B亦非针对A所设经济补偿义务的罚则，无法确立所列关系。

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
- `ABOUT` `ldhtf:92` → `Concept:劳务派遣业务经营许可` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「未经许可，擅自经营劳务派遣业务」
  - 节点 `{"label": "Concept", "name": "劳务派遣业务经营许可", "aliases": []}`
- `ABOUT` `ldhtf:92` → `Concept:劳务派遣业务经营许可证` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「吊销其劳务派遣业务经营许可证」
  - 节点 `{"label": "Concept", "name": "劳务派遣业务经营许可证", "aliases": []}`
- `ABOUT` `ldhtf:92` → `Concept:连带赔偿责任` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「承担连带赔偿责任」
  - 节点 `{"label": "Concept", "name": "连带赔偿责任", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:未经许可擅自经营劳务派遣业务` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "actors": ["劳务派遣单位"]}`
  - 证据「未经许可，擅自经营劳务派遣业务的」
  - 节点 `{"label": "Situation", "name": "未经许可擅自经营劳务派遣业务", "aliases": [], "actors": ["劳务派遣单位"]}`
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
- A `ldhtf:92` · B `ldhtf_ssl:32` · ldhtf:92 cross 第 2 位（0.7953）、ldhtf:92 liability 第 3 位（0.7953） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第92条）规定的是未经许可经营劳务派遣及违反劳务派遣规定的行政责任与连带赔偿责任；B条（实施条例第32条）规定的是劳务派遣单位违法解除或终止劳动合同时依照劳动合同法第48条执行。B条指向的是劳动合同法第48条（违法解除的赔偿与继续履行规则），并非指向A条所规定的行为规范；A条也未规定违法解除劳动合同的责任。两条规范对象不同，不存在罚则指向行为规范的连接，也不构成替代或细化关系。
- A `ldhtf:92` · B `ldhtf_ssl:31` · ldhtf:92 cross 第 3 位（0.7758）、ldhtf:92 liability 第 5 位（0.7758） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第九十二条）规定违反劳务派遣规定的行政责任及连带赔偿责任，B条（实施条例第三十一条）规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同时经济补偿的适用依据。二者主题不同，B条并非对A条行为规范的罚则，A条也未细化B条的经济补偿规则，且无显式引用或替代关系。
- A `ldhtf:92` · B `ldf:98` · ldhtf:92 cross 第 4 位（0.7599） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣违法经营及违反劳务派遣规定的行政责任与连带赔偿责任，B条针对违法解除劳动合同或故意拖延不订立劳动合同的责令改正与赔偿责任，二者规范的行为类型不同，不存在罚则指向该行为规范的制裁关系，也无替代或细化关系。
- A `ldhtf:92` · B `ldf:92` · ldhtf:92 cross 第 5 位（0.7473） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条针对劳务派遣违法行为的行政处罚及连带赔偿责任，B条针对劳动安全卫生条件不符合规定的行政处罚及刑事责任，二者规范对象与行为义务不同，不存在替代、细化或罚则指向行为规范的关系。
- A `ldhtf:92` · B `ldhtf:57` · ldhtf:92 liability 第 2 位（0.8151） · `SANCTIONS` `A->B` · 置信度 0.95 · `accepted`。第九十二条第一款规定未经许可擅自经营劳务派遣业务的法律责任（责令停止、没收违法所得、罚款），直接指向第五十七条第二款关于经营劳务派遣业务须经行政许可、未经许可不得经营的义务规范，属于罚则对行为规范的制裁关系。
- A `ldhtf:92` · B `ldhtf:65` · ldhtf:92 liability 第 4 位（0.7796） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，其中“违反本法有关劳务派遣规定”涵盖第六十五条关于被派遣劳动者解除劳动合同及用工单位退回、劳务派遣单位解除劳动合同的规范，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:58` · ldhtf:92 liability 第 6 位（0.7724） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第五十八条明确了劳务派遣单位的用人单位义务及订立二年以上固定期限劳动合同、按月支付报酬等具体义务，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:59` · ldhtf:92 liability 第 7 位（0.7709） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反本法有关劳务派遣规定时的行政责任（责令改正、罚款、吊销许可证）及连带赔偿责任，而第五十九条为劳务派遣单位与用工单位设定了订立劳务派遣协议及不得分割订立短期协议的义务，罚则指向该行为规范。
- A `ldhtf:92` · B `ldhtf:62` · ldhtf:92 liability 第 8 位（0.7681） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十二条第二款规定劳务派遣单位、用工单位违反劳务派遣规定的行政责任（责令改正、罚款、吊销许可证）及造成损害时的连带赔偿责任，而第六十二条明确规定了用工单位在劳务派遣中的具体义务（劳动条件、告知、支付加班费等）及禁止再派遣，罚则指向该行为规范。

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
- `ABOUT` `ldf:28` → `Concept:经济补偿` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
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

- A `ldhtf:46` · B `ldf:28` · ldhtf:46 cross 第 2 位（0.8814）、ldf:28 cross 第 1 位（0.8814） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《劳动合同法》第四十六条在《劳动法》第二十八条概括规定用人单位解除劳动合同应给予经济补偿的基础上，具体列举了应当支付经济补偿的七类情形，细化了经济补偿的适用条件，属于对基础条文的执行性细化。
- A `ldhtf:47` · B `ldf:28` · ldhtf:47 cross 第 4 位（0.7548） · `ELABORATES` `A->B` · 置信度 0.85 · `accepted`。《劳动法》第二十八条仅规定依第二十四、二十六、二十七条解除时应依国家有关规定给予经济补偿，未明确补偿标准；《劳动合同法》第四十七条具体规定了经济补偿的计算标准（按工作年限、月工资基数、高薪封顶及年限上限），属于对经济补偿支付规则的具体化，细化执行上位法的一般性规定，二者不冲突。
- A `ldhtf:87` · B `ldf:28` · ldhtf:87 cross 第 1 位（0.8784）、ldhtf:87 liability 第 1 位（0.8784）、ldf:28 cross 第 2 位（0.8784） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（劳动合同法第八十七条）规定违法解除或终止劳动合同的赔偿金责任，其行为规范指向的是本法内部的解除、终止规则；B条（劳动法第二十八条）规定依据第二十四、二十六、二十七条合法解除时给予经济补偿，二者针对合法解除与违法解除的不同情形，A条并未规定违反B条的法律责任，B条也不是A条所指向的行为规范，故不构成SANCTIONS。二者主题相关但无替代或细化关系。
- A `ldf:28` · B `ldhtf_ssl:23` · ldf:28 cross 第 3 位（0.8522） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定依据第24、26、27条解除劳动合同时应给予经济补偿；B条规定依法终止工伤职工劳动合同时，除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金。两者分别针对解除与终止情形及不同补偿项目，B未细化或执行A，A也非B的行为规范罚则，不存在替代、细化或制裁关系。
- A `ldf:28` · B `ldhtf_ssl:22` · ldf:28 cross 第 4 位（0.8445） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定依劳动法第24、26、27条解除合同时应给予经济补偿；B条规定以完成一定工作任务为期限的劳动合同因任务完成终止时应依劳动合同法第47条支付经济补偿。两者针对的解除/终止情形不同，B未引用A，也不构成对A的替代、细化或罚则，无法确立连边。
- A `ldf:28` · B `ldhtf:48` · ldf:28 cross 第 5 位（0.8444） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动法第28条）规定用人单位依据第24、26、27条合法解除时支付经济补偿；B条（劳动合同法第48条）规定违法解除或终止时劳动者可要求继续履行或主张赔偿金。二者分别针对合法解除的经济补偿与违法解除的法律后果，规范对象不同，B条并非对A条行为规范设定罚则，A条也不细化B条，且无显式引用或替代关系。
- A `ldhtf_ssl:25` · B `ldf:28` · ldhtf_ssl:25 cross 第 4 位（0.8135） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对违法解除或终止后已支付赔偿金时不再支付经济补偿及赔偿金年限计算，B条规定依特定条款合法解除时应给予经济补偿；两者适用情形不同，A未规定违反B的法律责任，也不构成对B的细化或替代。
- A `ldhtf_ssl:27` · B `ldf:28` · ldhtf_ssl:27 cross 第 4 位（0.7893） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。
- A `ldhtf_ssl:31` · B `ldf:28` · ldhtf_ssl:31 cross 第 2 位（0.8399） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣单位或被派遣劳动者依法解除、终止劳动合同的经济补偿，指引适用劳动合同法第四十六条、第四十七条；B条针对用人单位依据劳动法第二十四、二十六、二十七条解除劳动合同应给予经济补偿。两者适用主体和情形不同，A未明确指向B条，也不存在替代或罚则关系，无法确立连边。
- A `ldhtf_ssl:38` · B `ldf:28` · ldhtf_ssl:38 cross 第 5 位（0.6960） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条仅规定条例施行日期，属于附则生效条款；B条规定用人单位依据特定解除情形应给予经济补偿。两者主题不同，A未对B的行为规范设定罚则或赔偿，也未细化B的程序或要件，且不存在同一事项的新旧法替代关系。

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
- `APPLIES_WHEN` `ldf:30` → `Situation:劳动者申请仲裁或提起诉讼` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者申请仲裁或者提起诉讼的」
  - 节点 `{"label": "Situation", "name": "劳动者申请仲裁或提起诉讼", "aliases": [], "actors": ["劳动者"]}`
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
- A `ldf:30` · B `ldhtf:43` · ldf:30 cross 第 1 位（0.8860） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第四十三条在《劳动法》第三十条工会监督解除的基础上，增设了用人单位单方解除前事先通知工会理由、研究工会意见并书面反馈处理结果的程序性义务，属于对工会监督解除程序的细化执行，二者不冲突。
- A `ldf:30` · B `ldhtf:56` · ldf:30 cross 第 2 位（0.8314） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范用人单位解除劳动合同时工会的监督权及对劳动者的支持帮助；B条规范用人单位违反集体合同时工会要求承担责任及申请仲裁、提起诉讼的权利。两者主题不同，无显式引用，且不构成细化、替代或罚则关系。
- A `ldf:30` · B `jieshi1:47` · ldf:30 cross 第 3 位（0.8299） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条赋予工会对用人单位解除劳动合同提出意见、要求重新处理及支持劳动者的权利，属于工会监督与帮助规范；B条规定用人单位解除劳动合同未事先通知工会时，劳动者可主张违法解除赔偿金，属于解除程序违法的法律后果。B条虽涉及工会程序，但并未明确规定违反A条所设义务的法律责任，A条也未设定具体行为规范供B条作为罚则指向，二者不构成罚则与行为规范的对应关系，亦非替代或细化关系。
- A `ldf:30` · B `ldhtf:78` · ldf:30 cross 第 4 位（0.8243） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条规定均为工会对用人单位解除或履行劳动合同的监督权及对劳动者的支持帮助，内容高度平行相似，但《劳动合同法》第78条并未明确指向《劳动法》第30条，且二者不构成冲突或程序细化关系，无法确立 SUPERSEDES、ELABORATES 或 SANCTIONS 连边。
- A `ldf:30` · B `ldhtf:38` · ldf:30 cross 第 5 位（0.8230） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助；B条规定劳动者可单方解除劳动合同的情形。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldf:30` · jieshi1:35 cross 第 5 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议的有效性认定及撤销条件，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助，二者主题不同，无显式引用，也不存在一方细化另一条程序或要件、或规定违反另一条行为规范的法律责任的情形。

## 《劳动法》第四十一条 · `ldf:41`

入样依据：C11。

### 原文

> 第四十一条 用人单位由于生产经营需要，经与工会和劳动者协商后可以延长工作时间，一般每日不得超过一小时；因特殊原因需要延长工作时间的，在保障劳动者身体健康的条件下延长工作时间每日不得超过三小时，但是每月不得超过三十六小时。

### 节点与边

- `ABOUT` `ldf:41` → `Concept:延长工作时间` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「延长工作时间」
  - 节点 `{"label": "Concept", "name": "延长工作时间", "aliases": []}`
- `APPLIES_WHEN` `ldf:41` → `Situation:用人单位由于生产经营需要延长工作时间` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位由于生产经营需要」
  - 节点 `{"label": "Situation", "name": "用人单位由于生产经营需要延长工作时间", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldf:41` → `Situation:用人单位因特殊原因延长工作时间` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「因特殊原因需要延长工作时间」
  - 节点 `{"label": "Situation", "name": "用人单位因特殊原因延长工作时间", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldf:41` → `Consequence:用人单位延长工作时间每日不超过一小时` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「一般每日不得超过一小时」
  - 节点 `{"label": "Consequence", "name": "用人单位延长工作时间每日不超过一小时", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldf:41` → `Consequence:用人单位延长工作时间每日不超过三小时` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「延长工作时间每日不得超过三小时」
  - 节点 `{"label": "Consequence", "name": "用人单位延长工作时间每日不超过三小时", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldf:41` → `Consequence:用人单位延长工作时间每月不超过三十六小时` · `{"source_article": "ldf:41", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「每月不得超过三十六小时」
  - 节点 `{"label": "Consequence", "name": "用人单位延长工作时间每月不超过三十六小时", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `ldf:41` → `Procedure:协商` · `{"source_article": "ldf:41", "paragraph": 1, "item": null}`
  - 证据「经与工会和劳动者协商」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`

### 法条对候选判定

- A `ldhtf:72` · B `ldf:41` · ldhtf:72 cross 第 2 位（0.7230）、ldf:41 cross 第 3 位（0.7230） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定非全日制用工的小时最低工资和报酬结算周期，B条规定标准工时下延长工作时间的上限；两者主题不同、无引用关系，也不存在替代、细化或罚则指向关系。
- A `ldf:41` · B `ldhtf:31` · ldf:41 cross 第 1 位（0.7426） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定延长工作时间的协商程序及每日、每月上限；B条禁止强迫加班并要求安排加班时支付加班费。两者主题相关但规范内容不同，B条未细化A条的上限或程序，A条也未规定违反B条的法律责任，不存在替代、细化或罚则关系。
- A `ldf:41` · B `ldhtf:40` · ldf:41 cross 第 2 位（0.7351） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规范延长工作时间的协商程序与每日/每月上限，B条规定用人单位提前通知或额外支付工资后解除劳动合同的三种情形，二者主题不同、无引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:41` · B `ldhtf:19` · ldf:41 cross 第 4 位（0.7180） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定延长工作时间的上限（每日一般不超过一小时、特殊原因每日不超过三小时且每月不超过三十六小时），B条规定试用期的期限上限及约定规则。两者主题不同，既无替代关系，也无程序或要件上的细化关系，更不存在罚则指向行为规范的关系。
- A `ldf:41` · B `ldhtf:85` · ldf:41 cross 第 5 位（0.7150） · `SANCTIONS` `B->A` · 置信度 0.62 · `low_confidence`。《劳动合同法》第八十五条第一款第（三）项规定，安排加班不支付加班费的，由劳动行政部门责令限期支付加班费，逾期不支付则加付赔偿金。该罚则针对用人单位安排加班后不支付加班费的行为；《劳动法》第四十一条规定了用人单位延长工作时间的协商程序及每日、每月上限，属于加班安排的行为规范。第八十五条为违反加班工资支付义务设定行政责任与赔偿金，可指向第四十一条所规范的加班安排行为。

## 《劳动法》第四十四条 · `ldf:44`

入样依据：C11。

### 原文

> 第四十四条 有下列情形之一的，用人单位应当按照下列标准支付高于劳动者正常工作时间工资的工资报酬：
> （一）安排劳动者延长工作时间的，支付不低于工资的百分之一百五十的工资报酬；
> （二）休息日安排劳动者工作又不能安排补休的，支付不低于工资的百分之二百的工资报酬；
> （三）法定休假日安排劳动者工作的，支付不低于工资的百分之三百的工资报酬。

### 节点与边

- `SANCTIONS` `ldhtf:85` → `ldf:44` · `{"source_article": "ldhtf:85", "reason": "A条（劳动合同法第85条）规定用人单位安排加班不支付加班费时，由劳动行政部门责令限期支付加班费，逾期不支付的加付赔偿金；这属于对违反B条（劳动法第44条）加班工资支付标准这一行为规范所设的法律责任/罚则，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `ABOUT` `ldf:44` → `Concept:延长工作时间` · `{"source_article": "ldf:44", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「安排劳动者延长工作时间」
  - 节点 `{"label": "Concept", "name": "延长工作时间", "aliases": []}`
- `ABOUT` `ldf:44` → `Concept:休息日工作` · `{"source_article": "ldf:44", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「休息日安排劳动者工作」
  - 节点 `{"label": "Concept", "name": "休息日工作", "aliases": []}`
- `ABOUT` `ldf:44` → `Concept:法定休假日工作` · `{"source_article": "ldf:44", "paragraph": 1, "item": 3, "role": "main"}`
  - 证据「法定休假日安排劳动者工作」
  - 节点 `{"label": "Concept", "name": "法定休假日工作", "aliases": []}`
- `APPLIES_WHEN` `ldf:44` → `Situation:用人单位安排劳动者延长工作时间` · `{"source_article": "ldf:44", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「安排劳动者延长工作时间的」
  - 节点 `{"label": "Situation", "name": "用人单位安排劳动者延长工作时间", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldf:44` → `Situation:用人单位休息日安排劳动者工作又不能补休` · `{"source_article": "ldf:44", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「休息日安排劳动者工作又不能安排补休的」
  - 节点 `{"label": "Situation", "name": "用人单位休息日安排劳动者工作又不能补休", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldf:44` → `Situation:用人单位法定休假日安排劳动者工作` · `{"source_article": "ldf:44", "paragraph": 1, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「法定休假日安排劳动者工作的」
  - 节点 `{"label": "Situation", "name": "用人单位法定休假日安排劳动者工作", "aliases": [], "actors": ["劳动者", "用人单位"]}`

### 法条对候选判定

- A `ldhtf:30` · B `ldf:44` · ldhtf:30 cross 第 5 位（0.8224）、ldf:44 cross 第 2 位（0.8224） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位及时足额支付劳动报酬的义务及劳动者申请支付令的程序；B条规定加班工资的支付标准。二者主题不同，B并非对A的细化或执行，A也不构成对B行为规范的罚则，且无显式引用或冲突，无法确立连边。
- A `ldhtf:47` · B `ldf:44` · ldhtf:47 cross 第 5 位（0.7526） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定解除或终止劳动合同时经济补偿的计算标准，B条规定加班工资的支付标准，二者规范对象不同，不存在替代、细化或罚则关系。
- A `ldhtf:63` · B `ldf:44` · ldhtf:63 cross 第 3 位（0.7378） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动合同法第63条）规定被派遣劳动者同工同酬权利及用工单位实行相同劳动报酬分配办法的义务；B条（劳动法第44条）规定加班工资的法定标准。两者主题不同，A不细化B的加班工资标准，B也不是对违反A同工同酬义务的罚则，且无显式引用或冲突，无法确立任一关系。
- A `ldhtf:72` · B `ldf:44` · ldhtf:72 cross 第 1 位（0.7498） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定非全日制用工的小时最低工资标准和报酬结算支付周期上限；B条规定加班工资的支付标准。两者主题不同，不存在替代、细化或罚则关系，且无显式引用或冲突。
- A `ldhtf:85` · B `ldf:44` · ldhtf:85 cross 第 2 位（0.8543）、ldhtf:85 liability 第 3 位（0.8543）、ldf:44 cross 第 1 位（0.8543） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条（劳动合同法第85条）规定用人单位安排加班不支付加班费时，由劳动行政部门责令限期支付加班费，逾期不支付的加付赔偿金；这属于对违反B条（劳动法第44条）加班工资支付标准这一行为规范所设的法律责任/罚则，方向为罚则条文指向行为规范条文。
- A `ldf:44` · B `jieshi1:45` · ldf:44 cross 第 3 位（0.8062） · `NONE` `A->B` · 置信度 0.85 · `model_none`。A条规定加班工资的支付标准（延长工时150%、休息日200%、法定休假日300%），属于工资报酬计算规范；B条规定用人单位强迫劳动、未按约支付报酬、克扣拖欠工资、拒不支付加班工资等情形下劳动者被迫解除合同时的支付责任（劳动报酬、经济补偿、赔偿金），属于解除合同后的责任承担。B条虽提及'拒不支付延长工作时间工资报酬'，但并未明确规定违反A条加班工资标准的法律责任或罚则，而是规定被迫解除时的综合给付义务，二者不构成罚则对行为规范的制裁关系；亦无替代或细化关系。
- A `ldf:44` · B `ldhtf_ssl:34` · ldf:44 cross 第 4 位（0.7894） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定加班工资支付标准（行为规范/待遇标准），B条规定劳动行政部门对未支付双倍工资或赔偿金的责令支付（执法程序），二者主题不同且无引用或冲突，B并非针对违反A条的法律责任或罚则，不构成SANCTIONS；亦无细化或替代关系。
- A `ldf:44` · B `ldhtf:46` · ldf:44 cross 第 5 位（0.7870） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定加班工资支付标准，B条规定用人单位支付经济补偿的情形，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldf:44", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付不低于工资百分之一百五十的工资报酬", "bearers": ["用人单位"], "polarity": "positive", "paragraph": 1, "item": 1, "evidence": "支付不低于工资的百分之一百五十的工资报酬"}}`
- `{"article": "ldf:44", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付不低于工资百分之二百的工资报酬", "bearers": ["用人单位"], "polarity": "positive", "paragraph": 1, "item": 2, "evidence": "支付不低于工资的百分之二百的工资报酬"}}`
- `{"article": "ldf:44", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付不低于工资百分之三百的工资报酬", "bearers": ["用人单位"], "polarity": "positive", "paragraph": 1, "item": 3, "evidence": "支付不低于工资的百分之三百的工资报酬"}}`

## 《劳动法》第五十条 · `ldf:50`

入样依据：C13。

### 原文

> 第五十条 工资应当以货币形式按月支付给劳动者本人。不得克扣或者无故拖欠劳动者的工资。

### 节点与边

- `ELABORATES` `ldhtf:30` → `ldf:50` · `{"source_article": "ldhtf:30", "reason": "《劳动合同法》第三十条在《劳动法》第五十条工资支付义务基础上，进一步明确按劳动合同约定和国家规定及时足额支付，并增设劳动者申请支付令的程序性救济，属于对工资支付义务的具体细化与执行，二者不冲突。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf:85` → `ldf:50` · `{"source_article": "ldhtf:85", "reason": "《劳动合同法》第八十五条规定用人单位未及时足额支付劳动报酬等情形时，由劳动行政部门责令限期支付并加付赔偿金，属于对《劳动法》第五十条“工资应当以货币形式按月支付、不得克扣或无故拖欠”这一支付义务的违反所设法律责任，罚则指向行为规范。", "confidence": 0.9}`
- `SANCTIONS` `jieshi1:45` → `ldf:50` · `{"source_article": "jieshi1:45", "reason": "B条规定用人单位克扣或无故拖欠劳动者工资（即违反A条禁止性义务）时，劳动者可解除劳动合同并主张劳动报酬、经济补偿及赔偿金，属于对违反A条工资支付义务的法律后果规定。", "confidence": 0.9}`
- `ABOUT` `ldf:50` → `Concept:工资货币支付` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工资应当以货币形式按月支付给劳动者本人」
  - 节点 `{"label": "Concept", "name": "工资货币支付", "aliases": []}`
- `ABOUT` `ldf:50` → `Concept:克扣或无故拖欠工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「不得克扣或者无故拖欠劳动者的工资」
  - 节点 `{"label": "Concept", "name": "克扣或无故拖欠工资", "aliases": []}`
- `APPLIES_WHEN` `ldf:50` → `Situation:用人单位克扣劳动者工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「不得克扣或者无故拖欠劳动者的工资」
  - 节点 `{"label": "Situation", "name": "用人单位克扣劳动者工资", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldf:50` → `Situation:用人单位无故拖欠劳动者工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「不得克扣或者无故拖欠劳动者的工资」
  - 节点 `{"label": "Situation", "name": "用人单位无故拖欠劳动者工资", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldf:50` → `Consequence:用人单位以货币形式按月支付工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「工资应当以货币形式按月支付给劳动者本人」
  - 节点 `{"label": "Consequence", "name": "用人单位以货币形式按月支付工资", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldf:50` → `Consequence:用人单位克扣劳动者工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「不得克扣或者无故拖欠劳动者的工资」
  - 节点 `{"label": "Consequence", "name": "用人单位克扣劳动者工资", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldf:50` → `Consequence:用人单位无故拖欠劳动者工资` · `{"source_article": "ldf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "negative"}`
  - 证据「不得克扣或者无故拖欠劳动者的工资」
  - 节点 `{"label": "Consequence", "name": "用人单位无故拖欠劳动者工资", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldf:50` · B `ldhtf:30` · ldf:50 cross 第 1 位（0.7715） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法》第三十条在《劳动法》第五十条工资支付义务基础上，进一步明确按劳动合同约定和国家规定及时足额支付，并增设劳动者申请支付令的程序性救济，属于对工资支付义务的具体细化与执行，二者不冲突。
- A `ldf:50` · B `ldhtf:31` · ldf:50 cross 第 2 位（0.7430） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范工资支付形式与禁止克扣拖欠，B条规范劳动定额、禁止强迫加班及加班费支付，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:50` · B `ldhtf:85` · ldf:50 cross 第 3 位（0.7407） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。《劳动合同法》第八十五条规定用人单位未及时足额支付劳动报酬等情形时，由劳动行政部门责令限期支付并加付赔偿金，属于对《劳动法》第五十条“工资应当以货币形式按月支付、不得克扣或无故拖欠”这一支付义务的违反所设法律责任，罚则指向行为规范。
- A `ldf:50` · B `ldhtf_ssl:27` · ldf:50 cross 第 4 位（0.7262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工资应以货币形式按月支付且不得克扣或无故拖欠；B条仅细化《劳动合同法》第47条经济补偿的月工资计算口径（应得工资范围、最低工资兜底、不满12个月按实际月数计算），并未规定违反A条支付义务的法律责任或罚则，也不构成对A条的替代或程序性细化，二者主题不同且无显式引用或冲突。
- A `ldf:50` · B `jieshi1:45` · ldf:50 cross 第 5 位（0.7227） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。B条规定用人单位克扣或无故拖欠劳动者工资（即违反A条禁止性义务）时，劳动者可解除劳动合同并主张劳动报酬、经济补偿及赔偿金，属于对违反A条工资支付义务的法律后果规定。

## 《劳动法》第六十五条 · `ldf:65`

入样依据：原 40 条抽样。

### 原文

> 第六十五条 用人单位应当对未成年工定期进行健康检查。

### 节点与边

- `ABOUT` `ldf:65` → `Concept:未成年工健康检查` · `{"source_article": "ldf:65", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「对未成年工定期进行健康检查」
  - 节点 `{"label": "Concept", "name": "未成年工健康检查", "aliases": []}`

### 法条对候选判定

- A `ldf:65` · B `ldhtf:42` · ldf:65 cross 第 1 位（0.6431） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务；B条规定特定情形下不得依第四十条、第四十一条解除劳动合同。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:65` · B `ldhtf:75` · ldf:65 cross 第 2 位（0.6384） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务；B条规定劳动行政部门监督检查时的查阅、实地检查权及出示证件等程序要求。两者主题不同，B并非对A的细化或执行，也不构成对违反A义务的罚则，且无显式引用或冲突，无法确立连边。
- A `ldf:65` · B `jieshi2:17` · ldf:65 cross 第 3 位（0.6373） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用人单位对未成年工定期进行健康检查；B条针对从事接触职业病危害作业的劳动者，规定未组织离岗前职业健康检查时劳动者请求继续履行劳动合同的处理规则。两者适用对象（未成年工与职业病危害作业劳动者）和规范内容（定期检查义务与解除后继续履行的司法处理）均不同，B条并非对A条的具体化、罚则或替代，无法确立连边。
- A `ldf:65` · B `shbxf:77` · ldf:65 cross 第 4 位（0.6363） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对未成年工定期健康检查的义务，B条规定社保行政部门对社保法律法规遵守情况的监督检查及被检查人配合义务。两者主题不同，无引用或冲突，不构成替代、细化或罚则关系。
- A `ldf:65` · B `ldhtf:74` · ldf:65 cross 第 5 位（0.6285） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定用人单位对未成年工定期健康检查的义务，B规定劳动行政部门对劳动合同制度实施情况的监督检查事项，二者主题不同，B的监察事项未明确涵盖未成年工健康检查，也无罚则或细化关系，无法确立连边。

## 《劳动法》第七十八条 · `ldf:78`

入样依据：原 40 条抽样。

### 原文

> 第七十八条 解决劳动争议，应当根据合法、公正、及时处理的原则，依法维护劳动争议当事人的合法权益。

### 节点与边

- `ABOUT` `ldf:78` → `Concept:解决劳动争议` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解决劳动争议」
  - 节点 `{"label": "Concept", "name": "解决劳动争议", "aliases": []}`
- `ABOUT` `ldf:78` → `Concept:合法、公正、及时处理原则` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「合法、公正、及时处理的原则」
  - 节点 `{"label": "Concept", "name": "合法、公正、及时处理原则", "aliases": []}`
- `ABOUT` `ldf:78` → `Concept:劳动争议当事人合法权益` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议当事人的合法权益」
  - 节点 `{"label": "Concept", "name": "劳动争议当事人合法权益", "aliases": []}`

### 法条对候选判定

- A `ldf:78` · B `ldzytjzcf:3` · ldf:78 cross 第 1 位（0.8808） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条均为解决劳动争议的原则性规定，内容高度平行且相似，B 仅增加“根据事实”“着重调解”等表述，属于一般性差异和主题重复，不构成一条对另一条的替代、细化或罚则关系。
- A `ldf:78` · B `ldhtf:77` · ldf:78 cross 第 2 位（0.8088） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益，属于劳动争议处理的一般原则；B条规定劳动者权益受侵害时的救济途径（要求有关部门处理、申请仲裁、提起诉讼）。两条主题相关但内容不同，B未细化A的程序或要件，A也未规定违反B的责任，且无显式引用或冲突，不能确立替代、细化或罚则关系。
- A `ldf:78` · B `ldzytjzcf:1` · ldf:78 cross 第 3 位（0.7913）、ldzytjzcf:1 cross 第 3 位（0.7913） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益；B条是立法目的条款，说明制定该法的宗旨。二者主题相近但均为原则性/目的性宣示，B未对A增添具体程序、要件或标准，A也未规定违反B的法律责任，不构成替代、细化或罚则关系。
- A `ldf:78` · B `ldhtf:78` · ldf:78 cross 第 4 位（0.7709） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立劳动争议处理的合法、公正、及时原则及维护当事人权益的一般原则；B条规定工会监督用人单位履行合同并支持劳动者仲裁诉讼，属工会监督检查职责。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldf:78` · B `ldhtf_ssl:37` · ldf:78 cross 第 5 位（0.7675） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条确立劳动争议处理的合法、公正、及时原则，B条仅指引劳动合同争议依照《劳动争议调解仲裁法》处理，二者主题相关但无替代、细化或罚则关系，且B条未明确指向A条或增添A条的具体程序要件。
- A `ldzytjzcf:18` · B `ldf:78` · ldzytjzcf:18 cross 第 5 位（0.7488） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，属于仲裁组织管理事项；B条确立解决劳动争议应遵循合法、公正、及时处理的原则。两者主题不同，A未细化B的程序或要件，B也非A的行为规范，不存在替代、细化或罚则关系。

## 《劳动合同法实施条例》第七条 · `ldhtf_ssl:7`

入样依据：C07。

### 原文

> 第七条 用人单位自用工之日起满一年未与劳动者订立书面劳动合同的，自用工之日起满一个月的次日至满一年的前一日应当依照劳动合同法第八十二条的规定向劳动者每月支付两倍的工资，并视为自用工之日起满一年的当日已经与劳动者订立无固定期限劳动合同，应当立即与劳动者补订书面劳动合同。

### 节点与边

- `ELABORATES` `jieshi2:6` → `ldhtf_ssl:7` · `{"source_article": "jieshi2:6", "reason": "A条规定满一年未订立书面合同时应依照劳动合同法第八十二条支付二倍工资，但未明确二倍工资的计算方式；B条补充规定二倍工资按月计算、不满一个月按该月实际工作日计算，属于对A条二倍工资支付规则的具体细化，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:7` → `ldhtf:10` · `{"source_article": "ldhtf_ssl:7", "reason": "A条细化了B条关于建立劳动关系应订立书面劳动合同的义务，具体规定了用人单位自用工之日起满一年未订立书面合同时的后果：支付两倍工资、视为已订立无固定期限劳动合同并应立即补订，属于对B条订立书面劳动合同要求的程序与后果性细化。", "confidence": 0.86}`
- `ELABORATES` `jieshi2:7` → `ldhtf_ssl:7` · `{"source_article": "jieshi2:7", "reason": "B条细化了未订立书面劳动合同二倍工资请求权的支持规则，新增了用人单位可举证免责的具体情形（不可抗力、劳动者故意或重大过失、其他法定情形），为A条中依据劳动合同法第八十二条支付二倍工资的义务增添了抗辩要件与审查标准，属于对基础条文的程序与要件细化，且两条分属不同法规、无显式引用亦不冲突。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:9` → `ldhtf_ssl:7` · `{"source_article": "jieshi2:9", "reason": "A条规定满一年未订立书面合同即视为已订立无固定期限劳动合同并应补订；B条针对该'视为已订立'情形，细化劳动者请求订立书面合同的司法支持，并明确视为已订立期间二倍工资请求不予支持，属于对A条所设'视为订立+补订'规则的具体适用标准与后果的细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldhtf_ssl:7` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「无固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `ABOUT` `ldhtf_ssl:7` → `Concept:二倍工资` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「每月支付两倍的工资」
  - 节点 `{"label": "Concept", "name": "二倍工资", "aliases": ["两倍的工资", "二倍的工资"]}`
- `APPLIES_WHEN` `ldhtf_ssl:7` → `Situation:用人单位自用工之日起满一年未订立书面劳动合同` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位自用工之日起满一年未与劳动者订立书面劳动合同的」
  - 节点 `{"label": "Situation", "name": "用人单位自用工之日起满一年未订立书面劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf_ssl:7` → `Consequence:用人单位向劳动者每月支付二倍工资` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「自用工之日起满一个月的次日至满一年的前一日应当依照劳动合同法第八十二条的规定向劳动者每月支付两倍的工资」
  - 节点 `{"label": "Consequence", "name": "用人单位向劳动者每月支付二倍工资", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `ldhtf_ssl:7` → `Consequence:用人单位与劳动者订立无固定期限劳动合同` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "bearers": ["劳动者", "用人单位"], "polarity": "positive"}`
  - 证据「视为自用工之日起满一年的当日已经与劳动者订立无固定期限劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位与劳动者订立无固定期限劳动合同", "aliases": [], "bearers": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf_ssl:7` → `Consequence:用人单位立即与劳动者补订书面劳动合同` · `{"source_article": "ldhtf_ssl:7", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当立即与劳动者补订书面劳动合同」
  - 节点 `{"label": "Consequence", "name": "用人单位立即与劳动者补订书面劳动合同", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf_ssl:7` · B `jieshi2:6` · ldhtf_ssl:7 cross 第 1 位（0.8597） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条规定满一年未订立书面合同时应依照劳动合同法第八十二条支付二倍工资，但未明确二倍工资的计算方式；B条补充规定二倍工资按月计算、不满一个月按该月实际工作日计算，属于对A条二倍工资支付规则的具体细化，且两条不冲突。
- A `ldhtf_ssl:7` · B `ldhtf:10` · ldhtf_ssl:7 cross 第 2 位（0.8271） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条细化了B条关于建立劳动关系应订立书面劳动合同的义务，具体规定了用人单位自用工之日起满一年未订立书面合同时的后果：支付两倍工资、视为已订立无固定期限劳动合同并应立即补订，属于对B条订立书面劳动合同要求的程序与后果性细化。
- A `ldhtf_ssl:7` · B `ldhtf:11` · ldhtf_ssl:7 cross 第 3 位（0.8181） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用工满一年未订立书面劳动合同的双倍工资与视为无固定期限合同，B条针对未同时订立书面合同且劳动报酬约定不明时的报酬确定标准，二者规范事项不同，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `ldhtf_ssl:7` · B `jieshi2:7` · ldhtf_ssl:7 cross 第 4 位（0.8125） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条细化了未订立书面劳动合同二倍工资请求权的支持规则，新增了用人单位可举证免责的具体情形（不可抗力、劳动者故意或重大过失、其他法定情形），为A条中依据劳动合同法第八十二条支付二倍工资的义务增添了抗辩要件与审查标准，属于对基础条文的程序与要件细化，且两条分属不同法规、无显式引用亦不冲突。
- A `ldhtf_ssl:7` · B `jieshi2:9` · ldhtf_ssl:7 cross 第 5 位（0.8014）、jieshi2:9 cross 第 4 位（0.8014） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条规定满一年未订立书面合同即视为已订立无固定期限劳动合同并应补订；B条针对该'视为已订立'情形，细化劳动者请求订立书面合同的司法支持，并明确视为已订立期间二倍工资请求不予支持，属于对A条所设'视为订立+补订'规则的具体适用标准与后果的细化，二者不冲突。

## 《劳动合同法实施条例》第十条 · `ldhtf_ssl:10`

入样依据：C08。

### 原文

> 第十条 劳动者非因本人原因从原用人单位被安排到新用人单位工作的，劳动者在原用人单位的工作年限合并计算为新用人单位的工作年限。原用人单位已经向劳动者支付经济补偿的，新用人单位在依法解除、终止劳动合同计算支付经济补偿的工作年限时，不再计算劳动者在原用人单位的工作年限。

### 节点与边

- `ELABORATES` `ldhtf_ssl:10` → `ldhtf:47` · `{"source_article": "ldhtf_ssl:10", "reason": "实施条例第十条细化了劳动合同法第四十七条经济补偿计算中'在本单位工作年限'的认定规则：规定非因本人原因被安排到新用人单位时原单位工作年限合并计算，并明确原单位已支付经济补偿后新单位不再重复计算该年限，为第四十七条的年限计算增添了具体适用标准，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `jieshi1:46` → `ldhtf_ssl:10` · `{"source_article": "jieshi1:46", "reason": "B条在A条工作年限合并计算规则基础上，进一步细化了适用情形：明确原单位未支付经济补偿时劳动者可请求合并计算，并列举了‘非因本人原因’的具体认定标准，属于对A条基础规则的具体化与执行性细化，二者不冲突。", "confidence": 0.86}`
- `ABOUT` `ldhtf_ssl:10` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:10", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf_ssl:10` → `Concept:工作年限合并计算` · `{"source_article": "ldhtf_ssl:10", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「劳动者在原用人单位的工作年限合并计算为新用人单位的工作年限」
  - 节点 `{"label": "Concept", "name": "工作年限合并计算", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:10` → `Situation:劳动者非因本人原因被安排到新用人单位工作` · `{"source_article": "ldhtf_ssl:10", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者非因本人原因从原用人单位被安排到新用人单位工作的」
  - 节点 `{"label": "Situation", "name": "劳动者非因本人原因被安排到新用人单位工作", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldhtf_ssl:10` → `Consequence:新用人单位合并计算原单位工作年限` · `{"source_article": "ldhtf_ssl:10", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「劳动者在原用人单位的工作年限合并计算为新用人单位的工作年限」
  - 节点 `{"label": "Consequence", "name": "新用人单位合并计算原单位工作年限", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:47` · B `ldhtf_ssl:10` · ldhtf:47 cross 第 3 位（0.7669）、ldhtf_ssl:10 cross 第 3 位（0.7669） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。实施条例第十条细化了劳动合同法第四十七条经济补偿计算中'在本单位工作年限'的认定规则：规定非因本人原因被安排到新用人单位时原单位工作年限合并计算，并明确原单位已支付经济补偿后新单位不再重复计算该年限，为第四十七条的年限计算增添了具体适用标准，且两条不冲突。
- A `ldhtf_ssl:10` · B `jieshi1:46` · ldhtf_ssl:10 cross 第 1 位（0.8774）、jieshi1:46 cross 第 1 位（0.8774） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。B条在A条工作年限合并计算规则基础上，进一步细化了适用情形：明确原单位未支付经济补偿时劳动者可请求合并计算，并列举了‘非因本人原因’的具体认定标准，属于对A条基础规则的具体化与执行性细化，二者不冲突。
- A `ldhtf_ssl:10` · B `ldhtf:97` · ldhtf_ssl:10 cross 第 2 位（0.7698） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范劳动者非因本人原因被安排到新用人单位时工作年限合并计算及原单位已付经济补偿后的处理；B条规范劳动合同法施行前已订立合同继续履行、施行前已建立劳动关系未订书面合同的补订期限，以及施行日存续合同解除或终止时经济补偿年限的计算规则。两条主题不同，无显式引用，不存在细化或替代关系，B条也未规定违反A条的法律责任或罚则。
- A `ldhtf_ssl:10` · B `ldhtf:46` · ldhtf_ssl:10 cross 第 4 位（0.7488） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工作年限合并计算及已付经济补偿后不再重复计算，属于经济补偿年限计算规则；B条列举用人单位应支付经济补偿的情形，属于支付义务的触发条件。二者主题相关但规范内容不同，A未细化B的适用情形，B也未规定违反A的责任，且无显式引用或冲突，不能确立所给关系。
- A `ldhtf_ssl:10` · B `ldhtf:11` · ldhtf_ssl:10 cross 第 5 位（0.7380） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规范工作年限合并计算及经济补偿年限处理，B条规范未订立书面劳动合同且劳动报酬约定不明时的报酬确定标准，二者主题不同、无引用关系，也不存在替代、细化或罚则指向关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:10", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "新用人单位不再计算原单位工作年限", "bearers": ["用人单位"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "新用人单位在依法解除、终止劳动合同计算支付经济补偿的工作年限时，不再计算劳动者在原用人单位的工作年限"}}`

## 《劳动合同法实施条例》第十一条 · `ldhtf_ssl:11`

入样依据：C04。

### 原文

> 第十一条 除劳动者与用人单位协商一致的情形外，劳动者依照劳动合同法第十四条第二款的规定，提出订立无固定期限劳动合同的，用人单位应当与其订立无固定期限劳动合同。对劳动合同的内容，双方应当按照合法、公平、平等自愿、协商一致、诚实信用的原则协商确定；对协商不一致的内容，依照劳动合同法第十八条的规定执行。

### 节点与边

- `ELABORATES` `ldhtf_ssl:11` → `ldf:20` · `{"source_article": "ldhtf_ssl:11", "reason": "A条细化了劳动者依据《劳动合同法》第十四条第二款提出订立无固定期限劳动合同时用人单位的义务及合同内容协商规则，属于对无固定期限劳动合同订立程序与内容确定的具体化；B条仅规定无固定期限劳动合同的期限类型及满十年续延情形，A条在此基础上增添了协商程序与不一致内容的处理规则，构成细化而非替代或罚则。", "confidence": 0.78}`
- `ELABORATES` `jieshi2:10` → `ldhtf_ssl:11` · `{"source_article": "jieshi2:10", "reason": "A条依据劳动合同法第十四条第二款规定劳动者提出订立无固定期限劳动合同的处理，B条则具体界定该款第三项“连续订立二次固定期限劳动合同”的认定情形（协商延长、自动续延、变换订立主体等规避行为），为A条适用该款提供具体认定标准，属细化执行关系。", "confidence": 0.82}`
- `ABOUT` `ldhtf_ssl:11` → `Concept:无固定期限劳动合同` · `{"source_article": "ldhtf_ssl:11", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「无固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `GOVERNS` `ldhtf_ssl:11` → `Procedure:协商` · `{"source_article": "ldhtf_ssl:11", "paragraph": 1, "item": null}`
  - 证据「协商一致」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": ["和解"]}`

### 法条对候选判定

- A `ldhtf:82` · B `ldhtf_ssl:11` · ldhtf:82 cross 第 5 位（0.8138）、ldhtf:82 liability 第 6 位（0.8138） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（第八十二条）规定未订立书面劳动合同及违法不订立无固定期限劳动合同的二倍工资罚则；B条（实施条例第十一条）规定劳动者依劳动合同法第十四条第二款提出订立无固定期限劳动合同时用人单位应订立及合同内容协商规则。B条并未明确指向A条所罚的违反行为，A条罚则针对的是不订立无固定期限劳动合同的后果，而B条是订立程序与内容协商的细化，二者不构成罚则对行为规范的指向关系；亦无替代或细化关系。
- A `ldhtf_ssl:11` · B `ldf:20` · ldhtf_ssl:11 cross 第 1 位（0.8887） · `ELABORATES` `A->B` · 置信度 0.78 · `accepted`。A条细化了劳动者依据《劳动合同法》第十四条第二款提出订立无固定期限劳动合同时用人单位的义务及合同内容协商规则，属于对无固定期限劳动合同订立程序与内容确定的具体化；B条仅规定无固定期限劳动合同的期限类型及满十年续延情形，A条在此基础上增添了协商程序与不一致内容的处理规则，构成细化而非替代或罚则。
- A `ldhtf_ssl:11` · B `jieshi2:11` · ldhtf_ssl:11 cross 第 2 位（0.8634） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范劳动者依《劳动合同法》第十四条第二款提出订立无固定期限劳动合同时用人单位的订立义务及内容协商规则；B条第2款规范劳动合同期满后继续用工且符合订立无固定期限劳动合同情形时，劳动者请求以原条件订立无固定期限劳动合同的司法支持。二者主题相近但适用情形不同，B条未明确指向A条，亦非对A条的罚则或替代，无法确立所给三类关系。
- A `ldhtf_ssl:11` · B `jieshi1:34` · ldhtf_ssl:11 cross 第 3 位（0.8553） · `NONE` `A->B` · 置信度 0.2 · `model_none`。A条细化的是劳动者依劳动合同法第十四条第二款提出订立无固定期限合同时用人单位的订立义务及合同内容协商规则；B条第2款处理的是应订未订无固定期限合同时可视为存在无固定期限合同关系，二者主题相关但规范对象和后果不同，B条并非对A条的程序或要件细化，A条也不是B条的行为规范罚则，且无显式引用指向，不能确立连边。
- A `ldhtf_ssl:11` · B `ldf:19` · ldhtf_ssl:11 cross 第 4 位（0.8343） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳动者依《劳动合同法》第十四条第二款提出订立无固定期限劳动合同时用人单位的义务及合同内容协商规则；B条规定劳动合同的书面形式与必备条款。二者主题不同，A未细化B的条款要求，B也未规定违反A义务的罚则，且无显式引用或冲突，无法确立所列关系。
- A `ldhtf_ssl:11` · B `jieshi2:10` · ldhtf_ssl:11 cross 第 5 位（0.8339）、jieshi2:10 cross 第 2 位（0.8339） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条依据劳动合同法第十四条第二款规定劳动者提出订立无固定期限劳动合同的处理，B条则具体界定该款第三项“连续订立二次固定期限劳动合同”的认定情形（协商延长、自动续延、变换订立主体等规避行为），为A条适用该款提供具体认定标准，属细化执行关系。
- A `jieshi2:8` · B `ldhtf_ssl:11` · jieshi2:8 cross 第 3 位（0.8262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条认定特定情形下劳动合同期满自动续延不属于未订立书面劳动合同，B条规定劳动者提出订立无固定期限劳动合同时用人单位的订立义务及内容协商规则。两者主题不同、无显式引用、规范内容不重叠，A未细化或替代B，B也未规定违反A的法律责任，无法确立连边。
- A `jieshi2:9` · B `ldhtf_ssl:11` · jieshi2:9 cross 第 1 位（0.8280） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对劳动合同法第十四条第三款'视为已订立无固定期限劳动合同'情形下请求订立书面合同及二倍工资的处理；B条针对劳动者依第十四条第二款提出订立无固定期限劳动合同的协商与内容确定规则。二者分别对应不同条款、不同情形，无显式引用且不冲突，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:11", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者依照劳动合同法第十四条第二款提出订立无固定期限劳动合同", "actors": ["劳动者"], "paragraph": 1, "item": null, "evidence": "劳动者依照劳动合同法第十四条第二款的规定，提出订立无固定期限劳动合同的"}}`
- `{"article": "ldhtf_ssl:11", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "用人单位与劳动者订立无固定期限劳动合同", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "用人单位应当与其订立无固定期限劳动合同"}}`

## 《劳动合同法实施条例》第十五条 · `ldhtf_ssl:15`

入样依据：原 40 条抽样、C02。

### 原文

> 第十五条 劳动者在试用期的工资不得低于本单位相同岗位最低档工资的80%或者不得低于劳动合同约定工资的80%，并不得低于用人单位所在地的最低工资标准。

### 节点与边

- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:19` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条细化了劳动合同法第十九条所设试用期制度中的工资保障标准，明确试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不得低于当地最低工资标准，属于对试用期条款的具体执行性规定，二者不冲突。", "confidence": 0.86}`
- `ELABORATES` `ldhtf_ssl:15` → `ldhtf:20` · `{"source_article": "ldhtf_ssl:15", "reason": "实施条例第十五条对劳动合同法第二十条的试用期工资下限作出更明确的执行性表述，将“本单位相同岗位最低档工资或者劳动合同约定工资的百分之八十”细化为两个并列的80%标准，属于对基础条文的细化执行，二者不冲突。", "confidence": 0.9}`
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
- A `ldhtf:72` · B `ldhtf_ssl:15` · ldhtf:72 cross 第 4 位（0.7191） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定非全日制用工的小时最低工资和结算周期，B条规定试用期工资下限，二者针对不同用工情形和不同工资事项，不存在替代、细化或罚则关系。
- A `ldhtf:83` · B `ldhtf_ssl:15` · ldhtf:83 cross 第 1 位（0.7762）、ldhtf:83 liability 第 4 位（0.7762）、ldhtf_ssl:15 cross 第 3 位（0.7762） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定违法约定试用期的行政责任与赔偿金，B条规定试用期工资下限标准，二者规范对象不同：A针对试用期约定本身的违法性，B针对试用期工资待遇。A的罚则并不指向B的工资义务规范，B也未细化A的赔偿规则，不存在替代、细化或制裁关系。
- A `ldhtf_ssl:15` · B `ldhtf:55` · ldhtf_ssl:15 cross 第 2 位（0.7873） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限（同岗位最低档工资或约定工资的80%，且不低于当地最低工资），B条规定集体合同及劳动合同标准不得低于当地最低标准、劳动合同不得低于集体合同标准。两者主题不同，A未细化或执行B，B也未规定违反A的责任，且无显式引用或冲突，无法确立连边。
- A `ldhtf_ssl:15` · B `ldf:21` · ldhtf_ssl:15 cross 第 5 位（0.7685） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定试用期工资下限，B条规定试用期可约定及最长六个月上限，二者主题不同且不冲突，A未细化B的试用期期限规则，B也未规定违反A工资义务的罚则，无法确立替代、细化或制裁关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于同岗位最低档工资80%", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于本单位相同岗位最低档工资的80%", "polarity": "positive"}}`
- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于约定工资80%", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于劳动合同约定工资的80%", "polarity": "positive"}}`
- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于当地最低工资标准", "bearers": ["用人单位"], "paragraph": 1, "item": null, "evidence": "不得低于用人单位所在地的最低工资标准", "polarity": "positive"}}`

## 《劳动合同法实施条例》第二十五条 · `ldhtf_ssl:25`

入样依据：C06。

### 原文

> 第二十五条 用人单位违反劳动合同法的规定解除或者终止劳动合同，依照劳动合同法第八十七条的规定支付了赔偿金的，不再支付经济补偿。赔偿金的计算年限自用工之日起计算。

### 节点与边

- `ELABORATES` `ldhtf_ssl:25` → `ldhtf:48` · `{"source_article": "ldhtf_ssl:25", "reason": "A条细化了B条中用人单位违法解除或终止劳动合同后支付赔偿金的具体执行规则：明确已依第八十七条支付赔偿金则不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，属于对B条赔偿金支付义务的具体化，且两条分属不同法规、无冲突。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:25` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:25", "reason": "A条针对用人单位违法解除或终止劳动合同并已依《劳动合同法》第八十七条支付赔偿金的情形，明确不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，细化了违法解除后果与第四十六条经济补偿支付规则之间的衔接与排除适用，属于对B条经济补偿制度的具体执行性规定。", "confidence": 0.82}`
- `ABOUT` `ldhtf_ssl:25` → `Concept:赔偿金` · `{"source_article": "ldhtf_ssl:25", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「赔偿金」
  - 节点 `{"label": "Concept", "name": "赔偿金", "aliases": []}`
- `ABOUT` `ldhtf_ssl:25` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:25", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf_ssl:25` → `Concept:赔偿金计算年限` · `{"source_article": "ldhtf_ssl:25", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「赔偿金的计算年限自用工之日起计算」
  - 节点 `{"label": "Concept", "name": "赔偿金计算年限", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:25` → `Situation:用人单位违反规定解除或终止劳动合同` · `{"source_article": "ldhtf_ssl:25", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位违反劳动合同法的规定解除或者终止劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位违反规定解除或终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldhtf_ssl:25` → `Consequence:赔偿金计算年限自用工之日起计算` · `{"source_article": "ldhtf_ssl:25", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「赔偿金的计算年限自用工之日起计算」
  - 节点 `{"label": "Consequence", "name": "赔偿金计算年限自用工之日起计算", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `ldhtf:47` · B `ldhtf_ssl:25` · ldhtf:47 cross 第 2 位（0.7808） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定经济补偿的计算标准与月工资口径，B条规定支付赔偿金后不再支付经济补偿及赔偿金计算年限，二者主题相关但规范内容不同，B未明确指向A条的经济补偿计算规则，也不存在替代或罚则指向行为规范的关系。
- A `ldhtf_ssl:25` · B `ldhtf:48` · ldhtf_ssl:25 cross 第 1 位（0.8265） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了B条中用人单位违法解除或终止劳动合同后支付赔偿金的具体执行规则：明确已依第八十七条支付赔偿金则不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，属于对B条赔偿金支付义务的具体化，且两条分属不同法规、无冲突。
- A `ldhtf_ssl:25` · B `ldhtf:46` · ldhtf_ssl:25 cross 第 2 位（0.8143） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条针对用人单位违法解除或终止劳动合同并已依《劳动合同法》第八十七条支付赔偿金的情形，明确不再支付经济补偿，并规定赔偿金计算年限自用工之日起算，细化了违法解除后果与第四十六条经济补偿支付规则之间的衔接与排除适用，属于对B条经济补偿制度的具体执行性规定。
- A `ldhtf_ssl:25` · B `ldhtf:97` · ldhtf_ssl:25 cross 第 3 位（0.8142） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范违法解除或终止后赔偿金与经济补偿的关系及赔偿金计算年限，B条规范劳动合同法施行前订立或存续劳动合同的继续履行、书面合同补订及经济补偿年限计算，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `ldhtf_ssl:25` · B `ldf:28` · ldhtf_ssl:25 cross 第 4 位（0.8135） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对违法解除或终止后已支付赔偿金时不再支付经济补偿及赔偿金年限计算，B条规定依特定条款合法解除时应给予经济补偿；两者适用情形不同，A未规定违反B的法律责任，也不构成对B的细化或替代。
- A `ldhtf_ssl:25` · B `jieshi2:12` · ldhtf_ssl:25 cross 第 5 位（0.8128） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范的是用人单位违法解除或终止劳动合同后赔偿金与经济补偿的关系及赔偿金计算年限，属于用人单位违法解除的法律后果；B条规范的是劳动者违反服务期约定提前解除劳动合同时的赔偿责任，属于劳动者违约的赔偿规则。两条分别针对不同主体的不同行为，不存在一条对另一条行为规范的罚则关系，也不构成对同一事项的替代或细化，故无法确立连边。
- A `jieshi1:48` · B `ldhtf_ssl:25` · jieshi1:48 cross 第 5 位（0.7919） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时劳动者请求经济补偿的情形；B条规定违法解除或终止并支付赔偿金后不再支付经济补偿及赔偿金计算年限。两者主题不同，B并非对A行为规范设定罚则，A也未细化B，且无替代关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:25", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "用人单位不再支付经济补偿", "bearers": ["用人单位"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "不再支付经济补偿"}}`

## 《劳动合同法实施条例》第二十七条 · `ldhtf_ssl:27`

入样依据：原 40 条抽样、C06。

### 原文

> 第二十七条 劳动合同法第四十七条规定的经济补偿的月工资按照劳动者应得工资计算，包括计时工资或者计件工资以及奖金、津贴和补贴等货币性收入。劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的，按照当地最低工资标准计算。劳动者工作不满12个月的，按照实际工作的月数计算平均工资。

### 节点与边

- `ELABORATES` `ldhtf_ssl:27` → `ldhtf:46` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。", "confidence": 0.9}`
- `ELABORATES` `ldhtf_ssl:27` → `ldf:28` · `{"source_article": "ldhtf_ssl:27", "reason": "A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。", "confidence": 0.82}`
- `ABOUT` `ldhtf_ssl:27` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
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
- A `ldf:50` · B `ldhtf_ssl:27` · ldf:50 cross 第 4 位（0.7262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工资应以货币形式按月支付且不得克扣或无故拖欠；B条仅细化《劳动合同法》第47条经济补偿的月工资计算口径（应得工资范围、最低工资兜底、不满12个月按实际月数计算），并未规定违反A条支付义务的法律责任或罚则，也不构成对A条的替代或程序性细化，二者主题不同且无显式引用或冲突。
- A `ldhtf_ssl:27` · B `jieshi1:36` · ldhtf_ssl:27 cross 第 1 位（0.8248） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条细化《劳动合同法》第47条经济补偿月工资的计算口径（应得工资范围、低于最低工资标准及不满12个月的处理），B条则规定竞业限制未约定补偿时按解除或终止前十二个月平均工资30%支付且不低于履行地最低工资标准。两者虽都涉及“月平均工资”概念，但分别服务于经济补偿计算与竞业限制补偿确定，主题不同、无显式引用、不存在冲突或替代关系，也不构成对同一行为规范的罚则，故无法确立所列关系。
- A `ldhtf_ssl:27` · B `ldhtf:46` · ldhtf_ssl:27 cross 第 2 位（0.8209） · `ELABORATES` `A->B` · 置信度 0.9 · `accepted`。A条细化了B条经济补偿中月工资的计算标准，明确应得工资的构成、低于最低工资标准时的处理以及工作不满12个月的计算方式，属于对B条经济补偿规定的具体执行性细化，且两条分属不同法规、无冲突。
- A `ldhtf_ssl:27` · B `ldhtf:97` · ldhtf_ssl:27 cross 第 3 位（0.7943） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条细化经济补偿月工资的计算口径（应得工资范围、低于最低工资标准时按最低工资计算、不满12个月按实际月数计算），属于对《劳动合同法》第四十七条经济补偿计算基数的具体化；B条是《劳动合同法》附则中的过渡条款，规定施行前订立合同继续履行、书面合同补订期限及经济补偿年限分段计算，并未规定经济补偿月工资的计算方法。两条主题不同，B条未指向A条所细化的第四十七条计算规则，A条也未细化B条的过渡适用规则，不存在细化或替代关系；A条亦非针对B条行为规范的罚则，故无法确立连边。
- A `ldhtf_ssl:27` · B `ldf:28` · ldhtf_ssl:27 cross 第 4 位（0.7893） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了《劳动法》第二十八条所要求的“依照国家有关规定给予经济补偿”中经济补偿月工资的具体计算标准（应得工资范围、低于最低工资标准时的处理、工作不满12个月的计算），为B条的经济补偿义务提供了可执行的计算规则，二者不冲突且A条增添了具体内容。
- A `ldhtf_ssl:27` · B `ldhtf:85` · ldhtf_ssl:27 cross 第 5 位（0.7760） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定经济补偿月工资的计算口径（应得工资、最低工资兜底、不满12个月按实际月数），属于计算标准；B条规定用人单位未依法支付经济补偿等情形的行政责任与加付赔偿金，属于罚则。B条虽涉及未支付经济补偿，但A条并非设定支付经济补偿义务的行为规范，而是计算基数规则，二者不构成罚则指向行为规范的关系；亦无替代或细化关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldhtf_ssl:27", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者解除或终止前十二个月平均工资低于最低工资标准", "actors": ["劳动者"], "paragraph": 1, "item": null, "evidence": "劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的"}}`

## 《劳动合同法实施条例》第二十九条 · `ldhtf_ssl:29`

入样依据：原 40 条抽样。

### 原文

> 第二十九条 用工单位应当履行劳动合同法第六十二条规定的义务，维护被派遣劳动者的合法权益。

### 节点与边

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

- A `ldhtf:63` · B `ldhtf_ssl:29` · ldhtf:63 cross 第 1 位（0.7636）、ldhtf_ssl:29 cross 第 5 位（0.7636） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定被派遣劳动者同工同酬权利及劳动报酬分配办法，B条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者合法权益。B条指向第六十二条而非第六十三条，且未就同工同酬事项增添程序、要件或标准，二者不构成细化；亦无罚则或替代关系。
- A `ldhtf_ssl:29` · B `ldhtf:29` · ldhtf_ssl:29 cross 第 1 位（0.7876） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条的义务（劳务派遣中用工单位的特定义务），B条是一般规定，要求用人单位与劳动者按约定全面履行义务。两者主体不同（用工单位 vs 用人单位与劳动者），规范内容不同，A条虽引用劳动合同法第六十二条，但并非对B条的细化或执行，也不构成替代或罚则关系。
- A `ldhtf_ssl:29` · B `ldhtf:64` · ldhtf_ssl:29 cross 第 2 位（0.7784） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条义务并维护被派遣劳动者权益，B条规定被派遣劳动者参加或组织工会的权利；两者主题相关但无显式引用、无程序或要件细化关系，也不存在违反行为规范的法律责任规定，无法确立所给三类关系。
- A `ldhtf_ssl:29` · B `ldhtf:59` · ldhtf_ssl:29 cross 第 3 位（0.7661） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行《劳动合同法》第六十二条义务，B条规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定规则，二者规范主体与事项不同，A未细化或替代B，B亦非A的罚则，无法确立所列关系。
- A `ldhtf_ssl:29` · B `ldhtf:58` · ldhtf_ssl:29 cross 第 4 位（0.7645） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用工单位履行劳动合同法第六十二条义务，B条规定劳务派遣单位的用人单位义务及合同内容、期限和报酬，二者主体不同、规范内容不同，无替代、细化或罚则关系。

## 《劳动合同法实施条例》第三十一条 · `ldhtf_ssl:31`

入样依据：C09。

### 原文

> 第三十一条 劳务派遣单位或者被派遣劳动者依法解除、终止劳动合同的经济补偿，依照劳动合同法第四十六条、第四十七条的规定执行。

### 节点与边

- `ABOUT` `ldhtf_ssl:31` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:31", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `ldhtf_ssl:31` → `Concept:劳务派遣用工` · `{"source_article": "ldhtf_ssl:31", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳务派遣单位或者被派遣劳动者」
  - 节点 `{"label": "Concept", "name": "劳务派遣用工", "aliases": []}`
- `APPLIES_WHEN` `ldhtf_ssl:31` → `Situation:劳务派遣单位依法解除或终止劳动合同` · `{"source_article": "ldhtf_ssl:31", "paragraph": 1, "item": null, "actors": ["劳务派遣单位"]}`
  - 证据「劳务派遣单位或者被派遣劳动者依法解除、终止劳动合同」
  - 节点 `{"label": "Situation", "name": "劳务派遣单位依法解除或终止劳动合同", "aliases": [], "actors": ["劳务派遣单位"]}`
- `APPLIES_WHEN` `ldhtf_ssl:31` → `Situation:被派遣劳动者依法解除或终止劳动合同` · `{"source_article": "ldhtf_ssl:31", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳务派遣单位或者被派遣劳动者依法解除、终止劳动合同」
  - 节点 `{"label": "Situation", "name": "被派遣劳动者依法解除或终止劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldhtf_ssl:31` → `Consequence:劳务派遣单位向劳动者支付经济补偿` · `{"source_article": "ldhtf_ssl:31", "paragraph": 1, "item": null, "bearers": ["劳务派遣单位"], "polarity": "positive"}`
  - 证据「劳务派遣单位或者被派遣劳动者依法解除、终止劳动合同的经济补偿，依照劳动合同法第四十六条、第四十七条的规定执行」
  - 节点 `{"label": "Consequence", "name": "劳务派遣单位向劳动者支付经济补偿", "aliases": [], "bearers": ["劳务派遣单位"]}`

### 法条对候选判定

- A `ldhtf:63` · B `ldhtf_ssl:31` · ldhtf:63 cross 第 5 位（0.7310） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定被派遣劳动者同工同酬权利及劳动报酬分配办法，B条规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同的经济补偿适用劳动合同法第四十六条、第四十七条。两者主题不同，B未细化A的同工同酬规则，A也未规定违反B的法律责任，不存在替代、细化或罚则关系。
- A `ldhtf:65` · B `ldhtf_ssl:31` · ldhtf:65 cross 第 1 位（0.8440）、ldhtf_ssl:31 cross 第 1 位（0.8440） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定被派遣劳动者解除劳动合同及用工单位退回、派遣单位解除的情形；B条规定劳务派遣中解除或终止劳动合同的经济补偿适用劳动合同法第四十六条、第四十七条。两者主题相关但规范内容不同，B未细化A的解除条件或程序，A也未规定违反B的责任，不存在替代、细化或罚则关系。
- A `ldhtf:92` · B `ldhtf_ssl:31` · ldhtf:92 cross 第 3 位（0.7758）、ldhtf:92 liability 第 5 位（0.7758） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（第九十二条）规定违反劳务派遣规定的行政责任及连带赔偿责任，B条（实施条例第三十一条）规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同时经济补偿的适用依据。二者主题不同，B条并非对A条行为规范的罚则，A条也未细化B条的经济补偿规则，且无显式引用或替代关系。
- A `ldhtf_ssl:31` · B `ldf:28` · ldhtf_ssl:31 cross 第 2 位（0.8399） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对劳务派遣单位或被派遣劳动者依法解除、终止劳动合同的经济补偿，指引适用劳动合同法第四十六条、第四十七条；B条针对用人单位依据劳动法第二十四、二十六、二十七条解除劳动合同应给予经济补偿。两者适用主体和情形不同，A未明确指向B条，也不存在替代或罚则关系，无法确立连边。
- A `ldhtf_ssl:31` · B `ldhtf:87` · ldhtf_ssl:31 cross 第 3 位（0.8245） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳务派遣单位或被派遣劳动者依法解除、终止劳动合同时的经济补偿依照劳动合同法第四十六条、第四十七条执行，属于经济补偿适用指引；B条规定用人单位违法解除或终止劳动合同的赔偿金责任，二者规范对象与法律后果不同，A未细化B的赔偿金规则，B亦非针对A所设经济补偿义务的罚则，无法确立所列关系。
- A `ldhtf_ssl:31` · B `ldhtf:48` · ldhtf_ssl:31 cross 第 4 位（0.8106） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳务派遣中依法解除、终止劳动合同的经济补偿适用劳动合同法第四十六条、第四十七条，属于经济补偿计算与适用规则；B条规定用人单位违法解除或终止劳动合同时的继续履行责任及第八十七条赔偿金，属于违法解除的法律后果。二者主题不同，A未细化B的违法解除赔偿规则，B也不是对A经济补偿义务的罚则，且无显式引用或冲突，无法确立所列关系。
- A `ldhtf_ssl:31` · B `jieshi1:41` · ldhtf_ssl:31 cross 第 5 位（0.8075） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳务派遣中依法解除或终止劳动合同的经济补偿适用劳动合同法第46、47条；B条规定劳动合同无效时劳动者已付出劳动应支付劳动报酬和经济补偿，并规定用人单位原因致合同无效的赔偿责任。两者主题不同（劳务派遣经济补偿 vs 无效劳动合同后果），无显式引用、无冲突，也不构成程序或要件的细化，亦非对同一行为规范的罚则，故无法确立连边。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:31` · ldhtf_ssl:35 liability 第 2 位（0.7972） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，B条规定劳务派遣单位或被派遣劳动者解除、终止劳动合同时经济补偿的适用依据。二者主题不同，A并非针对违反B所定义务的罚则，B也未细化A的处罚要件，且无显式引用或替代关系。

## 《劳动合同法实施条例》第三十五条 · `ldhtf_ssl:35`

入样依据：原 40 条抽样、C10。

### 原文

> 第三十五条 用工单位违反劳动合同法和本条例有关劳务派遣规定的，由劳动行政部门和其他有关主管部门责令改正；情节严重的，以每位被派遣劳动者1000元以上5000元以下的标准处以罚款；给被派遣劳动者造成损害的，劳务派遣单位和用工单位承担连带赔偿责任。

### 节点与边

- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:63` · `{"source_article": "ldhtf_ssl:35", "reason": "实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:66` · `{"source_article": "ldhtf_ssl:35", "reason": "B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:65` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。", "confidence": 0.78}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:62` · `{"source_article": "ldhtf_ssl:35", "reason": "A条规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，B条明确用工单位在劳务派遣中的具体义务（劳动保护、告知、支付加班费等）及禁止再派遣，A的罚则指向B所设定的行为规范。", "confidence": 0.9}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf:59` · `{"source_article": "ldhtf_ssl:35", "reason": "A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的，由劳动行政部门责令改正、罚款，并承担连带赔偿责任；B条（劳动合同法第59条）规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定等义务，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣义务，方向为罚则→行为规范。", "confidence": 0.82}`
- `SANCTIONS` `ldhtf_ssl:35` → `ldhtf_ssl:32` · `{"source_article": "ldhtf_ssl:35", "reason": "A条规定用工单位违反劳务派遣规定（包括违法解除或终止被派遣劳动者劳动合同）的行政责任（责令改正、罚款）及连带赔偿责任，属于对违反B条所涉违法解除/终止行为规范的法律责任追究，罚则指向行为规范。", "confidence": 0.72}`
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

- A `ldhtf:63` · B `ldhtf_ssl:35` · ldhtf:63 cross 第 2 位（0.7465） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。实施条例第三十五条对用工单位违反劳务派遣规定（包括第六十三条同工同酬义务）设定责令改正、罚款及连带赔偿责任，属于对行为规范的法律责任规定。
- A `ldhtf:66` · B `ldhtf_ssl:35` · ldhtf:66 cross 第 2 位（0.7294） · `SANCTIONS` `B->A` · 置信度 0.9 · `accepted`。B条（实施条例第35条）明确规定用工单位违反劳动合同法有关劳务派遣规定（包括A条关于劳务派遣只能在临时性、辅助性、替代性岗位实施及控制派遣用工数量的义务）的法律责任，即责令改正、罚款及连带赔偿责任，属于罚则指向行为规范。
- A `ldhtf:92` · B `ldhtf_ssl:35` · ldhtf:92 cross 第 1 位（0.8893）、ldhtf:92 liability 第 1 位（0.8893）、ldhtf_ssl:35 cross 第 1 位（0.8893）、ldhtf_ssl:35 liability 第 1 位（0.8893） · `NONE` `A->B` · 置信度 0.85 · `model_none`。A第2款与B第1款均规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，但二者为不同法规对同一事项的平行罚则规定，B未细化A的程序或要件，A亦非针对B行为规范的罚则（B本身即为罚则），且无显式引用或替代关系，无法确立SUPERSEDES、ELABORATES或SANCTIONS连边。
- A `ldhtf_ssl:35` · B `ldhtf:65` · ldhtf_ssl:35 cross 第 2 位（0.7882）、ldhtf_ssl:35 liability 第 3 位（0.7882） · `SANCTIONS` `A->B` · 置信度 0.78 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的法律责任，包括责令改正、罚款及连带赔偿责任；B条（劳动合同法第65条）规定劳务派遣中退回和解除劳动合同的规则，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣规定的行为，构成罚则对行为规范的制裁关系。
- A `ldhtf_ssl:35` · B `ldhtf:62` · ldhtf_ssl:35 cross 第 3 位（0.7833）、ldhtf_ssl:35 liability 第 5 位（0.7833） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条规定用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）及连带赔偿责任，B条明确用工单位在劳务派遣中的具体义务（劳动保护、告知、支付加班费等）及禁止再派遣，A的罚则指向B所设定的行为规范。
- A `ldhtf_ssl:35` · B `ldhtf:59` · ldhtf_ssl:35 cross 第 4 位（0.7738）、ldhtf_ssl:35 liability 第 6 位（0.7738） · `SANCTIONS` `A->B` · 置信度 0.82 · `accepted`。A条（实施条例第35条）规定用工单位违反劳动合同法及本条例有关劳务派遣规定的，由劳动行政部门责令改正、罚款，并承担连带赔偿责任；B条（劳动合同法第59条）规定劳务派遣单位与用工单位订立劳务派遣协议及派遣期限确定等义务，属于劳务派遣规定中的行为规范。A条罚则指向违反包括B条在内的劳务派遣义务，方向为罚则→行为规范。
- A `ldhtf_ssl:35` · B `ldf:95` · ldhtf_ssl:35 cross 第 5 位（0.7717）、ldhtf_ssl:35 liability 第 7 位（0.7717） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用工单位违反劳务派遣规定的行政责任与连带赔偿责任，B条针对用人单位违反女职工和未成年工保护规定的行政责任与赔偿责任，二者规范的行为主体与义务领域不同，不存在同一行为规范的罚则指向关系，也无替代或细化关系。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:31` · ldhtf_ssl:35 liability 第 2 位（0.7972） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用工单位违反劳务派遣规定的行政责任及连带赔偿责任，B条规定劳务派遣单位或被派遣劳动者解除、终止劳动合同时经济补偿的适用依据。二者主题不同，A并非针对违反B所定义务的罚则，B也未细化A的处罚要件，且无显式引用或替代关系。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:32` · ldhtf_ssl:35 liability 第 4 位（0.7877） · `SANCTIONS` `A->B` · 置信度 0.72 · `accepted`。A条规定用工单位违反劳务派遣规定（包括违法解除或终止被派遣劳动者劳动合同）的行政责任（责令改正、罚款）及连带赔偿责任，属于对违反B条所涉违法解除/终止行为规范的法律责任追究，罚则指向行为规范。
- A `ldhtf_ssl:35` · B `ldhtf_ssl:33` · ldhtf_ssl:35 liability 第 8 位（0.7706） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用工单位违反劳务派遣规定的罚则，B条针对用人单位违反建立职工名册规定的罚则，二者规范对象与义务内容不同，不存在替代、细化或罚则指向同一行为规范的关系。

## 《劳动合同法实施条例》第三十八条 · `ldhtf_ssl:38`

入样依据：原 40 条抽样。

### 原文

> 第三十八条 本条例自公布之日起施行。

### 节点与边

- 无新增关联。

### 法条对候选判定

- A `ldhtf_ssl:38` · B `ldhtf:98` · ldhtf_ssl:38 cross 第 1 位（0.8207） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例和本法自何时施行，属于平行重复的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `ldf:107` · ldhtf_ssl:38 cross 第 2 位（0.7168） · `NONE` `A->B` · 置信度 0.98 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例自公布之日起施行和本法自1995年1月1日起施行，属于不同法规的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `shbxf:98` · ldhtf_ssl:38 cross 第 3 位（0.6972） · `NONE` `A->B` · 置信度 0.98 · `model_none`。两条均为各自法规的施行日期条款，分别规定本条例自公布之日起施行和本法自2011年7月1日起施行，属于不同法规的生效时间规定，不存在替代、细化或罚则关系。
- A `ldhtf_ssl:38` · B `ldhtf:97` · ldhtf_ssl:38 cross 第 4 位（0.6970） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定条例自公布之日起施行，属于生效时间条款；B条规定劳动合同法施行前后劳动合同履行、书面合同订立及经济补偿年限的过渡规则。两者主题不同，A未细化或替代B的任何具体规定，也不构成对B行为规范的罚则，无法确立连边。
- A `ldhtf_ssl:38` · B `ldf:28` · ldhtf_ssl:38 cross 第 5 位（0.6960） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条仅规定条例施行日期，属于附则生效条款；B条规定用人单位依据特定解除情形应给予经济补偿。两者主题不同，A未对B的行为规范设定罚则或赔偿，也未细化B的程序或要件，且不存在同一事项的新旧法替代关系。

## 《劳动争议调解仲裁法》第一条 · `ldzytjzcf:1`

入样依据：原 40 条抽样。

### 原文

> 第一条 为了公正及时解决劳动争议，保护当事人合法权益，促进劳动关系和谐稳定，制定本法。

### 节点与边

- `ABOUT` `ldzytjzcf:1` → `Concept:解决劳动争议` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「解决劳动争议」
  - 节点 `{"label": "Concept", "name": "解决劳动争议", "aliases": []}`
- `ABOUT` `ldzytjzcf:1` → `Concept:劳动争议当事人合法权益` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「保护当事人合法权益」
  - 节点 `{"label": "Concept", "name": "劳动争议当事人合法权益", "aliases": []}`
- `ABOUT` `ldzytjzcf:1` → `Concept:劳动关系和谐稳定` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「促进劳动关系和谐稳定」
  - 节点 `{"label": "Concept", "name": "劳动关系和谐稳定", "aliases": []}`

### 法条对候选判定

- A `ldf:78` · B `ldzytjzcf:1` · ldf:78 cross 第 3 位（0.7913）、ldzytjzcf:1 cross 第 3 位（0.7913） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条确立解决劳动争议应遵循合法、公正、及时处理原则并依法维护当事人合法权益；B条是立法目的条款，说明制定该法的宗旨。二者主题相近但均为原则性/目的性宣示，B未对A增添具体程序、要件或标准，A也未规定违反B的法律责任，不构成替代、细化或罚则关系。
- A `ldzytjzcf:1` · B `ldhtf:1` · ldzytjzcf:1 cross 第 1 位（0.8549） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法律的立法目的条款，主题相似但属于平行重复的宗旨宣示，不存在程序、要件或标准的细化，也无替代或罚则关系。
- A `ldzytjzcf:1` · B `ldf:1` · ldzytjzcf:1 cross 第 2 位（0.8426） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为立法目的条款，主题相似但无显式引用、无程序或要件细化，也不存在冲突或替代关系，无法确立任一关系。
- A `ldzytjzcf:1` · B `ldf:77` · ldzytjzcf:1 cross 第 4 位（0.7513） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条是《劳动争议调解仲裁法》的立法目的宣示，B条规定劳动争议的解决途径及调解原则适用，二者主题相关但无显式引用、无程序或要件的细化关系，也不存在替代或罚则关系，无法确立连边。
- A `ldzytjzcf:1` · B `ldhtf_ssl:1` · ldzytjzcf:1 cross 第 5 位（0.7430） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为各自法律的立法目的条款，A 规定劳动争议调解仲裁法的宗旨，B 规定实施条例为贯彻劳动合同法而制定；二者主题不同、无显式引用、无程序或要件细化关系，也不存在替代或罚则关系。

## 《劳动争议调解仲裁法》第十一条 · `ldzytjzcf:11`

入样依据：原 40 条抽样。

### 原文

> 第十一条 劳动争议调解组织的调解员应当由公道正派、联系群众、热心调解工作，并具有一定法律知识、政策水平和文化水平的成年公民担任。

### 节点与边

- `ABOUT` `ldzytjzcf:11` → `Concept:劳动争议调解组织调解员` · `{"source_article": "ldzytjzcf:11", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议调解组织的调解员」
  - 节点 `{"label": "Concept", "name": "劳动争议调解组织调解员", "aliases": []}`

### 法条对候选判定

- A `ldzytjzcf:11` · B `ldf:80` · ldzytjzcf:11 cross 第 1 位（0.7844） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定调解员的任职资格条件，B条规定劳动争议调解委员会的设立与组成及调解协议履行，二者主题不同且无引用或冲突，A并非对B的细化或替代，也不构成对B行为规范的罚则。
- A `ldzytjzcf:11` · B `ldf:81` · ldzytjzcf:11 cross 第 2 位（0.7467） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职条件，B条规定劳动争议仲裁委员会的组成及主任人选，二者分别规范不同机构的不同事项，不存在替代、细化或罚则关系。
- A `ldzytjzcf:11` · B `jieshi1:51` · ldzytjzcf:11 cross 第 3 位（0.7462） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职资格条件；B条规定当事人在调解仲裁法第十条规定的调解组织主持下达成的调解协议的效力及特定情形下的受理规则。两者主题不同，B未细化或执行A的调解员资格要求，A也非B所违反的行为规范，不存在替代、细化或罚则关系。
- A `ldzytjzcf:11` · B `ldf:79` · ldzytjzcf:11 cross 第 4 位（0.7358） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织调解员的任职资格条件，B条规定劳动争议发生后当事人可申请调解、仲裁及诉讼的程序路径。两条虽同属劳动争议处理领域，但A条并未细化或执行B条的程序规定，B条也未规定违反A条任职资格的法律责任，二者主题相关但无显式引用、无程序细化关系、无罚则指向，不构成SUPERSEDES、ELABORATES或SANCTIONS。
- A `ldzytjzcf:11` · B `ldf:77` · ldzytjzcf:11 cross 第 5 位（0.7274） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议调解组织中调解员的任职资格条件，B条规定劳动争议的解决途径及调解原则的适用范围。两条主题不同，A未细化B的调解程序或要件，B也未规定违反A任职资格的法律责任，且无显式引用或冲突，无法确立所给三种关系。

## 《劳动争议调解仲裁法》第十六条 · `ldzytjzcf:16`

入样依据：C12。

### 原文

> 第十六条 因支付拖欠劳动报酬、工伤医疗费、经济补偿或者赔偿金事项达成调解协议，用人单位在协议约定期限内不履行的，劳动者可以持调解协议书依法向人民法院申请支付令。人民法院应当依法发出支付令。

### 节点与边

- `NEXT_STEP` `Procedure:调解` → `Procedure:支付令` · `{"condition": "就欠薪、工伤医疗费、经济补偿或赔偿金达成调解协议后不履行", "source_article": "ldzytjzcf:16", "source_articles": ["ldzytjzcf:16"], "paragraph": 1, "item": null}`
  - 证据「因支付拖欠劳动报酬、工伤医疗费、经济补偿或者赔偿金事项达成调解协议，用人单位在协议约定期限内不履行的，劳动者可以持调解协议书依法向人民法院申请支付令。人民法院应当依法发出支付令。」
  - 节点 `{"label": "Procedure", "name": "调解", "aliases": ["调解协议", "调解组织调解"]}`
  - 节点 `{"label": "Procedure", "name": "支付令", "aliases": ["申请支付令"]}`
- `ELABORATES` `ldzytjzcf:16` → `ldhtf:30` · `{"source_article": "ldzytjzcf:16", "reason": "B条针对因支付拖欠劳动报酬等事项达成调解协议后用人单位不履行的情况，具体规定了劳动者可持调解协议书申请支付令的程序，细化了A条第2款关于拖欠劳动报酬可申请支付令的一般性规定，增添了调解协议这一具体适用情形和程序要件，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `jieshi1:51` → `ldzytjzcf:16` · `{"source_article": "jieshi1:51", "reason": "B条针对调解组织主持下达成的调解协议，细化了协议效力及不履行时劳动者可直接起诉的救济路径，为A条申请支付令的调解协议事项增添了程序性具体内容，二者不冲突且无显式引用。", "confidence": 0.72}`
- `APPLIES_WHEN` `ldzytjzcf:16` → `Situation:用人单位达成调解协议后不履行` · `{"source_article": "ldzytjzcf:16", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位在协议约定期限内不履行的」
  - 节点 `{"label": "Situation", "name": "用人单位达成调解协议后不履行", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `ldzytjzcf:16` → `Consequence:人民法院依法发出支付令` · `{"source_article": "ldzytjzcf:16", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应当依法发出支付令」
  - 节点 `{"label": "Consequence", "name": "人民法院依法发出支付令", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `ldzytjzcf:16` → `Procedure:支付令` · `{"source_article": "ldzytjzcf:16", "paragraph": 1, "item": null}`
  - 证据「向人民法院申请支付令」
  - 节点 `{"label": "Procedure", "name": "支付令", "aliases": ["申请支付令"]}`

### 法条对候选判定

- A `ldhtf:30` · B `ldzytjzcf:16` · ldhtf:30 cross 第 2 位（0.8459）、ldzytjzcf:16 cross 第 1 位（0.8459） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对因支付拖欠劳动报酬等事项达成调解协议后用人单位不履行的情况，具体规定了劳动者可持调解协议书申请支付令的程序，细化了A条第2款关于拖欠劳动报酬可申请支付令的一般性规定，增添了调解协议这一具体适用情形和程序要件，且两条不冲突。
- A `ldzytjzcf:16` · B `jieshi1:51` · ldzytjzcf:16 cross 第 2 位（0.7844） · `ELABORATES` `B->A` · 置信度 0.72 · `accepted`。B条针对调解组织主持下达成的调解协议，细化了协议效力及不履行时劳动者可直接起诉的救济路径，为A条申请支付令的调解协议事项增添了程序性具体内容，二者不冲突且无显式引用。
- A `ldzytjzcf:16` · B `jieshi1:10` · ldzytjzcf:16 cross 第 3 位（0.7686） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定调解协议不履行时可申请支付令；B条规定对仲裁预先支付裁决不服起诉不予受理及不履行裁决可申请强制执行。两者分别针对调解协议与仲裁裁决的不同救济路径，主题相关但无显式引用、无冲突，B未细化A的程序要件，A也未规定违反B的法律责任，不构成替代、细化或罚则关系。
- A `ldzytjzcf:16` · B `ldf:83` · ldzytjzcf:16 cross 第 4 位（0.7595） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定调解协议不履行时可申请支付令，B条规定对仲裁裁决不服可起诉及申请强制执行，二者针对不同程序事项，无替代、细化或罚则关系。
- A `ldzytjzcf:16` · B `jieshi1:15` · ldzytjzcf:16 cross 第 5 位（0.7585）、jieshi1:15 cross 第 3 位（0.7585） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定调解协议不履行时可申请支付令，B条规定凭工资欠条可直接按普通民事纠纷起诉，二者分别针对调解协议与欠条两种不同情形提供救济途径，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:16", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "支付令", "role": "main", "paragraph": 1, "item": null, "evidence": "向人民法院申请支付令"}}`
- `{"article": "ldzytjzcf:16", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "调解协议", "role": "main", "paragraph": 1, "item": null, "evidence": "达成调解协议"}}`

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

- A `ldzytjzcf:18` · B `ldf:81` · ldzytjzcf:18 cross 第 1 位（0.7919） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，B条规定劳动争议仲裁委员会的组成和主任人选，二者主题不同且无引用或冲突，不能确立替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:80` · ldzytjzcf:18 cross 第 2 位（0.7741） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则并指导仲裁工作，B条规定用人单位内劳动争议调解委员会的设立、组成及调解协议履行，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:79` · ldzytjzcf:18 cross 第 3 位（0.7737） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，B条规定劳动争议的调解、仲裁与诉讼程序，二者主题不同且无引用或冲突，A未细化B的程序要件，不构成ELABORATES；亦无替代或罚则关系。
- A `ldzytjzcf:18` · B `ldf:82` · ldzytjzcf:18 cross 第 4 位（0.7548） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则和进行工作指导，B条规定当事人申请仲裁的六十日期限及裁决期限，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldzytjzcf:18` · B `ldf:78` · ldzytjzcf:18 cross 第 5 位（0.7488） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动行政部门制定仲裁规则及进行工作指导，属于仲裁组织管理事项；B条确立解决劳动争议应遵循合法、公正、及时处理的原则。两者主题不同，A未细化B的程序或要件，B也非A的行为规范，不存在替代、细化或罚则关系。

## 《劳动争议调解仲裁法》第二十七条 · `ldzytjzcf:27`

入样依据：C19。

### 原文

> 第二十七条 劳动争议申请仲裁的时效期间为一年。仲裁时效期间从当事人知道或者应当知道其权利被侵害之日起计算。
> 前款规定的仲裁时效，因当事人一方向对方当事人主张权利，或者向有关部门请求权利救济，或者对方当事人同意履行义务而中断。从中断时起，仲裁时效期间重新计算。
> 因不可抗力或者有其他正当理由，当事人不能在本条第一款规定的仲裁时效期间申请仲裁的，仲裁时效中止。从中止时效的原因消除之日起，仲裁时效期间继续计算。
> 劳动关系存续期间因拖欠劳动报酬发生争议的，劳动者申请仲裁不受本条第一款规定的仲裁时效期间的限制；但是，劳动关系终止的，应当自劳动关系终止之日起一年内提出。

### 节点与边

- `SUPERSEDES` `ldzytjzcf:27` → `ldf:82` · `{"source_article": "ldzytjzcf:27", "reason": "《劳动争议调解仲裁法》第二十七条第一款将劳动争议申请仲裁的时效期间规定为一年，并自当事人知道或应当知道权利被侵害之日起计算，与《劳动法》第八十二条第一款规定的自劳动争议发生之日起六十日内提出申请不一致；新法未明文废止旧法，但在仲裁申请时效事项上优先适用一年时效，替代原六十日申请期限，旧条在时效范围外（如裁决作出期限等）仍可适用。", "confidence": 0.95, "scope": "劳动争议申请仲裁的时效期间及起算规则（原六十日申请期限）"}`
- `ELABORATES` `jieshi2:20` → `ldzytjzcf:27` · `{"source_article": "jieshi2:20", "reason": "《劳动争议解释（二）》第二十条细化了仲裁时效抗辩在仲裁、一审、二审及再审程序中的提出规则和后果，为《劳动争议调解仲裁法》第二十七条确立的仲裁时效制度增添了程序性要件，属于对基础时效条文的细化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `ldzytjzcf:27` → `Concept:仲裁时效` · `{"source_article": "ldzytjzcf:27", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「劳动争议申请仲裁的时效期间为一年」
  - 节点 `{"label": "Concept", "name": "仲裁时效", "aliases": []}`
- `ABOUT` `ldzytjzcf:27` → `Concept:仲裁时效中断` · `{"source_article": "ldzytjzcf:27", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「仲裁时效，因当事人一方向对方当事人主张权利，或者向有关部门请求权利救济，或者对方当事人同意履行义务而中断」
  - 节点 `{"label": "Concept", "name": "仲裁时效中断", "aliases": []}`
- `ABOUT` `ldzytjzcf:27` → `Concept:仲裁时效中止` · `{"source_article": "ldzytjzcf:27", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「因不可抗力或者有其他正当理由，当事人不能在本条第一款规定的仲裁时效期间申请仲裁的，仲裁时效中止」
  - 节点 `{"label": "Concept", "name": "仲裁时效中止", "aliases": []}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:当事人知道或应当知道权利被侵害` · `{"source_article": "ldzytjzcf:27", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「从当事人知道或者应当知道其权利被侵害之日起计算」
  - 节点 `{"label": "Situation", "name": "当事人知道或应当知道权利被侵害", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:当事人一方向对方当事人主张权利` · `{"source_article": "ldzytjzcf:27", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「因当事人一方向对方当事人主张权利」
  - 节点 `{"label": "Situation", "name": "当事人一方向对方当事人主张权利", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:当事人向有关部门请求权利救济` · `{"source_article": "ldzytjzcf:27", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「向有关部门请求权利救济」
  - 节点 `{"label": "Situation", "name": "当事人向有关部门请求权利救济", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:对方当事人同意履行义务` · `{"source_article": "ldzytjzcf:27", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「对方当事人同意履行义务」
  - 节点 `{"label": "Situation", "name": "对方当事人同意履行义务", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:因不可抗力不能申请仲裁` · `{"source_article": "ldzytjzcf:27", "paragraph": 3, "item": null, "actors": ["劳动者"]}`
  - 证据「因不可抗力或者有其他正当理由，当事人不能在本条第一款规定的仲裁时效期间申请仲裁的」
  - 节点 `{"label": "Situation", "name": "因不可抗力不能申请仲裁", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:27` → `Situation:劳动关系存续期间因拖欠劳动报酬发生争议` · `{"source_article": "ldzytjzcf:27", "paragraph": 4, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动关系存续期间因拖欠劳动报酬发生争议的」
  - 节点 `{"label": "Situation", "name": "劳动关系存续期间因拖欠劳动报酬发生争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldzytjzcf:27` → `Consequence:仲裁时效期间重新计算` · `{"source_article": "ldzytjzcf:27", "paragraph": 2, "item": null, "bearers": ["仲裁机构"], "polarity": "positive"}`
  - 证据「从中断时起，仲裁时效期间重新计算」
  - 节点 `{"label": "Consequence", "name": "仲裁时效期间重新计算", "aliases": [], "bearers": ["仲裁机构"]}`
- `PROVIDES` `ldzytjzcf:27` → `Consequence:仲裁时效期间继续计算` · `{"source_article": "ldzytjzcf:27", "paragraph": 3, "item": null, "bearers": ["仲裁机构"], "polarity": "positive"}`
  - 证据「从中止时效的原因消除之日起，仲裁时效期间继续计算」
  - 节点 `{"label": "Consequence", "name": "仲裁时效期间继续计算", "aliases": [], "bearers": ["仲裁机构"]}`
- `PROVIDES` `ldzytjzcf:27` → `Consequence:劳动者申请仲裁不受仲裁时效期间限制` · `{"source_article": "ldzytjzcf:27", "paragraph": 4, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「劳动者申请仲裁不受本条第一款规定的仲裁时效期间的限制」
  - 节点 `{"label": "Consequence", "name": "劳动者申请仲裁不受仲裁时效期间限制", "aliases": [], "bearers": ["劳动者"]}`
- `GOVERNS` `ldzytjzcf:27` → `Procedure:劳动仲裁` · `{"source_article": "ldzytjzcf:27", "paragraph": 1, "item": null}`
  - 证据「劳动争议申请仲裁的时效期间为一年」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`

### 法条对候选判定

- A `ldzytjzcf:27` · B `ldf:82` · ldzytjzcf:27 cross 第 1 位（0.8375） · `SUPERSEDES` `A->B` · 置信度 0.95 · `accepted`。《劳动争议调解仲裁法》第二十七条第一款将劳动争议申请仲裁的时效期间规定为一年，并自当事人知道或应当知道权利被侵害之日起计算，与《劳动法》第八十二条第一款规定的自劳动争议发生之日起六十日内提出申请不一致；新法未明文废止旧法，但在仲裁申请时效事项上优先适用一年时效，替代原六十日申请期限，旧条在时效范围外（如裁决作出期限等）仍可适用。 范围：劳动争议申请仲裁的时效期间及起算规则（原六十日申请期限）
- A `ldzytjzcf:27` · B `ldf:83` · ldzytjzcf:27 cross 第 2 位（0.8103） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定仲裁时效（一年、中断、中止、拖欠劳动报酬特殊时效），B条规定对仲裁裁决不服的起诉期限及强制执行，二者规范对象不同，无替代、细化或罚则关系。
- A `ldzytjzcf:27` · B `jieshi2:20` · ldzytjzcf:27 cross 第 3 位（0.8056）、jieshi2:20 cross 第 1 位（0.8056） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动争议解释（二）》第二十条细化了仲裁时效抗辩在仲裁、一审、二审及再审程序中的提出规则和后果，为《劳动争议调解仲裁法》第二十七条确立的仲裁时效制度增添了程序性要件，属于对基础时效条文的细化执行，二者不冲突。
- A `ldzytjzcf:27` · B `jieshi1:12` · ldzytjzcf:27 cross 第 4 位（0.8016） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定仲裁时效的计算、中断、中止及拖欠劳动报酬的特殊时效；B条规定仲裁机构逾期未受理或未裁决时当事人可直接起诉及除外事由、起诉凭证。二者主题不同，B未细化A的时效规则，A也未规定B的程序后果，不存在替代或罚则关系。
- A `ldzytjzcf:27` · B `jieshi1:24` · ldzytjzcf:27 cross 第 5 位（0.7833） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动争议仲裁时效的计算、中断、中止及拖欠劳动报酬的特殊时效；B条规定法院对生效仲裁裁决书、调解书裁定不予执行的情形及后续起诉程序。两者主题不同，无显式引用，且不存在细化、替代或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:27", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动者自劳动关系终止之日起一年内提出仲裁申请", "bearers": ["劳动者"], "paragraph": 4, "item": null, "evidence": "应当自劳动关系终止之日起一年内提出", "polarity": "positive"}}`

## 《劳动争议调解仲裁法》第四十七条 · `ldzytjzcf:47`

入样依据：C20。

### 原文

> 第四十七条 下列劳动争议，除本法另有规定的外，仲裁裁决为终局裁决，裁决书自作出之日起发生法律效力：
> （一）追索劳动报酬、工伤医疗费、经济补偿或者赔偿金，不超过当地月最低工资标准十二个月金额的争议；
> （二）因执行国家的劳动标准在工作时间、休息休假、社会保险等方面发生的争议。

### 节点与边

- `NEXT_STEP` `Procedure:劳动仲裁` → `Procedure:终局裁决` · `{"condition": "追索劳动报酬、工伤医疗费、经济补偿或赔偿金不超过当地月最低工资标准十二个月金额；或因执行国家劳动标准在工作时间、休息休假、社会保险等方面发生的争议", "source_article": "ldzytjzcf:47", "source_articles": ["ldzytjzcf:47"], "paragraph": 1, "item": null}`
  - 证据「下列劳动争议，除本法另有规定的外，仲裁裁决为终局裁决，裁决书自作出之日起发生法律效力： ⏎ （一）追索劳动报酬、工伤医疗费、经济补偿或者赔偿金，不超过当地月最低工资标准十二个月金额的争议； ⏎ （二）因执行国家的劳动标准在工作时间、休息休假、社会保险等方面发生的争议。」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": ["一裁终局"]}`
- `NEXT_STEP` `Procedure:终局裁决` → `Procedure:强制执行` · `{"condition": "裁决作出即生效，用人单位不履行；用人单位申请撤裁的中止执行", "source_article": "jieshi1:25", "source_articles": ["ldzytjzcf:47", "jieshi1:25"], "paragraph": 1, "item": null}`
  - 证据「劳动争议仲裁机构作出终局裁决，劳动者向人民法院申请执行，用人单位向劳动争议仲裁机构所在地的中级人民法院申请撤销的，人民法院应当裁定中止执行。」
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": ["一裁终局"]}`
  - 节点 `{"label": "Procedure", "name": "强制执行", "aliases": ["先予执行", "申请执行"]}`
- `ABOUT` `ldzytjzcf:47` → `Concept:经济补偿` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:劳动者追索劳动报酬争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「追索劳动报酬」
  - 节点 `{"label": "Situation", "name": "劳动者追索劳动报酬争议", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:劳动者追索工伤医疗费争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「工伤医疗费」
  - 节点 `{"label": "Situation", "name": "劳动者追索工伤医疗费争议", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:劳动者追索经济补偿争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「经济补偿」
  - 节点 `{"label": "Situation", "name": "劳动者追索经济补偿争议", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:劳动者追索赔偿金争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「赔偿金」
  - 节点 `{"label": "Situation", "name": "劳动者追索赔偿金争议", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:执行国家劳动标准工作时间争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「因执行国家的劳动标准在工作时间」
  - 节点 `{"label": "Situation", "name": "执行国家劳动标准工作时间争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `ldzytjzcf:47` → `Situation:执行国家劳动标准休息休假争议` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「休息休假」
  - 节点 `{"label": "Situation", "name": "执行国家劳动标准休息休假争议", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `ldzytjzcf:47` → `Consequence:仲裁裁决为终局裁决` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": null, "bearers": ["仲裁机构"], "polarity": "positive"}`
  - 证据「仲裁裁决为终局裁决」
  - 节点 `{"label": "Consequence", "name": "仲裁裁决为终局裁决", "aliases": [], "bearers": ["仲裁机构"]}`
- `PROVIDES` `ldzytjzcf:47` → `Consequence:裁决书自作出之日起发生法律效力` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": null, "bearers": ["仲裁机构"], "polarity": "positive"}`
  - 证据「裁决书自作出之日起发生法律效力」
  - 节点 `{"label": "Consequence", "name": "裁决书自作出之日起发生法律效力", "aliases": [], "bearers": ["仲裁机构"]}`
- `GOVERNS` `ldzytjzcf:47` → `Procedure:终局裁决` · `{"source_article": "ldzytjzcf:47", "paragraph": 1, "item": null}`
  - 证据「仲裁裁决为终局裁决」
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": ["一裁终局"]}`

### 法条对候选判定

- A `ldzytjzcf:47` · B `jieshi1:17` · ldzytjzcf:47 cross 第 1 位（0.8265） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定特定劳动争议的终局裁决范围，B条规定多个劳动者仲裁裁决后部分起诉时裁决效力的分别认定，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `ldzytjzcf:47` · B `ldf:82` · ldzytjzcf:47 cross 第 2 位（0.8055） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定特定劳动争议的终局裁决制度，B条规定仲裁申请时效及裁决期限，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `ldzytjzcf:47` · B `jieshi1:1` · ldzytjzcf:47 cross 第 3 位（0.8044） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定特定劳动争议的仲裁裁决为终局裁决及其适用范围；B条规定人民法院应予受理的劳动争议纠纷类型。二者分别涉及仲裁终局性与诉讼受理范围，主题不同且无显式引用或冲突，B未细化A的终局裁决要件，A也未规定违反B的法律责任，无法确立所给三种关系。
- A `ldzytjzcf:47` · B `ldf:83` · ldzytjzcf:47 cross 第 4 位（0.8023） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定特定劳动争议的仲裁裁决为终局裁决，B条规定当事人对仲裁裁决不服可起诉及申请强制执行。两者主题相关但规范内容不同：A条未明确排除B条的起诉权，B条也未规定终局裁决的例外，二者不构成同一事项上新旧法不一致的替代关系，也无程序细化或罚则指向关系。
- A `ldzytjzcf:47` · B `jieshi1:16` · ldzytjzcf:47 cross 第 5 位（0.7943） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定终局裁决的适用范围及效力，B条规定当事人对部分裁决事项不服起诉时仲裁裁决整体不生效。两者主题相关但规范对象不同：A界定哪些裁决为终局裁决，B处理起诉后裁决效力问题，无显式引用且不冲突，B并非对A的程序细化或执行，也不构成替代或罚则。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:47", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "终局裁决", "role": "define", "paragraph": 1, "item": null, "evidence": "仲裁裁决为终局裁决"}}`
- `{"article": "ldzytjzcf:47", "bucket": "concepts", "reason": "generic_or_numeric_name", "term": {"name": "劳动报酬", "role": "main", "paragraph": 1, "item": 1, "evidence": "追索劳动报酬"}}`
- `{"article": "ldzytjzcf:47", "bucket": "situations", "reason": "article_limit", "term": {"name": "执行国家劳动标准社会保险争议", "actors": ["劳动者", "用人单位"], "paragraph": 1, "item": 2, "evidence": "社会保险等方面发生的争议"}}`

## 《劳动争议调解仲裁法》第四十八条 · `ldzytjzcf:48`

入样依据：C20。

### 原文

> 第四十八条 劳动者对本法第四十七条规定的仲裁裁决不服的，可以自收到仲裁裁决书之日起十五日内向人民法院提起诉讼。

### 节点与边

- `NEXT_STEP` `Procedure:终局裁决` → `Procedure:诉讼` · `{"condition": "劳动者不服", "source_article": "ldzytjzcf:48", "source_articles": ["ldzytjzcf:48"], "paragraph": 1, "item": null}`
  - 证据「劳动者对本法第四十七条规定的仲裁裁决不服的，可以自收到仲裁裁决书之日起十五日内向人民法院提起诉讼。」
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": ["一裁终局"]}`
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `APPLIES_WHEN` `ldzytjzcf:48` → `Situation:劳动者不服终局裁决` · `{"source_article": "ldzytjzcf:48", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者对本法第四十七条规定的仲裁裁决不服的」
  - 节点 `{"label": "Situation", "name": "劳动者不服终局裁决", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `ldzytjzcf:48` → `Consequence:劳动者向人民法院提起诉讼` · `{"source_article": "ldzytjzcf:48", "paragraph": 1, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「可以自收到仲裁裁决书之日起十五日内向人民法院提起诉讼」
  - 节点 `{"label": "Consequence", "name": "劳动者向人民法院提起诉讼", "aliases": [], "bearers": ["劳动者"]}`
- `GOVERNS` `ldzytjzcf:48` → `Procedure:诉讼` · `{"source_article": "ldzytjzcf:48", "paragraph": 1, "item": null}`
  - 证据「向人民法院提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldzytjzcf:48` · B `ldf:83` · ldzytjzcf:48 cross 第 1 位（0.9070） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条均规定对仲裁裁决不服可在十五日内起诉，内容平行重复，A条针对第四十七条特定裁决的起诉权，B条为一般性规定，二者无显式引用、无冲突，A未增添程序或要件以细化B，也不构成替代或罚则。
- A `ldzytjzcf:48` · B `ldf:82` · ldzytjzcf:48 cross 第 2 位（0.8417） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者对第四十七条仲裁裁决不服的起诉期限，B条规定申请仲裁的六十日期限及裁决作出期限，二者规范对象不同（起诉期限 vs 仲裁申请期限），无替代、细化或罚则关系。
- A `ldzytjzcf:48` · B `jieshi1:17` · ldzytjzcf:48 cross 第 3 位（0.8075） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者对第四十七条仲裁裁决不服的起诉期限；B条规定多个劳动者仲裁裁决中部分劳动者起诉时裁决效力的分别认定及执行受理。两者主题不同，B未细化A的起诉程序，A也非B的行为规范罚则，无显式引用或冲突，不能确立连边。
- A `ldzytjzcf:48` · B `jieshi1:24` · ldzytjzcf:48 cross 第 4 位（0.7919） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动者对第四十七条仲裁裁决不服的起诉权与期限；B条规定法院对仲裁裁决书、调解书不予执行的情形及后续起诉告知。二者分别涉及裁决后的起诉与执行审查，主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `ldzytjzcf:48` · B `jieshi1:12` · ldzytjzcf:48 cross 第 5 位（0.7851） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定劳动者对第四十七条终局裁决不服的起诉权与十五日期限；B条规定仲裁机构逾期未受理或未裁决时当事人可直接起诉及例外事由和凭证要求。两者分别针对不服裁决起诉与仲裁逾期起诉两种不同情形，无显式引用，内容不冲突也不构成程序细化或替代关系。
- A `jieshi1:7` · B `ldzytjzcf:48` · jieshi1:7 cross 第 4 位（0.7667） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理仲裁机构以主体不适格为由不予受理后的法院受理与驳回起诉问题；B条规定劳动者对第四十七条仲裁裁决不服的十五日起诉期限。两者主题不同，无显式引用，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "ldzytjzcf:48", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "终局裁决", "role": "main", "paragraph": 1, "item": null, "evidence": "本法第四十七条规定的仲裁裁决"}}`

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

### 法条对候选判定

- A `ldzytjzcf:49` · B `jieshi1:24` · ldzytjzcf:49 cross 第 1 位（0.8401） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定仲裁裁决的撤销程序（向中院申请撤销），B条规定仲裁裁决的执行程序（申请执行时不予执行），二者针对不同司法程序，主题相似但无显式引用且不冲突，B并非对A的细化或执行，也不构成替代或罚则关系。
- A `ldzytjzcf:49` · B `ldf:83` · ldzytjzcf:49 cross 第 2 位（0.8316） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位对第四十七条终局裁决申请撤销的程序及撤销后起诉，B条规定当事人对仲裁裁决不服的起诉与强制执行。两者适用对象和程序不同，A未明确替代B的十五日起诉规则，也不构成对B的细化或罚则，无法确立连边。
- A `ldzytjzcf:49` · B `jieshi1:25` · ldzytjzcf:49 cross 第 3 位（0.8314） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。A条规定用人单位可申请撤销终局裁决的情形及撤销后劳动者可起诉；B条进一步细化终局裁决撤销程序与执行程序的衔接，包括申请撤销时中止执行、撤回或驳回后恢复执行、裁决被撤销后终结执行，以及驳回后不得以相同理由抗辩，属于对A条撤销制度在执行环节的程序性细化，且两条分属不同法规、无冲突。
- A `ldzytjzcf:49` · B `ldf:82` · ldzytjzcf:49 cross 第 4 位（0.8216） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定的是用人单位申请撤销仲裁裁决的情形、程序及撤销后的起诉权，B条规定的是当事人申请仲裁的六十日期限及裁决作出期限。两者主题不同，A未对B的仲裁申请时效作出替代或细化，也不构成对B行为规范的罚则，无法确立连边。
- A `ldzytjzcf:49` · B `jieshi1:18` · ldzytjzcf:49 cross 第 5 位（0.8076） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对仲裁裁决书未载明裁决类型的情形，细化了用人单位不服裁决时的处理程序：区分终局与非终局裁决，并明确终局裁决情形下应告知用人单位可依A条第四十九条向中级人民法院申请撤销。这为A条撤销申请程序增添了适用前提与衔接规则，属于程序性细化，且两条不冲突。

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

- A `ldzytjzcf:52` · B `ldhtf:96` · ldzytjzcf:52 cross 第 1 位（0.8286） · `NONE` `A->B` · 置信度 0.95 · `model_none`。两条均为事业单位聘用制工作人员劳动争议的附则性法律适用指引，内容平行且互补：A规定依照本法执行并保留特别规定优先，B规定特别规定优先、未作规定时依照本法执行。二者不存在同一事项上新旧法不一致的替代关系，也无程序、要件或标准的细化关系，更非违反行为规范的法律责任或罚则。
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
- `APPLIES_WHEN` `jieshi1:7` → `Situation:当事人不服不予受理提起诉讼` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「当事人不服依法提起诉讼」
  - 节点 `{"label": "Situation", "name": "当事人不服不予受理提起诉讼", "aliases": [], "actors": ["劳动者", "用人单位"]}`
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

## 《劳动争议解释（一）》第十三条 · `jieshi1:13`

入样依据：C12。

### 原文

> 第十三条 劳动者依据劳动合同法第三十条第二款和调解仲裁法第十六条规定向人民法院申请支付令，符合民事诉讼法第十七章督促程序规定的，人民法院应予受理。
> 依据劳动合同法第三十条第二款规定申请支付令被人民法院裁定终结督促程序后，劳动者就劳动争议事项直接提起诉讼的，人民法院应当告知其先向劳动争议仲裁机构申请仲裁。
> 依据调解仲裁法第十六条规定申请支付令被人民法院裁定终结督促程序后，劳动者依据调解协议直接提起诉讼的，人民法院应予受理。

### 节点与边

- `NEXT_STEP` `Procedure:支付令` → `Procedure:督促程序终结` · `{"condition": "人民法院裁定终结督促程序（如用人单位提出异议）", "source_article": "jieshi1:13", "source_articles": ["jieshi1:13"], "paragraph": 2, "item": null}`
  - 证据「依据劳动合同法第三十条第二款规定申请支付令被人民法院裁定终结督促程序后，劳动者就劳动争议事项直接提起诉讼的，人民法院应当告知其先向劳动争议仲裁机构申请仲裁。」
  - 节点 `{"label": "Procedure", "name": "支付令", "aliases": ["申请支付令"]}`
  - 节点 `{"label": "Procedure", "name": "督促程序终结", "aliases": ["终结督促程序"]}`
- `NEXT_STEP` `Procedure:督促程序终结` → `Procedure:劳动仲裁` · `{"condition": "直接依欠薪申请支付令被终结", "source_article": "jieshi1:13", "source_articles": ["jieshi1:13"], "paragraph": 2, "item": null}`
  - 证据「依据劳动合同法第三十条第二款规定申请支付令被人民法院裁定终结督促程序后，劳动者就劳动争议事项直接提起诉讼的，人民法院应当告知其先向劳动争议仲裁机构申请仲裁。」
  - 节点 `{"label": "Procedure", "name": "督促程序终结", "aliases": ["终结督促程序"]}`
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
- `NEXT_STEP` `Procedure:督促程序终结` → `Procedure:诉讼` · `{"condition": "依调解协议申请支付令被终结", "source_article": "jieshi1:13", "source_articles": ["jieshi1:13"], "paragraph": 3, "item": null}`
  - 证据「依据调解仲裁法第十六条规定申请支付令被人民法院裁定终结督促程序后，劳动者依据调解协议直接提起诉讼的，人民法院应予受理。」
  - 节点 `{"label": "Procedure", "name": "督促程序终结", "aliases": ["终结督促程序"]}`
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `ELABORATES` `jieshi1:13` → `ldf:77` · `{"source_article": "jieshi1:13", "reason": "A条细化了劳动争议处理中支付令程序与仲裁、诉讼的衔接规则：明确申请支付令的受理条件、督促程序终结后直接起诉须先经仲裁（劳动合同法第三十条第二款情形），以及依调解协议直接起诉的受理规则，为B条所确立的调解、仲裁、诉讼争议解决途径增添了具体程序要件和操作标准，且两条不冲突。", "confidence": 0.82}`
- `ELABORATES` `jieshi1:13` → `ldf:79` · `{"source_article": "jieshi1:13", "reason": "A条针对劳动者依据劳动合同法第三十条第二款和调解仲裁法第十六条申请支付令的程序作出具体规定，包括法院受理条件、督促程序终结后直接起诉的处理方式，细化了B条所确立的劳动争议先仲裁后诉讼的基本程序框架，属于对基础程序条文的程序性细化。", "confidence": 0.72}`
- `ABOUT` `jieshi1:13` → `Concept:督促程序` · `{"source_article": "jieshi1:13", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「民事诉讼法第十七章督促程序」
  - 节点 `{"label": "Concept", "name": "督促程序", "aliases": []}`
- `ABOUT` `jieshi1:13` → `Concept:劳动争议仲裁` · `{"source_article": "jieshi1:13", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「先向劳动争议仲裁机构申请仲裁」
  - 节点 `{"label": "Concept", "name": "劳动争议仲裁", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:13` → `Situation:劳动者依据劳动合同法第三十条第二款申请支付令` · `{"source_article": "jieshi1:13", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者依据劳动合同法第三十条第二款和调解仲裁法第十六条规定向人民法院申请支付令」
  - 节点 `{"label": "Situation", "name": "劳动者依据劳动合同法第三十条第二款申请支付令", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi1:13` → `Situation:劳动者依据调解仲裁法第十六条申请支付令` · `{"source_article": "jieshi1:13", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者依据劳动合同法第三十条第二款和调解仲裁法第十六条规定向人民法院申请支付令」
  - 节点 `{"label": "Situation", "name": "劳动者依据调解仲裁法第十六条申请支付令", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `jieshi1:13` → `Consequence:人民法院受理支付令申请` · `{"source_article": "jieshi1:13", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应予受理」
  - 节点 `{"label": "Consequence", "name": "人民法院受理支付令申请", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi1:13` → `Consequence:人民法院告知劳动者先申请仲裁` · `{"source_article": "jieshi1:13", "paragraph": 2, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应当告知其先向劳动争议仲裁机构申请仲裁」
  - 节点 `{"label": "Consequence", "name": "人民法院告知劳动者先申请仲裁", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi1:13` → `Consequence:人民法院受理劳动者依据调解协议提起的诉讼` · `{"source_article": "jieshi1:13", "paragraph": 3, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院应予受理」
  - 节点 `{"label": "Consequence", "name": "人民法院受理劳动者依据调解协议提起的诉讼", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi1:13` → `Procedure:支付令` · `{"source_article": "jieshi1:13", "paragraph": 1, "item": null}`
  - 证据「向人民法院申请支付令」
  - 节点 `{"label": "Procedure", "name": "支付令", "aliases": ["申请支付令"]}`
- `GOVERNS` `jieshi1:13` → `Procedure:督促程序终结` · `{"source_article": "jieshi1:13", "paragraph": 2, "item": null}`
  - 证据「裁定终结督促程序」
  - 节点 `{"label": "Procedure", "name": "督促程序终结", "aliases": ["终结督促程序"]}`
- `GOVERNS` `jieshi1:13` → `Procedure:劳动仲裁` · `{"source_article": "jieshi1:13", "paragraph": 2, "item": null}`
  - 证据「先向劳动争议仲裁机构申请仲裁」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
- `GOVERNS` `jieshi1:13` → `Procedure:诉讼` · `{"source_article": "jieshi1:13", "paragraph": 2, "item": null}`
  - 证据「劳动者就劳动争议事项直接提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `GOVERNS` `jieshi1:13` → `Procedure:诉讼` · `{"source_article": "jieshi1:13", "paragraph": 3, "item": null}`
  - 证据「劳动者依据调解协议直接提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `jieshi1:13` · B `ldf:77` · jieshi1:13 cross 第 1 位（0.8079） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了劳动争议处理中支付令程序与仲裁、诉讼的衔接规则：明确申请支付令的受理条件、督促程序终结后直接起诉须先经仲裁（劳动合同法第三十条第二款情形），以及依调解协议直接起诉的受理规则，为B条所确立的调解、仲裁、诉讼争议解决途径增添了具体程序要件和操作标准，且两条不冲突。
- A `jieshi1:13` · B `ldf:79` · jieshi1:13 cross 第 2 位（0.7975） · `ELABORATES` `A->B` · 置信度 0.72 · `accepted`。A条针对劳动者依据劳动合同法第三十条第二款和调解仲裁法第十六条申请支付令的程序作出具体规定，包括法院受理条件、督促程序终结后直接起诉的处理方式，细化了B条所确立的劳动争议先仲裁后诉讼的基本程序框架，属于对基础程序条文的程序性细化。
- A `jieshi1:13` · B `ldzytjzcf:29` · jieshi1:13 cross 第 3 位（0.7894） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范支付令申请及督促程序终结后的起诉/仲裁路径，B条规定仲裁申请的受理期限及不予受理后可诉。两者主题不同，无显式引用，且不构成细化、替代或罚则关系。
- A `jieshi1:13` · B `ldf:83` · jieshi1:13 cross 第 4 位（0.7892） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范支付令申请受理及督促程序终结后的起诉/仲裁路径，B条规定对仲裁裁决不服的十五日起诉期限及裁决执行，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi1:13` · B `ldzytjzcf:12` · jieshi1:13 cross 第 5 位（0.7862） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范支付令申请及督促程序终结后的起诉处理，B条规范劳动争议调解的申请形式与口头申请记录程序，二者主题不同且无引用或冲突，不存在替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:13", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "支付令", "role": "main", "paragraph": 1, "item": null, "evidence": "向人民法院申请支付令"}}`
- `{"article": "jieshi1:13", "bucket": "situations", "reason": "invalid_name", "term": {"name": "申请支付令被裁定终结督促程序后劳动者直接起诉劳动争议事项", "actors": ["劳动者"], "paragraph": 2, "item": null, "evidence": "依据劳动合同法第三十条第二款规定申请支付令被人民法院裁定终结督促程序后，劳动者就劳动争议事项直接提起诉讼的"}}`
- `{"article": "jieshi1:13", "bucket": "situations", "reason": "invalid_name", "term": {"name": "申请支付令被裁定终结督促程序后劳动者依据调解协议直接起诉", "actors": ["劳动者"], "paragraph": 3, "item": null, "evidence": "依据调解仲裁法第十六条规定申请支付令被人民法院裁定终结督促程序后，劳动者依据调解协议直接提起诉讼的"}}`

## 《劳动争议解释（一）》第十五条 · `jieshi1:15`

入样依据：C13。

### 原文

> 第十五条 劳动者以用人单位的工资欠条为证据直接提起诉讼，诉讼请求不涉及劳动关系其他争议的，视为拖欠劳动报酬争议，人民法院按照普通民事纠纷受理。

### 节点与边

- `ABOUT` `jieshi1:15` → `Concept:拖欠劳动报酬争议` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「视为拖欠劳动报酬争议」
  - 节点 `{"label": "Concept", "name": "拖欠劳动报酬争议", "aliases": []}`
- `ABOUT` `jieshi1:15` → `Concept:普通民事纠纷` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「按照普通民事纠纷受理」
  - 节点 `{"label": "Concept", "name": "普通民事纠纷", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:15` → `Situation:劳动者以工资欠条为证据直接起诉` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者以用人单位的工资欠条为证据直接提起诉讼」
  - 节点 `{"label": "Situation", "name": "劳动者以工资欠条为证据直接起诉", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi1:15` → `Situation:诉讼请求不涉及劳动关系其他争议` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「诉讼请求不涉及劳动关系其他争议」
  - 节点 `{"label": "Situation", "name": "诉讼请求不涉及劳动关系其他争议", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `jieshi1:15` → `Consequence:人民法院按普通民事纠纷受理` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院按照普通民事纠纷受理」
  - 节点 `{"label": "Consequence", "name": "人民法院按普通民事纠纷受理", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi1:15` → `Procedure:诉讼` · `{"source_article": "jieshi1:15", "paragraph": 1, "item": null}`
  - 证据「直接提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldzytjzcf:16` · B `jieshi1:15` · ldzytjzcf:16 cross 第 5 位（0.7585）、jieshi1:15 cross 第 3 位（0.7585） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定调解协议不履行时可申请支付令，B条规定凭工资欠条可直接按普通民事纠纷起诉，二者分别针对调解协议与欠条两种不同情形提供救济途径，不存在替代、细化或罚则关系。
- A `jieshi1:15` · B `ldhtf:30` · jieshi1:15 cross 第 1 位（0.8035） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定劳动者以工资欠条为证据直接起诉且不涉及其他劳动争议时，按普通民事纠纷受理，属于程序性受理规则；B条规定用人单位及时足额支付劳动报酬的义务及劳动者可申请支付令。二者主题相关但无显式引用，A未细化B的支付义务或支付令程序，B也未规定违反A受理规则的责任，不构成替代、细化或罚则关系。
- A `jieshi1:15` · B `ldzytjzcf:9` · jieshi1:15 cross 第 2 位（0.8026） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动者凭工资欠条直接起诉时按普通民事纠纷受理的诉讼程序，B条规定劳动者可向劳动行政部门投诉拖欠劳动报酬等，两者分别涉及司法救济与行政投诉途径，主题相关但无显式引用、无程序细化或执行关系，也不存在罚则与行为规范的对应，无法确立所列关系。
- A `jieshi1:15` · B `ldf:91` · jieshi1:15 cross 第 4 位（0.7469） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动者凭工资欠条直接起诉时按普通民事纠纷受理的程序规则，B条规定用人单位克扣、拖欠工资等行为的行政责任与赔偿金，二者主题相关但无显式引用，A未细化B的构成要件或执行程序，B亦非针对A所设行为规范的罚则，无法确立替代、细化或制裁关系。
- A `jieshi1:15` · B `ldhtf:85` · jieshi1:15 cross 第 5 位（0.7465） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条仅规定劳动者凭工资欠条直接起诉时按普通民事纠纷受理的程序规则，B条规定用人单位未及时足额支付劳动报酬等情形的行政责任与加付赔偿金，二者主题相关但无程序细化、无替代关系，B条罚则也并非针对A条受理规则所设的行为规范，无法确立所列关系。

## 《劳动争议解释（一）》第二十一条 · `jieshi1:21`

入样依据：C20。

### 原文

> 第二十一条 劳动者依据调解仲裁法第四十八条规定向基层人民法院提起诉讼，用人单位依据调解仲裁法第四十九条规定向劳动争议仲裁机构所在地的中级人民法院申请撤销仲裁裁决的，中级人民法院应当不予受理；已经受理的，应当裁定驳回申请。
> 被人民法院驳回起诉或者劳动者撤诉的，用人单位可以自收到裁定书之日起三十日内，向劳动争议仲裁机构所在地的中级人民法院申请撤销仲裁裁决。

### 节点与边

- `NEXT_STEP` `Procedure:诉讼` → `Procedure:撤销仲裁裁决` · `{"condition": "劳动者起诉被驳回或撤诉后，用人单位申请撤裁", "source_article": "jieshi1:21", "source_articles": ["jieshi1:21"], "paragraph": 2, "item": null}`
  - 证据「被人民法院驳回起诉或者劳动者撤诉的，用人单位可以自收到裁定书之日起三十日内，向劳动争议仲裁机构所在地的中级人民法院申请撤销仲裁裁决。」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": ["撤裁", "申请撤销裁决"]}`
- `ABOUT` `jieshi1:21` → `Concept:驳回起诉` · `{"source_article": "jieshi1:21", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「被人民法院驳回起诉」
  - 节点 `{"label": "Concept", "name": "驳回起诉", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:21` → `Situation:劳动者向基层人民法院提起诉讼` · `{"source_article": "jieshi1:21", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者依据调解仲裁法第四十八条规定向基层人民法院提起诉讼」
  - 节点 `{"label": "Situation", "name": "劳动者向基层人民法院提起诉讼", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi1:21` → `Situation:用人单位向中级人民法院申请撤销仲裁裁决` · `{"source_article": "jieshi1:21", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依据调解仲裁法第四十九条规定向劳动争议仲裁机构所在地的中级人民法院申请撤销仲裁裁决」
  - 节点 `{"label": "Situation", "name": "用人单位向中级人民法院申请撤销仲裁裁决", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `jieshi1:21` → `Situation:劳动者撤诉` · `{"source_article": "jieshi1:21", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者撤诉」
  - 节点 `{"label": "Situation", "name": "劳动者撤诉", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `jieshi1:21` → `Consequence:中级人民法院裁定驳回撤销申请` · `{"source_article": "jieshi1:21", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "negative"}`
  - 证据「已经受理的，应当裁定驳回申请」
  - 节点 `{"label": "Consequence", "name": "中级人民法院裁定驳回撤销申请", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi1:21` → `Consequence:用人单位申请撤销仲裁裁决` · `{"source_article": "jieshi1:21", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位可以自收到裁定书之日起三十日内，向劳动争议仲裁机构所在地的中级人民法院申请撤销仲裁裁决」
  - 节点 `{"label": "Consequence", "name": "用人单位申请撤销仲裁裁决", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `jieshi1:21` → `Procedure:诉讼` · `{"source_article": "jieshi1:21", "paragraph": 1, "item": null}`
  - 证据「向基层人民法院提起诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`
- `GOVERNS` `jieshi1:21` → `Procedure:撤销仲裁裁决` · `{"source_article": "jieshi1:21", "paragraph": 1, "item": null}`
  - 证据「申请撤销仲裁裁决」
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": ["撤裁", "申请撤销裁决"]}`

### 法条对候选判定

- A `jieshi1:21` · B `ldzytjzcf:29` · jieshi1:21 cross 第 1 位（0.8228） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范的是劳动者起诉与用人单位申请撤销仲裁裁决并行时的程序处理及驳回起诉/撤诉后的申请期限，B条规定仲裁委员会受理审查及不予受理后当事人可起诉。两者主题不同、无显式引用且不冲突，A未细化或执行B的受理程序，也不构成对B行为规范的法律责任或罚则。
- A `jieshi1:21` · B `ldzytjzcf:41` · jieshi1:21 cross 第 2 位（0.8147） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范的是劳动者起诉与用人单位申请撤销仲裁裁决并行时的法院受理规则及驳回起诉/撤诉后的申请期限，B条规定当事人申请仲裁后可自行和解并撤回仲裁申请。两者主题不同，A未细化或执行B，B也未规定违反A的法律责任，且无显式引用或冲突，无法确立连边。
- A `jieshi1:21` · B `ldf:83` · jieshi1:21 cross 第 3 位（0.8048） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范的是劳动者起诉与用人单位申请撤销仲裁裁决并行时的受理规则及驳回起诉/撤诉后的申请期限，B条是一般性规定当事人不服仲裁裁决可起诉及申请强制执行。两者主题相关但无显式引用，A未细化或执行B的具体程序要件，也不存在替代或罚则关系。
- A `jieshi1:21` · B `ldf:79` · jieshi1:21 cross 第 4 位（0.8019） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范的是劳动者起诉与用人单位申请撤销仲裁裁决并行时的程序处理（不予受理、驳回申请及驳回起诉/撤诉后的申请期限），B条是一般性劳动争议处理途径（调解、仲裁、诉讼）的原则规定。二者主题相关但无显式引用，A条并非对B条的具体化或执行性细化，也不存在替代或罚则关系。
- A `jieshi1:21` · B `ldzytjzcf:36` · jieshi1:21 cross 第 5 位（0.7925） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规范的是劳动者起诉与用人单位申请撤销仲裁裁决并行时的受理规则及驳回起诉/撤诉后的申请期限，B条规范的是当事人无正当理由拒不到庭或中途退庭的后果（视为撤回申请/缺席裁决）。两条主题不同，无显式引用，也不存在细化、替代或罚则指向关系。
- A `jieshi2:20` · B `jieshi1:21` · jieshi2:20 cross 第 3 位（0.7640） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范仲裁时效抗辩在诉讼阶段的提出限制及再审限制，B条规范劳动者起诉与用人单位申请撤销仲裁裁决的程序衔接及驳回后申请期限，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:21", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "撤销仲裁裁决", "role": "main", "paragraph": 1, "item": null, "evidence": "申请撤销仲裁裁决"}}`
- `{"article": "jieshi1:21", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "中级人民法院不予受理撤销申请", "bearers": ["人民法院"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "中级人民法院应当不予受理"}}`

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

### 法条对候选判定

- A `jieshi1:35` · B `jieshi2:18` · jieshi1:35 cross 第 1 位（0.7911） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止协议的有效性及撤销条件，B条规定违法解除、终止后继续履行期间的工资支付及双方过错责任，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldhtf:38` · jieshi1:35 cross 第 2 位（0.7906） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止协议的有效性认定及撤销条件，B条列举劳动者可单方解除劳动合同的法定情形，二者主题不同且无显式引用或冲突，A未细化B的程序或要件，B也未规定违反A的法律责任，无法确立所列关系。
- A `jieshi1:35` · B `ldhtf:26` · jieshi1:35 cross 第 3 位（0.7886） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对解除或终止劳动合同后就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力认定及可撤销情形；B条规定劳动合同无效或部分无效的情形及确认机构。两者规范对象不同（协议效力与劳动合同效力），A未细化B的无效情形，B也未规定违反A的法律责任，且无显式引用或冲突，不能确立替代、细化或制裁关系。
- A `jieshi1:35` · B `jieshi2:19` · jieshi1:35 cross 第 4 位（0.7848）、jieshi2:19 cross 第 3 位（0.7848） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议（工资、经济补偿等）的效力与撤销，B条规范不缴社保约定或承诺的无效及据此解除劳动合同、经济补偿和返还社保费补偿，二者主题与规范对象不同，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi1:35` · B `ldf:30` · jieshi1:35 cross 第 5 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议的有效性认定及撤销条件，B条规定工会对用人单位解除劳动合同的监督权及对劳动者的支持帮助，二者主题不同，无显式引用，也不存在一方细化另一条程序或要件、或规定违反另一条行为规范的法律责任的情形。

## 《劳动争议解释（一）》第四十二条 · `jieshi1:42`

入样依据：C11。

### 原文

> 第四十二条 劳动者主张加班费的，应当就加班事实的存在承担举证责任。但劳动者有证据证明用人单位掌握加班事实存在的证据，用人单位不提供的，由用人单位承担不利后果。

### 节点与边

- `ELABORATES` `jieshi1:42` → `ldzytjzcf:6` · `{"source_article": "jieshi1:42", "reason": "A条在B条劳动争议举证责任一般规则基础上，针对加班费主张这一具体事项，细化了劳动者的举证责任及用人单位掌握证据而不提供时的不利后果，属于对B条举证责任规则的具体化执行，二者不冲突。", "confidence": 0.86}`
- `ELABORATES` `jieshi1:42` → `ldzytjzcf:39` · `{"source_article": "jieshi1:42", "reason": "A条针对劳动者主张加班费的举证责任作出具体规定，明确劳动者先就加班事实存在举证，并在用人单位掌握证据而不提供时承担不利后果；B条第2款是一般性规定，即劳动者无法提供由用人单位掌握管理的证据时，仲裁庭可要求用人单位限期提供，不提供则承担不利后果。A条在加班费这一特定事项上细化了B条的一般证据提供与不利后果规则，属于具体化执行关系，且两条不冲突。", "confidence": 0.86}`
- `ELABORATES` `jieshi1:42` → `ldhtf:31` · `{"source_article": "jieshi1:42", "reason": "A条细化了加班费争议中的举证责任分配：劳动者先就加班事实举证，若用人单位掌握证据而不提供则承担不利后果，这为B条规定的加班费支付义务提供了程序性证明规则，属于对基础条文的程序细化，且两条不冲突。", "confidence": 0.86}`
- `ABOUT` `jieshi1:42` → `Concept:加班费` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「加班费」
  - 节点 `{"label": "Concept", "name": "加班费", "aliases": ["延长工作时间的工资报酬", "高于劳动者正常工作时间工资的工资报酬"]}`
- `ABOUT` `jieshi1:42` → `Concept:加班事实举证责任` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「应当就加班事实的存在承担举证责任」
  - 节点 `{"label": "Concept", "name": "加班事实举证责任", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:42` → `Situation:劳动者主张加班费` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者主张加班费的」
  - 节点 `{"label": "Situation", "name": "劳动者主张加班费", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi1:42` → `Situation:劳动者证明用人单位掌握加班事实证据` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者有证据证明用人单位掌握加班事实存在的证据」
  - 节点 `{"label": "Situation", "name": "劳动者证明用人单位掌握加班事实证据", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:42` → `Situation:用人单位不提供加班事实证据` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位不提供的」
  - 节点 `{"label": "Situation", "name": "用人单位不提供加班事实证据", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `jieshi1:42` → `Consequence:用人单位承担不利后果` · `{"source_article": "jieshi1:42", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位承担不利后果」
  - 节点 `{"label": "Consequence", "name": "用人单位承担不利后果", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `jieshi1:42` · B `ldzytjzcf:6` · jieshi1:42 cross 第 1 位（0.7923） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条在B条劳动争议举证责任一般规则基础上，针对加班费主张这一具体事项，细化了劳动者的举证责任及用人单位掌握证据而不提供时的不利后果，属于对B条举证责任规则的具体化执行，二者不冲突。
- A `jieshi1:42` · B `ldzytjzcf:39` · jieshi1:42 cross 第 2 位（0.7508） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条针对劳动者主张加班费的举证责任作出具体规定，明确劳动者先就加班事实存在举证，并在用人单位掌握证据而不提供时承担不利后果；B条第2款是一般性规定，即劳动者无法提供由用人单位掌握管理的证据时，仲裁庭可要求用人单位限期提供，不提供则承担不利后果。A条在加班费这一特定事项上细化了B条的一般证据提供与不利后果规则，属于具体化执行关系，且两条不冲突。
- A `jieshi1:42` · B `ldhtf:85` · jieshi1:42 cross 第 3 位（0.7427） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条仅规定加班费举证责任分配及用人单位不提供证据的不利后果，属于证据规则；B条规定用人单位安排加班不支付加班费时由劳动行政部门责令支付并加付赔偿金，属于行政责任。二者主题相关但规范内容不同，A未细化B的罚则要件，B也未针对A的举证义务设定法律责任，不构成替代、细化或制裁关系。
- A `jieshi1:42` · B `ldhtf:31` · jieshi1:42 cross 第 4 位（0.7405） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条细化了加班费争议中的举证责任分配：劳动者先就加班事实举证，若用人单位掌握证据而不提供则承担不利后果，这为B条规定的加班费支付义务提供了程序性证明规则，属于对基础条文的程序细化，且两条不冲突。
- A `jieshi1:42` · B `ldhtf:30` · jieshi1:42 cross 第 5 位（0.7360） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（劳动争议解释一第42条）规定加班费举证责任分配及用人单位不提供证据的不利后果，属于证据规则；B条（劳动合同法第30条）规定及时足额支付劳动报酬义务及拖欠时劳动者可申请支付令。二者主题不同，A未细化B的支付义务或支付令程序，B也未规定违反A举证规则的法律责任，不存在替代、细化或罚则关系。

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
  - 节点 `{"label": "Consequence", "name": "用人单位负举证责任", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `jieshi1:44` · B `ldzytjzcf:6` · jieshi1:44 cross 第 1 位（0.7830） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条针对用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定引发的争议，明确由用人单位负举证责任，细化了B条中“与争议事项有关的证据属于用人单位掌握管理的，用人单位应当提供”的一般举证规则，属于对举证责任分配的具体化，且两条不冲突。
- A `jieshi1:44` · B `ldhtf:89` · jieshi1:44 cross 第 2 位（0.7286） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条是劳动争议中用人单位对开除、解除、减少劳动报酬等决定负举证责任的规定；B条是用人单位未出具解除或终止劳动合同书面证明的行政责任与赔偿责任。两者主题不同，B条并非针对违反A条举证责任的行为设定罚则，A条也未细化B条的责任要件，不存在替代、细化或制裁关系。
- A `jieshi1:44` · B `ldzytjzcf:2` · jieshi1:44 cross 第 3 位（0.7277） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、除名、辞退、解除劳动合同等决定负举证责任，属于举证责任分配规则；B条界定劳动争议调解仲裁法的受案范围，列举可适用该法的争议类型。二者主题相关但规范内容不同：A条未细化或执行B条的受案范围，B条也未规定违反A条举证责任的法律后果，且不存在同一事项上新旧法不一致的替代关系，故无法确立所列关系。
- A `jieshi1:44` · B `ldhtf:43` · jieshi1:44 cross 第 4 位（0.7276） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、解除劳动合同等决定负举证责任，属于劳动争议中的举证责任分配；B条规定用人单位单方解除劳动合同应事先通知工会并研究工会意见，属于解除程序义务。两者主题相关但规范内容不同，A未细化或执行B的程序要求，B也未规定违反A举证责任的法律后果，不存在替代、细化或罚则关系。
- A `jieshi1:44` · B `ldhtf_ssl:24` · jieshi1:44 cross 第 5 位（0.7260） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对开除、解除劳动合同等决定负举证责任，属于劳动争议中的举证责任分配；B条规定用人单位出具解除、终止劳动合同证明应写明的内容，属于证明文件的形式要求。两者主题不同，不存在替代、细化或罚则关系，且无显式引用或冲突。

## 《劳动争议解释（一）》第四十六条 · `jieshi1:46`

入样依据：C08。

### 原文

> 第四十六条 劳动者非因本人原因从原用人单位被安排到新用人单位工作，原用人单位未支付经济补偿，劳动者依据劳动合同法第三十八条规定与新用人单位解除劳动合同，或者新用人单位向劳动者提出解除、终止劳动合同，在计算支付经济补偿或赔偿金的工作年限时，劳动者请求把在原用人单位的工作年限合并计算为新用人单位工作年限的，人民法院应予支持。
> 用人单位符合下列情形之一的，应当认定属于“劳动者非因本人原因从原用人单位被安排到新用人单位工作”：
> （一）劳动者仍在原工作场所、工作岗位工作，劳动合同主体由原用人单位变更为新用人单位；
> （二）用人单位以组织委派或任命形式对劳动者进行工作调动；
> （三）因用人单位合并、分立等原因导致劳动者工作调动；
> （四）用人单位及其关联企业与劳动者轮流订立劳动合同；
> （五）其他合理情形。

### 节点与边

- `ELABORATES` `jieshi1:46` → `ldhtf_ssl:10` · `{"source_article": "jieshi1:46", "reason": "B条在A条工作年限合并计算规则基础上，进一步细化了适用情形：明确原单位未支付经济补偿时劳动者可请求合并计算，并列举了‘非因本人原因’的具体认定标准，属于对A条基础规则的具体化与执行性细化，二者不冲突。", "confidence": 0.86}`
- `ELABORATES` `jieshi1:46` → `ldhtf:46` · `{"source_article": "jieshi1:46", "reason": "《劳动争议解释（一）》第四十六条细化了《劳动合同法》第四十六条经济补偿计算中工作年限的认定规则：当劳动者非因本人原因被安排到新用人单位、原单位未支付经济补偿，且发生该条所列解除或终止情形时，明确将原单位工作年限合并计算为新单位工作年限，并列举了‘非因本人原因’的具体情形，属于对经济补偿支付中工作年限计算这一具体内容的细化，不构成冲突或替代。", "confidence": 0.86}`
- `ABOUT` `jieshi1:46` → `Concept:工作年限合并计算` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「把在原用人单位的工作年限合并计算为新用人单位工作年限」
  - 节点 `{"label": "Concept", "name": "工作年限合并计算", "aliases": []}`
- `ABOUT` `jieshi1:46` → `Concept:经济补偿` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `jieshi1:46` → `Concept:赔偿金` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「赔偿金」
  - 节点 `{"label": "Concept", "name": "赔偿金", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:劳动者非因本人原因被安排到新用人单位工作` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者非因本人原因从原用人单位被安排到新用人单位工作」
  - 节点 `{"label": "Situation", "name": "劳动者非因本人原因被安排到新用人单位工作", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:原用人单位未支付经济补偿` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「原用人单位未支付经济补偿」
  - 节点 `{"label": "Situation", "name": "原用人单位未支付经济补偿", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:劳动者依第三十八条解除劳动合同` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者依据劳动合同法第三十八条规定与新用人单位解除劳动合同」
  - 节点 `{"label": "Situation", "name": "劳动者依第三十八条解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:新用人单位提出解除或终止劳动合同` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「新用人单位向劳动者提出解除、终止劳动合同」
  - 节点 `{"label": "Situation", "name": "新用人单位提出解除或终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:劳动合同主体由原用人单位变更为新用人单位` · `{"source_article": "jieshi1:46", "paragraph": 2, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同主体由原用人单位变更为新用人单位」
  - 节点 `{"label": "Situation", "name": "劳动合同主体由原用人单位变更为新用人单位", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi1:46` → `Situation:用人单位以组织委派或任命形式调动工作` · `{"source_article": "jieshi1:46", "paragraph": 2, "item": 2, "actors": ["用人单位"]}`
  - 证据「用人单位以组织委派或任命形式对劳动者进行工作调动」
  - 节点 `{"label": "Situation", "name": "用人单位以组织委派或任命形式调动工作", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `jieshi1:46` → `Consequence:人民法院支持劳动者合并计算工作年限请求` · `{"source_article": "jieshi1:46", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「劳动者请求把在原用人单位的工作年限合并计算为新用人单位工作年限的，人民法院应予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者合并计算工作年限请求", "aliases": [], "bearers": ["人民法院"]}`

### 法条对候选判定

- A `ldhtf_ssl:10` · B `jieshi1:46` · ldhtf_ssl:10 cross 第 1 位（0.8774）、jieshi1:46 cross 第 1 位（0.8774） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。B条在A条工作年限合并计算规则基础上，进一步细化了适用情形：明确原单位未支付经济补偿时劳动者可请求合并计算，并列举了‘非因本人原因’的具体认定标准，属于对A条基础规则的具体化与执行性细化，二者不冲突。
- A `jieshi1:46` · B `ldhtf:46` · jieshi1:46 cross 第 2 位（0.7818） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。《劳动争议解释（一）》第四十六条细化了《劳动合同法》第四十六条经济补偿计算中工作年限的认定规则：当劳动者非因本人原因被安排到新用人单位、原单位未支付经济补偿，且发生该条所列解除或终止情形时，明确将原单位工作年限合并计算为新单位工作年限，并列举了‘非因本人原因’的具体情形，属于对经济补偿支付中工作年限计算这一具体内容的细化，不构成冲突或替代。
- A `jieshi1:46` · B `jieshi2:12` · jieshi1:46 cross 第 3 位（0.7815） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范工作年限合并计算及非因本人原因调动的认定情形，B条规范约定服务期与特殊待遇下劳动者提前解除合同的赔偿责任，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向行为规范的关系。
- A `jieshi1:46` · B `jieshi2:11` · jieshi1:46 cross 第 4 位（0.7696） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范工作年限合并计算及非因本人原因调动的认定情形，B条规范劳动合同期满后继续用工的续订、无固定期限合同订立及解除后果，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。
- A `jieshi1:46` · B `jieshi2:18` · jieshi1:46 cross 第 5 位（0.7670） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范工作年限合并计算及非因本人原因调动的认定情形，B条规范违法解除、终止后继续履行期间工资支付及双方过错责任，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向行为规范的关系。
- A `jieshi2:3` · B `jieshi1:46` · jieshi2:3 cross 第 3 位（0.7635） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B条处理非因本人原因被安排到新单位后工作年限合并计算，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi1:46", "bucket": "situations", "reason": "article_limit", "term": {"name": "因用人单位合并、分立导致劳动者工作调动", "actors": ["用人单位"], "paragraph": 2, "item": 3, "evidence": "因用人单位合并、分立等原因导致劳动者工作调动"}}`
- `{"article": "jieshi1:46", "bucket": "situations", "reason": "article_limit", "term": {"name": "用人单位及关联企业与劳动者轮流订立劳动合同", "actors": ["用人单位", "劳动者"], "paragraph": 2, "item": 4, "evidence": "用人单位及其关联企业与劳动者轮流订立劳动合同"}}`

## 《劳动争议解释（一）》第四十八条 · `jieshi1:48`

入样依据：原 40 条抽样。

### 原文

> 第四十八条 劳动合同法施行后，因用人单位经营期限届满不再继续经营导致劳动合同不能继续履行，劳动者请求用人单位支付经济补偿的，人民法院应予支持。

### 节点与边

- `ABOUT` `jieshi1:48` → `Concept:经济补偿` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["解除或者终止劳动合同的经济补偿"]}`
- `ABOUT` `jieshi1:48` → `Concept:劳动合同不能继续履行` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动合同不能继续履行」
  - 节点 `{"label": "Concept", "name": "劳动合同不能继续履行", "aliases": []}`

### 法条对候选判定

- A `jieshi1:48` · B `jieshi2:16` · jieshi1:48 cross 第 1 位（0.8340） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时劳动者可请求经济补偿；B条列举违法解除或终止后认定劳动合同已不能继续履行的具体情形。两者主题不同，A涉及经济补偿，B涉及不能继续履行的认定标准，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi1:48` · B `ldhtf:48` · jieshi1:48 cross 第 2 位（0.8232） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定经营期限届满致合同不能履行时劳动者可请求经济补偿，属解除或终止后的补偿情形；B条规定违法解除或终止时继续履行或支付赔偿金的责任。二者规范对象不同：A针对合法终止情形下的经济补偿，B针对违法解除或终止的赔偿金，A并非对B行为规范设定罚则，也未细化B的适用要件，且无显式引用或冲突，故不能确立所列关系。
- A `jieshi1:48` · B `ldhtf_ssl:22` · jieshi1:48 cross 第 3 位（0.8186） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位经营期限届满导致劳动合同不能继续履行时的经济补偿请求，B条针对以完成一定工作任务为期限的劳动合同因任务完成而终止时的经济补偿，二者适用情形不同，不存在替代、细化或罚则关系。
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

- A `jieshi2:1` · B `jieshi1:28` · jieshi2:1 cross 第 1 位（0.7547） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对承包人违法转包/分包给无合法经营资格主体时，劳动者请求确认承包人为用工主体责任单位并承担支付劳动报酬、工伤保险待遇等责任；B条针对承包经营期间劳动争议诉讼中发包方与承包方的当事人列明。两者主题不同，A未细化B的程序规则，B也未规定A的责任承担，且无显式引用或冲突，不能确立替代、细化或罚则关系。
- A `jieshi2:1` · B `ldhtf:94` · jieshi2:1 cross 第 2 位（0.7544） · `NONE` `A->B` · 置信度 0.2 · `model_none`。A条针对承包人将业务转包/分包给无合法经营资格主体时，由承包人承担用工主体责任（支付劳动报酬、工伤保险待遇等）；B条针对个人承包经营违法招用劳动者造成损害时，发包组织与个人承包经营者承担连带赔偿责任。两者规范的主体情形与责任形态不同，A未明确指向B条，亦非对B的罚则或程序细化，且不存在同一事项上新旧法不一致的替代关系，故无法确立连边。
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

- A `jieshi2:2` · B `jieshi1:30` · jieshi2:2 cross 第 1 位（0.7579） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。解释（二）第二条在解释（一）第三十条仅规定将用人单位与营业执照出借方列为当事人的基础上，进一步明确被挂靠单位应承担用工主体责任，包括支付劳动报酬、认定工伤后的工伤保险待遇等实体责任，属于对挂靠经营情形下责任主体规则的具体细化，二者不冲突且无显式引用。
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

- A `jieshi2:3` · B `jieshi1:1` · jieshi2:3 cross 第 1 位（0.7788） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理关联单位交替或同时用工时劳动关系确认及共同责任，B条列举属于劳动争议的受案范围；两者主题不同，无显式引用，且不构成程序细化、替代或罚则关系。
- A `jieshi2:3` · B `jieshi1:26` · jieshi2:3 cross 第 2 位（0.7692） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范关联单位交替或同时用工情形下的劳动关系确认及共同责任，B条规范用人单位合并、分立后劳动争议的诉讼当事人确定，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi2:3` · B `jieshi1:46` · jieshi2:3 cross 第 3 位（0.7635） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条处理关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B条处理非因本人原因被安排到新单位后工作年限合并计算，二者主题不同且无显式引用或冲突，不构成替代、细化或罚则关系。
- A `jieshi2:3` · B `jieshi1:14` · jieshi2:3 cross 第 4 位（0.7605） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条处理关联单位交替或同时用工时劳动关系确认及共同责任，B条规定劳动争议诉讼中增加诉讼请求的合并审理与仲裁前置，二者主题不同，无显式引用，也不存在细化、替代或罚则关系。
- A `jieshi2:3` · B `jieshi1:27` · jieshi2:3 cross 第 5 位（0.7570） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B条规范招用未解除劳动合同劳动者的诉讼第三人及共同被告列明，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。

## 《劳动争议解释（二）》第八条 · `jieshi2:8`

入样依据：C03。

### 原文

> 第八条 劳动合同期满，有下列情形之一的，人民法院认定劳动合同期限依法自动续延，不属于用人单位未订立书面劳动合同的情形：
> （一）劳动合同法第四十二条规定的用人单位不得解除劳动合同的；
> （二）劳动合同法实施条例第十七条规定的服务期尚未到期的；
> （三）工会法第十九条规定的任期未届满的。

### 节点与边

- `ELABORATES` `jieshi2:8` → `ldhtf:45` · `{"source_article": "jieshi2:8", "reason": "A条在B条基础上，将劳动合同期满自动续延的具体情形细化为劳动合同法第四十二条禁止解除情形、实施条例第十七条服务期未到期、工会法第十九条任期未届满三类，并明确此类情形不属于未订立书面劳动合同，属于对B条续延规则的细化执行，二者不冲突。", "confidence": 0.86}`
- `ABOUT` `jieshi2:8` → `Concept:劳动合同续延` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动合同期限依法自动续延」
  - 节点 `{"label": "Concept", "name": "劳动合同续延", "aliases": []}`
- `ABOUT` `jieshi2:8` → `Concept:书面劳动合同` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「未订立书面劳动合同」
  - 节点 `{"label": "Concept", "name": "书面劳动合同", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:8` → `Situation:劳动合同期满` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动合同期满」
  - 节点 `{"label": "Situation", "name": "劳动合同期满", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:8` → `Situation:用人单位不得解除劳动合同` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位不得解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位不得解除劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:8` → `Situation:服务期尚未到期` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「服务期尚未到期」
  - 节点 `{"label": "Situation", "name": "服务期尚未到期", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:8` → `Situation:工会任期未届满` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「任期未届满」
  - 节点 `{"label": "Situation", "name": "工会任期未届满", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `jieshi2:8` → `Consequence:人民法院认定劳动合同期限自动续延` · `{"source_article": "jieshi2:8", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「人民法院认定劳动合同期限依法自动续延」
  - 节点 `{"label": "Consequence", "name": "人民法院认定劳动合同期限自动续延", "aliases": [], "bearers": ["人民法院"]}`

### 法条对候选判定

- A `ldhtf:14` · B `jieshi2:8` · ldhtf:14 cross 第 5 位（0.8178） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定无固定期限劳动合同的定义及应当订立的情形，B条规定劳动合同期满时特定情形下期限自动续延且不属于未订立书面劳动合同，二者主题不同，B未细化或替代A，也不构成对A行为规范的罚则。
- A `jieshi2:8` · B `jieshi1:34` · jieshi2:8 cross 第 1 位（0.8441） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举合同期满自动续延且不视为未订立书面合同的情形（不得解除、服务期未满、工会任期未满），B条处理期满后继续用工的视为续行及应签无固定期限合同而未签的拟制关系，二者主题相关但规范对象与法律效果不同，无显式引用且不冲突，A未细化或执行B，B亦非A的罚则，故不能确立连边。
- A `jieshi2:8` · B `ldhtf_ssl:18` · jieshi2:8 cross 第 2 位（0.8289） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条认定特定情形下劳动合同期满自动续延不属于未订立书面劳动合同，B条列举劳动者可以解除劳动合同的情形，二者主题不同且无引用或冲突，无法确立替代、细化或罚则关系。
- A `jieshi2:8` · B `ldhtf_ssl:11` · jieshi2:8 cross 第 3 位（0.8262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条认定特定情形下劳动合同期满自动续延不属于未订立书面劳动合同，B条规定劳动者提出订立无固定期限劳动合同时用人单位的订立义务及内容协商规则。两者主题不同、无显式引用、规范内容不重叠，A未细化或替代B，B也未规定违反A的法律责任，无法确立连边。
- A `jieshi2:8` · B `ldhtf_ssl:19` · jieshi2:8 cross 第 4 位（0.8233） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条认定特定情形下劳动合同期限自动续延，不属于未订立书面劳动合同；B条列举用人单位可依法解除劳动合同的情形。二者主题不同，A未细化或替代B，B也非对A行为规范的罚则，且无显式引用或冲突。
- A `jieshi2:8` · B `ldhtf:45` · jieshi2:8 cross 第 5 位（0.8223） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。A条在B条基础上，将劳动合同期满自动续延的具体情形细化为劳动合同法第四十二条禁止解除情形、实施条例第十七条服务期未到期、工会法第十九条任期未届满三类，并明确此类情形不属于未订立书面劳动合同，属于对B条续延规则的细化执行，二者不冲突。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:8", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "不认定用人单位未订立书面劳动合同", "bearers": ["人民法院", "用人单位"], "paragraph": 1, "item": null, "evidence": "不属于用人单位未订立书面劳动合同的情形", "polarity": "negative"}}`

## 《劳动争议解释（二）》第九条 · `jieshi2:9`

入样依据：C07。

### 原文

> 第九条 有证据证明存在劳动合同法第十四条第三款规定的“视为用人单位与劳动者已订立无固定期限劳动合同”情形，劳动者请求与用人单位订立书面劳动合同的，人民法院依法予以支持；劳动者以用人单位未及时补订书面劳动合同为由，请求用人单位支付视为已与劳动者订立无固定期限劳动合同期间二倍工资的，人民法院不予支持。

### 节点与边

- `ELABORATES` `jieshi2:9` → `ldhtf:82` · `{"source_article": "jieshi2:9", "reason": "B条针对《劳动合同法》第十四条第三款视为已订立无固定期限劳动合同的情形，明确劳动者请求补订书面合同的应予支持，但请求该期间二倍工资的不予支持，从而细化了A条第八十二条第二款关于未订立无固定期限劳动合同二倍工资责任的适用边界，属于对基础条文的具体化。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:9` → `ldhtf_ssl:7` · `{"source_article": "jieshi2:9", "reason": "A条规定满一年未订立书面合同即视为已订立无固定期限劳动合同并应补订；B条针对该'视为已订立'情形，细化劳动者请求订立书面合同的司法支持，并明确视为已订立期间二倍工资请求不予支持，属于对A条所设'视为订立+补订'规则的具体适用标准与后果的细化，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi2:9` → `Concept:无固定期限劳动合同` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「视为用人单位与劳动者已订立无固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "无固定期限劳动合同", "aliases": []}`
- `ABOUT` `jieshi2:9` → `Concept:书面劳动合同` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者请求与用人单位订立书面劳动合同」
  - 节点 `{"label": "Concept", "name": "书面劳动合同", "aliases": []}`
- `ABOUT` `jieshi2:9` → `Concept:二倍工资` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「二倍工资」
  - 节点 `{"label": "Concept", "name": "二倍工资", "aliases": ["两倍的工资", "二倍的工资"]}`
- `APPLIES_WHEN` `jieshi2:9` → `Situation:存在视为已订立无固定期限劳动合同情形` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「有证据证明存在劳动合同法第十四条第三款规定的“视为用人单位与劳动者已订立无固定期限劳动合同”情形」
  - 节点 `{"label": "Situation", "name": "存在视为已订立无固定期限劳动合同情形", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:9` → `Situation:劳动者请求订立书面劳动合同` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者请求与用人单位订立书面劳动合同」
  - 节点 `{"label": "Situation", "name": "劳动者请求订立书面劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:9` → `Situation:劳动者请求支付视为订立期间二倍工资` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者以用人单位未及时补订书面劳动合同为由，请求用人单位支付视为已与劳动者订立无固定期限劳动合同期间二倍工资」
  - 节点 `{"label": "Situation", "name": "劳动者请求支付视为订立期间二倍工资", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi2:9` → `Consequence:人民法院支持劳动者订立书面劳动合同请求` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「劳动者请求与用人单位订立书面劳动合同的，人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者订立书面劳动合同请求", "aliases": [], "bearers": ["人民法院"]}`
- `PROVIDES` `jieshi2:9` → `Consequence:人民法院不支持劳动者支付二倍工资请求` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "negative"}`
  - 证据「请求用人单位支付视为已与劳动者订立无固定期限劳动合同期间二倍工资的，人民法院不予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院不支持劳动者支付二倍工资请求", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi2:9` → `Procedure:诉讼` · `{"source_article": "jieshi2:9", "paragraph": 1, "item": null}`
  - 证据「人民法院依法予以支持」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldhtf:82` · B `jieshi2:9` · ldhtf:82 cross 第 3 位（0.8263）、ldhtf:82 liability 第 3 位（0.8263）、jieshi2:9 cross 第 2 位（0.8263） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。B条针对《劳动合同法》第十四条第三款视为已订立无固定期限劳动合同的情形，明确劳动者请求补订书面合同的应予支持，但请求该期间二倍工资的不予支持，从而细化了A条第八十二条第二款关于未订立无固定期限劳动合同二倍工资责任的适用边界，属于对基础条文的具体化。
- A `ldhtf_ssl:7` · B `jieshi2:9` · ldhtf_ssl:7 cross 第 5 位（0.8014）、jieshi2:9 cross 第 4 位（0.8014） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条规定满一年未订立书面合同即视为已订立无固定期限劳动合同并应补订；B条针对该'视为已订立'情形，细化劳动者请求订立书面合同的司法支持，并明确视为已订立期间二倍工资请求不予支持，属于对A条所设'视为订立+补订'规则的具体适用标准与后果的细化，二者不冲突。
- A `jieshi2:9` · B `ldhtf_ssl:11` · jieshi2:9 cross 第 1 位（0.8280） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对劳动合同法第十四条第三款'视为已订立无固定期限劳动合同'情形下请求订立书面合同及二倍工资的处理；B条针对劳动者依第十四条第二款提出订立无固定期限劳动合同的协商与内容确定规则。二者分别对应不同条款、不同情形，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi2:9` · B `jieshi1:34` · jieshi2:9 cross 第 3 位（0.8116） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对已视为订立无固定期限劳动合同情形下请求订立书面合同及二倍工资的处理；B条第2款针对应订立无固定期限劳动合同而未订立时视为存在无固定期限劳动合同关系并以原合同确定权利义务。两者主题相关但规范对象和后果不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi2:9` · B `ldhtf_ssl:6` · jieshi2:9 cross 第 5 位（0.7966） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对已视为订立无固定期限劳动合同后请求订立书面合同及二倍工资的处理，B条规定未订立书面劳动合同的二倍工资及补订程序；两者适用情形不同，A未明确指向B条，亦不构成对B条的替代、细化或罚则关系。

## 《劳动争议解释（二）》第十条 · `jieshi2:10`

入样依据：C04。

### 原文

> 第十条 有下列情形之一的，人民法院应认定为符合劳动合同法第十四条第二款第三项“连续订立二次固定期限劳动合同”的规定：
> （一）用人单位与劳动者协商延长劳动合同期限累计达到一年以上，延长期限届满的；
> （二）用人单位与劳动者约定劳动合同期满后自动续延，续延期限届满的；
> （三）劳动者非因本人原因仍在原工作场所、工作岗位工作，用人单位变换劳动合同订立主体，但继续对劳动者进行劳动管理，合同期限届满的；
> （四）以其他违反诚信原则的规避行为再次订立劳动合同，期限届满的。

### 节点与边

- `ELABORATES` `jieshi2:10` → `ldhtf_ssl:11` · `{"source_article": "jieshi2:10", "reason": "A条依据劳动合同法第十四条第二款规定劳动者提出订立无固定期限劳动合同的处理，B条则具体界定该款第三项“连续订立二次固定期限劳动合同”的认定情形（协商延长、自动续延、变换订立主体等规避行为），为A条适用该款提供具体认定标准，属细化执行关系。", "confidence": 0.82}`
- `ABOUT` `jieshi2:10` → `Concept:固定期限劳动合同` · `{"source_article": "jieshi2:10", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「固定期限劳动合同」
  - 节点 `{"label": "Concept", "name": "固定期限劳动合同", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:10` → `Situation:用人单位与劳动者协商延长劳动合同期限累计满一年` · `{"source_article": "jieshi2:10", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与劳动者协商延长劳动合同期限累计达到一年以上，延长期限届满的」
  - 节点 `{"label": "Situation", "name": "用人单位与劳动者协商延长劳动合同期限累计满一年", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:10` → `Situation:用人单位与劳动者约定劳动合同期满后自动续延` · `{"source_article": "jieshi2:10", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与劳动者约定劳动合同期满后自动续延，续延期限届满的」
  - 节点 `{"label": "Situation", "name": "用人单位与劳动者约定劳动合同期满后自动续延", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:10` → `Situation:用人单位变换劳动合同订立主体继续劳动管理` · `{"source_article": "jieshi2:10", "paragraph": 1, "item": 3, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动者非因本人原因仍在原工作场所、工作岗位工作，用人单位变换劳动合同订立主体，但继续对劳动者进行劳动管理，合同期限届满的」
  - 节点 `{"label": "Situation", "name": "用人单位变换劳动合同订立主体继续劳动管理", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:10` → `Situation:用人单位以违反诚信原则规避行为再次订立劳动合同` · `{"source_article": "jieshi2:10", "paragraph": 1, "item": 4, "actors": ["劳动者", "用人单位"]}`
  - 证据「以其他违反诚信原则的规避行为再次订立劳动合同，期限届满的」
  - 节点 `{"label": "Situation", "name": "用人单位以违反诚信原则规避行为再次订立劳动合同", "aliases": [], "actors": ["劳动者", "用人单位"]}`

### 法条对候选判定

- A `ldhtf_ssl:11` · B `jieshi2:10` · ldhtf_ssl:11 cross 第 5 位（0.8339）、jieshi2:10 cross 第 2 位（0.8339） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。A条依据劳动合同法第十四条第二款规定劳动者提出订立无固定期限劳动合同的处理，B条则具体界定该款第三项“连续订立二次固定期限劳动合同”的认定情形（协商延长、自动续延、变换订立主体等规避行为），为A条适用该款提供具体认定标准，属细化执行关系。
- A `jieshi2:10` · B `ldf:20` · jieshi2:10 cross 第 1 位（0.8359） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条解释的是《劳动合同法》第十四条第二款第三项中“连续订立二次固定期限劳动合同”的认定情形，属于对《劳动合同法》该条款的细化；B条是《劳动法》关于劳动合同期限分类及连续工作满十年可订立无固定期限劳动合同的规定。两条规范对象不同，A条未引用或指向B条，也不存在替代或罚则关系，无法确立连边。
- A `jieshi2:10` · B `ldhtf_ssl:19` · jieshi2:10 cross 第 3 位（0.8312） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条界定劳动合同法第十四条第二款第三项“连续订立二次固定期限劳动合同”的认定情形，涉及无固定期限劳动合同的订立条件；B条列举用人单位可解除各类劳动合同的法定情形，涉及解除条件与程序。二者主题分别为合同订立认定与合同解除，无显式引用、无冲突，也不构成程序细化或罚则指向行为规范的关系。
- A `jieshi2:10` · B `jieshi1:34` · jieshi2:10 cross 第 4 位（0.8141） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举应认定为“连续订立二次固定期限劳动合同”的规避情形，B条处理合同期满后继续用工的视为续行及应签无固定期限合同而未签的后果，二者主题相关但规范对象不同，A未细化或替代B，B亦非A的罚则，无法确立所给关系。
- A `jieshi2:10` · B `ldhtf_ssl:18` · jieshi2:10 cross 第 5 位（0.8052） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条界定劳动合同法第十四条第二款第三项中“连续订立二次固定期限劳动合同”的认定情形，涉及无固定期限劳动合同的订立条件；B条列举劳动者可以解除劳动合同的情形，涉及解除权。两者主题不同，不存在替代、细化或罚则关系，且无显式引用或冲突。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:10", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "连续订立二次固定期限劳动合同", "role": "define", "paragraph": 1, "item": null, "evidence": "连续订立二次固定期限劳动合同"}}`
- `{"article": "jieshi2:10", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院认定为连续订立二次固定期限劳动合同", "bearers": ["人民法院"], "polarity": "positive", "paragraph": 1, "item": null, "evidence": "人民法院应认定为符合劳动合同法第十四条第二款第三项“连续订立二次固定期限劳动合同”的规定"}}`

## 《劳动争议解释（二）》第十四条 · `jieshi2:14`

入样依据：原 40 条抽样。

### 原文

> 第十四条 用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款，劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效的，人民法院不予支持。

### 节点与边

- `ELABORATES` `jieshi2:14` → `ldhtf:24` · `{"source_article": "jieshi2:14", "reason": "A条针对B条所限定的竞业限制人员范围，进一步明确用人单位与这些人员约定在职期间竞业限制条款的效力，即劳动者以不得约定在职期间竞业限制、未支付经济补偿为由主张无效时法院不予支持，属于对B条竞业限制主体规则的具体细化，且两条不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi2:14` → `Concept:竞业限制条款` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「竞业限制条款」
  - 节点 `{"label": "Concept", "name": "竞业限制条款", "aliases": []}`
- `ABOUT` `jieshi2:14` → `Concept:在职期间竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「在职期间竞业限制」
  - 节点 `{"label": "Concept", "name": "在职期间竞业限制", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:14` → `Situation:用人单位与负有保密义务人员约定在职竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款」
  - 节点 `{"label": "Situation", "name": "用人单位与负有保密义务人员约定在职竞业限制", "aliases": [], "actors": ["劳动者", "用人单位"]}`

### 法条对候选判定

- A `jieshi2:14` · B `jieshi1:37` · jieshi2:14 cross 第 1 位（0.8139） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对在职期间竞业限制条款的效力认定，明确不得以未支付经济补偿为由否定其效力；B条针对劳动合同解除后竞业限制义务履行与经济补偿支付的处理。两者规范阶段不同、内容不冲突且无显式引用，A未细化或执行B，B亦非A的罚则，故无法确立所列关系。
- A `jieshi2:14` · B `jieshi1:38` · jieshi2:14 cross 第 2 位（0.8059） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对在职期间竞业限制条款的效力，B条针对离职后因用人单位原因三个月未付经济补偿时劳动者解除竞业限制约定的权利，二者规范对象与适用阶段不同，不存在替代、细化或罚则关系。
- A `jieshi2:14` · B `jieshi1:39` · jieshi2:14 cross 第 3 位（0.7979） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范在职期间竞业限制条款的效力认定，B条规范竞业限制期限内用人单位解除协议及劳动者请求额外补偿的规则，二者主题不同、无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi2:14` · B `jieshi1:40` · jieshi2:14 cross 第 4 位（0.7831） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范在职期间竞业限制条款的效力（不得以未支付经济补偿为由主张无效），B条规范违反竞业限制约定支付违约金后是否仍需继续履行。两者主题相关但规范对象不同，不存在替代、细化或罚则指向行为规范的关系，且无显式引用或冲突。
- A `jieshi2:14` · B `ldhtf:24` · jieshi2:14 cross 第 5 位（0.7694） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条针对B条所限定的竞业限制人员范围，进一步明确用人单位与这些人员约定在职期间竞业限制条款的效力，即劳动者以不得约定在职期间竞业限制、未支付经济补偿为由主张无效时法院不予支持，属于对B条竞业限制主体规则的具体细化，且两条不冲突。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:14", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院不支持劳动者确认竞业限制条款无效请求", "bearers": ["人民法院"], "polarity": "negative", "paragraph": 1, "item": null, "evidence": "劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效的，人民法院不予支持"}}`

## 《劳动争议解释（二）》第十七条 · `jieshi2:17`

入样依据：C05。

### 原文

> 第十七条 用人单位未按照国务院安全生产监督管理部门、卫生行政部门的规定组织从事接触职业病危害作业的劳动者进行离岗前的职业健康检查，劳动者在双方解除劳动合同后请求继续履行劳动合同的，人民法院依法予以支持，但有下列情形之一的除外：
> （一）一审法庭辩论终结前，用人单位已经组织劳动者进行职业健康检查且经检查劳动者未患职业病的；
> （二）一审法庭辩论终结前，用人单位组织劳动者进行职业健康检查，劳动者无正当理由拒绝检查的。

### 节点与边

- `ELABORATES` `jieshi2:17` → `ldhtf:42` · `{"source_article": "jieshi2:17", "reason": "A条细化了B条第42条第1项关于未进行离岗前职业健康检查时解除限制的后果：B条仅禁止用人单位依第40、41条解除，A条进一步规定劳动者在解除后请求继续履行劳动合同的，法院予以支持，并明确两种例外情形，属于对基础解除限制的程序与要件细化。", "confidence": 0.82}`
- `ELABORATES` `jieshi2:17` → `ldhtf:48` · `{"source_article": "jieshi2:17", "reason": "A条针对用人单位未依法组织离岗前职业健康检查这一特定情形，细化了劳动者请求继续履行劳动合同的处理规则，并增设了两种例外情形；B条仅规定违法解除或终止时劳动者要求继续履行的应继续履行，A条在不冲突的前提下为特定违法解除情形提供了更具体的适用标准和程序性要件，属于对B条继续履行规则的细化。", "confidence": 0.82}`
- `ABOUT` `jieshi2:17` → `Concept:离岗前职业健康检查` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「离岗前的职业健康检查」
  - 节点 `{"label": "Concept", "name": "离岗前职业健康检查", "aliases": []}`
- `ABOUT` `jieshi2:17` → `Concept:继续履行劳动合同` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「请求继续履行劳动合同」
  - 节点 `{"label": "Concept", "name": "继续履行劳动合同", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:17` → `Situation:用人单位未组织离岗前职业健康检查` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「用人单位未按照国务院安全生产监督管理部门、卫生行政部门的规定组织从事接触职业病危害作业的劳动者进行离岗前的职业健康检查」
  - 节点 `{"label": "Situation", "name": "用人单位未组织离岗前职业健康检查", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:17` → `Situation:劳动者解除劳动合同后请求继续履行` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「劳动者在双方解除劳动合同后请求继续履行劳动合同」
  - 节点 `{"label": "Situation", "name": "劳动者解除劳动合同后请求继续履行", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `jieshi2:17` → `Situation:用人单位已组织检查且劳动者未患职业病` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「一审法庭辩论终结前，用人单位已经组织劳动者进行职业健康检查且经检查劳动者未患职业病的」
  - 节点 `{"label": "Situation", "name": "用人单位已组织检查且劳动者未患职业病", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:17` → `Situation:劳动者无正当理由拒绝职业健康检查` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「一审法庭辩论终结前，用人单位组织劳动者进行职业健康检查，劳动者无正当理由拒绝检查的」
  - 节点 `{"label": "Situation", "name": "劳动者无正当理由拒绝职业健康检查", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi2:17` → `Consequence:人民法院支持劳动者继续履行劳动合同请求` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "positive"}`
  - 证据「劳动者在双方解除劳动合同后请求继续履行劳动合同的，人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者继续履行劳动合同请求", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi2:17` → `Procedure:诉讼` · `{"source_article": "jieshi2:17", "paragraph": 1, "item": null}`
  - 证据「一审法庭辩论终结前」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldf:65` · B `jieshi2:17` · ldf:65 cross 第 3 位（0.6373） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条要求用人单位对未成年工定期进行健康检查；B条针对从事接触职业病危害作业的劳动者，规定未组织离岗前职业健康检查时劳动者请求继续履行劳动合同的处理规则。两者适用对象（未成年工与职业病危害作业劳动者）和规范内容（定期检查义务与解除后继续履行的司法处理）均不同，B条并非对A条的具体化、罚则或替代，无法确立连边。
- A `jieshi2:17` · B `ldhtf:42` · jieshi2:17 cross 第 1 位（0.8312） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条细化了B条第42条第1项关于未进行离岗前职业健康检查时解除限制的后果：B条仅禁止用人单位依第40、41条解除，A条进一步规定劳动者在解除后请求继续履行劳动合同的，法院予以支持，并明确两种例外情形，属于对基础解除限制的程序与要件细化。
- A `jieshi2:17` · B `ldf:29` · jieshi2:17 cross 第 2 位（0.7882） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对用人单位未组织离岗前职业健康检查时劳动者请求继续履行劳动合同的处理及例外，B条是禁止用人单位依据第二十六条、第二十七条解除劳动合同的法定情形清单。二者主题相关但规范对象不同：A条并非对B条的具体化或程序细化，也未规定违反B条的法律责任或罚则，且无显式引用或替代关系，无法确立连边。
- A `jieshi2:17` · B `ldhtf:38` · jieshi2:17 cross 第 3 位（0.7733） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未组织离岗前职业健康检查时，劳动者在解除后可请求继续履行劳动合同及例外情形；B条规定劳动者可单方解除劳动合同的法定情形。两者主题不同，A并非对B的罚则，B也非A的基础行为规范；A未细化B的解除程序或要件，B亦未规定违反A的法律后果，且无显式引用或替代关系。
- A `jieshi2:17` · B `ldhtf_ssl:18` · jieshi2:17 cross 第 4 位（0.7647） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对用人单位未组织离岗前职业健康检查时劳动者请求继续履行劳动合同的处理及例外，B条列举劳动者可单方解除劳动合同的情形，二者主题不同，无显式引用，亦不存在细化、替代或罚则指向关系。
- A `jieshi2:17` · B `ldhtf:48` · jieshi2:17 cross 第 5 位（0.7645） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条针对用人单位未依法组织离岗前职业健康检查这一特定情形，细化了劳动者请求继续履行劳动合同的处理规则，并增设了两种例外情形；B条仅规定违法解除或终止时劳动者要求继续履行的应继续履行，A条在不冲突的前提下为特定违法解除情形提供了更具体的适用标准和程序性要件，属于对B条继续履行规则的细化。

## 《劳动争议解释（二）》第十九条 · `jieshi2:19`

入样依据：原 40 条抽样、C17。

### 原文

> 第十九条 用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的，人民法院应当认定该约定或者承诺无效。用人单位未依法缴纳社会保险费，劳动者根据劳动合同法第三十八条第一款第三项规定请求解除劳动合同、由用人单位支付经济补偿的，人民法院依法予以支持。
> 有前款规定情形，用人单位依法补缴社会保险费后，请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持。

### 节点与边

- `ELABORATES` `jieshi2:19` → `ldhtf:46` · `{"source_article": "jieshi2:19", "reason": "A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。", "confidence": 0.82}`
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
  - 节点 `{"label": "Situation", "name": "用人单位未依法为劳动者缴纳社会保险费", "aliases": [], "actors": ["劳动者", "用人单位"]}`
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
  - 节点 `{"label": "Consequence", "name": "人民法院支持劳动者请求支付经济补偿", "aliases": [], "bearers": ["人民法院", "劳动者"]}`

### 法条对候选判定

- A `jieshi1:35` · B `jieshi2:19` · jieshi1:35 cross 第 4 位（0.7848）、jieshi2:19 cross 第 3 位（0.7848） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范解除或终止劳动合同相关协议（工资、经济补偿等）的效力与撤销，B条规范不缴社保约定或承诺的无效及据此解除劳动合同、经济补偿和返还社保费补偿，二者主题与规范对象不同，无显式引用且不冲突，不构成替代、细化或罚则关系。
- A `jieshi2:19` · B `jieshi1:47` · jieshi2:19 cross 第 1 位（0.7884） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范社保约定无效及劳动者据此解除并获经济补偿、补缴后返还补偿；B条规范解除劳动合同未事先通知工会的赔偿金问题。两者主题不同，无显式引用，不构成替代、细化或罚则关系。
- A `jieshi2:19` · B `jieshi1:45` · jieshi2:19 cross 第 2 位（0.7883） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规范的是约定不缴社保的效力及劳动者据此解除并主张经济补偿、以及补缴后返还补偿的问题；B条列举的是迫使劳动者解除劳动合同的若干情形及相应责任。二者主题相关但规范对象不同，A未细化B的具体情形，B也未规定违反A的法律责任，且无显式引用或冲突，无法确立所给三种关系。
- A `jieshi2:19` · B `ldhtf:48` · jieshi2:19 cross 第 4 位（0.7799） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范的是社会保险费缴纳约定无效及劳动者据此解除合同并主张经济补偿、以及补缴后返还补偿的问题；B条规范的是用人单位违法解除或终止劳动合同时继续履行与赔偿金责任。二者主题不同，A未细化B的违法解除赔偿规则，B也不是对A行为规范的罚则，且无显式引用或冲突，无法确立所列关系。
- A `jieshi2:19` · B `ldhtf:46` · jieshi2:19 cross 第 5 位（0.7791） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。A条第二款细化了B条第一款第一项所确立的经济补偿支付规则：在用人单位与劳动者约定不缴社保费的情形下，明确劳动者依劳动合同法第三十八条第一款第三项解除劳动合同时，用人单位应支付经济补偿，并补充了补缴后劳动者返还社保费补偿的程序性后果，属于对B条经济补偿适用情形的具体化。
- A `shbxf:63` · B `jieshi2:19` · shbxf:63 cross 第 4 位（0.7412） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未按时足额缴纳社保费时征收机构的责令补缴、查询划拨、担保及强制执行措施；B条规定约定不缴社保无效及劳动者据此解除合同并主张经济补偿、补缴后返还补偿。二者主题相关但规范内容不同，B未细化A的征缴执行程序，A也未规定违反B所涉约定的法律责任，不构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:19", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "社会保险费缴纳约定或承诺无效", "role": "define", "paragraph": 1, "item": null, "evidence": "用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的，人民法院应当认定该约定或者承诺无效"}}`
- `{"article": "jieshi2:19", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院支持用人单位请求返还社会保险费补偿", "bearers": ["人民法院", "用人单位"], "paragraph": 2, "item": null, "evidence": "请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持", "polarity": "positive"}}`

## 《劳动争议解释（二）》第二十条 · `jieshi2:20`

入样依据：C19。

### 原文

> 第二十条 当事人在仲裁期间因自身原因未提出仲裁时效抗辩，在一审或者二审诉讼期间提出仲裁时效抗辩的，人民法院不予支持。当事人基于新的证据能够证明对方当事人请求权的仲裁时效期间届满的，人民法院应予支持。
> 当事人未按照前款规定提出仲裁时效抗辩，以仲裁时效期间届满为由申请再审或者提出再审抗辩的，人民法院不予支持。

### 节点与边

- `ELABORATES` `jieshi2:20` → `ldzytjzcf:27` · `{"source_article": "jieshi2:20", "reason": "《劳动争议解释（二）》第二十条细化了仲裁时效抗辩在仲裁、一审、二审及再审程序中的提出规则和后果，为《劳动争议调解仲裁法》第二十七条确立的仲裁时效制度增添了程序性要件，属于对基础时效条文的细化执行，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `jieshi2:20` → `Concept:仲裁时效抗辩` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「仲裁时效抗辩」
  - 节点 `{"label": "Concept", "name": "仲裁时效抗辩", "aliases": []}`
- `ABOUT` `jieshi2:20` → `Concept:仲裁时效期间届满` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「仲裁时效期间届满」
  - 节点 `{"label": "Concept", "name": "仲裁时效期间届满", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:20` → `Situation:当事人仲裁期间因自身原因未提出仲裁时效抗辩` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「当事人在仲裁期间因自身原因未提出仲裁时效抗辩」
  - 节点 `{"label": "Situation", "name": "当事人仲裁期间因自身原因未提出仲裁时效抗辩", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:20` → `Situation:当事人在一审或二审诉讼期间提出仲裁时效抗辩` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「在一审或者二审诉讼期间提出仲裁时效抗辩」
  - 节点 `{"label": "Situation", "name": "当事人在一审或二审诉讼期间提出仲裁时效抗辩", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `jieshi2:20` → `Situation:当事人基于新的证据证明对方请求权仲裁时效期间届满` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「当事人基于新的证据能够证明对方当事人请求权的仲裁时效期间届满」
  - 节点 `{"label": "Situation", "name": "当事人基于新的证据证明对方请求权仲裁时效期间届满", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `PROVIDES` `jieshi2:20` → `Consequence:人民法院不支持当事人提出的仲裁时效抗辩` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null, "bearers": ["人民法院"], "polarity": "negative"}`
  - 证据「人民法院不予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院不支持当事人提出的仲裁时效抗辩", "aliases": [], "bearers": ["人民法院"]}`
- `GOVERNS` `jieshi2:20` → `Procedure:劳动仲裁` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null}`
  - 证据「仲裁」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": ["仲裁裁决", "申请仲裁"]}`
- `GOVERNS` `jieshi2:20` → `Procedure:诉讼` · `{"source_article": "jieshi2:20", "paragraph": 1, "item": null}`
  - 证据「一审或者二审诉讼」
  - 节点 `{"label": "Procedure", "name": "诉讼", "aliases": ["一审", "二审", "提起诉讼", "起诉"]}`

### 法条对候选判定

- A `ldzytjzcf:27` · B `jieshi2:20` · ldzytjzcf:27 cross 第 3 位（0.8056）、jieshi2:20 cross 第 1 位（0.8056） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动争议解释（二）》第二十条细化了仲裁时效抗辩在仲裁、一审、二审及再审程序中的提出规则和后果，为《劳动争议调解仲裁法》第二十七条确立的仲裁时效制度增添了程序性要件，属于对基础时效条文的细化执行，二者不冲突。
- A `jieshi2:20` · B `jieshi1:10` · jieshi2:20 cross 第 2 位（0.7647） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范仲裁时效抗辩在诉讼及再审阶段的提出限制，B条规范对特定先予执行裁决不服的起诉受理及强制执行问题，二者主题不同，无显式引用、无程序细化或执行关系，也不存在违反行为规范与罚则的对应，无法确立连边。
- A `jieshi2:20` · B `jieshi1:21` · jieshi2:20 cross 第 3 位（0.7640） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范仲裁时效抗辩在诉讼阶段的提出限制及再审限制，B条规范劳动者起诉与用人单位申请撤销仲裁裁决的程序衔接及驳回后申请期限，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。
- A `jieshi2:20` · B `jieshi1:24` · jieshi2:20 cross 第 4 位（0.7622） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范仲裁时效抗辩在诉讼阶段的提出限制及再审中的失权后果，B条规范劳动争议仲裁裁决书、调解书的执行审查及不予执行后的起诉程序，二者主题不同、无显式引用且不冲突，不存在替代、细化或罚则指向关系。
- A `jieshi2:20` · B `ldzytjzcf:29` · jieshi2:20 cross 第 5 位（0.7611） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规范仲裁时效抗辩在诉讼阶段的提出时点与失权后果，B条规定仲裁委员会对仲裁申请的受理程序及不予受理后的起诉途径，二者主题不同且无引用或冲突，不能构成替代、细化或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "jieshi2:20", "bucket": "situations", "reason": "invalid_name", "term": {"name": "当事人未按前款规定提出仲裁时效抗辩而申请再审或提出再审抗辩", "actors": ["劳动者", "用人单位"], "paragraph": 2, "item": null, "evidence": "当事人未按照前款规定提出仲裁时效抗辩，以仲裁时效期间届满为由申请再审或者提出再审抗辩"}}`
- `{"article": "jieshi2:20", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院支持当事人基于新的证据提出的仲裁时效抗辩", "bearers": ["人民法院"], "polarity": "positive", "paragraph": 1, "item": null, "evidence": "人民法院应予支持"}}`
- `{"article": "jieshi2:20", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "人民法院不支持当事人以仲裁时效期间届满为由申请再审或提出再审抗辩", "bearers": ["人民法院"], "polarity": "negative", "paragraph": 2, "item": null, "evidence": "人民法院不予支持"}}`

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
- `ELABORATES` `gsbxtl:15` → `shbxf:36` · `{"source_article": "gsbxtl:15", "reason": "《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。", "confidence": 0.82}`
- `ELABORATES` `gsbxtl:21` → `shbxf:36` · `{"source_article": "gsbxtl:21", "reason": "《社会保险法》第三十六条规定经劳动能力鉴定丧失劳动能力的工伤职工享受伤残待遇，但未明确何时应当进行劳动能力鉴定；《工伤保险条例》第二十一条补充规定了启动劳动能力鉴定的具体条件（经治疗伤情相对稳定后存在残疾、影响劳动能力），细化了社会保险法第三十六条中劳动能力鉴定环节的适用要件，二者不冲突且无显式引用。", "confidence": 0.78}`
- `ELABORATES` `gsbxtl:14` → `shbxf:36` · `{"source_article": "gsbxtl:14", "reason": "《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。", "confidence": 0.85}`
- `ELABORATES` `gsbxtl:35` → `shbxf:36` · `{"source_article": "gsbxtl:35", "reason": "《社会保险法》第三十六条规定经工伤认定并丧失劳动能力的职工享受伤残待遇，属基础性权利规定；《工伤保险条例》第三十五条针对一级至四级伤残具体规定保留劳动关系、一次性伤残补助金、伤残津贴、养老保险衔接及医疗保险缴费等标准与程序，是对该伤残待遇的具体细化，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ABOUT` `shbxf:36` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `ABOUT` `shbxf:36` → `Concept:伤残待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受伤残待遇」
  - 节点 `{"label": "Concept", "name": "伤残待遇", "aliases": []}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者因工作原因受到事故伤害` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工因工作原因受到事故伤害」
  - 节点 `{"label": "Situation", "name": "劳动者因工作原因受到事故伤害", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工患职业病` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「患职业病」
  - 节点 `{"label": "Situation", "name": "职工患职业病", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者经工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「经工伤认定」
  - 节点 `{"label": "Situation", "name": "劳动者经工伤认定", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:劳动者经劳动能力鉴定丧失劳动能力` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「经劳动能力鉴定丧失劳动能力」
  - 节点 `{"label": "Situation", "name": "劳动者经劳动能力鉴定丧失劳动能力", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:36` → `Consequence:工伤保险基金向劳动者支付工伤保险待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「享受工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金向劳动者支付工伤保险待遇", "aliases": [], "bearers": ["工伤保险基金"]}`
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

- A `shbxf:36` · B `gsbxtl:15` · shbxf:36 cross 第 1 位（0.8589）、gsbxtl:15 cross 第 1 位（0.8589） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。
- A `shbxf:36` · B `gsbxtl:21` · shbxf:36 cross 第 2 位（0.8466） · `ELABORATES` `B->A` · 置信度 0.78 · `accepted`。《社会保险法》第三十六条规定经劳动能力鉴定丧失劳动能力的工伤职工享受伤残待遇，但未明确何时应当进行劳动能力鉴定；《工伤保险条例》第二十一条补充规定了启动劳动能力鉴定的具体条件（经治疗伤情相对稳定后存在残疾、影响劳动能力），细化了社会保险法第三十六条中劳动能力鉴定环节的适用要件，二者不冲突且无显式引用。
- A `shbxf:36` · B `gsbxtl:14` · shbxf:36 cross 第 3 位（0.8369）、gsbxtl:14 cross 第 1 位（0.8369） · `ELABORATES` `B->A` · 置信度 0.85 · `accepted`。《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。
- A `shbxf:36` · B `gsbxtl:45` · shbxf:36 cross 第 4 位（0.8340） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工享受工伤保险待遇及伤残待遇的一般条件，并要求工伤认定和劳动能力鉴定简捷方便；B条规定职工再次发生工伤时按新认定的伤残等级享受伤残津贴。两者主题相关但规范对象不同：A为待遇享受的一般性前提与程序要求，B为再次工伤情形下伤残津贴的具体计算依据，B未细化或执行A的具体程序、要件或标准，A也未规定违反B的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `shbxf:36` · B `gsbxtl:35` · shbxf:36 cross 第 5 位（0.8321） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十六条规定经工伤认定并丧失劳动能力的职工享受伤残待遇，属基础性权利规定；《工伤保险条例》第三十五条针对一级至四级伤残具体规定保留劳动关系、一次性伤残补助金、伤残津贴、养老保险衔接及医疗保险缴费等标准与程序，是对该伤残待遇的具体细化，二者不冲突且无显式引用。
- A `gsbxtl:4` · B `shbxf:36` · gsbxtl:4 cross 第 3 位（0.7516） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定工伤认定后享受待遇及认定鉴定应简捷方便。两者主题相关但无显式引用，且不构成程序细化、要件补充或罚则关系，无法确立连边。
- A `gsbxtl:16` · B `shbxf:36` · gsbxtl:16 cross 第 2 位（0.8079） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除情形；B条规定经工伤认定后享受工伤保险待遇及劳动能力鉴定程序要求。两者主题相关但规范内容不同，A未细化B的待遇或鉴定程序，B也未规定违反A排除情形的法律后果，不存在替代、细化或罚则关系。
- A `gsbxtl:17` · B `shbxf:36` · gsbxtl:17 cross 第 1 位（0.8182） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请的主体、时限及逾期费用负担，B条规定经工伤认定后享受待遇及认定鉴定应简捷方便；两者主题相关但无显式引用，且A未细化B的程序要件或标准，B也未规定违反A义务的法律责任，不构成ELABORATES或SANCTIONS，亦无替代关系。
- A `gsbxtl:29` · B `shbxf:36` · gsbxtl:29 cross 第 2 位（0.6633） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用第二十五条第二款；B条规定工伤职工享受待遇的条件及工伤认定和劳动能力鉴定应简捷方便。两者主题相关但无显式引用，A未细化B的程序要件，B也未细化A的期限规则，且不存在替代或罚则关系。
- A `gsbxtl:32` · B `shbxf:36` · gsbxtl:32 cross 第 3 位（0.7676） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工经劳动能力鉴定委员会确认后可配置辅助器具并由基金支付费用，属于工伤保险待遇中的辅助器具配置规则；B条规定享受工伤保险待遇及伤残待遇的一般条件，并原则性要求工伤认定和劳动能力鉴定简捷方便。两条虽同属工伤保险待遇主题，但A未细化B的待遇享受条件或鉴定程序，B也未规定辅助器具配置的具体内容，二者不构成细化或执行关系；A亦非对违反B行为规范的罚则，故无法确立所列关系。
- A `gsbxtl:33` · B `shbxf:36` · gsbxtl:33 cross 第 2 位（0.7983） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停工留薪期待遇、期限及护理责任，B条规定享受工伤保险待遇及伤残待遇的前提条件，二者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也无罚则或替代关系。
- A `gsbxtl:36` · B `shbxf:36` · gsbxtl:36 cross 第 2 位（0.8273） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残的具体待遇标准与支付安排，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同事项的并列规定，无程序细化、替代或罚则关系。
- A `gsbxtl:37` · B `shbxf:36` · gsbxtl:37 cross 第 2 位（0.7982） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定七级至十级伤残的具体待遇标准与支付主体，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同层级的一般与具体规定，但B条未明示引用A条，且A条并非对B条的程序、要件或标准的细化执行，亦不构成替代或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:36", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "工伤认定", "role": "define", "paragraph": 1, "item": null, "evidence": "经工伤认定"}}`

## 《社会保险法》第三十八条 · `shbxf:38`

入样依据：C15。

### 原文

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

### 节点与边

- `ELABORATES` `gsbxtl:30` → `shbxf:38` · `{"source_article": "gsbxtl:30", "reason": "《工伤保险条例》第三十条细化了《社会保险法》第三十八条所列工伤保险基金支付项目的具体执行规则：明确工伤医疗待遇的就医机构要求、基金支付须符合诊疗项目目录、药品目录和住院服务标准，并规定住院伙食补助费及统筹地区外就医交通食宿费的支付条件与标准制定主体，属于对基金支付范围与程序的具体化，二者不冲突且无显式引用。", "confidence": 0.86}`
- `ELABORATES` `shbxf:38` → `gsbxtl:32` · `{"source_article": "shbxf:38", "reason": "《社会保险法》第三十八条列举工伤保险基金支付费用，其中第（四）项涵盖安装配置伤残辅助器具费用；《工伤保险条例》第三十二条具体规定辅助器具的安装配置条件、种类及费用按国家规定标准从基金支付，属于对基金支付范围中辅助器具费用项目的细化执行，二者不冲突。", "confidence": 0.82}`
- `ELABORATES` `shbxf:38` → `gsbxtl:37` · `{"source_article": "shbxf:38", "reason": "《社会保险法》第三十八条列举工伤保险基金支付项目，其中明确包含一次性伤残补助金和终止或解除劳动合同时的一次性医疗补助金，为《工伤保险条例》第三十七条规定的七至十级伤残待遇中基金支付部分提供上位法依据和项目细化，二者不冲突且无显式引用，构成细化关系。", "confidence": 0.82}`
- `ABOUT` `shbxf:38` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:38", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「从工伤保险基金中支付」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者因工伤发生医疗康复费用` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「治疗工伤的医疗费用和康复费用」
  - 节点 `{"label": "Situation", "name": "劳动者因工伤发生医疗康复费用", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者因工伤住院` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「住院伙食补助费」
  - 节点 `{"label": "Situation", "name": "劳动者因工伤住院", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者到统筹地区以外就医` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「到统筹地区以外就医的交通食宿费」
  - 节点 `{"label": "Situation", "name": "劳动者到统筹地区以外就医", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者安装配置伤残辅助器具` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 4, "actors": ["劳动者"]}`
  - 证据「安装配置伤残辅助器具所需费用」
  - 节点 `{"label": "Situation", "name": "劳动者安装配置伤残辅助器具", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者生活不能自理经劳动能力鉴定委员会确认` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 5, "actors": ["劳动者"]}`
  - 证据「生活不能自理的，经劳动能力鉴定委员会确认的生活护理费」
  - 节点 `{"label": "Situation", "name": "劳动者生活不能自理经劳动能力鉴定委员会确认", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者一至四级伤残` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 6, "actors": ["劳动者"]}`
  - 证据「一至四级伤残职工按月领取的伤残津贴」
  - 节点 `{"label": "Situation", "name": "劳动者一至四级伤残", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者终止或解除劳动合同` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 7, "actors": ["劳动者"]}`
  - 证据「终止或者解除劳动合同时」
  - 节点 `{"label": "Situation", "name": "劳动者终止或解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者因工死亡` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 8, "actors": ["劳动者"]}`
  - 证据「因工死亡的」
  - 节点 `{"label": "Situation", "name": "劳动者因工死亡", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:38` → `Situation:劳动者进行劳动能力鉴定` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 9, "actors": ["劳动者"]}`
  - 证据「劳动能力鉴定费」
  - 节点 `{"label": "Situation", "name": "劳动者进行劳动能力鉴定", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付医疗康复费用` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 1, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「治疗工伤的医疗费用和康复费用」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付医疗康复费用", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付住院伙食补助费` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 2, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「住院伙食补助费」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付住院伙食补助费", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付交通食宿费` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 3, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「到统筹地区以外就医的交通食宿费」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付交通食宿费", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付伤残辅助器具费用` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 4, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「安装配置伤残辅助器具所需费用」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付伤残辅助器具费用", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付生活护理费` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 5, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「生活护理费」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付生活护理费", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付一次性医疗补助金` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 7, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「一次性医疗补助金」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付一次性医疗补助金", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:38` → `Consequence:工伤保险基金支付劳动能力鉴定费` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 9, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「劳动能力鉴定费」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付劳动能力鉴定费", "aliases": [], "bearers": ["工伤保险基金"]}`
- `GOVERNS` `shbxf:38` → `Procedure:劳动能力鉴定` · `{"source_article": "shbxf:38", "paragraph": 1, "item": 5}`
  - 证据「经劳动能力鉴定委员会确认」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["伤残等级鉴定", "评残"]}`

### 法条对候选判定

- A `shbxf:38` · B `gsbxtl:30` · shbxf:38 cross 第 1 位（0.8677） · `ELABORATES` `B->A` · 置信度 0.86 · `accepted`。《工伤保险条例》第三十条细化了《社会保险法》第三十八条所列工伤保险基金支付项目的具体执行规则：明确工伤医疗待遇的就医机构要求、基金支付须符合诊疗项目目录、药品目录和住院服务标准，并规定住院伙食补助费及统筹地区外就医交通食宿费的支付条件与标准制定主体，属于对基金支付范围与程序的具体化，二者不冲突且无显式引用。
- A `shbxf:38` · B `gsbxtl:15` · shbxf:38 cross 第 2 位（0.8131）、gsbxtl:15 cross 第 4 位（0.8131） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付的具体费用项目，B条规定视同工伤的情形及相应待遇享受规则；两者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也不存在罚则与行为规范的关系，无法确立连边。
- A `shbxf:38` · B `gsbxtl:32` · shbxf:38 cross 第 3 位（0.8093）、gsbxtl:32 cross 第 1 位（0.8093） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付费用，其中第（四）项涵盖安装配置伤残辅助器具费用；《工伤保险条例》第三十二条具体规定辅助器具的安装配置条件、种类及费用按国家规定标准从基金支付，属于对基金支付范围中辅助器具费用项目的细化执行，二者不冲突。
- A `shbxf:38` · B `gsbxtl:65` · shbxf:38 cross 第 4 位（0.8071） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条列举工伤保险基金支付项目，B条规定公务员等人员工伤费用由所在单位支付并授权制定具体办法；二者适用主体和费用承担机制不同，无显式引用，亦不构成细化、替代或罚则关系。
- A `shbxf:38` · B `gsbxtl:36` · shbxf:38 cross 第 5 位（0.8027）、gsbxtl:36 cross 第 3 位（0.8027） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付项目，B条规定五六级伤残待遇及基金支付一次性伤残补助金、一次性工伤医疗补助金等，二者为不同法规对工伤保险待遇的分别规定，无显式引用且不冲突，B未细化或执行A的具体程序要件，A亦非B的罚则或行为规范，不构成SUPERSEDES、ELABORATES或SANCTIONS。
- A `gsbxtl:14` · B `shbxf:38` · gsbxtl:14 cross 第 5 位（0.7737） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定的情形，B条规定工伤保险基金支付费用的范围，二者主题相关但分别规范认定与待遇支付，无显式引用、无程序或要件细化关系，也不存在违反行为规范的法律责任或替代关系。
- A `gsbxtl:17` · B `shbxf:38` · gsbxtl:17 cross 第 3 位（0.7814） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定申请的主体、时限及逾期申请的费用负担，B条规定工伤保险基金支付的项目范围；两者主题不同，无显式引用，且不存在程序细化、替代或罚则指向关系。
- A `gsbxtl:33` · B `shbxf:38` · gsbxtl:33 cross 第 5 位（0.7514） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停工留薪期待遇及护理责任，B条规定工伤保险基金支付项目；两者主题相关但内容互补，无显式引用、无冲突，也不构成对同一行为规范的罚则，无法确立所列三种关系。
- A `gsbxtl:37` · B `shbxf:38` · gsbxtl:37 cross 第 3 位（0.7955） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付项目，其中明确包含一次性伤残补助金和终止或解除劳动合同时的一次性医疗补助金，为《工伤保险条例》第三十七条规定的七至十级伤残待遇中基金支付部分提供上位法依据和项目细化，二者不冲突且无显式引用，构成细化关系。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:38", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "劳动能力鉴定", "role": "main", "paragraph": 1, "item": null, "evidence": "经劳动能力鉴定委员会确认"}}`
- `{"article": "shbxf:38", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "工伤保险基金支付一次性伤残补助金和伤残津贴", "bearers": ["工伤保险基金"], "paragraph": 1, "item": 6, "evidence": "一次性伤残补助金和一至四级伤残职工按月领取的伤残津贴", "polarity": "positive"}}`
- `{"article": "shbxf:38", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "工伤保险基金支付丧葬补助金、供养亲属抚恤金和因工死亡补助金", "bearers": ["工伤保险基金"], "paragraph": 1, "item": 8, "evidence": "丧葬补助金、供养亲属抚恤金和因工死亡补助金", "polarity": "positive"}}`

## 《社会保险法》第三十九条 · `shbxf:39`

入样依据：C15。

### 原文

> 第三十九条 因工伤发生的下列费用，按照国家规定由用人单位支付：
> （一）治疗工伤期间的工资福利；
> （二）五级、六级伤残职工按月领取的伤残津贴；
> （三）终止或者解除劳动合同时，应当享受的一次性伤残就业补助金。

### 节点与边

- `ELABORATES` `gsbxtl:36` → `shbxf:39` · `{"source_article": "gsbxtl:36", "reason": "《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。", "confidence": 0.82}`
- `ELABORATES` `shbxf:39` → `gsbxtl:33` · `{"source_article": "shbxf:39", "reason": "《社会保险法》第三十九条明确将治疗工伤期间的工资福利列为由用人单位支付的费用，细化了《工伤保险条例》第三十三条关于停工留薪期原工资福利待遇由所在单位按月支付的规定，属于对支付主体和费用范围的具体执行性规定，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `shbxf:39` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:39", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「因工伤发生的下列费用」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `ABOUT` `shbxf:39` → `Concept:伤残津贴` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「五级、六级伤残职工按月领取的伤残津贴」
  - 节点 `{"label": "Concept", "name": "伤残津贴", "aliases": []}`
- `ABOUT` `shbxf:39` → `Concept:一次性伤残就业补助金` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 3, "role": "main"}`
  - 证据「一次性伤残就业补助金」
  - 节点 `{"label": "Concept", "name": "一次性伤残就业补助金", "aliases": []}`
- `APPLIES_WHEN` `shbxf:39` → `Situation:劳动者治疗工伤期间` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「治疗工伤期间的工资福利」
  - 节点 `{"label": "Situation", "name": "劳动者治疗工伤期间", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:39` → `Situation:劳动者五级、六级伤残` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「五级、六级伤残职工按月领取的伤残津贴」
  - 节点 `{"label": "Situation", "name": "劳动者五级、六级伤残", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:39` → `Situation:劳动者终止或解除劳动合同` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「终止或者解除劳动合同时」
  - 节点 `{"label": "Situation", "name": "劳动者终止或解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:39` → `Consequence:用人单位支付治疗工伤期间工资福利` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 1, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「治疗工伤期间的工资福利」
  - 节点 `{"label": "Consequence", "name": "用人单位支付治疗工伤期间工资福利", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `shbxf:39` → `Consequence:用人单位按月支付五级、六级伤残津贴` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 2, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「五级、六级伤残职工按月领取的伤残津贴」
  - 节点 `{"label": "Consequence", "name": "用人单位按月支付五级、六级伤残津贴", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `shbxf:39` → `Consequence:用人单位支付一次性伤残就业补助金` · `{"source_article": "shbxf:39", "paragraph": 1, "item": 3, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当享受的一次性伤残就业补助金」
  - 节点 `{"label": "Consequence", "name": "用人单位支付一次性伤残就业补助金", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `shbxf:39` · B `gsbxtl:36` · shbxf:39 cross 第 1 位（0.8689）、gsbxtl:36 cross 第 1 位（0.8689） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。
- A `shbxf:39` · B `ldhtf_ssl:23` · shbxf:39 cross 第 2 位（0.8406） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举用人单位应支付的工伤费用，B条规定依法终止工伤职工劳动合同时除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金。两者主题相关但规范内容不同：A未规定终止劳动合同的支付义务，B也未细化或执行A的具体列举，且不存在违反A条行为规范的罚则，故无法确立替代、细化或制裁关系。
- A `shbxf:39` · B `gsbxtl:30` · shbxf:39 cross 第 3 位（0.8385） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位支付的工伤费用范围，B条规定工伤医疗待遇及基金支付规则，二者主题相关但内容互补，不存在替代、细化或罚则关系。
- A `shbxf:39` · B `gsbxtl:35` · shbxf:39 cross 第 4 位（0.8289） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位对五级、六级伤残等特定工伤费用承担支付责任，B条规定一级至四级伤残职工从工伤保险基金享受一次性伤残补助金、伤残津贴等待遇，二者针对不同伤残等级和不同支付主体，内容互补且无冲突，不存在替代、细化或罚则关系。
- A `shbxf:39` · B `gsbxtl:65` · shbxf:39 cross 第 5 位（0.8261） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位对工伤职工应支付的费用范围，B条规定公务员及参照公务员法管理人员的工伤费用由所在单位支付并授权制定具体办法。两者主题相关但规范对象不同，B条未细化A条的具体内容，A条也未规定违反B条的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `gsbxtl:14` · B `shbxf:39` · gsbxtl:14 cross 第 3 位（0.7825） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定的情形，B条规定工伤费用中由用人单位支付的项目，二者主题不同且无引用或冲突，B并非对A的罚则或细化，A也不替代B。
- A `gsbxtl:15` · B `shbxf:39` · gsbxtl:15 cross 第 3 位（0.8251） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇范围，B条规定因工伤由用人单位支付的费用项目；两者主题相关但无显式引用，且不构成一方细化另一方的程序、要件或标准，也无罚则与行为规范的对应关系。
- A `gsbxtl:16` · B `shbxf:39` · gsbxtl:16 cross 第 5 位（0.7410） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除条件；B条规定工伤费用中由用人单位支付的项目，属于工伤保险待遇支付规则。两者主题不同，既无替代关系，也无程序或要件上的细化关系，B条更未规定违反A条排除条件的法律责任或罚则，无法确立连边。
- A `gsbxtl:17` · B `shbxf:39` · gsbxtl:17 cross 第 4 位（0.7738） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请时限及逾期申请时用人单位负担相关费用的后果，B条规定由用人单位支付的工伤费用项目；二者主题相关但规范内容不同，A的逾期申请费用负担并非对B所列支付义务的罚则，B也未细化A的申请程序，无法确立所给三种关系。
- A `gsbxtl:32` · B `shbxf:39` · gsbxtl:32 cross 第 2 位（0.7847） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付，B条规定用人单位支付治疗工伤期间工资福利、五级六级伤残津贴及一次性伤残就业补助金。两条分属基金支付与用人单位支付的不同费用项目，主题相关但无替代、细化或罚则关系，无法确立连边。
- A `gsbxtl:33` · B `shbxf:39` · gsbxtl:33 cross 第 3 位（0.7875） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十九条明确将治疗工伤期间的工资福利列为由用人单位支付的费用，细化了《工伤保险条例》第三十三条关于停工留薪期原工资福利待遇由所在单位按月支付的规定，属于对支付主体和费用范围的具体执行性规定，二者不冲突。
- A `gsbxtl:37` · B `shbxf:39` · gsbxtl:37 cross 第 1 位（0.8221） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定七至十级伤残的一次性工伤医疗补助金和一次性伤残就业补助金由基金和用人单位分别支付，并授权省级政府规定具体标准；B条概括规定用人单位应支付终止或解除劳动合同时的一次性伤残就业补助金。两者在一次性伤残就业补助金支付主体上表述一致，B条未增添程序、要件或标准以细化A条，A条也未规定违反B条的法律责任，且不存在新旧法对同一事项规定不一致的替代关系，故无法确立所给三种关系。
- A `gsbxtl:62` · B `shbxf:39` · gsbxtl:62 liability 第 8 位（0.7845） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（工伤保险条例第六十二条）规定未参保用人单位的补缴、滞纳金、罚款责任，以及未参保期间工伤费用由用人单位按条例项目和标准支付；B条（社会保险法第三十九条）列举因工伤由用人单位支付的费用项目。二者主题相关但规范内容不同：A条针对未参保的违法后果与费用承担主体，B条针对已参保情形下用人单位法定分担的费用范围，不存在同一事项上新旧法不一致的替代关系，B条也未细化A条的程序或要件，A条罚则亦非针对B条所列支付义务的违反，故无法确立所给三类关系。

## 《社会保险法》第四十一条 · `shbxf:41`

入样依据：C16。

### 原文

> 第四十一条 职工所在用人单位未依法缴纳工伤保险费，发生工伤事故的，由用人单位支付工伤保险待遇。用人单位不支付的，从工伤保险基金中先行支付。
> 从工伤保险基金中先行支付的工伤保险待遇应当由用人单位偿还。用人单位不偿还的，社会保险经办机构可以依照本法第六十三条的规定追偿。

### 节点与边

- `NEXT_STEP` `Procedure:工伤保险待遇核定` → `Procedure:社会保险费征缴` · `{"condition": "基金先行支付后用人单位不偿还，依法追偿", "source_article": "shbxf:41", "source_articles": ["shbxf:41"], "paragraph": 2, "item": null}`
  - 证据「从工伤保险基金中先行支付的工伤保险待遇应当由用人单位偿还。用人单位不偿还的，社会保险经办机构可以依照本法第六十三条的规定追偿。」
  - 节点 `{"label": "Procedure", "name": "工伤保险待遇核定", "aliases": ["核定工伤保险待遇"]}`
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": ["补缴社会保险费", "责令限期缴纳", "追偿"]}`
- `ABOUT` `shbxf:41` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": []}`
- `ABOUT` `shbxf:41` → `Concept:工伤保险基金先行支付` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「从工伤保险基金中先行支付」
  - 节点 `{"label": "Concept", "name": "工伤保险基金先行支付", "aliases": ["从工伤保险基金中先行支付"]}`
- `APPLIES_WHEN` `shbxf:41` → `Situation:用人单位未参加工伤保险职工发生工伤` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「职工所在用人单位未依法缴纳工伤保险费，发生工伤事故的」
  - 节点 `{"label": "Situation", "name": "用人单位未参加工伤保险职工发生工伤", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `shbxf:41` → `Situation:用人单位不支付工伤保险待遇` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位不支付的」
  - 节点 `{"label": "Situation", "name": "用人单位不支付工伤保险待遇", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `shbxf:41` → `Situation:用人单位不偿还先行支付待遇` · `{"source_article": "shbxf:41", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位不偿还的」
  - 节点 `{"label": "Situation", "name": "用人单位不偿还先行支付待遇", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `shbxf:41` → `Consequence:用人单位支付工伤保险待遇` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位支付工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "用人单位支付工伤保险待遇", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `shbxf:41` → `Consequence:工伤保险基金先行支付工伤保险待遇` · `{"source_article": "shbxf:41", "paragraph": 1, "item": null, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「从工伤保险基金中先行支付」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金先行支付工伤保险待遇", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `shbxf:41` → `Consequence:用人单位偿还先行支付工伤保险待遇` · `{"source_article": "shbxf:41", "paragraph": 2, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「应当由用人单位偿还」
  - 节点 `{"label": "Consequence", "name": "用人单位偿还先行支付工伤保险待遇", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `shbxf:41` → `Procedure:社会保险费征缴` · `{"source_article": "shbxf:41", "paragraph": 2, "item": null}`
  - 证据「依照本法第六十三条的规定追偿」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": ["补缴社会保险费", "责令限期缴纳", "追偿"]}`

### 法条对候选判定

- A `shbxf:41` · B `gsbxtl:10` · shbxf:41 cross 第 1 位（0.8579） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制；B条规定用人单位应当按时缴纳工伤保险费及缴费数额计算方式。二者虽同涉工伤保险费缴纳，但A并未明确规定违反B缴费义务的法律责任或罚则，B也未细化A的先行支付或追偿程序，不存在替代、细化或制裁关系。
- A `shbxf:41` · B `gsbxtl:62` · shbxf:41 cross 第 2 位（0.8519）、gsbxtl:62 cross 第 1 位（0.8519）、gsbxtl:62 liability 第 2 位（0.8519） · `NONE` `A->B` · 置信度 0.82 · `model_none`。A条（社会保险法第41条）规定用人单位未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制；B条第2款（工伤保险条例第62条）规定应参保未参保单位职工发生工伤时由该单位按条例标准支付费用。二者主题相近但属不同法规对未参保情形支付责任的平行规定，B条并非对A条行为规范设定罚则或赔偿后果（其第1款罚则针对未参保及欠缴行为，而非违反A条），A条也未细化B条程序要件，不构成SANCTIONS、ELABORATES或SUPERSEDES。
- A `shbxf:41` · B `gsbxtl:30` · shbxf:41 cross 第 3 位（0.8145） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制；B条规定工伤医疗待遇的享受条件、就医机构、基金支付范围与标准。两者主题相关但规范事项不同，A未细化或执行B，B也未规定违反A义务的罚则，且不存在同一事项上新旧法不一致的替代关系。
- A `shbxf:41` · B `gsbxtl:17` · shbxf:41 cross 第 4 位（0.7912）、gsbxtl:17 cross 第 2 位（0.7912） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定未参保时工伤保险待遇由用人单位支付及基金先行支付后的追偿；B条规定工伤认定申请时限及逾期申请期间费用由用人单位负担。两者主题不同，无显式引用，且不构成细化、替代或罚则关系。
- A `shbxf:41` · B `gsbxtl:3` · shbxf:41 cross 第 5 位（0.7896） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未缴工伤保险费时的待遇支付及基金先行支付、追偿机制；B条规定工伤保险费征缴适用《社会保险费征缴暂行条例》的相关征缴规定。两者主题不同，B不细化A的先行支付或追偿程序，A也不构成对B征缴规定的罚则，且无显式引用或冲突，无法确立所列关系。
- A `gsbxtl:4` · B `shbxf:41` · gsbxtl:4 cross 第 2 位（0.7532） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制。两者主题相关但规范内容不同，B并非对A某具体义务的罚则或赔偿，也未细化A的程序或要件，且无显式引用或冲突，不能确立所给关系。
- A `gsbxtl:32` · B `shbxf:41` · gsbxtl:32 cross 第 5 位（0.7252） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付；B条规定用人单位未依法缴费时由用人单位支付待遇、基金先行支付及追偿。两者主题相关但规范对象不同，B未细化A的辅助器具支付程序或标准，A也未规定违反B的法律责任，不存在替代、细化或罚则指向关系。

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

## 《社会保险法》第四十五条 · `shbxf:45`

入样依据：C18。

### 原文

> 第四十五条 失业人员符合下列条件的，从失业保险基金中领取失业保险金：
> （一）失业前用人单位和本人已经缴纳失业保险费满一年的；
> （二）非因本人意愿中断就业的；
> （三）已经进行失业登记，并有求职要求的。

### 节点与边

- `ELABORATES` `shbxf:45` → `ldf:73` · `{"source_article": "shbxf:45", "reason": "《社会保险法》第四十五条在《劳动法》第七十三条第一款第四项将失业列为享受社会保险待遇情形的基础上，具体规定了领取失业保险金所需的三项条件（缴费满一年、非因本人意愿中断就业、已失业登记并有求职要求），属于对失业社会保险待遇条件的具体化，且两条不冲突。", "confidence": 0.86}`
- `ABOUT` `shbxf:45` → `Concept:失业保险金` · `{"source_article": "shbxf:45", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「失业保险金」
  - 节点 `{"label": "Concept", "name": "失业保险金", "aliases": ["失业保险待遇"]}`
- `ABOUT` `shbxf:45` → `Concept:失业保险` · `{"source_article": "shbxf:45", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「失业保险基金」
  - 节点 `{"label": "Concept", "name": "失业保险", "aliases": []}`
- `APPLIES_WHEN` `shbxf:45` → `Situation:失业前用人单位和本人缴纳失业保险费满一年` · `{"source_article": "shbxf:45", "paragraph": 1, "item": 1, "actors": ["劳动者", "用人单位"]}`
  - 证据「失业前用人单位和本人已经缴纳失业保险费满一年的」
  - 节点 `{"label": "Situation", "name": "失业前用人单位和本人缴纳失业保险费满一年", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `shbxf:45` → `Situation:非因本人意愿中断就业` · `{"source_article": "shbxf:45", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「非因本人意愿中断就业的」
  - 节点 `{"label": "Situation", "name": "非因本人意愿中断就业", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:45` → `Situation:劳动者已进行失业登记并有求职要求` · `{"source_article": "shbxf:45", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「已经进行失业登记，并有求职要求的」
  - 节点 `{"label": "Situation", "name": "劳动者已进行失业登记并有求职要求", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:45` → `Consequence:失业保险基金向失业人员发放失业保险金` · `{"source_article": "shbxf:45", "paragraph": 1, "item": null, "bearers": ["失业保险基金"], "polarity": "positive"}`
  - 证据「从失业保险基金中领取失业保险金」
  - 节点 `{"label": "Consequence", "name": "失业保险基金向失业人员发放失业保险金", "aliases": [], "bearers": ["失业保险基金"]}`
- `GOVERNS` `shbxf:45` → `Procedure:失业登记` · `{"source_article": "shbxf:45", "paragraph": 1, "item": 3}`
  - 证据「已经进行失业登记」
  - 节点 `{"label": "Procedure", "name": "失业登记", "aliases": []}`
- `GOVERNS` `shbxf:45` → `Procedure:失业保险金申领` · `{"source_article": "shbxf:45", "paragraph": 1, "item": null}`
  - 证据「领取失业保险金」
  - 节点 `{"label": "Procedure", "name": "失业保险金申领", "aliases": ["领取失业保险金"]}`

### 法条对候选判定

- A `shbxf:45` · B `ldf:73` · shbxf:45 cross 第 1 位（0.7559） · `ELABORATES` `A->B` · 置信度 0.86 · `accepted`。《社会保险法》第四十五条在《劳动法》第七十三条第一款第四项将失业列为享受社会保险待遇情形的基础上，具体规定了领取失业保险金所需的三项条件（缴费满一年、非因本人意愿中断就业、已失业登记并有求职要求），属于对失业社会保险待遇条件的具体化，且两条不冲突。
- A `shbxf:45` · B `ldf:72` · shbxf:45 cross 第 2 位（0.7053） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定领取失业保险金的具体条件，B条规定用人单位和劳动者参加社会保险、缴纳社会保险费的一般义务。两者主题相关但规范内容不同：A条并未细化或执行B条，B条也未规定违反A条条件的法律责任或罚则，且不存在同一事项上新旧法不一致的替代关系。
- A `shbxf:45` · B `ldf:70` · shbxf:45 cross 第 3 位（0.6976） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定领取失业保险金的具体条件，B条仅宣示国家建立社会保险制度的原则性目标，二者为原则与具体制度的关系，但B条并非A条所细化或执行的基础条文，A条也未明确指向B条；两条不冲突，不构成替代，亦无罚则指向行为规范，故无法确立所列关系。
- A `shbxf:45` · B `gsbxtl:15` · shbxf:45 cross 第 4 位（0.6906） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条规定失业保险金领取条件，B条规定视同工伤的情形及待遇，二者分属不同社会保险事项，无引用、替代或罚则关系，主题与规范内容均不相关。
- A `shbxf:45` · B `gsbxtl:42` · shbxf:45 cross 第 5 位（0.6883） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取条件，B条规定停止享受工伤保险待遇的情形，分属不同险种和不同待遇，主题与规范对象均不同，不存在替代、细化或罚则指向关系。

## 《社会保险法》第四十六条 · `shbxf:46`

入样依据：C18。

### 原文

> 第四十六条 失业人员失业前用人单位和本人累计缴费满一年不足五年的，领取失业保险金的期限最长为十二个月；累计缴费满五年不足十年的，领取失业保险金的期限最长为十八个月；累计缴费十年以上的，领取失业保险金的期限最长为二十四个月。重新就业后，再次失业的，缴费时间重新计算，领取失业保险金的期限与前次失业应当领取而尚未领取的失业保险金的期限合并计算，最长不超过二十四个月。

### 节点与边

- `ABOUT` `shbxf:46` → `Concept:失业保险金` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「领取失业保险金的期限」
  - 节点 `{"label": "Concept", "name": "失业保险金", "aliases": ["失业保险待遇"]}`
- `ABOUT` `shbxf:46` → `Concept:失业保险金领取期限` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「领取失业保险金的期限最长为十二个月」
  - 节点 `{"label": "Concept", "name": "失业保险金领取期限", "aliases": []}`
- `APPLIES_WHEN` `shbxf:46` → `Situation:失业前累计缴费满一年不足五年` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「累计缴费满一年不足五年的」
  - 节点 `{"label": "Situation", "name": "失业前累计缴费满一年不足五年", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:46` → `Situation:失业前累计缴费满五年不足十年` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「累计缴费满五年不足十年的」
  - 节点 `{"label": "Situation", "name": "失业前累计缴费满五年不足十年", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:46` → `Situation:失业前累计缴费十年以上` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「累计缴费十年以上的」
  - 节点 `{"label": "Situation", "name": "失业前累计缴费十年以上", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:46` → `Situation:重新就业后再次失业` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「重新就业后，再次失业的」
  - 节点 `{"label": "Situation", "name": "重新就业后再次失业", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:46` → `Consequence:失业保险金领取期限最长为十二个月` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "bearers": ["失业保险基金"], "polarity": "positive"}`
  - 证据「领取失业保险金的期限最长为十二个月」
  - 节点 `{"label": "Consequence", "name": "失业保险金领取期限最长为十二个月", "aliases": [], "bearers": ["失业保险基金"]}`
- `PROVIDES` `shbxf:46` → `Consequence:失业保险金领取期限最长为十八个月` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "bearers": ["失业保险基金"], "polarity": "positive"}`
  - 证据「领取失业保险金的期限最长为十八个月」
  - 节点 `{"label": "Consequence", "name": "失业保险金领取期限最长为十八个月", "aliases": [], "bearers": ["失业保险基金"]}`
- `PROVIDES` `shbxf:46` → `Consequence:失业保险金领取期限最长为二十四个月` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "bearers": ["失业保险基金"], "polarity": "positive"}`
  - 证据「领取失业保险金的期限最长为二十四个月」
  - 节点 `{"label": "Consequence", "name": "失业保险金领取期限最长为二十四个月", "aliases": [], "bearers": ["失业保险基金"]}`
- `PROVIDES` `shbxf:46` → `Consequence:合并计算领取期限最长不超过二十四个月` · `{"source_article": "shbxf:46", "paragraph": 1, "item": null, "bearers": ["失业保险基金"], "polarity": "positive"}`
  - 证据「领取失业保险金的期限与前次失业应当领取而尚未领取的失业保险金的期限合并计算，最长不超过二十四个月」
  - 节点 `{"label": "Consequence", "name": "合并计算领取期限最长不超过二十四个月", "aliases": [], "bearers": ["失业保险基金"]}`

### 法条对候选判定

- A `shbxf:46` · B `gsbxtl:33` · shbxf:46 cross 第 1 位（0.7275） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条规定失业保险金领取期限与缴费年限的关系，B条规定工伤停工留薪期待遇及期限，二者分属失业保险与工伤保险不同事项，无引用、替代或罚则关系，无法确立连边。
- A `shbxf:46` · B `gsbxtl:36` · shbxf:46 cross 第 2 位（0.6947） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取期限与缴费年限的关系，B条规定五级、六级工伤职工的伤残待遇及解除劳动关系后的补助，二者分属失业保险与工伤保险不同事项，无引用、替代或罚则关系。
- A `shbxf:46` · B `ldf:73` · shbxf:46 cross 第 3 位（0.6873） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定失业保险金领取期限的具体计算标准，B条概括规定劳动者在失业等情形下依法享受社会保险待遇，并明确待遇条件和标准由法律、法规规定。二者为不同事项的具体规定与原则性规定，B条未明示引用A条，A条亦非对B条的程序、要件或标准的细化执行，且不存在冲突或替代关系，无法确立连边。
- A `shbxf:46` · B `ldf:100` · shbxf:46 cross 第 4 位（0.6868） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定失业保险金领取期限的计算规则，B条规定用人单位不缴纳社保费时劳动行政部门的责令缴纳及滞纳金责任，二者主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `shbxf:46` · B `ldhtf:45` · shbxf:46 cross 第 5 位（0.6844） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取期限与缴费年限的对应关系，B条规定劳动合同期满时因第四十二条情形而续延终止。两者主题不同，无引用、无冲突，也不构成罚则或细化关系。

## 《社会保险法》第五十条 · `shbxf:50`

入样依据：C18。

### 原文

> 第五十条 用人单位应当及时为失业人员出具终止或者解除劳动关系的证明，并将失业人员的名单自终止或者解除劳动关系之日起十五日内告知社会保险经办机构。
> 失业人员应当持本单位为其出具的终止或者解除劳动关系的证明，及时到指定的公共就业服务机构办理失业登记。
> 失业人员凭失业登记证明和个人身份证明，到社会保险经办机构办理领取失业保险金的手续。失业保险金领取期限自办理失业登记之日起计算。

### 节点与边

- `NEXT_STEP` `Procedure:失业登记` → `Procedure:失业保险金申领` · `{"condition": "凭失业登记证明和身份证明申领", "source_article": "shbxf:50", "source_articles": ["shbxf:50"], "paragraph": 3, "item": null}`
  - 证据「失业人员凭失业登记证明和个人身份证明，到社会保险经办机构办理领取失业保险金的手续。失业保险金领取期限自办理失业登记之日起计算。」
  - 节点 `{"label": "Procedure", "name": "失业登记", "aliases": []}`
  - 节点 `{"label": "Procedure", "name": "失业保险金申领", "aliases": ["领取失业保险金"]}`
- `ABOUT` `shbxf:50` → `Concept:失业保险金领取期限` · `{"source_article": "shbxf:50", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「失业保险金领取期限自办理失业登记之日起计算」
  - 节点 `{"label": "Concept", "name": "失业保险金领取期限", "aliases": []}`
- `ABOUT` `shbxf:50` → `Concept:劳动合同解除或终止证明` · `{"source_article": "shbxf:50", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「终止或者解除劳动关系的证明」
  - 节点 `{"label": "Concept", "name": "劳动合同解除或终止证明", "aliases": []}`
- `APPLIES_WHEN` `shbxf:50` → `Situation:用人单位解除或终止劳动合同` · `{"source_article": "shbxf:50", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位应当及时为失业人员出具终止或者解除劳动关系的证明」
  - 节点 `{"label": "Situation", "name": "用人单位解除或终止劳动合同", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `shbxf:50` → `Situation:劳动者终止或解除劳动合同` · `{"source_article": "shbxf:50", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「失业人员应当持本单位为其出具的终止或者解除劳动关系的证明」
  - 节点 `{"label": "Situation", "name": "劳动者终止或解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `shbxf:50` → `Situation:劳动者已进行失业登记并有求职要求` · `{"source_article": "shbxf:50", "paragraph": 3, "item": null, "actors": ["劳动者"]}`
  - 证据「失业人员凭失业登记证明和个人身份证明」
  - 节点 `{"label": "Situation", "name": "劳动者已进行失业登记并有求职要求", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `shbxf:50` → `Consequence:用人单位出具解除或终止劳动合同证明` · `{"source_article": "shbxf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「用人单位应当及时为失业人员出具终止或者解除劳动关系的证明」
  - 节点 `{"label": "Consequence", "name": "用人单位出具解除或终止劳动合同证明", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `shbxf:50` → `Consequence:用人单位告知社会保险经办机构失业人员名单` · `{"source_article": "shbxf:50", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「将失业人员的名单自终止或者解除劳动关系之日起十五日内告知社会保险经办机构」
  - 节点 `{"label": "Consequence", "name": "用人单位告知社会保险经办机构失业人员名单", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `shbxf:50` → `Consequence:劳动者办理失业登记` · `{"source_article": "shbxf:50", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「及时到指定的公共就业服务机构办理失业登记」
  - 节点 `{"label": "Consequence", "name": "劳动者办理失业登记", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `shbxf:50` → `Consequence:劳动者办理领取失业保险金手续` · `{"source_article": "shbxf:50", "paragraph": 3, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「到社会保险经办机构办理领取失业保险金的手续」
  - 节点 `{"label": "Consequence", "name": "劳动者办理领取失业保险金手续", "aliases": [], "bearers": ["劳动者"]}`
- `GOVERNS` `shbxf:50` → `Procedure:失业登记` · `{"source_article": "shbxf:50", "paragraph": 2, "item": null}`
  - 证据「办理失业登记」
  - 节点 `{"label": "Procedure", "name": "失业登记", "aliases": []}`
- `GOVERNS` `shbxf:50` → `Procedure:失业保险金申领` · `{"source_article": "shbxf:50", "paragraph": 3, "item": null}`
  - 证据「办理领取失业保险金的手续」
  - 节点 `{"label": "Procedure", "name": "失业保险金申领", "aliases": ["领取失业保险金"]}`

### 法条对候选判定

- A `ldhtf:50` · B `shbxf:50` · ldhtf:50 cross 第 2 位（0.7871）、shbxf:50 cross 第 1 位（0.7871） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位解除或终止劳动合同时出具证明并办理档案和社保转移，B条规定用人单位出具终止或解除劳动关系证明并告知社保经办机构、失业人员办理失业登记及领取失业保险金手续。两条虽均涉及解除或终止劳动关系证明，但分别服务于劳动合同管理和失业保险待遇，内容互补而非冲突，不存在替代关系；B条未明确指向A条，也未增添A条的程序、要件或标准以细化执行A条，故不构成ELABORATES；B条未规定违反A条义务的法律责任或罚则，故不构成SANCTIONS。
- A `shbxf:50` · B `ldhtf_ssl:5` · shbxf:50 cross 第 2 位（0.7261） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位出具终止或解除劳动关系证明、告知名单及失业人员办理失业登记和领取失业保险金的程序；B条规定用工一个月内经书面通知劳动者不订立书面合同时用人单位可终止劳动关系及无需支付经济补偿。两者主题不同，B不细化A的程序，A也不规定违反B的法律责任，无法确立所给关系。
- A `shbxf:50` · B `gsbxtl:20` · shbxf:50 cross 第 3 位（0.7251） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条规定用人单位出具终止或解除劳动关系证明、告知名单及失业人员办理失业登记和领取失业保险金手续；B条规定工伤认定决定的作出时限、中止和回避。两者分属失业保险与工伤认定不同事项，无引用、替代或罚则关系，无法确立连边。
- A `shbxf:50` · B `gsbxtl:17` · shbxf:50 cross 第 4 位（0.7176） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位出具终止或解除劳动关系证明、告知名单及失业人员办理失业登记和领取失业保险金手续；B条规定工伤认定申请时限及逾期申请的费用负担。两者分属失业保险与工伤保险不同事项，无显式引用，内容不冲突也不构成程序细化或罚则，无法确立连边。
- A `shbxf:50` · B `ldf:73` · shbxf:50 cross 第 5 位（0.7120） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条具体规定用人单位出具证明、告知名单及失业人员办理失业登记和领取失业保险金的程序，B条概括规定劳动者在失业等情形下依法享受社会保险待遇。两者主题相关但无显式引用，且A条未细化或执行B条关于享受待遇条件与标准的规定，也不存在替代或罚则关系。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:50", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "失业登记", "role": "main", "paragraph": 2, "item": null, "evidence": "办理失业登记"}}`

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

## 《社会保险法》第六十三条 · `shbxf:63`

入样依据：C16。

### 原文

> 第六十三条 用人单位未按时足额缴纳社会保险费的，由社会保险费征收机构责令其限期缴纳或者补足。
> 用人单位逾期仍未缴纳或者补足社会保险费的，社会保险费征收机构可以向银行和其他金融机构查询其存款账户；并可以申请县级以上有关行政部门作出划拨社会保险费的决定，书面通知其开户银行或者其他金融机构划拨社会保险费。用人单位账户余额少于应当缴纳的社会保险费的，社会保险费征收机构可以要求该用人单位提供担保，签订延期缴费协议。
> 用人单位未足额缴纳社会保险费且未提供担保的，社会保险费征收机构可以申请人民法院扣押、查封、拍卖其价值相当于应当缴纳社会保险费的财产，以拍卖所得抵缴社会保险费。

### 节点与边

- `NEXT_STEP` `Procedure:社会保险费征缴` → `Procedure:强制执行` · `{"condition": "未足额缴纳且未提供担保，申请法院扣押、查封、拍卖", "source_article": "shbxf:63", "source_articles": ["shbxf:63"], "paragraph": 3, "item": null}`
  - 证据「用人单位未足额缴纳社会保险费且未提供担保的，社会保险费征收机构可以申请人民法院扣押、查封、拍卖其价值相当于应当缴纳社会保险费的财产，以拍卖所得抵缴社会保险费。」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": ["补缴社会保险费", "责令限期缴纳", "追偿"]}`
  - 节点 `{"label": "Procedure", "name": "强制执行", "aliases": ["先予执行", "申请执行"]}`
- `ABOUT` `shbxf:63` → `Concept:延期缴费协议` · `{"source_article": "shbxf:63", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「签订延期缴费协议」
  - 节点 `{"label": "Concept", "name": "延期缴费协议", "aliases": []}`
- `APPLIES_WHEN` `shbxf:63` → `Situation:用人单位未按时足额缴纳社会保险费` · `{"source_article": "shbxf:63", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位未按时足额缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位未按时足额缴纳社会保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `shbxf:63` → `Situation:用人单位逾期仍未缴纳或补足社会保险费` · `{"source_article": "shbxf:63", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位逾期仍未缴纳或者补足社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位逾期仍未缴纳或补足社会保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `shbxf:63` → `Situation:用人单位账户余额少于应缴社会保险费` · `{"source_article": "shbxf:63", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位账户余额少于应当缴纳的社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位账户余额少于应缴社会保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `shbxf:63` → `Situation:用人单位未足额缴纳社会保险费且未提供担保` · `{"source_article": "shbxf:63", "paragraph": 3, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位未足额缴纳社会保险费且未提供担保的」
  - 节点 `{"label": "Situation", "name": "用人单位未足额缴纳社会保险费且未提供担保", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `shbxf:63` → `Consequence:社会保险费征收机构申请划拨社会保险费` · `{"source_article": "shbxf:63", "paragraph": 2, "item": null, "bearers": ["社会保险费征收机构"], "polarity": "positive"}`
  - 证据「可以申请县级以上有关行政部门作出划拨社会保险费的决定」
  - 节点 `{"label": "Consequence", "name": "社会保险费征收机构申请划拨社会保险费", "aliases": [], "bearers": ["社会保险费征收机构"]}`
- `GOVERNS` `shbxf:63` → `Procedure:社会保险费征缴` · `{"source_article": "shbxf:63", "paragraph": 1, "item": null}`
  - 证据「责令其限期缴纳或者补足」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": ["补缴社会保险费", "责令限期缴纳", "追偿"]}`

### 法条对候选判定

- A `shbxf:63` · B `ldf:100` · shbxf:63 cross 第 1 位（0.8368） · `NONE` `A->B` · 置信度 0.82 · `model_none`。两条均规定用人单位未缴纳社会保险费时行政机关的追缴措施，但《社会保险法》第六十三条与《劳动法》第一百条属于不同法规对相似事项的平行规定，前者增加查询账户、划拨、担保、扣押拍卖等程序，后者规定责令限期缴纳和加收滞纳金；二者无显式引用，且追缴程序与滞纳金责任并不冲突，不构成一条细化另一条的程序要件关系，也不构成罚则对行为规范的制裁关系，故无法确立连边。
- A `shbxf:63` · B `gsbxtl:62` · shbxf:63 cross 第 2 位（0.7709） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（社会保险法第63条）规定社会保险费征收机构对未按时足额缴纳社会保险费的用人单位可责令限期缴纳或补足、查询存款账户、申请划拨、要求担保、申请法院扣押查封拍卖财产；B条（工伤保险条例第62条）规定用人单位未参加工伤保险的法律责任，包括责令限期参加、补缴工伤保险费、加收滞纳金、罚款，以及未参保期间职工发生工伤由用人单位按工伤保险待遇项目和标准支付费用。两条虽均涉及社会保险费缴纳，但A条针对一般社会保险费的征缴强制措施，B条针对未参加工伤保险的专门法律责任，二者规范对象和内容不同，不存在一条替代另一条、细化另一条或作为另一条罚则的关系，无法确立所列任一关系。
- A `shbxf:63` · B `gsbxtl:63` · shbxf:63 cross 第 3 位（0.7445） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A条规定用人单位未按时足额缴纳社保费时征收机构的追缴措施（责令限期缴纳、查询账户、划拨、担保、扣押拍卖等）；B条规定用人单位违反第十九条拒不协助事故调查核实时由社保行政部门责令改正并罚款。两者规范的行为不同，A并非B的法律责任或罚则，B也不细化或替代A，无法确立连边。
- A `shbxf:63` · B `jieshi2:19` · shbxf:63 cross 第 4 位（0.7412） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未按时足额缴纳社保费时征收机构的责令补缴、查询划拨、担保及强制执行措施；B条规定约定不缴社保无效及劳动者据此解除合同并主张经济补偿、补缴后返还补偿。二者主题相关但规范内容不同，B未细化A的征缴执行程序，A也未规定违反B所涉约定的法律责任，不构成替代、细化或罚则关系。
- A `shbxf:63` · B `gsbxtl:10` · shbxf:63 cross 第 5 位（0.7331） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位未按时足额缴纳社会保险费时征收机构的追缴、查询划拨、担保及强制执行措施；B条规定用人单位按时缴纳工伤保险费的义务及缴费数额计算方式。二者虽均涉及社会保险费缴纳，但A条并非对B条行为规范的法律责任或罚则，也未细化B条的缴费义务或计算标准，属于不同事项的平行规定，无法确立所给三种关系。
- A `shbxf:90` · B `shbxf:63` · shbxf:90 liability 第 8 位（0.7693） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的责任，B条规定用人单位未按时足额缴费的征缴措施；两者行为主体与规范事项不同，A并非对B行为规范的罚则，B也未细化A，且无替代关系。

### 丢弃、格式规范化和请求异常

- `{"article": "shbxf:63", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "社会保险费征缴", "role": "main", "paragraph": 1, "item": null, "evidence": "社会保险费征收机构责令其限期缴纳或者补足"}}`
- `{"article": "shbxf:63", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "社会保险费征收机构责令用人单位限期缴纳或补足", "bearers": ["社会保险费征收机构"], "polarity": "positive", "paragraph": 1, "item": null, "evidence": "由社会保险费征收机构责令其限期缴纳或者补足"}}`
- `{"article": "shbxf:63", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "社会保险费征收机构向银行查询用人单位存款账户", "bearers": ["社会保险费征收机构"], "polarity": "positive", "paragraph": 2, "item": null, "evidence": "社会保险费征收机构可以向银行和其他金融机构查询其存款账户"}}`
- `{"article": "shbxf:63", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "社会保险费征收机构申请扣押查封拍卖财产抵缴", "bearers": ["社会保险费征收机构"], "polarity": "positive", "paragraph": 3, "item": null, "evidence": "社会保险费征收机构可以申请人民法院扣押、查封、拍卖其价值相当于应当缴纳社会保险费的财产"}}`

## 《社会保险法》第九十条 · `shbxf:90`

入样依据：原 40 条抽样。

### 原文

> 第九十条 社会保险费征收机构擅自更改社会保险费缴费基数、费率，导致少收或者多收社会保险费的，由有关行政部门责令其追缴应当缴纳的社会保险费或者退还不应当缴纳的社会保险费；对直接负责的主管人员和其他直接责任人员依法给予处分。

### 节点与边

- `SANCTIONS` `shbxf:90` → `shbxf:61` · `{"source_article": "shbxf:90", "reason": "第九十条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收社会保险费的行为，规定责令追缴或退还及对责任人员处分的法律后果；第六十一条规定征收机构应依法按时足额征收并定期告知的义务，第九十条正是对违反该征收义务行为的罚则。", "confidence": 0.9}`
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

- A `shbxf:90` · B `ldf:100` · shbxf:90 cross 第 1 位（0.7622） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的情形，罚则为责令追缴或退还并对责任人员处分；B条规制用人单位无故不缴纳社会保险费的情形，罚则为责令限期缴纳及逾期加收滞纳金。两条行为主体、违法行为和法律责任均不同，不存在罚则指向另一条行为规范的关系，也不构成替代或细化。
- A `shbxf:90` · B `gsbxtl:57` · shbxf:90 cross 第 2 位（0.7336） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴/退还及处分责任；B规定社会保险行政部门工作人员在工伤认定中的违法情形及处分/刑事责任。两者主体、行为领域和规范内容均不同，不存在替代、细化或罚则指向行为规范的关系。
- A `shbxf:90` · B `gsbxtl:58` · shbxf:90 cross 第 3 位（0.7312） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率的行为并规定追缴/退还及处分；B条规制经办机构未保存记录、不按规定核定待遇、收受财物等行为并规定责令改正、处分、刑事责任及赔偿责任。两者行为主体与行为类型不同，B并非对A所定义务的罚则，A亦非B的行为规范，且无显式引用或替代关系。
- A `shbxf:90` · B `gsbxtl:63` · shbxf:90 cross 第 4 位（0.7201） · `NONE` `A->B` · 置信度 0.97 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；B规定用人单位拒不协助事故调查核实的责令改正与罚款。两者行为主体、义务内容和法律责任均不同，不存在替代、细化或罚则指向行为规范的关系。
- A `shbxf:90` · B `gsbxtl:60` · shbxf:90 cross 第 5 位（0.7198） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A规定社会保险费征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；B规定骗取工伤保险待遇或基金支出的退还、罚款及刑事责任。两者行为主体与违法行为不同，不存在罚则指向对方行为规范的关系，也无替代或细化关系。
- A `shbxf:90` · B `shbxf:89` · shbxf:90 liability 第 1 位（0.8196） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收费用的追缴、退还及处分责任；B条针对社会保险经办机构及其工作人员未履行职责、未存入财政专户、克扣待遇、丢失篡改记录等行为的责令改正、赔偿及处分责任。两条均为同一法规中的法律责任条款，规制主体和行为类型不同，不存在罚则指向另一条行为规范的制裁关系，也不构成替代或细化关系。
- A `shbxf:90` · B `shbxf:62` · shbxf:90 liability 第 2 位（0.8037） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第九十条针对征收机构擅自更改缴费基数、费率的追缴、退还及处分责任；第六十二条针对用人单位未申报时按上月缴费额110%确定应缴数额及补办结算。两者行为主体与规范内容不同，第九十条并非对第六十二条行为规范的法律责任规定，也不构成替代或细化关系。
- A `shbxf:90` · B `shbxf:86` · shbxf:90 liability 第 3 位（0.7862） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率的行为并规定追缴/退还及处分；B条规制用人单位未按时足额缴费并规定滞纳金和罚款。两条行为主体与义务内容不同，A并非B的法律责任罚则，B也非A的罚则，且无替代或细化关系。
- A `shbxf:90` · B `shbxf:91` · shbxf:90 liability 第 4 位（0.7823） · `NONE` `A->B` · 置信度 0.95 · `model_none`。第九十条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的行为及后果；第九十一条规制隐匿、转移、侵占、挪用社会保险基金或违规投资运营的行为及后果。两条均为同一法规中的法律责任条款，各自对应不同的行为规范，彼此之间不存在罚则指向行为规范的关系，也不构成替代或细化关系。
- A `shbxf:90` · B `shbxf:84` · shbxf:90 liability 第 5 位（0.7816） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规制社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的责任，B条规制用人单位不办理社会保险登记的责任，二者行为主体与义务内容均不同，不存在罚则指向行为规范的关系，也无替代或细化关系。
- A `shbxf:90` · B `shbxf:59` · shbxf:90 liability 第 6 位（0.7705） · `SANCTIONS` `A->B` · 置信度 0.55 · `low_confidence`。第九十条针对社会保险费征收机构擅自更改缴费基数、费率的行为规定了追缴、退还及处分等法律责任，而第五十九条第二款确立社会保险费统一征收的制度框架，擅自更改缴费基数、费率属于违反统一征收职责的行为，罚则指向该行为规范。
- A `shbxf:90` · B `shbxf:61` · shbxf:90 liability 第 7 位（0.7703） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第九十条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收社会保险费的行为，规定责令追缴或退还及对责任人员处分的法律后果；第六十一条规定征收机构应依法按时足额征收并定期告知的义务，第九十条正是对违反该征收义务行为的罚则。
- A `shbxf:90` · B `shbxf:63` · shbxf:90 liability 第 8 位（0.7693） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条针对社会保险费征收机构擅自更改缴费基数、费率导致少收或多收的责任，B条规定用人单位未按时足额缴费的征缴措施；两者行为主体与规范事项不同，A并非对B行为规范的罚则，B也未细化A，且无替代关系。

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

- A `shbxf:44` · B `gsbxtl:4` · shbxf:44 cross 第 4 位（0.7422）、gsbxtl:4 cross 第 4 位（0.7422） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定失业保险的参保与缴费义务，B条规定工伤保险的公示、安全生产遵守及工伤救治义务，二者分属不同险种和不同事项，无显式引用、无冲突，也不构成程序细化或罚则，无法确立连边。
- A `gsbxtl:4` · B `shbxf:33` · gsbxtl:4 cross 第 1 位（0.7694） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规及工伤救治义务；B条规定职工参保及用人单位缴费义务。两者主题相关但规范内容不同，无显式引用，不构成细化或替代；B条未规定违反A条义务的法律责任，不构成罚则关系。
- A `gsbxtl:4` · B `shbxf:41` · gsbxtl:4 cross 第 2 位（0.7532） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制。两者主题相关但规范内容不同，B并非对A某具体义务的罚则或赔偿，也未细化A的程序或要件，且无显式引用或冲突，不能确立所给关系。
- A `gsbxtl:4` · B `shbxf:36` · gsbxtl:4 cross 第 3 位（0.7516） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定用人单位公示参保情况、遵守安全生产法规、及时救治工伤职工的义务；B条规定工伤认定后享受待遇及认定鉴定应简捷方便。两者主题相关但无显式引用，且不构成程序细化、要件补充或罚则关系，无法确立连边。
- A `gsbxtl:4` · B `shbxf:23` · gsbxtl:4 cross 第 5 位（0.7355） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条（工伤保险条例第四条）规定用人单位工伤保险公示、安全生产与职业病防治义务及工伤及时救治义务；B条（社会保险法第二十三条）规定职工基本医疗保险的参保与缴费。两者分属工伤保险与基本医疗保险不同事项，无显式引用、无替代关系、无细化执行关系，B条亦未规定违反A条义务的法律责任，故无法确立连边。

## 《工伤保险条例》第十四条 · `gsbxtl:14`

入样依据：C14。

### 原文

> 第十四条 职工有下列情形之一的，应当认定为工伤：
> (一)在工作时间和工作场所内，因工作原因受到事故伤害的；
> (二)工作时间前后在工作场所内，从事与工作有关的预备性或者收尾性工作受到事故伤害的；
> (三)在工作时间和工作场所内，因履行工作职责受到暴力等意外伤害的；
> (四)患职业病的；
> (五)因工外出期间，由于工作原因受到伤害或者发生事故下落不明的；
> (六)在上下班途中，受到非本人主要责任的交通事故或者城市轨道交通、客运轮渡、火车事故伤害的；
> (七)法律、行政法规规定应当认定为工伤的其他情形。

### 节点与边

- `ELABORATES` `gsbxtl:14` → `shbxf:36` · `{"source_article": "gsbxtl:14", "reason": "《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。", "confidence": 0.85}`
- `ABOUT` `gsbxtl:14` → `Concept:职业病` · `{"source_article": "gsbxtl:14", "paragraph": 1, "item": 4, "role": "main"}`
  - 证据「患职业病」
  - 节点 `{"label": "Concept", "name": "职业病", "aliases": []}`
- `ABOUT` `gsbxtl:14` → `Concept:交通事故` · `{"source_article": "gsbxtl:14", "paragraph": 1, "item": 6, "role": "main"}`
  - 证据「交通事故」
  - 节点 `{"label": "Concept", "name": "交通事故", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:14` → `Situation:职工患职业病` · `{"source_article": "gsbxtl:14", "paragraph": 1, "item": 4, "actors": ["劳动者"]}`
  - 证据「患职业病的」
  - 节点 `{"label": "Situation", "name": "职工患职业病", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:14` → `Consequence:认定为工伤` · `{"source_article": "gsbxtl:14", "paragraph": 1, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「应当认定为工伤」
  - 节点 `{"label": "Consequence", "name": "认定为工伤", "aliases": [], "bearers": ["劳动者"]}`

### 法条对候选判定

- A `shbxf:36` · B `gsbxtl:14` · shbxf:36 cross 第 3 位（0.8369）、gsbxtl:14 cross 第 1 位（0.8369） · `ELABORATES` `B->A` · 置信度 0.85 · `accepted`。《工伤保险条例》第十四条具体列举了应当认定为工伤的七种情形，细化了《社会保险法》第三十六条中“因工作原因受到事故伤害或者患职业病”这一享受工伤保险待遇的前提要件，为工伤认定提供了可操作的标准，属于对基础条文的细化执行。
- A `gsbxtl:14` · B `shbxf:37` · gsbxtl:14 cross 第 2 位（0.8314） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定应当认定为工伤的情形，B条规定不认定为工伤的情形，二者分别从正反两面界定工伤认定范围，属于互补性规定，不存在替代、细化或罚则关系。
- A `gsbxtl:14` · B `shbxf:39` · gsbxtl:14 cross 第 3 位（0.7825） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定的情形，B条规定工伤费用中由用人单位支付的项目，二者主题不同且无引用或冲突，B并非对A的罚则或细化，A也不替代B。
- A `gsbxtl:14` · B `shbxf:43` · gsbxtl:14 cross 第 4 位（0.7785） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定应当认定为工伤的情形，B条规定停止享受工伤保险待遇的情形，二者分别涉及工伤认定与待遇停止，主题不同且无引用或冲突，不构成替代、细化或罚则关系。
- A `gsbxtl:14` · B `shbxf:38` · gsbxtl:14 cross 第 5 位（0.7737） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定的情形，B条规定工伤保险基金支付费用的范围，二者主题相关但分别规范认定与待遇支付，无显式引用、无程序或要件细化关系，也不存在违反行为规范的法律责任或替代关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:14", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "工伤认定", "role": "main", "paragraph": 1, "item": null, "evidence": "应当认定为工伤"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在工作时间和工作场所内因工作原因受到事故伤害", "actors": ["劳动者"], "paragraph": 1, "item": 1, "evidence": "在工作时间和工作场所内，因工作原因受到事故伤害的"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者工作时间前后在工作场所内从事预备性或收尾性工作受到事故伤害", "actors": ["劳动者"], "paragraph": 1, "item": 2, "evidence": "工作时间前后在工作场所内，从事与工作有关的预备性或者收尾性工作受到事故伤害的"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在工作时间和工作场所内因履行工作职责受到暴力等意外伤害", "actors": ["劳动者"], "paragraph": 1, "item": 3, "evidence": "在工作时间和工作场所内，因履行工作职责受到暴力等意外伤害的"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者因工外出期间因工作原因受到伤害或发生事故下落不明", "actors": ["劳动者"], "paragraph": 1, "item": 5, "evidence": "因工外出期间，由于工作原因受到伤害或者发生事故下落不明的"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在上下班途中受到非本人主要责任的交通事故等事故伤害", "actors": ["劳动者"], "paragraph": 1, "item": 6, "evidence": "在上下班途中，受到非本人主要责任的交通事故或者城市轨道交通、客运轮渡、火车事故伤害的"}}`
- `{"article": "gsbxtl:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者存在法律行政法规规定应当认定为工伤的其他情形", "actors": ["劳动者"], "paragraph": 1, "item": 7, "evidence": "法律、行政法规规定应当认定为工伤的其他情形"}}`

## 《工伤保险条例》第十五条 · `gsbxtl:15`

入样依据：原 40 条抽样。

### 原文

> 第十五条 职工有下列情形之一的，视同工伤：
> (一)在工作时间和工作岗位，突发疾病死亡或者在48小时之内经抢救无效死亡的；
> (二)在抢险救灾等维护国家利益、公共利益活动中受到伤害的；
> (三)职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发的。
> 职工有前款第(一)项、第(二)项情形的，按照本条例的有关规定享受工伤保险待遇；职工有前款第(三)项情形的，按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇。

### 节点与边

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

- A `shbxf:36` · B `gsbxtl:15` · shbxf:36 cross 第 1 位（0.8589）、gsbxtl:15 cross 第 1 位（0.8589） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第十五条在《社会保险法》第三十六条规定的工伤认定与工伤保险待遇框架下，具体列举了视同工伤的情形，并明确这些情形下享受工伤保险待遇的范围（第(三)项排除一次性伤残补助金），属于对工伤认定范围及待遇享受条件的具体细化，二者不冲突。
- A `shbxf:38` · B `gsbxtl:15` · shbxf:38 cross 第 2 位（0.8131）、gsbxtl:15 cross 第 4 位（0.8131） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付的具体费用项目，B条规定视同工伤的情形及相应待遇享受规则；两者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也不存在罚则与行为规范的关系，无法确立连边。
- A `shbxf:45` · B `gsbxtl:15` · shbxf:45 cross 第 4 位（0.6906） · `NONE` `A->B` · 置信度 0.99 · `model_none`。A条规定失业保险金领取条件，B条规定视同工伤的情形及待遇，二者分属不同社会保险事项，无引用、替代或罚则关系，主题与规范内容均不相关。
- A `gsbxtl:15` · B `shbxf:43` · gsbxtl:15 cross 第 2 位（0.8262） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇范围，B条规定停止享受工伤保险待遇的情形，二者主题相关但规范内容不同：A设定待遇享有资格，B设定待遇停止条件，不存在替代、细化或罚则关系，且无显式引用或冲突。
- A `gsbxtl:15` · B `shbxf:39` · gsbxtl:15 cross 第 3 位（0.8251） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇范围，B条规定因工伤由用人单位支付的费用项目；两者主题相关但无显式引用，且不构成一方细化另一方的程序、要件或标准，也无罚则与行为规范的对应关系。
- A `gsbxtl:15` · B `shbxf:37` · gsbxtl:15 cross 第 5 位（0.8024） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定视同工伤的情形及相应待遇，B条规定不得认定为工伤的排除情形；两者分别从正反两面界定工伤认定范围，内容互补且无冲突，不存在一条细化另一条的程序或要件，也无罚则指向行为规范，故不能确立所给关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在工作时间和工作岗位突发疾病48小时内经抢救无效死亡", "actors": ["劳动者"], "paragraph": 1, "item": 1, "evidence": "在48小时之内经抢救无效死亡"}}`
- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者在抢险救灾等维护国家利益、公共利益活动中受到伤害", "actors": ["劳动者"], "paragraph": 1, "item": 2, "evidence": "在抢险救灾等维护国家利益、公共利益活动中受到伤害"}}`
- `{"article": "gsbxtl:15", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者原在军队服役因战、因公负伤致残取得革命伤残军人证后旧伤复发", "actors": ["劳动者"], "paragraph": 1, "item": 3, "evidence": "职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发"}}`
- `{"article": "gsbxtl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "劳动者享受除一次性伤残补助金以外的工伤保险待遇", "bearers": ["劳动者"], "paragraph": 2, "item": null, "evidence": "按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇", "polarity": "positive"}}`

## 《工伤保险条例》第十六条 · `gsbxtl:16`

入样依据：C14。

### 原文

> 第十六条 职工符合本条例第十四条、第十五条的规定，但是有下列情形之一的，不得认定为工伤或者视同工伤：
> (一)故意犯罪的；
> (二)醉酒或者吸毒的；
> (三)自残或者自杀的。

### 节点与边

- `ABOUT` `gsbxtl:16` → `Concept:视同工伤` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「视同工伤」
  - 节点 `{"label": "Concept", "name": "视同工伤", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:16` → `Situation:职工故意犯罪` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": 1, "actors": ["劳动者"]}`
  - 证据「故意犯罪的」
  - 节点 `{"label": "Situation", "name": "职工故意犯罪", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:16` → `Situation:职工醉酒或吸毒` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「醉酒或者吸毒的」
  - 节点 `{"label": "Situation", "name": "职工醉酒或吸毒", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:16` → `Situation:职工自残或自杀` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": 3, "actors": ["劳动者"]}`
  - 证据「自残或者自杀的」
  - 节点 `{"label": "Situation", "name": "职工自残或自杀", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:16` → `Consequence:认定为工伤` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": null, "bearers": ["劳动者"], "polarity": "negative"}`
  - 证据「不得认定为工伤」
  - 节点 `{"label": "Consequence", "name": "认定为工伤", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `gsbxtl:16` → `Consequence:视同工伤` · `{"source_article": "gsbxtl:16", "paragraph": 1, "item": null, "bearers": ["劳动者"], "polarity": "negative"}`
  - 证据「不得认定为工伤或者视同工伤」
  - 节点 `{"label": "Consequence", "name": "视同工伤", "aliases": [], "bearers": ["劳动者"]}`

### 法条对候选判定

- A `gsbxtl:16` · B `shbxf:37` · gsbxtl:16 cross 第 1 位（0.9079） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条规定内容高度平行，均为不认定为工伤的情形，B条仅增加兜底项，属于一般性差异或互补，不构成替代、细化或罚则关系。
- A `gsbxtl:16` · B `shbxf:36` · gsbxtl:16 cross 第 2 位（0.8079） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除情形；B条规定经工伤认定后享受工伤保险待遇及劳动能力鉴定程序要求。两者主题相关但规范内容不同，A未细化B的待遇或鉴定程序，B也未规定违反A排除情形的法律后果，不存在替代、细化或罚则关系。
- A `gsbxtl:16` · B `shbxf:43` · gsbxtl:16 cross 第 3 位（0.7815） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除条件；B条规定工伤职工丧失待遇条件、拒不接受劳动能力鉴定、拒绝治疗等情形停止享受工伤保险待遇，属于待遇停止条件。两者规范对象不同（认定环节与待遇享受环节），不存在同一事项上新旧法替代关系，B也未细化A的认定要件，A也不是B待遇停止规则所违反的行为规范，故无法确立所列关系。
- A `gsbxtl:16` · B `shbxf:33` · gsbxtl:16 cross 第 4 位（0.7557） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除情形；B条规定职工应当参加工伤保险、由用人单位缴费、职工不缴费，属于工伤保险参保缴费义务。两者主题不同，既非同一事项的新旧替代，也非一方细化另一方的程序或要件，B条也未规定违反A条排除情形的法律责任或罚则，无法确立连边。
- A `gsbxtl:16` · B `shbxf:39` · gsbxtl:16 cross 第 5 位（0.7410） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定故意犯罪、醉酒吸毒、自残自杀等情形不得认定为工伤或视同工伤，属于工伤认定的排除条件；B条规定工伤费用中由用人单位支付的项目，属于工伤保险待遇支付规则。两者主题不同，既无替代关系，也无程序或要件上的细化关系，B条更未规定违反A条排除条件的法律责任或罚则，无法确立连边。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:16", "bucket": "concepts", "reason": "procedure_or_institution_concept", "term": {"name": "工伤认定", "role": "main", "paragraph": 1, "item": null, "evidence": "不得认定为工伤"}}`

## 《工伤保险条例》第十七条 · `gsbxtl:17`

入样依据：C14。

### 原文

> 第十七条 职工发生事故伤害或者按照职业病防治法规定被诊断、鉴定为职业病，所在单位应当自事故伤害发生之日或者被诊断、鉴定为职业病之日起30日内，向统筹地区社会保险行政部门提出工伤认定申请。遇有特殊情况，经报社会保险行政部门同意，申请时限可以适当延长。
> 用人单位未按前款规定提出工伤认定申请的，工伤职工或者其近亲属、工会组织在事故伤害发生之日或者被诊断、鉴定为职业病之日起1年内，可以直接向用人单位所在地统筹地区社会保险行政部门提出工伤认定申请。
> 按照本条第一款规定应当由省级社会保险行政部门进行工伤认定的事项，根据属地原则由用人单位所在地的设区的市级社会保险行政部门办理。
> 用人单位未在本条第一款规定的时限内提交工伤认定申请，在此期间发生符合本条例规定的工伤待遇等有关费用由该用人单位负担。

### 节点与边

- `ABOUT` `gsbxtl:17` → `Concept:工伤认定申请` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「提出工伤认定申请」
  - 节点 `{"label": "Concept", "name": "工伤认定申请", "aliases": []}`
- `ABOUT` `gsbxtl:17` → `Concept:工伤认定申请时限` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「申请时限可以适当延长」
  - 节点 `{"label": "Concept", "name": "工伤认定申请时限", "aliases": []}`
- `ABOUT` `gsbxtl:17` → `Concept:工伤待遇费用负担` · `{"source_article": "gsbxtl:17", "paragraph": 4, "item": null, "role": "main"}`
  - 证据「工伤待遇等有关费用由该用人单位负担」
  - 节点 `{"label": "Concept", "name": "工伤待遇费用负担", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:17` → `Situation:职工发生事故伤害` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工发生事故伤害」
  - 节点 `{"label": "Situation", "name": "职工发生事故伤害", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:17` → `Situation:职工患职业病` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「按照职业病防治法规定被诊断、鉴定为职业病」
  - 节点 `{"label": "Situation", "name": "职工患职业病", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:17` → `Situation:用人单位未提出工伤认定申请` · `{"source_article": "gsbxtl:17", "paragraph": 2, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位未按前款规定提出工伤认定申请」
  - 节点 `{"label": "Situation", "name": "用人单位未提出工伤认定申请", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:17` → `Situation:省级部门应认定的工伤认定事项` · `{"source_article": "gsbxtl:17", "paragraph": 3, "item": null, "actors": ["其他"]}`
  - 证据「应当由省级社会保险行政部门进行工伤认定的事项」
  - 节点 `{"label": "Situation", "name": "省级部门应认定的工伤认定事项", "aliases": [], "actors": ["其他"]}`
- `APPLIES_WHEN` `gsbxtl:17` → `Situation:用人单位未在时限内提交工伤认定申请` · `{"source_article": "gsbxtl:17", "paragraph": 4, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位未在本条第一款规定的时限内提交工伤认定申请」
  - 节点 `{"label": "Situation", "name": "用人单位未在时限内提交工伤认定申请", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `gsbxtl:17` → `Consequence:用人单位提出工伤认定申请` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「所在单位应当自事故伤害发生之日或者被诊断、鉴定为职业病之日起30日内，向统筹地区社会保险行政部门提出工伤认定申请」
  - 节点 `{"label": "Consequence", "name": "用人单位提出工伤认定申请", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:17` → `Consequence:申请时限经同意适当延长` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「经报社会保险行政部门同意，申请时限可以适当延长」
  - 节点 `{"label": "Consequence", "name": "申请时限经同意适当延长", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:17` → `Consequence:劳动者直接提出工伤认定申请` · `{"source_article": "gsbxtl:17", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「工伤职工或者其近亲属、工会组织在事故伤害发生之日或者被诊断、鉴定为职业病之日起1年内，可以直接向用人单位所在地统筹地区社会保险行政部门提出工伤认定申请」
  - 节点 `{"label": "Consequence", "name": "劳动者直接提出工伤认定申请", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `gsbxtl:17` → `Consequence:用人单位负担工伤待遇等费用` · `{"source_article": "gsbxtl:17", "paragraph": 4, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「在此期间发生符合本条例规定的工伤待遇等有关费用由该用人单位负担」
  - 节点 `{"label": "Consequence", "name": "用人单位负担工伤待遇等费用", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `gsbxtl:17` → `Procedure:工伤认定` · `{"source_article": "gsbxtl:17", "paragraph": 1, "item": null}`
  - 证据「提出工伤认定申请」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": ["申请工伤认定"]}`
- `GOVERNS` `gsbxtl:17` → `Procedure:工伤认定` · `{"source_article": "gsbxtl:17", "paragraph": 2, "item": null}`
  - 证据「提出工伤认定申请」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": ["申请工伤认定"]}`
- `GOVERNS` `gsbxtl:17` → `Procedure:工伤认定` · `{"source_article": "gsbxtl:17", "paragraph": 3, "item": null}`
  - 证据「进行工伤认定」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": ["申请工伤认定"]}`

### 法条对候选判定

- A `shbxf:41` · B `gsbxtl:17` · shbxf:41 cross 第 4 位（0.7912）、gsbxtl:17 cross 第 2 位（0.7912） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定未参保时工伤保险待遇由用人单位支付及基金先行支付后的追偿；B条规定工伤认定申请时限及逾期申请期间费用由用人单位负担。两者主题不同，无显式引用，且不构成细化、替代或罚则关系。
- A `shbxf:50` · B `gsbxtl:17` · shbxf:50 cross 第 4 位（0.7176） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定用人单位出具终止或解除劳动关系证明、告知名单及失业人员办理失业登记和领取失业保险金手续；B条规定工伤认定申请时限及逾期申请的费用负担。两者分属失业保险与工伤保险不同事项，无显式引用，内容不冲突也不构成程序细化或罚则，无法确立连边。
- A `gsbxtl:17` · B `shbxf:36` · gsbxtl:17 cross 第 1 位（0.8182） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请的主体、时限及逾期费用负担，B条规定经工伤认定后享受待遇及认定鉴定应简捷方便；两者主题相关但无显式引用，且A未细化B的程序要件或标准，B也未规定违反A义务的法律责任，不构成ELABORATES或SANCTIONS，亦无替代关系。
- A `gsbxtl:17` · B `shbxf:38` · gsbxtl:17 cross 第 3 位（0.7814） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定申请的主体、时限及逾期申请的费用负担，B条规定工伤保险基金支付的项目范围；两者主题不同，无显式引用，且不存在程序细化、替代或罚则指向关系。
- A `gsbxtl:17` · B `shbxf:39` · gsbxtl:17 cross 第 4 位（0.7738） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤认定申请时限及逾期申请时用人单位负担相关费用的后果，B条规定由用人单位支付的工伤费用项目；二者主题相关但规范内容不同，A的逾期申请费用负担并非对B所列支付义务的罚则，B也未细化A的申请程序，无法确立所给三种关系。
- A `gsbxtl:17` · B `shbxf:42` · gsbxtl:17 cross 第 5 位（0.7605） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤认定申请时限及逾期费用负担，B条规定第三人原因工伤的医疗费用先行支付与追偿，二者主题不同、无引用或冲突，不构成替代、细化或罚则关系。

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

- A `shbxf:38` · B `gsbxtl:32` · shbxf:38 cross 第 3 位（0.8093）、gsbxtl:32 cross 第 1 位（0.8093） · `ELABORATES` `A->B` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付费用，其中第（四）项涵盖安装配置伤残辅助器具费用；《工伤保险条例》第三十二条具体规定辅助器具的安装配置条件、种类及费用按国家规定标准从基金支付，属于对基金支付范围中辅助器具费用项目的细化执行，二者不冲突。
- A `gsbxtl:32` · B `shbxf:39` · gsbxtl:32 cross 第 2 位（0.7847） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付，B条规定用人单位支付治疗工伤期间工资福利、五级六级伤残津贴及一次性伤残就业补助金。两条分属基金支付与用人单位支付的不同费用项目，主题相关但无替代、细化或罚则关系，无法确立连边。
- A `gsbxtl:32` · B `shbxf:36` · gsbxtl:32 cross 第 3 位（0.7676） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工经劳动能力鉴定委员会确认后可配置辅助器具并由基金支付费用，属于工伤保险待遇中的辅助器具配置规则；B条规定享受工伤保险待遇及伤残待遇的一般条件，并原则性要求工伤认定和劳动能力鉴定简捷方便。两条虽同属工伤保险待遇主题，但A未细化B的待遇享受条件或鉴定程序，B也未规定辅助器具配置的具体内容，二者不构成细化或执行关系；A亦非对违反B行为规范的罚则，故无法确立所列关系。
- A `gsbxtl:32` · B `shbxf:42` · gsbxtl:32 cross 第 4 位（0.7311） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定工伤职工辅助器具费用的基金支付，B条规定第三人原因工伤医疗费用的基金先行支付及追偿，二者主题不同、无引用或冲突，不构成替代、细化或罚则关系。
- A `gsbxtl:32` · B `shbxf:41` · gsbxtl:32 cross 第 5 位（0.7252） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定工伤职工辅助器具费用由工伤保险基金支付；B条规定用人单位未依法缴费时由用人单位支付待遇、基金先行支付及追偿。两者主题相关但规范对象不同，B未细化A的辅助器具支付程序或标准，A也未规定违反B的法律责任，不存在替代、细化或罚则指向关系。

## 《工伤保险条例》第三十三条 · `gsbxtl:33`

入样依据：C15。

### 原文

> 第三十三条 职工因工作遭受事故伤害或者患职业病需要暂停工作接受工伤医疗的，在停工留薪期内，原工资福利待遇不变，由所在单位按月支付。
> 停工留薪期一般不超过12个月。伤情严重或者情况特殊，经设区的市级劳动能力鉴定委员会确认，可以适当延长，但延长不得超过12个月。工伤职工评定伤残等级后，停发原待遇，按照本章的有关规定享受伤残待遇。工伤职工在停工留薪期满后仍需治疗的，继续享受工伤医疗待遇。
> 生活不能自理的工伤职工在停工留薪期需要护理的，由所在单位负责。

### 节点与边

- `ELABORATES` `shbxf:39` → `gsbxtl:33` · `{"source_article": "shbxf:39", "reason": "《社会保险法》第三十九条明确将治疗工伤期间的工资福利列为由用人单位支付的费用，细化了《工伤保险条例》第三十三条关于停工留薪期原工资福利待遇由所在单位按月支付的规定，属于对支付主体和费用范围的具体执行性规定，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `gsbxtl:33` → `Concept:停工留薪期` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「在停工留薪期内」
  - 节点 `{"label": "Concept", "name": "停工留薪期", "aliases": ["治疗工伤期间的工资福利"]}`
- `ABOUT` `gsbxtl:33` → `Concept:原工资福利待遇` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「原工资福利待遇不变」
  - 节点 `{"label": "Concept", "name": "原工资福利待遇", "aliases": []}`
- `ABOUT` `gsbxtl:33` → `Concept:工伤医疗待遇` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「继续享受工伤医疗待遇」
  - 节点 `{"label": "Concept", "name": "工伤医疗待遇", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:职工因工作遭受事故伤害` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工因工作遭受事故伤害」
  - 节点 `{"label": "Situation", "name": "职工因工作遭受事故伤害", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:职工患职业病` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「或者患职业病」
  - 节点 `{"label": "Situation", "name": "职工患职业病", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:职工暂停工作接受工伤医疗` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「需要暂停工作接受工伤医疗」
  - 节点 `{"label": "Situation", "name": "职工暂停工作接受工伤医疗", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:伤情严重或情况特殊需延长停工留薪期` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「伤情严重或者情况特殊」
  - 节点 `{"label": "Situation", "name": "伤情严重或情况特殊需延长停工留薪期", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:工伤职工评定伤残等级` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「工伤职工评定伤残等级后」
  - 节点 `{"label": "Situation", "name": "工伤职工评定伤残等级", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:33` → `Situation:工伤职工停工留薪期满后仍需治疗` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "actors": ["劳动者"]}`
  - 证据「工伤职工在停工留薪期满后仍需治疗的」
  - 节点 `{"label": "Situation", "name": "工伤职工停工留薪期满后仍需治疗", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:33` → `Consequence:用人单位按月支付原工资福利待遇` · `{"source_article": "gsbxtl:33", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由所在单位按月支付」
  - 节点 `{"label": "Consequence", "name": "用人单位按月支付原工资福利待遇", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:33` → `Consequence:停工留薪期延长不超过十二个月` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「延长不得超过12个月」
  - 节点 `{"label": "Consequence", "name": "停工留薪期延长不超过十二个月", "aliases": [], "bearers": ["劳动者"]}`
- `PROVIDES` `gsbxtl:33` → `Consequence:停发原待遇并享受伤残待遇` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null, "bearers": ["劳动者"], "polarity": "positive"}`
  - 证据「停发原待遇，按照本章的有关规定享受伤残待遇」
  - 节点 `{"label": "Consequence", "name": "停发原待遇并享受伤残待遇", "aliases": [], "bearers": ["劳动者"]}`
- `GOVERNS` `gsbxtl:33` → `Procedure:劳动能力鉴定` · `{"source_article": "gsbxtl:33", "paragraph": 2, "item": null}`
  - 证据「经设区的市级劳动能力鉴定委员会确认」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["伤残等级鉴定", "评残"]}`

### 法条对候选判定

- A `shbxf:46` · B `gsbxtl:33` · shbxf:46 cross 第 1 位（0.7275） · `NONE` `A->B` · 置信度 0.0 · `model_none`。A条规定失业保险金领取期限与缴费年限的关系，B条规定工伤停工留薪期待遇及期限，二者分属失业保险与工伤保险不同事项，无引用、替代或罚则关系，无法确立连边。
- A `gsbxtl:33` · B `shbxf:43` · gsbxtl:33 cross 第 1 位（0.8190） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定停工留薪期待遇及护理责任，B条规定停止享受工伤保险待遇的情形；两者主题相关但规范内容不同，无显式引用，且不构成一方细化或执行另一方，也不存在罚则指向行为规范的关系。
- A `gsbxtl:33` · B `shbxf:36` · gsbxtl:33 cross 第 2 位（0.7983） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停工留薪期待遇、期限及护理责任，B条规定享受工伤保险待遇及伤残待遇的前提条件，二者主题相关但无显式引用，且不构成一方对另一方的程序、要件或标准细化，也无罚则或替代关系。
- A `gsbxtl:33` · B `shbxf:39` · gsbxtl:33 cross 第 3 位（0.7875） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十九条明确将治疗工伤期间的工资福利列为由用人单位支付的费用，细化了《工伤保险条例》第三十三条关于停工留薪期原工资福利待遇由所在单位按月支付的规定，属于对支付主体和费用范围的具体执行性规定，二者不冲突。
- A `gsbxtl:33` · B `shbxf:40` · gsbxtl:33 cross 第 4 位（0.7717） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定停工留薪期待遇及护理责任，B条规定工伤职工符合领取基本养老金条件时停发伤残津贴并补足差额，二者针对不同待遇情形，无显式引用且不冲突，也不构成程序细化或罚则。
- A `gsbxtl:33` · B `shbxf:38` · gsbxtl:33 cross 第 5 位（0.7514） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定停工留薪期待遇及护理责任，B条规定工伤保险基金支付项目；两者主题相关但内容互补，无显式引用、无冲突，也不构成对同一行为规范的罚则，无法确立所列三种关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:33", "bucket": "consequences", "reason": "negative_consequence_name", "term": {"name": "用人单位负责生活不能自理工伤职工护理", "bearers": ["用人单位"], "paragraph": 3, "item": null, "evidence": "由所在单位负责", "polarity": "positive"}}`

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

### 法条对候选判定

- A `shbxf:38` · B `gsbxtl:36` · shbxf:38 cross 第 5 位（0.8027）、gsbxtl:36 cross 第 3 位（0.8027） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条列举工伤保险基金支付项目，B条规定五六级伤残待遇及基金支付一次性伤残补助金、一次性工伤医疗补助金等，二者为不同法规对工伤保险待遇的分别规定，无显式引用且不冲突，B未细化或执行A的具体程序要件，A亦非B的罚则或行为规范，不构成SUPERSEDES、ELABORATES或SANCTIONS。
- A `shbxf:39` · B `gsbxtl:36` · shbxf:39 cross 第 1 位（0.8689）、gsbxtl:36 cross 第 1 位（0.8689） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《工伤保险条例》第三十六条具体规定了五级、六级伤残职工由用人单位支付伤残津贴的标准（本人工资的70%/60%）、低于最低工资标准时的补足义务，以及解除或终止劳动关系时由用人单位支付一次性伤残就业补助金，从而细化了《社会保险法》第三十九条中用人单位应支付五级、六级伤残津贴和一次性伤残就业补助金的原则性规定，二者不冲突且无显式引用。
- A `shbxf:46` · B `gsbxtl:36` · shbxf:46 cross 第 2 位（0.6947） · `NONE` `A->B` · 置信度 0.98 · `model_none`。A条规定失业保险金领取期限与缴费年限的关系，B条规定五级、六级工伤职工的伤残待遇及解除劳动关系后的补助，二者分属失业保险与工伤保险不同事项，无引用、替代或罚则关系。
- A `gsbxtl:36` · B `shbxf:36` · gsbxtl:36 cross 第 2 位（0.8273） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残的具体待遇标准与支付安排，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同事项的并列规定，无程序细化、替代或罚则关系。
- A `gsbxtl:36` · B `shbxf:40` · gsbxtl:36 cross 第 4 位（0.7708） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定五级、六级伤残职工的伤残津贴等待遇，B条规定工伤职工符合领取基本养老金条件时停发伤残津贴并享受基本养老保险待遇及差额补足。两条主题相关但规范不同情形，B条未细化A条的程序或要件，A条也未规定违反B条的法律责任，且不存在同一事项上新旧法不一致的替代关系。
- A `gsbxtl:36` · B `ldhtf_ssl:23` · gsbxtl:36 cross 第 5 位（0.7703） · `ELABORATES` `B->A` · 置信度 0.78 · `accepted`。《劳动合同法实施条例》第二十三条规定用人单位依法终止工伤职工劳动合同的，除经济补偿外还应支付一次性工伤医疗补助金和伤残就业补助金，细化了《工伤保险条例》第三十六条关于五级、六级伤残职工经本人提出解除或终止劳动关系时由基金和用人单位分别支付两项补助金的待遇安排，补充了终止情形下的支付义务与衔接程序，二者不冲突。

## 《工伤保险条例》第三十七条 · `gsbxtl:37`

入样依据：C15。

### 原文

> 第三十七条 职工因工致残被鉴定为七级至十级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：七级伤残为13个月的本人工资，八级伤残为11个月的本人工资，九级伤残为9个月的本人工资，十级伤残为7个月的本人工资；
> (二)劳动、聘用合同期满终止，或者职工本人提出解除劳动、聘用合同的，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

### 节点与边

- `ELABORATES` `shbxf:38` → `gsbxtl:37` · `{"source_article": "shbxf:38", "reason": "《社会保险法》第三十八条列举工伤保险基金支付项目，其中明确包含一次性伤残补助金和终止或解除劳动合同时的一次性医疗补助金，为《工伤保险条例》第三十七条规定的七至十级伤残待遇中基金支付部分提供上位法依据和项目细化，二者不冲突且无显式引用，构成细化关系。", "confidence": 0.82}`
- `ELABORATES` `ldhtf_ssl:23` → `gsbxtl:37` · `{"source_article": "ldhtf_ssl:23", "reason": "《劳动合同法实施条例》第二十三条细化了用人单位依法终止工伤职工劳动合同时的支付义务，明确在依《劳动合同法》第四十七条支付经济补偿之外，还应依国家工伤保险规定支付一次性工伤医疗补助金和伤残就业补助金，为《工伤保险条例》第三十七条规定的七级至十级伤残职工在合同终止或本人提出解除时享受上述两项补助金增添了执行性内容，二者不冲突。", "confidence": 0.82}`
- `ABOUT` `gsbxtl:37` → `Concept:一次性伤残补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「一次性伤残补助金」
  - 节点 `{"label": "Concept", "name": "一次性伤残补助金", "aliases": []}`
- `ABOUT` `gsbxtl:37` → `Concept:一次性工伤医疗补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「一次性工伤医疗补助金」
  - 节点 `{"label": "Concept", "name": "一次性工伤医疗补助金", "aliases": ["一次性医疗补助金"]}`
- `ABOUT` `gsbxtl:37` → `Concept:一次性伤残就业补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「一次性伤残就业补助金」
  - 节点 `{"label": "Concept", "name": "一次性伤残就业补助金", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:37` → `Situation:劳动者七级至十级伤残` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": null, "actors": ["劳动者"]}`
  - 证据「职工因工致残被鉴定为七级至十级伤残的」
  - 节点 `{"label": "Situation", "name": "劳动者七级至十级伤残", "aliases": [], "actors": ["劳动者"]}`
- `APPLIES_WHEN` `gsbxtl:37` → `Situation:劳动合同期满终止` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "actors": ["劳动者", "用人单位"]}`
  - 证据「劳动、聘用合同期满终止」
  - 节点 `{"label": "Situation", "name": "劳动合同期满终止", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:37` → `Situation:劳动者本人提出解除劳动合同` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "actors": ["劳动者"]}`
  - 证据「职工本人提出解除劳动、聘用合同的」
  - 节点 `{"label": "Situation", "name": "劳动者本人提出解除劳动合同", "aliases": [], "actors": ["劳动者"]}`
- `PROVIDES` `gsbxtl:37` → `Consequence:工伤保险基金支付一次性伤残补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 1, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「从工伤保险基金按伤残等级支付一次性伤残补助金」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付一次性伤残补助金", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `gsbxtl:37` → `Consequence:工伤保险基金支付一次性工伤医疗补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "bearers": ["工伤保险基金"], "polarity": "positive"}`
  - 证据「由工伤保险基金支付一次性工伤医疗补助金」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付一次性工伤医疗补助金", "aliases": [], "bearers": ["工伤保险基金"]}`
- `PROVIDES` `gsbxtl:37` → `Consequence:用人单位支付一次性伤残就业补助金` · `{"source_article": "gsbxtl:37", "paragraph": 1, "item": 2, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「由用人单位支付一次性伤残就业补助金」
  - 节点 `{"label": "Consequence", "name": "用人单位支付一次性伤残就业补助金", "aliases": [], "bearers": ["用人单位"]}`

### 法条对候选判定

- A `gsbxtl:37` · B `shbxf:39` · gsbxtl:37 cross 第 1 位（0.8221） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定七至十级伤残的一次性工伤医疗补助金和一次性伤残就业补助金由基金和用人单位分别支付，并授权省级政府规定具体标准；B条概括规定用人单位应支付终止或解除劳动合同时的一次性伤残就业补助金。两者在一次性伤残就业补助金支付主体上表述一致，B条未增添程序、要件或标准以细化A条，A条也未规定违反B条的法律责任，且不存在新旧法对同一事项规定不一致的替代关系，故无法确立所给三种关系。
- A `gsbxtl:37` · B `shbxf:36` · gsbxtl:37 cross 第 2 位（0.7982） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条规定七级至十级伤残的具体待遇标准与支付主体，B条仅概括规定经工伤认定及劳动能力鉴定后享受待遇的原则，二者为不同层级的一般与具体规定，但B条未明示引用A条，且A条并非对B条的程序、要件或标准的细化执行，亦不构成替代或罚则关系。
- A `gsbxtl:37` · B `shbxf:38` · gsbxtl:37 cross 第 3 位（0.7955） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《社会保险法》第三十八条列举工伤保险基金支付项目，其中明确包含一次性伤残补助金和终止或解除劳动合同时的一次性医疗补助金，为《工伤保险条例》第三十七条规定的七至十级伤残待遇中基金支付部分提供上位法依据和项目细化，二者不冲突且无显式引用，构成细化关系。
- A `gsbxtl:37` · B `ldhtf_ssl:23` · gsbxtl:37 cross 第 4 位（0.7500） · `ELABORATES` `B->A` · 置信度 0.82 · `accepted`。《劳动合同法实施条例》第二十三条细化了用人单位依法终止工伤职工劳动合同时的支付义务，明确在依《劳动合同法》第四十七条支付经济补偿之外，还应依国家工伤保险规定支付一次性工伤医疗补助金和伤残就业补助金，为《工伤保险条例》第三十七条规定的七级至十级伤残职工在合同终止或本人提出解除时享受上述两项补助金增添了执行性内容，二者不冲突。
- A `gsbxtl:37` · B `shbxf:40` · gsbxtl:37 cross 第 5 位（0.7462） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定七级至十级伤残的一次性伤残补助金及一次性工伤医疗、就业补助金；B条规定一至四级伤残职工符合领取基本养老金条件时停发伤残津贴并补足差额。两者针对不同伤残等级和不同待遇项目，不存在替代、细化或罚则关系。

## 《工伤保险条例》第六十二条 · `gsbxtl:62`

入样依据：C16。

### 原文

> 第六十二条 用人单位依照本条例规定应当参加工伤保险而未参加的，由社会保险行政部门责令限期参加，补缴应当缴纳的工伤保险费，并自欠缴之日起，按日加收万分之五的滞纳金；逾期仍不缴纳的，处欠缴数额1倍以上3倍以下的罚款。
> 依照本条例规定应当参加工伤保险而未参加工伤保险的用人单位职工发生工伤的，由该用人单位按照本条例规定的工伤保险待遇项目和标准支付费用。
> 用人单位参加工伤保险并补缴应当缴纳的工伤保险费、滞纳金后，由工伤保险基金和用人单位依照本条例的规定支付新发生的费用。

### 节点与边

- `SANCTIONS` `gsbxtl:62` → `shbxf:33` · `{"source_article": "gsbxtl:62", "reason": "A条（第六十二条）规定用人单位未依法参加工伤保险的法律后果，包括责令限期参加、补缴、滞纳金和罚款，以及未参保期间职工工伤由用人单位按工伤保险待遇项目和标准支付费用；B条（第三十三条）确立用人单位为职工缴纳工伤保险费的行为义务。A条针对违反B条参保缴费义务设定罚则与赔偿责任，方向为罚则条文指向行为规范条文。", "confidence": 0.9}`
- `SANCTIONS` `gsbxtl:62` → `gsbxtl:10` · `{"source_article": "gsbxtl:62", "reason": "第六十二条第一款对用人单位未按第十条第一款按时缴纳工伤保险费的行为规定了责令限期参加、补缴、加收滞纳金及罚款等法律责任，属于对缴费义务的罚则。", "confidence": 0.9}`
- `SANCTIONS` `gsbxtl:62` → `gsbxtl:2` · `{"source_article": "gsbxtl:62", "reason": "第六十二条第一款针对用人单位违反第二条第一款规定的参加工伤保险并缴费义务，明确规定了责令限期参加、补缴、加收滞纳金及罚款等法律责任，属于对违反该行为规范的法律后果规定。", "confidence": 0.93}`
- `ABOUT` `gsbxtl:62` → `Concept:工伤保险` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工伤保险」
  - 节点 `{"label": "Concept", "name": "工伤保险", "aliases": []}`
- `ABOUT` `gsbxtl:62` → `Concept:工伤保险费` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工伤保险费」
  - 节点 `{"label": "Concept", "name": "工伤保险费", "aliases": []}`
- `ABOUT` `gsbxtl:62` → `Concept:滞纳金` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「滞纳金」
  - 节点 `{"label": "Concept", "name": "滞纳金", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:62` → `Situation:用人单位应参加工伤保险而未参加` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位依照本条例规定应当参加工伤保险而未参加的」
  - 节点 `{"label": "Situation", "name": "用人单位应参加工伤保险而未参加", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:62` → `Situation:用人单位欠缴工伤保险费` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「自欠缴之日起」
  - 节点 `{"label": "Situation", "name": "用人单位欠缴工伤保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:62` → `Situation:用人单位逾期仍不缴纳工伤保险费` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "actors": ["用人单位"]}`
  - 证据「逾期仍不缴纳的」
  - 节点 `{"label": "Situation", "name": "用人单位逾期仍不缴纳工伤保险费", "aliases": [], "actors": ["用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:62` → `Situation:用人单位未参加工伤保险职工发生工伤` · `{"source_article": "gsbxtl:62", "paragraph": 2, "item": null, "actors": ["劳动者", "用人单位"]}`
  - 证据「依照本条例规定应当参加工伤保险而未参加工伤保险的用人单位职工发生工伤的」
  - 节点 `{"label": "Situation", "name": "用人单位未参加工伤保险职工发生工伤", "aliases": [], "actors": ["劳动者", "用人单位"]}`
- `APPLIES_WHEN` `gsbxtl:62` → `Situation:用人单位补缴工伤保险费和滞纳金` · `{"source_article": "gsbxtl:62", "paragraph": 3, "item": null, "actors": ["用人单位"]}`
  - 证据「用人单位参加工伤保险并补缴应当缴纳的工伤保险费、滞纳金后」
  - 节点 `{"label": "Situation", "name": "用人单位补缴工伤保险费和滞纳金", "aliases": [], "actors": ["用人单位"]}`
- `PROVIDES` `gsbxtl:62` → `Consequence:用人单位补缴应当缴纳的工伤保险费` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「补缴应当缴纳的工伤保险费」
  - 节点 `{"label": "Consequence", "name": "用人单位补缴应当缴纳的工伤保险费", "aliases": [], "bearers": ["用人单位"]}`
- `PROVIDES` `gsbxtl:62` → `Consequence:用人单位缴纳按日加收的滞纳金` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null, "bearers": ["用人单位"], "polarity": "positive"}`
  - 证据「按日加收万分之五的滞纳金」
  - 节点 `{"label": "Consequence", "name": "用人单位缴纳按日加收的滞纳金", "aliases": [], "bearers": ["用人单位"]}`
- `GOVERNS` `gsbxtl:62` → `Procedure:社会保险费征缴` · `{"source_article": "gsbxtl:62", "paragraph": 1, "item": null}`
  - 证据「补缴应当缴纳的工伤保险费」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": ["补缴社会保险费", "责令限期缴纳", "追偿"]}`

### 法条对候选判定

- A `shbxf:41` · B `gsbxtl:62` · shbxf:41 cross 第 2 位（0.8519）、gsbxtl:62 cross 第 1 位（0.8519）、gsbxtl:62 liability 第 2 位（0.8519） · `NONE` `A->B` · 置信度 0.82 · `model_none`。A条（社会保险法第41条）规定用人单位未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿机制；B条第2款（工伤保险条例第62条）规定应参保未参保单位职工发生工伤时由该单位按条例标准支付费用。二者主题相近但属不同法规对未参保情形支付责任的平行规定，B条并非对A条行为规范设定罚则或赔偿后果（其第1款罚则针对未参保及欠缴行为，而非违反A条），A条也未细化B条程序要件，不构成SANCTIONS、ELABORATES或SUPERSEDES。
- A `shbxf:44` · B `gsbxtl:62` · shbxf:44 cross 第 3 位（0.7422） · `NONE` `A->B` · 置信度 0.95 · `model_none`。A条规定职工参加失业保险及缴费义务，B条规定用人单位未参加工伤保险的法律责任与后果，二者分属不同险种，B并非对A所设行为规范的罚则，也不构成对A的细化或替代。
- A `shbxf:63` · B `gsbxtl:62` · shbxf:63 cross 第 2 位（0.7709） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（社会保险法第63条）规定社会保险费征收机构对未按时足额缴纳社会保险费的用人单位可责令限期缴纳或补足、查询存款账户、申请划拨、要求担保、申请法院扣押查封拍卖财产；B条（工伤保险条例第62条）规定用人单位未参加工伤保险的法律责任，包括责令限期参加、补缴工伤保险费、加收滞纳金、罚款，以及未参保期间职工发生工伤由用人单位按工伤保险待遇项目和标准支付费用。两条虽均涉及社会保险费缴纳，但A条针对一般社会保险费的征缴强制措施，B条针对未参加工伤保险的专门法律责任，二者规范对象和内容不同，不存在一条替代另一条、细化另一条或作为另一条罚则的关系，无法确立所列任一关系。
- A `gsbxtl:62` · B `shbxf:33` · gsbxtl:62 cross 第 2 位（0.8313）、gsbxtl:62 liability 第 3 位（0.8313） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。A条（第六十二条）规定用人单位未依法参加工伤保险的法律后果，包括责令限期参加、补缴、滞纳金和罚款，以及未参保期间职工工伤由用人单位按工伤保险待遇项目和标准支付费用；B条（第三十三条）确立用人单位为职工缴纳工伤保险费的行为义务。A条针对违反B条参保缴费义务设定罚则与赔偿责任，方向为罚则条文指向行为规范条文。
- A `gsbxtl:62` · B `shbxf:86` · gsbxtl:62 cross 第 3 位（0.8270）、gsbxtl:62 liability 第 4 位（0.8270） · `NONE` `A->B` · 置信度 0.9 · `model_none`。两条条文分别规定未参加工伤保险与未按时足额缴纳社会保险费的法律责任，主题相近但行为规范不同，且无显式引用或冲突；A条未细化B条，B条罚则也未指向A条具体行为规范，故不能确立所给关系。
- A `gsbxtl:62` · B `ldf:100` · gsbxtl:62 cross 第 4 位（0.8102）、gsbxtl:62 liability 第 5 位（0.8102） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条与B条均规定用人单位未依法缴纳工伤保险费/社会保险费的法律后果，但A条针对未参加工伤保险的责令补缴、滞纳金、罚款及待遇支付，B条针对无故不缴纳社会保险费的责令限期缴纳及加收滞纳金，二者属不同法规对相似事项的平行规定，A条并未明确指向B条所设行为规范，亦不构成对B条的替代或细化，无法确立所给三种关系。
- A `gsbxtl:62` · B `shbxf:84` · gsbxtl:62 cross 第 5 位（0.7936）、gsbxtl:62 liability 第 6 位（0.7936） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条针对应参加工伤保险而未参加的用人单位，规定责令补缴、滞纳金及罚款，并明确未参保期间工伤待遇由用人单位支付；B条针对不办理社会保险登记的用人单位，规定责令改正及逾期罚款。两者虽同属社会保险法律责任，但规制对象与违法情形不同，A并非对B行为规范的罚则，B亦非对A的细化或替代，无法确立所列关系。
- A `gsbxtl:62` · B `gsbxtl:10` · gsbxtl:62 liability 第 1 位（0.8649） · `SANCTIONS` `A->B` · 置信度 0.9 · `accepted`。第六十二条第一款对用人单位未按第十条第一款按时缴纳工伤保险费的行为规定了责令限期参加、补缴、加收滞纳金及罚款等法律责任，属于对缴费义务的罚则。
- A `gsbxtl:62` · B `gsbxtl:2` · gsbxtl:62 liability 第 7 位（0.7848） · `SANCTIONS` `A->B` · 置信度 0.93 · `accepted`。第六十二条第一款针对用人单位违反第二条第一款规定的参加工伤保险并缴费义务，明确规定了责令限期参加、补缴、加收滞纳金及罚款等法律责任，属于对违反该行为规范的法律后果规定。
- A `gsbxtl:62` · B `shbxf:39` · gsbxtl:62 liability 第 8 位（0.7845） · `NONE` `A->B` · 置信度 0.9 · `model_none`。A条（工伤保险条例第六十二条）规定未参保用人单位的补缴、滞纳金、罚款责任，以及未参保期间工伤费用由用人单位按条例项目和标准支付；B条（社会保险法第三十九条）列举因工伤由用人单位支付的费用项目。二者主题相关但规范内容不同：A条针对未参保的违法后果与费用承担主体，B条针对已参保情形下用人单位法定分担的费用范围，不存在同一事项上新旧法不一致的替代关系，B条也未细化A条的程序或要件，A条罚则亦非针对B条所列支付义务的违反，故无法确立所给三类关系。

### 丢弃、格式规范化和请求异常

- `{"article": "gsbxtl:62", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "社会保险行政部门责令用人单位限期参加工伤保险", "bearers": ["社会保险行政部门", "用人单位"], "paragraph": 1, "item": null, "evidence": "由社会保险行政部门责令限期参加", "polarity": "positive"}}`
- `{"article": "gsbxtl:62", "bucket": "consequences", "reason": "invalid_bearers", "term": {"name": "社会保险行政部门对用人单位处以罚款", "bearers": ["社会保险行政部门", "用人单位"], "paragraph": 1, "item": null, "evidence": "处欠缴数额1倍以上3倍以下的罚款", "polarity": "positive"}}`
- `{"article": "gsbxtl:62", "bucket": "consequences", "reason": "article_limit", "term": {"name": "用人单位支付工伤保险待遇费用", "bearers": ["用人单位"], "paragraph": 2, "item": null, "evidence": "由该用人单位按照本条例规定的工伤保险待遇项目和标准支付费用", "polarity": "positive"}}`
- `{"article": "gsbxtl:62", "bucket": "consequences", "reason": "article_limit", "term": {"name": "工伤保险基金和用人单位支付新发生费用", "bearers": ["工伤保险基金", "用人单位"], "paragraph": 3, "item": null, "evidence": "由工伤保险基金和用人单位依照本条例的规定支付新发生的费用", "polarity": "positive"}}`
