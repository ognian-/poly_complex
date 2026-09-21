#!/usr/bin/env python3
"""Replay and declaration-level audit of the selective Theory226 Lean kernels."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory226_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = (
    "EnvLean/HarmonicNative226.lean", "EnvLean/SlotMetric226.lean",
    "EnvLean/PlanarCompletion226.lean", "EnvLean/BuildingPair226.lean",
    "EnvLean/Theory226Kernel.lean", "Theory226Export.lean",
)
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    completed = subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                               check=False, timeout=1200)
    return completed


def build(write=False):
    build_run = run(("../lean-env.sh", "lake", "build", "EnvLean"))
    export_run = run(("../lean-env.sh", "lake", "env", "lean", "Theory226Export.lean"))
    records = []
    for line in export_run.stdout.splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(row, dict) and row.get("record"):
            records.append(row)
    declarations = [row for row in records if row.get("record") == "declaration"]
    theorem_rows = [row for row in declarations if row["kind"] == "theorem"]
    unexpected = sorted({axiom for row in theorem_rows for axiom in row["axioms"]
                         if axiom not in ALLOWED_AXIOMS})
    source_rows = [{"path": f"env-lean/{path}", "sha256": file_digest(LEAN_DIR / path),
                    "contains_sorry": "sorry" in (LEAN_DIR / path).read_text()}
                   for path in MODULES]
    receipt = seal({
        "schema": "Theory226-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean",
        "build_returncode": build_run.returncode,
        "export_command": "../lean-env.sh lake env lean Theory226Export.lean",
        "export_returncode": export_run.returncode,
        "export_start_seen": any(x.get("record") == "theory226_export_start" for x in records),
        "export_end_seen": any(x.get("record") == "theory226_export_end" for x in records),
        "declaration_count": len(declarations), "theorem_count": len(theorem_rows),
        "unexpected_axioms": unexpected, "sources": source_rows,
        "stderr_tail": (build_run.stderr + export_run.stderr)[-2000:],
        "authority": "kernel-checked statements only; finite computations and source-scoped analysis remain separate",
    })
    export = seal({
        "schema": "Theory226-Lean-declaration-export-v1",
        "receipt": receipt["digest"], "declarations": declarations,
        "theorem_names": [x["name"] for x in theorem_rows],
        "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected,
    })
    required = {
        "EnvLean.HarmonicNative226.naturality_forces_fixed",
        "EnvLean.HarmonicNative226.no_natural_retraction_of_leakage",
        "EnvLean.HarmonicNative226.bounded_leakage_balance",
        "EnvLean.SlotMetric226.metric_diagonal_entry",
        "EnvLean.SlotMetric226.metric_off_diagonal_entry",
        "EnvLean.SlotMetric226.slot_mixing_nonzero",
        "EnvLean.PlanarCompletion226.completion_edge_count",
        "EnvLean.PlanarCompletion226.bounded_confluent_but_not_semantic_presentation",
        "EnvLean.BuildingPair226.graph_pair_rank_formula",
        "EnvLean.BuildingPair226.W2_relative_cycle_rank",
        "EnvLean.Theory226Kernel.authority_tiers_distinct",
    }
    checks = {
        "full_EnvLean_build_passes": build_run.returncode == 0,
        "declaration_export_passes": export_run.returncode == 0,
        "export_delimiters_present": receipt["export_start_seen"] and receipt["export_end_seen"],
        "all_required_theorems_exported": required <= set(export["theorem_names"]),
        "at_least_eleven_theorems": len(theorem_rows) >= 11,
        "no_unexpected_axioms": not unexpected,
        "no_sorry_in_selective_sources": not any(x["contains_sorry"] for x in source_rows),
        "six_sources_digest_pinned": len(source_rows) == 6 and all(len(x["sha256"]) == 64 for x in source_rows),
    }
    panel = finalize_panel({"schema": "Theory226-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory226-lean-declarations.json", export)
        write_json(ROOT / "theory226-formal-computation-panel.json", panel)
    return panel, receipt, export


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, receipt, export = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "declarations": receipt["declaration_count"],
                      "theorems": receipt["theorem_count"],
                      "unexpected_axioms": export["unexpected_axioms"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
