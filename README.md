# Purple-team ledger

**I attack my own builds, record whether my defenses saw it, and keep the dated proof.**

Every project I ship is tested the way an attacker would approach it, with a defender watching. For each
finding, every engagement in this ledger answers two questions: *was it exploited, and did blue see it?*
A finding exploited with no defensive signal is a gap. Closing those gaps, run after run, is the point.

## Engagements

| Started (UTC) | Target repository @ commit | Findings | Blue detected | Status |
|---|---|---|---|---|
| 2026-12-12T22:52:46Z | [`87Actual/ForgeHQ`](https://github.com/87Actual/ForgeHQ) @ `2611196` | 12: **2 High** · 3 Medium · 5 Low · 2 Info · WSTG v4.2: 18 pass · 10 fail | 0 of 6 exploited findings · 1,079 attack-payload alerts · scanner identity evaded | **Closed**: 10 fixed, 1 mitigated, 1 partly fixed (platform headers) · [report](engagements/2026-12-12_forgehq/summary.md) |
| 2026-12-12T23:41:12Z | [`87Actual/ForgeHQ`](https://github.com/87Actual/ForgeHQ) @ `436b2ad` | Re-test of the above · WSTG v4.2: 27 pass · 1 fail (platform header) · scoping gap: untested Vercel copy | n/a (prevention fixes) | **Closed**: re-tested before merge, verified live as `7fed831` · [report](engagements/2026-12-12_forgehq-2/summary.md) |

## How I work

**1. Containment before attack.** Before testing anything live, I confirm I can take it offline. For ForgeHQ
that meant three verified options: unpublish the site, roll back to a frozen archive branch, or make the
repository private. Then I tested whether a takedown actually reaches users. It doesn't fully: installed
offline copies keep a worker running on users' devices. That became a finding (#12), and the fix is a
kill-switch worker kept ready before it's needed.

**2. Baseline before modification.** The shipped build gets tested before I change a line. Fixes come
after, and each one is re-tested with the exact attack that found it, so the record shows found → fixed →
proven rather than "I think it's fixed."

**3. Scope discipline.** I attack a local copy proven byte-for-byte identical to production (SHA-256 of the app's
core files compared against the live site), never the hosting provider's shared infrastructure. Production is
touched only by read-only requests.

**4. Every layer, because each one misses things.** Secrets across all git history, static analysis,
dependency scanning, known-issue templates, a DAST baseline, then targeted manual attacks. On ForgeHQ the
static scanner flagged three safe lines and **missed all five real bugs**, which only appeared once
generated code was actually executed.

**5. Test the logic, not just the syntax.** ForgeHQ's worst flaw wasn't an injection. A user who wrote
*"Never allow public read access"* got a database policy that **granted** public read, because the generator
matched the keywords and ignored the "never." I proved it by running the generated policy and reading
private rows as a logged-out user.

**6. Detection before prevention.** Suricata runs watch-only first to prove what blue *sees*. On ForgeHQ it
caught the attack payloads (path traversal, secret-file probes, script injection), and it also showed that
identifying scanners by user-agent is useless: both scanners posed as ordinary browsers. The report
recommends behavior-based detection instead.

**7. Reproducible and accountable.** Every engagement names the repository and full commit it tested and is
timestamped in UTC. Its attack harness is committed so any result can be re-run, and CI rejects an
engagement that's missing any of this ([`scripts/validate_engagements.py`](scripts/validate_engagements.py)).

**8. Fix, then publish.** Findings in live software stay private until fixed and re-tested. ForgeHQ's report
was published after the fixes were verified live, with a security notice telling earlier users how to check
their own databases.

**9. Evidence hygiene.** Raw traffic captures and IDS logs stay local, because they can contain real
secrets; `.gitignore` and CI both enforce that. The ledger is secret-scanned before every push.

**10. Honest limits.** Every report lists what wasn't run and why, and records what held up as carefully as
what broke.

## The method

The full process is in [`RUNBOOK.md`](RUNBOOK.md).

| | Framework | Used for |
|---|---|---|
| Structure | **PTES** (seven phases) | how every engagement and report is organised |
| Technique and reporting | **NIST SP 800-115** | planning → discovery → attack → reporting, cross-referenced per phase |
| Coverage | **OWASP WSTG v4.2** | every engagement scores all 98 test rows: Pass, Fail, N/A with a reason, or Not tested |
| Severity | **CVSS v4.0** | a base score and vector per finding |
| Compliance gate | **PCI DSS 11.4** | applied when a target handles cardholder data |
| Report quality | **CREST** guidance | a checklist every report is held to |

**Before anything runs (Phase 0):** a Statement of Work, Rules of Engagement, and an **asset inventory**
that answers "where else is this running?" ForgeHQ taught that one: a second deployment, linked from the
repository's own About field, was never tested. That miss is recorded in the report, not hidden.

```
Layer 1  REPO      read the source          secrets in all history · code flaws · vulnerable dependencies
Layer 2  IMAGE     scan the built artifact  OS packages · base image · bill of materials
Layer 3  RUNTIME   attack the running app   known-issue templates · DAST baseline · targeted manual attacks
         ── watched throughout: mitmproxy records every request · Suricata raises alerts in IDS mode ──
```

## Repository layout

```
CLAUDE.md                     rules for every engagement: naming, UTC timestamps, pre-engagement, frameworks, disclosure
RUNBOOK.md                    the method: frameworks, Phase 0, layers, report, scoring
frameworks/                   official WSTG test lists (v4.2 release and pinned development version)
templates/                    SOW, RoE, asset inventory, WSTG coverage, engagement.yaml and summary.md
scripts/                      the validator CI runs on every push
engagements/YYYY-MM-DD_<repo>/
  sow.md · roe.md · asset-inventory.md   pre-engagement (required from 2026-12-13)
  wstg-coverage.md            WSTG v4.2 score
  engagement.yaml             target repository and commit, UTC start and end, status, frameworks
  summary.md                  the report: one row per finding, its blue signal and the action
  scans/                      tool output (gitleaks, Trivy, Semgrep, Nuclei, ZAP) and a timeline
  manual/                     the attack harness, its inputs and outputs, so every result can be re-run
  suricata/                   the custom detection rules used
```

## Tools

gitleaks · Trivy · Semgrep · Nuclei · OWASP ZAP · mitmproxy · Suricata · Playwright · PostgreSQL. All free,
all run locally.

Engagements are planned and run with an AI coding assistant under my direction. Scope, judgment calls and
sign-off are mine, and the rules it works under are in [`CLAUDE.md`](CLAUDE.md).
