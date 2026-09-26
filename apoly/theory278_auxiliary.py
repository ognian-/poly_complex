"""Deterministic advisory halo/policy export, with no atlas or learning writes.

Default/--emit prints an artifact bundle for append-only installation via
apply_patch. --check validates the already frozen bundle and every pin.
Final review files are mandatory inputs, never inferred from agent agreement.
"""

import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "56c4207159f7116aa81ad7d44ff27d1cbebd8709"
FAMILIES = [
    dict(name="actual-Hodge-receiver-and-cycle-symmetry",
         source_type="ActualProperSignedResidualCorrespondence",
         target_type="TwoCoordinateMixedHodgeCycleResponseReceiver",
         actions=["prove weighted exhaustion critical bound", "construct algebraic nearby-cycle comparison",
                  "apply shifted Thom-Sebastiani", "retain actual proper-cycle symmetries",
                  "calculate twisted Hodge slots", "retain unevaluated signed period coordinates"],
         guards=["actual affine fourfold and same proper maps", "Q coefficients and Tate twist",
                 "natural nonproper base-change morphism not assumed isomorphism",
                 "inverse-geometric source monodromy", "Hodge type does not evaluate a Chow class"],
         residual=["evaluate two actual cycle coordinates", "full support-pushforward kernel",
                   "projective endpoint and second-block transport"],
         proofs=["theory278-hodge.md", "theory278-hodge.json", "theory278-hodge-review.json", "theory278-corpus.json"],
         origin="manual receiver-local mathematics with source-scoped shifted and twisted TS"),
    dict(name="native-pure-and-mixed-arithmetic-companions",
         source_type="IntegerPolynomialOnNativeLeftShift",
         target_type="CoherentCompanionAndSelectedArithmeticPlaceObject",
         actions=["test exact pure-denominator condition", "construct integral resolution comparisons",
                  "retain repeated coherent companion action", "derive polynomial-equivariant mapping fiber",
                  "prove mixed all-index section nonvanishing", "construct compatible native completion probe",
                  "transport actual Pruefer coefficient sequence and field action"],
         guards=["actual solid cotensor before t-localization", "pure is stronger than primitive",
                 "Q2 action is constructed for specified object only", "underlying equivalence is not action equivalence",
                 "do not commute Q with completion"],
         residual=["general mixed-place classification", "repeated mixed factors and composition algebras",
                   "t-dependent recurrences", "specified geometric perfectoid tower and effective descent"],
         proofs=["theory278-solid.md", "theory278-solid.json", "theory278-solid-review.json"],
         origin="manual native arithmetic; main-proposed Pruefer route completed independently after section proof"),
    dict(name="real-arrangement-spectra-and-torus-folds",
         source_type="PositiveRealRankTwoCharacterMultiplierAndLiteralFiniteFold",
         target_type="ResolvedSpectralLawAndExactFiniteImageCertificate",
         actions=["construct actual positive real multiplier", "extend rational scaling by dominated convergence",
                  "resolve divisor orders and Haar Jacobian", "retain metric and critical-log constants",
                  "separate infinite Haar fold from finite aliasing", "check supplied finite torus-fold constructor"],
         guards=["positive real weights are operator not cell data", "primitive nonparallel rank-two forms",
                 "actual integer matrix and finite image", "integer native constructor is separately bounded",
                 "finite computations do not execute analytic proof"],
         residual=["nonabelian or building comparison", "higher-dimensional arrangement guards",
                   "general determinant-approximation towers"],
         proofs=["theory278-spectral.md", "theory278-spectral.json", "theory278-spectral-review.json",
                 "theory278-native.md", "theory278-native.json", "theory278-native-review.json"],
         origin="manual analysis with independent exact review; separate supplied constructor"),
    dict(name="reviewed-mechanism-exposure-and-native-probes",
         source_type="FrozenQuestionsReviewedSourceContractsAndSuppliedInputs",
         target_type="BoundedExposureProbeFeedbackWithProducerAbstention",
         actions=["freeze equal requests and parent source slice", "retain fixed review reservations",
                  "separate positive claims denials and receiver debt", "compare parent and reviewed portfolios",
                  "retain manual alias origin and displaced contacts", "freeze status-envelope correction without replay",
                  "execute eligible probes and retain missing producers"],
         guards=["known recipes are not first-origin discovery", "manual aliases not new retrieval",
                 "literal supplied inputs only", "equal caps not equal realized runtime",
                 "observed harness failure remains evidence", "no default policy promotion"],
         residual=["native Chow and solid object producers", "unconfounded retrieval-policy gain",
                   "general semantic denial classifier", "learned holdout evaluation"],
         proofs=["theory278-search.md", "theory278-search-audit.json", "theory278-search-feedback.json",
                 "theory278-search-full-sections.json", "theory278-search-review.json",
                 "theory278-search-adjudication.json", "theory278-search-probe-attempt-001.json",
                 "theory278-search-probe-attempt-002.json",
                 "theory278-search-probe-correction.md", "theory278-search-probe-correction-freeze.json"],
         origin="prospective parent search plus manually reviewed contracts and known-recipe probes"),
]


