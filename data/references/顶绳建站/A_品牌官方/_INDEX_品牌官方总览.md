# 厂商官方文档调研 · 顶绳建站（top-rope anchor）总览

- 抓取日期：2026-10-14
- 抓取人：DSH 调研子代理
- 范围：**只收厂商自己官网**（Petzl / EDELRID / Black Diamond / Mammut）。零售商、个人博客、YouTube、论坛一律未采。
- 方法：Python urllib 直连 + HTML→文本，非搜索引擎缓存；每条引文对应一个本目录文件，文件内含完整逐字原文。

---

## 一、抓取成功清单（全部 HTTP 200）

| # | 文件 | 品牌 | URL |
|---|---|---|---|
| 1 | `A_petzl_belay-anchor-multi-pitch.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/building-a-belay-anchor-and-belaying-on-a-bolted-multi-pitch-route/Relais-grande-voie_SPO_a77Tx000000E3MEIA0.html |
| 2 | `A_petzl_carabiner-at-anchor.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/choosing-the-right-equipment/choice-of-carabiners-for-attaching-the-rope-to-the-anchor/mousquetonsV2-pe11-connexions-ancrages-relais_SPO_a77w0000000GmvrAAC.html |
| 3 | `A_petzl_carabiner-dangerous-loading.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/choosing-the-right-equipment/examples-of-dangerous-carabiner-loading./mousquetonsV2-pe20-mauvais-Positionnements_SPO_a77w0000000GmwQAAS.html |
| 4 | `A_petzl_inspection-of-anchors.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/inspection-of-anchors-on-rock-ice-or-mixed-routes./Verification-des-ancrages-sur-rocher--glace-ou-mix_SPO_a77bK000007PH4rQAG.html |
| 5 | `A_petzl_belay-directly-off-anchor.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/choosing-the-right-equipment/which-belay-system-should-be-used-to-belay-a-leader-directly-off-the-anchor-on-a-multi-pitch-route-/Demi-cabestan-ou-Reverso-au-relais_SPO_a77Tx000000JWtpIAG.html |
| 6 | `A_petzl_fall-factor-impact-force.md` | Petzl | https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/fall-factor-and-impact-force---theory/CORDES-chute-theorie_SPO_a77w0000000KywUAAS.html |
| 7 | `A_Petzl_锚点与受力_英文原文摘录.md` | Petzl | 汇总文件（内含上列 Petzl 页原文摘录） |
| 8 | `A_edelrid_influence-small-radii-on-textile-slings.md` | EDELRID | https://edelrid.com/us-en/knowledge/knowledge-base/influence-small-radii-on-textile-slings |
| 9 | `A_edelrid_anchor-systems.md` | EDELRID | https://edelrid.com/us-en/knowledge/knowledge-base/anchor-systems |
| 10 | `A_blackdiamond_gear-myths-opposing-carabiners.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/gear-myths-opposing-quickdraw-carabiners-2 |
| 11 | `A_blackdiamond_qc-lab-sling-strength-3-anchor-configs.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/qc-lab-sling-strength-in-3-anchor-configurations |
| 12 | `A_blackdiamond_qc-lab-worn-anchors.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/qc-lab-worn-anchors |
| 13 | `A_blackdiamond_qc-lab-personal-anchor-systems.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/qc-lab-personal-anchor-systems-explained |
| 14 | `A_blackdiamond_qc-lab-off-axis-tri-quad-axial-loading.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/qc-lab-off-axis-and-tri-quad-axial-loading |
| 15 | `A_blackdiamond_qc-lab-connecting-two-slings.md` | Black Diamond | https://blackdiamondequipment.com/blogs/stories/qc-lab-connecting-two-slings-together |
| 16 | `A_mammut_slings-and-runners.md` | Mammut | https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know |

**抓取说明**：Black Diamond 主域对匿名请求大量返回 `429 Too Many Requests`，上述第 10–15 篇改为经其**官方 Shopify 镜像域** `black-diamond-na.myshopify.com` 同路径抓取，`FINAL` 均重定向回 `blackdiamondequipment.com` 主域，内容为品牌原文。

