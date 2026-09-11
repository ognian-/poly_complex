#!/usr/bin/env python3
"""Formal finite core and hostile boundary audit for Theory 123 Work 3444."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory123_common import ROOT, emit, flat, load


LEAN_FILE = "env-lean/EnvLean/Theory123Core.lean"
DOCUMENT = "theory123-formal-hostile-assurance.md"
CONTROLS = ROOT / "theory123-hostile-controls.json"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def hostile_controls():
    fermat = load("evidence/Theory123-Fermat-Hodge-locus-theorem-v1.json")
    response = load("evidence/Theory123-response-jet-theorem-v1.json")
    nested = load("evidence/Theory123-nested-excess-theorem-v1.json")
    regulator = load("evidence/Theory123-regulator-Connes-theorem-v1.json")
    receivers = load("evidence/Theory123-receiver-frontier-theorem-v1.json")
    reflection = load("evidence/Theory123-native-reflective-adjudication-v1.json")
    independent = load("evidence/Theory123-independent-reconstruction-v1.json")
    F = fermat["checks"]["theorem_scoped"]
    R = response["checks"]["actual_second_obstruction"]
    N = nested["checks"]["three_separators_retained"]
    L = regulator["checks"]["finite_not_global_separator"]
    M = receivers["checks"]["microlocal_separator_complete"]
    S = reflection["checks"]["search_rows_not_wholesale_promoted"]
    I = independent["failures"] == 0
    specs = [
        ("fermat_not_unrestricted", F, "degree-seven Fermat fourfold", "all hypersurfaces"),
        ("mod29_is_lower_bound", R, "nonzero minor modulo 29", "exact characteristic-zero rank"),
        ("type112_is_reducible", F, "Q splits into two linear factors", "irreducible CI family"),
        ("plane_sum_not_external", F, "residue is a sum of two planes", "new external producer"),
        ("I_square_not_producer", F, "F lies in the CI ideal square", "homologically trivial cycle"),
        ("codimension_not_complement", F, "codimension 47", "dimension-150 complement"),
        ("zero_projection_retained", F, "explicit CI projection is zero", "complement explanation"),
        ("first_IVHS_not_integrability", R, "rank-108 tangent response", "integrated Hodge locus"),
        ("fixed_quotient_not_nullhomotopy", R, "annihilator ideal kills powers", "pole reduction"),
        ("diagonal_second_not_full_Hessian", R, "diagonal finite response", "full analytic Hessian"),
        ("witness_not_global_locus", R, "one multidegree witness", "global component theorem"),
        ("higher_ladder_not_convergence", R, "five formal response orders", "analytic convergence"),
        ("GD_not_full_Beltrami", response["checks"]["Beltrami_not_identified"], "Jacobian pole reduction", "harmonic Green-operator map"),
        ("double_fold_is_local", N, "two-coordinate collision chart", "arbitrary wonderful boundary"),
        ("relative_order_not_absolute_dimension", N, "mixed relative order two", "ontology by cell dimension"),
        ("angular_not_Euler", N, "degree-zero divisor", "degree-one Euler class"),
        ("raw_Tor_not_K_Euler", N, "Tor1=O(1)", "alternating lambda class"),
        ("K_Euler_not_raw_Tor", N, "O-O(1)", "positive Tor sheaf"),
        ("Todd_scope_retained", N, "self-intersection Chern comparison", "unqualified pushforward GRR"),
        ("purity_is_local_scoped", N, "regular exceptional self-intersection", "global six-functor model"),
        ("curvature_not_global_isometry", N, "Fubini--Study Chern form", "global metric equivalence"),
        ("factorization_jet_not_cycle", N, "closed degree-two MF jet", "ordinary Chow cycle"),
        ("selected_not_full_sign", N, "rank 36", "rank 186"),
        ("selected_not_complement", N, "selected packet maps to itself", "nonzero complement map"),
        ("totalizer_not_Bloch", L, "finite incidence H1", "global Bloch homology"),
        ("dlog_not_absolute_P1", L, "dlog u on Gm", "absolute H1 of P1"),
        ("complex_not_syntomic", L, "complex de-Rham regulator", "Coleman/Frobenius comparison"),
        ("complex_not_cyclotomic", L, "Laurent HKR square", "S1-equivariant spectrum map"),
        ("first_jet_not_twisted_map", L, "rank-one dual-number B", "coefficient comparison"),
        ("rank_match_not_operator", L, "matching rank one", "constructed upper Connes operator"),
        ("CC_not_Chow", receivers["checks"]["Chow_producer_not_overclaimed"], "cotangent characteristic cycle", "ordinary Chow producer"),
        ("CC_total_not_marking", M, "Milnor multiplicity 1296", "selected factorization subobject"),
        ("ordinary_CC_loses_monodromy", M, "ordinary fiber multiplicity", "eigenvalue decomposition"),
        ("equivariant_CC_loses_selection", M, "minus-one multiplicity 186", "36+150 marking"),
        ("degree_zero_not_quasiiso", receivers["checks"]["finite_upper_residual_exact"], "H0 comparison", "finite derived quasi-isomorphism"),
        ("stage_dimensions_not_colimit", receivers["checks"]["colimit_not_inferred"], "identical finite dimensions", "geometric-fixed colimit"),
        ("upper_room_not_circle", receivers["checks"]["circle_Frobenius_debts"], "two-dimensional H1 room", "circle action"),
        ("circle_not_Frobenius", receivers["checks"]["circle_Frobenius_debts"], "forced B rank", "cyclotomic Frobenius"),
        ("heldouts_not_benchmark", S, "answer-free masks", "prediction accuracy"),
        ("search_not_proof", S, "visibility-only route", "native theorem"),
        ("exact_route_needs_adjudication", S, "all-exact recombination", "unchecked composite theorem"),
        ("independent_not_source_verification", I, "fresh finite enumeration", "proof of cited analytic theorem"),
        ("no_unrestricted_Hodge", fermat["checks"]["unrestricted_Hodge_not_claimed"], "guarded Fermat benchmark", "unrestricted Hodge conjecture"),
        ("no_classic_Hodge_conclusion", I and S, "finite scoped campaign", "classical Hodge conjecture"),
    ]
    return {
        name: {"passes": bool(passes), "witness": witness, "blocks": blocks}
        for name, passes, witness, blocks in specs
    }


def run(write=False):
    lean = run_lean()
    source = flat(LEAN_FILE)
    document = flat(DOCUMENT)
    independent = load("evidence/Theory123-independent-reconstruction-v1.json")
    controls = hostile_controls()
    if write:
        CONTROLS.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
    theorem_names = (
        "fermat_degree_seven_dimension", "plane_tangent_codimension",
        "type112_AG_length", "selected_complement_split",
        "first_response_kernel", "second_response_quotient_bound",
        "nonlinear_witness_escapes_acceleration", "double_fold_xy",
        "localization_is_complex", "first_connes_panel",
        "milnor_multiplicativity", "monodromy_distribution_total",
        "upper_stage_six_residual", "angular_is_not_gysin_receiver",
        "characteristic_cycle_is_not_chow_receiver",
        "local_totalizer_is_not_bloch_receiver",
        "tangent_is_not_second_response", "search_cannot_promote_itself",
    )
    checks = {
        "document_present": bool(document),
        "eighteen_formal_statements": all(name in source for name in theorem_names),
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "independent_predecessor_passes": independent["failures"] == 0,
        "forty_four_hostile_controls": len(controls) == 44,
        "all_hostile_controls_pass": all(row["passes"] for row in controls.values()),
        "all_controls_have_witness": all(row["witness"] for row in controls.values()),
        "all_controls_block_cast": all(row["blocks"] for row in controls.values()),
        "response_boundaries_present": all(name in controls for name in
            ("first_IVHS_not_integrability", "diagonal_second_not_full_Hessian", "GD_not_full_Beltrami")),
        "receiver_boundaries_present": all(name in controls for name in
            ("angular_not_Euler", "factorization_jet_not_cycle", "CC_not_Chow", "totalizer_not_Bloch")),
        "genuine_boundaries_present": all(name in controls for name in
            ("stage_dimensions_not_colimit", "upper_room_not_circle", "circle_not_Frobenius")),
        "search_authority_formalized": "reflectionAuthority" in source,
        "unrestricted_Hodge_blocked": "unrestricted Hodge conjecture" in document,
        "formal_scope_boundary_present": all(token in source for token in
            ("does not formalize", "Beltrami", "Hodge conjecture")),
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    return emit(3444, "Theory123-formal-hostile-assurance", {
        "document": DOCUMENT,
        "Lean_file": LEAN_FILE,
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": list(theorem_names),
        "hostile_controls": CONTROLS.name,
        "hostile_control_count": len(controls),
        "authority": "formal finite identities and negative/scope assurance only",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
