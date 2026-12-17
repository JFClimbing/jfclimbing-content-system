# _INDEX：厂商官方口径总览 —— 三种建站方式 × 三种场景

- 汇编日期：2026-10-15
- 调研范围：任务指定的 10 个品牌（Petzl / Black Diamond / EDELRID / Mammut / DMM / Wild Country / Singing Rock / Beal / Metolius / Sterling Rope）+ 1 份 UIAA 体系机构文件
- 铁律执行说明：**本目录所有结论均附 URL + 逐字原文。查不到的一律写「查不到」，不用二手来源冒充官方。**

---

## 一、本目录文件清单

| 文件 | 品牌 | 内容 | 抓取状态 |
|---|---|---|---|
| `A_petzl_保护站类型与三种建站方式.md` | Petzl | 四类保护站构造（mono-directional equalized / Quad / semi-directional equalized / fixed-point）＋双锚点冗余原则＋90° 夹角上限 | 成功 |
| `A_petzl_快挂能否用于保护站与转向点.md` | Petzl | ⭐ **唯一一条硬性禁止**：`a quickdraw must NOT be used as a redirect point`（语境为多段离站给领攀者保护） | 成功 |
| `A_petzl_保护站主锁的选择与安装.md` | Petzl | 螺旋锁 vs 自动锁的安装便利性、`rubbing`/`cantilever loading` 监控要求、`Whenever possible, back-up the system` | 部分成功（大量内容在图片里） |
| `A_blackdiamond_qc-lab与gear-myths.md` | Black Diamond | QC Lab 三篇：主绳卷结自述、PAS 只是 tether、绳槽伤绳鞘、快挂门朝向 | 成功（测试数据表以图片呈现，未引用数值） |
| `A_dmm_slings-at-anchors.md` | DMM | ⭐ **唯一的四种扁带建站方式受力实测表**（含 FF1/FF2 与锚点失效场景）＋「用主绳是最好的选择」 | 成功 |
| `A_dmm_two-point-belay与专栏目录.md` | DMM | 两点保护站四要诀（independent/directional/equalised/angle）＋ Knowledge 22 篇全目录＋ EN 362 连接器条文 | 部分成功（正文仅导语，实质为视频） |
| `A_edelrid_self-belay-slings与知识库目录.md` | EDELRID | ⭐ **唯一的扁带临界坠落高度实测**（芳纶 50 cm / Dyneema 50 cm / Tech Web 100 cm / 聚酰胺 190 cm）＋ Knowledge Base 39 篇全目录 | 成功 |
| `A_mammut_slings-and-runners.md` | Mammut | 扁带五大用途（含 `Creating a belay anchor` 官方定义）＋建站用 120/180 cm＋`bowline on a bight`＋`clove hitch and locking carabiner as a personal anchor` | 成功 |
| `A_UIAA机构_绳索被锋利边缘割断机制.md` | ⚠️ UIAA 体系机构（非品牌） | 割绳两种机制、48% 统计、Edelrid 载荷-滑动距离实验（80→160 kg 缩短至 1/4）、`grooves often form in carabiners on the first and second bolt` | 部分成功（**来源 URL 缺失**） |
| `_未能抓取与查不到清单.md` | — | 抓取失败清单 / 官方体系内「明确不存在」的结论 / 二手来源禁用清单 / **查不到清单** | — |

