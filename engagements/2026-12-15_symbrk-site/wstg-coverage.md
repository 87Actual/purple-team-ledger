# WSTG v4.2 coverage

Scored against the **OWASP Web Security Testing Guide v4.2** (latest released version; test list in
`frameworks/wstg-v4.2-checklist.json`, copied from the official repository at tag `v4.2`).

Status: `Pass` · `Fail` · `N/A` (with the reason) · `Not tested` (in scope but not performed: a coverage gap).
`Finding` links to the summary's findings table. Supplementary tests from the development version
(`frameworks/wstg-dev-d380dde-checklist.json`) go in the last table, for areas v4.2 doesn't cover.

| Test ID | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
| **WSTG-INFO** | **Information Gathering** | | | |
| WSTG-INFO-01 | Conduct Search Engine Discovery Reconnaissance for Information Leakage | N/A | | Brand-new site gated behind Cloudflare Zero Trust; not indexed |
| WSTG-INFO-02 | Fingerprint Web Server | Pass | | Nuclei `tech-detect` & ZAP tested local server; prod served by Cloudflare edge |
| WSTG-INFO-03 | Review Webserver Metafiles for Information Leakage | Pass | | Verified `robots.txt` and `/.well-known/security.txt` clean via Nuclei & ZAP |
| WSTG-INFO-04 | Enumerate Applications on Webserver | Pass | | ZAP crawled all 30 URLs; `docs/` and `scripts/` confirmed HTTP 404 outside `public/` |
| WSTG-INFO-05 | Review Webpage Content for Information Leakage | Pass | | gitleaks (0), trufflehog (0), ZAP comment/PII/private-IP checks all PASS |
| WSTG-INFO-06 | Identify Application Entry Points | Pass | | Single client query param `?p=` strictly allowlisted in `SYMBRK_UI.getSelectedProduct()` |
| WSTG-INFO-07 | Map Execution Paths Through Application | Pass | | Pure static pages + 6 external JS modules; zero server endpoints |
| WSTG-INFO-08 | Fingerprint Web Application Framework | Pass | | Zero JS/CSS frameworks; Syft confirmed 0 bundled packages |
| WSTG-INFO-09 | Fingerprint Web Application | Pass | | Verified pure static HTML/CSS/JS asset surface |
| WSTG-INFO-10 | Map Application Architecture | Pass | | Documented in `asset-inventory.md` & `wrangler.jsonc` (`./public` static assets) |
| **WSTG-CONF** | **Configuration and Deployment Management Testing** | | | |
| WSTG-CONF-01 | Test Network Infrastructure Configuration | Not tested | | Live Cloudflare edge check pending public launch (gated behind Zero Trust) |
| WSTG-CONF-02 | Test Application Platform Configuration | Pass | #1 | Pinned `actions/checkout` SHA (`56c77fd`); isolated `public/` in `wrangler.jsonc` |
| WSTG-CONF-03 | Test File Extensions Handling for Sensitive Information | Pass | | Non-public `.md`/`.py`/`.json` outside `public/` confirmed HTTP 404 |
| WSTG-CONF-04 | Review Old Backup and Unreferenced Files for Sensitive Information | Pass | | Nuclei (14,399 probes) found zero backup/archive leaks; `specimen.html` gitignored |
| WSTG-CONF-05 | Enumerate Infrastructure and Application Admin Interfaces | N/A | | Static storefront has no admin interface |
| WSTG-CONF-06 | Test HTTP Methods | Pass | | Static read-only GET/HEAD surface; ZAP passive & Nuclei method probes clean |
| WSTG-CONF-07 | Test HTTP Strict Transport Security | Pass | | Enforced in `public/_headers` (`max-age=31536000; includeSubDomains`) + Cloudflare Always Use HTTPS |
| WSTG-CONF-08 | Test RIA Cross Domain Policy | Pass | | `X-Permitted-Cross-Domain-Policies: none` added to `public/_headers` (`8f7035e`) |
| WSTG-CONF-09 | Test File Permission | Pass | | Strict `public/` directory isolation; zero writable web directories |
| WSTG-CONF-10 | Test for Subdomain Takeover | Not tested | | Live DNS/edge verification pending `symbrook.io` NS activation |
| WSTG-CONF-11 | Test Cloud Storage | N/A | | R2 `downloads.symbrook.io` bucket not yet provisioned |
| **WSTG-IDNT** | **Identity Management Testing** | | | |
| WSTG-IDNT-01 | Test Role Definitions | N/A | | Static site with no user accounts or roles |
| WSTG-IDNT-02 | Test User Registration Process | N/A | | No user registration |
| WSTG-IDNT-03 | Test Account Provisioning Process | N/A | | No account provisioning |
| WSTG-IDNT-04 | Testing for Account Enumeration and Guessable User Account | N/A | | No user accounts |
| WSTG-IDNT-05 | Testing for Weak or Unenforced Username Policy | N/A | | No user accounts |
| **WSTG-ATHN** | **Authentication Testing** | | | |
| WSTG-ATHN-01 | Testing for Credentials Transported over an Encrypted Channel | N/A | | No application login form (dev gate handled by Cloudflare Zero Trust over HTTPS) |
| WSTG-ATHN-02 | Testing for Default Credentials | N/A | | No application authentication |
| WSTG-ATHN-03 | Testing for Weak Lock Out Mechanism | N/A | | No application authentication |
| WSTG-ATHN-04 | Testing for Bypassing Authentication Schema | N/A | | No application authentication |
| WSTG-ATHN-05 | Testing for Vulnerable Remember Password | N/A | | No application authentication |
| WSTG-ATHN-06 | Testing for Browser Cache Weaknesses | Pass | | No sensitive authenticated content; public static pages only |
| WSTG-ATHN-07 | Testing for Weak Password Policy | N/A | | No application authentication |
| WSTG-ATHN-08 | Testing for Weak Security Question Answer | N/A | | No application authentication |
| WSTG-ATHN-09 | Testing for Weak Password Change or Reset Functionalities | N/A | | No application authentication |
| WSTG-ATHN-10 | Testing for Weaker Authentication in Alternative Channel | N/A | | No application authentication |
| **WSTG-ATHZ** | **Authorization Testing** | | | |
| WSTG-ATHZ-01 | Testing Directory Traversal File Include | Pass | | Nuclei traversal templates + `public/` web-root isolation confirmed clean |
| WSTG-ATHZ-02 | Testing for Bypassing Authorization Schema | N/A | | No server-side authorization layer |
| WSTG-ATHZ-03 | Testing for Privilege Escalation | N/A | | No user roles or server privileges |
| WSTG-ATHZ-04 | Testing for Insecure Direct Object References | N/A | | No server-side user objects |
| **WSTG-SESS** | **Session Management Testing** | | | |
| WSTG-SESS-01 | Testing for Session Management Schema | N/A | | Stateless static site; zero cookies set (ZAP cookie checks all PASS) |
| WSTG-SESS-02 | Testing for Cookies Attributes | Pass | | Verified zero cookies set by application (ZAP 10010, 10011, 10054 PASS) |
| WSTG-SESS-03 | Testing for Session Fixation | N/A | | No sessions |
| WSTG-SESS-04 | Testing for Exposed Session Variables | N/A | | No sessions |
| WSTG-SESS-05 | Testing for Cross Site Request Forgery | N/A | | Stateless static site; `<form method="dialog">` submits zero HTTP requests |
| WSTG-SESS-06 | Testing for Logout Functionality | N/A | | No sessions |
| WSTG-SESS-07 | Testing Session Timeout | N/A | | No sessions |
| WSTG-SESS-08 | Testing for Session Puzzling | N/A | | No sessions |
| WSTG-SESS-09 | Testing for Session Hijacking | N/A | | No sessions |
| **WSTG-INPV** | **Input Validation Testing** | | | |
| WSTG-INPV-01 | Testing for Reflected Cross Site Scripting | Pass | | `?p=` allowlist lookup + strict `script-src 'self'` CSP; ZAP 10043 PASS |
| WSTG-INPV-02 | Testing for Stored Cross Site Scripting | N/A | | No user-submitted stored data or database |
| WSTG-INPV-03 | Testing for HTTP Verb Tampering | Pass | | Static read-only asset host; Nuclei probes clean |
| WSTG-INPV-04 | Testing for HTTP Parameter Pollution | Pass | | Only `URLSearchParams.get("p")` read and matched against fixed allowlist |
| WSTG-INPV-05 | Testing for SQL Injection | N/A | | No SQL database |
| WSTG-INPV-06 | Testing for LDAP Injection | N/A | | No LDAP directory |
| WSTG-INPV-07 | Testing for XML Injection | N/A | | No XML parser |
| WSTG-INPV-08 | Testing for SSI Injection | N/A | | No server-side includes |
| WSTG-INPV-09 | Testing for XPath Injection | N/A | | No XPath engine |
| WSTG-INPV-10 | Testing for IMAP SMTP Injection | N/A | | No server-side mail submission |
| WSTG-INPV-11 | Testing for Code Injection | Pass | | Semgrep (0) & Bandit (0) verified zero `eval`/dynamic code execution |
| WSTG-INPV-12 | Testing for Command Injection | Pass | | Zero shell execution in web layer; Bandit (0) on `scripts/osym_scout.py` |
| WSTG-INPV-13 | Testing for Buffer Overflow | N/A | | Memory-safe static HTML/JS/Python repo |
| WSTG-INPV-13 | Testing for Format String Injection | N/A | | No C/C++ format-string sinks |
| WSTG-INPV-14 | Testing for Incubated Vulnerability | N/A | | No user-uploaded/stored content |
| WSTG-INPV-15 | Testing for HTTP Splitting Smuggling | N/A | | Managed Cloudflare edge HTTP/2+3 parser; no custom proxy backend |
| WSTG-INPV-16 | Testing for HTTP Incoming Requests | Pass | | Read-only static assets; Nuclei HTTP probes clean |
| WSTG-INPV-17 | Testing for Host Header Injection | Pass | | Static relative links; no server-side Host header reflection |
| WSTG-INPV-18 | Testing for Server-side Template Injection | N/A | | No server-side template engine |
| WSTG-INPV-19 | Testing for Server-Side Request Forgery | Pass | #4, #5 | Hardened `scripts/osym_scout.py` to HTTPS-only `OpenerDirector` (`c52c9ef`); no web SSRF surface |
| **WSTG-ERRH** | **Testing for Error Handling** | | | |
| WSTG-ERRH-01 | Testing for Improper Error Handling | Pass | | ZAP 10023 & 90022 PASS; non-existent paths return clean 404 |
| WSTG-ERRH-02 | Testing for Stack Traces | Pass | | Zero stack traces exposed (ZAP PASS) |
| **WSTG-CRYP** | **Testing for Weak Cryptography** | | | |
| WSTG-CRYP-01 | Testing for Weak Transport Layer Security | Not tested | | Live SSL Labs check on `symbrk.com` pending public opening (TLS 1.2+/1.3 configured) |
| WSTG-CRYP-02 | Testing for Padding Oracle | N/A | | No custom server-side symmetric encryption |
| WSTG-CRYP-03 | Testing for Sensitive Information Sent via Unencrypted Channels | Pass | | Zero forms/credentials; `upgrade-insecure-requests` & HSTS enforced in `public/_headers` |
| WSTG-CRYP-04 | Testing for Weak Encryption | Pass | | SHA-256 checksums, SHA-256 Git objects, verified TLS roots in `osym_scout.py` |
| **WSTG-BUSL** | **Business Logic Testing** | | | |
| WSTG-BUSL-01 | Test Business Logic Data Validation | N/A | | Static storefront; future checkout handled by external Merchant of Record |
| WSTG-BUSL-02 | Test Ability to Forge Requests | N/A | | No state-changing server endpoints |
| WSTG-BUSL-03 | Test Integrity Checks | Pass | | SHA-256 release manifests & signing fingerprint published on `get.html` & `security.html` |
| WSTG-BUSL-04 | Test for Process Timing | N/A | | No transactional server workflows |
| WSTG-BUSL-05 | Test Number of Times a Function Can Be Used Limits | N/A | | No rate-limited transactional endpoints |
| WSTG-BUSL-06 | Testing for the Circumvention of Work Flows | N/A | | No multi-step server workflows |
| WSTG-BUSL-07 | Test Defenses Against Application Misuse | N/A | | Static read-only brochure/catalog site |
| WSTG-BUSL-08 | Test Upload of Unexpected File Types | N/A | | No file upload feature |
| WSTG-BUSL-09 | Test Upload of Malicious Files | N/A | | No file upload feature |
| **WSTG-CLNT** | **Client-side Testing** | | | |
| WSTG-CLNT-01 | Testing for DOM-Based Cross Site Scripting | Pass | #2, #3 | Removed `.innerHTML` in `product-page.js` (`56c77fd`); `script-src 'self'` CSP enforced; Semgrep 0 |
| WSTG-CLNT-02 | Testing for JavaScript Execution | Pass | | All inline `<script>` tags eliminated; ZAP 10110 (Dangerous JS) PASS |
| WSTG-CLNT-03 | Testing for HTML Injection | Pass | #2, #3 | Pure DOM `textContent` / `escapeHtml` across client renderers; Semgrep 0 |
| WSTG-CLNT-04 | Testing for Client-side URL Redirect | Pass | | Zero open redirects (ZAP 10028 PASS); static allowlisted checkout URLs only |
| WSTG-CLNT-05 | Testing for CSS Injection | Pass | | No user input written into stylesheets or CSS rules |
| WSTG-CLNT-06 | Testing for Client-side Resource Manipulation | Pass | | `img-src 'self' data:` and `script-src 'self'` restrict external resource loading |
| WSTG-CLNT-07 | Testing Cross Origin Resource Sharing | Pass | | `Cross-Origin-Opener-Policy: same-origin` & `Cross-Origin-Resource-Policy: same-origin` in `_headers`; ZAP 10098 PASS |
| WSTG-CLNT-08 | Testing for Cross Site Flashing | N/A | | No Flash/legacy plugins (`object-src 'none'` in CSP) |
| WSTG-CLNT-09 | Testing for Clickjacking | Pass | | `X-Frame-Options: DENY` and `frame-ancestors 'none'` enforced in `public/_headers` |
| WSTG-CLNT-10 | Testing WebSockets | N/A | | No WebSockets used |
| WSTG-CLNT-11 | Testing Web Messaging | N/A | | No `postMessage` handlers |
| WSTG-CLNT-12 | Testing Browser Storage | Pass | | Zero `localStorage`/`sessionStorage`/cookies written by site |
| WSTG-CLNT-13 | Testing for Cross Site Script Inclusion | Pass | | Zero sensitive/authenticated JS endpoints (`Cross-Origin-Resource-Policy: same-origin`) |
| **WSTG-APIT** | **API Testing** | | | |
| WSTG-APIT-01 | Testing GraphQL | N/A | | No GraphQL API |

## Supplementary (WSTG development version, commit d380dde)

| Test ID (dev) | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
