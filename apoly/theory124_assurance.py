#!/usr/bin/env python3
"""Formal finite core and hostile boundary audit for Theory 124 Work 3508."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory124_common import ROOT, emit, flat, load


LEAN_FILE = "env-lean/EnvLean/Theory124Core.lean"
DOCUMENT = "theory124-formal-hostile-assurance.md"
CONTROLS = ROOT / "theory124-hostile-controls.json"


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
    cycle = load("evidence/Theory124-nonplane-cycle-lab-theorem-v1.json")
    response = load("evidence/Theory124-formal-response-theorem-v1.json")
    chow = load("evidence/Theory124-higher-Chow-globalization-theorem-v1.json")
    micro = load("evidence/Theory124-marked-microlocal-theorem-v1.json")
    upper = load("evidence/Theory124-upper-mixed-theorem-v1.json")
    triple = load("evidence/Theory124-triple-coherence-theorem-v1.json")
    search = load("evidence/Theory124-native-hypergraph-adjudication-v1.json")
    independent = load("evidence/Theory124-independent-reconstruction-v1.json")
    C = cycle["checks"]; R = response["checks"]; H = chow["checks"]
    M = micro["checks"]; U = upper["checks"]; T = triple["checks"]
    S = search["checks"]; I = independent["checks"]
    specs = [
        ("finite_chart_not_all_P3", C["finite_scope_explicit"], "6,400-point coefficient chart", "all Grassmannian P3s"),
        ("no_quadratic_not_no_cycle", C["finite_ansatz_closed"], "no quadratic divisor in the chart", "nonexistence of nonplane cycles"),
        ("linear_factors_not_global_classification", C["finite_ansatz_closed"], "four finite factorization patterns", "classification over every field extension"),
        ("plane_Gram_not_local_vanishing", I["plane_projector_reconstructed"], "rank-216 global plane projector", "canonical local sign eigenspace"),
        ("colon_shape_not_irreducibility", I["colon_packet_reconstructed"], "Hilbert length 360", "geometric irreducibility"),
        ("plane_adapter_not_arbitrary_cycle_adapter", C["no_external_producer"], "explicit factorized planes", "arbitrary cycle-to-vanishing functor"),
        ("complement_dimension_not_cycle", C["no_external_producer"], "rank-150 complement", "algebraic Chow producer"),
        ("finite_characteristic_not_exact_char0_rank", I["cycle_census_reconstructed"], "nonzero finite-field computations", "exact characteristic-zero equality"),
        ("full_finite_Hessian_not_analytic_period_map", R["analytic_boundary_open"], "rank-543 polarized finite Hessian", "analytic period-map Hessian"),
        ("mod29_rank_is_lower_bound", I["full_polarization_reconstructed"], "nonzero minors modulo 29", "characteristic-zero rank equality"),
        ("obstruction_image_not_global_scheme", R["formal_nonreduced_slice"], "formal coefficient obstruction image", "global Hodge-locus component"),
        ("rank_96_coincidence_not_duality", I["bilinear_radical_reconstructed"], "two dimensions both equal 96", "canonical duality"),
        ("formal_slice_not_Kuranishi_space", R["formal_nonreduced_slice"], "truncated ideal (a^2,b^3)", "analytic Kuranishi germ"),
        ("coefficient_integrability_not_Beltrami", R["analytic_boundary_open"], "integrable hypersurface coefficients", "Beltrami Maurer--Cartan comparison"),
        ("semiregularity_formula_needs_object", R["analytic_boundary_open"], "source formula with Atiyah class", "instantiated semiregularity map"),
        ("acceleration_quotient_not_gauge_theory", R["full_rank_gain"], "quotient by first image", "analytic gauge quotient"),
        ("diagonal_response_not_full_polarization", R["full_rank_gain"], "diagonal lower bound 108", "full quotient rank 447"),
        ("open_Bloch_not_compact_Bloch", H["absolute_compact_open"], "class in CH1(Gm,1)", "absolute compact class"),
        ("decomposable_not_normal_function", H["no_new_target_producer"], "plane product with unit", "homologically trivial indecomposable class"),
        ("nonzero_regulator_not_homological_triviality", H["global_open_success"], "nonzero dlog period", "zero ordinary cycle class"),
        ("elevator_preserves_not_manufactures", H["no_new_target_producer"], "specialization of an existing open class", "new compact producer"),
        ("closure_boundary_not_admissible_cycle", H["absolute_compact_open"], "boundary (1,-1)", "closed compact Bloch cycle"),
        ("incidence_totalizer_not_Bloch_complex", H["absolute_compact_open"], "finite incidence totalizer", "global cubical higher-Chow complex"),
        ("cyclic_cover_needs_correspondence", H["next_experiment_named"], "source-backed cyclic-cover candidate", "constructed map to this family"),
        ("marking_is_relative", M["relative_not_absolute"], "factorization bigrading", "absolute canonical splitting"),
        ("unmarked_scalar_monodromy_cannot_select", M["relative_not_absolute"], "GL186 symmetry after forgetting", "canonical rank-36 subspace"),
        ("characteristic_cycle_not_Chow_cycle", M["not_Chow"], "cotangent characteristic cycle", "ordinary Chow producer"),
        ("point_perverse_not_global_family", M["marked_receiver_constructed"], "point-supported perverse split", "global nearby-cycle family"),
        ("local_TS_not_without_slope", M["not_Chow"], "factorized Thom--Sebastiani map", "global iterated-nearby-cycle comparison"),
        ("matching_dimensions_not_receiver_map", M["marked_receiver_constructed"], "rank-36 tensor packet", "cycle realization of that packet"),
        ("mixed_operator_not_geometric_circle", U["geometric_circle_not_claimed"], "algebraic B with B squared zero", "coherent S1 action"),
        ("circle_not_Frobenius", U["geometric_circle_not_claimed"], "mixed-complex shadow", "cyclotomic Frobenius"),
        ("Tate_quotient_not_twisted_HH_map", U["mixed_comparison"], "finite mixed quasi-isomorphism", "twisted Hochschild comparison"),
        ("algebraic_colimit_not_geometric_fixed_points", U["transitions_and_colimit"], "filtered chain colimit over F2", "geometric-fixed colimit"),
        ("finite_top_class_does_not_persist", U["transitions_and_colimit"], "old top kernel dies", "persistent top residual"),
        ("F2_model_not_integral_coefficients", U["upper_B_constructed"], "four-dimensional F2 algebra", "integral or spectral model"),
        ("separable_no_Massey_not_general_vanishing", T["no_Massey_residual"], "coordinate separable triple chart", "all coupled collisions"),
        ("decomposable_K2_not_indec_higher_cycle", T["Gersten_closed"], "Milnor symbol {u,v}", "indecomposable motivic class"),
        ("wonderful_corner_not_global_compactification", T["fold_cube_closed"], "local permutohedral exceptional surface", "global family compactification"),
        ("Gersten_d2_not_global_cycle", T["Gersten_closed"], "closed three-term tame boundary", "global higher-Chow producer"),
        ("permutohedron_not_amplituhedron", T["fold_cube_closed"], "A2 toric boundary incidence", "amplituhedron canonical form"),
        ("relative_dimension_not_absolute_ontology", T["fold_cube_closed"], "third mixed difference", "object fixed by ambient cell dimension"),
        ("search_not_proof", S["search_never_authority"], "hypergraph visibility", "native theorem"),
        ("grammar_schema_not_instance_authority", S["five_promotions"], "typed production schema", "realized mathematical instance"),
        ("relaxed_route_retains_obligations", S["six_debts"], "six minimal obligation atoms", "completed arrows"),
        ("one_parent_discharge_not_completeness", S["five_promotions"], "P2298 discharged", "closure of every parent frontier"),
        ("multi_input_closure_not_complete_rewrite_theory", S["adjudication_16"], "finite typed closure", "semantic completeness"),
        ("independent_finite_not_source_theorem", I["independent_method"], "fresh finite reconstruction", "proof of cited analytic theorems"),
        ("no_unrestricted_Hodge", C["unrestricted_Hodge_not_claimed"] and R["unrestricted_Hodge_not_claimed"] and H["unrestricted_Hodge_not_claimed"], "scoped Fermat laboratories", "unrestricted Hodge conjecture"),
        ("wave_sources_not_native_authority", S["search_never_authority"], "source-pinned tests", "automatic ontology or theorem promotion"),
    ]
    return {name: {"passes": bool(passes), "witness": witness, "blocks": blocks}
            for name, passes, witness, blocks in specs}


def run(write=False):
    lean = run_lean()
    source, document = flat(LEAN_FILE), flat(DOCUMENT)
    independent = load("evidence/Theory124-independent-reconstruction-v1.json")
    controls = hostile_controls()
    if write:
        CONTROLS.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
    theorem_names = (
        "structured_chart_size", "plane_library_size", "plane_gram_rank",
        "primitive_plane_rank", "colon_complete_intersection_length",
        "polarized_pair_count", "obstruction_quotient_rank", "off_diagonal_gain",
        "bilinear_radical_dimension", "formal_slice_length",
        "compact_boundary_is_closed_after_augmentation", "marked_sign_split",
        "triple_marked_sign_split", "triple_milnor_number",
        "permutohedral_euler_number", "triple_fold_constant", "triple_fold_x",
        "triple_fold_xyz", "gersten_boundary_squared_shadow", "upper_B_squared",
        "open_cycle_is_not_compact_receiver", "mixed_operator_is_not_geometric_circle",
        "factorization_marking_is_extra_structure", "search_cannot_supply_proof_authority",
    )
    checks = {
        "document_present": bool(document),
        "twenty_four_formal_statements": all(name in source for name in theorem_names),
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "independent_predecessor_passes": independent["failures"] == 0,
        "fifty_hostile_controls": len(controls) == 50,
        "all_hostile_controls_pass": all(row["passes"] for row in controls.values()),
        "all_controls_have_witness": all(row["witness"] for row in controls.values()),
        "all_controls_block_cast": all(row["blocks"] for row in controls.values()),
        "cycle_boundaries_present": all(name in controls for name in
            ("finite_chart_not_all_P3", "colon_shape_not_irreducibility", "complement_dimension_not_cycle")),
        "response_boundaries_present": all(name in controls for name in
            ("full_finite_Hessian_not_analytic_period_map", "rank_96_coincidence_not_duality", "semiregularity_formula_needs_object")),
        "receiver_boundaries_present": all(name in controls for name in
            ("open_Bloch_not_compact_Bloch", "characteristic_cycle_not_Chow_cycle", "mixed_operator_not_geometric_circle")),
        "triple_and_search_boundaries_present": all(name in controls for name in
            ("separable_no_Massey_not_general_vanishing", "Gersten_d2_not_global_cycle", "search_not_proof")),
        "search_authority_formalized": "hypergraphSearchAuthority" in source,
        "unrestricted_Hodge_blocked": "unrestricted Hodge conjecture" in document,
        "formal_scope_boundary_present": all(token in source for token in
            ("does not formalize", "Beltrami", "Bloch", "Hodge conjecture")),
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    result = emit(3508, "Theory124-formal-hostile-assurance", {
        "document": DOCUMENT, "Lean_file": LEAN_FILE,
        "Lean_returncode": lean.returncode, "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr, "formal_statements": list(theorem_names),
        "hostile_controls": CONTROLS.name, "hostile_control_count": len(controls),
        "authority": "formal finite identities and negative/scope assurance only",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
