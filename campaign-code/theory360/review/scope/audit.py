"""Independent read-only continuity audit; writes advisory receipts in this directory.

No mathematical promotion, ledger mutation, atlas mutation, constructor replay,
or interpretation of query rank as mathematical authority occurs here.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def digest(name):
    p = ROOT / name
    raw = p.read_bytes()
    return {"path": name, "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def values(row, key):
    return {canon(v) for v in row.get(key, [])}


def audit(successor=None):
    opening = read("planning/after-theory359/scope-v1.json")
    execution = read("campaign-code/theory360/execution-scope.json")
    candidates = read("theory360-discovery-candidates.json")["facets"]
    adjudication = read("theory360-commitment-adjudication-v2.json")
    corpus = read("campaign-code/theory360/corpus/advisory-by-question.json")
    pins = read("campaign-code/theory360/corpus/selected-source-pins.json")["sources"]
    contexts = read("theory360-source-context-manifest-v2.json")
    old = {r["commitment_id"]: r for r in opening["questions"]}
    new = {r["commitment_id"]: r for r in adjudication["rows"]}
    source_rows = {r["commitment_id"]: r for r in corpus["rows"]}
    failures = []
    rows = []

    def check(condition, message, cid=None):
        if not condition:
            failures.append({"commitment_id": cid, "problem": message})

    check(opening["questions"] == execution["questions"], "Opening and execution questions differ")
    check(len(old) == 63 and set(old) == set(new) == set(source_rows), "Question inventory mismatch")
    check(len(candidates) == 17, "New candidate facet count differs from frozen 17")
    check(adjudication["full_parent_closures"] == 0, "A broad parent was closed by a scoped result")
    old_sources = {s["source_id"]: s for r in old.values() for s in r["source_context_refs"]}
    historical = {s["source_id"]: s for s in contexts["historical_sources"]}
    check(old_sources == historical, "Historical source objects changed or omitted")
    physical_count = len({str((ROOT / s["physical_source"]["path"]).resolve())
                          for s in contexts["sources"]})
    check(contexts["source_identity_union"] == 81, "Source identity union differs")
    check(contexts["physical_path_union"] == physical_count == 62, "Physical source path union differs")

    for cid, o in old.items():
        n = new[cid]
        c = source_rows[cid]
        for key in ("question", "completion_test", "original_registered_next_action"):
            check(n.get(key) == o[key], "Changed original " + key, cid)
        check(n["opening_record"] == o, "Opening full record changed", cid)
        check(n["historical_source_context_refs"] == o["source_context_refs"], "Historical source refs changed", cid)
        for key in ("retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines", "source_ids"):
            check(values(o, key) <= values(n, key), "Dropped original " + key, cid)
        for key in ("accepted_actual_math_facets", "accepted_source_facets"):
            check(values(o, key) <= values(n, key), "Changed inherited accepted facet object", cid)
        attached = [f for f in candidates if cid in f["parents"]]
        expected_facets = {f["facet_id"] for f in attached}
        present_facets = {f["facet_id"] for key in ("accepted_actual_math_facets", "accepted_source_facets", "accepted_cross_facets") for f in n[key]}
        check(expected_facets <= present_facets, "Missing new candidate attachment", cid)
        expected_sources = set(o["source_ids"]) | set(c["fresh_source_ids"])
        expected_sources |= {sid for f in attached for sid in f.get("source_ids", [])}
        expected_sources |= {p["source_id"] for p in pins if cid in p["parent_associations"]}
        check(expected_sources <= set(n["source_ids"]), "Missing fresh/facet source association", cid)
        expected_watches = {w for f in attached for w in f.get("watch_inputs", [])}
        check(expected_watches <= set(n["watch_inputs"]), "Missing changed-input watch", cid)
        check(n["outcome"] == "partial" and not n["full_parent_closed"], "Broader parent closed", cid)
        check(c["full_original_question_record"] == o, "Corpus narrowed original question", cid)
        check(len(c["actual_query_receipts"]) == 2, "Missing original/context query pair", cid)
        check(bool(c["fresh_source_finding"] and c["receiver_match_mismatch"]), "No fresh source guard investigation", cid)
        rows.append({"commitment_id": cid, "new_facet_ids": sorted(expected_facets),
                     "required_source_ids": sorted(expected_sources),
                     "original_fields_and_accepted_history_conserved": True,
                     "new_watches_conserved": True, "whole_parent_pending": True})

    ledger = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
    pin = opening["opening_prefix"]
    prefix = ledger[:pin["bytes"]]
    check(hashlib.sha256(prefix).hexdigest() == pin["sha256"], "Opening ledger prefix rewritten")
    check(len(prefix.splitlines()) == 292, "Opening prefix event count differs")
    events = [json.loads(line) for line in ledger.splitlines() if line.strip()]
    recent = events[292:]
    recent_attempts = [e for e in recent if e["event"] == "attempt" and e["scope_id"] == execution["scope_id"]]
    result = {"schema": "Theory360IndependentContinuityAudit-v1", "automatic_promotions": 0,
              "question_count": len(old), "new_facet_count": len(candidates),
              "parent_candidate_attachment_count": sum(len(f["parents"]) for f in candidates),
              "source_identity_count": contexts["source_identity_union"], "physical_source_paths": physical_count,
              "opening_292_event_prefix_preserved": hashlib.sha256(prefix).hexdigest() == pin["sha256"],
              "new_ledger_event_count": len(recent), "new_attempt_count": len(recent_attempts),
              "full_successor_audited": False, "rows": rows}
    input_paths = ["planning/after-theory359/scope-v1.json", "campaign-code/theory360/execution-scope.json",
                   "theory360-discovery-candidates.json", "theory360-commitment-adjudication-v2.json",
                   "theory360-source-context-manifest-v2.json", "campaign-code/theory360/corpus/advisory-by-question.json",
                   "campaign-code/theory360/corpus/selected-source-pins.json"]
    if successor:
        future = read(successor)
        future_rows = {r["commitment_id"]: r for r in future["questions"]}
        check(set(future_rows) == set(old), "Successor question inventory mismatch")
        check(set(future["carried_commitment_ids"]) == set(old), "Successor omits pending question")
        check(set(future["must_attempt_commitment_ids"]) == set(old), "Successor omits substantive-pass obligation")
        batch_ids = [cid for b in future["execution_batches"] for cid in b["commitment_ids"]]
        check(set(batch_ids) == set(old), "Successor execution batches omit a question")
        check(future["opening_event_count"] == len(events), "Successor misses latest ledger discoveries")
        for cid, n in new.items():
            f = future_rows[cid]
            for key in ("question", "completion_test", "original_registered_next_action"):
                check(f.get(key) == n[key], "Successor changed original " + key, cid)
            for key in ("retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines", "source_ids"):
                check(values(n, key) <= values(f, key), "Successor dropped " + key, cid)
            expected = {x["facet_id"] for key in ("accepted_actual_math_facets", "accepted_source_facets", "accepted_cross_facets") for x in n[key]}
            present = {x["facet_id"] for key in ("accepted_actual_math_facets", "accepted_source_facets", "accepted_actual_math_facets", "accepted_cross_facets") for x in f.get(key, [])}
            check(expected <= present, "Successor dropped accepted candidate/history facet", cid)
            check(bool(f.get("next_action") and f.get("remaining_full_question")), "Successor lacks action/debt", cid)
            check(f.get("status") != "closed", "Successor falsely closes a parent", cid)
        check({e["commitment_id"] for e in recent_attempts} == set(old), "No new attempt on every question")
        result["full_successor_audited"] = True
        result["successor"] = digest(successor)
        input_paths.append(successor)
    result["inputs"] = [digest(p) for p in input_paths]
    result["failure_count"] = len(failures)
    result["failures"] = failures
    result["status"] = "PASS" if not failures else "FAIL"
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--successor")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = OWN / args.output
    if output.exists():
        raise ValueError("Advisory receipts are append-only; choose a new output filename")
    result = audit(args.successor)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "question_count", "new_facet_count", "parent_candidate_attachment_count", "failure_count", "failures")}, indent=2))
    if result["failure_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
