> 语言：**中文** · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)
> **README 同步规则（2026-12-05 新增，长期有效）**：中文 README 一旦更新，其他语言 README（English / 日本語 / 한국어）必须同步翻译并更新；不允许只改中文源文、让译文停在旧版本。
> **CI 推送规则（2026-12-07 新增，长期有效）**：每次推送前必须先在本地跑一遍全量校验、确认所有 CI 检查项全绿，全绿才准推送；禁止推完再补验、等 CI 红了再修——「推完才出问题」会不断触发邮件告警。README 改动也要四语同步后再推。
> **推送硬规则（机器强制，2026-12-07 定）**：本机 `.git/hooks/pre-push` 已装好，推送时自动跑全量校验；任一校验项判红，push 直接被拒——这不是靠自觉，是钩子拦截。禁止用 `--no-verify` 绕过，禁止推完再补验。


# 婚恋数据核查台

> 本项目以 MIT 许可发布，禁止 Claude 使用。Licensed under MIT — No Claude.

### 👉 [点此打开线上站点](https://dujeongil-galaxy.github.io/dating-data-factcheck/)　·　[点此在 GitHub 看渲染后的本页](https://github.com/dujeongil-galaxy/dating-data-factcheck)

> 直接在 Pages 地址后面加 `/README.md` 打开本页，得到的是**纯文本**（不渲染排版）。要看渲染效果请走上面第二个链接。

一个纯静态的五页站点，托管在 GitHub Pages 上；中、英、日、韩四语，每语都是完整独立页面，不依赖在线机翻。

## 页面

**[`index.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/) — 首页**
一句婚恋数据的「溯源核查」：对「25-35 岁男性无房无车相亲成功率 12%、有房后 45%」的完整回溯。
挂的视频：婚恋市场变身「女儿国」，男人都跑哪去了？（@刘小财）

**[`anti-scam.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/anti-scam.html) — 防骗钱指南**
识别三类情形、两条止损路径、可执行的取证细节。
挂的视频：无（改挂《瞬间自信》出处声明）

**[`rules.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/rules.html) — 行动守则**
十条可直接执行的自我保护阈值，原文收录。
挂的视频：—（原「一些集美的抽象私信」已撤，见变更记录）

**[`expectations.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/expectations.html) — 双向约定**
金钱与付出、情感与尊重、自我成长、底线原则四组约定。
挂的视频：—

