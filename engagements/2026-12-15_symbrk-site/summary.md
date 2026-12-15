# Engagement: 87Actual/SYMBRK-Site — 2026-12-15 (`PTL-2026-003`)

> **TL;DR (Plain-English Executive Summary)**
> - **What was tested:** Full three-layer purple-team pass (Layer 1 SAST/secrets/SCA, Layer 2 CycloneDX SBOM/Grype, Layer 3 live DAST via `mitmproxy`, `Nuclei` [14,399 requests], and `OWASP ZAP` baseline) against `87Actual/SYMBRK-Site` (remediated & verified through commit `8f7035e43611143bfa2e9221fb52e11530e106dc5625d252d1afbd112bb6c95b`).
> - **Overall posture:** **PASS — CLOSED (`0` Critical, `0` High, `0` Medium, `0` Low open)** — `5` Medium Semgrep findings caught on Run 1 were remediated at root cause and verified `0` on Run 3; Layer 3 produced `0` ZAP failures (`58 PASS`) and `0` Medium/High/Critical Nuclei findings.
> - **Top takeaway:** Static analysis caught one mutable GitHub Action tag (`actions/checkout@v4`), two raw HTML DOM sinks (`public/js/product-page.js`), and two dynamic `urllib` calls (`scripts/osym_scout.py`). All five were closed without suppression hacks (40-char pinned SHA, pure DOM `createElement`/`textContent`, and HTTPS-only `OpenerDirector`). Additionally, web assets were isolated to `public/`, all inline `<script>` tags were extracted for strict `script-src 'self'` CSP, and Cloudflare Zero Trust (`All traffic`) was enabled during development.
> - **Blue-team detection coverage:** `5 / 5` code findings detected automatically (`100%` static coverage); all Layer 3 HTTP traffic captured in `flows/raw` via `mitmdump`; scanner blind spot (`semgrep --no-git-ignore`) closed permanently in `RoninRuntime.md`.

---

## 1. Assessment Metadata (NIST SP 800-115 / PTES)
- **Engagement ID:** `PTL-2026-003`
- **Repository:** `87Actual/SYMBRK-Site`
- **Commit (SHA-256):** `8f7035e43611143bfa2e9221fb52e11530e106dc5625d252d1afbd112bb6c95b` (`8f7035e`)
- **Window (UTC):** `2026-12-15T04:30:00Z` – `2026-12-15T05:10:00Z`
- **Frameworks:** PTES · NIST SP 800-115 · OWASP WSTG v4.2 (`wstg-coverage.md`) · CVSS v4.0 · CISA Secure by Design
- **Tools Executed:** `gitleaks`, `trufflehog`, `semgrep` (`--config auto --no-git-ignore`, 493 rules / 30 files), `bandit`, `trivy fs`, `osv-scanner`, `syft`, `grype`, `sha256sum`, `mitmdump`, `nuclei` (`14,399` requests), `OWASP ZAP` baseline (`ghcr.io/zaproxy/zaproxy:stable`, 30 URLs crawled)

## 2. Severity & Detection Coverage Rollup

| Severity (CVSS v4.0) | Found | Remediated / Closed | Local-Only / False Positive | Open | Detected by Blue |
|---|---:|---:|---:|---:|---:|
| Critical (9.0–10.0) | 0 | 0 | 0 | 0 | 0 |
| High (7.0–8.9) | 0 | 0 | 0 | 0 | 0 |
| Medium (4.0–6.9) | 5 | 5 | 0 | 0 | 5 |
| Low (0.1–3.9) | 0 | 0 | 1 *(local `/_headers`)* | 0 | 1 |
| Informational (0.0) | 1 | 1 | 28 *(local `SimpleHTTP`/ZAP)* | 0 | 29 |

## 3. Supply-Chain & Artifact Attestation (CISA / NIST SSDF)
- [x] CycloneDX SBOM generated for `public/` (`0` third-party runtime packages; zero-dependency static site)
- [x] SBOM scanned with Grype (`0` vulnerability matches across all severities)
- [x] Secrets verified clean with `gitleaks` (`0` leaks) and `trufflehog` (`0` verified secrets)
- [x] Python SAST (`bandit`) clean (`0` findings on `scripts/osym_scout.py`)
- [x] Release asset checksums generated (`SHA256SUMS.txt`)
- [x] Layer 3 HTTP traffic captured locally via `mitmdump` (`flows/raw`, kept local per runbook)

## 4. Detailed Findings & Blue-Signal Correlation

