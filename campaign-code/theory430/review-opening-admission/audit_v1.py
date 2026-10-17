"""Independent read-only admission/supplement audit; outputs only to this directory."""
import ast
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
EXPECTED_BASELINE = "f1d22f11d3cf6824c4dd8b839f4f49d98046bc7f"
EXPECTED_BLIND = "1cfe5e3608282c9f40ad5a5e298210c0ccdd0401"
QUESTION = "t430-original-doubled-carrier-CM15-direction"
CONSUMERS = [17, 38, 60, 68, 83, 88, 89]
pins = {}
checks = []


def pin(path):
    raw = (ROOT / path).read_bytes()
    result = dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    pins[path] = result
    return result


def read(path):
    pin(path)
    return json.loads((ROOT / path).read_text())


def check(name, condition, details=None):
    checks.append(dict(name=name, status="PASS" if condition else "FAIL", details=details))


def check_pin(p):
    actual = pin(p["path"])
    check("pin:" + p["path"], actual == p)


def nested_pins(value):
    if isinstance(value, dict):
        if set(value) == {"path", "bytes", "sha256"}:
            check_pin(value)
        else:
            for item in value.values():
                nested_pins(item)
    elif isinstance(value, list):
        for item in value:
            nested_pins(item)


extension = read("campaign-code/theory430/root/accepted-prospective-extension-v1.json")
contract = read("campaign-code/theory430/root/prospective-contract-v1.json")
admission = read("campaign-code/theory430/root/opening-admission-v1.json")
baseline = read("campaign-code/theory430/root/baseline-observation-v1.json")
inherited = read("planning/after-theory429/scope-v1.json")
opened = read("campaign-code/theory430/opening-engineering/scope-v1.json")
blind = read("campaign-code/theory430/blind-halo/frozen-input-manifest-v1.json")
advisory = read("campaign-code/theory430/blind-halo/advisory-v1.json")
original = read("campaign-code/theory430/root/original-blind-evidence-manifest-v1.json")
rebase = read("campaign-code/theory430/root/conditioned-blind-rebase-v1.json")
comparison = read("campaign-code/theory430/root/blind-dependency-comparison-v1.json")
blind_admission = read("campaign-code/theory430/root/blind-adjudication-v2.json")
helper_review = read("campaign-code/theory430/review-opening/helper-review-v1.json")
projection_review = read("campaign-code/theory430/review-opening/actual-projection-review-v1.json")
configuration = read("campaign-code/theory430/opening-engineering/configuration-v1.json")
stage = read("campaign-code/theory430/opening-engineering/stage-v1.json")
installation = read("campaign-code/theory430/root/installation-admission-v1.json")
installation_receipt_path = "campaign-code/theory430/root/canonical-opening-install-v1.json"
installed = read(installation_receipt_path) if (ROOT / installation_receipt_path).stat().st_size else None

for value in [extension, contract, admission, baseline, original, rebase,
              blind_admission, helper_review, projection_review, installation, installed]:
    nested_pins(value)

check("exact root stage admission", installation["stage"]
      == pin("campaign-code/theory430/opening-engineering/stage-v1.json")
      and installation["opening_admission"] == stage["root_admission"]
      == pin("campaign-code/theory430/root/opening-admission-v1.json")
      and installation["root_adjudicated"] is True
      and stage["canonical_staged_validation"]["status"] == "PASS")
for row in stage["outputs"]:
    check_pin(row["expected"])
    check_pin(row["staged"])
    check("exact installed stage bytes:" + row["destination"],
          (ROOT / row["destination"]).read_bytes() == (ROOT / row["staged"]["path"]).read_bytes())
if installed is not None:
    check("canonical installation receipt bounded to open scope", installed["status"] == "INSTALLED-CANONICAL-PASS"
          and installed["canonical"]["status"] == "PASS"
          and installed["canonical"]["campaign_executed"] is False
          and installed["scope"] == stage["scope"]
          == pin("campaign-code/theory430/opening-engineering/scope-v1.json"))
old_manifest = read(stage["base_manifest"]["path"])
new_manifest = read(stage["opening_manifest"]["path"])
check("append-only ledger manifest preserves every historical segment",
      new_manifest["parent_manifest"] == stage["base_manifest"]
      and new_manifest["segments"][:-1] == old_manifest["segments"]
      and new_manifest["logical"]["events"] == old_manifest["logical"]["events"] + 1)
event = read(new_manifest["segments"][-1]["path"])
check("new ledger event pins contract and all supplement parents",
      pin("campaign-code/theory430/root/prospective-contract-v1.json") in event["evidence"]
      and set(extension["rows"][0]["parents"]) <= set(event["changes"]["commitment_ids"])
      and event["event"] == "change" and event["sequence"] == 4901
      and event["automatic_promotions"] == 0)

