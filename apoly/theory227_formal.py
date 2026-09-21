#!/usr/bin/env python3
"""Build and declaration-level audit of the selective Theory227 Lean kernels."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory227_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = (
    "EnvLean/CurvedReceiver227.lean", "EnvLean/BuildingContext227.lean",
    "EnvLean/NamedClients227.lean", "EnvLean/Theory227Kernel.lean",
    "Theory227Export.lean",
)
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    build_run = run(("../lean-env.sh", "lake", "build", "EnvLean"))
    export_run = run(("../lean-env.sh", "lake", "env", "lean", "Theory227Export.lean"))
    records = []
    for line in export_run.stdout.splitlines():
        try: row = json.loads(line)
        except json.JSONDecodeError: continue
        if isinstance(row, dict) and row.get("record"): records.append(row)
    declarations = [row for row in records if row.get("record") == "declaration"]
    theorems = [row for row in declarations if row["kind"] == "theorem"]
    unexpected = sorted({axiom for row in theorems for axiom in row["axioms"]
                         if axiom not in ALLOWED_AXIOMS})
    sources = [{"path": f"env-lean/{path}", "sha256": file_digest(LEAN_DIR / path),
                "contains_sorry": "sorry" in (LEAN_DIR / path).read_text()}
               for path in MODULES]
    receipt = seal({
        "schema": "Theory227-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean", "build_returncode": build_run.returncode,
        "export_command": "../lean-env.sh lake env lean Theory227Export.lean",
        "export_returncode": export_run.returncode,
        "export_start_seen": any(row.get("record") == "theory227_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory227_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (build_run.stderr + export_run.stderr)[-3000:],
        "authority": "kernel-checked reusable algebra only; finite computations and source theorems remain separate",
    })
    export = seal({
        "schema": "Theory227-Lean-declaration-export-v1", "receipt": receipt["digest"],
        "declarations": declarations, "theorem_names": [row["name"] for row in theorems],
        "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected,
    })
    required = {
        "EnvLean.CurvedReceiver227.nilpotentize_square_zero",
        "EnvLean.CurvedReceiver227.full_orbit_leakage_balance",
        "EnvLean.CurvedReceiver227.endpoint_rank_separator",
        "EnvLean.CurvedReceiver227.six_into_four_obstruction",
        "EnvLean.BuildingContext227.W33_relative_rank",
        "EnvLean.BuildingContext227.one_context_closes_bounded_peaks",
        "EnvLean.BuildingContext227.one_context_not_semantically_complete",
        "EnvLean.NamedClients227.complementary_idempotent_orthogonality",
        "EnvLean.NamedClients227.nonCM_product_intersection_determinant",
        "EnvLean.NamedClients227.ambient_and_rational_profiles_are_distinct",
        "EnvLean.Theory227Kernel.authority_tiers_distinct",
    }
    checks = {
        "full_EnvLean_build_passes": build_run.returncode == 0,
        "declaration_export_passes": export_run.returncode == 0,
        "export_delimiters_present": receipt["export_start_seen"] and receipt["export_end_seen"],
        "all_required_theorems_exported": required <= set(export["theorem_names"]),
        "at_least_eleven_theorems": len(theorems) >= 11,
        "no_unexpected_axioms": not unexpected,
        "no_sorry_in_selective_sources": not any(row["contains_sorry"] for row in sources),
        "five_sources_digest_pinned": len(sources) == 5 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory227-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory227-lean-declarations.json", export)
        write_json(ROOT / "theory227-formal-computation-panel.json", panel)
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
