> Language: **English** · [中文](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md)
> **README sync rule (added 2026-12-05, long-term)**: whenever the Chinese README is updated, all other language READMEs (English / 日本語 / 한국어) must be translated and updated in the same change. Updating only the Chinese source and leaving translations at an older version is not allowed.
> **CI push rule (added 2026-12-07, long-term)**: before every push, run the full local verification suite and confirm all CI checks pass — push only when everything is green. Never verify after pushing or fix a red CI afterwards; "broken after push" keeps triggering email alerts. README changes must also be synced across all four languages before pushing.
> **Hard push rule (machine-enforced, set 2026-12-07)**: a local `.git/hooks/pre-push` hook is installed and runs the full verification suite on every push. If any check fails, the push is rejected outright — this is enforced by the hook, not by goodwill. Do not bypass with `--no-verify`, and never verify after pushing.


# Dating Data Fact Check

> 本项目以 MIT 许可发布，禁止 Claude 使用。Licensed under MIT — No Claude.

### 👉 [Click here to open the live site](https://dujeongil-galaxy.github.io/dating-data-factcheck/)　·　[Click here to view this page rendered on GitHub](https://github.com/dujeongil-galaxy/dating-data-factcheck)

> Adding `/README.md` to the end of the Pages address to open this page gives you **plain text** (no rendered layout). To see the rendered version, use the second link above.

A purely static five-page site hosted on GitHub Pages; in four languages—Chinese, English, Japanese, and Korean—with each language being a complete independent page, without relying on online machine translation.

## Pages

**[`index.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/) — Home page**
A one-sentence source-tracing fact-check of dating data: a complete traceback of the claim that "men aged 25-35 have a 12% success rate in blind dates without a house or car, and 45% after buying a house."
Attached video: The dating market turns into a "Land of Women," where have all the men gone? (@刘小财)

**[`anti-scam.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/anti-scam.html) — Anti-Scam Money Guide**
Identify three types of situations, two paths to cut losses, and actionable details for gathering evidence.
Attached video: None (instead, a source attribution statement for *Instant Confidence*)

**[`rules.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/rules.html) — Rules of Action**
Ten directly actionable self-protection thresholds, reproduced verbatim.
Attached video: — (the former "Some Sisters' Abstract DMs" has been removed; see Changelog)

**[`expectations.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/expectations.html) — Mutual Expectations**
Four sets of agreements: money and giving, emotion and respect, self-growth, and bottom-line principles.
Attached video: —

