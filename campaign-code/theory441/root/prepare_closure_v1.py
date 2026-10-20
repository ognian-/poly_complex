"""Bind the concrete final runtime and research receipts to the existing gate."""
import argparse
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = Path("campaign-code/theory441")


def load(name):
    return json.loads((ROOT / name).read_bytes())


def pin(name):
    raw = (ROOT / name).read_bytes()
    return dict(path=str(name), bytes=len(raw), sha256=sha256(raw).hexdigest())


def save(name, value):
    path = ROOT / name
    raw = (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n").encode()
    if path.exists() and path.read_bytes() != raw:
        raise ValueError("Immutable conflict: " + str(name))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return pin(name)


def bind(runtime_path, effort_path):
    runtime, effort = load(runtime_path), load(effort_path)
    assert runtime["status"].startswith("PASS") and runtime["automatic_promotions"] == 0
    assert runtime["configuration"] == pin("theory441-search-current-v2.json")
    assert runtime["manual"] == pin("theory441-search-manual-v2.md")
    assert effort["implementation_units"] * 4 >= effort["actual_units"]
    plan = load(BASE / "continuity/closure-plan-candidate-v1.json")
    facet = pin(BASE / "root/facet-handoff-v2.json")
    math = pin(BASE / "root/mathematical-adjudication-v3.json")
    publication = pin("theory441-scoped-math-publication-v1.json")
    records = load(BASE / "root/selected-records-v3.json")["records"]
    plan.update(adjudicated_by="root", approved=True,
                preparation_status="ROOT-APPROVED-ACTUAL-PUBLICATION-AND-FINAL-RUNTIME",
                facet_handoff=facet, required_root_inputs=[],
                final_runtime_review=pin(runtime_path),
                final_configuration=runtime["configuration"], final_manual=runtime["manual"],
                paper_packages=pin(BASE / "paper-packages-v1.json"),
                paper_to_execution=dict(
                    actual_units=effort["actual_units"],
                    implementation_units=effort["implementation_units"],
                    administration_and_writing_excluded=True,
                    rationale=effort["rationale"],
                    evidence=[pin(effort_path)]))
    plan["change"]["evidence"] = [facet, math, publication,
                                 pin(BASE / "root/norm-interpretation-v1.md")]
    plan["change"]["changes"]["inputs"] = [
        "atlas-deltas/theory441/reviewed-records-v1.json",
        str(BASE / "root/norm-interpretation-v1.md"),
        str(BASE / "k3-source/receiver-comparison-v1.md"),
        str(BASE / "octic/partition-arithmetic-output-v1.json")]
    for cid, attempt in plan["attempts"].items():
        attempt["atlas_publication"] = [publication]
        attempt["root_adjudication"] = [math]
        attempt["atlas_disposition"] = dict(status="root-admitted-scoped-written",
            record_ids=[r["id"] for r in records if r["paper_commitment_id"] == cid],
            full_parent_closed=False)
        attempt["evidence"] = [p for p in attempt["evidence"]
                               if p["path"] != str(BASE / "continuity/facet-handoff-candidate-v1.json")]
        attempt["evidence"] += [facet, pin(BASE / "paper-packages-v1.json")]
        if cid == "paper-detour-octic-orbit-lattice-marking":
            attempt["evidence"].append(pin(BASE / "root/norm-interpretation-v1.md"))
            attempt["result"] += " The norm image equals the orbit image, so its identification with degree-zero Tate cohomology is already settled."
            attempt["next_action"] = (
                "Refine exact-object priority and paper exposition using specialist feedback. "
                "For further mathematics, explain the computed Tate group structurally from the integral "
                "plane-relation module and seek an actual rational cycle in the remaining index-two coset.")
            attempt["revisit_triggers"] = [
                ("Give a structural augmentation/module derivation of the already identified "
                 "degree-zero Tate group, and construct an actual rational cycle in the residual "
                 "index-two coset; no full Chow descent or Work2 comparison is inferred.")
                if "Tate-cohomology" in s else s for s in attempt["revisit_triggers"]]
    plan["four_client_halo"].append(pin(BASE / "root/campaign-lanes-v1.json"))
    plan["skeptical_review"].append(pin(BASE / "octic/package-binding-audit-v1.json"))
    return save(BASE / "root/closure-plan-v1.json", plan)


def handoff():
    stage_path = BASE / "continuity/staged-v1/staging-manifest.json"
    stage = load(stage_path)
    execution = load(stage["successor_execution_scope"]["path"])
    executed = load(stage["executed_scope"]["path"])
    facets = load(BASE / "root/facet-handoff-v2.json")
    plan = load(BASE / "root/closure-plan-v1.json")
    successor = load(BASE / "continuity/successor-mathematical-scope-candidate-v1.json")
    successor.update(schema="Theory441SuccessorMathematicalScope-v1",
        status="ROOT-ADMITTED-COMPLETE-UNOPENED-SUCCESSOR", facet_handoff=pin(BASE / "root/facet-handoff-v2.json"),
        execution_scope=stage["successor_execution_scope"],
        conservation_scope=stage["successor_conservation_scope"],
        inherited_deferred_watch_changes=execution["inherited_deferred_watch_changes"],
        new_deferred_watch_changes=executed["closure"]["new_deferred_watch_changes"],
        new_watch_calculation="Exact actual change6074 computed by the reviewed closure gate.",
        root_mathematical_admission=pin(BASE / "root/mathematical-adjudication-v3.json"),
        norm_clarification=pin(BASE / "root/norm-interpretation-v1.md"))
    for item in successor["active"]:
        cid = item["commitment_id"]
        item["facets"] = facets["facets"][cid]
        item["latest_result"] = plan["attempts"][cid]["result"]
        item["next_action"] = plan["attempts"][cid]["next_action"]
        item["watch_inputs"] = list(dict.fromkeys(item.get("watch_inputs", []) + [
            "atlas-deltas/theory441/reviewed-records-v1.json", str(BASE / "root/norm-interpretation-v1.md")]))
    for refinement in successor["new_watch_refinements"]:
        refinement["norm_definition_clarification"] = pin(BASE / "root/norm-interpretation-v1.md")
    sp = save("planning/after-theory441/mathematical-scope-v1.json", successor)
    backlog = load(BASE / "continuity/discovery-backlog-candidate-v1.json")
    backlog.update(schema="Theory441PersistentFrontier-v1", status="ROOT-ADMITTED-COMPLETE-HANDOFF",
        authority="Root-adjudicated actual results, paper-scope treatments and retained incomplete facets; no user paper acceptance.",
        active=successor["active"], facet_handoff=successor["facet_handoff"],
        mathematical_admission=successor["root_mathematical_admission"],
        mathematical_successor=sp, scoped_publication=pin("theory441-scoped-math-publication-v1.json"),
        closure_staging=pin(stage_path), source_to_execution_budget=plan["paper_to_execution"],
        current_deferred_watch_handoff=execution["inherited_deferred_watch_changes"],
        new_deferred_watch_changes=executed["closure"]["new_deferred_watch_changes"],
        watch_handoff_source=stage["successor_execution_scope"],
        norm_clarification=successor["norm_clarification"])
    return save("theory441-discovery-backlog-v1.json", backlog)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime-review")
    parser.add_argument("--effort")
    parser.add_argument("--handoff", action="store_true")
    args = parser.parse_args()
    print(json.dumps(handoff() if args.handoff else bind(args.runtime_review, args.effort), indent=2))
