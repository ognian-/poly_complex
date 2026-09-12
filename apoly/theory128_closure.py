#!/usr/bin/env python3
"""Campaign closure and exact pre-capstone inventory for Theory 128 Work 3806."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory128_common import ROOT, emit, flat, load

INVENTORY = ROOT / "theory128-campaign-inventory.json"
DOCUMENT = "theory128-campaign-close.md"


def evidence_map(first=3728, last=3805):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try: row = json.loads(path.read_text())
        except (OSError, ValueError): continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in answer: raise ValueError(f"duplicate passing receipt for Work {work}")
            answer[work] = path
    return answer


def inventory(receipts, write=False):
    value = {
        "format_version": 1, "campaign": "Theory128", "works": [3728, 3807],
        "entries": [{"work": work, "receipt": str(path.relative_to(ROOT)), "sha256": digest_file(path)}
                    for work, path in sorted(receipts.items())],
        "authority": "exact digest inventory of 78 pre-closure receipts; no historical replay",
    }
    raw = json.dumps(value, sort_keys=True, indent=2) + "\n"
    if write: INVENTORY.write_text(raw)
    return value, raw


def status_paths():
    lines = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT, text=True,
                           capture_output=True, check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line) >= 4}


def run(write=False):
    receipts = evidence_map(); value, raw = inventory(receipts, write)
    expected = [f"Work {work}" for work in range(3805, 3727, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    dependencies = [load(path) for path in (
        "evidence/Theory128-equivariant-packet-theorem-v1.json",
        "evidence/Theory128-response-receiver-theorem-v1.json",
        "evidence/Theory128-cartesian-DAG-theorem-v1.json",
        "evidence/Theory128-folded-EML-grammar-theorem-v1.json",
        "evidence/Theory128-derived-cyclic-theorem-v1.json",
        "evidence/Theory128-resolved-nearby-verdict-v1.json",
        "evidence/Theory128-nontorsion-elevator-theorem-v1.json",
        "evidence/Theory128-global-incidence-verdict-v1.json",
        "evidence/Theory128-analytic-cyclotomic-response-verdict-v1.json",
        "evidence/Theory128-native-adjudication-v1.json",
        "evidence/Theory128-independent-reconstruction-v1.json",
        "evidence/Theory128-formal-hostile-assurance-v1.json",
        "evidence/Theory128-recursive-integration-v1.json",
        "evidence/Theory128-scoped-synthesis-and-Hodge-gap-audit-v1.json",
        "evidence/Theory128-cross-lineage-consequences-v1.json",
        "evidence/Theory128-successor-frontier-v1.json",
    )]
    allowed = {"apoly/theory128_closure.py", "theory128-campaign-inventory.json",
               "theory128-campaign-inventory.md", "theory128-campaign.md", DOCUMENT,
               "work-3806.md", "evidence/Theory128-campaign-close-v1.json"}
    dirty = status_paths()
    campaign = flat("theory128-campaign.md")
    campaign_inventory = flat("theory128-campaign-inventory.md")
    document = flat(DOCUMENT)
    checks = {
        "document_present": bool(document), "commit_sequence_exact": subjects == expected,
        "seventy_eight_prior_commits": len(subjects) == 78,
        "all_prior_work_documents": all((ROOT / f"work-{work}.md").exists() for work in range(3728, 3806)),
        "all_78_prior_receipts": set(receipts) == set(range(3728, 3806)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_exact": len(value["entries"]) == 78 and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in value["entries"]),
        "inventory_file_exact": INVENTORY.exists() and INVENTORY.read_text() == raw,
        "major_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "campaign_marked_complete": "Status: complete discovery campaign pending independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete pre-capstone inventory" in campaign_inventory,
        "all_phases_accounted": all(token in document for token in ("equivariant packets", "cartesian DAG", "derived cyclic", "nearby", "motivic", "incidence", "characteristic-zero", "reflection")),
        "workspace_scoped": not dirty or dirty <= allowed,
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "unrestricted_Hodge_not_claimed": "does not prove the unrestricted Hodge conjecture" in document,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (campaign, campaign_inventory, document)),
        "historical_work_replays_zero": True,
    }
    result = emit(3806, "Theory128-campaign-close", {
        "document": DOCUMENT, "inventory": INVENTORY.name, "prior_receipts": len(receipts),
        "work_range": [3728, 3807], "next": "independent current-state capstone",
        "authority": "exact pre-capstone closure inventory; no historical replay",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
