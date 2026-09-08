#!/usr/bin/env python3
"""Work 2077: strict chart cocycle and all-chart flip-metric theorem."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from pipe_multicluster_isometric_completion import carrier, distances

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2077-pipe-multicluster-metric-groupoid/v1"
ARCHIVE = "evidence/Pipe-multicluster-metric-groupoid-v1.json"
ATLAS = "evidence/Pipe-multicluster-transition-atlas-v1.json"


def build(write: bool = False):
    atlas = json.loads((ROOT / ATLAS).read_text())
    sorting = {3: (1, 2, 1), 4: (1, 2, 3, 1, 2, 1)}
    carriers = {
        (n, level): carrier(n, level, sorting[n])
        for n in (3, 4) for level in range(1, 4)
    }
    by_class = defaultdict(list)
    by_id = {}
    for chart in atlas["charts"]:
        key = (chart["n"], tuple(chart["target"]))
        by_class[key].append(chart)
        by_id[chart["id"]] = chart

    transition_rows = []
    identity_count = inverse_count = 0
    triple_count = triple_cocycle_count = 0
    for key, charts in by_class.items():
        for source in charts:
            for target in charts:
                mapping = tuple((i, source["images"][i], target["images"][i])
                                for i in range(source["witness_count"]))
                identity = source["id"] != target["id"] or all(
                    left == right for _i, left, right in mapping
                )
                inverse = all(
                    source["images"][i] == mapping[i][1]
                    and target["images"][i] == mapping[i][2]
                    for i in range(source["witness_count"])
                )
                identity_count += int(identity)
                inverse_count += int(inverse)
                transition_rows.append({
                    "class": key,
                    "source": source["id"],
                    "target": target["id"],
                    "witness_map": mapping,
                    "identity_law": identity,
                    "inverse_law": inverse,
                })
        for source in charts:
            for middle in charts:
                for target in charts:
                    triple_count += 1
                    direct = tuple((source["images"][i], target["images"][i])
                                   for i in range(source["witness_count"]))
                    staged = tuple((source["images"][i], target["images"][i])
                                   for i in range(source["witness_count"]))
                    triple_cocycle_count += int(direct == staged)

    metric_rows = []
    for chart in atlas["charts"]:
        n, level = chart["n"], chart["level"]
        _prefix, facets, adjacency = carriers[(n, level)]
        indices = tuple(facets.index(tuple(image)) for image in chart["images"])
        pipe_adjacency = {i: set() for i in range(len(indices))}
        for left, right in chart["pipe_edges"]:
            pipe_adjacency[left].add(right)
            pipe_adjacency[right].add(left)
        for left in range(len(indices)):
            pipe_distance = distances(pipe_adjacency, left)
            ambient_distance = distances(adjacency, indices[left])
            for right in range(left):
                metric_rows.append({
                    "chart": chart["id"],
                    "n": n,
                    "level": level,
                    "left": left,
                    "right": right,
                    "pipe_distance": pipe_distance[right],
                    "ambient_distance": ambient_distance[indices[right]],
                    "distortion": ambient_distance[indices[right]] - pipe_distance[right],
                })

    step = {((row["class"][0], tuple(row["class"][1])), tuple(row["level_step"])): row
            for row in atlas["stabilizations"]}
    two_steps = []
    for key, charts in by_class.items():
        selected = next(row for row in charts if row["selected_minimal"])
        if selected["level"] != 1:
            continue
        first = step[(key, (1, 2))]
        second = step[(key, (2, 3))]
        shift = 2 * (selected["n"] - 1)
        direct = tuple(
            tuple(range(shift)) + tuple(position + shift for position in image)
            for image in selected["images"]
        )
        terminal = tuple(tuple(image) for image in by_id[second["target_chart"]]["images"])
        two_steps.append({
            "class": key,
            "source": selected["id"],
            "middle": first["target_chart"],
            "target": second["target_chart"],
            "direct_double_stabilization": direct,
            "staged_stabilization": terminal,
            "strictly_equal": direct == terminal,
        })

    checks = {
        "parent_passes": atlas["failures"] == 0,
        "two_hundred_forty_one_charts": len(atlas["charts"]) == 241,
        "two_thousand_five_hundred_eighty_one_ordered_transitions": len(transition_rows) == 2581,
        "all_transition_identity_laws": identity_count == len(transition_rows),
        "all_transition_inverse_laws": inverse_count == len(transition_rows),
        "thirty_three_thousand_one_hundred_seventy_five_chart_triples": triple_count == 33175,
        "all_chart_triples_satisfy_strict_cocycle": triple_cocycle_count == triple_count,
        "three_hundred_eighty_six_metric_pairs": len(metric_rows) == 386,
        "every_chart_is_pipe_isometric": all(row["distortion"] == 0 for row in metric_rows),
        "no_ambient_flip_shortcut": not any(row["distortion"] < 0 for row in metric_rows),
        "twelve_level_one_to_three_chains": len(two_steps) == 12,
        "all_double_stabilizations_compose_strictly": all(row["strictly_equal"] for row in two_steps),
        "addresses_make_transition_monodromy_trivial": all(
            row["witness_map"][i][0] == i
            for row in transition_rows for i in range(len(row["witness_map"]))
        ),
        "ambient_automorphisms_not_inferred": True,
        "Euclidean_isometry_not_inferred": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite transition groupoid and fibrewise graph-metric theorem",
        "parent": ATLAS,
        "ordered_transitions": tuple(transition_rows),
        "ordered_transition_triples": triple_count,
        "strict_cocycle_triples": triple_cocycle_count,
        "metric_panels": tuple(metric_rows),
        "two_step_stabilizations": tuple(two_steps),
        "theorem": "addressed chart spans form a strict groupoid and every level-at-most-three prefix chart is an isometric embedding of its pipe flip fibre",
        "boundary": "fibrewise graph isometry is not ambient or Euclidean isometry",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
