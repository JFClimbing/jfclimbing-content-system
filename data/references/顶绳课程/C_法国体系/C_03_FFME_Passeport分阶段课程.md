# C_03_FFME Passeport escalade 分阶段课程体系（法国版「逐级课程标准」）

| 项目 | 内容 |
|---|---|
| 机构 | FFME — Fédération Française de la Montagne et de l'Escalade |
| 来源 URL | https://www.ffme.fr/escalade/formation-escalade/passeports/ |
| 抓取日期 | 2026-10-14 |
| 抓取状态 | HTTP 200 |
| 等级 | ①机构官方 |
| 原始抓取件 | `_raw\ffme\ffme_passeports.txt`（705 行，28972 B） |

> ⚠️ 全部法文原文下方附中文翻译。表格内法文同列翻译。

---

## 1. 这是什么（对委托方最重要的一句话）

> **`Passeport escalade` 是法国 FFME 官方的「分级能力护照」体系。它是法国最接近美国 PCIA 课程大纲的东西 —— 但它按「颜色等级 + 模块」组织，不按「第几天」组织。**

这套体系同时干三件事：
1. **学员进度追踪**（每级一本护照，盖章进阶）
2. **教学大纲**（每级列出必须掌握的具体动作条目）
3. **资格门槛**（考教练证时要出示对应颜色的护照；如 Initiateur escalade 要求「蓝级安全模块」）

---

## 2. 等级结构

级别顺序（抓取件行号 → 级别 → 难度区间）：

| 序 | 法文级别名 | 中文 | 难度区间 | 抓取件行号 |
|---|---|---|---|---|
| 1 | `Passeport blanc` | 白 | 无标注 | L257 |
| 2 | `Passeport jaune` | 黄 | `4a 5b` | L314 |
| 3 | `Passeport orange` | 橙 | `4c 5c` | L366 |
| 4 | `Passeport vert` | 绿 | `5a 5c` | L421 |
| 5 | `Passeport bleu` | 蓝 | `5c 6b` | L478 |
| 6 | `Passeport violet` | 紫 | `6a 6c` | L614 |
| 7 | `Passeport rouge` | 红 | `6b 7a` | L612 |
| 8 | `Passeport noir` | 黑 | `7b 8a` | L651 |

> ⚠️ 顺序说明：抓取件的行序里 `violet`（L614）出现在 `rouge`（L612）之后，但按难度区间 violet（6a–6c）低于 rouge（6b–7a）。**本次抓取未能确认 FFME 官方公布的 violet 与 rouge 的先后顺序 → 这一条标「查不到（violet/rouge 官方排序未确认）」。**

### 每级包含的模块

> `Module sécurité`（安全模块）/ `Module éco-responsabilité`（环保责任模块）/ `Module difficulté`（难度模块）/ `Module bloc`（抱石模块）

部分级别另有：
- `Module vitesse`（速度模块，见 noir 级的成绩门槛）
- `Module Grands espaces`（大空间模块，L537 起，需蓝级及以上 + 参加本模块培训）

### `Grands espaces` 模块的定位（逐字）

抓取件 `_raw\ffme\ffme_passeports.txt:537` 段

> `- Installer un relais sur deux points d'amarrage reliés pour une progression en réversible et en leader fixe`

**中文**：在**两个相连的锚点**上搭建保护站，用于「reversible（可逆／滑轮往返式）」与「leader fixe（固定先锋）」式推进。

> `Assurer un ou deux seconds avec un système d'assurage adapté`

**中文**：用合适的保护器为**一或两名跟攀者（seconds）**做保护。

> `M'encorder avec une corde à double et l'utiliser efficacement pour limiter le tirage`

**中文**：用**双绳**系绳，并有效使用以**减小拖绳阻力（tirage）**。

> `Évaluer la qualité de l'équipement de ma voie`

**中文**：**评估我这条线路的装备质量**。

> `Installer un rappel en reliant deux cordes`

**中文**：**连接两条绳**搭建一次绳降。

> `Enchaîner les rappels`

**中文**：**连续完成多次绳降**。

> `Effectuer une manoeuvre de réchappe en paroi en cas de repli`

**中文**：在岩壁上遇到需要撤退时完成一次**脱离/逃生操作**。

> `Aider un second de cordée`

**中文**：**协助绳队里的跟攀者**。

