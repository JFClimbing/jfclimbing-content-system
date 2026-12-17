# UIAA · 绳索被锐边割断的机制（Rope cuts at sharp edges）

- **来源 URL**：⚠️ **缺失**。本调研使用的抓取件 `..\..\建站三法\C_专项安全边界\_raw\uiaa_sharp_edges_2025.txt`（473 行，21,657 字符）**未记录来源 URL**；配套 PDF `uiaa_sharp_edges_2025.pdf` 的内嵌 URI 提取失败，PDF 元数据仅有 `Creator = Adobe InDesign 19.5 (Macintosh)` / `Producer = Adobe PDF Library 17.0`。
- **文件自称的发布主体**：**The Norwegian Safety Committee**（挪威安全委员会），与 UIAA 联合发布；文件年份标记 **2025**。
- **机构**：UIAA（国际登山联合会）体系 / Norwegian Safety Committee
- **抓取日期**：2026-10-15（转录自前序工流抓取件）
- **抓取状态**：⚠️ **部分**——正文已取得并逐字转录，**但来源 URL 缺失，正式引用前必须补 URL 或按「URL 缺失」标注**
- **等级**：① 机构官方技术报告（但 URL 待补）

---

## 1. ★★ 磨槽割绳机制（第 134–153 行，逐字）

### 逐字原文
> `Shear forces commonly occur in the belay system, but they become very dangerous if there are sharp edges on the metal that the rope slides over. Especially carabiners that have been in place on a route for a long time will wear from repeated lower-offs. Deep grooves can form in the carabiner material, and sharp edges can be found in these grooves. Such grooves often form in carabiners on the first and second bolt on the route, or under overhangs where the rope changes direction. Such edges do not necessarily feel sharp when touched with a finger, but they could be more than sharp enough to damage a rope that is forcefully loaded over the edge. In the worst case, it is cut completely. The carabiner pictured below belonged to a permanently placed sling that was taken down from the route Aloha on the crag Beachen in 2022. The risk of rope damage or rope cuts on this carabiner is very real.`

### 中文直译
> `剪切力在保护系统中很常见，但如果绳所滑过的金属上有锐边，它们就会变得非常危险。**尤其是长时间留在路线上的铁锁，会因反复被下降摩擦而磨损。铁锁材料里会形成深沟槽，而这些沟槽里能找到锐利的边缘。这种沟槽常常形成于路线上第一个和第二个挂片的铁锁上，或者形成于屋檐下绳改变方向的地方。** 这种边缘用手指摸不一定觉得锋利，但如果绳被强力加载着从边缘上拉过，它们可能锋利到足以损伤绳索。最坏的情况下，绳会被完全割断。下图中的这把铁锁属于一条永久放置的扁带，2022 年从 Beachen 岩场路线 Aloha 上被取下。**在这把铁锁上发生绳索损伤或割断的风险非常真实。**`

### ★★★ 这条对用户问题的意义（必须如实说明）
- 这是**权威机构对「金属沟槽割绳」最完整的机制描述**，直接支撑「长期固定的快挂会变成切割器」这一论点。
- **但它的机制是「反复下降（repeated lower-offs）把铁锁磨出沟槽」**，**不是**「顶绳时绳在快挂里来回锯（sawing）」。
- **必须注意因果方向**：是**绳磨铁锁 → 铁锁出刃口 → 刃口割绳**，而不是「绳自己来回摩擦被磨断」。
- **UIAA/挪威安全委员会没有写「顶绳用快挂转向点会造成绳磨损」的条文。**

---

## 2. 两种割断机制与原因统计（第 6、59–64 行，逐字）

### 逐字原文
> `sharp edges. There are mainly two mechanisms,`

> `The dominant cause is cutting against sharp objects (48%). This can be sharp edges on the rock face, carabiners that are so worn down that sharp edges have formed in the metal, or more exotic causes such as the rope being cut by an ice screw crank that was not tilted up after placement.`

> （机制定义）`If the same point on the rope now moves laterally along the sharp edge, the normal forces will make the rock cut into the rope in the same way as when cutting it with a knife.`

> 统计：`Rockfalls account for 12% of the incidents, and contact with chemicals 9%.`

### 中文直译
> `主要是两种机制。`

> `**最主要的原因是切割锐利物体（占 48%）。** 这可以是岩壁上的锐边、被磨损到金属中已形成锐边的铁锁，或者更奇特的成因，比如绳被一根放置后没有向上翘起的冰锥摇柄割断。`

> `如果绳上的同一个点此刻沿着锐边横向移动，法向力就会让岩石像用刀切绳一样切入绳索。`

> `落石占事故的 12%，接触化学品占 9%。`

---

## 3. 载荷对割断速度的影响（第 84–90 行，逐字，Edelrid 实验室数据）

### 逐字原文
> `from 80kg to 160kg reduces the sliding distance`

（上文语境：）`increasing the rope load from 80kg to 160kg reduces the sliding distance before a cut happens to 1/4`

### 中文直译
> `把绳的载荷从 80kg 增加到 160kg，会让切割发生前的滑移距离减少到 1/4。`

### ★ 意义
**这是本调研唯一的机构级定量数据，说明「载荷翻倍 → 抗切割余量降到四分之一」。它对顶绳场景的直接含义是：顶绳的载荷虽然远低于坠落，但在**同一个点反复累积**滑移时，余量会下降得很快。

---

## 4. ★ 唯一的顶绳割绳事故案例（第 300 行，逐字）

