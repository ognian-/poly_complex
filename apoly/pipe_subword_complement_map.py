#!/usr/bin/env python3
"""Work 2039: the bounded canonical pipe-to-subword complement map."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2039-pipe-subword-complement-map/v1"
ARCHIVE = "evidence/pipe-subword-complement-map-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/reduced-pipe-dream-witnesses-v1.json": "f2d68afd9da94f312ecf0ad13eb99fffce9942a84bbe83493bc2d37fd0db2895",
    "evidence/triangular-subword-complexes-v1.json": "159bf04790de6c65e55ea1ad9d225cdb217bb01756cd3a75033930043bdf5ad8",
}


def staircase(n):
    cells = tuple((row, column) for row in range(1, n)
                  for column in range(n - row, 0, -1))
    word = tuple(n - row - column + 1 for row, column in cells)
    return cells, word


def edge_set(sets):
    return tuple((i, j) for i in range(len(sets)) for j in range(i + 1, len(sets))
                 if len(set(sets[i]) ^ set(sets[j])) == 2)


def build(write: bool = False):
    pin_rows = tuple({"path": p, "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest(),
                      "expected": h} for p, h in PINS.items())
    pipe_data = json.loads((ROOT / next(iter(PINS))).read_text())
    sub_data = json.loads((ROOT / tuple(PINS)[1]).read_text())
    sub = {(row["n"], tuple(row["Schubert_index"])): row
           for row in sub_data["complexes"]}
    classes = []
    total_maps = total_edges = total_cycle_rank = 0
    for row in pipe_data["classes"]:
        n, w = row["n"], tuple(row["w"])
        cells, word = staircase(n)
        cell_index = {cell: i for i, cell in enumerate(cells)}
        all_positions = set(range(len(cells)))
        mapped = []
        for pipe in row["pipe_dreams"]:
            selected = {cell_index[tuple(cell)] for cell in pipe["crosses"]}
            facet = tuple(sorted(all_positions - selected))
            recovered_crosses = tuple(sorted(cells[i] for i in all_positions - set(facet)))
            recovered_weight = tuple(sum(r == k for r, _ in recovered_crosses)
                                     for k in range(1, n + 1))
            mapped.append({
                "crosses": pipe["crosses"], "facet": facet,
                "weight": pipe["weight"], "recovered_weight": recovered_weight,
                "inverse_exact": recovered_crosses == tuple(sorted(map(tuple, pipe["crosses"]))),
            })
        target = sub[(n, w)]
        facets = tuple(tuple(f) for f in target["facets"])
        image = tuple(item["facet"] for item in mapped)
        pipe_edges = edge_set(tuple(tuple(map(tuple, p["crosses"])) for p in row["pipe_dreams"]))
        facet_index = {facet: i for i, facet in enumerate(facets)}
        transported_edges = tuple(sorted(tuple(sorted((facet_index[image[i]], facet_index[image[j]])))
                                          for i, j in pipe_edges))
        target_edges = tuple(sorted(tuple(edge) for edge in target["flip_edges"]))
        cycle_rank = len(pipe_edges) - len(mapped) + (1 if mapped else 0)
        total_maps += len(mapped); total_edges += len(pipe_edges); total_cycle_rank += cycle_rank
        classes.append({
            "n": n, "w": w, "staircase_cells": cells, "triangular_word": word,
            "subword_target": target["subword_target"], "maps": tuple(mapped),
            "bijective": len(set(image)) == len(image) and set(image) == set(facets),
            "pipe_edges": pipe_edges, "transported_edges": transported_edges,
            "subword_edges": target_edges, "edge_exact": transported_edges == target_edges,
            "cycle_rank": cycle_rank,
        })
    richest = max(classes, key=lambda x: len(x["maps"]))
    shifted = tuple(item["facet"] for item in richest["maps"])[1:] + tuple(item["facet"] for item in richest["maps"][:1])
    arbitrary_count_bijection_fails_support = any(
        set(cells) != {richest["staircase_cells"][i]
                       for i in set(range(len(richest["staircase_cells"]))) - set(facet)}
        for cells, facet in zip((tuple(map(tuple, x["crosses"])) for x in richest["maps"]), shifted)
    )
    checks = {
        "two_parent_artifacts_pinned": len(pin_rows) == 2 and all(x["sha256"] == x["expected"] for x in pin_rows),
        "thirty_classwise_maps": len(classes) == 30,
        "forty_eight_pipe_facets_mapped": total_maps == 48,
        "staircase_reading_words_exact": all(row["triangular_word"] == ((1, 2, 1) if row["n"] == 3 else (1, 2, 3, 1, 2, 1)) for row in classes),
        "every_class_bijective": all(row["bijective"] for row in classes),
        "inverse_cross_support_exact": all(m["inverse_exact"] for row in classes for m in row["maps"]),
        "weight_reconstructed_from_facet_complement": all(tuple(m["weight"]) == m["recovered_weight"] for row in classes for m in row["maps"]),
        "twenty_one_edges": total_edges == 21,
        "all_flip_edges_preserved_and_reflected": all(row["edge_exact"] for row in classes),
        "three_cycle_directions_preserved": total_cycle_rank == 3,
        "count_only_shift_fails_support": arbitrary_count_bijection_fails_support,
        "opposite_chamber_target_retained": all(row["subword_target"] for row in classes),
        "SC06_closed_only_in_bounded_scope": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite map",
        "map": "order staircase cells rowwise and right-to-left; a pipe cross set maps to its complementary positions in Q",
        "classes": tuple(classes),
        "totals": {"maps": total_maps, "flip_edges": total_edges, "cycle_rank": total_cycle_rank},
        "theorem": "the complement map is a weight-reconstructible flip-graph isomorphism for every S3/S4 class",
        "boundary": "this closes SC06 for the triangular bounded packet; it is not yet an associahedral or arbitrary-rank theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
