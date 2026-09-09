#!/usr/bin/env python3
"""Work 2182: audit and seal the coefficiented native-lift frontier."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2182-coefficiented-native-lift-frontier-capstone/v1"
ARCHIVE = "evidence/Coefficiented-native-lift-frontier-capstone-v1.json"
THEORY = "theory-101.md"
THEORY_SHA = "c1274ffac6165d0da982e853f5aa04de5b8c575968025a2599ea4b6294558f0c"
PINS = {
    "evidence/Coefficiented-native-lift-frontier-charter-v1.json": "3555db995c23b07e4e96ccdce726934a4bb89e9c7028479c956b16bb8f19325b",
    "evidence/Coefficiented-native-lift-source-freeze-v1.json": "60081308dd8faff9bd523de1c51acb2f6632a230d82b00ae3a1c377a0593327c",
    "evidence/Coefficiented-comma-fibres-v1.json": "5b2507af5ce5aa90fdb58f35de1e234e53f5639aa300db6d65c0a8240e434622",
    "evidence/Cellular-local-system-chains-v1.json": "0d7d9be2284b2753a69648434e8f68fbd761734c0b79f19aa50dc5f2c1d3bfe2",
    "evidence/Finite-derived-totalization-v1.json": "140a2e533a12804f26cb607cb020afafd8558a8c34678957fdcd80ba198d8895",
    "evidence/Exceptional-P1-coefficient-recovery-v1.json": "2425d2d700b058a36fda25486b3abaa9297059382a6a4bd9081e389c7c118682",
    "evidence/Coefficiented-Beck-Chevalley-v1.json": "7649b7481aa98aedf81aa2290bf92b69db933359f34adf29460554d8999aef03",
    "evidence/Coefficiented-residual-packet-v1.json": "75f0add8aa08d87553d487e4117ac6fd2cd2514186168b2c4771fb05a49abefa",
    "evidence/Toric-quotient-groupoids-v1.json": "d129104f8e3c0a8de63b524b54bc8d1de936f3502c75305f0e8c60d05a59dd63",
    "evidence/Inertia-versus-index-v1.json": "eb38cc3bef4703ab4a97a0634642235b21caea9e39a439b014d66654a417d4e7",
    "evidence/Cox-quotient-stack-v1.json": "438cdcb542b7aa6b8ea15f678b18b97be053b6ba3b814ff949b22668f85421c6",
    "evidence/Stacky-subdivision-residual-v1.json": "4bda9d57ad036be79a6f73852087dda22f5937bb080b66924d2e8dcbadaef135",
    "evidence/Work2-native-obstruction-complex-v1.json": "e96d0b3a882468ef4911e7863fb58f81ef9acdf789de14d17c19225698724c0b",
    "evidence/Work2-obstruction-census-v1.json": "350062c3319f98af0ba805cbe53d4c00c910f86d2cc8e68a490a794622e7aacf",
    "evidence/Work2-minimal-native-repair-v1.json": "eebc1eff9a3477205abe2e88f62600878fd717ff9f1b05e41045e3dde56e68f4",
    "evidence/BGP-recollement-cone-v1.json": "8a12afc8a8d01bdd806f1c12015b941a33e2c254006bf6d6687392d14da651a3",
    "evidence/Coefficiented-BGP-obstruction-v1.json": "16ce843e1b73492128f685f41aab3c94809eee9f33f342933433be5276467700",
    "evidence/Unified-native-lift-complex-v1.json": "1883603814927fa91edad36b2475348c02da4813ce59c767e8e6b53e6a6c596c",
    "evidence/C5-homogeneous-Taylor-Morse-v1.json": "7548c7441b563bfac82f305b2c70ac0122a06937fe4e0a4943283ec766f2318a",
    "evidence/C5-minimal-Morse-resolution-v1.json": "ee28859b1d1c2d7cd6cce6b9f6c22e059bab0dba3abf77f415c11a20bbd15d8b",
    "evidence/C5-contraction-higher-cells-v1.json": "39b47387f2749cda35100357a9331b6653ecf1559559cb49412e964017749a4a",
    "evidence/Resolution-independent-ETP-transfer-v1.json": "c6704155ddd86fec1e971f2ffbcd690e2ecafcce11521f2a78be8699a32198c6",
    "evidence/Rectangular-exponent-response-v1.json": "3b7884c2234ddea238ab5027207f105c72f4a1f5eb6679635fd4c86d4e43fa82",
    "evidence/Logarithmic-cotangent-carrier-v1.json": "482ad956c706898e3ee8d5796dc3803f93e9f99a1b2d52ba0c4975bc58ef08e6",
    "evidence/Monomial-ramification-Fitting-v1.json": "d39c613ca97d5c4c53652ce8b632401b611c45c0349579a33a13d45912f2faea",
    "evidence/Complex-padic-rectangular-response-v1.json": "9f66a8d0284e6b7ee8526e4ad0e9ed7a08422c3f20237c59e9b7e5fc43b14004",
    "evidence/Coefficiented-residual-transfer-v1.json": "a681b29d8bbe33d50ed85e731f55d74f565f8d781634d3570267cf189a616221",
    "evidence/Coefficiented-native-lift-synthesis-v1.json": "6adffebe205d7c40ee07d32e424a170a8c9f14f591956e6534b65fdb96baabdd",
    "evidence/Coefficiented-native-lift-prospective-queries-v1.json": "db1e66560ecb0dabe0af8254e48e05fc1d4319f8c5f1833fd70fc4a2a36744b6",
    "evidence/Coefficiented-native-lift-blind-search-v1.json": "bc403662623f1280150a21fff1c2a4b05fa033f96190bd048a596be85d8e83ce",
    "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json": "9677a0e4730ff9fd548607249c231a95eb1bbdd4ef26d1d90c59fe62840c77c2",
    "evidence/Coefficiented-native-lift-formal-gate-v1.json": "983c9838847f00e01c51de2c28cbdb1408fb2f70d136bf3e55953b1b02ee6fff",
    "evidence/Coefficiented-native-lift-promoted-grammar-v1.json": "feb7117f8de43518428e687b256d062c1ed13f04752e443875708d5f8a92d406",
    "evidence/Coefficiented-native-lift-promoted-atlas-v1.json": "14b8b747864ef23f0c4e7b5669f5f50a6fd9d1e70241511bc2b8ff667916712f",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    get = receipts.__getitem__
    fibres = get("evidence/Coefficiented-comma-fibres-v1.json")
    local = get("evidence/Cellular-local-system-chains-v1.json")
    total = get("evidence/Finite-derived-totalization-v1.json")
    exceptional = get("evidence/Exceptional-P1-coefficient-recovery-v1.json")
    bc = get("evidence/Coefficiented-Beck-Chevalley-v1.json")
    residual = get("evidence/Coefficiented-residual-packet-v1.json")
    quotient = get("evidence/Toric-quotient-groupoids-v1.json")
    inertia = get("evidence/Inertia-versus-index-v1.json")
    cox = get("evidence/Cox-quotient-stack-v1.json")
    stacky = get("evidence/Stacky-subdivision-residual-v1.json")
    work2 = get("evidence/Work2-native-obstruction-complex-v1.json")
    census = get("evidence/Work2-obstruction-census-v1.json")
    repair = get("evidence/Work2-minimal-native-repair-v1.json")
    bgp = get("evidence/BGP-recollement-cone-v1.json")
    cbgp = get("evidence/Coefficiented-BGP-obstruction-v1.json")
    lift = get("evidence/Unified-native-lift-complex-v1.json")
    matching = get("evidence/C5-homogeneous-Taylor-Morse-v1.json")
    minimal = get("evidence/C5-minimal-Morse-resolution-v1.json")
    contraction = get("evidence/C5-contraction-higher-cells-v1.json")
    etp = get("evidence/Resolution-independent-ETP-transfer-v1.json")
    rectangular = get("evidence/Rectangular-exponent-response-v1.json")
    cotangent = get("evidence/Logarithmic-cotangent-carrier-v1.json")
    fitting = get("evidence/Monomial-ramification-Fitting-v1.json")
    padic = get("evidence/Complex-padic-rectangular-response-v1.json")
    transfer = get("evidence/Coefficiented-residual-transfer-v1.json")
    synthesis = get("evidence/Coefficiented-native-lift-synthesis-v1.json")
    queries = get("evidence/Coefficiented-native-lift-prospective-queries-v1.json")
    search = get("evidence/Coefficiented-native-lift-blind-search-v1.json")
    review = get("evidence/Coefficiented-native-lift-independent-reconstruction-v1.json")
    formal = get("evidence/Coefficiented-native-lift-formal-gate-v1.json")
    grammar = get("evidence/Coefficiented-native-lift-promoted-grammar-v1.json")
    atlas = get("evidence/Coefficiented-native-lift-promoted-atlas-v1.json")
    theory = (ROOT / THEORY).read_text()
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2149, 2183))
    subjects = subprocess.run(("git", "log", "--format=%s"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    commit_counts = {work: subjects.count(f"Work {work}") for work in range(2149, 2182)}
    checks = {
        "thirty_four_inputs_content_pinned_and_passing": len(PINS) == 34 and all(
            sha(path) == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()),
        "theory_101_digest_exact": sha(THEORY) == THEORY_SHA,
        "all_thirty_four_work_documents_complete": len(work_documents) == 34 and all(
            path.exists() and "Status: complete" in path.read_text() for path in work_documents),
        "prepublication_works_have_distinct_commits": all(count == 1 for count in commit_counts.values()),
        "coefficient_carrier_variance_and_curvature_exact":
            fibres["checks"]["chain_and_cochain_variance_separated"]
            and local["checks"]["flat_triangle_square_zero"]
            and local["checks"]["hostile_nonflat_curvature_detected"],
        "signed_totalization_and_hostile_square_exact":
            total["checks"]["identity_square_total_square_zero"]
            and total["checks"]["hostile_total_not_chain"],
        "exceptional_P1_retract_and_suspended_residual_exact":
            exceptional["checks"]["coefficient_homology_one_zero_one"]
            and exceptional["checks"]["contraction_identity_degree_zero"]
            and exceptional["checks"]["contraction_identity_degree_one"]
            and residual["checks"]["cone_only_H3"]
            and residual["checks"]["lost_H2_is_suspended"],
        "coefficiented_BC_Fubini_and_negative_control_exact":
            bc["checks"]["canonical_addressed_bijection_all_stalks"]
            and bc["checks"]["Fubini_addressed_summands_equal"]
            and bc["checks"]["hostile_square_not_pullback"],
        "index_action_inertia_and_Cox_coordinates_separated":
            quotient["checks"]["index_to_inertia_requires_action"]
            and inertia["checks"]["same_index_distinct_inertia"]
            and cox["checks"]["same_ungraded_ring_distinct_inertia"]
            and stacky["checks"]["two_forgetful_stages_separated"],
        "Work2_fourteen_obstructions_and_minimal_linear_repair_exact":
            work2["checks"]["source_H2_rank_fourteen"]
            and census["checks"]["resolution_ranks_1_3_12_14"]
            and repair["checks"]["rank_lower_bound_proved"]
            and repair["checks"]["full_identity_rank_fourteen"],
        "BGP_recollement_choice_kernel_and_ambient_guard_exact":
            bgp["checks"]["rank_one_cone_H1_one_H0_zero"]
            and bgp["checks"]["ambient_BGP_not_promoted"]
            and cbgp["checks"]["kernel_is_sign_line"],
        "native_lift_kernel_cokernel_theorem_and_integral_control_exact":
            lift["checks"]["lift_obstruction_criterion"]
            and lift["checks"]["nonempty_fibre_kernel_torsor"]
            and lift["checks"]["integral_target_one_has_no_lift"],
        "C5_matching_minimality_and_contraction_memory_exact":
            matching["checks"]["reversed_gradient_graph_acyclic"]
            and minimal["checks"]["minimality_conclusion"]
            and contraction["checks"]["deformation_retract_with_memory"]
            and contraction["checks"]["fifteen_gradient_routes"],
        "ETP_transfer_preserves_semantics_not_raw_cells":
            etp["checks"]["displayed_contraction_valid"]
            and etp["checks"]["transferred_map_homotopic_through_Phi_h"]
            and etp["checks"]["raw_cell_count_changes"],
        "rectangular_response_cotangent_and_Fitting_exact":
            rectangular["checks"]["shared_integral_kernel_generator"]
            and rectangular["checks"]["B_Smith_one_six"]
            and cotangent["checks"]["B_has_Z6_torsion"]
            and fitting["checks"]["rectangular_minors_exact"],
        "complex_padic_compatibility_uses_same_integral_matrix":
            padic["checks"]["indices_equal_local_Smith_gcd"]
            and padic["checks"]["compatibility_is_arithmetic_not_object_identity"],
        "residual_transfer_octahedral_and_nonflat_control_exact":
            transfer["checks"]["octahedral_triangle_declared"]
            and transfer["checks"]["kernel_cokernel_exact_sequence_declared"]
            and transfer["checks"]["nonflat_tensor_creates_H1"]
            and transfer["checks"]["composite_residual_not_direct_sum"],
        "synthesis_retains_six_distinct_native_meanings":
            synthesis["checks"]["six_lineage_signatures"]
            and synthesis["checks"]["common_envelope_does_not_identify_meanings"],
        "twenty_four_queries_and_2867_blind_routes_nonauthoritative":
            len(queries["queries"]) == 24 and search["total_routes"] == 2867
            and search["promotion_power"] == "none",
        "independent_review_promoted_eight_without_scores":
            len(review["promotions"]) == 8
            and review["checks"]["blind_search_receipt_not_consumed"]
            and review["checks"]["all_24_queries_disposed"],
        "thirty_nine_formal_theorems_warning_free":
            len(formal["theorem_names"]) == 39
            and formal["Lean_compilation"]["exit_code"] == 0
            and formal["Lean_compilation"]["stdout"] == formal["Lean_compilation"]["stderr"] == ""
            and formal["checks"]["no_sorry_admit_or_axiom"],
        "grammar_count_1080_and_parent_verbatim":
            len(grammar["productions"]) == 1080
            and grammar["checks"]["parent_retained_verbatim"]
            and grammar["checks"]["eight_independently_reconstructed_promotions"],
        "atlas_counts_and_all_paths_exact": atlas["global_counts"] == {
            "nodes": 1539, "edges": 2652, "higher_cells": 2718,
            "residual_signatures": 1477, "proof_routes": 27173,
        } and atlas["checks"]["all_2867_blind_routes_retained_verbatim"]
            and atlas["checks"]["all_contraction_paths_and_cancellations_retained"]
            and atlas["checks"]["all_Work2_obstructions_and_repair_profiles_retained"],
        "theory_states_theorem_boundary_and_successor": all(token in theory for token in (
            "Coefficiented residual--native lift theorem", "Eight cross-lineage relations",
            "Exact boundary", "Nonlinear Coefficiented Descent and",
            "Freeze evidence, not ontology",
        )),
        "campaign_document_closed": "Status: complete at Work 2182" in (
            ROOT / "coefficiented-relative-fibre-native-lift-frontier.md").read_text(),
        "all_historical_work_replays_zero": all(
            receipt.get("historical_work_replays") == 0 for receipt in receipts.values()),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": (
            "audited capstone separating general finite theorem, guarded native realization, "
            "exact obstruction, heuristic visibility, formal spine, and open nonlinear frontier"
        ),
        "works": (2149, 2182), "work_count": 34, "theory": THEORY,
        "source_pins": tuple({
            "path": path, "file_sha256": PINS[path],
            "archive_digest": receipts[path]["archive_digest"],
        } for path in PINS),
        "outcome": {
            "coefficiented_fibre": "exceptional P1 cellular observer recovered; geometric realization remains guarded",
            "stacky": "action groupoids, Cox packet, inertia/index separator, and rooted exceptional representation",
            "native_lift": "kernel/cokernel theorem with Work2 obstruction and BGP choice profiles",
            "factorization_ETP": "minimal C5 Morse spine with full contraction proof fibre",
            "response": "rectangular factorization, log cotangent, Smith, complex/p-adic, and Fitting packet",
            "transfer": "octahedral cone composition with flat/derived coefficient guard",
            "reflection": "24 frozen queries, 2867 routes, eight score-free promotions, 39 Lean theorems",
        },
        "persistent_counts": atlas["global_counts"],
        "remaining_frontiers": tuple(label for label in (
            "geometric realization beyond coefficiented chain observers",
            "nonflat and infinite coefficiented descent",
            "nonlinear source-native Work2 fillers",
            "guarded ambient BGP mutation",
            "stacky logarithmic deformation and global cotangent comparison",
            "multiplicative or higher-operation ETP transfer",
            "analytic EML coefficient descent and metric noncone residuals",
        )),
        "recommended_successor": "Nonlinear Coefficiented Descent and Deformation Frontier",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