**已有资料库（不在本目录，直接复用不重复抓取）**：
`..\..\顶绳建站\A_品牌官方\` 下 16 个文件，其中本工作重点复核了
`A_blackdiamond_qc-lab-personal-anchor-systems.md`、
`A_blackdiamond_qc-lab-worn-anchors.md`、
`A_blackdiamond_gear-myths-opposing-carabiners.md`、
`A_mammut_slings-and-runners.md`、
`A_edelrid_anchor-systems.md`。

---

## 二、官方术语对照表（先解决「中文叫法 → 官方术语」）

| 中文叫法 | 官方英文/德文术语 | 出处 |
|---|---|---|
| 扁带/辅绳建站 | `Creating a belay anchor`（Mammut）；四种构造：`mono-directional equalized belay anchor` / `Quad` / `semi-directional equalized belay anchor` / `fixed-point belay anchor`（Petzl）；`Equalised with an overhand knot at the balance point` / `'self-equalising' or sliding X`（DMM） | Mammut slings-and-runners；Petzl Relais-grande-voie；DMM slings-at-anchors |
| 快挂建站 | ❌ **无任何厂商使用此类术语。** 厂商对 quickdraw 的命名只有 `extendable quickdraw`（Petzl）与 `alpine quickdraw` / `extendable alpine quickdraw`（Mammut），**用途均为「减少绳索拖拽」，不是建站** | Petzl extendable-quickdraw；Mammut slings-and-runners |
| 主绳建站 | ❌ **无专有名词。** 官方表述：`using the climbing rope(s)`（Petzl）、`just the rope with a clove hitch`（BD）、`belay with a dynamic rope`（EDELRID）、`clipping the anchors directly with the rope`（DMM） | 见上 |
| 顶绳 | toprope；**moulinette**（Petzl 法文原页名 `Comment installer une moulinette`）；`slingshot top-rope situation` | Petzl how-to-clean-the-anchor |
| 先锋 | lead / belaying a lead climber / sport climbing | Petzl |
| 结组 / 多段 | multi-pitch / belay anchor / belay station / stance / multi-pitch abseil | Petzl / DMM |
| 保护站（德语） | `Standplatz`（DAV 体系用词，见 `C_专项安全边界` 相关工作流的 `dav_standplatzbau_*.txt`） | DAV |

---

## 三、⭐ 核心矩阵：三种建站方式 × 三种场景

> 每格格式：【判定】+ 最关键原句（英文）+ 中文直译 + 出处

### 3.1 扁带 / 辅绳建站（sling / cordelette / cord）

| 场景 | 判定与原句 |
|---|---|
| **顶绳** | **官方未提及。** 10 个指定品牌中**没有任何一篇官方文章**把扁带建站放进顶绳场景。最接近的是 BD 的一句**磨损机制**描述：`countless lowerings and top roping have left gnarly rope grooves in the anchors`（无数的下放和顶绳在锚点上留下了狰狞的绳槽）→ 说的是**顶绳造成锚点磨损**，不是**扁带建站**。 |
| **先锋** | **官方未提及（建站）**。EDELRID 仅把「扁带自我确保」放进运动攀登清顶链场景：`cleaning anchors during sport climbing`（运动攀登时清理锚点）。 |
| **结组 / 多段** | **【官方支持】** `Creating a belay anchor : Connect several fixed anchor points to create a safe belay point when multi-pitch climbing.`（建保护站：在多段攀登时把若干固定锚点连接起来，创建一个安全的保护点。）—— Mammut<br>⚠️ **附条件（Petzl 冗余原则）**：`A belay anchor must consist of at least two anchor points linked together, to address the possible failure of one anchor point (redundancy principle).`（保护站必须由至少两个相互连接的锚点组成，以应对其中一个锚点可能的失效——冗余原则。）<br>⚠️ **附条件（DMM 不推荐 sliding X 用于天然锚点）**：`In this scenario the 'self-equalising' arrangement placed the greatest shock-loading on the remaining anchor point and isn't advised with natural or hand-placed anchors for that reason.`（在这一情形下，「自动均衡」构造在剩余锚点上产生了最大的冲击载荷，因此不建议用于天然锚点或手工放置的锚点。） |

### 3.2 快挂建站（quickdraw）

