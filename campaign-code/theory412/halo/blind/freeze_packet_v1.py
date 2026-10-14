"""Assemble and seal the advisory blind packet; no authoritative mutations."""
from __future__ import annotations
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASELINE = "07182a66fcb5303cf1746ae851e5e5b76b43e08d"
CLIENTS = ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest())


def output(key):
    return json.loads((OUT / (key+"-stdout-v1.json")).read_text())


def portfolio(key):
    query = output(key)["result"]["reviewed_frontier"]
    return dict(query=query["query"], library_records=query["library_records"],
                eligible_records=query["eligible_records"], limit=4,
                returned_ids=[m["id"] for m in query["matches"]],
                full_returned_contracts=pin(OUT/(key+"-stdout-v1.json")),
                actual_command=pin(OUT/(key+"-command-v1.json")))


def own_client(client, question, hypotheses, falsifiers, residual, reopening):
    spec = read("benchmark-clients/"+client+"-v31.json")
    return dict(client_id=client, spec_version=31, specification=pin(
        "benchmark-clients/"+client+"-v31.json"), specification_declared_digest=spec["digest"],
        status="blind-baseline-hard-gates-retained", question=question,
        hypotheses=hypotheses, guards=spec["type_guards"],
        hostile_controls=spec["hostile_controls"], falsifiers=falsifiers,
        hard_obligation_ids=[x["id"] for x in spec["hard_obligations"]],
        normalized_residuals_before=spec["normalized_residuals"],
        normalized_residuals_after=spec["normalized_residuals"], residual=residual,
        reopening_condition=reopening, provenance=portfolio(client),
        hard_gates_closed=0, automatic_promotions=0)


