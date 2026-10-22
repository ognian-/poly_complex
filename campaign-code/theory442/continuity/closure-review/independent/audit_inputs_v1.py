"""Independent read-only structural input audit; writes only its own review.

No imports from the campaign staging, installing, or canonical coverage code.
This is not a mathematical proof or root installation authorization.
"""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE = Path("campaign-code/theory442")
HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": str(path), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def pins(value):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            yield value
        for child in value.values():
            yield from pins(child)
    elif isinstance(value, list):
        for child in value:
            yield from pins(child)


def run():
    paths = [BASE / name for name in [
        "root/feedback-disposition-v2.json", "root/facet-handoff-v2.json",
        "continuity/feedback-successor-handoff-v2.json",
        "continuity/execution-scope-v2.json",
        "continuity/feedback-question-supplement-v1.json",
        "root/mathematical-adjudication-v1.json",
        "review/independent-review-v1.json",
    ]]
    documents = [read(path) for path in paths]
    feedback, facets, handoff, scope, registered, admission, review = documents
    checked_pins = []
    for document in documents:
        for expected in pins(document):
            actual = pin(expected["path"])
            assert all(actual[k] == expected[k] for k in ["sha256", "bytes"] if k in expected), expected
            checked_pins.append(expected)
    fields = ["question_id", "commitment_id", "facet", "question", "completion_test", "disposition"]
    assert len(feedback["questions"]) == len(registered["questions"]) == 35
    assert all(all(a[k] == b[k] for k in fields)
               for a, b in zip(feedback["questions"], registered["questions"]))
    counts = dict(collections.Counter(q["status"] for q in feedback["questions"]))
    assert counts == {"addressed": 27, "pending": 7, "partial": 1}
    assert handoff["questions"] == [q for q in feedback["questions"] if q["status"] != "addressed"]
    assert len(handoff["questions"]) == 8
    assert next(q for q in handoff["questions"] if q["question_id"] == "t442-feedback-k10")["status"] == "pending"
    facet_rows = [row for rows in facets["facets"].values() for row in rows]
    assert len(facet_rows) == 19
    assert all(not row["parent_closed"] and not row["facet_closed"] for row in facet_rows)
    inherited = read(facets["inherited_facet_handoff"]["path"])["facets"]
    assert {p: {r["facet"] for r in rows} for p, rows in facets["facets"].items()} == {
        p: {r["facet"] for r in rows} for p, rows in inherited.items()}
    assert all(row["guard"] == next(r for r in inherited[parent] if r["facet"] == row["facet"])["guard"]
               for parent, rows in facets["facets"].items() for row in rows)
    active, deferred = set(scope["active_commitment_ids"]), set(scope["deferred_commitment_ids"])
    assert len(active) == 3 and len(deferred) == 275 and not active & deferred
    assert set(scope["inherited_deferred_watch_changes"]) == deferred
    conservation = read(scope["conservation_scope"]["path"])
    assert set(conservation["carried_commitment_ids"]) == active | deferred
    assert set(conservation["must_attempt_commitment_ids"]) == active | deferred
    manifest = read(scope["opening_prefix"]["manifest"]["path"])
    events, original, statuses = [], {}, {}
    digest, total_bytes = hashlib.sha256(), 0
    for segment in manifest["segments"]:
        data = (ROOT / segment["path"]).read_bytes()
        assert len(data) == segment["bytes"] and hashlib.sha256(data).hexdigest() == segment["sha256"]
        rows = [json.loads(line) for line in data.splitlines()]
        assert len(rows) == segment["events"]
        assert rows[0]["sequence"] == segment["first_sequence"]
        assert rows[-1]["sequence"] == segment["last_sequence"]
        events.extend(rows)
        digest.update(data)
        total_bytes += len(data)
    assert [e["sequence"] for e in events] == list(range(1, 6079))
    assert digest.hexdigest() == scope["opening_prefix"]["sha256"]
    assert total_bytes == scope["opening_prefix"]["bytes"]
    for event in events:
        if event["event"] == "register":
            assert event["commitment_id"] not in original
            original[event["commitment_id"]] = event
            statuses[event["commitment_id"]] = event["status"]
        elif event["event"] == "attempt":
            statuses[event["commitment_id"]] = event["outcome"]
        else:
            assert event["event"] == "change"
    parent_counts = dict(collections.Counter(statuses.values()))
    assert len(original) == 492 and parent_counts == {"partial": 278, "closed": 214}
    assert {cid for cid, status in statuses.items() if status != "closed"} == active | deferred
    assert admission["full_parents_closed"] == admission["new_native_ports"] == 0
    assert admission["novelty_certified"] is False and admission["external_peer_review"] is False
    assert all(type(d["automatic_promotions"]) is int and d["automatic_promotions"] == 0 for d in documents)
    assert review["status"] == "PASS-WITH-STATED-BOUNDARIES"
    result = {
        "schema": "Theory442IndependentClosureInputReview-v1",
        "status": "PASS-INPUTS-ONLY", "automatic_promotions": 0,
        "scope": "Independent structural reconstruction; not mathematical proof or root authorization.",
        "input_pins": [pin(p) for p in paths],
        "nested_pins_checked": len(checked_pins),
        "baseline_events": len(events), "baseline_bytes": total_bytes,
        "baseline_sha256": digest.hexdigest(), "parent_counts": parent_counts,
        "parents": len(original), "active": len(active), "deferred": len(deferred),
        "all_deferred_watches_preserved": True, "facet_count": len(facet_rows),
        "exact_feedback_predicates_preserved": True, "feedback_counts": counts,
        "unfinished_feedback_exact_handoff": 8, "general_tate_extension_pending": True,
        "source_known_formula_not_claimed_novel": True,
        "independent_package_review_status": review["status"],
        "limits": ["Staged closure not reviewed by this input receipt.",
                   "Final configured runtime binding not reviewed by this input receipt.",
                   "No canonical files installed or mutated; no independent mathematical proof, external peer review, novelty certification or root authorization."]}
    (HERE / "input-review-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "parents": len(original), "feedback_counts": counts,
                      "nested_pins_checked": len(checked_pins)}, sort_keys=True))
    return result


if __name__ == "__main__":
    run()
