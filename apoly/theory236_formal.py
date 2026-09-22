#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory 236 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory236_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/Theory236Kernel.lean", "Theory236Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", "EnvLean.Theory236Kernel"))
    exported = run(("../lean-env.sh", "lake", "env", "lean", "Theory236Export.lean"))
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
    receipt = seal({"schema": "Theory236-selective-Lean-build-receipt-v1",
                    "build_command": "../lean-env.sh lake build EnvLean.Theory236Kernel",
                    "build_returncode": compiled.returncode,
                    "export_command": "../lean-env.sh lake env lean Theory236Export.lean",
                    "export_returncode": exported.returncode,
                    "export_start_seen": any(r.get("record") == "theory236_export_start" for r in records),
                    "export_end_seen": any(r.get("record") == "theory236_export_end" for r in records),
                    "declaration_count": len(declarations), "theorem_count": len(theorems),
                    "unexpected_axioms": unexpected, "sources": sources,
                    "stderr_tail": (compiled.stderr + exported.stderr)[-3000:],
                    "authority": "kernel-checked Pascal response, path-product, finite arithmetic witnesses, congruence counts, authority tiers, and campaign invariants only; analytic, algorithmic, source, and native-receiver claims remain separate"})
    export = seal({"schema": "Theory236-Lean-declaration-export-v1",
                   "receipt": receipt["digest"], "declarations": declarations,
                   "theorem_names": [r["name"] for r in theorems],
                   "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected})
    names = {row["name"] for row in theorems}
    required = {
        "EnvLean.Theory236Kernel.translate₂_add",
        "EnvLean.Theory236Kernel.translate₂_zero",
        "EnvLean.Theory236Kernel.thirdJet_deck_cocycle",
        "EnvLean.Theory236Kernel.pathLiftProduct_append",
        "EnvLean.Theory236Kernel.idempotent_six_factors_fifteen",
        "EnvLean.Theory236Kernel.pseudoprime_341",
        "EnvLean.Theory236Kernel.pseudoprime_561",
        "EnvLean.Theory236Kernel.pseudoprime_645",
        "EnvLean.Theory236Kernel.second_congruence_source_order",
        "EnvLean.Theory236Kernel.authority_tiers_distinct",
        "EnvLean.Theory236Kernel.policy_has_no_promotion_authority",
    }
    checks = {"selective_build_passes": compiled.returncode == 0,
              "declaration_export_passes": exported.returncode == 0,
              "export_markers_seen": receipt["export_start_seen"] and receipt["export_end_seen"],
              "required_theorems_exported": required <= names,
              "at_least_twenty_theorems": len(theorems) >= 20,
              "no_sorry_in_sources": not any(r["contains_sorry"] for r in sources),
              "no_unexpected_axioms": not unexpected,
              "two_sources_pinned": len(sources) == 2 and all(len(r["sha256"]) == 64 for r in sources)}
    panel = finalize_panel({"schema": "Theory236-formal-panel-v1",
                            "receipt_digest": receipt["digest"], "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory236-lean-declarations.json", export)
        write_json(ROOT / "theory236-formal-computation-panel.json", panel)
    return panel, receipt, export


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, receipt, _ = build(args.write)
    print(json.dumps({"failures": panel["failures"], "declarations": receipt["declaration_count"],
                      "theorems": receipt["theorem_count"], "unexpected_axioms": receipt["unexpected_axioms"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