| # | Finding | Sev / CVSS v4.0 | Layer | What was observed | Blue signal? | Source of truth | Disposition / Remediation |
|---|---|---|---|---|---|---|---|
| 1 | Mutable GitHub Action tag (`actions/checkout@v4`) in `.github/workflows/osym-scout.yml:18` | Medium (5.3) | Layer 1 (CI/CD) | Workflow referenced a mutable tag vulnerable to upstream tag repointing | `semgrep` (`github-actions-mutable-action-tag`) | `scans/semgrep.json` | **Closed (`56c77fd`):** Pinned to full 40-char SHA `34e114876b0b11c390a56381ad16ebd13914f8d5 # v4.3.1`. Verified `0` on re-test. |
| 2 | Manual HTML construction in `public/js/product-page.js:69` | Medium (5.1) | Layer 1 (SAST) | Template-literal HTML assigned to `.innerHTML` flagged as XSS sink | `semgrep` (`raw-html-format`) | `scans/semgrep.json` | **Closed (`56c77fd`):** Eliminated `.innerHTML`; rewritten with safe `document.createElement` + `textContent`. Verified `0` on re-test. |
| 3 | Manual HTML construction in `public/js/product-page.js:134` | Medium (5.1) | Layer 1 (SAST) | Template-literal HTML assigned to `.innerHTML` flagged as XSS sink | `semgrep` (`raw-html-format`) | `scans/semgrep.json` | **Closed (`56c77fd`):** Eliminated `.innerHTML`; rewritten with safe `document.createElement` + `textContent`. Verified `0` on re-test. |
| 4 | Dynamic `urllib.request.urlopen()` in `scripts/osym_scout.py:29` | Medium (5.0) | Layer 1 (SAST) | Standard `urllib` permits `file://` schemes by default | `semgrep` (`dynamic-urllib-use-detected`) | `scans/semgrep.json` | **Closed (`56c77fd` → `c52c9ef`):** Replaced with `OpenerDirector` containing only `HTTPSHandler(context=ssl.create_default_context())` + strict `https://` check. Verified `0`. |
| 5 | Dynamic `urllib.request.urlopen()` in `scripts/osym_scout.py:61` | Medium (5.0) | Layer 1 (SAST) | Webhook URL passed to `urllib` | `semgrep` (`dynamic-urllib-use-detected`) | `scans/semgrep.json` | **Closed (`56c77fd` → `c52c9ef`):** Routed through HTTPS-only `OpenerDirector`. Verified `0`. |
| 6 | Semgrep skipped untracked / `.gitignore`d files by default | Info (0.0) | Process / CI | Run 1 scanned 29 git-tracked files, omitting untracked/ignored files | Manual review | Run 1 console | **Closed (`c1a0711`):** Enforced `--no-git-ignore` in `RoninRuntime.md` (coverage increased to 30 targets). |

### Layer 3 DAST Triage Notes (`Nuclei` & `OWASP ZAP`)
- **Nuclei (`14,399` requests · `0` Critical/High/Medium):** `19` informational matches (`security.txt` & `robots.txt` verified present; local `SimpleHTTP` header warnings mitigated in production by `public/_headers`) + `1` local-only Low (`GET /_headers` served by Python `http.server`; Cloudflare Workers Static Assets strips `_headers` at deploy time). Added `X-Permitted-Cross-Domain-Policies: none` to `public/_headers` in `8f7035e`.
- **OWASP ZAP (`58 PASS` · `0 FAIL` · `10 WARN`):** `6` local `SimpleHTTP` missing-header warnings (enforced by Cloudflare `public/_headers`), `2` informational static-site notices (`10049`, `10109`), and `2` verified false positives (`10031` static `?p=` allowlist lookup; `10202` native HTML5 `<form method="dialog">` making zero HTTP requests).

## 5. Remediation Verification & Gaps Closed
- **Re-test proof:** `semgrep --config auto --no-git-ignore` (493 rules, 30 targets) returned **`0` findings** with zero `nosemgrep` suppressions; `gitleaks: 0`, `trufflehog: 0`, `bandit: 0`, `trivy: 0`, `osv-scanner: 0`, `grype: 0`.
- **Non-public isolation verified:** `/docs/RoninRuntime.md`, `/docs/IDEAS_BACKLOG.md`, and `/scripts/osym_scout.py` all confirmed HTTP `404` outside `public/`.
- **Runbook gap closed:** Documented `--userns=keep-id` for rootless Podman OWASP ZAP on Fedora Aurora so report artifacts write cleanly without `AccessDeniedException`.
