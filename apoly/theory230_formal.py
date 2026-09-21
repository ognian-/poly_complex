#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory230 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory230_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/NativeRepair230.lean", "EnvLean/Theory230Kernel.lean",
           "Theory230Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", "EnvLean.NativeRepair230",
                    "EnvLean.Theory230Kernel"))
    exported = run(("../lean-env.sh", "lake", "env", "lean", "Theory230Export.lean"))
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
                "contains_sorry": "sorry" in (LEAN_DIR / path).read_text()}
               for path in MODULES]
    receipt = seal({
        "schema": "Theory230-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean.NativeRepair230 EnvLean.Theory230Kernel",
        "build_returncode": compiled.returncode,
        "export_command": "../lean-env.sh lake env lean Theory230Export.lean",
        "export_returncode": exported.returncode,
        "export_start_seen": any(row.get("record") == "theory230_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory230_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (compiled.stderr + exported.stderr)[-3000:],
        "authority": "kernel-checked reusable algebra only; source, analytic, categorical, and geometric realizations remain separately scoped",
    })
    export = seal({"schema": "Theory230-Lean-declaration-export-v1",
                   "receipt": receipt["digest"], "declarations": declarations,
                   "theorem_names": [row["name"] for row in theorems],
                   "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected})
    required = {
        "EnvLean.NativeRepair230.coboundary_defect_cocycle",
        "EnvLean.NativeRepair230.square_zero_correction_inverse",
        "EnvLean.NativeRepair230.detector_obstructs_boundary_zero",
        "EnvLean.NativeRepair230.detector_obstructs_first_lift",
        "EnvLean.NativeRepair230.kernel_projector_idempotent",
        "EnvLean.NativeRepair230.kernel_projector_right_orthogonal",
        "EnvLean.NativeRepair230.kernel_projector_kills_exceptional",
        "EnvLean.NativeRepair230.retract_projector_idempotent",
        "EnvLean.NativeRepair230.trace_multiplicities_from_involution",
        "EnvLean.Theory230Kernel.authority_tiers_distinct",
        "EnvLean.Theory230Kernel.action_groupoid_composable_pairs",
    }
    checks = {
        "selective_build_passes": compiled.returncode == 0,
        "declaration_export_passes": exported.returncode == 0,
        "export_delimiters_present": receipt["export_start_seen"] and receipt["export_end_seen"],
        "required_theorems_exported": required <= set(export["theorem_names"]),
        "at_least_twenty_theorems": len(theorems) >= 20,
        "no_unexpected_axioms": not unexpected,
        "no_sorry": not any(row["contains_sorry"] for row in sources),
        "three_sources_pinned": len(sources) == 3 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory230-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory230-lean-declarations.json", export)
        write_json(ROOT / "theory230-formal-computation-panel.json", panel)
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
