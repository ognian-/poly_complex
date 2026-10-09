#!/usr/bin/env python3
"""Execute a root-reviewed frozen portfolio with additive failure continuation.

Use the repository's normal Sage/Python wrapper. Only normal public Source
queries run, with limit=4 and checker budget=0; backend guards are unchanged.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import importlib
import json
from pathlib import Path
import re
import sys

from common import (SCHEMA, assert_zero_tree, digest, exact_zero, lexical_bounds,
                    now, pin, pointer, read, resolve, verify_opening_gate,
                    verify_pin, walk, write)


def read_prior(root, paths, portfolio_ref, row_by_id):
    """Replay evidence verification, never repeat a successful public query."""
    completed = {}
    failures = []
    origins = []
    seen = set()

    def consume(path):
        if path in seen:
            return
        seen.add(path)
        doc = read(root, path)
        origins.append(pin(root, path))
        if doc.get("schema") not in {SCHEMA + ":ExecutionReceipt", SCHEMA + ":ExecutionFailure"}:
            raise ValueError("Continuation requires an exact execution receipt/failure")
        if doc.get("portfolio") != portfolio_ref:
            raise ValueError("Continuation cannot change the frozen portfolio")
        for ancestor in doc.get("continued_from", []):
            verify_pin(root, ancestor)
            consume(ancestor["path"])
        for item in doc.get("requests", []):
            qid = item["request_id"]
            if qid not in row_by_id or item["frozen_proposal_sha256"] != digest(row_by_id[qid]):
                raise ValueError("Prior receipt changed the exact proposal: " + qid)
            for name in ("raw", "query_receipt"):
                verify_pin(root, item[name])
            raw = read(root, item["raw"]["path"])
            query_receipt = read(root, item["query_receipt"]["path"])
            if raw.get("status") != "PASS" or query_receipt.get("status") != "PASS":
                raise ValueError("Only actual PASS query records may be skipped")
            if raw["frozen_proposal"] != row_by_id[qid] or raw["actual_query"]["question"] != row_by_id[qid]["query"]:
                raise ValueError("Prior PASS raw query differs from literal proposal")
            if query_receipt["raw"] != item["raw"] or query_receipt["request_id"] != qid:
                raise ValueError("Prior per-query receipt/raw mismatch")
            if query_receipt["frozen_proposal_sha256"] != digest(row_by_id[qid]):
                raise ValueError("Prior per-query receipt changed the proposal")
            validate_result(raw["actual_query"], row_by_id[qid])
            assert_zero_tree(raw)
            if qid in completed and completed[qid] != item:
                raise ValueError("The same successful query was already replayed: " + qid)
            completed[qid] = deepcopy(item)
        for failure in doc.get("query_failures", []):
            for name in ("raw", "query_receipt"):
                verify_pin(root, failure[name])
            qid = failure["request_id"]
            if qid not in row_by_id or failure["frozen_proposal_sha256"] != digest(row_by_id[qid]):
                raise ValueError("Prior failure changed its frozen proposal")
            raw = read(root, failure["raw"]["path"])
            qr = read(root, failure["query_receipt"]["path"])
            if raw.get("status") != "FAIL" or qr.get("status") != "FAIL" or raw["frozen_proposal"] != row_by_id[qid] or qr["raw"] != failure["raw"]:
                raise ValueError("Prior failure/raw/per-query receipt mismatch")
            failures.append(deepcopy(failure))

    for path in paths:
        consume(path)
    return completed, failures, origins


def validate_ready(root, portfolio_path, ready_path):
    portfolio = read(root, portfolio_path)
    ready = read(root, ready_path)
    if portfolio.get("schema") != SCHEMA or ready.get("schema") != SCHEMA + ":SearchReady":
        raise ValueError("Unsupported dynamic portfolio/readiness schema")
    if ready.get("root_ready") is not True or ready.get("blind_ready") is not True or ready.get("authorized_by") != "/root":
        raise ValueError("Distinct explicit root-reviewed search readiness seal required")
    for obj in (ready, portfolio):
        if not exact_zero(obj.get("automatic_promotions")):
            raise ValueError("Strict integer zero promotion boundary required")
    portfolio_ref = pin(root, portfolio_path)
    if ready.get("portfolio") != portfolio_ref["path"] or ready.get("campaign") != portfolio["campaign"]:
        raise ValueError("Readiness and frozen portfolio disagree")
    required = {portfolio_ref["path"], ready["scope"], ready["config"], ready["manual"], ready["blind_packet"], ready["opening_gate"], portfolio["complete_retained_contexts"]["path"]}
    required |= {ref["path"] for ref in portfolio["code_pins"]}
    ready_pins = {ref["path"]: ref for ref in ready["pins"]}
    if not required <= set(ready_pins):
        raise ValueError("Readiness omitted exact proposals, context, scope, code, blind or current configuration")
    for ref in ready_pins.values():
        verify_pin(root, ref)
    for name in ("opening_gate", "authoritative_scope", "complete_retained_contexts", "baseline_configuration", "baseline_manual", "prepared_runner", "preparation_script"):
        verify_pin(root, portfolio[name])
    if pin(root, __file__) != portfolio["prepared_runner"]:
        raise ValueError("Actual runner differs from root-reviewed runner")
    if ready["scope"] != portfolio["authoritative_scope"]["path"] or ready["opening_gate"] != portfolio["opening_gate"]["path"]:
        raise ValueError("Opening/scope identities differ")
    verify_opening_gate(root, ready["opening_gate"], ready["scope"], portfolio["campaign"])
    for ready_key, live_path in (("config", "search-current.json"), ("manual", "search-manual.md")):
        if resolve(root, ready[ready_key]).read_bytes() != resolve(root, live_path).read_bytes():
            raise ValueError("Pinned preparation is not actual current: " + live_path)
    config = read(root, ready["config"])
    if config["backend"] != portfolio["baseline_backend"] or config["entrypoint"] != portfolio["baseline_entrypoint"]:
        raise ValueError("Backend changed after proposal freeze")
    if not exact_zero(config["automatic_promotions"]):
        raise ValueError("Current configuration promotion boundary changed")
    context_ref = portfolio["complete_retained_contexts"]
    context_raw = __import__("gzip").decompress(resolve(root, context_ref["path"]).read_bytes())
    if __import__("hashlib").sha256(context_raw).hexdigest() != context_ref["uncompressed_sha256"] or len(context_raw) != context_ref["uncompressed_bytes"]:
        raise ValueError("Changed complete uncompressed context")
    contexts = json.loads(context_raw)
    assert_zero_tree(contexts)
    ids = set()
    queries = set()
    for row in portfolio["requests"]:
        lexical_bounds(row["query"])
        if row["request_id"] in ids or row["query"] in queries:
            raise ValueError("Duplicate exact frozen proposal")
        ids.add(row["request_id"])
        queries.add(row["query"])
        full = pointer(contexts, row["full_context"]["json_pointer"])
        if digest(full) != row["full_context"]["record_canonical_sha256"]:
            raise ValueError("Full parent/facet/candidate/test/action differs from freeze")
        if digest(row["current_remaining_operand"]) != row["current_operand_canonical_sha256"]:
            raise ValueError("Current remaining operand changed")
        if row["full_context"]["manifest"] != context_ref or row["explicit_intent_arguments"] != {} or not exact_zero(row["native_checker_budget"]) or row["limit_per_arm"] != 4:
            raise ValueError("Unreviewed context/intent/limit/checker budget")
    if len(ids) != portfolio["request_count"]:
        raise ValueError("Frozen request count differs")
    return portfolio, ready, config, ready_pins


def validate_result(result, row):
    if result["question"] != row["query"] or not exact_zero(result["automatic_promotions"]):
        raise ValueError("Public Source changed literal request or authority")
    assert_zero_tree(result)
    for _, obj in walk(result):
        for key in ("native_checker_calls", "native_constructor_calls"):
            if key in obj and not exact_zero(obj[key]):
                raise ValueError("Advisory public Source executed a native checker/constructor")
    for key in ("literature_candidates", "current_manual_receiver_bindings"):
        if not exact_zero(result[key]["native_checker_calls"]):
            raise ValueError("Required public Source arm violated checker budget")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--portfolio", required=True)
    parser.add_argument("--ready", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--continue-from", action="append", default=[])
    parser.add_argument("--continue-on-query-error", action="store_true", help="Preserve each guard rejection and continue untouched later proposals; never bypass a guard")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", args.run_id):
        raise ValueError("Safe append-only run ID required")
    root = args.root.resolve()
    portfolio, ready, config, ready_pins = validate_ready(root, args.portfolio, args.ready)
    portfolio_ref = pin(root, args.portfolio)
    row_by_id = {row["request_id"]: row for row in portfolio["requests"]}
    previous, previous_failures, continuation_origins = read_prior(root, args.continue_from, portfolio_ref, row_by_id)
    out = args.output.resolve() / args.run_id
    if out.exists():
        raise ValueError("Append-only execution run already exists")
    out.mkdir(parents=True)
    freeze = write(root, out, "freeze.json", dict(schema=SCHEMA + ":ExecutionFreeze", started_utc=now(),
                   campaign=portfolio["campaign"], ready=pin(root, args.ready), portfolio=portfolio_ref,
                   complete_contexts=portfolio["complete_retained_contexts"], root_scope=portfolio["authoritative_scope"],
                   current_configuration=pin(root, ready["config"]), current_manual=pin(root, ready["manual"]),
                   blind_packet=pin(root, ready["blind_packet"]), runner=pin(root, __file__),
                   continued_from=continuation_origins, previously_successful_ids_not_replayed=sorted(previous),
                   public_source_limit_per_arm=4, native_checker_budget=0, automatic_promotions=0,
                   question_to_proposal_frozen_before_constructor_choice=True,
                   continue_on_query_error=args.continue_on_query_error))
    new_completed = []
    query_failures = []
    live = None
    active_row = None
    terminal_error = None
    try:
        # The import/constructor is after the complete question->proposal and
        # execution freezes. No changes to constructor defaults or guards.
        sys.path.insert(0, str(root / "apoly"))
        live = importlib.import_module(config["backend"]).AtlasObjectBoundSearch(given=(), use_catalogue=False, config=config["data"])
        live.verify()
        for row in portfolio["requests"]:
            if row["request_id"] in previous:
                continue
            active_row = row
            result = None
            try:
                result = live.source.query(row["query"], limit=4)
                validate_result(result, row)
            except Exception as error:
                suffix = row["anticipated_trace_suffix"]
                failure_raw = dict(schema=SCHEMA + ":ActualQueryRaw", status="FAIL", frozen_proposal=row,
                            actual_literal_query=row["query"], exception_type=type(error).__name__, reason=str(error),
                            backend_guards_unchanged=True, configured_native_checker_budget=0,
                            configured_automatic_promotions=0)
                if result is not None:
                    # Preserve an unexpected returned result in full even if
                    # its authority or checker fields violated the contract.
                    failure_raw["actual_returned_query"] = result
                raw = write(root, out, suffix, failure_raw, compressed=True)
                query_receipt = write(root, out, suffix.removesuffix(".json.gz") + ".receipt.json", dict(schema=SCHEMA + ":QueryReceipt", status="FAIL", request_id=row["request_id"], raw=raw, frozen_proposal_sha256=digest(row), mathematical_no_path_claimed=False, automatic_promotions=0))
                query_failures.append(dict(request_id=row["request_id"], query=row["query"], raw=raw, query_receipt=query_receipt, frozen_proposal_sha256=digest(row), reason=str(error)))
                print("FAIL guarded prospective " + row["request_id"], flush=True)
                if not args.continue_on_query_error:
                    raise
                continue
            suffix = row["anticipated_trace_suffix"]
            raw = write(root, out, suffix, dict(schema=SCHEMA + ":ActualQueryRaw", status="PASS", frozen_proposal=row,
                        full_context=row["full_context"], actual_query=result, automatic_promotions=0), compressed=True)
            query_receipt = write(root, out, suffix.removesuffix(".json.gz") + ".receipt.json", dict(schema=SCHEMA + ":QueryReceipt", status="PASS", request_id=row["request_id"], raw=raw,
                                  frozen_proposal_sha256=digest(row), actual_public_source_call=True,
                                  retrieval_pass_is_mathematical_success=False, automatic_promotions=0, native_checker_calls=0))
            new_completed.append(dict(request_id=row["request_id"], kind=row["kind"], identity=row["identity"], query=row["query"],
                                      parents=row["target_parent_ids"], raw=raw, query_receipt=query_receipt,
                                      frozen_proposal_sha256=digest(row), automatic_promotions=0, native_checker_calls=0,
                                      full_question_closed=False, first_origin_mathematical_discovery_claimed=False))
            print("PASS prospective retrieval " + row["request_id"], flush=True)
        live.verify()
        for ref in ready_pins.values():
            verify_pin(root, ref)
    except BaseException as error:
        terminal_error = error
    finally:
        if live is not None:
            try:
                live.close()
            except BaseException as close_error:
                if terminal_error is None:
                    terminal_error = close_error
    all_completed = {**previous, **{item["request_id"]: item for item in new_completed}}
    success = terminal_error is None and len(all_completed) == portfolio["request_count"]
    body = dict(schema=SCHEMA + (":ExecutionReceipt" if success else ":ExecutionFailure"), status="PASS" if success else "FAIL",
                ended_utc=now(), campaign=portfolio["campaign"], portfolio=portfolio_ref, freeze=freeze,
                requests=list(all_completed.values()), request_count=len(all_completed),
                new_public_source_calls=len(new_completed) + len(query_failures),
                new_positive_query_count=len(new_completed), new_query_failure_count=len(query_failures),
                continued_from=continuation_origins, previously_successful_ids_not_replayed=sorted(previous),
                previous_failures_preserved=previous_failures, query_failures=query_failures,
                pending_request_ids=[qid for qid in row_by_id if qid not in all_completed],
                all_frozen_requests_executed_successfully=success,
                automatic_promotions=0, native_checker_calls=0, full_parent_closures=0,
                backend_and_default_data_changed=False, corpus_mirror_mutated=False,
                source_first_chronology_preserved=True, mathematical_completion_claimed=False,
                authority="Actual normal guarded public Source retrieval evidence only; source verification, native maps, receiver-local adjudication and root promotion remain separate.",
                resume_policy="Add a new run with --continue-from; verify all old successful raw receipts and skip them. Never rewrite a frozen proposal or successful receipt.")
    if terminal_error is not None:
        body.update(error_type=type(terminal_error).__name__, reason=str(terminal_error), active_request_id=active_row["request_id"] if active_row else None)
    receipt = write(root, out, "receipt.json" if success else "failure.json", body)
    print(json.dumps(dict(receipt=receipt, status=body["status"], new_source_calls=body["new_public_source_calls"], retained_successes=len(all_completed), automatic_promotions=0), indent=2))
    if terminal_error is not None:
        raise terminal_error
    if not success:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
