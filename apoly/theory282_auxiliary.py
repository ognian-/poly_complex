"""Append-only conditioned halo and six grouped curated trajectories.

Read-only evidence aggregation: no discovery replay, model training, atlas
mutation, current-pointer change, or automatic mathematical promotion.
"""
from copy import deepcopy
import json

from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, install, json_data, file_sha


def read(path):
    return json.loads((ROOT/path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT/path)}


FAMILIES = [
    ("hodge", "ActualCompactAffineCycleChamber", "OrientedSameCycleIntersectionPair",
     ["keep actual carrier and signed compact chain", "normalize phase motion within X",
      "resolve the full normalization stratum and A1 endpoints", "sum oriented local degrees",
      "deduce affine Chow nonvanishing and rational rank-two span"],
     ["same X,K,projector and complex orientation", "all eight normalization sheets retained",
      "proper product map targets U with degree four", "rational span is not integral saturation"],
     ["native integral comparison lattice", "full Chow/support kernel", "projective Hodge endpoint"],
     ["theory282-hodge.json", "theory282-hodge-stability.json", "theory282-corpus.json"]),
    ("solid", "NativeInvisibleQuotientObject", "NativeMappingExtensionAndScalarCentralizer",
     ["check guarded contravariant native dual models", "compute prequotient maps and relative dual",
      "localize the actual counit mapping sequence", "separate source and target scalar actions",
      "prove scalar centralizer and nonscalar existence", "take the finite separable linearity retract"],
     ["actual native object W, not a vector-space replacement", "compactness is not dualizability",
      "left and right scalar actions distinct", "fraction field L is not H", "extension need not split"],
     ["composition law and units", "canonical nonscalar lifts", "specified geometric perfectoid receiver"],
     ["theory282-solid.json", "theory282-solid-validation.md"]),
    ("spectral", "ActualFreeGroupMatrixBoundary", "NormalizedMatrixTraceAndHeatMellinData",
     ["derive the free-tree regular trace law", "compute matrix branches and normalized determinant",
      "retain addressed corners lost by scalar spectral law", "derive gapped heat and entire spectral zeta",
      "separate exact finite moments from guarded tower logarithms"],
     ["actual F2 regular representation", "one-half matrix trace", "real c>0 and nonuniform c=0 collision",
      "finite graph tower supplied, not constructed", "Mellin transform does not supply finite Fox-H packet"],
     ["general matrix determinant approximation", "building or rigidity realization", "finite Fox-H representation"],
     ["theory282-spectral.json", "theory282-native-review.json", "theory282-search-probes.json"]),
    ("AC", "PaidFiniteNativeSchedulePortfolio", "CertifiedBoundPrunedParetoArchive",
     ["freeze fresh unimodular sources before outcomes", "propagate certified abstract word resources",
      "reject only cap violations or strict verified dominance", "reserve and pay full native prefix replay",
      "retain all proposal paths and compare complete frontiers"],
     ["literal source and ordered positive target", "unchanged depth-two schedule family",
      "equal-cost distinct paths retained", "reserve skips remain unknown", "symbolic work is not free CPU"],
     ["stronger schedule or recognizer", "reserve-limited family comparisons", "difficult AC instances"],
     ["theory282-ac-design.json", "theory282-ac.json", "theory282-formal.json"]),
    ("mellin", "OpposedPoleGammaIntegralFamily", "MeromorphicPinchContinuationAndContourResidual",
     ["retain addressed left and right pole families", "continue by a fixed left contour and triple residue",
      "independently isolate the fixed right-contour singular term", "retain complete third-order principal part",
      "derive the inhomogeneous fixed-contour residual"],
     ["Gamma(s)^3 Gamma(a-s) with upward contours", "small parameter disks and named L strip",
      "renormalization is a changed receiver", "pole order is not branch monodromy",
      "one-left-factor control has narrower convergence strip"],
     ["native separating contour absent at pinch", "global collision-divisor continuation", "general pinching classification"],
     ["theory282-mellin.json", "theory282-mellin-review.md", "theory282-formal.json"]),
    ("search", "FrozenReceiverQuestionsAndSourceContracts", "AdjudicatedSideAwareMechanismFeedback",
     ["freeze matched source-role arms", "adjudicate actual fixed source reservations",
      "execute retrieved pole-registry mechanism on four packets", "quarantine unproved convergence metadata",
      "keep five supplied native probes separate from retrieval"],
     ["all three on/off reserved pairs unchanged", "frontier-conditioned manual target, not blind discovery",
      "pole side signature differs from total multiplicity", "metadata string is not analytic authority",
      "no atlas-record-to-native-port binding"],
     ["unseen native producers", "ranking improvement", "source-to-object realization"],
     ["theory282-search-design.json", "theory282-search-review.json", "theory282-search-feedback.json",
      "theory282-search-probes.json"]),
]


