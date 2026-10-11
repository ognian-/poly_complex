"""Pin Theory381's complete shared inputs without opening or mutating authority."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "a049d86ac"


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False) + "\n").encode()
    if len(raw) >= 100_000_000:
        raise ValueError("Individual artifact must remain below 100 MB")
    target = OUT / name
    if target.exists() and target.read_bytes() != raw:
        raise ValueError("Refusing to rewrite a frozen advisory artifact")
    target.write_bytes(raw)
    return pin(str(target.relative_to(ROOT)))


def main():
    predecessor = "planning/after-theory380/scope-v1.json"
    scope = json.loads((ROOT / predecessor).read_bytes())
    baseline = subprocess.check_output(
        ["git", "rev-parse", BASELINE], cwd=ROOT, text=True).strip()
    ledger = subprocess.check_output(
        ["git", "show", baseline + ":discovery-frontier/commitments-v1.jsonl"], cwd=ROOT)
    if not (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes().startswith(ledger):
        raise ValueError("Current ledger does not preserve clean baseline prefix")
    if not (ROOT / predecessor).read_bytes() == subprocess.check_output(
            ["git", "show", baseline + ":" + predecessor], cwd=ROOT):
        raise ValueError("Authoritative successor scope differs from clean baseline")
    updates = dict(scope_id="theory381-complete-frontier-draft-v1",
        campaign="Theory381", campaign_index=381,
        opening_event_count=len(ledger.splitlines()),
        opening_prefix=dict(bytes=len(ledger), sha256=sha256(ledger).hexdigest()),
        execution_status="Advisory opening overlay only; root adoption required.",
        root_finalization_pending=True, root_adopted=False, successor_opened=False,
        proposed_clean_baseline_commit=baseline,
        parent_complete_scope=pin(predecessor),
        campaign_baseline_requirement="Root must pin the actual opening baseline and current atlas, grammar, search, source and policy versions before execution.",
        operative_view=scope["operative_binding_view"])
    updates["theory381_mechanical_continuity_boundary"] = dict(
        all_63_parent_question_records_literal=True, operative_facets=557,
        operative_bindings=2298, historical_context_occurrences=5307,
        literal_source_actions=46, completed_whole_binding_inputs=86,
        new_completed_scoped_clauses=25, newest_root_successor_tests=22,
        mathematics_executed=False, atlas_mutations=0, ledger_mutations=0,
        automatic_promotions=0,
        current_receiver_priority="Use Theory380 root coverage, review qualifications, supplemental evidence, precise residual decisions, completed local clauses and the pinned 22-test portfolio together with every inherited guard. Historical proofs are inputs; complete parents remain pending.")
    updates["paper_to_execution_allocation"] = dict(
        required_minimum_fraction="1/4", root_predeclaration_required=True,
        prior_campaign_allocation_is_historical_only=True,
        written_results_callable_checkers_native_composition_distinct=True,
        administration_and_reading_only_credited=False)
    overlay = freeze("opening-scope-draft-v1.json", dict(
        schema="Theory381SharedCompleteScopeOpeningOverlay-v1",
        shared_complete_question_scope=pin(predecessor), scope_updates=updates,
        untouched_shared_fields_remain_literal=True, questions_not_duplicated=True,
        root_adoption_required=True, mathematical_execution_claimed=False,
        automatic_promotions=0))
    freeze("input-spec-v1.json", dict(campaign=381,
        execution_scope=pin(predecessor), predecessor_scope=pin(predecessor),
        previous_inventory=pin("campaign-code/theory380/continuity-prep/generated/operative-inventory-v1.json"),
        ownership_crosswalk=pin("campaign-code/theory380/continuity-prep/generated/assignment-crosswalk-v1.json"),
        current_adjudication_documents={
            "latest_complete_coverage": pin("campaign-code/theory380/root/complete-receiver-coverage-v1.json"),
            "latest_residual_decisions": pin("campaign-code/theory380/root/root-residual-decisions-v1.json"),
            "latest_residual_handoff": pin("campaign-code/theory380/root/residual-handoff-v1.json"),
            "latest_scoped_records": pin("atlas-deltas/theory380/reviewed-records-v1.json"),
            "latest_successor_test_portfolio": pin("campaign-code/theory380/root/successor-test-portfolio-v1.json"),
            "proposed_opening_overlay": overlay}))
    print(json.dumps(overlay, sort_keys=True))


if __name__ == "__main__":
    main()