def main():
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip() == BASELINE
    assert not (OUT / "seal-manifest-v1.json").exists(), "Refuse to rewrite a frozen seal"
    inputs = read(str((OUT / "input-pins-v1.json").relative_to(ROOT)))
    for expected in inputs["pins"]:
        assert pin(expected["path"]) == expected, expected["path"]
    paired = json.loads((OUT / "paired/advisory-v1.json").read_text())
    assert paired["baseline_commit"] == BASELINE
    assert paired["blind_boundary"]["mirror_corpus_read"] is False
    assert paired["blind_boundary"]["prospective_campaign_plans_read"] is False
    receipts = {}
    receipts["classical-hodge"] = own_client(
        "classical-hodge",
        "Can the current coefficient-correct Chow construction commute with filtered comparison on the same target object?",
        ["The fixed24-conic principal-function constructor is an actual separately callable operand for its15 saturated relations; it may support a scoped cycle-passage route.",
         "Existing fixed-catalog Chow equality and locally etale conic families do not themselves identify full134 filtered cochains, global monodromy or arbitrary CH2."],
        ["A nonrelation in the supplied24 coefficients must retain a nonzero residual and return no principal function.",
         "A changed receiver must reject; conjugate coefficient places, rational versus integral markings and independent period sectors cannot be silently identified.",
         "Finite original-a jets alone do not prove all-order inclusion of the original marked family."],
        "Full filtered/cup/cochain comparison on the original object, mixed Eplus labels, global family transport and the broader catalog/composition predicates remain. Fixed24 function production is completed baseline input, not a new benchmark discharge.",
        "An actual same-object filtered comparison square with coefficients/markings retained, or a new exact catalog divisor identity with its marked class and multiplicities.")
    receipts["classical-hodge"]["typed_probe_trigger"] = pin(OUT/"hodge-probe-trigger-v1.json")
    receipts["classical-hodge"]["callable_contract"] = pin(OUT/"hodge-service-contract-stdout-v1.json")
    nonrel = output("hodge-nonrelation")
    hostile = output("hodge-wrong-receiver")
    assert nonrel["status"] == "checked" and nonrel["output"]["status"] == "CHECKED-NONRELATION"
    assert nonrel["output"]["function"] is None and nonrel["output"]["relation"] is False
    assert hostile["status"] == "guard-rejected" and hostile["output"]["status"] == "GUARD_REJECTED"
    receipts["classical-hodge"]["fresh_probe_results"] = [
        dict(input=pin(OUT/"hodge-nonrelation-input-v1.json"), output=pin(OUT/"hodge-nonrelation-stdout-v1.json"),
             status=nonrel["output"]["status"], exact_residual=nonrel["output"]["residual"],
             authority="computationally checked supplied finite nonrelation only"),
        dict(input=pin(OUT/"hodge-wrong-receiver-input-v1.json"), output=pin(OUT/"hodge-wrong-receiver-stdout-v1.json"),
             status=hostile["output"]["status"], reason=hostile["output"]["reason"],
             authority="runtime guard refusal; no mathematical impossibility claim")]
    receipts["categorical-kahler"] = own_client(
        "categorical-kahler",
        "Does receiver-local off-diagonal response supply the original same-carrier geometric arrow and nonlinear moment correspondence?",
        ["The actual conductor-curve crossExt and nonzero torus-flux obstruction constrain tempting replacements, but original fourfold and physical response maps still need identification.",
         "Nonisomorphic same-support sheaves with equal rational Chow character are a useful hostile to reconstruction from character alone."],
        ["Curve crossExt cannot substitute for fourfold graph Ext, Atiyah/HKR or original Cech cochains.",
         "A nonzero flux period blocks a global Hamiltonian interpretation for the specified translation.",
         "Equal dimensions or rational Chow characters do not prove the same object or native nonlinear response."],
        "Original physical normal insertions, six constrained disk responses, continuation/quilts, original Cech-to-physical comparison and the actual fourfold Atiyah/HKR/regularity remain.",
        "An explicit original-carrier Cech/Atiyah comparison or physical disk/quilt map with naturality and the full response matrix, retaining branch, brane and coefficient data.")
    receipts["categorical-kahler"]["deep_attack_trigger"] = "None: returned baseline written rows retain the missing original-receiver maps."
    for client in paired["clients"]:
        receipts[client["client_id"]] = client
    assert set(receipts) == set(CLIENTS)
    outputs = [output(k) for k in ("classical-hodge", "categorical-kahler", "orthogonal-jones-reopening")]
    outputs += [json.loads((OUT/"paired"/(c+"-reviewed-stdout-v1.json")).read_text()) for c in CLIENTS[2:]]
    ids = [m["id"] for d in outputs for m in d["result"]["reviewed_frontier"]["matches"]]
    assert len(ids) == 20
    gates = sum(len(read("benchmark-clients/"+c+"-v31.json")["hard_obligations"]) for c in CLIENTS)
    assert gates == 15
    packet = dict(
        schema="Theory412BlindBenchmarkAdvisoryPacket-v1", baseline_commit=BASELINE,
        frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        role="fresh blind four-client sentinel with paired-client helper and orthogonal reopening question",
        authority="Advisory only. Existing reviewed written/source-dependent results retain their own authority; fresh service evidence is computational or runtime-only. Root alone adjudicates.",
        corpus_consulted=False, new_campaign_expected_conclusions_read=False,
        blindness=dict(corpus_consulted=False, new_campaign_expected_conclusions_read=False,
                       prospective_contracts_read=False, source_suggestions_supplied=False,
                       allowed_context="Pinned predecessor search manual/configuration, current benchmark specifications, previous halo and returned current-search contracts. The predecessor manual includes its public successor pointer; the successor document was not opened."),
        clients=CLIENTS, client_receipts=receipts, hard_gates=15, hard_gates_closed=0,
        automatic_promotions=0, native_admissions=0, atlas_mutated=False,
        input_versions=pin(OUT/"input-pins-v1.json"),
        baseline=pin("theory412-baseline.json"),
        inherited_halo=pin("halo-deltas/theory411/manifest.json"),
        question_freezes=[pin(OUT/"question-freeze-v1.json"), pin(OUT/"paired/query-freeze-v1.json")],
        paired_packet=pin(OUT/"paired/advisory-v1.json"),
        orthogonal_surprise=dict(
            question="Which exact positivity, integral dimension or principal-graph condition could reopen a historical Jones/factorization candidate as an actual finite-index subfactor?",
            desired_result=None, provenance=portfolio("orthogonal-jones-reopening"),
            useful_returned_id="t393-relative-gauge-prefix-conditional-expectation",
            hypothesis="A GNS identification of the actual nine tagged-AF summands could clarify a factor-level target while preserving the conditional expectation.",
            guards=["The AF expectation has Watatani index5I and center C^9 on its declared receiver.",
                    "The relative-gauge graph expectation has no finite quasi-basis on a distinct receiver.",
                    "Neither assertion supplies a scalar Jones-index subfactor or an expectation-preserving identification of the two algebras."],
            falsifier="An alleged expectation-preserving AF-to-graph isomorphism contradicts the retained finite-quasi-basis separator; a factor claim must account for the nine central summands.",
            residual="Actual PF-state GNS/modular identification and a receiver-correct bounded-grade/Toeplitz/correspondence adapter with state/cup/metric guards.",
            reopening_condition="A new actual GNS/factor construction or explicit correspondence satisfying the retained state and expectation tests.",
            status="existing precise obstruction retrieved; no new deep attack or theorem"),
        operational_boundary=dict(
            public_full_source_attempts=2, full_source_rejections=2,
            exact_rejection="changed reviewed source AGENTS.md",
            fallback="The documented --reviewed-only route was used for the same two questions; it does not instantiate Source or execute native constructors.",
            legacy_policy_pins_changed=False, policy_bypass_performed=False,
            native_policy_view_prepared=False,
            historical_native_proofs_replayed=False),
        counts=dict(
            clients=4, hard_gates_retained=15, hard_gates_closed=0,
            distinct_mathematical_questions=5, orthogonal_questions=1,
            public_query_invocations=7, successful_reviewed_queries=5,
            full_source_query_rejections=2, service_contract_discovery_invocations=1,
            separately_callable_service_invocations=2, checked_nonrelation_outputs=1,
            service_guard_refusals=1, public_command_invocations=10,
            returned_row_appearances=len(ids), distinct_returned_record_ids=len(set(ids)),
            reviewed_library_records=2753, new_theorems=0, new_deep_attacks=0,
            native_execution_calls=0, native_checker_calls=0, native_admissions=0,
            automatic_promotions=0),
        count_semantics="Ten public invocations comprise seven query attempts, one service-contract discovery and two bounded callable probes. Five successful top-four portfolios give20 row appearances; rows and repeated consumers are not independent experiments or theorem credit. The two service invocations are one fresh finite nonrelation computation and one hostile receiver refusal, never native composition. No broad hard gate was checked to closure.",
        conclusion="All four clients receive a bounded actual-search sentinel and retain their15 broad hard gates. Existing scoped results are inputs, not new discoveries. Only the Hodge returned callable service triggers two finite guard probes. The orthogonal question preserves an exact receiver separator.",
        reopening_policy="Future actual typed producers, changed guards/dependencies or receiver-local comparison maps can reopen these bounded observations. Top-four lexical retrieval and guarded runtime rejection establish no global no-path or mathematical impossibility.",
        nonclaims=["No source text was consulted, and no literature theorem is newly imported.",
                   "No atlas/grammar authority, benchmark closure or native port is created.",
                   "No existing closed proof was replayed as a trust ritual."])
    (OUT/"advisory-packet-v1.json").write_text(json.dumps(packet, indent=2, sort_keys=True)+"\n")
    artifacts = [pin(p) for p in sorted(OUT.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
    seal = dict(schema="Theory412BlindSealManifest-v1", baseline_commit=BASELINE,
                frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                packet=pin(OUT/"advisory-packet-v1.json"), artifacts=artifacts,
                artifact_count=len(artifacts), input_pins=inputs["pins"],
                corpus_consulted=False, new_campaign_expected_conclusions_read=False,
                automatic_promotions=0, seal_excludes_self=True,
                meaning="Exact SHA256 byte pins. This advisory packet is frozen before conditioned work; later corrections require append-only new artifacts.")
    (OUT/"seal-manifest-v1.json").write_text(json.dumps(seal, indent=2, sort_keys=True)+"\n")
    for artifact in artifacts:
        assert pin(artifact["path"]) == artifact
    print(json.dumps(dict(packet=pin(OUT/"advisory-packet-v1.json"),
                          seal=pin(OUT/"seal-manifest-v1.json"),
                          artifact_count=len(artifacts), counts=packet["counts"]), indent=2))


if __name__ == "__main__":
    main()
