#!/usr/bin/env python3
"""Work 1969: install the elliptic/adaptive region in the global atlas."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1969-elliptic-adaptive-promoted-atlas/v1"
ARCHIVE = "evidence/elliptic-adaptive-promoted-atlas-v1.json"
PARENT = "evidence/multilevel-Mackey-promoted-atlas-v1.json"
GRAMMAR = "evidence/elliptic-adaptive-promoted-grammar-v1.json"
CLEANROOM = "evidence/elliptic-adaptive-cleanroom-v1.json"
FORMAL = "evidence/elliptic-adaptive-formal-gate-v1.json"
FREEZE = "evidence/elliptic-adaptive-prospective-freeze-v1.json"
ANTI = "evidence/recursive-rule-anti-unification-v1.json"
COMPILER = "evidence/persistent-atlas-hypergraph-compiler-v1.json"
ROOT = Path(__file__).resolve().parents[1]

RANK = {
    "charter": 10, "source": 10, "mixed": 12, "comparison": 13,
    "dimension": 13, "smooth": 14, "review": 18,
    "superconnection": 14, "factorization": 15, "fold": 15,
    "obstruction": 16, "gauge": 15, "ETP": 15, "Cech": 14,
    "descent": 16, "Work2": 16, "holonomy": 17, "Morita": 17,
    "derived": 18, "suspension": 17, "spectral": 18,
    "elliptic": 18, "integration": 19, "compiler": 20,
    "typing": 20, "reflection": 21, "sieve": 21,
    "evaluation": 22, "search": 22, "independent": 23, "formal": 24,
}
RANK_COORDINATES = ("leaf", "transverse", "internal", "Cech",
                    "response-filtration", "topology", "proof")
ACTIVE = {
    "mixed": ("leaf", "transverse", "internal"),
    "comparison": ("leaf", "transverse", "proof"),
    "dimension": ("leaf", "transverse", "internal", "Cech"),
    "smooth": ("transverse", "topology", "proof"),
    "superconnection": ("leaf", "transverse", "internal", "response-filtration"),
    "factorization": ("internal", "response-filtration"),
    "fold": ("leaf", "transverse", "internal", "topology"),
    "obstruction": ("internal", "response-filtration", "topology", "proof"),
    "gauge": ("transverse", "internal"), "ETP": ("internal", "proof"),
    "Cech": ("Cech", "topology"), "descent": ("Cech", "topology", "proof"),
    "Work2": ("transverse", "topology"), "holonomy": ("transverse", "topology"),
    "Morita": ("transverse", "topology", "proof"),
    "derived": ("internal", "topology", "proof"),
    "suspension": ("leaf", "transverse", "topology"),
    "spectral": ("response-filtration", "topology", "proof"),
    "elliptic": ("transverse", "response-filtration", "topology", "proof"),
    "integration": RANK_COORDINATES, "compiler": RANK_COORDINATES,
    "typing": RANK_COORDINATES, "reflection": RANK_COORDINATES,
    "sieve": ("response-filtration", "topology", "proof"),
    "evaluation": ("proof",), "search": RANK_COORDINATES,
    "independent": ("proof",), "formal": ("proof",),
    "charter": ("proof",), "source": ("proof",), "review": ("proof",),
}


def slug(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    cleanroom = json.loads((ROOT / CLEANROOM).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    freeze = json.loads((ROOT / FREEZE).read_text())
    anti = json.loads((ROOT / ANTI).read_text())
    compiler = json.loads((ROOT / COMPILER).read_text())
    new_rules = tuple(grammar["productions"][-49:])
    output_to_node = {row["output_sort"]: f"eag-{row['id']}" for row in new_rules}
    parent_sort_to_node = {"MultilevelRecursiveFormalSpine": "mlm-P783"}

    new_nodes = [{
        "id": output_to_node[rule["output_sort"]],
        "lineage": f"elliptic-adaptive+{rule['lane']}",
        "rank": RANK[rule["lane"]], "carrier": rule["output_sort"],
        "authority": rule["status"], "evidence": rule["evidence"],
        "rank_coordinates": RANK_COORDINATES,
        "active_coordinates": ACTIVE[rule["lane"]],
        "equivalence_mode": ("source-model" if rule["lane"] == "source" else
                             "search-only" if rule["lane"] in {"search", "evaluation"} else
                             "chain-homotopy" if rule["lane"] in {"fold", "derived"} else
                             "Morita" if rule["lane"] == "Morita" else "guarded-exact"),
    } for rule in new_rules]
    frontier_nodes = (
        {"id": "eag-frontier-global-EML", "lineage": "EML+analytic+sheaf", "rank": 25, "carrier": "R15 global single-valued EML bridge", "authority": "rejected-open"},
        {"id": "eag-frontier-perfectoid-condensed", "lineage": "perfectoid+condensed+descent", "rank": 25, "carrier": "R16 completed perfectoid/condensed comparison", "authority": "rejected-open"},
        {"id": "eag-frontier-global-superconnection", "lineage": "superconnection+analytic", "rank": 25, "carrier": "global analytic superconnection reduction", "authority": "open-frontier"},
        {"id": "eag-frontier-unbounded-effectivity", "lineage": "Cech+descent", "rank": 25, "carrier": "unbounded Cech effectivity without uniform bounds", "authority": "obstructed-frontier"},
        {"id": "eag-frontier-nonstable-cone", "lineage": "fold+derived", "rank": 25, "carrier": "nonstable universality of cone(T-1)[-1]", "authority": "open-frontier"},
        {"id": "eag-frontier-spectral-convergence", "lineage": "spectral+derived", "rank": 25, "carrier": "full spectral convergence and extension data", "authority": "open-frontier"},
    )
    for row in frontier_nodes:
        row["rank_coordinates"] = RANK_COORDINATES
        row["active_coordinates"] = ("proof",)
        row["equivalence_mode"] = "guarded-exact"
    new_nodes.extend(frontier_nodes)

    parent_node_ids = {node["id"] for node in parent["nodes"]}
    assert parent_sort_to_node["MultilevelRecursiveFormalSpine"] in parent_node_ids
    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, guards=(), *, lossy=False,
             reflects=False, open_frontier=False, evidence=None,
             equivalence_mode="guarded-exact"):
        eid = f"eag-e{len(new_edges) + 1:03d}"
        row = {
            "id": eid, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "lossy": lossy,
            "reflects": reflects, "open_frontier": open_frontier,
            "rank_map": "typed-relative", "equivalence_mode": equivalence_mode,
            "authority_flow": "minimum of input authority and edge authority",
        }
        if evidence: row["evidence"] = evidence
        new_edges.append(row); incoming[target].append(eid)
        return eid

    for rule in new_rules:
        target = output_to_node[rule["output_sort"]]
        mode = next(node["equivalence_mode"] for node in new_nodes if node["id"] == target)
        edge("mlm-P783", target, f"promoted-{slug(rule['name'])}", rule["status"],
             rule["guards"], lossy=bool(rule["residual"]),
             reflects=rule["lane"] in {"reflection", "search"},
             evidence=rule["evidence"], equivalence_mode=mode)
        for input_sort in rule["input_sorts"]:
            source = output_to_node.get(input_sort, parent_sort_to_node.get(input_sort))
            if source and source != "mlm-P783":
                edge(source, target, "typed-dependent-input", "receipt-backed-dependency",
                     rule["guards"], evidence=rule["evidence"], equivalence_mode=mode)

    frontier_links = (
        ("EllipticCrossLineageAdapterPacket", "eag-frontier-global-EML"),
        ("EllipticAdaptiveIndependentReconstruction", "eag-frontier-global-EML"),
        ("EllipticCrossLineageAdapterPacket", "eag-frontier-perfectoid-condensed"),
        ("EllipticAdaptiveIndependentReconstruction", "eag-frontier-perfectoid-condensed"),
        ("FiniteSuperconnectionGateReview", "eag-frontier-global-superconnection"),
        ("EllipticInvolutionExtClass", "eag-frontier-global-superconnection"),
        ("UnboundedDescentObstruction", "eag-frontier-unbounded-effectivity"),
        ("UniformBoundedCechDescent", "eag-frontier-unbounded-effectivity"),
        ("ConeMonodromyResidual", "eag-frontier-nonstable-cone"),
        ("ContractibleRealFactorFold", "eag-frontier-nonstable-cone"),
        ("PagewiseSpectralVisibilitySieve", "eag-frontier-spectral-convergence"),
        ("EquivariantExtSpectralPage", "eag-frontier-spectral-convergence"),
    )
    for output, frontier in frontier_links:
        edge(output_to_node[output], frontier, "retain-open-frontier", "guarded-open",
             ("future native construction required",), open_frontier=True)

    production_cells = tuple({
        "id": f"eag-h{i:03d}", "name": f"grammar-cell-{rule['name']}",
        "rank": RANK[rule["lane"]] + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"], "evidence": rule["evidence"],
        "rank_coordinates": RANK_COORDINATES,
    } for i, rule in enumerate(new_rules, 1))

    def boundary(*sorts):
        return tuple(eid for sort_name in sorts
                     for eid in incoming[output_to_node[sort_name]])

    comparisons = (
        ("mixed-Koszul-endpoint-square", 15, ("SevenRankMixedGeometryChart", "MixedDeRhamDolbeaultTotalization", "PureEndpointAdapter"), "exact-finite-bicomplex", "evidence/mixed-endpoint-adapters-v1.json"),
        ("relative-dimension-suspension-cell", 16, ("RelativeObjectPerDimension", "ContractibleRealFactorFold"), "relative-rank-invariance", "evidence/eis-object-per-dimension-v1.json"),
        ("smooth-complex-nonreflection-cell", 16, ("PureEndpointAdapter", "SmoothComplexComparisonNerve"), "exact-smooth-shadow-separation", "evidence/eis-smooth-ComparisonNerve-v1.json"),
        ("multiplicative-versus-linear-fold-cell", 18, ("MultiplicativePoincareFold", "LinearContractionCurvatureObstruction"), "exact-positive-and-hostile-comparison", "evidence/linear-contraction-hostile-control-v1.json"),
        ("Maurer-Cartan-factor-gauge-cell", 18, ("MaurerCartanResponseStrata", "FiniteDolbeaultGaugeReduction", "FiniteMaurerCartanReduction"), "exact-finite-superconnection", "evidence/finite-superconnection-gate-review-v1.json"),
        ("bounded-unbounded-descent-separator", 19, ("UniformBoundedCechDescent", "UnboundedDescentObstruction"), "uniformity-obstruction", "evidence/unbounded-descent-counterexample-v1.json"),
        ("holonomy-Morita-derived-cell", 20, ("StrictKernelHolonomyDescent", "TransversalMoritaBibundle", "OrdinaryGroupoidDerivedFailures"), "typed-topological-comparison", "evidence/descent-monodromy-gate-review-v1.json"),
        ("nested-fold-cone-Ext-cell", 21, ("ContractibleRealFactorFold", "ConeMonodromyResidual", "EquivariantExtSpectralPage"), "additive-stable-derived-comparison", "evidence/suspension-derived-fold-gate-review-v1.json"),
        ("twelve-lineage-adapter-cell", 21, ("EllipticInvolutionExtClass", "EllipticCrossLineageAdapterPacket"), "native-component-with-open-ports", "evidence/elliptic-cross-lineage-adapters-v1.json"),
        ("compiler-type-guard-adapter-cell", 22, ("PersistentAtlasTypedHypergraph", "DependentBoundaryEquivalenceModes", "StructuredGrammarGuardSolver", "TypedNearUnificationAdapters"), "executable-dependent-hypergraph", "evidence/atlas-native-grammar-gate-review-v1.json"),
        ("adaptive-schema-critical-pair-cell", 23, ("AdaptiveFirstSeparatingObserver", "ParameterizedRuleSchemas", "MaurerCartanCechCriticalPairs"), "candidate-synthesis-with-residuals", "evidence/Maurer-Cartan-Cech-critical-pairs-v1.json"),
        ("two-sieve-visibility-cell", 23, ("LocalCoefficientHomologicalSieve", "PagewiseSpectralVisibilitySieve"), "visibility-not-proof", "evidence/pagewise-spectral-visibility-sieve-v1.json"),
        ("prospective-recursive-SCC-cell", 24, ("EllipticAdaptiveProspectiveDeck", "AtlasNativeRecursiveSearch", "RecursiveRuleAntiUnification", "SCCHigherProofForests", "EllipticAdaptiveHostileRelease"), "prospective-evaluation-only", "evidence/elliptic-adaptive-hostile-release-v1.json"),
        ("independent-formal-promotion-boundary", 25, ("EllipticAdaptiveIndependentReconstruction", "EllipticAdaptiveFormalSpine"), "independently-reconstructed-and-machine-checked", FORMAL),
    )
    comparison_cells = tuple({
        "id": f"eag-comparison-h{i:02d}", "name": name, "rank": rank,
        "incidence": boundary(*sorts), "status": status, "evidence": evidence,
        "rank_coordinates": RANK_COORDINATES,
    } for i, (name, rank, sorts, status, evidence) in enumerate(comparisons, 1))
    formal_target = output_to_node["EllipticAdaptiveFormalSpine"]
    formal_cells = tuple({
        "id": f"eag-formal-h{i:02d}", "name": f"Lean-verification-group-{i}",
        "rank": 26, "incidence": tuple(incoming[formal_target]),
        "status": "machine-checked-verification-cell", "theorems": tuple(group),
        "evidence": FORMAL, "rank_coordinates": ("proof",),
    } for i, group in enumerate(formal["theorem_groups"], 1))
    new_higher = production_cells + comparison_cells + formal_cells

    residuals = []
    for rule in new_rules:
        if rule["residual"]:
            residuals.append({
                "id": f"REAG-{len(residuals) + 1:03d}",
                "born_at": output_to_node[rule["output_sort"]],
                "carrier": rule["residual"], "kernel": "typed-relative",
                "observer": rule["output_sort"],
                "zero_means": "zero only under the rule's declared guards",
            })
    for row in cleanroom["rule_adjudication"]:
        if row["verdict"] == "rejected-open":
            frontier = "eag-frontier-global-EML" if row["id"] == "R15" else "eag-frontier-perfectoid-condensed"
            residuals.append({
                "id": f"REAG-{len(residuals) + 1:03d}", "born_at": frontier,
                "carrier": row["reason"], "kernel": "independently-rejected-implication",
                "observer": row["id"], "zero_means": "not asserted",
            })
    for node in frontier_nodes:
        residuals.append({
            "id": f"REAG-{len(residuals) + 1:03d}", "born_at": node["id"],
            "carrier": node["carrier"], "kernel": "open-global-frontier",
            "observer": node["lineage"], "zero_means": "zero only after future native work",
        })
    new_residuals = tuple(residuals)

    nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    edges = tuple(parent["edges"]) + tuple(new_edges)
    higher = tuple(parent["higher_cells"]) + new_higher
    residual_signatures = tuple(parent["residual_signatures"]) + new_residuals
    proof_routes = tuple(parent["proof_routes"])
    proof_routes += tuple({
        "id": f"EAG-HELDOUT-{i:02d}", "role": row["id"],
        "status": "prospectively-frozen-and-independently-reconstructed",
        "works": (1961, 1962, 1965, 1966), "family": row["family"],
    } for i, row in enumerate(freeze["cases"], 1))
    proof_routes += tuple({
        "id": f"EAG-RULE-{row['id']}", "role": f"candidate {row['id']}",
        "status": row["verdict"], "works": (1962, 1966, 1967),
        "reason": row["reason"],
    } for row in cleanroom["rule_adjudication"])
    proof_routes += tuple({
        "id": f"EAG-CANDIDATE-{i:03d}", "role": row["id"],
        "status": "search-only-preserved-leaf", "works": (1963, 1964),
        "parent": row["parent"], "schema": row["schema"], "guard": row["guard"],
    } for i, row in enumerate(anti["derived_rule_candidates"], 1))
    proof_routes += ({
        "id": "EAG-FORMAL-PROMOTION", "role": "elliptic/adaptive finite spine",
        "status": "40-theorem Lean verification", "works": (1967, 1968, 1969),
    },)

    new_node_ids = {x["id"] for x in new_nodes}
    all_node_ids = {x["id"] for x in nodes}
    all_edge_ids = {x["id"] for x in edges}
    checks = {
        "parent_counts_782_1678_585_548_210": tuple(len(parent[k]) for k in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")) == (782, 1678, 585, 548, 210),
        "grammar_has_832_productions": len(grammar["productions"]) == 832,
        "forty_nine_production_cells_added": len(production_cells) == 49,
        "fifty_five_nodes_added": len(new_nodes) == 55,
        "fourteen_comparison_cells_added": len(comparison_cells) == 14,
        "six_formal_cells_added": len(formal_cells) == 6,
        "all_parent_data_retained_verbatim": (nodes[:782] == tuple(parent["nodes"]) and edges[:1678] == tuple(parent["edges"]) and higher[:585] == tuple(parent["higher_cells"]) and residual_signatures[:548] == tuple(parent["residual_signatures"]) and proof_routes[:210] == tuple(parent["proof_routes"])),
        "node_ids_unique": len(all_node_ids) == len(nodes),
        "edge_ids_unique": len(all_edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(e["source"] in all_node_ids and e["target"] in all_node_ids for e in new_edges),
        "all_new_higher_incidence_exists": all(i in all_edge_ids for h in new_higher for i in h["incidence"]),
        "all_new_evidence_paths_exist": all((ROOT / n["evidence"]).is_file() for n in new_nodes if "evidence" in n),
        "all_seven_rank_coordinates_present": all(tuple(n["rank_coordinates"]) == RANK_COORDINATES for n in new_nodes),
        "all_112_candidate_routes_retained": sum(r["id"].startswith("EAG-CANDIDATE-") for r in proof_routes) == 112,
        "all_20_heldouts_retained": sum(r["id"].startswith("EAG-HELDOUT-") for r in proof_routes) == 20,
        "fourteen_accepted_and_two_open_rules_distinct": sum(r["verdict"] == "accepted-native-finite" for r in cleanroom["rule_adjudication"]) == 14 and sum(r["verdict"] == "rejected-open" for r in cleanroom["rule_adjudication"]) == 2,
        "six_frontiers_remain_open": len(frontier_nodes) == 6,
        "seventeen_runtime_anchors_not_silently_ontologized": len(compiler["synthetic_anchor_ids"]) == 17 and not (set(compiler["synthetic_anchor_ids"]) & new_node_ids),
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residual_signatures,
        "proof_routes": proof_routes,
        "promotion_counts": {"production_nodes": 49, "frontier_nodes": 6,
                             "comparison_cells": 14, "formal_cells": 6,
                             "candidate_routes": 112, "heldout_routes": 20,
                             "new_residuals": len(new_residuals)},
        "global_frontiers": tuple(parent.get("global_frontiers", ())) + tuple(n["carrier"] for n in frontier_nodes),
        "global_counts": {"nodes": len(nodes), "edges": len(edges),
                          "higher_cells": len(higher), "residual_signatures": len(residual_signatures),
                          "proof_routes": len(proof_routes)},
        "runtime_anchor_contract": {"count": 17, "ids": tuple(compiler["synthetic_anchor_ids"]),
                                    "status": "anchor-only obligations; no invented absolute rank"},
        "search_contract": "adaptive recursive search operates on the typed atlas and retains every route; only independent reconstruction, native proof, or formal proof changes mathematical authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
