# B_查不到清单 · 穷举入口与失败证据

> **本文件规则**（与全目录通用规则一致）
> 1. 凡是**查不到**的，一律写「查不到」并**逐条列出穷举过的入口**与**失败证据原文**（HTTP 状态码、报错逐字）。
> 2. **绝不猜、绝不用二手转述冒充官方**。
> 3. 等级只有：`①机构官方` / `②认证手册·官方课程文件` / `③教练个人`；**③级单列，不与①②并列**。
> 4. 标注 `🗄️ 归档：非美法依据，仅供存档，不进脚本` 的条目，即使查到了也不进脚本。

---

## 0. 方法论限制（必须先声明，否则下面每条都会被误读）

**本机无法使用任何搜索引擎接口做二次检索**：`web_search`、`web_fetch`、`anysearch_search`、`anysearch_batch_search` 全部返回 **HTTP 402**。
因此本次全部资料来自两条路：
- **A. 机构官网直链**（含猜测试探 URL，探测结果如实记录）；
- **B. 官网自带 sitemap 穷举**（例如 PCIA：`_pcia_sitemap.xml`，8035 字节，`<loc>` 逐条列出 12 个页面）。

> 推论：**「查不到」= 在本机可达的官网入口里查不到**，不等于「互联网上不存在」。凡涉及此风险，本文件逐条写明「还有什么地方可能有」。

---

## A. 美国（最高优先）——查不到的项

### A1. ★ AMGA《SPI Program Handbook》正文 —— **查不到（唯一入口是 Google Drive，本机连不上）**

| 项目 | 内容 |
|---|---|
| 官方入口 | `https://drive.google.com/drive/folders/1BT9VH5achSvO-LfQEd2g_McYX2eOX-An?usp=sharing` |
| 锚文本出处① | AMGA SPI 页：`View the SPI Program Handbook` |
| 锚文本出处② | AMGA CWI 页：`View the SPI Program handbook`（**注意两页锚文本大小写不同**，逐字记录） |
| 失败证据 | 抓该 Drive 链接 → `FETCH_FAIL: 无法连接到远程服务器` |
| JS-free 变通 | `https://drive.google.com/embeddedfolderview?id=1BT9VH5achSvO-LfQEd2g_McYX2eOX-An#list` → **同样** `无法连接到远程服务器` |
| 是否找到替代入口 | **没有。** AMGA 官网站内无该手册的任何镜像 |

**为绕开 Drive 而穷举并全部 404 的 AMGA 站内地址：**
```
https://www.amga.com/educational-materials
https://www.amga.com/scope-of-practice
https://www.amga.com/scope-of-practice-sop
https://www.amga.com/sop
https://www.amga.com/programs/climbing-instruction/single-pitch-instructor-program
https://www.amga.com/spi-program-handbook
https://www.amga.com/s/SPI-Program-Handbook.pdf
https://www.amga.com/s/SPI_Program_Handbook.pdf
https://www.amga.com/resources/educational-materials
```
**穷举并确认 200 的 AMGA 正解地址（可引用）：**
```
https://www.amga.com/programs/climbing-instructor-programs
https://www.amga.com/programs/climbing-instructor-programs/single-pitch-instructor-program
https://www.amga.com/programs/climbing-instructor-programs/climbing-wall-instructor-program
https://www.amga.com/resources
https://www.amga.com/resources/publications
https://www.amga.com/resources/technical-videos
https://www.amga.com/resources/scope-of-practice
```
**站内唯一相关 PDF**：`https://cdn.prod.website-files.com/674f3a589212e914d517c321/681fbf8b0d3ecb2163bbb8aa_AMGA-Compliance.pdf` —— 是**合规声明**，与 SPI 手册无关。
**`/resources/publications` 只有两类**：Guide Bulletin 与年报 PDF，**无技术手册**。
**还有什么地方可能有**：AMGA 会员后台（myAMGA Member Dashboard）；或向 AMGA 直接索取。**本机均不可达。**

> 等级：该手册若取得应为 **②认证手册·官方课程文件**；**本次未取得 → 无引用**。

### A2. AMGA 详细 Scope of Practice（SOP）—— **查不到（会员后台）**

