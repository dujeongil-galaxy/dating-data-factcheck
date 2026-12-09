> Language: **English** · [中文](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md)
> **README sync rule (added 2026-12-05, long-term)**: whenever the Chinese README is updated, all other language READMEs (English / 日本語 / 한국어) must be translated and updated in the same change. Updating only the Chinese source and leaving translations at an older version is not allowed.
> **CI push rule (added 2026-12-07, long-term)**: before every push, run the full local verification suite and confirm all CI checks pass — push only when everything is green. Never verify after pushing or fix a red CI afterwards; "broken after push" keeps triggering email alerts. README changes must also be synced across all four languages before pushing.
> **Hard push rule (machine-enforced, set 2026-12-07)**: a local `.git/hooks/pre-push` hook is installed and runs the full verification suite on every push. If any check fails, the push is rejected outright — this is enforced by the hook, not by goodwill. Do not bypass with `--no-verify`, and never verify after pushing.


# Dating Data Fact Check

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

This repository has an automatic check (`.github/workflows/readme-check.yml`, workflow name **Site Check**) that runs automatically after you change the README, any HTML page, the four-language dictionary, or the build scripts, in five steps:

**Step 1 `check_readme.py`** handles README.md: residual placeholders, consistency of Markdown table column counts, and external link reachability.

**Step 2 `check_site.py`** handles the **six Chinese pages in the root directory** (only scans `*.html`; translated pages in subdirectories are not its responsibility), with 12 items in total:

- The first line must be `<!DOCTYPE html>` (otherwise it enters quirks mode)
- Whether `<html lang>`, `<title>`, and the viewport meta are all present
- Whether tags are properly paired and closed
- Whether any placeholders remain
- Whether `<noscript>` fallback is missing, and whether the CSS-layer `prefers-reduced-motion` is missing
- **Zero external dependencies**: the presence of `script src=http`, `img src=http`, or an external `link stylesheet` is an immediate failure
- Whether all `target="_blank"` carry `rel="noopener"`
- Whether files pointed to by on-site links `./xxx.html` actually exist
- Narrow-screen overflow risk: calculate the longest unbreakable word from rendered text; if it exceeds the 226px budget (320px viewport minus container padding and the number area), issue a warning
- HTTP reachability of external links
- **Cross-page consistency**: the link sets of navigation and footer must be exactly the same on every page; `.nojekyll` must exist

**Step 3 `check_promo_modal.py`** handles the home page's new-site announcement popup: the 5-second lock, the single close entry point, the promotional sentence, and 14 sets of fault injections (2 added on 2026-12-07 for the permanent-disable switch).

**Step 4 `i18n_verify.py`** handles Chinese/English/Japanese/Korean: the dictionary, the six source pages' menus, the 18 generated pages, SEO metadata localization, `../` paths, and 25 sets of targeted fault injections.

**Step 5 "Rebuild with zero diff"** runs `i18n_build.py` once, then uses `git diff --exit-code -- en jp ko` to assert that the committed translated pages are byte-for-byte identical to the generator's output—manual edits to translated pages or a missed build will both be flagged red here.

On failure, CI shows a red X, and the output uses `✗` to mark the file, line number, and reason.

### 1. Placeholders / TODO Markers

Output looks like: `✗ README.md:81  matched 'TODO'`

Literals that will be flagged: `<user>`, `<repo>`, `your-username`, `your_repo`, `TODO`, `FIXME`, `XXX`, `example.com`.

Two cases, two fixes:

- **You really forgot to replace it** → change that spot to real content.
- **You are just discussing the word itself** → wrap it in backticks. The checker skips text inside backticks, so `TODO` with backticks will not error, but writing it bare will.

### 2. Inconsistent Table Column Counts

Output looks like: `✗ README.md:8  data row 3 columns != header 2 columns`

In a Markdown table, the number of vertical bars in every row must be exactly the same as in the header, and the separator row must have the same number too. Vertical bars inside code blocks do not count.

