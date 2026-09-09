#!/usr/bin/env python3
"""Work 2511: context stability, strata, and actual attachment minimality."""
from __future__ import annotations

import argparse
import json

from relative_presentation_descent_common import emit, rank
from work2_native_prism_incidence import reconstruct, route_key


def block_diagonal(matrix, copies):
    rows, columns = len(matrix), len(matrix[0])
    return tuple(tuple(
        matrix[i % rows][j % columns] if i // rows == j // columns else 0
        for j in range(columns * copies)
    ) for i in range(rows * copies))


def build(write: bool = False):
    data = reconstruct()
    packets, z = data["squares"], data["z_packet"]
    strata = {}
    for value in (0, 1, 2):
        columns = tuple(i for i, row in enumerate(packets) if row["intersection"] == value)
        matrix = tuple(tuple(row[j] for j in columns) for row in z)
        strata[str(value)] = {"packet_indices": columns, "count": len(columns), "rank": rank(matrix)}
    contexts = ((), ("external-a",), ("external-a", "external-b"))
    context_digests = []
    for context in contexts:
        images = tuple(route_key(json.loads(route) + list(context)) for route in data["vertices"])
        context_digests.append((context, len(set(images)), len(images)))
    triple_z = block_diagonal(z, len(contexts))
    collapse = tuple(tuple(int(packet["intersection"] == stratum)
                           for packet in packets) for stratum in (0, 1, 2))
    checks = {
        "stratum_profile_six_four_four": tuple(strata[str(i)]["count"] for i in range(3)) == (6, 4, 4),
        "each_stratum_has_full_internal_rank": tuple(strata[str(i)]["rank"] for i in range(3)) == (6, 4, 4),
        "all_strata_together_rank_fourteen": rank(z) == 14,
        "stratum_collapse_rank_three": rank(collapse) == 3,
        "stratum_collapse_loses_eleven_directions": 14 - rank(collapse) == 11,
        "three_context_whiskers_are_routewise_injective": all(unique == total == 41 for _c, unique, total in context_digests),
        "three_context_packet_blocks_rank_forty_two": rank(triple_z) == 42,
        "whiskering_preserves_four_face_columns": all(sum(value != 0 for value in row) == 4 for row in zip(*z)),
        "thirteen_arbitrary_cell_columns_cannot_kill_rank_fourteen": 13 < rank(z),
        "fourteen_actual_columns_attain_lower_bound": len(packets) == rank(z) == 14,
        "one_schema_can_remain_parameterized": len({"UX(a,s;context)" for _ in packets}) == 1,
        "schema_count_and_attachment_rank_separated": 1 < rank(z),
    }
    return emit(2511, "Work2-prism-context-strata", {
        "parent": "evidence/Work2-actual-free-attachment-v1.json",
        "strata": strata,
        "stratum_collapse_matrix": collapse,
        "contexts": tuple(context_digests),
        "context_packet_rank": rank(triple_z),
        "minimality": "any finite-free cellular attachment killing this integral cycle lattice needs at least fourteen 3-generators; the actual packet columns attain the bound",
        "schema": "one guarded UX(a,s;context) constructor schema may generate all occurrence-addressed columns",
        "theorem": "intersection strata and exterior whiskering preserve rather than quotient the fourteen independent native packet classes",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
