"""Read-only advisory Theory280 halo/policy export, adapted from Theory279.

--emit prints the three append-only JSON artifacts; --check verifies installed
bytes and pins. Never executes native probes, trains, admits, or writes files.
Completed actual probes and independent review packets are required inputs.
"""
import argparse
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "e46e760af8b05f00c936f682456d6a20d09f3776"
FAMILIES = [
    dict(name="actual-hodge-localization-and-product-trace",
         source_type="ActualProperNormalizationAndRationalCompactSupportProjector",
         target_type="WeightFilteredLocalizationAndProperOpenProductTraceResidual",
         actions=["prove equivariant vanishing on the first two cuts", "identify weight-three boundary and localization extension",
                  "prove proper pullback and compact-support lift independence", "construct finite etale product cover and quarter trace",
                  "realize full-center strict transform as normalization", "extend degree-eight boundary cover through both q-zero fibres"],
         guards=["same actual affine fourfold and normalization", "inverse-self-adjoint rational projector",
                 "proper product map into named open, not whole fourfold", "actual MHS weights and complex-oriented trace",
                 "remaining A1 singularities and infinity not resolved"],
         residual=["evaluate actual weight-four compact trace", "affine Chow and full support kernel",
                   "projective infinity and filtered comparison", "global target cycle span"],
         proofs=["theory280-hodge.md", "theory280-hodge.json", "theory280-hodge-review.md", "theory280-hodge-review.json", "theory280-corpus.json"],
         origin="manual same-receiver geometry; independently reviewed with exact source-scoped support hypotheses"),
    dict(name="faithful-native-solid-scalars-and-mixed-jets",
         source_type="SpecifiedPrueferCotensorAndNativeLocalizationTriangle",
         target_type="FaithfulCompletedScalarSubalgebraAndCoherentMixedJetMaps",
         actions=["identify quotient transition maps before localization", "construct derived inverse-limit algebra and localized action",
                  "transport specified scalar action through quotient", "prove faithfulness by compact-domain finite-cell obstruction",
                  "prove strict tensor-ring enlargement and native inverse", "construct mixed-jet action and separate completion orders"],
         guards=["limit before t-localization", "one common lower exponent and uniform 2-denominator bounds",
                 "actual native multiplication and coherent action", "sections used only in valid obstruction direction",
                 "supplied subalgebra not full endomorphism algebra"],
         residual=["full native endomorphism algebra and extra shifted maps", "general arithmetic places",
                   "specified geometric perfectoid realization"],
         proofs=["theory280-solid.md", "theory280-solid-design.json", "theory280-solid.json", "theory280-solid-review.md", "theory280-solid-review.json", "theory280-solid-validation.md"],
         origin="manual native algebra and map-level faithfulness; finite companions grouped"),
    dict(name="persistent-fourier-relations-and-disconnected-spectral-laws",
         source_type="ActualFiniteSubgroupHaarMeasuresAndFixedThreeCharacterMultiplier",
         target_type="PersistentClosedSubgroupReducedDeterminantAndSuppliedLatticeMoments",
         actions=["classify eventual Fourier relation lattices", "retain nonsaturation and finite component data",
                  "derive exact finite reduced-log and zero-mass formulas", "prove fixed-family convergence without unbounded weak exchange",
                  "exhibit disconnected half-arcsine law and lost-isotropy hostile", "compute finite Laurent moments for supplied bounded lattice"],
         guards=["actual subgroups with Haar measures", "fixed positive weights; integral weights for integral chain realization",
                 "reduced determinant omits kernel", "no finite-prefix certification of persistent relations",
                 "bounded native constructor does not execute infinite analysis"],
         residual=["more divisor characters and intersections", "nonabelian or building comparison",
                   "general determinant towers and native geometric globalization"],
         proofs=["theory280-spectral.md", "theory280-spectral.json", "theory280-spectral-review.md", "theory280-spectral-review.json", "theory280-native.md", "theory280-native-review.json"],
         origin="main/manual Fourier proof and explicit producer, not retrieved first-origin discovery"),
    dict(name="paid-ordinary-ac-coordinate-transport",
         source_type="InverseFreeGroupImagesWithNativeBasisWitnessAndRecognizedCoordinateTuple",
         target_type="LiteralOrderedOrdinaryACCertificateWithPaidResourceProfile",
         actions=["check inverse generator images and native basis witness", "transport every coordinate move with reverse-letter conjugations",
                  "pay inverse basis correction to literal target", "derive expanded atom peak and work bounds",
                  "prove strict recognizer extension on an all-word family", "test frozen cost-aware portfolio and retain resource losses"],
         guards=["fourteen ordinary moves only", "no free basis or target-orbit change", "all expanded and no-op atoms paid",
                 "depth-two deployed witness enumeration is bounded", "atom preference is not peak/work or runtime dominance"],
         residual=["resource-nondominated proposal sets", "fresh generic evaluation",
                   "primitive cores outside bounded recognizer", "difficult ordinary AC instances"],
         proofs=["theory280-ac-proof.md", "theory280-ac.md", "theory280-ac-design.json", "theory280-ac.json", "theory280-ac-supplement.json", "theory280-ac-review.md", "theory280-ac-review.json"],
         origin="manual paid transport and prospectively selected finite panel; all arms and paths grouped"),
    dict(name="same-germ-triple-gamma-confluence",
         source_type="SeparatedTripleGammaMellinIntegralWithUniformContourGuards",
         target_type="HolomorphicDividedDifferenceBasisAndSameSolutionConfluentMonodromy",
         actions=["establish parameter-uniform contour convergence", "derive guarded differential equation",
                  "construct holomorphic divided-difference basis and stable Wronskian", "match actual Mellin germ by residues and remainder",
                  "remove stable-coefficient collision singularities", "recover length-three unipotent response of same solution"],
         guards=["5/4 less than Re(a) less than 2 and absolute epsilon less than 1/8",
                 "initial strip absolute Im(L) less than 2pi", "unit contour shift must avoid right poles",
                 "left-shifted germ is not same homogeneous solution", "finite algebra does not prove uniform continuation"],
         residual=["arbitrary Gamma-packet collision and continuation", "general singularity classification",
                   "native geometric or nonabelian realization"],
         proofs=["theory280-mellin.md", "theory280-mellin.json", "theory280-mellin-review.md", "theory280-mellin-review.json"],
         origin="manual controlled collision family and inherited same-germ receiver; not search origin"),
    dict(name="matched-source-reading-and-manual-native-probe-feedback",
         source_type="FrozenFiveQuestionsTwoMatchedArmsAndTenReservedSourceCards",
         target_type="SourceDeepRoleAdjudicationWithSeparateLiteralProbeFeedback",
         actions=["freeze five frontier-conditioned questions and matched budgets", "run two arms and retain ten fixed reservations",
                  "read exact raw records and linked source passages", "adjudicate known-input partials and false role contacts",
                  "separately validate manual supplied-lattice positive and hostile probes"],
         guards=["named seeds are known inputs not blind discoveries", "reservation not rewritten after outcomes",
                 "metadata token matches are not native producers", "manual constructor not source-origin success",
                 "equal caps not equal consumed work or runtime"],
         residual=["actual compact-support trace producer", "native solid-object producer",
                   "unconfounded retrieval-policy gain", "learned temporal and whole-family evaluation"],
         proofs=["theory280-search-design.json", "theory280-search-freeze.json", "theory280-search.md", "theory280-search-adjudication.md", "theory280-search-review.md", "theory280-search-review.json", "theory280-probe-attempt-001.json", "apoly/theory280_search_probes.py", "search-examples/t280-lattice-goal.json", "theory280-search-probes.json"],
         origin="frontier-conditioned manual questions, exact source review, separately manual constructor"),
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


def actual_probe_measurements():
    probes = read("theory280-search-probes.json")
    failed = read("theory280-probe-attempt-001.json")
    assert failed["status"] == "failed-before-checker"
    assert failed["actual_checker_calls"] == failed["completed_probe_cases"] == failed["completed_cases_replayed"] == 0
    expected = {"disconnected", "identity-component", "finite", "dependent", "boolean"}
    assert len(probes["events"]) == 5 and {e["case"] for e in probes["events"]} == expected
    assert probes["source_to_object_bindings"] == probes["automatic_promotions"] == 0
    for event in probes["events"]:
        assert pin(event["receipt"]["path"]) == event["receipt"]
        record = read(event["receipt"]["path"])
        actual = record["result"]
        assert record["case"] == event["case"]
        assert actual["status"] == event["result_status"]
        assert actual["checker_calls"] == event["checker_calls"]
        if event["case"] in ("dependent", "boolean"):
            assert actual["status"] == "no-certificate" and actual["certificate"] is None
            assert actual["events"][0]["result"]["status"] == "rejected"
        else:
            assert actual["status"] == "constructed" and actual["certificate"] is not None
    statuses = Counter(e["result_status"] for e in probes["events"])
    assert statuses == Counter({"constructed": 3, "no-certificate": 2})
    return probes, dict(native_attempts=len(probes["events"]), positive_constructions=statuses["constructed"],
                       hostile_cases=statuses["no-certificate"], actual_result_statuses=dict(statuses),
                       retained_prechecker_harness_failures=1, failed_harness_checker_calls=0,
                       completed_probe_cases_replayed=0,
                       primitive_checker_calls=sum(e["checker_calls"] for e in probes["events"]))


def build():
    probes, measurements = actual_probe_measurements()
    for family in FAMILIES:
        for path in family["proofs"]:
            pin(path)
    old, blind = read("theory279-conditioned-halo.json"), read("theory280-blind-halo.json")
    assert cards(old) == cards(blind) == read("halo-deltas/theory279/manifest.json")["conditioned_obligation_cards"]
    clients = deepcopy(old["clients"])
    deltas = {
        "classical-hodge": ("actual compact-support localization and proper product trace; full q-zero boundary cover",
                             "actual weight-four trace unevaluated; affine Chow, full support kernel, filtered comparison, projective infinity and global cycle span remain", 0),
        "condensed-perfectoid": ("faithful native completed scalar algebra and coherent mixed-jet subalgebra",
                                  "full native endomorphism algebra, general arithmetic places and specified geometric perfectoid realization remain", 1),
        "discrete-lie": ("persistent Fourier closed subgroups, disconnected spectral law and bounded supplied-lattice moments",
                         "nonabelian or building globalization, measurable boundary, rigidity and general determinant towers remain", 2),
        "categorical-kahler": ("unchanged", "same-carrier nonlinear moment and native geometric arrow remain", None),
    }
    for c in clients:
        cid = c["client_id"]
        b = next(x for x in blind["clients"] if x["client_id"] == cid)
        spec = read(f"benchmark-clients/{cid}-v31.json")
        assert c["unchanged_spec_digest"] == b["unchanged_spec_digest"] == spec["digest"]
        assert b["obligations"] == c["obligations"] == spec["hard_obligations"]
        assert c["standing_residual_ASTs"] == spec["normalized_residuals"]
        description, residual, family = deltas[cid]
        proofs = [] if family is None else FAMILIES[family]["proofs"]
        c.update(inherited_receiver_residual=deepcopy(c["residual_after"]), delta=description,
                 residual_after=residual, residual_before=deepcopy(spec["normalized_residuals"]),
                 standing_residual_ASTs=deepcopy(spec["normalized_residuals"]),
                 frontier_evidence=[pin(p) for p in proofs], blind_result=b["blind_result"],
                 route_change_class="scoped receiver advance" if proofs else "unchanged",
                 conditioned_deep_attack=cid in ("classical-hodge", "condensed-perfectoid"),
                 authority="advisory conditioned packet; independent scoped review; main admission external",
                 standing_obligation_ASTs_unchanged=True,
                 typed_trigger_outcome="scoped same-receiver advance, not standing output" if proofs else "no typed native output supplied")
    halo = dict(schema="Theory280ConditionedHalo-v1", baseline_commit=BASE, clients=clients,
                source=pin("theory280-conditioned-halo.md"), blind_packet=pin("theory280-blind-halo.json"),
                parent_conditioned_receipt=pin("theory279-conditioned-halo.json"), registry_pin=pin("benchmark-clients/manifest-v31.json"),
                automatic_promotions=0, all_fifteen_hard_gates_remain_open=True, hard_obligations_discharged=0,
                inherited_scoped_exchange_discharge=old["inherited_scoped_exchange_discharge"],
                orthogonal_corpus=pin("theory280-corpus.json"), no_change_clients=["categorical-kahler"],
                search_calibration_is_benchmark_adapter=False, ac_is_fifth_standing_client=False,
                mellin_is_additional_standing_client=False,
                affected_dependency_closure=[FAMILIES[i]["name"] for i in range(3)])
    versions = [pin(p) for p in ["atlas-deltas/theory279/atlas/manifest.json", "atlas-deltas/theory279/grammar-manifest.json",
                                  "theory279-coordinate-delta.json", "benchmark-clients/manifest-v31.json",
                                  "theory280-blind-halo.json", "theory280-search-freeze.json"]]
    rows = []
    for f in FAMILIES:
        features = {k: deepcopy(f[k]) for k in ("source_type", "target_type", "actions", "guards")}
        features["residual_AST"] = {"op": "persistent-receiver-debt", "obligations": f["residual"]}
        steps = []
        for i, action in enumerate(f["actions"]):
            state = {"construction_AST": {"op": "ordered-construction-prefix", "actions": f["actions"][:i+1]},
                     **{k: features[k] for k in ("source_type", "target_type", "guards", "residual_AST")}}
            steps.append(dict(node=i, action=action, depends_on=[] if i == 0 else [i-1], curated_state=state, state_hash=digest(state)))
        rows.append(dict(schema="Theory280AdvisoryAtlasTrajectory-v1", campaign="Theory280", baseline_commit=BASE,
                         family=f["name"], canonical_features=features, canonical_digest=digest(features),
                         construction_records=steps, versions=versions, provenance=[pin(p) for p in f["proofs"]],
                         origin=f["origin"], terminal_class="useful-partial", authority_before="proposal",
                         authority_after="scoped evidence and independent review; authoritative admission external",
                         manual_decision_required=True, automatic_promotions=0,
                         blindness={"fresh_blind_packet_preceded_frontier": True, "export_curated_after_outcomes": True},
                         learned_model=None, learned_decoding_budget=None,
                         checker_evidence_scope="pinned exact companions, native paths, reviews and hostile receipts; no invented per-step execution",
                         state_hash_scope="curated prefixes with persistent debt, not historical execution logs",
                         future_training_status="not admitted; future temporal and whole-family masking required"))
    design, review = read("theory280-search-design.json"), read("theory280-search-review.json")
    assert len(design["questions"]) == 5 and design["expected_arms"] == 10
    assert len(review["cards"]) == 10 and len(review["raw_records"]) == 14
    assert Counter(c["classification"] for c in review["cards"]) == Counter({"partial": 7, "false": 3})
    for card in review["cards"]:
        assert pin(card["arm"]["path"]) == card["arm"]
        assert card["source_bindings"] == card["native_checker_calls"] == card["useful_new_ingredient_count"] == 0
    assert review["summary"]["useful_new_ingredients"] == review["summary"]["first_origin_discoveries"] == 0
    assert not review["frozen_arms_rewritten"]
    query_pins = [pin(f"theory280-search-{q['id']}-{arm}.json") for q in design["questions"] for arm in ("off", "on")]
    measurements.update(symbolic_questions=5, matched_arms_per_question=2, actual_search_runs=10,
                        fixed_review_reservations=10, occupied_payload_positions=20, unique_raw_records=14,
                        partial_known_recovery_cards=7, false_role_cards=3, useful_new_ingredients=0,
                        complete_known_recovery_cards=0, source_to_object_bindings=0,
                        source_card_checker_calls=0, source_origin="frontier-conditioned manual questions; separately manual supplied producer",
                        first_origin_discovery_claimed=False, unconfounded_policy_gain_claimed=False,
                        learned_comparison=False, equal_checker_learned_gain=None,
                        declared_equal_budgets_are_equal_runtime=False, default_promoted=False,
                        source_review_cost=deepcopy(review["cost"]))
    policy = dict(schema="Theory280Policy-v1", baseline_commit=BASE, source=pin("theory280-policy.md"),
                  exporter=pin("apoly/theory280_auxiliary.py"), adapted_from=pin("apoly/theory279_auxiliary.py"),
                  protocol=pin("atlas-trajectory-synthesis-protocol.md"), trajectories=rows,
                  families=6, canonical_records=6, action_steps=sum(len(x["construction_records"]) for x in rows),
                  raw_provenance_references=sum(len(x["provenance"]) for x in rows),
                  grouping_sizes={x["family"]: len(x["provenance"]) for x in rows}, duplicate_quotient_size=None,
                  duplicate_metric_guard="grouped provenance, selected panels and repeated arms are not independent examples",
                  effective_independent_sample_size=None,
                  independence="six mathematical/export families; source, companion, review and repeated-arm receipts grouped; independence not asserted",
                  canonicalization="local sequential addresses and sorted serialization; no unproved coherence quotient",
                  recurring_actions=["advisory canonical export", "matched symbolic source-review baseline and exact guard evaluation"],
                  search_receipts=[pin(p) for p in FAMILIES[-1]["proofs"]] + query_pins,
                  probe_receipts=[x["receipt"] for x in probes["events"]], search_measurements=measurements,
                  separate_native_constructor=dict(description=pin("theory280-native.md"), independent_review=pin("theory280-native-review.json"),
                                                   source_type="RelationLatticeMomentInput", target_type="RelationLatticeMomentCertificate",
                                                   family=FAMILIES[2]["name"], search_origin=False,
                                                   generic_atlas_record_binding=False, runtime_analytic_proof=False),
                  learning_readiness=dict(gate="closed", training_enabled=False, weights_written=False,
                                          return_conditioning_enabled=False, reinforcement_learning_enabled=False,
                                          temporal_holdout=False, whole_lineage_holdout=False, learned_hostile_abstention=None,
                                          calibration=None, equal_checker_learned_gain=None,
                                          leakage_audit="curation sees outcomes; mask later reviews, terminal data and same-family companions with temporal and whole-family splits"),
                  automatic_promotions=0)
    assert policy["action_steps"] == 35
    assert cards(halo) == cards(old) and len(cards(halo)) == 15
    manifest = dict(schema="Theory280HaloManifest-v1", baseline_commit=BASE,
                    parent_manifest=pin("halo-deltas/theory279/manifest.json"),
                    conditioned_receipt=generated_pin("theory280-conditioned-halo.json", halo),
                    packets=[pin("theory280-blind-halo.json"), pin("theory280-corpus.json"), generated_pin("theory280-policy.json", policy)],
                    parent_obligation_count=15, target_obligation_count=15, delta_obligation_count=0,
                    conditioned_obligation_cards=cards(halo), parent_obligation_digest=digest(cards(old)),
                    target_obligation_digest=digest(cards(halo)), obligation_roundtrip_validated=True,
                    standing_residual_ASTs_unchanged=True, all_cards_open=True,
                    global_hard_obligations_discharged=0, automatic_promotions=0)
    return {"theory280-policy.json": policy, "theory280-conditioned-halo.json": halo,
            "halo-deltas/theory280/manifest.json": manifest}


def check():
    expected, pins = build(), set()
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
    halo = expected["theory280-conditioned-halo.json"]
    assert len(halo["clients"]) == 4 and all(c["status"] == "open" for c in cards(halo))
    for c in halo["clients"]:
        spec = read(f"benchmark-clients/{c['client_id']}-v31.json")
        assert c["standing_residual_ASTs"] == c["residual_before"] == spec["normalized_residuals"]
        assert c["obligations"] == spec["hard_obligations"]
    return dict(families=6, actions=35, standing_clients=4, hard_obligations=15,
                standing_residual_ASTs_identical=True, pins_checked=len(pins), native_attempts=5,
                primitive_checker_calls=expected["theory280-policy.json"]["search_measurements"]["primitive_checker_calls"],
                search_reserved_cards=10, partial_cards=7, false_cards=3, useful_new_ingredients=0,
                training_enabled=False, automatic_promotions=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check() if args.check else build(), sort_keys=True, indent=2))