> 🔴 **`Grands espaces` = 法国体系中「多绳长 / 大线路」的官方入门模块。`relais` 在这里的用途是「推进（progression）」，而不是「下降」。**

---

## 3. 🔴🔴 三级关键跨越：顶绳保护 → 顶绳安装 → 保护站搭建

### 3.1 白级（`blanc`）——顶绳保护在这里

#### 安全模块 · 通用安全意识（`ffme_passeports.txt:254-262` 段）

> `Module sécurité blanc — Adopté une attitude "sécu-compatible" — Rester concentré et vigilant quand je réalise une technique de sécurité — Ne pas distraire un grimpeur réalisant une manoeuvre de sécurité — Communiquer avec mon assureur en utilisant un vocabulaire adapté — Mesurer l'importance de mon rôle d'assureur`

**中文**：白级安全模块 —— 采取「与安全兼容」的态度 —— 在执行安全技术时保持专注与警觉 —— **不去分散正在执行安全操作的攀登者的注意力** —— 用恰当的词汇与我的保护者沟通 —— **衡量我作为保护者这个角色的重要性**

#### 安全模块 · ME PRÉPARER À GRIMPER（准备攀登）

> `Mettre correctement mon harnais (ajusté, par-dessus les vêtements)` / `Passer ma corde aux points d'encordement, tresser le noeud en huit en serrant les passants et le sécuriser par un noeud d'arrêt` / `Vérifier mon équipement et mon encordement et les faire vérifier par mon assureur` / `Attendre le feu vert du moniteur pour grimper` / `Communiquer avec l'assureur en haut de voie ou en cas de problème`

**中文**：正确穿戴安全带（调紧、穿在衣物外面）/ 把绳穿过**系绳点**，编好**八字结**并收紧各个绳耳，再用**止结（noeud d'arrêt）**确保 / 检查我的装备与系绳，并让保护者检查 / **等教练给绿灯再攀爬** / 在**线路顶端**或遇到问题时与保护者沟通

#### 🔴 安全模块 · ASSURER（做保护）—— 顶绳保护的全部条目

> `Installer correctement la corde dans le frein d'assurage, placer ce dernier sur le pontet et verrouiller le mousqueton de sécurité` / `Vérifier mon système d'assurage et le faire vérifier par le grimpeur et le moniteur` / `Me positionner proche de la SAE mais hors de la zone de chute de grimpeurs` / `Manipuler la corde sans hésitation et de manière à toujours conserver une main derrière le frein` / `Assurer la montée du grimpeur en moulinette en conservant la corde tendue, mais sans le treuiller` / `Descendre mon partenaire à vitesse modérée` / `Bloquer le grimpeur à sa demande, en cas de chute et en fin de voie sans être déséquilibré`

**中文**：
- 把绳子正确装入**保护器（frein d'assurage）**，把保护器装在**安全带挂环（pontet）**上并锁好丝扣锁
- 检查我的保护系统，并让攀登者和教练检查
- 站位靠近人工岩壁（SAE）但**避开攀登者的坠落区**
- 毫不犹豫地操作绳索，且**始终有一只手在保护器后方**
- 🔴 **在顶绳（moulinette）状态下保护攀登者上升：保持绳绷紧，但不要把他硬拽上去**
- 以**中速**把搭档放下来
- 在攀登者要求时、坠落时、以及线路终点时**制动**住他，且自己不被拉得失衡

#### 难度模块 · PRENDRE CONFIANCE（建立信心）

> `Me déplacer de plus en plus haut en maîtrisant mon appréhension` / `M'asseoir dans le baudrier, relâché, après avoir vérifié que l'assureur m'a pris en charge` / `Redescendre en moulinette équilibré et relâché`

**中文**：在控制住恐惧的前提下越爬越高 / **确认保护者已接手后，放松地坐进安全带里** / **保持平衡、放松地顶绳下降**

#### 抱石模块 · ME PROTEGER（自我保护）

> `Dans l'attente de mon tour, ne pas stationner sous les grimpeurs` / `Ne pas grimper au-dessus d'autres grimpeurs` / `Vérifier que la surface de réception n'est pas encombrée` / `Amortir la réception d'un petit saut ou d'une petite chute` / `Ne pas courir sur les tapis`

**中文**：等轮到自己时，不要停在攀登者下方 / 不要在他人上方攀爬 / 确认**落地区域**没有杂物 / 学会**缓冲**小跳或小坠落的落地 / **不要在垫子上奔跑**

