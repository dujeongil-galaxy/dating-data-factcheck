# 踩过的坑 · 婚恋数据核查台

> 按时间倒序。每条写清「现象 → 根因 → 怎么修 → 哪条断言防复发」。
> 2026-11-16 一批来自四语构建（`ff1457f`）。

## 第 8 章 · 永久关弹窗：硬开关要写在 init 体内，校验器要能抓「开关被改回」（2026-12-07）

**现象**：站长要求取消弹窗「以后都不弹了」。最直觉的改法是删 `<script>` 标签或删 `open()`，但本仓库有 `check_promo_modal.py` 钉死 5 秒锁定 / 仅 × 可关 / 推广句 / `?v=5` 挂载，删任何一段都会让 CI 红，而且失去回退能力。

**根因**：「永久关闭」和「删掉功能」不是一回事。弹窗过去 5 秒锁定 / 关闭锁 / 无障碍焦点等逻辑是多年踩坑攒出来的；删掉容易，恢复时要重写一遍。

**怎么修**：在 `init()` 顶部加 `var POPUP_DISABLED = true;` + `if (POPUP_DISABLED) return;`，让 `open()` 永不被调用；源码其余部分原样保留。校验器新增两条断言：① 开关常量存在且为 `true`；② return 必须真的落在 `init()` 的函数体内（用正则切出函数体再查，不能只查全文——否则写在注释里也绿）。故障注入加两组：开关改 `false`、删掉 return，两组都必须判红。

**判据**：① 关「自动行为」优先用硬开关而非删代码，保留回退能力；② 校验器要区分「开关写在别处」与「开关真的生效」，函数体切片是关键；③ 重新措辞 README 时用「覆盖说明」置顶、旧规格段保留为历史，既能让当前口径一眼可见，又不破坏 i18n 四语同步校验。

## 第 7 章 · 长译文把固定高度 header 撑成两行、向上溢出压住站名（2026-11-16 97cb6ad）

**现象**：英文页 `/en/` 桌面顶部导航折成两行，第二项 `Owner's Picks` 掉下去压住左侧站名；中文/日文/韩文都正常。站长原话：「en 这个版本顶部导航栏已经溢出了，但中、日、韩版本则不会」。

**根因**：四语共用 `.wrap{max-width:940px;padding:0 22px}`（内容区 896px），但三块内容自然宽度差异很大——中文 714 / 日文 870 / 韩文 826 / **英文 959px**。英文站名和五项导航都比中文长（287 vs 214、557 vs 436），超容器 63px。`index/anti-scam/rules` 三页 header 写死 `height:60px` 且无 `flex-wrap`，超出的部分被 flex 挤成两行、第一行 `top=-12px` 向上溢出。`expectations/picks` 两页恰好原本就是 `min-height:60px;flex-wrap:wrap`，所以同宽英文也不溢出——这个页面间的不一致是排查关键线索。

**怎么修**：不要只给三页各打补丁（会和另外两页的 CSS 越差越远）。在生成器 CSS 常量里加**语言选择器 + 宽度断点**的规则（`html[lang="en"]` + `@media (min-width:761px)`）：收紧导航 padding / gap、放宽 header 容器到 970px，把 959px 压到 907px < 926px；再加 `height:auto;min-height:60px;flex-wrap:wrap` 兜底，将来再长也只会换行增高、不会 `top` 为负压字。一处改动 `--inject` 回流六源页、重建 18 页，其它三语零影响。

**哪条断言防复发**：`i18n_verify.py` 六源页加「必须保留英文 header 防溢出规则」，故障注入 25→26 组（新增「padding 改回 13px」），每组必须命中自己那条断言。CDP 探针按四语 × 六页 × 16 档宽度扫 `rows` / `liTops` / `overlapTitle`，比只看单张截图更能抓到「某语言某宽度才坏」。

**通用判据**：多语言共用一套 CSS 时，**最长那门语言的文案宽度就是布局的真实上限**。别用中文验收通过就宣布完成：必须先量各语言 brand + nav + 控件的自然宽度，按最大值设计容器；或给长文案语言单独设选择器收紧。header 这类固定高度容器一律配 `min-height + flex-wrap` 兜底，宁可增高也别让内容 `top` 为负溢出压字。

## 第 6 章 · 故障注入的假阳性：改到别的标签去了

**现象**：`SELF-TEST` 明明 15/15 全绿，但定向复核时发现「og:url 指回中文页」这组故障只产生一条「与字典/中文源页不同步」，`og:url` 那条断言根本没被触发。

**根因**：故障用裸 URL 串 `https://…/ja/picks.html` 做 `str.replace(..., 1)`，而这个 URL 在页面里**最先出现在 hreflang 行**，不是 og:url。改的是 hreflang，校验器又没查生成页的 hreflang，于是只有「重建不同步」这个兜底捞住了它。同理「canonical 指向中文页」也改到了 hreflang。只要校验器有逐字节重建比对，任何改动都会被判红，**光看「有报错」等于没验证断言**。

