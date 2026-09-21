#!/usr/bin/env python3
"""Orthogonal separators and guarded meta-rule refinements for Theory227."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    harmonic = load("theory227-harmonic-receiver.json")
    building = load("theory227-building-overlap.json")
    planar = load("theory227-planar-context.json")
    named = load("theory227-named-clients.json")
    h = harmonic["exact"]
    surprises = [
        {
            "id": "T227-S1-rank-asymmetric-curvature",
            "status": "bounded-exact-separator",
            "observation": "The two endpoint orbit energies have ranks 6 and 4.",
            "consequence": "They cannot equal d^dagger d and dd^dagger for one map d; a multi-arrow energy packet is not automatically a chain Laplacian.",
            "meta_rule": "CheckEndpointSpectralBalanceBeforeDeclaringDifferential",
        },
        {
            "id": "T227-S2-invisible-isotropy-visible-homology",
            "status": "bounded-exact-separator",
            "observation": "The order-four pointwise apartment kernel is invisible on the apartment but has more than one trace on ambient H1.",
            "consequence": "Visible quotient symmetry cannot replace the true normalizer in globalization or spectral search.",
            "meta_rule": "RetainPointwiseIsotropyUntilAmbientObserverAudit",
        },
        {
            "id": "T227-S3-recursive-context-completion",
            "status": "bounded-exact-construction",
            "observation": "Fifty parent rules yield 638 one-context edges and 102 new peaks; 88 evaluator-generated bounded normal-form edges close those peaks. They are not source-licensed rules.",
            "consequence": "Completion is recursively productive across one context layer but still does not recover the full semantic kernel.",
            "meta_rule": "CompleteContextByDisplayedNormalFormsWithoutClaimingPresentation",
        },
        {
            "id": "T227-S4-saturation-common-kernel",
            "status": "bounded-exact-refinement",
            "observation": "A positive C3 orbit sum restores equivariance but changes a nonstable seed kernel from dimension 2 to 0.",
            "consequence": "Symmetry saturation preserves the intended semantics only under a common-kernel/stability guard.",
            "meta_rule": "SaturateSymmetryBeforeCompletionOnlyWithKernelGuard",
        },
        {
            "id": "T227-S5-nonTate-ambient-separator",
            "status": "bounded-source-exact-separator",
            "observation": "E times E has non-Tate ambient cohomology while the displayed rational codimension-one Hodge classes are all algebraic.",
            "consequence": "Non-Tate ambient geometry is not itself a hard nonalgebraic Hodge-class witness.",
            "meta_rule": "SeparateAmbientHodgeTypeFromTargetClassType",
        },
        {
            "id": "T227-S6-projective-rank-strata",
            "status": "bounded-source-exact-construction",
            "observation": "The idempotent projective has component rank (1,0), so a scalar global rank would erase its base-change behavior.",
            "consequence": "Condensed/base-change search should index locally constant rank strata, not only free rank.",
            "meta_rule": "RetainProjectiveRankStrataAcrossBaseChange",
        },
    ]
    rules = [
        {"name": row["meta_rule"], "status": "strict-bounded" if "exact" in row["status"] else "proposal",
         "support": row["id"], "promotion_debt": "general hypotheses and independent clients"}
        for row in surprises]
    result = seal({
        "schema": "Theory227-orthogonal-surprise-and-meta-rule-packet-v1",
        "parents": {"harmonic": harmonic["digest"], "building": building["digest"],
                    "planar": planar["digest"], "named": named["digest"]},
        "surprises": surprises, "guarded_meta_rules": rules,
        "cross_client_synthesis": (
            "The productive common pattern is not saturation alone but an order of operations: "
            "retain occurrences and isotropy, test spectral/kernel stability, construct the exact "
            "bounded completion, and only then fold or quotient while recording the residual."),
        "automatic_promotions": 0,
    })
    checks = {
        "six_distinct_surprises": len(surprises) == len({row["id"] for row in surprises}) == 6,
        "curvature_rank_separator": h["curved_relation_Dirac"]["aggregate_curvature_ranks"] == [6, 4],
        "ambient_isotropy_separator": len(set(building["exact"]["pointwise_kernel_H1_traces"])) > 1,
        "recursive_context_counts": planar["whiskered_completion"]["distinct_one_context_edges"] == 638
            and planar["before_new_completion"]["unjoinable_critical_pairs"] == 102
            and planar["completion_rounds"][0]["new_edges"] == 88,
        "nonTate_scope_guard": named["classical_Hodge"]["scope"].startswith("codimension one"),
        "projective_rank_strata": named["condensed_perfectoid"]["finite_projectives"]["P=eA"]["component_rank"] == [1, 0],
        "all_rules_keep_debt": all(row["promotion_debt"] for row in rules),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-surprise-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-surprise.json", result)
        write_json(ROOT / "theory227-surprise-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "surprises": len(result["surprises"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
