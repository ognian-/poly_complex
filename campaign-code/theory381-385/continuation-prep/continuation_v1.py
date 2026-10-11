"""Read-only continuation planning and compact inventory preparation.

This helper never opens a campaign, mutates the ledger, adjudicates mathematics,
changes a current alias, commits, pushes, or completes the enclosing goal.
Root runs capture only after the preceding documentary closure is committed.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import importlib.util
import json
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CAP = 100_000_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode() + b"\n"


def pin(root, path):
    root = Path(root).resolve()
    target = (root / path).resolve()
    require(target.is_relative_to(root), "Uncontained repository path")
    raw = target.read_bytes()
    return dict(path=str(target.relative_to(root)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def read_pin(root, reference):
    require(pin(root, reference["path"]) == {k: reference[k] for k in
            ("path", "bytes", "sha256")}, "Evidence pin changed: " + reference["path"])
    return json.loads((Path(root) / reference["path"]).read_bytes())


def dependency_modules():
    """Load the reviewed, campaign-agnostic 381 reader/builder at exact bytes."""
    dependencies = json.loads((HERE / "dependencies-v1.json").read_bytes())
    loaded = {}
    for name in ("read_successor_inventory_draft_v1", "build_successor_inventory_draft_v1"):
        ref = dependencies[name]
        require(pin(ROOT, ref["path"]) == ref, "Continuation dependency changed")
        spec = importlib.util.spec_from_file_location(name, ROOT / ref["path"])
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        loaded[name] = module
    return loaded


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True).stdout.strip()


def inspect_predecessor(root, campaign):
    """Derive a small draft from actual clean closure; no filesystem writes."""
    root = Path(root).resolve()
    require(type(campaign) is int and 382 <= campaign <= 385,
            "This continuation belongs to the existing Theory381–385 goal")
    previous = campaign - 1
    pointer_pin = pin(root, "research-frontier-current.json")
    pointer = read_pin(root, pointer_pin)
    require(pointer.get("active_campaign") == previous and
            pointer.get("active_campaign_status") == "actual-clean-closed",
            "The immediately preceding campaign lacks actual clean closure")
    require(pointer.get("goal_complete") is False and
            pointer.get("goal_scope_achieved") is False,
            "Intermediate closure must retain the enclosing active goal")
    goal_pin = pointer["enclosing_five_campaign_goal"]
    require(goal_pin["path"] == "theory381-385-goal-v1.json",
            "A different enclosing goal cannot be substituted")
    read_pin(root, goal_pin)
    receipt_pin = pointer["actual_clean_closure"]
    receipt = read_pin(root, receipt_pin)
    require(receipt.get("campaign") == previous and receipt.get("clean_tree") is True
            and receipt.get("status_porcelain") == "" and
            receipt.get("automatic_promotions") == 0,
            "Invalid actual-clean-closure receipt")
    require(receipt.get("next_campaign_unopened") is True,
            "Successor was already opened")
    require(not git(root, "status", "--porcelain", "--untracked-files=all"),
            "Capture requires the actual clean tree before new campaign writes")
    head = git(root, "rev-parse", "HEAD")
    git(root, "merge-base", "--is-ancestor", receipt["synthesis_commit"], head)
    committed = subprocess.run(["git", "-C", str(root), "show",
        "HEAD:" + receipt_pin["path"]], check=True, stdout=subprocess.PIPE).stdout
    require(sha256(committed).hexdigest() == receipt_pin["sha256"],
            "Actual closure receipt is not committed at this clean HEAD")
    scope_pin = receipt["complete_successor"]
    require(pointer["commitment_scope"] == scope_pin, "Current successor pin differs")
    scope = read_pin(root, scope_pin)
    require(scope_pin["bytes"] < CAP, "Complete predecessor scope exceeds byte cap")
    view = read_pin(root, scope["operative_binding_view"])
    lifecycle = read_pin(root, scope["local_debt_lifecycle"])
    require(view["local_lifecycle"] == scope["local_debt_lifecycle"],
            "Operative view/lifecycle mismatch")
    pairs = {tuple(pair) for pair in view["operative_pairs"]}
    done = {tuple(pair) for pair in view["completed_local_pairs"]}
    require(len(pairs) == len(view["operative_pairs"]) and not pairs & done and
            pairs | done == {tuple(pair) for pair in view["all_historical_pairs"]},
            "Invalid operative/completed partition")
    require(done == {(r["commitment_id"], r["facet_id"])
                     for r in lifecycle["completed_bindings"]}, "Completed inputs differ")
    questions = scope["questions"]
    parent_ids = {q["commitment_id"] for q in questions}
    require(len(parent_ids) == len(questions) and
            parent_ids == set(scope["carried_commitment_ids"]) ==
            set(scope["must_attempt_commitment_ids"]), "Incomplete parent conservation")
    publication_pin = pointer["active_publication"]
    publication = read_pin(root, publication_pin)
    require(publication.get("automatic_promotions") == 0, "Publication authority mismatch")
    registry = read_pin(root, publication["checked_service_registry"])
    require(len(registry["services"]) == publication["total_checked_services"],
            "Publication/service count mismatch")
    work_pin = pin(root, f"theory{previous}-work-evidence-manifest-v1.json")
    works = read_pin(root, work_pin)
    require(works["publication"] == publication_pin, "Work publication mismatch")
    numbers = []
    for work in works["works"]:
        read = pin(root, work["path"])
        require(read == work, "Work record changed")
        match = re.fullmatch(r"work-([0-9]+)\.md", work["path"])
        require(match is not None, "Unrecognized work record path")
        numbers.append(int(match[1]))
    require(numbers and len(numbers) == len(set(numbers)), "Missing/duplicate work numbers")
    first_work = max(numbers) + 1
    require(not (root / f"work-{first_work}.md").exists(), "Next work number is already used")
    coverage_pin = pointer["current_receiver_coverage"]
    coverage = read_pin(root, coverage_pin)
    require(coverage.get("root_adjudicated") is True and coverage.get("automatic_promotions") == 0,
            "Current coverage lacks root authority")
    indexed = {(r["commitment_id"], r["facet_id"]): r for r in coverage["rows"]}
    require(len(indexed) == len(coverage["rows"]) and pairs <= indexed.keys(),
            "A surviving binding lacks the latest actual receiver pass")
    for pair in pairs:
        row = indexed[pair]
        require(row.get("primary_binding_pass") and row.get("primary_facet_pass") and
                row.get("review_qualifications") and row.get("current_residual") is not None,
                "Latest pass/review/residual absent for " + str(pair))
    bundle_ref_path = f"campaign-code/theory{previous}/continuity-prep/bundle-pin-v1.json"
    bundle_pin = json.loads((root / bundle_ref_path).read_bytes())
    bundle = read_pin(root, bundle_pin)
    first_assignment = read_pin(root, next(iter(bundle["assignments"].values())))
    residual_pin = scope[f"theory{previous}_precise_existing_binding_residual_handoff"]
    portfolio_pin = scope[f"root_theory{previous}_successor_test_portfolio"]
    current_docs = dict(latest_complete_coverage=coverage_pin,
        latest_residual_decisions=residual_pin,
        latest_residual_handoff=pointer["current_residual_handoff"],
        latest_scoped_records=publication["records"],
        latest_successor_test_portfolio=portfolio_pin)
    for ref in current_docs.values():
        read_pin(root, ref)
    ledger_pin = pin(root, "discovery-frontier/commitments-v1.jsonl")
    ledger = (root / ledger_pin["path"]).read_bytes()
    require(not ledger or ledger.endswith(b"\n"), "Ledger lacks final newline")
    manifest_pin = pointer["frontier_manifest"]
    manifest = read_pin(root, manifest_pin)
    require(manifest.get("event_count") == len(ledger.splitlines()) and
            manifest.get("event_prefix") == ledger_pin and
            manifest.get("successor") == scope_pin and
            scope["opening_event_count"] == len(ledger.splitlines()) and
            scope["opening_prefix"] == {k: ledger_pin[k] for k in ("bytes", "sha256")},
            "Closure, successor and actual ledger prefix differ")
    match = re.fullmatch(r"discovery-frontier/manifest-v([0-9]+)\.json", manifest_pin["path"])
    require(match is not None, "Unrecognized frontier manifest")
    next_manifest = int(match[1]) + 1
    require(not (root / f"discovery-frontier/manifest-v{next_manifest}.json").exists(),
            "Next frontier manifest number already exists")
    counts = dict(parents=len(questions), facets=len({f for _, f in pairs}),
        bindings=len(pairs), completed_inputs=len(done),
        contexts=sum(len(q["current_facet_receiver_interpretations"]) for q in questions),
        source_actions=sum(len(q.get("accepted_pending_source_actions_from_theory368", []))
                           for q in questions),
        new_prior_scoped_clauses=lifecycle["new_completed_scoped_clauses"])
    require(publication["scoped_mathematical_records"] == counts["new_prior_scoped_clauses"],
            "New scoped-clause count differs from previous publication")
    read_pin(root, receipt["validation"])
    read_pin(root, receipt["closure"])
    require(pin(root, "research-frontier-current.json") == pointer_pin and
            git(root, "rev-parse", "HEAD") == head and
            not git(root, "status", "--porcelain", "--untracked-files=all"),
            "Repository changed while capturing predecessor")
    return dict(schema="ConsecutiveCampaignPreparation-v1", campaign=campaign,
        previous_campaign=previous, automatic_promotions=0, root_opening_required=True,
        successor_opened=False, goal_complete=False, enclosing_goal=goal_pin,
        five_campaign_ordinal=campaign-380, repository_commit=head,
        actual_predecessor_closure=receipt_pin, predecessor_pointer=pointer_pin,
        complete_predecessor_scope=scope_pin, previous_bundle=bundle_pin,
        ledger_prefix=ledger_pin, ledger_events=len(ledger.splitlines()), counts=counts,
        previous_publication=publication_pin, previous_work_manifest=work_pin,
        first_work_number=first_work, previous_checked_service_count=len(registry["services"]),
        checked_service_prefix=publication["checked_service_registry"],
        previous_frontier_manifest=manifest_pin, next_manifest_version=next_manifest,
        current_manual=pointer["current_manual"], current_search=pointer["operational_search"],
        inventory_spec=dict(campaign=campaign, predecessor_scope=scope_pin,
            execution_scope=scope_pin, previous_inventory=bundle["inventory"],
            ownership_crosswalk=first_assignment["assignment_crosswalk"],
            current_adjudication_documents=current_docs),
        opening_overlay=dict(campaign=campaign, root_adopted=False,
            opening_event_count=len(ledger.splitlines()),
            opening_prefix={k:ledger_pin[k] for k in ("bytes", "sha256")},
            full_question_scope=scope_pin, goal_complete=False,
            actual_research_review_publication_and_closure_required=True),
        blind_lane="Fresh four-client blind packet must freeze before expected conclusions or corpus",
        paper_execution="At least one quarter of substantive effort; root declares and reconciles tasks")


def write_new(path, value):
    raw = canonical(value)
    require(len(raw) < CAP, "Artifact exceeds strict GitHub byte cap")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)


def prepare(root, campaign, output_dir):
    draft = inspect_predecessor(root, campaign)
    root = Path(root).resolve()
    out = Path(output_dir).resolve()
    require(out.is_relative_to(root / "campaign-code" / f"theory{campaign}") and
            not out.exists(), "Use a new directory inside the proposed campaign")
    modules = dependency_modules()
    out.mkdir(parents=True)
    write_new(out / "predecessor-capture-v1.json", draft)
    bundle_pin = modules["build_successor_inventory_draft_v1"].build_inventory(
        **draft["inventory_spec"], output_dir=out / "generated", repo_root=root)
    write_new(out / "bundle-pin-v1.json", bundle_pin)
    descriptor = dict(schema="CurrentCampaignInventoryAdapter-v1", campaign=campaign,
        previous_campaign=campaign-1, bundle=bundle_pin,
        capture=pin(root, str((out / "predecessor-capture-v1.json").relative_to(root))),
        root_adjudicated=False, automatic_promotions=0)
    write_new(out / "adapter-input-v1.json", descriptor)
    return dict(status="DRAFT-PREPARED-NOT-OPENED", campaign=campaign,
                output=str(out.relative_to(root)), counts=draft["counts"],
                goal_complete=False, automatic_promotions=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", type=int, required=True)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path,
        help="Omit for read-only capture to stdout; a new directory prepares inventory drafts")
    args = parser.parse_args()
    try:
        result = (prepare(args.repo_root, args.campaign, args.output_dir)
                  if args.output_dir else inspect_predecessor(args.repo_root, args.campaign))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(2, "REFUSED: " + str(exc) + "\n")
    print(json.dumps(result, sort_keys=True, ensure_ascii=False))
