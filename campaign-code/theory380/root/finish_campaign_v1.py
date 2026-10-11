"""Freeze validated closure; observe actual clean Git state in a separate step."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import argparse
import hashlib
import json
import subprocess

R = Path(__file__).resolve().parents[3]
BASE = "927604feaad1362777b431035ed5ed5e18d40e4c"
ROOT = "campaign-code/theory380/root/"
SUCCESSOR = "planning/after-theory380/scope-v1.json"
MANUAL_REVIEW = "campaign-code/theory380/review-runtime/manual-validation/review-v1.json"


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
    data = read("theory380-validation-v1.json")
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
        "campaign-code/theory380/review-publication/published-audit-v1.json",
        "campaign-code/theory380/review-runtime/review-v1.json",
        MANUAL_REVIEW,
    ]
    for path in receipts:
        assert read(path)["status"] == "PASS", path
    closure = read(receipts[0])
    conservation = read(receipts[2])
    manual = read(MANUAL_REVIEW)
    assert closure["attempted"] == len(closure["pending"]) == 63
    assert conservation["closing_events"] == 1732
    assert conservation["successor_bindings"] == 2298
    assert conservation["successor_contexts"] == 5307
    assert manual["literal_fenced_commands"] == 17
    assert manual["checked_services_discovered"] == 24
    assert manual["published_manual_and_config_unchanged"]
    assert read(ROOT + "reviewed-mathematics-freeze-v1.json")["root_adjudicated"]
    effort = read(ROOT + "paper-execution-effort-reconciliation-v1.json")
    assert Fraction(effort["protected_fraction"]) >= Fraction(effort["minimum_fraction"])
    assert (R / "search-current.json").read_bytes() == (R / "theory380-search-current-v1.json").read_bytes()
    assert (R / "search-manual.md").read_bytes() == (R / "theory380-search-manual-v1.md").read_bytes()
    raw = subprocess.check_output(["git", "diff", "--name-only", "-z", BASE], cwd=R) + subprocess.check_output(["git", "ls-files", "-o", "--exclude-standard", "-z"], cwd=R)
    sizes = sorted(
        [(R / name.decode()).stat().st_size, name.decode()]
        for name in set(raw.split(b"\0")) if name and (R / name.decode()).is_file()
    )
    assert all(size < 100_000_000 for size, _ in sizes)
    size_receipt = put(ROOT + "final-artifact-size-check-v2.json", dict(
        status="PASS", decimal_byte_cap=100_000_000,
        changed_files_checked=len(sizes),
        largest=[dict(path=name, bytes=size) for size, name in reversed(sizes[-12:])],
        scope="All files changed since the pinned baseline and current untracked files; later closure receipts are small JSON documents."
    ))
    pins = {
        "root_mathematics": ROOT + "reviewed-mathematics-freeze-v1.json",
        "root_adjudication": ROOT + "mathematical-adjudication-v1.md",
        "full_coverage": ROOT + "complete-receiver-coverage-v1.json",
        "local_debt": ROOT + "local-debt-lifecycle-v1.json",
        "residual_handoff": ROOT + "residual-handoff-v1.json",
        "protected_effort": ROOT + "paper-execution-effort-reconciliation-v1.json",
        "publication": "theory380-scoped-math-publication-v1.json",
        "search": "theory380-search-current-v1.json",
        "manual": "theory380-search-manual-v1.md",
        "checked_services": "atlas-deltas/theory380/checked-source-services-v1.json",
        "source_context": "theory380-source-context-manifest-v1.json",
        "works": "theory380-work-evidence-manifest-v1.json",
        "halo": "halo-deltas/theory380/manifest.json",
        "trajectory": "campaign-code/theory380/trajectory/manifest-v1.json",
        "successor": SUCCESSOR,
    }
    result = dict(
        schema="Theory380CampaignValidation-v1", status="PASS-WITH-EXPLICIT-GUARDS",
        baseline_commit=BASE, automatic_promotions=0,
        actual_checks=[pin(path) for path in receipts],
        all_individual_artifacts_under100MB=True, final_size_check=size_receipt,
        current_library=604, current_scoped=359, current_pending=245,
        scoped_records=25, new_checked_services=9, checked_services_total=24,
        native_rules=427, native_interfaces=439, native_runtime_unchanged=True,
        hard_gates_open=15, ledger_events=1732, broad_parents_pending=63,
        successor_facets=557, successor_bindings=2298, successor_contexts=5307,
        source_actions=46, historical_completed_local_bindings=86,
        broad_parent_closures=0, new_whole_binding_closures=0,
        new_scoped_completed_clauses=25, paper_execution_fraction="8/23",
        public_runtime_invocations=read("campaign-code/theory380/review-runtime/review-v1.json")["actual_public_invocations"], literal_manual_commands=manual["literal_fenced_commands"], total_new_service_public_calls=89,
        native_manual_retry="Literal current native interface recipe validated through the explicit policy view; interface discovery is not payload execution.",
        mathematical_authority="Root-scoped written/source/computational claims with independent reconstruction; no new Lean proof and no automatic promotion.",
        recurring_lanes=dict(
            blind_halo="Fresh four-client sentinels before corpus exposure.",
            conditioned_halo="Actual receiver passes; fifteen gates remain open.",
            corpus="Fresh exact-source, atlas-adapter and orthogonal/surprise roles; read-only mirror.",
            skeptical_review="Three mathematical reviews plus runtime/publication review; append-only corrections admitted.",
            trajectory="32 canonical cases,64 symbolic traces,two equal-checker-budget orders; no trained ranking gain.",
            intentional_noops="No unchanged empty-given native-selector replay; fifteen old services retained without unrelated replay.",
            deferred="New Lean formalization and learned/RL training not justified by this scope/readiness; original missing geometric/analytic/native producers persist."
        ),
        training_ESS=0, readiness_gate=False,
        actual_clean_tree_required=True, **{key: pin(path) for key, path in pins.items()}
    )
    ref = put("theory380-validation-v1.json", result)
    print(json.dumps(dict(status=result["status"], validation=ref)))


def prepare_closure():
    verified_validation()
    commits = git("rev-list", "--reverse", BASE + "..HEAD").splitlines()
    assert len(commits) >= 3, "Opening, mathematical evidence and publication commits required"
    closure = put("theory380-closure-v1.json", dict(
        schema="Theory380CampaignClosureGate-v1",
        status="Validated scope complete by enclosing synthesis commit; actual clean observation still required",
        adjudicated_by="root", validation=pin("theory380-validation-v1.json"),
        full_successor=pin(SUCCESSOR),
        successor_instructions=pin("next-campaign-after-theory380.md"),
        synthesis=pin("theory380-synthesis-v1.md"),
        semantic_phase_commits=commits, all_broad_original_parents_pending=True,
        complete_by_enclosing_synthesis_commit=True,
        actual_commit_and_clean_check_pending=True, automatic_promotions=0
    ))
    manifest = read("discovery-frontier/manifest-v40.json")
    manifest.update(
        schema="ResearchFrontierManifest-v41",
        parent_manifest=pin("discovery-frontier/manifest-v40.json"),
        status="Validated Theory380 closure; actual synthesis commit and clean observation pending",
        event_count=1732, event_prefix=pin("discovery-frontier/commitments-v1.jsonl"),
        executed_scope=pin("campaign-code/theory380/executed-scope-v1.json"),
        successor=pin(SUCCESSOR), new_completed_scoped_clauses=25,
        closure=closure, complete_campaign_claimed=False,
        closure_validation=pin("theory380-validation-v1.json")
    )
    manifest_pin = put("discovery-frontier/manifest-v41.json", manifest)
    pointer = read("research-frontier-current.json")
    current = {
        "active_execution_scope": "campaign-code/theory380/executed-scope-v1.json",
        "active_publication": "theory380-scoped-math-publication-v1.json",
        "checked_source_services": "atlas-deltas/theory380/checked-source-services-v1.json",
        "commitment_scope": SUCCESSOR,
        "complete_new_discovery_frontier": "theory380-discovery-backlog-v1.json",
        "current_blind_adjudication": "campaign-code/theory380/blind/root-adjudication-v1.json",
        "current_local_debt_lifecycle": ROOT + "local-debt-lifecycle-v1.json",
        "current_manual": "theory380-search-manual-v1.md",
        "current_receiver_coverage": ROOT + "complete-receiver-coverage-v1.json",
        "current_residual_handoff": ROOT + "residual-handoff-v1.json",
        "current_trajectory": "campaign-code/theory380/trajectory/manifest-v1.json",
        "final_root_adjudication": "theory380-commitment-adjudication-v1.json",
        "operational_search": "theory380-search-current-v1.json",
        "protected_effort": ROOT + "paper-execution-effort-reconciliation-v1.json",
        "scope": "next-campaign-after-theory380.md",
        "current_synthesis": "theory380-synthesis-v1.md",
        "current_validation": "theory380-validation-v1.json",
        "current_manual_validation": MANUAL_REVIEW,
    }
    pointer.update({key: pin(path) for key, path in current.items()})
    pointer.update(
        frontier_manifest=manifest_pin, campaign_closure=closure,
        active_campaign_status="validated-awaiting-clean-closure",
        status="Theory380 scope validated and full successor conserved; enclosing synthesis commit and actual clean observation finish the campaign.",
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
    path = "campaign-code/theory380/actual-clean-closure-v1.json"
    assert not (R / path).exists()
    receipt = put(path, dict(
        schema="ActualCleanCampaignClosure-v1", campaign=380,
        clean_tree=True, status_porcelain=status, synthesis_commit=head,
        observed_utc=datetime.now(timezone.utc).isoformat(),
        validation=pin("theory380-validation-v1.json"),
        closure=pin("theory380-closure-v1.json"), complete_successor=pin(SUCCESSOR),
        next_campaign_unopened=True, automatic_promotions=0
    ))
    pointer = read("research-frontier-current.json")
    pointer.update(
        active_campaign_status="actual-clean-closed",
        status="Theory380 actual clean synthesis observed; enclosing documentary receipt commit and final clean check finish the requested campaign. Theory381 remains unopened.",
        actual_clean_closure=receipt, actual_Theory380_clean_closure=receipt,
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
