# B 组（权威机构与经典教材）· 未能抓取清单与原因

- 来源 URL：（多项，见正文各条）
- 机构/作者：本次调研整理
- 抓取日期：2026-10-14
- 抓取状态：如实记录失败项，防止后人误以为这些内容已经核过

---
## 抓取环境说明（决定了哪些站点不可达）

- 本机通过 Python `urllib` 直连抓取（`web_search` / `web_fetch` 工具在本次会话中**全部返回 402 计费错误，不可用**）。
- 以下域名在本次会话中**连接超时（WinError 10060）**，任何依赖它们的核查都做不了：
  **`drive.google.com` / `clients6.google.com`（Google Drive）**、**`web.archive.org` / `archive.org`（含 CDX API）**、**`r.jina.ai`**。
- 以下站点返回 **HTTP 403**（反爬）：`appalachianmountainguides.com`、`expeditiontraining.org`。
- `www.rei.com` 读取超时。

---

## 一、按优先级列出的失败项

| # | 想抓的东西 | 结果 | 原因 |
|---|---|---|---|
| 1 | **AMGA SPI Program Handbook**（`Top Rope Site Management` 等 session 的原文所在） | ❌ 403 / 不可达 | 官网给的链接是 Google Drive 文件夹（不可达）；两个公开镜像 PDF 分别 403、TLS 超时 |
| 2 | **AMGA 对 top-rope anchor 的具体技术要求**（几个点、是否独立、主锁反向对开） | ❌ 无 | AMGA **公开网页上根本没有这类条文**；只在未取得的 SPI Handbook / Falcon Guide 教材里 |
| 3 | **`Top Rope Site Management`（AMGA SPI 课程 session 名）的原文定义** | ❌ 未核实 | 同上；AMGA 官网无该标题的公开页面 |
| 4 | **Luebben《Rock Climbing Anchors: A Comprehensive Guide》正文** | ❌ 未取得 | 网络限制：Google Books / archive.org / ethernet.edu.et PDF 镜像全部不可达（后者的完整 19MB PDF 下载 10 分钟超时） |
| 5 | **John Long & Bob Gaines《Climbing Anchors》正文** | ❌ 未取得 | 同上 |
| 6 | **SERENE / ERNEST 的最早出处** | ❌ 未核实 | 见 `B_serene-ernest_出处考证.md` |
| 7 | **BMC 自己的 top-roping 专页** | ⚠️ 部分 | `https://www.thebmc.co.uk/en/how-to-top-rope-indoors-video` 抓到了（室内顶绳视频页，正文量小）；BMC 站内没有一篇「野外 top rope anchor 建站」的论文式指导页，其内容集中在 **`New Rock Climbers` 免费手册 PDF**（**本次已成功抓到，见 `B_bmc_new-rock-climbers-handbook.md`**，这补上了上一轮 B 组留下的缺口） |
| 8 | **Mountain Training「Top Rope Supervisor」资格大纲** | ❌ 页面不存在 | `mountain-training.org/courses/top-rope-supervisor`、`/schemes/climbing`、`/climbing` 全部 **HTTP 404**。现行攀岩资格清单里**没有** Top Rope Supervisor 这一项 |
| 9 | **UIAA 的 `Rock Anchors` 与 `Climber Advice (FAQs)` 页面** | ❌ 404 | `https://theuiaa.org/safety/rock-anchors/`、`https://theuiaa.org/safety/climber-advice-faqs/` 均 404（导航栏里仍有链接，页面已搬走） |
| 10 | **UIAA 关于「顶绳建站」的任何直接条文** | ❌ 不存在（本次未找到） | UIAA 官方内容集中在**装备标准**（UIAA 123 Rock Anchors 等）。UIAA 与顶绳教学唯一的公开连接是**2009 年给 AMGA SPI 项目的背书** |
| 11 | **DAV（德国阿尔卑斯协会）Standplatzbau 旧版 PDF** | ❌ 404（**但已找到替代，见下**） | `alpenverein.de/chameleon/public/.../Standplatzbau-Juli-2012_19947.pdf` → **404**。**替代品已抓到**：DAV 现行《Empfehlungen zur Einrichtung von Toprope-Stationen in künstlichen Kletteranlagen》(2022) 完整 16 页 PDF + DAV Panorama 2021 的 Standplatzbau I–III 系列，共 5 个页面 → 见 `B_dav_toprope-stationen_empfehlung.md`、`B_dav_standplatzbau_serie.md` |
| 12 | **FFME（法国）的公开顶绳/建站技术资料** | ❌ 站内不存在 | `ffme.fr` 可达（首页 200，sitemap 索引 200，共 **4,097** 条 URL 全量扫描）。站内 `Fiches techniques` 栏目只有**竞技、滑雪登山、峡谷**的技术卡，**没有**攀岩顶绳/保护站（relais）技术卡；`?s=relais` 搜索命中的全是「速度攀岩接力赛」新闻。→ 结论：**FFME 不公开顶绳建站技术文件**。来源：https://www.ffme.fr/sitemap_index.xml |
| 12b | **ENSA（法国国立登山滑雪学校）** | ❌ 域名不可达 | `www.ensa.jeunesse-sports.gouv.fr` → DNS `getaddrinfo failed`（域名已变更/下线） |
| 12c | **NZMGA（新西兰登山向导协会）的公开顶绳建站资料** | ❌ 站内不存在 | `nzmga.org.nz` 可达（首页 200）。全站只有 `/become-a-guide/guiding-pathways/nzmga-climbing-guide-pathway/`（200）与 `/become-a-guide/training-resources/`（**读取超时**）。前者全文 grep `top rope` / `anchor` **0 命中**，只有 Technical Rock Exam / Rock Guiding Training Course 的课程描述，**无任何公开技术条文** |
| 13 | **American Alpine Club 除 2017 锚点文以外的官方锚点指南** | ⚠️ 部分 | 只抓到 `americanalpineclub.org/news/2017/7/31/anchors` 这一篇；AAC 的《Accidents in North American Climbing》原文需订阅，未取得 |
| 14 | **Access Fund 的顶绳锚点指南** | ❌ 无相关内容 | `accessfund.org/open-gate-blog` 抓到了，但**全文没有顶绳锚点内容**（只有固定锚点政策倡导类文章） |
| 15 | **REI Expert Advice《Set and Clean Anchors》** | ❌ 超时 | `rei.com` 读取超时。且 REI 属零售商，权威性低于本任务要求的机构/教材 |