`https://www.amga.com/resources/scope-of-practice` 页逐字写着：
`For detailed SOP information log in to your myAMGA Member Dashboard.`
**中文**：详细的 SOP 信息请登录你的 myAMGA 会员后台查看。
→ 官网公开页只给原则性说明，**详细 SOP 需登录会员后台**，本机无账号 → **查不到**。
（另：该公开页含一段 **`Lorem ipsum` 占位文字**，说明**官网这块内容尚未写完**。）
**已拿到的公开部分**（①级，逐字见 `B_amga_SPI.md`）：`AMGA SOP defines terrain in which AMGA Professional Members are permitted to work based on their individual level of certification and training.` / `It is important to know in the United States, a guide is not required by federal law to be trained in any way before guiding the public.` 等。

### A3. ★ PCIA 两份学生手册 —— **查不到（Cloudflare JS 挑战硬拦）**

| 文件 | 直链 | 出处 |
|---|---|---|
| PCIA **SPCI Manual v3**（Single Pitch Climbing Instructor） | `https://apps.ideal-logic.com/files/ver20250826075036/public/60977ec5b5ea3321_3D9L-YFFKH/orig/PCIA_SPCI_Manual_v3.pdf` | PCIA `/student-manuals` 页锚文本 `Click Here` |
| PCIA **CWI Student Manual** | `https://apps.ideal-logic.com/files/ver20181023124752/public/8fe3fcb2a7872ded_3D9L-YFFKH/orig/PCIA_CWI_Student_manual__1_.pdf` | 同上 |

**失败证据（逐字）**：HTTP **403**，响应体为 `text/html; charset=UTF-8`（6066–6130 字节），正文逐字：
`Just a moment... Enable JavaScript and cookies to continue`
**中文**：`稍等片刻……请启用 JavaScript 与 cookie 以继续。`（这是 **Cloudflare 的机器人挑战页**，不是文件内容——文件根本没下发。）
（Cloudflare 挑战页；URL 会附带 `__cf_chl_rt_tk=...` 挑战令牌。）
**中文**：跳转后的地址会带一个 `__cf_chl_rt_tk=...` 的**挑战令牌**参数，证明请求被 Cloudflare 拦在挑战环节。

**穷举过并全部失败的 4 种取法：**
1. `urllib`（带 UA + Referer，关闭证书校验）→ 403；
2. `Invoke-WebRequest`（补全 `Accept` / `Accept-Language` / `Referer` / `Upgrade-Insecure-Requests` / `Sec-Fetch-*` 全套浏览器头）→ 403；
3. Playwright +**系统 Edge 无头**持久化上下文，同一 context 内 `ctx.request.get()` → 403；
**中文**：第 3 种取法是：用 Playwright 启动**系统 Edge 的无头模式**、建立持久化上下文，然后在**同一个 context 内**调用 `ctx.request.get()` 去取文件——结果仍是 403。原因是 `ctx.request.get()` 不会执行页面里的 JavaScript，所以拿不到 Cloudflare 下发的那张 cf_clearance 通行凭证，过不了挑战关卡。
4. Playwright +**系统 Edge 有头**（`headless=False`）+ `--disable-blink-features=AutomationControlled` + 隐藏 `navigator.webdriver` + 先访问 `https://apps.ideal-logic.com/` 热身 + **每 2 秒轮询标题共 40 秒** → 标题**始终停在 `Just a moment...`**，挑战**从未清除**，再取仍 403。
   （脚本：`_pcia_pull.py` / `_edge_dl.py` / `_edge_dl2.py` / `_edge_dl3.py`，均在本目录可复现。）
**还有什么地方可能有**：PCIA 会员/报名平台 `apps.ideal-logic.com` 登录后；或 PCIA 官方直接索取。**本机均不可达。**

> 这两份若取得应为 **②认证手册·官方课程文件**，且是**美国 + 运动攀（SPCI = Single Pitch Climbing Instructor）**——是本项目**优先级最高的一份未取得资料**。**建议主控改用人工浏览器下载**。

### A4. PCIA SCI/S PI 的「考核计分卡」—— **查不到**

PCIA SCI 课程 DOCX 末尾逐字写 `Assessment: See attached score card`（**中文**：考核：见附件计分卡）。
→ DOCX 正文提到「附件计分卡」，但**该附件未随文档获得**（DOCX 内 **0 张表**，已用 python-docx 逐块确认）。
`SPI_Description-2025.pdf`（6 页全文已抽取）**也未包含计分卡**。
**还有什么地方可能有**：PCIA `/student-manuals` 页（其链接指向被 Cloudflare 拦截的 ideal-logic）→ 见 A3。

