# Asset inventory: <target>, YYYY-MM-DD

PTES phase: **Intelligence Gathering** · NIST SP 800-115: **Discovery** · WSTG v4.2: **WSTG-INFO-10**
(Map Application Architecture) and **WSTG-CONF-10** (Subdomain Takeover)

**Answer "where else is this running?" before scoping the test.** Every place the build is deployed, every
name that points at it and every service it talks to is attack surface. Anything found here is either in
scope (SOW §3) or explicitly out of scope, with the reason. Nothing is left unlisted.

How to look, for each row: check the repository's About → Website field and its Deployments panel, the
GitHub Apps and integrations installed on the repository, DNS records for every domain, hosting dashboards
(GitHub Pages, Vercel, Netlify, Cloudflare), backend dashboards (Supabase and others), and any old account
the project lived under.

| Category | Asset | Address / identifier | How it was found | Built from (repo · branch · commit) | In scope? | Notes |
|---|---|---|---|---|---|---|
| Source repository | | `owner/name` (all branches) | | — | | |
| Production deployment | | | | | | |
| Other deployments (Vercel, previews, old hosts) | | | | | | |
| Domains and DNS records | | CNAME / A / TXT | | — | | Dangling records = takeover risk |
| Links advertising the app | | About → Website, README, profile | | — | | |
| CI/CD and integrations | | GitHub Apps, Actions, Vercel GitHub app | | — | | |
| Backends and data stores | | e.g. Supabase project ref | | — | | RLS on every table? keys exposed? |
| Third-party scripts and services | | CDNs, fonts, analytics | | — | | |
| Installed client copies | | PWA / desktop installs | | | | Can they be retired? |
| Secrets and credentials | | where they live, never their values | | — | | |

## Gaps

Anything that couldn't be verified (no access, unknown owner) is listed here and carried into the SOW's
assumptions.
