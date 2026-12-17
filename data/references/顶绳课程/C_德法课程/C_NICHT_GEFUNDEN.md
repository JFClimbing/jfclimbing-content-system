# C_NICHT_GEFUNDEN — 未找到的目标源：ENSA / Petzl Foundation / VDST / DAV-Panorama 课程程序

本文件集中记录**已尽核查但未找到课程结构**的目标源，避免把它们与已命中的来源混淆。
**层级标注**：凡本文件内的条目，均**没有**取得 ①级官方课程大纲原文。

---

## 1. ⑥ ENSA — École Nationale de Ski et d'Alpinisme（法国国立滑雪登山学校）

- **官方站**：<http://www.ensa.sports.gouv.fr/>（http 与 https 均可访问）
- **抓取结果**：首页正文 **3 907 字符 / 4 068 字符**，**仅为落地页**，无课程大纲、无 toprope / relais / moulinette 相关内容
- **已试探并 404 的路径**：`/formations`、`/alpinisme`、`/plan-du-site`、`/sitemap.xml`
- ⚠️ `https://www.ensa.sports.gouv.fr/formations/alpinisme` 返回 **300 003 字节的二进制压缩体（不可读）**
- **结论**：**ENSA 的登山/攀岩课程大纲与 Toprope 建站在课程中的位置 → NICHT GEFUNDEN**

---

## 2. ⑩ Petzl Foundation

- <https://fondation-petzl.org/> → 返回仅 **69 字节**：
  > `Fondation Petzl / Loading / × Sorry to interrupt CSS Error / Refresh`
  → JS 单页应用，静态不可读
- `https://www.petzl.com/FR/fr/Foundation` → `请求被中止: 连接被意外关闭`
- `https://www.petzl.com/INT/en/Foundation` → `请求被中止: 连接被意外关闭`
- **弱关联线索**：VDBS 与 Petzl 有合作关系 → <https://www.vdbs.de/partner/petzl.html>（但这只是赞助/合作页，**不是课程**）
- **结论**：**Petzl Foundation 的结构化培训课程 / curriculum → NICHT GEFUNDEN**

---

## 3. ④ VDST — ⚠️ 用户提示中的机构名有误

- **用户提示写作**：「VDBS / VDST（德国登山协会联合会）」
- **核查结果**：**VDST = Verband Deutscher Sporttaucher e.V.（德国潜水运动协会）**，与登山无关
- **证据**：<https://www.vdst.de/page-sitemap.xml>（145 243 字节）与 `post-sitemap` 全量约 **250 条 URL**，全部为：
  `tauchen-lernen` / `apnoekurse` / `instructor` / `tec` / `uw-rugby` / `finswimming` / `orientierungstauchen` / `uwh` / `CMAS` / `leistungssport-wettkampf`
  → **无任何 `Klettern` / `Toprope` / `Standplatz` / `Umlenkung` 条目**
- **对照（VDST 自身的培训体系，与攀岩无关）**：TL1 / TL2 / TL3（Tauchlehrer 1/2/3）+ `Trainer C Leistungssport`；页面 `.../engagieren/wege-zur-lizenz/`、`https://www.vdst.de/2024/01/02/ausbildungsordnungen-finanzordnung/`
- **修正**：德国的登山向导协会是 **VDBS — Verband Deutscher Berg- und Skiführer e.V.**（见 `C_VDBS_Kletterlehrer.md`）
- **结论**：**VDST 的攀岩课程结构 → NICHT GEFUNDEN（该协会不从事攀岩教学）＝ 不适用**

---

## 4. ② DAV Panorama / alpenverein.de 的「课程程序」部分

已核查但**未取得课程模块表**的部分：

