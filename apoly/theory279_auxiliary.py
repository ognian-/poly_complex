"""Advisory Theory279 halo/policy export, adapted from Theory278's exporter.

The immediate parent is Theory278, including all standing cards and ASTs.
--emit prints append-only artifacts; --check checks installed bytes and pins.
No native execution, learned model, authoritative admission or external write.
"""
import argparse
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "bc224f56132d652ea8eb3d18b9de4e9fd31a8e06"
FAMILIES = [
    dict(name="actual-cycle-projector-and-boundary-trace",
         source_type="ActualProperNormalizationAndSignedCyclePair",
         target_type="RationalCycleProjectorAndCompactSupportTraceResidual",
         actions=["classify coordinate-monomial cycle stabilizer", "construct rational Hodge projector",
                  "retain inverse-pullback variance and signed cycle identity", "resolve eight boundary branches",
                  "compute exceptional incidence detector", "reduce actual class to unevaluated trace"],
         guards=["same actual affine fourfold and proper normalization", "rational MHS and exact TS twist and Tate-typed trace",
                 "cohomological sign is not Chow equality", "boundary calculation restricted to q nonzero",
                 "exceptional detector does not evaluate ambient class"],
         residual=["evaluate actual compact-support trace", "affine Chow class and full support kernel",
                   "excluded boundary points and projective endpoint", "second-block transport"],
         proofs=["theory279-hodge.md", "theory279-hodge.json", "theory279-hodge-review.json", "theory279-corpus.json"],
         origin="manual receiver-local cycle mathematics with separately source-scoped twist control"),
    dict(name="repeated-mixed-place-native-jets-and-composition",
         source_type="FixedPrimitiveMixedIntegerPolynomialPowersOnNativeShift",
         target_type="NativeArithmeticJetsAndRelativeDerivedCompositionCategory",
         actions=["correct nilpotent integral lattice", "prove all-index Pruefer coefficient sequence",
                  "transport specified native cotensor and Jordan action", "retain positive-place completion",
                  "apply separability projection to actual maps", "construct relative dg composition model"],
         guards=["products and cotensor before t-localization", "fixed polynomial and positive multiplicity",
                 "coefficient sequence initially omega-eta linear", "primitive does not mean pure-denominator",
                 "specified Q2 action does not make arbitrary maps Q2 linear", "native endomorphism algebra remains uncomputed"],
         residual=["compute actual endomorphism algebra and Q2-linear subalgebra",
                   "multiple bad primes and nonsplit local extensions", "specified geometric perfectoid receiver"],
         proofs=["theory279-solid.md", "theory279-solid.json", "theory279-solid-review.json"],
         origin="manual native arithmetic and relative composition proof; finite companions are one family"),
    dict(name="character-kernel-spectra-and-controlled-finite-covers",
         source_type="ThreeAddressedFiniteCharacterKernelsAndPositiveWeights",
         target_type="ExactRankPseudodeterminantAndGuardedLogarithmicLimit",
         actions=["retain three addressed character kernels", "derive cyclotomic factor products",
                  "prove quantitative normalized log bound", "separate three-order escape from all Fourier modes",
                  "retain dynamic-aliasing hostile", "execute supplied bounded integer constructor"],
         guards=["nonsingular integer matrix may be singular modulo quotient", "zero spectrum retained separately",
                 "real weights are spectral not integral chain data", "three escaping orders do not imply full weak convergence",
                 "finite constructor does not execute infinite analysis"],
         residual=["nonabelian or building comparison", "general determinant-approximation towers",
                   "native geometric globalization"],
         proofs=["theory279-spectral.md", "theory279-spectral.json", "theory279-spectral-proof-addendum.json", "theory279-spectral-review.json",
                 "theory279-native.md", "theory279-native-review.json"],
         origin="main/manual spectral proof and supplied producer, not retrieved first-origin discovery"),
    dict(name="ordinary-ac-cyclic-streaming-and-cost-separation",
         source_type="UnimodularRankTwoTupleWithCyclicCoreUniqueOccurrence",
         target_type="LiteralOrderedOrdinaryACCertificateWithExactResourceProfile",
         actions=["pay cyclic exposure and triangular normalization", "stream original letters with carried power invariant",
                  "prove cancellation-safe atom peak and work formulas", "pay singleton sign and row alignment",
                  "separate streaming from named quadratic factor policy", "compare literal compiler and C2 panel paths"],
         guards=["fourteen ordinary moves only", "literal signed reduced words and positive ordered target",
                 "no free cyclic conjugation or row swap", "finite replay is not universal proof",
                 "named compiler improvement is not native optimality or generic search gain"],
         residual=["guard-preserving cost-aware portfolio", "fresh generic evaluation panel",
                   "primitive cores outside recognizer", "difficult ordinary AC instances"],
         proofs=["theory279-ac-proof.md", "theory279-ac.md", "theory279-ac-design.json", "theory279-ac.json",
                 "theory279-ac-supplement.json", "theory279-ac-review.json"],
         origin="manual streaming compiler and prospective structurally selected comparison; all traces grouped"),
    dict(name="source-reading-queue-and-supplied-native-probe-feedback",
         source_type="FrozenFrontierConditionedQuestionsAndSourcePayloads",
         target_type="ReviewedContactsWithLiteralProbeFeedbackAndProducerAbstention",
         actions=["freeze five questions and twenty reading reservations", "review eighteen occupied source payloads",
                  "retain nonresponsive AC and spectral contacts", "separate literal producers from text proximity",
                  "execute declared positive and hostile supplied-input probes"],
         guards=["frontier-conditioned questions are not blind first-origin tests", "unfilled slots remain unfilled",
                 "no arbitrary source-record input binding", "manual producer is not a search win",
                 "equal declared caps do not mean equal consumed work"],
         residual=["actual Hodge trace producer", "native solid object producer",
                   "unconfounded retrieval-policy gain", "learned temporal and whole-lineage evaluation"],
         proofs=["theory279-search-design.md", "theory279-search-freeze.json", "theory279-search-adjudication.md",
                 "theory279-search-adjudication.json", "theory279-search-review.json",
                 "theory279-search-probe-attempt-001.json", "apoly/theory279_search_probes.py",
                 "search-examples/t279-kernel-goal.json", "theory279-search-probes.json"],
         origin="manual frontier questions and source review; separately manually originated literal constructor"),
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
    # Read actual completed probes before constructing any putative final packet.
    probes = read("theory279-search-probes.json")
    for family in FAMILIES:
        for path in family["proofs"]:
            pin(path)
    old, blind = read("theory278-conditioned-halo.json"), read("theory279-blind-halo.json")
    assert cards(old) == cards(blind) == read("halo-deltas/theory278/manifest.json")["conditioned_obligation_cards"]
    clients = deepcopy(old["clients"])
    deltas = {
        "classical-hodge": ("single-cycle rational projector, eight native boundary branches, exact unevaluated trace",
                             "actual compact-support trace unevaluated; affine Chow, full support kernel, omitted boundary and projective endpoint remain", 0),
        "condensed-perfectoid": ("all-multiplicity mixed-place native jets and relative compositional dg category",
                                  "actual endomorphism algebra, general arithmetic places and specified geometric perfectoid receiver remain", 1),
        "discrete-lie": ("addressed finite character-kernel rank and pseudodeterminant with controlled logarithmic cover limit",
                         "building or nonabelian globalization, measurable boundary, rigidity and general determinant towers remain", 2),
        "categorical-kahler": ("unchanged", "same-carrier nonlinear moment and native geometric arrow remain", None),
    }
    for c in clients:
        cid = c["client_id"]
        b = next(x for x in blind["clients"] if x["client_id"] == cid)
        spec = read(f"benchmark-clients/{cid}-v31.json")
        assert c["unchanged_spec_digest"] == b["unchanged_spec_digest"] == spec["digest"]
        assert cards({"clients": [c]}) == cards({"clients": [b]})
        assert b["obligations"] == spec["hard_obligations"]
        # The parent stores compact cards; retain their literal fields and
        # carry the unchanged specification statements already in the blind.
        c["obligations"] = deepcopy(b["obligations"])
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
                 typed_trigger_outcome="scoped native receiver advance, not standing output" if proofs else "no typed native output supplied")
    halo = dict(schema="Theory279ConditionedHalo-v1", baseline_commit=BASE, clients=clients,
                source=pin("theory279-conditioned-halo.md"), blind_packet=pin("theory279-blind-halo.json"),
                parent_conditioned_receipt=pin("theory278-conditioned-halo.json"),
                registry_pin=pin("benchmark-clients/manifest-v31.json"), automatic_promotions=0,
                all_fifteen_hard_gates_remain_open=True, hard_obligations_discharged=0,
                inherited_scoped_exchange_discharge=True, orthogonal_corpus=pin("theory279-corpus.json"),
                no_change_clients=["categorical-kahler"], search_calibration_is_benchmark_adapter=False,
                ac_is_fifth_standing_client=False,
                affected_dependency_closure=["actual-proper-cycle-projector-and-trace", "native-mixed-arithmetic-jets-and-composition",
                                             "finite-character-kernels-and-controlled-covers"])
    versions = [pin(p) for p in ["atlas-deltas/theory278/atlas/manifest.json", "atlas-deltas/theory278/grammar-manifest.json",
                                  "theory278-coordinate-delta.json", "benchmark-clients/manifest-v31.json",
                                  "theory279-blind-halo.json", "theory279-search-freeze.json"]]
    rows = []
    for f in FAMILIES:
        features = {k: deepcopy(f[k]) for k in ("source_type", "target_type", "actions", "guards")}
        features["residual_AST"] = {"op": "persistent-receiver-debt", "obligations": f["residual"]}
        steps = []
        for i, action in enumerate(f["actions"]):
            state = {"construction_AST": {"op": "ordered-construction-prefix", "actions": f["actions"][:i+1]},
                     **{k: features[k] for k in ("source_type", "target_type", "guards", "residual_AST")}}
            steps.append(dict(node=i, action=action, depends_on=[] if i == 0 else [i-1], curated_state=state, state_hash=digest(state)))
        rows.append(dict(schema="Theory279AdvisoryAtlasTrajectory-v1", campaign="Theory279", baseline_commit=BASE,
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
    freeze, adjudication = read("theory279-search-freeze.json"), read("theory279-search-adjudication.json")
    assert len(freeze["questions"]) == 5
    assert (adjudication["reserved_slots"], adjudication["occupied_slots"], adjudication["empty_slots"]) == (20, 18, 2)
    assert len(adjudication["rows"]) == 18 and adjudication["all_occupied_reservations_reviewed"]
    assert len(probes["events"]) == 5 and probes["source_to_object_bindings"] == 0
    failed = read("theory279-search-probe-attempt-001.json")
    assert failed["status"] == "failed-before-checker"
    assert failed["actual_checker_calls"] == failed["completed_probe_cases"] == failed["completed_cases_replayed"] == 0
    statuses = Counter(x["result_status"] for x in probes["events"])
    assert statuses == Counter({"constructed": 3, "no-certificate": 2})
    for event in probes["events"]:
        actual = read(event["receipt"]["path"])["result"]
        assert actual["status"] == event["result_status"]
        assert actual["checker_calls"] == event["checker_calls"]
        if event["case"] in ("fractional", "singular"):
            assert actual["status"] == "no-certificate" and actual["certificate"] is None
            assert actual["events"][0]["result"]["status"] == "rejected"
        else:
            assert actual["status"] == "constructed"
    query_pins = [pin(f"theory279-search-query-{key}.json") for key, _ in freeze["questions"]]
    policy = dict(schema="Theory279Policy-v1", baseline_commit=BASE, source=pin("theory279-policy.md"),
                  exporter=pin("apoly/theory279_auxiliary.py"), protocol=pin("atlas-trajectory-synthesis-protocol.md"),
                  trajectories=rows, families=5, canonical_records=5, action_steps=sum(len(x["construction_records"]) for x in rows),
                  raw_provenance_references=sum(len(x["provenance"]) for x in rows),
                  grouping_sizes={x["family"]: len(x["provenance"]) for x in rows}, duplicate_quotient_size=None,
                  duplicate_metric_guard="grouped provenance is not independent examples or literal duplicate count",
                  effective_independent_sample_size=None,
                  independence="five mathematical/export families; source, companion, review and repeated-arm receipts grouped; independence not asserted",
                  canonicalization="local sequential addresses and sorted serialization; no unproved coherence quotient",
                  recurring_actions=["advisory canonical export", "deterministic symbolic source-review baseline and exact guard evaluation"],
                  search_receipts=[pin(p) for p in FAMILIES[-1]["proofs"]] + query_pins,
                  probe_receipts=[x["receipt"] for x in probes["events"]],
                  search_measurements=dict(symbolic_queries=5, fixed_review_reservations=20, occupied_review_reservations=18,
                                           empty_review_reservations=2, native_attempts=5, positive_constructions=3, hostile_cases=2,
                                           primitive_checker_calls=sum(x["checker_calls"] for x in probes["events"]),
                                           retained_prechecker_harness_failures=1, failed_harness_checker_calls=0,
                                           completed_probe_cases_replayed=0,
                                           actual_result_statuses=dict(statuses), source_to_object_bindings=0,
                                           source_origin="frontier-conditioned manual questions, source contacts and separately manual supplied producer",
                                           first_origin_discovery_claimed=False, unconfounded_policy_gain_claimed=False,
                                           learned_comparison=False, equal_checker_learned_gain=None,
                                           declared_equal_budgets_are_equal_runtime=False, default_promoted=False),
                  separate_native_constructor=dict(description=pin("theory279-native.md"), independent_review=pin("theory279-native-review.json"),
                                                   family=FAMILIES[2]["name"], search_origin=False, generic_atlas_record_binding=False,
                                                   runtime_analytic_proof=False),
                  learning_readiness=dict(gate="closed", training_enabled=False, weights_written=False,
                                          return_conditioning_enabled=False, reinforcement_learning_enabled=False,
                                          temporal_holdout=False, whole_lineage_holdout=False, learned_hostile_abstention=None,
                                          calibration=None, equal_checker_learned_gain=None,
                                          leakage_audit="curation sees outcomes; mask later reviews, terminal data and same-family companions with temporal and whole-family splits"),
                  automatic_promotions=0)
    assert policy["action_steps"] == 29
    assert cards(halo) == cards(old) and len(cards(halo)) == 15
    manifest = dict(schema="Theory279HaloManifest-v1", baseline_commit=BASE,
                    parent_manifest=pin("halo-deltas/theory278/manifest.json"),
                    conditioned_receipt=generated_pin("theory279-conditioned-halo.json", halo),
                    packets=[pin("theory279-blind-halo.json"), pin("theory279-corpus.json"), generated_pin("theory279-policy.json", policy)],
                    parent_obligation_count=15, target_obligation_count=15, delta_obligation_count=0,
                    conditioned_obligation_cards=cards(halo), parent_obligation_digest=digest(cards(old)),
                    target_obligation_digest=digest(cards(halo)), obligation_roundtrip_validated=True,
                    standing_residual_ASTs_unchanged=True, all_cards_open=True,
                    global_hard_obligations_discharged=0, automatic_promotions=0)
    return {"theory279-policy.json": policy, "theory279-conditioned-halo.json": halo,
            "halo-deltas/theory279/manifest.json": manifest}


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
    halo = expected["theory279-conditioned-halo.json"]
    assert all(c["status"] == "open" for c in cards(halo))
    for c in halo["clients"]:
        spec = read(f"benchmark-clients/{c['client_id']}-v31.json")
        assert c["standing_residual_ASTs"] == c["residual_before"] == spec["normalized_residuals"]
        assert c["obligations"] == spec["hard_obligations"]
    return dict(families=5, actions=29, hard_obligations=15, standing_residual_ASTs_identical=True,
                pins_checked=len(pins), native_attempts=5,
                primitive_checker_calls=expected["theory279-policy.json"]["search_measurements"]["primitive_checker_calls"],
                training_enabled=False, automatic_promotions=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check() if args.check else build(), sort_keys=True, indent=2))
