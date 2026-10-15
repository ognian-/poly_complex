#!/usr/bin/env python3
"""Read-only documentary/identity audit. Does not rerun mathematical checkers.

Only writes a new receipt in this audit directory. This is advisory, not root
adjudication, campaign closure, or four-campaign completion.
"""
from pathlib import Path
import collections
import datetime
import gzip
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("interim-evidence-v1.json")
if OUT.exists():
    raise SystemExit("Frozen interim receipt already exists; create a new version for a later audit.")
PINS = {}
REFERENCES = {}


def pin(path):
    p = ROOT / path
    if path not in PINS:
        if not p.is_file():
            PINS[path] = {"path": path, "exists": False}
        else:
            h = hashlib.sha256()
            with p.open("rb") as f:
                for block in iter(lambda: f.read(1024 * 1024), b""):
                    h.update(block)
            PINS[path] = {"path": path, "bytes": p.stat().st_size,
                          "sha256": h.hexdigest()}
    return PINS[path]


def read(path):
    pin(path)
    opener = gzip.open if path.endswith(".gz") else open
    with opener(ROOT / path, "rt") as f:
        return json.load(f)


def refs(value):
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and "sha256" in value:
            key = (value["path"], value["sha256"], value.get("bytes"))
            REFERENCES[key] = dict(value)
        for x in value.values():
            refs(x)
    elif isinstance(value, list):
        for x in value:
            refs(x)


def pairset(values):
    return {tuple(v) for v in values}


def source_pairs(rows):
    return {(r["source_kind"], str(r["source_id"]), r["consumer_test_ordinal"])
            for r in rows}


def discovery_pairs(rows):
    return {(r["id"], t) for r in rows for t in r["tests"]}


def binding_map(rows):
    return {(r["commitment_id"], r["facet_id"]): r for r in rows}


def git(*args):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return {"exit_code": p.returncode, "stdout": p.stdout.strip(),
            "stderr": p.stderr.strip()}


result = {
    "schema": "Theory414To417BoundedInterimAudit-v1",
    "observed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "authority": "independent advisory documentary audit plus bounded proof reading",
    "audited_campaigns": [414, 415, 416],
    "four_campaign_goal_complete": False,
    "automatic_promotions": 0,
    "proofs_or_execution_tests_replayed": False,
    "source_mirror_accessed": False,
    "head": git("rev-parse", "HEAD"),
    "remote_tip": git("ls-remote", "origin", "refs/heads/audit-4-continuation"),
    "campaigns": {},
}
for p in ("AGENTS.md", "research-continuity-protocol.md", "benchmark-halo-protocol.md",
          "corpus-observatory.md", "atlas-trajectory-synthesis-protocol.md",
          "mechanism-discovery-protocol.md"):
    pin(p)

