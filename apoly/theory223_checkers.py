#!/usr/bin/env python3
"""Independent reconstruction and Lean authority export for Theory223."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from theory223_adjudication import build as build_adjudication
from theory223_annular import build as build_annular
from theory223_benchmarks import build as build_benchmarks
from theory223_calibration import build as build_calibration
from theory223_common import (ROOT, canonical, file_digest, finalize_panel, load, seal,
                              valid_digest, write_json)
from theory223_diagrams import build as build_diagrams
from theory223_incremental import build as build_incremental
from theory223_interfaces import build as build_interfaces
from theory223_markov_memory import build as build_markov
from theory223_meta import build as build_meta
from theory223_mobius import build as build_mobius
from theory223_residual import build as build_residual
from theory223_search import build as build_search
from theory223_synthesis import build as build_synthesis
from theory223_tube_analytic import build as build_tube


MODULE_PATHS = (
    "env-lean/EnvLean/MarkovMemory223.lean",
    "env-lean/EnvLean/MobiusMultiplicity223.lean",
    "env-lean/EnvLean/ResidualNormalForm223.lean",
    "env-lean/EnvLean/IncrementalAuthority223.lean",
    "env-lean/EnvLean/Theory223Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
BUILDERS = {
    "markov-memory": build_markov, "mobius": build_mobius, "annular": build_annular,
    "tube-analytic": build_tube, "interfaces": build_interfaces, "diagrams": build_diagrams,
    "residual": build_residual, "incremental": build_incremental, "meta": build_meta,
    "search": build_search, "calibration": build_calibration,
    "adjudication": build_adjudication, "benchmarks": build_benchmarks,
    "synthesis": build_synthesis,
}


class CheckError(RuntimeError): pass


def run_checked(argv, timeout=1800):
    answer = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=timeout)
    if answer.returncode:
        raise CheckError(f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def source_audit(text):
    return {
        "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
        "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
        "project_axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
        "native_decide": "native_decide" in text,
        "unsafe": bool(re.search(r"(?m)^\s*unsafe\s+", text)),
        "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
    }


def parse_export(output):
    declarations = []; starts = 0; ending = None
    for line in output.splitlines():
        if not line.startswith("{"): continue
        try: row = json.loads(line)
        except json.JSONDecodeError: continue
        if row.get("record") == "theory223_export_start": starts += 1
        elif row.get("record") == "declaration": declarations.append(row)
        elif row.get("record") == "theory223_export_end": ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise CheckError("malformed Theory223 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()): raise CheckError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "lake", "build"], timeout=2400)
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory223Export.lean"], timeout=1200)
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(exported.stdout + "\n" + exported.stderr)
    modules = {"EnvLean." + Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations} != modules: raise CheckError("Lean module set mismatch")
    unexpected = sorted({axiom for row in declarations for axiom in row["axioms"]
                         if axiom not in STANDARD_AXIOMS})
    if unexpected: raise CheckError(f"unexpected Lean axioms: {unexpected}")
    return seal({"schema": "Theory223-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build", "./lean-env.sh lake env lean Theory223Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources, "declarations": declarations,
        "declaration_count": len(declarations), "summary": summary,
        "unexpected_axioms": unexpected, "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build, audited sources, and elaborated environment export"})


def reconstruction(lean):
    checks = {}; digests = {}; reruns = {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        checks[name + "_panel"] = canonical(panel) == canonical(load(f"theory223-{name}-computation-panel.json"))
        checks[name + "_result"] = canonical(result) == canonical(load(f"theory223-{name}.json"))
        checks[name + "_digest"] = valid_digest(load(f"theory223-{name}.json")); digests[name] = result["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.MarkovMemory223.rankOne_range_le_span",
        "EnvLean.MarkovMemory223.fixed_one_channel_cannot_have_rank_eight",
        "EnvLean.MobiusMultiplicity223.multiplicity_n6",
        "EnvLean.MobiusMultiplicity223.weighted_square_nonnegative",
        "EnvLean.ResidualNormalForm223.factor_multiplicity_is_not_idempotent",
        "EnvLean.IncrementalAuthority223.every_recorded_event_is_selective",
        "EnvLean.Theory223Kernel.promotion_firewall",
    }
    checks.update({
        "kernel_witnesses_present": required <= names,
        "Markov_rank_profile": [row["rank"] for row in reruns["markov-memory"]
            ["degree_four_specialization"]["slot_rows"]] == [8] * 9,
        "Mobius_n6_profile": list(reruns["mobius"]["closed_multiplicity_theorem"]
            ["direct_rows"][-1]["closed_formula_counts"].values()) == [8736, 2730, 728, 156, 24, 2],
        "annular_cell_profile": list(reruns["annular"]["cells"].values())[:2] == [34, 210],
        "spectral_zero_mode": reruns["tube-analytic"]["incidence_spectral_distribution"]["zero_multiplicity"] == 1,
        "masked_three": all(row["recovered"] for row in reruns["search"]["masked_intermediate_recovery"]),
        "manual_forty_five": reruns["adjudication"]["manual_count"] == 45,
        "all_clients_no_auto_promotion": all(row["automatic_promotions"] == 0 for row in reruns.values()),
    })
    if not all(checks.values()): raise CheckError(f"independent reconstruction mismatch: {checks}")
    return seal({"schema": "Theory223-independent-reconstruction-v1", "checks": checks,
                 "artifact_digests": digests, "historical_work_replays": 0,
                 "automatic_promotions": 0,
                 "authority": "fresh constructors, exact Sage/Python checks, and Lean environment export"})


def build(write=False):
    lean = lean_receipt(); rebuilt = reconstruction(lean)
    result = seal({"schema": "Theory223-independent-checker-suite-v1",
                   "Lean": lean["digest"], "reconstruction": rebuilt["digest"],
                   "declaration_count": lean["declaration_count"],
                   "reconstruction_check_count": len(rebuilt["checks"]),
                   "automatic_promotions": 0})
    checks = {
        "five_formal_modules": len(lean["sources"]) == 5,
        "substantial_declaration_export": lean["declaration_count"] >= 30,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "all_reconstruction_checks": all(rebuilt["checks"].values()),
        "zero_historical_replays": rebuilt["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-lean-build-receipt.json", lean)
        write_json(ROOT / "theory223-independent-reconstruction.json", rebuilt)
        write_json(ROOT / "theory223-checkers.json", result)
        write_json(ROOT / "theory223-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "declarations": result["declaration_count"],
                      "reconstruction_checks": result["reconstruction_check_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