This README no longer uses wide tables (they get squeezed into a narrow column on mobile); for new content, prefer the single-column entry style of the "Pages" section and do not reintroduce tables.

### 3. External Links Unreachable

Output looks like: `✗ https://…  -> HTTP 404`

Handle by status code:

Handle by status code (a table is deliberately not used here as a demonstration, because tables get squeezed on mobile and the column counts must align strictly, making it easy to trip yourself up):

- **HTTP 404 / 410 / 5xx**: the link is genuinely broken. Replace it with a new address; if the original video has been taken down and there is no new address, delete the whole entry rather than leaving an unclickable link.
- **Timeout, DNS failure, connection reset**: most likely a temporary network problem; just try again using "Re-run" below, no need to change any file.
- **HTTP 401 / 403 / 429**: **will not turn CI red**; it only goes into the "suspected rate limiting" notice. GitHub's own pages often return 403 to check requests, which does not mean the link is broken.
- **Douyin links (`douyin.com` / `v.douyin.com`)**: **CI never judges them**; they go into "cannot be automatically verified." Because Douyin returns 404 for any programmatic request (including deliberately fabricated nonexistent IDs), treating 404 as a dead link would leave CI permanently red and render the checker useless on the spot. Such links can only be manually confirmed by you in the app or browser; there are currently 6 on the site.

### 4. Four-Language Check Failures / Rebuild Zero-Diff Flagged Red

The two most common cases:

- **"Out of sync with the dictionary/Chinese source page (need to re-run i18n_build.py)"**: you changed a Chinese source page or `i18n-data.tsv` but did not rebuild. Run `python scripts/i18n_build.py --inject` and then `python scripts/i18n_build.py` in order, and commit the 18 generated pages together.
- **"Rebuild zero diff" flagged red**: most likely you manually edited pages in `en/`, `ja/`, or `ko/`, or your machine converted line endings to CRLF. For the former, rebuild to overwrite as in the previous item; for the latter, check whether `.gitattributes` has been deleted (it locks HTML/TSV/PY/YML/MD to LF).

When a new Chinese fragment appears in the dictionary without a translation, the builder will report "N untranslated texts" and exit; just add the three-language translations for the listed originals into `i18n-data.tsv`. If `i18n_verify.py`'s `SELF-TEST` is not `25/25`, it means some assertion is not covered by its own fault injection; fix the assertion before committing.

### Don't Wait for CI—Run Locally First

Run in the repository directory:

```bash
python .github/scripts/check_readme.py README.md
python .github/scripts/check_site.py --no-remote
python .github/scripts/check_promo_modal.py
python scripts/i18n_verify.py
python scripts/i18n_build.py && git diff --exit-code -- en jp ko
echo $?
```

The first four check the README, the root-directory Chinese pages, the popup, and the four languages respectively; the fifth simulates CI's "rebuild zero diff." The last line outputs `0` for pass and `1` for problems. **Run this once before pushing**—much faster than waiting for CI to turn red and then coming back to fix it.

### Viewing Failure Details on GitHub

1. Open the repository page <https://github.com/dujeongil-galaxy/dating-data-factcheck>
2. Click **Actions** in the top tab bar
3. Find **README Check** in the list on the left and click the entry with the red X
4. Then click the job named **check**, expand the last step "Check placeholders, table column counts, and external link reachability," and you can see all the `✗` lines

### Temporary Failures Can Be Re-run

On the failure page, click **Re-run jobs** → **Re-run all jobs** in the upper right. This resolves failures caused by network jitter or rate limiting; no files need to be changed.

### What If Actions Didn't Trigger

**Symptom**: you pushed a commit changing `README.md`, but the Actions list only has `pages build and deployment`, not `README Check`. This site has encountered this once in practice.

**First rule out configuration problems** (two steps):

