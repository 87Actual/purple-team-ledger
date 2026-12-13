# WSTG v4.2 coverage: ForgeHQ baseline, 2026-12-12

Scored after the fact against the **OWASP Web Security Testing Guide v4.2**, from what this engagement
actually did (see `summary.md`). Status: `Pass` · `Fail` · `N/A` (with the reason) · `Not tested`.
`Not tested` rows that were in scope are coverage gaps.

| Test ID | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
| **WSTG-INFO** | **Information Gathering** | | | |
| WSTG-INFO-01 | Conduct Search Engine Discovery Reconnaissance for Information Leakage | Not tested |  |  |
| WSTG-INFO-02 | Fingerprint Web Server | Pass |  | Nuclei tech-detect: served by GitHub Pages; nothing sensitive disclosed |
| WSTG-INFO-03 | Review Webserver Metafiles for Information Leakage | Pass |  | ZAP requested robots.txt and sitemap.xml: none exist |
| WSTG-INFO-04 | Enumerate Applications on Webserver | Pass | 9 | Enumerated paths on lab.symbrook.io: only the lab homepage and ForgeHQ share the origin |
| WSTG-INFO-05 | Review Webpage Content for Information Leakage | Pass |  | ZAP 10027 flagged one developer comment: harmless (false positive) |
| WSTG-INFO-06 | Identify Application Entry Points | Pass |  | Entry points mapped: every form field, saved state in localStorage, generated files |
| WSTG-INFO-07 | Map Execution Paths Through Application | Pass |  | All 15 screens and output tabs walked by the attack harness |
| WSTG-INFO-08 | Fingerprint Web Application Framework | Pass |  | No framework: plain HTML, CSS and JavaScript |
| WSTG-INFO-09 | Fingerprint Web Application | Pass |  | Single static application; no third-party components |
| WSTG-INFO-10 | Map Application Architecture | Not tested |  | Partial: the architecture map missed the Vercel deployment linked from the repo's About field (scoping gap found after closure) |
| **WSTG-CONF** | **Configuration and Deployment Management Testing** | | | |
| WSTG-CONF-01 | Test Network Infrastructure Configuration | N/A |  | Provider infrastructure (GitHub Pages): out of scope under the rules of engagement |
| WSTG-CONF-02 | Test Application Platform Configuration | N/A |  | Provider infrastructure (GitHub Pages): out of scope under the rules of engagement |
| WSTG-CONF-03 | Test File Extensions Handling for Sensitive Information | Not tested |  |  |
| WSTG-CONF-04 | Review Old Backup and Unreferenced Files for Sensitive Information | Pass |  | Nuclei and canary probes for /.env, /.git/config and backups: all 404 |
| WSTG-CONF-05 | Enumerate Infrastructure and Application Admin Interfaces | Pass |  | Nuclei admin-panel templates: no admin interfaces exist |
| WSTG-CONF-06 | Test HTTP Methods | Pass |  | Static host: non-GET methods returned 405 during the Nuclei run |
| WSTG-CONF-07 | Test HTTP Strict Transport Security | Fail | 11 | No Strict-Transport-Security header; GitHub Pages controls headers |
| WSTG-CONF-08 | Test RIA Cross Domain Policy | N/A |  | No Flash or Silverlight cross-domain policy files exist or are used |
| WSTG-CONF-09 | Test File Permission | N/A |  | Provider infrastructure (GitHub Pages): out of scope under the rules of engagement |
| WSTG-CONF-10 | Test for Subdomain Takeover | Not tested |  | Custom domain added after this engagement; dangling-record check due next run |
| WSTG-CONF-11 | Test Cloud Storage | Fail | 2 | Generated storage policy let logged-out users list a private bucket (passport-scan.pdf) |
| **WSTG-IDNT** | **Identity Management Testing** | | | |
| WSTG-IDNT-01 | Test Role Definitions | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-IDNT-02 | Test User Registration Process | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-IDNT-03 | Test Account Provisioning Process | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-IDNT-04 | Testing for Account Enumeration and Guessable User Account | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-IDNT-05 | Testing for Weak or Unenforced Username Policy | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| **WSTG-ATHN** | **Authentication Testing** | | | |
| WSTG-ATHN-01 | Testing for Credentials Transported over an Encrypted Channel | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-02 | Testing for Default Credentials | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-03 | Testing for Weak Lock Out Mechanism | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-04 | Testing for Bypassing Authentication Schema | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-05 | Testing for Vulnerable Remember Password | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-06 | Testing for Browser Cache Weaknesses | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-07 | Testing for Weak Password Policy | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-08 | Testing for Weak Security Question Answer | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-09 | Testing for Weak Password Change or Reset Functionalities | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-ATHN-10 | Testing for Weaker Authentication in Alternative Channel | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| **WSTG-ATHZ** | **Authorization Testing** | | | |
| WSTG-ATHZ-01 | Testing Directory Traversal File Include | Pass |  | Nuclei path-traversal templates (Suricata alerted on them): no file outside the site was returned |
| WSTG-ATHZ-02 | Testing for Bypassing Authorization Schema | Fail | 1 | Generated RLS let a logged-out user read every user's rows |
| WSTG-ATHZ-03 | Testing for Privilege Escalation | Pass |  | A signed-in user could not reassign their row to another user (generated RLS refused the update) |
| WSTG-ATHZ-04 | Testing for Insecure Direct Object References | Fail | 2 | Generated storage policy exposed another user's files by bucket alone |
| **WSTG-SESS** | **Session Management Testing** | | | |
| WSTG-SESS-01 | Testing for Session Management Schema | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-02 | Testing for Cookies Attributes | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-03 | Testing for Session Fixation | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-04 | Testing for Exposed Session Variables | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-05 | Testing for Cross Site Request Forgery | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-06 | Testing for Logout Functionality | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-07 | Testing Session Timeout | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-08 | Testing for Session Puzzling | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| WSTG-SESS-09 | Testing for Session Hijacking | N/A |  | ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope) |
| **WSTG-INPV** | **Input Validation Testing** | | | |
| WSTG-INPV-01 | Testing for Reflected Cross Site Scripting | N/A |  | No server reflects input |
| WSTG-INPV-02 | Testing for Stored Cross Site Scripting | Pass |  | Script payloads stored in every field and rendered on 15 screens: none executed |
| WSTG-INPV-03 | Testing for HTTP Verb Tampering | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-04 | Testing for HTTP Parameter Pollution | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-05 | Testing for SQL Injection | Fail | 3, 4 | Generated SQL: column-type and RLS-note text executed as SQL (created pwned_by_* tables) |
| WSTG-INPV-06 | Testing for LDAP Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-07 | Testing for XML Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-08 | Testing for SSI Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-09 | Testing for XPath Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-10 | Testing for IMAP SMTP Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-11 | Testing for Code Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-12 | Testing for Command Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-13 | Testing for Buffer Overflow | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-13 | Testing for Format String Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-14 | Testing for Incubated Vulnerability | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-15 | Testing for HTTP Splitting Smuggling | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-16 | Testing for HTTP Incoming Requests | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-17 | Testing for Host Header Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-18 | Testing for Server-side Template Injection | N/A |  | Static site: no server-side processing to inject into |
| WSTG-INPV-19 | Testing for Server-Side Request Forgery | N/A |  | Static site: no server-side processing to inject into |
| **WSTG-ERRH** | **Testing for Error Handling** | | | |
| WSTG-ERRH-01 | Testing for Improper Error Handling | Fail | 6 | A single 404 replaced the offline copy; the installed app then opened to an error page |
| WSTG-ERRH-02 | Testing for Stack Traces | N/A |  | Static site: no server-side processing to inject into |
| **WSTG-CRYP** | **Testing for Weak Cryptography** | | | |
| WSTG-CRYP-01 | Testing for Weak Transport Layer Security | N/A |  | Provider infrastructure (GitHub Pages): out of scope under the rules of engagement |
| WSTG-CRYP-02 | Testing for Padding Oracle | N/A |  | Static site: no server-side processing to inject into |
| WSTG-CRYP-03 | Testing for Sensitive Information Sent via Unencrypted Channels | Pass |  | No third-party requests after font bundling; nothing sent over other channels |
| WSTG-CRYP-04 | Testing for Weak Encryption | N/A |  | ForgeHQ performs no encryption |
| **WSTG-BUSL** | **Business Logic Testing** | | | |
| WSTG-BUSL-01 | Test Business Logic Data Validation | Fail | 1 | 'Never allow public read access' generated a public-read policy on every table |
| WSTG-BUSL-02 | Test Ability to Forge Requests | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-03 | Test Integrity Checks | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-04 | Test for Process Timing | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-05 | Test Number of Times a Function Can Be Used Limits | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-06 | Testing for the Circumvention of Work Flows | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-07 | Test Defenses Against Application Misuse | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-08 | Test Upload of Unexpected File Types | N/A |  | No server-side workflow, requests to forge or uploads to process |
| WSTG-BUSL-09 | Test Upload of Malicious Files | N/A |  | No server-side workflow, requests to forge or uploads to process |
| **WSTG-CLNT** | **Client-side Testing** | | | |
| WSTG-CLNT-01 | Testing for DOM-Based Cross Site Scripting | Pass |  | DOM payloads in every field: nothing executed; rendering goes through esc() |
| WSTG-CLNT-02 | Testing for JavaScript Execution | Fail | 5 | Generated app ran attacker JavaScript from a button name |
| WSTG-CLNT-03 | Testing for HTML Injection | Pass |  | HTML payloads rendered as text on every screen |
| WSTG-CLNT-04 | Testing for Client-side URL Redirect | Not tested |  |  |
| WSTG-CLNT-05 | Testing for CSS Injection | Not tested |  |  |
| WSTG-CLNT-06 | Testing for Client-side Resource Manipulation | Not tested |  |  |
| WSTG-CLNT-07 | Testing Cross Origin Resource Sharing | Pass |  | Production sends Access-Control-Allow-Origin: * on public static files only; no credentials or data |
| WSTG-CLNT-08 | Testing for Cross Site Flashing | N/A |  | No Flash content and no WebSockets |
| WSTG-CLNT-09 | Testing for Clickjacking | Fail | 8 | ForgeHQ could be framed by any site (no anti-framing control) |
| WSTG-CLNT-10 | Testing WebSockets | N/A |  | No Flash content and no WebSockets |
| WSTG-CLNT-11 | Testing Web Messaging | Not tested |  |  |
| WSTG-CLNT-12 | Testing Browser Storage | Fail | 9 | All Pages sites shared one origin, so any page there could read ForgeHQ's saved answers |
| WSTG-CLNT-13 | Testing for Cross Site Script Inclusion | Not tested |  |  |
| **WSTG-APIT** | **API Testing** | | | |
| WSTG-APIT-01 | Testing GraphQL | N/A |  | ForgeHQ exposes no API |

## Supplementary (WSTG development version, commit d380dde)

v4.2 has no test for these; IDs are from `frameworks/wstg-dev-d380dde-checklist.json`.

| Test ID (dev) | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
| WSTG-CONF-10 (dev) | Content Security Policy | Fail | 7 | No CSP: injected inline script and handler both ran |
| WSTG-CLNT-18 (dev) | Service Workers | Fail | 6, 12 | Worker cached error pages; no way to retire installed copies |
