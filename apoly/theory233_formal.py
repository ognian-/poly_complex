#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory233 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory233_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/BoundaryTransport233.lean", "EnvLean/Theory233Kernel.lean",
           "Theory233Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", "EnvLean.BoundaryTransport233",
                    "EnvLean.Theory233Kernel"))
    exported = run(("../lean-env.sh", "lake", "env", "lean", "Theory233Export.lean"))
    records = []
    for line in exported.stdout.splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(row, dict) and row.get("record"):
            records.append(row)
    declarations = [row for row in records if row.get("record") == "declaration"]
    theorems = [row for row in declarations if row["kind"] == "theorem"]
    unexpected = sorted({axiom for row in theorems for axiom in row["axioms"]
                         if axiom not in ALLOWED_AXIOMS})
    sources = [{"path": f"env-lean/{path}", "sha256": file_digest(LEAN_DIR / path),
                "contains_sorry": "sorry" in (LEAN_DIR / path).read_text()} for path in MODULES]
    receipt = seal({
        "schema": "Theory233-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean.BoundaryTransport233 EnvLean.Theory233Kernel",
        "build_returncode": compiled.returncode,
        "export_command": "../lean-env.sh lake env lean Theory233Export.lean",
        "export_returncode": exported.returncode,
        "export_start_seen": any(row.get("record") == "theory233_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory233_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (compiled.stderr + exported.stderr)[-3000:],
        "authority": "kernel-checked finite algebra only; flatness, algebraic-cycle, DB, building-theoretic, spherical, and solid-geometric statements retain their separate authority",
    })
    export = seal({"schema": "Theory233-Lean-declaration-export-v1",
                   "receipt": receipt["digest"], "declarations": declarations,
                   "theorem_names": [row["name"] for row in theorems],
                   "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected})
    names = {row["name"] for row in theorems}
    required = {
        "EnvLean.BoundaryTransport233.qEval_column_sum",
        "EnvLean.BoundaryTransport233.augEval_formula",
        "EnvLean.BoundaryTransport233.binary_augmentation_Gram",
        "EnvLean.BoundaryTransport233.boundaryBulk_geometric_ratio",
        "EnvLean.BoundaryTransport233.duality_twist_duality",
        "EnvLean.BoundaryTransport233.twist_twenty_four_not_identity",
        "EnvLean.Theory233Kernel.authority_tiers_distinct",
        "EnvLean.Theory233Kernel.sp4_F3_order",
        "EnvLean.Theory233Kernel.apartment_fibre_count",
        "EnvLean.Theory233Kernel.unipotent_positive_root_count",
    }
    checks = {
        "selective_build_passes": compiled.returncode == 0,
        "declaration_export_passes": exported.returncode == 0,
        "export_markers_seen": receipt["export_start_seen"] and receipt["export_end_seen"],
        "required_theorems_exported": required <= names,
        "at_least_thirty_theorems": len(theorems) >= 30,
        "no_sorry_in_sources": not any(row["contains_sorry"] for row in sources),
        "no_unexpected_axioms": not unexpected,
        "three_sources_pinned": len(sources) == 3 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory233-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory233-lean-declarations.json", export)
        write_json(ROOT / "theory233-formal-computation-panel.json", panel)
    return panel, receipt, export


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, receipt, _ = build(args.write)
    print(json.dumps({"failures": panel["failures"], "declarations": receipt["declaration_count"],
                      "theorems": receipt["theorem_count"],
                      "unexpected_axioms": receipt["unexpected_axioms"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
