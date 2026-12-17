# C_04_法国国家资格等级与执业范围（ENSA / ENSM 国家侧）

| 项目 | 内容 |
|---|---|
| 机构 | ENSM — École Nationale des Sports de Montagne（国家山地运动学校，下辖霞慕尼 ENSA 与 Prémanon CNSNMM） |
| 来源 URL | 见每条条文标注（全部在 `www.ensm.sports.gouv.fr`） |
| 抓取日期 | 2026-10-14 |
| 抓取状态 | HTTP 200（`ensa-chamonix.com` DNS 不存在；`ensa.fr` 已沦为无关学校；`ensa-chamonix.net` 非官方站） |
| 等级 | ①机构官方（国家学校官网正文） |
| 原始抓取件 | `_raw\ensa\*.txt` · URL 清单 `_raw\ensm_urls.txt`（163 条） |

> ⚠️ 全部法文原文下方附中文翻译。表格内法文同列翻译。

---

## 0. 域名纠错（别人再查别踩坑）

| 域名 | 结果 |
|---|---|
| `ensa-chamonix.com` | ❌ **DNS 解析失败**（`getaddrinfo failed`），域名不存在 |
| `www.ensa-chamonix.net` | ⚠️ HTTP 200，但**不是 ENSA 官网**（OVH 停放/无关内容），**不得引用** |
| `ensa.fr` | ⚠️ 跳转到 `insta.fr`（巴黎计算机学校），**无关** |
| ✅ `ensa.sports.gouv.fr` | 301 跳转 → **`https://www.ensm.sports.gouv.fr/`** ← **正确入口** |
| ✅ ENSA 子站 | `https://www.ensm.sports.gouv.fr/ensa/` |

> **说明**：法国国家登山学校已并入 **ENSM（École Nationale des Sports de Montagne）**。ENSA 在霞慕尼（Chamonix），CNSNMM 在 Prémanon。

---

## 1. 🔴 Guide de Haute Montagne（GHM / 高山向导，UIAGM 体系）—— 分级执业范围

来源 URL：https://www.ensm.sports.gouv.fr/prerogatives-dexercice-du-guide-de-haute-montagne-ensa/ · 等级① · 抓取件 `_raw\ensa\ensa_prerogatives_ghm.txt`

> ⚠️ **本页只列出到 `aspirant-guide 4` 的第一条（`– les prérogatives d'exercice de l'aspirant-guide 3 ;`），后续条目在本次抓取中未被页面输出 → AG4 的完整权限清单标「查不到（页面正文截断）」。** 页尾另有标题 `Prérogatives d'exercice des autres diplômes montagne`（其他山地文凭的执业范围），**该子页本次未抓取 → 见文末「查不到清单」。**

### 1.1 总则（逐字）

> `Afin que le stagiaire bénéficie des prérogatives d'exercice de l'aspirant-guide 1, ce dernier doit valider l'UF 1 puis les exigences préalables à la mise en situation professionnelle (EPMSP). Ces prérogatives d'exercice sont fixées comme suit :`

**中文**：实习生（stagiaire）要享有「见习向导 1（aspirant-guide 1）」的执业权限，必须先通过 **UF1**，再通过**进入职业实践前的先决条件（EPMSP）**。其执业范围规定如下：

### 1.2 `Aspirant-guide 1`（见习向导 1）——🔴 这一级已经能带攀岩学校

> `– les écoles d'escalade sur les structures artificielles d'escalade (SAE), les sites d'initiation et les sites sportifs ;`
> `– les écoles de glace ;`
> `– les via ferrata ;`
> `– les parcours acrobatiques en hauteur (PAH) ;`
> `– les randonnées pédestres en moyenne montagne d'une durée maximale d'une journée`

**中文**：
- 🔴 **攀岩学校**：在**人工攀岩结构（SAE）**、**入门岩场（sites d'initiation）**与**体育类岩场（sites sportifs）**上；
- **冰瀑学校**；
- **铁索栈道（via ferrata）**；
- **高空绳索公园（PAH）**；
- **中山徒步**，最长一日。

> 🔴 **关键：AG1 就已经覆盖「体育类岩场上的攀岩学校」。这与 FFME 的 `Initiateur escalade` 在同一场地类型上有重叠，但 GHM 全线不受「premier relais」限制。**

### 1.3 `Aspirant-guide 2`

> `La réussite à l'UF2 permet d'octroyer des prérogatives d'exercice au stagiaire aspirant-guide 2 qui sont fixées comme suit :`
> `– les prérogatives d'exercice de l'aspirant-guide 1 ;`
> `– les randonnées en raquettes à neige dans des reliefs vallonnés excluant tout accident de terrain important, d'une durée maximale d'une journée.`

