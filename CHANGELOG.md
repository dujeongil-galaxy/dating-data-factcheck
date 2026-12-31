## 2027-01-01 · 7fe9375 · 首页新增背景音乐《Renegade》

- 按站长要求给首页加 BGM：新增 `assets/renegade-bgm.mp3`（THE SQUAD / IVE / PUBG《Renegade》）与 `assets/bgm.js` 单实例播放器（设计参照双休购首页 BGM：手机端左下角常驻悬浮按钮点一下开 / 关，桌面端不显示图标；期望状态存 `localStorage['dating-bgm']`，只有点按钮才写；pagehide 只暂停不改状态，pageshow / 标签页重新可见时恢复；被浏览器拦下自动播放时首个用户手势补播）。
- `index.html` 末尾挂 `<script defer src="./assets/bgm.js?v=1"></script>`，`python scripts/i18n_build.py` 重建 en/ja/ko：仅三张 index 生成页各多一行、脚本路径自动加 `../`；`bgm.js` 按 `location.pathname` 判定 `/en|ja|ko/` 取 `../assets/renegade-bgm.mp3`，语言标签按 `<html lang>` 取四语 aria-label。
- 校验：`i18n_verify.py`（604 条字典 · SELF-TEST 27/27）、`i18n_build.py` 重建零 diff、`check_readme.py`、`check_site.py`、`check_promo_modal.py`、`check_notice_appendix.py` 全绿；新增素材不在 `check_site.py` 的明文素材禁用扩展名（图片 / 视频 / PDF）内，密文白名单两项不变。

## 2026-12-24 · 9cb6f2b · 全站最后更新日期统一

- 五个中文源页页脚 + `picks.html` 首屏「最后更新 2026-12-08」→ 2026-12-24；字典第 128、365 行四语日期同步，重建 18 页生成页（共 21 文件、26 处）。
- 按「key 含最后更新」精确定位，首页「阅读警告」的历史注释、README 变更记录与 CHANGELOG 历史条目均未动。
- 本地 `i18n_verify` 570 条、SELF-TEST 27/27、构建幂等与其余离线校验全绿。

## 2026-12-24 · 784deb9 · 第 11 条序号与代词修正

- 条目前序号由 `.rule::before` 的 CSS counter 自动生成，标题自带的「11 」导致页面显示「11 11」；已去掉标题数字前缀（四语同步），与前 10 条格式一致。
- 正文「看他怎么处理宠物和别人的边界」改为「看她怎么处理宠物和别人的边界」（站点语境为女性）；英文/日文/韩文译文无性别代词问题，仅同步去标题数字。
- 由 `i18n_build.py` 重建 18 页；`i18n_verify.py` 570 条、SELF-TEST 27/27 与其余离线校验全绿，构建幂等。

## 2026-12-24 · f2ef605 · 日/韩字典中文词残留清理

- 仅编辑 `scripts/i18n-data.tsv` 的 ja/ko 列，清理 42 行中未本地化的中文词（婚恋、自媒体、版本、原始报告、前三、红包、处境、情形、无房无车、房産、全网、入口、打卡等），保留作品原名与转账备注原文引用；未手改任何中文或生成 HTML 文件。
- 由 `i18n_build.py` 重建 18 页生成页；`i18n_verify.py` 570 条字典、SELF-TEST 27/27 与其余离线校验全绿，构建幂等。

## 2026-12-24 · 4a92a54 · 行动守则第 11 条与全站 SEO 补词

- 按站长原文逐字新增行动守则第 11 条「11 养猫养狗，看边界，不看自称的爱心」（两段正文一字不改），四语字典同步翻译并重建 en/ja/ko；不动其他条目和「十条」计数结构。
- SEO 引流：五个中文内容页统一补 `<meta name="keywords">`，首页 title 与 description 补入《捞女游戏》《情感反诈模拟器》《胖猫》三词；四语生成页同步，不新增任何正文立场或事实断言。
- 目录字典首行换位以保住 i18n_verify 自检注入断言（27/27）；本地 check_readme / check_site / check_promo_modal / check_notice_appendix / i18n_verify / verify-readme-i18n / verify-friendlinks / verify-friend-cards 全绿。

## 2026-12-15 · 00add2d · 友链区套用根仓库分类模板

- 站长统一模板：把本站友链区从旧平铺网格换成根仓库的四分类卡片模板——教程·工具·理财 / 安全·维权·应急 / 社会事件·公共议题 / 数据·观察·随笔，左侧 sticky 分类导航（手机端横排），组内按加入时间从旧到新。
- 本站不推本站：剔除指向本站自身的友链卡片，分类计数与导航计数相应减 1；"查看源码"按钮仍指向本站仓库。
- 顺带修复 i18n 基线：补齐友链卡片与分类文案的 en/ja/ko 字典条目并重建四语页，i18n 校验转绿。
- 全量校验通过（friendlinks / friend-cards / i18n / readme-i18n）。

## 2026-12-10 · 新增 Android 每日打卡提醒友链

- 全站友链区新增 https://github.com/dujeongil-galaxy/android-daily-checkin-reminder，与账号下其他仓库相互挂链；多语页面按语种显示卡片文案。
- 该仓库为纯 Android 源码、无 GitHub Pages，按约定挂 GitHub 仓库页。

## 2026-12-10 · 新增 Visa / Mastercard 多币种余额账本友链

- 全站友链区新增 https://github.com/dujeongil-galaxy/visa-mastercard-balance-ledger，与账号下其他仓库相互挂链；多语页面按语种显示卡片文案。
- WorkBuddy 托管项目按站长约定只挂 GitHub 仓库页，不挂托管域名。


## 2026-12-10 · 5cfcce0 · 全站源码按钮 + 暴力年检链接修正

- 每个网页挂指向本仓库 GitHub 的源码按钮（a[data-src-btn="1"]），四语文案；新增 verify-friendlinks.mjs 断言 + 故障注入（删按钮必判红）。
- 友链清单里暴力年检从 Pages 改 GitHub 仓库链接。

## 2026-12-10 · 5f0b066 · 全站统一友链卡片

- 所有网页页脚统一为卡片式友链（17 个账号内项目互推，按页面语言显示四语文案，跳过本站自身）。
- 删除此前批量插入的纯文字链区块；全站禁止 qpet，新增 scripts/verify-friendlinks.mjs 机器断言（含故障注入）。
### 2026-12-09 · `50aa831` · 附录文章追加「恶心 / 未成年人保护」四段原文

- 站长指令：在二级弹窗那篇重庆欢乐谷文章里再加一段（原文四自然段：评论区「这种感觉很恶心呀，去游乐园的一般都是小孩子，这种东西真的合适吗？」+ 手绘表情包、追问动作或服装哪里有问题、游乐园有未成年人不等于按个人审美筛选、「未成年人保护不是万能的道德大棒……道德遮羞布」）。
- 插在「男女代表人数核算」那段之后、「部分评论者似乎并不满足于…」之前；**原文照贴，一字不改、不缓和**，其余 16 段与结尾不变。
- 缓存号 `?v=2` → `?v=3`（四语首页由 `i18n_build.py` 重建同步）；四语 README 的缓存号与故障注入组数说明同步更新。
- 机器强制：`check_notice_appendix.py` 新增 4 条原文锚点 + 2 组故障注入（新增段被删 / 「道德遮羞布」被缓和），缓存号回退断言改为 v2 判红；**14 组故障注入全判红**。
- 验证：全量门禁全绿；无头 Edge + CDP 实测——21 段正文，新增 4 段按顺序位于第 9–12 段，二级弹窗中心与视口中心精确重合、z-index 1200，原视频链接与「傻逼式的条件反射」原句都在。

### 2026-12-09 · `6ae7f35` · 阅读警告弹窗加二级弹窗（超链接触发，居中显示重庆欢乐谷文章）

- 站长指令：在「阅读警告」弹窗里放一个**超链接**（不是按钮），点击弹出**二级弹窗居中显示**「一场普通的娱乐表演，也能让某些人如此敏感？」全文；不做独立 HTML 页面。
- `notice-modal.js`：正文末尾加 `<a>`「附：一场普通的娱乐表演，也能让某些人如此敏感？」；新增 `buildAppendix()` / `openAppendix()` / `closeAppendix()`，二级弹窗 z-index 1200（高于一级 1100）、`align-items/justify-content:center` 居中，× /「关闭」/ 点遮罩 / Esc 均可关，Esc 只关最上层、不连带关一级。全文按站长原文照贴，含「傻逼式的条件反射」原话，不改写、不缓和；原视频链接 target=_blank + noopener。
- 缓存号 `?v=1` → `?v=2`（四语首页由 `i18n_build.py` 重建同步）；脚本仍只作用于 `zh` 页。
- 顺手修基线：远端 `34cefa4` 的友链提交漏补 TSV 译文，`i18n_build.py` 重建会报 15 条未翻译、CI 长期红。补齐 15 条友链/导航译文，重建 18 页；四语 README 补友链章节与二级弹窗说明，四语 README 结构计数对齐（22 章节 / 35 URL）。
- 机器强制：新增 `.github/scripts/check_notice_appendix.py`（超链接非按钮、onclick 真调用、居中+z-index、四个关闭入口、Esc 只关上层、原文锚点含那句脏话、视频链接、无独立 HTML、`?v=2`），**12 组故障注入全判红**；挂进「站点检查」workflow。
- 验证：README / check_site / check_promo_modal / check_notice_appendix / i18n_verify（27/27 注入）/ 重建零 diff / README i18n / friend-cards 全绿；无头 Edge + CDP 实测——超链接是 `<A>`、二级弹窗 z-index 1200 且中心与视口中心精确重合、17 段正文含原文那句、视频链接正确、Esc 只关二级不关一级；截图 `D:/WorkBuddy-Cache/shots/factcheck-appendix.png` 肉眼验收。

### 2026-12-08 · `5a2bbb8` · 阅读警告公告第一处结尾措辞调整

- 站长要求：公告第一处结尾「那么傻逼，建议你早点滚出去。」改为「那你可以滚了。」。第二处「那么傻逼，滚。这里没有义务接待你。」未提及，按原文保留。
- 只改 `notice-modal.js` 正文字符串 + 顶部注释同步记账；旧第一处文本在源码中零残留。旧文案实测脚本断言过时（写死检查旧句）会误判 FAIL，改造断言后本地无头实测 PASS：新句在、旧句无、第二处在、4 条列表齐全、按钮/遮罩/Esc 可关。六项校验全绿。

### 2026-12-08 · `b2033ea` · 首页新增「阅读警告」公告弹窗，仅中文页展示

- 站长指令：首页加弹窗推《阅读警告：不欢迎情绪化审判》公告，**公告原文照贴，一字不改**（含两处「傻逼…滚」、男性自保立场原样保留，不重新包装成客套话）。
- 新建独立文件 `notice-modal.js`，**不碰旧的 `promo-modal.js`**（2026-12-07 已永久禁用的新站公告弹窗）及其校验器——两个弹窗互不干扰。样式与 DOM 全由 JS 注入，不改页面原有 CSS / 结构，零外部依赖。
- 交互：进首页 0.6 秒后弹，无锁定 / 无冷却 / 无 localStorage 记忆（要的是强制曝光）；× /「我已阅读，继续浏览」按钮 / 点遮罩 / Esc 均可关；长文案在弹窗内滚动阅读。
- **按页面语言门禁**：`document.documentElement.lang` 不以 `zh` 开头即整段静默 return——不注入样式、不出弹窗，页面上无任何解释文字。四语首页都挂载脚本（build 从中文源页生成），但只有 `zh-CN` 实际展示。
- 四语首页经 build 重建挂载 `notice-modal.js?v=1`；公告本身是中文立场声明，不翻译。
- 验证：`i18n_verify.py` / `check_site` / `check_promo_modal` / `check_readme` / `verify-friend-cards` / `verify-readme-i18n` 全绿；无头 Edge + CDP 实测四语——中文页弹窗正常、两处「傻逼」原文在、4 条列表齐全、按钮/遮罩/Esc 可关，en/ja/ko 三语无 DOM 无样式无文案（RESULT=PASS）。截图 `D:/WorkBuddy-Cache/shots/factcheck-notice-modal.png`。

### 2026-12-08 · `3d5c092` · 行动守则新增第8-10条、打「新增」标注，全站最后更新日期统一

- 站长确认把「家庭边界与独立性」的三条增量纳入《行动守则》，按行为判据写、非家庭出身筛选：第8条看决策权在谁手里、第9条家庭矛盾成本是否转嫁（收紧版：自愿合理帮家人不算问题，警惕持续或强制转嫁）、第10条独立不等于断亲。四语 `rules.html` 各插入三条，条数文案 7→10（eyebrow / lede / 计数 / meta description 三处）。
- **四语站流程**：中文源页是唯一真相，四语页由 `scripts/i18n_build.py` 从中文源页 + `scripts/i18n-data.tsv` 生成。新增文本必须登记进 TSV 再重建，手改四语 HTML 会被 `i18n_verify.py` 判红。本次共补 10 条映射，重建 18 页。
- 第3条 `xxn` → 「小仙女（贬义）」；第7条贴吧名加括注「ml 指 Master Love」防误读（核实吧名原名带 ml，ML = Master Love，非笔误）。均中文源页 → TSV → 重建 → 校验。
- 第8/9/10条标题各加「新增」胶囊标注：中文源页 `<style>` 加 `.rule .new`，TSV 登记「新增」→ New / 新規 / 신규，build 时 CSS 整块随模板带入四语。
- 全站「最后更新 2026-11-07」→ 2026-12-08（5 页页脚 + 推荐页首屏，四语 24 处）。**按「key 含最后更新」精确定位**，TSV 第449行「按站长 2026-11-07 的更正」是历史事实、README changelog 也是历史，均未动。
- 四语 README 第26行守则条数 7→10（历史 changelog 里的「七条守则本身完好」是当时事实，不动）。
- **补 CI 漏洞**：`.github/workflows/readme-check.yml` 的构建同步门禁原写 `git diff --exit-code -- en jp ko`，`jp` 早在 2026-12-06 已全面改 `ja`，等于 ja 目录从没被这道门禁检查过；改为 `en ja ko`。
- **补 pre-push 钩子**：README 声称本机已装 `.git/hooks/pre-push`，但 `.git/hooks` 不随 clone 过来，本地克隆实际没有。补装钩子跑 6 项全量校验 + 构建同步比对；CI 的「相对 HEAD 零 diff」在含未提交改动的工作区会永远判红，改为比对 build 前后 en/ja/ko 工作区快照。故障注入（改坏 en/rules.html）拒推、还原全绿。
- 验证：`i18n_verify.py` 500 词条 / 27 组注入全绿，`check_site` / `check_promo_modal` / `check_readme` / `verify-readme-i18n` / `verify-friend-cards` 全部通过；推送前钩子全绿。

### 2026-12-07 · 取消首页「新站公告」弹窗，以后都不弹

- 站长指令：取消弹窗，以后都不弹了。`promo-modal.js` 的 `init()` 顶部加 `POPUP_DISABLED` 硬开关直接 return，刷新 / 换页 / 清缓存都不弹；5 秒锁定、× 唯一关闭、推广句等源码整段保留以便回退。
- `.github/scripts/check_promo_modal.py` 新增两条断言（硬开关存在 + return 确实在 init 函数体内）与 2 组故障注入（开关改 false / 删 return），12→14 组全判红；原有 5 秒 / 仅 × / 无冷却 / why-i-like-korea 推广句断言不动。
- 四语 README 顶部各加一条 2026-12-07 覆盖说明（旧规格段保留为回退参考），故障注入组数同步 12→14；中文 CHANGELOG / PITFALLS 同步。
- 验证：`check_promo_modal.py` 14/14 注入判红、`i18n_verify.py` 489 词条 / 27/27 注入全绿；无头 Edge + CDP 实测首页 `.pm.is-open` 为 0，正文正常渲染无遮挡。截图 `D:/WorkBuddy-Cache/shots/popup-remove-dating-top.png`。

### 2026-12-04 · 友链新增 crab-pain（二次改名 one-crab-note → crab-pain）
- 中文源 index.html 友链列表新增「螃蟹有痛觉吗？」→ https://dujeongil-galaxy.github.io/crab-pain/ ，TSV 补四语站名与描述（Do Crabs Feel Pain? / カニに痛覚はあるのか？ / 게에게 통각이 있을까?），重建 en/ja/ko 各 6 页。
- i18n_verify 480 词条 / 26 组故障注入全判红；check_site / check_promo_modal 全绿。

# 变更记录 · 婚恋数据核查台

> 全量事实记录以本文件为准。`README.md` 的「变更记录」保留按时间倒序的逐批叙述，
> 扩展约定只写长期规则摘要。每条都带**真实提交哈希**；时间取
> `git log -1 --format="%h|%ad" --date=format:'%Y-%m-%d %H:%M'`（author date，不用 `%cd`）。

## 2026-12-06 11:35 · `922de56` · 全站检查：语言目录 jp 全面改为 ja

- 站长指令「所有的 jp 都需要更改为 ja」：`git mv jp/ ja/` 六张生成页，构建器 `LANGS` / 字典键 / 短徽标 `JP → JA` 同步，README 四语、CHANGELOG、PITFALLS、CI 路径一起改。保留 `jp-attacks` 仓库名、`image/jpeg` 等非语言码用法。
- 过程中抓到第二个坑：`inject_sources()` 原来只在「没有 hreflang 块」时插入，已有 4 条就跳过。语言目录改名后 18 张页的 hreflang 仍指向 `/jp/`，而校验器只比对「生成页 == 源页重建」，照样全绿。
- 改为每次把 hreflang 块整块回流到当前生成规则；校验器新增源页 / 生成页「不得指向 /jp/」与「hreflang 块必须与 `hreflang_for_page()` 一致」断言，故障注入 26→27 全判红。
- 验收：`i18n_verify` 487 词条 / 18 页 / 27 组故障注入全绿，README 四语 3/3、`check_readme`、`check_promo_modal` 全绿。

## 2026-12-06 02:30 · `8776ccc` · 全站检查：补齐新增友链的四语译文

- **起因**：站长要求全站巡检，不能只修发现问题的哈韩站。本站中文源页 12 月 4 日新增 4 条友链（成都地铁 16 年、日本恶性事件记录、隧道火灾怎么逃生、网瘾学校之后），但 TSV 字典没跟上，`i18n_build.py` 报「7 条未翻译」，已发布的 en/ja/ko 友链区仍只有 7 条。
- **根因**：本站无 CI 强制 i18n 校验（只有 `readme-check.yml`），本地也没挂 push hook——校验判红照样能推。
- **改动**：TSV 补 7 条译文，重建 en/ja/ko 各 6 页。
- **验证**：`i18n_verify.py` 487 条 / 26/26 故障注入判红；`verify-readme-i18n.mjs` 3/3 判红。`check_site.py` 的 `picks.html` 一条 taptap 外链因本机代理 502 无法验证，与本次改动无关。

## 2026-12-04 17:55 · `81af3e6` · 哈韩友链与推广弹窗改 why-i-like-korea 新域名

- **起因**：站长「其他站点挂的友链，也需要同步修改」。哈韩站仓库由 `a-reason-for-korea` 改名 `why-i-like-korea`，旧 Pages 路径 404，本站两处引用（中文源页友链区、推广弹窗）点开即死链。
- **改动**：中文源 `index.html` 友链 href 改新域名；`promo-modal.js` 推广链接 href 改新域名、注释留旧名可追溯；`index.html` 缓存号 `?v=4→5`；`en/ja/ko` 三语页由 `i18n_build.py` 重建。
- **校验同步**：`check_promo_modal.py` 的 `NOTE_LINK_HREF` 改新域名，新增 `NOTE_LINK_OLD` 反向断言 + 回潮故障注入（SELF-TEST 11→12），缓存号断言 4→5；README 规则段同步新 href / v5 / 12 组注入。
- **验证**：`check_site.py` / `check_readme.py` / `i18n_verify.py`（26/26 注入）/ `check_promo_modal.py`（12/12 注入）全部通过。

## 2026-12-01 02:50 · `8d8e028` · 补齐友情链接区未闭合的 section 标签，修复站点检查 CI

- **起因**：GitHub 通知显示「站点检查」#31 失败（另 #30 同样失败）。本地复现 `check_site.py`：`index.html` 行 601 的 `<section id="friend-links">` 没有 `</section>`，`</body>` / `</html>` 直接顶上来，报三处标签不配对 + 未闭合。
- **根因**：`54ba698` 把友情链接区从横排改竖排时，插入了 `<section>` 包裹但漏写闭合标签；en/ja/ko 三张生成页由 `i18n_build.py` 从源页复制同一缺陷。
- **改动**：中文源页 `index.html` 的 `</ul>` 后补 `</section>`，再跑 `scripts/i18n_build.py` 重建 18 页，四语 `index.html` 同步闭合。
- **验证**：四道门禁全绿——`check_site` / `check_readme` / `check_promo_modal` / `i18n_verify`，生成页与构建器逐字节同步；故障注入把 `</section>` 删掉后 `check_site` 判红，还原后通过。

## 2026-11-17 22:57 · `448701e` · 接入 Google AdSense：六源页挂载元标记与 Auto Ads 脚本

- **起因**：站长指令「我的其他站点，也推送广告」。AdSense 已以子域名 dujeongil-galaxy.github.io 登记并验证（ca-pub-5270311938787209），本站属同主机子路径，Auto Ads 为主机级开关，过审后四语 24 页自动投放。
- **改动**：① 六个中文源页 `</head>` 前幂等插入 `google-adsense-account` 元标记与 `adsbygoogle.js`；en/ja/ko 18 张生成页由 `i18n_build.py` 重建（标记无中文字符串、随模板透传，i18n 字典零改动）。② `check_site.py` 的「零外部依赖」检查新增唯一白名单 `pagead2.googlesyndication.com`——广告脚本属内容变现例外，其余外链 script 维持判红。
- **验证**：`i18n_build.py` 重建 18 页成功；`check_site` / `check_promo_modal` / `check_readme` / `i18n_verify` 四道门禁全绿；生成页与构建器逐字节同步。

## 2026-11-16 21:16 · `97cb6ad` · 修复英文页顶部导航折行溢出压站名

站长指令：`https://dujeongil-galaxy.github.io/dating-data-factcheck/en/ 这个版本顶部导航栏已经溢出了，但中、日、韩版本，则不会。修复`。

**根因（定量）**：四语 header 共用 `.wrap{max-width:940px;padding:0 22px}` → 内容区 896px。三块内容（站名 brand + 导航 nav + 语言按钮）自然宽度合计：中文 714px、日文 870px、韩文 826px、英文 **959px**。英文站名 `Dating Data Fact Check`（287px）比中文（214px）长，导航五项 `Source Check / Scam Guide / Rules of Action / Mutual Expectations / Owner's Picks`（557px）也比中文（436px）长，合计超容器 63px。`.site-head .wrap` 在 index / anti-scam / rules 三页写死 `height:60px` 且无 `flex-wrap`，超出部分被 flex 挤压成两行，第一行 `top=-12px` 向上溢出，压住左侧站名第二行 `FACT CHECK`；expectations / picks 两页因原本是 `min-height:60px;flex-wrap:wrap` 故未溢出（header 增高容纳）。中文/日文/韩文都能塞进 896px，单行正常。

**修法**：在 `scripts/i18n_build.py` 的注入 CSS 常量里加一段**只对英文页桌面宽度生效**的规则（`html[lang="en"]` + `@media (min-width:761px)`），改一处回流全部：

```
html[lang="en"] .site-head .wrap{max-width:970px;gap:6px;height:auto;min-height:60px;flex-wrap:wrap}
html[lang="en"] .site-head .nav{gap:2px}
html[lang="en"] .site-head .nav a{padding:7px 6px}
html[lang="en"] .site-head .brand{gap:6px}
```

padding `13px→6px`、nav gap `4px→2px`、容器 `940→970px` 把合计压到 **907px < 926px 容器**（970−44），英文恢复单行；`height:auto;min-height:60px;flex-wrap:wrap` 是兜底——将来文案再变长时导航优雅换行、header 自动增高，不再出现 `top` 为负的向上溢出。其它三语因选择器限定完全不受影响。

**机器强制**：`scripts/i18n_verify.py` 六源页断言新增「必须保留英文 header 防溢出规则」；故障注入 25 → **26 组**，新增「把英文 nav padding 改回 13px」一组，且必须命中自己那条断言（不是被「与生成器不同步」兜底）。`--inject` 幂等自检、生成页逐字节同步自检、生成器健壮性自检仍全绿。

**验证**：
- 无头 Edge + CDP 复测四语 × 六页 × 16 档宽度。修复前英文 index/anti-scam/rules 三页在 1440px 为 `rows=2 / liTops=[-12,32] / 压站名`；修复后 1440px 全部 12 个页面场景 `rows=1 / liTops=[10]`，与中文一致。940px / 860px 下 header 按兜底规则增高到 84.3 / 75.5px，导航仍单行、`liRightMax` 不越界，无横向溢出。
- 计算样式实测：英文 `wrapW=970 / gap=6 / navNat=537 / navGap=2 / nav a padding=7px 6px / brandW=291 / 合计 907`。
- `check_site.py --no-remote` 通过；`check_promo_modal.py` 11/11；`check_readme.py` 通过；`i18n_verify.py` VERIFY / GENERATOR / INJECT / **SELF-TEST 26/26** 全绿。
- 截图 `D:/WorkBuddy-Cache/shots/factcheck-nav/en-1440-head-2x.png`（修复后）、探针数据 `probe.json`。

**范围**：26 files changed（生成器 CSS 常量 1 处 + 校验器 2 处 + 六源页 + 18 生成页回流）。按站长惯例仅本地提交；本仓最后推送状态见最近一条推送记录。踩坑全文见 `PITFALLS.md` 第 7 章。

## 2026-11-16 15:23 · `ff1457f` · 中英日韩四语独立页 + 点击下拉语言菜单

站长指令：`https://dujeongil-galaxy.github.io/dating-data-factcheck/ 去这里，新增中英日韩，注意手机版显示为CN、EN、JP、KR（建议还是单独做一个点击可下拉的菜单）`。
选项确认后按「照搬哈韩站·完整四语」落地：六张中文页分别生成 en/ja/ko 独立译文页，零外部依赖、不用在线机翻。

**交付内容**

| 项 | 结果 |
| --- | --- |
| 中文源页 | 6 张（`index / anti-scam / rules / expectations / picks / 404`），注入语言菜单 CSS、`<details class="lang-switch">`、4 条 hreflang |
| 译文字典 | `scripts/i18n-data.tsv`，465 条中文原文 → en/ja/ko，约 13383 字；覆盖文本节点、`title / meta content / aria-label / alt` 属性、`<script>` 内两条灯箱提示 |
| 生成页 | `en/ja/ko/` 各 6 页，共 18 张完整独立 HTML；`<html lang>`、canonical、og:url、og:locale 本地化，站内资源 `../` |
| 构建器 | `scripts/i18n_build.py`：`--inject` 幂等注入源页；默认由源页生成 18 页；`upsert_meta()` 源页缺 canonical / og 时自动补 |
| 校验器 | `scripts/i18n_verify.py`：纯函数 `verify(state)` + 25 组定向故障注入 + 生成器自检 + `--inject` 幂等自检 |
| CI | `.github/workflows/readme-check.yml` 新增两步（跑校验器、重建后 `git diff --exit-code -- en jp ko`），push 路径补四语目录 / 字典 / 构建器 / 校验器 |
| 换行 | 新增 `.gitattributes`，HTML / TSV / PY / YML / MD 锁 LF |

**手机端口径**：桌面显示 `中文 / English / 日本語 / 한국어`，≤640px 显示 `CN / EN / JP / KR`；长名用 `clip:rect(0,0,0,0)` 视觉隐藏但保留给屏读，不用 `display:none`。

**验证结果**

- `check_site.py --no-remote`：6 页全绿，结论「通过 ✓」
- `check_promo_modal.py`：SELF-TEST 11/11，结论「通过 ✓」
- `i18n_verify.py`：VERIFY OK / GENERATOR OK（9 个自动补的 head 标签 + 1 组故障）/ INJECT OK（6 页幂等 + 1 组故障）/ SELF-TEST 25/25
- 重建后 `git diff --exit-code -- en jp ko`：退出码 0
- 无头 Edge + CDP 真渲染 13 场景（1440×900 桌面 / 320×640 手机；中英日韩；五张内容页 + 404）：全部 `overflow:false`，点击下拉生效，手机收起态只显示短码；`overlaps404Number:false`；中文页点 EN → `en/index.html`（`lang=en`、EN 高亮）、译文页点 CN → `index.html`（`lang=zh-CN`、CN 高亮）
- 截图存于本机 `D:/WorkBuddy-Cache/shots/factcheck-i18n/`（缓存，不进仓库）

**文案源规则**：改文案只改中文源页 + `i18n-data.tsv`，随后 `--inject` + 构建并把 18 页一起提交；禁止手改 `en/ja/ko/`。

**本批只做本地提交，未推送。**

## 上一批

`82f1682` `fix(modal): 那行改成推广第三个站，不再写「备注这是」` — 详见 `README.md` 变更记录 2026-11-13 条。

## 2026-12-10 · 修复 CI 爆红（站点检查 #61）

- 根因：新增友链卡片到 `scripts/i18n-data.tsv` 后未重跑 `i18n_build.py`，英文生成的 5 张页与字典不同步（`&` 未转义为 `&amp;`），i18n_verify 判红。
- 修复：重跑 `python scripts/i18n_build.py` 生成 5 张 en 页；本地复现并跑通 CI 全部检查步骤（check_readme / check_site / check_promo_modal / check_notice_appendix / i18n_verify / build diff）。


---

# README 变更记录归档（2026-12-10 精简时迁入，四语原文未改写；精简提交 `ec0d1e8`）


## 归档 · 中文 README.md

## 变更记录

按时间倒序，包含做错过又修掉的项，如实记录。

**2026-12-01**（代码提交 `8d8e028`，2026-12-01 02:50）

- **修复友情链接区未闭合标签导致的站点检查 CI 失败**：GitHub 通知「站点检查」#30 / #31 失败。根因是 `54ba698` 改友情链接竖排时插入了 `<section id="friend-links">` 却漏写 `</section>`，`check_site.py` 报 `</body>` / `</html>` 标签不配对、`<section>` 未闭合；en/ja/ko 生成页由 `i18n_build.py` 从源页复制同一缺陷。修法：中文源页补 `</section>`，重建 18 张生成页。四道门禁全绿，故障注入删掉闭合标签后 `check_site` 判红、还原通过。

