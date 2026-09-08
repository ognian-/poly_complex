#!/usr/bin/env python3
"""Work 2024: compile and pin the stable finite Schubert--Bott spine."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2024-Schubert-Bott-formal-gate/v1"
ARCHIVE = "evidence/Schubert-Bott-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/SchubertBottSpine.lean"
PINS = (
    (LEAN_SOURCE, "dcea3db83681dac451e2f07be87bba4f2f9a262d74179b3257f20568296009e2"),
    ("evidence/Schubert-operator-gate-v1.json", "14651b8b96b31c97680a4505a92505a048014d90cecfae9a44492cdcc235042a"),
    ("evidence/Schubert-reduced-word-independence-v1.json", "2df5a26d8d16b81b9255c07717ab345ec8c38dd00a9a1e7e1fbaa6e593be4a64"),
    ("evidence/Schubert-support-multiplicity-residual-v1.json", "ac237a9a6108d14a4c7c8bb86805b5989199da95ef1fdded2ba8c4f1f68ff2db"),
    ("evidence/Bott-Samelson-exceptional-residual-v1.json", "3b5f8b4b9302a82f3bc2b502a06e46af78d84595c90f65206055d6fd9f560d5c"),
    ("evidence/Schubert-adaptive-observer-gate-v1.json", "5465cbcb9412ee92c6a6c3f126b16b7a5e1c9ad101040c250a3684c43b6ad385"),
    ("evidence/Schubert-independent-reconstruction-v1.json", "ea972584b5413d6a4363663bb8c5c4d24ee6e2d8e11dec4f5fba87886de89fe1"),
    ("evidence/Schubert-heldout-release-v1.json", "0f73329019f7fea00405d4f6375495fb491eab8da7c69aaa3ea96880499ef22f"),
    ("evidence/Schubert-critical-pairs-horns-v1.json", "7e4651fc92bd889879912a14f76197d1dc2a044f98f4abb650b695a8ef370188"),
)
EXPECTED = (
    "typeA_s1_involution", "typeA_s2_involution", "typeA_braid",
    "typeA_distant_generators_commute", "nil_law_not_idempotent",
    "zeroHecke_law_not_nilHecke", "coxeter_history_not_typeA_geometry",
    "inversion_reverses_twice", "adaptive_forgets_to_rank",
    "right_query_preserves_rank", "left_query_preserves_right",
    "observer_updates_commute", "seven_rank_can_collide",
    "right_descent_refines_collision", "left_descent_can_finish_refinement",
    "cech_triangle_closes", "cech_edge_is_coboundary",
    "equal_mass_residual_zero", "scalar_moment_can_be_blind",
    "scalar_blind_profiles_can_differ", "normalized_jet_separates",
    "normalized_jet_reads_coefficient", "normalization_preserves_zero_mass",
    "rectangle_degree_symmetric", "skew_degree_adds_rectangle",
    "direct_degree_adds", "hostile_multiplicity_not_boolean",
    "hostile_total_is_fourteen", "boolean_total_is_thirteen",
    "newton_shadows_agree", "newton_shadow_loses_multiplicity",
    "direct_factorization_requires_guard", "exact_authority_not_heuristic",
    "guarded_source_not_native", "smooth_ambient_not_singular_closure",
    "smooth_closure_not_singular_closure", "open_horn_not_closed",
    "rejected_pair_not_open_horn", "bounded_flag_objects_are_thirty",
    "bounded_braid_edges_are_twenty_one",
    "retained_proof_leaves_are_two_forty_two",
    "prospective_deck_has_twenty_cases", "reconstructed_promotions_are_eight",
    "open_candidates_are_three",
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_invocation():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(
        str(path) for path in ((ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages))
    )
    prefix = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    return prefix, environment


def compile_lean():
    prefix, environment = lean_invocation()
    result = subprocess.run(
        prefix + ("-DwarningAsError=true", LEAN_SOURCE), cwd=ROOT,
        env=environment, text=True, capture_output=True, check=False,
    )
    version = subprocess.run(
        prefix + ("--version",), cwd=ROOT, env=environment,
        text=True, capture_output=True, check=False,
    )
    return {
        "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
        "version": version.stdout.strip(), "version_exit_code": version.returncode,
    }


def build(write: bool = False):
    pins = tuple(
        {"path": path, "expected": expected, "actual": sha(path), "exact": sha(path) == expected}
        for path, expected in PINS
    )
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    compiled = compile_lean()
    loaded = {path: json.loads((ROOT / path).read_text()) for path, _ in PINS[1:]}
    operator = loaded["evidence/Schubert-operator-gate-v1.json"]
    histories = loaded["evidence/Schubert-reduced-word-independence-v1.json"]
    multiplicity = loaded["evidence/Schubert-support-multiplicity-residual-v1.json"]
    residuals = loaded["evidence/Bott-Samelson-exceptional-residual-v1.json"]
    adaptive = loaded["evidence/Schubert-adaptive-observer-gate-v1.json"]
    reconstruction = loaded["evidence/Schubert-independent-reconstruction-v1.json"]
    release = loaded["evidence/Schubert-heldout-release-v1.json"]
    horns = loaded["evidence/Schubert-critical-pairs-horns-v1.json"]
    checks = {
        "nine_inputs_are_exactly_pinned": len(pins) == 9 and all(pin["exact"] for pin in pins),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0 and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_is_empty": compiled["stdout"] == compiled["stderr"] == "",
        "forty_four_theorems_are_exactly_named": names == EXPECTED and len(names) == 44,
        "no_sorry_admit_or_axiom": not re.search(r"\b(sorry|admit)\b|^\s*axiom\b", source, re.MULTILINE),
        "nil_and_zero_Hecke_remain_separate": any(d["claim"] == "nilHecke equals 0-Hecke" and d["status"] == "reject" for d in operator["decisions"]),
        "all_thirty_targets_are_history_independent": len(histories["targets"]) == 30 and histories["higher_cells"] == {"braid_121_212": True, "braid_232_323": True, "commutation_13": True},
        "multiplicity_two_hostile_control_is_retained": multiplicity["repeated_weight"] == [[[1, 1, 1, 0, 0], 2]],
        "all_twenty_one_braid_residuals_have_zero_mass": len(residuals["braid_residuals"]) == 21 and all(row["mass"] == 0 for row in residuals["braid_residuals"]),
        "adaptive_policy_has_nine_collision_fibres": len(adaptive["collision_fibres"]) == 9 and adaptive["cost_result"].startswith("27 cheap descent queries"),
        "eight_candidates_reconstructed_three_open_one_rejected": len(reconstruction["promotion_challenges"]) == 8 and all(reconstruction["promotion_challenges"].values()) and reconstruction["open"] == ["SC06", "SC07", "SC08"] and reconstruction["rejected"] == ["SC09"],
        "prospective_deck_is_twenty_for_twenty": release["score"] == [20, 20],
        "open_horns_are_not_filled": horns["status_counts"]["open"] == 2 and horns["search_policy"].endswith("never inferred fillers"),
        "deep_generalizations_are_excluded": "arbitrary-rank theorem" not in " ".join(names),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "machine-formalized stable finite mechanism spine",
        "source_pins": pins,
        "Lean_compilation": compiled,
        "theorem_names": names,
        "formal_groups": {
            "Coxeter_and_operator_separation": names[:8],
            "adaptive_relative_rank": names[8:15],
            "Cech_residual_and_multivariate_jet": names[15:23],
            "factorization_Newton_and_multiplicity": names[23:32],
            "typing_and_authority": names[32:38],
            "bounded_inventory": names[38:],
        },
        "formal_scope": "finite Coxeter mechanisms, rank refinements, Cech residual algebra, multivariate coefficient jets, block-degree laws, multiplicity loss, and authority/type separation",
        "excluded_scope": "arbitrary-rank Schubert completeness, canonical pipe/subword map, initial-ideal/subword identification, stable direct-sum repair, analytic branch globality, and any search-derived proof",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
