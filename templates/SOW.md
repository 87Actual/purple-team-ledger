# Statement of Work: <target>, YYYY-MM-DD

PTES phase: **Pre-engagement Interactions** · NIST SP 800-115: **Planning**

Written and signed **before any testing starts**. In a self-engagement I hold both roles, owner and tester,
and still write this down: it fixes what "done" means before results can bias it.

## 1. Parties and authorization

| Role | Name | Authority |
|---|---|---|
| Asset owner | | Owns every asset in scope (see `asset-inventory.md`) |
| Tester | | Authorized by the owner to test the assets in scope under `roe.md` |

## 2. Objective

What question does this engagement answer? (e.g. "Can a logged-out visitor read or change another user's
data through the deployed app or the code it generates?")

## 3. Scope

Every in-scope asset must appear in `asset-inventory.md` with its exact address.

| In scope | Out of scope (and why) |
|---|---|
| | |

## 4. Approach

- **Structure:** PTES phases; NIST SP 800-115 for technique and reporting.
- **Test types:** e.g. repository scan (SAST, secrets, dependencies), image scan, DAST baseline, targeted manual
  testing, generated-artifact execution.
- **Coverage standard:** OWASP WSTG v4.2, recorded in `wstg-coverage.md`.
- **Severity:** CVSS v4.0 base score per finding, alongside High/Medium/Low/Info.
- **PCI DSS:** applicable? Yes / No. If the target stores, processes or transmits cardholder data, or can
  affect the security of an environment that does, the engagement must meet PCI DSS Requirement 11.4 and the
  report says how.
- **CREST:** the report is checked against the report-quality list in `RUNBOOK.md`.

## 5. Schedule (UTC)

| Milestone | Planned | Actual |
|---|---|---|
| SOW and RoE signed | | |
| Asset inventory complete | | |
| Testing window opens | | |
| Testing window closes | | |
| Report delivered | | |
| Re-test of fixes | | |

## 6. Deliverables

- `summary.md`: executive summary and technical report (PTES structure)
- `wstg-coverage.md`: coverage score
- `engagement.yaml`: metadata (target repository and commit, UTC window, status)
- Evidence in `scans/` and `manual/`; raw captures kept local

## 7. Assumptions and constraints

## 8. Sign-off

| | Name | UTC timestamp |
|---|---|---|
| Owner | | |
| Tester | | |