**2026-11-17**（代码提交 `448701e`，2026-11-17 22:57）

- **接入 Google AdSense（站长指令「我的其他站点，也推送广告」）**：六个中文源页 `</head>` 前幂等插入 `google-adsense-account` 元标记（ca-pub-5270311938787209）与 `adsbygoogle.js`；en/ja/ko 18 张生成页由 `i18n_build.py` 重建（标记无中文字符串、随模板透传，i18n 字典零改动）。`check_site.py` 的「零外部依赖」检查新增唯一白名单 `pagead2.googlesyndication.com`——广告脚本属内容变现例外，其余外链 script 维持判红。`check_site` / `check_promo_modal` / `check_readme` / `i18n_verify` 全绿；Auto Ads 为主机级开关，过审后四语 24 页自动投放，如遇遮挡用「排除的区域」避让。

**2026-11-16**（代码提交 `97cb6ad`，2026-11-16 21:16）

- **修复英文页顶部导航折行溢出压站名（站长：「en 版本顶部导航栏已经溢出了，但中、日、韩版本则不会」）**：英文站名 `Dating Data Fact Check` + 五项导航（其中 `Mutual Expectations` / `Owner's Picks` / `Rules of Action` 都比中日韩长）自然宽度约 **959px**，而 `.wrap` 内容区只有 **896px**（940 − 44 padding），超出的 63px 让 flex 容器把导航挤成两行、第一行 `top=-12px` **向上溢出压住站名**；中日韩分别为 714 / 870 / 826px 能塞下，所以只有英文坏。改法：在生成器 `i18n_build.py` 的 CSS 常量里加一段**只对英文桌面宽度（min-width:761px）生效**的规则——header 容器放宽到 970px、导航项 `padding:7px 13px → 7px 6px`、导航 `gap:4px → 2px`、站名 `gap:10px → 6px`，合计压到约 907px < 926px 容器；并给 header 加 `height:auto;min-height:60px;flex-wrap:wrap` 兜底——万一将来文案再变长，也只会把导航**优雅换到第二行**（header 自动增高、第一行 `top` 保持正数），不再压站名。其它三语视觉完全不变。
- **机器强制**：`i18n_verify.py` 六源页断言新增一条「必须保留英文 header 防溢出规则」，故障注入从 25 组加到 **26 组**（新增「把英文导航 padding 改回 13px」），且这组必须命中自己那条断言。改动只在生成器 CSS 常量一处，`--inject` 回流六源页、重建 18 页；`--inject` 幂等、生成页与生成器逐字节同步两条断言仍全绿。
- **验证**：无头 Edge + CDP 实测四语 × 六页 × 16 档宽度（1440→320）——修复前英文 index/anti-scam/rules 三页在 1440 下 `rows=2`、`liTops=[-12,32]`；修复后 12 个页面场景在 1440 全部 `rows=1`、`liTops=[10]`，与中文/日文/韩文一致；940px 与 860px 下 header 按兜底规则增高到 84 / 75px，导航单行不压字；`check_site` / `check_promo_modal` 11/11 / `check_readme` / `i18n_verify` 全绿。截图 `D:/WorkBuddy-Cache/shots/factcheck-nav/en-1440-head-2x.png` 肉眼确认五项单行、无重叠。

**2026-11-16**（代码提交 `ff1457f`，2026-11-16 15:23）

- **新增中英日韩四语（站长指令：「新增中英日韩，注意手机版显示为 CN、EN、JP、KR，建议还是单独做一个点击可下拉的菜单」）**：按站长确认的「照搬哈韩站·完整四语」方案落地——不接在线机翻，六张中文页是唯一文案源，`scripts/i18n-data.tsv` 收录 **465 条**中文原文 → en/ja/ko 译文（约 1.34 万字），`scripts/i18n_build.py` 生成 `en/`、`ja/`、`ko/` 各 6 页共 **18 张完整独立 HTML**。生成页自带本地化的 `html lang`、`canonical`、`og:url`、`og:locale`，站内资源统一加 `../`，关掉 JS 也能读、URL 可单独分享、零外部依赖。
- **语言切换器**：`<details class="lang-switch">` 纯 CSS 点击下拉，桌面显示 `中文 / English / 日本語 / 한국어`，**手机 ≤640px 显示 `CN / EN / JP / KR`**；长名用 `clip:rect(0,0,0,0)` 视觉隐藏但保留给屏读，当前语种高亮 `is-current` + `aria-current`。六张中文页各补 4 条 hreflang，菜单只是链接，中文源页不做运行时翻译。
- **配套机器强制三层**：`scripts/i18n_verify.py` 做纯函数断言（字典、菜单、18 页逐字节同步、SEO 本地化、`../` 路径、中文原文残留、script 内中文串），**25 组定向故障注入**每组都必须命中自己那条断言的报错（不是被「与源页不同步」兜底捞住），另验证 `--inject` 幂等与生成器在源页缺 canonical 时自动补 9 个本地化 head 标签。CI 新增两步：跑校验器、重建后 `git diff --exit-code -- en jp ko`；push 触发路径补四个语种目录、字典、构建器与校验器。新增 `.gitattributes` 把换行锁成 LF，防 Windows `core.autocrlf` 让 Ubuntu CI 整页假判红。
- **验证**：`check_site.py --no-remote` 六页全绿、`check_promo_modal.py` 11/11、`i18n_verify.py` 全绿（VERIFY / GENERATOR / INJECT / SELF-TEST 25/25）、重建零 diff；无头 Edge + CDP **13 个真渲染场景**（1440px 桌面 + 320px 手机、中/英/日/韩、五张内容页与 404），全部无横向溢出，点击下拉生效，手机收起态只显示短码，中文页点 EN 与译文页点 CN 的来回跳转均落到正确页面且 `html lang` / 高亮同步；截图肉眼验收。
- **做错过又修掉的项，如实记录**：① `404.html` 中文源页原本没有 canonical / `og:*`，生成器只做「替换已有」不补，三个 404 译文页判红——改为缺标签时在 `</head>` 前自动补本地化元数据，源页不动；② `--inject` 的菜单模板首行自带 4 个空格，每跑一次就在原缩进上再叠一层，文件永远在变（不幂等）——模板首行改为不带缩进并做一次性缩进归一，校验器新增幂等断言 + 故障注入；③ 早期故障注入用裸 URL 做替换，先命中了前面的 hreflang 行，只被「重建不同步」顺带判红，等于那条断言根本没验证到——改成精确标签替换，并给每组故障加「必须命中的报错子串」；④ 320px 下新增语言按钮把站点原有「菜单」按钮挤成竖排两行——两个按钮都设 `flex:none`、品牌名才收缩；⑤ 404 页居中卡片里的浮层下拉压住大号 `404` 数字——改成展开时占文档流、把内容往下顶，桌面与手机均实测 `overlaps404Number: false`；⑥ 全文详见 `CHANGELOG.md` 与 `PITFALLS.md`。
- **同批未推**：另一仓库 `a-reason-for-korea` 的「抖音 → TikTok」译文修正已本地提交（`19b1330` / `69afbb7`），本仓与本批均**只做本地提交，未推送**，等站长决定。

**2026-11-13**

- **弹窗那行改成推广口径（站长 2026-11-13：“不是备注这是，ok？准确的说是推广一下站长的第三个网站”）**：`promo-modal.js` 的 `notePrefix` 由「备注 · 这是站长的第三个新网站：」改为「顺便推广一下站长的第三个网站：」，链接文字与 href 保持不动（仍可点、仍指向 `a-reason-for-korea`），`?v` 升 4。检查器 `check_promo_modal.py` 的 `NOTE` 常量同步换成推广句，并**新增一条反向断言**：剥掉注释后的可见文案只要出现「备注」就判红，故障注入从 10 组加到 11 组（新增「退回备注口径」），11/11 判红，主检全绿。- **顺手补一条漏记**：上批 `ec27981`（移除 15 分钟冷却、刷新首页必弹）只改了代码与检查器，本 README 的规则段仍写着「同一浏览器 15 分钟内只弹一次 / localStorage 记打开时间」—— 已更正为「不设任何冷却」，规则段不再出现该旧口径。
- **首页新增「新站公告」弹窗（站长：照 shuangxiugou 首页弹窗的逻辑，第三个新站也做一个）**：新增 `promo-modal.js`（零依赖，自注入样式与 DOM），`index.html` 挂 `?v=1`。规格：加载后 800ms 自动弹、**锁定 5 秒**（期间点 × 也只抖动不关）、到点提示「点右上角 × 关闭」；**只能按 × 关闭，点遮罩空白与按 Esc 都不关**。文案围绕本站溯源核查口径（找不到出处的数字就标明、可查证的附来源与样本口径、留住「先问一句」的习惯），并按站长要求备注「这是站长的第三个新网站」。15 分钟冷却、焦点管理与 `prefers-reduced-motion` 降级一并提供。
- **配套机器强制**：新增 `.github/scripts/check_promo_modal.py`（规格断言 + 8 组故障注入自检），挂进「站点检查」workflow；push 触发路径补 `*.js`，只改脚本本身也会跑 CI。本 README 的弹窗规则段与变更记录同步。
- **验证**：两个既有检查器 `check_site.py --no-remote` / `check_readme.py` 全绿，新检查器 8/8 故障注入判红；无头 Edge + CDP 实测 5 秒内点 × / 点遮罩 / Esc 都不关、5 秒后点 × 才关，桌面与 390px 窄屏截图肉眼验收。

**2026-11-07**

> 本日按时间倒序：最上面一条是最终状态。下面保留的几条是「blob 被误听成 blog」期间的过程记录，如实保留、不改写历史；当时据以落地的站内目录迁移已由本批撤销。

- **纠正误听：素材是 blob 不是 blog，两张图改为 `.enc` 密文 + 浏览器本地解密（站长 15:39 指出）**：站长给出 `why-shuangxiugou.html` 的「照片彩蛋」截图与一条 `blob:` 开头的地址，明确说「我把 blob 说成了 blog」。此前三轮把 blob 听成目录名，反复追问地址、最后把文件从 `assets/` 移到站内目录、还把错误规则写死进 README，都是本批要撤销的东西。现按参考页机制重做：两张明文 jpg 与那个站内目录整体移除，改为 `assets/soul-2019-comments-{1,2}.jpg.enc` 两个密文容器（PBKDF2-SHA256 21 万次 + AES-256-GCM，`scripts/encrypt-shots.mjs` 从仓库外备份目录生成并做往返自检）；`picks.html` 的 `<img>` 只写 `data-enc`、不写 `src`；新增 `shot-vault.js` 取密文、本地解密成 Blob，用 `URL.createObjectURL` 生成 `blob:` 地址写进 `img.src`。页面源码、仓库和网络面板里都不再出现可直接打开的静态图片地址。明文原件留在仓库外 `factcheck-素材备份/`，`.gitignore` 屏蔽明文素材后缀与站内目录。
- **解密失败不静默**：`#shots-grid` 默认隐藏，两张全部解密成功才展开；`#shot-status` 显示进度／失败红字，失败时撤销已建的 blob URL。灯箱加 `if(!src)return;` 守卫，解密前点击不弹空框；`<noscript>` 降级说明图片需启用 JavaScript。
- **两仓库规则与断言一起改回 blob**：本 README 的扩展约定、结构树、本地预览说明；对面 `shuangxiugou` 的 README「素材链接规则」与 `verify.mjs` §22（新增 §22a2 锁「现行规则不得残留 blog 说法」）。本仓 `.github/scripts/check_site.py` 的 `check_asset_policy()` 从「迁移状态机」重写为 blob 链路检查：README 规则原文 + 现行规则无 blog 残留、仓库内零明文素材、密文容器的版本／算法／迭代／base64 字段有效且 name 对得上、页面所有 `img` 只写 `data-enc` 且不出现静态图片 URL、`shot-vault.js` 真用 `URL.createObjectURL` 且两端口令一致、点击放大与事实纠正不回流；`Parser` 里给 http 图片开的白名单彻底删除。
- **验证**：`check_site.py --no-remote` 6 页全 OK、`check_readme.py` 8 个外链全通过；无头 Edge + CDP 真渲染确认两条 `img.src` 均为 `blob:` 开头、解码尺寸 1080×2280 / 750×1334、网格展开且状态位清空、点击放大灯箱图片加载成功、Esc 关闭；截图肉眼确认无破图、无空框、无重叠。**22 组故障注入**（含 4 组正向对照）全部符合预期，逐字节还原后两个仓库的检查器恢复全绿；对面站带密码 verify 1453 项全绿。
- **诚实口径**：解密口令写在 `shot-vault.js` 里等于公开，这套方案只解决「仓库不躺明文、页面不暴露静态图片地址」，不是访问控制；04 节两张图是公开留存的证据，不设 Star 门禁。（2026-11-07 16:14 · 提交 `19c8a8d`）
- **两张原图真正改用 blog 格式链接（站长 14:33 追问后落地）**：站长指出「我打开仍然是 `assets/soul-2019-comments-1.jpg` 和 `-2.jpg`，请问你做了什么？」——如实复盘：前两批只改了 README 规则文字与 `check_site.py`（为换链接铺路），**`picks.html` 的 `img src` 一个字没动**；中途试过站内 `/blog/` 方案又以「文件仍在仓库、与规则冲突」为由自行撤回，事情停在半路。本批按站长给的 `picks.html` 所在站落地：两条 `src` 改为完整 https 的 `https://dujeongil-galaxy.github.io/dating-data-factcheck/blog/soul-2019-comments-{1,2}.jpg`，素材文件从 `assets/` 移到 `blog/`，旧明文路径删除；README 里「待迁移／不得自行编造地址」等过时表述同步改成实际落地形式，规则原文本身保留。`check_site.py` 相应收紧为「必须已迁移」：回退 `./assets/` 相对路径、链接不含 `/blog/`、非 https、`assets/` 明文回潮、`blog/` 出现未登记素材、两张图未全部迁移、README 规则被删，均判红；7 组故障注入全部判红、逐字节还原后两个检查器全绿。**取舍如实记一笔**：文件仍托管在本 GitHub Pages 站的 `/blog/` 路径下（只是不再是 `assets/` 明文路径），若站长要的是彻底脱离 GitHub，仍需给一个外部 blog／图床地址，届时换 `src` 并删掉 `blog/` 文件即可。（2026-11-07 14:43 · 提交 `af606ed`）
- **blog 素材链接迁移的前置改造（当批较早）**：站长 13:53 指出线上两张图仍是 `assets/...jpg` 而不是 blog 链接。确认不是「不知道是哪两张」——就是 `picks.html` 04 节那两张；卡点是 **blog 目的地址**：账号下 9 个公开仓库无 blog 站、`dujeongil-galaxy.github.io/blog/` 等 5 个候选 URL 全 404、站内与历史对话均无 blog 格式 URL 先例，因此不得编造 URL、也不得假装已迁移。本批先清掉一个真实技术卡点：`check_site.py` 原先把**任何** `http` 开头的 `img src` 计入 `external_assets` 并按「零外部依赖」判红，导致拿到地址也换不上；现只对「白名单内 + `https://`」的两张存量原图豁免，`script` / `stylesheet` / 未登记站外图片仍一律判红。`check_asset_policy()` 新增迁移状态机——**换成 blog 外链后 `assets/` 下对应明文 jpg 必须同时删除，否则判红**（落实「不要直接在 GitHub 仓库明文」）；相对路径 + 明文仍在＝待迁移、外链 + 明文已删＝已迁移，两态都合法。7 组故障注入（含基线 / 单图迁移 / 完整迁移 3 组正向对照）全部符合预期，逐字节还原后两个检查器全绿。**`picks.html` 的 `img src` 与 `assets/` 两张 jpg 本批未动，仍停在待迁移态，只等站长给 blog 地址。**（2026-11-07 14:04 · 提交 `9d99612`；此句如实记录的是当批状态，迁移已于 14:43 由 `af606ed` 完成，见本日第一条）
- **04 避雷节事实纠正（站长 2026-11-07 明确要求「不要混淆」）**：原先写「在 Soul 瞬间广场因为帖子下的争论和不少人吵了起来，之后被举报封号」是错的。真实情况是：那条「瞬间」底下吵的是评论区那拨人自己，站长没有在那底下和谁吵；站长那阵子跟人起争执是在**私聊**里和别人，与那条帖子不是同一件事；**封号是更前面的一桩（大概 2017 还是 2018 年）**，这条动态是 2019 还是 2020 年，两件事不是一回事，不能串成因果。记不清的年份照写记不清，不代查、不补全。
- 标题、时间标签、正文（拆成两段）、管理员回复那段的归属说明、图注、边界说明、页脚说明全部同步。图注里「站长是当时在评论区参与争论、之后被举报封号的一方」改为「站长没有在这条帖子的评论区参与争论，封号是更早的另一桩事，与这两张图无关」。五页页脚与 `picks.html` 首屏「最后更新」统一为 2026-11-07。
- **顺手修一处历史自相矛盾**：页脚说明原本还留着「评论区截图与参与者昵称一律不转载」，与 11-06「原样留存两张截图」的决定冲突（当时漏同步），改为「原样留存、点击可放大、不点名不指认、不复述攻击性原话」。
- **两张原图可点击放大**：每张图包进 `<button class="shot-zoom">`（带 `aria-label`、`:focus-visible` 焦点框），点击后由纯内联 JS 建 `body > .lightbox` 全屏遮罩显示原图，点遮罩或按 Esc 关闭并恢复 `body.overflow`；图注加「点击图片可放大查看」提示。无外部依赖、无 JS 库，窄屏 padding 收紧到 12px。
- **素材链接规则写死**：站长要求「链接改为 blog 格式，不要直接在 GitHub 仓库明文，除非我明确表示明文，否则都使用 blog，此规则记录在 GitHub 仓库 README，写死规则」。已在扩展约定加规则原文，并把 04 节描述、结构树、零外部依赖说明一并同步。当前 `assets/` 两张 jpg 是站长 11-06 明确要求明文留存的历史例外，登记为**白名单 + 待迁移**：站长给出 blog 地址后立即换成 blog 格式链接、删掉仓库内文件并同步白名单。
- **配套机器强制**：`.github/scripts/check_site.py` 新增 `check_asset_policy()`，锁 ① README 规则原文 ② `assets/` 明文素材白名单 ③ 页面 `img src` 只能引用白名单 ④ 两张图的点击放大按钮与 lightbox 逻辑 ⑤ 旧的错误因果与事实纠正不得回流；任何一项不满足即退出码 1。按「新增校验必须注入故障」做了 **7 组故障注入，7/7 判红**，逐字节还原后全套检查恢复全绿。
- 验证：`check_site.py --no-remote` 通过（6 页全 OK、导航/页脚一致）、`check_readme.py` 通过（8 个外链全通过、占位符 0、表格列数 0）、无头 Edge + CDP 真渲染确认事实纠正文案、两个放大按钮、点开遮罩与 Esc 关闭均正常，截图无裁切无溢出。

**2026-11-06**

- **04 避雷节补上两张当年评论区原截图**：站长 2026-11-05 先要求「不转载」，11-06 改口「那 2 张截图，放新网站去吧」，按新指令执行。上一日 2026-11-05 记录里「不转载素材」那一条是当时的真实决定，**保留不改**，改动落在本条。
- 两图原样复制到 `assets/soul-2019-comments-1.jpg`、`soul-2019-comments-2.jpg`，未裁切、未改字，`img src` 走本地相对路径，不加载任何外部资源；新增 `.shots` 样式，窄屏（760px 以下）自动改单列，图片 `width:100%` 不撑破容器。
- 图注按站长强调的「**那个女生不是我**」写死口径：截图中的发帖人、评论者、所有头像与昵称都是当年平台上的其他用户，没有一个是站长本人；图中女性账号、女性头像同样不是站长；昵称显示为「我」的那条只是截图设备当时的登录账号标记，不据此指认身份。站长只被描述为「当时在评论区参与争论、之后被举报封号的一方」，**不点名、不指认任何账号**，也不复述评论里的攻击性原话。
- 04 节边界说明与节首说明同步从「不转载截图」改为「原样留存、只作现场留存不作事实认定」；README 页面清单、扩展约定、结构树一并同步。五页页脚与 `picks.html` 首屏「最后更新」统一为 2026-11-06。
- **检查器踩坑，如实更正**：两图用的是 `<img ... />` 自闭合写法，提交前实跑第二步 `check_site.py` **判红**「标签不配对: `</img>` 行 305 / 309 栈顶=figure」，退出码 1。上面最初写的「提交前两步检查退出码均为 0」是照前一日模板预写的，不是实测结果，现更正，不把没跑过的好结果留在记录里。
- 根因在检查器自身，不在页面：`HTMLParser` 遇到自闭合标签会回调 `handle_startendtag`，基类默认实现把「开标签 + 闭标签」各调一次；而 `img` 属于 `VOID_TAGS`，`handle_starttag` 里刻意不入栈，多出来的那次闭标签回调便拿真正的栈顶 `figure` 去对 `img`，造成误报。页面 HTML 本身合法，**不改页面去迁就检查器**。
- 修法：`.github/scripts/check_site.py` 显式覆写 `handle_startendtag` —— 空元素只走开标签，非空元素仍按「开 + 闭」配对，原有检查强度不退化。修复后两步检查退出码均为 0（README 8 个外链全通过、6 个页面全 OK）。
- 按「新增校验必须注入故障」的规矩做了 8 组验证：3 组好路径（合法自闭合 `img`、多个空元素自闭合、自闭合非空标签等价成对）全放行，5 组坏路径（显式写 `</img>`、`div` 错配、标签未闭合、自闭合非空标签错配、自闭合非空标签外层未闭合）全判红，0 组不符预期。

**2026-11-05**

- **`picks.html` 新增「04 避雷」节**，按站长要求贴在推荐区下方，不新增页面、不新增导航项。写 2019 年还是 2020 年（站长记不清）在 Soul「瞬间」广场与人争论后被举报封号、反馈后管理员在后台回复的那一句原话，以及如今男生搭讪／私聊女生要付费的观察；站长的判断「这算不算平台默认了男生就该为女生花钱，当舔狗，纵容舔狗经济？」按原话独立成段收录。
- 平台按站长确认点名 Soul；年份不代查、不补全。本节明确标为「个人经历与观察，非数据核查」：本站没有独立核实 Soul 当前的付费规则与举报处置规则，以 App 内实时显示为准；也不构成对该平台或任何群体的整体评价。
- **不转载素材**：站长提供的两张评论区截图没有上传、没有外链，参与者昵称与评论里的攻击性原话一律不写进页面；页面只引用平台管理员回复站长本人的那一句。
- 页面定位从「只放推荐」扩为「推荐与避雷」：`<title>`、description、eyebrow、`<h1>`、lede、meta 计数（新增「避雷 1 条」）、页脚说明同步；五页页脚「最后更新」统一为 2026-11-05。01–03 节仍只挂推荐，04 节不挂任何购买、注册或下载链接，挂 `id="avoid"` 供站外引用定位。
- 新增 `.avoid` 系列样式（danger 色系、引句块、三条可执行清单、边界说明），窄屏 padding 与 reduced-motion 沿用既有规则，没有引入外部资源。
- README 的页面清单、扩展约定（三节→四节）、结构注释与本节记录一并同步。
- 提交前本地跑完两步检查（README + 全部 HTML 页面），退出码均为 0。

**2026-11-04**

- **改写全部 41 个提交，抹掉旧提交里的第三方账号信息**：按站长要求用 `git filter-branch` 同时跑 `--tree-filter` 与 `--msg-filter`，把昵称、抖音号、用户主页链接、微信号、简介原文、粉丝与获赞数从历史中替换为「已抹除」字样。改写后复检：HEAD 可达的全部提交里 0 处残留，提交说明 0 处残留，本地对象库经 `reflog expire` + `gc --prune=now` 后 122 个 blob 全部干净；改写前后 HEAD 的文件内容一字未变（`git diff` 为空）。随后 `--force-with-lease` 强推覆盖 `main`。
- **但必须如实记下：强推没有真正抹掉服务端的数据。** 实测按旧提交哈希取原始文件，GitHub 仍返回 200 且内容含全部被抹字段——强推只把旧提交从分支上摘掉，对象在服务端仍可达，要彻底清除只能提 GitHub 客服工单或删库重建。「不保留存档备份」这句话在站点与分支层面已兑现，在 GitHub 服务端尚未兑现。
- 清掉 README 里两处指向被改写提交的哈希引用（哈希已不可达，留着等于给旧数据立路标）；本页其余记录只描述事件，不复述被抹字段。
- **第二次改写：只改提交说明，去掉指向失效哈希的引用**。第一次改写后复检发现站点文件与线上页面已无旧哈希，但**两条可达信息本身的提交说明里写着被摘除提交的哈希**（一条记 Actions 漏触发、一条记变更记录核对），而那两个被指向的旧提交内容里仍含被抹字段——GitHub 会渲染提交说明，这等于留了个入口。用只带 `--msg-filter` 的改写把这两处哈希换成「（哈希已失效）」，改写后 HEAD 的树对象与改写前完全相同（`d567b64`），内容一字未动。复检结果：42 条可达提交的说明中不再有任何指向孤立哈希的引用，站点文件同样为 0；历代累计 48 个孤立哈希仍在 GitHub 服务端缓存中可达（本站无法清除），但已无任何站内入口。站长已选择接受这一层残留，不再走删库重建或客服工单。
- **改写后再次强推**（`--force-with-lease` 带完整预期哈希），CI 四步与 Pages 部署全绿。
- 改写前的完整历史已打包成本地备份文件（放在站点目录之外，未被提交），**该备份里仍含被抹字段**，是本次不可逆操作的唯一回滚路径；站长确认无需回滚后可删除。
- **《捞女游戏》补上手机端入口**：站长给的短链解开来是 TapTap 的移动端页（厂商同为前方工作室，页面自述「Steam 移植」）。卡片标题仍写原名《捞女游戏》，「关于名字」里补一句交代：TapTap 那边挂的是改名后的《情感反诈模拟器》，本站正文不跟着改。落地用的是**去掉分享参数**的正规地址——原短链带着分享归因参数，挂上去就成带归因的推广链了；两个按钮一律 `nofollow`。
- **手机端价格没有代填数字，如实写明原因**：TapTap 页面印着「首两周仅需 29 元，第一章免费体验，付费后一次性解锁全部内容」，但同页标的上线日期是 2026-07-16，按这个日期推算「首两周」早已过完而页面没改口，所以那个 29 元现在作不作数本站确认不了。页面上只保留能确认的部分（第一章免费、往下要付费、包体 1.47 GB、16+），其余交给商店页实时显示。
- 新增约定：同一款产品的多平台入口挂同一张卡、不另开条目，否则「站内唯一一条」这类计数说法当场失真；平台标价一律不抄。02 节小标题与页首计数同步为「付费内容 1 款 · 2 个入口」。
- 两个按钮改由 `.ctas` 弹性容器排布（窄屏整行堆叠、间距 10–12px），新增 `.cta.alt` 描边样式与 `.cnote2` 说明块；`.buy` 内长 token 用 `word-break` 兜住，避免 `share_id` 这类字面量在 320px 撑破卡片。
- **撤掉「站长推荐关注」整节，改为「抖音推荐」**：原列的两个抖音账号按站长要求整条删除，页面上不再出现账号主页、昵称、抖音号与联系方式；取而代之的是一条视频《认识女生的渠道排名从行到拉2.0》，播放按钮与标题都指向 `v.douyin.com` 分享链接，标签照原样收录（# 干货分享 # 直男必看 # 恋爱技巧）。收录理由只依据标题与标签，视频正文未逐条核对——页面里已把这句写进「为什么挂这条」，不装作看过全片。
- **新增「关于本节此前的内容」说明框**：写明已删除、不保留存档备份，并给希望被推荐或曝光的人指路到仓库 Issues（先用 API 实测 `has_issues: true`、仓库公开，链接确认可用才写上）。
- **一并删掉的死代码**：`picks.html` 里账号列表那套 `.follows` / `.pname` / `.fmeta` / `.accts` / `.flink` / `.fn` / `.fsrc` 样式（换成一条 `.note`），以及 `rules.html` reduced-motion 块里迁移时遗留、页面上已无对应元素的选择器 `.flink`。
- **两条边界如实写下，不粉饰**：①「不保留存档备份」只在站点内容层面成立——仓库是公开 git 历史，删除前的版本（含一个对外微信号）仍能从旧提交里翻出，本轮没有改写历史，改写要强推且不可逆，未经站长同意不做；②下方 2026-11-02 与 2026-10-31 两段的原文里实名写着被删账号的昵称、抖音号与微信号，为兑现「不留存档」已作脱敏，事件本身一条没删。
- **修掉上一轮的排版缺陷**：CI 扩展那组条目缺日期小标题，直接裸挂在 `## 变更记录` 下面，已补为 `**2026-11-03（三）**`；「按时间倒序…」一句原本夹在两个日期小节之间，已移回章节开头。
- 五页页脚「最后更新」由 2026-10-31 统一改为 2026-11-04；`picks.html` 的 `<title>`、description、lede 与 meta 计数同步为「相关视频 1 / 付费推荐 1 / 抖音推荐 1」。
- 提交前本地跑完两步检查（README + 六个 HTML 页面），退出码均为 0。

**2026-11-03（三）**

