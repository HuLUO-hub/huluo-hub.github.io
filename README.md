# Hu Luo 个人学术主页

适用于 `huluo-hub.github.io` 的单页学术 CV 网站。保留暖白与深绿配色，保留桌面版式，并支持手机和平板自适应，无菜单栏和 CV 下载入口。排列顺序：个人介绍（融合研究兴趣）→ News（新闻）→ 教育、任职与工作经历 → 论文与稿件 → 专利 → 奖励。个人简介、学位／职位、新闻与奖励保留中英文；论文条目全英文，专利题名中英并列，合作单位英文名后附括号内中文名称，状态与转化标签用英文；五个机构均保留标志，具体素材出处见来源说明。

教育与经历区上方为横向 Employment，突出北京大学当前博士后任职，展示学校、职位、学院和起始月份；下方为 Education 与 Experience 左右两栏，显示机构、学位／职位及精确到月份的时间。此区域不再显示 Details 展开入口或长篇说明。复旦使用蓝色矢量校徽，西交使用红色透明底校徽，具体素材来源见 `ASSET_SOURCES.md`。

## 先预览

直接用浏览器打开 `site/index.html`。全部内容和图片均使用本地文件，无需安装依赖。点击 WeChat 展示微信号；论文按配置先显示 5 条，点击 More 展开全部；专利也先显示 5 条，点击 More patents 展开其余条目；已转化专利优先排列，所有专利连续编号、不设分类标题。旧版分页面地址会自动跳转到主页相应位置。

如需本地服务器，可在本文件所在目录运行：

```powershell
python -m http.server 8000 --directory site
```

然后访问 `http://localhost:8000`。

## 发布到 GitHub Pages

目标地址为 `https://huluo-hub.github.io/`，对应用户确认的新 GitHub 账号 `HuLUO-hub`。个人主页链接已同步更新为 `https://github.com/HuLUO-hub`。本地配置已完成，仍需按以下步骤在 GitHub 上创建仓库并发布。

### 推荐：上传完整项目并自动构建

1. 登录 GitHub 账号 `HuLUO-hub`，在该账号下创建公开仓库 `huluo-hub.github.io`。如果该仓库已经存在，请先保留原有内容，按需合并。
2. 将本目录的内容放到仓库根目录，保留 `.github/workflows/pages.yml`、`build.py`、`content.json` 和 `site/` 的结构。不要把整个项目再嵌套到一层文件夹，也不要只上传 ZIP 文件。
3. 在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。
4. 将文件提交至 `main` 分支。若首次上传早于 Pages 设置完成，在 **Actions → Build and deploy academic website** 中点击 **Run workflow**。
5. 等部署任务成功后，访问 `https://huluo-hub.github.io/`。首次发布可能需要等待几分钟。

如果通过网页上传文件时没有上传隐藏的 `.github` 文件夹，可在 GitHub 的 **Add file → Create new file** 中创建 `.github/workflows/pages.yml`，粘贴本地同名文件内容。

### 简易方案：只上传已生成的网页

如果暂时不想使用自动构建，将 `site/` **里面**的所有文件和 `assets/` 文件夹直接上传到仓库根目录，然后在 **Settings → Pages** 中选择 **Deploy from a branch → main → /(root)**。

采用这一方案时，不需要上传 `build.py`、`content.json` 或工作流文件。以后修改资料后，需要重新生成并上传网页。

## 后续维护

- `content.json`：个人介绍、新闻、教育、任职、经历、论文、专利、奖励和外部链接。
- `site/assets/portrait.jpg`：照片；替换时建议保持 4:5 比例。
- `site/assets/style.css`：配色、字体、桌面布局及手机／平板媒体查询。
- `build.py`：页面结构与构建入口。
- `site/assets/logos/`：学校、公司和民非机构官方标志；来源见 `ASSET_SOURCES.md`。
- `site/assets/research/`：三篇一作期刊论文的原创研究示意图；已明确标注 Research schematic，并非论文实验原图。

修改 `content.json` 后执行 `python build.py` 生成网页。自动构建方案会在每次提交后执行这一步。不要只修改自动生成的 HTML，否则下一次构建会覆盖修改。

新闻在 `news` 数组中，按数组顺序显示，每条包含中英文标题与简介、月份、配图和微信原文链接。`source_url` 是核实内容及配图的官方来源；图片存放在 `site/assets/news/`，来源见 `NEWS_SOURCES.md`。更新新闻后运行 `python build.py`。

个人介绍在 `intro_paragraphs` 中，每个字符串是一段，可以直接换成自己的英文介绍。`wechat` 是点击展开的微信号。

