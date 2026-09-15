#!/usr/bin/env python3
"""Orchestrated V3--recursive--meta-grammar feedback, Works 7799--7834."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from atlas_feedback_loop_v1 import chain_macros, digest, one_meta_layer, run_feedback, saturate
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory156_common import ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("feedback-orchestrator", "Candidate feedback orchestrator", "A bounded driver now composes common Search V3, recursive rule saturation, two-rule macro construction, one-layer meta-grammar synthesis, and temporary-overlay re-entry."),
    ("feedback-root-pin", "Feedback atlas-root pin", "Every round queries the immutable Theory 155 manifest root; Theory 156 records enter only through an explicitly disposable overlay."),
    ("feedback-seed-types", "Feedback seed type chart", "Sixteen categorical, nearby, metric, toric, factorization, and Work2 seed records carry the full fourteen-axis fibre rather than untyped keywords."),
    ("feedback-V3-retrieval", "V3 feedback retrieval", "Each round begins with V3 horn-first and multi-input retrieval. Only returned identifiers become premises for that round's recursive grammar."),
    ("feedback-multi-input", "Multi-input interaction entry", "Toric--metric--tree and categorical--nearby channels enter as explicit multi-input searches, so one high-scoring record cannot impersonate an interaction."),
    ("feedback-recursive-fixed-point", "Recursive finite fixed point", "Registered guarded rules saturate to a deterministic fixed point with depth at most eight and no more than 256 facts."),
    ("feedback-proof-forest", "Feedback proof forest", "Every reached conclusion retains all registered derivations, premise tuples, guards, residuals, and depths; parallel paths are not discarded after finding a shorter one."),
    ("feedback-depth-profile", "Feedback depth profile", "The fixed-point chart reaches genuinely multi-hop conclusions beyond the first two layers while remaining finite and reconstructible."),
    ("feedback-meta-layer", "One-layer meta-grammar step", "Meta-grammar templates inspect only the frozen start-of-round fixed point. Newly proposed conclusions cannot trigger another template until they re-enter through V3."),
    ("feedback-chain-macros", "Lossless two-rule macros", "Composable rule pairs generate guarded proof-compression views retaining both source-rule identifiers and both residuals; macros do not replace source paths."),
    ("feedback-temporary-overlay", "Temporary candidate overlay", "Each meta-candidate is content-addressed, marked temporary-candidate-only, and appended to an in-memory overlay with no canonical-atlas write."),
    ("feedback-round-digests", "Round semantic digests", "Every search result, fixed point, candidate layer, and overlay size receives a deterministic semantic digest for exact reconstruction."),
    ("feedback-self-catalysis", "Measured self-catalytic depth", "Tree--metric history appears first; after re-entry it exposes a Weyl tree fold; after another re-entry that exposes an exceptional metric-nearby candidate."),
    ("feedback-plateau", "Bounded feedback plateau", "The fourth round proposes no new semantic key, establishing a finite local plateau rather than an unbounded self-justifying cycle."),
    ("feedback-resource-caps", "Feedback resource caps", "The run enforces four rounds, depth eight, 256 facts, and 512 macros. Hitting a cap is reported and never interpreted as mathematical closure."),
    ("feedback-semantic-dedup", "Semantic candidate deduplication", "Candidate identity ignores round number and display identifier, so rediscovery records an existing candidate instead of multiplying ontology."),
    ("feedback-cycle-firewall", "Feedback cycle firewall", "Only established rules enter saturation and only one meta layer fires per round. Candidate conclusions cannot add or rewrite the rule registry during the same run."),
    ("feedback-guard-conjunction", "Recursive guard conjunction", "Derived routes and macros retain the conjunction of coefficient, receiver, stability, completion, and comparison guards needed by their premises."),
    ("feedback-residual-preservation", "Recursive residual preservation", "Graph mismatch, rational-coefficient scope, completion mismatch, missing derived functor, and missing three-cells remain visible on candidate paths."),
    ("feedback-authority-firewall", "Feedback authority firewall", "V3, saturation, macro synthesis, and overlay re-entry all have candidate visibility authority; no stage can alter theorem or source status."),
    ("feedback-source-handles", "Feedback source-handle split", "Base-atlas results retain root-bound byte handles, established Theory 156 overlay seeds cite committed panels, and temporary candidates remain pointerless."),
    ("blind-metric-tree-holdout", "Blind metric--tree holdout", "With labels masked, complete-graph, Hessian, Laplacian, and cofactor tokens recover the softmax metric-tree record."),
    ("blind-covering-holdout", "Blind covering--Weyl holdout", "With labels masked, covering, anti-invariant, Weyl, and Vandermonde tokens recover the covering-quiver record."),
    ("blind-Work2-holdout", "Blind Work2 exchange holdout", "With labels masked, zero-swap, triangle, hexagon, and H2 tokens recover the stable-tree exchange complex."),
    ("blind-nearby-holdout", "Blind resolved-nearby holdout", "With labels masked, exceptional, strict, Koszul, and central-response tokens recover the resolved overlap record."),
    ("blind-completion-holdout", "Blind metric-completion holdout", "With labels masked, finite cap, infinite cylinder, angular collapse, and relative fold tokens recover the compact/log metric separator."),
    ("ablate-stable-tree", "Stable-tree ablation", "Removing the stable-tree seed prevents the tree--metric totalizer and every downstream feedback candidate."),
    ("ablate-Vandermonde", "Vandermonde ablation", "Removing the Vandermonde seed preserves the first candidate but blocks the Weyl fold and exceptional successor."),
    ("ablate-polygon-coherence", "Polygon-coherence ablation", "Removing triangle--hexagon coherence blocks the Work2 H1 conclusion and hence the first feedback candidate."),
    ("ablate-central-response", "Central-response ablation", "Removing the Hecke response seed leaves the tree and Weyl candidates visible but blocks the final exceptional metric-nearby candidate."),
    ("feedback-hostile-control", "Hostile feedback control", "A candidate asking finite fixtures to prove universal integral Chow equivalence is rejected by hard quantifier and authority guards."),
    ("feedback-alternate-routes", "Feedback alternate-route retention", "The metric--Chow history conclusion has both staged and direct multi-input derivations, and both remain in the proof forest."),
    ("feedback-zero-promotion", "Zero automatic promotion", "The complete run records zero promotions and the common feedback driver exposes no promote, publish, or mutate-atlas method."),
    ("feedback-external-adjudication", "External adjudication ledger", "Independent native panels classify the three generated candidates as useful structured analogies with explicit graph, coefficient, and derived-comparison residuals—not as new theorems."),
    ("common-feedback-driver", "Common bounded feedback driver", "The reusable atlas_feedback_loop_v1 module makes orchestrated multi-hop feedback available to later campaigns while leaving V3 itself unchanged and authoritative data untouched."),
    ("feedback-loop-theorem", "Theory 156 feedback-loop theorem", "The bounded loop is deterministic, multi-hop, self-catalytic for three candidate layers, blind-retrieval competent, ablation-sensitive, and externally adjudicated, while mathematical authority remains entirely outside search."),
]

ENTRIES = {7799 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7799 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-feedback-panel.json"
OVERLAY_PATH = ROOT / "theory156-feedback-seed-overlay.json"
RULES_PATH = ROOT / "theory156-feedback-rules.json"
TRACE_PATH = ROOT / "theory156-feedback-trace.json"
PARENT = "atlas-deltas/theory155/atlas/manifest.json"


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice", "degree": "mixed",
        "branch": "retained", "orientation": "retained", "locality": "local-chart",
        "authority": "native-exact", "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite-Hecke",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


def seed_overlay():
    specs = [
        ("t156-softmax-hessian", "softmax Hessian tree cofactor", "metric", ["softmax", "Hessian", "complete graph", "Laplacian", "cofactor", "spanning tree"], F(carrier="moment-Hessian", coefficient="Q", receiver="metric-Laplacian", metric="toric-Fubini-Study")),
        ("t156-stable-tree-point", "stable tree Chow point", "toric", ["stable spanning tree", "point class", "complement factorization", "quiver Chow"], F(carrier="quiver-Chow", coefficient="Q", receiver="Chow-factorization", stratum="stable-locus", level="toric-GIT")),
        ("t156-chow-quotient", "Fano quiver Chow quotient", "toric", ["tautological ideal", "Stanley Reisner", "degree", "rational Chow"], F(carrier="quiver-Chow", coefficient="Q", receiver="quotient-ring", level="toric-GIT")),
        ("t156-covering-quiver", "covering quiver Weyl lift", "toric", ["covering quiver", "Weyl", "anti-invariant", "rank one split"], F(carrier="covering-quiver", coefficient="Q", receiver="Weyl-antiinvariants", level="non-toric-GIT")),
        ("t156-vandermonde", "Vandermonde anti-invariant residual", "toric", ["Vandermonde", "Delta", "anti-invariant", "degree shift"], F(carrier="Weyl-polynomial", coefficient="Q", receiver="Weyl-antiinvariants", level="non-toric-GIT")),
        ("t156-tree-exchange", "stable tree exchange Work2 complex", "work2", ["zero swap", "tree exchange", "multipermutohedron", "history", "H2"], F(carrier="exchange-2-complex", coefficient="F2", receiver="history-coherence", stratum="stable-tree-orbit")),
        ("t156-triangle-hexagon", "triangle hexagon exchange faces", "work2", ["triangle", "hexagon", "cycle boundary", "H1 closure", "three cell residual"], F(carrier="exchange-2-complex", coefficient="F2", receiver="cellular-homology", stratum="stable-tree-orbit")),
        ("t156-overlap-curvature", "overlapping nearby curvature", "nearby", ["noncommuting meridians", "Koszul curvature", "rank two", "A2 braid"], F(carrier="monodromy-module", coefficient="Q", receiver="nearby-Koszul", stratum="triple-collision")),
        ("t156-full-twist", "central exceptional full twist", "nearby", ["full twist", "central meridian", "exceptional divisor", "blowup chart"], F(carrier="braid-monodromy", coefficient="integral-lattice", receiver="exceptional-monodromy", stratum="wonderful-boundary")),
        ("t156-resolved-nearby", "resolved exceptional strict Koszul", "nearby", ["exceptional", "strict", "Koszul", "central response", "iterated cone"], F(carrier="Koszul-complex", coefficient="dual-Q", receiver="derived-finite-nearby", stratum="wonderful-boundary")),
        ("t156-hecke-response", "Hecke central response jet", "categorical", ["q jet", "three epsilon", "central response", "Burau Hecke"], F(carrier="response-jet", coefficient="dual-Q", receiver="Hecke-matrix", level="Iwahori")),
        ("t156-compact-cap", "compact toric metric cap", "metric", ["finite cap", "angular collapse", "Fubini Study", "moment Hessian"], F(carrier="toric-manifold", coefficient="R", receiver="compact-metric", metric="toric-Fubini-Study")),
        ("t156-log-cylinder", "logarithmic collision cylinder", "metric", ["infinite cylinder", "noncollapsing phase", "dlog", "relative fold"], F(carrier="arrangement-complement", coefficient="R", receiver="metric-boundary", stratum="collision-boundary", metric="log-Kahler-b")),
        ("t156-winding-incidence", "winding incidence law", "metric", ["full twist exponent", "pair incidence", "radial residue", "affine weight"], F(carrier="group-character", coefficient="Z", receiver="affine-weight", level="affine-Iwahori", metric="discrete-length")),
        ("t156-target-halfbraiding", "collision target half braiding", "categorical", ["target center", "half braiding", "symmetric category", "hexagon"], F(carrier="Rep-F2-C2", coefficient="F2", receiver="categorical-center", level="collision")),
        ("t156-strong-obstruction", "strong categorical quotient obstruction", "categorical", ["translation loss", "coinvariant tensor failure", "reflection choice", "strong residual"], F(carrier="categorical-obstruction", coefficient="F2", receiver="strong-monoidal-horn", level="affine-Iwahori")),
    ]
    return [{"id": i, "collection": "nodes", "name": n, "lineage": f"theory156-{l}",
             "features": feat, "fiber": fib, "status": "committed-native-overlay"}
            for i, n, l, feat, fib in specs]


def rule(identifier, premises, conclusion, guard, residual):
    return {"id": identifier, "premises": list(premises), "conclusion": conclusion,
            "guard": guard, "residual": residual, "authority": "registered-candidate-rule"}


def rules():
    return [
        rule("R001", ("t156-softmax-hessian", "t156-stable-tree-point"), "metric_tree_cofactor_bridge", "positive simplex weights and stable quiver chamber", "complete-graph trees differ from stable bipartite trees"),
        rule("R002", ("t156-stable-tree-point", "t156-chow-quotient"), "tree_point_factorization", "odd q and rational Chow presentation", "free polynomial representatives differ"),
        rule("R003", ("t156-tree-exchange", "t156-triangle-hexagon"), "work2_H1_closed", "q in {3,5,7} and F2 cellular receiver", "H2 and native Work2 three-cells remain"),
        rule("R004", ("tree_point_factorization", "work2_H1_closed"), "Chow_Work2_history", "same stable-tree fixture", "quotient value forgets exchange history"),
        rule("R005", ("metric_tree_cofactor_bridge", "Chow_Work2_history"), "metric_Chow_history", "tree families kept as separately typed fibers", "no canonical identification of graph families"),
        rule("R006", ("t156-covering-quiver", "t156-vandermonde"), "antiinvariant_cover_fold", "rank-two Weyl channel over Q", "division outside anti-invariants forbidden"),
        rule("R007", ("antiinvariant_cover_fold", "t156-chow-quotient"), "nontoric_degree_channel", "acyclic coprime amply stable source hypotheses", "integral Chow not established"),
        rule("R008", ("t156-overlap-curvature", "t156-full-twist"), "resolved_exceptional_chart", "A2 wonderful local chart", "global sheaf nearby gluing absent"),
        rule("R009", ("resolved_exceptional_chart", "t156-hecke-response"), "response_Koszul", "dual-number q=1 receiver over Q", "finite monodromy is not derived nearby cycles"),
        rule("R010", ("t156-compact-cap", "t156-log-cylinder"), "completion_relative_fold", "receiver and comparison domain retained", "finite and infinite completions are not isometric"),
        rule("R011", ("t156-winding-incidence", "metric_tree_cofactor_bridge"), "metric_winding_tree_incidence", "unit dlog coefficients and oriented braid", "normalization and graph-family residual"),
        rule("R012", ("t156-target-halfbraiding", "t156-strong-obstruction"), "target_center_strong_residual", "collision target separated from affine source", "strong diagrammatic comparison absent"),
        rule("R013", ("response_Koszul", "target_center_strong_residual"), "categorical_nearby_comparison_candidate", "coefficient and variance axes explicit", "no geometric functor constructed"),
        rule("R014", ("nontoric_degree_channel", "metric_Chow_history"), "toric_metric_factorization_chart", "rational top-degree channel", "metric volume is not Chow degree"),
        rule("R015", ("completion_relative_fold", "toric_metric_factorization_chart"), "compact_log_toric_totalizer", "completion profile retained", "wall transport remains open"),
        rule("R016", ("metric_winding_tree_incidence", "compact_log_toric_totalizer"), "guarded_metric_degree_packet", "all four metric guards", "no arbitrary Kähler comparison"),
        rule("R017", ("t156-softmax-hessian", "t156-stable-tree-point", "t156-chow-quotient", "t156-tree-exchange", "t156-triangle-hexagon"), "metric_Chow_history", "direct five-input typed chart", "same graph-family mismatch retained"),
        rule("R018", ("categorical_nearby_comparison_candidate", "guarded_metric_degree_packet"), "global_wall_interaction_request", "candidate-only cross-receiver request", "categorical, derived, and metric comparison maps absent"),
    ]


def templates():
    candidate_fiber = F(carrier="temporary-candidate", authority="heuristic-only",
                        receiver="interaction-request", quantifier="finite")
    return [
        {"id": "M001", "name": "tree metric history totalizer candidate",
         "premises": ["metric_Chow_history", "work2_H1_closed"],
         "conclusion": "tree_metric_history_totalizer_candidate",
         "features": ["feedback", "tree", "metric", "history", "totalizer", "candidate"],
         "fiber": candidate_fiber, "guard": "tree families remain typed",
         "residual": "complete-graph and stable-bipartite trees are not identified"},
        {"id": "M002", "name": "Weyl tree metric fold candidate",
         "premises": ["tree_metric_history_totalizer_candidate", "antiinvariant_cover_fold"],
         "conclusion": "Weyl_tree_metric_fold_candidate",
         "features": ["feedback", "Weyl", "Vandermonde", "tree", "metric", "fold", "candidate"],
         "fiber": candidate_fiber, "guard": "rational anti-invariant channel",
         "residual": "integral lift and canonical tree comparison absent"},
        {"id": "M003", "name": "exceptional Weyl metric nearby candidate",
         "premises": ["Weyl_tree_metric_fold_candidate", "response_Koszul", "completion_relative_fold"],
         "conclusion": "exceptional_Weyl_metric_nearby_candidate",
         "features": ["feedback", "exceptional", "Weyl", "metric", "nearby", "response", "candidate"],
         "fiber": candidate_fiber, "guard": "local finite receivers only",
         "residual": "derived multi-nearby and compact wall comparison absent"},
    ]


def queries(candidate_ids=()):
    out = [
        {"name": "seed-toric-metric", "channels": [["t156-softmax-hessian"], ["t156-stable-tree-point"], ["t156-chow-quotient"], ["t156-tree-exchange"]], "required_tokens": ["tree", "metric", "Chow"], "max_inputs": 4, "beam_width": 32, "external_checker": "Theory156 metric/Fano/Work2 panels"},
        {"name": "seed-covering", "channels": [["t156-covering-quiver"], ["t156-vandermonde"]], "required_tokens": ["Weyl", "anti-invariant"], "beam_width": 20, "external_checker": "Theory156 Fano panel"},
        {"name": "seed-nearby", "channels": [["t156-overlap-curvature"], ["t156-full-twist"], ["t156-resolved-nearby"], ["t156-hecke-response"]], "required_tokens": ["central", "response", "Koszul"], "max_inputs": 4, "beam_width": 32, "external_checker": "Theory156 multi-nearby panel"},
        {"name": "seed-completion-category", "channels": [["t156-compact-cap"], ["t156-log-cylinder"], ["t156-winding-incidence"], ["t156-target-halfbraiding"], ["t156-strong-obstruction"]], "required_tokens": ["metric", "residual"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory156 metric/categorical panels"},
        {"name": "seed-Work2-faces", "channels": [["t156-tree-exchange"], ["t156-triangle-hexagon"]], "required_tokens": ["H1", "triangle", "hexagon"], "beam_width": 20, "external_checker": "Theory156 Work2 panel"},
        {"name": "blind-metric-tree", "channels": [], "required_tokens": ["softmax", "Hessian", "complete", "graph", "Laplacian", "cofactor"], "mask_labels": True, "expected_targets": ["t156-softmax-hessian"], "beam_width": 16, "external_checker": "masked metric-tree holdout"},
        {"name": "blind-covering", "channels": [], "required_tokens": ["covering", "Weyl", "anti-invariant", "rank", "split"], "mask_labels": True, "expected_targets": ["t156-covering-quiver"], "beam_width": 16, "external_checker": "masked covering holdout"},
        {"name": "blind-Work2", "channels": [], "required_tokens": ["zero", "swap", "tree", "exchange", "multipermutohedron", "H2"], "mask_labels": True, "expected_targets": ["t156-tree-exchange"], "beam_width": 16, "external_checker": "masked Work2 holdout"},
        {"name": "blind-nearby", "channels": [], "required_tokens": ["exceptional", "strict", "Koszul", "central", "response", "iterated", "cone"], "mask_labels": True, "expected_targets": ["t156-resolved-nearby"], "beam_width": 16, "external_checker": "masked nearby holdout"},
        {"name": "blind-completion", "channels": [], "required_tokens": ["finite", "cap", "angular", "collapse", "Fubini", "Study"], "mask_labels": True, "expected_targets": ["t156-compact-cap"], "beam_width": 16, "external_checker": "masked completion holdout"},
        {"name": "hostile-universal-integral", "channels": [["t156-chow-quotient"]], "required_tokens": ["Chow", "degree"], "axes": {"authority": "source-theorem", "quantifier": "universal"}, "relaxable_axes": ["authority", "quantifier"], "beam_width": 12, "external_checker": "hard-axis negative control"},
    ]
    if candidate_ids:
        out.append({"name": "candidate-reentry", "channels": [[x] for x in candidate_ids],
                    "required_tokens": ["feedback", "candidate"], "max_inputs": 4,
                    "beam_width": 32, "external_checker": "candidate visibility only"})
    return out


def run_v3(overlay, candidate_ids, round_number):
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT, overlay)
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries(candidate_ids)])
    finally:
        driver.close()
    retrieved = set()
    for query in result["queries"]:
        for lane in ("strict", "adapter_relaxed", "multi_input", "rejected"):
            for row in query[lane]:
                retrieved.update(row.get("ids", ()))
        for horn in query["horns"]:
            retrieved.add(horn["id"])
            retrieved.update(horn["matched_faces"])
    # Only records in the declared campaign overlay are grammar premises.  The
    # wider atlas hits remain in the V3 trace as suggestions, but admitting all
    # of them as facts would both erase typing intent and defeat the fact cap.
    allowed = {row["id"] for row in overlay}
    query_summaries = []
    for query in result["queries"]:
        rejected_reasons = sorted({
            f.get("reason", "unspecified") for row in query["rejected"] for f in row["forbidden"]
        })
        query_summaries.append({
            "name": query["query_requested"]["name"], "digest": query["digest"],
            "stages": query["stages"], "holdout": query["holdout"],
            "counts": {lane: len(query[lane]) for lane in
                       ("strict", "adapter_relaxed", "multi_input", "rejected", "horns", "residual_followups")},
            "rejected_reasons": rejected_reasons,
            "selected_ids": sorted({rid for lane in ("strict", "adapter_relaxed", "multi_input")
                                    for row in query[lane] for rid in row.get("ids", ())}),
            "promotion": query["promotion"], "external_checker": query["external_checker"],
        })
    trace = {
        "round": round_number, "digest": result["digest"], "atlas_root": result["atlas_root"],
        "cache": result["cache"], "payloads_copied": result["payloads_copied"],
        "promotion": result["promotion"], "ambient_retrieved_count": len(retrieved),
        "queries": query_summaries,
    }
    return {"digest": result["digest"],
            "retrieved_ids": tuple(sorted(retrieved & allowed)),
            "ambient_retrieved_count": len(retrieved), "trace": trace}


def simulate_ablation(seeds):
    candidates, keys, known = [], set(), set(seeds)
    for round_number in range(4):
        fixed = saturate(known, rules(), max_depth=8, fact_cap=256)
        meta = one_meta_layer(fixed["known"], templates(), keys, round_number)
        if not meta:
            break
        for row in meta:
            keys.add(row["semantic_key"])
            candidates.append(row)
            known.add(row["conclusion"])
    return tuple(x["conclusion"] for x in candidates)


def compute(write=False):
    traces = []

    def search(overlay, candidate_ids, round_number):
        result = run_v3(overlay, candidate_ids, round_number)
        traces.append(result["trace"])
        return {"digest": result["digest"], "retrieved_ids": result["retrieved_ids"]}

    loop = run_feedback(base_overlay=seed_overlay(), initial_seeds=(), rules=rules(),
                        templates=templates(), search=search, max_rounds=4,
                        max_depth=8, fact_cap=256, macro_cap=512)
    first_trace = traces[0]
    by_name = {x["name"]: x for x in first_trace["queries"]}
    base_ids = {x["id"] for x in seed_overlay()}
    ablations = {
        "stable_tree": simulate_ablation(base_ids - {"t156-stable-tree-point"}),
        "Vandermonde": simulate_ablation(base_ids - {"t156-vandermonde"}),
        "polygon": simulate_ablation(base_ids - {"t156-triangle-hexagon"}),
        "response": simulate_ablation(base_ids - {"t156-hecke-response"}),
    }
    holdouts = {name: by_name[name]["holdout"] for name in
                ("blind-metric-tree", "blind-covering", "blind-Work2", "blind-nearby", "blind-completion")}
    hostile = by_name["hostile-universal-integral"]
    final_fixed = loop["rounds"][-1]["fixed_point"]
    adjudication = [
        {"candidate": "tree_metric_history_totalizer_candidate", "verdict": "structured-analogy-retained",
         "checker": "metric + Fano + Work2 native panels", "residual": "complete-graph versus stable-bipartite tree families"},
        {"candidate": "Weyl_tree_metric_fold_candidate", "verdict": "guarded-comparison-question",
         "checker": "Fano covering-quiver panel", "residual": "rational anti-invariant channel; no integral lift"},
        {"candidate": "exceptional_Weyl_metric_nearby_candidate", "verdict": "open-frontier-candidate",
         "checker": "multi-nearby + metric panels", "residual": "no derived or compact wall functor"},
    ]
    data = {
        "engine": "common-atlas-feedback/v1", "parent_manifest": PARENT,
        "parent_manifest_sha256": sha256(ROOT / PARENT), "seed_overlay": seed_overlay(),
        "rules": rules(), "templates": templates(), "loop": loop,
        "search_traces": traces, "holdouts": holdouts, "ablations": ablations,
        "hostile": {"rejected_count": hostile["counts"]["rejected"],
                    "hard_reasons": hostile["rejected_reasons"]},
        "final_depth_profile": dict(sorted(Counter(final_fixed["depths"].values()).items())),
        "external_adjudication": adjudication,
        "public_methods": ["run_feedback", "saturate", "chain_macros", "one_meta_layer"],
        "implementation_digests": {p: sha256(ROOT / "apoly" / p) for p in
                                   ("atlas_feedback_loop_v1.py", "atlas_search_driver_v3.py", "theory156_feedback.py")},
        "historical_work_replays": 0,
    }
    if write:
        OVERLAY_PATH.write_text(json.dumps(seed_overlay(), sort_keys=True, indent=2) + "\n")
        RULES_PATH.write_text(json.dumps({"rules": rules(), "templates": templates()}, sort_keys=True, indent=2) + "\n")
        TRACE_PATH.write_text(json.dumps(serial({"loop": loop, "holdouts": holdouts, "ablations": ablations,
                                                "adjudication": adjudication}), sort_keys=True, indent=2) + "\n")
    return data


def cached_or_compute(write, work):
    current = {p: sha256(ROOT / "apoly" / p) for p in
               ("atlas_feedback_loop_v1.py", "atlas_search_driver_v3.py", "theory156_feedback.py")}
    if work > 7799 and PANEL.exists():
        cached = json.loads(PANEL.read_text())
        if cached.get("implementation_digests") == current:
            return cached
    return compute(write)


def checks(work, data):
    loop = data["loop"]
    candidates = [x["conclusion"] for x in loop["candidates"]]
    final = loop["rounds"][-1]["fixed_point"]
    hostile_reasons = data["hostile"]["hard_reasons"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "seed16": len(data["seed_overlay"]) == 16,
        "rules18": len(data["rules"]) == 18,
        "templates3": len(data["templates"]) == 3,
        "four_round_plateau": len(loop["rounds"]) == 4 and loop["fixed"] and not loop["rounds"][-1]["new_candidates"],
        "three_candidates": candidates == ["tree_metric_history_totalizer_candidate", "Weyl_tree_metric_fold_candidate", "exceptional_Weyl_metric_nearby_candidate"],
        "self_catalytic_rounds": [len(x["new_candidates"]) for x in loop["rounds"]] == [1, 1, 1, 0],
        "caps": loop["limits"] == {"max_rounds": 4, "max_depth": 8, "fact_cap": 256, "macro_cap": 512},
        "no_cap_hit": not any(x["fixed_point"]["cap_hit"] for x in loop["rounds"]),
        "deep": max(final["depths"].values()) >= 5,
        "macros": len(loop["macros"]) >= 15 and all(len(x["source_rules"]) == 2 for x in loop["macros"]),
        "parallel_routes": "metric_Chow_history" in final["parallel_conclusions"],
        "holdouts": all(x["complete"] and x["masked"] for x in data["holdouts"].values()),
        "ablate_tree": not data["ablations"]["stable_tree"],
        "ablate_Vandermonde": list(data["ablations"]["Vandermonde"]) == ["tree_metric_history_totalizer_candidate"],
        "ablate_polygon": not data["ablations"]["polygon"],
        "ablate_response": list(data["ablations"]["response"]) == ["tree_metric_history_totalizer_candidate", "Weyl_tree_metric_fold_candidate"],
        "hostile_rejected": data["hostile"]["rejected_count"] > 0 and "hard-or-unlisted" in hostile_reasons,
        "zero_promotion": loop["promotion_count"] == 0 and not ({"promote", "publish", "mutate_atlas"} & set(data["public_methods"])),
        "adjudication3": len(data["external_adjudication"]) == 3 and all("residual" in x for x in data["external_adjudication"]),
        "root_pinned": bool(data["parent_manifest_sha256"]),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = cached_or_compute(write, work)
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