- **CI 检查从 README 扩展到五个 HTML 页面**：新增 `.github/scripts/check_site.py`，工作流改名为「站点检查」并拆成两步，`paths` 增加 `*.html`。共 12 项检查，含零外部依赖、`target=_blank` 必带 noopener、内链文件存在性、跨页导航与页脚一致性、`.nojekyll` 存在、窄屏最长不可断词超 226px 预算即告警。
- 接入前先用故意写坏的探针页验证检查器确实会报错：命中 12 类问题（缺 DOCTYPE/lang/title/noscript/reduced-motion、占位符、外部 script 资源、缺 noopener、内链指向不存在文件、643px 溢出词、404 外链、导航集合不一致），退出码 1。真实五页为 0 问题。
- 过程中修掉脚本自身两个 bug（栈属性名 `p.st` 应为 `p.stack`、探针文件因整条命令被删除保护拦下而没生成）。**关键设计修正**：首版把抖音链接的 404 判为死链，会让 CI 永久红——改为按域名列入「无法自动验证」，不计失败，并说明只能人工在 App 内确认。
- 「CI 检查失败了怎么修」下新增「Actions 没触发怎么办」：先给两步排除配置问题的方法（查 workflow 文件的 paths 列表、查提交的改动清单），再给四条按成本排序的处理——本地自测、网页 Run workflow、重新推送（并指出**空提交不会触发**，因为 paths 过滤要求本次推送真的改到列表内文件）、以及靠每周一的定时复跑兜底可以不管。
- 新增「CI 检查失败了怎么修」小节（三类告警各自修法、状态码区分、本地自测命令、Actions 页面中文指路、重跑方式、不要绕过检查）。
- 实测记录：仅改 `README.md` 的一次推送未触发本工作流（同一次推送的 Pages 部署正常），疑似 Actions 一次漏触发；另确认用 API 手动触发会返回 404，因为推送令牌只有 `repo` 权限、缺 `workflow` 权限，须在网页上点 Run workflow。
- 本节写作过程中检查器第三次抓到我裸写待办标记字面量，已用反引号修正并本地复跑通过。
- 新增「CI 检查失败了怎么修」小节：三类告警（占位符、表格列数、外链）各自的修法、按状态码区分真失效与临时抖动、本地先跑一遍的命令、在 GitHub Actions 页面看失败详情的中文指路、以及重跑方法。明确写上不要用 `[skip ci]` 绕过。
- 写这一节时检查器又抓到我一次：解释「裸写的 `TODO` 会报错」时自己把它裸写了，第三次踩同一个坑。已用反引号修正，本地复跑退出码 0 后才推送。
- 检查器上线后**立刻抓到自己写的 README**：变更记录里用裸文字写了 `TODO` 和 `example.com` 这两个词，被规则命中。这不是误报——讨论字面量时本就该用反引号，已改。顺带把脚本从 `tools/` 移到 `.github/scripts/`：Pages 会排除 `.github/` 但会发布 `tools/`，原位置会让脚本变成公开可下载的静态文件。
- CI 首跑失败的根因是判定过严：从 GitHub runner 访问 github.com 常被回 403，我把 403 也算作死链。现改为 401/403/429 记为「疑似限流/拒绝机器人」的警告、不计失败，404/5xx/超时/解析失败才算死链，并加了重试。

**2026-11-03（二）**

- 新增 `.github/scripts/check_readme.py` 与 `.github/workflows/readme-check.yml`：自动检查 README 的占位符/待办标记、Markdown 表格列数一致性、外链可达性；`push`/`pull_request`/`workflow_dispatch` 触发，并每周一 01:00 UTC 定时复跑一次以发现链接腐烂。本机或内网地址（`127.0.0.1`、`localhost`）自动跳过。
- 反引号内的示例地址（如说明用的 `https://用户名.github.io/仓库名/`）不视为待替换占位符、也不去探测——首版把这两类都误判为问题，已修正。
- 用一份故意写坏的样例验证过检查器确实会报错：命中 `TODO`、`example.com`、两处表格列数不符、一个 404 外链，退出码 1；真实 README 为 0 问题、退出码 0。
- 检查器自身也修过两处 bug：Windows GBK 控制台打印 `✓/✗` 崩溃（改为强制 UTF-8 输出）、表格检查里元组解包顺序写反。
- **注意**：CI 从 GitHub 执行环境发起，链接通过不代表中国大陆可访问。

**2026-11-03**

- **README 改为移动端友好的单列条目**：`## 页面` 原为 3 列宽表，最窄档余量仅 43px，且 GitHub 不为 markdown 表格提供横向滚动容器（已翻查页面全部样式表确认，只有源码视图的 `.blob-wrapper{overflow:auto}`）。现改为每页一条的堆叠条目，按渲染后文本测量最长不可断词 143px，320px 档余量 145px。注：GitHub 会过滤 README 中的 HTML/CSS，真正的 CSS 卡片布局在 README 里渲染不出来，故采用单列条目这一等价做法。
- README 顶部新增醒目链接行（线上站点 + 仓库页渲染版）与一行提示，引导读者不要从 Pages 地址读纯文本 README。
- README「部署」小节新增引用块，说明 Pages 上的 `README.md` 是纯文本不渲染、看表格请去仓库页；并把两处 `https://<user>.github.io/<repo>/` 占位模板换成本站真实地址（占位符容易被读者照抄）。核查后 README 内 3 个真实超链接均可访问，无失效链接。
- **本变更记录自身也曾不完整**：对照提交历史核查后发现 9 次提交没有对应条目（建站、首页视频卡接入原链接、`references` 附录页建了又撤、改回一页一条、双向约定曾补第四条视频、关键词式标题与分享标签、描述补关键词、推荐卡移动端优化、关注列表改可增长），且最新小节日期写成 11-02 而对应提交实为 11-03。均已补齐修正，共 29 次提交全部有记录。
- **修复 `rules.html` 手机端导航未生效**：下拉菜单的窄屏样式（`.navbtn`、`.nav{display:none}`、`.navtoggle:checked ~ .nav`）被误插进了 `@media (prefers-reduced-motion: reduce)` 块，而不是 `@media(max-width:760px)` 块，导致手机上看到的仍是会换行的胶囊排，下拉只在开启「减少动态效果」时才出现。根因：插入时用 `index('@media(max-width:760px){')` 定位，而该页此前已有一条同名的 `.vcard` 单行窄屏查询排在前面，插入点因此错位。
- 顺带清掉同一次操作留下的**嵌套重复 `@media`** 与一个**空的 `@media(max-width:760px){}`**，并把 reduced-motion 块里失效的 `.entry .play` 等死选择器换成实际存在的项。
- **恢复被误删的「共勉」块**：上一轮用索引切片移除集美视频卡时，删除范围从该卡一直吃到后面的 `.close` 块，结尾句「只要有着共同的目标…」整段丢失。七条守则本身完好。
- 五页统一复查：`@media(max-width:760px)` 各 1 块、无空块、无嵌套、下拉样式位置正确、reduced-motion 块干净、大括号配平。
- **教训**：上一轮验证「下拉是否存在」只查了字符串在不在文件里，没查它落在哪个媒体查询，因此报了「全部通过」的假结果。此后校验改为按媒体查询分块解析再判定归属。

**2026-11-02**

- **站长推荐关注曾改为「按人列条目」**：新增第三个抖音账号后，经站长实测确认它与第二个账号是**同一人的大小号**，于是不再并列成三个博主，而是合并为两条「人」条目，同一个人的多个账号挂在该条下的 `.accts` 行里（标注主号 / 小号）。昵称与数据取自站长提供的主页截图。（该节已于 2026-11-04 整节删除，本条按「不留存档」原则脱敏，事件本身保留。）
- 该条当时同时如实标出：两个账号均带变现入口（主号橱窗带货、小号微信咨询投稿），与本站「别为钱买单」的立场存在张力。IP 属地与年龄性别标记虽是主页公开信息，仍一律不转载。
- 导航标签「防骗钱指南」→「防骗指南」（见下方 11-01 续条）之后，五项全为四字。

**2026-11-01（续）**

- **导航标签「防骗钱指南」改为「防骗指南」**，五项全部四字对齐：溯源核查 / 防骗指南 / 行动守则 / 双向约定 / 站长推荐。共替换 11 处（五页导航与页脚、404 页链接）。页面自身的 `<h1>`「怎么防止自己被骗钱？」与 `<title>` 未改——那是文章标题不是导航标签，且更完整的表述利于搜索。
- 本条同时解决了上方 2026-10-31 记录中「仍是唯一不齐项，尚未处理」的待办。历史记录按原样保留，未回改。

**2026-11-01**

- **撤下「一些集美的抽象私信」视频卡**（原挂 `rules.html`）。原因：站长回忆该视频可能已下架，而**本站无法核实**——抖音分享页对任意视频 ID（含故意编造的不存在 ID）都返回同一个通用壳标题，验证手段无效。核查站挂一条自己确认不了的链接比少一条推荐更糟，故先撤；若在 App 内确认仍在线，可一次提交放回。同时清除失效的 `.vcard` 样式。
- **窄屏导航改为纯 CSS 下拉菜单**：隐藏 checkbox + `:checked ~ .nav` 实现，不依赖 JavaScript，禁用 JS 仍可展开；桌面端保持胶囊行不变。下拉项高约 49.9px、菜单按钮约 46px，达 44px 触控标准。
- **修复导航被误插分隔符**：补页脚链接的正则先匹配到导航里的 `<a href="./expectations.html">双向约定</a>`，把 ` ·` 插进了 `index` / `anti-scam` / `rules` 三页导航（用户截图指出）。已全部清除，并加校验断言防复发。
- **清理窄屏块残留**的旧 `.nav{gap:8px 6px}` 规则。

**2026-10-31**

- 建站：首页「一句婚恋数据的溯源核查」+ 防骗钱指南 + 行动守则 + 双向约定四页上线，Pages 指向 `main` / 根目录。
- 首页视频卡接入原视频链接：播放按钮、标题、「在抖音观看原视频」文字链三处指向抖音短链。
- 曾新建 `references.html`「资料库」附录页并加为第五个导航项，作为唯一资料增长点；**用户否掉该方案后撤销此页**，导航退回四项。此后一度把推荐类区块堆在首页，也已被撤销。
- 撤销资料库后改为「一页一条视频」挂在各专题页末尾；期间双向约定页曾补上第四条视频（「大龄剩女能有啥筹码」），该条随后作为归属不成立撤下。
- 四页 `<title>` 改为关键词式结构（AAAA-BBBB-CCCC）并控制在 30 字内，补 `og:*` 与 `twitter:card` 分享标签；首页 description / og:description / twitter:description 三处补入《捞女游戏》关键词。
- 推荐卡移动端优化：meta 信息拆成独立标签、价格单独成行并放大、窄屏下按钮改为整行块级。
- 「站长推荐关注」曾从单行 `.follow` 改为可增长列表 `.follows`（一条一个 `<li>`），以容纳第二个抖音账号；随后整体迁入 `picks.html`。
- 导航标签「推荐」改为四字「站长推荐」，与其余项对齐。注：「防骗钱指南」为五字，仍是唯一不齐项，尚未处理。
- 站长推荐关注填入真实昵称（两个抖音账号，昵称已按 2026-11-04 的不留存档原则从本记录移除）并调整顺序；昵称由站长提供的主页截图读出，抖音侧无法程序获取。
- 新建 `picks.html`，把此前堆在首页的付费推荐与关注账号迁出；首页恢复为六节，仅保留「同一说法的其他版本」（属核查论证证据，非推荐）。
- 撤下两条归属不成立的视频卡：「73 天闪离分 1500 万房产」讲的是婚后共同财产分割，与防骗钱指南讲的恋爱期借款/赠与是两套法律规则，并列会与本页「520、1314 属赠与不可追回」矛盾；「大龄剩女能有啥筹码」与双向约定「两个独立灵魂互相吸引」的主张相反。两处均删除，未用改措辞的方式保留。
- 补齐 CSS 层 `prefers-reduced-motion` 降级（此前只在首页 JS 里处理滚动数字与条形图，渐显动画与另三页未降级，且曾误报为已完成）。
- 修复第 4 条守则小标题与正文重复（原文该条仅一句，套模板配小标题导致复读）。
- 品牌状态点由橙红改为绿色 `#2f8f5b`（红色易被读作「站点已关闭」）；核查/警示语义的橙红保留。
- 为仓库 About 补上 Website 链接；新增 `.gitignore` 忽略 `*.txt`/`*.log`。
- 修复窄屏标签串溢出：标签间原用 `&nbsp;` 分隔，等于锁成不可断整体，320px 下撑破；改为各标签独立元素 + `flex-wrap`。

**过程中出现并已修正的失误**

- 8 个诊断用 `.txt` 因写在站点目录内被 `git add -A` 一并提交并公开上线，已删除并加 `.gitignore`。
- 一次脚本切片起点在终点之后使 `str.replace('', x, 1)` 把 CSS 插到 `<!DOCTYPE html>` 之前（会导致怪异模式与顶部乱码），已定位并清除 1149 个杂散字符。
- 校验脚本两次给出假结果：正则只抓带 class 标签后紧跟的文字，漏掉嵌套子元素，报出「0 项风险」的假干净；另一版栈内存元组却与字符串比较，导致所有闭合标签误报不匹配。均已修正，结论改为按结构、字节与规则原文复核。

## 归档 · English README.en.md

## Changelog

In reverse chronological order, including items that were done wrong and then fixed, recorded truthfully.

**2026-12-01** (code commit `8d8e028`, 2026-12-01 02:50)

- **Fixed unclosed tag in the friend-links area causing Site Check CI failure**: GitHub notified that "Site Check" #30 / #31 failed. Root cause: `54ba698` inserted `<section id="friend-links">` when changing the friend links to vertical layout but omitted `</section>`; `check_site.py` reported unpaired `</body>` / `</html>` tags and unclosed `<section>`; the en/ja/ko generated pages copied the same defect from the source page via `i18n_build.py`. Fix: add `</section>` to the Chinese source page and rebuild the 18 generated pages. All four gates are green; after fault injection removing the closing tag, `check_site` flagged red, and restoration passed.

**2026-11-17** (code commit `448701e`, 2026-11-17 22:57)

- **Integrated Google AdSense (site owner instruction: "My other sites also push ads")**: idempotently inserted the `google-adsense-account` meta tag (ca-pub-5270311938787209) and `adsbygoogle.js` before `</head>` in the six Chinese source pages; the 18 en/ja/ko generated pages were rebuilt by `i18n_build.py` (the tag has no Chinese strings, passes through with the template, and the i18n dictionary has zero changes). `check_site.py`'s "zero external dependencies" check added a single whitelist entry `pagead2.googlesyndication.com`—the ad script is a content-monetization exception, while other external scripts remain flagged red. `check_site` / `check_promo_modal` / `check_readme` / `i18n_verify` all green; Auto Ads is a host-level switch, and after approval it will automatically serve on all 24 pages in four languages; if there is overlap, use "Excluded areas" to avoid it.

**2026-11-16** (code commit `97cb6ad`, 2026-11-16 21:16)

