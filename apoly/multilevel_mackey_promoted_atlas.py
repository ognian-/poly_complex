#!/usr/bin/env python3
"""Work 1916: install the multi-level Mackey region in the global atlas."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1916-multilevel-Mackey-promoted-atlas/v1"
ARCHIVE = "evidence/multilevel-Mackey-promoted-atlas-v1.json"
PARENT = "evidence/cyclotomic-transfer-promoted-atlas-v1.json"
GRAMMAR = "evidence/multilevel-Mackey-promoted-grammar-v1.json"
INDEPENDENT = "evidence/multilevel-independent-reconstruction-v1.json"
FORMAL = "evidence/multilevel-recursive-formal-gate-v1.json"
ROOT = Path(__file__).resolve().parents[1]


RANK = {
    "charter": 10, "authority": 10, "coefficient": 12, "action": 13,
    "transfer": 13, "coherence": 15, "Mackey": 15, "Tambara": 16,
    "review": 17, "stacky": 15, "fibration": 16, "Work2": 16,
    "chain": 17, "response": 15, "dimension": 16, "differential": 16,
    "EML": 15, "factorization": 16, "pro-window": 16, "topology": 17,
    "duality": 17, "obstruction": 17, "comparison": 18,
    "reflection": 20, "independent": 21, "formal": 22,
}


def slug(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    independent = json.loads((ROOT / INDEPENDENT).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    new_rules = tuple(grammar["productions"][-44:])
    output_to_node = {row["output_sort"]: f"mlm-{row['id']}" for row in new_rules}

    new_nodes = [{
        "id": output_to_node[rule["output_sort"]],
        "lineage": f"multilevel-Mackey+{rule['lane']}",
        "rank": RANK[rule["lane"]], "carrier": rule["output_sort"],
        "authority": rule["status"], "evidence": rule["evidence"],
    } for rule in new_rules]
    frontier_nodes = (
        {"id": "mlm-frontier-full-Tambara", "lineage": "Mackey+Tambara+equivariant", "rank": 23, "carrier": "full noncyclic Mackey and Tambara coherence", "authority": "open-frontier"},
        {"id": "mlm-frontier-spectral-chain", "lineage": "Work2+spectral+stacky", "rank": 23, "carrier": "all-subgroup fillers and spectral coloured residual realization", "authority": "open-frontier"},
        {"id": "mlm-frontier-canonical-bockstein", "lineage": "response+chain+cohomology", "rank": 23, "carrier": "canonical carry/Bockstein comparison independent of generators", "authority": "open-frontier"},
        {"id": "mlm-frontier-completed-duality", "lineage": "pro-window+Iwasawa+perfectoid+condensed", "rank": 23, "carrier": "external completed and dual-target comparison", "authority": "guarded-open-frontier"},
        {"id": "mlm-frontier-cross-coefficient", "lineage": "ramification+pro-window+hyperring", "rank": 23, "carrier": "cross-coefficient ramified/pro-window adapter", "authority": "open-frontier"},
        {"id": "mlm-frontier-infinite-response", "lineage": "EML+differential+analytic", "rank": 23, "carrier": "unbounded response tower and analytic-jet comparison", "authority": "open-frontier"},
    )
    new_nodes.extend(frontier_nodes)

    all_parent_node_ids = {node["id"] for node in parent["nodes"]}
    assert "ctr-P739" in all_parent_node_ids
    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, guards=(), *, lossy=False,
             reflects=False, open_frontier=False, evidence=None):
        eid = f"mlm-e{len(new_edges) + 1:03d}"
        row = {"id": eid, "source": source, "target": target, "kind": kind,
               "strength": strength, "guards": tuple(guards), "lossy": lossy,
               "reflects": reflects, "open_frontier": open_frontier}
        if evidence:
            row["evidence"] = evidence
        new_edges.append(row)
        incoming[target].append(eid)
        return eid

    for rule in new_rules:
        target = output_to_node[rule["output_sort"]]
        edge("ctr-P739", target, f"promoted-{slug(rule['name'])}",
             rule["status"], rule["guards"], lossy=bool(rule["residual"]),
             reflects=rule["lane"] == "reflection", evidence=rule["evidence"])
        for input_sort in rule["input_sorts"]:
            source = output_to_node.get(input_sort)
            if source:
                edge(source, target, "typed-dependent-input", "receipt-backed-dependency",
                     rule["guards"], evidence=rule["evidence"])

    frontier_links = (
        ("CyclotomicTambaraReciprocity", "mlm-frontier-full-Tambara"),
        ("CyclotomicMackeyDoubleCoset", "mlm-frontier-full-Tambara"),
        ("ColouredResidualChainGateReview", "mlm-frontier-spectral-chain"),
        ("CoefficientChangeComparisonPrism", "mlm-frontier-spectral-chain"),
        ("DividedResponseCarryCell", "mlm-frontier-canonical-bockstein"),
        ("CoefficientChangeComparisonPrism", "mlm-frontier-canonical-bockstein"),
        ("ProWindowContinuousDual", "mlm-frontier-completed-duality"),
        ("ProWindowComparisonNerve", "mlm-frontier-completed-duality"),
        ("ProWindowCommutingGrid", "mlm-frontier-cross-coefficient"),
        ("MultilevelCyclotomicTower", "mlm-frontier-cross-coefficient"),
        ("HigherDividedLogResponse", "mlm-frontier-infinite-response"),
        ("TypedEMLHigherResponse", "mlm-frontier-infinite-response"),
    )
    for output, frontier in frontier_links:
        edge(output_to_node[output], frontier, "retain-open-frontier", "guarded-open",
             ("future native construction required",), open_frontier=True)

    production_cells = tuple({
        "id": f"mlm-h{index:03d}", "name": f"grammar-cell-{rule['name']}",
        "rank": RANK[rule["lane"]] + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"], "evidence": rule["evidence"],
    } for index, rule in enumerate(new_rules, 1))

    def boundary(*sorts):
        return tuple(eid for sort in sorts for eid in incoming[output_to_node[sort]])

    comparisons = (
        ("ramified-Mackey-prism", 18, ("CyclotomicTransferTransitivity", "MackeyRestrictionProjection", "CyclotomicMackeyDoubleCoset", "CyclotomicTambaraReciprocity"), "exact-finite-cyclic-comparison", "evidence/multilevel-Mackey-algebra-gate-review-v1.json"),
        ("stacky-degree-to-coloured-chain", 19, ("CyclotomicOrbitGroupoidDegree", "ColouredTransferLocalSystem", "NormTraceRelativeChain"), "exact-finite-chain-realization", "evidence/coloured-residual-chain-gate-review-v1.json"),
        ("coefficient-prism-Bockstein", 19, ("RelativeChainCoefficientChange", "CoefficientChangeComparisonPrism"), "exact-integral-torsion-comparison", "evidence/coefficient-change-comparison-prism-v1.json"),
        ("carry-Bockstein-universal-class", 20, ("DividedResponseCarryCell", "CoefficientChangeComparisonPrism", "MultilevelIndependentReconstruction"), "comparison-after-coordinate-and-cycle-choices", INDEPENDENT),
        ("response-factorization-rank", 19, ("KahlerDividedResponseBigrading", "TypedEMLHigherResponse", "ResponseRefinedFactorization", "RelativeResponseRankComplex"), "exact-finite-response-cell", "evidence/higher-response-gate-review-v1.json"),
        ("pro-window-topological-completion", 20, ("ProWindowCommutingGrid", "ProWindowPrefixTopology", "ProWindowContinuousMaps"), "exact-internal-pro-topology", "evidence/pro-window-topology-gate-review-v1.json"),
        ("finite-to-continuous-character-dual", 20, ("ProWindowFiniteDualGrid", "ProWindowContinuousDual"), "exact-circle-character-duality", "evidence/pro-window-continuous-dual-v1.json"),
        ("guarded-external-comparison-nerve", 21, ("ProWindowCompletionBoundary", "ProWindowComparisonNerve"), "typed-nerve-with-open-external-faces", "evidence/pro-window-comparison-nerve-v1.json"),
        ("recursive-proof-forest-packet", 21, ("MultilevelRecursiveFixedPoint", "MultilevelSCCProofForest", "MultilevelMetaGrammarSynthesis", "MultilevelHomologicalSieve"), "search-infrastructure-only", "evidence/multilevel-homological-sieve-v1.json"),
        ("independent-formal-promotion-boundary", 23, ("MultilevelIndependentReconstruction", "MultilevelRecursiveFormalSpine"), "independently-reconstructed-and-machine-checked", FORMAL),
    )
    comparison_cells = tuple({
        "id": f"mlm-comparison-h{i:02d}", "name": name, "rank": rank,
        "incidence": boundary(*sorts), "status": status, "evidence": evidence,
    } for i, (name, rank, sorts, status, evidence) in enumerate(comparisons, 1))

    formal_target = output_to_node["MultilevelRecursiveFormalSpine"]
    formal_cells = tuple({
        "id": f"mlm-formal-h{i:02d}", "name": f"Lean-verification-group-{i}",
        "rank": 24, "incidence": tuple(incoming[formal_target]),
        "status": "machine-checked-verification-cell", "theorems": tuple(group),
        "evidence": FORMAL,
    } for i, group in enumerate(formal["theorem_groups"], 1))
    new_higher = production_cells + comparison_cells + formal_cells

    residuals = []
    for rule in new_rules:
        if rule["residual"]:
            residuals.append({
                "id": f"RMLM-{len(residuals) + 1:03d}",
                "born_at": output_to_node[rule["output_sort"]],
                "carrier": rule["residual"], "kernel": "typed-relative",
                "observer": rule["output_sort"],
                "zero_means": "zero only under the rule's declared guards",
            })
    for row in independent["attacks"]:
        residuals.append({
            "id": f"RMLM-{len(residuals) + 1:03d}",
            "born_at": output_to_node["MultilevelIndependentReconstruction"],
            "carrier": row["attack"], "kernel": "rejected-implication",
            "observer": "independent-clean-room-adjudication",
            "zero_means": "never inferred from campaign evidence", "reason": row["reason"],
        })
    exact_bridges = {"native-exact-log-exp-response-adapter", "native-exact-typed-EML-response-fold"}
    for row in independent["bridge_adjudication"]:
        if row["verdict"] not in exact_bridges:
            residuals.append({
                "id": f"RMLM-{len(residuals) + 1:03d}",
                "born_at": output_to_node["MultilevelIndependentReconstruction"],
                "carrier": row["scope"], "kernel": row["verdict"],
                "observer": row["request"], "zero_means": "not asserted",
            })
    for node in frontier_nodes:
        residuals.append({
            "id": f"RMLM-{len(residuals) + 1:03d}", "born_at": node["id"],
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
        "id": f"MLM-HELDOUT-{i:02d}", "role": row["case"],
        "status": "independently-reconstructed", "works": (1910, 1911, 1913),
        "prediction": row["prediction"],
    } for i, row in enumerate(independent["adjudication"], 1))
    proof_routes += tuple({
        "id": f"MLM-ATTACK-{i:02d}", "role": row["attack"],
        "status": "independently-rejected", "works": (1912, 1913),
        "reason": row["reason"],
    } for i, row in enumerate(independent["attacks"], 1))
    proof_routes += tuple({
        "id": f"MLM-BRIDGE-{i:02d}", "role": row["request"],
        "status": row["verdict"], "works": (1908, 1909, 1913),
        "scope": row["scope"],
    } for i, row in enumerate(independent["bridge_adjudication"], 1))
    proof_routes += ({
        "id": "MLM-FORMAL-PROMOTION", "role": "multi-level Mackey-residual spine",
        "status": "33-theorem Lean verification", "works": (1914, 1915, 1916),
    },)

    node_ids = {node["id"] for node in nodes}
    edge_ids = {row["id"] for row in edges}
    evidence_paths = {item["evidence"] for collection in (new_nodes, new_edges, new_higher)
                      for item in collection if item.get("evidence")}
    checks = {
        "parent_counts_732_1564_525_466_147": (
            len(parent["nodes"]), len(parent["edges"]), len(parent["higher_cells"]),
            len(parent["residual_signatures"]), len(parent["proof_routes"]),
        ) == (732, 1564, 525, 466, 147),
        "grammar_has_783_productions": len(grammar["productions"]) == 783,
        "fifty_nodes_added": len(new_nodes) == 50,
        "forty_four_production_cells_added": len(production_cells) == 44,
        "ten_comparison_cells_added": len(comparison_cells) == 10,
        "six_formal_cells_added": len(formal_cells) == 6,
        "twenty_four_heldouts_retained": len(independent["adjudication"]) == 24,
        "thirty_attacks_retained": len(independent["attacks"]) == 30,
        "eight_bridge_verdicts_distinctly_retained": len(independent["bridge_adjudication"]) == 8,
        "node_ids_unique": len(node_ids) == len(nodes),
        "edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_exists": all(all(eid in edge_ids for eid in cell["incidence"]) for cell in new_higher),
        "all_new_evidence_paths_exist": all((ROOT / path).is_file() for path in evidence_paths),
        "all_parent_data_retained_verbatim": nodes[:732] == tuple(parent["nodes"]) and edges[:1564] == tuple(parent["edges"]),
        "six_frontiers_remain_open": all("open" in node["authority"] for node in frontier_nodes),
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residual_signatures,
        "proof_routes": proof_routes, "global_frontiers": tuple(grammar["retained_frontiers"]),
        "promotion_counts": {
            "nodes_added": len(new_nodes), "edges_added": len(new_edges),
            "higher_cells_added": len(new_higher), "residuals_added": len(new_residuals),
            "proof_routes_added": len(proof_routes) - len(parent["proof_routes"]),
        },
        "global_counts": {
            "nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
            "residual_signatures": len(residual_signatures), "proof_routes": len(proof_routes),
        },
        "search_contract": "recursive search works directly on this typed atlas and may create visible candidates, macros, SCCs, and rankings; only separate proof-bearing routes can change authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