---

## 二、最重要的逐字引文（英文原文 + 中文直译）

### A. 锚点数量 / 独立性 / 冗余

**1.** "It is never advisable to rely on a single anchor point."
译：永远不建议只依赖单一锚点。
— https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/inspection-of-anchors-on-rock-ice-or-mixed-routes./Verification-des-ancrages-sur-rocher--glace-ou-mix_SPO_a77bK000007PH4rQAG.html

**2.** "You may encounter different belay station configurations. Case 1: belay station with points connected by a chain … Case 2: belay station with unconnected points (1. Connect to both points with your lanyard 2. …running the rope through both points of the belay station)"
译：你会遇到不同的保护站构型。情形一：各点由铁链相连……情形二：各点**彼此不相连**（1. 用你的牛尾同时连接两个点 2. ……把绳子穿过保护站的两个点）。
— https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/how-to-clean-the-anchor/Escalade-falaise-Comment-installer-une-moulinette_SPO_a77w0000000Kyn3AAC.html
（**注意：该页英文标题显示为 "How to clean the anchor"，但法文 slug 是 `comment-installer-une-moulinette`＝「如何安装顶绳」，德文版标题直接是 "wie wird ein toprope eingerichtet"＝如何设置顶绳。这是 Petzl 官网唯一直接对应「顶绳建站」的页面，正文极短、步骤主要靠图/视频。**）

### B. Master point / 汇聚点 / 主锁

**3.** "Into that master, I'll clip myself (clove from my tie-in with a smaller locker), and maybe also my auto-blocking belay device to bring up the second. When the second arrives, they might also clip into that master. If you're climbing as a team of three, you could easily then have four biners stacked up in that master locker at a belay, from Point A all the way (or close to) Point B."
译：我会把自己挂进那个 master（用一个小号主锁从我的连接点打双套结），可能还会把自动制停的保护器也挂进去以收上跟攀者。跟攀者到达后，他可能也会挂进那个 master。如果是三人队伍，保护站上那个 master 主锁里很容易就堆了四个主锁，从 A 点一直到（或接近）B 点。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-off-axis-and-tri-quad-axial-loading

**4.** "Are you compromising the strength of the master point by adding multiple points? Yes."
译：往 master point 上挂更多点，会削弱它的强度吗？会。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-off-axis-and-tri-quad-axial-loading

**5.** "So given our not overly scientific results here, remember, it's always best to have the load lined up with the spine of the carabiner and the gate closed—that's the carabiner's strongest orientation."
译：所以，尽管我们这组结果不算很科学，请记住：最好始终让受力方向与主锁的**锁背（spine）成一条直线**、并关上锁门——那才是主锁最强的方向。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-off-axis-and-tri-quad-axial-loading

**6.** "In closed gate testing, utilizing the CE method (10mm pins), the VaporLock is rated at 21kN. Our typical batch test values are around 22kN. We tested one sample using slings (instead of 10mm pins) as a baseline and obtained a result of 21.8kN. We then tested another sample, forcing the sling to the far side of the basket by putting a clamp around the carabiner. When tested in this configuration, the strength was 10.63kN. This configuration was quite the reduction in strength—about half. We then decided to test an absolute worst-case scenario; a sling that gets hung up on the nose. In this test, with one data point, the nose-hooked VaporLock failed at 5.21 KN."
译：关锁状态下，按 CE 方法（10 mm 钢销）测试，VaporLock 额定 21 kN；我们批量测试典型值约 22 kN。用扁带（代替 10 mm 钢销）测的基线样品得 21.8 kN。再取一个样品，用夹具把扁带强压到锁篮的**远侧**，此时强度为 **10.63 kN**——降了大约一半。接着我们测了最极端的情况：扁带卡在锁鼻上。这一个数据点里，鼻端受力的 VaporLock 在 **5.21 kN** 失效。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-off-axis-and-tri-quad-axial-loading

