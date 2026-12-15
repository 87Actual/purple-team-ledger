#!/usr/bin/env python3
"""Check that every engagement is timestamped and names the repository it tested.

Rules (also written in CLAUDE.md and RUNBOOK.md):
  - folder name: engagements/YYYY-MM-DD_<repo-name-in-lowercase>[-N]
  - engagement.yaml present, with target.repository (owner/name), target.commit (full SHA),
    started_utc and ended_utc (UTC, ISO 8601, ending in Z), started <= ended
  - the folder's date equals the date of started_utc; its name part equals the repo name
  - summary.md present, naming the same repository and commit

Run: python3 scripts/validate_engagements.py   (exits 1 and lists every problem if any rule fails)
"""
import datetime as dt
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = re.compile(r"^(\d{4}-\d{2}-\d{2})_([a-z0-9._-]+?)(?:-\d+)?$")
REPO = re.compile(r"^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$")
SHA = re.compile(r"^[0-9a-f]{40}([0-9a-f]{24})?$")
UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
STATUSES = {"open", "fixed", "retested", "closed"}
# Engagements started on or after this date must carry the pre-engagement documents and WSTG scoring.
PRE_ENGAGEMENT_REQUIRED_FROM = dt.datetime(2026, 12, 13)
PRE_ENGAGEMENT_FILES = ("sow.md", "roe.md", "asset-inventory.md", "wstg-coverage.md")
WSTG_STATUSES = {"Pass", "Fail", "N/A", "Not tested"}
WSTG_ROW = re.compile(r"^\|\s*(WSTG-[A-Z]{4}-\d{2})\s*\|[^|]*\|\s*([^|]*?)\s*\|")


def wstg_rows():
    """Every test row in the official WSTG v4.2 list (98 rows; WSTG-INPV-13 appears twice)."""
    import json
    data = json.loads((ROOT / "frameworks" / "wstg-v4.2-checklist.json").read_text())
    return [t["id"] for c in data["categories"].values() for t in c["tests"]]


def score_wstg(path: pathlib.Path, name: str):
    """Return (problems, counts) for a wstg-coverage.md file: valid statuses and all 98 rows present."""
    problems, counts = [], {s: 0 for s in WSTG_STATUSES}
    text = path.read_text().split("## Supplementary")[0]
    found = []
    for line in text.splitlines():
        m = WSTG_ROW.match(line)
        if not m:
            continue
        test_id, status = m.groups()
        found.append(test_id)
        if status not in WSTG_STATUSES:
            problems.append(f"{name}: {test_id} has status {status!r}; use one of {sorted(WSTG_STATUSES)}")
        else:
            counts[status] += 1
    expected = wstg_rows()
    if sorted(found) != sorted(expected):
        problems.append(f"{name}: wstg-coverage.md has {len(found)} WSTG v4.2 rows, expected {len(expected)}")
    return problems, counts


class TextLoader(yaml.SafeLoader):
    """Read timestamps as plain text, so malformed times are reported instead of crashing the loader."""


TextLoader.yaml_implicit_resolvers = {
    key: [(tag, rx) for tag, rx in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def parse_utc(value):
    """Return a datetime for a strict UTC ISO 8601 string, or None if it isn't one."""
    text = str(value) if value is not None else ""
    if not UTC.match(text):
        return None
    try:
        return dt.datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:  # e.g. hour 25
        return None


def check(folder: pathlib.Path) -> list[str]:
    problems = []
    name = folder.name
    match = FOLDER.match(name)
    if not match:
        return [f"{name}: folder must be named YYYY-MM-DD_<repo-name-in-lowercase>"]
    folder_date, folder_repo = match.groups()

    meta_path = folder / "engagement.yaml"
    if not meta_path.exists():
        return [f"{name}: missing engagement.yaml (copy templates/engagement.yaml)"]
    try:
        meta = yaml.load(meta_path.read_text(), Loader=TextLoader) or {}
    except yaml.YAMLError as error:
        return [f"{name}: engagement.yaml is not valid YAML ({error.__class__.__name__})"]
    target = meta.get("target") or {}

    repository = str(target.get("repository") or "")
    if not REPO.match(repository):
        problems.append(f"{name}: target.repository must be owner/name, got {repository!r}")
    elif repository.split("/")[1].lower() != folder_repo:
        problems.append(f"{name}: folder names {folder_repo!r} but target.repository is {repository!r}")

    commit = str(target.get("commit") or "")
    if not SHA.match(commit):
        problems.append(f"{name}: target.commit must be the full 40-char SHA-1 or 64-char SHA-256")

    times = {}
    for key in ("started_utc", "ended_utc"):
        moment = parse_utc(meta.get(key))
        if moment is None:
            problems.append(f"{name}: {key} must be a real UTC time like 2026-12-12T22:52:46Z")
        else:
            times[key] = moment
    if len(times) == 2:
        if times["started_utc"] > times["ended_utc"]:
            problems.append(f"{name}: started_utc is after ended_utc")
        if times["started_utc"].strftime("%Y-%m-%d") != folder_date:
            problems.append(f"{name}: folder date {folder_date} does not match started_utc")

    started = times.get("started_utc")
    if started and started >= PRE_ENGAGEMENT_REQUIRED_FROM:
        for required in PRE_ENGAGEMENT_FILES:
            if not (folder / required).exists():
                problems.append(f"{name}: missing {required} (required for engagements from 2026-12-13; see templates/)")
        frameworks = meta.get("frameworks") or {}
        if not isinstance(frameworks.get("pci_dss_applicable"), bool):
            problems.append(f"{name}: frameworks.pci_dss_applicable must be true or false")

    coverage = folder / "wstg-coverage.md"
    if coverage.exists():
        wstg_problems, counts = score_wstg(coverage, name)
        problems.extend(wstg_problems)
        print(f"      {name}: WSTG v4.2  Pass {counts['Pass']} · Fail {counts['Fail']} · "
              f"N/A {counts['N/A']} · Not tested {counts['Not tested']}")

    if meta.get("status") not in STATUSES:
        problems.append(f"{name}: status must be one of {sorted(STATUSES)}")

    summary = folder / "summary.md"
    if not summary.exists():
        problems.append(f"{name}: missing summary.md (copy templates/summary.md)")
    else:
        text = summary.read_text()
        if repository and repository not in text:
            problems.append(f"{name}: summary.md does not name the target repository {repository}")
        if commit and commit[:7] not in text:
            problems.append(f"{name}: summary.md does not cite the target commit {commit[:7]}")
    return problems


def main() -> int:
    folders = sorted(p for p in (ROOT / "engagements").iterdir() if p.is_dir())
    problems = [problem for folder in folders for problem in check(folder)]
    for problem in problems:
        print(f"FAIL  {problem}")
    print(f"{len(folders)} engagement(s) checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
