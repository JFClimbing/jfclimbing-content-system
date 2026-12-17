# 骄峰个人博客 · 部署与变现说明

## 一、这是什么

一个纯静态站点（无框架、无构建），直接丢到 **GitHub Pages** 就能跑：

```
blog/
├─ index.html      首页：个人品牌 + 内容矩阵 + 更新计划摘要 + 变现三档 + 联系
├─ plan.html       更新计划：时间线 + 类型筛选（顶绳/穷孩子/先锋/结组/线下）
├─ css/style.css   设计系统（暗色 + 黄色强调，和封面视觉一致）
├─ js/main.js      交互（菜单、滚动显现、筛选、当前页高亮）
└─ assets/         放图片：微信二维码 wx-qr.png、岩场照片等
```

## 二、本地预览

双击 `index.html` 即可；或在该目录起一个本地服务：

```powershell
cd D:\骄峰运营\blog
python -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080
```

## 三、部署到 GitHub Pages（5 分钟）

1. **建仓库**：GitHub → New repository → 名字必须是 `<你的用户名>.github.io`（例：`jiaofeng.github.io`）→ Public → Create
2. **上传文件**：把 `blog/` 里的**全部文件**（不是 blog 文件夹本身）上传到仓库根目录
   - 网页上传：Add file → Upload files → 拖进去 → Commit
   - 或者命令行：
     ```bash
     cd D:\骄峰运营\blog
     git init
     git add .
     git commit -m "init blog"
     git branch -M main
     git remote add origin https://github.com/<用户名>/<用户名>.github.io.git
     git push -u origin main
     ```
3. **开启 Pages**：仓库 Settings → Pages → Build and deployment → Source 选 `Deploy from a branch` → Branch 选 `main` + `/ (root)` → Save
4. 等 1–2 分钟，访问 `https://<用户名>.github.io`

### 想用自定义域名（可选）
买域名 → 在仓库根目录放 `CNAME` 文件（内容写域名，如 `blog.jiaofeng.com`）→ 域名商加 CNAME 记录指向 `<用户名>.github.io` → Settings → Pages 里填 Custom domain 并勾 Enforce HTTPS。

## 四、变现结构（页面里怎么放的）

三层，从「免费」到「高客单」，页面上的顺序就是转化顺序：

| 层 | 是什么 | 放哪 | 作用 |
|---|---|---|---|
| ① 引流 | 视频/图文（免费） | 首页「内容矩阵」+ 抖音/小红书入口 | 让人知道你会讲、讲得清 |
| ② 主力 | 顶绳体验 480 / 两天课 1,180 | 首页「体验与预约」中间那一档（高亮） | 现金流主力，2 人起、场次可控 |
| ③ 高客单 | 私教/陪爬 600 半天、装备代购 | 第三档 + 装备清单 | 提客单，服务少数人 |

**转化路径**（页面已按这个排）：
视频 → 首页 → 看到「三档」→ 点「预约体验课」→ 看到微信二维码/联系方式 → 加微信 → 成交。

### 二维码与联系方式（部署前必须补）
- 把微信二维码存成 `assets/wx-qr.png`，然后把首页 `.qr` 那块的中文替换成 `<img src="assets/wx-qr.png" alt="微信二维码">`
- `#contact` 里的「微信（添加为图片/文字，部署前填）」换成你的微信号
- 合规：**攀岩属高风险运动，站内不写「教学/培训资质」类表述，统一用「体验 / 陪同 / 技术分享」**；公众号、抖音里不要放二维码（平台规则），本站是自己的站，可放。

## 五、以后怎么更新

- **更新计划**：直接改 `plan.html` 里的时间线条目（已完成加 `<span class="chip ok">已上线</span>`，把 `.tl` 的 `done` 类加上）
- **新增内容卡片**：改 `index.html` 的 `#content` 三张卡
- **改价格**：改 `index.html` `#monetize` 的 `.price` 文本
- 改完 `git add . && git commit -m "update" && git push`，Pages 自动生效

## 六、还能加什么（按优先级）

1. **预约表单**：GitHub Pages 没有后端，用 Formspree（免费 50 条/月）或 mailto: 链接即可
2. **内容自动同步**：把抖音/小红书的作品列表抓下来生成静态 JSON（已有 `tools/dy_review_windows.py`、`tools/xhs_login.py` 打底）
3. **SEO**：补 `sitemap.xml`、每页 og:image、结构化数据（Person + Course）
4. **数据看板**：把 `data/douyin/*.json` 生成一个静态的增速页（不公开敏感数据的话可跳过）
5. **多语言/暗色切换**：现在默认暗色，若要浅色可加 CSS 变量切换

## 七、坑

- 仓库名必须是 `<用户名>.github.io`，否则访问路径会多一级
- 文件名大小写敏感（Linux 服务器），统一用小写
- 图片别直接传 4K 原图，压到 300–500KB 一张，否则首屏慢
- 部署后改了没生效：等 1–2 分钟或 Ctrl+F5 强刷