**中文**：通过 UF2 即授予见习向导 2 的执业权限，规定如下：AG1 的全部权限 + **雪鞋徒步**：在**地形起伏平缓、排除任何重大地形事故**的地带，最长一日。

### 1.4 `Aspirant-guide 3`——🔴 探险型岩壁（terrain d'aventure）在这一级开放

> `La réussite à l'UF3 permet d'octroyer des prérogatives d'exercice au stagiaire aspirant-guide 3 qui sont fixées comme suit :`
> `– les prérogatives d'exercice de l'aspirant-guide 2 ;`
> `– les via corda ;`
> `– les randonnées pédestres en moyenne montagne sans limite de durée ;`
> `– les randonnées en raquettes à neige sans limite de durée ;`
> `– le terrain d'aventure rocheux, d'accès non glaciaire ;`
> `– les courses d'alpinisme et de ski de montagne figurant sur la liste établie et publiée par le directeur général de l'Ecole nationale des sports de montagne`

**中文**：通过 UF3 即授予见习向导 3 的执业权限：AG2 全部 + **via corda（绳索路线）** + **不限时长的中山徒步** + **不限时长的雪鞋徒步** + 🔴 **非冰川接近的「探险型岩壁（terrain d'aventure rocheux）」** + **列入 ENSM 校长公布名单的登山与滑雪登山路线**。

> 🔴 **对视频选题的意义**：法国体系把岩壁明确分成三类 —— **sites d'initiation（入门岩场）/ sites sportifs（体育类岩场）/ terrain d'aventure（探险型岩壁）**。前三类由联邦证书与 DEJEPS 覆盖；**第三类只有 GHM 体系（AG3 起）能带**。这就是法国版的「分级场地」。而美国 PCIA 分的是「顶绳 vs 从顶部接近(SPI)」，**分类维度不同**。

### 1.5 `Aspirant-guide 4`

> `La réussite à l'UF4 permet d'octroyer des prérogatives d'exercice au stagiaire aspirant-guide 4 qui sont fixées comme suit :`
> `– les prérogatives d'exercice de l'aspirant-guide 3 ;`

**中文**：通过 UF4 即授予见习向导 4 的执业权限：**AG3 的全部权限 +（后续条目本次未取到 → 查不到）**。

---

## 2. GHM 的 UF 结构（5 个能力单元，逐字）

来源 URL：https://www.ensm.sports.gouv.fr/cursus-de-la-formation-de-guide-de-haute-montagne-ensa/ · 等级① · 抓取件 `_raw\ensa\ensa_cursus_ghm.txt`

| UF | 逐字名称 | 中文 |
|---|---|---|
| UF1 | `maîtriser les fondamentaux techniques, pédagogiques, sécuritaires de l'alpinisme et son exercice en terrain non glaciaire` | 掌握**登山的技术、教学与安全基本功**，以及其在**非冰川地形**中的实施 |
| UF2 | `conduire une course en ski de montagne au maximum d'une journée en sécurité, en milieu montagnard enneigé` | 在**积雪山地环境**中**安全地带领最长一日的滑雪登山行程** |
| UF3 | `concevoir, conduire et évaluer une course en alpinisme estival en sécurité pour tous publics n'excédant pas 2 jours` | 为所有人群**设计、带领并评估不超过 2 天的夏季登山行程** |
| UF4 | `concevoir, conduire et évaluer une course en alpinisme hivernal et ski de montagne en sécurité pour tous publics` | 为所有人群**设计、带领并评估冬季登山与滑雪登山行程** |
| UF5 | `concevoir, conduire et évaluer un projet de performance en alpinisme et ski de montagne en sécurité pour tous publics` | 为所有人群**设计、带领并评估登山与滑雪登山的成绩项目** |

### UF1 的评估内容（含救援）

> `a) Effectue une manœuvre de secours et d'assistance auprès d'un public bloqué techniquement en paroi ; b) Transmet un message d'alerte en français ;`

**中文**：a) 对**在岩壁上技术性卡住**的公众实施**救援与协助操作**；b) **用法语发出求救信息**。

> 🔴 **「在岩壁上技术性卡住」是 GHM 入门单元就考的东西 —— 联邦证书体系里没有对应条目。**

---

## 3. 🔴 Accompagnateur en Moyenne Montagne（AMM，中山陪同）—— 官方课程与范围里完全没有攀岩

来源 URL：https://www.ensm.sports.gouv.fr/formation-daccompagnateur-en-moyenne-montagne-cnsnmm/ 与 `.../uf1..uf5-accompagnateur-moyenne-montagne-cnsnmm/` · 等级① · 抓取件 `_raw\ensa\ensa_formation_amm.txt` + `ensa_amm_uf1..uf5.txt`

