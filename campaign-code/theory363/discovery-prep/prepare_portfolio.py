#!/usr/bin/env python3
"""Root-gated dynamic 363/364 preparation; never imports a search backend.

The root must supply the actual future execution scope, current config/manual,
and clean-opening/fresh-blind seal. This program only freezes advisory proposals.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
import re

from common import (SCHEMA, assert_zero_tree, canonical, digest, exact_zero,
                    inventory, now, pin, read, short_query, verify_opening_gate,
                    write, lexical_bounds)

# These are missing receiver maps AFTER the integrated local tests, rather
# than instructions to repeat the original literal CP/P local computations.
# The original tests and all five actions remain lossless in complete contexts.
CP_RESIDUALS = {
    "CP1": "marked integral source target graph degree nine push pull matrices compact comparison",
    "CP2": "compatible conic middle Chow hyperplane projector comparison retained splittings",
    "CP3": "marked complex multiplication graph descent rational Artin parallel deck choices",
    "CP4": "geometric exceptional elliptic centre marked lattice native transfer Artin factors",
    "CP5": "conic Chow idempotent hyperplane middle projector compatible marked algebraic correspondence",
    "CP6": "standing Hodge Kuga Satake target correspondence Fermat elliptic product algebraicity",
    "CP7": "source seventy four target ten marked integral matrix compact producer Smith residual",
    "CP8": "affine eighty four mixed Hodge complement deck compatible splitting seam comparison",
    "CP9": "independently certified standing Hodge target Fermat elliptic correspondence",
}
P_RESIDUALS = {
    "P1": "marked conic bundle compact integral receiver transition comparison",
    "P2": "native relative Fano normalization seven node gluing recorder history chain comparison",
    "P3": "marked integral conic incidence transpose orientation Tate twist correspondence",
    "P4": "integral Chow compact correspondence affine receiver odd prime Betti generation",
    "P5": "physical compact integral anti invariant matrix index sixty four sixteen marking",
    "P6": "five affine boundary tori cylinder chain fillings",
    "P7": "complex multiplication order marked compatible Chow splitting conic elliptic quotient",
    "P8": "seven node nonabelian gluing representation recorder complete tape history",
    "P9": "source proposal exact current receiver normalized nodal incidence mechanism ranking",
}
ACTION_RESIDUALS = [
    "marked integral graph composition compatible conic Chow hyperplane middle projector",
    "marked native Artin exceptional elliptic centre descent parallel deck transfer",
    "marked compact integral conic elliptic middle decomposition physical lattice comparison",
    "standing Hodge Kuga Satake correspondence scoped Fermat elliptic power algebraicity",
    "affine mixed Hodge ordinary equivariant complement splitting deck compatible projector comparison",
]
CANDIDATE_RESIDUALS = {
    "t361-cm-rational-projector-successor": (list(CP_RESIDUALS), "marked integral compact matrices compatible Chow projector affine complement standing Hodge correspondence"),
    "t361-actual-nodal-conic-cover": (["P1", "P2", "P8"], "native marked nodal conic Fano normalization nonabelian gluing history comparison"),
    "t361-conic-incidence-compact-three-local": (["P3", "P4", "P5"], "physical marked integral compact conic incidence matrix Chow lattice comparison"),
    "t361-conic-marked-affine-comparison": (["P5", "P6"], "marked compact conic incidence affine boundary five torus chain fillings"),
    "t361-conic-normalized-quotient-field-guards": (["P7", "CP5"], "marked complex multiplication quotient field compatible conic hyperplane Chow splitting"),
    "t361-conic-fold-gluing-and-current-search": (["P8", "P9"], "nonabelian nodal gluing recorder complete history current exact receiver mechanism proposal"),
}


def latest_statuses(scope):
    records = [(int(m.group(1)), value, key) for key, value in scope.items()
               if (m := re.fullmatch(r"local_tests_integrated_from_theory(\d+)", key))]
    if not records:
        raise ValueError("Actual successor has no integrated CP/P local-test statuses")
    _, statuses, origin = max(records)
    if set(CP_RESIDUALS) | set(P_RESIDUALS) != set(statuses):
        raise ValueError("Expected complete CP1-CP9/P1-P9 integrated statuses")
    return deepcopy(statuses), origin


def candidate_packet(record):
    root_packets = record.get("root_declared_full_packets", [])
    if root_packets:
        hashes = {digest(packet) for packet in root_packets}
        if len(hashes) != 1:
            raise ValueError("Multiple root-declared candidate packet variants require explicit review")
        return root_packets[0]
    return record["full_packet_variants"][0]["full_record"]


def extract_literal_tests(candidates):
    projector_id = "t361-cm-rational-projector-successor"
    projector = candidate_packet(candidates[projector_id])
    cp = {test["id"].split("-", 1)[0]: deepcopy(test) for test in projector["advisory_literal_tests"]}
    if set(cp) != set(CP_RESIDUALS) or len(projector["next_actions"]) != 5:
        raise ValueError("Literal CP/actions packet is incomplete")
    prym = [candidate_packet(record) for fid, record in candidates.items() if fid != projector_id]
    blocks = {packet["all_literal_tests_full_text"] for packet in prym}
    if len(blocks) != 1:
        raise ValueError("Lossless Prym candidates disagree on the full literal test block")
    block = blocks.pop()
    matches = list(re.finditer(r"(?m)^\* (P[1-9])\. ", block))
    p = {}
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(block)
        text = block[match.start():end]
        if i + 1 == len(matches):
            text = text.split("\n\nRelevant parent questions", 1)[0]
        p[match.group(1)] = text.rstrip()
    if set(p) != set(P_RESIDUALS) or len(matches) != 9:
        raise ValueError("Literal P1-P9 block is incomplete")
    return projector, cp, p, deepcopy(projector["next_actions"])


def default_history(root, campaign):
    previous = int(campaign.removeprefix("theory")) - 1
    base = Path(f"campaign-code/theory{previous}/discovery-prep")
    names = ("prospective-portfolio-v1.json", "intent-guard-negative-v1.json", "operand-followups-v1.json", "runs/prospective-v1/failure.json", "execution-coverage-v1.json")
    return [str(base / name) for name in names if (root / base / name).is_file()]


def build(root, scope_path, config_path, manual_path, gate_path, campaign, overrides, history_paths):
    gate = verify_opening_gate(root, gate_path, scope_path, campaign)
    scope = read(root, scope_path)
    config = read(root, config_path)
    if not exact_zero(config.get("automatic_promotions")):
        raise ValueError("Configuration promotion boundary changed")
    if pin(root, config_path)["sha256"] != pin(root, "search-current.json")["sha256"]:
        raise ValueError("Freeze must use the actual current configuration")
    if pin(root, manual_path)["sha256"] != pin(root, "search-manual.md")["sha256"]:
        raise ValueError("Freeze must use the actual current search manual")
    assert_zero_tree(scope)
    questions, facets, current, candidates = inventory(scope)
    expected_parents = set(scope.get("must_attempt_commitment_ids", questions))
    if set(questions) != expected_parents:
        raise ValueError("Full parent scope has incomplete carried commitment IDs")
    statuses, status_origin = latest_statuses(scope)
    # A later campaign cannot reuse these 362-adjudicated residual phrases
    # after its local tests have advanced. Root must publish the new missing
    # operands explicitly; a changed/missing producer is a guarded question.
    if status_origin != "local_tests_integrated_from_theory362":
        required_residual_fields = ("pending_candidate_current_remaining_operands", "current_cp_remaining_operands", "current_prym_remaining_operands", "current_projector_action_remaining_operands")
        if any(field not in scope for field in required_residual_fields):
            raise ValueError("Changed integrated statuses require explicit successor CP/P/action/candidate residuals")
    projector, cp_tests, p_tests, actions = extract_literal_tests(candidates)
    history = {path: dict(pin=pin(root, path), complete_record=read(root, path)) for path in history_paths}
    contexts = dict(schema=SCHEMA + ":CompleteContexts", authoritative_scope=pin(root, scope_path),
                    full_authoritative_scope=scope, full_original_parent_records=questions,
                    all_historical_and_current_facet_records=facets,
                    full_current_facet_records=current, full_pending_candidate_extensions=candidates,
                    full_literal_cp_tests_by_id=cp_tests, full_literal_prym_tests_by_id=p_tests,
                    full_literal_projector_actions=actions, integrated_local_test_statuses=statuses,
                    integrated_local_test_status_origin=status_origin, complete_inherited_query_history=history,
                    lexical_history_boundary="The old 376 output tracks rejection and later recorder transition checkpoint history probe remain historical evidence; lexical repair is not a receiver proof.",
                    automatic_promotions=0)
    rows = []
    used = set()
    consumed_overrides = set()

    def append(kind, identity, operand, parents, address, record, literal_address=None):
        request_id = kind + "." + identity
        override = overrides.get(request_id)
        if override is not None:
            consumed_overrides.add(request_id)
        query, extraction = short_query(operand, identity, used, override)
        if request_id == "parent.376-object-retained-transition":
            # Known declaration-regex collision is prevented at proposal time.
            used.remove(query)
            query, extraction = short_query(operand, identity, used, override or "recorder transition checkpoint history")
        safe = re.sub(r"[^A-Za-z0-9_.-]", "-", identity)
        row = dict(request_id=request_id, kind=kind, identity=identity, query=query,
                   lexical_bounds=lexical_bounds(query), lexical_extraction=extraction,
                   limit_per_arm=4, supported_api="AtlasObjectBoundSearch.source.query(query, limit=4)",
                   explicit_intent_arguments={}, full_context=dict(json_pointer=address, record_canonical_sha256=digest(record)),
                   target_parent_ids=sorted(set(parents)), current_remaining_operand=deepcopy(operand),
                   current_operand_canonical_sha256=digest(operand),
                   anticipated_trace_suffix=f"queries/{kind}/{safe}.json.gz",
                   full_questions_guards_actions_sources_retained=True,
                   short_request_infers_exact_original_context=False,
                   completed_local_tests_are_inputs_not_replayed=True,
                   source_read_or_constructor_selected=False,
                   automatic_promotions=0, native_checker_budget=0)
        if literal_address:
            row["full_literal_test_or_action_pointer"] = literal_address
        rows.append(row)

    for qid, record in questions.items():
        operand = dict(current_next_action=record["next_action"],
                       exact_missing_operand=record.get("exact_missing_operand"),
                       current_local_debt_transition=record.get("local_debt_transition_note"))
        append("parent", qid, operand, [qid], "/full_original_parent_records/" + qid, record)
    for fid, record in current.items():
        append("facet", fid, record["current_remaining_operand"], record["parents"], "/full_current_facet_records/" + fid, record)
    # A successor can publish replacement residuals directly; unknown packets
    # require explicit residuals instead of silently recycling historical tests.
    successor_residuals = scope.get("pending_candidate_current_remaining_operands", {})
    for fid, record in candidates.items():
        packet = candidate_packet(record)
        if fid in successor_residuals:
            operand = deepcopy(successor_residuals[fid])
        elif fid in CANDIDATE_RESIDUALS:
            ids, missing = CANDIDATE_RESIDUALS[fid]
            operand = dict(missing_receiver_maps=missing, integrated_inputs={k: statuses[k] for k in ids})
        else:
            raise ValueError("New pending candidate needs successor residual: " + fid)
        # Status strings are frozen inputs, not lexical invitations to replay.
        lexical_operand = operand.get("missing_receiver_maps", operand) if isinstance(operand, dict) else operand
        append("candidate", fid, lexical_operand, packet["parents"], "/full_pending_candidate_extensions/" + fid, record)
        rows[-1]["integrated_local_test_feedback"] = operand
    projector_parents = projector["parents"]
    prym_parents = sorted({p for fid, record in candidates.items() if fid != "t361-cm-rational-projector-successor" for p in candidate_packet(record)["parents"]})
    cp_residuals = scope.get("current_cp_remaining_operands", CP_RESIDUALS)
    p_residuals = scope.get("current_prym_remaining_operands", P_RESIDUALS)
    action_residuals = scope.get("current_projector_action_remaining_operands", ACTION_RESIDUALS)
    if set(cp_residuals) != set(cp_tests) or set(p_residuals) != set(p_tests) or len(action_residuals) != len(actions):
        raise ValueError("Successor residual/test/action alignment is incomplete")
    for identity, literal in cp_tests.items():
        append("cp-test", identity, cp_residuals[identity], projector_parents, "/full_literal_cp_tests_by_id/" + identity, literal, "/full_literal_cp_tests_by_id/" + identity)
        rows[-1].update(integrated_local_test_status=statuses[identity], local_status_origin=status_origin, residual_probe_required=True)
    for identity, literal in p_tests.items():
        append("prym-test", identity, p_residuals[identity], prym_parents, "/full_literal_prym_tests_by_id/" + identity, literal, "/full_literal_prym_tests_by_id/" + identity)
        rows[-1].update(integrated_local_test_status=statuses[identity], local_status_origin=status_origin, residual_probe_required=True)
    for n, (literal, residual) in enumerate(zip(actions, action_residuals)):
        append("cp-action", "action-" + str(n + 1), residual, projector_parents, "/full_literal_projector_actions/" + str(n), literal, "/full_literal_projector_actions/" + str(n))
        rows[-1].update(integrated_local_test_feedback=deepcopy(statuses), local_status_origin=status_origin, residual_probe_required=True)
    if consumed_overrides != set(overrides):
        raise ValueError("Unused proposal overrides: " + str(set(overrides) - consumed_overrides))
    ids = [row["request_id"] for row in rows]
    if len(ids) != len(set(ids)) or len(rows) != len(used):
        raise ValueError("Duplicate request identity/query")
    if set(questions) != {p for row in rows for p in row["target_parent_ids"]}:
        raise ValueError("Incomplete parent attachment coverage")
    counts = dict(parents=len(questions), current_facets=len(current), candidate_extensions=len(candidates),
                  cp_tests=len(cp_tests), prym_tests=len(p_tests), projector_actions=len(actions), requests=len(rows),
                  all_historical_and_current_facet_ids=len(facets),
                  full_facet_object_variants=sum(len(f["record_variants"]) for f in facets.values()),
                  all_unique_facet_parent_attachments=sum(len(f["parents"]) for f in facets.values()),
                  current_facet_parent_attachments=sum(len(f["parents"]) for f in current.values()),
                  candidate_primary_attachments=sum(len(candidate_packet(c)["parents"]) for c in candidates.values()),
                  candidate_guard_only_attachments=sum(len(candidate_packet(c).get("guard_only_parents", [])) for c in candidates.values()))
    if campaign == "theory363":
        required = dict(parents=63, current_facets=41, candidate_extensions=6, cp_tests=9,
                        prym_tests=9, projector_actions=5, requests=133, all_historical_and_current_facet_ids=83)
        if any(counts[k] != value for k, value in required.items()):
            raise ValueError("Theory363 lossless scope changed; root must review counts: " + str(counts))
        if not any("declared-intent-not-visible" in str(entry["complete_record"]) for entry in history.values()):
            raise ValueError("Theory363 context omitted old actual output-tracks guard failure history")
    return gate, scope, config, contexts, rows, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--campaign", required=True)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--config", default="search-current.json")
    parser.add_argument("--manual", default="search-manual.md")
    parser.add_argument("--opening-ready", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--overrides", help="Root-reviewed request-id to punctuation-free lexical proposal map")
    parser.add_argument("--history", action="append", default=[])
    args = parser.parse_args()
    root = args.root.resolve()
    if not re.fullmatch(r"theory\d+", args.campaign):
        raise ValueError("Expected named theory campaign")
    # Gate verification precedes loading overrides or mathematical contexts.
    verify_opening_gate(root, args.opening_ready, args.scope, args.campaign)
    overrides = read(root, args.overrides) if args.overrides else {}
    history_paths = list(dict.fromkeys(default_history(root, args.campaign) + args.history))
    gate, scope, config, contexts, rows, counts = build(root, args.scope, args.config, args.manual, args.opening_ready, args.campaign, overrides, history_paths)
    out = args.output.resolve()
    frozen_names = ("complete-contexts-v1.json.gz", "prospective-portfolio-v1.json", "coverage-v1.json", "ready-template-v1.json")
    if any((out / name).exists() for name in frozen_names):
        raise ValueError("Append-only preparation artifacts already exist")
    out.mkdir(parents=True, exist_ok=True)
    context_ref = write(root, out, "complete-contexts-v1.json.gz", contexts, compressed=True)
    for row in rows:
        row["full_context"]["manifest"] = context_ref
    own = Path(__file__).resolve().parent
    code_pins = [pin(root, own / name) for name in ("prepare_portfolio.py", "run_portfolio.py", "common.py", "finalize_execution.py")]
    portfolio = dict(schema=SCHEMA, campaign=args.campaign, prepared_utc=now(),
                     authority="Frozen advisory proposals only; no Source query, corpus read, constructor choice, mathematical attempt or promotion has occurred.",
                     execution_status="prepared; separate root-reviewed search readiness seal required",
                     source_first_chronology="Actual clean committed opening and fresh blind precede context intake; complete question to proposal is frozen before constructor choice or source mechanism reading.",
                     opening_gate=pin(root, args.opening_ready), authoritative_scope=pin(root, args.scope),
                     complete_retained_contexts=context_ref, baseline_configuration=pin(root, args.config),
                     baseline_manual=pin(root, args.manual), baseline_backend=config["backend"],
                     baseline_entrypoint=config["entrypoint"], code_pins=code_pins,
                     prepared_runner=pin(root, own / "run_portfolio.py"), preparation_script=pin(root, __file__),
                     requests=rows, request_count=len(rows), counts=counts,
                     native_checker_budget=0, automatic_promotions=0, native_constructor_calls=0,
                     source_verification_executed=False, math_completion_claimed=False,
                     no_path_boundary="Frozen atlas, grammar, visible slice, actual lexical proposals and top four per arm bound any absence. Changed producer, receiver, guard, source, model or budget reopens it.")
    portfolio_ref = write(root, out, "prospective-portfolio-v1.json", portfolio)
    coverage = dict(schema=SCHEMA + ":PreparedCoverage", campaign=args.campaign, portfolio=portfolio_ref,
                    authoritative_scope=portfolio["authoritative_scope"], complete_contexts=context_ref, counts=counts,
                    parent_ids=sorted(contexts["full_original_parent_records"]),
                    current_facet_ids=sorted(contexts["full_current_facet_records"]),
                    candidate_ids=sorted(contexts["full_pending_candidate_extensions"]),
                    all_historical_and_current_facet_ids=sorted(contexts["all_historical_and_current_facet_records"]),
                    all_facet_parent_attachments=[dict(facet_id=fid, parents=record["parents"]) for fid, record in contexts["all_historical_and_current_facet_records"].items()],
                    proposal_freeze_precedes_source_or_constructor_choice=True,
                    current_remaining_operands_used_after_local_debt_integration=True,
                    all_historical_object_variants_and_candidate_packets_retained=True,
                    actual_queries_executed=False, coverage_is_execution=False,
                    automatic_promotions=0, full_parent_closures=0)
    coverage_ref = write(root, out, "coverage-v1.json", coverage)
    readiness_pins = [portfolio_ref, coverage_ref, context_ref, portfolio["opening_gate"], portfolio["authoritative_scope"], portfolio["baseline_configuration"], portfolio["baseline_manual"], *code_pins, *gate["pins"]]
    readiness_pins = list({ref["path"]: ref for ref in readiness_pins}.values())
    template = dict(schema=SCHEMA + ":SearchReady", campaign=args.campaign, root_ready=False, blind_ready=False,
                    automatic_promotions=0, portfolio=portfolio_ref["path"], config=portfolio["baseline_configuration"]["path"],
                    manual=portfolio["baseline_manual"]["path"], scope=portfolio["authoritative_scope"]["path"],
                    opening_gate=portfolio["opening_gate"]["path"], blind_packet=gate["blind_packet"],
                    authorized_by=None, pins=readiness_pins,
                    review_requirement="Root reviews concrete scope, proposal portfolio, missing operands, complete contexts and exact pins before creating a distinct authorized readiness seal.")
    template_ref = write(root, out, "ready-template-v1.json", template)
    print(__import__("json").dumps(dict(portfolio=portfolio_ref, coverage=coverage_ref, contexts=context_ref,
                                      unapproved_readiness_template=template_ref, planned_counts=counts,
                                      actual_source_calls=0, automatic_promotions=0), indent=2))


if __name__ == "__main__":
    main()
