#!/usr/bin/env python3
"""Freeze untouched remaining requests after one actual intent-guard rejection."""
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent


def pin(path):
    path = path if isinstance(path, Path) else ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(data).hexdigest(), bytes=len(data))


def write(name, value):
    path = OWN / name
    assert not path.exists(), "Append-only artifact exists"
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
    return pin(path)


def main():
    original_path = OWN / "prospective-portfolio-v1.json"
    original = json.loads(original_path.read_text())
    failure_path = OWN / "runs/prospective-v1/failure.json"
    failure = json.loads(failure_path.read_text())
    completed = failure["completed_request_ids"]
    assert completed == [r["request_id"] for r in original["requests"][:20]]
    rejected = original["requests"][20]
    assert rejected["request_id"] == "parent.376-object-retained-transition"
    assert failure["reason"] == "declared-intent-not-visible"
    negative = write("intent-guard-negative-v1.json", dict(
        schema="Theory362LiteralSourceGuardNegative-v1", actual_public_source_failure=pin(failure_path),
        prequery_freeze=pin(OWN / "runs/prospective-v1/freeze.json"), original_portfolio=pin(original_path),
        frozen_literal_request=rejected, exception="ValueError", reason=failure["reason"],
        rejected_request_is_next_after_twenty_completed=True,
        static_parser_diagnosis=dict(declared_intent={"output_sort": "tracks"},
            syntax="output tracks", implementation=pin("apoly/theory359_binding_search.py"),
            authority="Exact static reconstruction of existing declaration regex; actual public Source rejection is independently recorded above."),
        mathematical_no_path_claimed=False, corpus_absence_claimed=False,
        source_or_backend_guard_bypassed=False, native_checker_calls=0, automatic_promotions=0,
        pending_search_repair="Freeze a new lexical request for the full retained recorder history question; never rewrite this rejected literal request."))
    continuation = deepcopy(original)
    continuation.update(prepared_utc=datetime.now(timezone.utc).isoformat(),
                        preparation_script=pin(Path(__file__)), requests=original["requests"][21:], request_count=104,
                        original_complete_portfolio=pin(original_path), actual_initial_failure=pin(failure_path),
                        literal_guard_negative=negative,
                        completed_requests_not_replayed=completed,
                        rejected_original_request_not_replayed=rejected["request_id"],
                        remaining_original_requests_unchanged=True,
                        execution_status="prepared unchanged continuation; 20 successes and one actual guard rejection remain separate historical evidence")
    assert len(continuation["requests"]) == 104
    continuation_ref = write("prospective-continuation-v1.json", continuation)
    blind = "campaign-code/theory362/blind/freeze-manifest.json"
    paths = [continuation_ref["path"], "search-current.json", "search-manual.md",
             "campaign-code/theory362/execution-scope-v1.json", blind,
             "campaign-code/theory362/discovery-prep/run_portfolio.py",
             continuation["complete_retained_contexts"]["path"],
             "campaign-code/theory362/discovery-prep/prepare_continuation.py",
             negative["path"], str(original_path.relative_to(ROOT)), str(failure_path.relative_to(ROOT))]
    ready_ref = write("ready-continuation-v1.json", dict(
        schema="Theory362ProspectiveSearchReady-v1", root_ready=True, blind_ready=True,
        automatic_promotions=0, config="search-current.json",
        scope="campaign-code/theory362/execution-scope-v1.json", blind_packet=blind,
        portfolio=continuation_ref["path"], pins=[pin(p) for p in paths], authorized_by="/root",
        authorization="Root BLIND_READY authorizes normal current backend discovery. Root subsequent message: continue 125 fixed queries untouched and preserve all original receipts.",
        continuation_boundary="104 unchanged remaining requests only; no replay of 20 successes or rewriting of the rejected original literal request.",
        materialized_by="/root/t362_prospective_preparer"))
    print(json.dumps(dict(negative=negative, continuation=continuation_ref, ready=ready_ref), indent=2))


if __name__ == "__main__":
    main()
