# Asset Inventory — `87Actual/SYMBRK-Site`

| Asset | Path / Location | Exposure | Notes |
|---|---|---|---|
| Public static storefront & pages | `public/index.html`, `product.html`, `get.html`, `free.html`, `osym.html`, `security.html` | Public (gated by Cloudflare Zero Trust during dev) | Zero-dependency HTML5 + external JS modules (`public/js/*`) |
| Edge security headers & policies | `public/_headers`, `public/robots.txt`, `public/.well-known/security.txt` | Edge config / Public | Strict `script-src 'self'` CSP, HSTS, `X-Frame-Options: DENY`, RFC 9116 policy |
| Product screenshot assets | `public/assets/screenshots/*.png` (12 files) | Public | Static PNG captures from `Ermias`, `CodeMas`, `DirtySOCS`, `Veyepr` |
| Daily OSYM CISA KEV scout | `scripts/osym_scout.py`, `.github/workflows/osym-scout.yml`, `data/osym-seen.json` | Private (outside `public/`) | Runs on GitHub Actions cron; HTTPS-only `OpenerDirector`; pinned `actions/checkout` SHA |
| Internal runbooks & backlog | `docs/RoninRuntime.md`, `docs/BRAND_AND_ARCHITECTURE.md`, `docs/IDEAS_BACKLOG.md` | Private (outside `public/`) | Confirmed HTTP `404` outside `public/` web root |
| Edge hosting & DNS | Cloudflare Workers Static Assets (`wrangler.jsonc`), `symbrk.com`, `symbrook.io` | Edge | `assets.directory = "./public"`, observability logs & traces enabled |
