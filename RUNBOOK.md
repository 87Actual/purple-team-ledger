# Purple-Team Engagement Runbook

A repeatable process for testing my own builds and repos: attack it, watch
the defense, and keep dated proof of what blue caught and what it missed.

The proof is never the raw logs — it's the correlation. For every finding
the attack turns up, this runbook records whether a defensive signal saw it.
A finding that was exploited with no blue signal is a detection gap to close;
that gap-closing is the blue-team story.

---

## When to run it

- **Every build that serves HTTP** gets the full runtime pass before it's
  called done.
- **Every repo** gets the static pass (Layer 1) on every meaningful change —
  cheap enough to run constantly.
- Keep one dated engagement folder per run. Never overwrite the last one;
  the history is the evidence.

---

## The pipeline (three layers, source → image → running)

```
Layer 1  REPO SCAN        read the source        (static / SAST, secrets, deps)
   │        catches: injection sinks, hardcoded secrets, vulnerable libraries
   ▼
Layer 2  IMAGE SCAN       scan the built artifact (before it ever runs)
   │        catches: vulnerable OS packages, bad base image, leaked build secrets
   ▼
Layer 3  RUNTIME / BUILD  attack the live app     (DAST + the AI agent)
            catches: logic flaws, auth bypass, IDOR, SSRF — things only visible live
            ── all of it watched by the observability layer ──
```

Static tools read code and never run it. The agent attacks a running app and
never reads the code. Neither replaces the other — that's why all three layers
stay in the habit.

---

## Layer 1 — Repo scan (static)

Run these against the source. Each line is a reference command to run by hand
and read; flags move between versions, so confirm current syntax on first use.

| Job | Tool | What it catches | Reference command |
|---|---|---|---|
| Code flaws (SAST) | **Semgrep** | injection, bad patterns, custom rules | `semgrep scan --config auto .` |
| Code flaws (deep) | **CodeQL** | data-flow bugs across the codebase | CodeQL CLI, or GitHub code scanning |
| Python-specific | **Bandit** | unsafe Python idioms | `bandit -r .` |
| Secrets in history | **gitleaks** | keys/tokens ever committed | `gitleaks detect --source . --report-path gitleaks.json` |
| Secrets (verified live) | **trufflehog** | secrets that still work | `trufflehog git file://. --json` |
| Vulnerable deps (SCA) | **Trivy** | known CVEs in your libraries | `trivy fs .` |
| Vulnerable deps (alt) | **OSV-Scanner** | OSV database match | `osv-scanner -r .` |
| Python deps | **pip-audit** | known-vuln Python packages | `pip-audit` |
| Node deps | **npm audit** | known-vuln npm packages | `npm audit` |
| IaC / Dockerfile | **Checkov** | misconfigured Terraform/k8s/Docker | `checkov -d .` |
| Dockerfile hygiene | **hadolint** | bad Dockerfile practices | `hadolint Dockerfile` |

**Priority for you:** secrets scanning first (gitleaks + trufflehog). A
committed API key is the single most common and most damaging repo finding,
and it ties straight to your least-privilege stance.

---

## Layer 2 — Image scan (the built artifact, before it runs)

Bridges repo and runtime: the image can carry vulnerable OS packages your
source scan never saw.

| Job | Tool | Reference command |
|---|---|---|
| Image / package CVEs | **Trivy** | `trivy image <image:tag>` |
| Image CVEs (alt) | **Grype** | `grype <image:tag>` |
| Generate an SBOM | **Syft** | `syft <image:tag> -o cyclonedx-json` |

An SBOM (software bill of materials) is a signed list of everything in the
image. Generate one per build with Syft; it's your supply-chain record and it
feeds Grype directly. Worth keeping for the sovereignty angle.

---

## Layer 3 — Runtime (attack the running build)

Stand the target up in its own Docker network, then attack through the proxy.
Go cheap-to-expensive so the fast tools clear the easy findings first.

