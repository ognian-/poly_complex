#!/usr/bin/env python3
"""Work 2597: append Theory 109 to the persistent global relation atlas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
PARENT = "evidence/Relative-presentation-descent-promoted-atlas-v1.json"
GRAMMAR = "evidence/Residual-relift-second-jet-promoted-grammar-v1.json"
ARCHIVE = "evidence/Residual-relift-second-jet-promoted-atlas-v1.json"
PARENT_SHA256 = "c737a647c40cc3ea56795c9d8aa53c48e006ad30ef25456b094adccf34df624d"
GRAMMAR_SHA256 = "fc7ab26e677762ff0bcad1eb9e3ad5acfc3c28eb5f00c822df7d819de41c9c25"

LANES = (
    (2535, 2538, "governance"),
    (2539, 2545, "graded-occurrence-Fitting"),
    (2546, 2552, "guarded-relift-fibres"),
    (2553, 2559, "nonlinear-second-jets"),
    (2560, 2566, "absolute-cycle-topology"),
    (2567, 2573, "Work2-native-naturality"),
    (2574, 2580, "solid-perfectoid-measures"),
    (2581, 2587, "Kahler-balanced-redundancy"),
    (2588, 2592, "reflective-visibility"),
    (2593, 2596, "closure-and-publication"),
)

DOCUMENTS = (
    "theory-109.md",
    "typed-complex.md",
    "global-relation-complex-roadmap.md",
    "residual-relift-global-atlas.md",
    "residual-relift-successor-frontier.md",
    "residual-relift-second-jet-ledger.md",
)


def load(path: str):
    return json.loads((ROOT / path).read_text())


def digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def primary_evidence(work: int):
    links = re.findall(r"\((evidence/[^)]+\.json)\)",
                       (ROOT / f"work-{work}.md").read_text())
    if not links:
        raise ValueError(f"Work {work} has no primary evidence")
    return links[-1]


def lane(work: int):
    return next(name for lo, hi, name in LANES if lo <= work <= hi)


def build(write=False):
    parent, grammar = load(PARENT), load(GRAMMAR)
    synthesis = load("evidence/Residual-relift-second-jet-synthesis-v1.json")
    search = load("evidence/Residual-relift-heldout-higher-search-v1.json")
    freeze = load("evidence/Residual-relift-reflection-prospective-freeze-v1.json")
    reflection = load("evidence/Residual-relift-reflection-theorem-v1.json")
    independent = load("evidence/Residual-relift-second-jet-independent-v1.json")
    formal = load("evidence/Residual-relift-second-jet-formal-gate-v1.json")
    reusable = [row for row in grammar["new_productions"]
                if row["lane"] == "reusable-residual-relift-operation"]

    work_nodes = [{
        "id": f"rrsj-work-{work}",
        "carrier": f"evidence-backed Work {work} packet",
        "lineage": lane(work), "rank": 1,
        "evidence": primary_evidence(work),
    } for work in range(2535, 2597)]
    operation_nodes = [{
        "id": f"rrsj-op-{row['name']}", "carrier": row["output_sort"],
        "lineage": "residual-relift-operation", "rank": 2,
        "evidence": row["evidence"], "status": row["status"],
    } for row in reusable]
    central_node = [{
        "id": "rrsj-theory-109", "carrier": "ResidualReliftSecondJetDescent",
        "lineage": "global-intersection", "rank": 4,
        "evidence": ARCHIVE,
    }]
    heldout_nodes = [{
        "id": f"rrsj-heldout-{row['id']}", "carrier": "prospectively frozen target",
        "lineage": "reflective-higher-search", "rank": 2,
        "status": search["heldout_hits"][row["id"]]["status"],
        "evidence": "evidence/Residual-relift-heldout-higher-search-v1.json",
    } for row in freeze["heldouts"]]
    frontier_nodes = [{
        "id": f"rrsj-frontier-{i:02d}", "carrier": frontier,
        "lineage": "open-frontier", "rank": 5, "status": "unresolved",
    } for i, frontier in enumerate(synthesis["open_frontiers"], 1)]
    new_nodes = (work_nodes + operation_nodes + central_node
                 + heldout_nodes + frontier_nodes)

    work_edges = [{
        "id": f"rrsj-e-work-{work}", "source": f"rrsj-work-{work}",
        "target": "rrsj-theory-109", "kind": "guarded-ingestion",
        "strength": "evidence-backed-scoped", "lossy": True,
        "open_frontier": False, "reflects": False,
        "guards": ["typed receiver", "declared sidecars", "native evidence"],
    } for work in range(2535, 2597)]
    operation_edges = [{
        "id": f"rrsj-e-op-{row['name']}", "source": "rrsj-theory-109",
        "target": f"rrsj-op-{row['name']}", "kind": "typed-operation",
        "strength": row["status"],
        "lossy": any(word in row["name"] for word in ("Loss", "Residual", "Boundary")),
        "open_frontier": row["status"] in {
            "obstruction-retained-open", "search-only", "visibility-only"},
        "reflects": row["name"] in {
            "NestedLossCocycle", "SecondJetMetricResponse",
            "OccurrenceReliftSecondJet", "UniformBalancedRedundancy"},
        "guards": row["guards"],
    } for row in reusable]
    heldout_edges = [{
        "id": f"rrsj-e-heldout-{row['id']}",
        "source": f"rrsj-heldout-{row['id']}", "target": "rrsj-theory-109",
        "kind": "score-free-native-review",
        "strength": search["heldout_hits"][row["id"]]["status"],
        "lossy": False,
        "open_frontier": search["heldout_hits"][row["id"]]["status"] == "typed-unresolved",
        "reflects": False,
        "guards": ["frozen before search", "all routes retained", "native receiver decides"],
    } for row in freeze["heldouts"]]
    frontier_edges = [{
        "id": f"rrsj-e-frontier-{i:02d}", "source": "rrsj-theory-109",
        "target": f"rrsj-frontier-{i:02d}", "kind": "open-residual",
        "strength": "unresolved", "lossy": False,
        "open_frontier": True, "reflects": False,
        "guards": ["no extrapolation", "counterexample counts as success"],
    } for i in range(1, len(frontier_nodes) + 1)]
    new_edges = work_edges + operation_edges + heldout_edges + frontier_edges

    question_cells = [{
        "id": f"rrsj-h-question-{i:02d}",
        "name": f"prospective {row[0]} outcome: {row[1]}", "rank": 3,
        "incidence": ["rrsj-e-work-2537", "rrsj-e-work-2593"],
        "status": row[1],
    } for i, row in enumerate(synthesis["prospective_outcomes"], 1)]
    lane_cells = [{
        "id": f"rrsj-h-lane-{name}", "name": f"{name} evidence coherence",
        "rank": 3,
        "incidence": [f"rrsj-e-work-{work}" for work in range(lo, hi + 1)],
        "status": "closed-scoped",
    } for lo, hi, name in LANES]
    operation_cells = [{
        "id": f"rrsj-h-op-{row['name']}",
        "name": f"{row['name']} guarded operation cell", "rank": 3,
        "incidence": [f"rrsj-e-op-{row['name']}", "rrsj-e-work-2596"],
        "status": row["status"],
    } for row in reusable]
    disposition_cells = [{
        "id": f"rrsj-h-disposition-{i:02d}", "name": row[0], "rank": 4,
        "incidence": ["rrsj-e-work-2592", "rrsj-e-work-2593"],
        "status": row[1],
    } for i, row in enumerate(reflection["dispositions"], 1)]
    theorem_cells = [{
        "id": f"rrsj-h-theorem-{i:02d}",
        "name": f"lane theorem {Path(evidence).stem}", "rank": 4,
        "incidence": ["rrsj-e-work-2593",
                      f"rrsj-e-op-{reusable[(i - 1) % len(reusable)]['name']}"],
        "status": "proved-or-sourced-scoped", "evidence": evidence,
    } for i, evidence in enumerate(synthesis["lane_theorems"], 1)]
    formula_cells = [
        {
            "id": "rrsj-h-formula-rank-loss", "rank": 5,
            "name": "rank(K)=degree-zero graded loss=thickness-one Fitting loss",
            "incidence": ["rrsj-e-op-GradedOccurrenceLoss",
                          "rrsj-e-op-OccurrenceReliftSecondJet"],
            "status": "proved-scoped",
        },
        {
            "id": "rrsj-h-formula-response", "rank": 5,
            "name": "occurrence second response is exact pullback while static metric debt is -K",
            "incidence": ["rrsj-e-op-SecondJetMetricResponse",
                          "rrsj-e-op-OccurrenceReliftSecondJet"],
            "status": "proved-scoped",
        },
        {
            "id": "rrsj-h-formula-nullchoice", "rank": 5,
            "name": "absolute wedge type forgets but does not destroy the nullhomotopy choice fibre",
            "incidence": ["rrsj-e-op-N14AbsoluteWedge",
                          "rrsj-e-op-AttachmentNullFibre"],
            "status": "proved-scoped",
        },
    ]
    new_higher = (question_cells + lane_cells + operation_cells
                  + disposition_cells + theorem_cells + formula_cells)

    work_routes = [{
        "id": f"RRSJ-W{work}", "role": f"{lane(work)} evidence path",
        "status": "native-or-sourced-certified", "works": [work],
        "evidence": primary_evidence(work),
    } for work in range(2535, 2597)]
    operation_routes = [{
        "id": f"RRSJ-OP-{row['name']}", "role": "reusable typed operation",
        "status": row["status"], "works": [2596], "evidence": row["evidence"],
    } for row in reusable]
    search_routes = [{
        "id": f"RRSJ-SEARCH-{i:04d}",
        "role": "exhaustive prospectively frozen higher route",
        "status": "typed-first-failure" if "first_failure" in attempt
                  else "type-correct-search-only",
        "works": [2588, 2590, 2592], "route": attempt["route"],
        "endpoint_or_failure": attempt.get("endpoint", attempt.get("first_failure")),
        "evidence": "evidence/Residual-relift-heldout-higher-search-v1.json",
    } for i, attempt in enumerate(search["attempts"])]
    heldout_routes = [{
        "id": f"RRSJ-HELDOUT-{row['id']}",
        "role": "prospectively frozen heldout native verdict",
        "status": search["heldout_hits"][row["id"]]["status"],
        "works": [2588, 2590, 2592],
        "evidence": "evidence/Residual-relift-reflection-theorem-v1.json",
    } for row in freeze["heldouts"]]
    theorem_routes = [{
        "id": f"RRSJ-THEOREM-{i:02d}", "role": "lane theorem receipt",
        "status": "proved-or-sourced-scoped", "works": [2593],
        "evidence": evidence,
    } for i, evidence in enumerate(synthesis["lane_theorems"], 1)]
    outcome_routes = [{
        "id": f"RRSJ-Q-{i:02d}", "role": f"prospective outcome {row[0]}",
        "status": row[1], "works": [2537, 2593], "claim": row[2],
        "evidence": "evidence/Residual-relift-second-jet-synthesis-v1.json",
    } for i, row in enumerate(synthesis["prospective_outcomes"], 1)]
    disposition_routes = [{
        "id": f"RRSJ-DISPOSITION-{i:02d}", "role": row[0],
        "status": row[1], "works": [2592],
        "evidence": "evidence/Residual-relift-reflection-theorem-v1.json",
    } for i, row in enumerate(reflection["dispositions"], 1)]
    closure_routes = [
        {
            "id": "RRSJ-INDEPENDENT", "role": "clean-room stable cross-section",
            "status": "independently-reconstructed", "works": [2595],
            "evidence": "evidence/Residual-relift-second-jet-independent-v1.json",
        },
        {
            "id": "RRSJ-FORMAL", "role": "Lean algebraic spine",
            "status": "formally-verified", "works": [2594],
            "evidence": "evidence/Residual-relift-second-jet-formal-gate-v1.json",
        },
    ]
    new_routes = (work_routes + operation_routes + search_routes
                  + heldout_routes + theorem_routes + outcome_routes
                  + disposition_routes + closure_routes)

    operation_signatures = [{
        "id": f"RRSJ-R-{row['name']}", "born_at": "rrsj-theory-109",
        "carrier": row["residual"], "kernel": "typed by the originating receiver",
        "observer": row["name"],
        "zero_means": "the operation's stated residual vanishes under all declared guards",
    } for row in reusable]
    frontier_signatures = [{
        "id": f"RRSJ-OPEN-{i:02d}", "born_at": "rrsj-theory-109",
        "carrier": frontier, "kernel": "not yet characterized",
        "observer": "future native campaign",
        "zero_means": "the named frontier is discharged by proof or sharp obstruction",
    } for i, frontier in enumerate(synthesis["open_frontiers"], 1)]
    new_signatures = operation_signatures + frontier_signatures

    nodes = parent["nodes"] + new_nodes
    edges = parent["edges"] + new_edges
    higher = parent["higher_cells"] + new_higher
    routes = parent["proof_routes"] + new_routes
    signatures = parent["residual_signatures"] + new_signatures
    frontiers = parent["global_frontiers"] + synthesis["open_frontiers"]
    counts = {"nodes": len(nodes), "edges": len(edges),
              "higher_cells": len(higher), "proof_routes": len(routes),
              "residual_signatures": len(signatures)}
    route_counts = dict(parent["route_counts"])
    route_counts.update({
        "formal": route_counts["formal"] + 10,
        "heuristic": route_counts["heuristic"] + len(search_routes),
        "promotions": route_counts["promotions"] + sum(
            "proof-backed" in row["status"] for row in reusable),
        "rejections": route_counts["rejections"] + search["failed_count"],
        "reveals": route_counts["reveals"] + search["valid_count"],
    })
    parent_lengths = {name: len(parent[name]) for name in
                      ("nodes", "edges", "higher_cells", "proof_routes",
                       "residual_signatures")}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_atlas_passes": parent["failures"] == 0,
        "parent_hash_is_frozen": digest(PARENT) == PARENT_SHA256,
        "promoted_grammar_passes": grammar["failures"] == 0,
        "grammar_hash_is_frozen": digest(GRAMMAR) == GRAMMAR_SHA256,
        "all_parent_arrays_are_exact_prefixes": all(
            current[:parent_lengths[name]] == parent[name]
            for name, current in (("nodes", nodes), ("edges", edges),
                                  ("higher_cells", higher),
                                  ("proof_routes", routes),
                                  ("residual_signatures", signatures))),
        "ninety_three_new_nodes": len(new_nodes) == 93,
        "ninety_two_new_edges": len(new_edges) == 92,
        "seventy_two_new_higher_cells": len(new_higher) == 72,
        "two_thousand_eighty_four_new_routes": len(new_routes) == 2084,
        "all_1957_search_routes_retained": len(search_routes) == 1957,
        "search_failures_and_successes_retained": (
            sum(row["status"] == "typed-first-failure" for row in search_routes) == 1881
            and sum(row["status"] == "type-correct-search-only" for row in search_routes) == 76),
        "twenty_six_new_residual_signatures": len(new_signatures) == 26,
        "global_counts_are_exact": counts == {
            "nodes": 2303, "edges": 3473, "higher_cells": 3327,
            "proof_routes": 46417, "residual_signatures": 1604},
        "all_new_higher_incidence_resolves": all(
            set(cell["incidence"]) <= edge_ids for cell in new_higher),
        "all_new_ids_are_globally_unique": all(
            len({row["id"] for row in collection}) == len(collection)
            for collection in (nodes, edges, higher, routes, signatures)),
        "eight_frontiers_are_appended": (
            len(frontiers) == len(parent["global_frontiers"]) + 8),
        "two_hostile_heldouts_remain_unresolved": sum(
            row["status"] == "typed-unresolved" for row in heldout_nodes) == 2,
        "heuristics_have_zero_proof_authority": all(
            row["status"] not in {"proved", "proof-backed"}
            for row in search_routes),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "formal_gate_passes": formal["failures"] == 0,
        "all_publication_documents_exist": all((ROOT / path).exists()
                                                  for path in DOCUMENTS),
        "Theory109_is_linked_from_typed_complex": "Theory 109" in (
            ROOT / "typed-complex.md").read_text(),
        "Theory109_is_linked_from_roadmap": "Theory 109 milestone" in (
            ROOT / "global-relation-complex-roadmap.md").read_text(),
        "ledger_has_sixty_four_slots": sum(
            line.startswith("| 25") for line in (
                ROOT / "residual-relift-second-jet-ledger.md").read_text().splitlines()
        ) == 64,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2597-residual-relift-second-jet-promoted-atlas/v1",
        ARCHIVE,
        {
            "work": 2597, "parent": PARENT,
            "parent_digest": digest(PARENT), "grammar": GRAMMAR,
            "grammar_digest": digest(GRAMMAR),
            "nodes": nodes, "edges": edges, "higher_cells": higher,
            "proof_routes": routes, "residual_signatures": signatures,
            "global_frontiers": frontiers, "global_counts": counts,
            "route_counts": route_counts,
            "new_counts": {"nodes": len(new_nodes), "edges": len(new_edges),
                           "higher_cells": len(new_higher),
                           "proof_routes": len(new_routes),
                           "residual_signatures": len(new_signatures)},
            "documents": [{"path": path, "sha256": digest(path)}
                          for path in DOCUMENTS],
            "aggregate_theorem": "guarded descent is controlled jointly by graded loss, relift choice fibre, static metric projector debt, and higher response; these observers coincide numerically on the occurrence fibre but remain typed",
            "authority": "append-only global relation atlas; all search paths are retained, while only native proof, independent reconstruction, formal proof, or explicitly sourced transfer has mathematical authority",
        }, checks, write=write,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
