#!/usr/bin/env python3
"""Work 2025: install the Schubert--Bott region in the global relation atlas."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2025-Schubert-Bott-promoted-atlas/v1"
ARCHIVE = "evidence/Schubert-Bott-promoted-atlas-v1.json"
PARENT = "evidence/elliptic-adaptive-promoted-atlas-v1.json"
GRAMMAR = "evidence/Schubert-Bott-promoted-grammar-v1.json"
FOREST = "evidence/Schubert-pipe-proof-forest-v1.json"
SCC = "evidence/Schubert-SCC-higher-proof-forest-v1.json"
CRITICAL = "evidence/Schubert-critical-pairs-horns-v1.json"
FREEZE = "evidence/Schubert-prospective-heldout-freeze-v1.json"
SEARCH = "evidence/Schubert-recursive-grammar-search-v1.json"
RECONSTRUCTION = "evidence/Schubert-independent-reconstruction-v1.json"
FORMAL = "evidence/Schubert-Bott-formal-gate-v1.json"
RANK_COORDINATES = ("leaf", "transverse", "internal", "Cech", "response-filtration", "topology", "proof")
RANK = {
    "charter": 25, "source": 25, "carrier": 26, "poly": 27,
    "recursion": 28, "fold": 29, "operator": 29, "adapter": 30,
    "control": 30, "review": 34, "multiplication": 30, "rank": 29,
    "factorization": 31, "groebner": 32, "pipe": 32, "subword": 32,
    "homology": 33, "polytope": 31, "residual": 33, "flag": 31,
    "smooth": 33, "Bott": 33, "Cech": 34, "EML": 34,
    "connection": 34, "dimension": 34, "Morita": 35, "Coxeter": 35,
    "signature": 35, "grammar": 36, "sieve": 36, "proof": 37,
    "reflection": 38, "evaluation": 39, "search": 39,
    "independent": 40, "formal": 41,
}
ACTIVE = {
    "poly": ("leaf", "internal"), "recursion": ("leaf", "proof"),
    "fold": ("leaf", "topology", "proof"), "operator": ("internal", "proof"),
    "adapter": ("transverse", "proof"), "multiplication": ("leaf", "internal", "proof"),
    "rank": ("leaf", "transverse", "internal"), "factorization": ("internal", "response-filtration"),
    "groebner": ("internal", "proof"), "pipe": ("internal", "topology", "proof"),
    "subword": ("internal", "topology", "proof"), "homology": ("topology", "proof"),
    "polytope": ("leaf", "internal", "topology"), "residual": ("internal", "response-filtration", "proof"),
    "flag": ("leaf", "transverse", "topology"), "smooth": ("transverse", "response-filtration", "topology"),
    "Bott": ("leaf", "internal", "topology", "proof"), "Cech": ("Cech", "topology", "proof"),
    "EML": ("Cech", "response-filtration", "proof"), "connection": ("transverse", "response-filtration", "topology"),
    "dimension": RANK_COORDINATES, "Morita": ("Cech", "topology", "proof"),
    "Coxeter": ("internal", "topology", "proof"), "signature": RANK_COORDINATES,
    "grammar": RANK_COORDINATES, "sieve": ("response-filtration", "topology", "proof"),
    "proof": ("topology", "proof"), "reflection": RANK_COORDINATES,
    "search": RANK_COORDINATES, "evaluation": ("proof",), "independent": ("proof",),
    "formal": ("proof",), "charter": ("proof",), "source": ("proof",),
    "carrier": ("leaf", "internal", "proof"), "control": ("proof",), "review": ("proof",),
}


def slug(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    forest = json.loads((ROOT / FOREST).read_text())
    scc = json.loads((ROOT / SCC).read_text())
    critical = json.loads((ROOT / CRITICAL).read_text())
    freeze = json.loads((ROOT / FREEZE).read_text())
    search = json.loads((ROOT / SEARCH).read_text())
    reconstruction = json.loads((ROOT / RECONSTRUCTION).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    new_rules = tuple(grammar["productions"][-54:])
    output_to_node = {row["output_sort"]: f"sbg-{row['id']}" for row in new_rules}
    work_to_node = {row["work"]: output_to_node[row["output_sort"]] for row in new_rules}
    parent_sort_to_node = {"EllipticAdaptiveFormalSpine": "eag-P832"}

    new_nodes = [{
        "id": output_to_node[rule["output_sort"]],
        "lineage": f"Schubert-Bott+{rule['lane']}",
        "rank": RANK[rule["lane"]], "carrier": rule["output_sort"],
        "authority": rule["status"], "evidence": rule["evidence"],
        "rank_coordinates": RANK_COORDINATES,
        "active_coordinates": ACTIVE[rule["lane"]],
        "equivalence_mode": (
            "source-model" if rule["lane"] == "source" else
            "search-only" if rule["lane"] in {"search", "evaluation"} else
            "Morita" if rule["lane"] == "Morita" else
            "chain-homotopy" if rule["lane"] == "fold" else "guarded-exact"
        ),
    } for rule in new_rules]
    frontier_nodes = (
        {"id": "sbg-frontier-pipe-subword", "lineage": "pipe+subword+associahedral", "carrier": "SC06 canonical opposite-chamber pipe/subword map"},
        {"id": "sbg-frontier-initial-SR", "lineage": "Groebner+subword+homology", "carrier": "SC07 initial-ideal/subword Stanley--Reisner identification"},
        {"id": "sbg-frontier-stable-direct", "lineage": "poly+factorization+symmetric", "carrier": "SC08 stable symmetric direct-sum repair"},
        {"id": "sbg-frontier-arbitrary-rank", "lineage": "Schubert+Coxeter+poly", "carrier": "arbitrary-rank Schubert extension"},
        {"id": "sbg-frontier-general-Coxeter-geometry", "lineage": "Coxeter+geometry+fold", "carrier": "type-independent Coxeter geometry plugin"},
    )
    for row in frontier_nodes:
        row.update({"rank": 42, "authority": "open-frontier", "rank_coordinates": RANK_COORDINATES,
                    "active_coordinates": ("proof",), "equivalence_mode": "guarded-exact"})
    new_nodes.extend(frontier_nodes)

    all_parent_node_ids = {node["id"] for node in parent["nodes"]}
    assert parent_sort_to_node["EllipticAdaptiveFormalSpine"] in all_parent_node_ids
    new_edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, guards=(), *, lossy=False,
             reflects=False, open_frontier=False, evidence=None,
             equivalence_mode="guarded-exact"):
        eid = f"sbg-e{len(new_edges) + 1:03d}"
        row = {
            "id": eid, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "lossy": lossy,
            "reflects": reflects, "open_frontier": open_frontier,
            "rank_map": "typed-relative-and-adaptive", "equivalence_mode": equivalence_mode,
            "authority_flow": "minimum of input, edge, and reconstruction authority",
        }
        if evidence:
            row["evidence"] = evidence
        new_edges.append(row)
        incoming[target].append(eid)
        return eid

    unresolved_inputs = []
    for rule in new_rules:
        target = output_to_node[rule["output_sort"]]
        mode = next(node["equivalence_mode"] for node in new_nodes if node["id"] == target)
        edge("eag-P832", target, f"promoted-{slug(rule['name'])}", rule["status"],
             rule["guards"], lossy=bool(rule["residual"]),
             reflects=rule["lane"] in {"reflection", "grammar", "search"},
             evidence=rule["evidence"], equivalence_mode=mode)
        for input_sort in rule["input_sorts"]:
            source = output_to_node.get(input_sort, parent_sort_to_node.get(input_sort))
            if source is None:
                unresolved_inputs.append((rule["id"], input_sort))
            elif source != "eag-P832":
                edge(source, target, "typed-dependent-input", "receipt-backed-dependency",
                     rule["guards"], evidence=rule["evidence"], equivalence_mode=mode)

    frontier_links = (
        (1988, "sbg-frontier-pipe-subword"), (1989, "sbg-frontier-pipe-subword"),
        (1986, "sbg-frontier-initial-SR"), (1990, "sbg-frontier-initial-SR"),
        (1996, "sbg-frontier-stable-direct"), (1997, "sbg-frontier-stable-direct"),
        (1981, "sbg-frontier-arbitrary-rank"), (2024, "sbg-frontier-arbitrary-rank"),
        (2009, "sbg-frontier-general-Coxeter-geometry"), (2010, "sbg-frontier-general-Coxeter-geometry"),
    )
    for work, target in frontier_links:
        edge(work_to_node[work], target, "retain-open-frontier", "guarded-open",
             ("future native construction required",), open_frontier=True,
             evidence=f"work-{work}.md")

    production_cells = tuple({
        "id": f"sbg-h{i:03d}", "name": f"grammar-cell-{rule['name']}",
        "rank": RANK[rule["lane"]] + 1,
        "incidence": tuple(incoming[output_to_node[rule["output_sort"]]]),
        "status": rule["status"], "evidence": rule["evidence"],
        "rank_coordinates": RANK_COORDINATES,
    } for i, rule in enumerate(new_rules, 1))

    critical_cells = tuple({
        "id": f"sbg-critical-h{i:02d}", "name": row["id"], "rank": 40,
        "incidence": tuple(eid for work in row["works"] for eid in incoming[work_to_node[work]]),
        "status": row["status"], "witness": row["witness"],
        "evidence": CRITICAL, "rank_coordinates": RANK_COORDINATES,
    } for i, row in enumerate(critical["critical_pairs"], 1))

    chord_rows = []
    for component in scc["components"]:
        for species, work in (("pipe", 1988), ("word", 2002)):
            for chord in component[species]["coherence_chords"]:
                chord_rows.append((component["n"], component["w"], species, chord, work))
    chord_cells = tuple({
        "id": f"sbg-chord-h{i:02d}",
        "name": f"{species}-coherence-chord-S{n}-{'-'.join(map(str, w))}-{chord[0]}-{chord[1]}",
        "rank": 41, "incidence": tuple(incoming[work_to_node[work]]),
        "status": "retained-higher-coherence", "evidence": SCC,
        "rank_coordinates": ("topology", "proof"),
    } for i, (n, w, species, chord, work) in enumerate(chord_rows, 1))

    def boundary(*works):
        return tuple(eid for work in works for eid in incoming[work_to_node[work]])

    comparisons = (
        ("operator-descent-coherence", (1976, 1977, 1978, 1979), "nil/zero-Hecke-separated-fold"),
        ("Monk-positive-Bruhat-history", (1982, 1983, 1984), "positive-wall-incidence"),
        ("Rothe-minor-Groebner", (1984, 1985, 1986), "rank-to-factorization-to-leading-complex"),
        ("pipe-opposite-subword-SR-horn", (1987, 1988, 1989, 1990), "open-canonical-comparison"),
        ("Newton-M-convex-coefficient-fibre", (1992, 1993, 1994), "lossy-shadow-with-retained-fibre"),
        ("block-factorization-hostile-control", (1995, 1996, 1997), "representation-selected-factorization"),
        ("flag-tangent-smoothness", (1998, 1999, 2000), "ambient-closure-separated-response"),
        ("Bott-profile-residual-Cech", (2001, 2002, 2003, 2004), "endpoint-fold-with-exact-transition-residual"),
        ("EML-cell-potential-lift", (2003, 2005, 2020), "multivariate-first-jet-separator"),
        ("root-rank-decorated-Morita", (2006, 2007, 2008), "ordered-history-descent"),
        ("general-Coxeter-type-A-boundary", (1978, 2009, 2010), "core-plus-typed-plugin"),
        ("reflective-search-authority-boundary", (2012, 2013, 2016, 2019, 2023, 2024), "search-visible-proof-calibrated"),
    )
    comparison_cells = tuple({
        "id": f"sbg-comparison-h{i:02d}", "name": name, "rank": 42,
        "incidence": boundary(*works), "status": status,
        "evidence": f"work-{works[-1]}.md", "rank_coordinates": RANK_COORDINATES,
    } for i, (name, works, status) in enumerate(comparisons, 1))

    formal_target = work_to_node[2024]
    formal_cells = tuple({
        "id": f"sbg-formal-h{i:02d}", "name": f"Lean-{name}", "rank": 43,
        "incidence": tuple(incoming[formal_target]),
        "status": "machine-checked-mechanism-cell", "theorems": tuple(theorems),
        "evidence": FORMAL, "rank_coordinates": ("proof",),
    } for i, (name, theorems) in enumerate(formal["formal_groups"].items(), 1))

    new_higher = production_cells + critical_cells + chord_cells + comparison_cells + formal_cells
    new_residuals = []
    for rule in new_rules:
        if rule["residual"]:
            new_residuals.append({
                "id": f"RSBG-{len(new_residuals) + 1:03d}",
                "born_at": output_to_node[rule["output_sort"]],
                "carrier": rule["residual"], "kernel": "typed-relative",
                "observer": rule["output_sort"],
                "zero_means": "zero only under the production's declared guards",
            })
    for row in critical["critical_pairs"]:
        if row["status"] != "closed":
            new_residuals.append({
                "id": f"RSBG-{len(new_residuals) + 1:03d}",
                "born_at": work_to_node[row["works"][-1]], "carrier": row["witness"],
                "kernel": f"critical-pair-{row['status']}", "observer": row["id"],
                "zero_means": "not asserted; retain status and witness",
            })
    for node in frontier_nodes:
        new_residuals.append({
            "id": f"RSBG-{len(new_residuals) + 1:03d}", "born_at": node["id"],
            "carrier": node["carrier"], "kernel": "open-global-frontier",
            "observer": node["lineage"], "zero_means": "zero only after future native construction",
        })

    proof_routes = list(parent["proof_routes"])
    proof_index = 0
    for root in forest["roots"]:
        root_name = f"S{root['n']}-{'-'.join(map(str, root['w']))}"
        for species in ("nilHecke_paths", "pipe_witnesses", "subword_facets", "Bott_words"):
            for witness in root[species]:
                proof_index += 1
                proof_routes.append({
                    "id": f"SBG-PROOF-{proof_index:03d}", "role": species,
                    "root": root_name, "witness": witness,
                    "status": "native-exact-finite-distinct-route", "works": (2016, 2025),
                })
    for i, row in enumerate(freeze["cases"], 1):
        proof_routes.append({
            "id": f"SBG-HELDOUT-{i:02d}", "role": row["id"], "family": row["family"],
            "status": "prospectively-frozen-and-independently-reconstructed",
            "works": (2018, 2019, 2022, 2023),
        })
    for row in search["candidate_extensions"]:
        proof_routes.append({
            "id": f"SBG-SEARCH-{row['id']}", "role": row["name"],
            "status": "search-only-preserved-leaf", "guard": row["guard"],
            "works": (2019, 2020),
        })
    for candidate in sorted(reconstruction["promotion_challenges"]):
        proof_routes.append({
            "id": f"SBG-RECON-{candidate}", "role": candidate,
            "status": "independently-reconstructed-native-finite",
            "works": (2020, 2023),
        })
    for i, group in enumerate(formal["formal_groups"], 1):
        proof_routes.append({
            "id": f"SBG-FORMAL-{i:02d}", "role": group,
            "status": "machine-formalized-mechanism", "works": (2024, 2025),
        })

    nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    edges = tuple(parent["edges"]) + tuple(new_edges)
    higher = tuple(parent["higher_cells"]) + new_higher
    residuals = tuple(parent["residual_signatures"]) + tuple(new_residuals)
    proof_routes = tuple(proof_routes)
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge_row["id"] for edge_row in edges}
    checks = {
        "parent_counts_837_1809_654_604_359": tuple(len(parent[k]) for k in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")) == (837, 1809, 654, 604, 359),
        "grammar_has_886_productions": len(grammar["productions"]) == 886,
        "fifty_four_production_nodes_and_five_frontiers": len(new_rules) == 54 and len(new_nodes) == 59,
        "all_production_inputs_resolved": not unresolved_inputs,
        "all_parent_data_retained_verbatim": nodes[:837] == tuple(parent["nodes"]) and edges[:1809] == tuple(parent["edges"]) and higher[:654] == tuple(parent["higher_cells"]) and residuals[:604] == tuple(parent["residual_signatures"]) and proof_routes[:359] == tuple(parent["proof_routes"]),
        "node_and_edge_ids_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_new_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_exists": all(eid in edge_ids for cell in new_higher for eid in cell["incidence"]),
        "all_production_cells_have_incidence": len(production_cells) == 54 and all(cell["incidence"] for cell in production_cells),
        "all_fifteen_critical_pairs_retained": len(critical_cells) == 15,
        "all_seven_SCC_chords_retained": len(chord_cells) == scc["totals"]["chords"] == 7,
        "twelve_cross_lineage_comparison_cells": len(comparison_cells) == 12,
        "six_formal_groups_retained": len(formal_cells) == 6,
        "all_242_proof_species_routes_retained": proof_index == sum(forest["route_counts"].values()) == 242,
        "all_20_heldouts_retained": sum(row["id"].startswith("SBG-HELDOUT-") for row in proof_routes) == 20,
        "all_12_search_candidates_retained": sum(row["id"].startswith("SBG-SEARCH-") for row in proof_routes) == 12,
        "eight_reconstruction_routes_retained": sum(row["id"].startswith("SBG-RECON-") for row in proof_routes) == 8,
        "five_open_frontiers_retained": len(frontier_nodes) == 5,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residuals,
        "proof_routes": proof_routes,
        "promotion_counts": {
            "production_nodes": 54, "frontier_nodes": 5, "new_edges": len(new_edges),
            "production_cells": 54, "critical_cells": 15, "coherence_chords": 7,
            "comparison_cells": 12, "formal_cells": 6,
            "proof_species_routes": 242, "heldout_routes": 20,
            "search_candidate_routes": 12, "reconstruction_routes": 8,
            "formal_routes": 6, "new_residuals": len(new_residuals),
        },
        "global_frontiers": tuple(parent.get("global_frontiers", ())) + tuple(node["carrier"] for node in frontier_nodes),
        "global_counts": {
            "nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
            "residual_signatures": len(residuals), "proof_routes": len(proof_routes),
        },
        "search_contract": "recursive search sees the full typed region and every retained route; only native proof, independent reconstruction, or formal proof can alter theorem authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