论文记录的 `status` 可使用 `Published`、`Accepted`、`Major revision`、`Under review` 或 `Submitted`。提前在线发表的论文在 `display_venue` 标注 `Early Access` 和日期，正式编入卷期后更新卷、期、页码和出版年。`publication_order` 中每个 ID 应出现一次。设置 `"hidden": true` 会将稿件从主页隐藏，仍保留在公开仓库的源数据中。删除该字段即可恢复展示。主页先展示前 5 条可见记录。

`authors` 按正式出版顺序填写全部英文姓名，用逗号分隔。`display_venue`、`summary`、`expertise` 分别控制出版信息、简介和研究关键词。设置 `selected` 为 `true` 时，页面显示 `image` 指定的插图和 `image_alt` 指定的替代文字。`doi` 只填写 DOI 本身，标题和 Paper 按钮优先使用 DOI，缺少 DOI 时使用 `url`。`project_url` 控制独立的 Project 链接。

替换图片时可使用 SVG、PNG 或 JPG。若换成论文原图，请同步将 `build.py` 中的图注 Research schematic 改为准确的图片说明，并更新素材来源。

专利 `status` 使用 `Published`、`Granted` 或 `Filed`。中文申请公开和授权分开显示。专利区使用连续编号列表，默认显示前 5 条，其余通过 More patents 展开；不设分类标题或长篇简介；标题、发明人、编号、状态和合作单位保留。`partnerships` 中含 `commercialized` 的条目优先排列，其余随后，内部均沿用数据中的顺序，每条专利只展示一次；`collaboration` 不视为已转化。合作单位以 `Commercialized · English name (中文全称)` 或 `Collaboration · English name (中文全称)` 显示，使用 `patent_organizations` 中的 `name` 和 `name_zh`，不展示公司图标。

## 内容来源与待补充项

根据用户提供的英文 CV 整理，共包含 18 条论文或稿件、17 条专利或申请、8 条奖励。原始 Word 没有放入网站或此项目。微信号按用户明确提供的信息设置为 18995477896。

- 照片直接提取自提供的 CV。
- 2026 年 12 月按用户更新，将复旦教育经历结束时间设为 2026.12，并将当前任职及页首身份更新为北京大学博士后研究员；按最新修正，博士后开始月份为 2027.01。教育和工作日期以用户提供的信息为准。
- 论文署名和出版信息以正式论文集、期刊或 DOI 登记为准。尚无正式出版记录的稿件沿用作者提供的投稿状态。
- 专利状态照录 CV，没有独立核验法律状态。英文专利标题来自 CV。
- Google Scholar 页面访问返回 429 限流，无法读取，故没有加入引用次数、h-index 或额外论文。已保留用户提供的 Scholar 链接。
- 2026 年 12 月 24 日核对了 13 条 DOI。JBHI 已在线发表，仍待编入卷期。ECCV 和 ICRA 的论文链接已指向 Springer 和 IEEE。
- Pattern Recognition 的 DOI 包含 2025，卷期年份为 2026。APCMBE 于 2023 年举办，Springer 论文集于 2024 年出版。Seeing Touch from Motion 的署名顺序采用 Springer 正式版。
- IEEE Transactions on Medical Robotics and Bionics 的踝足假肢论文刊于第 8 卷第 3 期，第 1311–1322 页。
- 三篇期刊代表作介绍依据公开摘要或作者稿；在审论文和多数专利的介绍仅概述 CV 标题中的研究范围，没有添加未提供的性能结论或权利要求。详细来源及边界见 `CONTENT_SOURCES.md`。
- 期刊分配正式卷期后，按 `content.json` 中的 `metadata_verification` 核实出版信息，同步更新引用和网页显示。

## 验证范围

新版检查内容数量、原文链接、机构标志、单页顺序、本地资源引用、微信号和 More 的展开与收起。论文折叠区使用原生 HTML，可用键盘操作，也不依赖 JavaScript；专利默认显示前 5 条，展开后续接编号 06。奖励不足 10 条时全部显示，新增超过 10 条后同样出现 More。

GitHub Pages 工作流已配置，但尚未在远程仓库运行。网站没有部署完成的声明；正式发布后需要检查一次线上页面和 HTTPS。

官方发布说明：https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages



## 双语内容与排版维护（2026.12）

