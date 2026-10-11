"""Mechanical advisory opening; historical mathematical fields stay literal."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")) + "\n").encode()
    if len(raw) >= 100_000_000:
        raise ValueError("Individual artifact must be below 100 MB")
    target = ROOT / path
    if target.exists() and target.read_bytes() != raw:
        raise ValueError("Refusing to rewrite a frozen advisory artifact")
    target.write_bytes(raw)
    return pin(path)


def main():
    predecessor = "planning/after-theory378/scope-v2.json"
    scope = json.loads((ROOT / predecessor).read_bytes())
    ledger = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
    events = [json.loads(line) for line in ledger.splitlines()]
    old_keys = ("scope_id", "campaign", "campaign_index", "baseline",
                "opening_event_count", "opening_prefix", "execution_status",
                "root_finalization_pending", "root_adopted", "successor_opened",
                "proposed_clean_baseline_commit", "campaign_baseline_requirement",
                "paper_to_execution_allocation")
    scope["historical_operational_metadata_before379"] = {
        key: scope.get(key) for key in old_keys}
    scope.update(scope_id="theory379-complete-frontier-draft-v1",
        campaign="Theory379", campaign_index=379,
        opening_event_count=len(events),
        opening_prefix=dict(bytes=len(ledger), sha256=sha256(ledger).hexdigest()),
        execution_status="Advisory opening only; root adoption required.",
        root_finalization_pending=True, root_adopted=False, successor_opened=False,
        proposed_clean_baseline_commit=subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        parent_complete_scope=pin(predecessor),
        campaign_baseline_requirement="Root must pin the actual opening baseline and current atlas, grammar, search, source and policy versions before execution.")
    scope["operative_view"] = scope["operative_binding_view"]
    scope["theory379_mechanical_continuity_boundary"] = dict(
        all_63_parent_question_records_literal=True,
        operative_facets=557, operative_bindings=2298,
        historical_context_occurrences=5307, literal_source_actions=46,
        completed_whole_binding_inputs=86, new_completed_scoped_clauses=30,
        mathematics_executed=False, atlas_mutations=0, ledger_mutations=0,
        automatic_promotions=0,
        current_receiver_priority="Use Theory378 coverage, precise residual decisions and completed local clauses together with every inherited guard. Historical proofs are inputs; complete parents remain pending.")
    scope["paper_to_execution_allocation"] = dict(
        required_minimum_fraction="1/4", root_predeclaration_required=True,
        prior_campaign_allocation_is_historical_only=True,
        written_results_callable_checkers_native_composition_distinct=True,
        administration_and_reading_only_credited=False)
    original = json.loads((ROOT / predecessor).read_bytes())
    assert scope["questions"] == original["questions"]
    opening = freeze("campaign-code/theory379/continuity-prep/opening-scope-draft-v1.json", scope)
    spec = dict(campaign=379, execution_scope=opening,
        predecessor_scope=pin(predecessor),
        previous_inventory=pin("campaign-code/theory378/continuity-prep/generated/operative-inventory-v1.json"),
        ownership_crosswalk=pin("campaign-code/theory378/continuity-prep/generated/assignment-crosswalk-v1.json"),
        current_adjudication_documents={
            "latest_complete_coverage": pin("campaign-code/theory378/root/complete-receiver-coverage-v1.json"),
            "latest_residual_decisions": pin("campaign-code/theory378/root/root-residual-decisions-v1.json"),
            "latest_residual_handoff": pin("campaign-code/theory378/root/residual-handoff-v1.json"),
            "latest_scoped_records": pin("atlas-deltas/theory378/reviewed-records-v1.json")})
    freeze("campaign-code/theory379/continuity-prep/input-spec-v1.json", spec)
    print(json.dumps(opening, sort_keys=True))


if __name__ == "__main__":
    main()
