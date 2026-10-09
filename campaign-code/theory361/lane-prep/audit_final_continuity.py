#!/usr/bin/env python3
"""Root-invoked read-only final continuity advice; no proof replay or mutation."""
import argparse
import json
import subprocess

from run_active_lanes import ROOT, Writer, canonical, digest, pin, read, require


CONSERVE = ["retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines", "source_ids",
            "source_context_refs", "accepted_source_facets", "accepted_actual_math_facets", "accepted_cross_facets",
            "new_facets_from_theory357", "new_facets_from_theory358", "new_facets_from_theory359",
            "new_facets_from_theory360", "new_facets_from_theory361", "local_evidence", "integrated_local_advances"]


def subset(left, right):
    return {canonical(row) for row in left} <= {canonical(row) for row in right}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--opening", default="campaign-code/theory361/execution-scope.json")
    parser.add_argument("--executed", required=True)
    parser.add_argument("--successor", required=True)
    parser.add_argument("--adjudication", required=True)
    parser.add_argument("--config", default="theory361-search-current.json")
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    out = Writer(args.run_id)
    opening, executed, successor, adjudication = (read(path) for path in [args.opening, args.executed, args.successor, args.adjudication])
    original = {row["commitment_id"]: row for row in opening["questions"]}
    future = {row["commitment_id"]: row for row in successor["questions"]}
    current = {row["commitment_id"]: row for row in adjudication["rows"]}
    require(len(original) == 63 and set(current) == set(original), "complete original63 root records required")
    require(executed["questions"] == opening["questions"] and executed["opening_prefix"] == opening["opening_prefix"], "executed descriptor rewrote the prospective scope")
    require(executed["execution_status"] == "executed" and successor["execution_status"] == "prospective", "executed and successor statuses are not distinct")
    require(set(future) == set(successor["carried_commitment_ids"]) == set(successor["must_attempt_commitment_ids"]), "successor commitment lists differ")
    batch_ids = [cid for batch in successor["execution_batches"] for cid in batch["commitment_ids"]]
    require(set(batch_ids) == set(future) and len(batch_ids) == len(future), "successor batches omit or duplicate questions")
    failures = []
    for identity, old in original.items():
        active = current[identity]
        if active.get("opening_record") != old:
            failures.append(dict(commitment_id=identity, field="opening_record"))
        if active.get("full_parent_closed") is False:
            if identity not in future:
                failures.append(dict(commitment_id=identity, field="unfinished parent absent from successor")); continue
            new = future[identity]
            for key in ("question", "completion_test", "original_registered_next_action", "original_registration_sequence", "lines"):
                if old.get(key) != new.get(key):
                    failures.append(dict(commitment_id=identity, field=key))
            for key in CONSERVE:
                if not subset(old.get(key, []), new.get(key, [])) or not subset(active.get(key, []), new.get(key, [])):
                    failures.append(dict(commitment_id=identity, field=key))
            if new.get("historical_source_context_refs") != old.get("source_context_refs"):
                failures.append(dict(commitment_id=identity, field="historical_source_context_refs"))
    facets = adjudication["new_parent_attached_facets"]
    for facet in facets:
        for identity in facet["parents"]:
            if identity not in future:
                continue  # A root-completed parent has a different closure audit.
            row = future[identity]
            attached = {item.get("facet_id") for key in ["accepted_source_facets", "accepted_actual_math_facets", "accepted_cross_facets", "new_facets_from_theory361"]
                        for item in row.get(key, []) if type(item) is dict}
            if facet["facet_id"] not in attached or not set(facet.get("watch_inputs", [])) <= set(row["watch_inputs"]):
                failures.append(dict(commitment_id=identity, facet_id=facet["facet_id"], field="new facet or watched producer omitted"))
    ledger = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
    prefix = ledger[:opening["opening_prefix"]["bytes"]]
    import hashlib
    require(hashlib.sha256(prefix).hexdigest() == opening["opening_prefix"]["sha256"], "opening ledger bytes changed")
    events = [json.loads(line) for line in ledger.splitlines()]
    require([row["sequence"] for row in events] == list(range(1, len(events)+1)), "ledger sequence discontinuity")
    config = read(args.config)
    require((ROOT / "search-current.json").read_bytes() == (ROOT / args.config).read_bytes(), "final actual configuration differs")
    out.write("conservation.json", dict(schema="Theory361AdvisoryFinalConservation-v1", status="PASS" if not failures else "FAIL",
        failures=failures, original_questions=63, successor_questions=len(future), new_facets=len(facets),
        new_facet_parent_incidences=sum(len(row["parents"]) for row in facets), ledger_events=len(events),
        all_original_opening_bytes_preserved=True, native_constructor_replays=0, automatic_promotions=0,
        inputs=[pin(path) for path in [args.opening, args.executed, args.successor, args.adjudication, args.config]]))
    require(not failures, "conservation failures preserved in this run")
    commands = [["python3", "apoly/research_commitments.py", "validate", "--scope", args.successor],
                ["python3", "apoly/research_commitments.py", "closure", "--scope", args.executed]]
    changed = sorted({line for row in opening["questions"] for line in row["lines"]})
    for line in changed:
        commands[1] += ["--changed-line", line]
    for index, argv in enumerate(commands):
        completed = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True)
        try:
            result = json.loads(completed.stdout)
        except json.JSONDecodeError:
            result = None
        out.write("coverage.json" if index == 0 else "closure.json", dict(argv=argv,
            exit_code=completed.returncode, stdout=completed.stdout, stderr=completed.stderr,
            result=result, automatic_promotions=0))
        require(completed.returncode == 0 and result and result["status"] == "PASS", "actual continuity checker failed")
    out.write("completion.json", dict(schema="Theory361AdvisoryClosureCompletion-v1", status="PASS",
        receipts=list(out.refs), native_constructor_replays=0, automatic_promotions=0,
        authority="record consistency only; root independently checks pertinence and mathematics"))
    print(json.dumps(dict(status="PASS", original_questions=63, successor_questions=len(future), facets=len(facets), automatic_promotions=0)))


if __name__ == "__main__":
    main()