### 3.2 黄级（`jaune`）——顶绳的「安装侧」在这里

#### 级别宣传语（同一句话出现在难度模块与级别标题，`ffme_passeports.txt:317` 与 `:339`）

> `"Je progresse : je grimpe en tête et j'installe la corde en moulinette."`

**中文**：「我在进步：**我开始先锋攀登，并且把绳子挂成顶绳**。」

> 🔴 **注意这句的法语结构：`je grimpe en tête`（我先锋攀登）AND `j'installe la corde en moulinette`（我把绳子装成顶绳）。这是法国官方把「先锋 + 装顶绳」绑定在同一级的证据。**

#### 安全模块 · ME PREPARER A GRIMPER

> `- Vérifier l'agencement des tapis en pied de voie` / `- Ne jamais laisser ma corde derrière la jambe lorsque je grimpe` / `- Trouver une position confortable pour mousquetonner ma corde` / `- La passer dans toutes les dégaines, dans le bon sens` / `- Placer correctement ma corde dans un système d'assurage de descente libre en haut de voie` / `- Me réceptionner lors d'une chute de faible hauteur, en moulinette corde molle`

**中文**：
- 检查线路底部**垫子的排布**
- 攀登时**绝不让绳子跑到腿后面**
- 找一个**舒服的姿势**去挂绳
- 🔴 **把绳子穿过所有快挂（dégaines），方向要正确**
- 🔴 **把绳子正确装入「线路顶端」的自由下降保护系统（= 下降器系统）**
- **在顶绳且绳子松弛的状态下、低高度坠落时学会自我承接**

#### 安全模块 · ASSURER（黄级）

> `- Préparer correctement la corde pour qu'elle "file" sans noeud et sécuriser le brin libre` / `- Bien me positionner pour assurer, afin de voir et entendre le grimpeur` / `- Donner de la corde et en reprendre en fonction des actions du grimpeur, sans le gêner` / `- Arrêter une petite chute`

**中文**：
- 正确整理绳子让它**顺畅送出、不结团**，并确保**自由端（brin libre）**
- 找好保护站位，以便**能看到并听到攀登者**
- 根据攀登者的动作**给绳与收绳**，且不干扰他
- **止住一次小坠落**

#### 🔴 环保模块 · 黄级（这段是「教学细节」金矿）

> `Module éco-responsabilité jaune — La poubelle, c'est pas pour la déco ! — Préserver la propreté et l'intégrité de la salle — Éviter tout gaspillage — Prendre soin du matériel confié et le ranger, lover une corde — Entretenir mes chaussons — Respecter les consignes et les règles`

**中文**：黄级环保责任模块 —— **垃圾桶不是装饰品！** —— 保持场馆的清洁与完好 —— 避免一切浪费 —— **爱惜托付给我的器材并归位，学会盘绳（lover une corde）** —— 保养我的攀岩鞋 —— 遵守规定与规则

### 3.3 🔴🔴 蓝级（`bleu`）——保护站搭建在这里

#### 级别标题句（`ffme_passeports.txt:482`）

> `"J'apprends et je répète les manoeuvres de relais et de rappel."`

**中文**：「**我学习并反复练习保护站操作（manoeuvres de relais）与绳降操作（manoeuvres de rappel）。**」

#### 🔴 安全模块 · ASSURER MA SECURITE（保护自己的安全）—— 全文逐字

> `- Si la descente en moulinette présente des frottements importants :
> • installer un relais de haut de voie sur deux points reliés
> • fermer la cordelette de l'autobloquant par un double noeud de pêcheur
> • réaliser un machard
> • installer sur le relais ma corde en double et descendre en rappel auto-assuré
> • rappeler ma corde dans de bonnes conditions (brins séparés, en limitant les risques d'accrochage)
> - Installer un relais sur deux points reliés pour faire monter mon partenaire`

**中文**：
- 🔴 如果**顶绳下降时摩擦很大**：
• **在两个互相连接的锚点上搭建一个顶部保护站（relais de haut de voie）**
• **用双渔人结（double noeud de pêcheur）把抓结的辅绳环（cordelette）闭合**
• **做一个 machard（法式抓结）**
• **把绳子双股装在保护站上，用自我确保的绳降下降**
• **在良好条件下回收绳子**（两股分开、减少卡挂风险）
- 🔴 **在两个相连的锚点上搭建保护站，把搭档「顶」上去（做顶绳攀登）**

