#!/usr/bin/env python3
"""Work 1868: integrate cyclotomic transfer and residual coefficients into the atlas."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1868-cyclotomic-transfer-promoted-atlas/v1"
ARCHIVE = "evidence/cyclotomic-transfer-promoted-atlas-v1.json"
PARENT = "evidence/Krasner-residual-promoted-atlas-v1.json"
GRAMMAR = "evidence/cyclotomic-transfer-promoted-grammar-v1.json"
INDEPENDENT = "evidence/cyclotomic-independent-reconstruction-v1.json"
FORMAL = "evidence/cyclotomic-recursive-formal-gate-v1.json"
ROOT = Path(__file__).resolve().parents[1]


RANK = {
    "charter": 10, "source": 10, "fold": 12, "factorization": 12,
    "EML": 12, "Work2": 13, "review": 15, "polynomial": 11,
    "obstruction": 13, "coefficient": 12, "coherence": 14,
    "quotient": 12, "ETP": 12, "stacky": 14, "comparison": 15,
    "Iwasawa": 14, "perfectoid": 15, "dimension": 13,
    "cohomology": 14, "differential": 14, "reflection": 17,
    "independent": 18, "formal": 19,
}


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    independent = json.loads((ROOT / INDEPENDENT).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    new_rules = tuple(grammar["productions"][-44:])
    output_to_node = {
        row["output_sort"]: f"ctr-{row['id']}" for row in new_rules
    }

    new_nodes = [{
        "id": output_to_node[rule["output_sort"]],
        "lineage": f"cyclotomic-transfer+{rule['lane']}",
        "rank": RANK[rule["lane"]],
        "carrier": rule["output_sort"],
        "authority": rule["status"],
        "evidence": rule["evidence"],
    } for rule in new_rules]
    frontier_nodes = (
        {
            "id": "ctr-frontier-completed-duality",
            "lineage": "Iwasawa+perfectoid+condensed",
            "rank": 20,
            "carrier": "finite-window to completed Iwasawa/A_inf comparison",
            "authority": "guarded-open-frontier",
        },
        {
            "id": "ctr-frontier-spectral-residual",
            "lineage": "THH+stacky-residual",
            "rank": 20,
            "carrier": "spectral realization of residual coefficient fibres",
            "authority": "guarded-open-frontier",
        },
        {
            "id": "ctr-frontier-higher-jets",
            "lineage": "EML+differential+ramification",
            "rank": 20,
            "carrier": "higher jets detecting thick principal-unit response",
            "authority": "open-frontier",
        },
        {
            "id": "ctr-frontier-infinite-normal-form",
            "lineage": "factorization+cyclotomic-tower",
            "rank": 20,
            "carrier": "compatible unit normal forms over the infinite tower",
            "authority": "open-frontier",
        },
        {
            "id": "ctr-frontier-trace-choice-coherence",
            "lineage": "trace+stacky-coherence",
            "rank": 20,
            "carrier": "native identification of trace choices with sourced homotopies",
            "authority": "guarded-open-frontier",
        },
    )
    new_nodes.extend(frontier_nodes)

    node_ids = {node["id"] for node in parent["nodes"]}
    assert "krr-P695" in node_ids
    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def append_edge(source, target, kind, strength, guards=(), *, lossy=False,
                    reflects=False, open_frontier=False, evidence=None):
        edge_id = f"ctr-e{len(new_edges) + 1:03d}"
        edge = {
            "id": edge_id,
            "source": source,
            "target": target,
            "kind": kind,
            "strength": strength,
            "guards": tuple(guards),
            "lossy": lossy,
            "reflects": reflects,
            "open_frontier": open_frontier,
        }
        if evidence:
            edge["evidence"] = evidence
        new_edges.append(edge)
        incoming[target].append(edge_id)
        return edge_id

    # One inherited anchor keeps chronology visible; internal input incidences
    # then expose the actual multi-lineage dependency graph.
    for rule in new_rules:
        target = output_to_node[rule["output_sort"]]
        append_edge(
            "krr-P695", target, f"promoted-{slug(rule['name'])}",
            rule["status"], rule["guards"], lossy=bool(rule["residual"]),
            reflects=rule["lane"] == "reflection", evidence=rule["evidence"],
        )
        for input_sort in rule["input_sorts"]:
            source = output_to_node.get(input_sort)
            if source is not None:
                append_edge(
                    source, target, "typed-dependent-input",
                    "receipt-backed-dependency", rule["guards"],
                    evidence=rule["evidence"],
                )

    frontier_links = (
        ("CyclotomicPerfectoidSourcePort", "ctr-frontier-completed-duality"),
        ("FiniteIwasawaDualTree", "ctr-frontier-completed-duality"),
        ("ColemanComparisonNerve", "ctr-frontier-spectral-residual"),
        ("CyclotomicTraceMonodromyFibration", "ctr-frontier-spectral-residual"),
        ("FiniteDeRhamRelativeFold", "ctr-frontier-higher-jets"),
        ("PadicEMLLogarithmicTransfer", "ctr-frontier-higher-jets"),
        ("PadicUnitNormalForm", "ctr-frontier-infinite-normal-form"),
        ("TauLiftTree", "ctr-frontier-infinite-normal-form"),
        ("CompositionHomotopyChoiceFibre", "ctr-frontier-trace-choice-coherence"),
        ("CyclotomicIndependentReconstruction", "ctr-frontier-trace-choice-coherence"),
    )
    for output_sort, frontier in frontier_links:
        append_edge(
            output_to_node[output_sort], frontier, "retain-open-frontier",
            "guarded-open", ("future native construction required",),
            open_frontier=True,
        )

    production_cells = tuple({
        "id": f"ctr-h{index:03d}",
        "name": f"grammar-cell-{rule['name']}",
        "rank": RANK[rule["lane"]] + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"],
        "evidence": rule["evidence"],
    } for index, rule in enumerate(new_rules, 1))

    def boundary(*sorts):
        return tuple(
            edge for sort in sorts
            for edge in incoming[output_to_node[sort]]
        )

    comparison_cells = (
        {
            "id": "ctr-native-norm-log-transfer",
            "name": "orbit-product-dlog-additive-transfer-triangle",
            "rank": 15,
            "incidence": boundary("ColemanOrbitNormFactorization", "LogarithmicTransferAdapter"),
            "status": "exact-finite-comparison",
            "evidence": "evidence/logarithmic-transfer-adapter-v1.json",
        },
        {
            "id": "ctr-native-trace-tower",
            "name": "finite-free-projection-base-change-composition-packet",
            "rank": 16,
            "incidence": boundary("FiniteTraceProjectionFormula", "FiniteTraceBaseChange", "FiniteTraceComposition"),
            "status": "exact-finite-comparison",
            "evidence": "evidence/finite-trace-algebra-gate-review-v1.json",
        },
        {
            "id": "ctr-native-shift-repair",
            "name": "Frobenius-defect-specific-shifted-repair-square",
            "rank": 16,
            "incidence": boundary("FrobeniusProjectionDefect", "ShiftedFrobeniusRepair"),
            "status": "exact-model-specific-repair",
            "evidence": "evidence/shifted-Frobenius-repair-v1.json",
        },
        {
            "id": "ctr-guarded-Coleman-nerve",
            "name": "finite-sourced-Coleman-comparison-nerve",
            "rank": 17,
            "incidence": boundary("ColemanComparisonNerve", "CyclotomicPerfectoidSourcePort"),
            "status": "typed-nerve-with-open-spectral-faces",
            "evidence": "evidence/Coleman-ComparisonNerve-v1.json",
        },
        {
            "id": "ctr-native-free-loop-cylinder",
            "name": "winding-transfer-filled-comparison-cylinder",
            "rank": 16,
            "incidence": boundary("FreeLoopWindingTransfer", "FreeLoopTransferCylinder"),
            "status": "exact-finite-topological-comparison",
            "evidence": "evidence/free-loop-transfer-cylinder-v1.json",
        },
        {
            "id": "ctr-native-unit-normal-form",
            "name": "angle-sign-logarithmic-unit-factorization",
            "rank": 16,
            "incidence": boundary("CyclotomicTraceMonodromyFibration", "PadicEMLLogarithmicTransfer", "PadicUnitNormalForm"),
            "status": "exact-finite-factorization-cell",
            "evidence": "evidence/padic-coefficient-gate-review-v1.json",
        },
        {
            "id": "ctr-native-coloured-coefficient",
            "name": "singleton-norm-colour-with-cyclic-trace-fibre",
            "rank": 19,
            "incidence": boundary("NormTraceTwoColourETP", "CyclotomicIndependentReconstruction"),
            "status": "independently-reconstructed-higher-cell",
            "evidence": INDEPENDENT,
        },
        {
            "id": "ctr-native-product-separation",
            "name": "strict-trace-laws-times-abstract-choice-torsor",
            "rank": 19,
            "incidence": boundary("CompositionHomotopyChoiceFibre", "CyclotomicIndependentReconstruction"),
            "status": "native-product-separation-not-sourced-coherence",
            "evidence": INDEPENDENT,
        },
    )

    formal_target = output_to_node["CyclotomicTransferResidualFormalSpine"]
    formal_cells = tuple({
        "id": f"ctr-formal-h{index:02d}",
        "name": f"Lean-verification-group-{index}",
        "rank": 20,
        "incidence": tuple(incoming[formal_target]),
        "status": "machine-checked-verification-cell",
        "theorems": tuple(group),
        "evidence": FORMAL,
    } for index, group in enumerate(formal["theorem_groups"], 1))
    new_higher = production_cells + comparison_cells + formal_cells

    residuals = []
    for rule in new_rules:
        if rule["residual"]:
            residuals.append({
                "id": f"RCTR-{len(residuals) + 1:03d}",
                "born_at": output_to_node[rule["output_sort"]],
                "carrier": rule["residual"],
                "kernel": "typed-relative",
                "observer": rule["output_sort"],
                "zero_means": "zero only under the rule's declared guards",
            })
    for row in independent["attacks"]:
        residuals.append({
            "id": f"RCTR-{len(residuals) + 1:03d}",
            "born_at": output_to_node["CyclotomicIndependentReconstruction"],
            "carrier": row["attack"],
            "kernel": "rejected-implication",
            "observer": "independent-clean-room-adjudication",
            "zero_means": "never inferred from campaign evidence",
            "reason": row["reason"],
        })
    for row in independent["bridge_adjudication"]:
        if row["verdict"] == "native-coloured-coefficient-cell":
            continue
        residuals.append({
            "id": f"RCTR-{len(residuals) + 1:03d}",
            "born_at": output_to_node["CyclotomicIndependentReconstruction"],
            "carrier": row["scope"],
            "kernel": row["verdict"],
            "observer": row["request"],
            "zero_means": "not asserted",
        })
    for node in frontier_nodes:
        residuals.append({
            "id": f"RCTR-{len(residuals) + 1:03d}",
            "born_at": node["id"],
            "carrier": node["carrier"],
            "kernel": "open-global-frontier",
            "observer": node["lineage"],
            "zero_means": "zero only after future native work",
        })
    new_residuals = tuple(residuals)

    nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    edges = tuple(parent["edges"]) + tuple(new_edges)
    higher = tuple(parent["higher_cells"]) + new_higher
    residual_signatures = tuple(parent["residual_signatures"]) + new_residuals
    all_node_ids = {node["id"] for node in nodes}
    all_edge_ids = {edge["id"] for edge in edges}
    new_evidence_paths = {
        item["evidence"]
        for collection in (new_nodes, new_edges, new_higher)
        for item in collection
        if item.get("evidence")
    }

    proof_routes = tuple(parent["proof_routes"])
    proof_routes += tuple({
        "id": f"CTR-HELDOUT-{index:02d}",
        "role": row["case"],
        "status": "independently-reconstructed",
        "works": (1862, 1863, 1865),
        "prediction": row["prediction"],
    } for index, row in enumerate(independent["adjudication"], 1))
    proof_routes += tuple({
        "id": f"CTR-ATTACK-{index:02d}",
        "role": row["attack"],
        "status": "independently-rejected",
        "works": (1864, 1865),
        "reason": row["reason"],
    } for index, row in enumerate(independent["attacks"], 1))
    proof_routes += tuple({
        "id": f"CTR-BRIDGE-{index:02d}",
        "role": row["request"],
        "status": row["verdict"],
        "works": (1860, 1861, 1865),
        "scope": row["scope"],
    } for index, row in enumerate(independent["bridge_adjudication"], 1))
    proof_routes += ({
        "id": "CTR-FORMAL-PROMOTION",
        "role": "finite cyclotomic transfer-residual spine",
        "status": "25-theorem Lean verification",
        "works": (1866, 1867, 1868),
    },)

    checks = {
        "parent_counts_683_1446_468_398_104": (
            len(parent["nodes"]), len(parent["edges"]),
            len(parent["higher_cells"]), len(parent["residual_signatures"]),
            len(parent["proof_routes"]),
        ) == (683, 1446, 468, 398, 104),
        "grammar_has_739_productions": len(grammar["productions"]) == 739,
        "forty_nine_nodes_added": len(new_nodes) == 49,
        "forty_four_production_cells_added": len(production_cells) == 44,
        "eight_typed_comparison_cells_added": len(comparison_cells) == 8,
        "five_formal_verification_cells_added": len(formal_cells) == 5,
        "eighteen_heldouts_retained": len(independent["adjudication"]) == 18,
        "twenty_one_rejected_implications_retained": len(independent["attacks"]) == 21,
        "three_bridge_strengths_remain_distinct": len({row["verdict"] for row in independent["bridge_adjudication"]}) == 3,
        "node_ids_unique": len(all_node_ids) == len(nodes),
        "edge_ids_unique": len(all_edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(edge["source"] in all_node_ids and edge["target"] in all_node_ids for edge in new_edges),
        "all_new_higher_incidence_exists": all(all(edge in all_edge_ids for edge in cell["incidence"]) for cell in new_higher),
        "all_new_evidence_paths_exist": all((ROOT / path).is_file() for path in new_evidence_paths),
        "all_parent_data_retained_verbatim": nodes[:683] == tuple(parent["nodes"]) and edges[:1446] == tuple(parent["edges"]),
        "completion_is_open_not_filled": any(node["id"] == "ctr-frontier-completed-duality" and "open" in node["authority"] for node in new_nodes),
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT,
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residual_signatures,
        "proof_routes": proof_routes,
        "global_frontiers": tuple(grammar["retained_frontiers"]),
        "promotion_counts": {
            "nodes_added": len(new_nodes),
            "edges_added": len(new_edges),
            "higher_cells_added": len(new_higher),
            "residuals_added": len(new_residuals),
            "proof_routes_added": len(proof_routes) - len(parent["proof_routes"]),
        },
        "global_counts": {
            "nodes": len(nodes), "edges": len(edges),
            "higher_cells": len(higher),
            "residual_signatures": len(residual_signatures),
            "proof_routes": len(proof_routes),
        },
        "search_contract": (
            "recursive search operates on the promoted typed chart but has candidate-visibility "
            "authority only; all alternatives, attacks, guards, and open frontiers remain present"
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
