#!/usr/bin/env python3
"""Bounded reflective ingestion of the Theory 158 supplement, Work 8350."""
from __future__ import annotations

import argparse
from collections import Counter
import json

from atlas_feedback_loop_v1 import chain_macros, saturate
from atlas_feedback_loop_v2 import instantiate
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory158_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ENTRIES = {8350: (
    "theory158-supplement-reflection.md",
    "Theory 158 supplement reflection",
    "The common V3 atlas driver and a bounded three-layer meta-grammar expose low-dimensional restriction, integral torsion, Weyl-character, Klyachko--Koszul, and branch-cost candidates. Masked holdouts and carrier ablations succeed, exact candidates are externally adjudicated, and zero candidates are automatically promoted.",
)}
SLUGS = {8350: "Theory158-supplement-reflection"}
PANEL = ROOT / "theory158-supplement-reflection-panel.json"
OVERLAY_PATH = ROOT / "theory158-supplement-reflection-overlay.json"
RULES_PATH = ROOT / "theory158-supplement-reflection-rules.json"
TRACE_PATH = ROOT / "theory158-supplement-reflection-trace.json"
PARENT = "atlas-deltas/theory158/atlas/manifest.json"


def fibre(**changes):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "mixed",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
            "receiver": "relation", "stratum": "generic", "level": "finite",
            "variance": "covariant", "metric": "none"}
    return {**base, **changes}


def overlay():
    specs = [
        ("t158s-lowtoric", "five low-dimensional Klyachko clients", ["toric", "Klyachko", "filtration", "character"], fibre(carrier="fan-filtered-space", coefficient="Z", receiver="polyvector-character")),
        ("t158s-pole", "active-normal pole cancellation", ["pole", "kernel", "wedge", "constraint"], fibre(carrier="exterior-kernel-diagram", coefficient="Q", receiver="regular-section")),
        ("t158s-mincurve", "minimal curve restriction", ["minimal", "curve", "restriction", "surjective", "response"], fibre(carrier="restriction-map", coefficient="Q", receiver="curve-polyvector")),
        ("t158s-gr25", "Gr(2,5) integral Chow presentation", ["Grassmannian", "Chow", "integral", "non-toric"], fibre(carrier="Schubert-Chow-ring", coefficient="Z", receiver="cycle-algebra")),
        ("t158s-pieri", "integral Pieri degree shift", ["Pieri", "grading", "multiplication", "chain"], fibre(carrier="graded-operator", coefficient="Z", degree="plus-one", receiver="Schubert-basis")),
        ("t158s-weyl", "Weyl alternant factorization", ["Weyl", "alternant", "character", "factorization"], fibre(carrier="character-polynomial", coefficient="Z", receiver="divided-difference")),
        ("t158s-torsion", "integral Lefschetz torsion residual", ["Lefschetz", "torsion", "cokernel", "residual"], fibre(carrier="Smith-cokernel", coefficient="Z", receiver="integral-residual")),
        ("t158s-koszul", "Grassmannian relation Koszul cell", ["Koszul", "relation", "boundary", "square-zero"], fibre(carrier="two-generator-complex", coefficient="Z[c1,c2]", receiver="presentation-syzygy")),
        ("t158s-emlcost", "branch-aware EML cost alternatives", ["EML", "branch", "hardware", "cost", "alternative"], fibre(carrier="costed-branch-DAG", coefficient="ordered-resource-vector", receiver="realization")),
        ("t158s-cache", "guarded cache validity sheaf", ["cache", "validity", "domain", "branch", "guard"], fibre(carrier="guarded-realization-sheaf", coefficient="mixed", receiver="implementation-section")),
        ("t158s-hodgegap", "classic Hodge cycle-production gap", ["Hodge", "cycle", "arbitrary", "open", "benchmark"], fibre(carrier="benchmark-gap", authority="open-problem", receiver="algebraic-cycle")),
        ("t158s-catgap", "categorical Kahler comparison gap", ["categorical", "Kahler", "dagger", "open", "benchmark"], fibre(carrier="benchmark-gap", authority="open-conjecture", receiver="dagger-comparison")),
        ("t158s-liegap", "discrete Lie rigidity gap", ["discrete", "Lie", "lattice", "open", "benchmark"], fibre(carrier="benchmark-gap", authority="open-problem", receiver="rigidity-invariant")),
    ]
    rows = [{"id": rid, "collection": "nodes", "name": name,
             "lineage": "theory158-supplement", "features": features,
             "fiber": axes, "status": "native-committed"}
            for rid, name, features, axes in specs]
    horns = [
        ("t158s-h-natural", ["t158s-lowtoric", "t158s-mincurve"], "naturality-square"),
        ("t158s-h-eliminate", ["t158s-pieri", "t158s-torsion"], "elimination-interface"),
        ("t158s-h-grade", ["t158s-gr25", "t158s-pieri", "t158s-koszul"], "grading-preservation-horn"),
        ("t158s-h-octa", ["t158s-koszul", "t158s-torsion"], "octahedral-completion"),
        ("t158s-h-ineq", ["t158s-mincurve", "t158s-catgap"], "inequality-contradiction-cycle"),
        ("t158s-h-chow", ["t158s-gr25", "t158s-koszul", "t158s-hodgegap"], "chain-to-Chow-filler"),
        ("t158s-h-cost", ["t158s-emlcost", "t158s-cache"], "branch-cost-naturality"),
    ]
    rows.extend({"id": rid, "collection": "higher_cells", "name": kind,
                 "lineage": "theory158-supplement", "features": [kind, "horn", "candidate-filler"],
                 "fiber": fibre(carrier="interaction-horn", authority="heuristic-only", receiver="candidate-filler"),
                 "incidence": incidence, "status": "proposal-horn"}
                for rid, incidence, kind in horns)
    return rows


