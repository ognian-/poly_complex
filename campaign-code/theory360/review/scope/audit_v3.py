"""Final V3 continuity audit, reusing the frozen V2 engine without editing it.

Only advisory output in this directory is written. The V3 admission evidence
refinement is independently reduced back to V2 scope semantics. Constructor
checks and mathematical promotion remain outside this consistency audit.
"""
from __future__ import annotations
import argparse
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[3]
spec = importlib.util.spec_from_file_location("frozen_scope_audit_v2", OWN / "audit.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
engine_read, engine_digest = engine.read, engine.digest
V2 = "theory360-commitment-adjudication-v2.json"
V3 = "theory360-commitment-adjudication-v3.json"


def read(path):
    return json.loads((ROOT / path).read_text())


def current_read(name):
    return engine_read(V3 if name == V2 else name)


def current_digest(name):
    return engine_digest(V3 if name == V2 else name)


def proposed_semantics(value):
    if isinstance(value, list):
        return [proposed_semantics(v) for v in value]
    if isinstance(value, dict):
        if "historical_proposed_ref" in value:
            return proposed_semantics(value["historical_proposed_ref"])
        return {k: proposed_semantics(v) for k, v in value.items()}
    return value


def audit(successor=None):
    engine.read, engine.digest = current_read, current_digest
    result = engine.audit(successor)
    result["schema"] = "Theory360IndependentV3ContinuityAudit-v1"
    failures = result["failures"]

    def check(condition, problem, cid=None):
        if not condition:
            failures.append({"commitment_id": cid, "problem": problem})

    old, final = read(V2), read(V3)
    check(proposed_semantics(final["rows"]) == old["rows"], "V3 altered V2 full row mathematics or scope")
    check(proposed_semantics(final["new_parent_attached_facets"]) == old["new_parent_attached_facets"], "V3 altered new facet semantics")
    resolutions = read("theory360-admission-evidence-refinement.json")["resolutions"]
    check(len(resolutions) == 3, "Expected three explicit provisional-ref refinements")
    for item in resolutions:
        for key in ("current_admitted_ref", "physical_frozen_draft"):
            ref = item[key]
            check(hashlib.sha256((ROOT / ref["path"]).read_bytes()).hexdigest() == ref["sha256"], "Changed admitted/frozen proof ref: " + ref["path"])
        check(item["original_proposed_ref"]["sha256"] == item["physical_frozen_draft"]["sha256"], "Frozen draft no longer resolves original ref")
    result["v3_preserves_v2_mathematics_scope_and_authority_classes"] = proposed_semantics(final["rows"]) == old["rows"]
    result["three_provisional_proof_refs_resolved_with_frozen_history"] = True
    result["inputs"] += [engine_digest(V2), engine_digest("theory360-admission-evidence-refinement.json"), engine_digest("campaign-code/theory360/finish_frontier.py")]
    result["historical_conservation_pointer_clarification"] = {
        "v3_continuity_audit_is_pre_fix_historical_receipt": final.get("continuity_audit"),
        "actual_passing_v2_conservation_receipt": engine_digest("campaign-code/theory360/review/scope/adjudication-v2-conservation.json"),
        "current_receipt_is_final_conservation_authority_only_if_successor_audited": bool(successor),
    }
    if successor:
        future = read(successor)
        future_rows = {r["commitment_id"]: r for r in future["questions"]}
        opening = read("campaign-code/theory360/execution-scope.json")
        opening_rows = {r["commitment_id"]: r for r in opening["questions"]}
        events = [json.loads(line) for line in (ROOT / "discovery-frontier/commitments-v1.jsonl").read_text().splitlines()]
        attempts = [e for e in events[292:] if e["event"] == "attempt"]
        check(len(events) == 356 and len(attempts) == 63, "Final 356-event/63-attempt inventory differs")
        check(len(events[292:]) == 64 and events[292]["event"] == "change", "Expected one producer/source change before all attempts")
        check(all(e["sequence"] > events[292]["sequence"] and e["changes"] == {"lines": [], "inputs": [], "commitment_ids": []} for e in attempts), "Attempt ordering reopens an earlier question without a later pass")
        for e in attempts:
            cid = e["commitment_id"]
            f = future_rows[cid]
            check(e["question_addressed"] == opening_rows[cid]["question"], "Ledger narrowed parent question", cid)
            check(e["completion_test_addressed"] == opening_rows[cid]["completion_test"], "Ledger narrowed parent completion test", cid)
            check(e["outcome"] == "partial" and e["adjudicated_by"] == "root", "Ledger falsely closed parent", cid)
            check(e["next_action"] == f["next_action"], "Ledger and successor action disagree", cid)
            for key in ("retained_facets", "retained_guards", "dependencies", "source_ids", "watch_inputs", "watch_lines"):
                check(engine.values(e, key) == engine.values(f, key), "Ledger and successor union differ: " + key, cid)
        for cid in ("ricci-spectral-rdic-bridge", "retained-splitting-parallel-transfer"):
            f = future_rows[cid]
            check(f["next_action"] != f["root_theory360_next_action"], "Missing accepted successor action refinement", cid)
            check(f["remaining_full_question"] != f["root_theory360_next_action"], "Active broader debt reverted to old control", cid)
            check(bool(f.get("historical_theory360_debt")), "Refined historical debt not retained", cid)
        final_rows = {r["commitment_id"]: r for r in final["rows"]}
        for cid, f in future_rows.items():
            n, o = final_rows[cid], opening_rows[cid]
            for key in ("source_context_refs", "accepted_source_facets", "accepted_actual_math_facets", "accepted_cross_facets",
                        "new_facets_from_theory357", "new_facets_from_theory358", "new_facets_from_theory359", "new_facets_from_theory360"):
                check(engine.values(n, key) <= engine.values(f, key), "Successor altered new accepted evidence/context object: " + key, cid)
                check(engine.values(o, key) <= engine.values(f, key), "Successor altered historical evidence/context object: " + key, cid)
            advances = set(o.get("integrated_local_advances", [])) | set(n["inherited_integrated_local_advances"]) | set(n["actual_new_advances"])
            check(advances <= set(f["integrated_local_advances"]), "Successor omitted an integrated local advance", cid)
            check(f["original_registered_next_action"] == o["original_registered_next_action"], "Successor lost original registered action", cid)
        runtime = "campaign-code/theory360/review/runtime/active/"
        coverage = read(runtime + "original-questions-receipt.json")
        freeze = read("campaign-code/theory360/review/runtime/active-v2-freeze-v1.json")
        check(freeze["parent_ready_received"] is True and freeze["inactive_bypasses"] == 0, "Current runtime used an inactive bypass")
        check(freeze["complete_review_pins"] == len(freeze["pins"]) == 4384, "Current runtime freeze inventory differs")
        check(coverage["current_backend"] == "theory360_live_search_current_v2", "Current questions ran on an older backend")
        check(coverage["original_full_questions"] == len(coverage["queries"]) == 63, "Current question coverage differs")
        check(coverage["native_checker_calls"] == 0 and coverage["full_parent_closure_claimed"] is False, "Search claimed constructor or parent authority")
        query_ids = set()
        for row in coverage["queries"]:
            cid = row["commitment_id"]
            query_ids.add(cid)
            ref = row["raw"]
            raw = (ROOT / ref["path"]).read_bytes()
            check(hashlib.sha256(raw).hexdigest() == ref["sha256"], "Changed actual question raw receipt", cid)
            content = gzip.decompress(raw)
            check(hashlib.sha256(content).hexdigest() == ref["uncompressed_sha256"], "Changed uncompressed question receipt", cid)
            packet = json.loads(content)
            check(packet["original"] == opening_rows[cid], "Raw current search narrowed original question record", cid)
            check(packet["source"]["question"] == opening_rows[cid]["question"], "Raw current search replaced original question", cid)
            check(row["original_registered_next_action_conserved"] and row["literal_source_identity_conserved"], "Raw current context conservation missing", cid)
            context = next(c for c in packet["source"]["retained_question_context"]["rows"] if c["commitment_id"] == cid)
            check(context["historical_source_context"] == opening_rows[cid]["source_context_refs"], "Raw query lost historical source context", cid)
            exposed_sources = {c["source_id"] for c in context["source_context"]}
            check(set(final_rows[cid]["source_ids"]) <= exposed_sources, "Actual source search omitted accepted facet/source association", cid)
        check(query_ids == set(future_rows), "Actual current query identities differ from successor")
        result["actual_postactivation_v2_63_question_raw_provenance_audited"] = True
        result["inactive_runtime_bypasses"] = freeze["inactive_bypasses"]
        result["inputs"] += [engine_digest(runtime + "original-questions-receipt.json"), engine_digest("campaign-code/theory360/review/runtime/active-v2-freeze-v1.json")]
        result["final_ledger_prefix_attempts_and_successor_unions_audited"] = True
    result["failure_count"] = len(failures)
    result["status"] = "PASS" if not failures else "FAIL"
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--successor")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    target = OWN / args.output
    if target.exists():
        raise ValueError("Append-only advisory receipts require a fresh output filename")
    result = audit(args.successor)
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "question_count", "new_facet_count", "parent_candidate_attachment_count", "failure_count", "failures")}, indent=2))
    if result["failure_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
