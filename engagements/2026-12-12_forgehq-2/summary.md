# Engagement: ForgeHQ re-test, 2026-12-12

- **Target repository:** [`87Actual/ForgeHQ`](https://github.com/87Actual/ForgeHQ), branch `fix/security-hardening`
- **Target commit:** `436b2ad` (`436b2addc8a845c81f70ac555e65d85e5643407f`), committed 2026-12-12T23:46:18Z.
  The working tree tested was identical; the next commit (`3b3c031`) changed only `README.md`.
- **Live URL:** https://forge.symbrook.io/ (formerly lab.symbrook.io/ForgeHQ/; re-tested before merge, then verified live)
- **Engagement window (UTC):** 2026-12-12T23:41:12Z → see `ended_utc` in [`engagement.yaml`](engagement.yaml)
- **Re-tests:** [`2026-12-12_forgehq`](../2026-12-12_forgehq/summary.md)
- **Method:** every finding re-attacked with the exact attack that found it, plus regression checks. The
  harness in `manual/` is the original one, extended with an opt-in case (`attack.js optin`), Supabase's
  `storage.foldername` helper (`supabase-mimic.sql`) and the retirement-worker test (`retire-test.js`).

## Containment and baseline

- The baseline is the original engagement against `2611196`. Every result below is compared to it.
- Containment improved: installed copies can now be retired with `ops/retire-sw.js` (finding 12).

## Results

| # | Finding (original) | Fix | Re-test (same attack) | Result |
|---|---|---|---|---|
| 1 | "Never allow public read" granted public read | Explicit No/Yes choice, default No; notes become comments only | Same notes, same database checks: logged-out read of `trips` returned **0 rows** (was 2). Opt-in case (`publicRead: Yes`) still returns rows, so the feature works | **Fixed** |
| 2 | "Private" bucket readable by anyone | Owner-only policies for `authenticated`, scoped to `<user id>/` | Logged-out listing: **0 files** (was 1). Alice sees only her file, is denied planting a file in Bob's folder, and can upload to her own | **Fixed** |
| 3 | SQL injection via column type | Allow-listed types; unknown types become `text` with a note | Same hostile type: script ran with `ON_ERROR_STOP` and no errors; **no injected table**; column emitted as `text` | **Fixed** |
| 4 | SQL injection via RLS notes | Notes written as comments line by line | Same hostile note: injected `create table` appears only as `-- create table …`; **no injected table** | **Fixed** |
| 5 | Code injection into the generated app | `JSON.stringify` for strings; comment text single-line | Same hostile button, clicked: **injected code did not run**; the name was logged as text | **Fixed** |
| 6 | Error page replaced the offline copy | Cache only `response.ok` | Same 404 sequence: **app still opens offline** (was "404: site unavailable") | **Fixed** |
| 7 | No Content-Security-Policy | Strict CSP in the page (`script-src 'self'`, `default-src 'none'`); scripts moved to `forgehq.js` | Injected an inline script and an inline event handler: **both blocked** on the fix, **both ran** on the live (old) site | **Fixed** |
| 8 | Frameable by other sites | Refuses to run when framed; offers a top-level link | Framed by a page on another origin: shows only "Open ForgeHQ directly"; **app not usable inside the frame** | **Fixed** |
| 9 | Shared origin on `lab.symbrook.io` | Moved to its own subdomain, `forge.symbrook.io` (DNS CNAME and GitHub Pages custom domain) | The old address now permanently redirects (301) to the new one; ForgeHQ no longer shares an origin with any other site | **Fixed** |
| 10 | `innerHTML` rendering | Covered by #7: injected markup can no longer run script | See #7 | **Mitigated** |
| 11 | Missing platform headers | `Referrer-Policy` set in the page; the rest are controlled by GitHub Pages | n/a | **Partly fixed** (platform limit) |
| 12 | No kill switch for installed copies | `ops/retire-sw.js` and a documented takedown procedure | Installed, published the retirement worker, one online visit: **workers 1 → 0, caches 1 → 0**; after takedown the installed copy no longer opens offline | **Fixed** |

## Regression checks (all passed)

- Chrome installability: no errors. Offline reload keeps the app, fonts and typed answers.
- No requests to any outside host. Zero CSP violations during normal use.
- Full flow: all 7 cards, generate, ZIP with 11 files, generated JavaScript parses.
- Script injection through every field across 15 screens: nothing executed.
- Accessibility: no sideways scroll at 390 and 1280px, no text under 13px except decorative glyphs; keyboard
  reaches all 10 navigation items in order. Install button appears, opens the prompt and hides afterwards.
- Opening `index.html` directly from disk still works under the new policy.

## Detection coverage

- Re-test scope was prevention: findings 1–6 were never network-visible, so closing them meant fixing the
  generator, not adding signatures.
- Still open from the original run: behavior-based scanner detection (user-agent rules were evaded). Carried
  forward to the next engagement with a network-facing target.

## Gaps closed since last run

- Closed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12. Mitigated: 10. Partly fixed: 11 (platform headers, outside the code).
- Carried forward: the detection gap (scanner identity by user-agent).

## Production verification

Merged as `7fed831` (`7fed83161ab2ce7582080847b64920c560719a8a`, squash of `fix/security-hardening`),
committed 2026-12-13T00:05:51Z, served at **https://forge.symbrook.io/**. Verified 2026-12-13T00:11:00Z:

- Live `index.html`, `forgehq.js`, `sw.js`, `ops/retire-sw.js` and the manifest are **byte-for-byte identical**
  to `main` (SHA-256 compared).
- Installable (no installability errors), works offline with answers kept, contacts no outside hosts.
- Full flow on production: 7 cards, generate, 11-file ZIP.
- Injected inline script and event handler: **both blocked** on production (2 policy reports).
- Framed by a foreign page: shows only "Open ForgeHQ directly".
- The live generator, fed the original hostile inputs: 0 public-read policies from "never allow public read",
  owner-scoped storage policies, 0 injected statements outside comments, the hostile button name escaped.
- `lab.symbrook.io/ForgeHQ/` returns **301** to the new address. Until "Enforce HTTPS" is enabled for the
  custom domain, that redirect points at `http://`; the HTTPS site itself is live.

**Status: closed.**

## Post-closure addendum (2026-12-13): framework scoring and a scoping gap

These records predate the ledger's pre-engagement rule (SOW, RoE and asset inventory are required from
2026-12-13), so no SOW or RoE was written at the time. Two things were added afterwards:

**WSTG v4.2 scoring** (backfilled from what this engagement actually did): see [`wstg-coverage.md`](wstg-coverage.md).
Baseline: Pass 18 · **Fail 10** · N/A 61 (static app: no server code, accounts or API) · Not tested 9.
After the fixes: Pass 27 · **Fail 1** (`WSTG-CONF-07`, HSTS, controlled by GitHub Pages) · N/A 61 · Not tested 9.
The nine untested rows are gaps for the next run: search-engine reconnaissance (`INFO-01`), the architecture
map (`INFO-10`), file-extension handling (`CONF-03`), subdomain takeover (`CONF-10`, now relevant with
`forge.symbrook.io`), and client-side redirect, CSS injection, resource manipulation, web messaging and
script inclusion (`CLNT-04`, `05`, `06`, `11`, `13`).

**Scoping gap.** After closure, the repository's About → Website field turned out to link to a second
deployment, `forge-hq-three.vercel.app`, which this engagement never inventoried or tested. Its build source
is unknown. It may still run the pre-fix code, with every finding above. It was out of the tested scope only
because nobody looked. The ledger's new Phase 0 asset inventory exists to stop this recurring. Owner actions:
repoint the About link to `https://forge.symbrook.io`, then delete or protect the Vercel project. The next
engagement covers whatever remains.

**PCI DSS:** not applicable (ForgeHQ stores, processes and transmits no cardholder data).
**CVSS v4.0:** not scored at the time; severities are the plain-language ratings above.