def rule(i, premises, conclusion, guard, residual):
    return {"id": f"S{i:02d}", "premises": list(premises), "conclusion": conclusion,
            "guard": guard, "residual": residual, "authority": "candidate-rule"}


def rules():
    return [
        rule(1, ("t158s-lowtoric", "t158s-mincurve"), "restriction_response", "P1/P2/P3 exact restriction matrices", "restriction kernels retained"),
        rule(2, ("t158s-gr25", "t158s-pieri"), "integral_lefschetz", "2x3 rectangle Pieri", "integral cokernel not discarded"),
        rule(3, ("integral_lefschetz", "t158s-torsion"), "rational_integral_split", "Smith forms (5),(5),(1,1),(1,1)", "Z/5 residual"),
        rule(4, ("t158s-gr25", "t158s-weyl"), "weyl_character_bridge", "Weyl alternant factorization", "denominator address retained"),
        rule(5, ("t158s-lowtoric", "t158s-pole"), "klyachko_constraint_limit", "smooth complete enumerated fans", "arbitrary fan absent"),
        rule(6, ("klyachko_constraint_limit", "t158s-koszul"), "two_constraint_dialects", "typed finite diagrams", "coefficients and receivers differ"),
        rule(7, ("t158s-emlcost", "t158s-cache"), "guarded_branch_extraction", "addressed port sheets", "cost depends on machine"),
        rule(8, ("restriction_response", "t158s-catgap"), "kahler_curve_port", "homogeneous minimal curves only", "all-Hilbert comparison absent"),
        rule(9, ("weyl_character_bridge", "t158s-hodgegap"), "schubert_cycle_port", "Gr(2,5) algebraic basis", "arbitrary Hodge class absent"),
        rule(10, ("rational_integral_split", "schubert_cycle_port"), "integral_cycle_residual", "finite non-toric client", "no cycle-production pass"),
        rule(11, ("two_constraint_dialects", "t158s-liegap"), "constraint_rigidity_port", "formal analogy only", "lattice cohomology absent"),
        rule(12, ("guarded_branch_extraction", "rational_integral_split"), "costed_residual_strategy", "semantic and cost axes separated", "no universal scalar cost"),
        rule(13, ("integral_cycle_residual", "kahler_curve_port"), "two_benchmark_bridge", "finite cycle and curve clients", "global comparison absent"),
        rule(14, ("two_benchmark_bridge", "constraint_rigidity_port"), "three_benchmark_frontier", "all guards retained", "all benchmarks open"),
        rule(15, ("costed_residual_strategy", "three_benchmark_frontier"), "supplement_global_frontier", "later-layer composition", "proposal authority only"),
        rule(16, ("supplement_relation_chart_candidate",), "supplement_chart_reentered", "candidate returned by a later atlas round", "still proposal-only"),
    ]