def build():
    parent_path = "halo-deltas/theory281/manifest.json"
    old_path = "theory281-conditioned-halo.json"
    immutable = [parent_path, old_path, "theory282-blind-halo.json",
                 "benchmark-clients/manifest-v31.json"]
    before = {path: file_sha(ROOT/path) for path in immutable}
    old, blind, baseline = (read(path) for path in (old_path, "theory282-blind-halo.json", "theory282-baseline.json"))
    assert baseline["commit"] == blind["repository_commit"]
    baseline_blind = next(p for p in baseline["pins"] if p["path"] == "theory282-blind-halo.json")
    assert baseline_blind == pin("theory282-blind-halo.json")
    assert blind["pins"]["latest_halo"]["sha256"] == before[parent_path]
    assert blind["pins"]["inherited_client_state"]["sha256"] == before[old_path]
    changes = {
        "classical-hodge": (
            "actual oriented affine pairing (-1,-1), with all normalization and A1 contributions; same-cycle Chow nonvanishing and rational rank-two span",
            "integral saturation, full Chow/support classification and projective passage remain",
            "hodge", "residual reduced"),
        "condensed-perfectoid": (
            "actual native mapping complex is discrete with an L-bimodule extension; L is maximal commutative but not central, and nonscalar maps exist",
            "composition, units, canonical nonscalar lifts and the specified geometric perfectoid receiver remain",
            "solid", "residual reduced"),
        "discrete-lie": (
            "actual nonamenable F2 matrix receiver, normalized determinant 729/64, addressed-corner separator and gapped heat/Mellin law",
            "higher-rank building, equivariance, measurability and rigidity targets remain",
            "spectral", "new route"),
        "categorical-kahler": ("unchanged", "all inherited native geometric and response obligations remain", None, "unchanged"),
    }
    clients = deepcopy(old["clients"])
    for client in clients:
        cid = client["client_id"]
        spec = read("benchmark-clients/"+cid+"-v31.json")
        blind_client = next(row for row in blind["clients"] if row["client_id"] == cid)
        assert client["obligations"] == blind_client["obligations"] == spec["hard_obligations"]
        assert blind_client["standing_residual_ASTs"] == spec["normalized_residuals"]
        change, debt, slug, route = changes[cid]
        evidence = [] if slug is None else [pin("theory282-"+slug+suffix)
                    for suffix in (".md", "-review.md", "-review.json")]
        client.update(delta=change, residual_before=deepcopy(spec["normalized_residuals"]),
                      residual_after=change, standing_residual_ASTs=deepcopy(spec["normalized_residuals"]),
                      standing_residual_after=deepcopy(spec["normalized_residuals"]),
                      receiver_residual_after=debt, frontier_evidence=evidence,
                      route_change_class=route, route_change_scope="scoped campaign receiver; not standing hard-gate discharge",
                      conditioned_deep_attack=slug in ("hodge", "solid"),
                      standing_obligation_ASTs_unchanged=True, hard_gate_status="unchanged-open",
                      authority="conditioned advisory aggregation of reviewed mathematics; root admission external")
        if slug is None:
            client["unchanged_receipt"] = {"obligation_digest": digest_value(spec["hard_obligations"]),
                "residual_digest": digest_value(spec["normalized_residuals"]), "new_native_matching_output": False}
    halo = {"schema": "Theory282ConditionedHalo-v1", "clients": clients,
            "source": pin("theory282-conditioned-halo.md"), "parent": pin(old_path),
            "baseline": pin("theory282-baseline.json"), "blind": pin("theory282-blind-halo.json"),
            "corpus": pin("theory282-corpus.json"), "all_fifteen_hard_gates_remain_open": True,
            "hard_obligations_discharged": 0,
            "inherited_scoped_exchange_discharge": old["inherited_scoped_exchange_discharge"],
            "automatic_promotions": 0}

    visible = {name: pin(path) for name, path in {
        "atlas": "atlas-deltas/theory281/atlas/manifest.json",
        "grammar": "atlas-deltas/theory281/grammar-manifest.json",
        "coordinates": "theory281-coordinate-delta.json",
        "benchmark": "benchmark-clients/manifest-v31.json",
        "environment": "SETUP.md"}.items()}
    rows = []
    for slug, source, target, actions, guards, debt, evidence in FAMILIES:
        proof = "theory282-"+("ac-proof" if slug == "AC" else slug)+".md"
        review = "theory282-"+("ac" if slug == "AC" else slug)+("-independent-review.json" if slug == "search" else "-review.json")
        steps = []
        for index, action in enumerate(actions):
            state = {"source_type": source, "target_type": target,
                     "construction_AST": {"op": "curated-reviewed-prefix", "actions": actions[:index+1]},
                     "guards": guards,
                     "residual_ASTs": [{"op": "retained-debt", "label": item} for item in debt],
                     "substitutions": [], "native_realization_debt_retained": True}
            steps.append({"action": action, "depends_on": [] if index == 0 else [index-1],
                          "state": state, "state_hash": digest_value(state),
                          "per_step_checker_calls": None,
                          "checker_assignment": "family evidence, not an invented historical step event"})
        rows.append({"schema": "Theory282CuratedAtlasTrajectory-v1", "trajectory_id": "t282-family-"+slug,
                     "family": slug, "campaign": "Theory282", "frozen_commit": baseline["commit"],
                     "visible_versions": visible, "source_type": source, "target_type": target,
                     "steps": steps, "proof": pin(proof), "review": pin(review),
                     "evidence": [pin(path) for path in evidence],
                     "origin": "manual/source-informed receiver construction" if slug != "search" else "frontier-conditioned existing-mechanism reuse",
                     "authority_before": "candidate", "authority_after": "reviewed scoped mathematics; root admission external",
                     "terminal": "useful-partial", "curated_after_outcomes": True,
                     "historical_execution_log": False, "learned_proposal": False,
                     "blindness": "post-outcome trajectory; blind halo remains separately pinned",
                     "model": None, "decoding_budget": None, "manual_decision": True,
                     "automatic_promotions": 0})

    probes = read("theory282-search-probes.json")
    assert len(probes["events"]) == 5 and probes["source_to_object_bindings"] == 0
    assert [e["status"] for e in probes["events"]] == ["constructed"]*3+["no-certificate"]*2
    for event in probes["events"]:
        assert event["receipt"] == pin(event["receipt"]["path"])
        receipt = read(event["receipt"]["path"])
        assert receipt["result"]["status"] == event["status"]
        assert receipt["result"]["checker_calls"] == event["checker_calls"] == 1
        if event["status"] == "no-certificate":
            assert receipt["result"]["events"][0]["result"]["status"] == "rejected"
    feedback = read("theory282-search-feedback.json")
    independent = read("theory282-search-independent-review.json")
    assert feedback["actual_local_checks"] == independent["actual_pole_source_executions"] == 4
    assert all(row["complete_results_equal"] for row in independent["arm_comparisons"])
    policy = {"schema": "Theory282Policy-v1", "source": pin("theory282-policy.md"),
              "baseline": pin("theory282-baseline.json"), "exporter": pin("apoly/theory282_auxiliary.py"),
              "trajectories": rows, "families": 6, "canonical_records": 6, "raw_curated_records": 6,
              "action_steps": sum(len(row["steps"]) for row in rows),
              "effective_independent_sample_size": None,
              "independence": "not established; companions, arms, boxes and repeated checks grouped by mathematical family",
              "duplicate_quotient_sizes": "not estimated; family grouping performed, no new commuting-order quotient claimed",
              "search_design": pin("theory282-search-design.json"),
              "search_author_adjudication": pin("theory282-search-review.json"),
              "search_independent_review": pin("theory282-search-independent-review.json"),
              "source_feedback": pin("theory282-search-feedback.json"), "actual_local_mechanism_calls": 4,
              "native_probes": pin("theory282-search-probes.json"), "checker_calls": 5,
              "checker_call_scope": "actual five supplied native probes only; not mathematical experiment or audit totals",
              "native_probe_constructed": 3, "native_probe_guard_rejected": 2,
              "source_role_ranking_gain": False, "source_to_object_bindings": 0,
              "search_metadata_guard": independent["metadata_guard"],
              "training_enabled": False, "weights_written": False, "temporal_holdout": False,
              "whole_lineage_holdout": False, "learned_hostile_abstention": None,
              "equal_checker_learned_gain": None, "return_conditioning_enabled": False,
              "reinforcement_learning_enabled": False,
              "leakage_audit": "outcome-aware records: mask terminal reviews, identifiers, filenames, verdicts and same-family companions before any future training",
              "readiness": "closed", "automatic_promotions": 0}
    keys = ("id", "expected_type", "discharge_test", "status")
    cards = sorted([dict(client_id=c["client_id"], **{key: o[key] for key in keys})
                    for c in clients for o in c["obligations"]], key=lambda row: row["id"])
    parent = read(parent_path)
    assert cards == parent["conditioned_obligation_cards"]
    assert len(cards) == 15 and all(card["status"] == "open" for card in cards)
    assert digest_value(cards) == parent["target_obligation_digest"]
    install("theory282-conditioned-halo.json", json_data(halo))
    install("theory282-policy.json", json_data(policy))
    manifest = {"schema": "Theory282HaloManifest-v1", "parent_manifest": pin(parent_path),
                "conditioned_receipt": pin("theory282-conditioned-halo.json"),
                "packets": [pin(path) for path in ("theory282-blind-halo.json", "theory282-corpus.json", "theory282-policy.json")],
                "conditioned_obligation_cards": cards, "parent_obligation_count": 15,
                "target_obligation_count": 15, "delta_obligation_count": 0,
                "standing_residual_ASTs_unchanged": True, "all_cards_open": True,
                "parent_obligation_digest": digest_value(cards), "target_obligation_digest": digest_value(cards),
                "automatic_promotions": 0}
    install("halo-deltas/theory282/manifest.json", json_data(manifest))
    assert before == {path: file_sha(ROOT/path) for path in immutable}
    print(json.dumps({"families": 6, "actions": policy["action_steps"], "actual_native_probes": 5,
                      "actual_local_mechanism_calls": 4, "hard_obligations": 15,
                      "parent_cards_byte_semantics_unchanged": True,
                      "obligation_digest": digest_value(cards), "readiness": "closed"}, sort_keys=True))


if __name__ == "__main__":
    build()
