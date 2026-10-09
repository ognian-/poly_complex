"""Persistent research commitments and scope coverage; no mathematical promotion.

Historical frontier outcomes remain immutable. This layer prevents an accepted
question from disappearing when a campaign selects its execution order.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from os.path import abspath
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
EVENTS = "discovery-frontier/commitments-v1.jsonl"
SCOPE = "planning/after-theory356/scope-v2.json"
EVIDENCE_ADDRESS_QUALIFICATIONS = "discovery-frontier/evidence-address-qualifications-v1.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_events(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def check_ref(root, ref):
    root_path = root.resolve()
    literal_path = Path(abspath(root_path / ref["path"]))
    path = (root_path / ref["path"]).resolve()
    if not (literal_path.is_relative_to(root_path) and path.is_relative_to(root_path)):
        # A historical source name may be qualified to identical frozen bytes
        # inside this repository. Never read the external path or fall back to
        # it. The literal original pin and contained witness are both required.
        qualification_literal = Path(abspath(root_path / EVIDENCE_ADDRESS_QUALIFICATIONS))
        qualifications = (root_path / EVIDENCE_ADDRESS_QUALIFICATIONS).resolve()
        require(qualification_literal.is_relative_to(root_path) and
                qualifications.is_relative_to(root_path) and qualifications.is_file(),
                "evidence outside repository")
        registry = json.loads(qualifications.read_text())
        require(registry.get("schema") == "ResearchEvidenceAddressQualifications-v1" and
                registry.get("adjudicated_by") == "root" and
                type(registry.get("automatic_promotions")) is int and
                registry["automatic_promotions"] == 0,
                "unreviewed evidence address qualification")
        entries = registry.get("entries")
        require(type(entries) is list and all(type(row) is dict for row in entries),
                "malformed evidence address qualification")
        matches = [row for row in entries
                   if row.get("original_evidence_ref") == ref]
        require(len(matches) == 1 and not ref.get("commit") and
                type(ref.get("bytes")) is int and ref["bytes"] >= 0,
                "unqualified evidence outside repository")
        witness = matches[0]["repository_witness"]
        require(type(witness) is dict, "malformed qualified witness")
        witness_literal = Path(abspath(root_path / witness["path"]))
        witness_path = (root_path / witness["path"]).resolve()
        require(witness_literal.is_relative_to(root_path) and
                witness_path.is_relative_to(root_path) and witness_path.is_file() and
                not witness.get("commit"), "qualified witness outside repository or missing")
        require(witness.get("sha256") == ref["sha256"] and
                type(witness.get("bytes")) is int and witness["bytes"] >= 0 and
                witness_path.stat().st_size == witness["bytes"] and
                ref["bytes"] == witness["bytes"],
                "qualified witness differs from original pin")
        check_ref(root, witness)
        return
    if ref.get("commit"):
        raw = subprocess.check_output(["git", "show", ref["commit"] + ":" + ref["path"]], cwd=root)
    else:
        require(path.is_file(), "missing evidence: " + ref["path"])
        raw = path.read_bytes()
    require(sha256(raw).hexdigest() == ref["sha256"], "changed evidence: " + ref["path"])


def project(events, root=None):
    """Only an explicit root-adjudicated answer closes its exact question."""
    items = {}

    def changed(event, changes):
        for key in ("lines", "inputs", "commitment_ids"):
            require(isinstance(changes.get(key), list), "missing change declaration: " + key)
        require(set(changes["commitment_ids"]) <= set(items), "change names unknown commitment")
        for cid, item in items.items():
            if item["status"] == "closed":
                continue
            affected = (set(item["watch_lines"]).intersection(changes["lines"]) or
                        ("all-lines" in item["watch_lines"] and
                         (changes["lines"] or changes["inputs"])) or
                        set(item["watch_inputs"]).intersection(changes["inputs"]) or
                        set(item["dependencies"]).intersection(changes["commitment_ids"]) or
                        cid in changes["commitment_ids"])
            if affected:
                item["revisit_after"] = event["sequence"]

    for sequence, event in enumerate(events, 1):
        require(event.get("sequence") == sequence, "nonconsecutive commitment events")
        require(event.get("schema") == "ResearchCommitmentEvent-v1", "unknown schema")
        require(type(event.get("automatic_promotions")) is int and
                event["automatic_promotions"] == 0, "automatic promotion forbidden")
        kind = event["event"]
        if kind == "change":
            require(event.get("scope_id") and event.get("reason") and event.get("evidence"),
                    "change requires scope, reason and actual evidence")
            if root is not None:
                for ref in event["evidence"]:
                    check_ref(root, ref)
            changed(event, event["changes"])
            continue
        cid = event["commitment_id"]
        if kind == "register":
            require(cid not in items, "duplicate commitment: " + cid)
            for key in ("question", "next_action", "completion_test", "lines", "origin"):
                require(bool(event.get(key)), "missing " + key + ": " + cid)
            require(event.get("status") in {"pending", "partial"}, "registration must stay open")
            require(isinstance(event.get("dependencies"), list), "missing dependencies")
            require(isinstance(event.get("watch_lines"), list) and event["watch_lines"],
                    "missing cross-lineage watch")
            require(isinstance(event.get("watch_inputs"), list) and event["watch_inputs"],
                    "missing producer/capability watch")
            if root is not None:
                for ref in event["origin"]:
                    check_ref(root, ref)
            items[cid] = {**event, "attempts": [], "status": event["status"],
                          "revisit_after": sequence}
        elif kind == "attempt":
            require(cid in items and items[cid]["status"] != "closed", "attempt of absent/closed question")
            require(event.get("outcome") in {"partial", "blocked", "closed"}, "invalid attempt outcome")
            for key in ("scope_id", "question_addressed", "result", "evidence", "next_action",
                        "atlas_disposition", "revisit_triggers"):
                require(bool(event.get(key)), "missing attempt " + key + ": " + cid)
            require(event["question_addressed"] == items[cid]["question"],
                    "smaller question cannot discharge parent: " + cid)
            require(event["atlas_disposition"].get("status") in
                    {"published", "candidate", "bounded-obstruction", "unchanged"},
                    "missing honest atlas disposition")
            if event["atlas_disposition"]["status"] == "unchanged":
                require(bool(event["atlas_disposition"].get("reason")), "unexplained unchanged atlas")
            if event["outcome"] == "blocked":
                require(bool(event.get("blocking_commitment_ids")), "blocked without producer obligations")
            if event["outcome"] == "closed":
                require(event.get("adjudicated_by") == "root", "closure requires root adjudication")
                require(event.get("completion_test_addressed") == items[cid]["completion_test"],
                        "closure did not address original completion test")
                require("residual_commitment_ids" in event, "closure requires explicit residual handoff")
            if root is not None:
                for ref in event["evidence"]:
                    check_ref(root, ref)
            items[cid]["attempts"].append(event)
            items[cid]["status"] = "closed" if event["outcome"] == "closed" else "partial"
            items[cid]["next_action"] = event["next_action"]
            # Even a no-change declaration makes the cross-lineage review explicit.
            changed(event, event["changes"])
            # Its own probe covers changes it just introduced to this question.
            items[cid]["revisit_after"] = min(items[cid]["revisit_after"], sequence - 1)
        elif kind == "reopen":
            require(cid in items and items[cid]["status"] == "closed", "reopen requires closed question")
            require(event.get("reason") and event.get("next_action"), "missing reopening reason/action")
            items[cid]["status"] = "pending"
            items[cid]["next_action"] = event["next_action"]
            items[cid]["revisit_after"] = sequence
        else:
            raise ValueError("unknown event: " + kind)
    for cid, item in items.items():
        for dependency in item["dependencies"]:
            require(dependency in items and dependency != cid, "unregistered dependency: " + cid)
        for attempt in item["attempts"]:
            for residual in attempt.get("residual_commitment_ids", []):
                require(residual in items and residual != cid, "unregistered residual: " + cid)
            for blocker in attempt.get("blocking_commitment_ids", []):
                require(blocker in items and blocker != cid, "unregistered blocker: " + cid)
    return items


def validate_scope(events, scope, raw=None):
    require(scope.get("schema") == "ResearchCommitmentScope-v1", "unknown scope schema")
    require(type(scope.get("automatic_promotions")) is int and scope["automatic_promotions"] == 0,
            "scope automatic promotion forbidden")
    count = scope["opening_event_count"]
    require(0 < count <= len(events), "invalid opening event prefix")
    opening = project(events[:count])
    expected = {cid for cid, item in opening.items() if item["status"] != "closed"}
    carried = scope["carried_commitment_ids"]
    required = scope["must_attempt_commitment_ids"]
    require(len(carried) == len(set(carried)) and set(carried) == expected,
            "successor dropped or invented opening commitments")
    require(len(required) == len(set(required)) and set(required) == expected,
            "all unfinished commitments require a substantive next-scope pass")
    batches = [cid for batch in scope["execution_batches"] for cid in batch["commitment_ids"]]
    require(set(batches) == expected, "execution batches omit a commitment")
    require(scope.get("primary_deliverable") == "searchable typed atlas", "atlas must remain primary")
    if raw is not None:
        pin = scope["opening_prefix"]
        prefix = raw[:pin["bytes"]]
        require(sha256(prefix).hexdigest() == pin["sha256"], "opening evidence rewritten")
        require(prefix.endswith(b"\n") and len(prefix.splitlines()) == count, "invalid prefix boundary")
    return opening


def validate_historical_frontier(root):
    """Policy maintenance must not rewrite or invalidate frozen math evidence."""
    current = json.loads((root / "discovery-frontier/manifest-v2.json").read_text())
    check_ref(root, current["parent_manifest"])
    parent = json.loads((root / current["parent_manifest"]["path"]).read_text())
    check_ref(root, parent["event_prefix"])
    mutable_policies = {"AGENTS.md", "mechanism-discovery-protocol.md",
                        "search-current.json", "search-manual.md"}
    for ref in parent["frozen_baseline_pins"]:
        if ref["path"] in mutable_policies:
            raw = subprocess.check_output(["git", "show", parent["baseline_commit"] +
                                           ":" + ref["path"]], cwd=root)
            require(sha256(raw).hexdigest() == ref["sha256"], "changed baseline policy")
        else:
            check_ref(root, ref)
    for ref in current["pins"]:
        check_ref(root, ref)


def closure_check(events, scope, root=None, changed_lines=()):
    opening = validate_scope(events, scope)
    current = project(events, root)
    recent = events[scope["opening_event_count"]:]
    done = {e["commitment_id"] for e in recent if e["event"] == "attempt" and
            e["scope_id"] == scope["scope_id"] and
            e["sequence"] > current[e["commitment_id"]]["revisit_after"]}
    newly_opened = {e["commitment_id"] for e in recent if e["event"] in {"register", "reopen"}}
    required = set(scope["must_attempt_commitment_ids"]) | newly_opened
    missing = sorted(required - done)
    require(not missing, "unattempted commitments: " + ", ".join(missing))
    recorded_changes = {line for event in recent if event["event"] in {"change", "attempt"}
                        for line in event["changes"]["lines"]}
    require(set(changed_lines) <= recorded_changes, "unrecorded changed lineage")
    require(scope.get("closure_evidence"), "missing actual search/literature/atlas execution evidence")
    for lane in ("prospective_search", "source_mechanisms", "atlas_publication", "successor_scope"):
        require(scope["closure_evidence"].get(lane), "missing execution evidence: " + lane)
        if root is not None:
            for ref in scope["closure_evidence"][lane]:
                check_ref(root, ref)
    pending = sorted(cid for cid, item in current.items() if item["status"] != "closed")
    if root is not None:
        successor_ref = scope["closure_evidence"]["successor_scope"]
        require(len(successor_ref) == 1, "require one complete successor scope")
        successor = json.loads((root / successor_ref[0]["path"]).read_text())
        validate_scope(events, successor, (root / EVENTS).read_bytes())
        require(successor["opening_event_count"] == len(events), "successor omits latest discoveries")
        require(set(successor["carried_commitment_ids"]) == set(pending), "successor loses residuals")
    return {"status": "PASS", "attempted": len(done), "pending": pending,
            "authority": "coverage only; root mathematics decides conclusions", "automatic_promotions": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("list", "validate", "closure"))
    parser.add_argument("--line")
    parser.add_argument("--scope", help="Explicit historical scope; defaults to the maintained frontier pointer")
    parser.add_argument("--changed-line", action="append", default=[])
    args = parser.parse_args()
    raw = (ROOT / EVENTS).read_bytes()
    events = read_events(ROOT / EVENTS)
    items = project(events, ROOT)
    pointer_path = ROOT / "research-frontier-current.json"
    maintained = json.loads(pointer_path.read_text()) if pointer_path.exists() else {}
    scope_path = args.scope or maintained.get("commitment_scope", {}).get("path", SCOPE)
    scope = json.loads((ROOT / scope_path).read_text())
    if args.command == "list":
        result = {"automatic_promotions": 0, "commitments": [
            {key: item[key] for key in ("commitment_id", "status", "question", "next_action",
                                       "lines", "dependencies", "watch_lines", "watch_inputs")}
            for item in items.values() if item["status"] != "closed" and
            (not args.line or args.line in item["lines"]) ]}
    elif args.command == "validate":
        validate_historical_frontier(ROOT)
        pointer = json.loads((ROOT / "research-frontier-current.json").read_text())
        for key in ("frontier_manifest", "scope", "commitment_scope"):
            check_ref(ROOT, pointer[key])
        validate_scope(events, scope, raw)
        result = {"status": "PASS", "commitments": len(items),
                  "pending": sum(i["status"] != "closed" for i in items.values()),
                  "all_pending_in_scope": True, "campaign_executed": False,
                  "automatic_promotions": 0}
    else:
        validate_scope(events, scope, raw)
        result = closure_check(events, scope, ROOT, args.changed_line)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
