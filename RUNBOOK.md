# Purple-Team Engagement Runbook

A repeatable process for testing my own builds and repos: attack it, watch
the defense, and keep dated proof of what blue caught and what it missed.

The proof is never the raw logs — it's the correlation. For every finding
the attack turns up, this runbook records whether a defensive signal saw it.
A finding that was exploited with no blue signal is a detection gap to close;
that gap-closing is the blue-team story.

---

## Frameworks

Every engagement is structured by **PTES**, cross-referenced to **NIST SP 800-115**, scored for coverage
against **OWASP WSTG v4.2**, rated per finding with **CVSS v4.0**, and checked against **PCI DSS 11.4** when it
applies and the **CREST report checklist** below.

| PTES phase | NIST SP 800-115 phase | In this runbook | Output |
|---|---|---|---|
| 1. Pre-engagement Interactions | Planning | Phase 0: SOW, RoE, containment | `sow.md`, `roe.md` |
| 2. Intelligence Gathering | Discovery | Phase 0: asset inventory; Layer 1 recon | `asset-inventory.md` |
| 3. Threat Modeling | Planning | Report §4 | `summary.md` |
| 4. Vulnerability Analysis | Discovery | Layers 1–3 (scanners) | `scans/` |
| 5. Exploitation | Attack | Layer 3 manual attacks | `manual/` |
| 6. Post Exploitation | Attack | Impact of each successful finding | `summary.md` §6 |
| 7. Reporting | Reporting | Executive summary + technical report, scoring | `summary.md`, `wstg-coverage.md` |

What each framework is for, so they aren't confused: PTES and NIST SP 800-115 are **methods** (phases and
techniques). WSTG is a **test catalogue**, so it scores *coverage*. CVSS scores *severity*. CREST is an
accreditation body whose guidance sets what a professional report must contain; it has no scoring system.
PCI DSS is a payment-card standard and only governs targets that handle card data.

---

## Phase 0 — Pre-engagement (before anything runs)

Nothing is scanned or attacked until all four are done and recorded in the engagement folder. Templates are
in `templates/`.

1. **Asset inventory** (`asset-inventory.md`): answer "where else is this running?" List every deployment
   (GitHub Pages, Vercel, previews, old hosts), every domain and DNS record pointing at it, every link
   advertising it (the repo's About → Website, the README, the profile), every integration that deploys it,
   every backend and data store it uses, and every installed client copy. *Lesson from ForgeHQ: the repo's
   About link pointed to a Vercel copy that the first engagement never inventoried or tested.*
2. **Statement of Work** (`sow.md`): objective, exact scope and exclusions, approach, schedule in UTC,
   deliverables, and sign-off. Every in-scope asset must be in the inventory.
3. **Rules of Engagement** (`roe.md`): authorized addresses, prohibited actions, the testing window,
   data handling, and the emergency stop.
4. **Containment and baseline**: verify, before attacking, that each in-scope asset can be taken offline,
   rolled back, and (for installable apps) retired from users' devices. Then test the shipped build before
   changing anything, so every fix can be re-tested against the baseline.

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
  sow.md                 Statement of Work (Phase 0)
  roe.md                 Rules of Engagement (Phase 0)
  asset-inventory.md     every deployment, domain, link, integration and backend (Phase 0)
  wstg-coverage.md       OWASP WSTG v4.2 coverage score
  engagement.yaml        target repo, commit, UTC start and end, status, frameworks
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

## summary.md — the report

Start from `templates/summary.md`. It follows PTES reporting: **Part 1, an executive summary** (background,
overall posture, risk profile, key findings, roadmap) for someone who won't read further, and **Part 2, the
technical report** (scope, containment, information gathering, threat model, findings, post-exploitation,
detection coverage, framework scoring, re-test plan). Each section names its PTES and NIST SP 800-115 phase.

Every finding row carries its severity, **CVSS v4.0** score and vector, the **WSTG v4.2** test it falls
under, the layer, what was done, **whether blue saw it**, the source of truth, and the fix.

**How to read it:** the `Blue signal?` column is the whole point. A row that
says NONE is a blind spot. Your blue-team proof is the trend across dated
runs — gaps found, then gaps closed, each with the detection you added.

A logic flaw like IDOR usually won't trip a default Suricata signature. That's
not a broken setup — it's a genuine finding (signatures don't catch business
logic). Log it as a gap and write the custom rule.

---

## Scoring

**WSTG v4.2 coverage** (`wstg-coverage.md`, from `templates/wstg-v4.2-coverage.md`). Mark every one of the
98 rows `Pass`, `Fail`, `N/A` (with the reason) or `Not tested`. `Not tested` means in scope but not
performed, so it counts as a coverage gap, not as a pass. v4.2 is the latest released version; where it
lacks a test the target needs (e.g. Content Security Policy, service workers), record the test from the
development version in the supplementary table (`frameworks/wstg-dev-d380dde-checklist.json`). Note: v4.2
uses `WSTG-INPV-13` for two different tests; score both rows.
`python3 scripts/validate_engagements.py` prints each engagement's counts.

**Severity: CVSS v4.0** base score and vector per finding (FIRST's calculator), alongside the plain-language
High/Medium/Low/Info. Where the two disagree, explain why in the finding.

**PCI DSS 11.4 applicability gate.** Does the target store, process or transmit cardholder data, or can it
affect the security of an environment that does? If **no**, record "not applicable" in `engagement.yaml` and
the report. If **yes**, the engagement must follow Requirement 11.4: an industry-accepted method (PTES and
NIST SP 800-115 qualify), coverage of the whole cardholder-data environment perimeter and critical systems,
testing from inside and outside the network, application-layer and network-layer tests, segmentation
checks, correction and re-testing of exploitable findings, and retaining results. *Check the exact
sub-requirements against the current official PCI DSS text before relying on this summary.*

**CREST report checklist.** A report is complete when it has:
- [ ] an executive summary readable without the technical detail
- [ ] scope, exclusions and the test window, matching the SOW and RoE
- [ ] the methodology and frameworks used, and the tools with versions
- [ ] each finding with a severity rating and rationale, evidence, affected asset, and reproduction steps
- [ ] remediation advice per finding, in priority order
- [ ] limitations: what wasn't tested and why
- [ ] a re-test record showing each fix verified
- [ ] tester sign-off and the dates

*This list reflects what CREST's published guidance expects of professional reports; check it against
CREST's current documents before claiming formal alignment.*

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