| 场景 | 判定与原句 |
|---|---|
| **顶绳** | **查不到（无任何正面或负面的官方条文）。** ⭐ 已确认：**Petzl 顶绳专页 `How to clean the anchor` 全文没有出现 `quickdraw` 一词。** 唯一相关的**机制性**官方原文来自 BD：`The sharp edges of rope-grooved anchors and biners can potentially damage the rope's sheath.`（被绳磨出槽的锚点和主锁上的锋利边缘有可能损伤绳鞘。）——**讲的是「磨损锚点会伤绳」，不是「顶绳转向」**。<br>⚠️ **严禁外推**：Petzl 唯一硬性禁止（`In this situation, a quickdraw must NOT be used as a redirect point, as a substitute for a braking carabiner.`）的语境是**多段离站给领攀者保护 + REVERSO**，**不是顶绳**。 |
| **先锋** | **【官方支持（但用途是清顶链，不是建站）】** `I clip in with draws when cleaning a sport anchor`（清理运动攀登顶链时我用快挂挂进去。）—— Black Diamond QC Lab（作者 Kolin Powick 个人习惯）。 |
| **结组 / 多段** | **【官方支持（但用途是绳距中段，不是建站）】** `Extendable quickdraws help prevent rope drag on a pitch`（可延长快挂在绳距上帮助防止绳索拖拽。）—— Petzl。<br>⚠️ **保护站上的快挂只被允许用于「预先挂绳点」这一种用途**：`If the anchor points allow it, a quickdraw clipped to the top point provides a pre-clipping point for the leader when starting the next pitch.`（如果锚点条件允许，在最高点挂一把快挂，可为下一绳距起步的领攀者提供一个预先挂绳点。）—— Petzl。<br>⚠️ **官方同时警告：在固定锚点上放置过久的快挂/主锁必须能被监控**：`Do not leave a carabiner at the anchor without the ability to monitor it, if there is any risk of movement during use, cantilever loading or rubbing`（如果使用过程中存在任何移动、悬臂受力或摩擦的风险，不要把主锁留在锚点上而无法对它进行监控。）—— Petzl（**语境为「锚点上的主锁」，未点名快挂**）。 |

### 3.3 主绳建站（rope / clove hitch）

| 场景 | 判定与原句 |
|---|---|
| **顶绳** | **官方未提及。** 没有任何一家厂商把主绳建站放进顶绳场景。 |
| **先锋** | **官方未提及（建站）**。 |
| **结组 / 多段** | **【官方支持 / 首选】** ⭐ DMM 实测后明确背书：`utilising the shock absorbing properties of your rope dramatically lessens the impact forces on the anchors and is the best option. This could be by either clipping the anchors directly with the rope or into a central point in the system.`（利用主绳的缓冲吸能特性可以大幅降低锚点上的冲击力，是（三者中）最好的选择。这可以是直接用主绳挂进锚点，也可以是挂进系统中的一个中心点。）<br>⭐ BD 官方渠道表态：`I use just the rope with a clove hitch to tie myself into the anchor when I get to the belay of a multi-pitch climb.`（当我到达多段路线的保护站时，我用主绳打一个卷结把自己接进保护站。）＋ `BOTTOM LINE: I'm still old school and still use a clove hitch to tie into the anchor with the rope, because I have it with me.`<br>⭐ Mammut 把主绳卷结列在多段个人确保的首选：`most professionals actually recommend using a clove hitch and locking carabiner as a personal anchor`（大多数专业人士实际上推荐用卷结加一把主锁作为个人确保。）<br>⭐ Petzl 的定位（优势 + 代价）：`can also be built using the climbing rope(s), with no need for additional equipment. However, the climber will be tied to the belay anchor and will not be able to free themselves in order to perform a rescue operation, for example.`（也可以用主绳建站，无需额外装备。但是攀爬者会被系在保护站上，例如无法脱身去执行救援操作。） |

---

## 四、⚠️ 引用禁区（同一批品牌文档里极易被误用的四条）

1. **Petzl `quickdraw must NOT be used as a redirect point`** → 语境是**多段离站给领攀者保护**，**不是顶绳**。
2. **BD「锁门同向」**（`We think keeping your gates facing the same way is the way to go.`）→ 讲的是**一把快挂两端主锁的门朝向**，**不是**建站 master point 的「主锁反向对开」。BD 文中的 `In this Gear Myths, we're specifically talking about quickdraws.` 是必须一并引用的限定句。
3. **EDELRID `anchor-systems`** → 讲的是 **EN 17235:2025 / EN 795 永久锚点装置（建筑/工业防坠落）**，**不是攀岩保护站**。
4. **UIAA 割绳机制** → 讲的是「反复下放把固定主锁磨出刃口」与「摆荡把绳拖过岩石棱边」，**不是「顶绳时绳在快挂里来回摩擦」**。

---

