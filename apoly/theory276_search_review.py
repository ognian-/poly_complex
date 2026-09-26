"""Read-only independent audit of frozen T276 cards and events.

The relevance labels are manual judgments recorded in theory276-search-review.md;
this program checks provenance/accounting, not their mathematical truth.
It neither searches the atlas nor writes/repairs a frozen artifact.
"""

from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_text())


# These are explicitly human-authored source classifications, not token labels.
LABELS = {
    "nc-query-n-trace-fold-kernel": ("open-warning", "finite-trace/fold witness kernel; no Chow Gysin producer"),
    "t151-result-14": ("wrong-receiver", "same-matching Fermat-plane intersection kernel"),
    "T275-RESIDUAL-recurrence": ("relevant-known-open", "native denominator-classification residual, not a construction"),
    "t225-theory": ("lexical-false-contact", "campaign recurrence is recurrent benchmark sentinel, not arithmetic recurrence"),
    "T151-RESULT-PrimeLocalPlanePrimitivity": ("wrong-receiver", "prime-local plane-lattice saturation, not solid scalar inversion"),
    "T147-FORMAL-57": ("wrong-receiver-formal-shadow", "Strassen finite addition identity 7*18+18*4=198"),
    "T195-ROUTE-SEARCH-04": ("guarded-partial-source-route", "3-root/Frobenius/A_inf tower on another receiver, missing recurrence comparison"),
    "RCNL-0022": ("coefficient-warning", "Smith torsion versus free logarithmic cotangent directions"),
    "t161-h-prospective-6": ("explicit-open-no-comparison", "topology/density/receiver mismatches; shared indexing grammar only"),
    "RCDR-11": ("wrong-receiver-obstruction", "state-dependent BGP fork shift, not dependent torus characters"),
    "T213-ADAPTER-SPECTRAL-ZETA-MELLIN-POLES": ("relevant-existing-partial-mechanism", "finite reduced-heat Mellin/Gamma identity; no new Haar law/asymptotic"),
    "T118-OPEN-UNRESTRICTED-MULTIBRANCH-INCIDENCE": ("open-frontier", "general branch arrangement not supplied by coordinate-cube result"),
    "t125-h-bridge-external-compact-producer": ("wrong-receiver-source-theorem", "cyclic-cover higher-Chow regulator, not finite-cover determinant regulator"),
    "t131-work-3992": ("wrong-receiver", "Galois-rational plane-cycle coverage kernel, not zero-mode law"),
    "T138-OPEN-01": ("open-interface", "global signed-boundary frontier, no actual Chow involution"),
    "RKCN-A2-surgery": ("wrong-receiver-guarded-model", "coefficient-enhanced stable A2 narrow model, not Chow support extension"),
    "t172-work-10471": ("wrong-receiver-receipt", "Toeplitz rank-one defect to Fredholm index"),
    "T172-ROUTE-WORK-10471": ("same-family-receipt-alias", "same Work10471 Toeplitz source, not independent evidence"),
    "t273-corpus": ("relevant-known-calibration", "projective diagonal detector with missing reconstruction maps retained"),
    "T220-CE7": ("relevant-existing-hostile", "observer vanishing does not imply native realization; not an action adapter"),
}

SOURCE_PATHS = (
    "evidence/Natural-correspondence-prospective-query-suite-v1.json",
    "evidence/Theory151-full-plane-kernel-v1.json",
    "theory275-solid.md", "theory147-formal-panel.json",
    "env-lean/EnvLean/Theory147Core.lean",
    "evidence/Theory195-exact-route-enumeration-v1.json", "theory195-search-routes.json",
    "evidence/Logarithmic-cotangent-carrier-v1.json",
    "theory161-prospective-reflection-panel.json",
    "endpoint-bgp-dynamic-boundary.md", "evidence/endpoint-bgp-dynamic-boundary-v1.json",
    "theory213-spectral.json", "theory217-discovery.json",
    "theory125-cycle-producer-theorem.md", "theory125-cyclic-cover-higher-Chow-producer.md",
    "theory131-Galois-rational-relation-kernel.md", "kahler-A2-coefficient-surgery.md",
    "theory172-Toeplitz-extension-boundary.md",
    "evidence/Theory172-Toeplitz-extension-boundary-v1.json",
    "theory273-corpus-review.md", "theory220-checkers.json",
)


