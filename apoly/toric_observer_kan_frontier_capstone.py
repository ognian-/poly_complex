#!/usr/bin/env python3
"""Work 2148: audit and seal the Toric Observer--Kan Frontier."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2148-toric-observer-Kan-frontier-capstone/v1"
ARCHIVE = "evidence/Toric-observer-Kan-frontier-capstone-v1.json"
THEORY = "theory-100.md"
THEORY_SHA = "0ee306fa594ae151584dcfb0fba61c97e9cb6c232c7ccf29a1d022e9f1daa395"
PINS = {
    "evidence/Toric-observer-Kan-frontier-charter-v1.json": "fa50e46d6597fcde4d80a10f461808b0e526fdc6b6aa5c5728b99c9d20972d88",
    "evidence/Toric-observer-Kan-source-freeze-v1.json": "b3431228b5b54fce0dbb7dd5a937ec09ab959117d7828d87230ee54ec79dc1b7",
    "evidence/Observer-fibre-groupoids-v1.json": "916d514348ae4a2eea814ccd0a62ee8012e1ebbc885061a17b2da239434ed728",
    "evidence/Compositional-observer-isotropy-v1.json": "da9dd2cff9eca25efdc34470e50da027b66629a9e279f67598313ac844405ee5",
    "evidence/Finite-relative-Kan-extensions-v1.json": "ce858991f86c505197d440b8b69a60139e6c634f1705dd276cf08ca03822ebcd",
    "evidence/Relative-Kan-comparison-calculus-v1.json": "cfe821fd1c13cd20b6f4f97d4e8b438f66298852449339354178aa98bfba14cc",
    "evidence/Typed-totalization-packet-v1.json": "92f35cc01a8e4ab731b5afca013b9cbbb01796cc3fb0d217a8655016f35a0c7c",
    "evidence/Rational-cone-saturated-monoid-v1.json": "1a0f1273453ec171ea1e5b9c7212daedb0b0c18401fd9e285bd6d30a3ac25fd1",
    "evidence/Affine-toric-chart-variance-v1.json": "6e50c1d0f8ac99df803927ebef325eb47d7c38a44fa6a25c1890a0c3af45e1c9",
    "evidence/Fan-gluing-laboratory-v1.json": "9a608343adf6e4f807f3e69de274f204d3940f93e168cc96a16089512c276a34",
    "evidence/Toric-morphism-observer-fibres-v1.json": "f373d278cd3b93c6bb0af7958bf866f4b2c3c5d953f95475a46f99083902efdb",
    "evidence/Orbit-cone-object-per-dimension-v1.json": "5136901fad1670d8193331f4f72ef9e0d91b4b8216c8f1436fc4368ef709358d",
    "evidence/Toric-index-stacky-residual-v1.json": "cb9b60a85c4c312b1083629c405acbcbc69006efb8532730516e9783984dd9e7",
    "evidence/Toric-divisor-Cox-packet-v1.json": "8f907dddd4b49e09dbde05859d6856686bf38307e0ee1b94c5e81954191b34b9",
    "evidence/Toric-star-subdivision-fold-v1.json": "a701d48572dc0879ce8dea5a4056871f6dcae86e66b1383ae15971f4fbab02e7",
    "evidence/Toric-ideal-Markov-Graver-refit-v1.json": "36ccb3657dddc0f6692fb2e7e4b662cfd0bd21745f6778ded36d4649493ce123",
    "evidence/Toric-SR-Chow-ETP-bridge-v1.json": "425364e4490bb7e73bb5c3dc6fc0e1290ffe7bbf19b8fb284b54e1d57ba3361a",
    "evidence/Associahedral-GKZ-toric-Kahler-v1.json": "abd035017e976a058b33f8ad6259996043e5d5f85f7068a100c1bde77caa13c3",
    "evidence/Complex-torus-log-factorization-groupoid-v1.json": "35562b4adf1bb5d5e248444b5ec4480621f7a6f399514e57514f4823b574977e",
    "evidence/R03-orbit-factorization-gate-v1.json": "bd9f8edd367d2495d414b673a559afd5a085d1184a07b2fbd87bf19e205e1ca7",
    "evidence/Padic-torus-residual-tower-v1.json": "35da580301e8e9278fd64dad263752a4aab120317d11e2104666625812d6e609",
    "evidence/R11-padic-monomial-fold-gate-v1.json": "8e97720e5e8df331530140772b636e5f8f029c1caf9b1725ae86bb83bc6386a2",
    "evidence/Work2-relative-Kan-native-filler-v1.json": "a60b497774e6592a33dfdb3315bb6a7c89706ef97f3b0eed562a646cda254a48",
    "evidence/BGP-outside-incidence-relative-Kan-v1.json": "d906fdf3ea9f003ce89ee6b7b7014265323ffcbdfb9d2da4fd87b8f9ffe96d60",
    "evidence/Intrinsic-EML-logarithmic-jets-v1.json": "7d9876222f61bf4f48f5af46c7c3e9119954866a0adaa7c02bea35d0070489f7",
    "evidence/Observer-Kan-toric-synthesis-v1.json": "383462fc900ed92116b1de1535ba42dce55d0b5bee10752492637c535e4be48e",
    "evidence/Toric-observer-Kan-prospective-queries-v1.json": "e16d83b2bcee6159d169968ab389f4bb40ab5ba9bb906a4201d5d66286f68ae0",
    "evidence/Toric-observer-Kan-blind-search-v1.json": "4bec95284a85be8777d256d97d8dc04f9d56eb3874a2a844cc96947e12f1c896",
    "evidence/Toric-observer-Kan-independent-reconstruction-v1.json": "50b97d2547d96b50edfea12f13b05609d0077be11f771d8d71ff1241a53a46b4",
    "evidence/Toric-observer-Kan-formal-gate-v1.json": "679aa80e62d40c0fce80210112f2341573da1abfd677838c4ac9a6817912596f",
    "evidence/Toric-observer-Kan-promoted-grammar-v1.json": "b5b1676348c3a30284739b6029d04717c04ec13a5cca032e0b0f45c9ddb0bc69",
    "evidence/Toric-observer-Kan-promoted-atlas-v1.json": "bdbc8579ad18c4fe433470a83310f8771fe1aa428590b4147acef53049c8f60e",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    observer = receipts["evidence/Observer-fibre-groupoids-v1.json"]
    composition = receipts["evidence/Compositional-observer-isotropy-v1.json"]
    kan = receipts["evidence/Finite-relative-Kan-extensions-v1.json"]
    comparison = receipts["evidence/Relative-Kan-comparison-calculus-v1.json"]
    packet = receipts["evidence/Typed-totalization-packet-v1.json"]
    cone = receipts["evidence/Rational-cone-saturated-monoid-v1.json"]
    chart = receipts["evidence/Affine-toric-chart-variance-v1.json"]
    fan = receipts["evidence/Fan-gluing-laboratory-v1.json"]
    morphism = receipts["evidence/Toric-morphism-observer-fibres-v1.json"]
    orbit = receipts["evidence/Orbit-cone-object-per-dimension-v1.json"]
    index = receipts["evidence/Toric-index-stacky-residual-v1.json"]
    cox = receipts["evidence/Toric-divisor-Cox-packet-v1.json"]
    subdivision = receipts["evidence/Toric-star-subdivision-fold-v1.json"]
    toric_ideal = receipts["evidence/Toric-ideal-Markov-Graver-refit-v1.json"]
    sr = receipts["evidence/Toric-SR-Chow-ETP-bridge-v1.json"]
    gkz = receipts["evidence/Associahedral-GKZ-toric-Kahler-v1.json"]
    complex_log = receipts["evidence/Complex-torus-log-factorization-groupoid-v1.json"]
    r03 = receipts["evidence/R03-orbit-factorization-gate-v1.json"]
    padic = receipts["evidence/Padic-torus-residual-tower-v1.json"]
    r11 = receipts["evidence/R11-padic-monomial-fold-gate-v1.json"]
    work2 = receipts["evidence/Work2-relative-Kan-native-filler-v1.json"]
    bgp = receipts["evidence/BGP-outside-incidence-relative-Kan-v1.json"]
    eml = receipts["evidence/Intrinsic-EML-logarithmic-jets-v1.json"]
    synthesis = receipts["evidence/Observer-Kan-toric-synthesis-v1.json"]
    query = receipts["evidence/Toric-observer-Kan-prospective-queries-v1.json"]
    search = receipts["evidence/Toric-observer-Kan-blind-search-v1.json"]
    review = receipts["evidence/Toric-observer-Kan-independent-reconstruction-v1.json"]
    formal = receipts["evidence/Toric-observer-Kan-formal-gate-v1.json"]
    grammar = receipts["evidence/Toric-observer-Kan-promoted-grammar-v1.json"]
    atlas = receipts["evidence/Toric-observer-Kan-promoted-atlas-v1.json"]
    theory = (ROOT / THEORY).read_text()
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2117, 2149))
    subjects = subprocess.run(
        ("git", "log", "--format=%s"), cwd=ROOT, text=True,
        capture_output=True, check=True,
    ).stdout.splitlines()
    commit_counts = {work: subjects.count(f"Work {work}") for work in range(2117, 2148)}
    checks = {
        "thirty_two_inputs_pinned": len(PINS) == 32 and all(
            receipts[path]["archive_digest"] == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "theory_100_digest_exact": sha(THEORY) == THEORY_SHA,
        "all_thirty_two_work_documents_complete": len(work_documents) == 32 and all(
            path.exists() and "Status: complete" in path.read_text() for path in work_documents
        ),
        "prepublication_works_have_distinct_commits": all(
            count == 1 for count in commit_counts.values()
        ),
        "observer_groupoid_and_composite_kernel_exact":
            observer["checks"]["coarse_shadow_does_not_recover_isotropy"]
            and composition["checks"]["order_product_certifies_exactness"]
            and composition["checks"]["replacement_by_full_outer_kernel_rejected"],
        "left_right_Kan_and_comparison_controls_exact":
            kan["checks"]["left_and_right_not_conflated"]
            and comparison["checks"]["pullback_comparison_is_bijection"]
            and comparison["checks"]["hostile_square_still_commutes"]
            and comparison["checks"]["hostile_comparison_not_surjective"],
        "typed_packet_has_five_relative_ranks_and_isotropy":
            packet["checks"]["packet_has_five_relative_ranks"]
            and packet["checks"]["invisible_isotropy_order_two"],
        "native_toric_chain_and_variance_exact":
            cone["checks"]["dual_inequality_monoid_bounded_saturation"]
            and chart["checks"]["Spec_reverses_ring_arrow_back_to_open_immersion"]
            and fan["checks"]["triple_overlap_cocycle_exact"],
        "toric_morphism_and_same_poset_control_retained":
            morphism["checks"]["seven_positive_degree_maps_are_cone_compatible"]
            and morphism["checks"]["hostile_face_map_has_empty_native_lift_fibre"],
        "orbit_index_and_Cox_coordinates_exact":
            orbit["checks"]["P2_stabilizer_and_orbit_dimensions_sum_to_two"]
            and index["checks"]["Q2_Smith_invariants_Zmod2"]
            and index["checks"]["coarse_quotient_group_not_called_scheme_point_isotropy"]
            and cox["checks"]["grading_and_irrelevant_ideal_separate_them"],
        "subdivision_retains_exceptional_geometry":
            subdivision["checks"]["exceptional_strata_form_P1_pattern"]
            and subdivision["checks"]["subdivision_not_scheme_equality"],
        "toric_factorization_realization_obstruction_exact":
            toric_ideal["checks"]["degree_1111_fibre_has_576_monomials"]
            and toric_ideal["checks"]["realized_induced_atomic_graph_disconnected"]
            and toric_ideal["checks"]["toric_connectivity_not_geometric_connectivity"],
        "SR_Chow_ETP_and_projective_GKZ_exact":
            sr["checks"]["P2_Chow_reduction_is_h_cubed_zero"]
            and sr["checks"]["overlapping_nonface_external_product_withheld"]
            and gkz["checks"]["toric_surface_is_smooth_projective"]
            and gkz["checks"]["metric_not_determined_by_fan"],
        "complex_log_and_R03_guarded_closure_exact":
            complex_log["checks"]["codiagonal_is_not_injective"]
            and r03["checks"]["R03_fold_guarded_instance_constructed"]
            and r03["checks"]["R03_descent_groupoid_instance_constructed"]
            and r03["checks"]["global_branch_locus_promotion_withheld"],
        "padic_tower_and_R11_guarded_closure_exact":
            padic["checks"]["mod81_log_exp_mutually_inverse"]
            and padic["checks"]["mod64_safe_log_exp_mutually_inverse"]
            and r11["checks"]["R11_fold_guarded_monomial_instance_constructed"]
            and r11["checks"]["p3_additive_fold_leaves_domain"],
        "Work2_native_frontier_and_BGP_ambient_obstruction_retained":
            work2["checks"]["native_iff_lift_through_source_inclusion"]
            and work2["checks"]["source_native_frontier_remains_open"]
            and bgp["checks"]["outside_residual_kernel_one_cokernel_zero"]
            and bgp["checks"]["unconditional_ambient_BGP_promotion_rejected"],
        "intrinsic_EML_positive_jets_exact_and_guarded":
            eml["checks"]["positive_jets_are_deck_invariant"]
            and eml["checks"]["Bell_polynomial_recursion_extends_formally"]
            and eml["checks"]["singular_boundary_extension_withheld"],
        "synthesis_retains_typed_plurality":
            synthesis["checks"]["split_fibration_Grothendieck_reconstruction_stated"]
            and synthesis["checks"]["no_one_scalar_universal_residual_claim"]
            and synthesis["checks"]["poly_factor_fold_ETP_metric_OPD_all_connected"],
        "twenty_queries_and_1255_blind_routes_nonauthoritative":
            len(query["queries"]) == 20
            and search["total_retained_routes"] == 1255
            and search["promotion_power"] == "none",
        "independent_review_found_five_and_retained_four":
            review["summary"] == {
                "confirmed_or_strengthened": 11,
                "new_cross_lineage_promotions": 5,
                "sharp_nonpromotions": 4,
            }
            and review["checks"]["no_visibility_score_field_accessed"],
        "Taylor_covariance_lift_and_response_discoveries_exact":
            review["checks"]["Taylor_boundary_squares_zero_on_all_cells"]
            and review["checks"]["total_covariance_identity_exact"]
            and review["checks"]["within_fibre_metric_residual_nonzero"]
            and review["checks"]["subdivision_fibre_is_V_poset"]
            and review["checks"]["exponent_matrix_determinant_six"],
        "thirty_one_formal_theorems_warning_free":
            len(formal["theorem_names"]) == 31
            and formal["Lean_compilation"]["exit_code"] == 0
            and formal["Lean_compilation"]["stdout"] == formal["Lean_compilation"]["stderr"] == "",
        "grammar_count_1040_and_parent_verbatim":
            len(grammar["productions"]) == 1040
            and grammar["checks"]["parent_retained_verbatim"],
        "atlas_counts_and_all_routes_exact": atlas["global_counts"] == {
            "nodes": 1302, "edges": 2385, "higher_cells": 2539,
            "residual_signatures": 1401, "proof_routes": 24124,
        } and atlas["route_counts"] == {
            "blind-route": 1255, "formal-theorem": 31,
            "independent-review": 20, "new-theorem": 5,
            "nonpromotion": 4, "receipt": 45, "taylor-proof-cell": 31,
        },
        "theory_states_theorem_boundary_and_successor": all(token in theory for token in (
            "Observer--Kan--Toric theorem", "Toric lift-fibre theorem",
            "General finite SR--Taylor--ETP theorem", "Metric residual theorem",
            "Exact boundary", "Coefficiented Relative Fibre and Native Lift Frontier",
            "Freeze evidence, not ontology",
        )),
        "campaign_document_closed": "Status: complete at Work 2148" in (
            ROOT / "toric-observer-kan-frontier.md"
        ).read_text(),
        "historical_work_replays_zero": all(
            receipt.get("historical_work_replays") == 0 for receipt in receipts.values()
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": (
            "audited campaign capstone separating general theorem, guarded native instance, "
            "exact obstruction, heuristic candidate, and open frontier"
        ),
        "works": (2117, 2148),
        "work_count": 32,
        "theory": THEORY,
        "source_pins": tuple({
            "path": path, "archive_digest": receipts[path]["archive_digest"]
        } for path in PINS),
        "outcome": {
            "observer_Kan": "five-rank typed packet, exact compositional isotropy, pointwise left/right comparison",
            "toric": "native cone-monoid-chart-fan-morphism-stratum-index-divisor-subdivision carrier",
            "factorization_ETP": "toric ideals and arbitrary finite SR Taylor cells",
            "fold_metric": "exceptional orbit fibre and exact within-fibre covariance residual",
            "logarithmic": "guarded R03/R11 closures, intrinsic EML Bell jets, exponent response packet",
            "native_frontiers": "Work2 source lifts remain open; ambient BGP promotion rejected with exact residual",
            "reflection": "twenty frozen queries, 1255 routes, five score-free theorems, four nonpromotions, 31 Lean theorems",
        },
        "persistent_counts": atlas["global_counts"],
        "remaining_frontiers": tuple(label for label in (
            "coefficiented geometric fibre reconstruction",
            "true toric stack inertia",
            "fourteen source-native Work2 lifts",
            "repaired ambient BGP reflection",
            "minimal SR/ETP resolutions",
            "general toric ramification and derived Relative Kan",
        )),
        "recommended_successor": "Coefficiented Relative Fibre and Native Lift Frontier",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