## 五、三种方式的装备消耗 / 拆站速度 / 冗余程度 —— 官方有无对比？

**【查不到】没有任何一家厂商做过「扁带 vs 快挂 vs 主绳」的三方横向对比表。**

能找到的只有**单维度、单侧**的零散官方证据：

| 维度 | 唯一可用的官方原句 | 出处 |
|---|---|---|
| **受力（唯一有数据的维度）** | DMM：主绳组 FF2 = **7.6 kN**，而「自动均衡 + Dyneema」FF2 = **27 kN**；BD：`Using the rope or rope based systems result in the lowest loads seen.`（使用主绳或以主绳为基础的系统，所观察到的载荷最低。） | DMM slings-at-anchors；BD QC Lab PAS |
| **装备消耗** | Petzl：主绳建站 `with no need for additional equipment`（无需额外装备） | Petzl Relais-grande-voie |
| **拆站 / 交接速度** | Petzl：主绳建站的代价是 `Belay transitions will also be more complicated if not swapping leads.`（如果不交换领攀，保护站交接也会更复杂。） | Petzl Relais-grande-voie |
| **冗余程度** | Petzl：`A belay anchor must consist of at least two anchor points linked together`（至少两个锚点相连）；`Whenever possible, back-up the system to avoid being dependent on the strength of only one carabiner`（只要有可能就给系统做备份，避免只依赖一把主锁的强度）；DMM：锚点失效时卷结 5.5 kN 最低、自动均衡 Dyneema 14.9 kN 最高 | Petzl ×2；DMM |

---

## 六、明确「查不到」清单（核心交付边界）

| # | 问题 | 结论 |
|---|---|---|
| 1 | **顶绳用快挂在顶站转向，官方有没有磨损/割断警告？** | **查不到。** Petzl 顶绳页无 `quickdraw`；BD 只有机制性描述（绳槽伤绳鞘）；DMM/EDELRID/Mammut 顶绳场景零原文。Petzl 的 `rubbing`（摩擦）一词出现在**主锁监控**语境，不是快挂。 |
| 2 | **顶绳站能不能只用快挂？还是必须要主锁？** | **查不到。** 没有任何厂商把「对开主锁」写成保护站硬性要求；也没有任何厂商明文允许「顶绳站只用快挂」。最接近两条：DMM `a simple snap link connector ... will not pass the EN362 connector standard`（非锁门锁不是 PPE 连接器）；Petzl `Whenever possible, back-up the system`。**都未直接回答。** |
| 3 | **三种方式的装备消耗 / 拆站速度 / 冗余程度官方对比** | **查不到（无横向对比表）**，只有上表五条单侧证据。 |
| 4 | **顶绳保护站的建站规范** | **查不到。** 10 个指定品牌中**没有任何一家**有「如何建顶绳保护站」的官方技术文章。 |
| 5 | **`quickdraw anchor` / `long quickdraw anchor` / `two-quickdraw anchor` 这类术语存在吗** | **不存在。** 无任何厂商使用。 |
| 6 | **`rope anchor` 是官方术语吗** | **不是。** 官方只说 `using the climbing rope(s)` / `just the rope with a clove hitch` / `belay with a dynamic rope` / `clipping the anchors directly with the rope`。 |
| 7 | **Wild Country / Beal / Metolius / Sterling Rope 的官方原文** | **全部为零。** Metolius 博客与 Sterling 技术页均 HTTP 422；Wild Country / Beal 未取得。详见 `_未能抓取与查不到清单.md`。 |
| 8 | **UIAA 割绳文件的来源 URL** | **缺失**，需补。 |

---

## 七、二手来源禁用清单（不得冒充官方）

`alpinesavvy.com`（有「顶绳站用两把反向对开快挂」「用 quickdraw 起站」的完整论述）、`rei.com`、`climbing.com`、Mountain Project 论坛、UKHillwalking 论坛、YouTube（AMGA 等）、Instagram、Reddit `r/climbing`。

> ⚠️ 这些来源中**确实存在**「顶绳站用快挂」的做法与争议讨论，**但本次调研的结论是：在任务指定的 10 个品牌官方文档中，找不到任何一篇正面讨论该做法的文章。**
