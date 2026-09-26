"""Root-reviewed append-only Theory283 halo and six grouped trajectory export.

No execution, training, atlas mutation, or source casting is performed on
import. Root must review and explicitly invoke --install after all reviews
and all six actual diagnostic-probe receipts exist.
"""
from copy import deepcopy
import argparse
import json

from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, install, json_data, file_sha


def read(path):
    return json.loads((ROOT/path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT/path)}


FAMILIES = [
    ("hodge", "SameAffineCycleAndWeightedProjectiveClosure", "ProjectiveCycleSectionWithInfinityKernel",
     ["declare weighted projective receiver and locate four singularities",
      "retain equivariant log-resolution existence and actual smooth affine open",
      "combine saturated consequence with normalization arcs to prove six reduced boundary curves",
      "lift the same two Chow classes through ordinary localization",
      "construct the rational e-projected cohomological section with infinity kernel retained",
      "reject naive degree-zero modulus substitution and unproved Chow eigenrelation"],
     ["same actual affine X,K and compact pairing", "characteristic zero and finite equivariant action",
      "resolution chosen, not canonical or chartwise executed", "two rational and four genus-three reduced curves, no multiplicities",
      "ordinary Chow differs from modulus", "cohomological eigenrelation is not a Chow eigenrelation"],
     ["full projective infinity kernel", "integral saturation and Chow eigenrelation",
      "scheme boundary multiplicities", "full projective Hodge target"],
     ["theory283-hodge.json", "theory283-corpus.json"]),
    ("solid", "ActualNativeCounitBimoduleExtension", "CanonicalScalarCommutatorPartialSection",
     ["retain actual W, counit boundary and separate scalar factors",
      "prove boundary bimodule projectivity without algebra splitting",
      "identify actual scalar commutators canonically with kernel of multiplication",
      "construct injective transcendental commutator family and compute its exact remainder",
      "derive scalar divided differences and native unit-normalizer rigidity",
      "retain matched incompatible products as a guard against a full multiplication claim"],
     ["actual W and both underlying and coherent quadratic-linear maps", "source precomposition and target postcomposition distinct",
      "tau transcendental over pinned k", "bimodule section is not algebra section",
      "canonical partial image need not be subalgebra or ideal", "L is not H"],
     ["full native nonscalar multiplication", "existence and classification of nonscalar units",
      "canonical full section from additional native structure", "specified geometric perfectoid receiver"],
     ["theory283-solid.json", "theory283-solid-design-addendum.json", "theory283-solid-validation.md"]),
    ("spectral", "FreeGroupMatrixWithNoncommutingUnitaryCoupling", "FramedSpectralMeasureAndMixedMomentSeparator",
     ["prove a uniform native gap using the actual triangular inverse",
      "compute normalized determinant without commuting the unitary and Laplacian",
      "derive mixed third moments for all power couplings",
      "retain full fixed-frame matrix-valued spectral measure",
      "separate sign-conjugate couplings invisible to every diagonal corner measure",
      "keep Schur complement operator-valued and finite pseudodeterminant separately guarded"],
     ["actual F2 regular representation", "normalized two-by-two trace", "c positive and U unitary",
      "frame covariance is conjugacy, not equality", "conditional expectation not multiplicative",
      "equal third moments do not identify full laws"],
     ["ambient joint noncommutative law", "mixed inserted moments and native frame intertwiners",
      "higher-rank building and rigidity realization", "general tower approximation"],
     ["theory283-spectral.json"]),
    ("AC", "ProspectiveLiteralRankTwoPaidProducer", "ExpandedHelperFamilyAndExactAllWordPath",
     ["freeze fresh signed unimodular source orbits before recognition and costs",
      "expand witnessed coordinates and enumerate every valid cyclic helper",
      "propagate certified bounds and prune only violations or strict paid dominance",
      "reserve and pay every executed prefix and its complete replay",
      "compare identical sourcewise success with larger costs and retain selected-path improvements",
      "derive post-panel all-n native family with exact inverse-basis exposure and resources"],
     ["same literal14 receiver and positive ordered target", "same 4096 native allowances and both boxes",
      "all 161 witnesses and full paths retained", "equality does not prune and reserve skips remain unknown",
      "post-panel family explicitly outcome-informed", "generic success and global shortest paths unclaimed"],
     ["genuinely new paid acquisition beyond unique-core grammar", "hard AC instances",
      "formal free-group compiler correctness", "arbitrary-budget behavior"],
     ["theory283-ac-design.json", "theory283-ac.json", "theory283-ac-family.md",
      "theory283-ac-family.json", "theory283-ac-review-attempt-001.json"]),
    ("mellin", "TwoOpposedGammaPoleFamilies", "DirectionDependentMeromorphicPinchGerm",
     ["declare separating contour and jointly holomorphic fixed right contour",
      "continue by signed residues while retaining the removable right-right diagonal",
      "evaluate the guarded zero-logarithm Barnes slice",
      "resolve generic directional cubic defect and exact zero anti-diagonal slice",
      "derive logarithm-reactivated double pole without restoring a native contour"],
     ["Gamma(s)^2 Gamma(a-s) Gamma(b-s)", "upward contours and named logarithm strip",
      "right-right diagonal alone is not opposed pinch", "Barnes source supplies only its scoped slice",
      "meromorphic zero or cancellation is not a native separating contour"],
     ["global collision arrangement", "native separating contour through the crossing",
      "general multivariate Fox-H classification"],
     ["theory283-mellin.json"]),
    ("search", "FrozenThreeQuestionSourceReservations", "GuardedDiagnosticFeedbackWithoutNativeSourceBinding",
     ["freeze three frontier-conditioned questions and actual ordered source reservations",
      "verify six literal records and their exact theorem or open-frontier scope",
      "reject missing canonical-lift producer despite metadata contact",
      "execute four bounded diagnostic certificates and two hostile guard rejections",
      "retain pole-coincidence, separation and convergence distinctions plus frame-data debt"],
     ["frontier-conditioned source assistance, not first-origin discovery",
      "two partial contacts and one false completed-producer contact",
      "same-side multiplicity not opposed collision", "empty separating strip not universal contour divergence",
      "diagonal leakage identity not frame reconstruction", "zero source-to-native bindings"],
     ["source-supported full native producer", "genuine ranking or holdout improvement",
      "global source-to-object realization"],
     ["theory283-search-design.json", "theory283-search-feedback.json", "theory283-search-probes.json"]),
]