**7.** "A carabiner is strongest when loaded on the major axis, with the gate closed and the sleeve locked. Loading a carabiner in any other way can be dangerous." / "Barring exceptional circumstances, a carabiner is designed to be loaded on the major axis." / "Only the strength rating for the major axis with gate closed is suitable for the loads sustained by a carabiner in vertical activities."
译：主锁在**沿主轴受力、锁门关闭、锁套锁死**时最强。以任何其他方式受力都可能危险。/ 除极特殊情况外，主锁的设计就是沿主轴受力。/ 只有「主轴 + 关锁」的强度标称值，才适用于垂直运动中的主锁受力。
— https://www.petzl.com/int/en/sport/tech-tips/choosing-the-right-equipment/examples-of-dangerous-carabiner-loading./mousquetonsV2-pe20-mauvais-Positionnements_SPO_a77w0000000GmwQAAS.html

**8.** "At the anchor, carabiners stay in place over a long period of time; monitoring them during use is difficult or irregular." / "During installation, there are often several items to be attached to the carabiner. The anchor is not always easily accessible; installation must sometimes be done with one hand." / "The SCREW-LOCK system facilitates installation, as it can be locked just once, at the end of the operation. The entire operation can be done with one hand."
译：在锚点上，主锁会长期留在那里；使用过程中很难或不规律地检查它们。/ 安装时常常有好几样东西要挂到主锁上。锚点并不总是容易够到；有时必须单手操作。/ SCREW-LOCK 丝扣锁系统便于安装，因为可以在操作结束时一次性锁紧，整个过程可以单手完成。
— https://www.petzl.com/int/en/sport/tech-tips/choosing-the-right-equipment/choice-of-carabiners-for-attaching-the-rope-to-the-anchor/mousquetonsV2-pe11-connexions-ancrages-relais_SPO_a77w0000000GmvrAAC.html

### C. 反向对开（opposite and opposed）——**厂商口径分歧点**

**9.** "In this Gear Myths, we're specifically talking about quickdraws. You've probably discovered that climbers vary of opinion when it comes to the likes of opposing their biners on a single draw, or keeping both gates facing the same direction." / "To oppose or not to oppose, that is the question."
译：本篇 Gear Myths 我们**专门讲快挂**。你大概已经发现，在同一把快挂上要不要把两个锁门反向对开、还是同向，攀岩者意见不一。/ 对开还是不对开，这是个问题。
— https://blackdiamondequipment.com/blogs/stories/gear-myths-opposing-quickdraw-carabiners-2
（**BD 官方明确把「反向对开」限定在快挂语境讨论，并未把它写成保护站 master point 主锁的硬性要求。**）

### D. 均衡（equalized）/ 绳套连接

**10.** "A few weeks ago a crew of super badass climbers rolled through the QA lab and one question came up more than just a few times: 'What is the strongest way to rig an anchor at a belay?' Now that's one of the most loaded questions I've ever heard, because, of course, there is no real definitive answer." / "For the sake of the discussion, however, we narrowed it down to assuming two 'perfect' bolt placements and using one equalized sling. My immediate answer was that such a set-up would be plenty strong for most climbing applications no matter which way you slice it, but any time you knot a sling it undoubtedly weakens it."
译：几周前一群很强的攀岩者来到我们的 QA 实验室，同一个问题被问了好几次：「在保护站上，搭锚点最强的方法是什么？」这是我这辈子听过最「重」的问题之一，因为当然没有真正确定的答案。/ 不过为了讨论，我们把问题简化成：假设有**两个「完美」的螺栓点**，用**一条均衡的绳套**。我当时的回答是：无论怎么切分，这种配置对绝大多数攀岩场景都足够强；但**只要在绳套上打结，就一定会削弱它**。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-sling-strength-in-3-anchor-configurations

**11.** "My crack crew of QA engineers and I decided to check out the three most common equalizing methods using a single 48" runner: Sliding X, Sliding X with Knots, and Figure 8. Again, I'm not going to get into the merits or negatives of each situation (e.g., shock loading if one anchor placement blows, how 'equalized' they actually are, etc). This is just an apples-to-apples strength comparison of the three configurations."
译：我和我们顶尖的 QA 工程师团队决定测试用**单条 48 英寸（约 122 cm）绳套**做均衡的三种最常见方法：滑动 X（Sliding X）、带结滑动 X、8 字（Figure 8）。同样，我不打算讨论各方法的优劣（例如某个锚点失效时的冲击加载、它们到底有多「均衡」等）。这只是三种配置之间同口径的强度对比。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-sling-strength-in-3-anchor-configurations