1. Open the repository page → **Actions** → **README Check** on the left → `⋯` in the upper right → **View workflow file**, and confirm that `README.md` is indeed listed under `on: push: paths:` in the file.
2. Use `git show --stat <commit-hash>` to see the list of files changed in that commit and confirm it includes `README.md`.

If both are correct, it is an occasional missed trigger on GitHub's part, not a broken repository. Handle it in order of increasing cost:

**① Run it yourself locally (most recommended, completely independent of GitHub)**

```bash
python .github/scripts/check_readme.py README.md
echo $?
```

Exit code `0` means the README itself is fine. The cost of a missed trigger is just one less automatic record, with no impact on correctness.

**② Trigger manually on the web**

Actions → README Check → **Run workflow** on the right → select branch `main` → **Run workflow**. Note this route only works on the web; triggering via API returns 404 (see the next subsection).

**③ Push again to trigger it**

**An empty commit will not trigger it**—the `paths` filter requires this push to actually change a file in the list, and an empty commit changes nothing. So either really modify `README.md` (adding a blank line and then deleting it also counts as a change), or use method ② above.

**④ Ignore it**

This workflow has a scheduled re-run every Monday at 01:00 UTC, so a single missed trigger will be covered within a week at the latest. Only use ①②③ if you urgently need this check's result.

### About Manual Triggers

This check workflow can be run manually by clicking **Run workflow** on the Actions page. But **triggering via API returns 404**: GitHub requires the token to have `workflow` permission, while the classic token used for this site's pushes only has `repo` checked. To enable API triggering you would need to create a new token with `workflow` checked, which is generally unnecessary—just click the button on the web.

### Do Not Bypass the Checks

Do not use commit flags like `[skip ci]` to skip this run. A failed check means there really is a problem with the README; skipping it only leaves it for your future self.

## Disclaimer

The home page fact-checks publicly circulated self-media data, and the other pages reproduce personal writing materials verbatim, with all views and wording belonging to the author; the material library only provides indexing and links, without copying or reposting original video content. All content is shared only at the level of experience and standards, and does not constitute an overall evaluation of any platform, institution, gender, or group, nor legal advice; for statements involving transfer notes, case-filing amounts, the nature of gifts, property division, etc., current laws and regulations and the opinions of professional lawyers prevail.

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

<!-- FLN:START -->
## Friend Links

Other projects on the same account, each with its own content — take what interests you:

- [12321 Complaint Guide](https://dujeongil-galaxy.github.io/12321-complaint-guide/)
- [Git and GitHub Chinese Tutorial](https://github.com/dujeongil-galaxy/git-github-tutorial)
- [Tunnel Fire Escape Simulation](https://dujeongil-galaxy.github.io/tunnel-fire-escape-sim/)
- [After the Internet-Addiction Camps](https://dujeongil-galaxy.github.io/internet-addiction-camps/)
- [Tunnel Fire Escape Guide](https://dujeongil-galaxy.github.io/tunnel-fire-escape/)
- [Q Pet Game Collection](https://qpetlover.cn/QPetGamesWeb/)
- [Five Investment Formulas](https://github.com/dujeongil-galaxy/investment-formulas)
- [Two Serious Incident Records](https://dujeongil-galaxy.github.io/jp-attacks/)
- [Notes on Observing Pain](https://dujeongil-galaxy.github.io/crab-pain/)
- [A Reason for Liking Korea](https://dujeongil-galaxy.github.io/why-i-like-korea/)
- [ShuangxiuGo - Company Weekend Rating](https://dujeongil-galaxy.github.io/shuangxiugou/)
- [Chengdu Metro 16 Years](https://dujeongil-galaxy.github.io/chengdu-metro-16-years/)
- [Car ETC and NOA Fee Comparison](https://dujeongil-galaxy.github.io/etc-fee-comparison/)
- [Site Home](https://dujeongil-galaxy.github.io/)
- [Putian Hospital List](https://dujeongil-galaxy.github.io/putian-hospital-list/)