### 3.1 官方名称与基本参数（逐字）

> `diplôme d'état d'alpinisme-accompagnateur en moyenne montagne`

**中文**：**登山国家文凭 —— 中山陪同**（注意：这是「登山类」国家文凭，不是攀岩文凭）

> `Durée : 400 h` · `Tarif : 4911 €`

**中文**：时长 **400 小时** · 费用 **4911 欧元**（2027 年资费）

> `l'arrêté du 19/12/2023`

**中文**：法规依据：**2023 年 12 月 19 日的部令**（2024-01-09 于官方公报发布）

### 3.2 AMM 的 UF（从免修条款反推，逐字）

> `l'unité de formation 1 ; animer une randonnée d'une journée au maximum pour tout public en sécurité en moyenne montagne et non enneigée`

**中文**：UF1：在**无雪的中山地带**为所有人群**安全地带一日以内的徒步**。

> `l'unité de formation 2 ; concevoir, conduire en sécurité et évaluer une randonnée en milieu montagnard enneigé pour tout public`

**中文**：UF2：为所有人群**设计、安全带领并评估积雪山地环境中的徒步**。

### 3.3 🔴 全量关键词扫描结果（这是本次调研的一个硬结论）

用 `_find.py` 以 `escalade, grimpe, SAE, rappel, relais, moulinette, corde` 扫描 `_raw\ensa\` 下全部 AMM 相关文件（`ensa_formation_amm.txt` + 5 个 UF 页）：

- **`escalade`（攀岩）：0 命中**
- **`grimpe`（攀登）：0 命中**
- **`SAE`：0 命中**
- **`rappel`（绳降）：0 命中**
- **`relais`（保护站）：0 命中**
- **`moulinette`（顶绳）：0 命中**
- `corde`（绳子）：仅 1 处命中，出现在 `co-encadrement`（共同带队）一词里，属巧合

> 🔴 **结论（可写进视频脚本）**：**ENSA/CNSNMM 官网对 AMM 的课程内容与执业范围的完整描述中，不含任何攀岩内容。** 与 GHM 的 `écoles d'escalade` 明文覆盖形成鲜明对照。

> ⚠️ **不能过度引申**：本次**未取到 AMM 的「执业范围专页」**（ENSM 站内不存在 `prerogatives-...-amm` 页面）。因此**「AMM 明文禁止教攀岩」这一更强说法暂无逐字依据 → 标「查不到（AMM 禁止性明文）」**。只能写成：**「AMM 官方课程与执业范围描述中不含攀岩内容」**。

---

## 4. 🔴 法国国家资格 vs 联邦资格 —— 一张对照表（回答核心问题 6）

| 资格 | 全称 | 归属 | 场地范围（逐字依据） | 边界 | 中文 |
|---|---|---|---|---|---|
| `Initiateur SAE` | Brevet fédéral d'initiateur SAE | FFME 联邦（志愿） | SAE（墙 / 斜板 / 抱石） | 不含自然岩场 | 人工岩馆初级教练 |
| `Initiateur escalade` | Brevet fédéral d'initiateur escalade | FFME 联邦（志愿） | SAE + `sites classés sportifs` | 🔴 **`jusqu'au premier relais`（到第一个保护站为止）** | 攀岩初级教练 |
| `CQP AESA` | CQP Animateur d'Escalade sur Structure Artificielle | 职业资格 RNCP40397 | **仅 SAE** | 🔴 **`hors technique de relais en paroi`** | 人工岩馆职业领动员 |
| `DEJEPS escalade` | DEJEPS perfectionnement sportif, mention escalade | 国家文凭 RNCP38890 | 抱石场 + 体育类岩场 + SAE | 🔴 **海拔 < 1500m + 到第一个保护站为止** | 攀岩运动提高教练（可收费） |
| `Aspirant-guide 1` | Prérogatives aspirant-guide 1 | ENSM/ENSA | SAE 攀岩学校 + 入门岩场 + 体育类岩场 | 不含探险型岩壁 | 见习高山向导 1 |
| `Aspirant-guide 3` | Prérogatives aspirant-guide 3 | ENSM/ENSA | AG2 全部 + via corda + `terrain d'aventure rocheux`（非冰川接近） | 冰川接近的岩壁 | 见习高山向导 3 |
| `AMM` | diplôme d'état d'alpinisme-accompagnateur en moyenne montagne | ENSM/CNSNMM | 无雪中山徒步 + 积雪山地徒步（**400 h 培训**） | 官方课程描述中**完全不含攀岩** | 中山陪同 |

---

## 5. GHM 入学考试结构（ENSA 官网逐字，可作「国家级考核强度」的素材）