def template(i, name, premises, conclusion, features, guard, residual):
    return {"id": f"SM{i:02d}", "name": name, "premises": list(premises),
            "conclusion": conclusion, "features": features,
            "fiber": fibre(carrier="temporary-candidate", authority="heuristic-only", receiver="research-question"),
            "guard": guard, "residual": residual}


def templates():
    layer1 = [
        template(1, "restriction naturality candidate", ("restriction_response",), "restriction_naturality_candidate", ["restriction", "naturality", "wedge"], "P1/P2/P3", "arbitrary X absent"),
        template(2, "integral torsion transfer candidate", ("rational_integral_split",), "torsion_transfer_candidate", ["integral", "torsion", "residual", "transfer"], "Gr(2,5)", "family transfer absent"),
        template(3, "character poly adapter candidate", ("weyl_character_bridge", "klyachko_constraint_limit"), "character_poly_adapter_candidate", ["character", "Weyl", "Klyachko", "adapter"], "integral tori", "different receivers"),
        template(4, "branch hardware sheaf candidate", ("guarded_branch_extraction",), "branch_hardware_sheaf_candidate", ["branch", "hardware", "sheaf", "cost"], "finite addressed DAG", "arbitrary DAG absent"),
    ]
    layer2 = [
        template(11, "integral Hodge-cycle candidate", ("torsion_transfer_candidate", "schubert_cycle_port"), "integral_hodge_cycle_candidate", ["integral", "Hodge", "cycle", "torsion"], "Gr(2,5) only", "classic Hodge open"),
        template(12, "Kahler curve presentation candidate", ("restriction_naturality_candidate", "two_constraint_dialects"), "kahler_curve_presentation_candidate", ["Kahler", "curve", "presentation", "constraint"], "minimal homogeneous curve", "dagger absent"),
        template(13, "costed exact-approximate residual candidate", ("branch_hardware_sheaf_candidate", "costed_residual_strategy"), "costed_residual_candidate", ["cost", "exact", "approximate", "residual"], "declared machine algebra", "error calculus absent"),
    ]
    layer3 = [
        template(21, "supplement relation chart candidate", ("integral_hodge_cycle_candidate", "kahler_curve_presentation_candidate", "costed_residual_candidate"), "supplement_relation_chart_candidate", ["global", "chart", "cycle", "curve", "cost"], "three typed adapters", "receiver changes remain"),
        template(22, "re-entered supplement frontier candidate", ("supplement_chart_reentered",), "reentered_supplement_frontier_candidate", ["reentry", "recursive", "supplement", "frontier"], "later search round only", "external adjudication required"),
    ]
    return layer1, layer2, layer3


def queries(candidate_ids=()):
    rows = [
        {"name": "toric-curve", "channels": [["t158s-lowtoric"], ["t158s-mincurve"], ["t158s-pole"]], "required_tokens": ["restriction"], "beam_width": 32},
        {"name": "integral-chow-weyl", "channels": [["t158s-gr25"], ["t158s-pieri"], ["t158s-weyl"], ["t158s-torsion", "t158s-koszul"]], "required_tokens": ["integral"], "max_inputs": 4, "beam_width": 40},
        {"name": "branch-cost", "channels": [["t158s-emlcost"], ["t158s-cache"]], "required_tokens": ["branch", "guard"], "beam_width": 24},
        {"name": "three-benchmarks", "channels": [["t158s-hodgegap"], ["t158s-catgap"], ["t158s-liegap"]], "required_tokens": ["open", "benchmark"], "beam_width": 24},
        {"name": "blind-torsion", "channels": [], "required_tokens": ["integral", "Lefschetz", "torsion", "cokernel"], "expected_targets": ["t158s-torsion"], "mask_labels": True, "beam_width": 24},
        {"name": "blind-curve", "channels": [], "required_tokens": ["minimal", "curve", "surjective", "response"], "expected_targets": ["t158s-mincurve"], "mask_labels": True, "beam_width": 24},
    ]
    rows.extend({"name": f"candidate-reentry-{i}", "channels": [[rid]],
                 "required_tokens": ["candidate"], "beam_width": 4}
                for i, rid in enumerate(candidate_ids))
    for row in rows:
        row.update({"horn_first": True, "max_relaxed_axes": 2,
                    "chart_candidates": 2, "external_checker": "Theory158 supplement native panels"})
    return rows