#### 蓝级安全模块 · 其他条目

> `- Réaliser la manoeuvre de haut de voie avec dés-encordement puis ré-encordement`

**中文**：完成**线路顶端操作**：先**解开绳子**再**重新系绳**。

> `- Effectuer une manoeuvre de réchappe dans une voie déversante ou surplombante`

**中文**：在**仰角或屋檐**线路上完成一次**脱离/逃生操作（réchappe）**。

> `- Récupérer les dégaines en descendant d'une voie déversante ou désaxée (téléphérique)`

**中文**：在仰角或走偏的线路上下降时**回收快挂**（行话叫「缆车 téléphérique」）。

### 3.4 绿级（`vert`）——线路顶端的「标准下降」在这里

#### 安全模块 · 通用

> `Toujours porter un casque en site naturel`

**中文**：**在自然岩场永远戴头盔。**

> `Chercher les informations utiles pour ma sécurité dans le topo-guide (difficulté, hauteur de la voie par rapport à la longueur de ma corde, nombre de dégaines…)`

**中文**：从**路线图（topo-guide）**里寻找对我安全有用的信息（难度、**线路高度与我绳长的关系**、**快挂数量**……）。

> `Mesurer l'engagement de la voie et savoir renoncer`

**中文**：**衡量线路的「投入程度/风险暴露（engagement）」并懂得放弃。**

#### 🔴 安全模块 · 线路顶端操作（用已有链环下降）

> `- En fonction du cheminement de la voie, placer mes dégaines dans le bon sens`
> `- Effectuer la manoeuvre de haut de voie sur maillon rapide pour redescendre en moulinette en étant toujours assuré`
> `- Communiquer avec l'assureur, particulièrement lors de la manoeuvre de haut de voie, mais aussi lors de la descente pour récupérer les dégaines`

**中文**：
- 依据线路走向，把**我的快挂**摆对方向
- 🔴 **在快挂链环（maillon rapide）上完成「线路顶端操作」，全程保持受保护地顶绳下降**
- 与保护者沟通，**尤其是在线路顶端操作时**，以及下降**回收快挂**时

> ⚠️ **注意区分（对视频极重要）**：绿级教的是「**用线路已经装好的顶部链环**下降」；蓝级才教「**自己用两个锚点搭一个保护站**」。这是法国体系的两级台阶。

#### 安全模块 · 攀登中的保护者移动

> `À partir du 3ème point, me déplacer éventuellement pour pouvoir suivre la progression du grimpeur tout en conservant ma stabilité`

**中文**：**从第 3 个锚点起**，可以视情况移动位置，以便跟上攀登者的进度，同时保持自身稳定。

#### 难度模块 · 速度与顶绳

> `• repérer le cheminement de la voie, les passages difficiles et la qualité des surfaces de réception • réaliser des voies faciles très rapidement pour développer ma coordination et gérer le conflit vitesse/précision (vitesse en moulinette)`

**中文**：识别线路走向、难点段与落地区的质量 / **快速完成简单线路**以发展协调性、并处理「速度 vs 精确」的冲突（**顶绳速攀 vitesse en moulinette**）

### 3.5 橙级（`orange`）——顶绳进阶

> `- En moulinette dans des voies faciles, grimper de manière dynamique et fluide, de plus en plus vite (introduction à la vitesse)`

**中文**：**在简单线路里顶绳攀登**，动态而流畅、越来越快（**速攀入门**）

> `• grimper relâché et m'économiser en grimpant dès que possible bras tendus, de profil…`

**中文**：放松地攀爬、懂得省力：尽量**手臂伸直、身体侧身**……

### 3.6 红级（`rouge`）与黑级（`noir`）——只有成绩门槛

**红级**（`ffme_passeports.txt:612` 段）

> `J'ai réalisé au moins 20 voies du niveau exigé ou supérieur, réparties sur au moins 5 sites sportifs différents (attestation du club)`

**中文**：我已完成**至少 20 条**达到或超过规定级别的线路，分布在**至少 5 个不同的体育岩场**（需俱乐部证明）。

**黑级**（`ffme_passeports.txt:651` 段）

> `Avoir réalisé 10 voies du niveau exigé ou supérieur`（难度模块）