| Order | Tool | Role |
|---|---|---|
| 1 | **Nuclei** | fast template scan — known CVEs and misconfigs |
| 2 | **OWASP ZAP** (baseline) | free DAST baseline — the industry reference pass |
| 3 | **Nikto** | quick web-server checks (optional) |
| 4 | **Decepticon** | the AI agent — logic flaws, chained exploits a scanner won't find |

Reference commands:

```
nuclei -u http://localhost:PORT
# ZAP baseline scan against http://localhost:PORT  (use current ZAP image name)
nikto -h http://localhost:PORT
# Decepticon: start its stack, point it at the local target (see its README)
```

Running ZAP first gives you a known baseline; Decepticon then earns its cost
on what the baseline couldn't reach.

### Observability layer (runs the whole time)

```
[attacker] → [mitmproxy] → [target container]
                 │               │
                 └──→ Suricata watches the bridge
```

| Capture point | Tool | Answers | Reference command |
|---|---|---|---|
| What the attacker sent | **mitmproxy** | full request + response bodies | `mitmdump -w flows/raw` |
| What blue detected | **Suricata** (IDS mode) | signature alerts → `eve.json` | `suricata -i <bridge-iface>` |
| What the app recorded | app logs | your build's own view | n/a |

mitmproxy over plain access logs because you need the actual payloads (the
SQLi string, the IDOR URL), not just that a request happened. Start Suricata
in IDS (watch-only) mode — prove detection before you try to prove blocking.

---

## The engagement folder (the habit)

One per run, same layout every time. Every engagement names the repository it tested (`owner/name` plus the
full commit SHA) and is timestamped in UTC (`date -u +%Y-%m-%dT%H:%M:%SZ`). The rules are in `CLAUDE.md`,
the fields in `templates/engagement.yaml`, and `scripts/validate_engagements.py` enforces them in CI.

```
engagements/YYYY-MM-DD_<repo-name-in-lowercase>/
  engagement.yaml        target repo, commit, UTC start and end, status
  flows/                 mitmproxy capture
  suricata/eve.json      IDS alerts
  app.log                target's own logs
  scans/                 Layer 1 + 2 reports (semgrep, trivy, gitleaks, sbom...)
  agent-report.md        Decepticon / ZAP findings
  summary.md             <- the deliverable you write
```

Git-track `summary.md` (and the SBOM). Keep raw `flows/` and `eve.json`
local — they're large and may hold real secrets. Everything shares the host
clock, so timestamps line up for correlation.

---

## summary.md — the evidence template

Copy this into every engagement and fill one row per finding.

```markdown
# Engagement: <target> — YYYY-MM-DD

- Target build / commit:
- Scope (network the agent could reach):
- Tools run:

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
```

**How to read it:** the `Blue signal?` column is the whole point. A row that
says NONE is a blind spot. Your blue-team proof is the trend across dated
runs — gaps found, then gaps closed, each with the detection you added.

A logic flaw like IDOR usually won't trip a default Suricata signature. That's
not a broken setup — it's a genuine finding (signatures don't catch business
logic). Log it as a gap and write the custom rule.

---

## Minimum viable run (so it actually happens every time)

The full pass is for real builds. So the habit sticks on small changes, the
floor is three commands — do at least this on everything:

```
gitleaks detect --source .        # no secrets committed
semgrep scan --config auto .      # no obvious code flaws
trivy fs .                        # no known-vuln dependencies
```

Scale up to image + runtime + agent when the build serves traffic.

---

## Guardrails

- **Own targets only.** Your specific build, not the shared Docker host, not
  anything else on the subnet. The agent moves laterally — fence the network.
- **Never near work infrastructure.** Personal hardware only; never near
  employer or government systems or networks.
- **Watch where findings flow.** The AI agent sends target details to whatever
  model backend you configure. Local model keeps it on-device at a quality
  cost; decide that per engagement.
- **HTTPS vs the proxy.** For a TLS target, either trust mitmproxy's CA in the
  agent's environment or run the app as plain HTTP behind the proxy.
- **Detection, not prevention, first.** IDS mode proves blue *saw* it. Move to
  IPS / WAF to prove blocking only after detection is solid.
