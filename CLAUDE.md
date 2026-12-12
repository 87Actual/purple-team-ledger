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
