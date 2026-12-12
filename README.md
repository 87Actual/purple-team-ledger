# Purple-team ledger

**I attack my own builds, record whether my defenses saw it, and keep the dated proof.**

Every project I ship gets tested the way an attacker would approach it, with a defender watching. Each
engagement in this repo answers one question per finding: *was it exploited, and did blue see it?* A finding
that was exploited with no defensive signal is a gap, and closing those gaps, run over run, is the point.

## Engagements

| Date | Target | Findings | Highest | Blue detected | Status |
|---|---|---|---|---|---|
| 2026-12-12 | [ForgeHQ](https://github.com/87Actual/ForgeHQ) | 11 (2 High · 3 Medium · 4 Low · 2 Info) | High | 0 of 6 exploited · 1,079 attack-payload alerts · scanner identity evaded | **Open:** fixes in progress, re-test to follow · [report](engagements/2026-12-12_forgehq/summary.md) |

## How every engagement runs

The full process is in [`RUNBOOK.md`](RUNBOOK.md). In short:

```
Layer 1  REPO      read the source         secrets in all history · code flaws · vulnerable dependencies
Layer 2  IMAGE     scan the built artifact OS packages · base image · bill of materials
Layer 3  RUNTIME   attack the running app  known-issue templates · DAST baseline · targeted manual attacks
         ── watched throughout: mitmproxy records every request, Suricata raises alerts (IDS mode) ──
```

Static tools read code and never run it; runtime tools attack a running app and never read the code. Neither
replaces the other. The first engagement shows why: the code scanner flagged three safe lines and missed all
five real bugs, which only showed up when generated code was actually executed.

## What each engagement folder holds

```
engagements/YYYY-MM-DD_<target>/
  summary.md        the report: one row per finding, with its blue signal and the action
  scans/            Layer 1 and 3 tool output (gitleaks, Trivy, Semgrep, Nuclei, ZAP), plus a timeline
  manual/           the attack harness and its inputs and outputs, so every result can be re-run
  suricata/         the custom detection rules used
```

Raw traffic captures and full IDS logs stay off GitHub (they're large and can contain real secrets). The
summary cites them by path.

## Ground rules

- **Own targets only.** Attacks run against a local copy proven byte-for-byte identical to production, never
  against hosting providers' infrastructure.
- **Detection before prevention.** Suricata runs watch-only first, to prove what blue *sees* before claiming
  anything is blocked.
- **Fix, then publish.** Findings in live software are disclosed after the fix ships, with the re-test that
  proves it.
- **Negative results count.** What held up is recorded as carefully as what broke.
- **Honest limits.** Every report lists the tools that weren't run and why.

## Tools

gitleaks · Trivy · Semgrep · Nuclei · OWASP ZAP · mitmproxy · Suricata · Playwright · PostgreSQL. All free,
all run locally.

AI-assisted: engagements are planned and run with an AI coding assistant under my direction. Scope, decisions
and sign-off are mine.
