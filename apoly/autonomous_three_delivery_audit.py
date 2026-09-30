"""Integrity/count audit of the requested three-campaign handoff, not proof replay.

Historical pins are checked at their validated Git commits, not against today's
intentionally changed current search manual/configuration. Native mathematics
remains authorized by the written receiver-local arguments, not this audit.
"""
import hashlib
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data


def need(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT / path).read_text())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pin(path):
    return {"path": path, "sha256": sha((ROOT / path).read_bytes())}


def git_blob(commit, path):
    return subprocess.check_output(["git", "show", commit + ":" + path], cwd=ROOT)


def run():
    rows = []
    expected_baselines = {
        332: "4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7",
        333: "1c60af2fcaa8c462a83e342c850bb5debbe3ff3b",
        334: "adfc6bc87ff4f5f90f725eb1194c39f11eb67e85",
    }
    totals = {"Python_tests": 0, "selective_Lean_kernels": 0,
              "actual_CLI_recipes": 0, "work_records": 0}
    for number in (332, 333, 334):
        tag = f"theory{number}"
        closure = read(tag + "-closure.json")
        baseline = read(tag + "-baseline.json")
        validation = read(tag + "-validation.json")
        publication = read(tag + "-publication.json")
        commit = closure["validated_commit"]
        need(baseline["commit"] == expected_baselines[number], "continuation baseline chain")
        need(closure["bounded_requested_scope_complete"], "unclosed campaign")
        need(validation["status"] == "passed", "validation status")
        need(read(tag + "-content-audit.json")["status"] == "passed", "content audit status")
        need(closure["standing_hard_gates_open"] == 15, "broad gate claim")
        need(closure["automatic_promotions"] == validation["automatic_promotions"] == 0,
             "authority boundary")
        for key in ("baseline", "validation", "synthesis", "successor", "main_review"):
            p = closure[key]
            need(sha(git_blob(commit, p["path"])) == p["sha256"], "closure historical pin " + p["path"])
            need(sha((ROOT / p["path"]).read_bytes()) == p["sha256"], "immutable closure input " + p["path"])
        for p in validation["source_pins"]:
            need(sha(git_blob(commit, p["path"])) == p["sha256"], "validated historical pin " + p["path"])
        for p in baseline["pins"]:
            need(sha(git_blob(baseline["commit"], p["path"])) == p["sha256"], "baseline historical pin " + p["path"])
        tests = sum(t["observed_tests"] for t in validation["tests"])
        need(tests == validation["Python_tests"], "test count")
        need(len(validation["CLI"]) == validation["actual_CLI_recipes"], "CLI count")
        need(all(c["exit_code"] == 0 for c in validation["CLI"]), "CLI exit status")
        need(validation["formal_run"]["exit_code"] == 0, "Lean exit status")
        first, last = closure["work_range"]
        need(first == 40868 + 15 * (number - 332) and last == first + 14, "work interval")
        for work in range(first, last + 1):
            for path in (f"work-{work}.md", f"evidence/Theory{number}-work-{work}-v1.json"):
                need(git_blob(commit, path) == (ROOT / path).read_bytes(), "work recovery record " + path)
        halo = read(tag + "-conditioned-halo.json")
        need({c["client_id"] for c in halo["clients"]} ==
             {"classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"},
             "standing client coverage")
        need(halo["all_fifteen_hard_gates_remain_open"], "halo authority")
        policy = read(tag + "-policy.json")
        need(not policy["training_enabled"] and not policy["RL_enabled"] and
             not policy["weights_written"] and policy["automatic_promotions"] == 0,
             "nontraining lane boundary")
        row = {"theory": number, "validated_commit": commit,
               "baseline_commit": baseline["commit"], "work_range": [first, last],
               "Python_tests": tests, "selective_Lean_kernels": len(validation["formal_kernels"]),
               "actual_CLI_recipes": len(validation["CLI"]), "work_records": last - first + 1,
               "historical_validation_pins_checked": len(validation["source_pins"]),
               "closure": pin(tag + "-closure.json"), "content_audit": pin(tag + "-content-audit.json"),
               "publication": pin(tag + "-publication.json"), "current_data": publication["current"],
               "policy": pin(tag + "-policy.json"), "corpus": pin(tag + "-corpus.json")}
        rows.append(row)
        for key in totals:
            totals[key] += row[key]
        if number < 334:
            previous_baseline = expected_baselines[number + 1]
            need(subprocess.run(["git", "merge-base", "--is-ancestor", commit, previous_baseline],
                                cwd=ROOT, check=False).returncode == 0,
                 "validated predecessor ancestry")
            need(git_blob(previous_baseline, tag + "-closure.json") ==
                 (ROOT / (tag + "-closure.json")).read_bytes(), "committed predecessor closure")
    need(totals == {"Python_tests": 133, "selective_Lean_kernels": 12,
                    "actual_CLI_recipes": 68, "work_records": 45}, "delivery totals")
    need(read("search-current.json") == read("theory334-current-config.json"), "current search routing")
    need((ROOT / "search-manual.md").read_bytes() ==
         (ROOT / "theory334-search-manual-snapshot.md").read_bytes(), "current manual snapshot")
    output = {"schema": "AutonomousThreeCampaignDelivery-v1", "status": "passed",
              "campaigns": rows, "totals": totals, "automatic_promotions": 0,
              "provenance_amendment": pin("theory334-delivery-provenance-amendment.md"),
              "sampling_limitation": "New bounded passes in some reused threads; no independent-sample claim. See campaign-specific disclosures.",
              "authority": "Historical pin and execution-inventory audit; not a new proof or old proof replay.",
              "unchanged_broad_obligations": 15,
              "successor": pin("theory334-successor-seed.md"),
              "auditor": pin("apoly/autonomous_three_delivery_audit.py")}
    install("autonomous-three-campaigns-delivery.json", json_data(output))
    print("PASS three-campaign delivery", totals, flush=True)


if __name__ == "__main__":
    run()