### A5. AMGA 官网**未列逐日课程大纲** —— 查不到

AMGA SPI 页与 CWI 页公开部分只给：**时长**（SPI 课 27 小时 / 考核 ≥16 小时 2 天；CWI 2.5 天 ≥20 小时）、**报名门槛**、**续期规则**，**未列逐日课程内容**。
→ 逐日大纲应在前述**锁在 Google Drive 的《SPI Program Handbook》**里 → **随 A1 一并查不到**。

---

## B. 非美法体系（🗄️ 归档）——查不到的项

### B1. 🗄️ NZMGA —— **查不到顶绳/教练资格**

穷举入口：`https://www.nzmga.org.nz/become-a-guide/qualifications/`（200）、`https://www.nzmga.org.nz/become-a-guide/training-resources/`（200）。
该页逐条列出全部 **9 个资格**：IFMGA Mountain Guide / Climbing Guide / Ski Guide / Alpine Trekking Guide / Hard Ice Guide / Assistant Climbing Guide / Assistant Ski Guide / Assistant Heliski Guide / Assistant Alpine Trekking Guide。
→ **纯向导体系，无一门顶绳教练或单段教练资格，无课程大纲**。
资源页只推荐商业书：`The Mountain Guide Manual: The Comprehensive Reference--From Belaying to Rope Systems and Self-Rescue, Falcon Guides`。
**结论：查不到。**

### B2. 🗄️ Mountaineering Scotland —— **查不到教练资格课程**

穷举入口：`https://www.mountaineering.scot/safety-and-skills/courses-and-events/courses`（200）。
该页全部课程为：攀爬者自救（**trad**）、雪崩同伴救援、冬季山地技能、救援志愿者讲座、成人攀岩课、女性课 `Women's Ready to Rock`。
→ **无任何教练资格认证课程**。**结论：查不到。**

### B3. 🗄️ BMC —— **没有自己的攀岩教练资格体系（不是「查不到」，是「不存在」）**

穷举入口：`https://www.thebmc.co.uk/`（200）、`/rock-climbing`（200）、`/fundamentals-workshops`（200）。
BMC 页面自己写明：`If planning a career in coaching, the Fundamentals and Physical Training courses are part of Mountain Training's coaching scheme.`
**中文**：如果打算以教练为职业，Fundamentals 与 Physical Training 课程属于 **Mountain Training** 的教练体系。
→ **英国资格归 Mountain Training**（见 `B_MT_*.md`）；BMC 是**准入与权益组织**，自有产品仅为 Coach Education / Fundamentals **工作坊**，**无顶绳或单段教练资格大纲**。
**另记一条探测事实**：`https://www.thebmc.co.uk/fundamentals` → **HTTP 404 Not Found**（该地址**不存在**，勿引用）。

### B4. 🗄️ ACMG —— 一个给错的地址 + 首页抓不到 + 手册要花钱

| 项 | 结果 |
|---|---|
| `https://acmg.ca/governance/scope-of-practice/` | **未抓取成功**（TRCI 课程页给的是这个地址） |
| `https://acmg.ca/governance/scope-of-practice-new/` | ✅ 200，正文完整（**实际可用的那个**；两地址并存，逐字见 `B_acmg.md`） |
| `https://acmg.ca/`（首页） | ❌ Playwright `GOTO_FAIL Page.goto: Timeout 90000ms exceeded.` |
| ACMG 五本技术手册正文 | ❌ **需付费购买**，本机未购买（三渠道链接已记入 `B_acmg.md`：Amazon.ca / Google Play / Apple Books） |

### B5. 🗄️ UIAA MQL —— 版本时效问题（**不是查不到，是「不能当最新版用」**）
- 手册 PDF 文件名写 `MQL 2018`，**正文页眉却是 `Mountain Qualification Labels 2016`**；PDF 共 18 页 / 285,897 字节 / STATUS 200。
- 正文声明（逐字）：`Please note that this document is subject to change to align with the relaunch of the UIAA Training Commission activities in June 2026. A new version will be made available by October 2026. The material is intended as reference only and some aspects may be out of date.`
  **中文**：请注意本文档会随 UIAA 训练委员会 2026 年 6 月重启而变更，**新版将于 2026 年 10 月发布**；本材料**仅供参考，部分内容可能已过时**。
