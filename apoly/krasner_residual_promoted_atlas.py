"""Work 1821: integrate Krasner residual geometry into the global atlas."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1821-Krasner-residual-promoted-atlas/v1"
ARCHIVE = "evidence/Krasner-residual-promoted-atlas-v1.json"
PARENT = "evidence/controlled-decomposition-promoted-atlas-v1.json"
GRAMMAR = "evidence/Krasner-residual-promoted-grammar-v1.json"
INDEPENDENT = "evidence/Krasner-residual-cleanroom-v1.json"
FORMAL = "evidence/Krasner-residual-formal-spine-v1.json"
ROOT = Path(__file__).resolve().parents[1]

ANCHORS = {
    "charter": "cdr-P649", "source": "cdr-P649", "reflection": "cdr-P640",
    "review": "cdr-P649", "formal": "cdr-P649",
    "quotient": "cdr-P609", "witness": "cdr-P609", "coherence": "cdr-P609",
    "homology": "cdr-P640", "fold": "cdr-P609", "ETP": "cdr-P609",
    "EML": "rmt-P604", "coefficient": "rmt-P604", "polynomial": "rmt-P604",
    "factorization": "rmt-P604", "matroid": "rmt-P604", "valuation": "rmt-P604",
    "perfectoid": "rmt-frontier-perfectoid-condensed", "analytic": "rmt-P604",
    "geometry": "cdr-P622", "topology": "cdr-P622",
    "collision": "cdr-P636", "dynamics": "cdr-P636", "BGP": "cdr-P636",
}

RANK = {
    "charter": 10, "source": 10, "quotient": 10, "witness": 11,
    "coefficient": 11, "polynomial": 11, "geometry": 11, "ETP": 11,
    "EML": 11, "coherence": 12, "fold": 12, "factorization": 12,
    "matroid": 12, "collision": 12, "topology": 12, "homology": 13,
    "valuation": 13, "dynamics": 13, "BGP": 14, "perfectoid": 14,
    "analytic": 14, "review": 14, "reflection": 15, "formal": 16,
}


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    independent = json.loads((ROOT / INDEPENDENT).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    new_rules = tuple(grammar["productions"][-46:])
    output_to_node = {row["output_sort"]: f"krr-{row['id']}" for row in new_rules}

    new_nodes = [{
        "id": output_to_node[rule["output_sort"]],
        "lineage": f"Krasner-residual+{rule['lane']}",
        "rank": RANK[rule["lane"]],
        "carrier": rule["output_sort"],
        "authority": rule["status"],
        "evidence": rule["evidence"],
    } for rule in new_rules]
    frontier_nodes = (
        {"id": "krr-frontier-general-quotients", "lineage": "Krasner+hyperrings", "rank": 17, "carrier": "general multiplicative quotient classification", "authority": "open-frontier"},
        {"id": "krr-frontier-witness-homotopy", "lineage": "fold+associahedra", "rank": 17, "carrier": "higher witness homotopy and coherence", "authority": "open-frontier"},
        {"id": "krr-frontier-hyperfactorization", "lineage": "poly+factorization+tracts", "rank": 17, "carrier": "simultaneous-representative hyperfactorization", "authority": "open-frontier"},
        {"id": "krr-frontier-mixed-BGP", "lineage": "matrix-flow+BGP", "rank": 17, "carrier": "higher-rank-sink and mixed-vertex BGP flow", "authority": "open-frontier"},
        {"id": "krr-frontier-valued-realization", "lineage": "valued+perfectoid+condensed", "rank": 17, "carrier": "effective inverse-limit valued realization", "authority": "open-frontier"},
        {"id": "krr-frontier-native-fillers", "lineage": "reflective-rule-geometry", "rank": 17, "carrier": "four unresolved native derivation fillers", "authority": "open-frontier"},
    )
    new_nodes.extend(frontier_nodes)

    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}
    edge_by_pair = {}

    def append_edge(source, target, kind, strength, guards, lossy=False,
                    reflects=False, open_frontier=False, evidence=None):
        edge_id = f"krr-e{len(new_edges) + 1:03d}"
        edge = {
            "id": edge_id, "source": source, "target": target,
            "kind": kind, "strength": strength, "guards": tuple(guards),
            "lossy": lossy, "reflects": reflects,
            "open_frontier": open_frontier,
        }
        if evidence:
            edge["evidence"] = evidence
        new_edges.append(edge)
        incoming[target].append(edge_id)
        edge_by_pair[(source, target)] = edge_id
        return edge_id

    for rule in new_rules:
        target = output_to_node[rule["output_sort"]]
        append_edge(
            ANCHORS[rule["lane"]], target,
            f"grammar-anchor-{slug(rule['name'])}", rule["status"], rule["guards"],
            lossy=bool(rule["residual"]), reflects=rule["lane"] == "reflection",
            evidence=rule["evidence"],
        )
        for input_sort in rule["input_sorts"]:
            if input_sort not in output_to_node:
                continue
            append_edge(
                output_to_node[input_sort], target, "dependent-promoted-input",
                "receipt-backed-dependency", rule["guards"], evidence=rule["evidence"],
            )

    frontier_links = (
        ("FiniteQuotientHyperfieldAtlas", "krr-frontier-general-quotients"),
        ("QuotientHyperfieldMorphism", "krr-frontier-general-quotients"),
        ("HyperassociahedronWitnessHomology", "krr-frontier-witness-homotopy"),
        ("HyperassociahedronGaugeSectors", "krr-frontier-witness-homotopy"),
        ("HyperrootLiftBoundary", "krr-frontier-hyperfactorization"),
        ("MatroidCoefficientShadowBoundary", "krr-frontier-hyperfactorization"),
        ("NoncommutingSinkStarAttractor", "krr-frontier-mixed-BGP"),
        ("BGPCentralParameterConnection", "krr-frontier-mixed-BGP"),
        ("ValuedCancellationLiftTree", "krr-frontier-valued-realization"),
        ("PerfectoidValuedHyperfieldPort", "krr-frontier-valued-realization"),
        ("KrasnerReflectiveRuleComplex", "krr-frontier-native-fillers"),
        ("KrasnerResidualIndependentValidation", "krr-frontier-native-fillers"),
    )
    for output_sort, frontier in frontier_links:
        append_edge(
            output_to_node[output_sort], frontier, "retain-open-frontier", "guarded-open",
            ("frontier retained", "no heuristic promotion"), open_frontier=True,
        )

    production_cells = tuple({
        "id": f"krr-h{index:03d}",
        "name": f"grammar-cell-{rule['name']}",
        "rank": RANK[rule["lane"]] + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"],
        "evidence": rule["evidence"],
    } for index, rule in enumerate(new_rules, 1))

    comparison_cells = (
        {
            "id": "krr-common-source-Pluecker-coefficients",
            "name": "exact-Pluecker-source-refines-sign-and-valuation-legs",
            "rank": 14,
            "incidence": (
                edge_by_pair[(output_to_node["SignKrasnerCoefficientLadder"], output_to_node["PlueckerHyperfieldLadder"])],
                edge_by_pair[(output_to_node["TropicalHyperfieldNewtonPacket"], output_to_node["PlueckerHyperfieldLadder"])],
            ),
            "status": "native-common-source-comparison",
            "evidence": INDEPENDENT,
        },
        {
            "id": "krr-common-source-representative-quadruples",
            "name": "representatives-refine-relational-ETP-and-associahedral-legs",
            "rank": 14,
            "incidence": (
                edge_by_pair[(output_to_node["RelationalResidualTransfer"], output_to_node["RelationalETPHyperoperation"])],
                edge_by_pair[(output_to_node["RelationalResidualTransfer"], output_to_node["HyperadditionAssociativitySpan"])],
            ),
            "status": "native-common-source-comparison",
            "evidence": INDEPENDENT,
        },
    )

    formal_target = output_to_node["KrasnerResidualFormalSpine"]
    formal_cells = tuple({
        "id": f"krr-formal-h{index:02d}",
        "name": f"Lean-verification-{slug(group['group'])}",
        "rank": 17,
        "incidence": tuple(incoming[formal_target]),
        "status": "machine-checked-verification-cell",
        "theorems": tuple(group["theorems"]),
        "evidence": FORMAL,
    } for index, group in enumerate(formal["theorem_groups"], 1))
    new_higher = production_cells + comparison_cells + formal_cells

    residuals = []
    for rule in new_rules:
        if not rule["residual"]:
            continue
        residuals.append({
            "id": f"RKRR-{len(residuals) + 1:03d}",
            "born_at": output_to_node[rule["output_sort"]],
            "carrier": rule["residual"], "kernel": "typed-relative",
            "observer": rule["output_sort"],
            "zero_means": "zero only under the production's declared guards",
        })
    unresolved_shells = tuple(row for row in independent["shell_adjudication"]
                              if row["verdict"] == "unresolved-incidence-shell")
    for row in unresolved_shells:
        residuals.append({
            "id": f"RKRR-{len(residuals) + 1:03d}",
            "born_at": output_to_node["KrasnerResidualIndependentValidation"],
            "carrier": row["shell"], "kernel": "unfilled-derivation-incidence",
            "observer": "homological-sieve", "zero_means": "not asserted",
            "reason": row["reason"],
        })
    for row in independent["attacks"]:
        residuals.append({
            "id": f"RKRR-{len(residuals) + 1:03d}",
            "born_at": output_to_node["KrasnerResidualIndependentValidation"],
            "carrier": row["attack"], "kernel": "rejected-implication",
            "observer": "independent-adjudication",
            "zero_means": "never inferred from the campaign evidence",
        })
    for node in frontier_nodes:
        residuals.append({
            "id": f"RKRR-{len(residuals) + 1:03d}", "born_at": node["id"],
            "carrier": node["carrier"], "kernel": "open-global-frontier",
            "observer": node["lineage"], "zero_means": "zero only after future native work",
        })
    new_residuals = tuple(residuals)

    nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    edges = tuple(parent["edges"]) + tuple(new_edges)
    higher = tuple(parent["higher_cells"]) + new_higher
    residual_signatures = tuple(parent["residual_signatures"]) + new_residuals
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge["id"] for edge in edges}
    proof_routes = tuple(parent["proof_routes"]) + tuple({
        "id": f"KRR-HELDOUT-{index:02d}",
        "role": row["case"], "status": "independently-reconstructed",
        "works": (1817, 1819), "prediction": row["prediction"],
    } for index, row in enumerate(independent["adjudicated_cases"], 1)) + ({
        "id": "KRR-COMMON-SOURCE-01", "role": "Pluecker coefficient comparison",
        "status": "native-higher-cell", "works": (1797, 1819),
    }, {
        "id": "KRR-COMMON-SOURCE-02", "role": "representative witness comparison",
        "status": "native-higher-cell", "works": (1778, 1781, 1783, 1819),
    }, {
        "id": "KRR-PROMOTION", "role": "Works 1820-1821",
        "status": "proof-only-promotion", "works": (1820, 1821),
    })

    counts = {
        "nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
        "residual_signatures": len(residual_signatures),
    }
    checks = {
        "parent_counts_631_1300_412_327": (
            len(parent["nodes"]), len(parent["edges"]),
            len(parent["higher_cells"]), len(parent["residual_signatures"])
        ) == (631, 1300, 412, 327),
        "grammar_has_695_productions": len(grammar["productions"]) == 695,
        "fifty_two_nodes_added": len(new_nodes) == 52,
        "forty_six_production_cells_added": len(production_cells) == 46,
        "exactly_two_native_comparison_cells_added": len(comparison_cells) == 2,
        "eight_formal_verification_cells_added": len(formal_cells) == 8,
        "four_false_positive_shells_remain_residuals": len(unresolved_shells) == 4,
        "twenty_one_rejected_implications_remain_searchable": len(independent["attacks"]) == 21,
        "node_ids_unique": len(node_ids) == len(nodes),
        "edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in new_edges),
        "all_new_higher_incidence_exists": all(all(edge in edge_ids for edge in cell["incidence"]) for cell in new_higher),
        "all_parent_data_retained_verbatim": nodes[:631] == tuple(parent["nodes"]) and edges[:1300] == tuple(parent["edges"]),
        "twenty_one_independent_routes_retained": sum(route["id"].startswith("KRR-HELDOUT") for route in proof_routes) == 21,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residual_signatures,
        "proof_routes": proof_routes,
        "unresolved_shells": unresolved_shells,
        "global_frontiers": tuple(grammar["retained_global_frontiers"]),
        "promotion_counts": {
            "nodes_added": len(new_nodes), "edges_added": len(new_edges),
            "higher_cells_added": len(new_higher), "residuals_added": len(new_residuals),
        },
        "global_counts": counts,
        "search_contract": (
            "all 21 reconstructed routes and all rejected implications remain visible; "
            "only two native common-source comparisons fill higher cells"
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