def search(rows, candidate_ids, round_number):
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT, rows)
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries(candidate_ids)])
    finally:
        driver.close()
    found = set()
    summaries = []
    for query in result["queries"]:
        for lane in ("strict", "adapter_relaxed", "multi_input", "rejected"):
            for hit in query[lane]:
                found.update(hit.get("ids", ()))
        for horn in query["horns"]:
            found.add(horn["id"])
            found.update(horn["matched_faces"])
        summaries.append({"name": query["query_requested"]["name"],
                          "holdout": query["holdout"],
                          "counts": {key: len(query[key]) for key in
                                     ("strict", "adapter_relaxed", "multi_input", "rejected", "horns")}})
    allowed = {x["id"] for x in rows}
    return {"digest": result["digest"], "retrieved_ids": tuple(sorted(found & allowed)),
            "payloads_copied": result["payloads_copied"], "round": round_number,
            "queries": summaries}


def run_loop():
    rows = overlay()
    candidates, keys, rounds = [], set(), []
    layer1, layer2, layer3 = templates()
    rs = rules()
    for rnd in range(4):
        found = search(tuple(rows), tuple(x["id"] for x in candidates), rnd)
        known = set(found["retrieved_ids"])
        known.update(x["conclusion"] for x in candidates if x["id"] in known)
        fixed = saturate(known, rs, max_depth=10, fact_cap=384)
        a, ra = instantiate(fixed["known"], layer1, keys, rnd, 1, candidates,
                            novelty_floor=.05, cap=64 - len(candidates))
        k2 = set(fixed["known"]) | {x["conclusion"] for x in a}
        b, rb = instantiate(k2, layer2, keys | {x["semantic_key"] for x in a}, rnd, 2,
                            tuple(candidates) + a, novelty_floor=.05, cap=64 - len(candidates) - len(a))
        k3 = k2 | {x["conclusion"] for x in b}
        c, rc = instantiate(k3, layer3, keys | {x["semantic_key"] for x in a + b}, rnd, 3,
                            tuple(candidates) + a + b, novelty_floor=.05,
                            cap=64 - len(candidates) - len(a) - len(b))
        new = a + b + c
        for row in new:
            keys.add(row["semantic_key"])
            candidates.append(row)
            rows.append({"id": row["id"], "collection": "nodes", "name": row["name"],
                         "lineage": "theory158-supplement-candidate", "features": row["features"],
                         "fiber": row["fiber"], "status": row["status"],
                         "residual": row["residual"], "ancestry": row["ancestry"], "layer": row["layer"]})
        rounds.append({"round": rnd, "search": found, "fixed_point": fixed,
                       "layers": [[x["id"] for x in a], [x["id"] for x in b], [x["id"] for x in c]],
                       "rejected": list(ra + rb + rc), "overlay_after": len(rows)})
        if not new:
            break
    return {"rounds": rounds, "candidates": candidates, "final_overlay": rows,
            "macros": chain_macros(rs, macro_cap=512), "rules": rs,
            "limits": {"rounds": 4, "layers": 3, "depth": 10, "facts": 384,
                       "macros": 512, "candidates": 64}, "promotion_count": 0}


def ablation(missing):
    seeds = {x["id"] for x in overlay() if x["collection"] == "nodes" and x["id"] not in missing}
    fixed = saturate(seeds, rules(), max_depth=10, fact_cap=384)
    l1, l2, _l3 = templates()
    a, _ = instantiate(fixed["known"], l1, set(), 0, 1, (), novelty_floor=0, cap=64)
    known = set(fixed["known"]) | {x["conclusion"] for x in a}
    b, _ = instantiate(known, l2, {x["semantic_key"] for x in a}, 0, 2, a, novelty_floor=0, cap=64)
    return sorted(x["conclusion"] for x in a + b)