**中文**：已完成 **10 条**达到或超过规定级别的线路。

> `Avoir réalisé 10 blocs du niveau exigé ou supérieur`（抱石模块）

**中文**：已完成 **10 条**达到或超过规定级别的抱石线路。

> 速度模块的成绩门槛涉及具体秒数与米/秒阈值（男女分列，已抓取到，因与本调研主题「顶绳/建站」无关，此处不展开；如需见 `_raw\ffme\ffme_passeports.txt` 黑级段落）。

> 🔴 **关键观察：红级与黑级几乎不含「技术动作」条目，只有「成绩门槛」。这说明法国体系的技术内容（顶绳/保护/保护站/下降）在蓝级就已全部教完；红黑两级是「练成绩」而非「学技术」。**

---

## 4. 顶绳 / 保护站 在法国课程体系中的位置（一页结论）

| 能力 | 首次出现的等级 | 逐字关键条目 |
|---|---|---|
| **顶绳保护（做保护）** | 🔴 **白级 `blanc`** | `Assurer la montée du grimpeur en moulinette en conservant la corde tendue, mais sans le treuiller` |
| 顶绳下降（做攀登者） | 🔴 **白级 `blanc`** | `Redescendre en moulinette équilibré et relâché` |
| 挂快挂（先锋挂绳） | **黄级 `jaune`** | `La passer dans toutes les dégaines, dans le bon sens` |
| **装绳成顶绳 + 顶绳下降器操作** | 🔴 **黄级 `jaune`** | `je grimpe en tête et j'installe la corde en moulinette` / `Placer correctement ma corde dans un système d'assurage de descente libre en haut de voie` |
| 用线路已装的顶部链环下降 | **绿级 `vert`** | `Effectuer la manoeuvre de haut de voie sur maillon rapide pour redescendre en moulinette` |
| 🔴🔴 **自己搭建保护站（relais）** | 🔴🔴 **蓝级 `bleu`** | `Installer un relais sur deux points reliés pour faire monter mon partenaire` |
| 保护站 + 自我确保绳降 | 🔴 **蓝级 `bleu`** | `installer sur le relais ma corde en double et descendre en rappel auto-assuré` |
| 顶端操作含解绳/重新系绳 | **蓝级 `bleu`** | `Réaliser la manoeuvre de haut de voie avec dés-encordement puis ré-encordement` |
| 仰角/屋檐上的脱离操作 | **蓝级 `bleu`** | `Effectuer une manoeuvre de réchappe dans une voie déversante ou surplombante` |
| 双套结自我确保 | **蓝级 Grands espaces** | `Réaliser un noeud de cabestan pour m'auto-assurer` |
| 多绳长 / 可逆式 / 固定先锋推进用保护站 | **蓝级 Grands espaces** | `Installer un relais sur deux points d'amarrage reliés pour une progression en réversible et en leader fixe` |

---

## 5. 有没有「逐日课程顺序」？（结论）

**查不到。** 法国 FFME 官网**没有**发布按天排列的攀岩课程表。

法国体系的官方进度单位是：
1. **Passeport escalade 的颜色等级**（白→黄→橙→绿→蓝→紫→红→黑）
2. **每个等级下的四类模块**（sécurité / éco-responsabilité / difficulté / bloc）
3. **职业资格测评的「主题清单」**（DEJEPS 的 nœuds / aménagement du milieu / assurage 三主题）

**唯一的时间性数字**（来自 FFME 官方，可用于视频脚本文案）：
- `Initiateur SAE`：培训 **35 h** + 实践 **20 h**（`ffme_brevets_federaux.txt:1147` 段）
- `Initiateur escalade`：培训 **35 h** + 实践 **35 h**（其中**至少 15 h 在体育岩场**）
- `CQP AESA`：**270 h** = 中心 **165 h**（含 4 h 认证考试）+ 交替实训 **105 h**
- 继续教育：`Initiateur SAE` 每 **4 年 7 h**
- DEJEPS 入门课带教：`1h 至 1h30`，面向 `6 至 10 人`
- CQP AESA 的 VEP MSP 体验课：**1 小时**顶绳体验课

> ⚠️ **不要把这些当作「顶绳教学需要多少小时」** —— 它们是**资格证**的时长，不是「学顶绳需要 N 小时」的官方数字。**「学顶绳需要多少课时」这个问题，法国官方没有给出数字 → 查不到。**