**怎么修**：故障串一律换成完整标签（`<meta property="og:url" content="…">` / `<link rel="canonical" href="…">`），并把 `FAULTS` 从二元组升级成三元组 `(名称, 注入函数, 必须命中的报错子串)`；`main()` 只在 `want in 报错` 时才计数，否则打印 `self-test missed (want …)`。另把「译文页塞回中文原文」的故障从 4 字短词换成字典里的完整中文标题，否则 `visible_text_nodes()` 的 `len(node) >= 8 and node in d` 不会命中。

**防复发**：`i18n_verify.py` 的 `SELF-TEST 25/25 injected faults rejected by their own assertion`；新增断言必须自带能命中自己的故障。

## 第 5 章 · `--inject` 不幂等：每跑一次多叠 4 个空格

**现象**：连跑三次 `python scripts/i18n_build.py --inject`，每次都打印 `inject  index.html`，文件哈希每次都变，`diff` 只显示 `<details class="lang-switch">` 前面多了 4 个空格。

**根因**：`menu_html()` 返回的首行自带 4 个空格缩进，而 `MENU_RE.sub()` 只从 `<details` 开始替换，源页原有的缩进留在原地 → 每替换一次叠一层。

**怎么修**：模板首行改为不带缩进，由首次插入点显式补 `    `；`inject_sources()` 替换既有菜单后用正则把首行缩进归一为 4。同时把 CSS 升级逻辑抽成纯函数 `upgrade_css(src)`，支持把旧版（无结束标记的）CSS 块整块换成当前常量。

**防复发**：`i18n_verify.py::inject_checks()` 断言 `upgrade_css(upgrade_css(src)) == upgrade_css(src)` 且 `upgrade_css(src) == src`（源页不能留有未落地改动），并注入一组「手改 `.lang-list{min-width:92px}`」的故障确认能判红 → `INJECT OK · 6 sources idempotent · 1 injected fault rejected`。

## 第 4 章 · 源页没有 canonical，生成器只替换不补

**现象**：`VERIFY FAILED (3)`，全是 `en/404.html`、`ja/404.html`、`ko/404.html` 的 canonical 错误。

**根因**：根目录 `404.html` 原本既没有 `<link rel="canonical">` 也没有 `og:url` / `og:locale`；`build_page()` 用 `re.sub()` 只替换已存在的标签，没有就什么都不做；而校验器要求每张生成页都有本地化 canonical。给校验器开绿灯是错的——译文页本来就该自带 SEO 元数据。

**怎么修**：新增 `upsert_meta(out, pattern, tag)`，命中就替换、没命中就在 `</head>` 前插入。18 张生成页因此全部有本地化 canonical / og:url / og:locale；中文源页保持原样不动。

**防复发**：`i18n_verify.py` 对三张元数据全部做无条件断言；`generator_checks()` 用没有 canonical 的 404 源页重建三语，验证 9 个标签自动补齐，并注入「源页连 `</head>` 都没有」的故障确认生成器会判错而不是静默吐无元数据页面 → `GENERATOR OK`。

## 第 3 章 · 320px 下新按钮挤坏原有「菜单」按钮

**现象**：真渲染截图里，站点原有的「菜单」按钮被挤成上下两行的「菜 / 单」，胶囊变形为竖椭圆。

**根因**：header 的 `.wrap` 是 `display:flex; justify-content:space-between`，新增的语言按钮是第三个 flex 子项；`.navbtn` 没有 `flex:none` 也没有 `white-space:nowrap`，空间不够时文字先换行。

**怎么修**：注入 CSS 的 ≤640px 块里给 `.site-head .navwrap` / `.site-head .navbtn` 都设 `flex:none`，`.navbtn` 加 `white-space:nowrap` 并收紧 padding，语言按钮 summary 收紧 padding；`.site-head .brand` 才允许收缩。

**防复发**：`i18n_verify.py` 断言三处规则原文存在，并配「撤掉按钮防挤压规则」「撤掉导航容器防收缩规则」两组故障；真渲染 320px 截图肉眼验收。

## 第 2 章 · 404 页浮层下拉压住大号 404

**现象**：404 页菜单插在居中卡片 `.box` 内，展开的浮层遮住「404」最后一位；改成 `position:fixed` 挪到右上角后，320×640 下仍压住数字顶部。

**根因**：404 页 body 用 flex 垂直居中，卡片落在视口中段；任何绝对 / 固定定位的浮层都会向下伸进数字区域。站长对「遮挡文字」零容忍，不能拿「下拉菜单本来就是浮层」当借口。

**怎么修**：404 页专用规则 `.box > .lang-switch .lang-list{position:static;…}`——展开时占文档流、把 404 数字往下顶，任何宽度都不做浮层。桌面与手机实测 `overlaps404Number:false`。

**防复发**：`i18n_verify.py` 断言 `position:static` 原文存在，并配「改回浮层遮挡」故障；CDP 探针计算下拉与 `.n` 的矩形相交，13 个场景全部为 false。

## 第 1 章 · `check_site.py` 只扫根目录，生成页没人管

**现象**：根目录 6 页 `check_site.py --no-remote` 全绿，但 `en/ja/ko/` 18 页完全没被检查。