def build():
    parent_path = "halo-deltas/theory282/manifest.json"
    old_path = "theory282-conditioned-halo.json"
    blind_path = "theory283-blind-halo.json"
    immutable = [parent_path, old_path, blind_path, "benchmark-clients/manifest-v31.json"]
    before = {path: file_sha(ROOT/path) for path in immutable}
    old, blind, baseline = (read(path) for path in (old_path, blind_path, "theory283-baseline.json"))
    baseline_pins = {p["path"]: p for p in baseline["pins"]}
    assert baseline["commit"] == blind["repository_commit"]
    assert baseline_pins[blind_path] == pin(blind_path)
    assert baseline_pins[parent_path] == pin(parent_path)
    assert blind["baseline"]["inherited_conditioned"] == pin(old_path)
    assert blind["frozen_before_frontier_exposure"]
    assert read("theory283-corpus.json")["blind_freeze"] == pin(blind_path)
    changes = {
        "classical-hodge": (
            "same affine cycle has explicit reduced projective infinity of two rational and four genus-three curves; same-cycle Chow and projected cohomological restriction have rank-two sections",
            "full infinity kernel, Chow eigenrelation, integral saturation, boundary multiplicities and full projective Hodge target remain",
            "hodge", "new route"),
        "condensed-perfectoid": (
            "actual scalar-commutator bimodule is the canonical partial lift of the multiplication kernel; transcendental families are injective and the scalar field is its own unit normalizer",
            "full nonscalar products, nonscalar unit classification, additional canonical full-section data and specified geometric perfectoid receiver remain",
            "solid", "residual reduced"),
        "discrete-lie": (
            "actual noncommuting free-group coupling retains gap and determinant while mixed third moments and off-diagonal framed measures separate observers",
            "ambient joint law, inserted moments, native frame intertwiners, higher-rank building and rigidity targets remain",
            "spectral", "residual sharpened or split"),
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
        evidence = [] if slug is None else [pin("theory283-"+slug+suffix)
                    for suffix in (".md", "-review.md", "-review.json")]
        client.update(delta=change, residual_before=deepcopy(spec["normalized_residuals"]),
                      residual_after=change, standing_residual_ASTs=deepcopy(spec["normalized_residuals"]),
                      standing_residual_after=deepcopy(spec["normalized_residuals"]),
                      receiver_residual_after=debt, frontier_evidence=evidence,
                      route_change_class=route, route_change_scope="scoped campaign receiver, not standing hard-gate discharge",
                      conditioned_deep_attack=slug in ("hodge", "solid"),
                      standing_obligation_ASTs_unchanged=True, hard_gate_status="unchanged-open",
                      authority="conditioned advisory aggregation of reviewed mathematics; root admission external")
        if slug is None:
            client["unchanged_receipt"] = {"obligation_digest": digest_value(spec["hard_obligations"]),
                "residual_digest": digest_value(spec["normalized_residuals"]), "new_native_matching_output": False}
    halo = {"schema": "Theory283ConditionedHalo-v1", "clients": clients,
            "source": pin("theory283-conditioned-halo.md"), "parent": pin(old_path),
            "baseline": pin("theory283-baseline.json"), "blind": pin(blind_path),
            "corpus": pin("theory283-corpus.json"), "all_fifteen_hard_gates_remain_open": True,
            "hard_obligations_discharged": 0,
            "inherited_scoped_exchange_discharge": old["inherited_scoped_exchange_discharge"],
            "automatic_promotions": 0}

    visible = {name: pin(path) for name, path in {
        "atlas": "atlas-deltas/theory282/atlas/manifest.json",
        "grammar": "atlas-deltas/theory282/grammar-manifest.json",
        "coordinates": "theory282-coordinate-delta.json",
        "benchmark": "benchmark-clients/manifest-v31.json",
        "environment": "SETUP.md"}.items()}
    rows = []
    for slug, source, target, actions, guards, debt, evidence in FAMILIES:
        name = slug.lower()
        proof = "theory283-"+("ac-proof" if name == "ac" else name)+".md"
        review = "theory283-"+name+"-review.json"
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
        rows.append({"schema": "Theory283CuratedAtlasTrajectory-v1", "trajectory_id": "t283-family-"+name,
                     "family": slug, "campaign": "Theory283", "frozen_commit": baseline["commit"],
                     "visible_versions": visible, "source_type": source, "target_type": target,
                     "steps": steps, "proof": pin(proof), "review": pin(review),
                     "evidence": [pin(path) for path in evidence],
                     "origin": "manual/source-informed receiver construction" if slug != "search" else "frontier-conditioned existing-source diagnostics",
                     "authority_before": "candidate", "authority_after": "reviewed scoped mathematics; root admission external",
                     "terminal": "useful-partial", "curated_after_outcomes": True,
                     "historical_execution_log": False, "learned_proposal": False,
                     "blindness": "post-outcome trajectory; blind halo separately pinned",
                     "model": None, "decoding_budget": None, "manual_decision": True,
                     "automatic_promotions": 0})

    probes = read("theory283-search-probes.json")
    assert len(probes["events"]) == 6 and probes["source_to_object_bindings"] == 0
    statuses = [event["status"] for event in probes["events"]]
    assert statuses.count("constructed") == 4 and statuses.count("no-certificate") == 2
    for event in probes["events"]:
        assert event["receipt"] == pin(event["receipt"]["path"])
        receipt = read(event["receipt"]["path"])
        assert receipt["result"]["status"] == event["status"]
        assert receipt["result"]["checker_calls"] == event["checker_calls"] == 1
        if event["status"] == "no-certificate":
            assert receipt["result"]["events"][0]["result"]["status"] == "rejected"
    feedback = read("theory283-search-feedback.json")
    search_review = read("theory283-search-review.json")
    # Pin the actual feedback metadata; no unprovided schema field is invented.
    feedback_metadata = {key: deepcopy(feedback[key]) for key in
        ("metadata_guard", "actual_local_checks", "source_to_object_bindings",
         "dispositions", "authority", "native_probe_count", "checker_calls") if key in feedback}
    policy = {"schema": "Theory283Policy-v1", "source": pin("theory283-policy.md"),
              "baseline": pin("theory283-baseline.json"), "exporter": pin("apoly/theory283_auxiliary.py"),
              "trajectories": rows, "families": 6, "canonical_records": 6, "raw_curated_records": 6,
              "action_steps": sum(len(row["steps"]) for row in rows),
              "effective_independent_sample_size": None,
              "independence": "not established; companions, arms, boxes and repeated reviews grouped by mathematical family",
              "duplicate_quotient_sizes": "not estimated; family grouping only, no new coherence-certified commuting-order quotient",
              "search_design": pin("theory283-search-design.json"),
              "search_independent_review": pin("theory283-search-review.json"),
              "source_feedback": pin("theory283-search-feedback.json"),
              "source_feedback_metadata": feedback_metadata,
              "native_probes": pin("theory283-search-probes.json"), "checker_calls": 6,
              "checker_call_scope": "actual six supplied diagnostic probes only, not mathematical experiment or audit totals",
              "native_probe_constructed": 4, "native_probe_guard_rejected": 2,
              "constructed_scope": "bounded diagnostic certificates, not full native constructions requested by source questions",
              "source_role_ranking_gain": False, "source_to_object_bindings": 0,
              "training_enabled": False, "weights_written": False, "temporal_holdout": False,
              "whole_lineage_holdout": False, "learned_hostile_abstention": None,
              "equal_checker_learned_gain": None, "return_conditioning_enabled": False,
              "reinforcement_learning_enabled": False,
              "leakage_audit": "outcome-aware records: mask terminal reviews, identifiers, filenames, verdicts and same-family companions before training",
              "readiness": "closed", "automatic_promotions": 0}
    assert search_review.get("automatic_promotions", 0) == 0
    keys = ("id", "expected_type", "discharge_test", "status")
    cards = sorted([dict(client_id=c["client_id"], **{key: o[key] for key in keys})
                    for c in clients for o in c["obligations"]], key=lambda row: row["id"])
    parent = read(parent_path)
    assert cards == parent["conditioned_obligation_cards"]
    assert len(cards) == 15 and all(card["status"] == "open" for card in cards)
    assert digest_value(cards) == parent["target_obligation_digest"]
    install("theory283-conditioned-halo.json", json_data(halo))
    install("theory283-policy.json", json_data(policy))
    manifest = {"schema": "Theory283HaloManifest-v1", "parent_manifest": pin(parent_path),
                "conditioned_receipt": pin("theory283-conditioned-halo.json"),
                "packets": [pin(path) for path in (blind_path, "theory283-corpus.json", "theory283-policy.json")],
                "conditioned_obligation_cards": cards, "parent_obligation_count": 15,
                "target_obligation_count": 15, "delta_obligation_count": 0,
                "standing_residual_ASTs_unchanged": True, "all_cards_open": True,
                "parent_obligation_digest": digest_value(cards), "target_obligation_digest": digest_value(cards),
                "automatic_promotions": 0}
    install("halo-deltas/theory283/manifest.json", json_data(manifest))
    assert before == {path: file_sha(ROOT/path) for path in immutable}
    print(json.dumps({"families": 6, "actions": policy["action_steps"], "actual_diagnostic_probes": 6,
                      "constructed_diagnostics": 4, "guard_rejections": 2,
                      "hard_obligations": 15, "parent_cards_byte_semantics_unchanged": True,
                      "obligation_digest": digest_value(cards), "readiness": "closed"}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--install", action="store_true", required=True,
                        help="Root-reviewed explicit append-only halo/policy publication")
    parser.parse_args()
    build()
