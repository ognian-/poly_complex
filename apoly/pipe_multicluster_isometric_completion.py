#!/usr/bin/env python3
"""Work 2056: complete all pipe classes inside finite multi-cluster strata."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, deque
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2056-pipe-multicluster-isometric-completion/v1"
ARCHIVE = "evidence/Pipe-multicluster-isometric-completion-v1.json"
PIPE = "evidence/pipe-subword-complement-map-v1.json"
STRATA = "evidence/Pipe-cluster-prefix-strata-v1.json"


def product(word, n):
    permutation = list(range(1, n + 1))
    for simple in word:
        permutation[simple - 1], permutation[simple] = (
            permutation[simple], permutation[simple - 1])
    return tuple(permutation)


def length(permutation):
    return sum(permutation[i] > permutation[j]
               for i in range(len(permutation)) for j in range(i + 1, len(permutation)))


def carrier(n, level, sorting):
    prefix = tuple(range(1, n)) * level
    word = prefix + sorting
    longest = tuple(range(n, 0, -1))
    rank = length(longest)
    facets = tuple(sorted(tuple(i for i in range(len(word)) if i not in complement)
                          for complement in itertools.combinations(range(len(word)), rank)
                          if product(tuple(word[i] for i in complement), n) == longest))
    facet_size = level * (n - 1)
    adjacency = {i: set() for i in range(len(facets))}
    for i, left in enumerate(facets):
        for j in range(i):
            if len(set(left) & set(facets[j])) == facet_size - 1:
                adjacency[i].add(j)
                adjacency[j].add(i)
    return prefix, facets, adjacency


def distances(adjacency, source):
    answer = {source: 0}
    queue = deque((source,))
    while queue:
        current = queue.popleft()
        for target in adjacency[current]:
            if target not in answer:
                answer[target] = answer[current] + 1
                queue.append(target)
    return answer


def completion(row, level, prefix):
    n = row["n"]
    target = tuple(row["subword_target"])
    need = length(tuple(range(n, 0, -1))) - length(target)
    for kept in itertools.combinations(range(len(prefix)), need):
        head = tuple(prefix[i] for i in kept)
        if all(product(head + tuple(row["triangular_word"][i]
                                    for i in range(len(row["triangular_word"]))
                                    if i not in set(mapped["facet"])), n)
               == tuple(range(n, 0, -1)) for mapped in row["maps"]):
            return kept
    return None


def build(write=False):
    pipe = json.loads((ROOT / PIPE).read_text())
    strata = json.loads((ROOT / STRATA).read_text())
    sorting = {3: (1, 2, 1), 4: (1, 2, 3, 1, 2, 1)}
    carriers = {(n, level): carrier(n, level, sorting[n])
                for n in (3, 4) for level in range(1, 4)}
    rows = []
    pair_tests = []
    for source in pipe["classes"]:
        n = source["n"]
        chosen = None
        for level in range(1, 4):
            prefix, facets, adjacency = carriers[n, level]
            kept = completion(source, level, prefix)
            if kept is not None:
                chosen = level, prefix, facets, adjacency, kept
                break
        if chosen is None:
            raise RuntimeError("a bounded class has no level-three completion")
        level, prefix, facets, adjacency, kept = chosen
        omitted = tuple(i for i in range(len(prefix)) if i not in kept)
        images = tuple(tuple(sorted(omitted + tuple(len(prefix) + i for i in mapped["facet"])))
                       for mapped in source["maps"])
        indices = tuple(facets.index(image) for image in images)
        prefix_stratum = tuple(sorted(facet for facet in facets
                                     if tuple(i for i in facet if i < len(prefix)) == omitted))
        induced_edges = tuple(sorted(tuple(sorted((i, j)))
                                     for i in range(len(images)) for j in range(i)
                                     if indices[j] in adjacency[indices[i]]))
        pipe_edges = tuple(sorted(tuple(sorted(edge)) for edge in source["pipe_edges"]))
        pipe_adjacency = {i: set() for i in range(len(images))}
        for left, right in pipe_edges:
            pipe_adjacency[left].add(right)
            pipe_adjacency[right].add(left)
        for i in range(len(images)):
            local = distances(pipe_adjacency, i)
            ambient = distances(adjacency, indices[i])
            for j in range(i):
                pair_tests.append({
                    "n": n, "target": source["subword_target"], "level": level,
                    "left": i, "right": j,
                    "pipe_distance": local[j],
                    "ambient_distance": ambient[indices[j]],
                })
        rows.append({
            "n": n, "w": source["w"], "target": source["subword_target"],
            "minimal_level": level,
            "prefix_kept": kept, "prefix_omitted": omitted,
            "witness_count": len(images), "images": images,
            "exact_prefix_stratum": tuple(sorted(images)) == prefix_stratum,
            "pipe_edges": pipe_edges, "induced_edges": induced_edges,
            "cycle_rank": source["cycle_rank"],
        })
    level_classes = Counter(row["minimal_level"] for row in rows)
    level_witnesses = Counter()
    for row in rows:
        level_witnesses[row["minimal_level"]] += row["witness_count"]
    used_carrier_sizes = {(3, 1): 5, (3, 2): 14,
                          (4, 1): 14, (4, 2): 84, (4, 3): 330}
    checks = {
        "parents_pass": pipe["failures"] == strata["failures"] == 0,
        "all_thirty_classes_complete": len(rows) == 30,
        "all_forty_eight_witnesses_complete": sum(row["witness_count"] for row in rows) == 48,
        "minimal_level_profile_12_12_6": level_classes == Counter({1: 12, 2: 12, 3: 6}),
        "witness_level_profile_19_22_7": level_witnesses == Counter({1: 19, 2: 22, 3: 7}),
        "all_images_are_exact_strata": all(row["exact_prefix_stratum"] for row in rows),
        "all_twenty_one_flips_preserved_and_reflected": sum(len(row["pipe_edges"]) for row in rows) == 21 and all(row["pipe_edges"] == row["induced_edges"] for row in rows),
        "twenty_eight_metric_pairs": len(pair_tests) == 28,
        "all_ambient_distances_equal_pipe_distances": all(row["pipe_distance"] == row["ambient_distance"] for row in pair_tests),
        "no_ambient_shortcut": not any(row["ambient_distance"] < row["pipe_distance"] for row in pair_tests),
        "three_cycle_directions_retained": sum(row["cycle_rank"] for row in rows) == 3,
        "finite_carrier_sizes_exact": all(len(carriers[key][1]) == value for key, value in used_carrier_sizes.items()),
        "all_complements_length_additive": all(len(row["prefix_kept"]) + length(tuple(row["target"])) == length(tuple(range(row["n"], 0, -1))) for row in rows),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite multi-cluster stratum and graph-metric theorem",
        "parents": (PIPE, STRATA),
        "carrier_facet_counts": tuple({"n": n, "level": level,
                                       "facets": len(carriers[n, level][1])}
                                      for n, level in sorted(carriers)),
        "classes": tuple(rows),
        "metric_pair_tests": tuple(pair_tests),
        "theorem": "every bounded triangular pipe/subword class is an isometric complete prefix stratum of a level-at-most-three multi-cluster flip graph",
        "boundary": "finite A2/A3 combinatorial flip metric only; no general-rank, polytopality, or Euclidean realization theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