**根因**：`main()` 里 `pages = args or sorted(f for f in os.listdir(root) if f.endswith(".html"))`，只列根目录。直接把子目录页塞给它也不行：它的「导航 / 页脚跨页一致性」比的是中文链接集合，译文页一进来就会互不一致而误判红。

**怎么修**：不改动既有检查器，另写 `scripts/i18n_verify.py` 专管生成页；CI 里与 `check_site.py` 并列挂一步，再加「重建零 diff」兜住手改译文页。

**防复发**：`.github/workflows/readme-check.yml` 的 push 路径包含 `en/**/*.html`、`ja/**/*.html`、`ko/**/*.html`、`scripts/i18n-data.tsv`、`scripts/i18n_build.py`、`scripts/i18n_verify.py`；`.gitattributes` 把换行锁 LF，防 Windows `core.autocrlf` 让 Ubuntu CI 整页假判红。

---

## 第 8 章 · 新增 `<section>` 忘写闭合标签，CI 隔一天才报

**现象**：GitHub 通知「站点检查」#30 / #31 失败，本地 `check_site.py` 报 `index.html` 标签不配对：`</body>` 行 611 栈顶还是 `section`，`<html>` / `<body>` / `<section>` 三处未闭合。

**根因**：`54ba698` 把友情链接区从横排改竖排，插入 `<section id="friend-links">` 包裹时没写 `</section>`，原来的 `</ul>` 直接跟 `</body>`。浏览器会容错自动闭合，肉眼看页面完全正常，只有结构检查器抓得到；en/ja/ko 生成页从源页复制同一缺陷。

**防复发**：新增包裹元素时成对写完开闭标签再填内容。CI 的 `check_site.py` 标签栈检查是唯一能抓这类问题的关卡，别因为「页面看着没问题」就跳过它；改中文源页后必须跑 `i18n_build.py` 重建生成页，否则四语不同步会在另一道门禁判红。故障注入已验证：删掉 `</section>` 后检查器判红，还原通过。

---

## 记账口径

- 改完代码 → 跑全部校验 → 写 `CHANGELOG.md`（带**真实提交哈希**）→ 新坑写本文件 → `README.md` 扩展约定写长期规则摘要、变更记录写逐批叙述。
- 时间一律用 `git log -1 --format="%h|%ad" --date=format:'%Y-%m-%d %H:%M'`（author date），不要用 `%cd`。
- 文档不许留「待回填」：先提交代码拿真实哈希，再写文档并提交。
- 新增断言必须注入故障验证：不仅要判红，还得是**那条断言自己**判红。

## 仓库改名后别处友链没同步，check_site 直接判 404（2026-12-04 · 提交 `81af3e6`）

**现象**：哈韩站改名 `why-i-like-korea` 后，本站中文源页友链区和推广弹窗仍写旧域名 `a-reason-for-korea/`，`check_site.py` 外链可达性检查抓到 HTTP 404 判红。

**根因**：改域名时只扫了改名仓自身，没扫外部引用方。改 Pages 后缀 = 改仓库名，旧路径不像仓库页会重定向，任何一处漏改就是死链。

**坑**：① `check_site.py` 连**注释里的 URL** 也当外链做可达性检查——注释里想留旧域名做留档，只能写裸 slug、不能带 `https://` 和完整路径，否则判红；② 中文源页改了必须重跑 `scripts/i18n_build.py`，否则 en/ja/ko 生成页还是旧链接，`i18n_verify.py` 判红；③ 推广弹窗 JS 改了必须 bump `?v`，否则浏览器缓存旧脚本；④ 检查器的故障注入目标串随 href 改变，要同步更新，否则注入找不到目标而静默失效。

**机器强制**：`check_promo_modal.py` 新增 `NOTE_LINK_OLD` 反向断言与「回潮到旧域名」注入，SELF-TEST 11→12；本次全部判红。

## 2026-12-06 · 提交 `922de56` · hreflang「只补缺失」导致语言目录改名后全站仍指旧路径

- **现象**：`git mv jp/ ja/`、构建器 `LANGS` 改成 `['en','ja','ko']` 并重建后，`i18n_verify.py` 全绿，但 18 张页的 `<link rel="alternate" hreflang="ja" href="…/jp/…">` 一条没变。
- **根因**：`inject_sources()` 用 `if 'rel="alternate" hreflang="zh"' not in src` 判断，只要已有 4 条就跳过；校验器只比对生成页与「源页重建」是否一致，源页旧块被原样复制，所以一致性校验反而替错误背书。
- **修法**：注入改为整块 `re.sub` 回流 `hreflang_for_page()`；校验器增加「源页 / 生成页不得含 `SITE + 'jp/'`」和「hreflang 块必须等于当前生成规则」两组断言，故障注入从 26 增到 27。
- **规则**：语言码 `jp` 是错的（ISO 639-1 日语是 `ja`），但 `jp-attacks` 是仓库名、`amazon.co.jp` / `itunes.apple.com/jp` 是国家域名，不在替换范围。