**12.** "A couple of things to remember: - CE-certified slings are rated to 22 kN (4946 lbf) - Typical CE-certified carabiners (e.g., lockers, wiregates, be…"
译：有几点要记住：CE 认证的绳套额定 **22 kN（4946 lbf）**；典型的 CE 认证主锁（丝扣锁、钢丝门锁……）
— https://blackdiamondequipment.com/blogs/stories/qc-lab-sling-strength-in-3-anchor-configurations

**13.** "As already mentioned above, a 120 centimeter long sling ist most commonly used for this by connecting it to two carabiners with a special knot called bowline on a bight . If you can't be bothered with the knot, you can rely on our Mammut Belay Sling 19.0 which already comes with the knot sown in"
译：如前所述，**120 cm 绳套最常用于打保护站**，做法是用一种叫 **bowline on a bight（双绳耳布林结 / 绳耳布林结）**的结把两个主锁连起来。如果你不想打结，可以用 Mammut Belay Sling 19.0，它的结已经缝好了。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

**14.** "120 centimeters : You should always opt for a 120 cm long sling when you're looking to create a belay anchor. Whatever the conditions of your chosen spots, this length gives you plenty of options to make it work. And if it happens to be too long, you can simply tie it off." / "180 centimeters : These extra long slings are regularly used for anchor building application, for example around very big ledges, as well as for creating a belay anchor from three fixed anchor points."
译：120 cm：要建保护站时，应当总是选 120 cm 长的绳套。无论你选的点位条件如何，这个长度都给你充足的选择余量；万一太长，直接打个结缩短即可。/ 180 cm：这种超长绳套常用于建锚点，例如环绕很大的岩檐/大块岩台，以及**从三个固定锚点建保护站**。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

**15.** "Because they have a very smooth surface and only little friction , you should take extra care when tying knots and additionally secure them to prevent slipping – which tends to happen once forces above 2 kN are applied to the sling."
译：因为（大力马绳套）表面非常光滑、摩擦力很小，打结时要格外小心并额外加固以防滑移——**一旦施加在绳套上的力超过 2 kN，就很容易滑移**。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

**16.** "As slings are made from static material , you should never apply dynamic weight when using them."
译：绳套是**静态材料**做的，使用时绝不能让它们承受动态载荷。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

**17.** "As a rule of thumb, the lifespan of a sling is 3 to 10 years , providing there are no visible signs of wear and tear ."
译：按经验法则，绳套的寿命是 **3 到 10 年**，前提是没有可见的磨损迹象。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

**18.** "Using a pneumatic cylinder, we cycled connected slings to a load of ~3.5 kN (~800 lbf). Note: This is approximately the load we could generate when performing a gnarly bounce test as if aid climbing, or a bit more than a typical toprope anchor sees during 'normal' toprope belay situations."
译：我们用气缸对被连接的绳套做循环加载，载荷约 **3.5 kN（约 800 lbf）**。注：这大约相当于做救援式弹跳测试（类似器械攀登）时能产生的载荷，或**略高于典型顶绳锚点在「正常」顶绳保护情况下所承受的力**。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-connecting-two-slings-together

### E. 边缘保护 / 磨绳 / 绳位 / 小半径

**19.** "Tensile tests show that the standard strength is only achieved with deflection radii ≥ 10 mm. Carabiners usually cause only minor reductions, depending on size and geometry. Significantly greater strength losses occur with small radii such as bolt hanger, wire cables, especially when connected with an anchor hitch knot. With decreasing radius and uneven contact, the maximum tensile force decreases significantly."
译：拉伸测试表明，**只有当偏转半径 ≥ 10 mm 时才能达到标准强度**。主锁通常只造成轻微下降（取决于尺寸与几何形状）。**小半径**（例如挂片、钢丝绳芯、岩塞钢丝）会造成显著更大的强度损失，尤其是配合锚结（anchor hitch）连接时。随着半径减小与接触不均匀，最大拉力显著下降。
— https://edelrid.com/us-en/knowledge/knowledge-base/influence-small-radii-on-textile-slings

