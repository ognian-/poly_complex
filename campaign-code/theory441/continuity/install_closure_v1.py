#!/usr/bin/env python3
"""Root-only installation of the reviewed exact four-event Theory441 suffix.

Default is read-only verification. Root supplies --install only after the actual
root closure plan, independent closure review and final-v2 runtime review pass.
The established segmented-ledger installer preserves all historical segments.
"""
from hashlib import sha256
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from detour_gate_v1 import (ACTIVE, OPENING_COUNT, all_pins, check, contained,
                           decode, encode, load_canonical, need, read_pin)
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, root_lock, install

BASE = "campaign-code/theory441/"
OUTPUT = BASE + "root/closure-installation-v1.json"


def pin(name):
    raw = contained(ROOT, name).read_bytes()
    return {"path": name, "bytes": len(raw), "sha256": sha256(raw).hexdigest()}


def load(name):
    return decode(contained(ROOT, name).read_bytes())


def exact_count(value, expected, label):
    need(type(value) is int and value == expected, "Wrong exact " + label)


def verify_review(review, expected, label, overlay=None):
    need(type(review.get("status")) is str and review["status"].startswith("PASS"), label + " must pass")
    exact_count(review.get("automatic_promotions"), 0, label + " promotions")
    all_pins(ROOT, review, overlay)
    for key, value in expected.items():
        if type(value) is int:
            exact_count(review.get(key), value, label + " " + key)
        else:
            need(review.get(key) == value, "Wrong " + label + " " + key)


