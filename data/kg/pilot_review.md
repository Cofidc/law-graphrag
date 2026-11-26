# 阶段 2A 试点抽取核对

共 40 条法条。关联列出新建图谱节点和边。

## 《工伤保险条例》第四条 · `gsbxtl:4`

### 原文

> 第四条 用人单位应当将参加工伤保险的有关情况在本单位内公示。
> 用人单位和职工应当遵守有关安全生产和职业病防治的法律法规，执行安全卫生规程和标准，预防工伤事故发生，避免和减少职业病危害。
> 职工发生工伤时，用人单位应当采取措施使工伤职工得到及时救治。

### 节点与边

- `ABOUT` `gsbxtl:4` → `Concept:工伤保险公示` · `{"source_article": "gsbxtl:4", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位应当将参加工伤保险的有关情况在本单位内公示。」
  - 节点 `{"label": "Concept", "name": "工伤保险公示", "aliases": []}`
- `ABOUT` `gsbxtl:4` → `Concept:工伤救治` · `{"source_article": "gsbxtl:4", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「职工发生工伤时，用人单位应当采取措施使工伤职工得到及时救治。」
  - 节点 `{"label": "Concept", "name": "工伤救治", "aliases": []}`
- `ABOUT` `gsbxtl:4` → `Concept:职业病危害预防` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「预防工伤事故发生，避免和减少职业病危害」
  - 节点 `{"label": "Concept", "name": "职业病危害预防", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:用人单位参加工伤保险` · `{"source_article": "gsbxtl:4", "paragraph": 1, "item": null}`
  - 证据「用人单位应当将参加工伤保险的有关情况在本单位内公示。」
  - 节点 `{"label": "Situation", "name": "用人单位参加工伤保险", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:用人单位和职工遵守安全生产法规` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null}`
  - 证据「用人单位和职工应当遵守有关安全生产和职业病防治的法律法规」
  - 节点 `{"label": "Situation", "name": "用人单位和职工遵守安全生产法规", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `gsbxtl:4` → `Situation:职工发生工伤` · `{"source_article": "gsbxtl:4", "paragraph": 3, "item": null}`
  - 证据「职工发生工伤时」
  - 节点 `{"label": "Situation", "name": "职工发生工伤", "aliases": ["职工因工作原因受到事故伤害"], "actor": "劳动者"}`
- `PROVIDES` `gsbxtl:4` → `Consequence:用人单位公示参保情况` · `{"source_article": "gsbxtl:4", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「用人单位应当将参加工伤保险的有关情况在本单位内公示。」
  - 节点 `{"label": "Consequence", "name": "用人单位公示参保情况", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `gsbxtl:4` → `Consequence:用人单位和职工执行安全卫生规程` · `{"source_article": "gsbxtl:4", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「执行安全卫生规程和标准」
  - 节点 `{"label": "Consequence", "name": "用人单位和职工执行安全卫生规程", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `gsbxtl:4` → `Consequence:用人单位及时救治工伤职工` · `{"source_article": "gsbxtl:4", "paragraph": 3, "item": null, "polarity": "positive"}`
  - 证据「用人单位应当采取措施使工伤职工得到及时救治。」
  - 节点 `{"label": "Consequence", "name": "用人单位及时救治工伤职工", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- `gsbxtl:4` → `shbxf:33` 《社会保险法》第三十三条 · 第 1 位 · 余弦 0.7694 · no · 置信度 0.95 · model_no。B规定职工应参加工伤保险、由用人单位缴费且职工不缴费的参保缴费义务；A规定用人单位公示参保情况、遵守安全生产和职业病防治规定、以及工伤时及时救治。A并未细化或具体执行B的参保缴费规则，二者主题不同，A不构成对B的下位具体化。
- `gsbxtl:4` → `shbxf:41` 《社会保险法》第四十一条 · 第 2 位 · 余弦 0.7532 · no · 置信度 0.95 · model_no。A《工伤保险条例》第四条规范用人单位公示参保情况、遵守安全生产和职业病防治规定、发生工伤时及时救治等义务；B《社会保险法》第四十一条规范用人单位未依法缴纳工伤保险费时由用人单位支付待遇及基金先行支付、追偿的规则。两者主题和适用情形不同，A并未细化或具体执行B的先行支付与追偿规定，仅共享工伤保险领域术语。
- `gsbxtl:4` → `shbxf:36` 《社会保险法》第三十六条 · 第 3 位 · 余弦 0.7516 · no · 置信度 0.95 · model_no。《社会保险法》第三十六条规定的是工伤认定后享受工伤保险待遇及劳动能力鉴定丧失劳动能力后享受伤残待遇的条件，以及工伤认定和劳动能力鉴定应简捷方便；《工伤保险条例》第四条则规定用人单位公示参保情况、遵守安全生产和职业病防治法规、预防工伤事故，以及职工发生工伤时用人单位应及时救治。两者主题不同，A 并非对 B 的细化、补充或具体执行，B 也未提供 A 所具体化的基础规则。
- `gsbxtl:4` → `shbxf:44` 《社会保险法》第四十四条 · 第 4 位 · 余弦 0.7422 · no · 置信度 0.98 · model_no。A《工伤保险条例》第四条规范工伤保险中用人单位的公示、安全生产与职业病防治义务及工伤救治义务；B《社会保险法》第四十四条规范失业保险的参保与缴费义务。两者主题不同（工伤保险 vs 失业保险），不存在细化、补充或具体执行关系。
- `gsbxtl:4` → `shbxf:23` 《社会保险法》第二十三条 · 第 5 位 · 余弦 0.7355 · no · 置信度 0.97 · model_no。A《工伤保险条例》第四条规范工伤保险中的公示、安全生产与职业病防治、工伤救治义务；B《社会保险法》第二十三条规范职工基本医疗保险的参保与缴费。两者主题不同，B未提供A所具体化的基础规则，A并非对B的细化或执行。

## 《工伤保险条例》第十五条 · `gsbxtl:15`

### 原文

> 第十五条 职工有下列情形之一的，视同工伤：
> (一)在工作时间和工作岗位，突发疾病死亡或者在48小时之内经抢救无效死亡的；
> (二)在抢险救灾等维护国家利益、公共利益活动中受到伤害的；
> (三)职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发的。
> 职工有前款第(一)项、第(二)项情形的，按照本条例的有关规定享受工伤保险待遇；职工有前款第(三)项情形的，按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇。

### 节点与边

- `ABOUT` `gsbxtl:15` → `Concept:视同工伤` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「职工有下列情形之一的，视同工伤：」
  - 节点 `{"label": "Concept", "name": "视同工伤", "aliases": ["视为工伤"], "definition_articles": ["gsbxtl:15"], "definition_article": "gsbxtl:15"}`
- `ABOUT` `gsbxtl:15` → `Concept:工伤保险待遇` · `{"source_article": "gsbxtl:15", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「按照本条例的有关规定享受工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": ["工伤待遇", "工伤赔偿"]}`
- `APPLIES_WHEN` `gsbxtl:15` → `Situation:职工突发疾病死亡` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": 1}`
  - 证据「在工作时间和工作岗位，突发疾病死亡」
  - 节点 `{"label": "Situation", "name": "职工突发疾病死亡", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:15` → `Situation:职工48小时内抢救无效死亡` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": 1}`
  - 证据「在48小时之内经抢救无效死亡」
  - 节点 `{"label": "Situation", "name": "职工48小时内抢救无效死亡", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:15` → `Situation:职工抢险救灾受伤` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": 2}`
  - 证据「在抢险救灾等维护国家利益、公共利益活动中受到伤害」
  - 节点 `{"label": "Situation", "name": "职工抢险救灾受伤", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:15` → `Situation:伤残军人旧伤复发` · `{"source_article": "gsbxtl:15", "paragraph": 1, "item": 3}`
  - 证据「职工原在军队服役，因战、因公负伤致残，已取得革命伤残军人证，到用人单位后旧伤复发」
  - 节点 `{"label": "Situation", "name": "伤残军人旧伤复发", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `gsbxtl:15` → `Consequence:劳动者享受工伤保险待遇` · `{"source_article": "gsbxtl:15", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「按照本条例的有关规定享受工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "劳动者享受工伤保险待遇", "aliases": [], "bearer": "劳动者"}`
- `PROVIDES` `gsbxtl:15` → `Consequence:劳动者享受除一次性伤残补助金外待遇` · `{"source_article": "gsbxtl:15", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「按照本条例的有关规定享受除一次性伤残补助金以外的工伤保险待遇」
  - 节点 `{"label": "Consequence", "name": "劳动者享受除一次性伤残补助金外待遇", "aliases": [], "bearer": "劳动者"}`

### ELABORATES 候选判定

- `gsbxtl:15` → `shbxf:36` 《社会保险法》第三十六条 · 第 1 位 · 余弦 0.8589 · no · 置信度 0.85 · model_no。《社会保险法》第三十六条规定的是因工作原因受到事故伤害或患职业病经工伤认定后享受待遇的一般规则，而《工伤保险条例》第十五条规定的是“视同工伤”的三种特殊情形（突发疾病死亡、抢险救灾受伤、旧伤复发），属于对工伤认定范围的扩展性特别规定，并非对第三十六条一般规则的具体化或执行细化；两者主题相关但规则内容不同，A 未在无引用情况下细化 B 的规定。
- `gsbxtl:15` → `shbxf:43` 《社会保险法》第四十三条 · 第 2 位 · 余弦 0.8262 · no · 置信度 0.97 · model_no。B规定停止享受工伤保险待遇的情形，A规定视同工伤的认定情形及待遇范围，二者主题不同，A并非对B规定的细化、补充或具体执行，且A未引用B。
- `gsbxtl:15` → `shbxf:39` 《社会保险法》第三十九条 · 第 3 位 · 余弦 0.8251 · no · 置信度 0.95 · model_no。《工伤保险条例》第十五条规定的是视同工伤的情形及相应待遇，属于工伤认定范围的规则；《社会保险法》第三十九条规定的是因工伤发生的特定费用由用人单位支付，属于费用承担主体的规则。两者主题不同，A 并未细化或具体执行 B 的用人单位支付费用规定，B 也未提供 A 所具体化的基础规则。
- `gsbxtl:15` → `shbxf:38` 《社会保险法》第三十八条 · 第 4 位 · 余弦 0.8131 · no · 置信度 0.95 · model_no。A《工伤保险条例》第十五条规定的是“视同工伤”的认定情形（突发疾病死亡、抢险救灾受伤、旧伤复发），属于工伤认定范围的补充规则；B《社会保险法》第三十八条规定的是工伤保险基金支付的具体费用项目。两者主题不同，B并未提供A所具体化的“视同工伤”基础规则，A也不是对B费用支付规定的细化或执行。
- `gsbxtl:15` → `shbxf:37` 《社会保险法》第三十七条 · 第 5 位 · 余弦 0.8024 · no · 置信度 0.95 · model_no。《社会保险法》第三十七条规定的是不认定为工伤的排除情形（故意犯罪、醉酒吸毒、自残自杀等），而《工伤保险条例》第十五条规定的是视同工伤的三种情形，二者主题不同、方向相反，A 并非对 B 排除规则的细化或具体执行，B 也未提供 A 所具体化的基础规则。

## 《工伤保险条例》第二十九条 · `gsbxtl:29`

### 原文

> 第二十九条 劳动能力鉴定委员会依照本条例第二十六条和第二十八条的规定进行再次鉴定和复查鉴定的期限，依照本条例第二十五条第二款的规定执行。

### 节点与边

- `ABOUT` `gsbxtl:29` → `Concept:劳动能力鉴定` · `{"source_article": "gsbxtl:29", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动能力鉴定委员会依照本条例第二十六条和第二十八条的规定进行再次鉴定和复查鉴定」
  - 节点 `{"label": "Concept", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`
- `GOVERNS` `gsbxtl:29` → `Procedure:劳动能力鉴定` · `{"source_article": "gsbxtl:29", "paragraph": 1, "item": null}`
  - 证据「劳动能力鉴定委员会依照本条例第二十六条和第二十八条的规定进行再次鉴定和复查鉴定」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`

### ELABORATES 候选判定

- `gsbxtl:29` → `shbxf:36` 《社会保险法》第三十六条 · 第 1 位 · 余弦 0.6633 · no · 置信度 0.9 · model_no。A规定的是劳动能力鉴定委员会进行再次鉴定和复查鉴定的期限依照《工伤保险条例》第二十五条第二款执行，属于鉴定程序期限的具体安排；B规定的是工伤职工享受工伤保险待遇和伤残待遇的实体条件，并要求工伤认定和劳动能力鉴定应当简捷、方便。B并未提供A所具体化的期限规则，A也不是对B第2款“简捷、方便”原则的直接细化，二者主题和规范内容不同。
- `gsbxtl:29` → `shbxf:39` 《社会保险法》第三十九条 · 第 2 位 · 余弦 0.6238 · no · 置信度 0.97 · model_no。A条（《工伤保险条例》第二十九条）规定的是劳动能力鉴定委员会再次鉴定和复查鉴定的期限，依照第二十五条第二款执行；B条（《社会保险法》第三十九条）规定的是因工伤发生的费用中由用人单位支付的项目。两条主题不同，A并未细化、补充或具体执行B的规则，二者不存在上位与下位具体化的关系。
- `gsbxtl:29` → `shbxf:43` 《社会保险法》第四十三条 · 第 3 位 · 余弦 0.6221 · no · 置信度 0.97 · model_no。A规定的是劳动能力鉴定委员会进行再次鉴定和复查鉴定的期限适用规则，属于程序性期限规定；B规定的是工伤职工停止享受工伤保险待遇的三种情形，属于实体性待遇停止条件。两者主题不同，A并未细化、补充或具体执行B的任何规定，也不存在下位规定对上位规则的展开关系。
- `gsbxtl:29` → `shbxf:38` 《社会保险法》第三十八条 · 第 4 位 · 余弦 0.6134 · no · 置信度 0.95 · model_no。A规定的是劳动能力鉴定委员会再次鉴定和复查鉴定的期限适用规则，属于程序性期限规定；B规定的是工伤保险基金支付费用的项目范围，属于实体性支付范围规定。两者主题不同，A并未细化或具体执行B的任何规定，仅共享工伤保险领域术语。
- `gsbxtl:29` → `shbxf:85` 《社会保险法》第八十五条 · 第 5 位 · 余弦 0.6102 · no · 置信度 0.97 · model_no。A（《工伤保险条例》第二十九条）规定劳动能力鉴定委员会再次鉴定和复查鉴定的期限依照本条例第二十五条第二款执行，属于工伤保险程序中的期限规则；B（《社会保险法》第八十五条）规定用人单位拒不出具终止或解除劳动关系证明时依照劳动合同法处理，属于劳动关系证明责任规则。两者主题、适用情形和规范内容均不同，A 并非对 B 的细化、补充或具体执行，B 也未提供 A 所具体化的基础规则。

## 《工伤保险条例》第三十二条 · `gsbxtl:32`

### 原文

> 第三十二条 工伤职工因日常生活或者就业需要，经劳动能力鉴定委员会确认，可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具，所需费用按照国家规定的标准从工伤保险基金支付。

### 节点与边

- `ELABORATES` `gsbxtl:32` → `shbxf:38` · `{"source_article": "gsbxtl:32", "reason": "《社会保险法》第三十八条第四项仅概括规定安装配置伤残辅助器具费用由工伤保险基金支付，而《工伤保险条例》第三十二条在此基础上细化了辅助器具的范围（假肢、矫形器、假眼、假牙、轮椅等）、需经劳动能力鉴定委员会确认的程序要件以及按国家规定标准支付的具体执行规则，属于对上位法该项规定的具体化，且未显式引用该条。", "confidence": 0.9, "paragraph": 1, "item": null}`
  - 证据「工伤职工因日常生活或者就业需要，经劳动能力鉴定委员会确认，可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具，所需费用按照国家规定的标准从工伤保险基金支付。」
- `ABOUT` `gsbxtl:32` → `Concept:辅助器具配置` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「可以安装假肢、矫形器、假眼、假牙和配置轮椅等辅助器具」
  - 节点 `{"label": "Concept", "name": "辅助器具配置", "aliases": ["辅助器具安装"]}`
- `ABOUT` `gsbxtl:32` → `Concept:劳动能力鉴定` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经劳动能力鉴定委员会确认」
  - 节点 `{"label": "Concept", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`
- `APPLIES_WHEN` `gsbxtl:32` → `Situation:工伤职工日常生活需要辅助器具` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null}`
  - 证据「工伤职工因日常生活或者就业需要」
  - 节点 `{"label": "Situation", "name": "工伤职工日常生活需要辅助器具", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:32` → `Situation:工伤职工就业需要辅助器具` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null}`
  - 证据「工伤职工因日常生活或者就业需要」
  - 节点 `{"label": "Situation", "name": "工伤职工就业需要辅助器具", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `gsbxtl:32` → `Consequence:工伤保险基金支付辅助器具费用` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「所需费用按照国家规定的标准从工伤保险基金支付」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付辅助器具费用", "aliases": [], "bearer": "工伤保险基金"}`
- `GOVERNS` `gsbxtl:32` → `Procedure:劳动能力鉴定` · `{"source_article": "gsbxtl:32", "paragraph": 1, "item": null}`
  - 证据「经劳动能力鉴定委员会确认」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`

### ELABORATES 候选判定

- `gsbxtl:32` → `shbxf:38` 《社会保险法》第三十八条 · 第 1 位 · 余弦 0.8093 · yes · 置信度 0.9 · 保留。《社会保险法》第三十八条第四项仅概括规定安装配置伤残辅助器具费用由工伤保险基金支付，而《工伤保险条例》第三十二条在此基础上细化了辅助器具的范围（假肢、矫形器、假眼、假牙、轮椅等）、需经劳动能力鉴定委员会确认的程序要件以及按国家规定标准支付的具体执行规则，属于对上位法该项规定的具体化，且未显式引用该条。
- `gsbxtl:32` → `shbxf:39` 《社会保险法》第三十九条 · 第 2 位 · 余弦 0.7847 · no · 置信度 0.97 · model_no。A规定工伤职工辅助器具费用由工伤保险基金支付，B规定应由用人单位支付的工伤费用项目（工资福利、伤残津贴、一次性伤残就业补助金），两者主题和支付主体均不同，B未提供A所具体化的基础规则，A也非对B的细化或补充。
- `gsbxtl:32` → `shbxf:36` 《社会保险法》第三十六条 · 第 3 位 · 余弦 0.7676 · no · 置信度 0.85 · model_no。B第三十六条规定的是工伤认定后享受工伤保险待遇及劳动能力鉴定丧失劳动能力后享受伤残待遇的基础规则，并原则性要求工伤认定和劳动能力鉴定简捷方便；A第三十二条则具体规定工伤职工安装配置辅助器具的条件及费用从工伤保险基金支付，属于辅助器具配置与费用支付的具体规则，并非对B第三十六条待遇享受条件或鉴定程序规定的细化、补充或具体执行，二者主题不同，A未具体化B的规则。
- `gsbxtl:32` → `shbxf:42` 《社会保险法》第四十二条 · 第 4 位 · 余弦 0.7311 · no · 置信度 0.97 · model_no。A规定工伤职工安装辅助器具的费用从工伤保险基金支付，B规定第三人原因造成工伤时基金先行支付医疗费并追偿，二者主题和适用情形不同，B未提供A所具体化的基础规则，A也非对B的细化或补充。
- `gsbxtl:32` → `shbxf:41` 《社会保险法》第四十一条 · 第 5 位 · 余弦 0.7252 · no · 置信度 0.95 · model_no。B规定的是用人单位未依法缴纳工伤保险费时工伤保险待遇的支付与基金先行支付、追偿规则；A规定的是工伤职工经确认可安装配置辅助器具并由基金按国家标准支付费用。A并非对B第41条先行支付或追偿规则的具体化，二者适用情形和规范内容不同，仅同属工伤保险待遇相关主题。

## 《工伤保险条例》第三十六条 · `gsbxtl:36`

### 原文

> 第三十六条 职工因工致残被鉴定为五级、六级伤残的，享受以下待遇：
> (一)从工伤保险基金按伤残等级支付一次性伤残补助金，标准为：五级伤残为18个月的本人工资，六级伤残为16个月的本人工资；
> (二)保留与用人单位的劳动关系，由用人单位安排适当工作。难以安排工作的，由用人单位按月发给伤残津贴，标准为：五级伤残为本人工资的70%，六级伤残为本人工资的60%，并由用人单位按照规定为其缴纳应缴纳的各项社会保险费。伤残津贴实际金额低于当地最低工资标准的，由用人单位补足差额。
> 经工伤职工本人提出，该职工可以与用人单位解除或者终止劳动关系，由工伤保险基金支付一次性工伤医疗补助金，由用人单位支付一次性伤残就业补助金。一次性工伤医疗补助金和一次性伤残就业补助金的具体标准由省、自治区、直辖市人民政府规定。

### 节点与边

- `ABOUT` `gsbxtl:36` → `Concept:一次性伤残补助金` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「一次性伤残补助金」
  - 节点 `{"label": "Concept", "name": "一次性伤残补助金", "aliases": []}`
- `ABOUT` `gsbxtl:36` → `Concept:伤残津贴` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「伤残津贴」
  - 节点 `{"label": "Concept", "name": "伤残津贴", "aliases": []}`
- `ABOUT` `gsbxtl:36` → `Concept:一次性工伤医疗补助金` · `{"source_article": "gsbxtl:36", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「一次性工伤医疗补助金」
  - 节点 `{"label": "Concept", "name": "一次性工伤医疗补助金", "aliases": []}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:职工因工致残被鉴定为五级伤残` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": null}`
  - 证据「职工因工致残被鉴定为五级、六级伤残的」
  - 节点 `{"label": "Situation", "name": "职工因工致残被鉴定为五级伤残", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:职工因工致残被鉴定为六级伤残` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": null}`
  - 证据「职工因工致残被鉴定为五级、六级伤残的」
  - 节点 `{"label": "Situation", "name": "职工因工致残被鉴定为六级伤残", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:用人单位难以安排工作` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2}`
  - 证据「难以安排工作的」
  - 节点 `{"label": "Situation", "name": "用人单位难以安排工作", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `gsbxtl:36` → `Situation:工伤职工本人提出解除劳动关系` · `{"source_article": "gsbxtl:36", "paragraph": 2, "item": null}`
  - 证据「经工伤职工本人提出，该职工可以与用人单位解除或者终止劳动关系」
  - 节点 `{"label": "Situation", "name": "工伤职工本人提出解除劳动关系", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `gsbxtl:36` → `Consequence:工伤保险基金支付一次性伤残补助金` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 1, "polarity": "positive"}`
  - 证据「从工伤保险基金按伤残等级支付一次性伤残补助金」
  - 节点 `{"label": "Consequence", "name": "工伤保险基金支付一次性伤残补助金", "aliases": [], "bearer": "工伤保险基金"}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位按月发给伤残津贴` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "polarity": "positive"}`
  - 证据「由用人单位按月发给伤残津贴」
  - 节点 `{"label": "Consequence", "name": "用人单位按月发给伤残津贴", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位缴纳各项社会保险费` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "polarity": "positive"}`
  - 证据「由用人单位按照规定为其缴纳应缴纳的各项社会保险费」
  - 节点 `{"label": "Consequence", "name": "用人单位缴纳各项社会保险费", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `gsbxtl:36` → `Consequence:用人单位补足伤残津贴差额` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": 2, "polarity": "positive"}`
  - 证据「由用人单位补足差额」
  - 节点 `{"label": "Consequence", "name": "用人单位补足伤残津贴差额", "aliases": [], "bearer": "用人单位"}`
- `GOVERNS` `gsbxtl:36` → `Procedure:劳动能力鉴定` · `{"source_article": "gsbxtl:36", "paragraph": 1, "item": null}`
  - 证据「被鉴定为五级、六级伤残」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`

### ELABORATES 候选判定

- `gsbxtl:36` → `shbxf:39` 《社会保险法》第三十九条 · 第 1 位 · 余弦 0.8689 · yes · 置信度 0.85 · invalid_paragraph。《社会保险法》第三十九条仅原则性规定五级、六级伤残职工按月伤残津贴及一次性伤残就业补助金由用人单位支付，未规定具体标准与支付条件；《工伤保险条例》第三十六条在无显式引用的情况下，将该规则具体化为伤残津贴按本人工资70%/60%计发、低于最低工资标准时补足差额，并细化一次性伤残就业补助金由用人单位支付及具体标准由省级政府规定，属于对B的细化与具体执行。
- `gsbxtl:36` → `shbxf:36` 《社会保险法》第三十六条 · 第 2 位 · 余弦 0.8273 · yes · 置信度 0.86 · evidence_not_verbatim。《社会保险法》第三十六条仅确立工伤职工经认定后享受工伤保险待遇、经劳动能力鉴定丧失劳动能力后享受伤残待遇的基础规则，未规定具体待遇项目和标准；《工伤保险条例》第三十六条针对五级、六级伤残职工，具体细化了一次性伤残补助金、伤残津贴、保留劳动关系安排工作、解除劳动关系时的一次性工伤医疗补助金和伤残就业补助金等待遇标准与执行规则，属于对上位法律基础规定的具体化。
- `gsbxtl:36` → `shbxf:38` 《社会保险法》第三十八条 · 第 3 位 · 余弦 0.8027 · no · 置信度 0.85 · model_no。《社会保险法》第三十八条列举工伤保险基金支付的项目范围，其中第（六）项仅涉及一次性伤残补助金和一至四级伤残职工按月领取的伤残津贴，第（七）项涉及终止或解除劳动合同时的一次性医疗补助金；而《工伤保险条例》第三十六条针对五级、六级伤残职工规定待遇，包括五级、六级一次性伤残补助金、伤残津贴、一次性工伤医疗补助金和一次性伤残就业补助金等。A 并非对 B 所列基金支付项目的细化或具体执行，二者主题相关但规定内容不同，且 A 中五级、六级伤残津贴由用人单位支付，与 B 第（六）项基金支付的伤残津贴范围不同，不构成下位规定对上位规则的细化关系。
- `gsbxtl:36` → `shbxf:40` 《社会保险法》第四十条 · 第 4 位 · 余弦 0.7708 · no · 置信度 0.95 · model_no。B规定工伤职工符合领取基本养老金条件时停发伤残津贴并享受基本养老保险待遇及差额补足，A规定五级、六级伤残职工的一次性伤残补助金、伤残津贴及解除劳动关系后的补助金，两者适用情形和规则内容不同，A并非对B规定的细化或具体执行。
- `gsbxtl:36` → `shbxf:43` 《社会保险法》第四十三条 · 第 5 位 · 余弦 0.7487 · no · 置信度 0.95 · model_no。《社会保险法》第四十三条规定停止享受工伤保险待遇的情形，而《工伤保险条例》第三十六条规定五级、六级伤残职工的具体待遇标准与劳动关系处理，二者主题不同，A 并非对 B 的细化、补充或具体执行。

## 《劳动争议解释（一）》第七条 · `jieshi1:7`

### 原文

> 第七条 劳动争议仲裁机构以申请仲裁的主体不适格为由，作出不予受理的书面裁决、决定或者通知，当事人不服依法提起诉讼，经审查确属主体不适格的，人民法院不予受理；已经受理的，裁定驳回起诉。

### 节点与边

- `ABOUT` `jieshi1:7` → `Concept:主体不适格` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「主体不适格」
  - 节点 `{"label": "Concept", "name": "主体不适格", "aliases": []}`
- `ABOUT` `jieshi1:7` → `Concept:不予受理` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「不予受理」
  - 节点 `{"label": "Concept", "name": "不予受理", "aliases": []}`
- `ABOUT` `jieshi1:7` → `Concept:驳回起诉` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「驳回起诉」
  - 节点 `{"label": "Concept", "name": "驳回起诉", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:7` → `Situation:仲裁机构以主体不适格不予受理` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「劳动争议仲裁机构以申请仲裁的主体不适格为由，作出不予受理的书面裁决、决定或者通知」
  - 节点 `{"label": "Situation", "name": "仲裁机构以主体不适格不予受理", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:7` → `Situation:当事人不服不予受理提起诉讼` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「当事人不服依法提起诉讼」
  - 节点 `{"label": "Situation", "name": "当事人不服不予受理提起诉讼", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi1:7` → `Situation:经审查确属主体不适格` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「经审查确属主体不适格的」
  - 节点 `{"label": "Situation", "name": "经审查确属主体不适格", "aliases": [], "actor": "其他"}`
- `PROVIDES` `jieshi1:7` → `Consequence:人民法院不予受理` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「人民法院不予受理」
  - 节点 `{"label": "Consequence", "name": "人民法院不予受理", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `jieshi1:7` → `Consequence:人民法院裁定驳回起诉` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「裁定驳回起诉」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定驳回起诉", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `jieshi1:7` → `Procedure:劳动仲裁` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「申请仲裁」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": []}`
- `GOVERNS` `jieshi1:7` → `Procedure:一审诉讼` · `{"source_article": "jieshi1:7", "paragraph": 1, "item": null}`
  - 证据「依法提起诉讼」
  - 节点 `{"label": "Procedure", "name": "一审诉讼", "aliases": []}`

### ELABORATES 候选判定

- `jieshi1:7` → `ldf:83` 《劳动法》第八十三条 · 第 1 位 · 余弦 0.7943 · no · 置信度 0.9 · model_no。《劳动法》第八十三条规定的是对仲裁裁决不服的起诉期限及裁决执行，而《劳动争议解释（一）》第七条针对的是仲裁机构以主体不适格为由不予受理后当事人起诉的处理，二者适用情形不同，A 并非对 B 该款规定的细化或具体执行。
- `jieshi1:7` → `ldzytjzcf:29` 《劳动争议调解仲裁法》第二十九条 · 第 2 位 · 余弦 0.7943 · yes · 置信度 0.82 · invalid_paragraph。B款规定仲裁委对不符合受理条件的应书面通知不予受理，并规定申请人对不予受理可向法院起诉，但未明确法院对主体不适格情形如何处理；A第七条针对仲裁机构以主体不适格为由不予受理后当事人起诉的情形，细化了法院的审查与处理规则（不予受理或驳回起诉），属于对B款起诉救济规则的具体化补充。
- `jieshi1:7` → `ldzytjzcf:50` 《劳动争议调解仲裁法》第五十条 · 第 3 位 · 余弦 0.7679 · no · 置信度 0.92 · model_no。A（《劳动争议解释（一）》第七条）规定的是仲裁机构以主体不适格为由不予受理后当事人起诉时法院的处理方式（不予受理或驳回起诉），属于对仲裁不予受理情形下诉讼受理条件的补充；B（《劳动争议调解仲裁法》第五十条）规定的是当事人对第四十七条以外仲裁裁决不服的起诉期限及期满不起诉的效力。两者适用情形不同，B并未提供A所具体化的基础规则，A也非对B起诉期限或裁决生效规则的细化。
- `jieshi1:7` → `ldzytjzcf:48` 《劳动争议调解仲裁法》第四十八条 · 第 4 位 · 余弦 0.7667 · no · 置信度 0.95 · model_no。A规定的是仲裁机构以主体不适格为由不予受理后当事人起诉时法院的处理（不予受理或驳回起诉），B规定的是劳动者对第四十七条终局裁决不服的起诉期限，二者适用情形和规则内容不同，A并非对B的细化或具体执行。
- `jieshi1:7` → `ldzytjzcf:5` 《劳动争议调解仲裁法》第五条 · 第 5 位 · 余弦 0.7660 · no · 置信度 0.85 · model_no。B条（劳动争议调解仲裁法第五条）规定的是劳动争议处理的基本程序路径（协商、调解、仲裁、诉讼），并未规定仲裁机构以主体不适格为由不予受理后当事人起诉时法院如何处理。A条（解释一第七条）针对的是仲裁机构以主体不适格为由作出不予受理决定后，当事人提起诉讼时法院的受理与驳回规则，属于对特定情形的程序性规定，并非对B条程序路径规则的细化或具体执行，二者主题不同、无具体化关系。

## 《劳动争议解释（一）》第九条 · `jieshi1:9`

### 原文

> 第九条 劳动争议仲裁机构仲裁的事项不属于人民法院受理的案件范围，当事人不服依法提起诉讼的，人民法院不予受理；已经受理的，裁定驳回起诉。

### 节点与边

- `ABOUT` `jieshi1:9` → `Concept:不予受理` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「人民法院不予受理」
  - 节点 `{"label": "Concept", "name": "不予受理", "aliases": []}`
- `ABOUT` `jieshi1:9` → `Concept:驳回起诉` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「裁定驳回起诉」
  - 节点 `{"label": "Concept", "name": "驳回起诉", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:9` → `Situation:仲裁事项不属于法院受理范围` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null}`
  - 证据「劳动争议仲裁机构仲裁的事项不属于人民法院受理的案件范围」
  - 节点 `{"label": "Situation", "name": "仲裁事项不属于法院受理范围", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:9` → `Situation:当事人不服依法提起诉讼` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null}`
  - 证据「当事人不服依法提起诉讼的」
  - 节点 `{"label": "Situation", "name": "当事人不服依法提起诉讼", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `jieshi1:9` → `Consequence:人民法院不予受理` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「人民法院不予受理」
  - 节点 `{"label": "Consequence", "name": "人民法院不予受理", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `jieshi1:9` → `Consequence:人民法院裁定驳回起诉` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「已经受理的，裁定驳回起诉」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定驳回起诉", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `jieshi1:9` → `Procedure:劳动仲裁` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null}`
  - 证据「劳动争议仲裁机构仲裁的事项」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": []}`
- `GOVERNS` `jieshi1:9` → `Procedure:一审诉讼` · `{"source_article": "jieshi1:9", "paragraph": 1, "item": null}`
  - 证据「当事人不服依法提起诉讼的」
  - 节点 `{"label": "Procedure", "name": "一审诉讼", "aliases": []}`

### ELABORATES 候选判定

- `jieshi1:9` → `ldzytjzcf:29` 《劳动争议调解仲裁法》第二十九条 · 第 1 位 · 余弦 0.8032 · no · 置信度 0.85 · model_no。B规定仲裁委受理/不予受理及逾期未决定时当事人可起诉；A规定的是仲裁事项本身不属于法院受理范围时法院不予受理或驳回起诉，属于法院受案范围的界定，并非对B受理程序规则的细化或具体执行，主题与适用情形不同。
- `jieshi1:9` → `ldf:83` 《劳动法》第八十三条 · 第 2 位 · 余弦 0.7794 · no · 置信度 0.9 · model_no。《劳动法》第八十三条规定的是当事人对仲裁裁决不服的起诉期限及一方不起诉又不履行时另一方的强制执行申请权；《劳动争议解释（一）》第九条则规定仲裁事项不属于法院受理范围时法院不予受理或驳回起诉。后者并非对前者起诉权或期限规则的细化、补充或具体执行，二者适用情形不同，且第九条并未以第八十三条为基础规则展开。
- `jieshi1:9` → `ldf:79` 《劳动法》第七十九条 · 第 3 位 · 余弦 0.7705 · no · 置信度 0.85 · model_no。《劳动法》第七十九条规定的是劳动争议调解、仲裁与诉讼的程序衔接及对仲裁裁决不服可起诉；《劳动争议解释（一）》第九条则规定仲裁事项不属于法院受理范围时法院不予受理或驳回起诉，属于对法院受理条件的补充性程序规则，并非对第七十九条所设基础规则的具体化，二者主题相关但非上下位细化关系。
- `jieshi1:9` → `ldzytjzcf:41` 《劳动争议调解仲裁法》第四十一条 · 第 4 位 · 余弦 0.7640 · no · 置信度 0.95 · model_no。A（《劳动争议解释（一）》第九条）规定的是仲裁事项不属于法院受理范围时法院不予受理或驳回起诉的程序处理规则；B（《劳动争议调解仲裁法》第四十一条）规定的是当事人申请仲裁后可自行和解并撤回仲裁申请。两者主题不同、适用情形不同，B 并未提供 A 所具体化的基础规则，A 也不是对 B 的细化或具体执行。
- `jieshi1:9` → `ldzytjzcf:5` 《劳动争议调解仲裁法》第五条 · 第 5 位 · 余弦 0.7590 · no · 置信度 0.85 · model_no。B规定的是当事人对仲裁裁决不服可向法院起诉的一般程序性权利，A规定的是仲裁事项不属于法院受理范围时法院不予受理或驳回起诉的处理规则，属于不同情形下的不同规则，A并非对B的具体化或细化，且A未引用B。

## 《劳动争议解释（一）》第三十五条 · `jieshi1:35`

### 原文

> 第三十五条 劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议，不违反法律、行政法规的强制性规定，且不存在欺诈、胁迫或者乘人之危情形的，应当认定有效。
> 前款协议存在重大误解或者显失公平情形，当事人请求撤销的，人民法院应予支持。

### 节点与边

- `ABOUT` `jieshi1:35` → `Concept:协议效力认定` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「应当认定有效」
  - 节点 `{"label": "Concept", "name": "协议效力认定", "aliases": ["协议有效"]}`
- `ABOUT` `jieshi1:35` → `Concept:协议撤销` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「当事人请求撤销的」
  - 节点 `{"label": "Concept", "name": "协议撤销", "aliases": ["撤销协议"]}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议不违反强制性规定` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null}`
  - 证据「不违反法律、行政法规的强制性规定」
  - 节点 `{"label": "Situation", "name": "协议不违反强制性规定", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议不存在欺诈胁迫乘人之危` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null}`
  - 证据「不存在欺诈、胁迫或者乘人之危情形」
  - 节点 `{"label": "Situation", "name": "协议不存在欺诈胁迫乘人之危", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议存在重大误解` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null}`
  - 证据「前款协议存在重大误解」
  - 节点 `{"label": "Situation", "name": "协议存在重大误解", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:协议显失公平` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null}`
  - 证据「显失公平情形」
  - 节点 `{"label": "Situation", "name": "协议显失公平", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi1:35` → `Situation:当事人请求撤销协议` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null}`
  - 证据「当事人请求撤销的」
  - 节点 `{"label": "Situation", "name": "当事人请求撤销协议", "aliases": [], "actor": "其他"}`
- `PROVIDES` `jieshi1:35` → `Consequence:认定协议有效` · `{"source_article": "jieshi1:35", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「应当认定有效」
  - 节点 `{"label": "Consequence", "name": "认定协议有效", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `jieshi1:35` → `Consequence:人民法院支持撤销协议` · `{"source_article": "jieshi1:35", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「人民法院应予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持撤销协议", "aliases": [], "bearer": "其他"}`

### ELABORATES 候选判定

- `jieshi1:35` → `jieshi2:18` 《劳动争议解释（二）》第十八条 · 第 1 位 · 余弦 0.7911 · no · 置信度 0.95 · model_no。A规定的是劳动者与用人单位就解除或终止劳动合同达成的协议效力及撤销问题，B规定的是违法解除、终止后继续履行期间工资支付及双方过错责任分担，二者主题和适用情形不同，B并未提供A所具体化的基础规则，A也不是对B的细化或补充。
- `jieshi1:35` → `ldhtf:38` 《劳动合同法》第三十八条 · 第 2 位 · 余弦 0.7906 · no · 置信度 0.95 · model_no。A规定的是劳动者与用人单位就解除或终止劳动合同达成的协议效力及撤销问题，属于协议效力规则；B规定的是劳动者可以单方解除劳动合同的法定情形，属于解除权基础规则。A并未细化、补充或具体执行B的任何规定，二者主题不同，不存在下位规定对上位规定的具体化关系。
- `jieshi1:35` → `ldhtf:26` 《劳动合同法》第二十六条 · 第 3 位 · 余弦 0.7886 · no · 置信度 0.92 · model_no。A 针对解除或终止劳动合同时就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力及可撤销情形；B 针对劳动合同本身的无效或部分无效，规定无效事由及确认机构。两者适用对象和规则内容不同，A 并非对 B 的细化、补充或具体执行，且 A 未引用 B。
- `jieshi1:35` → `jieshi2:19` 《劳动争议解释（二）》第十九条 · 第 4 位 · 余弦 0.7848 · no · 置信度 0.95 · model_no。A规定解除或终止劳动合同相关协议（工资、加班费、经济补偿等）的效力及撤销，B规定无需缴纳社会保险费的约定或承诺无效及补缴后返还问题，二者主题和适用情形不同，B未提供A所具体化的基础规则，A也未细化B的规定。
- `jieshi1:35` → `ldf:30` 《劳动法》第三十条 · 第 5 位 · 余弦 0.7823 · no · 置信度 0.95 · model_no。A（《劳动争议解释（一）》第三十五条）规定的是劳动者与用人单位就解除或终止劳动合同达成的协议之效力及撤销问题，属于对协议效力规则的补充；B（《劳动法》第三十条）规定的是用人单位解除劳动合同时工会的监督权及对劳动者的支持帮助，二者主题不同、适用情形不同，A 并非对 B 的细化、补充或具体执行，B 也未提供 A 所具体化的基础规则。
- `jieshi2:19` → `jieshi1:35` 《劳动争议解释（一）》第三十五条 · 第 3 位 · 余弦 0.7848 · no · 置信度 0.93 · model_no。A（解释二第十九条）规定的是社会保险费缴纳约定/承诺无效及劳动者据此解除合同、经济补偿和返还补偿的问题；B（解释一第三十五条）规定的是解除或终止劳动合同相关协议（手续、工资、加班费、经济补偿、赔偿金等）的效力及撤销问题。两者主题不同，B并未提供A所具体化的基础规则，A也不是对B的细化或具体执行，仅同属劳动争议司法解释且涉及经济补偿等术语。

### 丢弃与请求异常

- `{"article": "jieshi1:35", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "解除或者终止劳动合同协议", "role": "main", "paragraph": 1, "item": null, "evidence": "劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议", "aliases": ["离职协议", "解除劳动合同协议"]}}`
- `{"article": "jieshi1:35", "bucket": "situations", "reason": "invalid_name", "term": {"name": "劳动者与用人单位达成解除或者终止劳动合同协议", "actor": "劳动者", "paragraph": 1, "item": null, "evidence": "劳动者与用人单位就解除或者终止劳动合同办理相关手续、支付工资报酬、加班费、经济补偿或者赔偿金等达成的协议", "aliases": []}}`

## 《劳动争议解释（一）》第四十四条 · `jieshi1:44`

### 原文

> 第四十四条 因用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算劳动者工作年限等决定而发生的劳动争议，用人单位负举证责任。

### 节点与边

- `ELABORATES` `jieshi1:44` → `ldzytjzcf:6` · `{"source_article": "jieshi1:44", "reason": "《劳动争议解释（一）》第四十四条在无显式引用《劳动争议调解仲裁法》第六条的情况下，将第六条中“与争议事项有关的证据属于用人单位掌握管理的，用人单位应当提供”的一般举证规则，具体化为针对开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等特定用人单位决定引发的争议，明确由用人单位负举证责任，属于对基础规则的细化补充。", "confidence": 0.86, "paragraph": 1, "item": null}`
  - 证据「因用人单位作出的开除、除名、辞退、解除劳动合同、减少劳动报酬、计算劳动者工作年限等决定而发生的劳动争议，用人单位负举证责任。」
- `ABOUT` `jieshi1:44` → `Concept:举证责任` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位负举证责任」
  - 节点 `{"label": "Concept", "name": "举证责任", "aliases": ["证明责任"]}`
- `ABOUT` `jieshi1:44` → `Concept:劳动争议` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议」
  - 节点 `{"label": "Concept", "name": "劳动争议", "aliases": []}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出开除决定` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「用人单位作出的开除」
  - 节点 `{"label": "Situation", "name": "用人单位作出开除决定", "aliases": ["用人单位作出辞退决定"], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出除名决定` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「除名」
  - 节点 `{"label": "Situation", "name": "用人单位作出除名决定", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位作出开除决定` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「辞退」
  - 节点 `{"label": "Situation", "name": "用人单位作出开除决定", "aliases": ["用人单位作出辞退决定"], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位解除劳动合同` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位解除劳动合同", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位减少劳动报酬` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「减少劳动报酬」
  - 节点 `{"label": "Situation", "name": "用人单位减少劳动报酬", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:44` → `Situation:用人单位计算劳动者工作年限` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null}`
  - 证据「计算劳动者工作年限」
  - 节点 `{"label": "Situation", "name": "用人单位计算劳动者工作年限", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `jieshi1:44` → `Consequence:用人单位负举证责任` · `{"source_article": "jieshi1:44", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「用人单位负举证责任」
  - 节点 `{"label": "Consequence", "name": "用人单位负举证责任", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- `jieshi1:44` → `ldzytjzcf:6` 《劳动争议调解仲裁法》第六条 · 第 1 位 · 余弦 0.7830 · yes · 置信度 0.86 · 保留。《劳动争议解释（一）》第四十四条在无显式引用《劳动争议调解仲裁法》第六条的情况下，将第六条中“与争议事项有关的证据属于用人单位掌握管理的，用人单位应当提供”的一般举证规则，具体化为针对开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等特定用人单位决定引发的争议，明确由用人单位负举证责任，属于对基础规则的细化补充。
- `jieshi1:44` → `ldhtf:89` 《劳动合同法》第八十九条 · 第 2 位 · 余弦 0.7286 · no · 置信度 0.95 · model_no。A规定劳动争议中用人单位对开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定负举证责任，属于举证责任分配规则；B规定用人单位未出具解除或终止劳动合同书面证明的行政责任与赔偿责任，属于违法后果规则。两者主题不同，B并未提供A所具体化的基础举证规则，A也不是对B的细化或执行。
- `jieshi1:44` → `ldzytjzcf:2` 《劳动争议调解仲裁法》第二条 · 第 3 位 · 余弦 0.7277 · no · 置信度 0.95 · model_no。B（《劳动争议调解仲裁法》第二条）规定的是劳动争议的受案范围，列举哪些争议适用该法；A（《劳动争议解释（一）》第四十四条）规定的是特定劳动争议中的举证责任分配，即用人单位对开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定负举证责任。A 并未细化、补充或具体执行 B 的受案范围规则，二者主题不同（受案范围 vs. 举证责任），A 不是对 B 的具体化。
- `jieshi1:44` → `ldhtf:43` 《劳动合同法》第四十三条 · 第 4 位 · 余弦 0.7276 · no · 置信度 0.95 · model_no。A规定劳动争议中用人单位对开除、除名、辞退、解除劳动合同等决定的举证责任；B规定用人单位单方解除劳动合同应事先通知工会及工会异议程序。两者主题不同，A并非对B通知工会义务的细化或具体执行，且A未引用B。
- `jieshi1:44` → `ldhtf_ssl:24` 《劳动合同法实施条例》第二十四条 · 第 5 位 · 余弦 0.7260 · no · 置信度 0.95 · model_no。A规定劳动争议中用人单位对开除、除名、辞退、解除劳动合同、减少劳动报酬、计算工作年限等决定负举证责任，属于举证责任分配规则；B规定用人单位出具解除、终止劳动合同证明应写明的内容，属于证明文件的形式与内容要求。两者主题不同，B并未提供A所具体化的基础规则，A也不是对B的细化或执行。

## 《劳动争议解释（一）》第四十八条 · `jieshi1:48`

### 原文

> 第四十八条 劳动合同法施行后，因用人单位经营期限届满不再继续经营导致劳动合同不能继续履行，劳动者请求用人单位支付经济补偿的，人民法院应予支持。

### 节点与边

- `ABOUT` `jieshi1:48` → `Concept:经济补偿` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["N", "离职补偿", "补偿金", "遣散费"]}`
- `ABOUT` `jieshi1:48` → `Concept:经营期限届满` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「经营期限届满」
  - 节点 `{"label": "Concept", "name": "经营期限届满", "aliases": [], "definition_articles": ["jieshi1:48"], "definition_article": "jieshi1:48"}`
- `APPLIES_WHEN` `jieshi1:48` → `Situation:用人单位经营期限届满不再继续经营` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null}`
  - 证据「用人单位经营期限届满不再继续经营」
  - 节点 `{"label": "Situation", "name": "用人单位经营期限届满不再继续经营", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:48` → `Situation:劳动合同不能继续履行` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null}`
  - 证据「劳动合同不能继续履行」
  - 节点 `{"label": "Situation", "name": "劳动合同不能继续履行", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi1:48` → `Situation:劳动者请求支付经济补偿` · `{"source_article": "jieshi1:48", "paragraph": 1, "item": null}`
  - 证据「劳动者请求用人单位支付经济补偿」
  - 节点 `{"label": "Situation", "name": "劳动者请求支付经济补偿", "aliases": [], "actor": "劳动者"}`

### ELABORATES 候选判定

- `jieshi1:48` → `jieshi2:16` 《劳动争议解释（二）》第十六条 · 第 1 位 · 余弦 0.8340 · no · 置信度 0.95 · model_no。A规定的是用人单位经营期限届满不再继续经营导致劳动合同不能履行时劳动者请求经济补偿的情形，属于经济补偿支付规则；B规定的是违法解除或终止后认定“劳动合同已经不能继续履行”的具体情形，属于劳动合同法第四十八条的适用认定。两者主题和规范内容不同，B并非A所具体化的基础规则，A也未细化或补充B的规定。
- `jieshi1:48` → `ldhtf:48` 《劳动合同法》第四十八条 · 第 2 位 · 余弦 0.8232 · no · 置信度 0.92 · model_no。B规定的是用人单位违法解除或终止劳动合同时的继续履行与赔偿金责任（第八十七条赔偿金）；A规定的是劳动合同法施行后因用人单位经营期限届满不再继续经营致劳动合同不能履行时的经济补偿。A并非对B违法解除规则的细化或具体执行，二者适用情形和法律后果均不同，仅共享“劳动合同不能继续履行”的表述。
- `jieshi1:48` → `ldhtf_ssl:22` 《劳动合同法实施条例》第二十二条 · 第 3 位 · 余弦 0.8186 · no · 置信度 0.95 · model_no。A规定的是用人单位经营期限届满不再继续经营导致劳动合同不能履行时劳动者请求经济补偿的情形，B规定的是以完成一定工作任务为期限的劳动合同因任务完成而终止时支付经济补偿的情形，两者适用情形不同，B并未提供A所具体化的基础规则，A也不是对B的细化或补充。
- `jieshi1:48` → `jieshi2:11` 《劳动争议解释（二）》第十一条 · 第 4 位 · 余弦 0.8075 · no · 置信度 0.95 · model_no。A规定的是用人单位经营期限届满不再继续经营导致劳动合同不能履行时的经济补偿问题；B规定的是劳动合同期满后继续用工、续订合同及解除合同的法律后果。两者主题和适用情形不同，B并未提供A所具体化的基础规则，A也不是对B的细化或补充。
- `jieshi1:48` → `ldhtf_ssl:25` 《劳动合同法实施条例》第二十五条 · 第 5 位 · 余弦 0.7919 · no · 置信度 0.95 · model_no。A规定的是劳动合同法施行后用人单位经营期限届满不再继续经营致劳动合同不能履行时劳动者可请求经济补偿；B规定的是用人单位违法解除或终止劳动合同并已支付赔偿金后不再支付经济补偿及赔偿金计算年限。两者适用情形和规则内容不同，B并未提供A所具体化的基础规则，A也不是对B的细化或补充。
- `jieshi2:1` → `jieshi1:48` 《劳动争议解释（一）》第四十八条 · 第 5 位 · 余弦 0.6942 · no · 置信度 0.97 · model_no。A规定承包人违法转包/分包后用工主体责任（劳动报酬、工伤保险待遇等）的承担，B规定用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时的经济补偿。两者主题和适用情形完全不同，B并未提供A所具体化的基础规则，A也不是对B的细化或执行。

### 丢弃与请求异常

- `{"article": "jieshi1:48", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "人民法院支持支付经济补偿", "bearer": "其他", "paragraph": 1, "item": null, "evidence": "人民法院应予支持", "aliases": []}}`

## 《劳动争议解释（二）》第一条 · `jieshi2:1`

### 原文

> 第一条 具备合法经营资格的承包人将承包业务转包或者分包给不具备合法经营资格的组织或者个人，该组织或者个人招用的劳动者请求确认承包人为承担用工主体责任单位，承担支付劳动报酬、认定工伤后的工伤保险待遇等责任的，人民法院依法予以支持。

### 节点与边

- `ABOUT` `jieshi2:1` → `Concept:用工主体责任` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「承担用工主体责任单位」
  - 节点 `{"label": "Concept", "name": "用工主体责任", "aliases": []}`
- `ABOUT` `jieshi2:1` → `Concept:工伤保险待遇` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": ["工伤待遇", "工伤赔偿"]}`
- `APPLIES_WHEN` `jieshi2:1` → `Situation:承包人转包分包给无资格组织个人` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null}`
  - 证据「具备合法经营资格的承包人将承包业务转包或者分包给不具备合法经营资格的组织或者个人」
  - 节点 `{"label": "Situation", "name": "承包人转包分包给无资格组织个人", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:1` → `Situation:无资格组织个人招用劳动者` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null}`
  - 证据「该组织或者个人招用的劳动者」
  - 节点 `{"label": "Situation", "name": "无资格组织个人招用劳动者", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi2:1` → `Situation:劳动者请求确认承包人承担主体责任` · `{"source_article": "jieshi2:1", "paragraph": 1, "item": null}`
  - 证据「该组织或者个人招用的劳动者请求确认承包人为承担用工主体责任单位」
  - 节点 `{"label": "Situation", "name": "劳动者请求确认承包人承担主体责任", "aliases": [], "actor": "劳动者"}`

### ELABORATES 候选判定

- `jieshi2:1` → `jieshi1:28` 《劳动争议解释（一）》第二十八条 · 第 1 位 · 余弦 0.7547 · no · 置信度 0.95 · model_no。A规定承包人将业务转包/分包给不具备合法经营资格主体时，由承包人承担用工主体责任（支付劳动报酬、工伤保险待遇等）；B规定承包经营期间发生劳动争议时，应将发包方和承包方列为当事人。两者主题不同（前者是责任主体认定，后者是诉讼当事人列明），B并未提供A所具体化的基础规则，A也不是对B的细化或执行。
- `jieshi2:1` → `ldhtf:94` 《劳动合同法》第九十四条 · 第 2 位 · 余弦 0.7544 · yes · 置信度 0.78 · invalid_paragraph。A条在B条基础上细化了违法转包/分包情形下的用工主体责任：B条仅规定个人承包经营违法招用劳动者造成损害时发包组织与个人承包经营者承担连带赔偿责任，A条则具体规定承包人将业务转包或分包给不具备合法经营资格的组织或个人时，由承包人作为承担用工主体责任单位，承担支付劳动报酬、工伤保险待遇等责任，属于对B条发包方责任规则的具体化补充。
- `jieshi2:1` → `ldhtf:93` 《劳动合同法》第九十三条 · 第 3 位 · 余弦 0.7181 · no · 置信度 0.85 · model_no。《劳动合同法》第九十三条针对不具备合法经营资格的用人单位本身，规定其及出资人对已付出劳动劳动者的支付责任；《劳动争议解释（二）》第一条则针对承包人将业务转包/分包给不具备合法经营资格组织或个人时，由承包人承担用工主体责任的情形。两者适用主体与情形不同，A 并非对 B 基础规则的细化或具体执行，而是独立的责任分配规则。
- `jieshi2:1` → `gsbxtl:43` 《工伤保险条例》第四十三条 · 第 4 位 · 余弦 0.6944 · no · 置信度 0.88 · model_no。《工伤保险条例》第四十三条规范的是用人单位分立合并转让、承包经营、借调、破产等情形下的工伤保险责任承继或承担主体，并未规定承包人将业务转包/分包给不具备合法经营资格主体时由承包人承担用工主体责任及工伤保险待遇的规则；《劳动争议解释（二）》第一条是针对违法转包分包情形的新设规则，并非对第四十三条任一款项的细化或具体执行，二者不构成上位基础规则与下位具体化的关系。
- `jieshi2:1` → `jieshi1:48` 《劳动争议解释（一）》第四十八条 · 第 5 位 · 余弦 0.6942 · no · 置信度 0.97 · model_no。A规定承包人违法转包/分包后用工主体责任（劳动报酬、工伤保险待遇等）的承担，B规定用人单位经营期限届满不再继续经营导致劳动合同不能继续履行时的经济补偿。两者主题和适用情形完全不同，B并未提供A所具体化的基础规则，A也不是对B的细化或执行。

### 丢弃与请求异常

- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "承包人承担支付劳动报酬责任", "bearer": "用人单位", "paragraph": 1, "item": null, "evidence": "承担支付劳动报酬", "aliases": []}}`
- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "承包人承担工伤保险待遇责任", "bearer": "用人单位", "paragraph": 1, "item": null, "evidence": "认定工伤后的工伤保险待遇等责任的", "aliases": []}}`
- `{"article": "jieshi2:1", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "人民法院支持劳动者请求", "bearer": "其他", "paragraph": 1, "item": null, "evidence": "人民法院依法予以支持", "aliases": []}}`

## 《劳动争议解释（二）》第二条 · `jieshi2:2`

### 原文

> 第二条 不具备合法经营资格的组织或者个人挂靠具备合法经营资格的单位对外经营，该组织或者个人招用的劳动者请求确认被挂靠单位为承担用工主体责任单位，承担支付劳动报酬、认定工伤后的工伤保险待遇等责任的，人民法院依法予以支持。

### 节点与边

- `ABOUT` `jieshi2:2` → `Concept:用工主体责任` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「承担用工主体责任单位」
  - 节点 `{"label": "Concept", "name": "用工主体责任", "aliases": []}`
- `ABOUT` `jieshi2:2` → `Concept:挂靠经营` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「挂靠具备合法经营资格的单位对外经营」
  - 节点 `{"label": "Concept", "name": "挂靠经营", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:2` → `Situation:无资格组织个人挂靠经营` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null}`
  - 证据「不具备合法经营资格的组织或者个人挂靠具备合法经营资格的单位对外经营」
  - 节点 `{"label": "Situation", "name": "无资格组织个人挂靠经营", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi2:2` → `Situation:无资格组织个人招用劳动者` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null}`
  - 证据「该组织或者个人招用的劳动者」
  - 节点 `{"label": "Situation", "name": "无资格组织个人招用劳动者", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `jieshi2:2` → `Situation:劳动者请求确认被挂靠单位担责` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null}`
  - 证据「请求确认被挂靠单位为承担用工主体责任单位」
  - 节点 `{"label": "Situation", "name": "劳动者请求确认被挂靠单位担责", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `jieshi2:2` → `Consequence:被挂靠单位承担用工主体责任` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「被挂靠单位为承担用工主体责任单位」
  - 节点 `{"label": "Consequence", "name": "被挂靠单位承担用工主体责任", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `jieshi2:2` → `Consequence:被挂靠单位支付劳动报酬` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「承担支付劳动报酬」
  - 节点 `{"label": "Consequence", "name": "被挂靠单位支付劳动报酬", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `jieshi2:2` → `Consequence:被挂靠单位承担工伤保险待遇` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「认定工伤后的工伤保险待遇等责任」
  - 节点 `{"label": "Consequence", "name": "被挂靠单位承担工伤保险待遇", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `jieshi2:2` → `Consequence:人民法院依法予以支持` · `{"source_article": "jieshi2:2", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院依法予以支持", "aliases": [], "bearer": "其他"}`

### ELABORATES 候选判定

- `jieshi2:2` → `jieshi1:30` 《劳动争议解释（一）》第三十条 · 第 1 位 · 余弦 0.7579 · no · 置信度 0.85 · model_no。B（《劳动争议解释（一）》第三十条）规定的是借用他人营业执照经营时，应将用人单位与营业执照出借方列为当事人的程序性规则；A（《劳动争议解释（二）》第二条）规定的是挂靠经营中劳动者请求确认被挂靠单位承担用工主体责任（支付劳动报酬、工伤保险待遇等）的实体责任规则。二者主题相近但规则内容不同，A 并非对 B 所列当事人规则的具体化或细化，且 A 未引用 B，属于平行/不同侧面的规定。
- `jieshi2:2` → `ldhtf:93` 《劳动合同法》第九十三条 · 第 2 位 · 余弦 0.7460 · no · 置信度 0.85 · model_no。A（司法解释）规定挂靠经营情形下被挂靠单位承担用工主体责任（支付劳动报酬、工伤保险待遇等），针对的是挂靠关系中责任主体的认定；B（法律）规定不具备合法经营资格用人单位的法律责任及出资人支付劳动报酬、经济补偿、赔偿金和赔偿责任，针对的是无合法经营资格单位本身及其出资人的责任。两者适用情形和责任主体不同，A 并非对 B 规定的细化或具体执行，且司法解释不得将法律未明确规定的挂靠责任视为对 B 的具体化。
- `jieshi2:2` → `jieshi1:6` 《劳动争议解释（一）》第六条 · 第 3 位 · 余弦 0.7271 · no · 置信度 0.97 · model_no。A（解释二第二条）规定挂靠经营情形下被挂靠单位承担用工主体责任，B（解释一第六条）规定仲裁机构不予受理后当事人起诉时法院如何分别处理，二者主题和适用情形完全不同，B 未提供 A 所具体化的基础规则，A 也非对 B 的细化或补充。
- `jieshi2:2` → `jieshi1:51` 《劳动争议解释（一）》第五十一条 · 第 4 位 · 余弦 0.7216 · no · 置信度 0.97 · model_no。A规定挂靠经营中用工主体责任的承担，B规定调解组织主持下达成的调解协议的效力及受理方式，二者主题和适用情形完全不同，B未提供A所具体化的基础规则。
- `jieshi2:2` → `jieshi1:10` 《劳动争议解释（一）》第十条 · 第 5 位 · 余弦 0.7184 · no · 置信度 0.97 · model_no。A规定挂靠经营中用工主体责任的承担，B规定不服仲裁预先支付裁决的起诉受理及强制执行问题，二者主题和适用情形完全不同，B未提供A所具体化的基础规则。

## 《劳动争议解释（二）》第三条 · `jieshi2:3`

### 原文

> 第三条 劳动者被多个存在关联关系的单位交替或者同时用工，其请求确认劳动关系的，人民法院按照下列情形分别处理：
> （一）已订立书面劳动合同，劳动者请求按照劳动合同确认劳动关系的，人民法院依法予以支持；
> （二）未订立书面劳动合同的，根据用工管理行为，综合考虑工作时间、工作内容、劳动报酬支付、社会保险费缴纳等因素确认劳动关系。
> 劳动者请求符合前款第二项规定情形的关联单位共同承担支付劳动报酬、福利待遇等责任的，人民法院依法予以支持，但关联单位之间依法对劳动者的劳动报酬、福利待遇等作出约定且经劳动者同意的除外。

### 节点与边

- `ABOUT` `jieshi2:3` → `Concept:关联关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「存在关联关系的单位」
  - 节点 `{"label": "Concept", "name": "关联关系", "aliases": ["关联单位"]}`
- `ABOUT` `jieshi2:3` → `Concept:书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「已订立书面劳动合同」
  - 节点 `{"label": "Concept", "name": "书面劳动合同", "aliases": []}`
- `ABOUT` `jieshi2:3` → `Concept:用工管理行为` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「根据用工管理行为」
  - 节点 `{"label": "Concept", "name": "用工管理行为", "aliases": []}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:关联单位交替或同时用工` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null}`
  - 证据「劳动者被多个存在关联关系的单位交替或者同时用工」
  - 节点 `{"label": "Situation", "name": "关联单位交替或同时用工", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:劳动者请求确认劳动关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": null}`
  - 证据「其请求确认劳动关系的」
  - 节点 `{"label": "Situation", "name": "劳动者请求确认劳动关系", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:已订立书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 1}`
  - 证据「已订立书面劳动合同」
  - 节点 `{"label": "Situation", "name": "已订立书面劳动合同", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:劳动者请求按劳动合同确认劳动关系` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 1}`
  - 证据「劳动者请求按照劳动合同确认劳动关系的」
  - 节点 `{"label": "Situation", "name": "劳动者请求按劳动合同确认劳动关系", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:未订立书面劳动合同` · `{"source_article": "jieshi2:3", "paragraph": 1, "item": 2}`
  - 证据「未订立书面劳动合同的」
  - 节点 `{"label": "Situation", "name": "未订立书面劳动合同", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:3` → `Situation:劳动者请求关联单位共同担责` · `{"source_article": "jieshi2:3", "paragraph": 2, "item": null}`
  - 证据「劳动者请求符合前款第二项规定情形的关联单位共同承担支付劳动报酬、福利待遇等责任的」
  - 节点 `{"label": "Situation", "name": "劳动者请求关联单位共同担责", "aliases": [], "actor": "劳动者"}`

### ELABORATES 候选判定

- `jieshi2:3` → `jieshi1:1` 《劳动争议解释（一）》第一条 · 第 1 位 · 余弦 0.7788 · no · 置信度 0.93 · model_no。A（解释二第三条）规定的是关联单位交替或同时用工情形下如何确认劳动关系及关联单位共同责任，属于对多重用工关系认定的具体规则；B（解释一第一条）规定的是劳动争议受案范围，列举哪些纠纷属于劳动争议并应予受理。B并未提供A所具体化的基础规则，二者主题和规范功能不同，A不是对B的细化或具体执行。
- `jieshi2:3` → `jieshi1:26` 《劳动争议解释（一）》第二十六条 · 第 2 位 · 余弦 0.7692 · no · 置信度 0.95 · model_no。B规定的是用人单位合并、分立时劳动争议当事人的确定规则，A规定的是关联单位交替或同时用工情形下劳动关系确认及共同责任规则，二者适用情形和规范内容不同，A并非对B规定的细化、补充或具体执行，B也未提供A所具体化的基础规则。
- `jieshi2:3` → `jieshi1:46` 《劳动争议解释（一）》第四十六条 · 第 3 位 · 余弦 0.7635 · no · 置信度 0.95 · model_no。A（解释二第三条）规定关联单位交替或同时用工时如何确认劳动关系及关联单位共同责任，B（解释一第四十六条）规定非因本人原因被安排到新单位时工作年限合并计算及情形认定。两者主题不同，B未提供A所具体化的基础规则，A也非对B的细化或补充，仅部分术语（如关联企业、轮流订立劳动合同）相近。
- `jieshi2:3` → `jieshi1:14` 《劳动争议解释（一）》第十四条 · 第 4 位 · 余弦 0.7605 · no · 置信度 0.97 · model_no。A（《劳动争议解释（二）》第三条）规定的是关联单位交替或同时用工情形下劳动关系的确认及关联单位共同责任问题；B（《劳动争议解释（一）》第十四条）规定的是劳动争议案件受理后当事人增加诉讼请求时合并审理或告知另行申请仲裁的程序问题。两者主题和适用情形完全不同，B 并未提供 A 所具体化的基础规则，A 也不是对 B 的细化、补充或具体执行。
- `jieshi2:3` → `jieshi1:27` 《劳动争议解释（一）》第二十七条 · 第 5 位 · 余弦 0.7570 · no · 置信度 0.95 · model_no。A（解释二第三条）规定关联单位交替或同时用工时劳动关系的确认及关联单位共同责任，B（解释一第二十七条）规定招用尚未解除劳动合同劳动者的诉讼第三人/共同被告列明问题。两者主题和适用情形不同，B未提供A所具体化的基础规则，A也非对B的细化或补充。

### 丢弃与请求异常

- `{"article": "jieshi2:3", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "人民法院依法予以支持", "bearer": "其他", "paragraph": 1, "item": 1, "evidence": "人民法院依法予以支持", "aliases": []}}`
- `{"article": "jieshi2:3", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "人民法院依法予以支持", "bearer": "其他", "paragraph": 2, "item": null, "evidence": "人民法院依法予以支持", "aliases": []}}`

## 《劳动争议解释（二）》第十四条 · `jieshi2:14`

### 原文

> 第十四条 用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款，劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效的，人民法院不予支持。

### 节点与边

- `ABOUT` `jieshi2:14` → `Concept:竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「竞业限制」
  - 节点 `{"label": "Concept", "name": "竞业限制", "aliases": ["竞业禁止"]}`
- `ABOUT` `jieshi2:14` → `Concept:在职期间竞业限制` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「在职期间竞业限制」
  - 节点 `{"label": "Concept", "name": "在职期间竞业限制", "aliases": []}`
- `ABOUT` `jieshi2:14` → `Concept:经济补偿` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["N", "离职补偿", "补偿金", "遣散费"]}`
- `APPLIES_WHEN` `jieshi2:14` → `Situation:劳动者请求确认竞业限制条款无效` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null}`
  - 证据「劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认竞业限制条款无效」
  - 节点 `{"label": "Situation", "name": "劳动者请求确认竞业限制条款无效", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `jieshi2:14` → `Consequence:人民法院不予支持` · `{"source_article": "jieshi2:14", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「人民法院不予支持」
  - 节点 `{"label": "Consequence", "name": "人民法院不予支持", "aliases": [], "bearer": "其他"}`

### ELABORATES 候选判定

- `jieshi2:14` → `jieshi1:37` 《劳动争议解释（一）》第三十七条 · 第 1 位 · 余弦 0.8139 · no · 置信度 0.9 · model_no。A条针对在职期间竞业限制条款的效力，明确劳动者以不得约定在职期间竞业限制、未支付经济补偿为由请求确认无效不予支持；B条针对劳动合同或保密协议约定竞业限制和经济补偿后，解除劳动合同时双方请求履行竞业限制义务或支付经济补偿的处理。两条虽同属竞业限制主题，但适用情形不同，B并未提供A所具体化的基础规则，A也非对B的细化或补充，属于平行规定。
- `jieshi2:14` → `jieshi1:38` 《劳动争议解释（一）》第三十八条 · 第 2 位 · 余弦 0.8059 · no · 置信度 0.95 · model_no。A规定在职期间竞业限制条款的效力（不得以未支付经济补偿为由主张无效），B规定劳动合同解除或终止后因用人单位原因三个月未支付经济补偿时劳动者可请求解除竞业限制约定。两者适用阶段和规则内容不同，B并未提供A所具体化的基础规则，A也不是对B的细化或补充。
- `jieshi2:14` → `jieshi1:39` 《劳动争议解释（一）》第三十九条 · 第 3 位 · 余弦 0.7979 · no · 置信度 0.95 · model_no。A条针对在职期间竞业限制条款的效力及是否需支付经济补偿，B条针对竞业限制期限内用人单位解除协议及劳动者请求额外三个月补偿，二者适用情形与规则内容不同，B未提供A所具体化的基础规则，属不同主题的平行规定。
- `jieshi2:14` → `jieshi1:40` 《劳动争议解释（一）》第四十条 · 第 4 位 · 余弦 0.7831 · no · 置信度 0.95 · model_no。A条针对在职期间竞业限制条款的效力及是否需支付经济补偿，B条针对劳动者违反竞业限制支付违约金后是否应继续履行义务，二者适用情形与规则内容不同，B未提供A所具体化的基础规则，属不同主题的平行规定。
- `jieshi2:14` → `ldhtf:24` 《劳动合同法》第二十四条 · 第 5 位 · 余弦 0.7694 · yes · 置信度 0.82 · invalid_paragraph。A条针对B条所列人员（高级管理人员、高级技术人员和其他负有保密义务的人员）的竞业限制规则，具体细化了在职期间约定竞业限制条款的效力问题：明确此类约定不因未支付经济补偿或不得约定在职期间竞业限制而无效。B条仅规定竞业限制人员范围及约定不得违法，未涉及在职期间约定的效力，A条是在B条人员范围基础上对竞业限制约定效力的补充和具体执行。

### 丢弃与请求异常

- `{"article": "jieshi2:14", "bucket": "situations", "reason": "invalid_name", "term": {"name": "用人单位与负有保密义务人员约定在职竞业限制", "actor": "用人单位", "paragraph": 1, "item": null, "evidence": "用人单位与高级管理人员、高级技术人员和其他负有保密义务的人员约定在职期间竞业限制条款", "aliases": []}}`

## 《劳动争议解释（二）》第十九条 · `jieshi2:19`

### 原文

> 第十九条 用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的，人民法院应当认定该约定或者承诺无效。用人单位未依法缴纳社会保险费，劳动者根据劳动合同法第三十八条第一款第三项规定请求解除劳动合同、由用人单位支付经济补偿的，人民法院依法予以支持。
> 有前款规定情形，用人单位依法补缴社会保险费后，请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持。

### 节点与边

- `ABOUT` `jieshi2:19` → `Concept:社会保险费缴纳约定` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的」
  - 节点 `{"label": "Concept", "name": "社会保险费缴纳约定", "aliases": ["不缴社保承诺", "社保免缴约定"]}`
- `ABOUT` `jieshi2:19` → `Concept:经济补偿` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["N", "离职补偿", "补偿金", "遣散费"]}`
- `ABOUT` `jieshi2:19` → `Concept:社会保险费补偿` · `{"source_article": "jieshi2:19", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「社会保险费补偿」
  - 节点 `{"label": "Concept", "name": "社会保险费补偿", "aliases": ["社保补偿"]}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位与劳动者约定无需缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null}`
  - 证据「用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "用人单位与劳动者约定无需缴纳社会保险费", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:劳动者向用人单位承诺无需缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null}`
  - 证据「用人单位与劳动者约定或者劳动者向用人单位承诺无需缴纳社会保险费的」
  - 节点 `{"label": "Situation", "name": "劳动者向用人单位承诺无需缴纳社会保险费", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位未依法缴纳社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null}`
  - 证据「用人单位未依法缴纳社会保险费」
  - 节点 `{"label": "Situation", "name": "用人单位未依法缴纳社会保险费", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:劳动者请求解除劳动合同` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null}`
  - 证据「劳动者根据劳动合同法第三十八条第一款第三项规定请求解除劳动合同」
  - 节点 `{"label": "Situation", "name": "劳动者请求解除劳动合同", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:劳动者请求支付经济补偿` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null}`
  - 证据「由用人单位支付经济补偿的」
  - 节点 `{"label": "Situation", "name": "劳动者请求支付经济补偿", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `jieshi2:19` → `Situation:用人单位依法补缴社会保险费` · `{"source_article": "jieshi2:19", "paragraph": 2, "item": null}`
  - 证据「用人单位依法补缴社会保险费后」
  - 节点 `{"label": "Situation", "name": "用人单位依法补缴社会保险费", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院认定约定或承诺无效` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「人民法院应当认定该约定或者承诺无效」
  - 节点 `{"label": "Consequence", "name": "人民法院认定约定或承诺无效", "aliases": ["认定承诺无效", "认定约定无效"], "bearer": "其他"}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院依法予以支持` · `{"source_article": "jieshi2:19", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院依法予以支持", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `jieshi2:19` → `Consequence:人民法院支持返还社会保险费补偿` · `{"source_article": "jieshi2:19", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「请求劳动者返还已支付的社会保险费补偿的，人民法院依法予以支持」
  - 节点 `{"label": "Consequence", "name": "人民法院支持返还社会保险费补偿", "aliases": [], "bearer": "其他"}`

### ELABORATES 候选判定

- `jieshi1:35` → `jieshi2:19` 《劳动争议解释（二）》第十九条 · 第 4 位 · 余弦 0.7848 · no · 置信度 0.95 · model_no。A规定解除或终止劳动合同相关协议（工资、加班费、经济补偿等）的效力及撤销，B规定无需缴纳社会保险费的约定或承诺无效及补缴后返还问题，二者主题和适用情形不同，B未提供A所具体化的基础规则，A也未细化B的规定。
- `jieshi2:19` → `jieshi1:47` 《劳动争议解释（一）》第四十七条 · 第 1 位 · 余弦 0.7884 · no · 置信度 0.97 · model_no。A（《劳动争议解释（二）》第十九条）规定的是社会保险费缴纳约定无效、劳动者据此解除劳动合同并主张经济补偿，以及补缴后返还补偿的问题；B（《劳动争议解释（一）》第四十七条）规定的是用人单位解除劳动合同未事先通知工会的赔偿金问题。两者主题和适用情形完全不同，B 并未提供 A 所具体化的基础规则，A 也不是对 B 的细化、补充或具体执行。
- `jieshi2:19` → `jieshi1:45` 《劳动争议解释（一）》第四十五条 · 第 2 位 · 余弦 0.7883 · no · 置信度 0.93 · model_no。A第十九条针对约定或承诺无需缴纳社保费的效力及劳动者依劳动合同法第三十八条第一款第三项解除并主张经济补偿，并涉及补缴后返还补偿；B第四十五条列举的是迫使劳动者解除劳动合同的若干具体情形（强迫劳动、未按约支付报酬或提供劳动条件、克扣拖欠工资等），并未规定社保费约定效力或社保未缴解除问题。A并非对B所列情形的细化或具体执行，二者主题与适用情形不同，且A未引用B。
- `jieshi2:19` → `jieshi1:35` 《劳动争议解释（一）》第三十五条 · 第 3 位 · 余弦 0.7848 · no · 置信度 0.93 · model_no。A（解释二第十九条）规定的是社会保险费缴纳约定/承诺无效及劳动者据此解除合同、经济补偿和返还补偿的问题；B（解释一第三十五条）规定的是解除或终止劳动合同相关协议（手续、工资、加班费、经济补偿、赔偿金等）的效力及撤销问题。两者主题不同，B并未提供A所具体化的基础规则，A也不是对B的细化或具体执行，仅同属劳动争议司法解释且涉及经济补偿等术语。
- `jieshi2:19` → `ldhtf:48` 《劳动合同法》第四十八条 · 第 4 位 · 余弦 0.7799 · no · 置信度 0.95 · model_no。A（《劳动争议解释（二）》第十九条）规定的是社会保险费缴纳约定无效、劳动者据此解除劳动合同并主张经济补偿，以及补缴后返还补偿的问题；B（《劳动合同法》第四十八条）规定的是用人单位违法解除或终止劳动合同时继续履行或支付赔偿金的问题。两者适用情形和法律后果均不同，A 并未细化或具体执行 B 的规则，仅共享劳动合同解除相关术语。
- `jieshi2:19` → `ldhtf:46` 《劳动合同法》第四十六条 · 第 5 位 · 余弦 0.7791 · yes · 置信度 0.86 · invalid_paragraph。A第十九条第1款将《劳动合同法》第四十六条第一项（劳动者依第三十八条解除时用人单位应支付经济补偿）具体化：明确约定或承诺不缴社保无效，并明确劳动者依第三十八条第一款第三项解除时用人单位应支付经济补偿，属于对B所定补偿规则在社保未缴情形下的细化补充；第2款进一步补充补缴后返还补偿的处理，亦以该基础规则为前提。

## 《劳动法》第十二条 · `ldf:12`

### 原文

> 第十二条 劳动者就业，不因民族、种族、性别、宗教信仰不同而受歧视。

### 节点与边

- `ABOUT` `ldf:12` → `Concept:就业歧视` · `{"source_article": "ldf:12", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者就业，不因民族、种族、性别、宗教信仰不同而受歧视。」
  - 节点 `{"label": "Concept", "name": "就业歧视", "aliases": ["反就业歧视", "就业歧视禁止"]}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动法》第二十八条 · `ldf:28`

### 原文

> 第二十八条 用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同的，应当依照国家有关规定给予经济补偿。

### 节点与边

- `ABOUT` `ldf:28` → `Concept:经济补偿` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["N", "离职补偿", "补偿金", "遣散费"]}`
- `APPLIES_WHEN` `ldf:28` → `Situation:用人单位解除劳动合同` · `{"source_article": "ldf:28", "paragraph": 1, "item": null}`
  - 证据「用人单位依据本法第二十四条、第二十六条、第二十七条的规定解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位解除劳动合同", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `ldf:28` → `Consequence:用人单位给予经济补偿` · `{"source_article": "ldf:28", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「应当依照国家有关规定给予经济补偿」
  - 节点 `{"label": "Consequence", "name": "用人单位给予经济补偿", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- `ldhtf_ssl:27` → `ldf:28` 《劳动法》第二十八条 · 第 4 位 · 余弦 0.7893 · no · 置信度 0.85 · model_no。B（《劳动法》第二十八条）仅规定依据第二十四、二十六、二十七条解除合同时应依照国家有关规定给予经济补偿，属于原则性授权/援引，并未确立经济补偿月工资的计算规则；A（《劳动合同法实施条例》第二十七条）细化的是《劳动合同法》第四十七条经济补偿月工资的计算口径，其直接上位依据是《劳动合同法》第四十七条而非《劳动法》第二十八条，二者不构成A对B的具体化关系。
- `ldhtf_ssl:38` → `ldf:28` 《劳动法》第二十八条 · 第 5 位 · 余弦 0.6960 · no · 置信度 0.98 · model_no。A是《劳动合同法实施条例》的施行日期条款，属于法规生效时间规定；B是《劳动法》关于用人单位解除劳动合同应给予经济补偿的实体规则。A并未细化、补充或具体执行B的经济补偿规定，二者主题与内容均无具体化关系。

## 《劳动法》第三十条 · `ldf:30`

### 原文

> 第三十条 用人单位解除劳动合同，工会认为不适当的，有权提出意见。如果用人单位违反法律、法规或者劳动合同，工会有权要求重新处理；劳动者申请仲裁或者提起诉讼的，工会应当依法给予支持和帮助。

### 节点与边

- `ABOUT` `ldf:30` → `Concept:工会监督` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会认为不适当的，有权提出意见」
  - 节点 `{"label": "Concept", "name": "工会监督", "aliases": ["工会意见权"]}`
- `ABOUT` `ldf:30` → `Concept:重新处理` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会有权要求重新处理」
  - 节点 `{"label": "Concept", "name": "重新处理", "aliases": []}`
- `ABOUT` `ldf:30` → `Concept:工会支持帮助` · `{"source_article": "ldf:30", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「工会应当依法给予支持和帮助」
  - 节点 `{"label": "Concept", "name": "工会支持帮助", "aliases": ["工会支持起诉"]}`
- `APPLIES_WHEN` `ldf:30` → `Situation:用人单位解除劳动合同` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「用人单位解除劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位解除劳动合同", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldf:30` → `Situation:用人单位违反法律法规或劳动合同` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「用人单位违反法律、法规或者劳动合同」
  - 节点 `{"label": "Situation", "name": "用人单位违反法律法规或劳动合同", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldf:30` → `Situation:劳动者申请仲裁` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「劳动者申请仲裁」
  - 节点 `{"label": "Situation", "name": "劳动者申请仲裁", "aliases": [], "actor": "劳动者"}`
- `GOVERNS` `ldf:30` → `Procedure:劳动仲裁` · `{"source_article": "ldf:30", "paragraph": 1, "item": null}`
  - 证据「劳动者申请仲裁」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": []}`

### ELABORATES 候选判定

- `jieshi1:35` → `ldf:30` 《劳动法》第三十条 · 第 5 位 · 余弦 0.7823 · no · 置信度 0.95 · model_no。A（《劳动争议解释（一）》第三十五条）规定的是劳动者与用人单位就解除或终止劳动合同达成的协议之效力及撤销问题，属于对协议效力规则的补充；B（《劳动法》第三十条）规定的是用人单位解除劳动合同时工会的监督权及对劳动者的支持帮助，二者主题不同、适用情形不同，A 并非对 B 的细化、补充或具体执行，B 也未提供 A 所具体化的基础规则。

### 丢弃与请求异常

- `{"article": "ldf:30", "bucket": "situations", "reason": "evidence_not_verbatim", "term": {"name": "劳动者提起诉讼", "actor": "劳动者", "paragraph": 1, "item": null, "evidence": "劳动者提起诉讼", "aliases": []}}`
- `{"article": "ldf:30", "bucket": "consequences", "reason": "invalid_aliases", "term": {"name": "工会提出意见", "bearer": "其他", "paragraph": 1, "item": null, "evidence": "有权提出意见", "polarity": "positive"}}`
- `{"article": "ldf:30", "bucket": "consequences", "reason": "invalid_aliases", "term": {"name": "工会要求重新处理", "bearer": "其他", "paragraph": 1, "item": null, "evidence": "工会有权要求重新处理", "polarity": "positive"}}`
- `{"article": "ldf:30", "bucket": "consequences", "reason": "invalid_aliases", "term": {"name": "工会给予支持和帮助", "bearer": "其他", "paragraph": 1, "item": null, "evidence": "工会应当依法给予支持和帮助", "polarity": "positive"}}`
- `{"article": "ldf:30", "bucket": "procedures", "reason": "evidence_not_verbatim", "term": {"name": "一审诉讼", "paragraph": 1, "item": null, "evidence": "劳动者提起诉讼", "aliases": []}}`

## 《劳动法》第六十五条 · `ldf:65`

### 原文

> 第六十五条 用人单位应当对未成年工定期进行健康检查。

### 节点与边

- `ABOUT` `ldf:65` → `Concept:未成年工健康检查` · `{"source_article": "ldf:65", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位应当对未成年工定期进行健康检查。」
  - 节点 `{"label": "Concept", "name": "未成年工健康检查", "aliases": ["未成年工定期健康检查"]}`
- `APPLIES_WHEN` `ldf:65` → `Situation:用人单位对未成年工定期健康检查` · `{"source_article": "ldf:65", "paragraph": 1, "item": null}`
  - 证据「用人单位应当对未成年工定期进行健康检查。」
  - 节点 `{"label": "Situation", "name": "用人单位对未成年工定期健康检查", "aliases": [], "actor": "用人单位"}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动法》第七十八条 · `ldf:78`

### 原文

> 第七十八条 解决劳动争议，应当根据合法、公正、及时处理的原则，依法维护劳动争议当事人的合法权益。

### 节点与边

- `ABOUT` `ldf:78` → `Concept:劳动争议` · `{"source_article": "ldf:78", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议」
  - 节点 `{"label": "Concept", "name": "劳动争议", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动合同法》第四条 · `ldhtf:4`

### 原文

> 第四条 用人单位应当依法建立和完善劳动规章制度，保障劳动者享有劳动权利、履行劳动义务。
> 用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时，应当经职工代表大会或者全体职工讨论，提出方案和意见，与工会或者职工代表平等协商确定。
> 在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的，有权向用人单位提出，通过协商予以修改完善。
> 用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者。

### 节点与边

- `ABOUT` `ldhtf:4` → `Concept:劳动规章制度` · `{"source_article": "ldhtf:4", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位应当依法建立和完善劳动规章制度」
  - 节点 `{"label": "Concept", "name": "劳动规章制度", "aliases": ["规章制度"]}`
- `ABOUT` `ldhtf:4` → `Concept:平等协商确定` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「与工会或者职工代表平等协商确定」
  - 节点 `{"label": "Concept", "name": "平等协商确定", "aliases": []}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位制定劳动规章制度` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位制定劳动规章制度", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位修改劳动规章制度` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位修改劳动规章制度", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位决定重大事项` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null}`
  - 证据「用人单位在制定、修改或者决定有关劳动报酬、工作时间、休息休假、劳动安全卫生、保险福利、职工培训、劳动纪律以及劳动定额管理等直接涉及劳动者切身利益的规章制度或者重大事项时」
  - 节点 `{"label": "Situation", "name": "用人单位决定重大事项", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:工会认为规章制度不适当` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null}`
  - 证据「在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的」
  - 节点 `{"label": "Situation", "name": "工会认为规章制度不适当", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:劳动者认为规章制度不适当` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null}`
  - 证据「在规章制度和重大事项决定实施过程中，工会或者职工认为不适当的」
  - 节点 `{"label": "Situation", "name": "劳动者认为规章制度不适当", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `ldhtf:4` → `Situation:用人单位公示规章制度` · `{"source_article": "ldhtf:4", "paragraph": 4, "item": null}`
  - 证据「用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者」
  - 节点 `{"label": "Situation", "name": "用人单位公示规章制度", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `ldhtf:4` → `Consequence:用人单位建立和完善劳动规章制度` · `{"source_article": "ldhtf:4", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「用人单位应当依法建立和完善劳动规章制度」
  - 节点 `{"label": "Consequence", "name": "用人单位建立和完善劳动规章制度", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `ldhtf:4` → `Consequence:用人单位保障劳动者享有劳动权利` · `{"source_article": "ldhtf:4", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「保障劳动者享有劳动权利、履行劳动义务」
  - 节点 `{"label": "Consequence", "name": "用人单位保障劳动者享有劳动权利", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `ldhtf:4` → `Consequence:用人单位与工会平等协商确定` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「与工会或者职工代表平等协商确定」
  - 节点 `{"label": "Consequence", "name": "用人单位与工会平等协商确定", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `ldhtf:4` → `Consequence:用人单位公示或告知劳动者` · `{"source_article": "ldhtf:4", "paragraph": 4, "item": null, "polarity": "positive"}`
  - 证据「用人单位应当将直接涉及劳动者切身利益的规章制度和重大事项决定公示，或者告知劳动者」
  - 节点 `{"label": "Consequence", "name": "用人单位公示或告知劳动者", "aliases": [], "bearer": "用人单位"}`
- `GOVERNS` `ldhtf:4` → `Procedure:协商` · `{"source_article": "ldhtf:4", "paragraph": 2, "item": null}`
  - 证据「与工会或者职工代表平等协商确定」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": []}`
- `GOVERNS` `ldhtf:4` → `Procedure:协商` · `{"source_article": "ldhtf:4", "paragraph": 3, "item": null}`
  - 证据「通过协商予以修改完善」
  - 节点 `{"label": "Procedure", "name": "协商", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

### 丢弃与请求异常

- `{"article": "ldhtf:4", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "直接涉及劳动者切身利益", "role": "define", "paragraph": 2, "item": null, "evidence": "直接涉及劳动者切身利益的规章制度或者重大事项", "aliases": []}}`

## 《劳动合同法》第二十六条 · `ldhtf:26`

### 原文

> 第二十六条 下列劳动合同无效或者部分无效：
> （一）以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的；
> （二）用人单位免除自己的法定责任、排除劳动者权利的；
> （三）违反法律、行政法规强制性规定的。
> 对劳动合同的无效或者部分无效有争议的，由劳动争议仲裁机构或者人民法院确认。

### 节点与边

- `ABOUT` `ldhtf:26` → `Concept:劳动合同无效` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「下列劳动合同无效或者部分无效：」
  - 节点 `{"label": "Concept", "name": "劳动合同无效", "aliases": ["劳动合同部分无效"]}`
- `ABOUT` `ldhtf:26` → `Concept:劳动合同无效确认` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null, "role": "define"}`
  - 证据「对劳动合同的无效或者部分无效有争议的，由劳动争议仲裁机构或者人民法院确认。」
  - 节点 `{"label": "Concept", "name": "劳动合同无效确认", "aliases": ["无效劳动合同确认"], "definition_articles": ["ldhtf:26"], "definition_article": "ldhtf:26"}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:劳动者以欺诈手段订立劳动合同` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 1}`
  - 证据「以欺诈、胁迫的手段或者乘人之危，使对方在违背真实意思的情况下订立或者变更劳动合同的」
  - 节点 `{"label": "Situation", "name": "劳动者以欺诈手段订立劳动合同", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:用人单位免除法定责任` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 2}`
  - 证据「用人单位免除自己的法定责任、排除劳动者权利的」
  - 节点 `{"label": "Situation", "name": "用人单位免除法定责任", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:26` → `Situation:劳动合同违反强制性规定` · `{"source_article": "ldhtf:26", "paragraph": 1, "item": 3}`
  - 证据「违反法律、行政法规强制性规定的」
  - 节点 `{"label": "Situation", "name": "劳动合同违反强制性规定", "aliases": [], "actor": "其他"}`
- `PROVIDES` `ldhtf:26` → `Consequence:劳动争议仲裁机构确认劳动合同无效` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Consequence", "name": "劳动争议仲裁机构确认劳动合同无效", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:26` → `Consequence:人民法院确认劳动合同无效` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Consequence", "name": "人民法院确认劳动合同无效", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `ldhtf:26` → `Procedure:劳动仲裁` · `{"source_article": "ldhtf:26", "paragraph": 2, "item": null}`
  - 证据「由劳动争议仲裁机构或者人民法院确认」
  - 节点 `{"label": "Procedure", "name": "劳动仲裁", "aliases": []}`

### ELABORATES 候选判定

- `jieshi1:35` → `ldhtf:26` 《劳动合同法》第二十六条 · 第 3 位 · 余弦 0.7886 · no · 置信度 0.92 · model_no。A 针对解除或终止劳动合同时就手续、工资、加班费、经济补偿或赔偿金等达成的协议，规定其效力及可撤销情形；B 针对劳动合同本身的无效或部分无效，规定无效事由及确认机构。两者适用对象和规则内容不同，A 并非对 B 的细化、补充或具体执行，且 A 未引用 B。

## 《劳动合同法》第七十二条 · `ldhtf:72`

### 原文

> 第七十二条 非全日制用工小时计酬标准不得低于用人单位所在地人民政府规定的最低小时工资标准。
> 非全日制用工劳动报酬结算支付周期最长不得超过十五日。

### 节点与边

- `ABOUT` `ldhtf:72` → `Concept:非全日制用工` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「非全日制用工」
  - 节点 `{"label": "Concept", "name": "非全日制用工", "aliases": ["非全日制"]}`
- `ABOUT` `ldhtf:72` → `Concept:最低小时工资标准` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「最低小时工资标准」
  - 节点 `{"label": "Concept", "name": "最低小时工资标准", "aliases": ["小时最低工资"]}`
- `ABOUT` `ldhtf:72` → `Concept:劳动报酬结算支付周期` · `{"source_article": "ldhtf:72", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「劳动报酬结算支付周期」
  - 节点 `{"label": "Concept", "name": "劳动报酬结算支付周期", "aliases": ["工资支付周期"]}`
- `APPLIES_WHEN` `ldhtf:72` → `Situation:用人单位采用非全日制用工` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null}`
  - 证据「非全日制用工」
  - 节点 `{"label": "Situation", "name": "用人单位采用非全日制用工", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `ldhtf:72` → `Consequence:用人单位支付不低于最低小时工资标准` · `{"source_article": "ldhtf:72", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「非全日制用工小时计酬标准不得低于用人单位所在地人民政府规定的最低小时工资标准」
  - 节点 `{"label": "Consequence", "name": "用人单位支付不低于最低小时工资标准", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `ldhtf:72` → `Consequence:用人单位结算支付周期不超过十五日` · `{"source_article": "ldhtf:72", "paragraph": 2, "item": null, "polarity": "negative"}`
  - 证据「非全日制用工劳动报酬结算支付周期最长不得超过十五日」
  - 节点 `{"label": "Consequence", "name": "用人单位结算支付周期不超过十五日", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动合同法》第八十四条 · `ldhtf:84`

### 原文

> 第八十四条 用人单位违反本法规定，扣押劳动者居民身份证等证件的，由劳动行政部门责令限期退还劳动者本人，并依照有关法律规定给予处罚。
> 用人单位违反本法规定，以担保或者其他名义向劳动者收取财物的，由劳动行政部门责令限期退还劳动者本人，并以每人五百元以上二千元以下的标准处以罚款；给劳动者造成损害的，应当承担赔偿责任。
> 劳动者依法解除或者终止劳动合同，用人单位扣押劳动者档案或者其他物品的，依照前款规定处罚。

### 节点与边

- `ABOUT` `ldhtf:84` → `Concept:扣押劳动者证件` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「扣押劳动者居民身份证等证件」
  - 节点 `{"label": "Concept", "name": "扣押劳动者证件", "aliases": ["扣押身份证"]}`
- `ABOUT` `ldhtf:84` → `Concept:收取财物` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「以担保或者其他名义向劳动者收取财物」
  - 节点 `{"label": "Concept", "name": "收取财物", "aliases": ["违法收取财物"]}`
- `ABOUT` `ldhtf:84` → `Concept:扣押劳动者档案` · `{"source_article": "ldhtf:84", "paragraph": 3, "item": null, "role": "main"}`
  - 证据「扣押劳动者档案或者其他物品」
  - 节点 `{"label": "Concept", "name": "扣押劳动者档案", "aliases": ["扣押档案物品"]}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位扣押劳动者证件` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null}`
  - 证据「用人单位违反本法规定，扣押劳动者居民身份证等证件的」
  - 节点 `{"label": "Situation", "name": "用人单位扣押劳动者证件", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位以担保名义收取财物` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null}`
  - 证据「用人单位违反本法规定，以担保或者其他名义向劳动者收取财物的」
  - 节点 `{"label": "Situation", "name": "用人单位以担保名义收取财物", "aliases": [], "actor": "用人单位"}`
- `APPLIES_WHEN` `ldhtf:84` → `Situation:用人单位扣押劳动者档案物品` · `{"source_article": "ldhtf:84", "paragraph": 3, "item": null}`
  - 证据「劳动者依法解除或者终止劳动合同，用人单位扣押劳动者档案或者其他物品的」
  - 节点 `{"label": "Situation", "name": "用人单位扣押劳动者档案物品", "aliases": [], "actor": "用人单位"}`
- `PROVIDES` `ldhtf:84` → `Consequence:劳动行政部门责令限期退还` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令限期退还", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:84` → `Consequence:依照有关法律规定给予处罚` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「依照有关法律规定给予处罚」
  - 节点 `{"label": "Consequence", "name": "依照有关法律规定给予处罚", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:84` → `Consequence:劳动行政部门责令限期退还` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令限期退还", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:84` → `Consequence:按每人五百元以上二千元以下罚款` · `{"source_article": "ldhtf:84", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「以每人五百元以上二千元以下的标准处以罚款」
  - 节点 `{"label": "Consequence", "name": "按每人五百元以上二千元以下罚款", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `ldhtf:84` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:84", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令限期退还劳动者本人」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动合同法》第九十二条 · `ldhtf:92`

### 原文

> 第九十二条 违反本法规定，未经许可，擅自经营劳务派遣业务的，由劳动行政部门责令停止违法行为，没收违法所得，并处违法所得一倍以上五倍以下的罚款；没有违法所得的，可以处五万元以下的罚款。
> 劳务派遣单位、用工单位违反本法有关劳务派遣规定的，由劳动行政部门责令限期改正；逾期不改正的，以每人五千元以上一万元以下的标准处以罚款，对劳务派遣单位，吊销其劳务派遣业务经营许可证。用工单位给被派遣劳动者造成损害的，劳务派遣单位与用工单位承担连带赔偿责任。

### 节点与边

- `ABOUT` `ldhtf:92` → `Concept:劳务派遣` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳务派遣」
  - 节点 `{"label": "Concept", "name": "劳务派遣", "aliases": ["人力公司派遣", "劳务派遣业务", "外包派遣", "派遣", "派遣用工"]}`
- `ABOUT` `ldhtf:92` → `Concept:连带赔偿责任` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「连带赔偿责任」
  - 节点 `{"label": "Concept", "name": "连带赔偿责任", "aliases": ["连带责任"]}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:未经许可擅自经营劳务派遣业务` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null}`
  - 证据「未经许可，擅自经营劳务派遣业务的」
  - 节点 `{"label": "Situation", "name": "未经许可擅自经营劳务派遣业务", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:劳务派遣单位违反劳务派遣规定` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null}`
  - 证据「劳务派遣单位、用工单位违反本法有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "劳务派遣单位违反劳务派遣规定", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:用工单位违反劳务派遣规定` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null}`
  - 证据「劳务派遣单位、用工单位违反本法有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "用工单位违反劳务派遣规定", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `ldhtf:92` → `Situation:用工单位给被派遣劳动者造成损害` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null}`
  - 证据「用工单位给被派遣劳动者造成损害的」
  - 节点 `{"label": "Situation", "name": "用工单位给被派遣劳动者造成损害", "aliases": [], "actor": "其他"}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门责令停止违法行为` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「由劳动行政部门责令停止违法行为」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令停止违法行为", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门没收违法所得` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「没收违法所得」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门没收违法所得", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:92` → `Consequence:劳动行政部门责令限期改正` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「由劳动行政部门责令限期改正」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令限期改正", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf:92` → `Consequence:吊销劳务派遣业务经营许可证` · `{"source_article": "ldhtf:92", "paragraph": 2, "item": null, "polarity": "negative"}`
  - 证据「吊销其劳务派遣业务经营许可证」
  - 节点 `{"label": "Consequence", "name": "吊销劳务派遣业务经营许可证", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `ldhtf:92` → `Procedure:劳动保障监察` · `{"source_article": "ldhtf:92", "paragraph": 1, "item": null}`
  - 证据「由劳动行政部门责令停止违法行为」
  - 节点 `{"label": "Procedure", "name": "劳动保障监察", "aliases": []}`

### ELABORATES 候选判定

- `ldhtf_ssl:35` → `ldhtf:92` 《劳动合同法》第九十二条 · 第 1 位 · 余弦 0.8893 · yes · 置信度 0.85 · invalid_paragraph。A第三十五条针对用工单位违反劳务派遣规定的行为，细化了B第九十二条第二款的责令改正与罚款规定，将罚款标准具体化为每位被派遣劳动者1000元以上5000元以下，并重申连带赔偿责任，属于对B基础规则的具体执行。

## 《劳动合同法实施条例》第十五条 · `ldhtf_ssl:15`

### 原文

> 第十五条 劳动者在试用期的工资不得低于本单位相同岗位最低档工资的80%或者不得低于劳动合同约定工资的80%，并不得低于用人单位所在地的最低工资标准。

### 节点与边

- `ABOUT` `ldhtf_ssl:15` → `Concept:试用期工资` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动者在试用期的工资」
  - 节点 `{"label": "Concept", "name": "试用期工资", "aliases": ["试用期工资标准"]}`
- `ABOUT` `ldhtf_ssl:15` → `Concept:最低工资标准` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用人单位所在地的最低工资标准」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": ["最低工资"]}`
- `APPLIES_WHEN` `ldhtf_ssl:15` → `Situation:劳动者在试用期` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null}`
  - 证据「劳动者在试用期」
  - 节点 `{"label": "Situation", "name": "劳动者在试用期", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `ldhtf_ssl:15` → `Consequence:用人单位支付试用期工资不低于最低工资标准` · `{"source_article": "ldhtf_ssl:15", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「不得低于用人单位所在地的最低工资标准」
  - 节点 `{"label": "Consequence", "name": "用人单位支付试用期工资不低于最低工资标准", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- `ldhtf_ssl:15` → `ldhtf:20` 《劳动合同法》第二十条 · 第 1 位 · 余弦 0.9257 · no · 置信度 0.85 · model_no。A第十五条与B第二十条属于同一主题的平行规定，内容基本重复（均为试用期工资不得低于本单位相同岗位最低档工资或劳动合同约定工资的80%，且不低于当地最低工资标准），A并未在无引用情况下对B作出实质细化或补充，仅表述略有差异，不构成下位规定对上位规则的具体化。
- `ldhtf_ssl:15` → `ldhtf:55` 《劳动合同法》第五十五条 · 第 2 位 · 余弦 0.7873 · no · 置信度 0.95 · model_no。A条（实施条例第十五条）规定试用期工资下限（本单位同岗位最低档工资或合同约定工资的80%，且不低于当地最低工资标准），属于对试用期工资的具体量化规则；B条（劳动合同法第五十五条）规定集体合同及劳动合同标准不得低于当地最低标准或集体合同标准，涉及集体合同与劳动合同标准的关系。两者主题不同，B并未提供A所具体化的基础规则，A也不是对B的细化或执行。
- `ldhtf_ssl:15` → `ldhtf:83` 《劳动合同法》第八十三条 · 第 3 位 · 余弦 0.7762 · no · 置信度 0.95 · model_no。A条（实施条例第十五条）规定试用期工资下限，B条（劳动合同法第八十三条）规定违法约定试用期的行政改正与赔偿金责任，二者主题不同，B并未提供A所具体化的试用期工资规则，A也不是对B的细化或执行。
- `ldhtf_ssl:15` → `ldhtf:19` 《劳动合同法》第十九条 · 第 4 位 · 余弦 0.7697 · no · 置信度 0.95 · model_no。B（《劳动合同法》第十九条）规定的是试用期期限、次数及禁止约定情形，A（《劳动合同法实施条例》第十五条）规定的是试用期工资下限，二者主题不同，A 并非对 B 任何条款的细化或具体执行，B 也未提供 A 所具体化的基础规则。
- `ldhtf_ssl:15` → `ldf:21` 《劳动法》第二十一条 · 第 5 位 · 余弦 0.7685 · no · 置信度 0.95 · model_no。B仅规定试用期可以约定及最长六个月，未涉及试用期工资标准；A规定的是试用期工资下限，属于对工资保障规则的补充，并非对B试用期期限规则的具体化，二者主题不同。

### 丢弃与请求异常

- `{"article": "ldhtf_ssl:15", "bucket": "consequences", "reason": "invalid_name", "term": {"name": "用人单位支付试用期工资不低于约定工资80%", "bearer": "用人单位", "polarity": "negative", "paragraph": 1, "item": null, "evidence": "不得低于劳动合同约定工资的80%", "aliases": []}}`

## 《劳动合同法实施条例》第二十七条 · `ldhtf_ssl:27`

### 原文

> 第二十七条 劳动合同法第四十七条规定的经济补偿的月工资按照劳动者应得工资计算，包括计时工资或者计件工资以及奖金、津贴和补贴等货币性收入。劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的，按照当地最低工资标准计算。劳动者工作不满12个月的，按照实际工作的月数计算平均工资。

### 节点与边

- `ABOUT` `ldhtf_ssl:27` → `Concept:经济补偿` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经济补偿」
  - 节点 `{"label": "Concept", "name": "经济补偿", "aliases": ["N", "离职补偿", "补偿金", "遣散费"]}`
- `ABOUT` `ldhtf_ssl:27` → `Concept:最低工资标准` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「当地最低工资标准」
  - 节点 `{"label": "Concept", "name": "最低工资标准", "aliases": ["最低工资"]}`
- `APPLIES_WHEN` `ldhtf_ssl:27` → `Situation:劳动者工作不满12个月` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null}`
  - 证据「劳动者工作不满12个月的」
  - 节点 `{"label": "Situation", "name": "劳动者工作不满12个月", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `ldhtf_ssl:27` → `Situation:劳动者平均工资低于最低工资标准` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null}`
  - 证据「劳动者在劳动合同解除或者终止前12个月的平均工资低于当地最低工资标准的」
  - 节点 `{"label": "Situation", "name": "劳动者平均工资低于最低工资标准", "aliases": [], "actor": "劳动者"}`
- `PROVIDES` `ldhtf_ssl:27` → `Consequence:用人单位按最低工资标准计算` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「按照当地最低工资标准计算」
  - 节点 `{"label": "Consequence", "name": "用人单位按最低工资标准计算", "aliases": [], "bearer": "用人单位"}`
- `PROVIDES` `ldhtf_ssl:27` → `Consequence:用人单位按实际工作月数计算` · `{"source_article": "ldhtf_ssl:27", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「按照实际工作的月数计算平均工资」
  - 节点 `{"label": "Consequence", "name": "用人单位按实际工作月数计算", "aliases": [], "bearer": "用人单位"}`

### ELABORATES 候选判定

- `ldhtf_ssl:27` → `jieshi1:36` 《劳动争议解释（一）》第三十六条 · 第 1 位 · 余弦 0.8248 · no · 置信度 0.95 · model_no。A 规定的是《劳动合同法》第四十七条经济补偿的月工资计算口径（应得工资、低于最低工资标准时按最低工资标准、不满12个月按实际月数），B 规定的是竞业限制未约定经济补偿时按解除或终止前十二个月平均工资的30%支付及低于最低工资标准时的处理。二者虽都涉及“月平均工资”和最低工资标准，但适用情形和法律依据不同，B 并非 A 所具体化的基础规则，A 也不是对 B 的细化或补充。
- `ldhtf_ssl:27` → `ldhtf:46` 《劳动合同法》第四十六条 · 第 2 位 · 余弦 0.8209 · no · 置信度 0.95 · model_no。A（《劳动合同法实施条例》第二十七条）细化的是《劳动合同法》第四十七条关于经济补偿计算标准（月工资如何计算）的规定，而非第四十六条关于何种情形应支付经济补偿的规定。B（第四十六条）规定的是支付经济补偿的适用情形，A规定的是经济补偿月工资的计算方法，二者主题不同，A并非对B的具体化或补充执行。
- `ldhtf_ssl:27` → `ldhtf:97` 《劳动合同法》第九十七条 · 第 3 位 · 余弦 0.7943 · no · 置信度 0.95 · model_no。A（实施条例第二十七条）细化的是《劳动合同法》第四十七条经济补偿月工资的计算口径；B（第九十七条）规定的是本法施行前后劳动合同存续、订立及经济补偿年限的过渡适用规则。B 并未提供 A 所具体化的经济补偿月工资计算基础规则，二者主题不同，不构成上位规定与下位细化关系。
- `ldhtf_ssl:27` → `ldf:28` 《劳动法》第二十八条 · 第 4 位 · 余弦 0.7893 · no · 置信度 0.85 · model_no。B（《劳动法》第二十八条）仅规定依据第二十四、二十六、二十七条解除合同时应依照国家有关规定给予经济补偿，属于原则性授权/援引，并未确立经济补偿月工资的计算规则；A（《劳动合同法实施条例》第二十七条）细化的是《劳动合同法》第四十七条经济补偿月工资的计算口径，其直接上位依据是《劳动合同法》第四十七条而非《劳动法》第二十八条，二者不构成A对B的具体化关系。
- `ldhtf_ssl:27` → `ldhtf:85` 《劳动合同法》第八十五条 · 第 5 位 · 余弦 0.7760 · no · 置信度 0.93 · model_no。A（实施条例第二十七条）规定的是经济补偿月工资的计算口径（应得工资范围、低于最低工资标准时按最低工资标准计算、不满12个月按实际月数计算），属于对《劳动合同法》第四十七条经济补偿计算基数的细化；B（第八十五条）规定的是用人单位未及时足额支付劳动报酬、低于最低工资标准支付工资、不支付加班费、不支付经济补偿等违法情形的行政责任与加付赔偿金。二者主题不同，B 并未提供 A 所具体化的经济补偿月工资计算基础规则，A 也不是对 B 的执行性细化。

## 《劳动合同法实施条例》第二十九条 · `ldhtf_ssl:29`

### 原文

> 第二十九条 用工单位应当履行劳动合同法第六十二条规定的义务，维护被派遣劳动者的合法权益。

### 节点与边

- `ABOUT` `ldhtf_ssl:29` → `Concept:劳务派遣` · `{"source_article": "ldhtf_ssl:29", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「用工单位应当履行劳动合同法第六十二条规定的义务，维护被派遣劳动者的合法权益。」
  - 节点 `{"label": "Concept", "name": "劳务派遣", "aliases": ["人力公司派遣", "劳务派遣业务", "外包派遣", "派遣", "派遣用工"]}`
- `APPLIES_WHEN` `ldhtf_ssl:29` → `Situation:用工单位违反劳务派遣规定` · `{"source_article": "ldhtf_ssl:29", "paragraph": 1, "item": null}`
  - 证据「用工单位应当履行劳动合同法第六十二条规定的义务」
  - 节点 `{"label": "Situation", "name": "用工单位违反劳务派遣规定", "aliases": [], "actor": "其他"}`

### ELABORATES 候选判定

- `ldhtf_ssl:29` → `ldhtf:29` 《劳动合同法》第二十九条 · 第 1 位 · 余弦 0.7876 · no · 置信度 0.95 · model_no。A 规定用工单位应履行《劳动合同法》第六十二条规定的义务（劳务派遣中用工单位的法定义务），B 规定用人单位与劳动者应按劳动合同约定全面履行义务。两者适用主体和情形不同，A 并非对 B 的细化或具体执行，且 A 明确引用的是第六十二条而非第二十九条。
- `ldhtf_ssl:29` → `ldhtf:64` 《劳动合同法》第六十四条 · 第 2 位 · 余弦 0.7784 · no · 置信度 0.95 · model_no。A第二十九条要求用工单位履行《劳动合同法》第六十二条规定的义务，其上位依据是第六十二条；B第六十四条仅规定被派遣劳动者参加或组织工会的权利，与A所细化的第六十二条义务无关，二者主题不同，A并未细化B的规定。
- `ldhtf_ssl:29` → `ldhtf:59` 《劳动合同法》第五十九条 · 第 3 位 · 余弦 0.7661 · no · 置信度 0.92 · model_no。A第二十九条要求用工单位履行《劳动合同法》第六十二条规定的义务，属于对第六十二条的援引和具体化；B第五十九条规范的是劳务派遣协议的订立及派遣期限确定，与A所细化的第六十二条义务并非同一基础规则，A并未细化或补充B的规定。
- `ldhtf_ssl:29` → `ldhtf:58` 《劳动合同法》第五十八条 · 第 4 位 · 余弦 0.7645 · no · 置信度 0.95 · model_no。A第二十九条要求用工单位履行《劳动合同法》第六十二条规定的义务，其上位依据是第六十二条而非第五十八条；B第五十八条规范的是劳务派遣单位作为用人单位的义务及劳动合同内容，二者主体不同、规则基础不同，A并未细化或具体执行B的规定。
- `ldhtf_ssl:29` → `ldhtf:63` 《劳动合同法》第六十三条 · 第 5 位 · 余弦 0.7636 · no · 置信度 0.95 · model_no。A第二十九条要求用工单位履行《劳动合同法》第六十二条规定的义务，属于对第六十二条的援引和具体化；B第六十三条则规定同工同酬权利及劳动报酬分配办法，两者主题不同。A并未细化、补充或具体执行B的同工同酬规定，且A明确引用的是第六十二条而非第六十三条。

## 《劳动合同法实施条例》第三十五条 · `ldhtf_ssl:35`

### 原文

> 第三十五条 用工单位违反劳动合同法和本条例有关劳务派遣规定的，由劳动行政部门和其他有关主管部门责令改正；情节严重的，以每位被派遣劳动者1000元以上5000元以下的标准处以罚款；给被派遣劳动者造成损害的，劳务派遣单位和用工单位承担连带赔偿责任。

### 节点与边

- `ABOUT` `ldhtf_ssl:35` → `Concept:劳务派遣` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳务派遣规定」
  - 节点 `{"label": "Concept", "name": "劳务派遣", "aliases": ["人力公司派遣", "劳务派遣业务", "外包派遣", "派遣", "派遣用工"]}`
- `ABOUT` `ldhtf_ssl:35` → `Concept:连带赔偿责任` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「连带赔偿责任」
  - 节点 `{"label": "Concept", "name": "连带赔偿责任", "aliases": ["连带责任"]}`
- `APPLIES_WHEN` `ldhtf_ssl:35` → `Situation:用工单位违反劳务派遣规定` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null}`
  - 证据「用工单位违反劳动合同法和本条例有关劳务派遣规定的」
  - 节点 `{"label": "Situation", "name": "用工单位违反劳务派遣规定", "aliases": [], "actor": "其他"}`
- `APPLIES_WHEN` `ldhtf_ssl:35` → `Situation:用工单位给被派遣劳动者造成损害` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null}`
  - 证据「给被派遣劳动者造成损害的」
  - 节点 `{"label": "Situation", "name": "用工单位给被派遣劳动者造成损害", "aliases": [], "actor": "其他"}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:劳动行政部门责令限期改正` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「由劳动行政部门和其他有关主管部门责令改正」
  - 节点 `{"label": "Consequence", "name": "劳动行政部门责令限期改正", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:按每人一千元以上五千元以下罚款` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「以每位被派遣劳动者1000元以上5000元以下的标准处以罚款」
  - 节点 `{"label": "Consequence", "name": "按每人一千元以上五千元以下罚款", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldhtf_ssl:35` → `Consequence:劳务派遣单位和用工单位承担连带赔偿责任` · `{"source_article": "ldhtf_ssl:35", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「劳务派遣单位和用工单位承担连带赔偿责任」
  - 节点 `{"label": "Consequence", "name": "劳务派遣单位和用工单位承担连带赔偿责任", "aliases": [], "bearer": "其他"}`

### ELABORATES 候选判定

- `ldhtf_ssl:35` → `ldhtf:92` 《劳动合同法》第九十二条 · 第 1 位 · 余弦 0.8893 · yes · 置信度 0.85 · invalid_paragraph。A第三十五条针对用工单位违反劳务派遣规定的行为，细化了B第九十二条第二款的责令改正与罚款规定，将罚款标准具体化为每位被派遣劳动者1000元以上5000元以下，并重申连带赔偿责任，属于对B基础规则的具体执行。
- `ldhtf_ssl:35` → `ldhtf:65` 《劳动合同法》第六十五条 · 第 2 位 · 余弦 0.7882 · no · 置信度 0.95 · model_no。A（实施条例第35条）规定用工单位违反劳务派遣规定的行政责任与连带赔偿责任，B（劳动合同法第65条）规定被派遣劳动者的解除权及用工单位退回、派遣单位解除劳动合同的情形。二者主题不同，A并非对B第65条规定的细化、补充或具体执行，B也未提供A所具体化的基础规则。
- `ldhtf_ssl:35` → `ldhtf:62` 《劳动合同法》第六十二条 · 第 3 位 · 余弦 0.7833 · no · 置信度 0.92 · model_no。B（《劳动合同法》第六十二条）规定的是用工单位在劳务派遣中应履行的具体义务（劳动条件、告知、加班费、培训、工资调整、禁止再派遣），而A（《劳动合同法实施条例》第三十五条）规定的是用工单位违反劳务派遣规定时的行政责任（责令改正、罚款）和连带赔偿责任，属于法律责任条款，并非对B所列义务的细化、补充或具体执行；两者主题不同，A未具体化B的基础规则。
- `ldhtf_ssl:35` → `ldhtf:59` 《劳动合同法》第五十九条 · 第 4 位 · 余弦 0.7738 · no · 置信度 0.92 · model_no。B（《劳动合同法》第五十九条）规定的是劳务派遣协议的订立及内容要求、派遣期限确定规则；A（《劳动合同法实施条例》第三十五条）规定的是用工单位违反劳务派遣规定的行政责任与连带赔偿责任，属于法律责任条款，并非对B所设协议订立与期限规则的具体化或补充执行，二者主题不同，A未细化B的规定。
- `ldhtf_ssl:35` → `ldf:95` 《劳动法》第九十五条 · 第 5 位 · 余弦 0.7717 · no · 置信度 0.97 · model_no。A 针对用工单位违反劳务派遣规定的行政处罚与连带赔偿责任，B 针对用人单位违反女职工和未成年工保护规定的责令改正、罚款与赔偿责任。两者适用主体和违法情形完全不同，A 并非对 B 的细化、补充或具体执行，仅共享“责令改正、罚款、赔偿”等一般性责任表述。

## 《劳动合同法实施条例》第三十八条 · `ldhtf_ssl:38`

### 原文

> 第三十八条 本条例自公布之日起施行。

### 节点与边

- 无新增关联。

### ELABORATES 候选判定

- `ldhtf_ssl:38` → `ldhtf:98` 《劳动合同法》第九十八条 · 第 1 位 · 余弦 0.8207 · no · 置信度 0.97 · model_no。A规定的是《劳动合同法实施条例》自身的施行日期（自公布之日起施行），B规定的是《劳动合同法》的施行日期（2008年1月1日）。两者是各自法规的生效条款，属于平行规定，A并未细化、补充或具体执行B的施行日期规则，B也未提供A所具体化的基础规则。
- `ldhtf_ssl:38` → `ldf:107` 《劳动法》第一百零七条 · 第 2 位 · 余弦 0.7168 · no · 置信度 0.97 · model_no。A是《劳动合同法实施条例》的施行日期条款，B是《劳动法》的施行日期条款，二者均为各自法规的生效时间规定，属于相同主题的平行规定，A并未细化、补充或具体执行B的施行日期规则，也不存在下位规定具体化上位规定的关系。
- `ldhtf_ssl:38` → `shbxf:98` 《社会保险法》第九十八条 · 第 3 位 · 余弦 0.6972 · no · 置信度 0.98 · model_no。A是《劳动合同法实施条例》的施行日期条款，B是《社会保险法》的施行日期条款，二者仅同为法规生效日期规定，属不同法律文件各自的施行条款，不存在A细化、补充或具体执行B规定的关系。
- `ldhtf_ssl:38` → `ldhtf:97` 《劳动合同法》第九十七条 · 第 4 位 · 余弦 0.6970 · no · 置信度 0.97 · model_no。A第三十八条仅规定条例的施行日期，属于生效时间条款；B第九十七条是劳动合同法施行前已订立合同、已建立劳动关系及经济补偿年限的过渡性规定。A并未细化、补充或具体执行B的任何规则，二者主题不同，不存在下位规定对上位规则的细化关系。
- `ldhtf_ssl:38` → `ldf:28` 《劳动法》第二十八条 · 第 5 位 · 余弦 0.6960 · no · 置信度 0.98 · model_no。A是《劳动合同法实施条例》的施行日期条款，属于法规生效时间规定；B是《劳动法》关于用人单位解除劳动合同应给予经济补偿的实体规则。A并未细化、补充或具体执行B的经济补偿规定，二者主题与内容均无具体化关系。

## 《劳动争议调解仲裁法》第一条 · `ldzytjzcf:1`

### 原文

> 第一条 为了公正及时解决劳动争议，保护当事人合法权益，促进劳动关系和谐稳定，制定本法。

### 节点与边

- `ABOUT` `ldzytjzcf:1` → `Concept:劳动争议` · `{"source_article": "ldzytjzcf:1", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议」
  - 节点 `{"label": "Concept", "name": "劳动争议", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动争议调解仲裁法》第十一条 · `ldzytjzcf:11`

### 原文

> 第十一条 劳动争议调解组织的调解员应当由公道正派、联系群众、热心调解工作，并具有一定法律知识、政策水平和文化水平的成年公民担任。

### 节点与边

- `ABOUT` `ldzytjzcf:11` → `Concept:劳动争议调解组织` · `{"source_article": "ldzytjzcf:11", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议调解组织的调解员」
  - 节点 `{"label": "Concept", "name": "劳动争议调解组织", "aliases": []}`
- `ABOUT` `ldzytjzcf:11` → `Concept:调解员` · `{"source_article": "ldzytjzcf:11", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「调解员应当由公道正派、联系群众、热心调解工作，并具有一定法律知识、政策水平和文化水平的成年公民担任」
  - 节点 `{"label": "Concept", "name": "调解员", "aliases": ["劳动争议调解员"], "definition_articles": ["ldzytjzcf:11"], "definition_article": "ldzytjzcf:11"}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动争议调解仲裁法》第十八条 · `ldzytjzcf:18`

### 原文

> 第十八条 国务院劳动行政部门依照本法有关规定制定仲裁规则。省、自治区、直辖市人民政府劳动行政部门对本行政区域的劳动争议仲裁工作进行指导。

### 节点与边

- `ABOUT` `ldzytjzcf:18` → `Concept:仲裁规则` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「仲裁规则」
  - 节点 `{"label": "Concept", "name": "仲裁规则", "aliases": []}`
- `ABOUT` `ldzytjzcf:18` → `Concept:劳动争议仲裁工作指导` · `{"source_article": "ldzytjzcf:18", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「对本行政区域的劳动争议仲裁工作进行指导」
  - 节点 `{"label": "Concept", "name": "劳动争议仲裁工作指导", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《劳动争议调解仲裁法》第四十九条 · `ldzytjzcf:49`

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
  - 节点 `{"label": "Procedure", "name": "终局裁决", "aliases": []}`
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": []}`
- `ABOUT` `ldzytjzcf:49` → `Concept:撤销仲裁裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「申请撤销裁决」
  - 节点 `{"label": "Concept", "name": "撤销仲裁裁决", "aliases": ["撤销裁决"]}`
- `ABOUT` `ldzytjzcf:49` → `Concept:劳动争议仲裁委员会` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「劳动争议仲裁委员会」
  - 节点 `{"label": "Concept", "name": "劳动争议仲裁委员会", "aliases": []}`
- `PROVIDES` `ldzytjzcf:49` → `Consequence:人民法院裁定撤销仲裁裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 2, "item": null, "polarity": "positive"}`
  - 证据「应当裁定撤销」
  - 节点 `{"label": "Consequence", "name": "人民法院裁定撤销仲裁裁决", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `ldzytjzcf:49` → `Consequence:当事人可就劳动争议事项提起诉讼` · `{"source_article": "ldzytjzcf:49", "paragraph": 3, "item": null, "polarity": "positive"}`
  - 证据「当事人可以自收到裁定书之日起十五日内就该劳动争议事项向人民法院提起诉讼」
  - 节点 `{"label": "Consequence", "name": "当事人可就劳动争议事项提起诉讼", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `ldzytjzcf:49` → `Procedure:撤销仲裁裁决` · `{"source_article": "ldzytjzcf:49", "paragraph": 1, "item": null}`
  - 证据「向劳动争议仲裁委员会所在地的中级人民法院申请撤销裁决」
  - 节点 `{"label": "Procedure", "name": "撤销仲裁裁决", "aliases": []}`
- `GOVERNS` `ldzytjzcf:49` → `Procedure:一审诉讼` · `{"source_article": "ldzytjzcf:49", "paragraph": 3, "item": null}`
  - 证据「就该劳动争议事项向人民法院提起诉讼」
  - 节点 `{"label": "Procedure", "name": "一审诉讼", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

### 丢弃与请求异常

- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "用人单位有证据证明裁决适用法律错误", "actor": "用人单位", "paragraph": 1, "item": "（一）", "evidence": "适用法律、法规确有错误的", "aliases": []}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "劳动争议仲裁委员会无管辖权", "actor": "其他", "paragraph": 1, "item": "（二）", "evidence": "劳动争议仲裁委员会无管辖权的", "aliases": []}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "仲裁违反法定程序", "actor": "其他", "paragraph": 1, "item": "（三）", "evidence": "违反法定程序的", "aliases": []}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "裁决所根据的证据是伪造", "actor": "其他", "paragraph": 1, "item": "（四）", "evidence": "裁决所根据的证据是伪造的", "aliases": []}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "对方当事人隐瞒足以影响公正裁决的证据", "actor": "其他", "paragraph": 1, "item": "（五）", "evidence": "对方当事人隐瞒了足以影响公正裁决的证据的", "aliases": []}}`
- `{"article": "ldzytjzcf:49", "bucket": "situations", "reason": "invalid_item", "term": {"name": "仲裁员索贿受贿徇私舞弊枉法裁决", "actor": "其他", "paragraph": 1, "item": "（六）", "evidence": "仲裁员在仲裁该案时有索贿受贿、徇私舞弊、枉法裁决行为的", "aliases": []}}`

## 《劳动争议调解仲裁法》第五十二条 · `ldzytjzcf:52`

### 原文

> 第五十二条 事业单位实行聘用制的工作人员与本单位发生劳动争议的，依照本法执行；法律、行政法规或者国务院另有规定的，依照其规定。

### 节点与边

- `ABOUT` `ldzytjzcf:52` → `Concept:劳动争议` · `{"source_article": "ldzytjzcf:52", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「事业单位实行聘用制的工作人员与本单位发生劳动争议的，依照本法执行」
  - 节点 `{"label": "Concept", "name": "劳动争议", "aliases": []}`
- `APPLIES_WHEN` `ldzytjzcf:52` → `Situation:事业单位聘用制工作人员发生劳动争议` · `{"source_article": "ldzytjzcf:52", "paragraph": 1, "item": null}`
  - 证据「事业单位实行聘用制的工作人员与本单位发生劳动争议的」
  - 节点 `{"label": "Situation", "name": "事业单位聘用制工作人员发生劳动争议", "aliases": [], "actor": "劳动者"}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《社会保险法》第二十条 · `shbxf:20`

### 原文

> 第二十条 国家建立和完善新型农村社会养老保险制度。
> 新型农村社会养老保险实行个人缴费、集体补助和政府补贴相结合。

### 节点与边

- `ABOUT` `shbxf:20` → `Concept:个人缴费` · `{"source_article": "shbxf:20", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「个人缴费」
  - 节点 `{"label": "Concept", "name": "个人缴费", "aliases": []}`
- `ABOUT` `shbxf:20` → `Concept:政府补贴` · `{"source_article": "shbxf:20", "paragraph": 2, "item": null, "role": "main"}`
  - 证据「政府补贴」
  - 节点 `{"label": "Concept", "name": "政府补贴", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

### 丢弃与请求异常

- `{"article": "shbxf:20", "bucket": "concepts", "reason": "invalid_name", "term": {"name": "新型农村社会养老保险制度", "role": "main", "paragraph": 1, "item": null, "evidence": "新型农村社会养老保险制度", "aliases": ["新农保制度"]}}`

## 《社会保险法》第三十六条 · `shbxf:36`

### 原文

> 第三十六条 职工因工作原因受到事故伤害或者患职业病，且经工伤认定的，享受工伤保险待遇；其中，经劳动能力鉴定丧失劳动能力的，享受伤残待遇。
> 工伤认定和劳动能力鉴定应当简捷、方便。

### 节点与边

- `ABOUT` `shbxf:36` → `Concept:工伤保险待遇` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「享受工伤保险待遇」
  - 节点 `{"label": "Concept", "name": "工伤保险待遇", "aliases": ["工伤待遇", "工伤赔偿"]}`
- `ABOUT` `shbxf:36` → `Concept:工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经工伤认定」
  - 节点 `{"label": "Concept", "name": "工伤认定", "aliases": []}`
- `ABOUT` `shbxf:36` → `Concept:劳动能力鉴定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「经劳动能力鉴定丧失劳动能力的」
  - 节点 `{"label": "Concept", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工发生工伤` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「职工因工作原因受到事故伤害」
  - 节点 `{"label": "Situation", "name": "职工发生工伤", "aliases": ["职工因工作原因受到事故伤害"], "actor": "劳动者"}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工患职业病` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「患职业病」
  - 节点 `{"label": "Situation", "name": "职工患职业病", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工经工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经工伤认定的」
  - 节点 `{"label": "Situation", "name": "职工经工伤认定", "aliases": [], "actor": "劳动者"}`
- `APPLIES_WHEN` `shbxf:36` → `Situation:职工经劳动能力鉴定丧失劳动能力` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经劳动能力鉴定丧失劳动能力的」
  - 节点 `{"label": "Situation", "name": "职工经劳动能力鉴定丧失劳动能力", "aliases": [], "actor": "劳动者"}`
- `GOVERNS` `shbxf:36` → `Procedure:工伤认定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经工伤认定」
  - 节点 `{"label": "Procedure", "name": "工伤认定", "aliases": []}`
- `GOVERNS` `shbxf:36` → `Procedure:劳动能力鉴定` · `{"source_article": "shbxf:36", "paragraph": 1, "item": null}`
  - 证据「经劳动能力鉴定」
  - 节点 `{"label": "Procedure", "name": "劳动能力鉴定", "aliases": ["再次鉴定", "复查鉴定"]}`

### ELABORATES 候选判定

- `gsbxtl:4` → `shbxf:36` 《社会保险法》第三十六条 · 第 3 位 · 余弦 0.7516 · no · 置信度 0.95 · model_no。《社会保险法》第三十六条规定的是工伤认定后享受工伤保险待遇及劳动能力鉴定丧失劳动能力后享受伤残待遇的条件，以及工伤认定和劳动能力鉴定应简捷方便；《工伤保险条例》第四条则规定用人单位公示参保情况、遵守安全生产和职业病防治法规、预防工伤事故，以及职工发生工伤时用人单位应及时救治。两者主题不同，A 并非对 B 的细化、补充或具体执行，B 也未提供 A 所具体化的基础规则。
- `gsbxtl:15` → `shbxf:36` 《社会保险法》第三十六条 · 第 1 位 · 余弦 0.8589 · no · 置信度 0.85 · model_no。《社会保险法》第三十六条规定的是因工作原因受到事故伤害或患职业病经工伤认定后享受待遇的一般规则，而《工伤保险条例》第十五条规定的是“视同工伤”的三种特殊情形（突发疾病死亡、抢险救灾受伤、旧伤复发），属于对工伤认定范围的扩展性特别规定，并非对第三十六条一般规则的具体化或执行细化；两者主题相关但规则内容不同，A 未在无引用情况下细化 B 的规定。
- `gsbxtl:29` → `shbxf:36` 《社会保险法》第三十六条 · 第 1 位 · 余弦 0.6633 · no · 置信度 0.9 · model_no。A规定的是劳动能力鉴定委员会进行再次鉴定和复查鉴定的期限依照《工伤保险条例》第二十五条第二款执行，属于鉴定程序期限的具体安排；B规定的是工伤职工享受工伤保险待遇和伤残待遇的实体条件，并要求工伤认定和劳动能力鉴定应当简捷、方便。B并未提供A所具体化的期限规则，A也不是对B第2款“简捷、方便”原则的直接细化，二者主题和规范内容不同。
- `gsbxtl:32` → `shbxf:36` 《社会保险法》第三十六条 · 第 3 位 · 余弦 0.7676 · no · 置信度 0.85 · model_no。B第三十六条规定的是工伤认定后享受工伤保险待遇及劳动能力鉴定丧失劳动能力后享受伤残待遇的基础规则，并原则性要求工伤认定和劳动能力鉴定简捷方便；A第三十二条则具体规定工伤职工安装配置辅助器具的条件及费用从工伤保险基金支付，属于辅助器具配置与费用支付的具体规则，并非对B第三十六条待遇享受条件或鉴定程序规定的细化、补充或具体执行，二者主题不同，A未具体化B的规则。
- `gsbxtl:36` → `shbxf:36` 《社会保险法》第三十六条 · 第 2 位 · 余弦 0.8273 · yes · 置信度 0.86 · evidence_not_verbatim。《社会保险法》第三十六条仅确立工伤职工经认定后享受工伤保险待遇、经劳动能力鉴定丧失劳动能力后享受伤残待遇的基础规则，未规定具体待遇项目和标准；《工伤保险条例》第三十六条针对五级、六级伤残职工，具体细化了一次性伤残补助金、伤残津贴、保留劳动关系安排工作、解除劳动关系时的一次性工伤医疗补助金和伤残就业补助金等待遇标准与执行规则，属于对上位法律基础规定的具体化。

### 丢弃与请求异常

- `{"article": "shbxf:36", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "劳动者享受工伤保险待遇", "bearer": "劳动者", "paragraph": 1, "item": null, "evidence": "享受工伤保险待遇", "aliases": []}}`
- `{"article": "shbxf:36", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "劳动者享受伤残待遇", "bearer": "劳动者", "paragraph": 1, "item": null, "evidence": "享受伤残待遇", "aliases": []}}`

## 《社会保险法》第四十四条 · `shbxf:44`

### 原文

> 第四十四条 职工应当参加失业保险，由用人单位和职工按照国家规定共同缴纳失业保险费。

### 节点与边

- `ABOUT` `shbxf:44` → `Concept:失业保险` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「失业保险」
  - 节点 `{"label": "Concept", "name": "失业保险", "aliases": []}`
- `ABOUT` `shbxf:44` → `Concept:失业保险费` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「失业保险费」
  - 节点 `{"label": "Concept", "name": "失业保险费", "aliases": []}`
- `APPLIES_WHEN` `shbxf:44` → `Situation:职工参加失业保险` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null}`
  - 证据「职工应当参加失业保险」
  - 节点 `{"label": "Situation", "name": "职工参加失业保险", "aliases": [], "actor": "劳动者"}`
- `GOVERNS` `shbxf:44` → `Procedure:社会保险费征缴` · `{"source_article": "shbxf:44", "paragraph": 1, "item": null}`
  - 证据「共同缴纳失业保险费」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": []}`

### ELABORATES 候选判定

- `gsbxtl:4` → `shbxf:44` 《社会保险法》第四十四条 · 第 4 位 · 余弦 0.7422 · no · 置信度 0.98 · model_no。A《工伤保险条例》第四条规范工伤保险中用人单位的公示、安全生产与职业病防治义务及工伤救治义务；B《社会保险法》第四十四条规范失业保险的参保与缴费义务。两者主题不同（工伤保险 vs 失业保险），不存在细化、补充或具体执行关系。

### 丢弃与请求异常

- `{"article": "shbxf:44", "bucket": "consequences", "reason": "invalid_polarity", "term": {"name": "用人单位和职工共同缴纳失业保险费", "bearer": "用人单位", "paragraph": 1, "item": null, "evidence": "由用人单位和职工按照国家规定共同缴纳失业保险费", "aliases": []}}`

## 《社会保险法》第五十五条 · `shbxf:55`

### 原文

> 第五十五条 生育医疗费用包括下列各项：
> （一）生育的医疗费用；
> （二）计划生育的医疗费用；
> （三）法律、法规规定的其他项目费用。

### 节点与边

- `ABOUT` `shbxf:55` → `Concept:生育医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": null, "role": "define"}`
  - 证据「生育医疗费用包括下列各项：」
  - 节点 `{"label": "Concept", "name": "生育医疗费用", "aliases": ["生育医疗费", "生育的医疗费用"], "definition_articles": ["shbxf:55"], "definition_article": "shbxf:55"}`
- `ABOUT` `shbxf:55` → `Concept:生育医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": 1, "role": "main"}`
  - 证据「生育的医疗费用」
  - 节点 `{"label": "Concept", "name": "生育医疗费用", "aliases": ["生育医疗费", "生育的医疗费用"], "definition_articles": ["shbxf:55"], "definition_article": "shbxf:55"}`
- `ABOUT` `shbxf:55` → `Concept:计划生育的医疗费用` · `{"source_article": "shbxf:55", "paragraph": 1, "item": 2, "role": "main"}`
  - 证据「计划生育的医疗费用」
  - 节点 `{"label": "Concept", "name": "计划生育的医疗费用", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。

## 《社会保险法》第九十条 · `shbxf:90`

### 原文

> 第九十条 社会保险费征收机构擅自更改社会保险费缴费基数、费率，导致少收或者多收社会保险费的，由有关行政部门责令其追缴应当缴纳的社会保险费或者退还不应当缴纳的社会保险费；对直接负责的主管人员和其他直接责任人员依法给予处分。

### 节点与边

- `ABOUT` `shbxf:90` → `Concept:社会保险费缴费基数` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「社会保险费缴费基数」
  - 节点 `{"label": "Concept", "name": "社会保险费缴费基数", "aliases": ["缴费基数"]}`
- `ABOUT` `shbxf:90` → `Concept:社会保险费费率` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「费率」
  - 节点 `{"label": "Concept", "name": "社会保险费费率", "aliases": ["缴费费率"]}`
- `ABOUT` `shbxf:90` → `Concept:社会保险费征缴` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "role": "main"}`
  - 证据「社会保险费征收」
  - 节点 `{"label": "Concept", "name": "社会保险费征缴", "aliases": []}`
- `APPLIES_WHEN` `shbxf:90` → `Situation:征收机构擅自更改缴费基数费率` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null}`
  - 证据「社会保险费征收机构擅自更改社会保险费缴费基数、费率」
  - 节点 `{"label": "Situation", "name": "征收机构擅自更改缴费基数费率", "aliases": [], "actor": "其他"}`
- `PROVIDES` `shbxf:90` → `Consequence:有关行政部门责令追缴社会保险费` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「由有关行政部门责令其追缴应当缴纳的社会保险费」
  - 节点 `{"label": "Consequence", "name": "有关行政部门责令追缴社会保险费", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `shbxf:90` → `Consequence:有关行政部门责令退还社会保险费` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "polarity": "positive"}`
  - 证据「退还不应当缴纳的社会保险费」
  - 节点 `{"label": "Consequence", "name": "有关行政部门责令退还社会保险费", "aliases": [], "bearer": "其他"}`
- `PROVIDES` `shbxf:90` → `Consequence:对直接责任人员依法给予处分` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null, "polarity": "negative"}`
  - 证据「对直接负责的主管人员和其他直接责任人员依法给予处分」
  - 节点 `{"label": "Consequence", "name": "对直接责任人员依法给予处分", "aliases": [], "bearer": "其他"}`
- `GOVERNS` `shbxf:90` → `Procedure:社会保险费征缴` · `{"source_article": "shbxf:90", "paragraph": 1, "item": null}`
  - 证据「社会保险费征收」
  - 节点 `{"label": "Procedure", "name": "社会保险费征缴", "aliases": []}`

### ELABORATES 候选判定

- 本试点没有该条的候选判定。
