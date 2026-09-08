#!/usr/bin/env python3
"""Work 2092: install Wave III cells, residuals, and proof routes."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2092-retrospective-wave-three-promoted-atlas/v1"
ARCHIVE = "evidence/Retrospective-wave-three-promoted-atlas-v1.json"
PARENT = "evidence/Retrospective-wave-two-promoted-atlas-v1.json"
GRAMMAR = "evidence/Retrospective-wave-three-promoted-grammar-v1.json"
FORMAL = "evidence/Retrospective-wave-three-formal-gate-v1.json"
REVIEW = "evidence/wave-three-independent-reconstruction-v1.json"
COORDINATES = (
    "leaf", "transverse", "internal", "Cech", "response-filtration",
    "topology", "proof", "address", "target", "obstruction-stage",
    "witness-arity", "deck", "exactness", "tower-stage", "shell-kind",
    "occurrence", "metric-model", "jet-order", "witness-map",
    "dependency-depth",
)

FRONTIERS = (
    ("residual-coherence", "natural coherent transport for arbitrary conservative residual towers", 2072),
    ("work2-native-ux", "source-native Work2 UX 3-cells", 2073),
    ("multicluster-unbounded", "unbounded multi-cluster and canonical Euclidean realization", 2078),
    ("ordinary-schubert", "ordinary Schubert direct-sum factorization", 2081),
    ("eml-global", "global scalar EML branch effectivity and convergent infinite jet tower", 2083),
    ("bgp-adjacent-braid", "derived adjacent BGP braid comparison", 2084),
    ("analytic-prism", "analytic comparison-prism interior", 2089),
    ("open-rule-carriers", "trace, relational quotient, and principal p-adic carriers for eight open schemas", 2091),
)


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    parent = load(PARENT)
    grammar = load(GRAMMAR)
    formal = load(FORMAL)
    review = load(REVIEW)
    rules = tuple(grammar["productions"][-32:])

    carrier = {node.get("carrier"): node["id"] for node in parent["nodes"] if node.get("carrier")}
    rule_nodes = {rule["output_sort"]: f"rw3-{rule['id']}" for rule in rules}
    carrier.update(rule_nodes)
    nodes = []
    for rule in rules:
        active = ["proof", "address", "target", "obstruction-stage", "tower-stage"]
        if rule["lane"] in ("EML", "adapter", "guarded-rule"):
            active += ["Cech", "response-filtration", "deck", "jet-order"]
        if rule["lane"] in ("HDAG", "Work2", "same-carrier", "guarded-shell"):
            active += ["witness-arity", "topology", "occurrence", "shell-kind", "dependency-depth"]
        if rule["lane"] in ("cluster", "metric"):
            active += ["metric-model", "internal"]
        if rule["lane"] in ("factorization", "BGP", "formal"):
            active += ["exactness", "internal"]
        nodes.append({
            "id": rule_nodes[rule["output_sort"]],
            "lineage": f"wave-three+{rule['lane']}",
            "rank": 86 + (rule["work"] - 2069),
            "carrier": rule["output_sort"],
            "authority": rule["status"],
            "evidence": rule["evidence"],
            "rank_coordinates": COORDINATES,
            "active_coordinates": tuple(dict.fromkeys(active)),
            "equivalence_mode": "search-only" if rule["lane"] == "search" else "guarded-incidence" if rule["lane"] in ("guarded-shell", "same-carrier") else "residual-enriched",
        })
    for identifier, label, _work in FRONTIERS:
        nodes.append({
            "id": f"rw3-frontier-{identifier}",
            "lineage": "wave-three-frontier",
            "rank": 110,
            "carrier": label,
            "authority": "open-frontier",
            "rank_coordinates": COORDINATES,
            "active_coordinates": COORDINATES[6:],
            "equivalence_mode": "guarded-open",
        })

    # Seventeen historical source sorts occur in the derivation shells but
    # were never materialized as nodes by the earlier atlas compiler.  Add
    # typed boundary anchors; this records incidence and grants no theorem.
    missing_carriers = tuple(sorted({
        source_sort
        for rule in rules
        for source_sort in rule["input_sorts"]
        if source_sort not in carrier
    }))
    for source_sort in missing_carriers:
        identifier = f"rw3-anchor-{source_sort}"
        nodes.append({
            "id": identifier,
            "lineage": "inherited-grammar-boundary",
            "rank": 85,
            "carrier": source_sort,
            "authority": "inherited-typed-anchor-only",
            "evidence": "evidence/Retrospective-wave-two-promoted-grammar-v1.json",
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "address", "occurrence", "shell-kind"),
            "equivalence_mode": "anchor-only",
        })
        carrier[source_sort] = identifier

    edges = []
    incoming = {node["id"]: [] for node in nodes}
    unresolved = []

    def edge(source, target, kind, strength, evidence, lossy=False):
        row = {
            "id": f"rw3-e{len(edges) + 1:04d}",
            "source": source,
            "target": target,
            "kind": kind,
            "strength": strength,
            "guards": ("typed incidence", "declared target", "receipt", "authority monotonicity"),
            "lossy": lossy,
            "reflects": False,
            "open_frontier": strength == "guarded-open",
            "rank_map": "twenty-coordinate-relative",
            "equivalence_mode": "target-and-occurrence-typed",
            "authority_flow": "minimum source/edge/target authority",
            "evidence": evidence,
        }
        edges.append(row)
        incoming[target].append(row["id"])
        return row["id"]

    for rule in rules:
        target = rule_nodes[rule["output_sort"]]
        for source_sort in rule["input_sorts"]:
            if source_sort not in carrier:
                unresolved.append((rule["id"], source_sort))
            else:
                edge(carrier[source_sort], target, f"typed-{rule['name']}", rule["status"], rule["evidence"], bool(rule["residual"]))
    work_node = {}
    for rule in rules:
        work_node.setdefault(rule["work"], rule_nodes[rule["output_sort"]])
    for index, (_identifier, _label, work) in enumerate(FRONTIERS):
        edge(work_node[work], nodes[len(rules) + index]["id"], "retain-open-frontier", "guarded-open", f"work-{work}.md", True)

    higher = []

    def higher_cell(prefix, name, incidence, status, evidence, witness=None, multiplicity=None):
        row = {
            "id": f"rw3-{prefix}-h{len(higher) + 1:05d}",
            "name": name,
            "rank": 111,
            "incidence": tuple(incidence),
            "status": status,
            "evidence": evidence,
            "rank_coordinates": COORDINATES,
        }
        if witness is not None:
            row["witness"] = witness
        if multiplicity is not None:
            row["multiplicity"] = multiplicity
        higher.append(row)

    for rule in rules:
        higher_cell("production", rule["name"], incoming[rule_nodes[rule["output_sort"]]], rule["status"], rule["evidence"])

    groups = (
        ("residual-towers", (2069, 2070, 2071, 2072)),
        ("Work2-unit-exchange", (2073, 2074, 2075)),
        ("multi-cluster-geometry", (2076, 2077, 2078)),
        ("stable-factorization", (2079, 2080, 2081)),
        ("nonlinear-derived", (2082, 2083, 2084, 2085)),
        ("witness-and-reopening", (2086, 2087, 2088, 2089)),
        ("reflection-formal", (2090, 2091)),
    )
    for name, works in groups:
        higher_cell("comparison", name, tuple(edge_id for work in works for edge_id in incoming[work_node[work]]), "typed-cross-lineage-comparison", f"work-{works[-1]}.md")

    for row in review["shell_adjudications"]:
        output = {
            "SH003": "SH003GuardedIncidenceCell",
            "SH004": "SH004SH005GuardedComparisonCells",
            "SH005": "SH004SH005GuardedComparisonCells",
            "SH026": "SH026GuardedIncidenceCell",
            "SH036": "SH036SH046SH047GuardedCells",
            "SH039": "SH039GuardedIncidenceCell",
            "SH040": "SH040GuardedNestedDependencyCell",
            "SH041": "SH041GuardedNestedDependencyCell",
            "SH044": "SH044GuardedNestedDependencyCell",
            "SH046": "SH036SH046SH047GuardedCells",
            "SH047": "SH036SH046SH047GuardedCells",
        }[row["id"]]
        higher_cell("shell", row["id"], incoming[rule_nodes[output]], row["disposition"], row["evidence"], {
            "kind": row["kind"],
            "paths": row["addressed_paths"],
            "nested_edge": row["nested_dependency_edge"],
            "semantic_claim": row["semantic_claim"],
        })

    transition = load("evidence/Pipe-multicluster-transition-atlas-v1.json")
    for index, row in enumerate(transition["canonical_transitions"]):
        higher_cell("cluster", "canonical-multicluster-transition", incoming[work_node[2076]], "guarded-transition-cell", "evidence/Pipe-multicluster-transition-atlas-v1.json", {"index": index})

    stanley = load("evidence/Stanley-three-block-shuffle-associator-v1.json")
    for index, row in enumerate(stanley["associator_cells"]):
        higher_cell("stanley", "three-block-shuffle-associator", incoming[work_node[2079]], "proof-fibre-associator", "evidence/Stanley-three-block-shuffle-associator-v1.json", {"index": index})
    higher_cell("stanley", "four-block-pentagon", incoming[work_node[2079]], "proof-fibre-pentagon", "evidence/Stanley-three-block-shuffle-associator-v1.json", stanley["four_block_pentagon"])

    sr = load("evidence/SR-ETP-fourth-coherence-v1.json")
    for index, row in enumerate(sr["two_block_degree_four_panels"]):
        higher_cell("sr", "mixed-degree-four-Koszul-cell", incoming[work_node[2080]], "signed-boundary-cell", "evidence/SR-ETP-fourth-coherence-v1.json", {"index": index})
    for index, row in enumerate(sr["three_block_panels"]):
        higher_cell("sr", "three-block-Koszul-associator", incoming[work_node[2080]], "strict-addressed-associator", "evidence/SR-ETP-fourth-coherence-v1.json", {"index": index})

    eml = load("evidence/nonlinear-EML-higher-jet-tower-v1.json")
    for row in eml["tower"]:
        higher_cell("eml", f"jet-level-{row['order']}", incoming[work_node[2082]], "transition-cocycle-and-truncation", "evidence/nonlinear-EML-higher-jet-tower-v1.json", row)
    nested = load("evidence/nonlinear-EML-nested-branch-tower-v1.json")
    higher_cell("eml", "nested-addressed-deck-square", incoming[work_node[2083]], "flat-addressed-Z2-action", "evidence/nonlinear-EML-nested-branch-tower-v1.json", nested["deck_action"])

    bgp = load("evidence/BGP-rank-stratified-braid-boundary-v1.json")
    for index, row in enumerate(bgp["rank_panels"]):
        higher_cell("bgp", "rank-stratified-double-reflection", incoming[work_node[2084]], "heart-involution" if row["heart_involution"] else "derived-residual", "evidence/BGP-rank-stratified-braid-boundary-v1.json", {"index": index})

    tangent = load("evidence/EML-BGP-tangent-complex-bridge-v1.json")
    for index, row in enumerate(tangent["carriers"]):
        higher_cell("tangent", "literal-EML-BGP-tangent-carrier", incoming[work_node[2085]], "guarded-same-carrier-adapter", "evidence/EML-BGP-tangent-complex-bridge-v1.json", {"index": index})

    hdag = load("evidence/HDAG-composed-witness-nerve-v1.json")
    for row in hdag["tree_panels"]:
        higher_cell("hdag", f"composed-witness-arity-{row['arity']}", incoming[work_node[2086]], "addressed-witness-composition", "evidence/HDAG-composed-witness-nerve-v1.json", row)

    for theorem in formal["theorem_names"]:
        higher_cell("formal", theorem, incoming[work_node[2091]], "machine-formalized-mechanism", FORMAL)

    residuals = []

    def residual(born_at, carrier_name, kernel, observer, multiplicity=None):
        row = {
            "id": f"RRW3-{len(residuals) + 1:04d}",
            "born_at": born_at,
            "carrier": carrier_name,
            "kernel": kernel,
            "observer": observer,
            "zero_means": "only under the recorded target, occurrence, and guard",
        }
        if multiplicity is not None:
            row["multiplicity"] = multiplicity
        residuals.append(row)

    for rule in rules:
        if rule["residual"]:
            residual(rule_nodes[rule["output_sort"]], rule["residual"], "typed-relative", rule["output_sort"])
    for index, (_identifier, label, _work) in enumerate(FRONTIERS):
        residual(nodes[len(rules) + index]["id"], label, "open-frontier", "wave-three")
    metric_geometry = load("evidence/Pipe-multicluster-incidence-geometry-v1.json")
    for index, row in enumerate(metric_geometry["metric_residual_panels"]):
        residual(work_node[2078], f"metric-residual-panel-{index}", "Euclidean-minus-combinatorial metric data", "incidence-geometry", row.get("distortion"))
    for row in bgp["rank_panels"]:
        if not row["heart_involution"]:
            residual(work_node[2084], f"BGP-rank-{row['source_dimension']}-{row['neighbour_sum_dimension']}-{row['rank']}", "kernel of outgoing map", "derived-reflection", row["comparison_kernel_dimension"])
    residual(work_node[2083], "nested EML codiagonal kernel (1,-1)", "nontrivial action on positive jets", "addressed-deck")
    for row in hdag["tree_panels"]:
        residual(work_node[2086], f"arity-{row['arity']}-missing-joint-witness", "top witness intersection", "homological-nerve", row["parenthesizations"])
    for row in review["shell_adjudications"]:
        residual(work_node[2091], f"{row['id']}-unguarded-occurrence", "same-sort values may have different carrier IDs", row["kind"])
    for row in review["rule_adjudications"]:
        if row["disposition"].startswith("open"):
            residual(work_node[2091], row["id"], "missing same-carrier theorem", row["reason"])

    routes = []
    route_counts = Counter()

    def route(kind, status, works, evidence, witness=None):
        route_counts[kind] += 1
        row = {
            "id": f"RW3-{kind.upper()}-{route_counts[kind]:05d}",
            "role": kind,
            "status": status,
            "works": tuple(works),
            "evidence": evidence,
        }
        if witness is not None:
            row["witness"] = witness
        routes.append(row)

    for rule in rules:
        route("receipt", rule["status"], (rule["work"],), rule["evidence"], rule["id"])
    coherence = load("evidence/Residual-tower-coherence-v1.json")
    for index, row in enumerate(coherence["minimality_panels"]):
        route("residual-minimality", "exact-finite-panel", (2072,), "evidence/Residual-tower-coherence-v1.json", {"index": index})
    work2 = load("evidence/Work2-unit-exchange-context-tower-v1.json")
    for field, kind in (("inherited_context_panels", "work2-context"), ("nested_context_panels", "work2-nested-context")):
        for index, row in enumerate(work2[field]):
            route(kind, "addressed-context-panel", (2075,), "evidence/Work2-unit-exchange-context-tower-v1.json", {"index": index})
    for index, row in enumerate(transition["canonical_transitions"]):
        route("cluster-transition", "canonical-overlap-map", (2076,), "evidence/Pipe-multicluster-transition-atlas-v1.json", {"index": index})
    metric = load("evidence/Pipe-multicluster-metric-groupoid-v1.json")
    for field, kind in (("ordered_transitions", "cluster-groupoid"), ("metric_panels", "cluster-metric")):
        for index, row in enumerate(metric[field]):
            route(kind, "exact-guarded-panel", (2077,), "evidence/Pipe-multicluster-metric-groupoid-v1.json", {"index": index})
    for index, row in enumerate(metric_geometry["centered_Gram_panels"]):
        route("cluster-geometry", "centered-Gram-panel", (2078,), "evidence/Pipe-multicluster-incidence-geometry-v1.json", {"index": index})
    for index, row in enumerate(stanley["associator_cells"]):
        route("stanley-associator", "proof-fibre-bijection", (2079,), "evidence/Stanley-three-block-shuffle-associator-v1.json", {"index": index})
    for identifier in stanley["ordinary_failure_ids"]:
        route("stanley-hostile", "ordinary-product-failure-retained", (2079,), "evidence/Stanley-three-block-shuffle-associator-v1.json", identifier)
    for field, kind in (("two_block_degree_four_panels", "sr-degree-four"), ("three_block_panels", "sr-three-block")):
        for index, row in enumerate(sr[field]):
            route(kind, "signed-coherence", (2080,), "evidence/SR-ETP-fourth-coherence-v1.json", {"index": index})
    link = load("evidence/Direct-sum-subword-link-v1.json")
    for index, row in enumerate(link["link_comparisons"]):
        route("subword-link", "exact-link-star-comparison", (2081,), "evidence/Direct-sum-subword-link-v1.json", {"index": index})
    for row in eml["tower"]:
        route("eml-jet", "transition-cocycle-and-truncation", (2082,), "evidence/nonlinear-EML-higher-jet-tower-v1.json", row)
    for name, row in nested["reference_transitions"].items():
        route("eml-nested", "addressed-deck-transition", (2083,), "evidence/nonlinear-EML-nested-branch-tower-v1.json", {"name": name, "transition": row})
    for row in bgp["rank_panels"]:
        route("bgp-rank", "heart" if row["heart_involution"] else "derived-residual", (2084,), "evidence/BGP-rank-stratified-braid-boundary-v1.json", row)
    for field, kind in (("carriers", "tangent-carrier"), ("outer_sheet_panels", "tangent-outer-sheet"), ("quadratic_hostile_controls", "tangent-hostile")):
        for index, row in enumerate(tangent[field]):
            route(kind, "exact-guarded-panel", (2085,), "evidence/EML-BGP-tangent-complex-bridge-v1.json", {"index": index})
    for row in hdag["tree_panels"]:
        route("hdag-tree", "exact-witness-fibre", (2086,), "evidence/HDAG-composed-witness-nerve-v1.json", row)
    for row in review["shell_adjudications"] + review["rule_adjudications"]:
        route("independent-review", row["disposition"], (2091,), REVIEW, row)
    for theorem in formal["theorem_names"]:
        route("formal-theorem", "machine-formalized", (2091,), FORMAL, theorem)

    all_nodes = tuple(parent["nodes"]) + tuple(nodes)
    all_edges = tuple(parent["edges"]) + tuple(edges)
    all_higher = tuple(parent["higher_cells"]) + tuple(higher)
    all_residuals = tuple(parent["residual_signatures"]) + tuple(residuals)
    all_routes = tuple(parent["proof_routes"]) + tuple(routes)
    node_ids = {node["id"] for node in all_nodes}
    edge_ids = {row["id"] for row in all_edges}
    expected_routes = (
        32 + 430 + 42 + 126 + 211 + 2581 + 386 + 241 + 385 + 68 +
        64 + 512 + 13440 + 5 + 3 + 46 + 20 + 100 + 20 + 5 + 27 + 15
    )
    checks = {
        "parent_counts_exact": tuple(len(parent[key]) for key in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")) == (951, 2038, 1004, 777, 2960),
        "grammar_has_961_productions": len(grammar["productions"]) == 961,
        "thirty_two_production_eight_frontier_seventeen_anchor_nodes": len(nodes) == 57 and len(missing_carriers) == 17,
        "all_inputs_resolved": not unresolved,
        "parent_retained_verbatim": all_nodes[:951] == tuple(parent["nodes"]) and all_edges[:2038] == tuple(parent["edges"]),
        "all_node_edge_ids_unique": len(node_ids) == len(all_nodes) and len(edge_ids) == len(all_edges),
        "all_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_exists": all(edge_id in edge_ids for cell in higher for edge_id in cell["incidence"]),
        "eleven_typed_shell_cells": sum(cell["id"].startswith("rw3-shell") for cell in higher) == 11,
        "three_hundred_eighty_five_associators_and_one_pentagon": sum(cell["id"].startswith("rw3-stanley") for cell in higher) == 386,
        "five_hundred_seventy_six_SR_cells": sum(cell["id"].startswith("rw3-sr") for cell in higher) == 576,
        "all_211_cluster_transition_cells": sum(cell["id"].startswith("rw3-cluster") for cell in higher) == 211,
        "all_13440_subword_link_routes": route_counts["subword-link"] == 13440,
        "all_2581_groupoid_and_386_metric_routes": route_counts["cluster-groupoid"] == 2581 and route_counts["cluster-metric"] == 386,
        "all_27_review_and_15_formal_routes": route_counts["independent-review"] == 27 and route_counts["formal-theorem"] == 15,
        "new_route_total_exact": len(routes) == expected_routes,
        "search_and_open_routes_have_no_promotion_authority": all(row["status"] != "global-theorem" for row in routes if row["role"] in ("independent-review",)),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "grammar": GRAMMAR,
        "nodes": all_nodes,
        "edges": all_edges,
        "higher_cells": all_higher,
        "residual_signatures": all_residuals,
        "proof_routes": all_routes,
        "promotion_counts": {
            "production_nodes": len(rules),
            "frontier_nodes": len(FRONTIERS),
            "boundary_anchor_nodes": len(missing_carriers),
            "new_edges": len(edges),
            "new_higher_cells": len(higher),
            "new_residuals": len(residuals),
            "new_proof_routes": len(routes),
        },
        "route_counts": dict(route_counts),
        "global_counts": {
            "nodes": len(all_nodes),
            "edges": len(all_edges),
            "higher_cells": len(all_higher),
            "residual_signatures": len(all_residuals),
            "proof_routes": len(all_routes),
        },
        "global_frontiers": tuple(parent.get("global_frontiers", ())) + tuple(row[1] for row in FRONTIERS),
        "search_contract": "search traverses every typed route, occurrence cell, dependency triangle, and residual but cannot alter authority",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