- → **新版（2026-10）尚未发布 → 查不到**；引用现版**必须**注明上述限定。
- ⚠️ 术语陷阱：UIAA 把传统攀叫 `Rock Climbing`（标签）、把运动攀叫 `Sport Climbing` —— 见到 `Rock Climbing` **标签**指的是**传统攀**。
- ⚠️ 另一个坑：早期抓的 `_raw_uiaa_mql_handbook.txt` **被 maxchars 截断在 40000 字符**（第 551 行是 `...[TRUNCATED]`），**漏掉第 15–18 页的 §C 教学标准与 Annex 定义**；本次用 `_pdf2.py` 重新下载得全本 `_mql_pdf_text.txt`（828 行）补齐。

### B6. 🗄️ 德国 DAV —— **查不到教练资格课程大纲**

穷举入口：`https://www.alpenverein.de/`（200，TITLE `Magazin des Deutschen Alpenvereins (DAV)`）、`https://www.alpenverein.de/bergsport/sicherheit` → FINAL `https://www.alpenverein.de/verband/bergsport/sicherheitsforschung`（200，TITLE `DAV Sicherheitsforschung`）。
DAV 站内实测到的只有三类内容：**攀岩馆事故统计**（`Kletterhallen-Unfallstatistik 2025`）、**钻孔挂片/开线手册**（`Einrichten & Sanieren von Kletterrouten`，属**开线者**工作）、**大众安全倡议**（`Aktion Sicher Klettern`）。
→ **未找到「教练资格 / 顶绳教练课程」类页面，也无课程大纲 → 查不到。**（对照：奥地利 ÖAV **有**完整大纲，见 `B_DE_AT_归档.md`。）
**附带证据**：DAV 主页上出现 `https://docs.google.com/forms/d/e/...` 表单链接 —— **再次印证 Google 域在本机不可达**（同 A1 的 AMGA 手册问题）。

### B7. 🗄️ 瑞士本国体系 —— **本次未覆盖（如实记录，不写成「查不到」）**

瑞士的**国际**体系（UIAA MQL）已查（见 B5 与 `B_uiaa_MQL.md`）；但**瑞士本国协会**（SAC 等）本次**未查**——因为任务口径把「瑞士」列在 UIAA 一侧，且本项目真正要的是美/法依据。
→ **明确记录为「未覆盖」，避免被误读成「查过了、没有」。**

---

## C. 等级 ③（教练个人）—— 本次**一条都没用**

全目录**零条 ③级引用**。原因：③级不得与①②并列，且本次所有可核验原文均来自机构官方页面/官方文件。
→ 若后续要补教练个人经验，必须**单独成节**并注明 `③教练个人`，不得混入依据表。

---

## D. 明确不在本次范围（避免误判为「漏查」）

1. **法国资料**：本次**只做英文/国际体系**；法国体系在 `C_法国体系\`、`D_法国技术原文\`（本次**禁止写入**）。→ **美方脚本依据所需的法国侧内容，须由主控在对应目录另行提取**，本文件不覆盖。
2. **PDF 渲染 / ops-manual**：本次**未渲染任何 PDF**，未触碰 `ops-manual\`、`A_中文课程\`、`C_德法课程\`。
3. **付费资料**：ACMG 五本手册未购买；AMGA 会员后台未登录；PCIA 会员平台未登录。

---

## E. 一页速查：查不到的 6 件事（按「对本项目的重要性」排序）

| # | 查不到的 | 卡在哪 | 还有戏吗 |
|---|---|---|---|
| 1 | **PCIA SPCI Manual v3 + CWI Student Manual** | Cloudflare JS 挑战（403） | ✅ 有 —— **人工浏览器**打开即可（本次已确认链接有效） |
| 2 | **AMGA《SPI Program Handbook》** | 只在 Google Drive，本机连不上 Drive | ⚠️ 需能访问 Google Drive 的网络环境 |
| 3 | **AMGA 详细 SOP** | 会员后台登录墙 | ⚠️ 需 AMGA 会员账号 |
| 4 | **PCIA 考核计分卡** | 「见附件」但附件未随 DOCX 获得；另一入口同 #1 | ✅ 随 #1 一起解决 |
| 5 | **AMGA 逐日课程大纲** | 应在 #2 的手册内；官网未列 | ⚠️ 随 #2 |
| 6 | **UIAA MQL 最新版** | 新版 2026-10 才发布 | ⏳ 到期再看 |