check("independent engineering reviews passed", helper_review["status"] == "PASS"
      and projection_review["status"] == "PASS"
      and helper_review["independent_of_implementation_author"] is True)
check("final clean baseline retained", baseline["baseline_commit"] == EXPECTED_BASELINE
      and admission["baseline_commit"] == EXPECTED_BASELINE
      and opened["actual_clean_baseline_commit"] == EXPECTED_BASELINE
      and baseline["clean_before_campaign_opening"] is True
      and baseline["HEAD_upstream_live_remote_equal"] is True)
check("opened scope retains exact root contract", opened["prospective_research_contract"]
      == pin("campaign-code/theory430/root/prospective-contract-v1.json")
      == opened["prospective_campaign_contract"]
      and opened["opening_root_admission"] == pin("campaign-code/theory430/root/opening-admission-v1.json"))

tree = ast.parse((ROOT / "campaign-code/theory430/opening-engineering/opening_v1.py").read_text())
fields = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "CONTRACT_FIELDS" for t in n.targets))
check("every prospective field copied exactly", all(opened[k] == contract[k] for k in fields), fields)
check("inherited counts preserved and explicitly bounded", opened["counts"] == inherited["counts"]
      == contract["complete_counts"] == admission["complete_counts"]
      and opened["mathematical_scope"]["inherited_projection_counts_exclude_new_supplement"] is True)
check("no inherited scope replacement", opened["complete_current_inputs"] == inherited["complete_current_inputs"]
      and opened["mandatory_successor_addenda"] == inherited["mandatory_successor_addenda"])

scope = opened["mathematical_scope"]
question = extension["rows"][0]
check("one accepted pending question without claim promotion", len(extension["rows"]) == 1
      and question["id"] == QUESTION and question["tests"] == CONSUMERS
      and question["status"] == "pending" and question["persistent"] is True
      and question["full_parent_closed"] is False
      and extension["mathematical_claim_admitted"] is False)
check("exact supplement pin in installed scope", scope["accepted_discussion_supplements"]
      == [pin("campaign-code/theory430/root/accepted-prospective-extension-v1.json")])
expected_rows = [dict(question=QUESTION, test_ordinal=n, status="pending-substantive-pass",
                      mathematical_claim_admitted=False) for n in CONSUMERS]
check("all seven consumers materialized exactly", scope["supplement_consumers"] == expected_rows)
check("all four roles and complete431 continuation", set(scope["supplement_roles"])
      == set(extension["required_role_reads"]) == {"root", "geometry", "integral-history", "analytic"}
      and scope["supplement_must_enter_complete431"] is True)

handoff = read(inherited["complete_current_inputs"]["new_discovery_handoff"]["path"])
check("supplement is additional to inherited questions", QUESTION not in {q["id"] for q in handoff["questions"]})
role_consumers = {}
for role in ["root", "geometry", "integral-history", "analytic"]:
    view = read(f"campaign-code/theory430/opening-engineering/projection-v1/{role}-view-v1.json")
    role_consumers[role] = sorted(set(CONSUMERS).intersection(view["ordinals"]))
check("consumer roles reconstructed from exact ordinal schedules", role_consumers == {
    "root": [83, 88, 89], "geometry": [17, 68], "integral-history": [38, 60], "analytic": []})

check("original blind exposure never relabelled", blind["repository_commit"] == advisory["repository_commit"]
      == original["repository_commit"] == rebase["original_exposure_commit"]
      == comparison["original_exposure_commit"] == EXPECTED_BLIND)
check("conditioned rebase explicitly is not another blind pass",
      rebase["freeze_kind"] == "conditioned-dependency-rebase"
      and rebase["this_is_not_a_new_blind_pass"] is True
      and rebase["original_blind_history_preserved"] is True
      and rebase["repository_commit"] == comparison["current_commit"] == EXPECTED_BASELINE
      and rebase["corpus_read_before_rebase"] is False
      and original["corpus_read_before_freeze"] is False
      and rebase["client_count"] == original["client_count"] == 4)
check("all frozen dependencies compared", blind["inputs"] == [r["original"] for r in comparison["inputs"]])
for row in comparison["inputs"]:
    check_pin(row["snapshot"])
    check_pin(row["current_or_historical_immutable"])
    check("preserved original input:" + row["original"]["path"],
          all(row["original"][key] == row["snapshot"][key]
              == row["current_or_historical_immutable"][key] for key in ["bytes", "sha256"]))

before = read("theory429-search-current-v1.json")
after = read("theory429-search-current-v2.json")
delta = {k: dict(before=before.get(k), after=after.get(k)) for k in before.keys() | after.keys()
         if before.get(k) != after.get(k)}
