#!/usr/bin/env python3
"""Freeze complete Theory366 advisory requests after the root opening gate.

Imports only metadata infrastructure. No search backend, Source, corpus lookup,
native constructor or mathematical checker is initialized by this program.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
import re

from common import (assert_zero_tree, digest, exact_zero, inventory,
                    lexical_bounds, now, pin, pointer, read, short_query,
                    verify_opening_gate, write)

SCHEMA = "Theory366LosslessProspectivePortfolio-v1"


def candidate_packet(record):
    packets = record.get("root_declared_full_packets", [])
    if packets:
        if len({digest(p) for p in packets}) != 1:
            raise ValueError("Multiple root-declared candidate variants require root review")
        return packets[0]
    return record["full_packet_variants"][0]["full_record"]


def literal_tests(candidates):
    projector = candidate_packet(candidates["t361-cm-rational-projector-successor"])
    cp = {t["id"].split("-", 1)[0]: deepcopy(t) for t in projector["advisory_literal_tests"]}
    if set(cp) != {f"CP{i}" for i in range(1, 10)} or len(projector["next_actions"]) != 5:
        raise ValueError("Complete original CP1-9/five-action packet required")
    blocks = {candidate_packet(r)["all_literal_tests_full_text"]
              for fid, r in candidates.items() if fid != "t361-cm-rational-projector-successor"}
    if len(blocks) != 1:
        raise ValueError("Prym candidate variants disagree on their complete original tests")
    block = blocks.pop()
    matches = list(re.finditer(r"(?m)^\* (P[1-9])\. ", block))
    prym = {}
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(block)
        text = block[m.start():end]
        if i + 1 == len(matches):
            text = text.split("\n\nRelevant parent questions", 1)[0]
        prym[m.group(1)] = text.rstrip()
    if set(prym) != {f"P{i}" for i in range(1, 10)} or len(matches) != 9:
        raise ValueError("Complete original P1-9 tests required")
    return projector, cp, prym, deepcopy(projector["next_actions"])


def build(root, scope_path, config_path, manual_path, gate_path, overrides):
    gate = verify_opening_gate(root, gate_path, scope_path, "theory366")
    scope = read(root, scope_path)
    config = read(root, config_path)
    if not exact_zero(config.get("automatic_promotions")):
        raise ValueError("Current configuration promotion boundary changed")
    if pin(root, config_path)["sha256"] != pin(root, "search-current.json")["sha256"]:
        raise ValueError("Freeze must use actual current configuration")
    if pin(root, manual_path)["sha256"] != pin(root, "search-manual.md")["sha256"]:
        raise ValueError("Freeze must use actual current manual")
    if config["backend"] != "theory365_live_search_current":
        raise ValueError("Theory366 opening requires the actual complete Theory365 backend")
    assert_zero_tree(scope)
    parents, facets, operative, candidates = inventory(scope)
    expected_parents = set(scope.get("must_attempt_commitment_ids", parents))
    if set(parents) != expected_parents:
        raise ValueError("Incomplete original parent inventory")
    # Full baseline context is verified as metadata without importing Source.
    baseline_context = read(root, config["retained_question_context"])
    baseline_by_id = {r["commitment_id"]: r for r in baseline_context["rows"]}
    if len(baseline_by_id) != len(baseline_context["rows"]) or set(baseline_by_id) != set(parents):
        raise ValueError("Exact baseline original question context is incomplete")
    for qid, record in parents.items():
        prior = baseline_by_id[qid]
        if record["question"] != prior["question"] or record["completion_test"] != prior["completion_test"]:
            raise ValueError("Original question/completion test changed: " + qid)
        if record["original_registered_next_action"] != prior["original_registered_next_action"]:
            raise ValueError("Original registered action changed: " + qid)
    projector, cp_tests, prym_tests, actions = literal_tests(candidates)
    statuses = deepcopy(scope["local_tests_integrated_from_theory365"])
    if set(statuses) != set(cp_tests) | set(prym_tests):
        raise ValueError("Complete current CP/P status inventory required")
    cp = scope["current_cp_remaining_operands"]
    prym = scope["current_prym_remaining_operands"]
    action_operands = scope["current_projector_action_remaining_operands"]
    candidate_operands = scope["pending_candidate_current_remaining_operands"]
    if set(cp) != set(cp_tests) or set(prym) != set(prym_tests) or len(action_operands) != len(actions) or set(candidate_operands) != set(candidates):
        raise ValueError("Current remaining operands do not cover the original tests/actions/candidates")
    route_carrier = scope["retained_pending_cross_line_routes_from_theory365"]
    routes = {r["id"]: deepcopy(r) for r in route_carrier["routes"]}
    if len(routes) != len(route_carrier["routes"]):
        raise ValueError("Duplicate pending cross-line route")
    for rid, route in routes.items():
        if not set(route["parents"]) <= set(parents) or not set(route["existing_facets"]) <= set(facets):
            raise ValueError("Cross-line route has an unretained parent/facet: " + rid)
    contexts = dict(schema=SCHEMA + ":CompleteContexts", authoritative_scope=pin(root, scope_path),
        full_authoritative_scope=scope, full_original_parent_records=parents,
        all_historical_and_current_facet_records=facets, full_current_facet_records=operative,
        full_pending_candidate_extensions=candidates, full_literal_cp_tests_by_id=cp_tests,
        full_literal_prym_tests_by_id=prym_tests, full_literal_projector_actions=actions,
        integrated_local_test_statuses=statuses, complete_pending_cross_line_route_records=routes,
        baseline_original_question_context=baseline_context,
        baseline_original_question_context_ref=pin(root, config["retained_question_context"]),
        complete_prior_evidence_retained_by_scope=True, automatic_promotions=0)
    requests, used, consumed = [], set(), set()

    def append(kind, identity, operand, parent_ids, address, record, literal_address=None):
        rid = kind + "." + identity
        override = overrides.get(rid)
        if override is not None:
            consumed.add(rid)
        if kind == "parent":
            if override is not None:
                raise ValueError("Exact original parent queries cannot be overridden")
            query = record["question"]
            if not query or len(query) > 4096 or query in used:
                raise ValueError("Invalid or duplicate exact original parent question")
            used.add(query)
            bounds = dict(characters=len(query), exact_original_question=True,
                          unchanged_punctuation_and_terms=True, typed_intent_inferred=False)
            extraction = dict(policy="Literal original registered question; no shortening or lexical repair")
        else:
            query, extraction = short_query(operand, identity, used, override)
            bounds = lexical_bounds(query)
        safe = re.sub(r"[^A-Za-z0-9_.-]", "-", identity)
        row = dict(request_id=rid, kind=kind, identity=identity, query=query,
            lexical_bounds=bounds, lexical_extraction=extraction, limit_per_arm=4,
            supported_api="AtlasObjectBoundSearch.source.query(query, limit=4)", explicit_intent_arguments={},
            full_context=dict(json_pointer=address, record_canonical_sha256=digest(record)),
            target_parent_ids=sorted(set(parent_ids)), current_remaining_operand=deepcopy(operand),
            current_operand_canonical_sha256=digest(operand),
            anticipated_trace_suffix=f"queries/{kind}/{safe}.json.gz",
            full_questions_guards_actions_sources_retained=True,
            exact_original_parent_question=kind == "parent",
            short_request_infers_exact_original_context=False,
            completed_local_tests_are_inputs_not_replayed=True,
            source_read_or_constructor_selected=False, automatic_promotions=0,
            native_checker_budget=0)
        if literal_address:
            row["full_literal_test_or_action_pointer"] = literal_address
        requests.append(row)

    for qid, record in parents.items():
        if not record.get("current_parent_remaining_operand"):
            raise ValueError("Missing exact current parent operand: " + qid)
        append("parent", qid, record["current_parent_remaining_operand"], [qid],
               "/full_original_parent_records/" + qid, record)
    for fid, record in operative.items():
        append("facet", fid, record["current_remaining_operand"], record["parents"],
               "/full_current_facet_records/" + fid, record)
    for fid, record in candidates.items():
        packet = candidate_packet(record)
        operand = candidate_operands[fid]
        lexical = operand.get("missing_receiver_maps", operand) if isinstance(operand, dict) else operand
        append("candidate", fid, lexical, packet["parents"], "/full_pending_candidate_extensions/" + fid, record)
        requests[-1]["integrated_local_test_feedback"] = deepcopy(operand)
    pp = projector["parents"]
    py = sorted({p for fid, r in candidates.items() if fid != "t361-cm-rational-projector-successor"
                 for p in candidate_packet(r)["parents"]})
    for identity, literal in cp_tests.items():
        append("cp-test", identity, cp[identity], pp, "/full_literal_cp_tests_by_id/" + identity,
               literal, "/full_literal_cp_tests_by_id/" + identity)
        requests[-1].update(integrated_local_test_status=statuses[identity], residual_probe_required=True)
    for identity, literal in prym_tests.items():
        append("prym-test", identity, prym[identity], py, "/full_literal_prym_tests_by_id/" + identity,
               literal, "/full_literal_prym_tests_by_id/" + identity)
        requests[-1].update(integrated_local_test_status=statuses[identity], residual_probe_required=True)
    for n, (literal, operand) in enumerate(zip(actions, action_operands)):
        append("cp-action", "action-" + str(n + 1), operand, pp, "/full_literal_projector_actions/" + str(n),
               literal, "/full_literal_projector_actions/" + str(n))
        requests[-1].update(integrated_local_test_feedback=deepcopy(statuses), residual_probe_required=True)
    for rid, record in routes.items():
        operand = dict(question=record["question"], first_test=record["first_test"])
        append("cross-line-route", rid, operand, record["parents"],
               "/complete_pending_cross_line_route_records/" + rid, record)
        requests[-1]["candidate_route_only"] = True
    if consumed != set(overrides):
        raise ValueError("Unused root-reviewed lexical overrides")
    if len(requests) != len(used) or len({r["request_id"] for r in requests}) != len(requests):
        raise ValueError("Duplicate request/query")
    if {p for r in requests for p in r["target_parent_ids"]} != set(parents):
        raise ValueError("Incomplete parent attachment coverage")
    counts = dict(parents=len(parents), current_facets=len(operative), candidate_extensions=len(candidates),
        cp_tests=len(cp_tests), prym_tests=len(prym_tests), projector_actions=len(actions),
        pending_cross_line_routes=len(routes), requests=len(requests),
        all_historical_and_current_facet_ids=len(facets),
        full_facet_object_variants=sum(len(f["record_variants"]) for f in facets.values()),
        all_unique_facet_parent_attachments=sum(len(f["parents"]) for f in facets.values()),
        current_facet_parent_attachments=sum(len(f["parents"]) for f in operative.values()))
    expected = dict(parents=63, current_facets=106, candidate_extensions=6, cp_tests=9,
        prym_tests=9, projector_actions=5, pending_cross_line_routes=2, requests=200,
        all_historical_and_current_facet_ids=148, full_facet_object_variants=362)
    if any(counts[k] != v for k, v in expected.items()):
        raise ValueError("Theory366 full inherited inventory changed; root review required: " + str(counts))
    return gate, config, contexts, requests, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--config", default="theory365-search-current-v3.json")
    parser.add_argument("--manual", default="theory365-search-manual-v3.md")
    parser.add_argument("--opening-ready", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--overrides")
    args = parser.parse_args()
    root, out = args.root.resolve(), args.output.resolve()
    overrides = read(root, args.overrides) if args.overrides else {}
    gate, config, contexts, rows, counts = build(root, args.scope, args.config, args.manual, args.opening_ready, overrides)
    if not out.is_relative_to(root / "campaign-code/theory366/discovery-prep"):
        raise ValueError("Theory366 discovery preparation owns only its own subtree")
    out.mkdir(parents=True, exist_ok=True)
    context_ref = write(root, out, "complete-contexts-v1.json.gz", contexts, compressed=True)
    for row in rows:
        row["full_context"]["manifest"] = context_ref
    own = Path(__file__).resolve().parent
    code = [pin(root, own / name) for name in ("prepare_portfolio.py", "run_portfolio.py", "common.py", "seal_execution.py")]
    portfolio = dict(schema=SCHEMA, campaign="theory366", prepared_utc=now(),
        authority="Frozen advisory questions and proposals only; no Source query, corpus lookup, constructor choice, mathematical attempt or promotion has occurred.",
        execution_status="prepared; separate explicit root-reviewed search readiness seal required",
        source_first_chronology="Actual committed opening and fresh blind precede execution; all prospective requests freeze before mathematical constructor selection.",
        authoritative_scope=pin(root, args.scope), opening_gate=pin(root, args.opening_ready),
        baseline_backend=config["backend"], baseline_entrypoint=config["entrypoint"],
        baseline_configuration=pin(root, args.config), baseline_manual=pin(root, args.manual),
        baseline_original_question_context=pin(root, config["retained_question_context"]),
        complete_retained_contexts=context_ref, counts=counts, request_count=len(rows), requests=rows,
        code_pins=code, preparation_script=pin(root, own / "prepare_portfolio.py"),
        prepared_runner=pin(root, own / "run_portfolio.py"), automatic_promotions=0,
        native_checker_budget=0, native_constructor_calls=0, math_completion_claimed=False,
        source_verification_executed=False,
        no_path_boundary="Return/rejection is bounded by exact original question or recorded lexical proposal, current atlas/grammar/all Source arms, guards, limit4 and full pinned configuration; no universal impossibility claim.")
    pref = write(root, out, "prospective-portfolio-v1.json", portfolio)
    write(root, out, "coverage-v1.json", dict(schema=SCHEMA + ":Coverage", status="PASS", counts=counts,
        portfolio=pref, complete_contexts=context_ref, all_original_parent_questions_unchanged=True,
        all_original_question_test_action_and_variant_records_lossless=True, all_routes_retained=True,
        mathematical_work_executed=False, native_checker_calls=0, automatic_promotions=0))
    ready = dict(schema=SCHEMA + ":SearchReady", root_ready=False, blind_ready=False, authorized_by="/root",
        campaign="theory366", portfolio=pref["path"], scope=args.scope, config=args.config, manual=args.manual,
        opening_gate=args.opening_ready, blind_packet=gate["blind_packet"], automatic_promotions=0,
        source_runner_authorized=False, immutable_inputs_and_code_reviewed=False,
        pins=[pref, context_ref, pin(root, args.scope), pin(root, args.config), pin(root, args.manual),
              pin(root, args.opening_ready), pin(root, gate["blind_packet"]),
              pin(root, config["retained_question_context"])] + code)
    write(root, out, "ready-template-v1.json", ready)
    print("PASS metadata-only lossless portfolio", counts, flush=True)


if __name__ == "__main__":
    main()