def read(path):
    return json.loads((ROOT / path).read_text())


def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode()


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def pin(path):
    return {"path": path, "sha256": sha256((ROOT / path).read_bytes()).hexdigest()}


def generated_pin(path, value):
    return {"path": path, "sha256": sha256(encoded(value)).hexdigest()}


def cards(halo):
    keys = ("id", "expected_type", "discharge_test", "status")
    return sorted([dict(client_id=c["client_id"], **{k: o[k] for k in keys})
                   for c in halo["clients"] for o in c["obligations"]], key=lambda x: x["id"])


def build():
    old, blind = read("theory277-conditioned-halo.json"), read("theory278-blind-halo.json")
    assert cards(old) == cards(blind) == read("halo-deltas/theory277/manifest.json")["conditioned_obligation_cards"]
    clients = deepcopy(old["clients"])
    deltas = {
        "classical-hodge": ("equivariant native Milnor/MHS receiver; actual cycle has two possible Hodge coordinates",
                             "two actual cycle coordinates unevaluated; full support kernel and projective endpoint remain",
                             ["theory278-hodge.md", "theory278-hodge-review.json"]),
        "condensed-perfectoid": ("native pure companions and a mixed selected arithmetic-place object",
                                  "general mixed-place classification and specified geometric/perfectoid effective descent remain",
                                  ["theory278-solid.md", "theory278-solid-review.json"]),
        "discrete-lie": ("scoped real rank-two arrangement law and infinite/finite torus-fold separator",
                         "building/lattice globalization, measurable boundary and rigidity remain",
                         ["theory278-spectral.md", "theory278-spectral-review.json", "theory278-native.md"]),
        "categorical-kahler": ("unchanged", "same-carrier nonlinear moment and native geometric arrow remain", []),
    }
    for c in clients:
        cid = c["client_id"]
        b = next(x for x in blind["clients"] if x["client_id"] == cid)
        spec = read(f"benchmark-clients/{cid}-v31.json")
        assert c["unchanged_spec_digest"] == b["unchanged_spec_digest"] == spec["digest"]
        description, residual, proofs = deltas[cid]
        c.update(inherited_receiver_residual=deepcopy(c["residual_after"]), delta=description,
                 residual_after=residual, residual_before=deepcopy(spec["normalized_residuals"]),
                 standing_residual_ASTs=deepcopy(spec["normalized_residuals"]),
                 frontier_evidence=[pin(p) for p in proofs], blind_result=b["blind_result"],
                 route_change_class="scoped receiver advance" if proofs else "unchanged",
                 conditioned_deep_attack=cid in ("classical-hodge", "condensed-perfectoid"),
                 authority="advisory conditioned packet; independent scoped review; main admission external",
                 standing_obligation_ASTs_unchanged=True,
                 typed_trigger_outcome="scoped native receiver advance, not standing output" if proofs else "no typed native output supplied")
    halo = dict(schema="Theory278ConditionedHalo-v1", baseline_commit=BASE, clients=clients,
                source=pin("theory278-conditioned-halo.md"), blind_packet=pin("theory278-blind-halo.json"),
                parent_conditioned_receipt=pin("theory277-conditioned-halo.json"),
                registry_pin=pin("benchmark-clients/manifest-v31.json"), automatic_promotions=0,
                all_fifteen_hard_gates_remain_open=True, hard_obligations_discharged=0,
                inherited_scoped_exchange_discharge=True, orthogonal_corpus=pin("theory278-corpus.json"),
                no_change_clients=["categorical-kahler"], search_calibration_is_benchmark_adapter=False,
                affected_dependency_closure=["actual-affine-Milnor-and-cycle-response", "native-arithmetic-polynomial-action",
                                             "real-weighted-abelian-arrangement-and-torus-fold"])
    versions = [pin(p) for p in ["atlas-deltas/theory277/atlas/manifest.json", "atlas-deltas/theory277/grammar-manifest.json",
                                  "theory277-coordinate-delta.json", "benchmark-clients/manifest-v31.json",
                                  "theory278-blind-halo.json", "theory278-search-freeze-001.json"]]
    rows = []
    for f in FAMILIES:
        features = {k: deepcopy(f[k]) for k in ("source_type", "target_type", "actions", "guards")}
        features["residual_AST"] = {"op": "persistent-receiver-debt", "obligations": f["residual"]}
        steps = []
        for i, action in enumerate(f["actions"]):
            state = {"construction_AST": {"op": "ordered-construction-prefix", "actions": f["actions"][:i+1]},
                     **{k: features[k] for k in ("source_type", "target_type", "guards", "residual_AST")}}
            steps.append(dict(node=i, action=action, depends_on=[] if i == 0 else [i-1], curated_state=state, state_hash=digest(state)))
        rows.append(dict(schema="Theory278AdvisoryAtlasTrajectory-v1", campaign="Theory278", baseline_commit=BASE,
                         family=f["name"], canonical_features=features, canonical_digest=digest(features),
                         construction_records=steps, versions=versions, provenance=[pin(p) for p in f["proofs"]],
                         origin=f["origin"], terminal_class="useful-partial", authority_before="proposal",
                         authority_after="scoped evidence and independent review; authoritative admission external",
                         manual_decision_required=True, automatic_promotions=0,
                         blindness={"fresh_blind_packet_preceded_frontier": True, "export_curated_after_outcomes": True},
                         learned_model=None, learned_decoding_budget=None,
                         checker_evidence_scope="exact companions and independent reviews remain pinned provenance, not invented per-step executions",
                         state_hash_scope="curated prefixes with persistent debt, not historical execution logs",
                         future_training_status="not admitted; future temporal and whole-family masking required"))
    audit, feedback = read("theory278-search-audit.json"), read("theory278-search-feedback.json")
    assert (audit["retrieval_events"], audit["native_attempts"], audit["checker_calls"], audit["detector_probes"]) == (12, 7, 7, 2)
    assert feedback["independent_calibration_families"] == 3 and feedback["completed_native_cases_replayed"] == 0
    first = read("theory278-search-probe-attempt-001.json")
    second = read("theory278-search-probe-attempt-002.json")
    actual = first["outcomes"] + second["outcomes"]
    assert first["status"] == "failed-retained" and second["inherited_native_calls"] == 2
    assert sum(x.get("checker_calls", 0) for x in actual) == 7
    assert sum(bool(x.get("detector")) for x in actual) == 2
    assert sum(x["status"] == "constructed" for x in actual) == 5
    policy = dict(schema="Theory278Policy-v1", baseline_commit=BASE, source=pin("theory278-policy.md"),
                  exporter=pin("apoly/theory278_auxiliary.py"), protocol=pin("atlas-trajectory-synthesis-protocol.md"),
                  trajectories=rows, families=4, canonical_records=4, action_steps=sum(len(x["construction_records"]) for x in rows),
                  raw_provenance_references=sum(len(x["provenance"]) for x in rows),
                  grouping_sizes={x["family"]: len(x["provenance"]) for x in rows}, duplicate_quotient_size=None,
                  duplicate_metric_guard="grouped provenance is not a count of independent examples or literal duplicate records",
                  effective_independent_sample_size=None,
                  independence="four mathematical/export families; all source, review, companion and repeated-arm receipts grouped; statistical independence not asserted",
                  canonicalization="local sequential addresses and sorted serialization; no unproved coherence quotient",
                  recurring_actions=["advisory canonical export", "deterministic symbolic baseline and guard evaluation"],
                  search_receipts=[pin(p) for p in FAMILIES[-1]["proofs"]],
                  search_measurements=dict(symbolic_runs=12, equal_request_pairs=6, fixed_review_reservations=24,
                                           native_attempts=7, primitive_checker_calls=7, exact_detector_probes=2,
                                           calibration_mathematical_families=3, completed_cases_replayed=0,
                                           source_origin="known recipes plus manually reviewed contract exposure and supplied inputs",
                                           unconfounded_policy_gain_claimed=False, first_origin_discovery_claimed=False,
                                           source_reading_cost_controlled=False,
                                           declared_equal_budgets_are_equal_runtime=False, default_promoted=False),
                  separate_native_constructor=dict(record=pin("theory278-native.json"), description=pin("theory278-native.md"),
                                                   independent_review=pin("theory278-native-review.json"),
                                                   family=FAMILIES[2]["name"], search_origin=False,
                                                   search_frozen_rule_interface_counts=[80, 86], later_rule_interface_counts=[81, 87],
                                                   catalogue_sections=54, runtime_analytic_proof=False, generic_atlas_record_binding=False),
                  learning_readiness=dict(gate="closed", training_enabled=False, weights_written=False,
                                          return_conditioning_enabled=False, reinforcement_learning_enabled=False,
                                          temporal_holdout=False, whole_lineage_holdout=False, learned_hostile_abstention=None,
                                          calibration=None, equal_checker_learned_gain=None,
                                          leakage_audit="curation sees outcomes; mask later reviews, terminal data and companion receipts using temporal and whole-family splits"),
                  automatic_promotions=0)
    assert policy["action_steps"] == 26
    assert cards(halo) == cards(old) and len(cards(halo)) == 15
    manifest = dict(schema="Theory278HaloManifest-v1", baseline_commit=BASE,
                    parent_manifest=pin("halo-deltas/theory277/manifest.json"),
                    conditioned_receipt=generated_pin("theory278-conditioned-halo.json", halo),
                    packets=[pin("theory278-blind-halo.json"), pin("theory278-corpus.json"), generated_pin("theory278-policy.json", policy)],
                    parent_obligation_count=15, target_obligation_count=15, delta_obligation_count=0,
                    conditioned_obligation_cards=cards(halo), parent_obligation_digest=digest(cards(old)),
                    target_obligation_digest=digest(cards(halo)), obligation_roundtrip_validated=True,
                    standing_residual_ASTs_unchanged=True, all_cards_open=True,
                    global_hard_obligations_discharged=0, automatic_promotions=0)
    return {"theory278-policy.json": policy, "theory278-conditioned-halo.json": halo,
            "halo-deltas/theory278/manifest.json": manifest}


def check():
    expected = build()
    pins = set()
    def visit(x):
        if isinstance(x, dict):
            if "path" in x and "sha256" in x:
                assert pin(x["path"])["sha256"] == x["sha256"], x["path"]
                pins.add(x["path"])
            for v in x.values():
                visit(v)
        elif isinstance(x, list):
            for v in x:
                visit(v)
    for path, record in expected.items():
        assert read(path) == record, path
        assert (ROOT / path).read_bytes() == encoded(record), path
        visit(record)
    halo = expected["theory278-conditioned-halo.json"]
    assert all(c["status"] == "open" for c in cards(halo))
    for c in halo["clients"]:
        spec = read(f"benchmark-clients/{c['client_id']}-v31.json")
        assert c["standing_residual_ASTs"] == c["residual_before"] == spec["normalized_residuals"]
        assert cards({"clients": [c]}) == cards({"clients": [{"client_id": c["client_id"], "obligations": spec["hard_obligations"]}]})
    return dict(families=4, actions=26, hard_obligations=15, standing_residual_ASTs_identical=True,
                pins_checked=len(pins), native_attempts=7, primitive_checker_calls=7, detector_probes=2,
                training_enabled=False, automatic_promotions=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check() if args.check else build(), sort_keys=True, indent=2))
