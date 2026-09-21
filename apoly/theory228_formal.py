#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory228 Lean kernel."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory228_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULES = ("EnvLean/ObserverRelative228.lean", "EnvLean/Theory228Kernel.lean",
           "Theory228Export.lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def build(write=False):
    build_run = run(("../lean-env.sh", "lake", "build", "EnvLean.ObserverRelative228",
                     "EnvLean.Theory228Kernel"))
    export_run = run(("../lean-env.sh", "lake", "env", "lean", "Theory228Export.lean"))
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
        "schema": "Theory228-selective-Lean-build-receipt-v1",
        "build_command": "../lean-env.sh lake build EnvLean.ObserverRelative228 EnvLean.Theory228Kernel",
        "build_returncode": build_run.returncode,
        "export_command": "../lean-env.sh lake env lean Theory228Export.lean",
        "export_returncode": export_run.returncode,
        "export_start_seen": any(row.get("record") == "theory228_export_start" for row in records),
        "export_end_seen": any(row.get("record") == "theory228_export_end" for row in records),
        "declaration_count": len(declarations), "theorem_count": len(theorems),
        "unexpected_axioms": unexpected, "sources": sources,
        "stderr_tail": (build_run.stderr + export_run.stderr)[-3000:],
        "authority": "kernel-checked observer-relative quotient algebra and two finite arithmetic identities only; source-scoped geometry remains outside Lean",
    })
    export = seal({
        "schema": "Theory228-Lean-declaration-export-v1", "receipt": receipt["digest"],
        "declarations": declarations, "theorem_names": [row["name"] for row in theorems],
        "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected,
    })
    required = {
        "EnvLean.ObserverRelative228.factorsThrough_fibre_constant",
        "EnvLean.ObserverRelative228.factorsThrough_of_surjective",
        "EnvLean.ObserverRelative228.escape_counterobserver",
        "EnvLean.ObserverRelative228.descended_observer_unique",
        "EnvLean.ObserverRelative228.family_certificate_fibre_constant",
        "EnvLean.Theory228Kernel.authority_tiers_distinct",
        "EnvLean.Theory228Kernel.sp4_F3_order",
        "EnvLean.Theory228Kernel.primitive_rank_m2_d8",
    }
    checks = {
        "selective_build_passes": build_run.returncode == 0,
        "declaration_export_passes": export_run.returncode == 0,
        "export_delimiters_present": receipt["export_start_seen"] and receipt["export_end_seen"],
        "all_required_theorems_exported": required <= set(export["theorem_names"]),
        "at_least_eight_theorems": len(theorems) >= 8,
        "no_unexpected_axioms": not unexpected,
        "no_sorry_in_selective_sources": not any(row["contains_sorry"] for row in sources),
        "three_sources_digest_pinned": len(sources) == 3 and all(len(row["sha256"]) == 64 for row in sources),
    }
    panel = finalize_panel({"schema": "Theory228-formal-panel-v1",
                            "receipt_digest": receipt["digest"],
                            "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory228-lean-declarations.json", export)
        write_json(ROOT / "theory228-formal-computation-panel.json", panel)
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