def run():
    queue = read("theory276-search-source-cards.json")
    assert len(queue["cards"]) == 21
    pointers = {o["id"]: o["pointer"] for card in queue["cards"]
                for item in card["selected"] for o in item["origins"]}
    assert set(pointers) == set(LABELS)
    root = sha("atlas-deltas/theory275/atlas/manifest.json")
    classifications = []
    for rid, pointer in pointers.items():
        raw = (ROOT / pointer["source"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == pointer["source_digest"]
        assert pointer["root_digest"] == root
        obj = json.loads(raw[pointer["offset"]:pointer["offset"] + pointer["length"]])
        payload = obj["payload"] if pointer["wrapper"] == "jsonl" else obj
        assert payload["id"] == rid and digest(payload) == pointer["payload_digest"]
        label, reason = LABELS[rid]
        classifications.append({"id": rid, "manual_source_classification": label,
                                "reason": reason, "pointer": pointer,
                                "new_native_construction_admitted": False})
    first = read("theory276-search-attempt-001.json")
    assert first["status"] == "failed-retained" and first["outcomes"] == []
    assert (ROOT / "theory276-search-attempt-001.jsonl").read_bytes() == b""
    assert "_token_score" in first["error"]
    assert ((ROOT / "search-freezes/theory276-preflight-001/theory276-search-design.json").read_bytes()
            == (ROOT / "search-freezes/theory276-preflight-002/theory276-search-design.json").read_bytes())
    attempt = read("theory276-search-attempt-002.json")
    events_path = "theory276-search-attempt-002.jsonl"
    assert attempt["status"] == "completed" and sha(events_path) == attempt["events_sha256"]
    assert sha(events_path) == queue["event_sha256"]
    events = [json.loads(line) for line in (ROOT / events_path).read_text().splitlines()]
    assert len(events) == 21
    for event in events:
        assert digest({k: v for k, v in event.items() if k != "event_sha256"}) == event["event_sha256"]
        assert event["automatic_promotions"] == event["native_checker_calls"] == 0
        assert event["adapters"] == event["overlay"] == []
        assert event["manual_source_card_budget"] == 1
        assert len(event["result"]["portfolio"]) <= 4
        assert event["manual_selection"] == event["result"]["portfolio"][:1]
    by_question = {}
    for event in events:
        by_question.setdefault(event["question"]["id"], {})[event["arm"]] = event
    outcomes = []
    for question, arms in by_question.items():
        assert len({digest(e["request"]) for e in arms.values()}) == 1
        selected = arms["mixed-arity"]["result"]["portfolio"]
        new_ids = {rid for row in selected for rid in row["ids"]}
        old = arms["t275-matched"]["result"]
        old_ids = {rid for name in ("strict", "adapter_relaxed", "multi_input")
                   for row in old[name] for rid in row["ids"]}
        assert not new_ids - old_ids
        counter = Counter(tuple(row["ids"]) for row in selected if row["arity"] == 1)
        outcomes.append({"question": question, "mixed_new_vs_matched_all_sections": [],
                         "duplicated_unary_occurrences": [list(k) for k, v in counter.items() if v > 1]})
    finite = by_question["cover-regulator-zero-modes"]["mixed-arity"]["result"]["portfolio"]
    assert finite[0]["ids"] == finite[3]["ids"] == ["t125-h-bridge-external-compact-producer"]
    assert finite[0].get("ordered_roles") != finite[3].get("ordered_roles")
    pins = SOURCE_PATHS + (
        "theory276-search-review.md", "apoly/theory276_search_review.py",
        "theory276-search.md", "theory276-search-design.json", "theory276-search-design.md",
        "theory276-search-freeze-001.json", "theory276-search-freeze-002.json",
        "theory276-search-attempt-001.json", "theory276-search-attempt-001.jsonl",
        "theory276-search-attempt-002.json", events_path, "theory276-search-audit.json",
        "theory276-search-source-cards.json", "apoly/theory276_search.py",
        "apoly/test_theory276_search.py", "theory276-search-tests.json",
        "theory276-search-adjudication.md",
    )
    return {
        "schema": "Theory276SearchIndependentReview-v1",
        "baseline_commit": "b093fb46ba89cd06bb84a5631753ab3dd94b5049",
        "authority": "manual receiver-local source classification plus independent exact provenance/accounting checks",
        "automatic_promotions": 0,
        "verdict": "accept bounded experiment and aggregate-cost gate; no new source-supported native construction or default-policy gain",
        "reserved_cards_reviewed": 21, "unique_pointed_records_verified": len(pointers),
        "event_hashes_verified": 21, "same_request_triples_verified": 7,
        "fresh_fixture_tests_passed": 9, "expensive_search_rerun": False,
        "source_mirror_read": False, "source_mirror_modified": False,
        "source_classifications": classifications,
        "repeated_families": ["Work10471 and T172-ROUTE-WORK-10471 are one Toeplitz source", "repeated cards across arms do not create independent families"],
        "outcomes": outcomes,
        "loss_audit": {"outside_reserved_queue": "T217-CANDIDATE-05", "classification": "lost certified warning against zero-atom/full-spectrum identification; not a positive constructor", "substituted_for_reserved_card": False},
        "retained_failures": ["attempt001 static dispatch before any result", "attempt002 duplicate unary slot4 displaces t131 unary presentation but not its ingredient ID", "positive-field negation survives lexical gate", "role-complete is not source entailment or native binding"],
        "main_source_corrections_sent": ["T220-CE7 is a native-realization hostile, not a group-action record", "T217-CANDIDATE-05 is a separator, not a lost positive construction"],
        "native_checker_calls": 0, "new_mathematical_constructions_admitted": 0,
        "default_policy_promotion_recommended": False,
        "global_precision_or_recall_claimed": False,
        "pins": {path: sha(path) for path in pins},
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