- `intro_paragraphs` / `intro_paragraphs_zh`：英文简介与对应中文，按段配对显示。
- 教育与经历的 `role_zh`：中文学位或职位；日期统一精确到月份，`Present` 显示为 `Present 至今`。
- 论文区标题为 Publications，先展示原来的 5 条代表作，展开入口保留“更多论文与稿件”。论文条目的题名、作者标记、状态、介绍、关键词、图注与链接全部使用英文，不渲染中文翻译。
- 专利 `title_zh` 与英文题名并列；合作单位英文名后附括号内中文名称；状态、转化／合作标签和申请号说明全部用英文。Published、Granted、Filed、Commercialized 与 Collaboration 分别保留原有含义。
- 数据中既有的论文中文字段和状态译文字典作为历史编辑资料保留，当前页面不渲染这些译文。
- `awards_zh` 以原英文奖励条目为键，保存中文译文，不改变原奖励记录及排序。
- 中文题名和奖励译文基于本网站已有英文记录整理，供双语阅读；不作为官方中文名称或新的书目／专利状态核验。作者、编号、原文链接、年份及成果顺序保持原记录。
- Employment 保持置顶横排，Education 与 Experience 保持下方双栏；经历区没有 Details。组织标识为靠左叠放的半透明底图，高度 36px、宽度按比例；学校校徽为 36 × 36px。


## 已选版面：B 柔色分区

论文采用浅绿、专利采用蓝灰、奖励采用砂金的栏目标题区，配合细边框与留白。News、Publications、Patents、Awards 的标题均不显示章节序号；专利和奖励条目内部的编号继续保留。内容、栏目顺序、展开功能与机构 Logo 尺寸保持既定设置。

News 使用 34px 高的正红色燕尾条带（#e53935），仅显示 News。条带右端与第一条新闻英文标题末尾对齐；`assets/news-ribbon.js` 在字体加载及尺寸变化后更新长度。禁用脚本时使用 785px 的默认长度。


## 成果栏目标题与折叠展示

Publications、Patents、Awards 仅显示英文栏目名，不显示副标题、中文栏目名、栏目说明或总数量；展开入口同样不显示数量。论文与专利默认各显示 5 条，点击后显示全部，再次点击收起。专利保持已转化条目优先的顺序，折叠前后连续编号。条目中的既定中英文信息继续保留。

专利展开入口为 `More patents · 更多专利`，与论文展开入口保持双语样式一致。


## 手机与平板布局（2026.12.10）

- 1200px 及以上保持现有桌面版式；700–1199px 采用流动宽度，避免横向滚动。
- 700px 及以下，姓名与照片并排，简介通栏；教育与经历依次纵向排列。新闻和有图论文将配图作为文字背后的半透明底图，不再占用独立图片行。
- 论文、专利、奖励的字号和行距针对手机调整，保留双语层级、合作单位与连续编号。桌面图片与图注维持原样，手机图片作装饰底图、隐藏独立图注，原文入口仍通过标题及按钮访问。主要操作和展开控件留出至少 44px 的点击高度。
- 微信二维码弹层在手机内容区域内显示；原有 More 展开功能仍使用原生 details，禁用 JavaScript 时也可使用。
- 不限制用户缩放；桌面 News 条带继续与标题末尾对齐，手机上与内容列等宽。
- 保留 site/ 根目录内的微信网站归属验证文件，构建与发布均不得删除。


## 极简页眉页脚与手机底图（2026.12.10）

- 所有屏幕均移除顶部 HU LUO / ACADEMIC PROFILE 细栏，主体姓名和联系方式保留。
- 页脚仅显示 `Updated December 2026` 这样的英文月份与年份，不再显示姓名、版权前缀、中文“更新”或邮箱。
- `build.py` 在每次构建发布时按 Asia/Shanghai 时区自动生成更新时间；无需手动维护 `content.json` 的历史 `updated` 字段，访问页面本身不会改变日期。
- 手机采用用户选定的 B 档：News、Publications 配图和 Experience 的 NeoteAI／医工学人 Logo 均为 30% 不透明度，统一由 `--mobile-art-opacity` 控制，放在对应条目文字后方；底图不接收点击、不进入键盘焦点或读屏，原图链接仅在桌面显示。
- 论文标题、作者、状态、简介以及新闻文字均完整保留；手机叠图区域适当加深正文颜色以保证可读性。

- 电脑与平板端 Experience 的 NeoteAI／医工学人底图 Logo 也统一为 30% 不透明度，与手机 B 档一致；大小和位置不变。


## Cloudflare Web Analytics（2026.12.12）

- `content.json` 的 `analytics.cloudflare_token` 保存用户提供的公开站点统计标识。构建时在主页 `</body>` 前生成一份 Cloudflare 官方统计脚本；置空该字段即可停用。
- 使用用户提供的 `type="module"` 及 `https://static.cloudflareinsights.com/beacon.min.js`，不改变页面内容或版式。旧版地址跳转至主页后再统计，避免重复嵌入。
- 统计在 Cloudflare 后台的 Web Analytics → huluo-hub.github.io 中查看；从接入后开始积累，不能补算历史访问量。
- 本地设计预览副本去掉统计脚本，避免预览操作进入正式统计。
- 官方接入说明：https://developers.cloudflare.com/web-analytics/get-started/