def run(stage_path, coverage_path, runtime_path, do_install=False):
    captured = {name: pin(name) for name in [stage_path, coverage_path, runtime_path]}
    stage, coverage, runtime = (load(name) for name in [stage_path, coverage_path, runtime_path])
    need(stage.get("schema") == "Theory441ClosureStaging-v1" and
         stage.get("status") == "STAGED-CLOSURE-GATE-PASS", "Actual staged gate PASS required")
    staged_prefix = stage["staged_publication_directory"] + "/"
    staged_overlay = {ref["path"][len(staged_prefix):]: read_pin(ROOT, ref)
                      for ref in stage["artifacts"] if ref["path"].startswith(staged_prefix)}
    need(staged_overlay and all(name.startswith("discovery-frontier/commitment-segments/")
                               for name in staged_overlay), "Invalid staged canonical outputs")
    all_pins(ROOT, stage, staged_overlay)
    for key, value in {"registration_count": 0, "change_count": 1, "actual_attempt_count": 3,
                       "pending": 278, "active_unfinished": 3, "deferred": 275,
                       "inherited_watched": 275, "conserved_watched": 275, "installed_events": 0,
                       "automatic_promotions": 0}.items():
        exact_count(stage.get(key), value, "stage " + key)
    plan = decode(read_pin(ROOT, stage["root_plan"]))
    need(stage["root_plan"]["path"].startswith(BASE + "root/"), "Closure plan must be root-owned")
    need(plan.get("schema") == "Theory441DetourClosureRootPlan-v1" and
         plan.get("adjudicated_by") == "root" and plan.get("approved") is True and
         plan.get("template_only") is False, "Explicit root closure approval required")
    exact_count(plan.get("automatic_promotions"), 0, "root plan promotions")
    all_pins(ROOT, plan)
    opening = load(BASE + "continuity/execution-scope-v1.json")
    need(stage["baseline_manifest"] == opening["opening_prefix"]["manifest"], "Wrong reviewed6073-event baseline")
    need(stage["root_plan"] in coverage.get("input_pins", []) and captured[stage_path] in coverage.get("input_pins", []),
         "Independent closure review must bind actual stage and root plan")
    verify_review(coverage, {"events": 6077, "commitments": 492, "closed": 214, "pending": 278,
                            "active": 3, "deferred": 275, "facets": 19, "new_change_sequence": 6074,
                            "new_partial_attempts": [6075, 6076, 6077], "new_registrations": 0,
                            "new_parent_closures": 0, "deferred_execution_credit": 0}, "closure review", staged_overlay)
    need(coverage.get("root_installation_permitted_within_authorized_campaign") is True,
         "Independent closure review has not permitted root installation")
    verify_review(runtime, {"configuration": pin("theory440-search-current-v2.json"),
                           "manual": pin("theory440-search-manual-v2.md")}, "final runtime review")
    suffix_path = str(Path(stage_path).parent / "events.jsonl")
    suffix_raw = contained(ROOT, suffix_path).read_bytes()
    suffix = [decode(line) for line in suffix_raw.splitlines()]
    need(len(suffix) == 4 and [event.get("sequence") for event in suffix] == [6074, 6075, 6076, 6077],
         "Exactly four consecutive closure events required")
    need(suffix[0].get("event") == "change" and
         all(event.get("event") == "attempt" and event.get("outcome") == "partial" for event in suffix[1:]) and
         {event.get("commitment_id") for event in suffix[1:]} == ACTIVE,
         "Exactly one producer change and three retained partial attempts required")
    for sequence, event in enumerate(suffix, 6074):
        exact_count(event.get("sequence"), sequence, "suffix sequence")
        exact_count(event.get("automatic_promotions"), 0, "suffix promotions")
    canonical, cache, before = load_canonical()
    with root_lock(ROOT) as lock:
        current = LedgerSnapshot(ROOT)
        need(current.manifest_ref == stage["baseline_manifest"], "Current canonical manifest differs from reviewed opening")
        exact_count(current.manifest["logical"]["events"], OPENING_COUNT, "current event count")
        old_items = canonical.project(list(current.iter_events()))
        exact_count(len(old_items), 492, "current commitments")
        exact_count(sum(v["status"] == "closed" for v in old_items.values()), 214, "current closed")
        proposed = prepare_append(current, suffix_raw)
        need(proposed.manifest_ref == stage["proposed_manifest"], "Reconstructed append differs from reviewed proposal")
        for name, raw in proposed.outputs.items():
            need(contained(ROOT, stage["staged_publication_directory"] + "/" + name).read_bytes() == raw,
                 "Staged canonical append output changed")
        executed = decode(read_pin(ROOT, stage["executed_scope"]))
        gate = check(ROOT, executed, proposed.snapshot, "closure", canonical=canonical)
        need(gate["status"].startswith("PASS"), "Recomputed closure gate did not pass")
        items = canonical.project(list(proposed.snapshot.iter_events()))
        exact_count(len(items), 492, "proposed commitments")
        exact_count(sum(v["status"] == "closed" for v in items.values()), 214, "proposed closed")
        exact_count(sum(v["status"] != "closed" for v in items.values()), 278, "proposed pending")
        need(cache.trail(cache.CHECKER) == before, "Canonical checker changed")
        need(all(pin(name) == ref for name, ref in captured.items()), "Reviewed inputs changed")
        all_pins(ROOT, plan)
        need(not contained(ROOT, OUTPUT).exists(), "Installation receipt already exists; do not replay installation")
        if not do_install:
            proposed.snapshot.finish()
            return {"status": "ROOT-INSTALLATION-READY", "events": 6077, "suffix_events": 4,
                    "commitments": 492, "closed": 214, "pending": 278, "active": 3, "deferred": 275,
                    "installed_events": 0, "automatic_promotions": 0}
        result = install(proposed, lock)
    output = {"schema": "Theory441RootClosureInstallation-v1", "status": result["status"],
              "adjudicated_by": "root", "stage": captured[stage_path], "root_plan": stage["root_plan"],
              "coverage_review": captured[coverage_path], "final_runtime_review": captured[runtime_path],
              "implementation": pin(str(Path(__file__).relative_to(ROOT))), "installation": result,
              "event_count": 6077, "commitments": 492, "closed": 214, "pending": 278,
              "active": 3, "deferred": 275, "new_change_sequence": 6074,
              "new_partial_attempts": [6075, 6076, 6077], "new_registrations": 0,
              "full_frontier_executed": False, "user_paper_acceptance": False,
              "deferred_execution_credit": 0, "automatic_promotions": 0}
    target = contained(ROOT, OUTPUT)
    with target.open("xb") as stream:
        stream.write(encode(output))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--stage", default=BASE + "continuity/staged-v1/staging-manifest.json")
    parser.add_argument("--coverage-review", required=True)
    parser.add_argument("--runtime-review", required=True)
    parser.add_argument("--install", action="store_true", help="Root-only canonical installation after all actual reviews")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.stage, args.coverage_review, args.runtime_review, args.install), indent=2))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(2, str(error) + "\n")
