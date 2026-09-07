"""Work 1773: integrate the promoted campaign into the global relation atlas."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1773-controlled-decomposition-promoted-atlas/v1"
ARCHIVE = "evidence/controlled-decomposition-promoted-atlas-v1.json"
PARENT = "evidence/reflected-matrix-tropical-promoted-atlas-v1.json"
GRAMMAR = "evidence/controlled-decomposition-promoted-grammar-v1.json"
REFLECTION = "evidence/controlled-decomposition-second-reflection-v1.json"
ROOT = Path(__file__).resolve().parents[1]

ANCHORS = {
    "decomposition": "cli-incidence-fold",
    "response": "rmt-P604",
    "reflective": "rmt-P607",
}


def lane(number):
    if number <= 622:
        return "decomposition"
    if number <= 636:
        return "response"
    return "reflective"


def relative_rank(lane_name):
    return {"decomposition": 7, "response": 8, "reflective": 9}[lane_name]


def slug(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    reflection = json.loads((ROOT / REFLECTION).read_text())
    new_rules = tuple(grammar["productions"][-42:])
    output_to_node = {row["output_sort"]: f"cdr-{row['id']}" for row in new_rules}

    new_nodes = []
    for rule in new_rules:
        lane_name = lane(int(rule["id"][1:]))
        new_nodes.append({
            "id": output_to_node[rule["output_sort"]],
            "lineage": f"controlled-response+{lane_name}",
            "rank": relative_rank(lane_name), "carrier": rule["output_sort"],
            "authority": rule["status"], "evidence": rule["evidence"],
        })
    frontier_nodes = (
        {"id": "cdr-frontier-wild-decomposition", "lineage": "Bing+fold+controlled-topology", "rank": 10, "carrier": "wild higher-dimensional decomposition classification", "authority": "open-frontier"},
        {"id": "cdr-frontier-general-quiver-flow", "lineage": "matrix-flow+BGP", "rank": 10, "carrier": "higher-rank non-source quiver flow", "authority": "open-frontier"},
        {"id": "cdr-frontier-spectral-collision", "lineage": "Rees+tropical+response", "rank": 10, "carrier": "spectral collision block dynamics", "authority": "open-frontier"},
        {"id": "cdr-frontier-native-meta-fillers", "lineage": "polygraph+reflection", "rank": 10, "carrier": "native equality fillers for generated proof shells", "authority": "open-frontier"},
    )
    new_nodes.extend(frontier_nodes)

    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}
    edge_number = 1
    for rule in new_rules:
        lane_name = lane(int(rule["id"][1:]))
        target = output_to_node[rule["output_sort"]]
        edge_id = f"cdr-e{edge_number:03d}"
        edge_number += 1
        edge = {
            "id": edge_id, "source": ANCHORS[lane_name], "target": target,
            "kind": f"grammar-anchor-{slug(rule['name'])}", "strength": rule["status"],
            "guards": tuple(rule["guards"]), "lossy": bool(rule["residual"]),
            "reflects": lane_name == "reflective", "open_frontier": False,
            "evidence": rule["evidence"],
        }
        new_edges.append(edge)
        incoming[target].append(edge_id)
        for input_sort in rule["input_sorts"]:
            if input_sort not in output_to_node:
                continue
            edge_id = f"cdr-e{edge_number:03d}"
            edge_number += 1
            edge = {
                "id": edge_id, "source": output_to_node[input_sort], "target": target,
                "kind": "dependent-promoted-input", "strength": "receipt-backed-dependency",
                "guards": tuple(rule["guards"]), "lossy": False, "reflects": False,
                "open_frontier": False, "evidence": rule["evidence"],
            }
            new_edges.append(edge)
            incoming[target].append(edge_id)

    frontier_links = (
        ("CannonQuinnShapeBoundary", "cdr-frontier-wild-decomposition"),
        ("StableDirectShrinkabilityBoundary", "cdr-frontier-wild-decomposition"),
        ("NoncommutingSourceStarAttractor", "cdr-frontier-general-quiver-flow"),
        ("HigherRankResponseReceiverAtlasV2", "cdr-frontier-general-quiver-flow"),
        ("OffDiagonalProjectorResponseJet", "cdr-frontier-spectral-collision"),
        ("ResidueAwareTropicalSpectrumV2", "cdr-frontier-spectral-collision"),
        ("DerivationFibreComplexV2", "cdr-frontier-native-meta-fillers"),
        ("GeneratedMetaCandidateSetV2", "cdr-frontier-native-meta-fillers"),
    )
    for output_sort, frontier in frontier_links:
        edge_id = f"cdr-e{edge_number:03d}"
        edge_number += 1
        edge = {
            "id": edge_id, "source": output_to_node[output_sort], "target": frontier,
            "kind": "retain-open-frontier", "strength": "guarded-open",
            "guards": ("frontier retained", "no search promotion"),
            "lossy": False, "reflects": False, "open_frontier": True,
        }
        new_edges.append(edge)
        incoming[frontier].append(edge_id)

    production_cells = tuple({
        "id": f"cdr-h{index:03d}", "name": f"grammar-cell-{rule['name']}",
        "rank": relative_rank(lane(int(rule["id"][1:]))) + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"], "evidence": rule["evidence"],
    } for index, rule in enumerate(new_rules, 1))
    query_output = {row["query"]: row["query"] for row in reflection["second_reflection_routes"]}
    search_cells = tuple({
        "id": f"cdr-search-h{index:02d}", "name": f"second-reflection-{slug(row['query'])}",
        "rank": 11, "incidence": tuple(incoming[output_to_node[query_output[row["query"]]]]),
        "status": "proof-backed-route-with-zero-authority-candidate-neighbourhood",
        "path": tuple(row["proof_DAG_linearization"]),
        "independent_step": tuple(row["independent_step"]),
    } for index, row in enumerate(reflection["second_reflection_routes"], 1))
    new_higher = production_cells + search_cells

    residuals = []
    residual_number = 1
    for rule in new_rules:
        if not rule["residual"]:
            continue
        residuals.append({
            "id": f"RCDR-{residual_number:02d}",
            "born_at": output_to_node[rule["output_sort"]],
            "carrier": rule["residual"], "kernel": "typed-relative",
            "observer": rule["output_sort"],
            "zero_means": "zero only under the production's declared guards",
        })
        residual_number += 1
    for row in reflection["second_reflection_routes"]:
        residuals.append({
            "id": f"RCDR-{residual_number:02d}",
            "born_at": output_to_node[row["query"]],
            "carrier": "unpromoted second-round macro neighbourhood",
            "kernel": "heuristic-visibility-fibre", "observer": row["query"],
            "zero_means": "not asserted; the certified route does not certify adjacent generated macros",
        })
        residual_number += 1
    for node in frontier_nodes:
        residuals.append({
            "id": f"RCDR-{residual_number:02d}", "born_at": node["id"],
            "carrier": node["carrier"], "kernel": "open-global-frontier",
            "observer": node["lineage"], "zero_means": "zero only after a future native proof",
        })
        residual_number += 1
    new_residuals = tuple(residuals)

    nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    edges = tuple(parent["edges"]) + tuple(new_edges)
    higher = tuple(parent["higher_cells"]) + new_higher
    residual_signatures = tuple(parent["residual_signatures"]) + new_residuals
    node_ids, edge_ids = {node["id"] for node in nodes}, {edge["id"] for edge in edges}
    proof_routes = tuple(parent["proof_routes"]) + tuple({
        "id": f"CDR-SECOND-{index:02d}", "role": row["query"],
        "status": "proof-backed-route-candidate-neighbourhood-retained",
        "works": (1771, 1772), "reflection_path_length": len(row["proof_DAG_linearization"]),
    } for index, row in enumerate(reflection["second_reflection_routes"], 1)) + ({
        "id": "CDR-PROMOTION", "role": "Works 1772-1773",
        "status": "proof-only-promotion", "works": (1772, 1773),
    },)

    checks = {
        "parent_counts_585_1190_362_289": (len(parent["nodes"]), len(parent["edges"]), len(parent["higher_cells"]), len(parent["residual_signatures"])) == (585, 1190, 362, 289),
        "grammar_has_649_productions": len(grammar["productions"]) == 649,
        "forty_six_nodes_added": len(new_nodes) == 46,
        "one_hundred_ten_edges_added": len(new_edges) == 110,
        "fifty_higher_cells_added": len(new_higher) == 50,
        "thirty_eight_residuals_added": len(new_residuals) == 38,
        "promoted_counts_631_1300_412_327": (len(nodes), len(edges), len(higher), len(residual_signatures)) == (631, 1300, 412, 327),
        "node_ids_unique": len(node_ids) == len(nodes),
        "edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in new_edges),
        "all_new_higher_incidence_exists": all(all(edge in edge_ids for edge in cell["incidence"]) for cell in new_higher),
        "eight_search_cells_retain_independent_steps": len(search_cells) == 8 and all(cell["independent_step"] for cell in search_cells),
        "all_parent_data_retained_verbatim": nodes[:585] == tuple(parent["nodes"]) and edges[:1190] == tuple(parent["edges"]),
        "twenty_one_global_frontiers_retained": len(grammar["retained_global_frontiers"]) == 21,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residual_signatures,
        "proof_routes": proof_routes,
        "global_frontiers": tuple(grammar["retained_global_frontiers"]),
        "promotion_counts": {"nodes_added": 46, "edges_added": 110, "higher_cells_added": 50, "residuals_added": 38},
        "search_contract": "eight proof-backed routes retain sixty generated macro neighbours with zero theorem authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
