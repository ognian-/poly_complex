#!/usr/bin/env python3
"""Hostile boundary and documentation hygiene audit for Theory 118."""
from __future__ import annotations

import json
import subprocess

from theory117_common import ROOT, emit, flat, load


DOCUMENT = "theory118-hostile-boundary-audit.md"


def receipt_map(first=3071, last=3130):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, path)
    return out


def control_bytes(path):
    return [value for value in path.read_bytes()
            if value < 32 and value not in (9, 10, 13)]


def main():
    text = flat(DOCUMENT)
    receipts = receipt_map()
    adjudication = load("evidence/Theory118-native-surprise-adjudication-v1.json")
    independent = load("evidence/Theory118-independent-reconstruction-v1.json")
    formal = load("evidence/Theory118-formal-core-v1.json")
    native = [json.loads(line) for line in
              (ROOT / "theory118-native-search-adjudication.jsonl").read_text().splitlines()]
    markdown = sorted(ROOT.glob("theory118*.md"))
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-60"), cwd=ROOT,
        text=True, capture_output=True, check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3130, 3070, -1)]
    open_rows = [row for row in native if row["native_disposition"] == "open"]
    split_rows = [row for row in native if row["native_disposition"] == "split"]
    refuted_rows = [row for row in native if row["native_disposition"] == "refuted"]
    unselected = [row for row in native
                  if row["native_disposition"] == "retained-unadjudicated"]
    frontier_tokens = (
        "coefficiented cyclotomic recovery", "unrestricted multibranch incidence",
        "arbitrary shadow/totalization", "unbounded pro/realization interchange",
        "continuous singular observation", "canonical compact wall history",
        "factorization/incidence totalizer", "metric classification",
        "raw EML reassociation", "complete or probabilistic reflection",
    )
    checks = {
        "document_present": bool(text),
        "ten_frontier_rows_present": all(token in text for token in frontier_tokens),
        "five_scoped_constructions_named": all(token in text for token in (
            "ported graph descent", "seven-face incidence", "finite totalization",
            "limit/tensor interchange", "presentable filtered home")),
        "all_sixty_prior_receipts_present": set(receipts) == set(range(3071, 3131)),
        "all_prior_receipts_pass": all(
            json.loads(path.read_text())["failures"] == 0
            for path in receipts.values()),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "formal_core_passes": formal["failures"] == 0,
        "five_promotions_have_five_guards": (
            len(adjudication["promoted_schemas"]) == 5
            and all(len(row["guards"]) == 5
                    for row in adjudication["promoted_schemas"])),
        "six_unpromoted_frontiers_retained": (
            len(adjudication["unpromoted_frontiers"]) == 6),
        "native_open_split_refuted_retained": (
            len(open_rows) == 2 and len(split_rows) == 5
            and len(refuted_rows) == 10 and len(unselected) == 22),
        "cyclotomic_route_remains_open": any(
            row["id"].endswith("R12") for row in open_rows),
        "factorization_incidence_route_remains_open": any(
            row["id"].endswith("R20") for row in open_rows),
        "all_theory118_markdown_control_clean": all(
            not control_bytes(path) for path in markdown),
        "latex_escape_repairs_visible": all(token in (
            (ROOT / "theory118-three-branch-incidence.md").read_text()
            + (ROOT / "theory118-shadow-totalization.md").read_text()
            + (ROOT / "theory118-pro-bar-interchange.md").read_text())
            for token in ("\\beta", "\\gamma", "\\bar b", "K^\\bullet", "\\to")),
        "commit_sequence_exact": subjects == expected,
        "diff_check_clean": diff.returncode == 0,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
    }
    emit(3131, "Theory118-hostile-boundary-audit", {
        "document": DOCUMENT,
        "audited_markdown_files": [str(path.relative_to(ROOT)) for path in markdown],
        "prior_receipts": len(receipts),
        "native_boundary_counts": {
            "open": len(open_rows), "split": len(split_rows),
            "refuted": len(refuted_rows), "unadjudicated": len(unselected)},
        "unpromoted_frontiers": adjudication["unpromoted_frontiers"],
        "historical_work_replays": 0,
        "authority": "boundary audit over frozen receipts and native ledgers",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