来源 URL：https://www.ensm.sports.gouv.fr/cursus-de-la-formation-de-guide-de-haute-montagne-ensa/ · 等级①

- **第一部分（2–3 天，三场淘汰制）**：口头面试（≤1 小时，谈报名清单上的路线 + 职业规划）· **DVA 多人雪崩搜救** · **全雪况全地形滑雪**。
- **第二部分（5 天，四场）**：定向赛 · 三场技术演进赛：
  > `a) Une épreuve d'escalade sportive ; b) Une épreuve de cramponnage ; c) Une épreuve en terrains variés`

  **中文**：a) **运动攀岩赛**；b) **冰爪技术赛**；c) **多样地形赛**。
- **第三部分（5 天）**：
  > `une épreuve d'évolutions dans un environnement de haute montagne`

  **中文**：**高山环境中的综合行进考核**。

### 免考「运动攀岩赛」的资格（逐字）

> `du diplôme de moniteur d'escalade du brevet d'Etat d'alpinisme`
> `du diplôme d'Etat de la jeunesse, de l'éducation populaire et du sport, spécialité « perfectionnement sportif », mention « escalade en milieux naturels »`
> `les athlètes inscrits sur la liste de haut niveau en escalade`
> `ayant été sélectionnés et ayant suivi l'intégralité du cursus des équipes nationales d'alpinisme de la Fédération française de la montagne et de l'escalade (FFME)`

**中文**：持「**登山国家文凭之攀岩教练文凭**（moniteur d'escalade du brevet d'Etat d'alpinisme）」者 · 持 **DEJEPS「perfectionnement sportif」mention「escalade en milieux naturels」**者 · **列入攀岩高水平运动员名单**者 · **被选中并完整走过 FFME 国家登山队课程**者。

### 官方建议的训练路径（逐字提到 FFCAM/FFME/UCPA）

> `Il est conseillé à tous les candidats de se rapprocher des clubs et organisations proposant ce type de formations (FFCAM, FFME, UCPA, ANENA, CREPS, bureaux et compagnies des Guides, lycées biqualifiants montagne…)`

**中文**：建议所有考生联系提供此类培训的俱乐部与机构（**FFCAM、FFME、UCPA、ANENA、CREPS、向导事务所与向导公司、山地双资格高中**……）。

> ✅ **这条逐字文本给了 UCPA 官方定位**：UCPA 是国家学校认可的**训练路径提供方**之一，**不是发证机构**。这解释了为什么 UCPA 官网没有课程大纲（见 C_06）。

---

## 6. 本文件「查不到」清单

| 想找的东西 | 试过的 URL | 返回 |
|---|---|---|
| ENSA 官网（旧域名） | `https://www.ensa-chamonix.com/`、`https://www.ensa-chamonix.com/sitemap.xml`、`https://ensa-chamonix.com/` | ❌ **DNS 解析失败**（`[Errno 11001] getaddrinfo failed`） |
| ENSA 官网（疑似） | `https://www.ensa-chamonix.net/` | ⚠️ HTTP 200，但跳转/内容为 OVH 邮件停放页，**非官方，不得引用** |
| ENSA 官网（`.fr`） | `http://www.ensa.fr/` | ⚠️ HTTP 200，跳转到 `insta.fr`（巴黎计算机学校），**无关** |
| `Aspirant-guide 4` 完整执业权限清单 | https://www.ensm.sports.gouv.fr/prerogatives-dexercice-du-guide-de-haute-montagne-ensa/ | ⚠️ 正文在 `– les prérogatives d'exercice de l'aspirant-guide 3 ;` 后**截断** → 续项**查不到** |
| 「其他山地文凭的执业范围」专页 | 同页页尾标题 `Prérogatives d'exercice des autres diplômes montagne` | **该子页本次未抓取 → 查不到**（可作为后续补抓项） |
| AMM 的**禁止性**明文（「AMM 不得教攀岩」） | ENSM 站内 163 条 URL 全扫 + 关键词 `amm, prerogatives` | **查不到**（站内无 AMM 执业范围专页） |
| `Guide de Haute Montagne` 的**官方课程时长/课时** | https://www.ensm.sports.gouv.fr/formation-de-guide-haute-montagne/ | 页面为 53032 字符的招生/介绍页，**本次未提取到逐字课时数字 → 查不到（未提取）** |
| 法国「Moniteur d'escalade」（BE 旧制）现行状态 | ensm 站内关键词扫描 | 该名称只出现在 GHM **免考条款**里（`du diplôme de moniteur d'escalade du brevet d'Etat d'alpinisme`），**无独立现行页面 → 疑为已停止招生的旧制文凭，本次未取得官方现行说明 → 查不到** |
