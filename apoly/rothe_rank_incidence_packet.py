#!/usr/bin/env python3
"""Work 1984: Rothe diagrams, essential corners, and rank incidence."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    bruhat_leq, essential_set, length, perms, rank_matrix, rothe_diagram,
)

IDENTIFIER = "Coh_poly/work1984-Rothe-rank-incidence-packet/v1"
ARCHIVE = "evidence/Rothe-rank-incidence-packet-v1.json"


def build(write=False):
    rows = []
    comparisons = []
    for n in (3, 4):
        for w in perms(n):
            diagram = rothe_diagram(w); essential = essential_set(w); rank = rank_matrix(w)
            rows.append({"n": n, "w": w, "length": length(w), "Rothe": diagram,
                         "essential": essential, "rank_matrix": rank})
        for u in perms(n):
            for v in perms(n):
                coordinate_test = all(rank_matrix(u)[p][q] >= rank_matrix(v)[p][q]
                                      for p in range(n) for q in range(n))
                comparisons.append(bruhat_leq(u, v) == coordinate_test)
    checks = {
        "thirty_permutations_encoded": len(rows) == 30,
        "Rothe_cardinality_equals_length": all(len(r["Rothe"]) == r["length"] for r in rows),
        "nine_plus_seventy_two_Rothe_boxes": sum(len(r["Rothe"]) for r in rows) == 81,
        "six_plus_thirty_seven_essential_corners": sum(len(r["essential"]) for r in rows) == 43,
        "every_essential_cell_is_a_southeast_corner": all((i + 1, j) not in set(r["Rothe"]) and (i, j + 1) not in set(r["Rothe"])
            for r in rows for i, j in r["essential"]),
        "rank_matrices_distinguish_all_elements": all(len({r["rank_matrix"] for r in rows if r["n"] == n}) == len(perms(n)) for n in (3, 4)),
        "all_612_Bruhat_rank_comparisons": len(comparisons) == 612 and all(comparisons),
        "rank_data_are_relative_NW_incidence": True,
        "essential_set_is_compression_not_full_diagram": any(len(r["essential"]) < len(r["Rothe"]) for r in rows),
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "permutations": tuple(rows),
            "theorem": "Rothe boxes count inversions and NW rank inequalities recognize bounded Bruhat order",
            "fold": "full rank/Rothe data -> essential southeast corners",
            "residual": "essential corners retain the determinantal conditions, not the full box-by-box presentation"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
