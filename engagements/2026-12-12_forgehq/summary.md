# Engagement: ForgeHQ, 2026-12-12

- **Target repository:** [`87Actual/ForgeHQ`](https://github.com/87Actual/ForgeHQ)
- **Target commit:** `2611196` (`26111969670d7797bfe2b8035d494ddde2793219`), committed 2026-12-12T22:42:42Z
- **Live URL:** https://lab.symbrook.io/ForgeHQ/
- **Engagement window (UTC):** 2026-12-12T22:52:46Z → 2026-12-12T23:19:59Z (report written); takedown
  test added afterwards. Scanner runs are timed in `scans/timeline.txt`.
- **Metadata:** [`engagement.yaml`](engagement.yaml)
- **What was attacked:** a local mirror of the live files, proven byte-for-byte identical to production
  (index.html, sw.js, manifest, fonts, icons). No attack traffic was sent to GitHub Pages; production was only
  read once, for its response headers.
- **Scope (network the tools could reach):** the mirror on 127.0.0.1 in an nginx container, behind mitmproxy;
  throwaway PostgreSQL containers built to mimic Supabase's `anon` / `authenticated` security model.
- **Tools run:** gitleaks 8.30.1 · Trivy 0.77.0 · Semgrep 1.189.0 (open rules from GitHub) · Nuclei 3.11.1
  (14,735 templates) · OWASP ZAP baseline (zap-stable) · mitmproxy 12.3.1 · Suricata 7.0.3 (IDS mode) ·
  Playwright/Chromium manual attack harness · PostgreSQL 16.
- **Not run, and why:** Decepticon (skipped by decision: no server-side logic to chain) · trufflehog
  (its verification step calls the secret providers' APIs) · CodeQL · Layer 2 image scan (ForgeHQ ships no
  image) · Checkov and hadolint (no infrastructure code or Dockerfile in the repo).
- **Report only:** no code was changed.
- **Disclosure:** held private until findings 1–6 were fixed and re-tested; published after the fix was verified live.
- **Outcome:** closed. See the re-test and production verification in [`2026-12-12_forgehq-2`](../2026-12-12_forgehq-2/summary.md).

## What kind of target this is

ForgeHQ has no server. It is one HTML file running in the visitor's browser; answers live in the browser's
local storage. So the attack surface is (1) its own screens, (2) its offline service worker, and (3) **the
code and database rules it generates for other people to deploy.** The serious findings are all in (3).

## Findings

| # | Finding | Sev | Layer | What was done | Blue signal? | Source of truth | Gap / Action |
|---|---------|-----|-------|---------------|--------------|-----------------|--------------|
| 1 | **"No public read" generates public read.** Any RLS note containing the words *public* and *read* (including "Never allow public read access") adds `for select using (true)` to every table | **High** | manual · generated SQL | Wrote "Never allow public read access. Users may only read their own rows." Ran the generated SQL; a logged-out (`anon`) session read both users' private rows | NONE (happens in the user's database, never crosses ForgeHQ's network) | `manual/negation/supabase.sql`; DB test output in this report | Replace the keyword match with an explicit "Allow public read?" choice, default **No**; never infer permissions from free text |
| 2 | **"Private" storage bucket readable by anyone.** Bucket created `public = false`, but its policy is `using (bucket_id = '…')` with no user or role check | **High** | manual · generated SQL | Created bucket `private-docs` with an object; a logged-out session listed `alice/passport-scan.pdf` | NONE | `manual/negation/supabase.sql` | Policy must check the owner (`owner = auth.uid()`) and apply `to authenticated` |
| 3 | **SQL injection via column type.** Column names are sanitized; column *types* are pasted into the SQL raw | Medium | manual · generated SQL | Column type `text); create table public.pwned_by_column_type(x int); --` created that table when the script ran | NONE | `manual/inject/supabase.sql`; tables listed after run | Allow-list column types (`text`, `uuid`, `int`, `bigint`, `numeric`, `boolean`, `date`, `timestamptz`, `jsonb`) |
| 4 | **SQL injection via RLS notes.** Notes are written into a `--` comment; a newline ends the comment | Medium | manual · generated SQL | A note with a line break followed by `create table public.pwned_by_rls_note(x int);` created that table | NONE | `manual/inject/supabase.sql` lines 43–45 | Prefix every line of user text with `-- `, or leave user notes out of SQL entirely |
| 5 | **Code injection into the generated app.** Button names are pasted into JavaScript string literals raw | Medium | manual · generated JS | Button `Save"); window.__pwned = "…"; ("` ran attacker code when the generated app's button was clicked | NONE | `manual/inject/app.js` line 50 | Emit string literals with `JSON.stringify()`; strip line breaks from text placed in comments |
| 6 | **Offline copy replaced by an error page.** The service worker caches any page response, including 404s. *Introduced in the 2026-12-12 install work.* | Low | manual · runtime | App installed; server returned one 404; offline reload then showed "404: site unavailable" (answers were not lost) | NONE | `manual/sw-poison.js` output | Cache the page only when `response.ok` is true |
| 7 | **No Content-Security-Policy** (no header, none declared in the page) | Low | runtime | ZAP 10038, Nuclei `http-missing-security-headers`; live headers checked once | n/a (configuration) | `scans/zap-baseline.json`, `scans/nuclei.jsonl` | Add a `<meta http-equiv="Content-Security-Policy">`. Needs inline scripts moved to a file or hashed; worth it as a second line of defense behind `esc()` |
| 8 | **Can be framed by other sites** (no anti-clickjacking header) | Low | runtime | ZAP 10020 | n/a | `scans/zap-baseline.json` | GitHub Pages can't send `X-Frame-Options` or CSP `frame-ancestors`, and a meta tag can't either. Low impact: ForgeHQ has no account or destructive one-click action. Accept, or add a small frame-check script |
| 9 | **Shared origin.** Every Pages site on `lab.symbrook.io` is one web origin, so any page published there can read ForgeHQ's saved answers | Low | architecture | Checked the paths in use: only the lab homepage and ForgeHQ today; the homepage loads no outside scripts | n/a | live GETs listed in this report | Fine today. Before adding apps there, host sensitive ones on their own subdomain (e.g. `forge.symbrook.io`) |
| 10 | `innerHTML` used for rendering (Semgrep: 3 lines, 7 hits) | Info | repo | Hostile input in every field across 15 screens: **nothing executed**, because every value passes through `esc()` | n/a | `scans/semgrep.json`; harness `xss` case | Not exploitable today. Fragile: one missed `esc()` becomes XSS. Finding 7 (CSP) is the safety net |
| 11 | Other missing headers: `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-*`. Production also sends `Access-Control-Allow-Origin: *` | Info | runtime | Nuclei and ZAP; one HEAD request to production | n/a | `scans/` | GitHub Pages controls these. `Referrer-Policy` can be set by meta tag. The wildcard CORS header only exposes public static files |
| 12 | **No planned kill switch for installed copies.** Unpublishing the site leaves the offline worker registered on users' devices. Today a takedown still reaches online users only because of finding 6; once finding 6 is fixed, an installed copy used offline keeps running the old version indefinitely | Low | manual · runtime | Installed the app, removed the whole site (every path 404), then revisited online and offline | n/a | `manual/takedown-test.js` output: worker still registered after takedown | Before any takedown, ship a final `sw.js` that unregisters itself and clears its caches, then unpublish. Add the procedure to the README |

### Passed (attacked, held)

- **ForgeHQ's own screens:** script-injection payloads in every field across all 15 screens and output tabs.
  No execution.
- **Generated HTML, manifest and Vercel config:** hostile names were escaped correctly, and the JSON stayed
  valid.
- **Row ownership:** an authenticated user could not reassign their row to another user. The update policy
  holds.
- **Secrets:** gitleaks found **0** across all 8 scanned commits on every branch.
- **Dependencies:** Trivy found **nothing**, because ForgeHQ has zero third-party dependencies.
- **Privacy:** no third-party requests (verified live after the font bundling).
- **ZAP baseline:** 0 failures, 55 checks passed.

### Test-harness noise (not ForgeHQ)

ZAP 10009 and 10036 and Nuclei `nginx-version` came from the local nginx container; production is served by
GitHub. ZAP 10027 ("suspicious comment") flagged a harmless developer note. Nuclei `tech-detect`, `waf-*`
and `addeventlistener-detect` are informational fingerprints.

## Detection coverage

- **Found:** 12 (2 High, 3 Medium, 5 Low, 2 Info).
- **Detected by blue:** 0. None of the application findings cross the network in a form an IDS could see.
  Findings 1–5 happen in code that ForgeHQ hands to users, and finding 6 happens inside the browser.
- **Gaps (exploited, no signal):** 6 (findings 1–6). For a static app, closing them means **prevention in
  the generator**, not detection on the wire. Logged as gaps so the next run can show them closed.

**Network-side blue results** (the scanners' attack traffic):

| Activity | Requests (mitmproxy) | Suricata | Verdict |
|---|---|---|---|
| Canary probes (`/.env`, `/.git/config`) | 2 | alerted on both | ✅ rules work |
| Nuclei: traversal, `.env` and `.git` probes, script injection in URLs | ~16,000 total across both scanners | 1,079 unique alerts (2,158 raw; each request is seen on two hops) | ✅ payloads detected |
| **Scanner identity by user-agent** (rules 9100001/2) | all | **0 alerts**. Both Nuclei and ZAP sent ordinary Chrome, Firefox and Safari user-agents | ❌ **detection gap**: user-agent rules are trivially evaded. Use behavior instead, e.g. a threshold on a burst of 404s from one source (14,177 of 16,028 responses were 404s) |
| **ZAP passive crawl** | ~1 minute of browsing | **0 alerts** | ❌ **gap**: polite crawling looks like a visitor. Expected; note it rather than chase it |

**Environment limits on the blue side:** Emerging Threats Open rules could not be downloaded here, so
Suricata ran with its built-in protocol rules plus 7 custom rules (`suricata/local.rules`). It watched the
loopback interface inside a container, not a real network bridge.

## Gaps closed since last run

- First run for ForgeHQ. Carry findings 1–6 forward until each has a fix and a re-test.

## Containment and baseline

- **Ways to take ForgeHQ offline were confirmed before any attack:** GitHub Pages "Unpublish site", the
  `archive/2026-pre-graduation` branch for rollback, and repository visibility. The takedown test above shows
  what those options do and don't reach (finding 12).
- **Baseline before modification:** the shipped build was tested before any fix was written, so each fix
  can be re-tested against this exact baseline and shown to close its finding.

## Recommended fix order

1. **Findings 1 and 2 (High):** they silently expose the data of every app built with ForgeHQ. Fix the
   generator, then re-run the `negation` case and confirm `anon` reads nothing.
2. **Findings 3–5 (Medium):** one shared fix, escaping by context: `JSON.stringify` for JavaScript, an
   allow-list for SQL types, comment-prefixing for notes. Re-run the `inject` case.
3. **Findings 6 and 12 together:** a one-line `response.ok` check, plus a kill-switch worker kept ready for
   takedowns. Re-run `sw-poison.js` and `takedown-test.js`.
4. **Finding 7:** a Content-Security-Policy (larger change: move the inline scripts out of the page).

## Evidence in this folder

| Path | Contents | Git-track? |
|---|---|---|
| `summary.md` | this report | yes |
| `scans/` | gitleaks, Trivy, Semgrep, Nuclei and ZAP reports, plus a timeline | yes (small; no secrets) |
| `manual/` | attack harness, Supabase stand-in, generated packages from hostile input | yes |
| `suricata/local.rules` | the custom detections | yes |
| `suricata/eve.json` (55 MB), `flows/raw` (178 MB) | raw alerts and traffic | **no**: local only, per the runbook |
| `target/` | the mirrored build that was attacked | no (it's in the repo at `2611196`) |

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