**[`picks.html`](https://dujeongil-galaxy.github.io/dating-data-factcheck/picks.html) — Site Owner's Picks**
Related videos, paid recommendations (the genuine version of *Gold Digger Game*, with two entry points on Steam and TapTap mobile), Douyin recommendations (currently 1), and one platform warning (the site owner's firsthand experience of being banned on Soul and observations about paid approaches, Section 04), along with two original comment-section screenshots from that year (local `assets/`, no external links).
Attached video: —

Reading order: source-tracing fact-check → anti-scam guide → rules of action → mutual expectations. Each page's main text is independent; the page footer only provides jump links, without mixing content.

## Extended Conventions

**Navigation is fixed at four pages and does not grow with the material.** External videos are attached "one per page" at the end of the most relevant page (the `.vcard` component), and when attached, write clearly "why this video is attached."

A newly added **full-length text** piece of material opens a separate page only then, and the four-page navigation, footer, jump cards, `404.html`, and this document are synced together.

All external links use `target="_blank"`, and commercial and unverified sources additionally carry `nofollow`; no external resources are loaded on-site, and broken links do not affect reading. No static image file addresses appear on pages; all materials use the blob scheme below.

**Material rules (written in stone by the site owner on 2026-11-07, long-term valid): Unless the site owner explicitly states "plaintext," all materials provided by the site owner—screenshots, images, short videos, attachments, etc.—must use the blob format, and the original material files must not be committed as plaintext into the GitHub repository.** The implementation follows shuangxiugou's `why-shuangxiugou.html` "photo Easter egg": the repository only holds `.enc` ciphertext containers, page `<img>` tags only write `data-enc`, not `src`; the browser decrypts locally with PBKDF2-SHA256 (210,000 iterations) + AES-256-GCM into a Blob, then `URL.createObjectURL` generates an address starting with `blob:` and writes it into `img.src`. There are no directly openable static image addresses in the page source code, the repository, or the network panel.

**Same-day correction (don't get it wrong again)**: The site owner's actual word was "blob," but it was misheard as "blog" at the time; based on that, an on-site directory migration was performed and the wrong rule was written into the README, all of which has now been fully reverted. This blob rule is authoritative; the misjudgment process is recorded truthfully in the Changelog, without rewriting history.

**Honest security stance**: The decryption passphrase is written in `shot-vault.js` (needed by the browser), which amounts to making it public. This scheme solves "no plaintext lying in the repository, no static image addresses exposed on pages," **not access control**; the two images in Section 04 are publicly preserved evidence, with no Star gate, and readers should be able to see them directly.

**Existing two images (implemented 2026-11-07)**: `assets/soul-2019-comments-1.jpg.enc` and `assets/soul-2019-comments-2.jpg.enc` are the ciphertext containers corresponding to the two original comment-section screenshots from that year that the site owner requested to preserve on 2026-11-06; the plaintext originals are kept only in the off-repository backup directory `factcheck-素材备份`, not in the repository. Regenerate: `node scripts/encrypt-shots.mjs --src-dir=<off-repo-backup-dir>` (the script has a round-trip self-check); changing the passphrase requires updating both `shot-vault.js` and the `PASSPHRASE` in the encryption script, which the checker compares. Before successful decryption the grid is hidden and only a status indicator is shown; on failure red text appears rather than an empty box; per the site owner's 2026-11-07 request, both images are clickable to enlarge.

**Supporting machine enforcement**: `.github/scripts/check_site.py`'s `check_asset_policy()` locks ① the README rule text verbatim (and the current rule must not retain the corrected blog claim) ② zero plaintext materials and zero unregistered `.enc` files in the repository ③ the version/algorithm/iteration/base64 fields of the two ciphertext containers are valid ④ all page `img` tags write only `data-enc`, not `src`, and no static image URLs appear on pages ⑤ `shot-vault.js` really uses `URL.createObjectURL` and the decryption passphrases on both sides match ⑥ the click-to-enlarge buttons, lightbox, and the "no empty box before decryption" guard ⑦ factual corrections do not regress. Failure of any item results in exit code 1. Fault injection was performed per the rule "new checks must be injected with faults" and restored byte by byte.

**All external recommendations are concentrated in `picks.html` "Site Owner's Picks"; the home page does not pile up links.** This page has four sections: 01 related videos, 02 paid recommendations, 03 Douyin recommendations, 04 warnings. Any future videos, products, or short-video links will be added as entries on this page; **no new pages, no new navigation items**—navigation is fixed at five items. Section 04 is the reverse kind: it only includes the site owner's own experiences and judgments, marked "non-data-fact-check," with no purchase, registration, or download links; per the site owner's 2026-11-06 request, two original comment-section screenshots from that year are preserved verbatim (changed to blob decryption rendering on 2026-11-07; images are clickable to enlarge), without naming ordinary users, without identifying any account in the images, and without repeating offensive original remarks. Warnings and recommendations are on the same page but in different sections, with separate counts at the top of the page.

The home page retains only the "Other versions of the same claim" list (`.variants`), because it is part of the fact-check argument (proving that the same frame circulated independently across multiple accounts) and is evidence rather than a recommendation.

**Recommendation slots only carry video share links (`v.douyin.com/…/`), not account homepages.** Douyin user pages are purely client-side rendered, and the server does not return nicknames or bios (all four routes—share page, iteminfo API, user share page, and web search—have been tried); when a program cannot verify, it can only write empty copy with no information such as "follow this blogger on Douyin," so this site no longer accepts account homepages. Those who wish to be recommended or featured should go through the repository [Issues](https://github.com/dujeongil-galaxy/dating-data-factcheck/issues), where the site owner decides, with no guarantee of inclusion.

**Deleted recommendations leave no archive.** There is no "removed recommendations" list on the page, and this Changelog only keeps the event itself, without repeating the nicknames, Douyin IDs, or contact information of deleted entries. But the boundary must be stated clearly: the repository has a public git history, and pre-deletion versions can still be found in the commit records; this site cannot prevent that and has no ability to erase it—this is the limit to which "no archive backup is kept" can be delivered.

**Videos on the same topic go into the home page's "Other versions of the same claim" list** (`.variants`) and do not occupy the one video slot on each page. Criterion: if a video merely repeats the same claim already fact-checked on the home page under a different account, it belongs to a "propagation sample" and goes into this list; only content that brings a new angle deserves to be attached at the end of a page.

**Attribution judgment takes priority over "having a link to attach."** Two previously tried attachments have been removed: "73-day flash divorce splitting 15 million in property" is about division of jointly owned property after marriage, which is a different set of legal rules from the dating-period loans/gifts discussed on this page, and placing them side by side would mislead readers into thinking dating transfers can be recovered in the same way (directly conflicting with this page's "520 and 1314 cannot be recovered"); "What leverage does an older single woman have" converts people into leverage based on age and conditions, contrary to the Mutual Expectations page's claim that "two independent souls attract each other." The "abstract DMs" item on the Rules of Action page is retained, but it is noted as rant-oriented entertainment content, not an argument.

**Multiple platform entry points for the same product are placed in the same card, not as separate entries.** Otherwise count claims such as "the only one on the site" would immediately become false. Platform prices are never filled in with numbers; only write "subject to the real-time display on the store page," and explain that the promotional wording in the original page is already outdated—copying it over would be a false price.

**Source attribution.** The *Instant Confidence* quoted in this site's text and terms such as "Awakening the True Mind," "Ego Consciousness," and "Mental Strength" come from Chengzhen Relationship Studies (Mishangwo, mishangwo.com); sources have been annotated in place in `anti-scam.html`, with a statement that this site is a commercial site for paid tutorials and that the site owner is a member.

> **Latest 2026-12-07 (overrides all popup rules below): the site owner ordered the popup removed — it must never pop again.** A hard `POPUP_DISABLED` switch at the top of `promo-modal.js`'s `init()` returns immediately, so refreshing, navigating, or clearing cache will not show it. The script and its 5-second lock logic are kept in full for rollback. `.github/scripts/check_promo_modal.py` adds assertions for the switch and the in-`init` return plus 2 fault injections (12→14). The spec below is archived history, useful only if the popup is restored.

**Home page "New Site Announcement" popup (site owner instruction on 2026-11-13, long-term valid).** It pops up automatically after the home page loads; `promo-modal.js` has zero dependencies and self-injects its styles and DOM, without changing the page's existing CSS/structure. The spec is written in stone: **locked for 5 seconds**, during which clicking × does nothing (only a brief shake prompt), and when time is up the text changes to "Click the × in the upper right to close." **The only way to close is the upper-right ×**: the overlay (clicking the blank area) is bound to no close event, and Esc is not listened to either—the same logic as the `shuangxiugou` home page popup. The × is a native `<button>`, tabbable by keyboard and then activated with Enter, so accessibility is not lost. **No cooldown of any kind**: every home page refresh must show the popup (site owner instruction on 2026-11-13; the old 15-minute cooldown / `localStorage` timing has been removed, and logic like `cooldownMs` / `markShown` must not appear in the script again). The bottom of the popup is a **promotional sentence**, not a "note": it must retain "By the way, let's promote the site owner's third website," with a link to that site `https://dujeongil-galaxy.github.io/why-i-like-korea/` ("Liking Korea also needs a reason"; on 2026-12-04 the repository was renamed from `a-reason-for-korea`, and the old domain is now 404)—site owner's 2026-11-13 correction: ① the third new website is exactly this one; don't just write eight characters without naming it; ② this line is positioned as **promoting the third site**, not as attaching a "note" to oneself, so the visible text must not contain the word "note" (same line as `shuangxiugou`'s Pang Donglai poster "remove the word note"). **The link text is fixed as "Liking Korea also needs a reason" and the href is fixed to that URL**; neither may be changed or deleted.

**Machine enforcement for the popup**: `.github/scripts/check_promo_modal.py` checks item by item the 5-second constant, the × binding, that the overlay/Esc must not be bound to close, the verbatim promotional sentence (reverse assertion: if the visible text after stripping comments contains "note," it is flagged red), the link pointing to `why-i-like-korea` (href + text, with regression to the old domain flagged red separately), the time-up prompt, no remaining cooldown logic, the `?v=5` attachment in `index.html`, and has **14 sets** of built-in fault-injection self-checks (each run verifies that the validator itself can catch regressions). The checker is attached to the "Site Check" workflow, and `*.js` is also in the push trigger paths. Changing `LOCK_MS`, the cache number, the promotional sentence, or the third site's link requires updating the assertions and checker constants accordingly.

**Home "Reading Warning" popup and its secondary popup (site owner instruction 2026-12-09).** On Chinese home pages, the "Reading Warning" popup appears 0.6 s after load, with its notice reproduced verbatim—no softening. Close it with × / "I have read it, continue" / overlay / Esc; only Chinese pages show it. At the end of the notice body there is a **hyperlink** (an `<a>`, not a button) "Appendix: Can an ordinary entertainment performance make some people this sensitive?" Clicking it opens a **centered secondary popup** with the full article (the Chongqing Happy Valley JK-uniform dance performance and the gender debate in the comments), including the original video link. **The full text is reproduced verbatim from the site owner, including the phrase about "stupid conditioned reflex"—no rewriting, no softening.** The secondary popup has z-index 1200 above the first level's 1100; × / "Close" / overlay / Esc all close it, and Esc closes only the top layer. **No standalone HTML page**—DOM and styles are injected entirely by `notice-modal.js`. All four home pages mount the script, but only `zh` actually displays it.

**Machine enforcement for the secondary popup**: `.github/scripts/check_notice_appendix.py` checks that the trigger is an `<a>` (not a button), that onclick really calls `openAppendix()`, that the secondary popup is centered with z-index 1200, that all four close paths work, that Esc closes only the top layer, that the verbatim anchors (including the unsanitized phrase) are present, that the video link has `noopener`, and that `?v=3` is mounted, with **14 sets** of fault-injection self-checks (including deletion or softening of the added paragraphs). The checker is attached to the "Site Check" workflow; changing the copy or cache number requires updating the assertions.

**Four-language rules (site owner instruction on 2026-11-16, long-term valid).** The six Chinese pages (`index / anti-scam / rules / expectations / picks / 404`) are the **sole source of copy**; `scripts/i18n-data.tsv` is the 465-entry dictionary of "Chinese original → en/ja/ko"; `scripts/i18n_build.py` generates 6 pages each in `en/`, `ja/`, and `ko/`, for **18 complete independent HTML pages** in total. Generated pages are readable with JS off, URLs can be shared individually, there are zero external dependencies, and **no online machine translation service is used**. To change copy, only modify the Chinese source page + dictionary, then run `--inject` and the build in order; **manual edits to any file in `en/`, `ja/`, or `ko/` are forbidden**, and CI will rebuild and push the changes back with `git diff --exit-code`.

**The language menu is a separate click-to-expand control**: `<details class="lang-switch">` is pure CSS with zero JS. In the collapsed state on desktop it shows the full names `中文 / English / 日本語 / 한국어`; **the mobile version (≤640px) must show `CN / EN / JP / KR`**. The long names are visually hidden on mobile with `clip:rect(0,0,0,0)` but retained for screen readers, and **must not be changed to `display:none`** (screen readers would lose the language names). The current language is highlighted with `is-current` and carries `aria-current="page"`; the four-language link order is fixed as `zh → en → jp → ko`. The generated pages' `html lang`, `canonical`, `og:url`, and `og:locale` are all localized per that language, and all on-site resources and links carry `../`.

**Two layout red lines**: at 320px, the newly added language button must not squeeze the site's existing "Menu" button into a vertical stack (both buttons use `flex:none`, and only the brand name shrinks); the 404 page is a centered card, and when the language menu expands it **takes up document flow and pushes content downward**, without using an overlay to cover the large 404.

**Four-language machine enforcement (three layers: script + assertions + CI, none can be missing)**: `scripts/i18n_verify.py` checks the dictionary, the CSS/hreflang/menu of the six source pages, byte-for-byte consistency of the 18 generated pages with `build_page()`, localization of SEO metadata, `../` paths, menu order and highlighting, residual Chinese original text, and Chinese strings inside script blocks; it also performs **25 sets of targeted fault injections**—each set must trigger the error from its own assertion, rather than being caught by the "out of sync with source page" fallback; it also verifies `--inject` idempotence and that the generator automatically adds 9 localized head tags when the source page lacks a canonical. Two steps are attached in CI: `python scripts/i18n_verify.py` and "after rebuild, `git diff --exit-code -- en jp ko`"; the push trigger paths include the four language directories, the dictionary, the builder, and the validator. `.gitattributes` locks line endings to LF, preventing Windows' `core.autocrlf` from causing false red flags on whole pages in Ubuntu CI.

## Structure

```
.
├── index.html          # Source-tracing fact-check home page
├── anti-scam.html      # Standalone anti-scam money page
├── rules.html          # Standalone rules-of-action page
├── expectations.html   # Standalone mutual-expectations page
├── picks.html          # Recommendations and warnings page (video / paid / Douyin recommendations / warnings)
├── shot-vault.js       # Local decryption of .enc ciphertext → blob: address written into img.src
├── en/ja/ko/         # 6 translated pages each, generated by i18n_build.py, manual edits forbidden
├── scripts/
│   ├── encrypt-shots.mjs  # Off-repo plaintext → assets/*.enc (with round-trip self-check)
│   ├── i18n-data.tsv      # Chinese original → en/ja/ko dictionary (465 entries)
│   ├── i18n_build.py      # --inject injects the menu; by default generates 18 translated pages
│   └── i18n_verify.py     # Four-language assertions + 25 sets of targeted fault injections
├── assets/             # Only ciphertext, no plaintext materials
│   ├── soul-2019-comments-1.jpg.enc
│   └── soul-2019-comments-2.jpg.enc
├── 404.html            # GitHub Pages custom 404 (Chinese source page)
├── .gitattributes      # Line endings locked to LF to ensure zero diff on CI rebuild
└── .nojekyll           # Disable Jekyll build
```

**The six Chinese source pages have no build step**: no third-party CDN, no font requests, CSS and main JS are inlined. The four-language translations are **static HTML generated offline in advance and then committed** (`i18n_build.py` only runs during local/CI verification; Pages performs no build at all), so the site still has zero runtime dependencies. The only standalone page script is `shot-vault.js` (a local file, not an external dependency); the two original images in Section 04 exist in the repository only as `.enc` ciphertext, page `<img>` tags do not write `src`, and the `blob:` address is obtained only after decryption. All external links use `target="_blank"` with `rel="noopener noreferrer"`, and broken links do not affect reading of the main text. `check_site.py`'s zero-external-resource check leaves no whitelist for `img src` starting with `http`, and external `script`/`stylesheet` links are likewise always flagged red.

## Local Preview

```bash
python -m http.server 8000
# Open http://127.0.0.1:8000
```

The two screenshots in Section 04 need `fetch` to obtain the `.enc` ciphertext; **opening directly by double-clicking `file://` will fail to retrieve the ciphertext due to browser restrictions** (the images do not appear and the status indicator shows red text); to view these two images, always use the local HTTP service above or the live Pages address. Double-clicking the other pages is unaffected.

## Deployment

> **A note for readers of this README**: Accessing `README.md` via the Pages address (e.g. <https://dujeongil-galaxy.github.io/dating-data-factcheck/README.md>) returns `text/markdown` **plain text, not rendered into a web page** (you cannot see heading levels, links, or list indentation). To see the rendered layout, open the repository page: <https://github.com/dujeongil-galaxy/dating-data-factcheck>

Settings → Pages → Source: select `Deploy from a branch`, branch `main`, directory `/ (root)`; after saving, the live site address <https://dujeongil-galaxy.github.io/dating-data-factcheck/> will be accessible in about a minute. (For sites under other GitHub accounts, just replace according to the pattern `https://username.github.io/reponame/`.) The site has CDN caching, so after an update you need to force-refresh (Ctrl+F5) to see the new version.

## How to Fix Failed CI Checks

Run the full local gate commands in `PITFALLS.md` before pushing. CI (workflow **Site Check**) runs after pushing the README, HTML, the four-language dictionary, or build scripts: README placeholders / tables / links → six Chinese pages → promo modal → notice appendix → four languages and 18 generated pages → rebuild zero-diff. Failures are marked `✗` with file and line.

Common fixes:

- Wrap placeholder literals (`TODO`, `example.com`) in backticks, or replace them with real content.
- Table rows must match the header's column count; this README uses single-column lists, not wide tables.
- External links: 404 / 5xx → replace or remove; timeout / DNS → re-run; 401 / 403 / 429 → rate limiting, not a failure; Douyin links are never auto-verified.
- Four-language drift: run `python scripts/i18n_build.py --inject`, then `python scripts/i18n_build.py`, and commit all 18 pages; never hand-edit `en/`, `ja/`, `ko/`. Fix the assertion first if `SELF-TEST` is not full.
- Rebuild zero-diff red: rebuild to overwrite hand edits; for line endings check `.gitattributes`.

Missed trigger: use Run workflow on the web (API returns 404), empty commits do not trigger, and a weekly cron is the fallback; use Re-run jobs for network blips. Never bypass with `[skip ci]`.


## Disclaimer

The home page fact-checks publicly circulated self-media data, and the other pages reproduce personal writing materials verbatim, with all views and wording belonging to the author; the material library only provides indexing and links, without copying or reposting original video content. All content is shared only at the level of experience and standards, and does not constitute an overall evaluation of any platform, institution, gender, or group, nor legal advice; for statements involving transfer notes, case-filing amounts, the nature of gifts, property division, etc., current laws and regulations and the opinions of professional lawyers prevail.

## Changelog

Reverse chronological, including mistakes later fixed, recorded truthfully. **The full text (old four-language versions and real commit hashes) is archived in [`CHANGELOG.md`](CHANGELOG.md)**; pitfalls in [`PITFALLS.md`](PITFALLS.md). Recent:

- **2026-12-10** Added the Android daily check-in reminder friend link (no Pages, uses the repo URL) with per-language card text; added site-wide source buttons and fixed the baoli-nianjian-weiquan link to the repo (`5cfcce0`), unified friend-link cards (`5f0b066`).
- **2026-12-09** Added four paragraphs to the notice appendix (`50aa831`) and the centred secondary modal (`6ae7f35`).
- **2026-12-08** Added the reading-warning notice, shown only on the Chinese page (`b2033ea`); expanded the rules to 10 (`3d5c092`).
- **2026-12-07** Permanently disabled the promo modal (`POPUP_DISABLED` hard switch).
- **2026-12-06** Renamed the language directory `jp` → `ja` (`922de56`); completed friend-link translations (`8776ccc`).
- **Earlier** 2026-11-16 four-language pages, 2026-11-07 blob/blog mishearing correction, 2026-11-04 history rewrite removing third-party account data, 2026-10-31 launch — see CHANGELOG.md.


<!-- FLN:START -->

## 友链

同一账号下的其他项目（有 GitHub Pages 的挂网页，没网页的挂仓库页），按建站时间从旧到新排列。

### Tutorials · Tools · Finance

- [Investment Formula Notes](https://github.com/dujeongil-galaxy/investment-formulas/blob/main/formulas.md)
- [Git and GitHub Chinese Tutorial](https://github.com/dujeongil-galaxy/git-github-tutorial)
- [Visa / Mastercard Multi-currency Balance Ledger](https://dujeongil-galaxy.github.io/visa-mastercard-balance-ledger/)
- [Android Daily Check-in Reminder](https://github.com/dujeongil-galaxy/android-daily-checkin-reminder)
- [Computer Networking Beginner Guide](https://dujeongil-galaxy.github.io/computer-network-beginner-guide/)
- [Windows Installation Principles](https://dujeongil-galaxy.github.io/windows-install-principle/)
- [hosts File Explained](https://dujeongil-galaxy.github.io/hosts-file-explained/)

### Safety · Rights · Emergency

- [How to escape a tunnel fire](https://dujeongil-galaxy.github.io/tunnel-fire-escape/)
- [Tunnel · 90 Seconds](https://dujeongil-galaxy.github.io/tunnel-fire-escape-sim/)
- [12321 Complaint Guide for Harassment Calls](https://dujeongil-galaxy.github.io/12321-complaint-guide/)
- [Nanjing 2·23 High-rise Fire](https://dujeongil-galaxy.github.io/nanjing-223-highrise-fire/)
- [Car Owner Annual-inspection Rights Guide](https://dujeongil-galaxy.github.io/baoli-nianjian-weiquan/)
- [Phone Stolen Emergency Guide](https://dujeongil-galaxy.github.io/phone-stolen-emergency-guide/)
- [Vocational Student Rights Guide](https://dujeongil-galaxy.github.io/vocational-student-rights/)

### Social Events · Public Issues

- [Putian Hospital List](https://dujeongil-galaxy.github.io/putian-hospital-list/)
- [Do Crabs Feel Pain?](https://dujeongil-galaxy.github.io/crab-pain/)
- [Two Serious Incident Records](https://dujeongil-galaxy.github.io/jp-attacks/)
- [After the internet-addiction camps](https://dujeongil-galaxy.github.io/internet-addiction-camps/)
- [Teacher-Student Conflict Cases](https://dujeongil-galaxy.github.io/teacher-student-conflict-cases/)
- [Family Education · Switch Return Debate](https://dujeongil-galaxy.github.io/parenting-switch-refund-debate/)
- [Family Education · Courage and Confidence for Daughters](https://dujeongil-galaxy.github.io/daughter-brave-over-docile/)
- [Jishou Campus Self-Defense Case](https://dujeongil-galaxy.github.io/jishou-defense-case/)
- [Which Patient Should the Doctor Save](https://dujeongil-galaxy.github.io/doctor-and-the-accused/)
- [Family Education · Well-Behaved Children Losing Out](https://dujeongil-galaxy.github.io/docile-kid-loses-out/)
- [Shenzhen “wrong-way ride-hailing” dispute: what followed the police review](https://dujeongil-galaxy.github.io/shenzhen-wrong-way-case/)
- [Religious Rule and Women's Status](https://dujeongil-galaxy.github.io/theocracy-and-women/)
- [HPV Vaccine: School Still Pressures Parents After Written Refusal](https://dujeongil-galaxy.github.io/hpv-vaccine-school-pressure/)

### Data · Observation · Essays

- [Car ETC and NOA Fee Comparison](https://dujeongil-galaxy.github.io/etc-fee-comparison/)
- [ShuangxiuGo](https://dujeongil-galaxy.github.io/shuangxiugou/)
- [A Reason for Korea](https://dujeongil-galaxy.github.io/why-i-like-korea/)
- [Chengdu Metro 16 Years](https://dujeongil-galaxy.github.io/chengdu-metro-16-years/)

### Site Directory

- [Site Home](https://dujeongil-galaxy.github.io/) —— 同一账号下所有项目的入口

## 推荐

VPN机场推荐：

https://47.112.97.173:8000/register?aff=v17mHNYv

备用线路：

https://43.129.78.33:8000/register?aff=v17mHNYv · https://74.82.196.10:8000/register?aff=v17mHNYv

点击[这里](https://github.com/dujeongil-galaxy)关注我的其他项目
