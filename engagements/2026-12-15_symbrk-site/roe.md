# Rules of Engagement (RoE) — `87Actual/SYMBRK-Site`

- **Authorization:** Self-owned repository and domain (`87Actual/SYMBRK-Site` / `symbrk.com`).
- **Environment Isolation:** Executed exclusively on personal Fedora Aurora workstation (`~/Documents/RoninRuntime`). Strictly isolated from work, employer, or DoD environments.
- **Network Fencing:** All Layer 3 dynamic traffic bound strictly to loopback (`127.0.0.1:8081` → `127.0.0.1:8787`). Zero external active scanning.
- **Observability:** Full Layer 3 HTTP request/response traffic logged locally via `mitmdump` (`flows/raw`); raw captures remain local and are never committed to Git.
- **Remediation & Re-test:** All real static findings remediated at root cause without scanner suppression comments (`nosemgrep`) and re-verified to `0` prior to closing the engagement.