| URL | 结果 |
|---|---|
| <https://www.alpenverein.de/verband/bergsport/bildung/aus-und-fortbildung-trainer-dav/dav-ausbildungsprogramm> | 培训项目**门户/导航页**，无模块表、无学时 |
| <https://www.alpenverein.de/verband/bergsport/bildung/aus-und-fortbildung-trainer-dav/ausbildungskurse-sommer> | 暑期课程**门户页** |
| <https://www.alpenverein.de/artikel/alpine-ausbildungen-sicher-unterwegs-in-den-bergen_d27c0123-6cde-4b3d-bf40-a2a090b80a31> | 介绍文章，非大纲 |
| <https://www.alpenverein.de/verband/bergsport/bildung/publikationen> | 出版物总览（ALPIN-LEHRPLAN 系列），无章节内容 |
| <https://www.alpenverein.de/verband/bergsport/bildung/publikationen/alpin-lehrplan-4/bulin-in-selbstsicherungsschlinge> | 抓取仅得 **170 字节**（空） |
| <https://www.alpenverein.de/verband/bergsport/kletterhallen/fortbildung-und-schulungen> | 场馆培训门户 |
| <https://www.alpenverein.de/verband/bergsport/kletterhallen/fortbildung-und-schulungen/abschluss-qualifikation-kletteranlagen> | 场馆资质，非攀岩教学顺序 |
| <https://www.alpenverein.de/artikel/wie-wird-man-kletterhallenleiter-in_fedd019f-0eb8-4861-838c-5ec5f96b3e54> | 访谈 Olaf Starke，5 模块制 `Kletterhallenleitung`（逐字：„Eine Stelle als Betriebsleitung wird meist im Quereinstieg angetreten. Hier soll die maßgeschneiderte Ausbildungsreihe in fünf Modulen für Kletterhallenleitungen ansetzen, die der DAV seit einem Jahr anbietet.“／„In Summe fünf Wochen von der Halle weg“）→ 内容为场馆运营/营销/人事/技术，**与 Toprope 建站教学顺序无关** |
| <https://www.alpenverein.de/artikel/standplatzbau-stand-plaisir-flott-und-sicher_4311aec1-bcac-40b4-a22b-c7c74c7badf6> 等三篇 | `Rund um den Standplatz` 系列**技术文章**（非课程模块，无模块号、无学时） |
| <https://www.alpenverein.de/verband/bergsport/bildung/publikationen/alpin-lehrplan-4/*> | ALPIN-LEHRPLAN 4 各单页（多数为书页索引） |

→ **DAV 名为 `Standplatzbau` 的课程模块、DAV `Trainer*in C` 的 Lehrgang 模块表与学时、`ALPIN-LEHRPLAN 4` 的页码章节 → NICHT GEFUNDEN**

---

## 5. ⚠️ 关于目标⑪「其他真实、具名、结构化的 Toprope 建站课程」

在本轮**德法双语**范围内，除已建档的
`C_DAV_Kletterschein.md`、`C_DAV_Trainerausbildung.md`、`C_VDBS_Kletterlehrer.md`、
`C_OeAV_Lehrplan_Sportklettern.md`、`C_BSPA_Instruktor_Sportklettern.md`、
`C_FFME_Passeports.md`、`C_SAC_Kletterkurse.md`、`C_UIAA_MQL.md`、`C_FFCAM.md`
之外，**未发现其他具名的、结构化的 Toprope 建站专项课程**（德/法语，①或②级来源）。

⚠️ 特别注意：**搜索引擎工具在本轮全部不可用**（HTTP 402，见 `C_00_总索引.md` 第 6 节），因此本结论仅代表「通过各协会 sitemap/robots 穷举 + 站内定向抓取」所能覆盖的范围，**不等于互联网上不存在此类课程**。

**唯一命中的「Standplatzbau 作为课程模块」条目**：
- VDBS Fortbildung `Rissklettern und mobile Sicherungsgeräte (Themenfortbildung)`，Kurs-Nr. `2026-F215`，Inhalte 逐字含「**Standplatzbau und neue Sicherungsgeräte beim Sportklettern**」
- URL：<https://www.vdbs.de/buchen/fortbildungen.html>
- 层级：①
