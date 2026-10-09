#!/usr/bin/env python3
"""Freeze explicit reviewed short operand proposals, preserving v1 unchanged.

Only lexical proposals change. Complete actual future scope, all variants,
candidate packets, literal tests/actions and native guards remain lossless.
No source/backend import, Source query or constructor choice occurs here.
"""
from __future__ import annotations

import argparse
import ast
from copy import deepcopy
import json
from pathlib import Path
import re

from common import SCHEMA, digest, lexical_bounds, now, pin, read, verify_pin, write
from prepare_portfolio import build, default_history


# Current remaining operands in the actual 363 scope. These phrases isolate
# missing maps; completed local controls survive in the full literal contexts.
FACET_OPERANDS = {
    "t361-complete-root-pair-graph-products": "oriented native compact cycles five mod three directions separate boundary direction",
    "t361-full-rootcurve-product-family-obstruction": "marked integral resolved complex multiplication cone image native quotient affine boundary repair",
    "t361-producer-compact-boundary-defect-extension": "compact mod three directions boundary gluing nonsplit order nine extension",
    "t361-source-transfer-pairing-index": "Fermat marked geometric transfer pairing image saturation separate deck defect",
    "t361-actual-deck-crossed-carrier-seams": "geometric form domain faithful densities relative fixed expectation entropy carrier comparison",
    "t361-full2540-retained-complement-fibre": "ordinary complement parallel dependence physical mixed Hodge comparison sections",
    "t361-integral-compactification-primitive-image": "marked compact singular cycles inverse chains integral boundary weight comparison",
    "t361-source-two-parameter-conic-family": "retained choice semistable compiler carrier component gluing original logarithmic degeneration",
    "t361-noncritical-auxiliary-polynomial-graph-compiler": "typed expression compiler global proper metric state Floer receiver comparison",
    "t361-source-nonlinear-zero-basepoint": "operation complete invariant classification constants division derivatives local inverses",
    "t361-source-selection-versus-cell-law": "original selected event law conditioning selection mass probability kernel",
    "t361-algebraic-eml-actual-operations": "certified external algebraic charts finite expression parser classification complex branches",
    "t361-work2-unbalanced-uniform": "arbitrary phase optimum higher polynomial Work2 receiver comparison",
    "t361-work2-mixed-common-sink": "upper atom decomposition sink mismatch unrestricted mixed amplitudes",
    "t361-heis-original-hseries-pbw": "general Hseries infinite Schreier deck module stable formal kernel",
    "t361-heis-native-filtered-comparisons": "derived bar Frobenius semilinear diagram higher filler completed Work2 attachment",
    "t361-chordless-ordered-central": "native higher arity group building attachment indices central cocycles",
    "t361-nonkoszul-integral-exterior": "source Schreyer field transport integral descent degree two torsion kernel jump",
    "t361-coupled-central-polynomial-stokes": "completed Work2 degree three integral extension coupled central correction cubical comparison",
    "t361-source-poisson-channel-primitivity": "relative fixed expectation complete entropy diffuse faithful deck algebra domains",
    "t361-source-filtered-localization-strictness": "strict filtered extension Rees receiver localization comparison",
    "t361-original-clock-actual-law-cell": "certified original clock law cell inversion chart bounded moments zero sector",
    "t361-source-stein-flat-test": "corrected precomposition test domain original law expectation identity",
    "t361-source-quadratic-exterior-integral-segment": "integral right module source field native cell comparison coefficient two torsion",
    "t361-cm-elliptic-cube-map-resolution": "marked integral push pull exceptional elliptic coordinates field prime three comparison",
    "t361-elliptic-cone-compact-cycle-correspondence": "all cone loops relative marked coordinates index quotient affine seam fillings",
    "t361-elliptic-cone-cylinder-pairing": "all cone relative positions pairings total integral Smith image",
    "t361-source-stack-scaled-central-ray": "building correspondence attachment indices cocycles stack ray central integrality",
    "t361-source-torsion-derived-cone": "finite filtered Nygaard complex off degree lengths connecting maps",
    "t361-source-halfline-neighbor-inverse": "full tail unique inverse guards native transition chain compiler comparison",
    "t361-source-normal-compensated-metric": "metric state domain whole box swept prism native chain comparison",
    "t361-nonlinear-zero-eml-and-steinsmooth-hostile": "analytic original law chart corrected Stein domain active operation signature",
    "t361-source-ordered-triangle-relator": "ordered native Work2 attaching map triangle relators powered circuits",
}