### 逐字原文
> `June 2008, Vardø — A climber on a top rope fell into pendulum swing after a controlled fall. As a consequence the rope was dragged across a sharp edge two or three times and then broke sharply.`

> （分析）`Lateral movement and cutting forces applied to a single point on the rope caused the cut.`

### 中文直译
> `2008 年 6 月，Vardø——一名顶绳攀爬者在一次受控坠落之后进入了摆荡。结果是**绳被拖过一条锐边两到三次，然后突然断裂。**`

> `施加在绳上同一个点的横向移动与切割力造成了这次割断。`

### ⚠️★★ 这条是本调研「顶绳绳磨损」问题上最容易被误引的一条，必须精确处理
用户要找的是「**绳在快挂里来回摩擦（sawing）**」。**这条不是。**
- 事故机制是：**摆荡（pendulum swing）把绳拖过岩石锐边两三次**。
- 涉及的是**岩石边缘**，不是快挂/金属。
- 是**两次三次的横向拖动**，不是**持续来回锯**。
- **UIAA / 挪威安全委员会没有因此写任何「顶绳不要用快挂做转向」的条文。**

---

## 5. 官方降低割绳风险的建议条文（第 361–423 行，逐字）

### 逐字原文
> `Do not use fixed single ropes for supervised abseiling.`

> `Examine the abseiling location, and avoid places where there are sharp edges.`

> ★ `If you consider an edge to be sharp, try using a longer sling to pull the rope away from it in the event of a fall.`

> `Use half ropes when climbing ice, mixed, alpine and longer routs in the mountains.`

> `Two persons and/or bouncing on the rope increases the load...` → `increased loads making the rope more vulnerable to sharp edges.`

> ★ `If there are permanent slings on the route you are going to climb, check if the carabiners are worn, and if so replace them with undamaged carabiners.`

> `A controversial tip is to knock off dangerously sharp edges with a hammer.`

> `of the rope. A worn rope is much more vulnerable to sharp edges than a new rope.`

### 中文直译
> `不要用固定的单绳进行有监管的绳降。`

> `检查绳降地点，避开有锐边的地方。`

> ★ `**如果你认为某个边缘是锋利的，试着用一条更长的扁带，在发生坠落时把绳从它旁边拉开。**`

> `在冰壁、混合、阿尔卑斯及山中较长路线上攀登时，使用半绳（双绳）。`

> `两个人同时和/或在绳上弹跳会增加载荷……` → `载荷增加使绳更容易被锐边损伤。`

> ★ `**如果你要爬的路线上有永久放置的扁带，检查铁锁是否磨损；如果磨损了，就用没损坏的铁锁替换掉。**`

> `一条有争议的建议：用锤子敲掉危险的锐边。`

> `旧绳比新绳更容易被锐边损伤得多。`

### ★ 对「扁带建站」的意义
**`If you consider an edge to be sharp, try using a longer sling to pull the rope away from it in the event of a fall.`**
这条建议给的是「**用更长的扁带把绳拉离锐边**」——**即：扁带建站时，把 master point 伸出去避开锐边**。这与 BMC《Southern Sandstone》的 `the sling is long enough that the central point hangs over the edge, which is essential to prevent wear from the moving climbing rope.` 是**同一原则的两家机构表述**。

---

## 6. 历史背景（第 187 行附近，逐字）

### 逐字原文
> `After 1982, Germany saw a noticeable decrease in fatal rope breaks as a result of the majority of alpine climbers switching to double ropes, which provided redundancy in the belay system.`

### 中文直译
> `1982 年之后，德国的致命绳断裂事故明显下降，原因是多数阿尔卑斯攀岩者改用双绳，这为保护系统提供了冗余。`

★ **这条是「冗余」在历史数据上被验证有效的机构级证据**，可从侧面支持一切冗余建站要求。

---

## 7. 本文件在「三法 × 三场景」上的贡献与缺口

| | 贡献 |
|---|---|
| **快挂 × 磨损** | ★★★ 最完整的机制描述：`Especially carabiners that have been in place on a route for a long time will wear from repeated lower-offs. Deep grooves can form in the carabiner material... Such grooves often form in carabiners on the first and second bolt on the route, or under overhangs where the rope changes direction.` |
| **快挂 × 原因统计** | ★ `The dominant cause is cutting against sharp objects (48%). This can be sharp edges on the rock face, carabiners that are so worn down that sharp edges have formed in the metal` |
| **扁带 × 顶绳** | ★ 官方建议：`try using a longer sling to pull the rope away from it in the event of a fall`（用更长的扁带把绳拉离锐边） |
| **主绳 × 割断** | ★ 官方建议用半绳（双绳）以获得系统冗余；历史数据支持 |
| **载荷定量** | ★ `increasing the rope load from 80kg to 160kg reduces the sliding distance before a cut happens to 1/4` |
| **顶绳事故** | ★ 唯一案例 Vardø 2008，机制是**摆荡拖过岩边**，**不是绳在快挂里锯** |
| ⚠️ **缺口 / 引用禁区** | ① **来源 URL 缺失**，正式引用前必须补或标注；② **没有**「顶绳用快挂做转向点会造成绳磨损/割断」的条文；③ **没有**「什么时候不该用快挂」的判据；④ 主绳建站（clove hitch）在本文中**完全未提及**；⑤ 本文的固定快挂讨论针对的是**使用者无法检查的路线固定件**，与「攀爬者自己搭的顶绳站」不是同一情形，**不可直接外推** |
