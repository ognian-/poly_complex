#!/usr/bin/env python3
"""Read-only aggregate receipt conservation audit; writes only this audit directory."""
import argparse
import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OWN = Path(__file__).resolve().parent
CACHE = {}


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def refs(obj, pointer=""):
    if isinstance(obj, dict):
        if isinstance(obj.get("path"), str) and isinstance(obj.get("sha256"), str) and isinstance(obj.get("bytes"), int):
            yield pointer, obj
        for key, value in obj.items():
            yield from refs(value, pointer + "/" + key.replace("~", "~0").replace("/", "~1"))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            yield from refs(value, pointer + "/" + str(index))


def check_ref(ref):
    key = (ref["path"], ref["bytes"], ref["sha256"])
    if key in CACHE:
        return CACHE[key]
    path = ROOT / ref["path"]
    if not path.is_file():
        result = "MISSING"
    else:
        with path.open("rb") as handle:
            data = handle.read(ref["bytes"] + 1)
        if ref["path"] == "discovery-frontier/commitments-v1.jsonl":
            result = "PASS-APPEND-ONLY-PREFIX" if hashlib.sha256(data[:ref["bytes"]]).hexdigest() == ref["sha256"] else "PREFIX-MISMATCH"
        else:
            result = "PASS" if len(data) == ref["bytes"] and hashlib.sha256(data).hexdigest() == ref["sha256"] else "MISMATCH"
    CACHE[key] = result
    return result


