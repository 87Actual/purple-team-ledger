# Instructions for running an engagement in this repository

This repository is a ledger of security engagements against my own builds. Follow `RUNBOOK.md` for the method.
These rules apply to every engagement, whoever runs it, including an AI assistant.

## Name and timestamp every engagement

1. **Name the target repository.** Record it as `owner/name`, exactly as on GitHub (e.g. `87Actual/ForgeHQ`),
   together with the **full 40-character commit SHA** of the build that was attacked
   (`git rev-parse HEAD` in the target repository).
2. **Folder name:** `engagements/YYYY-MM-DD_<repo-name-in-lowercase>`, using the UTC date the engagement
   started. A second engagement on the same target that day adds `-2`, `-3`, and so on.
3. **Timestamp in UTC, ISO 8601, ending in `Z`:** `date -u +%Y-%m-%dT%H:%M:%SZ`. Never local time, never a
   time without a zone. Record:
   - `started_utc`: when the first tool or attack ran;
   - `ended_utc`: when `summary.md` was finished;
   - each scanner's start and end in `scans/timeline.txt`.
4. **Fill in `engagement.yaml`** from `templates/engagement.yaml`, and start `summary.md` from
   `templates/summary.md`. The summary header repeats the repository, the commit and the window.
5. **Check before committing:** `python3 scripts/validate_engagements.py`. CI runs the same check on every
   push and fails if a rule is broken.

## Pre-engagement: nothing runs until these exist

For every engagement started on or after 2026-12-13 (CI enforces this):

1. **`asset-inventory.md`** from `templates/asset-inventory.md`. Find every place the build runs and every
   name, link, integration and backend that points at it. Check the repo's About → Website field and
   Deployments panel, installed GitHub Apps, DNS records, hosting and backend dashboards, and any previous
   account. Every asset is either in scope or explicitly out of scope with a reason.
2. **`sow.md`** from `templates/SOW.md`: objective, scope, approach, UTC schedule, deliverables, sign-off.
3. **`roe.md`** from `templates/RoE.md`: authorized addresses, prohibited actions, test window, data
   handling, emergency stop.
4. **`wstg-coverage.md`** from `templates/wstg-v4.2-coverage.md`, filled in as testing proceeds.

## Frameworks and scoring

- Structure the engagement and the report by **PTES**; cross-reference **NIST SP 800-115** phases.
- Score coverage against **OWASP WSTG v4.2** (98 rows: `Pass`, `Fail`, `N/A` with a reason, `Not tested`).
  Use the development-version supplement only for tests v4.2 lacks, and cite its commit.
- Give every finding a **CVSS v4.0** score and vector next to High/Medium/Low/Info.
- Decide **PCI DSS** applicability in `engagement.yaml`; if it applies, meet Requirement 11.4 as summarised in
  `RUNBOOK.md`.
- Check the report against the **CREST report checklist** in `RUNBOOK.md`.
- Never invent a framework ID: look it up in `frameworks/`.

## Before attacking

- **Confirm a way to take the target offline** (unpublish, rollback branch, visibility) and record it in the
  summary under "Containment and baseline".
- **Test the shipped build before changing it.** Record the baseline first; fixes come after, each re-tested
  with the attack that found it.
- **Own targets only.** Prefer a local copy proven byte-for-byte identical to production. Never point active
  scanners at a hosting provider's shared infrastructure.

## Evidence

- Commit `summary.md`, `engagement.yaml`, `scans/`, the attack harness in `manual/`, and custom rules.
- **Never commit raw evidence:** `flows/` (traffic captures), `eve.json` and other IDS logs, or `.pcap`
  files. `.gitignore` and CI both enforce this.
- Scan the ledger itself for secrets before pushing: `gitleaks dir .`

## Disclosure

- Findings in live software stay private until fixed and re-tested. Set `visibility: private-until-fixed`
  and `status: open`, and change them only after the re-test.
- Never write identifying details about my employer, workplace systems or access into this repository.
