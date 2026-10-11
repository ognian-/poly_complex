"""Freeze validated closure; observe actual clean Git state in a separate step."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import argparse
import hashlib
import json
import subprocess

R = Path(__file__).resolve().parents[3]
BASE = "08f5687f70ddc51cff19b13ed9c6ac1698c8f442"
ROOT = "campaign-code/theory379/root/"
SUCCESSOR = "planning/after-theory379/scope-v1.json"
MANUAL_REVIEW = "campaign-code/theory379/review-runtime/manual-validation/review-v1.json"


def read(path):
    return json.loads((R / path).read_bytes())


def pin(path):
    data = (R / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def put(path, data, mutable=False):
    content = (json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()
    file = R / path
    if file.exists() and not mutable:
        assert file.read_bytes() == content, ("immutable destination", path)
    else:
        file.write_bytes(content)
    return pin(path)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=R, text=True).strip()


def verified_validation():
    """Recheck frozen inputs, without replaying mathematical computations."""
    data = read("theory379-validation-v1.json")
    assert data["status"] == "PASS-WITH-EXPLICIT-GUARDS"

    def visit(value):
        if isinstance(value, dict):
            if {"path", "bytes", "sha256"} <= value.keys():
                assert pin(value["path"]) == {
                    key: value[key] for key in ("path", "bytes", "sha256")
                }, ("validation input changed", value["path"])
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(data)
    return data


def validate():
    receipts = [
        ROOT + "official-closure-check-v1.json",
        ROOT + "official-successor-check-v1.json",
        ROOT + "continuity-conservation-v1.json",
        "campaign-code/theory379/review-publication/published-audit-v1.json",
        "campaign-code/theory379/review-runtime/review-v1.json",
        MANUAL_REVIEW,
    ]
    for path in receipts:
        assert read(path)["status"] == "PASS", path
    closure = read(receipts[0])
    conservation = read(receipts[2])
    manual = read(MANUAL_REVIEW)
    assert closure["attempted"] == len(closure["pending"]) == 63
    assert conservation["closing_events"] == 1668
    assert conservation["successor_bindings"] == 2298
    assert conservation["successor_contexts"] == 5307
    assert manual["literal_fenced_commands"] == 16
    assert manual["checked_services_discovered"] == 15
    assert manual["published_manual_and_config_unchanged"]
    assert read(ROOT + "reviewed-mathematics-freeze-v1.json")["root_adjudicated"]
    effort = read(ROOT + "paper-execution-effort-reconciliation-v1.json")
    assert Fraction(effort["protected_fraction"]) >= Fraction(effort["minimum_fraction"])
    assert (R / "search-current.json").read_bytes() == (R / "theory379-search-current-v1.json").read_bytes()
    assert (R / "search-manual.md").read_bytes() == (R / "theory379-search-manual-v1.md").read_bytes()
    raw = subprocess.check_output(
        ["git", "ls-files", "-m", "-o", "--exclude-standard", "-z"], cwd=R
    )
    sizes = sorted(
        [(R / name.decode()).stat().st_size, name.decode()]
        for name in set(raw.split(b"\0")) if name and (R / name.decode()).is_file()
    )
    assert all(size < 100_000_000 for size, _ in sizes)
    size_receipt = put(ROOT + "final-artifact-size-check-v2.json", dict(
        status="PASS", decimal_byte_cap=100_000_000,
        changed_files_checked=len(sizes),
        largest=[dict(path=name, bytes=size) for size, name in reversed(sizes[-12:])],
        scope="All current modified/untracked files; later closure receipts are small JSON documents."
    ))
    pins = {
        "root_mathematics": ROOT + "reviewed-mathematics-freeze-v1.json",
        "root_adjudication": ROOT + "mathematical-adjudication-v1.md",
        "full_coverage": ROOT + "complete-receiver-coverage-v1.json",
        "local_debt": ROOT + "local-debt-lifecycle-v1.json",
        "residual_handoff": ROOT + "residual-handoff-v1.json",
        "protected_effort": ROOT + "paper-execution-effort-reconciliation-v1.json",
        "publication": "theory379-scoped-math-publication-v1.json",
        "search": "theory379-search-current-v1.json",
        "manual": "theory379-search-manual-v1.md",
        "checked_services": "atlas-deltas/theory379/checked-source-services-v1.json",
        "source_context": "theory379-source-context-manifest-v1.json",
        "works": "theory379-work-evidence-manifest-v1.json",
        "halo": "halo-deltas/theory379/manifest.json",
        "trajectory": "campaign-code/theory379/trajectory/manifest-v1.json",
        "successor": SUCCESSOR,
    }
    result = dict(
        schema="Theory379CampaignValidation-v1", status="PASS-WITH-EXPLICIT-GUARDS",
        baseline_commit=BASE, automatic_promotions=0,
        actual_checks=[pin(path) for path in receipts],
        all_individual_artifacts_under100MB=True, final_size_check=size_receipt,
        current_library=579, current_scoped=334, current_pending=245,
        scoped_records=23, new_checked_services=7, checked_services_total=15,
        native_rules=427, native_interfaces=439, native_runtime_unchanged=True,
        hard_gates_open=15, ledger_events=1668, broad_parents_pending=63,
        successor_facets=557, successor_bindings=2298, successor_contexts=5307,
        source_actions=46, historical_completed_local_bindings=86,
        broad_parent_closures=0, new_whole_binding_closures=0,
        new_scoped_completed_clauses=23, paper_execution_fraction="7/20",
        public_runtime_invocations=61, literal_manual_commands=16,
        native_manual_retry="Original concurrent-route rejection retained; identical quiet-window retry passed. Interface discovery is not payload execution.",
        mathematical_authority="Root-scoped written/source/computational claims with independent reconstruction; no new Lean proof and no automatic promotion.",
        recurring_lanes=dict(
            blind_halo="Fresh four-client sentinels before corpus exposure.",
            conditioned_halo="Actual receiver passes; fifteen gates remain open.",
            corpus="Fresh exact-source, atlas-adapter and orthogonal/surprise roles; read-only mirror.",
            skeptical_review="Three mathematical reviews plus runtime/publication review; append-only corrections admitted.",
            trajectory="24 canonical cases,48 symbolic traces,two equal-checker-budget orders; no trained ranking gain.",
            intentional_noops="No unchanged empty-given native-selector replay; eight old services retained without unrelated replay.",
            deferred="New Lean formalization and learned/RL training not justified by this scope/readiness; original missing geometric/analytic/native producers persist."
        ),
        training_ESS=0, readiness_gate=False,
        actual_clean_tree_required=True, **{key: pin(path) for key, path in pins.items()}
    )
    ref = put("theory379-validation-v1.json", result)
    print(json.dumps(dict(status=result["status"], validation=ref)))


def prepare_closure():
    verified_validation()
    commits = git("rev-list", "--reverse", BASE + "..HEAD").splitlines()
    assert len(commits) >= 3, "Opening, mathematical evidence and publication commits required"
    closure = put("theory379-closure-v1.json", dict(
        schema="Theory379CampaignClosureGate-v1",
        status="Validated scope complete by enclosing synthesis commit; actual clean observation still required",
        adjudicated_by="root", validation=pin("theory379-validation-v1.json"),
        full_successor=pin(SUCCESSOR),
        successor_instructions=pin("next-campaign-after-theory379.md"),
        synthesis=pin("theory379-synthesis-v1.md"),
        semantic_phase_commits=commits, all_broad_original_parents_pending=True,
        complete_by_enclosing_synthesis_commit=True,
        actual_commit_and_clean_check_pending=True, automatic_promotions=0
    ))
    manifest = read("discovery-frontier/manifest-v38.json")
    manifest.update(
        schema="ResearchFrontierManifest-v39",
        parent_manifest=pin("discovery-frontier/manifest-v38.json"),
        status="Validated Theory379 closure; actual synthesis commit and clean observation pending",
        event_count=1668, event_prefix=pin("discovery-frontier/commitments-v1.jsonl"),
        executed_scope=pin("campaign-code/theory379/executed-scope-v1.json"),
        successor=pin(SUCCESSOR), new_completed_scoped_clauses=23,
        closure=closure, complete_campaign_claimed=False,
        closure_validation=pin("theory379-validation-v1.json")
    )
    manifest_pin = put("discovery-frontier/manifest-v39.json", manifest)
    pointer = read("research-frontier-current.json")
    current = {
        "active_execution_scope": "campaign-code/theory379/executed-scope-v1.json",
        "active_publication": "theory379-scoped-math-publication-v1.json",
        "checked_source_services": "atlas-deltas/theory379/checked-source-services-v1.json",
        "commitment_scope": SUCCESSOR,
        "complete_new_discovery_frontier": "theory379-discovery-backlog-v1.json",
        "current_blind_adjudication": "campaign-code/theory379/blind/root-adjudication-v1.json",
        "current_local_debt_lifecycle": ROOT + "local-debt-lifecycle-v1.json",
        "current_manual": "theory379-search-manual-v1.md",
        "current_receiver_coverage": ROOT + "complete-receiver-coverage-v1.json",
        "current_residual_handoff": ROOT + "residual-handoff-v1.json",
        "current_trajectory": "campaign-code/theory379/trajectory/manifest-v1.json",
        "final_root_adjudication": "theory379-commitment-adjudication-v1.json",
        "operational_search": "theory379-search-current-v1.json",
        "protected_effort": ROOT + "paper-execution-effort-reconciliation-v1.json",
        "scope": "next-campaign-after-theory379.md",
        "current_synthesis": "theory379-synthesis-v1.md",
        "current_validation": "theory379-validation-v1.json",
        "current_manual_validation": MANUAL_REVIEW,
    }
    pointer.update({key: pin(path) for key, path in current.items()})
    pointer.update(
        frontier_manifest=manifest_pin, campaign_closure=closure,
        active_campaign_status="validated-awaiting-clean-closure",
        status="Theory379 scope validated and full successor conserved; enclosing synthesis commit and actual clean observation finish the campaign.",
        next_campaign_opened=False, goal_scope_achieved=False, goal_complete=False,
        validate="python3 apoly/research_commitments.py validate --scope " + SUCCESSOR
    )
    put("research-frontier-current.json", pointer, mutable=True)
    print(json.dumps(dict(status="CLOSURE-READY", closure=closure)))


def observe_clean():
    status = git("status", "--porcelain")
    assert not status, status
    verified_validation()
    head = git("rev-parse", "HEAD")
    path = "campaign-code/theory379/actual-clean-closure-v1.json"
    assert not (R / path).exists()
    receipt = put(path, dict(
        schema="ActualCleanCampaignClosure-v1", campaign=379,
        clean_tree=True, status_porcelain=status, synthesis_commit=head,
        observed_utc=datetime.now(timezone.utc).isoformat(),
        validation=pin("theory379-validation-v1.json"),
        closure=pin("theory379-closure-v1.json"), complete_successor=pin(SUCCESSOR),
        next_campaign_unopened=True, automatic_promotions=0
    ))
    pointer = read("research-frontier-current.json")
    pointer.update(
        active_campaign_status="actual-clean-closed",
        status="Theory379 actual clean synthesis observed; enclosing documentary receipt commit and final clean check finish the requested campaign. Theory380 remains unopened.",
        actual_clean_closure=receipt, actual_Theory379_clean_closure=receipt,
        next_campaign_opened=False, goal_scope_achieved=True, goal_complete=True,
        tool_goal_completion_boundary="After enclosing documentary receipt commit and final clean Git check."
    )
    put("research-frontier-current.json", pointer, mutable=True)
    print(json.dumps(dict(status="ACTUAL-CLEAN-CLOSURE-OBSERVED", synthesis_commit=head, receipt=receipt)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["validate", "prepare-closure", "observe-clean"])
    stage = parser.parse_args().stage
    {"validate": validate, "prepare-closure": prepare_closure, "observe-clean": observe_clean}[stage]()