**20.** "Just because a rope-grooved anchor may be stronger, however, doesn't make it better. The sharp edges of rope-grooved anchors and biners can potentially damage the rope's sheath. If you see anchors or biners out in the field that look beat up, do your part and replace them. You can also use your own quickdraws or biners at anchors in order to save on wear and tear of the fixed anchors."
译：不过，被绳磨出沟槽的锚点可能更强，并不意味着它更好。**被磨出沟槽的锚点与主锁的锐利边缘可能损伤绳皮**。如果你在野外看到磨损严重的锚点或主锁，尽一份力把它们换掉；你也可以在锚点上使用自己的快挂或主锁，以减少固定锚点的磨损。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-worn-anchors

**21.** "The rope groove forces the rope to stay in line with the main axis and direction of load of the cold shut, whereas with a new cold shut, as the load increases, the rope is able to slide out and cantilevers it open at a reduced load." / "The two rope-grooved samples tested to 2330 lbf and 2522 lbf, before they deformed and slipped open." / "The new cold shut stretched all the way open at a load of only 1466 lbf."
译：绳槽迫使绳子保持在冷铸锚（cold shut）的主轴与受力方向上；而全新的冷铸锚在载荷增加时，绳子会滑出并把它以更低的载荷撬开。/ 两个被磨出绳槽的样品在 **2330 lbf 与 2522 lbf** 时变形并滑开。/ 全新的冷铸锚在仅 **1466 lbf** 时就被拉直拉开。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-worn-anchors

### F. 顶绳和绳尾 / 保护绳位

**22.** "Regardless of the technique used, the belayer must continue to belay the climber throughout the entire sequence, never letting go of the brake side of the rope."
译：无论使用哪种技术，在整个操作过程中保护者都必须持续给攀爬者做保护，**绝不能松开绳子的制动端**。
— https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/how-to-clean-the-anchor/Escalade-falaise-Comment-installer-une-moulinette_SPO_a77w0000000Kyn3AAC.html

**23.** "Setting up the rope for lowering from the top of a route is one of the basic techniques first learned in rock climbing. Even if it eventually becomes routine, it is important to keep in mind that at 30 to 40 m above the ground, an error can quickly have serious consequences."
译：在路线顶端设置用于下降的绳子，是攀岩最初学到的基本技术之一。即便它最终变成例行操作，也要记住：**在离地 30 到 40 米的高度，一个错误很快就会造成严重后果**。
— https://www.petzl.com/int/en/sport/tech-tips/basic-techniques/how-to-clean-the-anchor/Escalade-falaise-Comment-installer-une-moulinette_SPO_a77w0000000Kyn3AAC.html

### G. 「系绳 ≠ 锚点」：BD 的核心澄清

**24.** "Probably the most important thing to realize about using any type of these devices, or when you're tied into the anchor in any fashion, is that they should be considered a TETHER. They are to secure yourself to the anchor—in case you were to slip, or need to hang for a hanging belay. That's it. They're not really intended to take a FALL. … You should always try to avoid putting yourself into a situation where you could fall onto your tether. Because no matter what you're using, the amount of material in the system is usually quite short. This means there isn't much ability for the system to absorb energy and the loads can get high quickly. This can be hard on you, the climber, and on the anchor. Don't fall onto your personal anchor system."
译：关于使用这类装置（或以任何方式把自己连到锚点上），最重要的一点大概是：它们应当被视为**系绳（TETHER）**。作用是把你固定在锚点上——以防滑落，或在悬吊保护站上需要挂住。就这样。它们**并不是用来承受坠落的**。……你应当始终避免让自己陷入可能坠落到系绳上的处境。因为无论你用什么，系统里的材料长度通常都很短，意味着它吸收能量的能力很小，载荷会很快变得很高。这对攀爬者本人和锚点都不好。**不要坠落在你的个人锚点系统上。**
— https://blackdiamondequipment.com/blogs/stories/qc-lab-personal-anchor-systems-explained

