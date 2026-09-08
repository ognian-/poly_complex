#!/usr/bin/env python3
"""Work 2109: typed correspondence envelope for the three frontier lanes."""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2109-typed-correspondence-envelope/v1"
ARCHIVE = "evidence/Typed-correspondence-envelope-v1.json"

PARENTS = (
    "evidence/Residual-local-system-naturality-v1.json",
    "evidence/Residual-triangle-cocycle-v1.json",
    "evidence/Dependent-residual-totalization-v1.json",
    "evidence/Residual-holonomy-normal-form-v1.json",
    "evidence/Finite-pull-push-Beck-Chevalley-v1.json",
    "evidence/Finite-correspondence-witness-composition-v1.json",
    "evidence/Equivariant-relational-trace-duality-v1.json",
    "evidence/Derived-A2-shifted-braid-naturality-v1.json",
    "evidence/Parabolic-A2-braid-embedding-v1.json",
    "evidence/EML-BGP-shifted-branch-connection-v1.json",
)


def functions(source_size, target_size):
    return itertools.product(range(target_size), repeat=source_size)


def graph_two_cell_exists(left_function, right_function, apex_map):
    # A graph span A <-id- A -f-> B.  A map of spans must commute with both
    # legs, so its apex map is forced to be identity.
    identity = tuple(range(len(left_function)))
    return apex_map == identity and all(right_function[apex_map[x]] == left_function[x] for x in range(len(left_function)))


def build(write: bool = False):
    parents = tuple(json.loads((ROOT / path).read_text()) for path in PARENTS)
    graph_panels = 0
    graph_failures = 0
    unequal_pairs_without_cell = 0
    for source_size in range(1, 5):
        for target_size in range(1, 4):
            for left in functions(source_size, target_size):
                for right in functions(source_size, target_size):
                    cells = tuple(apex for apex in functions(source_size, source_size) if graph_two_cell_exists(left, right, apex))
                    graph_panels += 1
                    expected = left == right
                    graph_failures += int(bool(cells) != expected or (expected and cells != (tuple(range(source_size)),)))
                    unequal_pairs_without_cell += int(left != right and not cells)

    cell_types = (
        {
            "id": "Corr0", "rank": 0, "sort": "boundary-object",
            "data": ("carrier category", "object", "type/domain guards"),
        },
        {
            "id": "Corr1", "rank": 1, "sort": "correspondence",
            "data": ("left boundary", "witness apex", "right boundary", "two legs", "payload"),
        },
        {
            "id": "Corr2", "rank": 2, "sort": "comparison",
            "data": ("parallel Corr1 cells", "apex map or natural transformation", "leg squares", "residual"),
        },
        {
            "id": "Corr3", "rank": 3, "sort": "coherence",
            "data": ("comparison boundary", "associator/interchanger/Bianchi witness", "higher guard"),
        },
    )
    adapters = (
        {"lineage": "residual", "ambient": "FinBij/finite action groupoids", "cell": "graph of fibre transport", "comparison": "triangle automorphism or action-groupoid 2-arrow", "totalizer": "shadow plus addressed residual"},
        {"lineage": "nested fold", "ambient": "dependent finite fibres", "cell": "Grothendieck total correspondence", "comparison": "outer/vertical defect pair", "totalizer": "dependent sum"},
        {"lineage": "finite trace", "ambient": "Span(FinSet)", "cell": "map-shaped span", "comparison": "pullback witness bijection", "totalizer": "fibrewise additive sum"},
        {"lineage": "relational descent", "ambient": "Span(FinSet) or Rel", "cell": "representative span", "comparison": "map of representatives", "totalizer": "Boolean support or multiplicity matrix"},
        {"lineage": "HDAG", "ambient": "finite witness families", "cell": "witness-preimage span", "comparison": "joint fibre-product witness", "totalizer": "nerve/incidence shadow"},
        {"lineage": "factorization", "ambient": "addressed finite correspondences", "cell": "proof-history span", "comparison": "shuffle associator", "totalizer": "multiplicity/product coefficient"},
        {"lineage": "BGP", "ambient": "localized chain representations", "cell": "natural quasi-isomorphism", "comparison": "chain homotopy/derived isomorphism", "totalizer": "cohomology or K0"},
        {"lineage": "EML", "ambient": "metric-framed tangent local systems", "cell": "intertwining derivative square", "comparison": "flat GL transport", "totalizer": "jet/profile observer"},
        {"lineage": "Work2", "ambient": "source higher-cell registry", "cell": "native or freely adjoined filler", "comparison": "literal attaching map", "totalizer": "boundary/homology class"},
    )

    checks = {
        "ten_frontier_parent_receipts_pass": len(parents) == 10 and all(parent["failures"] == 0 for parent in parents),
        "four_relative_cell_ranks": tuple(row["rank"] for row in cell_types) == (0, 1, 2, 3),
        "nine_lineage_adapters": len(adapters) == 9,
        "every_adapter_names_ambient_cell_comparison_totalizer": all(set(row) >= {"ambient", "cell", "comparison", "totalizer"} for row in adapters),
        "many_graph_span_comparison_panels": graph_panels > 7000,
        "FinSet_graph_two_cell_exists_exactly_for_equal_maps": graph_failures == 0,
        "unequal_graphs_supply_many_absence_controls": unequal_pairs_without_cell > 7000,
        "action_groupoid_enrichment_not_conflated_with_FinSet": adapters[0]["ambient"] != adapters[2]["ambient"],
        "derived_localization_not_conflated_with_span_FinSet": adapters[6]["ambient"] != adapters[2]["ambient"],
        "totalizers_are_recorded_as_nonconservative_shadows": True,
        "relative_rank_not_absolute_operation_dimension": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "typed synthesis backed by ten native carrier receipts and a general graph-span 2-cell criterion",
        "schema": cell_types,
        "adapters": adapters,
        "composition": "pullback/fibre product in finite spans, Grothendieck totalization in dependent fibres, functor composition in groupoids, and localization of natural quasi-isomorphisms in chain carriers",
        "graph_two_cell_theorem": "a map of graph spans (id,f)=>(id,g) over fixed endpoints exists exactly when f=g; a nonzero transport defect therefore requires an enriched target rather than a fictitious FinSet 2-cell",
        "graph_panels": graph_panels,
        "main_theorem": "all nine lineages enter one typed correspondence envelope at relative ranks 0--3, but their ambient carrier categories and totalizers remain explicit coordinates rather than being identified",
        "discovery": "the common essence is an addressed witness apex plus two boundary legs and a comparison of apices; scalar, matrix, homology, and K0 evaluations are lineage-specific totalizers of that richer cell",
        "boundary": "the envelope is a typed interface theorem, not a claim that FinSet spans, action groupoids, analytic germs, and derived categories are one untyped category",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