- **Fixed English page top navigation wrapping and overflowing over the site name (site owner: "The en version's top nav bar has overflowed, but the Chinese, Japanese, and Korean versions don't")**: the English site name `Dating Data Fact Check` + five nav items (of which `Mutual Expectations` / `Owner's Picks` / `Rules of Action` are all longer than their Chinese/Japanese/Korean counterparts) has a natural width of about **959px**, while the `.wrap` content area is only **896px** (940 − 44 padding); the extra 63px makes the flex container squeeze the nav into two rows, with the first row at `top=-12px` **overflowing upward and covering the site name**; Chinese/Japanese/Korean are 714 / 870 / 826px respectively and fit, so only English breaks. Fix: add a rule **effective only at English desktop width (min-width:761px)** in the CSS constants of the generator `i18n_build.py`—widen the header container to 970px, nav item `padding:7px 13px → 7px 6px`, nav `gap:4px → 2px`, site name `gap:10px → 6px`, total compressed to about 907px < 926px container; and add `height:auto;min-height:60px;flex-wrap:wrap` to the header as a fallback—in case the copy gets longer in the future, it will only **gracefully wrap the nav to a second row** (header grows automatically, first row's `top` stays positive), no longer covering the site name. The other three languages are visually unchanged.
- **Machine enforcement**: `i18n_verify.py` added an assertion for the six source pages, "must retain the English header anti-overflow rule," and fault injections increased from 25 to **26 sets** (adding "change English nav padding back to 13px"), and this set must hit its own assertion. The change is only in one place in the generator's CSS constants; `--inject` flowed back to the six source pages and rebuilt 18 pages; the two assertions for `--inject` idempotence and byte-for-byte sync between generated pages and generator remain all green.
- **Verification**: headless Edge + CDP tested four languages × six pages × 16 width steps (1440→320)—before the fix, the English index/anti-scam/rules three pages had `rows=2` and `liTops=[-12,32]` at 1440; after the fix, all 12 page scenarios had `rows=1` and `liTops=[10]` at 1440, consistent with Chinese/Japanese/Korean; at 940px and 860px the header grew to 84 / 75px per the fallback rule, with the nav on a single line and no text overlap; `check_site` / `check_promo_modal` 11/11 / `check_readme` / `i18n_verify` all green. The screenshot `D:/WorkBuddy-Cache/shots/factcheck-nav/en-1440-head-2x.png` visually confirms five items on one line with no overlap.

**2026-11-16** (code commit `ff1457f`, 2026-11-16 15:23)

- **Added four languages: Chinese, English, Japanese, Korean (site owner instruction: "Add Chinese, English, Japanese, and Korean; note that the mobile version shows CN, EN, JP, KR, and it's recommended to make a separate click-to-expand menu")**: implemented per the site owner's confirmed "copy the Korea-fan site · complete four languages" plan—no online machine translation, the six Chinese pages are the sole source of copy, `scripts/i18n-data.tsv` contains **465 entries** of Chinese original → en/ja/ko translations (about 13,400 characters), and `scripts/i18n_build.py` generates 6 pages each in `en/`, `ja/`, `ko/`, for **18 complete independent HTML pages**. Generated pages come with localized `html lang`, `canonical`, `og:url`, and `og:locale`, all on-site resources carry `../`, they are readable with JS off, URLs can be shared individually, and there are zero external dependencies.
- **Language switcher**: `<details class="lang-switch">` is pure CSS click-to-expand, showing `中文 / English / 日本語 / 한국어` on desktop and **`CN / EN / JP / KR` on mobile (≤640px)**; long names are visually hidden with `clip:rect(0,0,0,0)` but retained for screen readers; the current language is highlighted with `is-current` + `aria-current`. Each of the six Chinese pages gained 4 hreflang entries; the menu is only links, and the Chinese source pages do no runtime translation.
- **Three layers of supporting machine enforcement**: `scripts/i18n_verify.py` performs pure-function assertions (dictionary, menu, byte-for-byte sync of 18 pages, SEO localization, `../` paths, residual Chinese original text, Chinese strings inside scripts); **25 sets of targeted fault injections** must each hit the error from its own assertion (not be caught by the "out of sync with source page" fallback); it also verifies `--inject` idempotence and that the generator automatically adds 9 localized head tags when the source page lacks a canonical. CI gained two steps: run the validator, and after rebuild `git diff --exit-code -- en jp ko`; push trigger paths were extended with the four language directories, dictionary, builder, and validator. A new `.gitattributes` locks line endings to LF, preventing Windows `core.autocrlf` from causing false red flags on whole pages in Ubuntu CI.
- **Verification**: `check_site.py --no-remote` all green on six pages, `check_promo_modal.py` 11/11, `i18n_verify.py` all green (VERIFY / GENERATOR / INJECT / SELF-TEST 25/25), rebuild zero diff; headless Edge + CDP **13 real rendering scenarios** (1440px desktop + 320px mobile, Chinese/English/Japanese/Korean, five content pages and 404), all with no horizontal overflow, click-to-expand working, collapsed mobile state showing only short codes, and round-trip navigation from clicking EN on a Chinese page and CN on a translated page all landing on the correct pages with `html lang` / highlighting in sync; screenshots visually accepted.
- **Items done wrong and then fixed, recorded truthfully**: ① the `404.html` Chinese source page originally had no canonical / `og:*`, and the generator only "replaced existing" without adding, so the three 404 translated pages were flagged red—changed to automatically add localized metadata before `</head>` when tags are missing, leaving the source page untouched; ② the first line of the `--inject` menu template came with 4 spaces, so each run added another layer of indentation on top of the original, and the file kept changing (not idempotent)—changed the template's first line to have no indentation and did one-time indentation normalization, with a new idempotence assertion + fault injection in the validator; ③ early fault injections used bare URLs for replacement, which hit the earlier hreflang lines first and were only incidentally flagged red by "rebuild out of sync," meaning that assertion was never actually verified—changed to precise tag replacement and added a "must-hit error substring" to each fault set; ④ at 320px the newly added language button squeezed the site's existing "Menu" button into two vertical rows—set both buttons to `flex:none` so only the brand name shrinks; ⑤ the overlay dropdown in the 404 page's centered card covered the large `404` number—changed to take up document flow and push content down when expanded, with `overlaps404Number: false` measured on both desktop and mobile; ⑥ see `CHANGELOG.md` and `PITFALLS.md` for the full text.
- **Not pushed in this batch**: the "Douyin → TikTok" translation fix in the other repository `a-reason-for-korea` has been committed locally (`19b1330` / `69afbb7`); both this repository and this batch were **committed locally only, not pushed**, pending the site owner's decision.

**2026-11-13**

- **Changed the popup line to a promotional tone (site owner 2026-11-13: "Not a note this is, ok? More precisely, it's about promoting the site owner's third website")**: `promo-modal.js`'s `notePrefix` was changed from "Note · This is the site owner's third new website:" to "By the way, let's promote the site owner's third website:"; the link text and href were left untouched (still clickable, still pointing to `a-reason-for-korea`), and `?v` was bumped to 4. The checker `check_promo_modal.py`'s `NOTE` constant was synchronized to the promotional sentence, and a **new reverse assertion** was added: if the visible text after stripping comments contains "note" anywhere, it is flagged red; fault injections increased from 10 to 11 sets (adding "revert to note wording"), 11/11 flagged red, main check all green.- **Added a missed note along the way**: the previous batch `ec27981` (removing the 15-minute cooldown, popup on every home page refresh) only changed code and the checker, while this README's rule section still said "pops only once per browser within 15 minutes / localStorage records the open time"—corrected to "no cooldown of any kind," and the old wording no longer appears in the rule section.
- **Added the "New Site Announcement" popup to the home page (site owner: follow the logic of shuangxiugou's home page popup and make one for the third new site too)**: added `promo-modal.js` (zero dependencies, self-injects styles and DOM), and `index.html` carries `?v=1`. Spec: auto-pops 800ms after load, **locked for 5 seconds** (clicking × during this period only shakes, does not close), time-up prompt "Click the × in the upper right to close"; **can only be closed by pressing ×, clicking the blank overlay or pressing Esc does not close it**. The copy revolves around this site's source-tracing fact-check stance (mark numbers whose sources cannot be found, attach sources and sample definitions for what can be verified, and keep the habit of "asking first"), and, as requested by the site owner, notes "This is the site owner's third new website." A 15-minute cooldown, focus management, and `prefers-reduced-motion` fallback were all provided.
- **Supporting machine enforcement**: added `.github/scripts/check_promo_modal.py` (spec assertions + 8 sets of fault-injection self-checks), attached to the "Site Check" workflow; push trigger paths extended with `*.js`, so CI runs even when only the script itself is changed. The popup rule section in this README and the Changelog were updated in sync.
- **Verification**: the two existing checkers `check_site.py --no-remote` / `check_readme.py` all green, the new checker's 8/8 fault injections flagged red; headless Edge + CDP confirmed that within 5 seconds clicking × / the overlay / Esc all fail to close and only clicking × after 5 seconds closes it, with screenshots on desktop and 390px narrow screen visually accepted.

**2026-11-07**

> This day is in reverse chronological order: the top entry is the final state. The entries kept below are process records from the period when "blob was misheard as blog," preserved truthfully without rewriting history; the on-site directory migration implemented at that time has been reverted by this batch.

- **Corrected the mishearing: the material is blob, not blog; the two images changed to `.enc` ciphertext + browser-side local decryption (site owner pointed it out at 15:39)**: the site owner provided a screenshot of the "photo Easter egg" in `why-shuangxiugou.html` and an address starting with `blob:`, explicitly saying "I said blob as blog." The previous three rounds had misheard blob as a directory name, repeatedly asked for the address, finally moved the files from `assets/` into an on-site directory, and even wrote the wrong rule into the README—all of which this batch reverts. Now redone according to the reference page mechanism: both plaintext jpgs and that on-site directory are removed entirely, replaced by two ciphertext containers `assets/soul-2019-comments-{1,2}.jpg.enc` (PBKDF2-SHA256 210,000 iterations + AES-256-GCM, generated by `scripts/encrypt-shots.mjs` from the off-repository backup directory with a round-trip self-check); `picks.html`'s `<img>` writes only `data-enc`, not `src`; added `shot-vault.js` to fetch the ciphertext, decrypt locally into a Blob, and use `URL.createObjectURL` to generate a `blob:` address written into `img.src`. No directly openable static image addresses appear in page source code, the repository, or the network panel. The plaintext originals remain in the off-repository `factcheck-素材备份/`, and `.gitignore` blocks plaintext material extensions and the on-site directory.
- **Decryption failures are not silent**: `#shots-grid` is hidden by default and only expands when both images decrypt successfully; `#shot-status` shows progress / red failure text, and on failure the already-created blob URLs are revoked. The lightbox has an `if(!src)return;` guard so clicking before decryption does not pop up an empty box; the `<noscript>` fallback explains that JavaScript must be enabled for the images.
- **Rules and assertions in both repositories changed back to blob**: this README's extended conventions, structure tree, and local preview instructions; the other repository `shuangxiugou`'s README "Material Link Rules" and `verify.mjs` §22 (adding §22a2 to lock "the current rule must not retain the blog claim"). This repository's `.github/scripts/check_site.py` `check_asset_policy()` was rewritten from a "migration state machine" into a blob-chain check: README rule text verbatim + no blog residue in the current rule, zero plaintext materials in the repository, valid version/algorithm/iteration/base64 fields of ciphertext containers with matching names, all page `img` tags writing only `data-enc` with no static image URLs, `shot-vault.js` really using `URL.createObjectURL` with matching passphrases on both sides, click-to-enlarge and no regression of factual corrections; the whitelist for http images in `Parser` was completely removed.
- **Verification**: `check_site.py --no-remote` all OK on 6 pages, `check_readme.py` all 8 external links passing; headless Edge + CDP real rendering confirmed both `img.src` start with `blob:`, decoded dimensions 1080×2280 / 750×1334, grid expanded with status cleared, click-to-enlarge lightbox image loaded successfully, Esc closed it; screenshots visually confirmed no broken images, no empty boxes, no overlap. **22 sets of fault injections** (including 4 positive controls) all met expectations, and after byte-for-byte restoration the checkers in both repositories returned to all green; the other site's password-protected verify was all green on 1453 items.
- **Honest stance**: writing the decryption passphrase in `shot-vault.js` amounts to making it public; this scheme only solves "no plaintext lying in the repository, no static image addresses exposed on pages," not access control; the two images in Section 04 are publicly preserved evidence with no Star gate. (2026-11-07 16:14 · commit `19c8a8d`)
- **The two original images actually switched to blog-format links (implemented after the site owner's 14:33 follow-up)**: the site owner pointed out, "When I open it, it's still `assets/soul-2019-comments-1.jpg` and `-2.jpg`—what did you do?"—a truthful recap: the previous two batches only changed the README rule text and `check_site.py` (paving the way for the link change), and **not a single character of `picks.html`'s `img src` was touched**; midway, an on-site `/blog/` approach was tried and then withdrawn by itself on the grounds that "the files are still in the repository, conflicting with the rule," leaving things half done. This batch implements it on the site where the site owner provided `picks.html`: both `src` were changed to full https `https://dujeongil-galaxy.github.io/dating-data-factcheck/blog/soul-2019-comments-{1,2}.jpg`, the material files were moved from `assets/` to `blog/`, and the old plaintext paths deleted; outdated expressions in the README such as "pending migration / do not fabricate addresses yourself" were updated to the actual implemented form, while the rule text itself was retained. `check_site.py` was correspondingly tightened to "must be migrated": reverting to `./assets/` relative paths, links not containing `/blog/`, non-https, plaintext resurfacing in `assets/`, unregistered material appearing in `blog/`, not both images migrated, or the README rule deleted are all flagged red; all 7 fault injections were flagged red, and after byte-for-byte restoration both checkers were all green. **The trade-off is recorded truthfully**: the files are still hosted under the `/blog/` path of this GitHub Pages site (just no longer the `assets/` plaintext path); if the site owner wants to leave GitHub entirely, an external blog / image-hosting address is still needed, at which point just change `src` and delete the `blog/` files. (2026-11-07 14:43 · commit `af606ed`)
- **Prerequisite refactoring for the blog material link migration (earlier in that batch)**: at 13:53 the site owner pointed out that the two live images were still `assets/...jpg` rather than blog links. Confirmed it was not a case of "not knowing which two"—they were the two in Section 04 of `picks.html`; the sticking point was the **blog destination address**: none of the 9 public repositories under the account had a blog site, 5 candidate URLs including `dujeongil-galaxy.github.io/blog/` all returned 404, and there was no precedent for a blog-format URL either on-site or in past conversations, so no URL could be fabricated and no pretense of migration was allowed. This batch first cleared a real technical blocker: `check_site.py` had counted **any** `img src` starting with `http` into `external_assets` and flagged it red under "zero external dependencies," meaning that even with an address obtained it could not be swapped in; now only the two existing original images "in the whitelist + `https://`" are exempted, while `script` / `stylesheet` / unregistered off-site images remain flagged red. `check_asset_policy()` gained a migration state machine—**after switching to a blog external link, the corresponding plaintext jpg under `assets/` must be deleted at the same time, otherwise it is flagged red** (implementing "no plaintext directly in the GitHub repository"); relative path + plaintext still present = pending migration, external link + plaintext deleted = migrated, both states are legal. 7 fault injection sets (including 3 positive controls: baseline / single-image migration / full migration) all met expectations, and after byte-for-byte restoration both checkers were all green. **`picks.html`'s `img src` and the two jpgs in `assets/` were untouched in this batch and remained in the pending-migration state, just waiting for the site owner to give a blog address.** (2026-11-07 14:04 · commit `9d99612`; this sentence truthfully records the state of that batch; the migration was completed at 14:43 by `af606ed`, see the first entry of this day)
- **Factual correction in Section 04 warnings (the site owner explicitly requested "don't confuse them" on 2026-11-07)**: the original statement "in Soul's Moment Square, I got into arguments with quite a few people over the dispute under a post and was later reported and banned" was wrong. The real situation: the people arguing under that "Moment" were the commenters themselves, and the site owner did not argue with anyone there; the site owner's arguments around that time were with others in **private messages**, a different matter from that post; **the ban was an earlier incident (probably 2017 or 2018)**, while that post was from 2019 or 2020—the two are not the same thing and cannot be strung together as cause and effect. Write "can't remember clearly" for years that cannot be remembered; do not look them up or fill them in.
- The title, time tag, main text (split into two paragraphs), the attribution note on the admin reply paragraph, image captions, boundary notes, and footer notes were all updated in sync. The caption "The site owner was the party who participated in the argument in the comment section and was later reported and banned" was changed to "The site owner did not participate in the argument in this post's comment section; the ban was an earlier, separate matter and has nothing to do with these two images." The "Last updated" on the five pages' footers and on `picks.html`'s first screen was unified to 2026-11-07.
- **Also fixed a historical self-contradiction**: the footer note still had "comment-section screenshots and participants' nicknames are never reposted," conflicting with the 11-06 decision to "preserve two screenshots verbatim" (a missed sync at the time); changed to "preserved verbatim, clickable to enlarge, no naming or identifying, no repeating offensive original remarks."
- **The two original images are clickable to enlarge**: each image is wrapped in `<button class="shot-zoom">` (with `aria-label` and a `:focus-visible` focus ring); clicking builds a `body > .lightbox` full-screen overlay via pure inline JS to show the original image, clicking the overlay or pressing Esc closes it and restores `body.overflow`; the caption adds the hint "Click the image to enlarge." No external dependencies, no JS libraries, and narrow-screen padding tightened to 12px.
- **Material link rule written in stone**: the site owner requested "change the links to blog format, don't put plaintext directly in the GitHub repository; unless I explicitly say plaintext, use blog for everything; record this rule in the GitHub repository README, write the rule in stone." The rule text was added to the extended conventions, and the Section 04 description, structure tree, and zero-external-dependency note were updated in sync. The two jpgs currently in `assets/` are a historical exception that the site owner explicitly asked to keep in plaintext on 11-06, registered as **whitelist + pending migration**: as soon as the site owner gives a blog address, switch to blog-format links, delete the files in the repository, and update the whitelist accordingly.
- **Supporting machine enforcement**: `.github/scripts/check_site.py` added `check_asset_policy()`, locking ① the README rule text verbatim ② the whitelist of plaintext materials in `assets/` ③ page `img src` may only reference the whitelist ④ the click-to-enlarge buttons and lightbox logic for the two images ⑤ the old erroneous causality and factual corrections must not regress; failure of any item gives exit code 1. Per "new checks must be injected with faults," **7 fault injections were performed, 7/7 flagged red**, and after byte-for-byte restoration the full check suite returned to all green.
- Verification: `check_site.py --no-remote` passed (6 pages all OK, nav/footer consistent), `check_readme.py` passed (8 external links all passing, 0 placeholders, 0 table-column issues), headless Edge + CDP real rendering confirmed the fact-corrected copy, both enlarge buttons, overlay opening and Esc closing all work, with screenshots free of clipping and overflow.

**2026-11-06**

- **Added two original comment-section screenshots from that year to Section 04 warnings**: the site owner first requested "no reposting" on 2026-11-05, then on 11-06 changed to "put those 2 screenshots on the new site," and the new instruction was followed. The "no reposting of materials" item in the previous day's 2026-11-05 record was the real decision at that time and is **kept unchanged**; the change is recorded in this entry.
- Both images were copied verbatim to `assets/soul-2019-comments-1.jpg` and `soul-2019-comments-2.jpg`, uncropped and with no text altered; `img src` uses local relative paths, loading no external resources; a `.shots` style was added, automatically switching to a single column on narrow screens (below 760px), with images at `width:100%` so they do not burst the container.
- The captions wrote in stone the stance emphasized by the site owner—"**That girl is not me**": the poster, commenters, and all avatars and nicknames in the screenshots are other users on the platform at that time, none of them the site owner; the female account and female avatar in the images are likewise not the site owner; the one whose nickname shows "me" is just the login-account marker of the device that took the screenshot, and no identity is inferred from it. The site owner is only described as "the party who participated in the argument in the comment section at the time and was later reported and banned," with **no naming or identifying of any account**, and no repetition of offensive original remarks from the comments.
- Section 04's boundary note and opening note were changed in sync from "no reposting of screenshots" to "preserved verbatim, kept as a record of the scene only, not as a factual determination"; the README page list, extended conventions, and structure tree were updated in sync. The "Last updated" on the five pages' footers and on `picks.html`'s first screen was unified to 2026-11-06.
- **The checker hit a snag, corrected truthfully**: the two images used the self-closing `<img ... />` form, and running step two `check_site.py` before committing **flagged red** with "tags not paired: `</img>` line 305 / 309 stack top=figure," exit code 1. The line written above initially, "both checks before committing exited 0," was pre-written following the previous day's template, not a measured result; it is now corrected, and unrun good results are not left in the record.
- The root cause is in the checker itself, not the page: when `HTMLParser` encounters a self-closing tag it calls back `handle_startendtag`, whose base implementation invokes "start tag + end tag" once each; and `img` belongs to `VOID_TAGS`, which `handle_starttag` deliberately does not push onto the stack, so the extra end-tag callback pairs the real stack top `figure` with `img`, causing a false positive. The page HTML itself is valid, and **the page is not changed to accommodate the checker**.
- Fix: `.github/scripts/check_site.py` explicitly overrides `handle_startendtag`—void elements go through only the start tag, non-void elements are still paired as "start + end," and the original check strength does not degrade. After the fix, both checks exited 0 (README's 8 external links all passing, 6 pages all OK).
- Following the rule "new checks must be injected with faults," 8 verification sets were done: 3 good paths (valid self-closing `img`, multiple self-closing void elements, self-closing non-void tags equivalent to a pair) all passed, 5 bad paths (explicitly writing `</img>`, mismatched `div`, unclosed tag, mismatched self-closing non-void tag, outer element of a self-closing non-void tag unclosed) all flagged red, 0 sets contrary to expectations.

**2026-11-05**

- **Added "Section 04 Warnings" to `picks.html`**, placed below the recommendations area as requested by the site owner, with no new page and no new navigation item. It records that in 2019 or 2020 (the site owner cannot remember which) they were reported and banned after arguing with someone in Soul's "Moment" Square, the verbatim sentence of the admin's backend reply after feedback, and the observation that nowadays boys have to pay to approach / privately message girls; the site owner's judgment—"Does this count as the platform implicitly agreeing that boys should spend money on girls, be simps, and enable the simp economy?"—is included as its own paragraph verbatim.
- The platform is named as Soul per the site owner's confirmation; the year is not looked up or filled in. This section is explicitly marked "personal experience and observation, not data fact-checking": this site has not independently verified Soul's current payment rules or report-handling rules, and the real-time display in the app prevails; nor does it constitute an overall evaluation of that platform or any group.
- **No reposting of materials**: the two comment-section screenshots provided by the site owner were not uploaded and have no external links, and participants' nicknames and offensive original remarks from the comments are never written into the page; the page only quotes the one sentence in which the platform admin replied to the site owner.
- The page's positioning expanded from "recommendations only" to "recommendations and warnings": `<title>`, description, eyebrow, `<h1>`, lede, meta counts (adding "1 warning"), and footer notes updated in sync; the "Last updated" on the five pages' footers was unified to 2026-11-05. Sections 01–03 still carry only recommendations, Section 04 carries no purchase, registration, or download links, and has `id="avoid"` for external reference anchoring.
- Added the `.avoid` family of styles (danger color scheme, quote block, three actionable checklist items, boundary note); narrow-screen padding and reduced-motion follow existing rules, with no external resources introduced.
- The README's page list, extended conventions (three sections → four sections), structure comments, and this section's record were updated in sync.
- Both checks were run locally before committing (README + all HTML pages), both exiting 0.

**2026-11-04**

- **Rewrote all 41 commits, erasing third-party account information from old commits**: as requested by the site owner, used `git filter-branch` with both `--tree-filter` and `--msg-filter`, replacing nicknames, Douyin IDs, user homepage links, WeChat IDs, verbatim bio text, follower counts, and like counts in history with the words "redacted." Post-rewrite recheck: 0 residues in all commits reachable from HEAD, 0 residues in commit messages, and all 122 blobs clean after `reflog expire` + `gc --prune=now` on the local object database; HEAD's file content was byte-for-byte unchanged before and after the rewrite (`git diff` empty). Then force-pushed with `--force-with-lease` to overwrite `main`.
- **But it must be recorded truthfully: the force-push did not really erase the data on the server.** Tests fetching original files by old commit hashes still returned HTTP 200 from GitHub with content containing all redacted fields—the force-push only removed old commits from the branch, and the objects remain reachable on the server; complete removal requires either a GitHub support ticket or deleting and rebuilding the repository. The statement "no archive backup is kept" has been delivered at the site and branch level, but not yet on GitHub's server side.
- Removed two hash references in the README pointing to rewritten commits (the hashes are no longer reachable; keeping them would be like putting up signposts to the old data); the rest of this page's records only describe events without repeating redacted fields.
- **Second rewrite: commit messages only, removing references to invalid hashes**. Recheck after the first rewrite found no old hashes in site files or live pages, but **the commit messages of two reachable messages themselves contained the hashes of removed commits** (one recording a missed Actions trigger, one recording a Changelog check), and the content of those two referenced old commits still contained redacted fields—GitHub renders commit messages, which amounts to leaving an entry point. A rewrite with only `--msg-filter` replaced those two hashes with "(hash invalid)"; after the rewrite HEAD's tree object was exactly the same as before (`d567b64`), with content byte-for-byte unchanged. Recheck results: no references to orphaned hashes remain in the messages of 42 reachable commits, and site files are likewise 0; a cumulative 48 orphaned hashes across history remain reachable in GitHub's server-side cache (which this site cannot clear), but there is no longer any on-site entry point. The site owner has chosen to accept this layer of residue and will not pursue repository deletion/rebuild or a support ticket.
- **Force-pushed again after the rewrite** (`--force-with-lease` with the full expected hash); CI's four steps and Pages deployment all green.
- The complete pre-rewrite history was packaged into a local backup file (kept outside the site directory, not committed); **this backup still contains the redacted fields** and is the only rollback path for this irreversible operation; it can be deleted after the site owner confirms no rollback is needed.
- **Added a mobile entry point for *Gold Digger Game* (《捞女游戏》)**: the short link given by the site owner resolves to TapTap's mobile page (the developer is also Qianfang Studio, and the page describes itself as a "Steam port"). The card title still uses the original name *Gold Digger Game* (《捞女游戏》), and "About the name" adds a line explaining: TapTap lists the renamed *Emotional Fraud Simulator* (《情感反诈模拟器》), and this site's text does not follow that change. The implementation uses a clean address **with share parameters removed**—the original short link carried share-attribution parameters, which would have made it an attributed promotional link; both buttons carry `nofollow`.
- **No number was filled in for the mobile price, with the reason written truthfully**: the TapTap page prints "only 29 yuan for the first two weeks, experience the first chapter for free, pay once to unlock all content," but the same page lists a release date of 2026-07-16; by that date the "first two weeks" would long be over while the page has not changed its wording, so this site cannot confirm whether that 29 yuan is still valid. The page keeps only what can be confirmed (first chapter free, payment required after that, package size 1.47 GB, 16+) and leaves the rest to the store page's real-time display.
- Added a convention: multiple platform entry points for the same product go on the same card, not as separate entries, otherwise count claims such as "the only one on the site" would immediately become false; platform prices are never copied. Section 02's subheading and the page-top count were updated in sync to "1 paid item · 2 entry points."
- The two buttons were changed to be laid out by a `.ctas` flex container (stacked full-width on narrow screens, 10–12px spacing), adding an outlined `.cta.alt` style and a `.cnote2` note block; long tokens inside `.buy` are caught with `word-break` so literals like `share_id` do not burst the card at 320px.
- **Removed the entire "Recommended Accounts by the Site Owner" section, replacing it with "Douyin Recommendations"**: the two Douyin accounts previously listed were deleted entirely as requested by the site owner, and account homepages, nicknames, Douyin IDs, and contact information no longer appear on the page; in their place is one video, *Channel Rankings for Meeting Girls: From Worst to Best 2.0* (《认识女生的渠道排名从行到拉2.0》), with both the play button and title pointing to a `v.douyin.com` share link, and the tags reproduced verbatim (# 干货分享 # 直男必看 # 恋爱技巧). The reason for inclusion is based only on the title and tags, and the video's content was not checked item by item—this sentence has been written into "Why this is attached" on the page, with no pretense of having watched the whole thing.
- **Added an "About this section's previous content" note box**: stating that content was deleted and no archive backup is kept, and directing people who want to be recommended or featured to the repository Issues (first verified via API that `has_issues: true` and the repository is public, and only wrote the link after confirming it works).
- **Dead code deleted along with it**: the `.follows` / `.pname` / `.fmeta` / `.accts` / `.flink` / `.fn` / `.fsrc` styles for the account list in `picks.html` (replaced with a single `.note`), and the `.flink` selector left over in `rules.html`'s reduced-motion block from the migration, with no corresponding element on the page.
- **Two boundaries written truthfully, without whitewashing**: ① "no archive backup is kept" only holds at the site-content level—the repository has a public git history, and pre-deletion versions (including an external WeChat ID) can still be found in old commits; this round did not rewrite history, which requires a force-push and is irreversible and will not be done without the site owner's consent; ② the original text of the 2026-11-02 and 2026-10-31 entries below named the deleted accounts' nicknames, Douyin IDs, and WeChat IDs in real terms, and to deliver "no archive" they have been redacted, while not a single event was deleted.
- **Fixed a formatting defect from the previous round**: the group of CI-extension entries lacked a date subheading and hung bare directly under `## Changelog`; it has been supplemented as `**2026-11-03 (III)**`; the sentence "In reverse chronological order…" was originally sandwiched between two dated subsections and has been moved back to the beginning of the section.
- The "Last updated" on the five pages' footers was changed uniformly from 2026-10-31 to 2026-11-04; `picks.html`'s `<title>`, description, lede, and meta count were updated in sync to "1 related video / 1 paid recommendation / 1 Douyin recommendation."
- Both checks were run locally before committing (README + six HTML pages), both exiting 0.

**2026-11-03 (III)**

- **CI checks expanded from the README to five HTML pages**: added `.github/scripts/check_site.py`, renamed the workflow to "Site Check" and split it into two steps, and added `*.html` to `paths`. 12 checks in total, including zero external dependencies, `target=_blank` must carry noopener, existence of internally linked files, cross-page nav and footer consistency, `.nojekyll` existence, and a warning when the longest unbreakable word on narrow screens exceeds the 226px budget.
- Before integration, a deliberately broken probe page was used to verify the checker really reports errors: it hit 12 categories of problems (missing DOCTYPE/lang/title/noscript/reduced-motion, placeholders, external script resources, missing noopener, internal links to nonexistent files, a 643px overflow word, a 404 external link, inconsistent nav sets), exit code 1. The real five pages had 0 problems.
- Two bugs in the script itself were fixed along the way (the stack attribute name `p.st` should be `p.stack`, and the probe file was not generated because the whole command was blocked by delete protection). **Key design correction**: the first version treated 404s on Douyin links as dead links, which would leave CI permanently red—changed to listing them by domain under "cannot be automatically verified," not counting as failures, with a note that they can only be manually confirmed in the app.
- Under "How to Fix Failed CI Checks," added "What If Actions Didn't Trigger": first two steps to rule out configuration problems (check the workflow file's paths list, check the commit's changed-file list), then four responses ordered by cost—local self-test, web Run workflow, pushing again (pointing out that **an empty commit will not trigger it**, because the paths filter requires this push to actually change a file in the list), and the option to ignore it thanks to the Monday scheduled re-run as a fallback.
- Added the "How to Fix Failed CI Checks" subsection (fixes for each of the three warning types, status-code distinctions, local self-test commands, Chinese-language guidance on the Actions page, re-run methods, and not bypassing checks).
- Measured record: one push that only changed `README.md` did not trigger this workflow (the Pages deployment in the same push was normal), suspected to be a missed Actions trigger; also confirmed that manual triggering via API returns 404, because the push token only has `repo` permission and lacks `workflow`, so Run workflow must be clicked on the web.
- During the writing of this section, the checker caught me bare-writing a TODO-marker literal for the third time; it was fixed with backticks and passed the local re-run.
- Added the "How to Fix Failed CI Checks" subsection: fixes for each of the three warning types (placeholders, table column counts, external links), distinguishing genuine failures from temporary jitter by status code, commands to run locally first, Chinese-language pointers for viewing failure details on the GitHub Actions page, and re-run methods. Explicitly wrote not to bypass with `[skip ci]`.
- While writing this section the checker caught me again: while explaining "bare `TODO` will error," I wrote it bare myself, stepping in the same pit for the third time. Fixed with backticks, and only pushed after the local re-run exited 0.
- After going live, the checker **immediately caught the README I had written**: the Changelog had `TODO` and `example.com` written as bare text and was hit by the rule. This is not a false positive—backticks should have been used when discussing literals, and it has been fixed. Along the way the script was moved from `tools/` to `.github/scripts/`: Pages excludes `.github/` but publishes `tools/`, and the old location would have made the script a publicly downloadable static file.
- The root cause of the first CI failure was overly strict judging: accessing github.com from the GitHub runner often returns 403, and I had counted 403 as a dead link. Now 401/403/429 are recorded as "suspected rate limiting / bot rejection" warnings and do not count as failures; only 404/5xx/timeouts/resolution failures count as dead links, and retries were added.

**2026-11-03 (II)**

- Added `.github/scripts/check_readme.py` and `.github/workflows/readme-check.yml`: automatically check the README for placeholder/TODO markers, Markdown table column-count consistency, and external link reachability; triggered by `push`/`pull_request`/`workflow_dispatch`, with a scheduled re-run every Monday at 01:00 UTC to detect link rot. Local or intranet addresses (`127.0.0.1`, `localhost`) are automatically skipped.
- Example addresses inside backticks (such as the illustrative `https://username.github.io/reponame/`) are not treated as placeholders to replace and are not probed—the first version misjudged both cases as problems, which has been fixed.
- A deliberately broken sample was used to verify the checker really reports errors: it hit `TODO`, `example.com`, two table column-count mismatches, and one 404 external link, exit code 1; the real README had 0 problems and exit code 0.
- Two bugs were also fixed in the checker itself: the Windows GBK console crashed printing `✓/✗` (changed to force UTF-8 output), and the tuple unpacking order in the table check was written backwards.
- **Note**: CI runs from GitHub's execution environment; a passing link does not mean it is accessible in mainland China.

**2026-11-03**

- **README changed to mobile-friendly single-column entries**: `## Pages` was originally a 3-column wide table with only 43px of margin at the narrowest setting, and GitHub provides no horizontal scroll container for Markdown tables (all of the page's stylesheets were checked to confirm this, with only `.blob-wrapper{overflow:auto}` in the source view). It was changed to stacked entries, one per page, with the longest unbreakable word measured at 143px from rendered text and 145px of margin at 320px. Note: GitHub filters HTML/CSS in READMEs, so a real CSS card layout cannot be rendered in a README, hence the equivalent approach of single-column entries.
- Added a prominent link line at the top of the README (live site + rendered version on the repository page) and a one-line tip directing readers not to read the plain-text README from the Pages address.
- Added a blockquote to the README's "Deployment" subsection explaining that `README.md` on Pages is plain text and not rendered, and that tables should be viewed on the repository page; and replaced two `https://<user>.github.io/<repo>/` placeholder templates with this site's real addresses (placeholders are easily copied verbatim by readers). After checking, all 3 real hyperlinks in the README are accessible, with no broken links.
- **This Changelog itself was once incomplete**: checking against the commit history revealed 9 commits with no corresponding entries (site creation, home page video card linked to the original URL, the `references` appendix page created and then removed, reverting to one item per page, a fourth video once added to Mutual Expectations, keyword-style titles and sharing tags, keywords added to descriptions, mobile optimization of recommendation cards, and the follow list made growable), and the newest subsection was dated 11-02 while its corresponding commit was actually 11-03. All have been supplemented and corrected, with all 29 commits now recorded.
- **Fixed the mobile navigation not working on `rules.html`**: the dropdown menu's narrow-screen styles (`.navbtn`, `.nav{display:none}`, `.navtoggle:checked ~ .nav`) were mistakenly inserted into the `@media (prefers-reduced-motion: reduce)` block instead of the `@media(max-width:760px)` block, so on mobile what appeared was still a wrapping row of pills, and the dropdown only appeared when "reduce motion" was enabled. Root cause: insertion used `index('@media(max-width:760px){')` for positioning, but that page already had a same-named single-line narrow-screen query for `.vcard` earlier, so the insertion point was offset.
- Along the way, cleared the **nested duplicate `@media`** and an **empty `@media(max-width:760px){}`** left by the same operation, and replaced dead selectors such as `.entry .play` in the reduced-motion block with actually existing items.
- **Restored the accidentally deleted "Mutual Encouragement" (共勉) block**: in the previous round, when index slicing was used to remove the sisters' video card, the deletion range ran from that card all the way into the later `.close` block, and the closing sentence "As long as we share a common goal…" was lost entirely. The seven rules themselves were intact.
- Unified recheck of the five pages: `@media(max-width:760px)` appears once each, no empty blocks, no nesting, dropdown styles correctly positioned, reduced-motion block clean, braces balanced.
- **Lesson**: the previous round's verification of "whether the dropdown exists" only checked whether the string was in the file, not which media query it landed in, and therefore reported a false "all passed" result. Verification was changed to parse by media-query blocks and then determine attribution.

**2026-11-02**

- **"Recommended accounts" was once changed to "entries by person"**: after adding a third Douyin account, the site owner confirmed through testing that it and the second account were **the same person's main and alt accounts**, so instead of listing three bloggers side by side, they were merged into two "person" entries, with multiple accounts of the same person hanging in the `.accts` row under that entry (labeled main / alt). Nicknames and data were taken from homepage screenshots provided by the site owner. (This section was deleted entirely on 2026-11-04; this entry is redacted per the "no archive" principle, while the event itself is kept.)
- That entry also truthfully noted at the time: both accounts had monetization entry points (the main account sold goods via its showcase, the alt account offered WeChat consultation and submissions), creating tension with this site's stance of "don't pay for it with money." IP location and age/gender markers, although public information on the homepage, were still never reposted.
- After the nav label changed from "Anti-Scam Money Guide" to "Anti-Scam Guide" (see the 11-01 continued entry below), all five items became four characters.

**2026-11-01 (continued)**

- **Changed the nav label from "Anti-Scam Money Guide" to "Anti-Scam Guide"**, with all five items aligned at four characters: source-tracing fact-check / anti-scam guide / rules of action / mutual expectations / site owner's picks. 11 replacements in total (five pages' navigation and footers, and the 404 page link). The page's own `<h1>` "How to avoid being scammed out of your money?" and `<title>` were not changed—those are article titles, not nav labels, and a more complete phrasing helps search.
- This entry also resolved the to-do in the 2026-10-31 record above that read "still the only unaligned item, not yet handled." The historical record is kept as-is and was not revised retroactively.

**2026-11-01**

- **Removed the "Some Sisters' Abstract DMs" video card** (originally attached to `rules.html`). Reason: the site owner recalled the video might have been taken down, and **this site cannot verify it**—Douyin share pages return the same generic shell title for any video ID (including deliberately fabricated nonexistent IDs), so verification is ineffective. A fact-check site carrying a link it cannot confirm is worse than having one fewer recommendation, so it was removed first; if confirmed still online in the app, it can be put back in a single commit. The now-unused `.vcard` styles were also removed.
- **Narrow-screen navigation changed to a pure-CSS dropdown**: implemented with a hidden checkbox + `:checked ~ .nav`, no JavaScript dependency, and it can still expand with JS disabled; the desktop pill row is unchanged. Dropdown items are about 49.9px tall and the menu button about 46px, meeting the 44px touch standard.
- **Fixed a separator mistakenly inserted into the navigation**: the regex for adding footer links first matched `<a href="./expectations.html">Mutual Expectations</a>` in the navigation and inserted ` ·` into the nav of the `index` / `anti-scam` / `rules` three pages (pointed out by a user screenshot). All were removed, and a validation assertion was added to prevent recurrence.
- **Cleaned up the leftover** old `.nav{gap:8px 6px}` rule in the narrow-screen block.

**2026-10-31**

- Site created: the home page "A one-sentence source-tracing fact-check of dating data" + anti-scam money guide + rules of action + mutual expectations went live as four pages, with Pages pointing to `main` / root directory.
- The home page video card linked to the original video: the play button, title, and the text link "Watch the original video on Douyin" all pointed to the Douyin short link.
- A `references.html` "Material Library" appendix page was once created and added as a fifth navigation item, as the sole point for material growth; **the user rejected this plan and the page was removed**, with navigation returning to four items. Later, recommendation-type blocks were once piled onto the home page, which has also been reverted.
- After the material library was removed, the approach changed to "one video per page" attached at the end of each topic page; during this period the Mutual Expectations page once gained a fourth video ("What leverage does an older single woman have"), which was subsequently removed as attribution was invalid.
- The four pages' `<title>` were changed to a keyword-style structure (AAAA-BBBB-CCCC) kept within 30 characters, with `og:*` and `twitter:card` sharing tags added; the keywords for *Gold Digger Game* (《捞女游戏》) were added to the home page's description / og:description / twitter:description.
- Mobile optimization of recommendation cards: meta information split into separate tags, price on its own line and enlarged, and buttons changed to full-width block level on narrow screens.
- "Recommended Accounts by the Site Owner" was once changed from a single `.follow` row to a growable `.follows` list (one `<li>` per entry) to accommodate a second Douyin account; it was then moved wholesale into `picks.html`.
- The nav label "Recommendations" was changed to the four-character "Site Owner's Picks" to align with the other items. Note: "Anti-Scam Money Guide" is five characters and remains the only unaligned item, not yet handled.
- Real nicknames were filled into the recommended accounts (two Douyin accounts; nicknames have been removed from this record per the 2026-11-04 no-archive principle) and the order was adjusted; nicknames were read from homepage screenshots provided by the site owner, as they cannot be obtained programmatically from Douyin.
- Created `picks.html` and moved the paid recommendations and followed accounts previously piled on the home page out; the home page returned to six sections, retaining only "Other versions of the same claim" (evidence for the fact-check argument, not a recommendation).
- Removed two video cards with invalid attribution: "73-day flash divorce splitting 15 million in property" is about division of jointly owned property after marriage, which is a different set of legal rules from the dating-period loans/gifts discussed in the anti-scam money guide, and placing them side by side would conflict with this page's "520 and 1314 are gifts and cannot be recovered"; "What leverage does an older single woman have" is contrary to Mutual Expectations' claim that "two independent souls attract each other." Both were deleted, not kept by rewording.
- Completed the CSS-layer `prefers-reduced-motion` fallback (previously only scrolling numbers and bar charts were handled in the home page's JS, fade-in animations and the other three pages were not covered, and it had once been falsely reported as done).
- Fixed the duplicate subheading and main text in Rule 4 (the original entry was only one sentence, and applying the template with a subheading caused repetition).
- The brand status dot changed from orange-red to green `#2f8f5b` (red is easily read as "site closed"); the orange-red for fact-check/warning semantics is retained.
- Added a Website link to the repository's About section; added `.gitignore` to ignore `*.txt`/`*.log`.
- Fixed narrow-screen tag-string overflow: tags were originally separated with `&nbsp;`, effectively locking them into an unbreakable whole that burst at 320px; changed to separate elements per tag + `flex-wrap`.

**Mistakes that occurred and were corrected along the way**

- 8 diagnostic `.txt` files were committed and made public by `git add -A` because they were written inside the site directory; they have been deleted and `.gitignore` was added.
- Once, a script slice whose start point was after its end point caused `str.replace('', x, 1)` to insert CSS before `<!DOCTYPE html>` (which would cause quirks mode and garbled text at the top); it was located and 1149 stray characters were removed.
- The validation script gave false results twice: one regex only captured text immediately following tags with classes, missing nested child elements, reporting a false clean of "0 risks"; another version stored tuples on the stack but compared them with strings, causing all closing tags to be falsely reported as mismatched. Both were fixed, and conclusions were changed to be rechecked by structure, bytes, and rule text verbatim.

## 归档 · 日本語 README.ja.md

## 変更履歴

新しい順、間違えて直した項目も含め、ありのまま記録します。

**2026-12-01**（コードコミット `8d8e028`、2026-12-01 02:50）

- **友情リンク欄の未閉じタグによるサイトチェック CI 失敗を修正**：GitHub が「站点检查」#30 / #31 の失敗を通知。根本原因は `54ba698` が友情リンクを縦並びにした際に `<section id="friend-links">` を挿入したが `</section>` を書き忘れ、`check_site.py` が `</body>` / `</html>` のタグ不整合、`<section>` 未閉鎖を報告したもの；en/ja/ko の生成ページは `i18n_build.py` がソースページから同じ欠陥をコピーしていた。修正：中国語ソースページに `</section>` を補い、18 枚の生成ページを再構築。4 つのゲートすべて緑、故障注入で閉じタグを削除すると `check_site` が赤くなり、復元して通過。

**2026-11-17**（コードコミット `448701e`、2026-11-17 22:57）

- **Google AdSense を導入（サイト主指示「私の他のサイトにも広告を配信する」）**：6 枚の中国語ソースページの `</head>` 直前に `google-adsense-account` メタタグ（ca-pub-5270311938787209）と `adsbygoogle.js` を冪等に挿入；en/ja/ko の 18 枚の生成ページは `i18n_build.py` で再構築（タグに中国語文字列はなく、テンプレートをそのまま通過し、i18n 辞書はゼロ変更）。`check_site.py` の「外部依存ゼロ」チェックに唯一のホワイトリスト `pagead2.googlesyndication.com` を追加——広告スクリプトはコンテンツ収益化の例外であり、他の外部リンク script は引き続き赤。`check_site` / `check_promo_modal` / `check_readme` / `i18n_verify` すべて緑；Auto Ads はホストレベルのスイッチで、審査通過後 4言語 24 ページに自動配信され、遮られる場合は「除外する領域」で回避。

**2026-11-16**（コードコミット `97cb6ad`、2026-11-16 21:16）

- **英語ページ上部ナビの折り返し溢れがサイト名を圧迫する問題を修正（サイト主：「en 版本顶部导航栏已经溢出了，但中、日、韩版本则不会」）**：英語のサイト名 `Dating Data Fact Check` + 5 項目のナビ（うち `Mutual Expectations` / `Owner's Picks` / `Rules of Action` は中・日・韓より長い）の自然幅は約 **959px** だが、`.wrap` のコンテンツ領域は **896px**（940 − 44 padding）だけで、溢れた 63px により flex コンテナがナビを 2 行に押し込み、1 行目の `top=-12px` が**上方向に溢れてサイト名を圧迫**した；中・日・韓はそれぞれ 714 / 870 / 826px で収まるため英語だけが壊れていた。修正法：ジェネレーター `i18n_build.py` の CSS 定数に**英語デスクトップ幅（min-width:761px）にのみ効く**規則を追加——ヘッダーコンテナを 970px に広げ、ナビ項目 `padding:7px 13px → 7px 6px`、ナビ `gap:4px → 2px`、サイト名 `gap:10px → 6px` とし、合計約 907px < 926px コンテナに圧縮；さらにヘッダーに `height:auto;min-height:60px;flex-wrap:wrap` を保険として追加——将来文案がさらに長くなってもナビが**上品に 2 行目へ折り返す**だけ（ヘッダーが自動で高くなり、1 行目の `top` は正のまま）、サイト名を圧迫しない。他の 3 言語の見た目は完全に変化なし。
- **機械強制**：`i18n_verify.py` の 6 ソースページのアサーションに「英語ヘッダーの溢れ防止規則を必ず残す」を追加、故障注入を 25 組から **26 組**に増やし（新規「英語ナビの padding を 13px に戻す」）、この組は自らのアサーションに命中しなければならない。変更はジェネレーター CSS 定数 1 箇所のみで、`--inject` を 6 ソースページに還流させ、18 ページを再構築；`--inject` 冪等と生成ページ・ジェネレーターのバイト単位同期の 2 アサーションは引き続きすべて緑。
- **検証**：ヘッドレス Edge + CDP で 4言語 × 6 ページ × 16 段階の幅（1440→320）を実測——修正前は英語 index/anti-scam/rules の 3 ページが 1440 で `rows=2`、`liTops=[-12,32]`；修正後は 12 のページシナリオすべてが 1440 で `rows=1`、`liTops=[10]` となり、中国語/日本語/韓国語と一致；940px と 860px ではヘッダーが保険規則により 84 / 75px に高くなり、ナビは 1 行で文字を圧迫しない；`check_site` / `check_promo_modal` 11/11 / `check_readme` / `i18n_verify` すべて緑。スクリーンショット `D:/WorkBuddy-Cache/shots/factcheck-nav/en-1440-head-2x.png` で目視確認し、5 項目 1 行・重なりなし。

**2026-11-16**（コードコミット `ff1457f`、2026-11-16 15:23）

- **中英日韓の4言語を追加（サイト主指示：「新增中英日韩，注意手机版显示为 CN、EN、JP、KR，建议还是单独做一个点击可下拉的菜单」）**：サイト主が確認した「哈韩サイトを丸ごと・完全4言語で」方案どおりに実装——オンライン機械翻訳は使わず、6 枚の中国語ページが唯一の文案源、`scripts/i18n-data.tsv` に **465 条**の中国語原文 → en/ja/ko 訳（約 1.34 万字）を収録、`scripts/i18n_build.py` が `en/`、`ja/`、`ko/` に各 6 ページ、計 **18 枚の完全に独立した HTML** を生成。生成ページはローカライズ済みの `html lang`、`canonical`、`og:url`、`og:locale` を備え、サイト内リソースには統一して `../` を付け、JS を切っても読め、URL を単独共有でき、外部依存ゼロ。
- **言語スイッチャー**：`<details class="lang-switch">` 純粋 CSS のクリック展開、デスクトップは `中文 / English / 日本語 / 한국어` を表示、**スマートフォン ≤640px では `CN / EN / JP / KR` を表示**；長い名前は `clip:rect(0,0,0,0)` で視覚的に隠すがスクリーンリーダーには残し、現在の言語は `is-current` + `aria-current` でハイライト。6 枚の中国語ソースページにそれぞれ 4 条の hreflang を補い、メニューは単なるリンクで、中国語ソースページは実行時に翻訳しません。
- **機械強制 3 層を併設**：`scripts/i18n_verify.py` が純粋関数アサーション（辞書、メニュー、18 ページのバイト単位同期、SEO ローカライズ、`../` パス、中国語原文残存、script 内の中国語文字列）を行い、**25 組の的を絞った故障注入**の各組が自らのアサーションのエラーに命中しなければならない（「ソースページとの未同期」に救われてはならない）；さらに `--inject` 冪等と、ジェネレーターがソースページに canonical がない場合に 9 個のローカライズ head タグを自動補完することを検証。CI に 2 ステップを追加：検証器を実行、再構築後に `git diff --exit-code -- en jp ko`；push トリガーに 4 つの言語ディレクトリ、辞書、ビルダー、検証器を追加。新規 `.gitattributes` で改行を LF にロックし、Windows の `core.autocrlf` が Ubuntu CI でページ全体を誤って赤くするのを防止。
- **検証**：`check_site.py --no-remote` 6 ページすべて緑、`check_promo_modal.py` 11/11、`i18n_verify.py` すべて緑（VERIFY / GENERATOR / INJECT / SELF-TEST 25/25）、再構築ゼロ diff；ヘッドレス Edge + CDP の **13 の実レンダリングシナリオ**（1440px デスクトップ + 320px スマートフォン、中/英/日/韓、5 枚のコンテンツページと 404）、すべて横方向のはみ出しなし、クリック展開が効き、スマートフォンの折りたたみ時は短いコードのみ表示、中国語ページで EN をクリック／訳ページで CN をクリックした往復ジャンプが正しいページに着地し `html lang` / ハイライトが同期；スクリーンショットで目視検収。
- **間違えて直した項目、ありのまま記録**：① `404.html` の中国語ソースページには当初 canonical / `og:*` がなく、ジェネレーターは「既存の置換」のみで補わないため、3 枚の 404 訳ページが赤くなった——タグ欠落時に `</head>` 直前にローカライズメタデータを自動補完するよう変更し、ソースページはそのまま；② `--inject` のメニューテンプレートの先頭行に最初から 4 つの空白があり、実行ごとに元のインデントの上にさらに 1 層積み上がってファイルが常に変化した（冪等でない）——テンプレート先頭行をインデントなしにし、一度だけのインデント正規化を行い、検証器に冪等アサーションと故障注入を追加；③ 初期の故障注入は裸 URL で置換していたため、先にある hreflang 行に先に命中し、「再構築未同期」でついでに赤くなるだけで、そのアサーションが実際には検証されていなかった——正確なタグ置換に変更し、各組の故障に「命中すべきエラー部分文字列」を追加；④ 320px で新しい言語ボタンがサイト既存の「メニュー」ボタンを縦 2 行に潰した——両ボタンに `flex:none` を設定し、ブランド名のみが収縮するよう修正；⑤ 404 ページの中央寄せカード内のフローティングドロップダウンが大きな `404` 数字を覆った——展開時に文書フローを占めて内容を下に押すよう変更し、デスクトップ・スマートフォン両方で実測 `overlaps404Number: false`；⑥ 詳細は `CHANGELOG.md` と `PITFALLS.md` を参照。
- **同バッチで未プッシュ**：別リポジトリ `a-reason-for-korea` の「抖音 → TikTok」訳修正はローカルコミット済み（`19b1330` / `69afbb7`）、本リポジトリと本バッチは**いずれもローカルコミットのみで未プッシュ**、サイト主の判断待ち。

**2026-11-13**

- **ポップアップのその行を宣伝口径に変更（サイト主 2026-11-13：“不是备注这是，ok？准确的说是推广一下站长的第三个网站”）**：`promo-modal.js` の `notePrefix` を「备注 · 这是站长的第三个新网站：」から「顺便推广一下站长的第三个网站：」に変更、リンク文字と href はそのまま（クリック可能・`a-reason-for-korea` を指したまま）、`?v` を 4 に上げた。チェッカー `check_promo_modal.py` の `NOTE` 定数も宣伝文に同期させ、**新たに逆アサーションを追加**：コメントを剥がした表示文案に「备注」が出現したら赤、故障注入を 10 組から 11 組に増やし（新規「备注口径に戻す」）、11/11 で赤、本体チェックはすべて緑。- **ついでに漏記を 1 条補う**：前バッチ `ec27981`（15 分クールダウンを削除、更新ごとに必ずポップアップ）はコードとチェッカーのみを変更し、本 README のルール節には「同一ブラウザで 15 分間に 1 回のみ / localStorage に表示時刻を記録」とまだ書いていた——「クールダウンは一切設けない」に訂正し、ルール節から旧口径を削除した。
- **トップページに「新サイトのお知らせ」ポップアップを追加（サイト主：shuangxiugou のトップページポップアップのロジックに合わせ、第 3 の新サイトにも作る）**：`promo-modal.js` を新規追加（依存ゼロ、スタイルと DOM を自己注入）、`index.html` に `?v=1` をマウント。仕様：読み込み後 800ms で自動表示、**5 秒間ロック**（その間 × を押しても揺れるだけで閉じない）、時間経過で「右上の × を押して閉じる」と通知；**× でしか閉じられず、オーバーレイの空白クリックも Esc も閉じない**。文案は本サイトの出所検証の口径（出所が見つからない数字は明記、確認できるものには出所とサンプルの口径を添える、「まず一言聞く」習慣を残す）を軸に、サイト主の要求どおり「这是站长的第三个新网站」と備考を付けた。15 分クールダウン、フォーカス管理、`prefers-reduced-motion` フォールバックも併せて提供。
- **機械強制を併設**：`.github/scripts/check_promo_modal.py` を新規追加（仕様アサーション + 8 組の故障注入セルフチェック）し、「站点检查」workflow に組み込み；push トリガーに `*.js` を追加し、スクリプト自体だけの変更でも CI が走る。本 README のポップアップルール節と変更履歴を同期。
- **検証**：既存の 2 つのチェッカー `check_site.py --no-remote` / `check_readme.py` はすべて緑、新しいチェッカーは 8/8 故障注入で赤；ヘッドレス Edge + CDP で実測し、5 秒以内は × / オーバーレイ / Esc のいずれでも閉じず、5 秒後に × で初めて閉じることを確認、デスクトップと 390px の狭い画面のスクリーンショットで目視検収。

**2026-11-07**

> 本日は新しい順：最上段が最終状態。以下に残した几条は「blob を blog と聞き間違えた」期間の経過記録で、ありのまま残し、歴史を書き換えません。当時それに基づいて行ったサイト内ディレクトリ移行は本バッチで取り消し済み。

- **聞き間違えを訂正：素材は blob であって blog ではない、2 枚を `.enc` 暗号 + ブラウザローカル復号に変更（サイト主が 15:39 に指摘）**：サイト主が `why-shuangxiugou.html` の「写真のイースターエッグ」スクリーンショットと `blob:` で始まるアドレスを提示し、「blob を blog と言ってしまった」と明言。それ以前の 3 ラウンドでは blob をディレクトリ名と聞き間違え、アドレスを繰り返し尋ね、最後にはファイルを `assets/` からサイト内ディレクトリへ移し、誤ったルールを README に書き込んでいたが、これらはすべて本バッチで取り消すもの。参考ページの方式に従い作り直し：平文 jpg 2 枚とそのサイト内ディレクトリをまとめて削除し、`assets/soul-2019-comments-{1,2}.jpg.enc` という 2 つの暗号コンテナに変更（PBKDF2-SHA256 21 万回 + AES-256-GCM、`scripts/encrypt-shots.mjs` がリポジトリ外のバックアップディレクトリから生成し往復セルフチェックを行う）；`picks.html` の `<img>` には `src` を書かず `data-enc` のみ；新規 `shot-vault.js` が暗号を取得しローカルで Blob に復号し、`URL.createObjectURL` で `blob:` アドレスを生成して `img.src` に書き込む。ページのソースコード、リポジトリ、ネットワークパネルに、直接開ける静的画像アドレスはもう出現しません。平文の原本はリポジトリ外の `factcheck-素材备份/` に残し、`.gitignore` が平文素材の拡張子とサイト内ディレクトリを除外します。
- **復号失敗は黙らない**：`#shots-grid` は既定で非表示、2 枚とも復号成功して初めて展開；`#shot-status` が進捗／失敗を赤文字で表示し、失敗時は生成済みの blob URL を取り消す。ライトボックスに `if(!src)return;` ガードを追加し、復号前のクリックで空枠を出さない；`<noscript>` フォールバックで画像には JavaScript の有効化が必要と説明。
- **両リポジトリのルールとアサーションを一緒に blob に戻す**：本 README の拡張約束、構造ツリー、ローカルプレビュー説明；相手側 `shuangxiugou` の README「素材リンクルール」と `verify.mjs` §22（新規 §22a2 で「現行ルールに blog 表現が残ってはならない」をロック）。本リポジトリの `.github/scripts/check_site.py` の `check_asset_policy()` を「移行ステートマシン」から blob チェーン検査に書き換え：README ルール原文 + 現行ルールに blog 残存なし、リポジトリ内に平文素材ゼロ、暗号コンテナのバージョン／アルゴリズム／反復回数／base64 フィールドが有効で name が対応、ページの全 `img` が `src` を書かず `data-enc` のみで静的画像 URL が出現しない、`shot-vault.js` が実際に `URL.createObjectURL` を使い両端のパスフレーズが一致、クリック拡大と事実訂正の逆流なし；`Parser` 内の http 画像用ホワイトリストは完全削除。
- **検証**：`check_site.py --no-remote` 6 ページすべて OK、`check_readme.py` 8 つの外部リンクすべて通過；ヘッドレス Edge + CDP の実レンダリングで 2 つの `img.src` がいずれも `blob:` で始まること、デコードサイズ 1080×2280 / 750×1334、グリッド展開とステータスクリア、クリック拡大ライトボックスの画像読み込み成功、Esc で閉じることを確認；スクリーンショットで破損画像・空枠・重なりがないことを目視確認。**22 組の故障注入**（4 組の正常系対照を含む）はすべて期待どおりで、バイト単位で復元後は両リポジトリのチェッカーが緑に戻った；相手側サイトはパスワード付き verify 1453 項すべて緑。
- **誠実な口径**：復号パスフレーズは `shot-vault.js` に書かれている以上、公開と同義であり、この方式が解決するのは「リポジトリに平文がなく、ページが静的画像アドレスを露出しない」ことだけで、アクセス制御ではない；04 節の 2 枚は公開保存の証拠であり、Star ゲートは設けない。（2026-11-07 16:14 · コミット `19c8a8d`）
- **2 枚の元画像を真正に blog 形式リンクへ変更（サイト主が 14:33 にさらに尋ねた後に実装）**：サイト主は「我打开仍然是 `assets/soul-2019-comments-1.jpg` 和 `-2.jpg`，请问你做了什么？」と指摘——ありのまま振り返ると、最初の 2 バッチは README のルール文言と `check_site.py`（リンク変更の下準備）だけを変更し、**`picks.html` の `img src` は 1 文字も動かしていなかった**；途中でサイト内 `/blog/` 案を試したが「ファイルがまだリポジトリにありルールと矛盾する」として自分で撤回し、事態は半路で止まっていた。本バッチはサイト主が示した `picks.html` のあるサイトに合わせて実装：2 つの `src` を完全な https の `https://dujeongil-galaxy.github.io/dating-data-factcheck/blog/soul-2019-comments-{1,2}.jpg` に変更し、素材ファイルを `assets/` から `blog/` へ移し、旧平文パスを削除；README の「移行待ち／アドレスを勝手にでっち上げるな」などの過時表現を実際の実装形に同期し、ルール原文そのものは残した。`check_site.py` も「移行済みでなければならない」に締め付け：`./assets/` 相対パスへの後戻り、リンクに `/blog/` がない、https でない、`assets/` の平文復活、`blog/` に未登録素材、2 枚とも移行していない、README ルール削除、いずれも赤；7 組の故障注入すべてが赤く、バイト単位復元後は両チェッカーが緑。**取舍をありのまま記す**：ファイルは依然として本 GitHub Pages サイトの `/blog/` パス下に置かれたままだ（単に `assets/` の平文パスではなくなっただけ）、サイト主が求めるのが GitHub からの完全な分離であれば、外部 blog／画像ホスティングのアドレスをもらう必要があり、その際は `src` を差し替えて `blog/` ファイルを削除すればよい。（2026-11-07 14:43 · コミット `af606ed`）
- **blog 素材リンク移行の事前改造（同バッチの早い段階）**：サイト主が 13:53 に、オンラインの 2 枚はまだ `assets/...jpg` で blog リンクではないと指摘。どの 2 枚かを「知らない」のではない——`picks.html` 04 節の 2 枚だと確認；詰まっていたのは **blog の宛先アドレス**で、アカウント下の 9 個の公開リポジトリに blog サイトはなく、`dujeongil-galaxy.github.io/blog/` など 5 つの候補 URL はすべて 404、サイト内と過去の会話にも blog 形式 URL の先例がなかったため、URL をでっち上げることも、移行済みと装うこともできない。本バッチはまず実際の技術的詰まりを解消した：`check_site.py` は以前、**あらゆる** `http` で始まる `img src` を `external_assets` に数えて「外部依存ゼロ」で赤としていたため、アドレスをもらっても差し替えられなかった；現在は「ホワイトリスト内 + `https://`」の 2 枚の既存画像のみを例外とし、`script` / `stylesheet` / 未登録のサイト外画像は引き続きすべて赤。`check_asset_policy()` に移行ステートマシンを追加——**blog 外部リンクに差し替えたら `assets/` 下の対応する平文 jpg は同時に削除しなければならず、そうでなければ赤**（「GitHub リポジトリに直接平文を置くな」の徹底）；相対パス + 平文残り＝移行待ち、外部リンク + 平文削除済み＝移行済みで、両状態とも合法。7 組の故障注入（ベースライン / 1 枚移行 / 完全移行の 3 組の正常系対照を含む）はすべて期待どおりで、バイト単位復元後は両チェッカーが緑。**`picks.html` の `img src` と `assets/` の 2 枚の jpg は本バッチでは動かさず、移行待ちのまま、サイト主が blog アドレスをくれるのを待つだけ。**（2026-11-07 14:04 · コミット `9d99612`；この一文は当バッチの状態をありのまま記録したもので、移行は 14:43 に `af606ed` で完了、本日最初の項目を参照）
- **04 注意喚起節の事実訂正（サイト主が 2026-11-07 に「混同するな」と明記）**：以前「Soul の瞬间広場で投稿の下の議論で多くの人と喧嘩し、その後通報されてアカウント停止になった」と書いていたのは誤り。実際には、あの「瞬间」の下で喧嘩していたのはコメント欄の人たち同士で、サイト主はその下で誰とも喧嘩していない；サイト主がその頃人と揉めていたのは**非公開メッセージ**の中で、その投稿とは別のこと；**アカウント停止はさらに前の出来事（たぶん 2017 か 2018 年）**で、この投稿は 2019 か 2020 年であり、2 つは別の事柄で因果に繋げてはならない。覚えていない年は覚えていないと書き、代わりに調べたり補完したりしない。
- 見出し、時刻ラベル、本文（2 段落に分割）、管理者返信段落の帰属説明、図注、境界説明、フッター説明すべてを同期。図注の「サイト主は当時コメント欄で議論に参加し、その後通報されてアカウント停止になった側」を「サイト主はこの投稿のコメント欄では議論に参加しておらず、アカウント停止はもっと前の別の出来事で、この 2 枚とは無関係」に変更。5 ページのフッターと `picks.html` の最初の画面「最終更新」をすべて 2026-11-07 に統一。
- **ついでに歴史の自己矛盾を 1 箇所修正**：フッター説明にまだ「コメント欄のスクリーンショットと参加者のニックネームは一切転載しない」が残っており、11-06 の「2 枚をそのまま保存」決定と矛盾していた（当時同期し漏れた）、「そのまま保存、クリックで拡大可、名指し・特定なし、攻撃的な原話は繰り返さない」に変更。
- **2 枚の元画像をクリックで拡大可能に**：各画像を `<button class="shot-zoom">`（`aria-label`、`:focus-visible` フォーカス枠付き）で包み、クリックするとインライン JS のみで `body > .lightbox` の全画面オーバーレイを生成して元画像を表示、オーバーレイクリックまたは Esc で閉じて `body.overflow` を復元；図注に「画像をクリックすると拡大表示できます」を追加。外部依存なし、JS ライブラリなし、狭い画面の padding は 12px に締め。
- **素材リンクルールを明文化**：サイト主は「リンクを blog 形式に変更、GitHub リポジトリに直接平文を置くな、明文と明確に言わない限りすべて blog を使え、このルールを GitHub リポジトリの README に記録し、ルールを固定せよ」と要求。拡張約束にルール原文を追加し、04 節の説明、構造ツリー、外部依存ゼロの説明も併せて同期。現在 `assets/` の 2 枚の jpg はサイト主が 11-06 に平文保存を明確に求めた歴史的例外であり、**ホワイトリスト + 移行待ち**として登録：サイト主が blog アドレスを出したら即座に blog 形式リンクへ差し替え、リポジトリ内ファイルを削除し、ホワイトリストも同期します。
- **機械強制を併設**：`.github/scripts/check_site.py` に `check_asset_policy()` を追加し、① README ルール原文 ② `assets/` 平文素材のホワイトリスト ③ ページの `img src` がホワイトリストのみ参照 ④ 2 枚のクリック拡大ボタンと lightbox ロジック ⑤ 古い誤った因果関係と事実訂正の逆流なし、をロックし、いずれかを満たさない場合終了コード 1。「新しい検証には故障注入を」の決まりに従い **7 組の故障注入、7/7 で赤**、バイト単位復元後は一式のチェックが緑に戻った。
- 検証：`check_site.py --no-remote` 通過（6 ページすべて OK、ナビゲーション/フッター一致）、`check_readme.py` 通過（8 つの外部リンクすべて通過、プレースホルダ 0、テーブル列数 0）、ヘッドレス Edge + CDP の実レンダリングで事実訂正文案、2 つの拡大ボタン、オーバーレイクリックと Esc 閉じるがすべて正常、スクリーンショットに切れもはみ出しもなし。

**2026-11-06**

- **04 注意喚起節に当時のコメント欄オリジナルスクリーンショット 2 枚を追加**：サイト主が 2026-11-05 にまず「転載するな」と求め、11-06 に「あの 2 枚を新しいサイトに置け」と方針を変えたため、新しい指示に従う。前日 2026-11-05 の記録にある「素材を転載しない」項目はその時点の実際の決定であり、**残して変更しない**、変更は本項目に反映。
- 2 枚をそのまま `assets/soul-2019-comments-1.jpg`、`soul-2019-comments-2.jpg` にコピーし、裁切なし、文字改変なし、`img src` はローカル相対パス、外部リソースは一切読み込まない；`.shots` スタイルを追加し、狭い画面（760px 以下）では自動的に 1 列に変更、画像は `width:100%` でコンテナを破らない。
- 図注はサイト主が強調した「**那个女生不是我**」の口径で固定：スクリーンショットの投稿者、コメント者、すべてのアバターとニックネームは当時プラットフォーム上の他のユーザーで、サイト主本人は一人もいない；画像内の女性アカウント、女性アバターもサイト主ではない。ニックネームが「我」と表示されているのは当該スクリーンショットを撮ったデバイスが当時ログインしていたアカウントの表示に過ぎず、それで身元を特定しない。サイト主は「当時コメント欄で議論に参加し、その後通報されてアカウント停止になった側」としか説明せず、**名指しも特定もせず**、コメント内の攻撃的な原話も繰り返さない。
- 04 節の境界説明と節冒頭の説明を「スクリーンショットを転載しない」から「そのまま保存、現場の保存のみで事実認定はしない」に同期；README のページ一覧、拡張約束、構造ツリーも併せて同期。5 ページのフッターと `picks.html` の最初の画面「最終更新」をすべて 2026-11-06 に統一。
- **チェッカーが踏んだ穴、ありのまま訂正**：2 枚は `<img ... />` の自己閉じ書きであり、コミット前に第 2 ステップ `check_site.py` を実際に実行すると**赤**「タグが対になっていない: `</img>` 行 305 / 309 スタック先頭=figure」、終了コード 1 となった。上記で最初に書いた「コミット前に 2 ステップのチェック終了コードはともに 0」は前日のテンプレートに沿って先に書いたもので、実測結果ではない。ここで訂正し、走らせていない良い結果を記録に残さない。
- 根本原因はページではなくチェッカー自身：`HTMLParser` は自己閉じタグに `handle_startendtag` をコールバックし、基底クラスの既定実装が「開始タグ + 終了タグ」をそれぞれ 1 回ずつ呼ぶ；一方 `img` は `VOID_TAGS` に属し、`handle_starttag` では意図的にスタックに積まないため、余分な終了タグのコールバックが本物のスタック先頭 `figure` を `img` と照合し、誤検知を起こす。ページ HTML 自体は正当であり、**チェッカーに合わせてページを変更しない**。
- 修正：`.github/scripts/check_site.py` で `handle_startendtag` を明示的にオーバーライド——空要素は開始タグのみ、非空要素は従来どおり「開始 + 終了」の対で処理し、元のチェック強度は落とさない。修正後は 2 ステップのチェック終了コードがともに 0（README 8 つの外部リンクすべて通過、6 ページすべて OK）。
- 「新しい検証には故障注入を」の決まりに従い 8 組の検証を実施：3 組の正常系（正当な自己閉じ `img`、複数の空要素の自己閉じ、自己閉じ非空タグの等価な対）はすべて通過、5 組の異常系（明示的な `</img>`、`div` の誤対応、タグ未閉鎖、自己閉じ非空タグの誤対応、自己閉じ非空タグの外側未閉鎖）はすべて赤、期待どおりでなかったのは 0 組。

**2026-11-05**

- **`picks.html` に「04 注意喚起」節を追加**、サイト主の要求でおすすめエリアの下に貼り、新しいページもナビゲーション項目も追加しない。2019 年か 2020 年（サイト主は覚えていない）に Soul の「瞬间」広場で人と議論し、通報されてアカウント停止になったこと、フィードバック後に管理者がバックエンドで返信したあの一言そのまま、および現在男性が女性にナンパ／非公開メッセージを送るのにお金がかかるという観察を書く。サイト主の判断「这算不算平台默认了男生就该为女生花钱，当舔狗，纵容舔狗经济？」は原話のまま独立した段落として収録。
- プラットフォームはサイト主の確認どおり Soul と名指し；年は代わりに調べず補完しない。本节は明确に「個人の経験と観察、データ検証ではない」と表示：本サイトは Soul の現在の課金ルールと通報処理ルールを独立して検証しておらず、App 内のリアルタイム表示に従う；本プラットフォームまたはいかなる集団に対する全体評価も構成しない。
- **素材を転載しない**：サイト主が提供した 2 枚のコメント欄スクリーンショットはアップロードせず、外部リンクも付けず、参加者のニックネームとコメント内の攻撃的な原話は一切ページに書かない；ページが引用するのはプラットフォーム管理者がサイト主本人に返信したあの一文のみ。
- ページの位置づけを「おすすめのみ」から「おすすめと注意喚起」へ拡張：`<title>`、description、eyebrow、`<h1>`、lede、meta の件数（「注意喚起 1 件」を追加）、フッター説明を同期；5 ページのフッター「最終更新」をすべて 2026-11-05 に統一。01–03 節は引き続きおすすめのみ、04 節には購入・登録・ダウンロードリンクを一切掲載せず、サイト外からの引用位置特定用に `id="avoid"` を付ける。
- `.avoid` 一連のスタイルを追加（danger 色系、引用ブロック、3 条の実行可能なチェックリスト、境界説明）、狭い画面の padding と reduced-motion は既存ルールを踏襲し、外部リソースは導入しない。
- README のページ一覧、拡張約束（3 節→4 節）、構造コメント、本節の記録を併せて同期。
- コミット前にローカルで 2 ステップのチェック（README + 全 HTML ページ）を実行し、終了コードはともに 0。

**2026-11-04**

- **全 41 コミットを書き換え、古いコミットからサードパーティのアカウント情報を抹消**：サイト主の要求で `git filter-branch` の `--tree-filter` と `--msg-filter` を同時に実行し、ニックネーム、抖音号、ユーザーホームページリンク、WeChat ID、自己紹介原文、フォロワー数と「いいね」数を「抹消済み」の文字列に置換。書き換え後の再検査：HEAD から到達可能な全コミットに 0 箇所残存、コミットメッセージに 0 箇所残存、ローカルオブジェクト DB は `reflog expire` + `gc --prune=now` 後 122 個の blob がすべてクリーン；書き換え前後の HEAD のファイル内容は 1 文字も変わっていない（`git diff` は空）。続いて `--force-with-lease` で強制プッシュし `main` を上書き。
- **ただし、ありのまま記さねばならない：強制プッシュはサーバー側のデータを実際には抹消していない。** 実測すると旧コミットハッシュで元ファイルを取得すると GitHub は依然として 200 を返し、内容には抹消したフィールドがすべて含まれていた——強制プッシュは旧コミットをブランチから外しただけで、オブジェクトはサーバー側でまだ到達可能であり、完全に消すには GitHub サポートへのチケットかリポジトリの削除再構築しかない。「アーカイブバックアップを残さない」という言葉はサイトとブランチの層では履行済みだが、GitHub サーバー側ではまだ履行されていない。
- README 内で書き換え済みコミットを指す 2 箇所のハッシュ参照を削除（ハッシュは到達不能になり、残すと旧データへの道しるべになる）；本ページの他の記録はイベントのみを記述し、抹消したフィールドは繰り返さない。
- **第 2 回書き換え：コミットメッセージのみを変更し、失効ハッシュへの参照を除去**。第 1 回書き換え後の再検査で、サイトファイルとオンラインページには旧ハッシュはないが、**2 つの到達可能な情報自体のコミットメッセージに、外されたコミットのハッシュが書かれていた**（1 つは Actions のトリガー漏れ、もう 1 つは変更履歴の照合を記録したもの）、そしてその 2 つの参照先旧コミットの内容には依然として抹消フィールドが含まれていた——GitHub はコミットメッセージを描画するため、入口が残ることになる。`--msg-filter` のみの書き換えでこの 2 箇所のハッシュを「（ハッシュは失効）」に置換し、書き換え後 HEAD のツリーオブジェクトは書き換え前と完全に同一（`d567b64`）、内容は 1 文字も動いていない。再検査結果：42 件の到達可能コミットのメッセージに孤立ハッシュへの参照はなく、サイトファイルも 0；歴代累計 48 個の孤立ハッシュは依然として GitHub サーバーのキャッシュから到達可能（本サイトでは消去不能）だが、サイト内の入口はもうない。サイト主はこの層の残存を受け入れることを選び、削除再構築やサポートチケットには進まない。
- **書き換え後に再度強制プッシュ**（`--force-with-lease` に完全な期待ハッシュを付与）、CI 4 ステップと Pages デプロイはすべて緑。
- 書き換え前の完全な履歴はローカルバックアップファイルにまとめられ（サイトディレクトリの外に置き、コミットしていない）、**そのバックアップには抹消フィールドがまだ含まれる**。この不可逆操作の唯一のロールバック経路であり、サイト主がロールバック不要と確認した後に削除可能。
- **《捞女游戏》にモバイル入口を追加**：サイト主がくれた短縮リンクを開くと TapTap のモバイルページだった（厂商も前方工作室、ページ自身が「Steam 移植」と記載）。カードタイトルは原名《捞女游戏》のまま、「名前について」に一言追加：TapTap 側では改名後の《情感反诈模拟器》が掲載されているが、本サイトの本文は追随しない。実装には**共有パラメータを除去した**正規アドレスを使った——元の短縮リンクには帰属計測パラメータが付いており、そのまま掲載すると帰属付きプロモーションリンクになってしまう；2 つのボタンには一律 `nofollow`。
- **モバイル側価格は数字を代填せず、理由をありのまま記載**：TapTap ページには「首两周仅需 29 元，第一章免费体验，付费后一次性解锁全部内容」と印刷されているが、同じページの公開日は 2026-07-16 で、この日付で計算すると「最初の 2 週間」は既に終わっているのにページが表現を変えていないため、あの 29 元が現在も有効かどうかは本サイトでは確認できない。ページには確認できる部分のみ残し（第 1 章は無料、その先は有料、パッケージ 1.47 GB、16+）、残りはストアページのリアルタイム表示に委ねる。
- 新たな約束を追加：同一製品の複数プラットフォーム入口は同じカードに、別項目を設けない。さもないと「サイト内で唯一 1 件」のような件数表現がその場で正確でなくなる；プラットフォームの表示価格は転記しない。02 節の小見出しとページ先頭の件数を「有料コンテンツ 1 件 · 2 つの入口」に同期。
- 2 つのボタンを `.ctas` フレックスコンテナで配置するよう変更（狭い画面では行全体に積み重ね、間隔 10–12px）、`.cta.alt` のアウトラインスタイルと `.cnote2` の説明ブロックを追加；`.buy` 内の長い token は `word-break` で受け止め、`share_id` のようなリテラルが 320px でカードを破らないようにした。
- **「サイト主おすすめのフォロー」節全体を撤去し「抖音おすすめ」に変更**：以前列挙していた 2 つの抖音アカウントはサイト主の要求で項目ごと削除し、ページにアカウントのホームページ、ニックネーム、抖音号、連絡先はもう出現しない；代わりに 1 本の動画《认识女生的渠道排名从行到拉2.0》を掲載し、再生ボタンとタイトルはいずれも `v.douyin.com` 共有リンクを指す。タグはそのまま収録（# 干货分享 # 直男必看 # 恋爱技巧）。収録理由はタイトルとタグのみに基づき、動画本体は 1 条ずつ照合していない——ページにはその旨を「なぜこれを掲載するか」に書き入れており、全編を見たふりはしない。
- **「この節の以前の内容について」説明ボックスを新設**：削除済みでアーカイブバックアップを残さないことを書き、おすすめや露出を希望する人にはリポジトリの Issues へ案内（先に API で実測し `has_issues: true`、リポジトリ公開を確認し、リンクが使えると確認してから記載）。
- **併せて削除したデッドコード**：`picks.html` のアカウントリスト一式の `.follows` / `.pname` / `.fmeta` / `.accts` / `.flink` / `.fn` / `.fsrc` スタイル（`.note` に 1 つ置換）、および `rules.html` の reduced-motion ブロックに残っていた移行時の遺物で、ページに該当要素のないセレクタ `.flink`。
- **2 つの境界をありのまま書き、粉飾しない**：①「アーカイブバックアップを残さない」はサイトコンテンツの層でのみ成り立つ——リポジトリは公開 git 履歴であり、削除前のバージョン（外部の WeChat ID を 1 つ含む）は古いコミットから依然として辿れる。本ラウンドでは履歴を書き換えておらず、書き換えには強制プッシュと不可逆性が伴うため、サイト主の同意なしには行わない；②下記 2026-11-02 と 2026-10-31 の 2 段落の原文には、削除したアカウントのニックネーム、抖音号、WeChat ID が実名で書かれていたが、「アーカイブを残さない」を履行するためマスキングし、イベント自体は 1 条も削除していない。
- **前ラウンドのレイアウト欠陥を修正**：CI 拡張の項目グループに日付小見出しがなく、`## 変更履歴` の直下に裸でぶら下がっていたため、`**2026-11-03（三）**` に補完；「新しい順…」の一文はもともと 2 つの日付節の間に挟まっていたが、章冒頭に戻した。
- 5 ページのフッター「最終更新」を 2026-10-31 から 2026-11-04 に統一；`picks.html` の `<title>`、description、lede、meta 件数を「関連動画 1 / 有料おすすめ 1 / 抖音おすすめ 1」に同期。
- コミット前にローカルで 2 ステップのチェック（README + 6 つの HTML ページ）を実行し、終了コードはともに 0。

**2026-11-03（三）**

- **CI チェックを README から 5 つの HTML ページへ拡張**：`.github/scripts/check_site.py` を追加し、ワークフロー名を「站点检查」に変更して 2 ステップに分割、`paths` に `*.html` を追加。計 12 項目のチェックを含み、外部依存ゼロ、`target=_blank` には必ず noopener、内部リンクのファイル存在性、ページ間のナビゲーションとフッターの一貫性、`.nojekyll` の存在、狭い画面の最長改行不能語が 226px 予算を超えたら警告、など。
- 接入前に、わざと壊したプローブページでチェッカーが確かにエラーを出すことを検証：12 類の問題（DOCTYPE/lang/title/noscript/reduced-motion 欠落、プレースホルダ、外部 script リソース、noopener 欠落、内部リンクが存在しないファイルを指す、643px のはみ出し語、404 外部リンク、ナビゲーション集合の不一致）に命中し、終了コード 1。実際の 5 ページは 0 問題。
- 過程でスクリプト自身の 2 つのバグを修正（スタック属性名 `p.st` は `p.stack` であるべき、プローブファイルがコマンド丸ごとの削除保護に捕まって生成されなかった）。**重要な設計修正**：初版は抖音リンクの 404 を死リンクと判定しており、CI が永久に赤くなる——ドメインごとに「自動検証不能」に分類して失敗に数えず、App 内で手動確認するしかないと説明するよう変更。
- 「CI チェック失敗時の直し方」の下に「Actions がトリガーされない場合」を追加：まず設定問題を除外する 2 ステップ（ワークフローファイルの paths 一覧を調べる、コミットの変更一覧を調べる）を提示し、次にコスト順に 4 つの処理——ローカル自測、ウェブの Run workflow、再プッシュ（**空コミットはトリガーされない**と明記、paths フィルタは今回のプッシュでリスト内のファイルが実際に変更されることを要求するため）、毎週月曜の定期再実行でカバーされて放っておける、を提示。
- 「CI チェック失敗時の直し方」節を新設（3 類の警告それぞれの直し方、ステータスコードの区別、ローカル自測コマンド、Actions ページの中国語案内、再実行方法、チェックを回避しないこと）。
- 実測記録：`README.md` のみを変更した 1 回のプッシュでは本ワークフローがトリガーされなかった（同じプッシュの Pages デプロイは正常）、Actions のトリガー漏れと疑わしい；また API で手動トリガーすると 404 が返ることを確認。プッシュトークンには `repo` 権限しかなく `workflow` 権限が欠けているため、ウェブ画面で Run workflow をクリックする必要がある。
- 本節を書いている途中、チェッカーが 3 度目に裸の TODO マーカーリテラルを書いたのを捕まえた。バッククォートで修正し、ローカルで再実行して通過。
- 「CI チェック失敗時の直し方」節を新設：3 類の警告（プレースホルダ、テーブル列数、外部リンク）それぞれの直し方、ステータスコードで真の失效と一時的な揺れを区別、ローカルで先に実行するコマンド、GitHub Actions 画面で失敗詳細を見るための中国語案内、再実行方法。「`[skip ci]` で回避しない」と明記。
- この節を書いている時、チェッカーにもう 1 度捕まった：「裸書きの `TODO` はエラーになる」と説明しながら自分でそれを裸書きし、同じ穴に 3 度目の落下。バッククォートで修正し、ローカル再実行の終了コード 0 を確認してからプッシュ。
- チェッカー稼働後、**すぐに自分が書いた README を捕まえた**：変更履歴に `TODO` と `example.com` を裸文字で書いており、ルールに命中した。誤検知ではない——リテラルについて論じる時はバッククォートを使うべきで、修正済み。ついでにスクリプトを `tools/` から `.github/scripts/` へ移動：Pages は `.github/` を除外するが `tools/` は公開するため、元の場所ではスクリプトが公開ダウンロード可能な静的ファイルになっていた。
- CI 初回失敗の根本原因は判定が厳しすぎたこと：GitHub runner から github.com へのアクセスには 403 が返されることが多く、私は 403 も死リンクと数えていた。現在は 401/403/429 を「レート制限／ボット拒否の疑い」の警告として失敗に数えず、404/5xx/タイムアウト/解決失敗のみを死リンクとし、リトライも追加した。

**2026-11-03（二）**

- `.github/scripts/check_readme.py` と `.github/workflows/readme-check.yml` を追加：README のプレースホルダ／TODO マーカー、Markdown テーブル列数の一貫性、外部リンクの到達性を自動チェック；`push`/`pull_request`/`workflow_dispatch` でトリガーし、毎週月曜 01:00 UTC に 1 回定期再実行してリンクの腐敗を検出。ローカルまたは内部ネットワークのアドレス（`127.0.0.1`、`localhost`）は自動スキップ。
- バッククォート内の例示アドレス（説明用の `https://用户名.github.io/仓库名/` など）は置換すべきプレースホルダとは見なさず、チェックもしない——初版ではこの 2 類をともに問題と誤判定していたが、修正済み。
- わざと壊したサンプルでチェッカーが確かにエラーを出すことを検証：`TODO`、`example.com`、2 箇所のテーブル列数不一致、1 つの 404 外部リンクに命中し、終了コード 1；実際の README は 0 問題、終了コード 0。
- チェッカー自身も 2 つのバグを修正：Windows の GBK コンソールで `✓/✗` の印刷がクラッシュ（強制 UTF-8 出力に変更）、テーブルチェックのタプル展開順序が逆。
- **注意**：CI は GitHub の実行環境から実行されるため、リンクが通っても中国大陸からアクセスできるとは限らない。

**2026-11-03**

- **README をモバイルフレンドリーな単列項目に変更**：`## ページ` は以前 3 列の幅広テーブルで、最も狭い段階の余裕はわずか 43px だった。GitHub は markdown テーブルに横スクロールコンテナを提供せず（ページの全スタイルシートを調べて確認、ソース表示の `.blob-wrapper{overflow:auto}` のみ）、そのため 1 ページ 1 項目の積み重ねに変更し、レンダリング後テキストで測定した最長改行不能語は 143px、320px 段階の余裕は 145px。注：GitHub は README 内の HTML/CSS をフィルタするため、本物の CSS カードレイアウトは README ではレンダリングされない。したがって単列項目という等価な方法を採用した。
- README 上部に目立つリンク行（オンラインサイト + リポジトリページのレンダリング版）と 1 行の注意を追加し、Pages アドレスからプレーンテキストの README を読まないよう読者を案内。
- README「デプロイ」節に引用ブロックを追加し、Pages 上の `README.md` はプレーンテキストでレンダリングされないこと、テーブルを見るにはリポジトリページへ行くことを説明；さらに 2 箇所の `https://<user>.github.io/<repo>/` プレースホルダテンプレートを本站の実アドレスに差し替え（プレースホルダは読者がそのまま写しやすい）。確認の結果、README 内の 3 つの実ハイパーリンクはいずれもアクセス可能で、切れリンクはない。
- **本変更履歴自体も不完全だった**：コミット履歴と照らして確認したところ、9 回のコミットに対応する項目がなかった（サイト開設、トップページ動画カードの元リンク接続、`references` 付録ページの作成と撤回、1 ページ 1 条への戻し、双方向の約束に第 4 の動画を一時追加、キーワード式タイトルと共有タグ、description へのキーワード追加、おすすめカードのモバイル最適化、フォロー一覧の拡張可能化）。また最新節の日付が 11-02 と書かれていたが、対応するコミットは実際には 11-03 だった。すべて補完・修正し、計 29 回のコミットすべてに記録がある。
- **`rules.html` のモバイルナビが効かなかった問題を修正**：ドロップダウンメニューの狭い画面用スタイル（`.navbtn`、`.nav{display:none}`、`.navtoggle:checked ~ .nav`）が誤って `@media (prefers-reduced-motion: reduce)` ブロックに挿入されており、`@media(max-width:760px)` ブロックではなかった。そのためスマートフォンでは折り返すカプセル列が見え続け、ドロップダウンは「動きを減らす」を有効にした時だけ現れた。根本原因：挿入時に `index('@media(max-width:760px){')` で位置を特定したが、このページには既に同名の `.vcard` 用 1 行狭幅クエリが先にあり、挿入点がずれた。
- ついでに同じ操作で残った**入れ子の重複 `@media`** と**空の `@media(max-width:760px){}`** を清掃し、reduced-motion ブロック内の失效した `.entry .play` などのデッドセレクタを実際に存在する項目に差し替え。
- **誤って削除された「共勉」ブロックを復元**：前ラウンドでインデックススライスにより集美の動画カードを除去した際、削除範囲がそのカードから後ろの `.close` ブロックまで食い込み、末尾の文「只要有着共同的目标…」全体が失われた。7 条の守則自体は無傷。
- 5 ページを一斉再検査：`@media(max-width:760px)` は各 1 ブロック、空ブロックなし、入れ子なし、ドロップダウンスタイルの位置正しく、reduced-motion ブロックは清潔、波括弧は釣り合い。
- **教訓**：前ラウンドの「ドロップダウンが存在するか」の検証は、文字列がファイルにあるかだけを調べ、どのメディアクエリに置かれているかを調べなかったため、「すべて通過」という偽の結果を報告した。以後、検証はメディアクエリごとにブロックを解析して帰属を判定するよう変更。

**2026-11-02**

- **サイト主おすすめのフォローは一時「人ごとに項目を列挙」に変更していた**：第 3 の抖音アカウントを追加後、サイト主の実測でそれが第 2 のアカウントと**同一人物のメイン／サブ**だと確認されたため、3 人のクリエイターとして並べるのをやめ、2 つの「人」項目に統合し、同一人物の複数アカウントはその項目下の `.accts` 行に（メイン／サブと明記）掲載。ニックネームとデータはサイト主が提供したホームページのスクリーンショットから取得。（この節は 2026-11-04 に節全体が削除済み、本項目は「アーカイブを残さない」原則に従いマスキングし、イベント自体は残す。）
- この項目は当時、2 つのアカウントとも収益化の入口を持つ（メインはショーウィンドウで商品販売、サブは WeChat で相談・投稿）ことをありのまま記し、本サイトの「お金で買うな」という立場と緊張関係にあることも示していた。IP 属地と年齢・性別の表示はホームページの公開情報だが、いずれも転載しない。
- ナビゲーションラベル「金銭詐欺防止ガイド」→「詐欺防止ガイド」（下記 11-01 続条を参照）の後、5 項目すべてが 4 文字になる。

**2026-11-01（続）**

- **ナビゲーションラベル「金銭詐欺防止ガイド」を「詐欺防止ガイド」に変更**、5 項目すべてが 4 文字で揃う：出所検証 / 詐欺防止ガイド / 行動規範 / 双方向の約束 / サイト主のおすすめ。ページ自身の `<h1>`「自分がお金を騙されないようにするには？」と `<title>` は変更なし——これは記事タイトルであってナビゲーションラベルではなく、より完全な表現が検索に有利なため。
- 本項目は上記 2026-10-31 の記録にある「まだ唯一揃っていない項目で、未処理」という待办を同時に解消した。履歴はそのまま残し、書き戻していない。

**2026-11-01**

- **「一些集美的抽象私信」動画カードを撤去**（元は `rules.html` に掲載）。理由：サイト主はその動画が削除済みかもしれないと記憶しており、**本サイトでは確認できない**——抖音の共有ページはいかなる動画 ID（わざと作った存在しない ID を含む）に対しても同じ一般的なシェルタイトルを返すため、検証手段が無効。検証サイトが自分で確認できないリンクを掲載するのは、おすすめを 1 つ減らすより悪い。したがってまず撤去し、App 内でまだ公開されていると確認できれば 1 コミットで戻せる。同時に失效した `.vcard` スタイルを削除。
- **狭い画面のナビゲーションを純粋 CSS ドロップダウンに変更**：非表示 checkbox + `:checked ~ .nav` で実装し、JavaScript に依存せず、JS を無効にしても展開可能；デスクトップはカプセル列を維持。ドロップダウン項目の高さは約 49.9px、メニューボタンは約 46px で、44px のタッチ基準を満たす。
- **ナビゲーションに誤って区切り記号が挿入された問題を修正**：フッターリンクを補う正規表現が先にナビゲーション内の `<a href="./expectations.html">双向约定</a>` にマッチし、`index` / `anti-scam` / `rules` の 3 ページのナビに ` ·` を挿入した（ユーザーのスクリーンショットで指摘）。すべて削除し、再発防止の検証アサーションを追加。
- 狭い画面ブロックに残っていた古い `.nav{gap:8px 6px}` ルールを清掃。

**2026-10-31**

- サイト開設：トップページ「恋愛・婚活データの出所検証を一文で」+ 金銭詐欺防止ガイド + 行動規範 + 双方向の約束の 4 ページを公開、Pages は `main` / ルートを指す。
- トップページの動画カードを元動画リンクに接続：再生ボタン、タイトル、「抖音で元動画を見る」の 3 箇所が抖音の短縮リンクを指す。
- 一時 `references.html`「資料ベース」付録ページを作成し第 5 のナビゲーション項目に追加して、唯一の資料増加点にしたが、**ユーザーが否決したためこのページを撤回**、ナビゲーションは 4 項目に戻った。その後おすすめブロックをトップページに積んだ時期もあったが、これも撤回済み。
- 資料ベース撤回後は「1 ページ 1 動画」を各専門ページの末尾に掲載する方式に変更；その間、双方向の約束ページに第 4 の動画「大龄剩女能有啥筹码」を一時補ったが、この項目は帰属が成立しないとして撤去された。
- 4 ページの `<title>` をキーワード式構造（AAAA-BBBB-CCCC）に変更して 30 文字以内に抑え、`og:*` と `twitter:card` 共有タグを補完；トップページの description / og:description / twitter:description の 3 箇所に《捞女游戏》のキーワードを追加。
- おすすめカードのモバイル最適化：meta 情報を独立したタグに分割、価格を独立した行にして拡大、狭い画面ではボタンを行全体のブロックに変更。
- 「サイト主おすすめのフォロー」を単行の `.follow` から拡張可能な `.follows`（1 つ 1 つの `<li>`）に変更して第 2 の抖音アカウントを収容；その後全体を `picks.html` へ移行。
- ナビゲーションラベル「おすすめ」を 4 文字の「サイト主のおすすめ」に変更し、他の項目と揃えた。注：「金銭詐欺防止ガイド」は 5 文字で、まだ唯一揃っていない項目であり、未処理。
- サイト主おすすめのフォローに実のニックネームを記入（2 つの抖音アカウント、ニックネームは 2026-11-04 のアーカイブ残さない原則に従い本記録から削除）し順序を調整；ニックネームはサイト主が提供したホームページのスクリーンショットから読み取り、抖音側ではプログラムで取得できない。
- `picks.html` を新設し、それまでトップページに積んでいた有料おすすめとフォローアカウントを移出；トップページは 6 節に戻り、「同一の主張の別バージョン」（検証の論拠の証拠であり、おすすめではない）のみを残す。
- 帰属が成立しない 2 本の動画カードを撤去：「73 天闪离分 1500 万房产」は婚姻後の共同財産分割を扱い、金銭詐欺防止ガイドが扱う恋愛期の貸借／贈与とは 2 つの法制度であり、併記すると本ページの「520、1314 は贈与で返還不可」と矛盾する；「大龄剩女能有啥筹码」は双方向の約束「2 つの独立した魂が惹かれ合う」という主張と相反する。両方とも削除し、表現を変えて残すことはしなかった。
- CSS 層の `prefers-reduced-motion` フォールバックを補完（それまでトップページの JS でスクロール数字と棒グラフのみを処理し、フェードインアニメーションと他の 3 ページは未フォールバックで、かつ完了と誤報告していた）。
- 第 4 条の守則の小見出しと本文の重複を修正（原文その条は 1 文だけで、テンプレートを当てて小見出しを付けたため重複した）。
- ブランドのステータスドットを橙赤から緑 `#2f8f5b` に変更（赤は「サイトが閉鎖された」と読まれやすい）；検証・警告の意味の橙赤は維持。
- リポジトリの About に Website リンクを補完；`.gitignore` を新設して `*.txt`/`*.log` を無視。
- 狭い画面のタグ列のはみ出しを修正：タグ間は以前 `&nbsp;` で区切っており、改行不能の一体に固定されていて 320px でカードを破っていた；各タグを独立要素 + `flex-wrap` に変更。

**過程で発生し修正したミス**

- 診断用の 8 個の `.txt` がサイトディレクトリ内に書かれていたため `git add -A` でまとめてコミットされ公開されていた。削除し `.gitignore` を追加。
- 一度、スクリプトのスライス開始点が終了点より後になり、`str.replace('', x, 1)` が CSS を `<!DOCTYPE html>` の前に挿入してしまった（Quirks モードと上部の文字化けを招く）。場所を特定し、1149 個の雑散文字を削除。
- 検証スクリプトが 2 度、偽の結果を出した：正規表現が class 付きタグの直後の文字だけを掴み、入れ子の子要素を漏らして「リスク 0 件」と偽のクリーンを報告；別のバージョンはスタック内でタプルを文字列と比較し、すべての閉じタグを不一致と誤報告。両方とも修正し、結論は構造・バイト・ルール原文で再照合する方式に変更。

## 归档 · 한국어 README.ko.md

## 변경 내역

시간 역순이며, 잘못했다가 고친 항목까지 포함해 있는 그대로 기록합니다.

**2026-12-01** (코드 커밋 `8d8e028`, 2026-12-01 02:50)

- **우호 링크 영역의 닫히지 않은 태그로 인한 사이트 검사 CI 실패 수정**: GitHub 가 「사이트 검사」 #30 / #31 실패를 알렸습니다. 원인은 `54ba698` 이 우호 링크를 세로로 바꾸면서 `<section id="friend-links">` 를 삽입하고 `</section>` 을 빠뜨린 것으로, `check_site.py` 가 `</body>` / `</html>` 태그 불일치와 `<section>` 미닫힘을 보고했습니다. en/ja/ko 생성 페이지도 `i18n_build.py` 가 원본 페이지에서 같은 결함을 복사했습니다. 수정: 중국어 원본 페이지에 `</section>` 을 보충하고 18장 생성 페이지를 재빌드했습니다. 네 관문이 모두 통과했고, 장애 주입으로 닫는 태그를 삭제한 뒤 `check_site` 가 실패하고 복원 후 통과했습니다.

**2026-11-17** (코드 커밋 `448701e`, 2026-11-17 22:57)

- **Google AdSense 도입(사이트 운영자 지시 「내 다른 사이트에도 광고를 노출해라」)**: 여섯 개 중국어 원본 페이지의 `</head>` 앞에 `google-adsense-account` 메타 태그(ca-pub-5270311938787209)와 `adsbygoogle.js` 를 멱등하게 삽입했습니다. en/ja/ko 18장 생성 페이지는 `i18n_build.py` 로 재빌드했습니다(태그에 중국어 문자열이 없고 템플릿을 그대로 통과하므로 i18n 사전 변경 0). `check_site.py` 의 「외부 의존성 0」 검사에 유일한 화이트리스트 `pagead2.googlesyndication.com` 을 추가했습니다. 광고 스크립트는 콘텐츠 수익화 예외이고, 나머지 외부 script 는 계속 실패로 판정합니다. `check_site` / `check_promo_modal` / `check_readme` / `i18n_verify` 모두 통과. Auto Ads 는 호스트 수준 스위치이며, 심사 통과 후 4개 언어 24페이지에 자동 게재되고, 가림이 생기면 「제외 영역」으로 피합니다.

**2026-11-16** (코드 커밋 `97cb6ad`, 2026-11-16 21:16)

- **영어 페이지 상단 탐색 줄바꿈 넘침이 사이트 이름을 덮은 문제 수정(사이트 운영자: 「en 버전 상단 탐색 바가 넘쳤는데 중·일·한국어 버전은 그렇지 않다」)**: 영어 사이트 이름 `Dating Data Fact Check` + 5개 탐색 항목(그중 `Mutual Expectations` / `Owner's Picks` / `Rules of Action` 이 중·일·한보다 모두 김)의 자연 너비가 약 **959px** 인데 `.wrap` 내용 영역은 **896px** 뿐이고(940 − 44 padding), 초과한 63px 때문에 flex 컨테이너가 탐색을 두 줄로 밀어 첫 줄 `top=-12px` 가 **위로 넘쳐 사이트 이름을 덮었습니다**. 중·일·한은 각각 714 / 870 / 826px 로 들어맞아 영어만 깨졌습니다. 수정: 생성기 `i18n_build.py` 의 CSS 상수에 **영어 데스크톱 너비(min-width:761px)에만 적용되는** 규칙을 추가했습니다. header 컨테이너를 970px 로 넓히고, 탐색 항목 `padding:7px 13px → 7px 6px`, 탐색 `gap:4px → 2px`, 사이트 이름 `gap:10px → 6px` 로 줄여 합계 약 907px < 926px 컨테이너가 되도록 했습니다. 그리고 header 에 `height:auto;min-height:60px;flex-wrap:wrap` 을 백업으로 넣어, 향후 문구가 더 길어져도 탐색이 **우아하게 두 번째 줄로 넘어가고**(header 가 자동으로 높아지고 첫 줄 `top` 은 양수 유지), 사이트 이름을 덮지 않습니다. 다른 세 언어의 시각적 결과는 전혀 바뀌지 않았습니다.
- **기계적 강제**: `i18n_verify.py` 의 여섯 원본 페이지 단언에 「영어 header 넘침 방지 규칙을 반드시 유지」 항목을 추가하고, 장애 주입을 25개 그룹에서 **26개 그룹**으로 늘렸습니다(「영어 탐색 padding 을 13px 로 되돌리기」 추가). 이 그룹은 자기 단언에 반드시 걸려야 합니다. 변경은 생성기 CSS 상수 한 곳뿐이며, `--inject` 가 여섯 원본 페이지에 되흘러가고 18페이지를 재빌드했습니다. `--inject` 멱등성과 생성 페이지·생성기 바이트 단위 동기화 두 단언은 계속 통과했습니다.
- **검증**: 헤드리스 Edge + CDP 로 4개 언어 × 6페이지 × 16단계 너비(1440→320)를 실측했습니다. 수정 전 영어 index/anti-scam/rules 세 페이지는 1440 에서 `rows=2`, `liTops=[-12,32]` 였고, 수정 후 12개 페이지 시나리오가 1440 에서 모두 `rows=1`, `liTops=[10]` 로 중국어/일본어/한국어와 일치했습니다. 940px 및 860px 에서 header 는 백업 규칙에 따라 84 / 75px 로 높아지고 탐색은 한 줄로 글자를 덮지 않았습니다. `check_site` / `check_promo_modal` 11/11 / `check_readme` / `i18n_verify` 모두 통과. 스크린샷 `D:/WorkBuddy-Cache/shots/factcheck-nav/en-1440-head-2x.png` 에서 육안으로 다섯 항목이 한 줄이고 겹침이 없음을 확인했습니다.

**2026-11-16** (코드 커밋 `ff1457f`, 2026-11-16 15:23)

- **중국어·영어·일본어·한국어 4개 언어 추가(사이트 운영자 지시: 「중·영·일·한을 추가하고, 모바일 표시는 CN, EN, JP, KR 로 하고, 클릭해서 펼치는 메뉴를 따로 만드는 게 좋겠다」)**: 사이트 운영자가 확인한 「哈韩 사이트 그대로·완전한 4개 언어」 방안대로 구현했습니다. 온라인 기계 번역에 연결하지 않고, 여섯 장의 중국어 페이지가 유일한 문구 출처이며, `scripts/i18n-data.tsv` 에 **465개 항목**의 중국어 원문 → en/ja/ko 번역(약 1.34만 자)을 수록했습니다. `scripts/i18n_build.py` 가 `en/`, `ja/`, `ko/` 각 6페이지, 총 **18장의 완전하고 독립적인 HTML** 을 생성합니다. 생성 페이지는 현지화된 `html lang`, `canonical`, `og:url`, `og:locale` 을 갖추고, 사이트 내 리소스에는 `../` 를 일괄 추가하며, JS 를 꺼도 읽을 수 있고 URL 을 따로 공유할 수 있으며 외부 의존성이 0입니다.
- **언어 전환기**: `<details class="lang-switch">` 는 순수 CSS 클릭 드롭다운으로, 데스크톱에서 `中文 / English / 日本語 / 한국어` 를 표시하고 **모바일 ≤640px 에서 `CN / EN / JP / KR` 을 표시합니다.** 긴 이름은 `clip:rect(0,0,0,0)` 로 시각적으로 숨기되 스크린 리더에는 남기고, 현재 언어는 `is-current` + `aria-current` 로 강조합니다. 여섯 장의 중국어 페이지 각각에 hreflang 4개를 보충했으며, 메뉴는 링크일 뿐이고 중국어 원본 페이지는 런타임 번역을 하지 않습니다.
- **3계층 기계적 강제**: `scripts/i18n_verify.py` 가 순수 함수 단언(사전, 메뉴, 18페이지 바이트 단위 동기화, SEO 현지화, `../` 경로, 중국어 원문 잔존, script 내 중국어 문자열)을 수행하고, **25개 그룹의 표적 장애 주입**이 각각 「원본 페이지와 동기화되지 않음」으로 넘어가지 않고 자기 단언의 오류에 반드시 걸려야 합니다. 또한 `--inject` 멱등성과 생성기가 원본 페이지에 canonical 이 없을 때 9개의 현지화 head 태그를 자동 보충하는 것을 검증합니다. CI 에 두 단계가 추가됐습니다. 검증기 실행, 재빌드 후 `git diff --exit-code -- en jp ko`. push 트리거 경로에 4개 언어 디렉터리, 사전, 빌더, 검증기를 보충했습니다. `.gitattributes` 를 새로 추가해 줄바꿈을 LF 로 고정했으며, Windows `core.autocrlf` 가 Ubuntu CI 에서 페이지 전체를 거짓 실패로 판정하는 것을 막습니다.
- **검증**: `check_site.py --no-remote` 여섯 페이지 모두 통과, `check_promo_modal.py` 11/11, `i18n_verify.py` 모두 통과(VERIFY / GENERATOR / INJECT / SELF-TEST 25/25), 재빌드 diff 0. 헤드리스 Edge + CDP 로 **13개 실제 렌더링 시나리오**(1440px 데스크톱 + 320px 모바일, 중/영/일/한, 5개 내용 페이지와 404)를 확인한 결과 모두 가로 넘침이 없고, 클릭 드롭다운이 작동하며, 모바일 접힘 상태에는 짧은 코드만 표시되고, 중국어 페이지에서 EN 클릭과 번역 페이지에서 CN 클릭의 왕복 이동이 모두 올바른 페이지로 가고 `html lang` / 강조가 동기화됐습니다. 스크린샷으로 육안 검수했습니다.
- **잘못했다가 고친 항목, 있는 그대로 기록**: ① `404.html` 중국어 원본 페이지에 원래 canonical / `og:*` 가 없었는데 생성기가 「기존 것 교체」만 하고 보충하지 않아 404 번역 페이지 세 장이 실패했습니다. 태그가 없을 때 `</head>` 앞에 현지화 메타데이터를 자동 보충하도록 바꾸고 원본 페이지는 건드리지 않았습니다. ② `--inject` 의 메뉴 템플릿 첫 줄에 공백 4개가 들어 있어 실행할 때마다 기존 들여쓰기에 한 겹씩 겹쳐 파일이 계속 변했습니다(비멱등). 템플릿 첫 줄을 들여쓰기 없이 바꾸고 일회성 들여쓰기 정규화를 했으며, 검증기에 멱등 단언 + 장애 주입을 추가했습니다. ③ 초기 장애 주입이 맨 URL 로 치환해 앞의 hreflang 줄을 먼저 매칭되어 「재빌드 동기화 안 됨」에 딸려 실패할 뿐, 그 단언은 전혀 검증되지 않았습니다. 정확한 태그 치환으로 바꾸고 각 장애 그룹에 「반드시 걸려야 하는 오류 부분 문자열」을 추가했습니다. ④ 320px 에서 새 언어 버튼이 사이트 기존 「메뉴」 버튼을 세로 두 줄로 밀었습니다. 두 버튼 모두 `flex:none` 으로 두고 브랜드 이름만 축소했습니다. ⑤ 404 페이지 가운데 정렬 카드에서 플로팅 드롭다운이 큰 `404` 숫자를 덮었습니다. 펼칠 때 문서 흐름을 차지해 내용을 아래로 밀도록 바꾸고, 데스크톱과 모바일 모두 `overlaps404Number: false` 를 실측했습니다. ⑥ 전체 내용은 `CHANGELOG.md` 와 `PITFALLS.md` 참조.
- **같은 배치 미푸시**: 다른 저장소 `a-reason-for-korea` 의 「Douyin → TikTok」 번역 수정이 로컬에 커밋됐고(`19b1330` / `69afbb7`), 이 저장소와 이번 배치 모두 **로컬 커밋만 하고 푸시하지 않았습니다.** 사이트 운영자의 결정을 기다립니다.

**2026-11-13**

- **팝업 문구를 홍보 표현으로 변경(사이트 운영자 2026-11-13: "이건 비고가 아니라, 알지? 정확히 말하면 사이트 운영자의 세 번째 웹사이트를 홍보하는 거다")**: `promo-modal.js` 의 `notePrefix` 를 「비고 · 이것은 사이트 운영자의 세 번째 새 웹사이트입니다:」에서 「사이트 운영자의 세 번째 웹사이트를 홍보합니다:」로 바꿨고, 링크 문구와 href 는 그대로 유지했습니다(여전히 클릭 가능, 여전히 `a-reason-for-korea` 가리킴), `?v` 는 4로 올렸습니다. 검사기 `check_promo_modal.py` 의 `NOTE` 상수도 홍보 문구로 바꾸고 **역방향 단언을 하나 추가했습니다.** 주석을 벗긴 보이는 문구에 「비고」가 나타나기만 하면 실패로 판정하며, 장애 주입을 10개 그룹에서 11개 그룹으로 늘렸습니다(「비고 표현으로 되돌리기」 추가). 11/11 실패 판정, 주 검사는 모두 통과.- **누락된 기록 하나 보충**: 이전 배치 `ec27981` (15분 쿨다운 제거, 홈페이지 새로고침 시 반드시 팝업)은 코드와 검사기만 바꿨고, 이 README 의 규칙 절에는 여전히 「같은 브라우저에서는 15분에 한 번만 / localStorage 로 연 시간 기록」이 적혀 있었습니다. 「쿨다운을 전혀 두지 않는다」로 정정했고, 규칙 절에 그 옛 표현이 더 이상 나타나지 않습니다.
- **홈페이지에 「새 사이트 공지」 팝업 추가(사이트 운영자: shuangxiugou 홈페이지 팝업 논리대로 세 번째 새 사이트에도 하나 만들기)**: `promo-modal.js` 를 새로 추가했습니다(의존성 0, 스타일과 DOM 직접 주입), `index.html` 에 `?v=1` 을 걸었습니다. 사양: 로드 후 800ms 에 자동으로 뜨고, **5초 잠금**(그동안 × 를 눌러도 흔들리기만 하고 닫히지 않음), 시간이 지나면 「오른쪽 위 × 를 눌러 닫기」 알림. **× 만 눌러 닫히고, 배경 빈 곳 클릭과 Esc 는 닫히지 않습니다.** 문구는 이 사이트의 출처 검증 기준(출처를 찾을 수 없는 숫자는 명시하고, 확인 가능한 것은 출처와 표본 기준을 붙이고, 「한 마디 먼저 묻기」 습관을 유지)을 중심으로 작성했고, 사이트 운영자 요청에 따라 「이것은 사이트 운영자의 세 번째 새 웹사이트입니다」라고 적었습니다. 15분 쿨다운, 초점 관리, `prefers-reduced-motion` 대체도 함께 제공했습니다.
- **기계적 강제**: `.github/scripts/check_promo_modal.py` 를 새로 추가했습니다(사양 단언 + 8개 그룹 장애 주입 자체 검사)하고 「사이트 검사」 워크플로에 걸었습니다. push 트리거 경로에 `*.js` 를 보충해 스크립트만 바꿔도 CI 가 실행됩니다. 이 README 의 팝업 규칙 절과 변경 내역도 함께 동기화했습니다.
- **검증**: 기존 두 검사기 `check_site.py --no-remote` / `check_readme.py` 는 모두 통과했고, 새 검사기는 8/8 장애 주입이 실패로 판정됐습니다. 헤드리스 Edge + CDP 로 5초 안에 × 클릭 / 배경 클릭 / Esc 는 모두 닫히지 않고, 5초 뒤 × 클릭에서만 닫히는 것을 실측했으며, 데스크톱과 390px 좁은 화면 스크린샷으로 육안 검수했습니다.

**2026-11-07**

> 이 날짜는 시간 역순입니다. 맨 위 항목이 최종 상태입니다. 아래에 남긴 몇 항목은 「blob 이 blog 로 잘못 들린」 기간의 과정 기록으로, 있는 그대로 보존하고 역사를 고치지 않습니다. 당시 이를 근거로 진행한 사이트 내 디렉터리 이전은 이번 배치에서 철회했습니다.

- **오해 정정: 자료는 blog 가 아니라 blob, 두 이미지를 `.enc` 암호문 + 브라우저 로컬 복호화로 변경(사이트 운영자 15:39 지적)**: 사이트 운영자가 `why-shuangxiugou.html` 의 「사진 이스터에그」 스크린샷과 `blob:` 로 시작하는 주소를 보여 주며 「내가 blob 을 blog 라고 말했다」고 명확히 했습니다. 앞선 세 차례에 blob 을 디렉터리 이름으로 듣고 주소를 거듭 물어본 끝에 결국 파일을 `assets/` 에서 사이트 내 디렉터리로 옮기고 잘못된 규칙까지 README 에 박아 넣은 것 모두가 이번 배치에서 철회할 대상입니다. 지금은 참고 페이지 메커니즘대로 다시 만들었습니다. 평문 jpg 두 장과 그 사이트 내 디렉터리를 통째로 제거하고, `assets/soul-2019-comments-{1,2}.jpg.enc` 두 개의 암호문 컨테이너로 바꿨습니다(PBKDF2-SHA256 21만 회 + AES-256-GCM, `scripts/encrypt-shots.mjs` 가 저장소 외부 백업 디렉터리에서 생성하고 왕복 자체 검사 수행). `picks.html` 의 `<img>` 에는 `data-enc` 만 적고 `src` 는 적지 않습니다. `shot-vault.js` 를 새로 추가해 암호문을 가져오고 로컬에서 Blob 으로 복호화한 뒤 `URL.createObjectURL` 로 `blob:` 주소를 생성해 `img.src` 에 씁니다. 페이지 소스 코드, 저장소, 네트워크 패널 어디에도 바로 열 수 있는 정적 이미지 주소가 더 이상 없습니다. 평문 원본은 저장소 외부 `factcheck-素材备份/` 에 두고, `.gitignore` 가 평문 자료 확장자와 사이트 내 디렉터리를 차단합니다.
- **복호화 실패를 조용히 넘기지 않음**: `#shots-grid` 는 기본적으로 숨기고 두 장이 모두 복호화된 뒤에만 펼칩니다. `#shot-status` 에 진행／실패 빨간 글씨를 표시하고, 실패 시 만들어 둔 blob URL 을 취소합니다. 라이트박스에 `if(!src)return;` 가드를 추가해 복호화 전 클릭 시 빈 틀이 뜨지 않습니다. `<noscript>` 대체 문구는 이미지를 보려면 JavaScript 를 켜야 한다고 설명합니다.
- **두 저장소의 규칙과 단언을 함께 blob 으로 되돌림**: 이 README 의 확장 약속, 구조 트리, 로컬 미리보기 설명, 상대 `shuangxiugou` 의 README 「자료 링크 규칙」과 `verify.mjs` §22(§22a2 를 추가해 「현행 규칙에 blog 표현이 남아 있지 않아야 함」을 잠금). 이 저장소의 `.github/scripts/check_site.py` 에서 `check_asset_policy()` 를 「이전 상태 머신」에서 blob 경로 검사로 다시 썼습니다. README 규칙 원문 + 현행 규칙에 blog 잔존 없음, 저장소 내 평문 자료 0, 암호문 컨테이너의 버전／알고리즘／반복 횟수／base64 필드가 유효하고 name 이 일치함, 페이지의 모든 `img` 에 `data-enc` 만 적고 정적 이미지 URL 이 없음, `shot-vault.js` 가 실제로 `URL.createObjectURL` 을 쓰고 양쪽 암호가 일치함, 확대 클릭과 사실 정정이 되돌아오지 않음. `Parser` 에서 http 이미지에 열어 둔 화이트리스트는 완전히 삭제했습니다.
- **검증**: `check_site.py --no-remote` 6페이지 모두 OK, `check_readme.py` 8개 외부 링크 모두 통과. 헤드리스 Edge + CDP 실제 렌더링에서 두 `img.src` 가 모두 `blob:` 로 시작하고, 디코딩 크기가 1080×2280 / 750×1334 이며, 그리드가 펼쳐지고 상태 표시가 비워지고, 확대 클릭 시 라이트박스 이미지가 정상 로드되고 Esc 로 닫히는 것을 확인했습니다. 스크린샷으로 깨진 이미지, 빈 틀, 겹침이 없음을 육안 확인했습니다. **22개 그룹의 장애 주입**(4개 그룹의 양성 대조 포함)이 모두 예상대로였고, 바이트 단위 복원 후 두 저장소 검사기가 다시 모두 통과했습니다. 상대 사이트는 암호화된 verify 1453개 항목이 모두 통과했습니다.
- **정직한 기준**: 복호화 암호가 `shot-vault.js` 에 적혀 있어 공개나 다름없으며, 이 방식은 「저장소에 평문이 남지 않고 페이지에 정적 이미지 주소가 노출되지 않는 것」만 해결하고 접근 제어가 아닙니다. 04절 두 이미지는 공개 보존된 증거이며 Star 잠금을 두지 않습니다. (2026-11-07 16:14 · 커밋 `19c8a8d`)
- **두 원본 이미지가 실제로 blog 형식 링크로 변경(사이트 운영자 14:33 재확인 후 구현)**: 사이트 운영자가 「내가 열면 여전히 `assets/soul-2019-comments-1.jpg` 와 `-2.jpg` 인데, 대체 뭘 한 거야?」라고 지적했습니다. 있는 그대로 되짚으면, 앞선 두 배치는 README 규칙 문구와 `check_site.py` 만 바꿨고(링크 교체를 위한 사전 작업), **`picks.html` 의 `img src` 는 한 글자도 바뀌지 않았습니다.** 중간에 사이트 내 `/blog/` 방안을 시도했다가 「파일이 여전히 저장소에 있어 규칙과 충돌한다」는 이유로 스스로 철회해 일이 도중에 멈췄습니다. 이번 배치에서 사이트 운영자가 준 `picks.html` 소재 사이트에 맞춰 구현했습니다. 두 `src` 를 전체 https 인 `https://dujeongil-galaxy.github.io/dating-data-factcheck/blog/soul-2019-comments-{1,2}.jpg` 로 바꾸고, 자료 파일을 `assets/` 에서 `blog/` 로 옮기고, 옛 평문 경로를 삭제했습니다. README 의 「이전 대기／주소를 임의로 만들어서는 안 됨」 같은 구식 표현도 실제 구현 형태로 바꾸고 규칙 원문 자체는 유지했습니다. `check_site.py` 도 「이전 완료」로 강화했습니다. `./assets/` 상대 경로로 되돌아감, 링크에 `/blog/` 없음, https 아님, `assets/` 평문 재등장, `blog/` 에 미등록 자료 등장, 두 이미지가 모두 이전되지 않음, README 규칙 삭제는 모두 실패로 판정합니다. 7개 그룹 장애 주입이 모두 실패로 판정되고 바이트 단위 복원 후 두 검사기가 다시 모두 통과했습니다. **선택을 있는 그대로 한 줄 기록**: 파일은 여전히 이 GitHub Pages 사이트의 `/blog/` 경로 아래에 있습니다(단순히 `assets/` 평문 경로는 아니게 됨). 사이트 운영자가 원하는 것이 GitHub 완전 이탈이라면 외부 blog／이미지 호스팅 주소를 여전히 필요로 하며, 그때 `src` 를 바꾸고 `blog/` 파일을 삭제하면 됩니다. (2026-11-07 14:43 · 커밋 `af606ed`)
- **blog 자료 링크 이전의 선행 개조(해당 배치 중 앞선 시점)**: 사이트 운영자가 13:53 에 온라인 두 이미지가 여전히 `assets/...jpg` 이고 blog 링크가 아니라고 지적했습니다. 「어떤 두 장인지 모른다」가 아니라는 점을 확인했습니다. 바로 `picks.html` 04절의 그 두 장입니다. 막힌 지점은 **blog 목적지 주소**였습니다. 계정 아래 공개 저장소 9개에 blog 사이트가 없고, `dujeongil-galaxy.github.io/blog/` 등 후보 URL 5개가 모두 404 였으며, 사이트 내와 과거 대화 어디에도 blog 형식 URL 선례가 없었습니다. 따라서 URL 을 지어내서도, 이전했다고 가장해서도 안 됐습니다. 이 배치에서는 먼저 실제 기술적 막힘을 하나 없앴습니다. `check_site.py` 가 원래 **모든** `http` 로 시작하는 `img src` 를 `external_assets` 로 세고 「외부 의존성 0」으로 실패 판정해, 주소를 받아도 바꿀 수 없었습니다. 이제 「화이트리스트 내 + `https://`」인 기존 두 원본 이미지만 예외로 하고, `script` / `stylesheet` / 미등록 외부 이미지는 계속 모두 실패로 판정합니다. `check_asset_policy()` 에 이전 상태 머신을 추가했습니다. **blog 외부 링크로 바꾼 뒤 `assets/` 아래 해당 평문 jpg 는 동시에 삭제해야 하며, 그렇지 않으면 실패**(「GitHub 저장소에 평문으로 두지 말라」는 원칙 이행). 상대 경로 + 평문 잔존＝이전 대기, 외부 링크 + 평문 삭제＝이전 완료, 두 상태 모두 정상입니다. 7개 그룹 장애 주입(기준선 / 단일 이미지 이전 / 전체 이전 3개 양성 대조 포함)이 모두 예상대로였고, 바이트 단위 복원 후 두 검사기가 다시 모두 통과했습니다. **`picks.html` 의 `img src` 와 `assets/` 의 두 jpg 는 이번 배치에서 건드리지 않았고, 여전히 이전 대기 상태로 사이트 운영자가 blog 주소를 주기만 기다렸습니다.** (2026-11-07 14:04 · 커밋 `9d99612`; 이 문장은 당시 상태를 있는 그대로 기록한 것이며, 이전은 14:43 에 `af606ed` 가 완료했습니다. 이 날짜 첫 항목 참조.)
- **04 주의 절 사실 정정(사이트 운영자가 2026-11-07 「섞지 말라」고 명확히 요구)**: 원래 적었던 「Soul 순간 광장에서 게시물 아래 논쟁으로 많은 사람과 다툰 뒤 신고를 받아 계정이 정지됐다」는 틀렸습니다. 실제 상황은 이렇습니다. 그 「순간」 아래에서 다툰 것은 댓글 영역의 그 사람들끼리였고, 사이트 운영자는 그 아래에서 누구와도 다투지 않았습니다. 사이트 운영자가 그 무렵 다른 사람과 갈등을 빚은 것은 **개인 메시지**에서였으며 그 게시물과는 다른 일입니다. **계정 정지는 그보다 앞선 건(대략 2017 또는 2018년)이고**, 이 게시물은 2019년 또는 2020년이므로 두 일은 별개이며 인과로 엮을 수 없습니다. 기억나지 않는 연도는 기억나지 않는다고 그대로 적고, 대신 조사하거나 채우지 않습니다.
- 제목, 시간 표시, 본문(두 단락으로 분할), 관리자 답변 부분의 귀속 설명, 그림 설명, 경계 설명, 푸터 설명을 모두 동기화했습니다. 그림 설명의 「사이트 운영자는 당시 댓글 영역에서 논쟁에 참여했다가 신고로 계정이 정지된 쪽이다」를 「사이트 운영자는 이 게시물의 댓글 영역에서 논쟁에 참여하지 않았고, 계정 정지는 더 앞선 다른 일이며 이 두 이미지와는 무관하다」로 바꿨습니다. 다섯 페이지 푸터와 `picks.html` 첫 화면 「최종 업데이트」를 2026-11-07 로 통일했습니다.
- **겸해서 과거 자기모순 한 곳 수정**: 푸터 설명에 원래 「댓글 영역 스크린샷과 참여자 닉네임은 일절 전재하지 않는다」가 남아 있어 11-06 의 「두 스크린샷 원본 그대로 보존」 결정과 충돌했습니다(당시 동기화 누락). 「원본 그대로 보존, 클릭 확대 가능, 지목·지정 없음, 공격적인 원래 말 되풀이 없음」으로 바꿨습니다.
- **두 원본 이미지 클릭 확대 가능**: 각 이미지를 `<button class="shot-zoom">` 로 감쌌고(`aria-label`, `:focus-visible` 포커스 테두리 포함), 클릭하면 순수 인라인 JS 가 `body > .lightbox` 전체 화면 배경을 만들어 원본 이미지를 표시하며, 배경 클릭이나 Esc 로 닫고 `body.overflow` 를 복원합니다. 그림 설명에 「이미지를 클릭하면 확대해 볼 수 있습니다」 안내를 추가했습니다. 외부 의존성 없고 JS 라이브러리 없으며, 좁은 화면 padding 은 12px 로 조였습니다.
- **자료 링크 규칙 확정**: 사이트 운영자가 「링크를 blog 형식으로 바꾸고, GitHub 저장소에 평문으로 두지 말라. 내가 명시적으로 평문이라고 하지 않는 한 모두 blog 를 사용하라. 이 규칙을 GitHub 저장소 README 에 기록하고 규칙을 확정하라」고 요구했습니다. 확장 약속에 규칙 원문을 추가하고 04절 설명, 구조 트리, 외부 의존성 0 설명을 함께 동기화했습니다. 현재 `assets/` 의 두 jpg 는 사이트 운영자가 11-06 명시적으로 평문 보존을 요청한 과거 예외로, **화이트리스트 + 이전 대기**로 등록했습니다. 사이트 운영자가 blog 주소를 주면 즉시 blog 형식 링크로 바꾸고, 저장소 내 파일을 삭제하고 화이트리스트를 동기화합니다.
- **기계적 강제**: `.github/scripts/check_site.py` 에 `check_asset_policy()` 를 추가해 ① README 규칙 원문 ② `assets/` 평문 자료 화이트리스트 ③ 페이지 `img src` 는 화이트리스트만 참조 가능 ④ 두 이미지의 확대 버튼과 라이트박스 논리 ⑤ 옛 잘못된 인과와 사실 정정이 되돌아오지 않음을 잠갔습니다. 어느 하나라도 충족되지 않으면 종료 코드 1. 「새 검증에는 장애 주입이 필수」에 따라 **7개 그룹 장애 주입, 7/7 실패 판정**을 수행하고 바이트 단위 복원 후 전체 검사가 다시 모두 통과했습니다.
- 검증: `check_site.py --no-remote` 통과(6페이지 모두 OK, 탐색/푸터 일치), `check_readme.py` 통과(8개 외부 링크 모두 통과, 자리표시자 0, 표 열 수 0), 헤드리스 Edge + CDP 실제 렌더링에서 사실 정정 문구, 두 확대 버튼, 배경 열기와 Esc 닫기가 모두 정상임을 확인했고, 스크린샷에 잘림도 넘침도 없었습니다.

**2026-11-06**

- **04 주의 절에 당시 댓글 영역 원본 스크린샷 두 장 추가**: 사이트 운영자가 2026-11-05 에 먼저 「전재하지 말라」고 했다가 11-06 에 「그 2장 스크린샷은 새 웹사이트에 넣어라」로 말을 바꿔 새 지시에 따라 실행했습니다. 전날 2026-11-05 기록의 「자료 전재하지 않음」 항목은 당시 실제 결정이었으므로 **보존하고 고치지 않으며**, 변경은 이 항목에 반영했습니다.
- 두 이미지를 `assets/soul-2019-comments-1.jpg`, `soul-2019-comments-2.jpg` 로 원본 그대로 복사했고, 자르거나 글자를 바꾸지 않았으며, `img src` 는 로컬 상대 경로를 쓰고 외부 리소스를 전혀 로드하지 않습니다. `.shots` 스타일을 추가해 좁은 화면(760px 이하)에서는 자동으로 한 열로 바뀌고, 이미지 `width:100%` 가 컨테이너를 찢지 않습니다.
- 그림 설명은 사이트 운영자가 강조한 「**그 여자는 내가 아니다**」에 맞춰 기준을 못 박았습니다. 스크린샷의 게시자, 댓글 작성자, 모든 아바타와 닉네임은 당시 플랫폼의 다른 사용자들이며, 하나도 사이트 운영자 본인이 아닙니다. 이미지 속 여성 계정과 여성 아바타 역시 사이트 운영자가 아닙니다. 닉네임이 「나」로 표시된 항목은 스크린샷을 찍은 기기에 당시 로그인돼 있던 계정 표기일 뿐이며, 이를 근거로 신원을 가리키지 않습니다. 사이트 운영자는 「당시 댓글 영역에서 논쟁에 참여했다가 신고로 계정이 정지된 쪽」으로만 설명했고, **어떤 계정도 지목하거나 가리키지 않으며**, 댓글 속 공격적인 원래 말도 되풀이하지 않습니다.
- 04절 경계 설명과 절 머리 설명을 「스크린샷 전재하지 않음」에서 「원본 그대로 보존, 현장 보존만 하고 사실 인정은 하지 않음」으로 동기화했습니다. README 페이지 목록, 확장 약속, 구조 트리도 함께 동기화했습니다. 다섯 페이지 푸터와 `picks.html` 첫 화면 「최종 업데이트」를 2026-11-06 으로 통일했습니다.
- **검사기에서 발목을 잡힌 일, 있는 그대로 정정**: 두 이미지는 `<img ... />` 자기 폐쇄 작성 방식을 썼는데, 커밋 전 2단계 `check_site.py` 를 실제로 실행하자 **실패**했습니다. 「태그 불일치: `</img>` 305 / 309행 스택 top=figure」, 종료 코드 1. 위에 처음 적었던 「커밋 전 두 단계 검사 종료 코드가 모두 0」은 전날 템플릿을 따라 미리 쓴 것이지 실측 결과가 아니었으므로, 지금 정정합니다. 실행하지도 않은 좋은 결과를 기록에 남기지 않습니다.
- 원인은 페이지가 아니라 검사기 자신에게 있었습니다. `HTMLParser` 는 자기 폐쇄 태그를 만나면 `handle_startendtag` 를 콜백하고, 기저 클래스 기본 구현은 「여는 태그 + 닫는 태그」를 각각 한 번씩 호출합니다. 그런데 `img` 는 `VOID_TAGS` 에 속해 `handle_starttag` 에서 일부러 스택에 넣지 않으므로, 남는 닫는 태그 콜백이 실제 스택 top 인 `figure` 를 `img` 와 맞추려 해 오탐이 발생했습니다. 페이지 HTML 자체는 적법하며, **검사기에 맞추려 페이지를 고치지 않았습니다.**
- 수정: `.github/scripts/check_site.py` 에서 `handle_startendtag` 를 명시적으로 덮어썼습니다. 빈 요소는 여는 태그만 처리하고, 빈 요소가 아닌 것은 여전히 「열기 + 닫기」로 짝지우며, 기존 검사 강도가 떨어지지 않습니다. 수정 후 두 단계 검사 종료 코드가 모두 0 이었습니다(README 외부 링크 8개 모두 통과, 페이지 6개 모두 OK).
- 「새 검증에는 장애 주입이 필수」라는 규칙에 따라 8개 그룹 검증을 했습니다. 3개 그룹의 정상 경로(적법한 자기 폐쇄 `img`, 여러 빈 요소 자기 폐쇄, 자기 폐쇄 비어 있지 않은 태그의 동등한 짝)는 모두 통과하고, 5개 그룹의 비정상 경로(`</img>` 명시, `div` 불일치, 태그 미닫힘, 자기 폐쇄 비어 있지 않은 태그 불일치, 자기 폐쇄 비어 있지 않은 태그 외부 미닫힘)는 모두 실패로 판정됐습니다. 예상과 다른 그룹은 0개였습니다.

**2026-11-05**

- **`picks.html` 에 「04 주의」 절 추가**, 사이트 운영자 요청에 따라 추천 영역 아래에 붙였고, 새 페이지도 새 탐색 항목도 만들지 않았습니다. 2019년 또는 2020년(사이트 운영자가 기억하지 못함)에 Soul 「순간」 광장에서 사람과 논쟁한 뒤 신고를 받아 계정이 정지됐고, 피드백 후 관리자가 백그라운드에서 답변한 그 한 마디 원문, 그리고 요즘 남성이 여성에게 접근／개인 메시지를 보내는 데 돈을 내야 한다는 관찰을 적었습니다. 사이트 운영자의 판단 「이건 플랫폼이 남성이 여성을 위해 돈을 쓰고 알랑거리는 것을 기본으로 인정하는 건가, 알랑거림 경제를 조장하는 건가?」는 원문 그대로 별도 단락으로 수록했습니다.
- 플랫폼은 사이트 운영자 확인에 따라 Soul 로 특정했습니다. 연도는 대신 조사하거나 채우지 않았습니다. 이 절은 「개인 경험과 관찰, 데이터 검증 아님」으로 명확히 표시했습니다. 이 사이트는 Soul 의 현재 유료 규칙과 신고 처리 규칙을 독립적으로 확인하지 않았으므로 App 내 실시간 표시를 기준으로 하며, 해당 플랫폼이나 어떤 집단에 대한 전반적 평가도 아닙니다.
- **자료 전재하지 않음**: 사이트 운영자가 제공한 두 장의 댓글 영역 스크린샷은 업로드하지 않고 외부 링크도 걸지 않았으며, 참여자 닉네임과 댓글 속 공격적인 원래 말은 일절 페이지에 쓰지 않았습니다. 페이지에는 플랫폼 관리자가 사이트 운영자 본인에게 답변한 그 한 마디만 인용했습니다.
- 페이지 위치가 「추천만 게시」에서 「추천과 주의」로 확대됐습니다. `<title>`, description, eyebrow, `<h1>`, lede, meta 개수(「주의 1건」 추가), 푸터 설명을 동기화했고, 다섯 페이지 푸터 「최종 업데이트」를 2026-11-05 로 통일했습니다. 01~03절은 여전히 추천만 걸고, 04절에는 구매·가입·다운로드 링크를 전혀 걸지 않으며, 사이트 외부 인용 위치 지정을 위해 `id="avoid"` 를 걸었습니다.
- `.avoid` 계열 스타일을 추가했습니다(danger 색상 계열, 인용 블록, 실행 가능한 세 가지 목록, 경계 설명). 좁은 화면 padding 과 reduced-motion 은 기존 규칙을 따랐고, 외부 리소스는 도입하지 않았습니다.
- README 의 페이지 목록, 확장 약속(세 절 → 네 절), 구조 주석, 이 절 기록을 함께 동기화했습니다.
- 커밋 전 로컬에서 두 단계 검사를 모두 실행했습니다(README + 전체 HTML 페이지), 종료 코드는 모두 0 이었습니다.

**2026-11-04**

- **전체 41개 커밋을 재작성해 옛 커밋의 제3자 계정 정보를 지움**: 사이트 운영자 요청에 따라 `git filter-branch` 로 `--tree-filter` 와 `--msg-filter` 를 동시에 실행해 닉네임, Douyin 계정, 사용자 홈페이지 링크, WeChat 계정, 소개 원문, 팔로워·좋아요 수를 기록에서 「삭제됨」 문구로 바꿨습니다. 재작성 후 재검사: HEAD 에서 도달 가능한 모든 커밋에 잔존 0, 커밋 설명에 잔존 0, 로컬 객체 저장소는 `reflog expire` + `gc --prune=now` 후 blob 122개가 모두 깨끗했습니다. 재작성 전후 HEAD 의 파일 내용은 한 글자도 바뀌지 않았습니다(`git diff` 비어 있음). 이어 `--force-with-lease` 로 강제 푸시해 `main` 을 덮어썼습니다.
- **다만 있는 그대로 적어야 한다: 강제 푸시가 서버 데이터를 실제로 지우지 못했다.** 옛 커밋 해시로 원본 파일을 가져오는 것을 실측한 결과 GitHub 는 여전히 200 을 반환했고 내용에 지워진 필드가 모두 들어 있었습니다. 강제 푸시는 옛 커밋을 브랜치에서 떼어낼 뿐 객체는 서버에서 여전히 도달 가능하며, 완전히 지우려면 GitHub 고객 지원 티켓을 내거나 저장소를 삭제 후 재구축해야 합니다. 「보관 백업을 남기지 않는다」는 말은 사이트와 브랜치 수준에서는 지켜졌지만 GitHub 서버 수준에서는 아직 지켜지지 않았습니다.
- README 에서 재작성된 커밋을 가리키는 해시 참조 두 곳을 지웠습니다(해시에 도달할 수 없게 됐으므로 남겨 두면 옛 데이터에 이정표를 세우는 셈). 이 페이지의 나머지 기록은 사건만 설명하고 지워진 필드를 되풀이하지 않습니다.
- **두 번째 재작성: 커밋 설명만 바꿔 무효 해시를 가리키는 참조 제거**. 첫 재작성 후 재검사에서 사이트 파일과 온라인 페이지에는 옛 해시가 없었지만, **도달 가능한 두 정보 자체의 커밋 설명에 떼어낸 커밋의 해시가 적혀 있었습니다**(하나는 Actions 트리거 누락 기록, 하나는 변경 내역 대조 기록). 그리고 그 두 옛 커밋 내용에는 지워진 필드가 여전히 들어 있었습니다. GitHub 는 커밋 설명을 렌더링하므로 이는 입구를 남긴 셈이었습니다. `--msg-filter` 만 붙인 재작성으로 두 해시를 「(해시 무효)」로 바꿨고, 재작성 후 HEAD 의 트리 객체는 재작성 전과 완전히 같았으며(`d567b64`), 내용은 한 글자도 바뀌지 않았습니다. 재검사 결과: 도달 가능한 42개 커밋 설명에 고아 해시를 가리키는 참조가 더 이상 없고 사이트 파일도 0 입니다. 역대 누적 48개의 고아 해시는 여전히 GitHub 서버 캐시에서 도달 가능하지만(이 사이트로는 지울 수 없음), 이제 사이트 내 입구는 전혀 없습니다. 사이트 운영자는 이 수준의 잔존을 받아들이기로 했고, 삭제 후 재구축이나 고객 지원 티켓은 더 진행하지 않았습니다.
- **재작성 후 다시 강제 푸시**(`--force-with-lease` 에 전체 예상 해시 포함), CI 네 단계와 Pages 배포가 모두 통과했습니다.
- 재작성 전 전체 기록을 로컬 백업 파일로 묶었습니다(사이트 디렉터리 밖에 두고 커밋하지 않음). **그 백업에는 지워진 필드가 여전히 포함돼 있으며**, 이번 되돌릴 수 없는 작업의 유일한 롤백 경로입니다. 사이트 운영자가 롤백이 필요 없음을 확인한 뒤 삭제할 수 있습니다.
- **《捞女游戏》모바일 진입점 보충**: 사이트 운영자가 준 단축 링크를 풀어 보니 TapTap 의 모바일 페이지였습니다(제작사는 동일한 전방 스튜디오이며, 페이지에 「Steam 이식」이라고 자술). 카드 제목은 원래 이름 《捞女游戏》 로 두고, 「이름에 관하여」에 한 줄을 보충했습니다. TapTap 쪽에는 개명된 《情感反诈模拟器》 가 걸려 있지만, 이 사이트 본문은 따라 바꾸지 않습니다. 구현에는 **공유 파라미터를 뺀** 정식 주소를 사용했습니다. 원래 단축 링크에는 공유 귀속 파라미터가 붙어 있어 그대로 걸면 귀속이 붙은 홍보 링크가 되기 때문입니다. 두 버튼 모두 `nofollow` 입니다.
- **모바일 가격에 숫자를 대신 적지 않고 이유를 있는 그대로 적음**: TapTap 페이지에 「첫 2주는 29위안뿐, 1장 무료 체험, 결제 후 전체 콘텐츠 일회성 잠금 해제」라고 적혀 있지만, 같은 페이지의 출시일은 2026-07-16 으로 표기돼 있습니다. 이 날짜로 계산하면 「첫 2주」는 이미 지났는데 페이지가 말을 바꾸지 않았으므로, 그 29위안이 지금 유효한지 이 사이트에서는 확인할 수 없습니다. 페이지에는 확인 가능한 부분만 남겼습니다(1장 무료, 이후 유료, 패키지 1.47 GB, 16+). 나머지는 스토어 페이지 실시간 표시에 맡깁니다.
- 약속을 추가했습니다. 같은 제품의 여러 플랫폼 진입점은 같은 카드에 걸고 별도 항목으로 만들지 않으며, 그렇지 않으면 「사이트 내 유일한 한 건」 같은 개수 표현이 즉시 부정확해집니다. 플랫폼 표시 가격은 일절 옮기지 않습니다. 02절 소제목과 페이지 머리 개수를 「유료 콘텐츠 1종 · 2개 진입점」으로 동기화했습니다.
- 두 버튼을 `.ctas` 플렉스 컨테이너로 배치하도록 바꿨습니다(좁은 화면에서는 한 줄 전체에 쌓이고 간격 10~12px). `.cta.alt` 외곽선 스타일과 `.cnote2` 설명 블록을 추가했습니다. `.buy` 안의 긴 token 은 `word-break` 로 받쳐 `share_id` 같은 리터럴이 320px 에서 카드를 찢지 않도록 했습니다.
- **「사이트 운영자 추천 팔로우」 절 전체를 철거하고 「Douyin 추천」으로 변경**: 기존에 올라 있던 두 Douyin 계정을 사이트 운영자 요청에 따라 항목 전체 삭제했고, 페이지에 계정 홈페이지, 닉네임, Douyin 계정, 연락처가 더 이상 나타나지 않습니다. 대신 동영상 한 건 《认识女生的渠道排名从行到拉2.0》을 넣었고, 재생 버튼과 제목이 모두 `v.douyin.com` 공유 링크를 가리키며, 태그는 원래 그대로 수록했습니다(# 干货分享 # 直男必看 # 恋爱技巧). 수록 이유는 제목과 태그에만 근거했고 동영상 본문은 항목별로 확인하지 않았습니다. 이 문장을 페이지의 「왜 이 동영상을 게시하는가」에 이미 적어 두었으며, 전체를 봤다고 가장하지 않습니다.
- **「이 절의 이전 내용에 관하여」 안내 상자 추가**: 삭제했고 보관 백업을 남기지 않는다고 적었으며, 추천이나 노출을 원하는 사람들을 저장소 Issues 로 안내했습니다(먼저 API 로 `has_issues: true` 와 저장소 공개를 실측하고, 링크가 사용 가능한 것을 확인한 뒤에 적음).
- **함께 삭제한 죽은 코드**: `picks.html` 의 계정 목록 스타일 `.follows` / `.pname` / `.fmeta` / `.accts` / `.flink` / `.fn` / `.fsrc` (한 개의 `.note` 로 대체)와, `rules.html` reduced-motion 블록에 이전 중 남아 있고 페이지에 대응 요소가 없는 선택자 `.flink`.
- **두 가지 경계를 꾸밈없이 있는 그대로 적음**: ① 「보관 백업을 남기지 않는다」는 사이트 콘텐츠 수준에서만 성립합니다. 저장소는 공개 git 기록이므로 삭제 전 버전(대외 WeChat 계정 하나 포함)을 옛 커밋에서 여전히 찾을 수 있습니다. 이번 라운드에서는 기록을 재작성하지 않았고, 재작성은 강제 푸시가 필요하고 되돌릴 수 없으므로 사이트 운영자 동의 없이 하지 않았습니다. ② 아래 2026-11-02 와 2026-10-31 두 단락의 원문에는 삭제된 계정의 닉네임, Douyin 계정, WeChat 계정이 실명으로 적혀 있었는데, 「보관하지 않는다」를 지키기 위해 익명화했고 사건 자체는 하나도 삭제하지 않았습니다.
- **지난 라운드의 레이아웃 결함 수정**: CI 확장 항목 묶음에 날짜 소제목이 없어 `## 변경 내역` 아래에 그대로 매달려 있었는데 `**2026-11-03（三）**` 로 보충했습니다. 「시간 역순…」 문장은 원래 두 날짜 절 사이에 끼어 있었는데 절 시작으로 옮겼습니다.
- 다섯 페이지 푸터 「최종 업데이트」를 2026-10-31 에서 2026-11-04 로 통일했습니다. `picks.html` 의 `<title>`, description, lede, meta 개수도 「관련 동영상 1 / 유료 추천 1 / Douyin 추천 1」로 동기화했습니다.
- 커밋 전 로컬에서 두 단계 검사를 모두 실행했습니다(README + 여섯 개 HTML 페이지), 종료 코드는 모두 0 이었습니다.

**2026-11-03（三）**

- **CI 검사를 README 에서 다섯 개 HTML 페이지로 확대**: `.github/scripts/check_site.py` 를 추가하고, 워크플로 이름을 「사이트 검사」로 바꾸고 두 단계로 나눴습니다. `paths` 에 `*.html` 을 추가했습니다. 검사는 총 12개 항목으로, 외부 의존성 0, `target=_blank` 에 noopener 필수, 내부 링크 파일 존재성, 페이지 간 탐색·푸터 일치성, `.nojekyll` 존재, 좁은 화면에서 가장 긴 분리 불가 단어가 226px 예산을 넘으면 경고가 포함됩니다.
- 도입 전에 일부러 잘못 쓴 프로브 페이지로 검사기가 실제로 오류를 내는지 검증했습니다. 12종 문제(DOCTYPE/lang/title/noscript/reduced-motion 누락, 자리표시자, 외부 script 리소스, noopener 누락, 내부 링크가 없는 파일 가리킴, 643px 넘침 단어, 404 외부 링크, 탐색 집합 불일치)에 걸려 종료 코드 1 이었습니다. 실제 다섯 페이지는 문제 0 이었습니다.
- 과정에서 스크립트 자체 버그 두 개를 고쳤습니다(스택 속성 이름이 `p.st` 여야 할 것이 `p.stack` 이었음, 프로브 파일이 전체 명령이 삭제 보호에 걸려 생성되지 않음). **핵심 설계 수정**: 첫 버전은 Douyin 링크의 404 를 죽은 링크로 판정해 CI 가 영구히 빨개졌습니다. 도메인별로 「자동 검증 불가」에 넣어 실패로 세지 않도록 바꾸고, App 에서만 수동 확인할 수 있다고 설명했습니다.
- 「CI 검사가 실패하면 고치는 법」 아래에 「Actions 가 트리거되지 않을 때」를 추가했습니다. 먼저 설정 문제를 배제하는 두 단계(workflow 파일의 paths 목록 확인, 커밋 변경 목록 확인)를 제시하고, 그다음 비용순으로 네 가지 처리법을 제시했습니다. 로컬 자체 검사, 웹 Run workflow, 재푸시(**빈 커밋은 트리거되지 않는다**고 명시. paths 필터가 이번 푸시가 목록 내 파일을 실제로 변경해야 하기 때문), 그리고 매주 월요일 정기 재실행에 맡겨 그냥 두기.
- 「CI 검사가 실패하면 고치는 법」 절을 추가했습니다(세 종류 경고 각각의 수정법, 상태 코드 구분, 로컬 자체 검사 명령, Actions 페이지 안내, 재실행 방법, 검사를 우회하지 말 것).
- 실측 기록: `README.md` 만 바꾼 한 번의 푸시가 이 워크플로를 트리거하지 않았습니다(같은 푸시의 Pages 배포는 정상). Actions 가 한 번 놓친 것으로 보입니다. 또한 API 로 수동 트리거하면 404 가 반환되는 것을 확인했습니다. 푸시 토큰에 `repo` 권한만 있고 `workflow` 권한이 없기 때문이며, 웹에서 Run workflow 를 눌러야 합니다.
- 이 절을 쓰는 과정에서 검사기가 세 번째로 내가 자리표시자 리터럴을 백틱 없이 쓴 것을 잡았습니다. 백틱으로 수정하고 로컬 재실행이 통과했습니다.
- 「CI 검사가 실패하면 고치는 법」 절을 추가했습니다. 세 종류 경고(자리표시자, 표 열 수, 외부 링크) 각각의 수정법, 상태 코드로 실제 고장과 일시적 흔들림을 구분하는 법, 로컬에서 먼저 실행하는 명령, GitHub Actions 페이지에서 실패 상세를 보는 안내, 재실행 방법. `[skip ci]` 로 우회하지 말라고 명확히 적었습니다.
- 이 절을 쓸 때 검사기가 또 한 번 잡았습니다. 「백틱 없이 쓴 `TODO` 는 오류가 난다」를 설명하면서 정작 자신을 백틱 없이 쓴 것입니다. 세 번째로 같은 함정에 빠졌습니다. 백틱으로 수정하고 로컬 재실행 종료 코드가 0 인 뒤에야 푸시했습니다.
- 검사기가 가동된 직후 **자기가 쓴 README 를 바로 잡았습니다.** 변경 내역에 `TODO` 와 `example.com` 두 단어를 백틱 없이 적어 규칙에 걸렸습니다. 이는 오탐이 아닙니다. 리터럴을 설명할 때는 본래 백틱을 써야 하므로 고쳤습니다. 겸해서 스크립트를 `tools/` 에서 `.github/scripts/` 로 옮겼습니다. Pages 는 `.github/` 를 제외하지만 `tools/` 는 게시하므로, 원래 위치에서는 스크립트가 공개 다운로드 가능한 정적 파일이 되었습니다.
- CI 첫 실행 실패의 원인은 판정이 너무 엄격했기 때문입니다. GitHub runner 에서 github.com 접근이 자주 403 을 반환하는데, 저는 403 도 죽은 링크로 셌습니다. 이제 401/403/429 는 「속도 제한/봇 거부 의심」 경고로 기록해 실패로 세지 않고, 404/5xx/시간 초과/해석 실패만 죽은 링크로 보며, 재시도도 추가했습니다.

**2026-11-03（二）**

- `.github/scripts/check_readme.py` 와 `.github/workflows/readme-check.yml` 을 추가했습니다. README 의 자리표시자/할 일 표시, Markdown 표 열 수 일치, 외부 링크 도달 가능성을 자동 검사합니다. `push`/`pull_request`/`workflow_dispatch` 로 트리거되고, 매주 월요일 01:00 UTC 에 정기 재실행해 링크 부패를 발견합니다. 로컬 또는 내부망 주소(`127.0.0.1`, `localhost`)는 자동으로 건너뜁니다.
- 백틱 안의 예시 주소(설명용 `https://用户名.github.io/仓库名/` 등)는 바꿔야 할 자리표시자로 보지 않고 탐지도 하지 않습니다. 첫 버전은 이 두 종류를 모두 문제로 오판했는데 수정했습니다.
- 일부러 잘못 쓴 표본으로 검사기가 실제로 오류를 내는지 검증했습니다. `TODO`, `example.com`, 표 열 수 불일치 두 곳, 404 외부 링크 한 곳에 걸려 종료 코드 1 이었습니다. 실제 README 는 문제 0, 종료 코드 0 이었습니다.
- 검사기 자신도 버그 두 곳을 고쳤습니다. Windows GBK 콘솔에서 `✓/✗` 출력 시 충돌(강제 UTF-8 출력으로 변경), 표 검사에서 튜플 언패킹 순서가 뒤바뀜.
- **주의**: CI 는 GitHub 실행 환경에서 요청하므로 링크가 통과해도 중국 본토에서 접근 가능하다는 뜻은 아닙니다.

**2026-11-03**

- **README 를 모바일 친화적인 단일 열 항목으로 변경**: `## 페이지` 는 원래 3열 넓은 표였고 가장 좁은 단계에서 여유가 43px 뿐이었으며, GitHub 는 markdown 표에 가로 스크롤 컨테이너를 제공하지 않습니다(페이지의 모든 스타일시트를 뒤져 확인했으며, 소스 보기의 `.blob-wrapper{overflow:auto}` 뿐임). 지금은 페이지마다 한 항목인 쌓기 방식으로 바꿨고, 렌더링된 텍스트로 측정한 가장 긴 분리 불가 단어가 143px, 320px 단계 여유가 145px 입니다. 참고: GitHub 는 README 의 HTML/CSS 를 걸러내므로 실제 CSS 카드 레이아웃은 README 에서 렌더링되지 않아, 단일 열 항목이라는 동등한 방식을 택했습니다.
- README 상단에 눈에 띄는 링크 줄(온라인 사이트 + 저장소 페이지 렌더링판)과 한 줄 안내를 추가해, 독자가 Pages 주소에서 순수 텍스트 README 를 읽지 않도록 유도했습니다.
- README 「배포」 절에 인용 블록을 추가해 Pages 의 `README.md` 는 순수 텍스트로 렌더링되지 않으니 표를 보려면 저장소 페이지로 가라고 설명했습니다. 그리고 두 곳의 `https://<user>.github.io/<repo>/` 자리표시자 템플릿을 이 사이트의 실제 주소로 바꿨습니다(자리표시자는 독자가 그대로 베끼기 쉬움). 확인 결과 README 안의 실제 하이퍼링크 3개가 모두 접근 가능했고, 죽은 링크가 없었습니다.
- **이 변경 내역 자체도 한때 불완전했습니다.** 커밋 기록과 대조해 확인한 결과 9개 커밋에 대응 항목이 없었습니다(사이트 구축, 홈페이지 동영상 카드 원본 링크 연결, `references` 부록 페이지 생성 후 철회, 페이지당 한 건으로 되돌림, 상호 약속에 네 번째 동영상 추가, 키워드 방식 제목과 공유 태그, 설명에 키워드 보충, 추천 카드 모바일 최적화, 팔로우 목록을 증가 가능하게 변경). 또한 가장 최근 절 날짜가 11-02 로 적혔지만 해당 커밋은 실제로 11-03 이었습니다. 모두 보충하고 수정했으며, 총 29개 커밋이 전부 기록되었습니다.
- **`rules.html` 모바일 탐색이 작동하지 않던 문제 수정**: 드롭다운 메뉴의 좁은 화면 스타일(`.navbtn`, `.nav{display:none}`, `.navtoggle:checked ~ .nav`)이 `@media(max-width:760px)` 블록이 아니라 `@media (prefers-reduced-motion: reduce)` 블록에 잘못 삽입되어, 모바일에서는 여전히 줄바꿈되는 캡슐 행이 보이고 드롭다운은 「움직임 줄이기」를 켰을 때만 나타났습니다. 원인: 삽입 시 `index('@media(max-width:760px){')` 로 위치를 찾았는데, 해당 페이지에 이미 같은 이름의 `.vcard` 단일 줄 좁은 화면 쿼리가 앞에 있어 삽입 지점이 어긋났습니다.
- 겸해서 같은 작업에서 남긴 **중첩된 중복 `@media`** 와 **빈 `@media(max-width:760px){}`** 하나를 지우고, reduced-motion 블록의 죽은 선택자 `.entry .play` 등을 실제 존재하는 항목으로 바꿨습니다.
- **잘못 삭제된 「함께 나누는 말」 블록 복원**: 지난 라운드에서 인덱스 슬라이스로 자매 동영상 카드를 제거할 때 삭제 범위가 그 카드에서 뒤의 `.close` 블록까지 이어져, 끝 문장 「공통의 목표만 있다면…」 전체가 사라졌습니다. 일곱 가지 수칙 자체는 온전했습니다.
- 다섯 페이지를 일괄 재확인했습니다. `@media(max-width:760px)` 는 각각 1개 블록, 빈 블록 없음, 중첩 없음, 드롭다운 스타일 위치 정상, reduced-motion 블록 깨끗함, 중괄호 균형.
- **교훈**: 지난 라운드에서 「드롭다운 존재 여부」를 검증할 때 문자열이 파일에 있는지만 확인하고 어느 미디어 쿼리에 들어 있는지는 보지 않아 「전부 통과」라는 거짓 결과를 냈습니다. 이후 검증은 미디어 쿼리별로 블록을 분해해 소속을 판정하도록 바꿨습니다.

**2026-11-02**

- **사이트 운영자 추천 팔로우가 한때 「사람별로 항목을 나열」로 바뀐 적 있음**: 세 번째 Douyin 계정을 추가한 뒤, 사이트 운영자가 실제로 확인해 두 번째 계정과 **같은 사람의 주 계정/부 계정**임을 확인했습니다. 그래서 세 명의 블로거로 나란히 두지 않고 두 개의 「사람」 항목으로 합치고, 같은 사람의 여러 계정은 그 항목 아래 `.accts` 줄에 걸었습니다(주 계정 / 부 계정 표시). 닉네임과 수치는 사이트 운영자가 제공한 홈페이지 스크린샷에서 가져왔습니다. (이 절은 2026-11-04 에 전체 삭제됐고, 이 항목은 「보관하지 않는다」 원칙에 따라 익명화했으며 사건 자체는 남겼습니다.)
- 당시 이 항목에 다음도 있는 그대로 표시했습니다. 두 계정 모두 수익화 진입점이 있었습니다(주 계정은 쇼윈도 판매, 부 계정은 WeChat 상담·투고). 이는 「돈으로 사지 말라」는 이 사이트의 입장과 긴장 관계에 있었습니다. IP 소재지와 연령·성별 표기는 홈페이지의 공개 정보였지만 역시 일절 전재하지 않았습니다.
- 탐색 레이블 「防骗钱指南」 → 「防骗指南」(아래 11-01 속편 참조) 이후 다섯 항목 모두 네 글자입니다.

**2026-11-01（续）**

- **탐색 레이블 「防骗钱指南」를 「防骗指南」로 변경**, 다섯 항목이 모두 네 글자로 정렬됐습니다. 출처 검증 / 사기 방지 가이드 / 행동 수칙 / 상호 약속 / 사이트 운영자 추천. 총 11곳을 교체했습니다(다섯 페이지 탐색과 푸터, 404 페이지 링크). 페이지 자체의 `<h1>` 「어떻게 하면 내가 사기를 당하지 않을까?」 와 `<title>` 은 바꾸지 않았습니다. 그것은 탐색 레이블이 아니라 글 제목이고, 더 완전한 표현이 검색에 유리하기 때문입니다.
- 이 항목은 위 2026-10-31 기록의 「여전히 유일하게 안 맞는 항목이며 아직 처리하지 않음」 할 일도 함께 해결했습니다. 기록은 원본 그대로 보존하고 되돌려 고치지 않았습니다.

**2026-11-01**

- **「一些集美的抽象私信」 동영상 카드 철거**(원래 `rules.html` 에 게시). 이유: 사이트 운영자가 그 동영상이 내려갔을지 모른다고 떠올렸지만 **이 사이트로는 확인할 수 없습니다.** Douyin 공유 페이지는 임의의 동영상 ID(일부러 만들어낸 존재하지 않는 ID 포함)에 대해 같은 기본 껍데기 제목을 반환하므로 검증 수단이 무력화됩니다. 검증 사이트가 스스로 확인할 수 없는 링크를 거는 것이 추천 하나가 없는 것보다 나쁘므로 먼저 철거했습니다. App 에서 여전히 온라인임을 확인하면 한 번의 커밋으로 되돌릴 수 있습니다. 죽은 `.vcard` 스타일도 함께 지웠습니다.
- **좁은 화면 탐색을 순수 CSS 드롭다운 메뉴로 변경**: 숨긴 checkbox + `:checked ~ .nav` 로 구현해 JavaScript 에 의존하지 않으며, JS 를 꺼도 펼쳐집니다. 데스크톱은 캡슐 행을 그대로 유지합니다. 드롭다운 항목 높이는 약 49.9px, 메뉴 버튼은 약 46px 로 44px 터치 기준을 충족합니다.
- **탐색에 구분자가 잘못 삽입된 문제 수정**: 푸터 링크를 보충하는 정규식이 먼저 탐색 안의 `<a href="./expectations.html">双向约定</a>` 에 매칭되어 `index` / `anti-scam` / `rules` 세 페이지 탐색에 ` ·` 를 넣었습니다(사용자 스크린샷이 지적). 모두 지우고 재발 방지 검증 단언을 추가했습니다.
- 좁은 화면 블록에 남아 있던 옛 `.nav{gap:8px 6px}` 규칙을 정리했습니다.

**2026-10-31**

- 사이트 구축: 홈페이지 「연애 데이터 한 줄의 출처 검증」 + 사기 방지 가이드 + 행동 수칙 + 상호 약속 네 페이지 오픈, Pages 는 `main` / 루트 디렉터리를 가리킵니다.
- 홈페이지 동영상 카드에 원본 동영상 링크 연결: 재생 버튼, 제목, 「Douyin에서 원본 동영상 보기」 텍스트 링크 세 곳이 Douyin 단축 링크를 가리킵니다.
- `references.html` 「자료실」 부록 페이지를 새로 만들고 유일한 자료 증가 지점으로 다섯 번째 탐색 항목에 추가했던 적이 있습니다. **사용자가 그 방안을 기각한 뒤 이 페이지를 철회했고**, 탐색은 네 항목으로 돌아갔습니다. 이후 한때 추천 종류 블록을 홈페이지에 쌓았던 것도 철회했습니다.
- 자료실 철회 후 「페이지당 한 동영상」을 각 주제 페이지 끝에 게시하는 방식으로 바꿨습니다. 그동안 상호 약속 페이지에 네 번째 동영상(「大龄剩女能有啥筹码」)을 추가했던 적이 있으나, 귀속이 성립하지 않는다는 이유로 이후 철거했습니다.
- 네 페이지의 `<title>` 을 키워드 방식 구조(AAAA-BBBB-CCCC)로 바꾸고 30자 이내로 제한했으며, `og:*` 와 `twitter:card` 공유 태그를 보충했습니다. 홈페이지 description / og:description / twitter:description 세 곳에 《捞女游戏》 키워드를 넣었습니다.
- 추천 카드 모바일 최적화: meta 정보를 독립 태그로 분리하고, 가격을 별도 줄로 빼고 키웠으며, 좁은 화면에서 버튼을 한 줄 전체 블록으로 바꿨습니다.
- 「사이트 운영자 추천 팔로우」가 한때 한 줄 `.follow` 에서 증가 가능한 목록 `.follows`(항목 하나당 `<li>` 하나)로 바뀌었고, 두 번째 Douyin 계정을 담기 위한 것이었으며, 이후 전체를 `picks.html` 로 옮겼습니다.
- 탐색 레이블 「추천」을 네 글자 「사이트 운영자 추천」으로 바꿔 나머지 항목과 맞췄습니다. 참고: 「防骗钱指南」는 다섯 글자여서 여전히 유일하게 안 맞는 항목이며 아직 처리하지 않았습니다.
- 사이트 운영자 추천 팔로우에 실제 닉네임을 넣고(두 Douyin 계정, 닉네임은 2026-11-04 의 보관 없음 원칙에 따라 이 기록에서 제거됨) 순서를 조정했습니다. 닉네임은 사이트 운영자가 제공한 홈페이지 스크린샷에서 읽었고, Douyin 쪽에서는 프로그램으로 가져올 수 없습니다.
- `picks.html` 를 새로 만들어 그동안 홈페이지에 쌓여 있던 유료 추천과 팔로우 계정을 옮겼습니다. 홈페이지는 여섯 절로 돌아갔고 「동일한 주장의 다른 버전」만 남았습니다(검증 논증의 증거이며 추천이 아님).
- 귀속이 성립하지 않는 두 동영상 카드를 철거했습니다. 「73 天闪离分 1500 万房产」은 혼인 후 공동 재산 분할을 다루는데 사기 방지 가이드가 다루는 연애 기간 대출/증여와는 두 가지 법률 규칙이므로, 나란히 두면 이 페이지의 「520, 1314 는 증여로 회수 불가」와 모순됩니다. 「大龄剩女能有啥筹码」는 상호 약속의 「두 개의 독립된 영혼이 서로 끌린다」는 주장과 반대입니다. 두 곳 모두 삭제했고, 표현을 바꿔 남기지 않았습니다.
- CSS 계층의 `prefers-reduced-motion` 대체를 보충했습니다(이전에는 홈페이지 JS 에서 스크롤 숫자와 막대그래프만 처리했고, 페이드인 애니메이션과 나머지 세 페이지는 대체되지 않았으며, 완료되었다고 잘못 보고한 적도 있음).
- 4번째 수칙의 소제목과 본문 중복을 수정했습니다(원문 해당 조항은 한 문장뿐인데 템플릿을 씌워 소제목을 붙여 같은 말이 반복됨).
- 브랜드 상태 점을 주황빨강에서 초록 `#2f8f5b` 로 바꿨습니다(빨강은 「사이트 폐쇄」로 읽히기 쉬움). 검증/경고 의미의 주황빨강은 유지했습니다.
- 저장소 About 에 Website 링크를 보충했습니다. `.gitignore` 를 추가해 `*.txt`/`*.log` 를 무시하도록 했습니다.
- 좁은 화면 태그 열 넘침을 수정했습니다. 태그 사이에 원래 `&nbsp;` 를 써서 분리 불가한 전체로 묶인 셈이 되어 320px 에서 찢어졌습니다. 각 태그를 독립 요소로 바꾸고 `flex-wrap` 을 적용했습니다.

**과정에서 발생해 이미 수정한 실수**

- 진단용 `.txt` 8개가 사이트 디렉터리 안에 있어 `git add -A` 로 함께 커밋되어 공개 게시됐습니다. 삭제하고 `.gitignore` 에 추가했습니다.
- 한 번 스크립트 슬라이스 시작점이 끝점보다 뒤에 있어 `str.replace('', x, 1)` 이 CSS 를 `<!DOCTYPE html>` 앞에 삽입했습니다(괴이 모드와 상단 깨짐 유발). 위치를 찾아내 잡문자 1149개를 제거했습니다.
- 검증 스크립트가 두 번 거짓 결과를 냈습니다. 정규식이 class 가 붙은 태그 바로 뒤의 글자만 잡고 중첩 자식 요소를 놓쳐 「위험 0건」이라고 깨끗하다고 보고했고, 다른 버전은 스택에 튜플을 넣고 문자열과 비교해 모든 닫는 태그를 불일치로 오탐했습니다. 모두 수정하고, 결론은 구조·바이트·규칙 원문대로 재확인하도록 바꿨습니다.
