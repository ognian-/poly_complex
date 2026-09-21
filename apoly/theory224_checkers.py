#!/usr/bin/env python3
"""Deterministic same-code replay, independent deep arithmetic, and selective Lean export."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from theory224_adjudication import build as build_adjudication
from theory224_analytic import build as build_analytic
from theory224_boundary import build as build_boundary
from theory224_calibration import build as build_calibration
from theory224_common import (ROOT, canonical, file_digest, finalize_panel, load, seal,
                              valid_digest, write_json)
from theory224_coxeter import build as build_coxeter
from theory224_deep_checks import build as build_deep_checks
from theory224_engine import build as build_engine
from theory224_etp_regression import build as build_etp
from theory224_halo_backtest import build as build_halo_backtest
from theory224_halo_live import build as build_halo_live
from theory224_halo_registry import build as build_halo_registry
from theory224_literature import build as build_literature
from theory224_planar import build as build_planar
from theory224_review import build as build_review
from theory224_search import build as build_search
from theory224_synthesis import build as build_synthesis


MODULE_PATHS = (
    "env-lean/EnvLean/RelativeBoundary224.lean",
    "env-lean/EnvLean/PlanarCorner224.lean",
    "env-lean/EnvLean/CoxeterPositivity224.lean",
    "env-lean/EnvLean/HaloAuthority224.lean",
    "env-lean/EnvLean/Theory224Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
BUILDERS = {
    "boundary": build_boundary, "planar": build_planar, "coxeter": build_coxeter,
    "analytic": build_analytic, "halo-registry": build_halo_registry,
    "halo-backtest": build_halo_backtest, "etp-regression": build_etp,
    "literature": build_literature, "search": build_search,
    "calibration": build_calibration, "engine": build_engine,
    "deep-checks": build_deep_checks, "halo-live": build_halo_live,
    "adjudication": build_adjudication, "review": build_review,
    "synthesis": build_synthesis,
}


class CheckError(RuntimeError):
    pass


def run_checked(argv, timeout=2400):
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
    declarations, starts, ending = [], 0, None
    for line in output.splitlines():
        if not line.startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory224_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory224_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise CheckError("malformed Theory224 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()):
            raise CheckError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "lake", "build"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory224Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(exported.stdout + "\n" + exported.stderr)
    modules = {"EnvLean." + Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations} != modules:
        raise CheckError("Lean module set mismatch")
    unexpected = sorted({axiom for row in declarations for axiom in row["axioms"]
                         if axiom not in STANDARD_AXIOMS})
    if unexpected:
        raise CheckError(f"unexpected Lean axioms: {unexpected}")
    return seal({
        "schema": "Theory224-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build", "./lean-env.sh lake env lean Theory224Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build, audited sources, and elaborated environment export",
    })


def reconstruction(lean):
    checks, digests, reruns = {}, {}, {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        checks[name + "_panel"] = canonical(panel) == canonical(
            load(f"theory224-{name}-computation-panel.json"))
        checks[name + "_result"] = canonical(result) == canonical(load(f"theory224-{name}.json"))
        checks[name + "_digest"] = valid_digest(load(f"theory224-{name}.json"))
        digests[name] = result["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.RelativeBoundary224.descends_comp",
        "EnvLean.RelativeBoundary224.top_quotient_subsingleton",
        "EnvLean.PlanarCorner224.corner_idempotent",
        "EnvLean.PlanarCorner224.finite_corner_is_not_analytic_completion",
        "EnvLean.CoxeterPositivity224.qFive_at_four",
        "EnvLean.CoxeterPositivity224.fixed_four_all_degree_claim_fails",
        "EnvLean.HaloAuthority224.proposal_preserves_obligations",
        "EnvLean.HaloAuthority224.fifteen_hard_obligations",
        "EnvLean.Theory224Kernel.promotion_firewall",
    }
    p4 = next(row for row in reruns["boundary"]["parameters"] if row["value"] == "4")
    d3 = next(row for row in p4["correction_objects"] if row["degree"] == 3)
    d4 = next(row for row in p4["correction_objects"] if row["degree"] == 4)
    literature = reruns["literature"]
    checks.update({
        "kernel_witnesses_present": required <= names,
        "boundary_joint_ranks": [d3["joint_image"]["dimension"], d4["joint_image"]["dimension"]]
            == [6, 45],
        "boundary_saturation_fills": p4["operation_saturation"]["global_bounded_quiver"]
            ["terminal_ranks"] == [1, 1, 3, 12, 55],
        "planar_seam_profile": reruns["planar"]["native_planar_relations"]["seam_obstruction"]
            ["rotation-cup-failures"] == 32
            and reruns["planar"]["native_planar_relations"]["seam_obstruction"]
            ["rotation-cap-failures"] == 126
            and reruns["planar"]["native_planar_relations"]["seam_obstruction"]
            ["rotation-cap-ill-typed"] == 2,
        "Coxeter_fixed_failures": reruns["coxeter"]["fixed_type_A_even_NC"]
            ["smallest_fixed_parameter_failures"][0]["q_m"] == -30,
        "three_masked_routes": all(row["recovered"] for row in reruns["search"]["masked_recovery"]),
        "four_selective_engine_events": len(reruns["engine"]["incremental_events"]) == 4
            and all(row["unchanged_digest_receipt"] for row in reruns["engine"]["incremental_events"]),
        "deep_Kahler_profile": reruns["deep-checks"]["exact"]["kahler"]["sum_block_ranks"] == [6, 8],
        "deep_Lie_transfer": reruns["deep-checks"]["exact"]["lie"]["invariant_augmentation_gcd"] == 4
            and all(reruns["deep-checks"]["exact"]["lie"]["transfer_equivariant"]),
        "fifteen_hard_obligations_unchanged": reruns["halo-live"]["hard_obligations"] == 15
            and not reruns["halo-live"]["hard_discharges"],
        "all_literature_hashes_current": all(row["source_sha256"] == file_digest(
            ROOT.parent / row["source_path"]) for row in literature["cards"]),
        "manual_thirty_one": reruns["adjudication"]["manual_count"] == 31,
        "all_artifacts_no_auto_promotion": all(row["automatic_promotions"] == 0
            for row in reruns.values()),
    })
    if not all(checks.values()):
        raise CheckError(f"deterministic replay mismatch: {checks}")
    return seal({
        "schema": "Theory224-deterministic-replay-v2",
        "checks": checks, "artifact_digests": digests,
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": (
            "same-code deterministic replay, source-hash checks, independently implemented "
            "Kahler/B2 deep arithmetic, and selective Lean sanity lemmas; not an independent "
            "reconstruction or formalization of the Sage matrices or analytic claims"),
    })


def build(write=False):
    lean = lean_receipt(); rebuilt = reconstruction(lean)
    result = seal({
        "schema": "Theory224-checker-suite-v2",
        "Lean": lean["digest"], "reconstruction": rebuilt["digest"],
        "declaration_count": lean["declaration_count"],
        "reconstruction_check_count": len(rebuilt["checks"]),
        "automatic_promotions": 0,
    })
    checks = {
        "five_selective_formal_modules": len(lean["sources"]) == 5,
        "substantial_declaration_export": lean["declaration_count"] >= 35,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "at_least_fifty_deterministic_checks": len(rebuilt["checks"]) >= 50,
        "all_reconstruction_checks": all(rebuilt["checks"].values()),
        "zero_historical_replays": rebuilt["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-lean-build-receipt.json", lean)
        write_json(ROOT / "theory224-deterministic-replay.json", rebuilt)
        write_json(ROOT / "theory224-checkers.json", result)
        write_json(ROOT / "theory224-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "declarations": result["declaration_count"],
                      "reconstruction_checks": result["reconstruction_check_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
