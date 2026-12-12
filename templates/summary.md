# Engagement: <target> — YYYY-MM-DD

- Target repository: OWNER/REPO (exactly as on GitHub)
- Target commit: <short SHA> (<full 40-character SHA>), committed YYYY-MM-DDTHH:MM:SSZ
- Live URL:
- Engagement window (UTC): YYYY-MM-DDTHH:MM:SSZ → YYYY-MM-DDTHH:MM:SSZ
- Metadata: engagement.yaml
- Scope (network the agent could reach):
- Tools run:

## Containment and baseline

- How the target can be taken offline (checked before attacking):
- Baseline: the shipped build was tested before any change.

## Findings

| # | Finding | Sev | Layer | What was done | Blue signal? | Source of truth | Gap / Action |
|---|---------|-----|-------|---------------|--------------|-----------------|--------------|
| 1 | e.g. IDOR on /api/users/{id} | High | runtime | changed id in URL, read another user | NONE | flows/raw #142 | add object-level authz; write Suricata/app rule |
| 2 | Hardcoded API key | High | repo | n/a (static) | gitleaks | scans/gitleaks.json | rotate key, move to env, add pre-commit hook |

## Detection coverage

- Found: N
- Detected by blue: M
- Gaps (exploited, no signal): N - M   <- the work: close these

## Gaps closed since last run
- (carry the open gaps forward until each one has a detection)
