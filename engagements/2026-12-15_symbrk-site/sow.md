# Scope of Work (SOW) — `87Actual/SYMBRK-Site`

- **Engagement ID:** `PTL-2026-003`
- **Target Repository:** `87Actual/SYMBRK-Site`
- **Production URL:** `https://symbrk.com` (Cloudflare Workers Static Assets, gated behind Cloudflare Zero Trust during pre-launch)
- **Authorized Tester / Owner:** `87Actual` (personal hardware only)

## In Scope
1. Full static repository inspection (`Layer 1`): HTML, CSS, JavaScript (`public/`), Python daily KEV scout (`scripts/osym_scout.py`), GitHub Actions workflow (`.github/workflows/osym-scout.yml`), and Git commit history for leaked credentials.
2. Build artifact & supply-chain analysis (`Layer 2`): CycloneDX SBOM generation and CVE scanning of `public/`, plus SHA-256 integrity manifest generation.
3. Local runtime dynamic testing (`Layer 3`): Automated DAST (`Nuclei`, `OWASP ZAP` baseline) against a byte-identical local server (`127.0.0.1:8787`) proxied through `mitmdump` (`127.0.0.1:8081`).
4. Verification of web-root isolation (`public/` vs. non-public `docs/`, `scripts/`, `data/`) and Cloudflare edge header configuration (`public/_headers`).

## Out of Scope
- Active automated scanning (`Nuclei`, `ZAP`, `Nikto`) directed at Cloudflare's live shared edge (`symbrk.com`, `symbrook.io`) or third-party external links (`haveibeenpwned.com`, `cisa.gov`, `fonts.googleapis.com`).
- Any non-owned hosts, employer infrastructure, or government networks.
