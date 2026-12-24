#!/usr/bin/env python3
"""Check structural consistency of the public research atlas."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

with (ROOT / "discovery" / "catalog.csv").open(newline="") as fh:
    catalog = list(csv.DictReader(fh))

if not catalog:
    errors.append("catalog is empty")

required_columns = {
    "id", "name", "url", "repo_url", "org_unit", "domain", "status",
    "discovered_batch", "notes",
}
actual_columns = set(catalog[0]) if catalog else set()
missing_columns = sorted(required_columns - actual_columns)
if missing_columns:
    errors.append(f"catalog is missing columns: {', '.join(missing_columns)}")

allowed_statuses = {"active", "quiet", "archived", "draft-osti-only", "stub-osti-only", "unknown"}
invalid_statuses = sorted({row.get("status", "").strip() for row in catalog} - allowed_statuses)
if invalid_statuses:
    errors.append(f"catalog has invalid statuses: {', '.join(invalid_statuses)}")

duplicate_ids = sorted(
    value for value in {row.get("id", "").strip() for row in catalog}
    if value and sum(row.get("id", "").strip() == value for row in catalog) > 1
)
if duplicate_ids:
    errors.append(f"catalog has duplicate ids: {', '.join(duplicate_ids)}")

project_ids = {p.stem for p in (ROOT / "projects").glob("*.md")}
signal_ids = {p.stem for p in (ROOT / "signals").glob("*.md")}
catalog_ids = {row.get("id", "").strip() for row in catalog}
missing_briefs = sorted(catalog_ids - project_ids)
orphan_briefs = sorted(project_ids - catalog_ids)
if missing_briefs:
    print("catalog entries without briefs:", ", ".join(missing_briefs))
if orphan_briefs:
    errors.append(f"project briefs not present in catalog: {', '.join(orphan_briefs)}")

# Research lanes and tiers (added 2026-11-11): every catalog row needs exactly one lanes.csv row.
lanes_path = ROOT / "discovery" / "lanes.csv"
if lanes_path.exists():
    with lanes_path.open(newline="") as fh:
        lane_rows = list(csv.DictReader(fh))
    lane_ids = [row.get("id", "").strip() for row in lane_rows]
    allowed_lanes = {"cybersecurity", "software-engineering", "ai-agents", "linux-infra", "none"}
    allowed_tiers = {"deep", "lead", "pool"}
    if set(lane_ids) != catalog_ids or len(lane_ids) != len(set(lane_ids)):
        errors.append("discovery/lanes.csv ids must match catalog ids exactly once")
    for row in lane_rows:
        lanes = set(row.get("lanes", "").split(";"))
        if not lanes <= allowed_lanes or row.get("tier") not in allowed_tiers:
            errors.append(f"lanes.csv has invalid lane or tier for {row.get('id')}")
else:
    errors.append("discovery/lanes.csv is missing")

# Off-catalog leads (added 2026-11-15): candidates only; a promoted lead must be in the catalog.
leads_path = ROOT / "discovery" / "leads.csv"
if leads_path.exists():
    lead_fields = ["id", "name", "url", "surface", "found_via", "lanes", "tier_guess",
                   "mechanism", "status", "checked", "notes"]
    lead_statuses = {"candidate", "promoted", "out-of-lane", "rejected", "out-of-scope"}
    with leads_path.open(newline="") as fh:
        reader = csv.DictReader(fh)
        lead_rows = list(reader)
    if reader.fieldnames != lead_fields:
        errors.append("discovery/leads.csv columns do not match the documented schema")
    lead_ids = [row.get("id", "").strip() for row in lead_rows]
    if "" in lead_ids or len(lead_ids) != len(set(lead_ids)):
        errors.append("discovery/leads.csv ids must be unique and non-empty")
    for row in lead_rows:
        promoted = row.get("status") == "promoted"
        if (row.get("status") not in lead_statuses
                or row.get("tier_guess") not in {"deep", "lead", "pool"}
                or not set(row.get("lanes", "").split(";")) <= {"cybersecurity", "software-engineering", "ai-agents", "linux-infra", "none"}
                or promoted != (row.get("id") in catalog_ids)):
            errors.append(f"leads.csv has an invalid row for {row.get('id')}")

for required_file in (
    ROOT / "docs" / "book-plan.md",
    ROOT / "docs" / "publication-workflow.md",
    ROOT / "docs" / "research-manifest.md",
    ROOT / "docs" / "coverage-matrix.md",
    ROOT / "templates" / "chapter-checklist.md",
):
    if not required_file.exists():
        errors.append(f"required editorial file is missing: {required_file.relative_to(ROOT)}")

index = (ROOT / "INDEX.md").read_text()
readme = (ROOT / "README.md").read_text()
for name, text in (("INDEX.md", index), ("README.md", readme)):
    if "Independent" not in text and "independent" not in text:
        errors.append(f"{name} is missing an independence statement")

if not (ROOT / "docs" / "research-team.md").exists():
    errors.append("docs/research-team.md is missing")

if "docs/book-plan.md" not in readme:
    errors.append("README.md does not link to the canonical book plan")
if "docs/publication-workflow.md" not in readme:
    errors.append("README.md does not link to the publication workflow")
if "docs/coverage-matrix.md" not in readme:
    errors.append("README.md does not link to the coverage matrix")

# Keep the public navigation honest. Template placeholders such as `(URL)` are
# examples, not repository links, so they are intentionally ignored.
for source in ROOT.rglob("*"):
    # .cache holds untrusted upstream clones and generated files, not our navigation.
    if not source.is_file() or ".git" in source.parts or ".cache" in source.parts:
        continue
    if source.suffix.lower() not in {".md", ".yml", ".yaml"}:
        continue
    text = source.read_text()
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        target = target.split("#", 1)[0].strip("<>").strip()
        if (
            not target
            or target == "URL"
            or target.startswith("#")
            or "://" in target
            or target.startswith("mailto:")
        ):
            continue
        if not (source.parent / target).resolve().exists():
            errors.append(
                f"broken local link in {source.relative_to(ROOT)}: {target}"
            )

print(f"catalog rows: {len(catalog)}")
print(f"project briefs: {len(project_ids)}")
print(f"signal files: {len(signal_ids)}")
print(f"catalog entries without briefs: {len(missing_briefs)}")
print(f"catalog statuses: {dict(sorted((s, sum(r.get('status') == s for r in catalog)) for s in {r.get('status') for r in catalog}))}")

if errors:
    for error in errors:
        print(f"ERROR: {error}")
    sys.exit(1)
print("structure checks: PASS")