previous = None
for n, version in ((413, 1), (414, 3), (415, 3), (416, 2)):
    base = f"campaign-code/theory{n}/root"
    advisory = read(f"campaign-code/theory{n}/review-continuity/advisory-packet-v{version}.json")
    discovery = read(advisory["new_discovery_handoff"]["path"])["questions"]
    sources = read(advisory["source_followups"]["path"])
    source_rows = read(advisory["source_consumer_probes"]["path"])["rows"]
    binding_rows = read(advisory["complete_binding_supplement"]["path"])["rows"]
    operative = read(f"{base}/operative-successor-view-v1.json")
    state = dict(discovery=discovery, sources=sources, source_rows=source_rows,
                 bindings=binding_map(binding_rows), operative=operative)
    if n == 413:
        previous = state
        continue
    inputs = read(f"{base}/input-versions-v1.json")
    opening = read(f"{base}/execution-scope-v1.json")
    successor = read(f"planning/after-theory{n}/scope-v1.json")
    selected = read(inputs["inputs"]["selected_records"]["path"])["records"]
    effort = read(f"{base}/paper-execution-effort-v1.json")
    conservation = read(f"{base}/continuity-conservation-v1.json")
    current_pairs = pairset(operative["operative_pairs"])
    completed = pairset(operative["completed_local_pairs"])
    old_pairs = pairset(previous["operative"]["operative_pairs"])
    old_completed = pairset(previous["operative"]["completed_local_pairs"])
    old_discovery_ids = {r["id"] for r in previous["discovery"]}
    new_discovery_ids = {r["id"] for r in discovery}
    shared_bindings = set(previous["bindings"]) & set(state["bindings"])
    literal_fields = ("original_question", "original_completion_test", "original_parent_question",
                      "original_parent_completion_test", "all_context_indices")
    literal_changes = []
    for k in sorted(shared_bindings):
        old, new = previous["bindings"][k], state["bindings"][k]
        for field in literal_fields:
            if old.get(field) != new.get(field):
                literal_changes.append({"binding": list(k), "field": field})
    scopes_equal = None
    if n < 416:
        next_opening = read(f"campaign-code/theory{n+1}/root/execution-scope-v1.json")
        scopes_equal = successor["complete_current_inputs"] == next_opening["complete_current_inputs"]
    closure = {}
    for suffix in (f"theory{n}-validation-v1.json", f"theory{n}-closure-v1.json",
                   f"campaign-code/theory{n}/actual-clean-closure-v1.json",
                   f"{base}/official-closure-check-v1.json", f"{base}/official-successor-check-v1.json"):
        if not (ROOT / suffix).is_file() or (ROOT / suffix).stat().st_size == 0:
            closure[suffix] = {"path": suffix, "status": "pending at snapshot; uncompleted output not pinned"}
            continue
        p = pin(suffix)
        entry = dict(p)
        if p.get("bytes", 0):
            d = read(suffix)
            entry["status"] = d.get("status", "documentary observation")
            if "clean_tree" in d:
                entry["clean_tree"] = d["clean_tree"]
                entry["synthesis_commit"] = d["synthesis_commit"]
                entry["synthesis_is_head_ancestor"] = git("merge-base", "--is-ancestor", d["synthesis_commit"], "HEAD")["exit_code"] == 0
            refs(d)
        else:
            entry["status"] = "pending at snapshot; no closure conclusion"
        closure[suffix] = entry
    for doc in (advisory, inputs, effort, conservation, opening["complete_current_inputs"],
                successor["complete_current_inputs"]):
        refs(doc)
    for suffix in (f"theory{n}-synthesis-v1.md", f"{base}/continuity-authority-v" + ("2" if n == 414 else "1") + ".md",
                   f"{base}/mathematical-adjudication-v" + ("3" if n == 415 else "1") + ".md",
                   f"theory{n}-baseline.json"):
        pin(suffix)
    result["campaigns"][str(n)] = {
        "baseline": opening["actual_clean_baseline_commit"],
        "selected_records": len(selected),
        "written_rows_native_count": sum(bool(r["native_composable"]) for r in selected),
        "selected_authority_classes": dict(collections.Counter(r["authority_class"] for r in selected)),
        "selected_automatic_promotions": sorted({r["automatic_promotions"] for r in selected}),
        "binding_counts": {"pending": len(current_pairs), "completed": len(completed),
                           "historical": len(pairset(operative["all_historical_pairs"]))},
        "no_historical_pair_loss": pairset(previous["operative"]["all_historical_pairs"]) == pairset(operative["all_historical_pairs"]),
        "completed_prefix_preserved": old_completed <= completed,
        "pending_reduction_equals_completed_growth": old_pairs - current_pairs == completed - old_completed,
        "lost_pending_without_completion": sorted(old_pairs - current_pairs - completed),
        "new_completed_pair_count": len(completed-old_completed),
        "binding_row_literal_changes": literal_changes,
        "discovery_counts": {"identities": len(new_discovery_ids), "pairs": len(discovery_pairs(discovery))},
        "lost_discovery_ids": sorted(old_discovery_ids - new_discovery_ids),
        "lost_discovery_consumer_pairs": sorted(discovery_pairs(previous["discovery"]) - discovery_pairs(discovery)),
        "source_counts": {"identities": len(sources["source_actions"]) + len(sources["additional_source_followups"]), "pairs": len(source_pairs(source_rows))},
        "source_literal_array_identical": sources["source_actions"] == previous["sources"]["source_actions"],
        "source_supplemental_prefix_identical": sources["additional_source_followups"][:len(previous["sources"]["additional_source_followups"])] == previous["sources"]["additional_source_followups"],
        "lost_source_consumer_pairs": sorted(source_pairs(previous["source_rows"]) - source_pairs(source_rows)),
        "successor_current_inputs_equal_next_opening": scopes_equal,
        "current_successor_counts": successor[f"actual_theory{n}_successor_freeze"],
        "effort": {"protected_sum": sum(r["protected"] for r in effort["rows"]),
                   "total_sum": sum(r["total"] for r in effort["rows"]),
                   "declared_fraction": effort["protected_fraction"],
                   "retrospective_estimate_only": True,
                   "separately_callable_services": effort["separately_callable_checkers"],
                   "native_rule_delta_reported_as_constructors": effort["native_new_constructors"]},
        "closure": closure,
    }
    previous = state

reference_results = []
for (path, sha, size), ref in sorted(REFERENCES.items(), key=lambda item: repr(item[0])):
    if path.startswith("/") or ".." in Path(path).parts:
        reference_results.append({"path": path, "status": "outside-repository-not-read", "expected_sha256": sha})
        continue
    actual = pin(path)
    valid = actual.get("sha256") == sha and (size is None or actual.get("bytes") == size)
    reference_results.append({"path": path, "expected_sha256": sha, "expected_bytes": size,
                              "status": "match" if valid else "mismatch-or-missing"})
result["reference_checks"] = reference_results
result["reference_status_counts"] = dict(collections.Counter(r["status"] for r in reference_results))
result["pins"] = [PINS[k] for k in sorted(PINS)]
result["head_at_end"] = git("rev-parse", "HEAD")
OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"output": str(OUT.relative_to(ROOT)), "reference_status_counts": result["reference_status_counts"],
                  "campaigns": {n: {k:v for k,v in d.items() if k in ("binding_counts", "discovery_counts", "source_counts", "binding_row_literal_changes", "lost_discovery_ids", "lost_discovery_consumer_pairs", "lost_source_consumer_pairs", "source_literal_array_identical", "source_supplemental_prefix_identical", "successor_current_inputs_equal_next_opening", "effort")} for n,d in result["campaigns"].items()}}, indent=2))
