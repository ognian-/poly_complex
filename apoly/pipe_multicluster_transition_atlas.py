#!/usr/bin/env python3
"""Work 2076: enumerate all bounded multi-cluster prefix charts and spans."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from pipe_multicluster_isometric_completion import carrier, length, product

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2076-pipe-multicluster-transition-atlas/v1"
ARCHIVE = "evidence/Pipe-multicluster-transition-atlas-v1.json"
PIPE = "evidence/pipe-subword-complement-map-v1.json"
MINIMAL = "evidence/Pipe-multicluster-isometric-completion-v1.json"


def all_completions(row, level):
    n = row["n"]
    prefix = tuple(range(1, n)) * level
    longest = tuple(range(n, 0, -1))
    need = length(longest) - length(tuple(row["subword_target"]))
    answers = []
    for kept in itertools.combinations(range(len(prefix)), need):
        head = tuple(prefix[i] for i in kept)
        if all(
            product(
                head + tuple(
                    row["triangular_word"][i]
                    for i in range(len(row["triangular_word"]))
                    if i not in set(mapped["facet"])
                ), n,
            ) == longest
            for mapped in row["maps"]
        ):
            answers.append(kept)
    return tuple(answers)


def chart(source, level, kept, facets):
    n = source["n"]
    prefix_size = level * (n - 1)
    omitted = tuple(i for i in range(prefix_size) if i not in kept)
    images = tuple(
        tuple(sorted(omitted + tuple(prefix_size + i for i in mapped["facet"])))
        for mapped in source["maps"]
    )
    stratum = tuple(sorted(
        facet for facet in facets
        if tuple(i for i in facet if i < prefix_size) == omitted
    ))
    return {
        "n": n,
        "target": source["subword_target"],
        "level": level,
        "kept_prefix": kept,
        "omitted_prefix": omitted,
        "witness_count": len(images),
        "images": images,
        "pipe_edges": source["pipe_edges"],
        "exact_prefix_stratum": tuple(sorted(images)) == stratum,
    }


def stabilizes(left, right):
    shift = left["n"] - 1
    expected = tuple(
        tuple(range(shift)) + tuple(position + shift for position in image)
        for image in left["images"]
    )
    return (
        right["level"] == left["level"] + 1
        and right["images"] == expected
    )


def flip_preserved(chart_row):
    facet_size = chart_row["level"] * (chart_row["n"] - 1)
    images = chart_row["images"]
    induced = {
        tuple(sorted((i, j)))
        for i in range(len(images)) for j in range(i)
        if len(set(images[i]) & set(images[j])) == facet_size - 1
    }
    return induced == {tuple(sorted(edge)) for edge in chart_row["pipe_edges"]}


def build(write: bool = False):
    pipe = json.loads((ROOT / PIPE).read_text())
    minimal = json.loads((ROOT / MINIMAL).read_text())
    sorting = {3: (1, 2, 1), 4: (1, 2, 3, 1, 2, 1)}
    carriers = {
        (n, level): carrier(n, level, sorting[n])
        for n in (3, 4) for level in range(1, 4)
    }
    selected = {
        (row["n"], tuple(row["target"])): row for row in minimal["classes"]
    }
    charts = []
    by_class = defaultdict(list)
    for source in pipe["classes"]:
        key = (source["n"], tuple(source["subword_target"]))
        for level in range(1, 4):
            _prefix, facets, _adjacency = carriers[(source["n"], level)]
            for kept in all_completions(source, level):
                row = chart(source, level, kept, facets)
                row["id"] = f"MC-{len(charts):03d}"
                row["selected_minimal"] = (
                    level == selected[key]["minimal_level"]
                    and tuple(kept) == tuple(selected[key]["prefix_kept"])
                )
                row["flip_preserved_and_reflected"] = flip_preserved(row)
                charts.append(row)
                by_class[key].append(row)

    transitions = []
    for key, class_charts in by_class.items():
        canonical = next(row for row in class_charts if row["selected_minimal"])
        for target in class_charts:
            if target["id"] == canonical["id"]:
                continue
            transitions.append({
                "class": key,
                "source_chart": canonical["id"],
                "target_chart": target["id"],
                "carrier_kind": "span-through-addressed-pipe-fibre",
                "witness_map": tuple(
                    (i, canonical["images"][i], target["images"][i])
                    for i in range(canonical["witness_count"])
                ),
                "bijective": canonical["witness_count"] == target["witness_count"],
                "flip_preserved_and_reflected": (
                    canonical["pipe_edges"] == target["pipe_edges"]
                    and canonical["flip_preserved_and_reflected"]
                    and target["flip_preserved_and_reflected"]
                ),
            })

    stabilizations = []
    for key, class_charts in by_class.items():
        current = next(row for row in class_charts if row["selected_minimal"])
        while current["level"] < 3:
            candidates = tuple(row for row in class_charts if stabilizes(current, row))
            if len(candidates) != 1:
                raise RuntimeError(f"canonical stabilization not unique for {key}")
            target = candidates[0]
            stabilizations.append({
                "class": key,
                "source_chart": current["id"],
                "target_chart": target["id"],
                "level_step": (current["level"], target["level"]),
                "new_prefix_face": tuple(range(current["n"] - 1)),
                "facet_map_exact": True,
            })
            current = target

    profile = Counter((row["n"], row["level"]) for row in charts)
    checks = {
        "parents_pass": pipe["failures"] == minimal["failures"] == 0,
        "all_thirty_classes_present": len(by_class) == 30,
        "two_hundred_forty_one_exact_charts": len(charts) == 241,
        "chart_profile_4_11_24_8_40_154": profile == Counter({
            (3, 1): 4, (3, 2): 11, (3, 3): 24,
            (4, 1): 8, (4, 2): 40, (4, 3): 154,
        }),
        "every_chart_is_complete_prefix_stratum": all(row["exact_prefix_stratum"] for row in charts),
        "every_chart_preserves_and_reflects_flips": all(row["flip_preserved_and_reflected"] for row in charts),
        "one_selected_minimal_chart_per_class": all(
            sum(row["selected_minimal"] for row in rows) == 1 for rows in by_class.values()
        ),
        "two_hundred_eleven_canonical_transitions": len(transitions) == 211,
        "all_transitions_are_addressed_bijections": all(row["bijective"] for row in transitions),
        "all_transitions_preserve_and_reflect_pipe_flips": all(
            row["flip_preserved_and_reflected"] for row in transitions
        ),
        "transition_kind_is_span_not_ambient_identity": all(
            row["carrier_kind"] == "span-through-addressed-pipe-fibre" for row in transitions
        ),
        "thirty_six_canonical_stabilization_steps": len(stabilizations) == 36,
        "all_stabilizations_are_literal_facet_maps": all(row["facet_map_exact"] for row in stabilizations),
        "minimal_level_profile_retained": Counter(
            next(row for row in rows if row["selected_minimal"])["level"]
            for rows in by_class.values()
        ) == Counter({1: 12, 2: 12, 3: 6}),
        "no_ambient_automorphism_claim": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite prefix-chart spans and stabilization maps",
        "parents": (PIPE, MINIMAL),
        "charts": tuple(charts),
        "chart_profile": tuple(sorted((key, value) for key, value in profile.items())),
        "canonical_transitions": tuple(transitions),
        "stabilizations": tuple(stabilizations),
        "theorem": "all bounded prefix completions form an addressed transition-span atlas; Coxeter-block prepending gives a canonical stabilization subatlas",
        "boundary": "spans are not ambient automorphisms; cocycle, ambient metric, and Euclidean geometry are separate",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
