#!/usr/bin/env python3
"""Run a root-reviewed complete public Source portfolio and freeze every branch.

One actual backend instance; no monkeypatches, skipped arms, inferred input or
native checker. Only the two inherited exact literal-intent rejections are
accepted bounded outcomes. Unexpected errors freeze their branch and stop.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import importlib
import json
from pathlib import Path
import re
import sys

from common import (assert_zero_tree, digest, exact_zero, now, pin, pointer,
                    read, verify_opening_gate, verify_pin, walk, write)

sys.dont_write_bytecode = True
SCHEMA = "Theory366LosslessProspectivePortfolio-v1"
LITERAL_REJECTIONS = frozenset(("declared-intent-not-visible", "conflicting-declared-intent"))


def validate_ready(root, portfolio_path, ready_path):
    portfolio, ready = read(root, portfolio_path), read(root, ready_path)
    if portfolio.get("schema") != SCHEMA or ready.get("schema") != SCHEMA + ":SearchReady":
        raise ValueError("Exact Theory366 portfolio/readiness schemas required")
    for key in ("root_ready", "blind_ready", "source_runner_authorized", "immutable_inputs_and_code_reviewed"):
        if ready.get(key) is not True:
            raise ValueError("Separate explicit root-reviewed readiness seal required: " + key)
    if ready.get("authorized_by") != "/root" or ready.get("campaign") != "theory366":
        raise ValueError("Root authorization for the exact campaign required")
    for obj in (portfolio, ready):
        if not exact_zero(obj.get("automatic_promotions")):
            raise ValueError("Strict integer-zero authority boundary required")
    pref = pin(root, portfolio_path)
    if ready["portfolio"] != pref["path"]:
        raise ValueError("Readiness names a different frozen portfolio")
    required = {pref["path"], ready["scope"], ready["config"], ready["manual"], ready["blind_packet"],
                ready["opening_gate"], portfolio["complete_retained_contexts"]["path"],
                portfolio["baseline_original_question_context"]["path"]}
    required |= {p["path"] for p in portfolio["code_pins"]}
    pins = {p["path"]: p for p in ready["pins"]}
    if not required <= set(pins):
        raise ValueError("Readiness omits exact context, code, baseline, blind or configuration pins")
    for p in pins.values():
        verify_pin(root, p)
    for key in ("opening_gate", "authoritative_scope", "complete_retained_contexts", "baseline_configuration",
                "baseline_manual", "baseline_original_question_context", "prepared_runner", "preparation_script"):
        verify_pin(root, portfolio[key])
    if pin(root, __file__) != portfolio["prepared_runner"]:
        raise ValueError("Actual runner differs from reviewed frozen runner")
    if ready["scope"] != portfolio["authoritative_scope"]["path"] or ready["opening_gate"] != portfolio["opening_gate"]["path"]:
        raise ValueError("Readiness changes the exact opening or scope")
    gate = verify_opening_gate(root, ready["opening_gate"], ready["scope"], "theory366")
    if ready["blind_packet"] != gate["blind_packet"]:
        raise ValueError("Readiness changes the fresh frozen blind packet")
    if ready["config"] != portfolio["baseline_configuration"]["path"] or ready["manual"] != portfolio["baseline_manual"]["path"]:
        raise ValueError("Readiness changes the exact frozen configuration/manual paths")
    for key, live in (("config", "search-current.json"), ("manual", "search-manual.md")):
        if (root / ready[key]).read_bytes() != (root / live).read_bytes():
            raise ValueError("Pinned preparation is not actual current: " + live)
    config = read(root, ready["config"])
    if config["backend"] != portfolio["baseline_backend"] or config["entrypoint"] != portfolio["baseline_entrypoint"]:
        raise ValueError("Actual backend/entrypoint changed after portfolio freeze")
    cref = portfolio["complete_retained_contexts"]
    raw = __import__("gzip").decompress((root / cref["path"]).read_bytes())
    if len(raw) != cref["uncompressed_bytes"] or __import__("hashlib").sha256(raw).hexdigest() != cref["uncompressed_sha256"]:
        raise ValueError("Uncompressed full retained context changed")
    contexts = json.loads(raw)
    assert_zero_tree(contexts)
    seen_ids, seen_queries = set(), set()
    for row in portfolio["requests"]:
        if row["request_id"] in seen_ids or row["query"] in seen_queries:
            raise ValueError("Duplicate exact request/query")
        seen_ids.add(row["request_id"])
        seen_queries.add(row["query"])
        full = pointer(contexts, row["full_context"]["json_pointer"])
        if digest(full) != row["full_context"]["record_canonical_sha256"]:
            raise ValueError("Changed full original parent/facet/candidate/test/action/route")
        if digest(row["current_remaining_operand"]) != row["current_operand_canonical_sha256"]:
            raise ValueError("Changed current remaining operand")
        if row["full_context"]["manifest"] != cref or row["explicit_intent_arguments"] != {} or not exact_zero(row["native_checker_budget"]) or row["limit_per_arm"] != 4:
            raise ValueError("Changed budget, intent or complete-context reference")
        if row["exact_original_parent_question"]:
            if row["kind"] != "parent" or row["query"] != full["question"]:
                raise ValueError("Exact original parent request changed")
    if len(seen_ids) != portfolio["request_count"]:
        raise ValueError("Frozen request count differs")
    return portfolio, ready, config, pins, contexts


def validate_result(result, row, config):
    if result["question"] != row["query"] or not exact_zero(result["automatic_promotions"]):
        raise ValueError("Public Source changed its literal request or authority")
    assert_zero_tree(result)
    for _, item in walk(result):
        for key in ("native_checker_calls", "native_constructor_calls"):
            if key in item and not exact_zero(item[key]):
                raise ValueError("Public Source exceeded its zero native checker/constructor budget")
    for key in ("literature_candidates", "current_manual_receiver_bindings"):
        if not exact_zero(result[key]["native_checker_calls"]):
            raise ValueError("Required actual Source arm exceeded its native budget")
    if result["current_root_adjudication"] != config["current_root_adjudication"]:
        raise ValueError("Public Source changed its current root adjudication")
    if row["exact_original_parent_question"]:
        matched = result["retained_question_context"]["rows"]
        if len(matched) != 1 or matched[0]["commitment_id"] != row["identity"] or matched[0]["question"] != row["query"]:
            raise ValueError("Actual Source did not retain the exact original parent context")


def consume_prior(root, prior_paths, portfolio_ref, rows, config):
    completed, refs = {}, []
    for path in prior_paths:
        receipt = read(root, path)
        if receipt.get("schema") not in (SCHEMA + ":ExecutionReceipt", SCHEMA + ":ExecutionFailure") or receipt["portfolio"] != portfolio_ref:
            raise ValueError("Continuation must retain the exact reviewed portfolio")
        refs.append(pin(root, path))
        for row in receipt["requests"]:
            rid = row["request_id"]
            if rid not in rows or row["frozen_proposal_sha256"] != digest(rows[rid]):
                raise ValueError("Continuation changes a frozen request")
            verify_pin(root, row["raw"])
            verify_pin(root, row["query_receipt"])
            raw, qr = read(root, row["raw"]["path"]), read(root, row["query_receipt"]["path"])
            if raw["status"] != "PASS" or qr["status"] != "PASS" or raw["frozen_proposal"] != rows[rid] or qr["raw"] != row["raw"]:
                raise ValueError("Only complete frozen returned/rejected branches may be skipped")
            if raw["branch"] not in ("returned-full-portfolio", "bounded-literal-intent-rejection"):
                raise ValueError("Unexpected prior branch cannot satisfy a frozen request")
            if raw["branch"] == "returned-full-portfolio":
                validate_result(raw["actual_query"], rows[rid], config)
            elif (raw["actual_query"] is not None or raw["error"]["exception_type"] != "ValueError"
                  or raw["error"]["reason"] not in LITERAL_REJECTIONS):
                raise ValueError("Prior rejection differs from the exact inherited literal-intent guard")
            if rid in completed and completed[rid] != row:
                raise ValueError("Contradictory prior evidence for an already executed query")
            completed[rid] = deepcopy(row)
    return completed, refs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--portfolio", required=True)
    parser.add_argument("--ready", required=True)
    parser.add_argument("--run-id", default="prospective-v1")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--continue-from", action="append", default=[])
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", args.run_id):
        raise ValueError("Safe append-only run ID required")
    root = args.root.resolve()
    portfolio, ready, config, ready_pins, contexts = validate_ready(root, args.portfolio, args.ready)
    pref = pin(root, args.portfolio)
    by_id = {r["request_id"]: r for r in portfolio["requests"]}
    previous, ancestors = consume_prior(root, args.continue_from, pref, by_id, config)
    out = args.output.resolve() / args.run_id
    if not out.is_relative_to(root / "campaign-code/theory366/discovery-prep"):
        raise ValueError("Theory366 discovery execution owns only its own subtree")
    if (out / "freeze.json").exists():
        raise ValueError("Append-only execution run already frozen")
    # Every possible kind directory exists BEFORE actual Source capture.
    out.mkdir(parents=True, exist_ok=True)
    for kind in {r["kind"] for r in portfolio["requests"]}:
        (out / "queries" / kind).mkdir(parents=True, exist_ok=True)
    freeze = write(root, out, "freeze.json", dict(schema=SCHEMA + ":ExecutionFreeze", started_utc=now(),
        campaign="theory366", ready=pin(root, args.ready), portfolio=pref,
        complete_contexts=portfolio["complete_retained_contexts"], root_scope=portfolio["authoritative_scope"],
        current_configuration=pin(root, ready["config"]), current_manual=pin(root, ready["manual"]),
        baseline_question_context=portfolio["baseline_original_question_context"],
        blind_packet=pin(root, ready["blind_packet"]), runner=pin(root, __file__),
        continued_from=ancestors, previously_completed_ids_not_replayed=sorted(previous),
        public_source_limit_per_arm=4, native_checker_budget=0, automatic_promotions=0,
        question_to_proposal_frozen_before_constructor_choice=True,
        full_backend_guards_and_source_arms_unchanged=True, one_actual_backend_instance=True,
        trusted_metadata_boundary="During this run, no global/top-level/new apoly filenames or commits, no mutation of pinned ancestors or source bytes, no monkeypatch/reseal/autoheal."))
    completed, errors = [], []
    live, active, terminal, statistics = None, None, None, None
    sys.path.insert(0, str(root / "apoly"))
    try:
        # Actual full inherited constructor, native declarations, eager Source,
        # complete dependency verification and Source arms are untouched.
        live = importlib.import_module(config["backend"]).AtlasObjectBoundSearch(given=(), use_catalogue=False, config=config["data"])
        from continuation_search_extension import question_context
        live.verify()
        for row in portfolio["requests"]:
            if row["request_id"] in previous:
                continue
            active, result, error = row, None, None
            exact = question_context(config["retained_question_context"], row["query"])
            if row["exact_original_parent_question"]:
                if len(exact["rows"]) != 1 or exact["rows"][0]["commitment_id"] != row["identity"]:
                    raise ValueError("Baseline exact original question context changed before query")
            try:
                result = live.source.query(row["query"], limit=4)
                validate_result(result, row, config)
                branch = "returned-full-portfolio"
            except BaseException as caught:
                allowed = isinstance(caught, ValueError) and str(caught) in LITERAL_REJECTIONS
                error = dict(exception_type=type(caught).__name__, reason=str(caught),
                    bounded_literal_intent_rejection=allowed, mathematical_no_path_claimed=False,
                    authority="Exact inherited literal-intent guard rejection" if allowed else "Unexpected execution failure; no inference or guard bypass")
                branch = "bounded-literal-intent-rejection" if allowed else "unexpected-error"
            suffix = row["anticipated_trace_suffix"]
            status = "PASS" if branch != "unexpected-error" else "FAIL"
            raw = write(root, out, suffix, dict(schema=SCHEMA + ":ActualQueryRaw", status=status,
                branch=branch, frozen_proposal=row, full_context=row["full_context"],
                actual_query=result, error=error, exact_original_context=exact if row["exact_original_parent_question"] else None,
                actual_public_source_call=True, source_query_branch_captured=True,
                unchanged_backend_guards=True, native_checker_calls=0, automatic_promotions=0), compressed=True)
            qr = write(root, out, suffix.removesuffix(".json.gz") + ".receipt.json", dict(schema=SCHEMA + ":QueryReceipt",
                status=status, branch=branch, request_id=row["request_id"], raw=raw,
                frozen_proposal_sha256=digest(row), actual_public_source_call=True,
                source_query_branch_captured=True, exact_original_context_verified=row["exact_original_parent_question"],
                retrieval_pass_is_mathematical_success=False, native_checker_calls=0, automatic_promotions=0))
            receipt_row = dict(request_id=row["request_id"], kind=row["kind"], identity=row["identity"], query=row["query"],
                parents=row["target_parent_ids"], branch=branch, raw=raw, query_receipt=qr,
                frozen_proposal_sha256=digest(row), exact_original_parent_question=row["exact_original_parent_question"],
                source_query_branch_captured=True, automatic_promotions=0, native_checker_calls=0,
                full_question_closed=False, first_origin_mathematical_discovery_claimed=False)
            if status == "PASS":
                completed.append(receipt_row)
            else:
                errors.append(receipt_row)
            print("CHECKPOINT prospective " + row["request_id"] + " " + branch, flush=True)
            if status != "PASS":
                raise RuntimeError("Unexpected public Source branch preserved: " + error["reason"])
            live.verify()
        live.verify()
        statistics = dict(live._snapshot.statistics) if live._snapshot else dict(mode="full-sha")
        for p in ready_pins.values():
            verify_pin(root, p)
    except BaseException as caught:
        terminal = caught
    finally:
        if live is not None:
            try:
                live.close()
            except BaseException as caught:
                if terminal is None:
                    terminal = caught
    all_completed = {**previous, **{r["request_id"]: r for r in completed}}
    success = terminal is None and len(all_completed) == portfolio["request_count"]
    receipt = dict(schema=SCHEMA + (":ExecutionReceipt" if success else ":ExecutionFailure"),
        status="PASS" if success else "FAIL", ended_utc=now(), campaign="theory366", portfolio=pref, freeze=freeze,
        requests=list(all_completed.values()), request_count=len(all_completed), expected_request_count=portfolio["request_count"],
        new_public_source_calls=len(completed) + len(errors), consumed_previous_branches_without_replay=len(previous),
        full_source_portfolios=sum(r["branch"] == "returned-full-portfolio" for r in all_completed.values()),
        bounded_literal_rejections=sum(r["branch"] == "bounded-literal-intent-rejection" for r in all_completed.values()),
        exact_original_parent_count=sum(r["exact_original_parent_question"] for r in all_completed.values()),
        uncaptured_branches=0, unexpected_error_branches=errors, continued_from=ancestors,
        previously_completed_ids_not_replayed=sorted(previous),
        pending_request_ids=[rid for rid in by_id if rid not in all_completed],
        all_frozen_requests_executed_with_complete_branch_capture=success,
        actual_backend=config["backend"], automatic_promotions=0, native_checker_calls=0, native_constructor_calls=0,
        full_parent_closures=0, backend_and_default_data_changed=False, corpus_mirror_mutated=False,
        source_first_chronology_preserved=True, mathematical_completion_claimed=False,
        verification_statistics=statistics,
        authority="Actual normal public Source evidence; exact intent rejection preserves full original context. Source verification, native maps, receiver-local mathematics and root promotion remain separate.")
    if terminal is not None:
        receipt.update(error_type=type(terminal).__name__, reason=str(terminal), active_request_id=active["request_id"] if active else None)
    ref = write(root, out, "receipt.json" if success else "failure.json", receipt)
    print("PASS complete actual prospective Source" if success else "FAIL preserved prospective execution", ref, flush=True)
    if not success:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