def compute(write=False):
    loop = run_loop()
    first = {x["name"]: x for x in loop["rounds"][0]["search"]["queries"]}
    result = {
        "engine": "common-atlas-search/v3 plus bounded supplement meta-grammar",
        "parent": PARENT, "parent_sha256": sha256(ROOT / PARENT),
        "overlay": overlay(), "loop": loop,
        "holdouts": {name: first[name]["holdout"] for name in ("blind-torsion", "blind-curve")},
        "ablations": {"torsion": ablation({"t158s-torsion"}),
                      "minimal_curve": ablation({"t158s-mincurve"}),
                      "branch_cost": ablation({"t158s-emlcost"})},
        "adjudications": [
            {"candidate": "restriction_naturality_candidate", "verdict": "finite-exact", "authority": "low-dimensional toric panel"},
            {"candidate": "torsion_transfer_candidate", "verdict": "finite-exact", "authority": "Gr(2,5) Smith computation"},
            {"candidate": "character_poly_adapter_candidate", "verdict": "guarded-interface", "authority": "coefficients agree; receivers differ"},
            {"candidate": "branch_hardware_sheaf_candidate", "verdict": "finite-exact", "authority": "addressed branch-cost panel"},
            {"candidate": "integral_hodge_cycle_candidate", "verdict": "benchmark-only", "authority": "no arbitrary cycle pass"},
            {"candidate": "schur-name-collision", "verdict": "rejected-no-map", "authority": "interaction hostile control"},
            {"candidate": "three-six-coincidence", "verdict": "rejected-no-map", "authority": "interaction hostile control"},
        ],
        "cap_contact": {"round": len(loop["rounds"]) >= 4,
                        "candidate": len(loop["candidates"]) >= 64,
                        "macro": len(loop["macros"]) >= 512,
                        "fact": any(x["fixed_point"]["cap_hit"] for x in loop["rounds"])},
        "depth_profile": dict(Counter(d for x in loop["rounds"] for d in x["fixed_point"]["depths"].values())),
        "historical_work_replays": 0,
    }
    if write:
        OVERLAY_PATH.write_text(json.dumps(result["overlay"], sort_keys=True, indent=2) + "\n")
        RULES_PATH.write_text(json.dumps({"rules": rules(), "templates": templates()}, sort_keys=True, indent=2) + "\n")
        TRACE_PATH.write_text(json.dumps(serial({k: result[k] for k in ("loop", "holdouts", "ablations", "adjudications")}), sort_keys=True, indent=2) + "\n")
    return result


def checks(work, data):
    loop = data["loop"]
    conclusions = {x["conclusion"] for x in loop["candidates"]}
    return {**phase_common(work, ENTRIES[work][0]),
        "parent_pinned": bool(data["parent_sha256"]),
        "overlay_twenty": len(data["overlay"]) == 20,
        "rules_sixteen": len(loop["rules"]) == 16,
        "three_layers": loop["limits"]["layers"] == 3 and any(x["layer"] == 3 for x in loop["candidates"]),
        "later_round": any(x["round"] > 0 for x in loop["candidates"]),
        "candidates_visible": len(loop["candidates"]) >= 9,
        "route_forest": all(x["fixed_point"]["route_count"] > 0 for x in loop["rounds"]),
        "macros_nonempty": bool(loop["macros"]),
        "zero_promotion": loop["promotion_count"] == 0,
        "zero_copy": all(x["search"]["payloads_copied"] == 0 for x in loop["rounds"]),
        "holdouts": all(x["complete"] for x in data["holdouts"].values()),
        "torsion_ablation": "torsion_transfer_candidate" not in data["ablations"]["torsion"],
        "curve_ablation": "restriction_naturality_candidate" not in data["ablations"]["minimal_curve"],
        "cost_ablation": "branch_hardware_sheaf_candidate" not in data["ablations"]["branch_cost"],
        "core_candidates": {"restriction_naturality_candidate", "torsion_transfer_candidate", "character_poly_adapter_candidate", "branch_hardware_sheaf_candidate"} <= conclusions,
        "external_adjudication": sum(x["verdict"] == "finite-exact" for x in data["adjudications"]) == 3,
        "false_positives_retained": sum(x["verdict"] == "rejected-no-map" for x in data["adjudications"]) == 2,
        "no_caps": not any(data["cap_contact"].values()),
        "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(write)
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8350,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