def ancestor(left, right):
    return subprocess.run(["git", "merge-base", "--is-ancestor", left, right], cwd=ROOT, capture_output=True).returncode == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, choices=range(418, 423), required=True)
    parser.add_argument("--revision", type=int, required=True)
    parser.add_argument("--final-readiness", help="Required for final campaign 422; root-frozen actual clean and pushed observation")
    args = parser.parse_args()
    all_checks = []
    campaigns = []
    previous_op = None
    previous_sources = None
    previous_goal = None
    for number in range(418, args.through + 1):
        base = read(f"theory{number}-baseline.json")
        validation = read(f"theory{number}-validation-v1.json")
        clean = read(f"campaign-code/theory{number}/actual-clean-closure-v1.json")
        closure = read(f"theory{number}-closure-v1.json")
        scope = read(f"planning/after-theory{number}/scope-v1.json")
        effort = read(validation["protected_effort"]["path"])
        halo = read(validation["halo"]["path"])
        source_manifest = read(validation["source_context"]["path"])
        operative = read(scope["operative_view"]["path"])
        portfolio = read(scope["complete_current_inputs"]["portfolio"]["path"])
        sources = read(scope["complete_current_inputs"]["source_followups"]["path"])
        goal = read(base["goal"]["path"])["goal"]
        final_path = args.final_readiness if number == 422 else f"campaign-code/theory{number+1}/root/predecessor-final-readiness-v1.json"
        if not final_path:
            raise ValueError("A final root-frozen actual readiness observation is required for 422")
        final = read(final_path)
        paths = [f"theory{number}-baseline.json", f"theory{number}-validation-v1.json", f"theory{number}-closure-v1.json", f"campaign-code/theory{number}/actual-clean-closure-v1.json", f"planning/after-theory{number}/scope-v1.json", final_path, validation["protected_effort"]["path"], validation["halo"]["path"], validation["source_context"]["path"], base["baseline_observation"]["path"], validation["official_closure"]["path"], validation["official_successor"]["path"], validation["trajectory"]["path"], validation["trajectory_evaluation"]["path"]]
        local = []
        for path in paths:
            for pointer, ref in refs(read(path)):
                result = check_ref(ref)
                local.append({"document": path, "pointer": pointer, "reference": ref, "status": result})
        all_checks.extend(local)
        op_sets = {key: {tuple(x) for x in operative[key]} for key in ["all_historical_pairs", "completed_local_pairs", "operative_pairs"]}
        current_ids = {x["id"] for x in sources["additional_source_followups"]}
        source_prefix = previous_sources is None or sources["additional_source_followups"][:len(previous_sources)] == previous_sources
        literal_prefix = number == 418 or sources["source_actions"] == previous_literal
        octic = next(x for x in portfolio["tests"] if x["ordinal"] == 77)
        checks = {
            "all_direct_receipt_and_scope_pins_valid": all(x["status"].startswith("PASS") for x in local),
            "same_goal_and_exact_objective": previous_goal is None or goal["threadId"] == previous_goal["threadId"] and goal["objective"] == previous_goal["objective"],
            "authorized_campaign_and_index": base["authorized_campaigns"] == [418,419,420,421,422] and base["campaign_index"] == number - 417,
            "actual_clean_receipt": clean["clean_tree"] and clean["status_porcelain"] == "",
            "actual_documentary_push_receipt": final["status"] == "PASS" and final["clean_tree"] and final["head"] == final["upstream_head"] == final["remote_head"] and final["documentary_receipt_committed"],
            "baseline_synthesis_documentary_commit_ancestry": ancestor(base["repository_commit"], clean["synthesis_commit"]) and ancestor(clean["synthesis_commit"], final["head"]),
            "phase_commits_in_campaign_interval": all(ancestor(base["repository_commit"], commit) and ancestor(commit, clean["synthesis_commit"]) for commit in closure["semantic_phase_commits"]),
            "official_closure_and_successor_pass": read(validation["official_closure"]["path"])["status"] == "PASS" and read(validation["official_successor"]["path"])["status"] == "PASS",
            "all_pending_parents_preserved": set(scope["carried_commitment_ids"]) == set(read(validation["official_closure"]["path"])["pending"]),
            "exact_binding_partition_conserved": previous_op is None or previous_op == op_sets,
            "all89_tests_and_octic_retained": len(portfolio["tests"]) == 89 and {x["ordinal"] for x in portfolio["tests"]} == set(range(1,90)) and "octic" in octic["actual_receiver"].lower(),
            "octic_discussion_commitment_retained": "hodge-transfer-explicit-marked-octic-cycle" in scope["mandatory_discussion_question_ids"],
            "original_literal_source_array_unchanged": literal_prefix,
            "supplemental_source_prefix_exact": source_prefix,
            "source_ids_unique": len(current_ids) == len(sources["additional_source_followups"]),
            "paper_execution_threshold": Fraction(effort["protected_fraction"]) >= Fraction(1,4),
            "effort_arithmetic_exact": Fraction(effort["protected_implementation_units"]) / Fraction(effort["total_substantive_units"]) == Fraction(effort["protected_fraction"]),
            "four_clients_blind_before_literature": len(halo["clients"]) == 4 and halo["blind_before_literature"],
            "standing_gates_retained": halo["hard_gates"] == 15 and halo["hard_gates_closed"] == 0,
            "source_mirror_read_only": source_manifest["mirrors_read_only"],
            "authority_separation": validation["automatic_promotions"] == 0 and validation["new_native_rules"] == 0 and validation["new_native_interfaces"] == 0 and effort["written_results_remain_separate"],
            "learning_not_promoted": validation["training_ESS"] == 0 and validation["readiness_gate"] is False,
            "successor_frozen_unopened": portfolio["successor_campaign"] == number + 1 and portfolio["successor_opened"] is False and scope["successor_opened"] is False,
            "complete_batch_prefix": scope["completed_campaigns_in_batch"] == list(range(418, number+1)),
        }
        campaigns.append({"campaign":number,"status":"PASS-DOCUMENTARY-CONSERVATION" if all(checks.values()) else "REVIEW-REQUIRED", "checks":checks,"receipt_pins":[pin(p) for p in paths],"exact_reference_occurrences":len(local),"baseline_commit":base["repository_commit"],"synthesis_commit":clean["synthesis_commit"],"documentary_pushed_commit":final["head"],"historical_push_observed_utc":final["observed_utc"],"partition_counts":{key:len(value) for key,value in op_sets.items()},"final_source_identities":46+len(current_ids),"source_header_is_opening_count_not_final_union":True,"paper_execution":{"protected":effort["protected_implementation_units"],"total":effort["total_substantive_units"],"fraction":effort["protected_fraction"],"percent":100*float(Fraction(effort["protected_fraction"])),"authority":effort["unit"]},"atlas_search":{"scoped_records":validation["scoped_records"],"new_checked_services":validation["new_checked_services"],"checked_services_total":validation["checked_services_total"],"new_native_rules":validation["new_native_rules"],"new_native_interfaces":validation["new_native_interfaces"],"native_entrypoint_union":[validation["current_entrypoint_rule_union"],validation["current_entrypoint_interface_union"]],"manual_commands":validation["literal_manual_commands"],"public_runtime_invocations":validation["public_runtime_invocations"]},"trajectory":{"episodes":validation["symbolic_trajectory_traces"],"canonical_states":validation["canonical_trajectory_states"],"actual_checker_calls":validation["actual_policy_checker_calls"],"training_ESS":validation["training_ESS"]},"octic_successor":{"actual_receiver":octic["actual_receiver"],"next_exact_test":octic["next_exact_test"],"broader_parents_remain_open":octic["broader_parents_remain_open"]}})
        previous_op = op_sets
        previous_sources = sources["additional_source_followups"]
        previous_literal = sources["source_actions"]
        previous_goal = goal
    full_pins_path = OWN / f"receipt-pin-checks-v{args.revision}.json"
    full_pins_path.write_text(json.dumps({"schema":"Batch418422ReceiptPinChecks-v1","checks":all_checks},indent=2)+"\n")
    report = {"schema":"Batch418422IndependentProgressiveAudit-v1","observed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"independent_of_campaign_authors":True,"root_adjudicated":False,"automatic_promotions":0,"authority":"Read-only documentary conservation audit; no re-proof, claim promotion, novelty finding, or general Hodge conclusion.","completed_campaigns_reviewed":list(range(418,args.through+1)),"remaining_campaigns":list(range(args.through+1,423)),"five_campaign_goal_complete":False,"status":"PASS-PROGRESSIVE" if all(c["status"].startswith("PASS") for c in campaigns) else "REVIEW-REQUIRED","campaigns":campaigns,"reference_checks":pin(str(full_pins_path.relative_to(ROOT))),"reference_occurrences":len(all_checks),"unique_reference_triples":len(CACHE),"pin_failures":[x for x in all_checks if not x["status"].startswith("PASS")],"substantive_research_effort":0,"paper_execution_credit":0,"qualifications":["Historical clean/pushed observations do not assert the currently changing workspace is clean.","Pre-synthesis closure/successor snapshots intentionally retain pending-clean wording; actual-clean and later final-readiness receipts complete their chronology without rewriting them.","Coverage and source counts are not independent mathematical discoveries or proofs. Source additions may be new active followups, not first corpus appearances.","No old mathematical tests were replayed. Hash, set, arithmetic and Git ancestry checks verify documentary conservation only.","Final closure requires 422 closed, a complete unopened423 successor, independent aggregate completion and root-captured live clean HEAD/upstream/remote equality."]}
    out=OWN/f"progressive-audit-v{args.revision}.json"
    out.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"output":str(out.relative_to(ROOT)),"status":report["status"],"pin_failures":len(report["pin_failures"]),"failed_checks":{str(c["campaign"]):[k for k,v in c["checks"].items() if not v] for c in campaigns},"reference_occurrences":len(all_checks),"unique_reference_triples":len(CACHE)},indent=2))


if __name__ == "__main__":
    main()