def load_literal_code_dictionary(root, path, name):
    """Read historical query constants without executing the old script."""
    tree = ast.parse((root / path).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            value = ast.literal_eval(node.value)
            if not isinstance(value, dict):
                raise ValueError("Historical query dictionary is not a literal object")
            return value
    raise ValueError("Historical query dictionary missing: " + name)


def safe_historical_query(text):
    # Retain the historical operative sentence, excluding punctuation only.
    return " ".join(re.findall(r"[A-Za-z0-9]+", text))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--campaign", required=True)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--opening-ready", required=True)
    parser.add_argument("--config", default="search-current.json")
    parser.add_argument("--manual", default="search-manual.md")
    parser.add_argument("--curated", required=True, help="Root-reviewed request ID -> literal punctuation-free short query map")
    parser.add_argument("--v1", required=True, help="Immutable superseded proposal freeze; never executed")
    parser.add_argument("--feedback", required=True, help="Exact static v1 proposal-quality review")
    parser.add_argument("--history", action="append", default=[])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    from common import verify_opening_gate
    verify_opening_gate(root, args.opening_ready, args.scope, args.campaign)
    curated_doc = read(root, args.curated)
    if "parents" in curated_doc or "facets" in curated_doc:
        curated = {"parent." + identity: query for identity, query in curated_doc.get("parents", {}).items()}
        curated.update({"facet." + identity: query for identity, query in curated_doc.get("facets", {}).items()})
    else:
        curated = curated_doc.get("queries", curated_doc)
    v1 = read(root, args.v1)
    feedback = read(root, args.feedback)
    if v1["automatic_promotions"] != 0 or feedback["actual_source_calls"] != 0:
        raise ValueError("v2 requires preserved unexecuted v1 and static feedback")
    for ref in v1["code_pins"]:
        verify_pin(root, ref)
    verify_pin(root, v1["complete_retained_contexts"])
    if feedback["portfolio"] != pin(root, args.v1):
        raise ValueError("Static feedback does not refer to the immutable v1 freeze")
    history_paths = list(dict.fromkeys(default_history(root, args.campaign) + args.history))
    gate, scope, config, contexts, rows, counts = build(root, args.scope, args.config, args.manual, args.opening_ready, args.campaign, {}, history_paths)
    historical_code = "campaign-code/theory362/discovery-prep/prepare_portfolio.py"
    parent_base = load_literal_code_dictionary(root, historical_code, "PARENTS")
    parent_ids = {row["identity"] for row in rows if row["kind"] == "parent"}
    if set(parent_base) != parent_ids:
        raise ValueError("Complete 63-parent explicit proposal dictionary does not match actual scope")
    proposals = {"parent." + identity: safe_historical_query(query) for identity, query in parent_base.items()}
    proposals["parent.376-object-retained-transition"] = "recorder transition checkpoint history"
    for fid, query in FACET_OPERANDS.items():
        proposals["facet." + fid] = query
    # New or changed facet residuals need explicit current root phrases.
    required_new_facet_ids = {row["request_id"] for row in rows if row["kind"] == "facet"} - set(proposals)
    if not required_new_facet_ids <= set(curated):
        raise ValueError("Root-curated current new facet operands missing: " + str(sorted(required_new_facet_ids - set(curated))))
    allowed_ids = {row["request_id"] for row in rows}
    if not set(curated) <= allowed_ids:
        raise ValueError("Root curated map contains foreign request IDs")
    proposals.update(curated)
    used = set()
    for row in rows:
        if row["request_id"] == "prym-test.P7":
            row["query"] = "marked conic elliptic quotient Chow splitting field comparison"
            row["lexical_bounds"] = lexical_bounds(row["query"])
            row["lexical_extraction"] = dict(policy="current missing marked Chow splitting; completed quotient and CM order are inputs", root_curated_update=False, original_questions_actions_and_guards_unchanged=True)
        if row["kind"] in ("parent", "facet"):
            query = proposals[row["request_id"]]
            if not isinstance(query, str) or query != query.strip():
                raise ValueError("A literal reviewed short proposal is required")
            row["query"] = query
            row["lexical_bounds"] = lexical_bounds(query)
            row["lexical_extraction"] = dict(policy="complete explicit operand dictionary; never truncate full next_action or guard context",
                                             root_curated_update=row["request_id"] in curated,
                                             historical_sentence_punctuation_removed=row["kind"] == "parent" and row["request_id"] not in curated,
                                             original_questions_actions_and_guards_unchanged=True)
        if row["query"] in used:
            raise ValueError("Duplicate reviewed proposal requires explicit correction: " + row["request_id"])
        used.add(row["query"])
        lexical_bounds(row["query"])
    if len(used) != 133 and args.campaign == "theory363":
        raise ValueError("Theory363 explicit proposal portfolio is incomplete")
    contexts["v1_static_proposal_quality_feedback"] = deepcopy(feedback)
    contexts["v1_superseded_unexecuted_proposal_freeze"] = pin(root, args.v1)
    contexts["complete_explicit_lexical_proposal_dictionary"] = {row["request_id"]: row["query"] for row in rows}
    contexts["root_curated_proposal_input"] = dict(pin=pin(root, args.curated), full_record=curated_doc)
    contexts["historical_parent_query_constant_origin"] = pin(root, historical_code)
    out = args.output.resolve()
    names = ("complete-contexts-v2.json.gz", "prospective-portfolio-v2.json", "coverage-v2.json", "ready-template-v2.json")
    if any((out / name).exists() for name in names):
        raise ValueError("Append-only v2 preparation artifacts already exist")
    out.mkdir(parents=True, exist_ok=True)
    context_ref = write(root, out, "complete-contexts-v2.json.gz", contexts, compressed=True)
    for row in rows:
        row["full_context"]["manifest"] = context_ref
    own = Path(__file__).resolve().parent
    code_pins = [pin(root, own / name) for name in ("prepare_portfolio.py", "prepare_portfolio_v2.py", "run_portfolio.py", "common.py", "finalize_execution.py")]
    portfolio = dict(schema=SCHEMA, campaign=args.campaign, proposal_revision=2, prepared_utc=now(),
                     authority="Explicit frozen advisory operand proposals only; no Source query, corpus read, constructor choice, mathematical attempt or promotion has occurred.",
                     execution_status="prepared v2; separate root-reviewed search readiness seal required",
                     source_first_chronology="Fresh blind completed; complete question to explicit short proposal is frozen before source mechanism reading or constructor choice.",
                     opening_gate=pin(root, args.opening_ready), authoritative_scope=pin(root, args.scope),
                     complete_retained_contexts=context_ref, baseline_configuration=pin(root, args.config),
                     baseline_manual=pin(root, args.manual), baseline_backend=config["backend"], baseline_entrypoint=config["entrypoint"],
                     code_pins=code_pins, prepared_runner=pin(root, own / "run_portfolio.py"), preparation_script=pin(root, __file__),
                     superseded_unexecuted_portfolio=pin(root, args.v1), static_proposal_feedback=pin(root, args.feedback),
                     root_curated_lexical_input=pin(root, args.curated), historical_parent_query_dictionary=pin(root, historical_code),
                     requests=rows, request_count=len(rows), counts=counts, native_checker_budget=0,
                     automatic_promotions=0, native_constructor_calls=0, source_verification_executed=False,
                     math_completion_claimed=False,
                     no_path_boundary="Frozen atlas, grammar, visible slice, explicit short requests and top four per arm bound any absence. Changed producers, receivers, guards, sources, models or search budget reopen it.")
    portfolio_ref = write(root, out, "prospective-portfolio-v2.json", portfolio)
    coverage = dict(schema=SCHEMA + ":PreparedCoverage", campaign=args.campaign, proposal_revision=2,
                    portfolio=portfolio_ref, authoritative_scope=portfolio["authoritative_scope"], complete_contexts=context_ref,
                    counts=counts, parent_ids=sorted(contexts["full_original_parent_records"]),
                    current_facet_ids=sorted(contexts["full_current_facet_records"]),
                    candidate_ids=sorted(contexts["full_pending_candidate_extensions"]),
                    all_historical_and_current_facet_ids=sorted(contexts["all_historical_and_current_facet_records"]),
                    full_parent_queries_use_complete_explicit_dictionary=True,
                    broad_next_action_truncation_used=False,
                    every_current_facet_query_uses_explicit_missing_operand=True,
                    CP_P_action_probes_consume_integrated_statuses_without_replaying_completed_tests=True,
                    all_historical_object_variants_candidate_packets_and_literal_tests_actions_retained=True,
                    v1_freeze_and_static_feedback_unchanged=True, actual_queries_executed=False,
                    coverage_is_execution=False, automatic_promotions=0, full_parent_closures=0)
    coverage_ref = write(root, out, "coverage-v2.json", coverage)
    pins = [portfolio_ref, coverage_ref, context_ref, portfolio["opening_gate"], portfolio["authoritative_scope"],
            portfolio["baseline_configuration"], portfolio["baseline_manual"], *code_pins, *gate["pins"],
            portfolio["superseded_unexecuted_portfolio"], portfolio["static_proposal_feedback"],
            portfolio["root_curated_lexical_input"], portfolio["historical_parent_query_dictionary"]]
    pins = list({ref["path"]: ref for ref in pins}.values())
    template = dict(schema=SCHEMA + ":SearchReady", campaign=args.campaign, root_ready=False, blind_ready=False,
                    automatic_promotions=0, portfolio=portfolio_ref["path"], config=portfolio["baseline_configuration"]["path"],
                    manual=portfolio["baseline_manual"]["path"], scope=portfolio["authoritative_scope"]["path"],
                    opening_gate=portfolio["opening_gate"]["path"], blind_packet=gate["blind_packet"], authorized_by=None,
                    pins=pins, review_requirement="Root reviews v2 explicit short operands, all contexts and current-status residual maps before creating a DISTINCT authorized readiness seal.")
    template_ref = write(root, out, "ready-template-v2.json", template)
    print(json.dumps(dict(portfolio=portfolio_ref, coverage=coverage_ref, contexts=context_ref,
                         unapproved_readiness_template=template_ref, planned_counts=counts,
                         actual_source_calls=0, automatic_promotions=0), indent=2))


if __name__ == "__main__":
    main()