check("configuration change table independently reconstructed", delta == comparison["configuration_changes"], sorted(delta))
backend = read("campaign-code/theory430/blind-halo/backend-verified-dependencies-v1.json")
changed_paths = set(subprocess.run(["git", "diff", "--name-only", EXPECTED_BLIND, EXPECTED_BASELINE],
                                  cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines())
changed_backend_inputs = [row for row in backend["inputs"] if row["path"] in changed_paths]
for row in changed_backend_inputs:
    check_pin(row)
check("changed-commit backend dependencies retain exact blind bytes",
      all(pin(row["path"]) == row for row in changed_backend_inputs),
      dict(frozen_backend_input_count=len(backend["inputs"]), checked_changed_paths=len(changed_backend_inputs),
           reason="Only dependencies touched between exposure and closure commits are rechecked; no mathematical replay."))
history_ok = True
for row in original["artifacts"]:
    raw = subprocess.run(["git", "show", EXPECTED_BASELINE + ":" + row["path"]],
                         cwd=ROOT, capture_output=True, check=True).stdout
    history_ok &= len(raw) == row["bytes"] and hashlib.sha256(raw).hexdigest() == row["sha256"]
check("original blind artifacts byte-identical to closed baseline", history_ok, len(original["artifacts"]))
ancestry = subprocess.run(["git", "merge-base", "--is-ancestor", EXPECTED_BLIND, EXPECTED_BASELINE], cwd=ROOT)
check("blind exposure commit precedes clean baseline", ancestry.returncode == 0)
check("campaign remains active without promotion", opened["campaign_opened"] is True
      and opened["campaign_scope_achieved"] is False and opened["goal_complete"] is False
      and opened["campaign_goal_status"] == "active" and opened["successor_opened"] is False
      and all(d["automatic_promotions"] == 0 for d in [opened, contract, admission, extension, rebase]))

result = dict(schema="Theory430IndependentOpeningAdmissionAudit-v1",
              status="PASS-WITH-EXPLICIT-GUARDS" if all(c["status"] == "PASS" for c in checks) else "FAIL",
              root_adjudicated=False, automatic_promotions=0,
              independent_of_opening_admission_author=True,
              reviewer_program=pin("campaign-code/theory430/review-opening-admission/audit_v1.py"),
              review_utc=datetime.now(timezone.utc).isoformat(),
              effort=dict(estimated_active_agent_minutes=5, estimate=True,
                  uncertainty="Approximately 50 percent; uninstrumented",
                  classification="Independent opening engineering/admission review",
                  protected_paper_to_execution_minutes=0),
              mathematical_execution_credit=0, paper_to_execution_credit=0,
              mathematical_replay_performed=False, authoritative_mutations=False,
              actual_opening_or_installation_performed_by_reviewer=False,
              canonical_installation_receipt_pending=installed is None,
              blockers=[c for c in checks if c["status"] != "PASS"],
              checks=checks, evidence=list(pins.values()), consumer_role_map=role_consumers,
              derived_combined_scope_counts=dict(historical_questions=len(handoff["questions"])+1,
                  historical_question_consumers=sum(len(q["tests"]) for q in handoff["questions"])+7,
                  active_pending_questions=inherited["counts"]["active_pending_questions"]+1,
                  active_pending_question_consumers=inherited["counts"]["active_pending_question_consumers"]+7),
              explicit_guards=[
                  "Inherited projection counts remain 1436 questions and 8575 consumers; the installed mathematical_scope adds one pending question and seven consumers. Treat both as the execution scope.",
                  "Geometry owns consumers 17/68, integral-history 38/60, root 83/88/89; analytic is a required reader with no assigned supplement consumer. Role preparation views are inherited-only and must be read with the installed scope supplement.",
                  "Opening admission is not evidence of a substantive consumer attempt or a closure. Every supplement consumer and its exact completion predicate remain pending until root-local adjudication; complete Theory431 must retain unfinished obligations.",
                  "Original blindness and absence of pre-freeze corpus exposure are supported by the frozen agent provenance; this audit checks consistency and preservation, not independent observation of that past execution.",
              ] + (["Final canonical installation validation was still running when this audit read the actual installed scope and all three installed outputs. Root must freeze its final PASS receipt before representing the opening as canonically validated."] if installed is None else []))
destination = OWN / "advisory-v1.json"
assert not destination.exists(), "Append-only reviewer output already exists"
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "checks": len(checks),
                  "failures": [c for c in checks if c["status"] != "PASS"],
                  "path": str(destination.relative_to(ROOT)),
                  "derived_combined_scope_counts": result["derived_combined_scope_counts"]}, indent=2))
