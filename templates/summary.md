# Engagement: <target> — YYYY-MM-DD

- Target repository: OWNER/REPO (exactly as on GitHub)
- Target commit: <short SHA> (<full 40-character SHA>), committed YYYY-MM-DDTHH:MM:SSZ
- Live URL:
- Engagement window (UTC): YYYY-MM-DDTHH:MM:SSZ → YYYY-MM-DDTHH:MM:SSZ
- Pre-engagement: [`sow.md`](sow.md) · [`roe.md`](roe.md) · [`asset-inventory.md`](asset-inventory.md)
- Metadata: [`engagement.yaml`](engagement.yaml) · Coverage: [`wstg-coverage.md`](wstg-coverage.md)
- Frameworks: PTES (structure) · NIST SP 800-115 (technique and reporting) · OWASP WSTG v4.2 (coverage) ·
  CVSS v4.0 (severity) · PCI DSS 11.4: applicable / not applicable (why)

---

# Part 1: Executive summary

*PTES reporting: Executive Summary · NIST SP 800-115 §8 (reporting). Written for someone who won't read Part 2.*

## Background
What was tested, why, and under which SOW objective.

## Overall posture
One paragraph: how exposed is this asset right now, and to whom?

## Risk profile

| Severity | Count | Fixed | Open |
|---|---|---|---|
| Critical | | | |
| High | | | |
| Medium | | | |
| Low | | | |
| Info | | | |

WSTG v4.2 coverage: **Pass X · Fail Y · N/A Z · Not tested W** (see `wstg-coverage.md`).

## Key findings
The two or three that matter, in plain language.

## Recommendations and roadmap
What to fix first, and what to change in process so it doesn't recur.

---

# Part 2: Technical report

## 1. Introduction and scope
*PTES: Pre-engagement · NIST SP 800-115: Planning.* Scope, RoE constraints, test copy vs production, tools
and versions, and what was **not** run and why.

## 2. Containment and baseline
How the target can be taken offline (verified before testing), and confirmation that the shipped build was
tested before any change.

## 3. Information gathering
*PTES: Intelligence Gathering · NIST SP 800-115: Discovery.* Summary of `asset-inventory.md`: everything
found, and what was in scope.

## 4. Threat model
*PTES: Threat Modeling.* Who would attack this, what they want, and the paths they'd take.

## 5. Findings
*PTES: Vulnerability Analysis and Exploitation · NIST SP 800-115: Attack.* One row per finding.

| # | Finding | Severity | CVSS v4.0 | WSTG v4.2 | Layer | What was done | Blue signal? | Source of truth | Fix / action |
|---|---------|----------|-----------|-----------|-------|---------------|--------------|-----------------|--------------|
| 1 | | | score · vector | WSTG-… | repo / image / runtime / manual | | NONE / tool | path | |

### Passed (attacked, held)

## 6. Post-exploitation and impact
*PTES: Post Exploitation.* What an attacker could reach after each successful finding: data, other users,
other systems.

## 7. Detection coverage
- Found: N · Detected by blue: M · Gaps (exploited, no signal): N − M
- Network-side results (alerts per activity), and what blue could not see by design.

## 8. Framework scoring
- **WSTG v4.2:** coverage counts, plus every `Not tested` row that was in scope (each one is a gap).
- **PCI DSS 11.4:** not applicable (no cardholder data), or how this engagement meets it.
- **CREST report checklist** (`RUNBOOK.md`): each item ticked or explained.

## 9. Conclusion and re-test plan
Fix order, and the exact attack that will re-test each fix.

## Evidence in this folder
| Path | Contents | Git-track? |
|---|---|---|

## Gaps closed since last run
- (carry open gaps forward until each one has a fix or a detection)
