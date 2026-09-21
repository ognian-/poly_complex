#!/usr/bin/env python3
"""Deterministic replay and selective Lean export for Theory225."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from theory225_adjudication import build as build_adjudication
from theory225_common import ROOT, canonical, file_digest, finalize_panel, load, seal, valid_digest, write_json
from theory225_coxeter import build as build_coxeter
from theory225_engine import build as build_engine
from theory225_halo_live import build as build_halo_live
from theory225_halo_registry import build as build_halo_registry
from theory225_harmonic import build as build_harmonic
from theory225_literature import build as build_literature
from theory225_metric import build as build_metric
from theory225_planar_local import build as build_planar
from theory225_review import build as build_review
from theory225_search import build as build_search
from theory225_synthesis import build as build_synthesis


MODULE_PATHS = (
    "env-lean/EnvLean/MetricShape225.lean",
    "env-lean/EnvLean/HarmonicReceiver225.lean",
    "env-lean/EnvLean/CoxeterBuilding225.lean",
    "env-lean/EnvLean/HaloAuthority225.lean",
    "env-lean/EnvLean/Theory225Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
BUILDERS = {
    "metric": build_metric, "harmonic": build_harmonic, "coxeter": build_coxeter,
    "planar-local": build_planar, "literature": build_literature,
    "halo-registry": build_halo_registry, "search": build_search, "engine": build_engine,
    "halo-live": build_halo_live, "adjudication": build_adjudication,
    "review": build_review, "synthesis": build_synthesis,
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
        if row.get("record") == "theory225_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory225_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise CheckError("malformed Theory225 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory225Export.lean"])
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
        "schema": "Theory225-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build", "./lean-env.sh lake env lean Theory225Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "scope": "reusable algebraic kernels and exact profiles; Sage matrices, analytic claims, and chronology are not kernel-checked",
        "authority": "successful default build, audited sources, and elaborated environment export",
    })


def reconstruction(lean):
    checks, digests, reruns = {}, {}, {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        checks[name + "_panel"] = canonical(panel) == canonical(load(f"theory225-{name}-computation-panel.json"))
        checks[name + "_result"] = canonical(result) == canonical(load(f"theory225-{name}.json"))
        checks[name + "_digest"] = valid_digest(load(f"theory225-{name}.json"))
        digests[name] = result["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.MetricShape225.two_distinct_cups_not_simultaneously_constant",
        "EnvLean.MetricShape225.pinchingExcess_positive",
        "EnvLean.HarmonicReceiver225.source_residual_is_negative_relation_energy",
        "EnvLean.HarmonicReceiver225.target_residual_is_Leibniz_boundary",
        "EnvLean.HarmonicReceiver225.reverse_leakage_homology",
        "EnvLean.CoxeterBuilding225.rank_order_erasure_is_hostile",
        "EnvLean.CoxeterBuilding225.order_two_building_profile",
        "EnvLean.HaloAuthority225.fifteen_hard_obligations_remain",
        "EnvLean.Theory225Kernel.promotion_firewall",
    }
    metric, harmonic = reruns["metric"], reruns["harmonic"]
    coxeter, planar = reruns["coxeter"], reruns["planar-local"]
    literature = reruns["literature"]
    checks.update({
        "kernel_witnesses_present": required <= names,
        "pure_normal_all_degree": "every degree" in metric["shape_tensor"][
            "all_degree_pure_normal_theorem"]["statement"],
        "two_slot_obstruction_10_11": list(metric["simultaneous_slot_obstruction"][
            "linear_systems"]["two_distinct_slots"].values()) is not None
            and metric["simultaneous_slot_obstruction"]["linear_systems"]["two_distinct_slots"][
                "coefficient_rank"] == 10
            and metric["simultaneous_slot_obstruction"]["linear_systems"]["two_distinct_slots"][
                "augmented_rank"] == 11,
        "pseudo_metric_control_explicit": "x=5/2" in metric["all_degree_positive_direct_system"][
            "geometric_scope_note"],
        "harmonic_profile": harmonic["relation_hodge_receiver"]["harmonic_dimensions"] == [6, 51],
        "reverse_leakage_profile": harmonic["reverse_leakage_cone"]["stack_rank"] == 37
            and harmonic["reverse_leakage_cone"]["two_term_homology"] == [14, 5],
        "slotwise_claim_corrected": "No cross-slot equality is asserted" in harmonic[
            "compressed_common_arrows"]["theorem"],
        "integral_and_localized_B2": coxeter["B2_integral_mapping_cone"]["homology"]
            == ["C4", "Z", "0", "0"]
            and coxeter["stabilizer_normalized_comparison"]["coefficient_ring"].startswith("Z[1/2]"),
        "building_relative_formula": all(row["relative_apartment_rank"] == row["q"] ** 4 - 1
            for row in coxeter["thick_building_residual"]["finite_rows"]),
        "general_cone_guarded": "conditional_cone_guard" in coxeter["thick_building_residual"],
        "planar_exact_profile": [planar["baseline"][key] for key in (
            "reachable_configurations", "oriented_relation_edges", "critical_two_choice_pairs",
            "joinable_critical_pairs", "unjoinable_critical_pairs", "strict_one_step_diamonds")]
            == [5356, 5642, 1124, 1066, 58, 436],
        "two_literature_consumptions": literature["consumption_summary"]["consumed"]
            == ["W30-C001", "W30-C004"],
        "wave_source_hashes_current": all(row["source_sha256"] == file_digest(ROOT.parent / row["source_path"])
            for row in literature["wave30_cards"]),
        "three_remote_source_hashes_well_formed": all(re.fullmatch(r"[0-9a-f]{64}", row[
            "remote_source_observation"]["archive_sha256"]) for row in literature["coxeter_primary_sources"]),
        "five_selective_engine_events": len(reruns["engine"]["incremental_events"]) == 5
            and all(row["unchanged_digest_receipt"] for row in reruns["engine"]["incremental_events"]),
        "three_masks_are_calibration": all(row["recovered"] for row in reruns["search"]["masked_recovery"])
            and all(row["conclusion_class"] == "visibility/macro-alias calibration"
                for row in reruns["adjudication"]["adjudications"] if row["source"] == "masked-calibration"),
        "frozen_v2_manifest": load("benchmark-clients/manifest-v2.json")["digest"]
            == "55cee5737b3ace9a63b86493d5f5ffdee01cb906683b1d16f62bd73dd815491f",
        "four_clean_conditioned_roles": all("conditioned_clean" in load(load(ptr["path"])[
            "conditioned_packet"]["path"])["agent_instance"] for ptr in reruns["halo-live"][
                "sentinel_deltas"].values()),
        "fifteen_hard_obligations_unchanged": reruns["halo-live"]["hard_obligations"] == 15
            and not reruns["halo-live"]["hard_discharges"],
        "manual_adjudication_count": reruns["adjudication"]["manual_count"] == 30,
        "review_no_open_blockers": not reruns["review"]["blocking_open"],
        "all_artifacts_no_auto_promotion": all(row["automatic_promotions"] == 0 for row in reruns.values()),
    })
    if not all(checks.values()):
        raise CheckError(f"deterministic replay mismatch: {checks}")
    return seal({
        "schema": "Theory225-deterministic-replay-v1", "checks": checks,
        "artifact_digests": digests, "historical_work_replays": 0,
        "automatic_promotions": 0,
        "authority": "same-code deterministic replay, current source hashes, exact hostile controls, and selective Lean kernels; not independent reconstruction of every finite matrix",
    })


def build(write=False):
    lean = lean_receipt(); rebuilt = reconstruction(lean)
    result = seal({
        "schema": "Theory225-checker-suite-v1", "Lean": lean["digest"],
        "reconstruction": rebuilt["digest"], "declaration_count": lean["declaration_count"],
        "reconstruction_check_count": len(rebuilt["checks"]), "automatic_promotions": 0,
    })
    checks = {
        "five_selective_formal_modules": len(lean["sources"]) == 5,
        "one_hundred_eighty_one_declarations": lean["declaration_count"] == 181,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "at_least_fifty_deterministic_checks": len(rebuilt["checks"]) >= 50,
        "all_reconstruction_checks": all(rebuilt["checks"].values()),
        "zero_historical_replays": rebuilt["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-lean-build-receipt.json", lean)
        write_json(ROOT / "theory225-deterministic-replay.json", rebuilt)
        write_json(ROOT / "theory225-checkers.json", result)
        write_json(ROOT / "theory225-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "declarations": result["declaration_count"],
                      "reconstruction_checks": result["reconstruction_check_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
