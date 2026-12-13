#!/usr/bin/env python3
"""One-off: score the two ForgeHQ engagements (2026-12-12) against WSTG v4.2 after the fact.

Each row is set from what those engagements actually did, cited to their reports. Anything not done stays
"Not tested". ForgeHQ is a static, client-side app with no server code, accounts, sessions or API, which is
why many rows are N/A, each with that reason.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NO_SERVER = "N/A", "", "Static site: no server-side processing to inject into"
NO_AUTH = "N/A", "", "ForgeHQ has no accounts, login or sessions (generated apps' auth lives in Supabase, out of scope)"
PROVIDER = "N/A", "", "Provider infrastructure (GitHub Pages): out of scope under the rules of engagement"

# (status, finding, evidence) for the baseline run, 2026-12-12_forgehq
BASELINE = {
    "WSTG-INFO-02": ("Pass", "", "Nuclei tech-detect: served by GitHub Pages; nothing sensitive disclosed"),
    "WSTG-INFO-03": ("Pass", "", "ZAP requested robots.txt and sitemap.xml: none exist"),
    "WSTG-INFO-04": ("Pass", "9", "Enumerated paths on lab.symbrook.io: only the lab homepage and ForgeHQ share the origin"),
    "WSTG-INFO-05": ("Pass", "", "ZAP 10027 flagged one developer comment: harmless (false positive)"),
    "WSTG-INFO-06": ("Pass", "", "Entry points mapped: every form field, saved state in localStorage, generated files"),
    "WSTG-INFO-07": ("Pass", "", "All 15 screens and output tabs walked by the attack harness"),
    "WSTG-INFO-08": ("Pass", "", "No framework: plain HTML, CSS and JavaScript"),
    "WSTG-INFO-09": ("Pass", "", "Single static application; no third-party components"),
    "WSTG-INFO-10": ("Not tested", "", "Partial: the architecture map missed the Vercel deployment linked from the repo's About field (scoping gap found after closure)"),
    "WSTG-CONF-01": PROVIDER,
    "WSTG-CONF-02": PROVIDER,
    "WSTG-CONF-04": ("Pass", "", "Nuclei and canary probes for /.env, /.git/config and backups: all 404"),
    "WSTG-CONF-05": ("Pass", "", "Nuclei admin-panel templates: no admin interfaces exist"),
    "WSTG-CONF-06": ("Pass", "", "Static host: non-GET methods returned 405 during the Nuclei run"),
    "WSTG-CONF-07": ("Fail", "11", "No Strict-Transport-Security header; GitHub Pages controls headers"),
    "WSTG-CONF-08": ("N/A", "", "No Flash or Silverlight cross-domain policy files exist or are used"),
    "WSTG-CONF-09": PROVIDER,
    "WSTG-CONF-10": ("Not tested", "", "Custom domain added after this engagement; dangling-record check due next run"),
    "WSTG-CONF-11": ("Fail", "2", "Generated storage policy let logged-out users list a private bucket (passport-scan.pdf)"),
    "WSTG-INPV-01": ("N/A", "", "No server reflects input"),
    "WSTG-INPV-02": ("Pass", "", "Script payloads stored in every field and rendered on 15 screens: none executed"),
    "WSTG-INPV-05": ("Fail", "3, 4", "Generated SQL: column-type and RLS-note text executed as SQL (created pwned_by_* tables)"),
    "WSTG-ERRH-01": ("Fail", "6", "A single 404 replaced the offline copy; the installed app then opened to an error page"),
    "WSTG-ERRH-02": NO_SERVER,
    "WSTG-CRYP-01": PROVIDER,
    "WSTG-CRYP-02": NO_SERVER,
    "WSTG-CRYP-03": ("Pass", "", "No third-party requests after font bundling; nothing sent over other channels"),
    "WSTG-CRYP-04": ("N/A", "", "ForgeHQ performs no encryption"),
    "WSTG-ATHZ-01": ("Pass", "", "Nuclei path-traversal templates (Suricata alerted on them): no file outside the site was returned"),
    "WSTG-ATHZ-03": ("Pass", "", "A signed-in user could not reassign their row to another user (generated RLS refused the update)"),
    "WSTG-BUSL-01": ("Fail", "1", "'Never allow public read access' generated a public-read policy on every table"),
    "WSTG-ATHZ-02": ("Fail", "1", "Generated RLS let a logged-out user read every user's rows"),
    "WSTG-ATHZ-04": ("Fail", "2", "Generated storage policy exposed another user's files by bucket alone"),
    "WSTG-CLNT-01": ("Pass", "", "DOM payloads in every field: nothing executed; rendering goes through esc()"),
    "WSTG-CLNT-02": ("Fail", "5", "Generated app ran attacker JavaScript from a button name"),
    "WSTG-CLNT-03": ("Pass", "", "HTML payloads rendered as text on every screen"),
    "WSTG-CLNT-07": ("Pass", "", "Production sends Access-Control-Allow-Origin: * on public static files only; no credentials or data"),
    "WSTG-CLNT-09": ("Fail", "8", "ForgeHQ could be framed by any site (no anti-framing control)"),
    "WSTG-CLNT-12": ("Fail", "9", "All Pages sites shared one origin, so any page there could read ForgeHQ's saved answers"),
}
# Categories that don't apply to a static app without accounts or an API.
for prefix, reason in (("WSTG-IDNT", NO_AUTH), ("WSTG-ATHN", NO_AUTH), ("WSTG-SESS", NO_AUTH),
                       ("WSTG-APIT", ("N/A", "", "ForgeHQ exposes no API"))):
    BASELINE.setdefault(prefix, reason)
for test_id in ("WSTG-INPV-03", "WSTG-INPV-04", "WSTG-INPV-06", "WSTG-INPV-07", "WSTG-INPV-08",
                "WSTG-INPV-09", "WSTG-INPV-10", "WSTG-INPV-11", "WSTG-INPV-12", "WSTG-INPV-13",
                "WSTG-INPV-14", "WSTG-INPV-15", "WSTG-INPV-16", "WSTG-INPV-17", "WSTG-INPV-18",
                "WSTG-INPV-19"):
    BASELINE.setdefault(test_id, NO_SERVER)
for test_id in ("WSTG-BUSL-02", "WSTG-BUSL-03", "WSTG-BUSL-04", "WSTG-BUSL-05", "WSTG-BUSL-06",
                "WSTG-BUSL-07", "WSTG-BUSL-08", "WSTG-BUSL-09"):
    BASELINE.setdefault(test_id, ("N/A", "", "No server-side workflow, requests to forge or uploads to process"))
for test_id in ("WSTG-CLNT-08", "WSTG-CLNT-10"):
    BASELINE.setdefault(test_id, ("N/A", "", "No Flash content and no WebSockets"))

SUPPLEMENT_BASELINE = [
    ("WSTG-CONF-10 (dev)", "Content Security Policy", "Fail", "7", "No CSP: injected inline script and handler both ran"),
    ("WSTG-CLNT-18 (dev)", "Service Workers", "Fail", "6, 12", "Worker cached error pages; no way to retire installed copies"),
]

# What changed in the re-test, 2026-12-12_forgehq-2 (fixed and verified on production).
RETEST = {
    "WSTG-CONF-11": ("Pass", "2", "Re-test: logged-out users list 0 files; cross-user read and upload denied"),
    "WSTG-INPV-05": ("Pass", "3, 4", "Re-test: hostile type and notes produce inert SQL; no injected tables"),
    "WSTG-ERRH-01": ("Pass", "6", "Re-test: after a 404 the app still opens offline"),
    "WSTG-BUSL-01": ("Pass", "1", "Re-test: 'never allow public read' produces no public policy"),
    "WSTG-ATHZ-02": ("Pass", "1", "Re-test: logged-out read returns 0 rows; explicit opt-in still works"),
    "WSTG-ATHZ-04": ("Pass", "2", "Re-test: users reach only their own folder"),
    "WSTG-CLNT-02": ("Pass", "5", "Re-test: hostile button name is an inert string; clicking runs nothing"),
    "WSTG-CLNT-09": ("Pass", "8", "Re-test and production: framed by a foreign page, ForgeHQ refuses to run"),
    "WSTG-CLNT-12": ("Pass", "9", "Moved to its own origin, forge.symbrook.io; old address 301-redirects"),
}
SUPPLEMENT_RETEST = [
    ("WSTG-CONF-10 (dev)", "Content Security Policy", "Pass", "7", "Strict CSP: injected script and handler both blocked on production"),
    ("WSTG-CLNT-18 (dev)", "Service Workers", "Pass", "6, 12", "Worker caches only successful pages; retirement worker removes installed copies"),
]


def lookup(table, test_id):
    if test_id in table:
        return table[test_id]
    return table.get(test_id[:9], ("Not tested", "", ""))


def build(folder, overrides, supplement, title):
    data = json.loads((ROOT / "frameworks" / "wstg-v4.2-checklist.json").read_text())
    rows = [f"# WSTG v4.2 coverage: {title}", "",
            "Scored after the fact against the **OWASP Web Security Testing Guide v4.2**, from what this engagement",
            "actually did (see `summary.md`). Status: `Pass` · `Fail` · `N/A` (with the reason) · `Not tested`.",
            "`Not tested` rows that were in scope are coverage gaps.", "",
            "| Test ID | Test | Status | Finding | Evidence / notes |", "|---|---|---|---|---|"]
    for category, c in data["categories"].items():
        rows.append(f"| **{c['id']}** | **{category}** | | | |")
        for t in c["tests"]:
            status, finding, note = lookup(overrides, t["id"]) if t["id"] in overrides else lookup(BASELINE, t["id"])
            rows.append(f"| {t['id']} | {t['name']} | {status} | {finding} | {note} |")
    rows += ["", "## Supplementary (WSTG development version, commit d380dde)", "",
             "v4.2 has no test for these; IDs are from `frameworks/wstg-dev-d380dde-checklist.json`.", "",
             "| Test ID (dev) | Test | Status | Finding | Evidence / notes |", "|---|---|---|---|---|"]
    rows += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in supplement]
    (ROOT / "engagements" / folder / "wstg-coverage.md").write_text("\n".join(rows) + "\n")


build("2026-12-12_forgehq", {}, SUPPLEMENT_BASELINE, "ForgeHQ baseline, 2026-12-12")
build("2026-12-12_forgehq-2", RETEST, SUPPLEMENT_RETEST, "ForgeHQ re-test, 2026-12-12")
print("written")
