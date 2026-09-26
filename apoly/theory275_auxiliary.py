"""Read-only advisory trajectory and conditioned-halo exporter for Theory275.

Emit JSON for apply_patch publication. Check hashes and unchanged obligations;
never run native experiments, search, source downloads, training or Lean.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "ed4c5755048c9e8cfd70469de0dff74c7136ebdb"


def read(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path):
    return {"path": path, "sha256": sha(path)}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


# A step is action, typed output, guards, named residuals. No outcome scoring.
FAMILIES = [
 {"id": "elliptic-support-response", "source": "ActualFirstEndpointSignedSupportOpen", "target": "AntiCharacterSupportChowFunctional", "terminal": "useful-partial",
  "origin": "manual reconstruction of the actual dense endpoint equations",
  "steps": [
   ("retain-literal-product-and-elliptic-maps", "SupportProductWithDegreeTwoAndFourMaps", ["same endpoint chart and signed cycle", "rational coefficients over C", "delta-stable opens"], ["actual graph pullback multiplicity"]),
   ("pull-back-diagonal-minus-involution-graph", "ActualHalfDifferenceSupportDivisor", ["finite flat maps", "generic multiplicity one", "sigma fixes elliptic origin"], ["native response evaluation"]),
   ("evaluate-intersection-and-correspondence", "SquareMinusSixteenRankTwoTraceSixteen", ["square and trace are distinct observers", "proper Chern projection", "transpose convention"], ["restriction to support open"]),
   ("descend-past-fibre-boundaries-and-check-character", "WellDefinedMinusCharacterSupportFunctional", ["deleted fibres act trivially on mixed H1", "Gm homotopy/localization", "pushforward acts by source pullback"], ["support-pushforward kernel", "endpoint-complement extension", "epsilon compatibility", "global Hodge outputs"])
  ],
  "proofs": ["theory275-hodge.md", "theory275-hodge-review.md", "theory275-hodge-review.json"],
  "checks": ["apoly/theory275_math.py", "apoly/test_theory275_math.py", "theory275-math-checks.json", "theory275-formal.json"],
  "hostile": "A nonzero support response can still lie in the kernel of ambient support pushforward; invariant ambient pairings remain zero.",
  "reopen": "Compute the actual Gysin/cylinder kernel on the elliptic summand and extend across the endpoint complement.", "linked_families": []},
 {"id": "native-invisible-operators", "source": "NativeCompactProbeAndCellularReflector", "target": "FaithfulOperatorQuotientsAndRecurrenceCofibers", "terminal": "validated",
  "origin": "manual native row-finite maps, compact rank obstruction and coefficient-sensitive recurrences",
  "steps": [
   ("construct-bounded-pole-row-matrices", "NativeProbeEndomorphisms", ["finite support in every output row", "one common entry pole bound", "actual completed-unit scalar action"], ["quotient kernel"]),
   ("identify-finite-column-ideal", "FaithfulInvisibleMatrixQuotient", ["literal finite-coordinate factors", "compact source rank obstruction", "product receiver uses compact precomposition"], ["recurrence inverses"]),
   ("split-monic-integral-recurrences", "FiniteCellKernelsAndEffectiveQuotientInverses", ["monic A-coefficients", "finite forward recurrence", "fib R^degree and cofib shifted"], ["completed inverse beyond row-finite class"]),
   ("invert-complete-units-and-separate-coefficients", "StrictExtendedRationalShiftAction", ["native derived completeness before localization", "G and product X coefficient scopes differ", "inverse of 1-tL has no row-finite representative"], ["nonmonic denominator obstruction"]),
   ("retain-nonmonic-invisible-cofiber", "NonzeroQuotientOfOneMinusTwoShiftCofiber", ["ordinary 2-adic quotient is not a native object replacement", "compact cofiber", "infinite C-rank sections", "1-2tL remains invertible"], ["specified geometric defect", "perfectoid realization", "effective descent", "ComparisonNerve"])
  ],
  "proofs": ["theory275-solid.md", "theory275-solid.json", "theory275-solid-review.md", "theory275-solid-review.json"],
  "checks": ["apoly/theory275_solid.py", "apoly/test_theory275_solid.py", "theory275-formal.json"],
  "hostile": "Monic C-polynomials on G need not have the product-receiver kernel; 1-2L and scalar 2 are not automatically inverted.",
  "reopen": "Supply an actual geometric defect in this operator presentation or classify a new guarded coefficient-sensitive denominator.", "linked_families": ["equation-reflection-hostile"]},
 {"id": "group-product-mellin-cover", "source": "IntegralGroupRingProductBoundaryOnFreeAbelianGroup", "target": "TraceMellinCollisionWithExactFiniteCoverResidual", "terminal": "validated",
  "origin": "manual product construction; independent matching derivation after question freeze; r=1 circle input inherited",
  "steps": [
   ("construct-product-boundary-and-Fourier-trace", "NativePositiveGroupSpectralMeasure", ["Gamma=Z^r", "two-term degrees 1 and 0", "not the full torus cellular complex", "product not sum"], ["determinant and Mellin guards"]),
   ("derive-log-integrability-and-Mellin-strip", "DeterminantOneWithPoleOrderR", ["positive Haar trace", "reduced acyclicity not unreduced acyclicity", "heat Mellin 0<Re(s)<1/2", "r=1 inherited"], ["real-variable asymptotic"]),
   ("reconstruct-logarithmic-response-by-convolution", "HeatLogDegreeRMinusOneAtFixedExponent", ["positive convolution density", "controlled remainder", "same reduced Betti and determinant do not determine log degree"], ["finite quotient comparison"]),
   ("retain-finite-cover-kernel-and-pseudodeterminant", "ExactFixedRankFiniteCoverAndMomentCertificates", ["kernel omitted only in pseudodeterminant", "fixed r limit", "moment no-alias threshold N>m"], ["nonproduct or twisted operators", "arbitrary group approximation", "building/lattice hard outputs"])
  ],
  "proofs": ["theory275-spectral.md", "theory275-spectral-review.md", "theory275-spectral-review.json"],
  "checks": ["apoly/theory275_math.py", "apoly/test_theory275_math.py", "theory275-math-checks.json", "apoly/theory275_spectral_review.py", "theory275-spectral-matrix-review.json"],
  "hostile": "Finite ordinary determinants vanish because of the kernel; product boundary is not the sum Laplacian or full torus chain complex.",
  "reopen": "Construct a nonproduct or twisted group-ring client with retained trace, coefficient and finite-cover guards.", "linked_families": []},
 {"id": "ordered-role-matching-search", "source": "FrozenRoleEligibleAtlasRowsAndRetainedGreedyComparison", "target": "OutcomeInformedOrderedMatchingReceipt", "terminal": "useful-partial",
  "origin": "original questions frozen before results; correction selected after actual greedy reservation failure",
  "steps": [
   ("freeze-role-aware-positive-content-design", "GuardedMatchedSearchDesign", ["hard authority and quantifier gates", "positive content separated from guard denial", "ordered roles and fixed budgets"], ["actual comparison"]),
   ("retain-greedy-counterexample", "ActualFlexibleRowReservationFailure", ["all original arms retained", "feasible all-atlas assignment exists", "failure is scheduling not mathematical obstruction"], ["outcome-informed repair"]),
   ("match-distinct-rows-to-ordered-roles", "MaximumCardinalityOrderedReservation", ["same eligible rows and local order", "unfilled roles retained if infeasible", "no role quotient"], ["corrected matched execution"]),
   ("reuse-pinned-controls-and-report-corrected-outcomes", "BoundedSearchOutcomeAndLeakageReceipt", ["unchanged inherited arms reused byte-for-byte", "new wall time charged", "not blind superiority", "no native checker calls"], ["new independent native ingredients", "prospective reevaluation", "learned equal-checker gain not evaluated"])
  ],
  "proofs": ["theory275-search.md", "theory275-search.json", "theory275-search-design.md", "theory275-search-matching-design.md", "theory275-search-portfolio.json"],
  "checks": ["apoly/theory275_search.py", "apoly/test_theory275_search.py", "apoly/theory275_search_matched.py", "apoly/test_theory275_search_matched.py", "theory275-search-freeze-v3.json", "theory275-search-attempt-001.json", "theory275-search-greedy-audit.json", "theory275-search-matching-freeze.json", "theory275-search-matching-attempt-001.json"],
  "hostile": "A role-eligible flexible row can starve a later role under greedy reservation; positive metadata joins do not construct native maps.",
  "reopen": "Freeze a genuinely prospective new role panel and native ingredient requirements before any outcome-informed tuning.", "linked_families": []},
 {"id": "equation-reflection-hostile", "source": "NativeOneSidedInverseShiftPairAndSpecifiedQuotient", "target": "EquationReflectionAndFiniteModelFalsifier", "terminal": "separator",
  "origin": "post-blind orthogonal local deduction from the same solid shift maps, with exact source guards",
  "steps": [
   ("retain-native-one-sided-inverse-defect", "NonzeroFiniteCellCommutatorDefect", ["LU=1 but UL=1-e", "e nonzero by actual coordinate section", "same operators as solid family"], ["reflection across quotient"]),
   ("annihilate-defect-under-actual-quotient", "NewEquationAfterNonfaithfulReflection", ["composition preserved", "equations not reflected", "quotient kills finite-cell e"], ["finite-model calibration"]),
   ("separate-finite-direct-finiteness-and-signature", "BoundedModelAndTraceRealizationGuards", ["finite monoids force one-sided inverses to be two-sided", "no ETP signature adapter", "finite-tracial positive projection requires separate realization"], ["named historical ETP record", "operation-preserving adapter", "old bounds and changed dependency"])
  ],
  "proofs": ["theory275-corpus.md", "theory275-corpus.json", "theory275-solid.md"],
  "checks": ["apoly/theory275_solid.py", "apoly/test_theory275_solid.py", "theory275-formal.json"],
  "hostile": "A quotient can create an equation; absence of finite one-sided-inverse countermodels does not imply an unrestricted identity.",
  "reopen": "Supply a named historical ETP record and an operation-preserving signature adapter before activating the reopening.", "linked_families": ["native-invisible-operators"]}
]


def versions():
    baseline = read("theory275-baseline.json")
    assert baseline["commit"] == BASELINE
    pins = {p["path"]: p["sha256"] for p in baseline["pins"]}
    paths = {"atlas": "atlas-deltas/theory274/atlas/manifest.json", "grammar": "atlas-deltas/theory274/grammar-manifest.json", "coordinates": "theory274-coordinate-delta.json"}
    result = {k: {"path": p, "sha256": pins[p]} for k, p in paths.items()}
    for item in result.values():
        assert sha(item["path"]) == item["sha256"]
    result.update({"benchmark": pin("benchmark-clients/manifest-v31.json"), "environment": pin("SETUP.md"), "blind": pin("theory275-blind-halo.json"), "protocol": pin("atlas-trajectory-synthesis-protocol.md")})
    return result


def trajectory(spec, version_pins):
    current, prefix, steps = spec["source"], [], []
    for index, (action, target, guards, residuals) in enumerate(spec["steps"]):
        prefix.append(action)
        state = {"interface": target, "guards": guards, "construction_prefix": list(prefix), "residual_ast": {"op": "retained-obligations", "items": residuals}}
        steps.append({"node": index, "action": action, "depends_on": [] if index == 0 else [index-1], "source_type": current, "target_type": target, "substitutions": {}, "state": state, "state_hash": digest(state), "checker_request": "Pinned local proof/review or exact companion within its stated scope", "checker_result": "Retained evidence, not automatic execution of abstract proof"})
        current = target
    features = {"source_type": spec["source"], "target_type": spec["target"], "construction_ast": [{k: v for k, v in s.items() if k not in ("checker_request", "checker_result")} for s in steps], "hostile": spec["hostile"], "reopening": spec["reopen"]}
    return {"schema": "AtlasTrajectory-v1", "trajectory_id": "Theory275:" + spec["id"], "campaign": "Theory275", "frozen_commit": BASELINE, "family": spec["id"], "linked_families": spec["linked_families"], "versions": version_pins, "initially_visible_atlas_slice": "pinned Theory274 endpoints before Theory275 authoritative export", "origin_class": spec["origin"], "canonical_features": features, "canonical_digest": digest(features), "construction_records": steps, "dependency_partial_order": [[i-1, i] for i in range(1, len(steps))], "provenance": [pin(p) for p in spec["proofs"]], "checker_provenance": [pin(p) for p in spec["checks"]], "terminal_class": spec["terminal"], "authority_before": "proposal or inherited scoped input", "authority_after": "receiver-local reviewed argument or bounded exact evidence; main admission external", "blindness": "fresh blind packet precedes conditioning; final export sees outcomes; search correction is outcome-informed", "retrieval_discovered": False, "model": None, "decoding_budget": 0, "manual_decision_required": True, "training_admission": "not automatic", "automatic_promotions": 0}


def policy_base():
    original = read("theory275-search-attempt-001.json")
    corrected = read("theory275-search-matching-attempt-001.json")
    assert original["status"] == corrected["status"] == "completed"
    assert original["freeze_sha256"] == sha("theory275-search-freeze-v3.json")
    assert corrected["freeze_sha256"] == sha("theory275-search-matching-freeze.json")
    assert corrected["baseline_attempt_sha256"] == sha("theory275-search-attempt-001.json")
    assert corrected["inherited_arms_reused_not_reexecuted"]
    rows = [trajectory(s, versions()) for s in FAMILIES]
    raw = sorted({p for s in FAMILIES for p in s["proofs"] + s["checks"]})
    return {"schema": "Theory275Policy-v1", "baseline_commit": BASELINE, "authority": "advisory grouped export; main adjudication external", "parent_policy": pin("theory274-policy.json"), "source": pin("theory275-policy.md"), "exporter": pin("apoly/theory275_auxiliary.py"), "trajectories": rows, "families": 5, "canonical_records": 5, "action_steps": sum(len(s["steps"]) for s in FAMILIES), "raw_companion_artifacts": len(raw), "raw_companion_pins": [pin(p) for p in raw], "effective_independent_sample_size": None, "sample_size_interpretation": "five curated families, not independent samples; ETP shares native shift maps with solid, formal/finite companions overlap; ESS not estimated", "family_dependencies": [{"families": ["native-invisible-operators", "equation-reflection-hostile"], "reason": "same L,U,e native maps and quotient equations"}], "canonicalization": {"serialization": "sorted compact JSON", "local_addresses": "sequential step indices", "companion_quotient_sizes": {s["id"]: len(s["proofs"] + s["checks"]) for s in FAMILIES}, "commuting_orders": "not quotiented without coherence certificate", "automatic_mathematical_canonicalizer_claimed": False}, "symbolic_comparisons": {"search_original": pin("theory275-search-attempt-001.json"), "search_corrected": pin("theory275-search-matching-attempt-001.json"), "search_report": pin("theory275-search.json"), "outcome_informed_correction": True, "inherited_arms_reused": True, "native_checker_calls": 0, "learned_policy_compared": False, "AC": "not rerun; no changed mechanism justifies a new native comparison"}, "learning_readiness": {"gate": "closed", "training_enabled": False, "RL_or_return_conditioned_enabled": False, "weights_written": False, "new_model_evaluation": False, "temporal_holdout": False, "whole_lineage_holdout": False, "masked_route_evaluation": "not run", "hostile_abstention_metric": "not run; no learned policy", "equal_checker_learned_gain": "not evaluated", "calibration": "not run", "leakage_audit": "final curation sees outcomes; corrected search design is outcome-informed; block solid/ETP dependency across future holdouts", "features_exclude": ["campaign/work identifiers", "source filenames", "authority labels", "terminal verdicts"], "proposal_time_masking": "Future states and reviews must be masked before supervised episodes; this is not a ready-to-train matrix.", "useful_partial_constructions": ["support functional without ambient descent", "native matrix subclass without geometric defect adapter", "group product spectral client without building/lattice outputs", "ordered matching without native ingredient production", "equation-reflection hostile without ETP signature adapter"]}, "lane_minimum": "five grouped deterministic trajectories and bounded symbolic comparison; no training", "shared_canonical_index_mutated": False, "automatic_promotions": 0}


def policy():
    result = policy_base()
    search = read("theory275-search.json")
    fields = ("questions", "first_greedy_runs", "corrected_matching_new_runs",
              "corrected_comparison_reused_inherited_runs",
              "all_atlas_pairs_full_required_token_coverage",
              "questions_with_additional_non_overlay_ids_due_to_overlay_under_corrected_policy",
              "mathematical_search_first_discoveries_claimed")
    result["search_outcome_accounting"] = {key: search[key] for key in fields}
    assert result["search_outcome_accounting"]["mathematical_search_first_discoveries_claimed"] == 0
    return result


def conditioned():
    old, blind = read("theory274-conditioned-halo.json"), read("theory275-blind-halo.json")
    by_id = {c["client_id"]: c for c in blind["clients"]}
    data = {
      "classical-hodge": ("scoped support response evaluated", "Actual elliptic correspondence has rank2/trace16 and yields a minus-character support Chow functional; compactified divisor square -16.", "Ambient support-pushforward kernel, endpoint extension, epsilon compatibility and all three global hard outputs remain.", ["theory275-hodge.md", "theory275-hodge-review.json"]),
      "condensed-perfectoid": ("native operator subclass and recurrence cofibers", "Exact finite-column ideal, monic finite-cell recurrence kernels, strict completed inverse extension and nonmonic invisible cofiber.", "Specified geometric/perfectoid presentation, effective descent and ComparisonNerve remain; inherited fixed-E exchange unchanged.", ["theory275-solid.md", "theory275-solid-review.json"]),
      "categorical-kahler": ("unchanged", "No new native same-carrier nonlinear response or geometric arrow.", "All four native-output hard obligations unchanged.", []),
      "discrete-lie": ("scoped abelian-group spectral receiver enrichment", "Actual Z^r integral product boundary, positive group trace, Mellin collision and finite-cover kernel/pseudodeterminant; r=1 inherited.", "No building/lattice/globalization or measurable boundary adapter; all four hard obligations unchanged.", ["theory275-spectral.md", "theory275-spectral-review.json"])
    }
    clients = deepcopy(old["clients"])
    for client in clients:
        key = client["client_id"]
        b = by_id[key]
        assert client["unchanged_spec_digest"] == b["unchanged_spec_digest"]
        assert sha(b["spec_file"]["path"]) == b["spec_file"]["sha256"]
        compact = lambda rows: sorted(({k: o[k] for k in ("id", "expected_type", "discharge_test", "status")} for o in rows), key=lambda o: o["id"])
        assert compact(client["obligations"]) == compact(b["obligations"])
        change, delta, residual, proofs = data[key]
        client.update({"delta": delta, "route_change_class": change, "blind_result": b["blind_result"], "residual_before": b["residual_before_and_after"], "residual_after": residual, "frontier_evidence": [pin(p) for p in proofs], "standing_obligation_ASTs_unchanged": True, "conditioned_deep_attack": key in ("classical-hodge", "condensed-perfectoid"), "spec_file": deepcopy(b["spec_file"]), "authority": "advisory conditioned receipt; main admission external"})
    assert sum(len(c["obligations"]) for c in clients) == 15
    return {"schema": "Theory275ConditionedHalo-v1", "baseline_commit": BASELINE, "source": pin("theory275-conditioned-halo.md"), "parent_conditioned_receipt": pin("theory274-conditioned-halo.json"), "blind_packet": pin("theory275-blind-halo.json"), "clients": clients, "registry_pin": pin("benchmark-clients/manifest-v31.json"), "all_fifteen_hard_gates_remain_open": True, "hard_obligations_discharged": 0, "inherited_scoped_exchange_discharge": True, "orthogonal_corpus": pin("theory275-corpus.json"), "corpus_native_standing_adapter_supplied": False, "ETP_historical_reopening": "inactive; concrete local equation-reflection hostile only", "AC_lane": "not rerun absent changed native mechanism", "no_change_clients": ["categorical-kahler"], "hard_obligation_no_change_clients": ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"], "scoped_receiver_enrichment_clients": ["discrete-lie"], "automatic_promotions": 0}


def cards(halo):
    return sorted([{"client_id": c["client_id"], **deepcopy(o)} for c in halo["clients"] for o in c["obligations"]], key=lambda c: (c["client_id"], c["id"]))


def manifest():
    parent, target = read("theory274-conditioned-halo.json"), read("theory275-conditioned-halo.json")
    before, after = cards(parent), cards(target)
    assert before == after and len(after) == 15 and all(c["status"] == "open" for c in after)
    reconstructed = deepcopy(parent)
    for c in reconstructed["clients"]:
        c["obligations"] = [{k: v for k, v in x.items() if k != "client_id"} for x in after if x["client_id"] == c["client_id"]]
    assert cards(reconstructed) == before
    return {"schema": "Theory275HaloManifest-v1", "baseline_commit": BASELINE, "parent_manifest": pin("halo-deltas/theory274/manifest.json"), "parent_conditioned_receipt": pin("theory274-conditioned-halo.json"), "conditioned_receipt": pin("theory275-conditioned-halo.json"), "packets": [pin(p) for p in ("theory275-blind-halo.json", "theory275-conditioned-halo.json", "theory275-corpus.json", "theory275-policy.json")], "parent_client_count": 4, "target_client_count": 4, "parent_obligation_count": 15, "target_obligation_count": 15, "delta_obligation_count": 0, "original_hard_obligation_ids": 15, "conditioned_obligation_cards": after, "parent_obligation_digest": digest(before), "target_obligation_digest": digest(after), "obligation_roundtrip_validated": True, "all_cards_open": True, "scoped_advanced_clients": ["classical-hodge", "condensed-perfectoid"], "scoped_receiver_enrichment_clients": ["discrete-lie"], "no_change_clients": ["categorical-kahler"], "global_hard_obligations_discharged": 0, "inherited_scoped_exchange_discharge": True, "automatic_promotions": 0, "authority": "append-only ADVISORY generated halo receipt pending main adjudication; no inferred global closure"}


def self_check(records):
    p = records["theory275-policy.json"]
    assert p["families"] == 5 and len({x["canonical_digest"] for x in p["trajectories"]}) == 5
    assert p["effective_independent_sample_size"] is None
    assert p["family_dependencies"]
    for row in p["trajectories"]:
        assert row["canonical_digest"] == digest(row["canonical_features"])
        for step in row["construction_records"]:
            assert step["state_hash"] == digest(step["state"])
            assert all(i < step["node"] for i in step["depends_on"])
    assert not p["learning_readiness"]["training_enabled"]
    checked = set()
    def visit(value):
        if isinstance(value, dict):
            if isinstance(value.get("path"), str) and "sha256" in value:
                assert sha(value["path"]) == value["sha256"], value["path"]
                checked.add(value["path"])
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)
    visit(records)
    assert len(cards(records["theory275-conditioned-halo.json"])) == 15
    return {"families": 5, "actions": p["action_steps"], "hard_obligations": 15, "unique_file_pins_verified": len(checked), "native_moves_executed": 0, "training_enabled": False, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-base", action="store_true")
    parser.add_argument("--emit-manifest", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = {"theory275-policy.json": policy(), "theory275-conditioned-halo.json": conditioned()}
    result = self_check(records)
    if args.emit_base:
        print(json.dumps(records, sort_keys=True))
    elif args.emit_manifest:
        print(json.dumps({"halo-deltas/theory275/manifest.json": manifest()}, sort_keys=True))
    else:
        records["halo-deltas/theory275/manifest.json"] = manifest()
        result = self_check(records)
        for path, value in records.items():
            assert read(path) == value, "changed auxiliary receipt: " + path
        print(json.dumps(result, sort_keys=True))
