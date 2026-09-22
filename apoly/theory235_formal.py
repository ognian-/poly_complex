#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory 235 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory235_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/BaseCycleResponse235.lean", "EnvLean/Theory235Kernel.lean",
           "Theory235Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", "EnvLean.BaseCycleResponse235",
                    "EnvLean.Theory235Kernel"))
    exported = run(("../lean-env.sh", "lake", "env", "lean", "Theory235Export.lean"))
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
        "schema": "Theory235-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean.BaseCycleResponse235 EnvLean.Theory235Kernel",
        "build_returncode": compiled.returncode,
        "export_command": "../lean-env.sh lake env lean Theory235Export.lean",
        "export_returncode": exported.returncode,
        "export_start_seen": any(row.get("record") == "theory235_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory235_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (compiled.stderr + exported.stderr)[-3000:],
        "authority": "kernel-checked digit gluing, carry, monoid periodicity, deck-jet algebra, A1 parity, syndrome multiplicities, and finite coordinate counts only; analytic exponentials, geometry, source theorems, and native receivers retain separate authority",
    })
    export = seal({"schema": "Theory235-Lean-declaration-export-v1",
                   "receipt": receipt["digest"], "declarations": declarations,
                   "theorem_names": [row["name"] for row in theorems],
                   "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected})
    names = {row["name"] for row in theorems}
    required = {
        "EnvLean.BaseCycleResponse235.evalDigits_append",
        "EnvLean.BaseCycleResponse235.carry_step",
        "EnvLean.BaseCycleResponse235.pow_period_multiple",
        "EnvLean.BaseCycleResponse235.firstJet_deck_cocycle",
        "EnvLean.BaseCycleResponse235.secondJet_deck_cocycle",
        "EnvLean.BaseCycleResponse235.a1_anti_invariant_changes_sign",
        "EnvLean.BaseCycleResponse235.response00",
        "EnvLean.BaseCycleResponse235.coarseResponse1",
        "EnvLean.BaseCycleResponse235.booleanSupportLosesMultiplicity",
        "EnvLean.BaseCycleResponse235.root_coordinate_cardinality",
        "EnvLean.BaseCycleResponse235.first_congruence_coordinate_cardinality",
        "EnvLean.Theory235Kernel.authority_tiers_distinct",
    }
    checks = {
        "selective_build_passes": compiled.returncode == 0,
        "declaration_export_passes": exported.returncode == 0,
        "export_markers_seen": receipt["export_start_seen"] and receipt["export_end_seen"],
        "required_theorems_exported": required <= names,
        "at_least_fifty_theorems": len(theorems) >= 50,
        "no_sorry_in_sources": not any(row["contains_sorry"] for row in sources),
        "no_unexpected_axioms": not unexpected,
        "three_sources_pinned": len(sources) == 3 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory235-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory235-lean-declarations.json", export)
        write_json(ROOT / "theory235-formal-computation-panel.json", panel)
    return panel, receipt, export


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, receipt, _ = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "declarations": receipt["declaration_count"],
                      "theorems": receipt["theorem_count"],
                      "unexpected_axioms": receipt["unexpected_axioms"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
