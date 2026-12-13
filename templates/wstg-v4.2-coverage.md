# WSTG v4.2 coverage

Scored against the **OWASP Web Security Testing Guide v4.2** (latest released version; test list in
`frameworks/wstg-v4.2-checklist.json`, copied from the official repository at tag `v4.2`).

Status: `Pass` · `Fail` · `N/A` (with the reason) · `Not tested` (in scope but not performed: a coverage gap).
`Finding` links to the summary's findings table. Supplementary tests from the development version
(`frameworks/wstg-dev-d380dde-checklist.json`) go in the last table, for areas v4.2 doesn't cover.

| Test ID | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
| **WSTG-INFO** | **Information Gathering** | | | |
| WSTG-INFO-01 | Conduct Search Engine Discovery Reconnaissance for Information Leakage | Not tested | | |
| WSTG-INFO-02 | Fingerprint Web Server | Not tested | | |
| WSTG-INFO-03 | Review Webserver Metafiles for Information Leakage | Not tested | | |
| WSTG-INFO-04 | Enumerate Applications on Webserver | Not tested | | |
| WSTG-INFO-05 | Review Webpage Content for Information Leakage | Not tested | | |
| WSTG-INFO-06 | Identify Application Entry Points | Not tested | | |
| WSTG-INFO-07 | Map Execution Paths Through Application | Not tested | | |
| WSTG-INFO-08 | Fingerprint Web Application Framework | Not tested | | |
| WSTG-INFO-09 | Fingerprint Web Application | Not tested | | |
| WSTG-INFO-10 | Map Application Architecture | Not tested | | |
| **WSTG-CONF** | **Configuration and Deployment Management Testing** | | | |
| WSTG-CONF-01 | Test Network Infrastructure Configuration | Not tested | | |
| WSTG-CONF-02 | Test Application Platform Configuration | Not tested | | |
| WSTG-CONF-03 | Test File Extensions Handling for Sensitive Information | Not tested | | |
| WSTG-CONF-04 | Review Old Backup and Unreferenced Files for Sensitive Information | Not tested | | |
| WSTG-CONF-05 | Enumerate Infrastructure and Application Admin Interfaces | Not tested | | |
| WSTG-CONF-06 | Test HTTP Methods | Not tested | | |
| WSTG-CONF-07 | Test HTTP Strict Transport Security | Not tested | | |
| WSTG-CONF-08 | Test RIA Cross Domain Policy | Not tested | | |
| WSTG-CONF-09 | Test File Permission | Not tested | | |
| WSTG-CONF-10 | Test for Subdomain Takeover | Not tested | | |
| WSTG-CONF-11 | Test Cloud Storage | Not tested | | |
| **WSTG-IDNT** | **Identity Management Testing** | | | |
| WSTG-IDNT-01 | Test Role Definitions | Not tested | | |
| WSTG-IDNT-02 | Test User Registration Process | Not tested | | |
| WSTG-IDNT-03 | Test Account Provisioning Process | Not tested | | |
| WSTG-IDNT-04 | Testing for Account Enumeration and Guessable User Account | Not tested | | |
| WSTG-IDNT-05 | Testing for Weak or Unenforced Username Policy | Not tested | | |
| **WSTG-ATHN** | **Authentication Testing** | | | |
| WSTG-ATHN-01 | Testing for Credentials Transported over an Encrypted Channel | Not tested | | |
| WSTG-ATHN-02 | Testing for Default Credentials | Not tested | | |
| WSTG-ATHN-03 | Testing for Weak Lock Out Mechanism | Not tested | | |
| WSTG-ATHN-04 | Testing for Bypassing Authentication Schema | Not tested | | |
| WSTG-ATHN-05 | Testing for Vulnerable Remember Password | Not tested | | |
| WSTG-ATHN-06 | Testing for Browser Cache Weaknesses | Not tested | | |
| WSTG-ATHN-07 | Testing for Weak Password Policy | Not tested | | |
| WSTG-ATHN-08 | Testing for Weak Security Question Answer | Not tested | | |
| WSTG-ATHN-09 | Testing for Weak Password Change or Reset Functionalities | Not tested | | |
| WSTG-ATHN-10 | Testing for Weaker Authentication in Alternative Channel | Not tested | | |
| **WSTG-ATHZ** | **Authorization Testing** | | | |
| WSTG-ATHZ-01 | Testing Directory Traversal File Include | Not tested | | |
| WSTG-ATHZ-02 | Testing for Bypassing Authorization Schema | Not tested | | |
| WSTG-ATHZ-03 | Testing for Privilege Escalation | Not tested | | |
| WSTG-ATHZ-04 | Testing for Insecure Direct Object References | Not tested | | |
| **WSTG-SESS** | **Session Management Testing** | | | |
| WSTG-SESS-01 | Testing for Session Management Schema | Not tested | | |
| WSTG-SESS-02 | Testing for Cookies Attributes | Not tested | | |
| WSTG-SESS-03 | Testing for Session Fixation | Not tested | | |
| WSTG-SESS-04 | Testing for Exposed Session Variables | Not tested | | |
| WSTG-SESS-05 | Testing for Cross Site Request Forgery | Not tested | | |
| WSTG-SESS-06 | Testing for Logout Functionality | Not tested | | |
| WSTG-SESS-07 | Testing Session Timeout | Not tested | | |
| WSTG-SESS-08 | Testing for Session Puzzling | Not tested | | |
| WSTG-SESS-09 | Testing for Session Hijacking | Not tested | | |
| **WSTG-INPV** | **Input Validation Testing** | | | |
| WSTG-INPV-01 | Testing for Reflected Cross Site Scripting | Not tested | | |
| WSTG-INPV-02 | Testing for Stored Cross Site Scripting | Not tested | | |
| WSTG-INPV-03 | Testing for HTTP Verb Tampering | Not tested | | |
| WSTG-INPV-04 | Testing for HTTP Parameter Pollution | Not tested | | |
| WSTG-INPV-05 | Testing for SQL Injection | Not tested | | |
| WSTG-INPV-06 | Testing for LDAP Injection | Not tested | | |
| WSTG-INPV-07 | Testing for XML Injection | Not tested | | |
| WSTG-INPV-08 | Testing for SSI Injection | Not tested | | |
| WSTG-INPV-09 | Testing for XPath Injection | Not tested | | |
| WSTG-INPV-10 | Testing for IMAP SMTP Injection | Not tested | | |
| WSTG-INPV-11 | Testing for Code Injection | Not tested | | |
| WSTG-INPV-12 | Testing for Command Injection | Not tested | | |
| WSTG-INPV-13 | Testing for Buffer Overflow | Not tested | | |
| WSTG-INPV-13 | Testing for Format String Injection | Not tested | | |
| WSTG-INPV-14 | Testing for Incubated Vulnerability | Not tested | | |
| WSTG-INPV-15 | Testing for HTTP Splitting Smuggling | Not tested | | |
| WSTG-INPV-16 | Testing for HTTP Incoming Requests | Not tested | | |
| WSTG-INPV-17 | Testing for Host Header Injection | Not tested | | |
| WSTG-INPV-18 | Testing for Server-side Template Injection | Not tested | | |
| WSTG-INPV-19 | Testing for Server-Side Request Forgery | Not tested | | |
| **WSTG-ERRH** | **Testing for Error Handling** | | | |
| WSTG-ERRH-01 | Testing for Improper Error Handling | Not tested | | |
| WSTG-ERRH-02 | Testing for Stack Traces | Not tested | | |
| **WSTG-CRYP** | **Testing for Weak Cryptography** | | | |
| WSTG-CRYP-01 | Testing for Weak Transport Layer Security | Not tested | | |
| WSTG-CRYP-02 | Testing for Padding Oracle | Not tested | | |
| WSTG-CRYP-03 | Testing for Sensitive Information Sent via Unencrypted Channels | Not tested | | |
| WSTG-CRYP-04 | Testing for Weak Encryption | Not tested | | |
| **WSTG-BUSL** | **Business Logic Testing** | | | |
| WSTG-BUSL-01 | Test Business Logic Data Validation | Not tested | | |
| WSTG-BUSL-02 | Test Ability to Forge Requests | Not tested | | |
| WSTG-BUSL-03 | Test Integrity Checks | Not tested | | |
| WSTG-BUSL-04 | Test for Process Timing | Not tested | | |
| WSTG-BUSL-05 | Test Number of Times a Function Can Be Used Limits | Not tested | | |
| WSTG-BUSL-06 | Testing for the Circumvention of Work Flows | Not tested | | |
| WSTG-BUSL-07 | Test Defenses Against Application Misuse | Not tested | | |
| WSTG-BUSL-08 | Test Upload of Unexpected File Types | Not tested | | |
| WSTG-BUSL-09 | Test Upload of Malicious Files | Not tested | | |
| **WSTG-CLNT** | **Client-side Testing** | | | |
| WSTG-CLNT-01 | Testing for DOM-Based Cross Site Scripting | Not tested | | |
| WSTG-CLNT-02 | Testing for JavaScript Execution | Not tested | | |
| WSTG-CLNT-03 | Testing for HTML Injection | Not tested | | |
| WSTG-CLNT-04 | Testing for Client-side URL Redirect | Not tested | | |
| WSTG-CLNT-05 | Testing for CSS Injection | Not tested | | |
| WSTG-CLNT-06 | Testing for Client-side Resource Manipulation | Not tested | | |
| WSTG-CLNT-07 | Testing Cross Origin Resource Sharing | Not tested | | |
| WSTG-CLNT-08 | Testing for Cross Site Flashing | Not tested | | |
| WSTG-CLNT-09 | Testing for Clickjacking | Not tested | | |
| WSTG-CLNT-10 | Testing WebSockets | Not tested | | |
| WSTG-CLNT-11 | Testing Web Messaging | Not tested | | |
| WSTG-CLNT-12 | Testing Browser Storage | Not tested | | |
| WSTG-CLNT-13 | Testing for Cross Site Script Inclusion | Not tested | | |
| **WSTG-APIT** | **API Testing** | | | |
| WSTG-APIT-01 | Testing GraphQL | Not tested | | |

## Supplementary (WSTG development version, commit d380dde)

| Test ID (dev) | Test | Status | Finding | Evidence / notes |
|---|---|---|---|---|