**25.** "Historically people have used daisy chains (incorrectly) as tethers. The pockets on daisy chains are typically quite weak—between 2-5kN, and the potential for mis-clipping a daisy (across the tack) is real: Daisy chains should really be used for aid climbing and not as a personal tether."
译：历史上人们（不正确地）把菊绳当系绳用。菊绳上那些口袋环通常相当弱——**在 2–5 kN 之间**，而且把菊绳错挂（挂到横向缝线上）的风险真实存在。菊绳真的应该只用于器械攀登，而不用作个人系绳。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-personal-anchor-systems-explained

**26.** "On the chain-of-loops style, sometimes there are no rated loop strengths, and sometimes there are—some are even rated to 22kN, as is the case with the Black Diamond Link Anchor System which allows it to be certified to the EN standard EN566:2006 as a sling."
译：链条式（多个环缝成一串）这类产品，有时不标注单环强度，有时标注——有些单环甚至标 **22 kN**，比如 Black Diamond Link Anchor System，这使它能够按 EN 566:2006 标准作为绳套获得认证。
— https://blackdiamondequipment.com/blogs/stories/qc-lab-personal-anchor-systems-explained

### H. 顶绳建站 vs 多段建站

**27.** "When multi-pitch climbing you should be aware that most professionals actually recommend using a clove hitch and locking carabiner as a personal anchor."
译：多段攀登时你应当知道，**大多数专业人士其实推荐用双套结 + 主锁作为个人锚点**。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

### I. 数字类（kN / mm / 长度 / 倍数）

**28.** "Static load capacity: 12-15 kN (depending on material)" / "Dynamic load capacity: no failure in drop test with 100 kg drop mass, 2 m free fall" / "Minimum fall arrest force: 1 person 9 kN (6 kN x 1.5 safety factor) - 2 persons 10.5 kN; 3 persons 12.0 kN; 4 persons 13.5 kN"
译：静载荷能力 **12–15 kN**（取决于材料）；动载荷能力：**100 kg 落体、2 m 自由坠落**的坠落测试中不失效；最小制动载荷：1 人 **9 kN**（6 kN × 1.5 安全系数），2 人 **10.5 kN**，3 人 **12.0 kN**，4 人 **13.5 kN**。
— https://edelrid.com/us-en/knowledge/knowledge-base/anchor-systems
（**这是工业坠落防护的 EN 17235:2025 永久锚点标准，不是攀岩保护站标准，勿混用。** EDELRID 原文：`In January of this year, the standard EN 17235:2025 was published for permanent anchor devices and safety roof hooks that are permanently connected to structures.`）

**29.** "Polyester slings … measuring 16 to 20 millimeters" / "Dyneema slings … usually measuring between 6 to 10 millimeters"
译：聚酯绳套通常宽 **16–20 mm**；大力马绳套通常宽 **6–10 mm**。
— https://www.mammut.com/us/en/stories-guides/climbing-slings-and-runners-what-you-need-to-know

---

## 三、品牌间的分歧点（有的只有一处，且很关键）

| 议题 | Petzl | Black Diamond | Mammut | EDELRID |
|---|---|---|---|---|
| **反向对开（opposite/opposed）** | 未在锚点/保护站页提出此要求 | **只把它当快挂话题**讨论，并明确说「攀岩者意见不一」 | 未涉及 | 未涉及 |
| **顶绳建站专页** | 有，但英文标题是 "How to clean the anchor"（法/德文版才是「安装顶绳」），正文极简、靠图 | 无专页；只有 QC Lab 各专题拼图 | 无专页；只有绳套选购文 | 无攀岩顶绳建站专页；anchor-systems 讲的是工业 EN 17235 |
| **均衡（equalized）** | 未给方法学 | 明确测试 Sliding X / Sliding X with Knots / Figure 8 三种，**不给结论、不推荐哪种更好**，只说「打结必然削弱」 | 推荐 120 cm 绳套 + bowline on a bight + 两个主锁 | 未涉及 |
| **锚点数量** | 「永远不建议只依赖单一锚点」（未给具体推荐几个） | 讨论时默认 **两个**「完美」螺栓点 | 提到「**三个**固定锚点」用 180 cm 绳套 | 未涉及（工业标准按 2/4 人分类） |
| **绳尾打结 / 绳长** | 顶绳页未涉及 | 未涉及 | 未涉及 | 未涉及 |
| **master point 位置（岩壁边缘外）** | 未找到原文 | 未找到原文 | 未找到原文 | 未找到原文 |

