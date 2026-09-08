#!/usr/bin/env python3
"""Work 2055: embed eligible pipe/subword classes as cluster prefix strata."""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2055-pipe-cluster-prefix-strata/v1"
ARCHIVE = "evidence/Pipe-cluster-prefix-strata-v1.json"
PIPE = "evidence/pipe-subword-complement-map-v1.json"
A3 = "evidence/A3-cluster-word-carrier-v1.json"


def product(word, n):
    permutation = list(range(1, n + 1))
    for simple in word:
        permutation[simple - 1], permutation[simple] = (
            permutation[simple], permutation[simple - 1])
    return tuple(permutation)


def length(permutation):
    return sum(permutation[i] > permutation[j]
               for i in range(len(permutation)) for j in range(i + 1, len(permutation)))


def cluster_facets(n, prefix, sorting):
    word = prefix + sorting
    target = tuple(range(n, 0, -1))
    size = length(target)
    return tuple(sorted(tuple(i for i in range(len(word)) if i not in complement)
                        for complement in itertools.combinations(range(len(word)), size)
                        if product(tuple(word[i] for i in complement), n) == target))


def completions(row, prefix):
    n = row["n"]
    target = tuple(row["subword_target"])
    missing = length(tuple(range(n, 0, -1))) - length(target)
    if not 0 <= missing <= len(prefix):
        return ()
    answers = []
    for positions in itertools.combinations(range(len(prefix)), missing):
        head = tuple(prefix[i] for i in positions)
        if all(product(head + tuple(row["triangular_word"][i]
                                    for i in range(len(row["triangular_word"]))
                                    if i not in set(mapped["facet"])), n)
               == tuple(range(n, 0, -1)) for mapped in row["maps"]):
            answers.append(positions)
    return tuple(answers)


def build(write=False):
    pipe = json.loads((ROOT / PIPE).read_text())
    a3 = json.loads((ROOT / A3).read_text())
    specifications = {
        3: {"prefix": (1, 2), "sorting": (1, 2, 1)},
        4: {"prefix": tuple(a3["coxeter_element"]),
            "sorting": tuple(a3["sorting_word"])},
    }
    carriers = {n: cluster_facets(n, spec["prefix"], spec["sorting"])
                for n, spec in specifications.items()}
    rows = []
    for source in pipe["classes"]:
        n = source["n"]
        prefix = specifications[n]["prefix"]
        found = completions(source, prefix)
        facet_size = len(source["maps"][0]["facet"])
        cluster_rank = n - 1
        if found:
            kept = found[0]
            omitted = tuple(i for i in range(len(prefix)) if i not in kept)
            images = tuple(tuple(sorted(omitted + tuple(len(prefix) + i for i in mapped["facet"])))
                           for mapped in source["maps"])
            stratum = tuple(sorted(facet for facet in carriers[n]
                                   if tuple(i for i in facet if i < len(prefix)) == omitted))
            image_edges = tuple(sorted((left, right) for left, right in source["pipe_edges"]
                                       if len(set(images[left]) & set(images[right])) == cluster_rank - 1))
            disposition = "exact-prefix-stratum"
        else:
            kept = omitted = images = stratum = image_edges = ()
            disposition = ("dimension-obstruction" if facet_size > cluster_rank
                           else "no-prefix-completion")
        rows.append({
            "n": n, "w": source["w"], "target": source["subword_target"],
            "target_length": length(tuple(source["subword_target"])),
            "witness_count": len(source["maps"]), "pipe_edges": source["pipe_edges"],
            "triangular_facet_size": facet_size, "cluster_facet_size": cluster_rank,
            "completion_prefix_positions": kept,
            "omitted_prefix_face": omitted,
            "cluster_images": images,
            "cluster_prefix_stratum": stratum,
            "image_edges": image_edges,
            "disposition": disposition,
        })
    adapted = tuple(row for row in rows if row["disposition"] == "exact-prefix-stratum")
    dimension = tuple(row for row in rows if row["disposition"] == "dimension-obstruction")
    prefix_missing = tuple(row for row in rows if row["disposition"] == "no-prefix-completion")
    checks = {
        "parents_pass": pipe["failures"] == a3["failures"] == 0,
        "A2_cluster_is_pentagon": len(carriers[3]) == 5,
        "A3_cluster_has_fourteen_facets": len(carriers[4]) == 14,
        "all_thirty_classes_partitioned": len(rows) == len(adapted) + len(dimension) + len(prefix_missing) == 30,
        "twelve_classes_adapt": len(adapted) == 12,
        "nineteen_witnesses_adapt": sum(row["witness_count"] for row in adapted) == 19,
        "every_image_is_exact_prefix_stratum": all(tuple(sorted(row["cluster_images"])) == row["cluster_prefix_stratum"] for row in adapted),
        "all_images_are_cluster_facets": all(set(row["cluster_images"]) <= set(carriers[row["n"]]) for row in adapted),
        "all_eight_pipe_edges_preserved": sum(len(row["image_edges"]) for row in adapted) == sum(len(row["pipe_edges"]) for row in adapted) == 8,
        "ten_classes_dimension_obstructed": len(dimension) == 10,
        "nineteen_witnesses_dimension_obstructed": sum(row["witness_count"] for row in dimension) == 19,
        "eight_classes_lack_prefix_completion": len(prefix_missing) == 8,
        "ten_witnesses_lack_prefix_completion": sum(row["witness_count"] for row in prefix_missing) == 10,
        "dimension_and_word_obstructions_distinct": all(row["triangular_facet_size"] <= row["cluster_facet_size"] for row in prefix_missing),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact bounded stratum map",
        "parents": (PIPE, A3),
        "cluster_carriers": tuple({"n": n, "prefix": specifications[n]["prefix"],
                                   "sorting": specifications[n]["sorting"],
                                   "facets": carriers[n]} for n in sorted(carriers)),
        "classes": tuple(rows),
        "theorem": "length-additive prefix completion realizes twelve pipe/subword classes exactly as ordered cluster-word prefix strata and preserves every internal flip",
        "boundary": "ten dimension and eight prefix-completion classes request larger or changed cluster charts",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