---

## 二、重要的**结构性发现**（比抓不到某篇更值得记录）

1. **英文权威机构里，没有一家把「顶绳建站」写成独立的规程文件。**
   - BMC：写在**面向新手的手册**（`New Rock Climbers`）里，语境是「跟攀者/第二人的保护站」。
   - Mountain Training：写在 **RCI 资格大纲第 2 章 Anchors** 里，只有 2 条（选点 + 建单/多锚点保护站），不区分顶绳/先锋。
   - AMGA：技术要求锁在**付费教材与内部手册**里。
   - UIAA：只做**装备标准**，不做建站教学。
   → 所以「顶绳建站 vs 先锋建站」的**逐条对照表，权威侧确实不存在**（与上一轮 B 组中文侧的结论一致）。

2. **口诀（SERENE 等）是美国体系的东西，英国体系不用。**
   Mountain Training RCI/CWI 两本手册全文 grep：`SERENE` / `SRENE` / `ERNEST` **0 命中**。

3. **最硬的定量指标出现在 BMC 与 DAV，而不是 AMGA。**
   - BMC：`Angles between anchors 60o or less`（BMC 手册印刷页 28）。
   - DAV：力分配时绳环夹角 `maximal 90 Grad`（DAV Panorama 5/2021「Stand Alpin」）；顶绳站 `zwei unabhängigen Fixpunkten`、半静态绳 `statische Dehnung >3 %, <5 %`、`>12 m 攀爬长度`、绳尾松绳 `2–3 m`、八字结 `10–15 cm` 绳尾余量、检查周期 `1–3 个月` / 材料损耗 `约 30 %`（DAV 2022 顶绳站建议 PDF）。
   - AMGA：**一个数字都没有**（公开网页层面）。

4. **德语体系把「顶绳锚点」和「先锋/多段保护站」用两个不同的词分开，这是本次最清晰的一条「顶绳建站 vs 先锋建站」机构级区分。**
   - 顶绳：**Umlenkung**（转向点/顶部锚点）——固定安装、强调「防止使用者操作」「防抽绳」「两个相互独立固定点」。来源：https://www.alpenverein.de/files/toprope-empfehlung_kka_2022_dav_rev1.pdf
   - 先锋/多段：**Standplatz**（保护站）——强调汇聚点朝向、自我确保、同伴保护、绳管理、「继续攀爬」。来源：https://www.alpenverein.de/artikel/standplatzbau-stand-plaisir-flott-und-sicher_4311aec1-bcac-40b4-a22b-c7c74c7badf6
   - → 也就是说：**德国人做区分，但区分的依据是「谁在用、能不能被使用者改」；英美机构（BMC / Mountain Training / AMGA）不区分。**

5. **「SERENE / ERNEST」在 DA V / BM C / Mountain Training / UIAA 的官方文本里全部 0 命中**（本次已逐字 grep）。已核实的唯一一手出处指向美国教材传统（见 `B_serene-ernest_出处考证.md`）。