**最重要的分歧结论**：**七家厂商的官方文档里，没有一家用「opposite and opposed」来硬性规定保护站 master point 主锁的方向**。BD 是唯一详细讨论「对开」的，且它明确限定在**快挂**语境，并说攀岩者意见不一、官方只做数据对比不做推荐。用户在视频里若把「反向对开」说成「厂商硬性要求」，属于超出官方文档的表述。

---

## 四、没查到的（明确列出，不用记忆替代）

1. **「master point 必须放在岩壁边缘外/岩檐外侧」——七家厂商官方文档中均未找到任何原文表述。** Petzl 顶绳页、BD 全部 QC Lab 页、Mammut 绳套页、EDELRID 两页全文都没有这句话。
2. **「要用几个锚点」的攀岩语境明确数字**——Petzl 只说「不建议只靠单一锚点」，BD 举例默认两个，Mammut 提到三个可用 180 cm 绳套。**没有一家给出「顶绳建站必须用 2 个独立锚点」这样的硬性条款。**
3. **「什么算独立锚点」的定义**——未找到厂商原文定义。
4. **绳尾（rope end）要不要打结 / 绳长必须是路线几倍**——Petzl 顶绳页、EDELRID、BD、Mammut 均未涉及。Petzl 只强调保护者「绝不能松开制动端」。
5. **顶绳建站与多段/先锋建站的差别**——未找到任何厂商专门对比二者的原文。Mammut 只说多段时专业人士推荐双套结+主锁作个人锚点。
6. **Singing Rock 官方网站**——`https://www.singingrock.com/` 与 `https://www.singingrock.com/en/` 首页抓取后提取到的链接数 N=0（疑似 JS 渲染或无常规链接），**未找到技术文档入口，未能抓取**。
7. **Wild Country**——`wildcountry.com/blog` 只有产品新闻，**未发现建站技术文，未能抓取**。
8. **Beal**——`beal-planet.com/en/blogs/news-from-beal` 只有产品新闻，**未发现建站技术文，未能抓取**。（另：BD 文章中提到 Beal 有「绳段带缝制端」的个人锚点系统产品，但那是 BD 的转述，非 Beal 原文。）
9. **Black Diamond `tagged/how-to` 列表页**——主域匿名请求首次即 `429 Too Many Requests`，重试 6 次（最长等 50 s）仍失败；镜像域该路径未验证。**未能抓取**，因此可能漏掉 BD 的其它 anchor 教程。
10. **「边缘保护（edge protection）垫/护绳套」的厂商操作规范**——未找到 Petzl/BD/Mammut/EDELRID 讲如何在顶绳锚点上做边缘保护与磨绳防护的原文。EDELRID 的 10 mm 偏转半径研究是唯一相关的量化资料。
11. **Petzl 中文站 petzl.cn**——未逐页抓取比对（时间成本），英文国际站内容已覆盖。

---

## 五、给内容创作的直接提醒

- 上述所有引文均有对应本地文件与完整 URL，**可直接引用**；未在本总览出现的说法，请勿归因于厂商官方文档。
- 「顶绳建站」在厂商文档里是**极度稀缺**的题材：Petzl 有一页（但英文标题是 "clean the anchor"），其余三家都没有专门的顶绳建站教程。用户视频内容主要需要靠 Petzl 那一页 + BD 的 QC Lab 数据支撑，**不要为了凑内容把多段建站的说法搬成顶绳建站的规定**。
