#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory229 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory229_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/AdapterKernel229.lean", "EnvLean/Theory229Kernel.lean",
           "Theory229Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    build_run = run(("../lean-env.sh", "lake", "build", "EnvLean.AdapterKernel229",
                     "EnvLean.Theory229Kernel"))
    export_run = run(("../lean-env.sh", "lake", "env", "lean", "Theory229Export.lean"))
    records = []
    for line in export_run.stdout.splitlines():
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
        "schema": "Theory229-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean.AdapterKernel229 EnvLean.Theory229Kernel",
        "build_returncode": build_run.returncode,
        "export_command": "../lean-env.sh lake env lean Theory229Export.lean",
        "export_returncode": export_run.returncode,
        "export_start_seen": any(row.get("record") == "theory229_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory229_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (build_run.stderr + export_run.stderr)[-3000:],
        "authority": "kernel-checked finite algebraic adapter kernels only; geometric, analytic, and source-scoped comparisons remain outside Lean",
    })
    export = seal({
        "schema": "Theory229-Lean-declaration-export-v1", "receipt": receipt["digest"],
        "declarations": declarations, "theorem_names": [row["name"] for row in theorems],
        "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected,
    })
    required = {
        "EnvLean.AdapterKernel229.relative_witness_not_boundary",
        "EnvLean.AdapterKernel229.normalizer_trace_cannot_descend",
        "EnvLean.AdapterKernel229.harmonic_projector_idempotent",
        "EnvLean.AdapterKernel229.harmonic_projector_karoubi",
        "EnvLean.AdapterKernel229.green_inverse_on_complement",
        "EnvLean.AdapterKernel229.rotate_four",
        "EnvLean.AdapterKernel229.shear_four_not_identity",
        "EnvLean.AdapterKernel229.quadratic_cech_equalizer",
        "EnvLean.Theory229Kernel.authority_tiers_distinct",
        "EnvLean.Theory229Kernel.primitive_rank_m2_d8",
        "EnvLean.Theory229Kernel.primitive_rank_m3_d8",
        "EnvLean.Theory229Kernel.normalizer_trace_gap",
    }
    checks = {
        "selective_build_passes": build_run.returncode == 0,
        "declaration_export_passes": export_run.returncode == 0,
        "export_delimiters_present": receipt["export_start_seen"] and receipt["export_end_seen"],
        "all_required_theorems_exported": required <= set(export["theorem_names"]),
        "at_least_sixteen_theorems": len(theorems) >= 16,
        "no_unexpected_axioms": not unexpected,
        "no_sorry_in_selective_sources": not any(row["contains_sorry"] for row in sources),
        "three_sources_digest_pinned": len(sources) == 3 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory229-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory229-lean-declarations.json", export)
        write_json(ROOT / "theory229-formal-computation-panel.json", panel)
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
