#!/usr/bin/env python3
"""Bind already admitted mathematics to additive closure candidates; never install."""
from copy import deepcopy
import json
from prepare_closure_inputs_v1 import ROOT, BASE, HERE, read, pin, write

admission_path = BASE + "root/mathematical-adjudication-v1.json"
admission = read(admission_path)
if not (admission.get("schema") == "Theory440MathematicalRootAdmission-v1" and
        admission.get("adjudicated_by") == "root" and admission.get("root_adjudicated") is True and
        admission.get("status") == "ADMITTED-SCOPED-WITH-GUARDS" and
        type(admission.get("automatic_promotions")) is int and admission["automatic_promotions"] == 0):
    raise ValueError("Actual root mathematical admission required")
math_ref = pin(admission_path)
records_path = BASE + "root/selected-records-v1.json"
records = read(records_path)["records"]
if {r["id"] for r in records} != {r["id"] for r in admission["decisions"]}:
    raise ValueError("Selected records differ from root mathematical decisions")

handoff = read(HERE + "facet-handoff-candidate-v1.json")
handoff["status"] = "ROOT-MATHEMATICS-BOUND-AGGREGATE-INSTALLATION-PENDING"
handoff["root_mathematical_admission"] = math_ref
handoff["independent_reviews"] = admission["independent_reviews"]
for cid, facets in handoff["facets"].items():
    for row in facets:
        row["root_admission_pending"] = False
        row["root_mathematical_admission"] = math_ref
        row["root_selected_record_ids"] = [r["id"] for r in records if cid in r["paper_commitment_ids"]]
        row["evidence"] = row["evidence"] + [math_ref]
        if row["status"] == "independently-reviewed-scoped-result-with-pending-parent":
            row["status"] = "root-admitted-scoped-result-with-pending-parent"
        elif row["status"].endswith("-advisory"):
            row["status"] = row["status"].removesuffix("-advisory") + "-root-admitted"
handoff_ref = write(HERE + "facet-handoff-candidate-v2.json", handoff)

successor = read(HERE + "successor-mathematical-scope-candidate-v1.json")
successor["root_mathematical_admission"] = math_ref
successor["facet_handoff"] = handoff_ref
for active in successor["active"]:
    active["facets"] = deepcopy(handoff["facets"][active["commitment_id"]])
successor_ref = write(HERE + "successor-mathematical-scope-candidate-v2.json", successor)

backlog = read(HERE + "discovery-backlog-candidate-v1.json")
backlog["active"] = deepcopy(successor["active"])
backlog["facet_handoff"] = handoff_ref
backlog["mathematical_successor"] = successor_ref
backlog["mathematical_admission"] = math_ref
backlog["authority"] = "Root-admitted scoped mathematics; actual publication, staged watch augmentation and aggregate installation remain pending."
backlog_ref = write(HERE + "discovery-backlog-candidate-v2.json", backlog)

plan = read(HERE + "closure-plan-candidate-v1.json")
plan["preparation_status"] = "ROOT-MATHEMATICS-BOUND-PUBLICATION-RUNTIME-AND-EFFORT-PENDING"
plan["facet_handoff"] = handoff_ref
plan["mathematical_successor"] = successor_ref
plan["backlog_candidate"] = backlog_ref
plan["change"]["changes"]["inputs"] = [r["id"] for r in records]
plan["change"]["evidence"] = [handoff_ref, math_ref, pin(records_path)]
for cid, attempt in plan["attempts"].items():
    attempt["evidence"] = [p for p in attempt["evidence"] if p["path"] != HERE + "facet-handoff-candidate-v1.json"] + [handoff_ref, math_ref]
    attempt["root_adjudication"] = [math_ref]
    attempt["atlas_disposition"]["record_ids"] = [r["id"] for r in records if cid in r["paper_commitment_ids"]]
    attempt["atlas_disposition"]["status"] = "root-admitted-written-results; actual scoped publication pending"
plan["skeptical_review"] = admission["independent_reviews"]
plan["required_root_inputs"] = ["Actual scoped publication and final configured-runtime independent review", "Whole-campaign once-counted actual effort including all independent reviews and runtime", "Root installation of the mathematical aggregate/backlog and actual staged watch augmentation", "Root approval of completed closure plan before staging/installing"]
plan_ref = write(HERE + "closure-plan-candidate-v2.json", plan)

readme = (ROOT / (HERE + "successor-README-candidate-v1.md")).read_text()
readme = readme.replace("Root admission, actual publication and\nclosure staging remain separate.", "The mathematical claims have root admission; actual publication, aggregate\ninstallation and closure staging remain separate.")
readme = readme.replace("discovery-backlog-candidate-v1.json", "discovery-backlog-candidate-v2.json")
readme = readme.replace("facet-handoff-candidate-v1.json", "facet-handoff-candidate-v2.json")
target = ROOT / (HERE + "successor-README-candidate-v2.md")
if target.exists() and target.read_text() != readme:
    raise ValueError("Choose an additive README version")
target.write_text(readme)
print(json.dumps({"status": "ROOT-MATHEMATICS-BOUND-CANDIDATES", "handoff": handoff_ref,
                  "successor": successor_ref, "backlog": backlog_ref, "plan": plan_ref,
                  "README": pin(HERE + "successor-README-candidate-v2.md")}, indent=2))
