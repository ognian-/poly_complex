#!/usr/bin/env python3
"""Freeze private advisory evidence; never write authoritative records."""
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]


def read(name):
    return json.loads((OUT / name).read_text())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def pin(path):
    path = Path(path)
    data = path.read_bytes()
    return {
        "path": str(path.relative_to(ROOT)),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


cross_paths = [
    ROOT / "campaign-code/theory369/integral-history/advisory-proof-v1.md",
    ROOT / "campaign-code/theory369/integral-history/power-and-actual-jets-receipt-v1.json",
    ROOT / "campaign-code/theory369/integral-history/fibre-square-full-jet-receipt-v1.json",
]
cross_pins = [pin(x) for x in cross_paths]
assert cross_pins[0]["sha256"] == "9134c68dd5a95ed914251265df75aad128b0909161da8a110342a206a127e269"
cross = {
    "new_supplied_producer": "The genuine ruled S has full nonlinear third-jet transitions, a preserved lower module, and Q_S=Omega_S tensor K_S with actual fibre O(-2) plus O(-4).",
    "new_actual_probe": "For the already admitted global spin fibre-square F(z,w)=(z,w²), differentiate its full jets. The corrected pullbacks are F1'=2wF1+6v1v2W and F2'=4w²F2-12wv2²W-12v1v2⁴, with W'=2wW+2v1v2². The quotient pullback F*Q_target -> Q_source has local diagonal (2w,4w²). Its determinant divisor is 3(D0+D_infinity).",
    "feedback_and_falsifier": "At the actual crossing curve z=t,w=t+t²/2 on w=0, the quotient fibre map is zero but the full generators have values 6 and -12. The cokernel is locally O/(w) plus O/(w²); no global torsion splitting is asserted. First Jacobian/top quotient data therefore do not preserve the full object or produce its native EML/376 map.",
    "proof": "campaign-code/theory369/analytic/proof-v1.md#9",
    "source_cross_input_pins": cross_pins,
    "independent_reconstruction": "Integral/history checker independently agrees with both full formulas, the local cokernel, variance, and determinant divisor.",
    "changed_input_after_main_choice_freeze": True,
    "local_constructor_completed": True,
    "full_original_parent_closed": False,
    "full_original_facet_closed": False,
    "automatic_promotions": 0,
    "new_native_ports": 0,
}

coverage = read("complete-operative-coverage-advisory-v1.json")
coverage["schema"] = "Theory369AnalyticCompleteOperativeCoverageAdvisory-v2"
coverage["supersedes_unfrozen_advisory"] = "campaign-code/theory369/analytic/complete-operative-coverage-advisory-v1.json"
jet_id = "t368-later-actual-ruled-surface-nonlinear-third-jet-quotient"
matched = 0
for facet in coverage["distinct_facet_probes"]:
    if facet["facet_id"] == jet_id:
        facet["cross_input_actual_receiver_addendum"] = cross
        matched += 1
for row in coverage["operative_pair_feedback"]:
    if row["facet_id"] == jet_id:
        row["cross_input_actual_receiver_addendum"] = cross
        matched += 1
for parent in coverage["parent_passes"]:
    if jet_id in parent["all_operative_facet_ids"]:
        parent["cross_input_actual_receiver_addendum"] = cross
assert matched >= 2
assert len(coverage["operative_pair_feedback"]) == 346
assert len({(x["commitment_id"], x["facet_id"]) for x in coverage["operative_pair_feedback"]}) == 346
assert len(coverage["distinct_facet_probes"]) == 105
write("complete-operative-coverage-advisory-v2.json", coverage)

actions = read("accepted-source-action-feedback-v1.json")
actions["schema"] = "Theory369AnalyticAcceptedSourceActionFeedback-v2"
actions["supersedes_unfrozen_advisory"] = "campaign-code/theory369/analytic/accepted-source-action-feedback-v1.json"
for action in actions["feedback"]:
    if action["commitment_id"] == "object-variety-law-adapter":
        action["cross_input_actual_receiver_addendum"] = cross
    assert not action["full_original_action_closed"]
    assert not action["original_action_fields_rewritten"]
assert len(actions["feedback"]) == 12
write("accepted-source-action-feedback-v2.json", actions)

candidates = read("typed-candidates-v1.json")
candidates["schema"] = "Theory369AnalyticTypedCandidates-v2"
for candidate in candidates["candidates"]:
    candidate["evidence"] = "campaign-code/theory369/analytic/exact-controls-receipt-v2.json"
candidates["candidates"].append({
    "schema": "Theory369AnalyticTypedAdvisoryCandidate-v1",
    "candidate_id": "t369-actual-spin-fibre-square-full-jet-ramification-defect",
    "hypothesis_or_scoped_result": cross["new_actual_probe"],
    "proof_section": "9",
    "proof_path": "campaign-code/theory369/analytic/proof-v1.md",
    "parents": ["object-variety-law-adapter", "object-jacobian-metric-gamma-rdic", "metric-attachment-response", "poly-affine-metric-distortion"],
    "cross_line_proposed_receivers": ["compiler-global-retained-choice", "376-object-retained-transition", "eml-generator-laws"],
    "guards": ["Actual globally admitted S -> S' fibre-square over characteristic zero", "Variance is cotangent pullback F*Q_target -> Q_source", "Cokernel direct sum is local only; global torsion splitting remains unproved", "Full lower-jet module remains part of the object"],
    "authority": "advisory written receiver-local derivation, independent literal reconstruction, exact polynomial checks; root adjudication required",
    "status": "UNADJUDICATED",
    "first_origin_claimed": False,
    "new_discovery_question": "Determine how the full lower module and local ramification torsion enter an actual native object/EML/376 operation map on the global spin-repaired carrier; retain target-cycle choices and distinguish any proposed CP correspondence.",
    "remaining_obligation": "No native original object/EML/376 law map, full operation classification, branes/Floer response, or Hodge gate is supplied.",
    "falsifier": cross["feedback_and_falsifier"],
    "evidence": "campaign-code/theory369/analytic/exact-controls-receipt-v2.json",
    "cross_input_pins": cross_pins,
    "automatic_promotions": 0,
    "full_parent_closed": False,
    "native_ports": 0,
    "formal_verification_claimed": False,
})
candidates["candidate_count"] = len(candidates["candidates"])
assert candidates["candidate_count"] == 11
write("typed-candidates-v2.json", candidates)

names = [
    "proof-v1.md", "typed-candidates-v2.json", "complete-operative-coverage-advisory-v2.json",
    "accepted-source-action-feedback-v2.json", "question-proposal-choice-freeze-v1.json",
    "fresh-literal-mechanism-search-v1.json", "accepted-action-native-source-reading-v1.json",
    "operative-assigned-incidences-v1.json", "assigned-parent-view-v1.json",
    "exact-controls-receipt-v1.json", "exact-controls-receipt-v2.json",
    "exact_controls_v1.py", "exact_controls_v2.py", "exact_controls_failed_fibre_square_v1.py",
    "fibre-square-provisional-failure-v1.json", "fresh_literal_search_v1.py", "build_coverage_v1.py",
    "finalize_packet_v1.py",
]
manifest = [pin(OUT / name) for name in names]
assert all(x["bytes"] < 100_000_000 for x in manifest)
packet = {
    "schema": "Theory369FreshAnalyticFinalAdvisory-v1",
    "baseline": "7db0dad2904f11d5e423e7b751aee2ca2d4e79ed",
    "status": "FROZEN_UNADJUDICATED_ADVISORY",
    "role": "fresh analytic/exact-source/receiver attacker",
    "parent_count": 17,
    "operative_parent_facet_pair_count": 346,
    "distinct_facet_count": 105,
    "accepted_source_actions_preserved_and_freshly_passed": 12,
    "fresh_literal_search_queries": 125,
    "mechanism_records_in_search": 19117,
    "candidate_count": 11,
    "exact_controls_passed": 66,
    "mathematical_results": [
        "Actual full-group L(F570 x Z³) normal nonscalar Gamma receiver, common group core and complete nonoptimal conditional entropy contraction",
        "Actual relative Toeplitz UCP pair with noncommuting B coefficients, two-sided Lipschitz bounds and quantitative positive-clock cb channel approximation",
        "PI162 obstruction to faithful original81 algebra homomorphism, with explicit nonzero free-word standard polynomial",
        "Exact tilted-jump rejection sampler and characteristic bounded independent-leg discrepancy for the original infinite-mean clock, with shared-leg bias and quadrature controls",
        "Explicit positive atomic Thorin approximation and compact-Laplace error, preserving finite-mean/original infinite-mean distinction",
        "Actual original81 regular-core nonlocal entropy defect, accessible unequal invariant corners, and weighted half-divergence unit obstruction",
        "Exact full-Heisenberg moving trace asymptotics, incompatible iterated limits and u=3+d/sqrt(h) crossover",
        "Actual contact gap cusp, curvature, collapsing central geodesic and controlled local heat scaling",
        "Actual spin fibre-square full-jet ramification defect with local cokernel and nonzero lower generators on the branch, independently reconstructed",
    ],
    "source_choice_boundary": "Fresh literal source search and pinned native reads preceded main constructors. The actual-S producer triggered a separately recorded later cross-line construction. Literal top3 matches are mechanism candidates, not native realizations or source-owner assignments.",
    "predecessor_novelty_boundary": "Theory364 already supplies arbitrary-normal/arbitrary-von-Neumann-ancilla original81 entropy decay. No such extension is relabeled as new here; old original/core/spectrum inputs are used only where necessary for new proofs.",
    "hostile_failure_retained": "The first fibre-square proposal omitted nonlinear W terms and failed. Both failed code and exact correction remain pinned.",
    "authority_boundary": "All records require root receiver-local adjudication. Exact receipts are shadows, independent literal reconstruction is separately labeled, and written analytic arguments retain foundation assumptions. No analytic Lean theorem or native adapter is claimed.",
    "full_original_parents_closed": 0,
    "full_original_facets_closed": 0,
    "new_native_ports": 0,
    "native_constructors_run": 0,
    "source_owners_inferred": 0,
    "automatic_promotions": 0,
    "standing_hard_clients_closed": 0,
    "pins": manifest,
    "cross_line_input_pins": cross_pins,
    "original_obligations": "All full receiver, source, coefficient, domain, branch, expectation, operation and native realization guards in the 346 actual inherited bindings remain operative. New local constructions do not close broader parents.",
    "recommended_successor": "Construct a declared original81/full-G CP correspondence with actual state/expectation/common-domain operands; integrate independent damped jumps as a typed finite observer; use the trace crossover and full-jet branch defect to falsify premature normalized-state or whole-object transport. Preserve optimum, weak-star sector bounds, singular states, complete corners, global native metric/period/force maps and full retained histories.",
}
write("advisory-v1.json", packet)
print(json.dumps({"parents": 17, "pairs": 346, "facets": 105, "actions": 12, "candidates": 11, "controls": 66, "all_files_below_100MB": True, "packet": pin(OUT / "advisory-v1.json")}))
