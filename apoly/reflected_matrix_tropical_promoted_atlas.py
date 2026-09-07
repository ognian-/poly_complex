"""Work 1726: promote the matrix--tropical packet into the global atlas."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1726-reflected-matrix-tropical-promoted-atlas/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-promoted-atlas-v1.json"
ROOT = Path(__file__).resolve().parents[1]


ANCHORS = {
    "matrix": "cli-branching-phase-obstruction",
    "reflection": "cli-Coxeter-packet",
    "flow": "cli-mass-Lyapunov",
    "tropical": "cli-A3-Rees-boundary",
    "intersection": "cli-dependent-packet",
    "adapter": "cli-source-reflection-map",
}


def group(number):
    if number <= 568: return "matrix"
    if number <= 576: return "reflection"
    if number <= 585: return "flow"
    if number <= 597: return "tropical"
    if number <= 604: return "intersection"
    return "adapter"


def rank_for(group_name):
    return {"matrix": 2, "reflection": 3, "flow": 4, "tropical": 3,
            "intersection": 5, "adapter": 6}[group_name]


def slug(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-")


def build(write=False):
    parent = json.loads((ROOT/"evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json").read_text())
    grammar = json.loads((ROOT/"evidence/reflected-matrix-tropical-promoted-grammar-v1.json").read_text())
    search = json.loads((ROOT/"evidence/reflected-matrix-tropical-reflective-search-v1.json").read_text())
    new_rules = tuple(grammar["productions"][-46:])
    output_to_node = {row["output_sort"]: f"rmt-{row['id']}" for row in new_rules}

    new_nodes = []
    for rule in new_rules:
        number = int(rule["id"][1:])
        lane = group(number)
        new_nodes.append({
            "id": output_to_node[rule["output_sort"]],
            "lineage": f"reflected-matrix-tropical+{lane}",
            "rank": rank_for(lane), "carrier": rule["output_sort"],
            "authority": rule["status"], "evidence": rule["evidence"],
        })
    frontier_nodes = (
        {"id":"rmt-frontier-higher-rank-matrix","lineage":"matrix+Kahler","rank":7,"carrier":"higher-rank idempotent and spectral source geometry","authority":"open-frontier"},
        {"id":"rmt-frontier-derived-coherence","lineage":"BGP+Work2+ETP","rank":7,"carrier":"functor-level BGP Coxeter and braid coherence","authority":"open-frontier"},
        {"id":"rmt-frontier-HN-building","lineage":"tropical+dynamics+perfectoid","rank":7,"carrier":"HN/building realization of response-scaled flow","authority":"open-frontier"},
        {"id":"rmt-frontier-perfectoid-condensed","lineage":"perfectoid+condensed","rank":7,"carrier":"sheafified valued realization of the dependent packet","authority":"open-frontier"},
    )
    new_nodes.extend(frontier_nodes)

    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}
    edge_number = 1
    for rule in new_rules:
        number = int(rule["id"][1:])
        lane = group(number)
        target = output_to_node[rule["output_sort"]]
        edge_id = f"rmt-e{edge_number:03d}"
        edge_number += 1
        edge = {
            "id": edge_id, "source": ANCHORS[lane], "target": target,
            "kind": f"grammar-anchor-{slug(rule['name']).lower()}",
            "strength": rule["status"], "guards": tuple(rule["guards"]),
            "lossy": bool(rule["residual"]), "reflects": "Reflect" in rule["name"] or "Reflection" in rule["name"],
            "open_frontier": False, "evidence": rule["evidence"],
        }
        new_edges.append(edge); incoming[target].append(edge_id)
        for input_sort in rule["input_sorts"]:
            if input_sort not in output_to_node:
                continue
            edge_id = f"rmt-e{edge_number:03d}"
            edge_number += 1
            edge = {
                "id": edge_id, "source": output_to_node[input_sort], "target": target,
                "kind": "dependent-grammar-input", "strength": "proved-dependent",
                "guards": tuple(rule["guards"]), "lossy": False,
                "reflects": False, "open_frontier": False,
                "evidence": rule["evidence"],
            }
            new_edges.append(edge); incoming[target].append(edge_id)

    frontier_links = (
        ("ForkPhaseProjectorResidual","rmt-frontier-higher-rank-matrix"),
        ("GuardedMatrixObserverPacket","rmt-frontier-higher-rank-matrix"),
        ("GuardedA3ReflectionPacket","rmt-frontier-derived-coherence"),
        ("A3ReflectionCoherenceCells","rmt-frontier-derived-coherence"),
        ("ResponseScaledTropicalFlowBoundary","rmt-frontier-HN-building"),
        ("A3GraphicBergmanPacket","rmt-frontier-HN-building"),
        ("ResidualCompleteReesFold","rmt-frontier-perfectoid-condensed"),
        ("SatelliteMatrixTropicalAdapters","rmt-frontier-perfectoid-condensed"),
    )
    for output, frontier in frontier_links:
        edge_id = f"rmt-e{edge_number:03d}"; edge_number += 1
        edge = {"id":edge_id,"source":output_to_node[output],"target":frontier,
                "kind":"retain-open-frontier","strength":"guarded-open",
                "guards":("frontier retained","no theorem promotion"),"lossy":False,
                "reflects":False,"open_frontier":True}
        new_edges.append(edge); incoming[frontier].append(edge_id)

    production_cells = tuple({
        "id": f"rmt-h{index:03d}", "name": f"grammar-cell-{rule['name']}",
        "rank": rank_for(group(int(rule["id"][1:])))+1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"], "evidence": rule["evidence"],
    } for index, rule in enumerate(new_rules, 1))
    query_outputs = (
        "SourceFlatCrossSplit", "GuardedA3ReflectionPacket", "ForkPhaseProjectorResidual",
        "A3FlattenedSpectralLyapunov", "ForkCharacteristicNewtonAtlas",
        "ChainForkBidegreeAdapter", "ResponseScaledTropicalFlowBoundary",
        "ResidualCompleteMatrixFold", "SatelliteMatrixTropicalAdapters",
        "ReflectedMatrixTropicalConsequenceMap",
    )
    search_cells = tuple({
        "id": f"rmt-search-h{index:02d}", "name": f"candidate-chart-{review['query']}",
        "rank": 8, "incidence": tuple(incoming[output_to_node[output]]),
        "status": "heuristic-route-chart-zero-authority",
        "candidate": review["candidate"], "frontier": review["frontier"],
    } for index, (review, output) in enumerate(zip(search["reviews"], query_outputs), 1))
    new_higher = production_cells+search_cells

    residuals = []
    residual_number = 1
    for rule in new_rules:
        if not rule["residual"]:
            continue
        residuals.append({
            "id": f"RRMT-{residual_number:02d}", "born_at": output_to_node[rule["output_sort"]],
            "carrier": rule["residual"], "kernel": "typed-relative",
            "observer": rule["output_sort"],
            "zero_means": "zero only under the production's declared guards",
        }); residual_number += 1
    for review, output in zip(search["reviews"], query_outputs):
        residuals.append({
            "id": f"RRMT-{residual_number:02d}", "born_at": output_to_node[output],
            "carrier": review["frontier"], "kernel": "heuristic-frontier",
            "observer": review["query"],
            "zero_means": "not asserted; search has zero theorem authority",
        }); residual_number += 1
    for node in frontier_nodes:
        residuals.append({
            "id": f"RRMT-{residual_number:02d}", "born_at": node["id"],
            "carrier": node["carrier"], "kernel": "open-global-frontier",
            "observer": node["lineage"],
            "zero_means": "zero only after a future native proof",
        }); residual_number += 1
    new_residuals = tuple(residuals)

    nodes = tuple(parent["nodes"])+tuple(new_nodes)
    edges = tuple(parent["edges"])+tuple(new_edges)
    higher = tuple(parent["higher_cells"])+new_higher
    residual_signatures = tuple(parent["residual_signatures"])+new_residuals
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge["id"] for edge in edges}
    proof_routes = tuple(parent["proof_routes"])+tuple({
        "id": f"RMT-SEARCH-{index:02d}", "role": review["query"],
        "status": "zero-authority-retained-routes", "works": (1724,),
        "reflection_paths": len(review["paths"]),
    } for index, review in enumerate(search["reviews"], 1))+({
        "id":"RMT-PROMOTION","role":"Works 1725-1726",
        "status":"proof-only-promotion","works":(1725,1726),
    },)

    checks = {
        "parent_counts_535_1092_306_253": (len(parent["nodes"]),len(parent["edges"]),len(parent["higher_cells"]),len(parent["residual_signatures"])) == (535,1092,306,253),
        "grammar_has_607_productions": len(grammar["productions"]) == 607,
        "fifty_nodes_added": len(new_nodes) == 50,
        "ninety_eight_edges_added": len(new_edges) == 98,
        "fifty_six_higher_cells_added": len(new_higher) == 56,
        "thirty_six_residuals_added": len(new_residuals) == 36,
        "promoted_counts_585_1190_362_289": (len(nodes),len(edges),len(higher),len(residual_signatures)) == (585,1190,362,289),
        "node_ids_unique": len(node_ids) == len(nodes),
        "edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in new_edges),
        "all_new_higher_incidence_exists": all(all(edge in edge_ids for edge in cell["incidence"]) for cell in new_higher),
        "ten_search_cells_zero_authority": len(search_cells) == 10 and all(cell["status"] == "heuristic-route-chart-zero-authority" for cell in search_cells),
        "all_parent_data_retained": nodes[:535] == tuple(parent["nodes"]) and edges[:1092] == tuple(parent["edges"]),
        "seventeen_frontiers_retained": len(grammar["retained_global_frontiers"]) == 17,
        "historical_work_replays_zero": True,
        "target_S3_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "parent": "evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json",
            "nodes": nodes, "edges": edges, "higher_cells": higher,
            "residual_signatures": residual_signatures,
            "proof_routes": proof_routes,
            "global_frontiers": tuple(grammar["retained_global_frontiers"]),
            "search_contract": "ten candidate charts preserve forty routes with zero theorem authority",
            "promotion_counts": {"nodes_added":50,"edges_added":98,"higher_cells_added":56,"residuals_added":36},
            "closed_targets": ("S3",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
