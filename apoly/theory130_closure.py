#!/usr/bin/env python3
"""Campaign closure and pre-capstone inventory for Theory 130 Work 3966."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory130_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory130-campaign-inventory.json"
DOCUMENT = "theory130-campaign-close.md"


def evidence_map(first=3888, last=3965):
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def inventory(receipts, write=False):
    value = {
        "format_version": 1, "campaign": "Theory130", "works": [3888, 3967],
        "entries": [{
            "work": work, "receipt": str(path.relative_to(ROOT)),
            "sha256": digest_file(path),
        } for work, path in sorted(receipts.items())],
        "authority": "exact digest inventory of 78 pre-closure receipts; no historical replay",
    }
    raw = json.dumps(value, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return value, raw


def status_paths():
    lines = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT,
                           text=True, capture_output=True, check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line) >= 4}


def run(write=False):
    receipts = evidence_map()
    value, raw = inventory(receipts, write)
    expected = [f"Work {work}" for work in range(3965, 3887, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    dependencies = [load(path) for path in (
        "evidence/Theory130-plane-chain-model-theorem-v1.json",
        "evidence/Theory130-twisted-object-theorem-v1.json",
        "evidence/Theory130-object-response-theorem-v1.json",
        "evidence/Theory130-period-three-jet-theorem-v1.json",
        "evidence/Theory130-nearby-transport-theorem-v1.json",
        "evidence/Theory130-fermat-cycle-coverage-theorem-v1.json",
        "evidence/Theory130-cartesian-cyclic-theorem-v1.json",
        "evidence/Theory130-reflection-rule-extension-v1.json",
        "evidence/Theory130-independent-reconstruction-v1.json",
        "evidence/Theory130-formal-core-v1.json",
        "evidence/Theory130-hostile-assurance-v1.json",
        "evidence/Theory130-recursive-integration-v1.json",
        "evidence/Theory130-scoped-synthesis-and-Hodge-gap-audit-v1.json",
    )]
    allowed = {
        "apoly/theory130_closure.py", "theory130-campaign-inventory.json",
        "theory130-campaign-inventory.md", "theory130-campaign.md", DOCUMENT,
        "theory130-successor-frontier.md", "work-3966.md",
        "evidence/Theory130-campaign-close-v1.json",
        "apoly/theory130_capstone.py", "theory130-independent-capstone.md",
        "work-3967.md",
    }
    dirty = status_paths()
    campaign = flat("theory130-campaign.md")
    campaign_inventory = flat("theory130-campaign-inventory.md")
    document = flat(DOCUMENT)
    checks = {
        "document_present": bool(document),
        "commit_sequence_exact": subjects == expected,
        "seventy_eight_prior_commits": len(subjects) == 78,
        "all_prior_work_documents": all((ROOT / f"work-{work}.md").exists()
                                         for work in range(3888, 3966)),
        "all_78_prior_receipts": set(receipts) == set(range(3888, 3966)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0
                                        for path in receipts.values()),
        "inventory_exact": len(value["entries"]) == 78 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"] for row in value["entries"]),
        "inventory_file_exact": INVENTORY.exists() and INVENTORY.read_text() == raw,
        "major_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "campaign_marked_complete": "Status: complete discovery campaign pending independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete pre-capstone inventory" in campaign_inventory,
        "all_phases_accounted": all(token in document for token in (
            "chain/MF/Yoneda", "Maurer--Cartan", "Atiyah--Kuranishi",
            "formal period", "nearby transport", "external cycles",
            "matching-nerve", "cartesian cyclic", "reflection")),
        "successor_is_map_focused": all(token in flat("theory130-successor-frontier.md")
                                         for token in ("Chain supertrace", "matching support nerve",
                                                       "Chow and regulators", "Marked Hessian")),
        "workspace_scoped": not dirty or dirty <= allowed,
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "unrestricted_Hodge_not_claimed": "does not prove the unrestricted Hodge conjecture" in document,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value
                                     for value in (campaign, campaign_inventory, document)),
        "historical_work_replays_zero": True,
    }
    result = emit(3966, "Theory130-campaign-close", {
        "document": DOCUMENT, "successor": "theory130-successor-frontier.md",
        "inventory": INVENTORY.name, "prior_receipts": len(receipts),
        "work_range": [3888, 3967], "next": "independent current-state capstone",
        "authority": "exact pre-capstone closure inventory; no historical replay",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