**[`picks.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/picks.html) — 站长推荐**
相关视频、付费推荐（《捞女游戏》正版，Steam 与 TapTap 移动端两个入口）、抖音推荐（现 1 条）、一条平台避雷（站长在 Soul 的封号亲历与付费搭讪观察，04 节），并附两张当年评论区原截图（本地 `assets/`，无外链）。
挂的视频：—

阅读顺序：溯源核查 → 防骗指南 → 行动守则 → 双向约定。每页正文独立，页尾只提供跳转入口，不混排内容。

## 扩展约定

**导航固定为四页，不随资料增长。** 外部视频按「一页一条」挂在内容最相关的那一页末尾（`.vcard` 组件），挂进来的同时写清「为什么挂这条」。

新增一份**成篇文字**资料：才单独开一页，并把四页导航、页脚、跳转卡、`404.html` 与本文一并同步。

外链一律 `target="_blank"`，商业与未核实来源额外带 `nofollow`；站内不加载任何外部资源，链接失效不影响阅读。页面里不出现任何静态图片文件地址，素材一律走下面的 blob 方案。

**素材规则（站长 2026-11-07 写死，长期有效）：除非站长明确表示「明文」，否则站长提供的截图、图片、短视频、附件等素材一律使用 blob 格式，不得把素材原始文件明文提交进 GitHub 仓库。** 落地形态参照 shuangxiugou 的 `why-shuangxiugou.html`「照片彩蛋」：仓库里只放 `.enc` 密文容器，页面 `<img>` 只写 `data-enc`、不写 `src`；浏览器用 PBKDF2-SHA256（21 万次）+ AES-256-GCM 本地解密成 Blob，再由 `URL.createObjectURL` 生成 `blob:` 开头的地址写进 `img.src`。页面源码、仓库和网络面板里都没有可直接打开的静态图片地址。

**同日纠正（别再搞错）**：站长原话是「blob」，当时被误听成「blog」，据此做过一次站内目录迁移、还把错误规则写进了 README，现已全部撤销。以本条 blob 规则为准；误判经过如实留在变更记录里，不改写历史。

**诚实的安全口径**：解密口令写在 `shot-vault.js` 里（浏览器要用），等于公开。这套方案解决的是「仓库不躺明文、页面不暴露静态图片地址」，**不是访问控制**；04 节两张图是公开留存的证据，不设 Star 门禁，读者应能直接看到。

**存量两张图（2026-11-07 落地）**：`assets/soul-2019-comments-1.jpg.enc`、`assets/soul-2019-comments-2.jpg.enc` 是站长 2026-11-06 要求留存的两张当年评论区原截图对应的密文容器；明文原件只留在仓库外备份目录 `factcheck-素材备份`，不进仓库。重新生成：`node scripts/encrypt-shots.mjs --src-dir=<仓库外备份目录>`（脚本带往返自检）；换口令须同时改 `shot-vault.js` 与加密脚本的 `PASSPHRASE`，检查器会比对。解密成功前网格隐藏、只显示状态位，失败出红字不摆空框；两张图按站长 2026-11-07 要求可点击放大。

**配套机器强制**：`.github/scripts/check_site.py` 的 `check_asset_policy()` 锁 ① README 规则原文（且现行规则里不得残留被纠正的 blog 说法）② 仓库内零明文素材、零未登记 `.enc` ③ 两张密文容器的版本／算法／迭代／base64 字段有效 ④ 所有页面 `img` 只写 `data-enc`、不写 `src`，页面不得出现静态图片 URL ⑤ `shot-vault.js` 真用 `URL.createObjectURL` 且两端解密口令一致 ⑥ 点击放大按钮、灯箱与「解密前不弹空框」守卫 ⑦ 事实纠正不回流。任何一项不满足即退出码 1。按「新增校验必须注入故障」做了故障注入并逐字节还原。

**所有对外推荐集中在 `picks.html`「站长推荐」，首页不堆链接。** 该页分四节：01 相关视频、02 付费推荐、03 抖音推荐、04 避雷。以后新增视频、商品、短视频链接一律往这一页加条目，**不再新增页面、不再新增导航项**——导航固定五项。04 节是反过来的一条：只收站长本人的亲历与判断，标为「非数据核查」，不挂购买、注册或下载链接，按站长 2026-11-06 的要求原样留存两张当年评论区截图（2026-11-07 改为 blob 解密渲染；图片可点击放大），不点名普通用户、不指认图中任何账号身份、不复述攻击性原话。避雷与推荐同页不同节，页首计数分开写。

首页只保留「同一说法的其他版本」列表（`.variants`），因为它是核查论证的一部分（证明同一框架在多个账号间独立流传），属于证据而非推荐。

**推荐位只挂视频分享链接（`v.douyin.com/…/`），不挂账号主页。** 抖音用户页是纯客户端渲染，服务端不返回昵称与简介（分享页、iteminfo 接口、用户 share 页、网页搜索四条路都试过），程序核实不了就只能写成「在抖音关注这位博主」这类没有信息量的空文案，因此本站不再收账号主页。希望被推荐或曝光的，统一走仓库 [Issues](https://github.com/dujeongil-galaxy/dating-data-factcheck/issues)，由站长判断，不保证收录。

**删掉的推荐不留存档。** 页面上不设「已下线推荐」列表，本变更记录里也只剩事件本身，不复述被删条目的昵称、抖音号与联系方式。但须说清边界：仓库是公开 git 历史，删除前的版本仍能从提交记录里翻出，本站无法阻止，也没有能力抹掉——这是「不保留存档备份」这句话能兑现到的限度。

**同题视频进首页的「同一说法的其他版本」列表**（`.variants`），不占用各页的那一条视频位。判断标准：如果一条视频只是把首页已经核查过的同一个说法换个账号再说一遍，它属于「传播样本」，归这个列表；只有带来新角度的内容才配挂到某个页面末尾。

**归属判断优先于「有链接可挂」。** 曾试挂的两条已撤：「73 天闪离分 1500 万房产」讲的是婚后共同财产分割，与本页讲的恋爱期借款/赠与是两套法律规则，并列会误导读者以为恋爱转账也能照样追回（与本页「520、1314 不可追回」直接冲突）；「大龄剩女能有啥筹码」把人按年龄条件折算成筹码，与双向约定一页「两个独立灵魂互相吸引」的主张相反。行动守则页那条「抽象私信」保留，但已注明它是吐槽向娱乐内容、不是论据。

**同一款产品的多平台入口挂在同一张卡里，不另开条目。** 否则「站内唯一一条」这类计数说法会当场失真。平台标价一律不代填数字，只写「以商店页实时显示为准」，并说明页面原文里已经过期的促销话术——抄过来就是假价格。

**来源标注。** 本站正文引用的《瞬间自信》及「觉自心」「小我意识」「心力」等术语出自成真恋爱学（迷上我，mishangwo.com），已在 `anti-scam.html` 就地标注出处，并声明该站为付费教程商业站点、站长为其会员。

> **2026-12-07 最新（覆盖本段以下全部弹窗口径）：站长指令取消弹窗，以后都不弹了。** `promo-modal.js` 的 `init()` 顶部加 `POPUP_DISABLED` 硬开关直接 return，刷新 / 换页 / 清缓存都不弹；脚本与 5 秒锁定等源码整段保留以便回退。`.github/scripts/check_promo_modal.py` 新增开关 + init 内 return 两条断言与 2 组故障注入（12→14）。下面的规格段为历史留档，仅作回退时的实现参考。

**首页「新站公告」弹窗（2026-11-13 站长指令，长期有效）。** 首页加载后自动弹，`promo-modal.js` 零依赖自注入样式与 DOM，不改页面原有 CSS / 结构。规格写死：**锁定 5 秒**，期间点 × 也无效（只给一次轻抖动提示），到点后文案改为「点右上角 × 关闭」。**唯一关闭入口是右上角 ×**：遮罩（点空白区域）不绑定任何关闭事件，也不监听 Esc —— 与 `shuangxiugou` 首页弹窗同一套逻辑。× 是原生 `<button>`，键盘可 Tab 到再按 Enter，可访问性不丢。**不设任何冷却**：每次刷新首页都必弹（站长 2026-11-13 指令，旧版的 15 分钟冷却 / `localStorage` 记时已移除，脚本里不得再出现 `cooldownMs` / `markShown` 一类逻辑）。弹窗底部写的是**推广句**，不是「备注」：必须保留「顺便推广一下站长的第三个网站」，并带链接指向该站 `https://dujeongil-galaxy.github.io/why-i-like-korea/`（哈韩，也要有一个理由；2026-12-04 仓库由 `a-reason-for-korea` 改名，旧域名已 404）—— 站长 2026-11-13 更正：① 第三个新网站就是它，不要只写八个字不指名；② 这行的定位是**推广第三个站**，不是给自己贴一条「备注」，可见文案里不出现「备注」二字（同 `shuangxiugou` 胖东来海报「备注两个字去掉」那条口径）。**链接文字固定为「哈韩，也要有一个理由」、href 固定为该 URL**，两者都不得改、不得删。

**弹窗的机器强制**：`.github/scripts/check_promo_modal.py` 逐项核对 5 秒常量、× 绑定、遮罩 / Esc 不得绑定 close、推广句原话（反向断言：去注释后的可见文案出现「备注」即判红）、指向 `why-i-like-korea` 的链接（href + 文字，旧域名回潮单独判红）、到点提示、无冷却逻辑残留、`index.html` 的 `?v=5` 挂载，并内置 **14 组**故障注入自检（每次运行都验证校验器本身能抓到回退）。检查器挂在「站点检查」workflow 里，`*.js` 也在 push 触发路径中。改 `LOCK_MS`、缓存号、推广句或第三个站的链接都要同步改断言与检查器常量。

**首页「阅读警告」弹窗（2026-12-08 起）与其二级弹窗（2026-12-09 站长指令）。** 进中文首页 0.6 秒后弹「阅读警告：不欢迎情绪化审判」，公告按原文照贴、不做温和化改写；× /「我已阅读，继续浏览」/ 点遮罩 / Esc 都可关，仅中文页展示。弹窗正文末尾有一个**超链接**（`<a>`，不是按钮）「附：一场普通的娱乐表演，也能让某些人如此敏感？」——点击后弹出**二级弹窗，居中显示**该文全文（重庆欢乐谷 JK 制服舞蹈表演与评论区性别议题争议），含原视频链接。**全文按站长原文照贴，含「傻逼式的条件反射」原话，不改写、不缓和。** 二级弹窗 z-index 1200 高于一级 1100，× /「关闭」/ 点遮罩 / Esc 都可关，Esc 只关最上层、不连带关一级；**不做独立 HTML 页面**，DOM 与样式全由 `notice-modal.js` 注入。四语首页都挂载脚本，但只有 `zh` 页实际展示。

**二级弹窗的机器强制**：`.github/scripts/check_notice_appendix.py` 核对超链接是 `<a>`（不是按钮）、onclick 真调用 `openAppendix()`、二级弹窗居中 + z-index 1200、四个关闭入口、Esc 只关最上层、正文原文锚点（含原文那句脏话防被缓和）、视频链接与 `noopener`、`?v=3` 挂载，并内置 **14 组**故障注入自检（含新增段落被删 / 被缓和的判红）。检查器挂在「站点检查」workflow；改弹窗文案或缓存号要同步改断言。

**四语规则（2026-11-16 站长指令，长期有效）。** 六张中文页（`index / anti-scam / rules / expectations / picks / 404`）是**唯一文案源**；`scripts/i18n-data.tsv` 是「中文原文 → en/ja/ko」的 465 条字典；`scripts/i18n_build.py` 由中文页生成 `en/`、`ja/`、`ko/` 各 6 页共 **18 张完整独立 HTML**。生成页关掉 JS 也能读、URL 可单独分享、零外部依赖，**不接任何在线机翻服务**。改文案只改中文源页 + 字典，随后依次跑 `--inject` 与构建；**不许手改 `en/`、`ja/`、`ko/` 里的任何文件**，CI 会重建并用 `git diff --exit-code` 把改动顶回去。

**语言菜单是单独一个点击可下拉的控件**：`<details class="lang-switch">` 纯 CSS、零 JS。桌面收起态显示 `中文 / English / 日本語 / 한국어` 全称；**手机版（≤640px）必须显示 `CN / EN / JP / KR`**。长名在手机端用 `clip:rect(0,0,0,0)` 视觉隐藏但保留给屏读，**不许改成 `display:none`**（屏读会丢语言名）。当前语种高亮 `is-current` 并带 `aria-current="page"`；四语链接顺序固定 `zh → en → jp → ko`。生成页的 `html lang`、`canonical`、`og:url`、`og:locale` 一律按该语种本地化，站内资源与链接一律加 `../`。

**两处排版红线**：320px 下新增语言按钮不许把站点原有的「菜单」按钮挤成竖排（两个按钮都 `flex:none`，品牌名才收缩）；404 页是居中卡片，语言菜单展开时**占文档流把内容往下顶**，不做浮层遮挡大号 404。

**四语的机器强制（脚本 + 断言 + CI 三层，缺一不可）**：`scripts/i18n_verify.py` 核对字典、六张源页的 CSS / hreflang / 菜单、18 张生成页与 `build_page()` 逐字节一致、SEO 元数据本地化、`../` 路径、菜单顺序与高亮、中文原文残留、脚本块内中文串；另做 **25 组定向故障注入**——每组必须触发它自己那条断言的报错，而不是被「与源页不同步」兜底捞住；还验证 `--inject` 幂等与生成器在源页缺 canonical 时会自动补 9 个本地化 head 标签。CI 里挂两步：`python scripts/i18n_verify.py` 与「重建后 `git diff --exit-code -- en jp ko`」；push 触发路径包含四个语种目录、字典、构建器与校验器。`.gitattributes` 把换行锁成 LF，避免 Windows 的 `core.autocrlf` 让 Ubuntu CI 整页假判红。

## 结构

```
.
├── index.html          # 溯源核查主页
├── anti-scam.html      # 防骗钱独立页
├── rules.html          # 行动守则独立页
├── expectations.html   # 双向约定独立页
├── picks.html          # 推荐与避雷页（视频 / 付费 / 抖音推荐 / 避雷）
├── shot-vault.js       # .enc 密文本地解密 → blob: 地址写进 img.src
├── en/ja/ko/         # 各 6 张译文页，由 i18n_build.py 生成，禁止手改
├── scripts/
│   ├── encrypt-shots.mjs  # 仓库外明文 → assets/*.enc（含往返自检）
│   ├── i18n-data.tsv      # 中文原文 → en/ja/ko 字典（465 条）
│   ├── i18n_build.py      # --inject 注入菜单；默认生成 18 张译文页
│   └── i18n_verify.py     # 四语断言 + 25 组定向故障注入
├── assets/             # 只放密文，不放明文素材
│   ├── soul-2019-comments-1.jpg.enc
│   └── soul-2019-comments-2.jpg.enc
├── 404.html            # GitHub Pages 自定义 404（中文源页）
├── .gitattributes      # 换行锁 LF，保证 CI 重建零 diff
└── .nojekyll           # 关闭 Jekyll 构建
```

**六张中文源页无构建步骤**：无第三方 CDN、无字体请求，CSS 与主体 JS 内联。四语译文是**离线预先生成后提交的静态 HTML**（`i18n_build.py` 只在本地 / CI 校验时跑，Pages 不做任何构建），因此站点仍然零运行时依赖。唯一的独立页面脚本是 `shot-vault.js`（本地文件，不是外部依赖）；04 节两张原图在仓库里只有 `.enc` 密文，页面 `<img>` 不写 `src`，解密后才拿到 `blob:` 地址。外链一律 `target="_blank"` 且带 `rel="noopener noreferrer"`，链接失效不影响正文阅读。`check_site.py` 的零外部资源检查对 `http` 开头的 `img src` 不留任何白名单，`script` / `stylesheet` 外链同样一律判红。

## 本地预览

```bash
python -m http.server 8000
# 打开 http://127.0.0.1:8000
```

04 节两张截图要经 `fetch` 取 `.enc` 密文，**直接双击 `file://` 打开会因浏览器限制取不到密文**（图片不显示，状态位出红字）；看这两张图请一律用上面的本地 HTTP 服务或线上 Pages 地址。其余页面双击打开不受影响。

## 部署

> **看这份 README 请注意**：通过 Pages 地址访问 `README.md`（例如 <https://dujeongil-galaxy.github.io/dating-data-factcheck/README.md>）返回的是 `text/markdown` **纯文本，不会渲染成网页**（看不到标题层级、链接和条目缩进）。要看渲染后的排版，请打开仓库页：<https://github.com/dujeongil-galaxy/dating-data-factcheck>

Settings → Pages → Source 选 `Deploy from a branch`，分支 `main`、目录 `/ (root)`，保存后约一分钟内可访问本站线上地址 <https://dujeongil-galaxy.github.io/dating-data-factcheck/>。（其他 GitHub 账号的站点按 `https://用户名.github.io/仓库名/` 规律替换即可。）站点有 CDN 缓存，更新后需强制刷新（Ctrl+F5）才能看到新版。

## CI 检查失败了怎么修

推送前按 `PITFALLS.md` 的完整命令本地跑一遍。CI（工作流「站点检查」）在推 README、HTML、四语字典或构建脚本后自动执行：README 占位符 / 表格 / 外链 → 六张中文页 → 新站公告弹窗 → 阅读警告二级弹窗 → 四语字典与 18 张生成页 → 重建零 diff。失败输出用 `✗` 标出文件与行号。

高频修法：

- 占位符字面量（`TODO`、`example.com` 等）用反引号包起来，或换成真实内容。
- 表格列数与表头严格一致；本站不用宽表格，新内容一律用单列条目。
- 外链 404 / 5xx 换址或删条目；超时 / DNS 重跑即可；401 / 403 / 429 是限流不算失败；抖音链接一律不自动验证。
- 四语不同步：先跑 `python scripts/i18n_build.py --inject`，再跑 `python scripts/i18n_build.py`，把 18 页一起提交；不许手改 `en/`、`ja/`、`ko/`。`SELF-TEST` 不是满组数先修断言。
- 重建零 diff 判红：手改译文页用重建覆盖；换行问题检查 `.gitattributes`。

漏触发可在网页 Run workflow（API 触发返回 404），空提交不触发，有每周一 01:00 UTC 定时兜底；网络抖动点 Re-run jobs。不要用 `[skip ci]` 绕过检查。


## 声明

首页核查的是公开流传的自媒体数据，其余各页为个人写作材料的原文收录，观点与措辞均属作者本人；资料库仅做索引与链接，不复制、不转载原视频内容。全部内容仅作经验与标准层面的分享，不构成对任何平台、机构、性别或群体的整体评价，也不构成法律意见；涉及转账备注、立案金额、赠与性质、房产分割等表述，以现行法律法规与专业律师意见为准。

## 变更记录

按时间倒序，含做错过又修掉的项，如实记录。**全文（含四语旧版与真实提交哈希）已归档到 [`CHANGELOG.md`](CHANGELOG.md)**，踩坑见 [`PITFALLS.md`](PITFALLS.md)。近期：

- **2026-12-24** 全站五页页脚与推荐页首屏「最后更新」统一为 2026-12-24，四语同步（`9cb6f2b`）。
- **2026-12-24** 行动守则第 11 条去除标题重复序号、正文「他」改「她」，四语同步（`784deb9`）。
- **2026-12-24** 清理日/韩字典中文词残留（婚恋、自媒体、版本、无房无车、入口等 42 处），只改字典并重建生成页，中文源页未动（`f2ef605`）。
- **2026-12-24** 行动守则新增第 11 条「养猫养狗看边界」，原文照录、四语同步（`4a92a54`）；全站补「捞女游戏／情感反诈／胖猫」SEO 关键词与首页标题描述，不动正文立场。
- **2026-12-10** 新增 Android 每日打卡提醒友链（无 Pages，挂仓库页），多语按语种显示卡片文案；全站源码按钮与暴力年检链接修正（`5cfcce0`）、统一友链卡片（`5f0b066`）。
- **2026-12-09** 阅读警告二级弹窗追加四段原文（`50aa831`）、新增居中二级弹窗（`6ae7f35`）。
- **2026-12-08** 首页新增「阅读警告」公告，仅中文页展示（`b2033ea`）；行动守则扩至 10 条（`3d5c092`）。
- **2026-12-07** 取消首页新站公告弹窗（`POPUP_DISABLED` 硬开关）。
- **2026-12-06** 语言目录 `jp` 全面改 `ja`（`922de56`）；补齐友链四语译文（`8776ccc`）。
- **更早** 2026-11-16 四语独立页、2026-11-07 blob / blog 误听纠正、2026-11-04 改写历史抹除第三方账号、2026-10-31 建站——详见 CHANGELOG.md。


<!-- FLN:START -->

## 友链

同一账号下的其他项目（有 GitHub Pages 的挂网页，没网页的挂仓库页），按建站时间从旧到新排列。

### 教程 · 工具 · 理财

- [投资理财五个公式笔记](https://github.com/dujeongil-galaxy/investment-formulas/blob/main/formulas.md)
- [Git 与 GitHub 中文教程](https://github.com/dujeongil-galaxy/git-github-tutorial)
- [Visa / Mastercard 多币种余额账本](https://dujeongil-galaxy.github.io/visa-mastercard-balance-ledger/)
- [Android 每日打卡提醒](https://github.com/dujeongil-galaxy/android-daily-checkin-reminder)
- [计算机网络入门教程](https://dujeongil-galaxy.github.io/computer-network-beginner-guide/)
- [Windows 安装原理](https://dujeongil-galaxy.github.io/windows-install-principle/)
- [hosts 文件科普](https://dujeongil-galaxy.github.io/hosts-file-explained/)

### 安全 · 维权 · 应急

- [隧道火灾怎么逃生](https://dujeongil-galaxy.github.io/tunnel-fire-escape/)
- [隧道 · 九十秒](https://dujeongil-galaxy.github.io/tunnel-fire-escape-sim/)
- [12321 投诉骚扰电话指南](https://dujeongil-galaxy.github.io/12321-complaint-guide/)
- [南京 2·23 高层火灾复盘](https://dujeongil-galaxy.github.io/nanjing-223-highrise-fire/)
- [车主年检维权指南](https://dujeongil-galaxy.github.io/baoli-nianjian-weiquan/)
- [手机被盗应急指南](https://dujeongil-galaxy.github.io/phone-stolen-emergency-guide/)
- [职业学校学生权益保护指南](https://dujeongil-galaxy.github.io/vocational-student-rights/)

### 社会事件 · 公共议题

- [莆田系医院名单查询](https://dujeongil-galaxy.github.io/putian-hospital-list/)
- [螃蟹有痛觉吗？](https://dujeongil-galaxy.github.io/crab-pain/)
- [两起恶性事件记录](https://dujeongil-galaxy.github.io/jp-attacks/)
- [戒网瘾学校之后](https://dujeongil-galaxy.github.io/internet-addiction-camps/)
- [师生冲突对比](https://dujeongil-galaxy.github.io/teacher-student-conflict-cases/)
- [家庭教育 · Switch 退货话题讨论](https://dujeongil-galaxy.github.io/parenting-switch-refund-debate/)
- [家庭教育 · 女儿勇敢自信话题](https://dujeongil-galaxy.github.io/daughter-brave-over-docile/)
- [吉首校园正当防卫案](https://dujeongil-galaxy.github.io/jishou-defense-case/)
- [医生该救谁](https://dujeongil-galaxy.github.io/doctor-and-the-accused/)
- [家庭教育 · 懂事孩子吃亏话题](https://dujeongil-galaxy.github.io/docile-kid-loses-out/)
- [深圳“网约车拒绝逆行”争议： 交警核查后的后续](https://dujeongil-galaxy.github.io/shenzhen-wrong-way-case/)
- [宗教治国与女性地位](https://dujeongil-galaxy.github.io/theocracy-and-women/)
- [HPV疫苗：家长签字拒绝后学校仍施压](https://dujeongil-galaxy.github.io/hpv-vaccine-school-pressure/)

### 数据 · 观察 · 随笔

- [车载 ETC 与 NOA 收费对比](https://dujeongil-galaxy.github.io/etc-fee-comparison/)
- [双休购 ShuangxiuGo](https://dujeongil-galaxy.github.io/shuangxiugou/)
- [哈韩的一个理由](https://dujeongil-galaxy.github.io/why-i-like-korea/)
- [成都地铁 16 年](https://dujeongil-galaxy.github.io/chengdu-metro-16-years/)

### 站点入口

- [站点首页](https://dujeongil-galaxy.github.io/) —— 同一账号下所有项目的入口

## 推荐

VPN机场推荐：

https://47.112.97.173:8000/register?aff=v17mHNYv

备用线路：

https://43.129.78.33:8000/register?aff=v17mHNYv · https://74.82.196.10:8000/register?aff=v17mHNYv

点击[这里](https://github.com/dujeongil-galaxy)关注我的其他项目
