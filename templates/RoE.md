# Rules of Engagement: <target>, YYYY-MM-DD

PTES phase: **Pre-engagement Interactions** · NIST SP 800-115: **Planning**

The RoE says *how* testing may be done. Anything not explicitly allowed here is not allowed.

## 1. Authorized targets (exact addresses only)

| Asset (from `asset-inventory.md`) | Address / identifier | Allowed activity |
|---|---|---|
| | | passive / active scanning / exploitation |

The tester may attack **only** these. Copies proven byte-for-byte identical to production are preferred over
production itself.

## 2. Prohibited

- Denial of service, load testing, or anything meant to degrade availability
- Active scanning of shared provider infrastructure (GitHub Pages, Vercel, Supabase platform, CDNs)
- Social engineering, phishing, physical testing
- Accessing, copying or changing real users' data. Use synthetic accounts and records only
- Testing from, or touching, employer or government systems or networks
- Persistence, lateral movement beyond the fenced test network, or disabling security controls in production

## 3. Testing window (UTC)

Start: `YYYY-MM-DDTHH:MM:SSZ` · End: `YYYY-MM-DDTHH:MM:SSZ`. Outside the window, nothing runs.

## 4. Containment and emergency stop

Confirmed **before** testing starts:

| Control | How | Verified (UTC) |
|---|---|---|
| Stop all testing | Kill scanners and containers; close the test network | |
| Take the target offline | e.g. unpublish the site, pause the deployment | |
| Roll back | e.g. the archive branch or previous deployment | |
| Retire installed copies | e.g. a retirement service worker | |
| Revoke credentials | where keys are rotated if exposed | |

Stop immediately if: real user data is exposed, production degrades, an out-of-scope system responds, or a
critical issue in live software is found. Critical findings move straight to the disclosure path in §7.

## 5. Data handling

- Raw traffic captures and IDS logs stay local and out of git.
- Secrets found during testing are recorded by location only, never by value, and rotated.
- AI assistants: state which model backend receives target details, and keep sensitive engagements local.

## 6. Tooling and network fence

List every tool and where it runs. Agents and scanners run in an isolated network that can reach only the
authorized targets.

## 7. Communication and disclosure

- Findings in live software stay private until fixed, re-tested and verified in production.
- Users who may be affected by a fixed issue get a notice telling them how to check their own exposure.

## 8. Sign-off

| | Name | UTC timestamp |
|---|---|---|
| Owner | | |
| Tester | | |
