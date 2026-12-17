# DSH 技能部署与本次变更记录

> 记录时间：2026-10-11 ｜ 执行环境：DeepSeek Harness（Windows 桌面）
> 项目本体：`C:\Users\JF\Desktop\jfclimbing-content-system`（由 GitHub `main` zipball 解压而来，**无 `.git`**）

---

## 一、技能部署结果

三个技能已挂到 DSH 的扫描根，**用 junction 指向本仓库真源**，所以以后直接改仓库 `skills/` 下的文件即刻生效，不存在「副本不同步」问题。

| 扫描根 | rank | 生效范围 |
|---|---|---|
| `C:\Users\JF\Desktop\.dsh\skills\` | 100（project-dsh） | 仅当 cwd 为 `C:\Users\JF\Desktop` 时 |
| `C:\Users\JF\.dsh\skills\` | 400（user-dsh） | **任意 cwd** 都生效 |

两处各挂了：`cheat-on-content`、`image-compression`、`social-media-login`。

**同时启用了一个插件**：DSH 内置的 `include:skill-filesystem`（文件系统技能发现 provider）原本是 `disabled`，已改为启用（`applied`）。没有它，任何根目录下的技能都不会被发现。plugin 变更对该 profile 的全部会话生效。

### 技能发现规则（查自 asar 内 `@deepseek-ai/dsh-skill-filesystem`）

- 固定 **5 个根目录** + **只扫一层**，**不会**扫描任意项目里的 `skills/` 子目录。
- 只认 `<root>/<name>/SKILL.md` 或 `<root>/<name>.md` 两种形态；嵌套的 `**/SKILL.md` 故意不发现。
- frontmatter 必需：首行恰为 `---`，含非空 `name`（kebab-case）与非空 `description`，否则**静默丢弃**（host 日志里只有一条 `skill file … ignored:`）。
- `watch: true`，**加/删/改技能不需要重启**，下一步模型就能看到。
- `projectRoot` = 最近的含 `.git` 的祖先，找不到就用 cwd。本仓库无 `.git`，所以落在 `C:\Users\JF\Desktop\.dsh\skills`。

### 关于 `cheat-on-content` 的 15 个子技能

`skills/cheat-on-content/skills/` 下的 `cheat-score`、`cheat-predict` … **不会**各自成为目录项（一层规则）。但顶层 `SKILL.md` 正文本身就是这么设计的——它写着「按路由表**直接读取并执行** `skills/cheat-*/SKILL.md`」，所以只需 `cheat-on-content` 这一个目录项就够。

⚠️ 该正文本是为 Minis 环境写的，里面写死了 `/var/minis/skills/…` 之类路径。不影响被发现，但如果要在本机跑，读子技能时请以本仓库实际路径为准。

---

## 二、本次对仓库的变更（5 个文件）

### 1. `workspace/predictions/2026-09-22_第09集_攀岩鞋.md`
**只追加，未改动任何预测内容**（盲预测不可变原则）。
在 `## 复盘区（发布后填写）` 下补入完整复盘：实绩 vs 预测表、预注册判据裁决（4 条中 2 条）、H-鞋-01 强验证（3.88×）、偏差根因分析、对 rubric / 流程的修正建议。

### 2. `workspace/predictions/2026-09-22_第09集_攀岩鞋_BLIND.md`（新建）
Channel B 隔离盲评。子 agent **只读** `scripts/第09集_攀岩鞋.md` + `workspace/rubric_notes.md`，未接触任何实绩数据。结果 composite = **7.1**，与 Channel A 自评 8.6 分歧 −1.5，分歧点全部集中在 NA / SR 两维。

### 3. `data/prediction_registry.json`
- `ep09`：`match` 由 `攀岩鞋保姆级` 改为 `攀岩鞋保姆`（**原 match 与实际标题不匹配，导致自动对答案长期失配、实绩早已抓到却停在 pending**）；`status` 由 `pending` 改为 `done`；补入实绩与裁决。
- `ep04`：`match` 由 `快挂` 改为 `柱门还是钢丝门`（原值太宽，会同时命中扁带那条作品，取第一条会**对错集的数据**）；补入 T+17d 终值。

### 4. `tools/dy_review.py` 与 `tools/dy_review_windows.py`
同源的三处缺陷，两个文件都已修：

- **`num()` 万位换算错误**：原实现是 `str(v).replace("万", "0000")`，`'3.3万'` 会变成 `'3.30000'` → 解析成 **3.3**，整整小 10000 倍。这会让偏差%、区间判定、汇总中位数**全部失真**。现改为后缀乘数解析，支持 `亿/万/w/k`。
- **match 多命中取首条**：改为收集全部命中，>1 条时打印告警并把 `match` 建议写清楚，再取标题最短的（最精确）那条。
- **`hit["raw"]` 直读**：改为优先取已解析的 `hit["num"]`，`raw` 只兜底，从根上绕开万位问题。
- 附带：`dy_review_windows.py` 的 `REG` 原本指向不存在的 `workspace/data/prediction_registry.json`（仓库里根本没有 `workspace/data/`），已改为真实的 `data/prediction_registry.json`；抓取快照路径改用 `data/douyin/`；登记表缺失时不再静默返回，而是打印提示。

**验证**：两个文件 `py_compile` 通过；`num()` 11 个用例全过（含 `'3.3万'→33000`、`'1.2w'→12000`、`'2.5k'→2500`、`'-'→None`）；用真实快照 `dy_works_2026-10-09.json` 对 11 条 registry 条目跑匹配，**全部恰好命中 1 条**；ep09 对答案复现出 `预测 6200 / 实测 33000 / 偏差 +432.3% / ❌ 出区间`，与复盘一致。

---

## 三、已知遗留

1. `dy_review_windows.py` 抓取依赖 `playwright` + Edge 扫码登录，本机未安装 playwright，**本次只做了离线逻辑验证，未跑真实抓取**。
2. registry 的 `match` 是脆耦合（靠标题子串配对），建议今后新增条目时保证片段足够长且唯一。
3. `scripts/第09集_攀岩鞋.md`（v3 稿）与平台最终发布版存在措辞差异（标题、以及反常识点是「不能买大的 / 宁紧勿松」还是「越穿越合脚（买紧一点）」），复盘里已计入可归因性折扣。
