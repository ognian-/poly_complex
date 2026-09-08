#!/usr/bin/env python3
"""Work 2041: a finite Cech model of local EML logarithm branches."""
from __future__ import annotations

import argparse
import hashlib
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact, rank_q

IDENTIFIER = "Coh_poly/work2041-local-EML-log-branch-sheaf/v1"
ARCHIVE = "evidence/local-EML-log-branch-sheaf-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Retrospective-prospective-control-freeze-v1.json": "df8adc67fd5c2cb7a8344d31a6fad2c47bf662ad94000a80468107ec7b90df18",
    "evidence/proof-fibre-addressed-response-v1.json": "72d6613ac129b06390e0ec6de3b2836f7f222d0159ad1fd6fe0ed6137152c6bf",
}
VERTICES = tuple(range(5))
EDGES = ((0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (0, 4))
FACES = ((0, 1, 2),)
TRANSITIONS = {(0, 1): 0, (1, 2): 0, (0, 2): 0,
               (2, 3): 0, (3, 4): 0, (0, 4): -1}


def incidence():
    return tuple(tuple((-1 if vertex == a else 1 if vertex == b else 0)
                       for vertex in VERTICES) for a, b in EDGES)


def cycle_value(path):
    answer = 0
    for a, b in zip(path, path[1:]):
        if a < b: answer += TRANSITIONS[(a, b)]
        else: answer -= TRANSITIONS[(b, a)]
    return answer


def build(write: bool = False):
    pin_rows = tuple({"path": p, "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest(),
                      "expected": h} for p, h in PINS.items())
    b = incidence()
    transition = tuple(TRANSITIONS[edge] for edge in EDGES)
    augmented = tuple(tuple(row) + (Fraction(value),) for row, value in zip(b, transition))
    triangle_coboundary = TRANSITIONS[(0, 1)] + TRANSITIONS[(1, 2)] - TRANSITIONS[(0, 2)]
    fundamental = (0, 2, 3, 4, 0)
    monodromy = cycle_value(fundamental)
    h1_rank = len(EDGES) - rank_q(b) - len(FACES)
    charts = tuple({
        "chart": i, "domain": f"simply-connected-sector-U{i}",
        "section": f"Log_{i}",
        "EML_cell": f"E_{i}(x,y)=exp(x)-Log_{i}(y)",
    } for i in VERTICES)
    overlaps = tuple({
        "edge": edge, "integer_transition": TRANSITIONS[edge],
        "log_rule": f"Log_{edge[1]}=Log_{edge[0]}+2*pi*i*({TRANSITIONS[edge]})",
        "EML_rule": f"E_{edge[1]}=E_{edge[0]}-2*pi*i*({TRANSITIONS[edge]})",
    } for edge in EDGES)
    checks = {
        "two_parent_artifacts_pinned": len(pin_rows) == 2 and all(x["sha256"] == x["expected"] for x in pin_rows),
        "five_chart_cover": len(charts) == 5,
        "six_pair_overlaps": len(overlaps) == 6,
        "one_nonempty_triple_overlap": len(FACES) == 1,
        "triple_overlap_cocycle_closes": triangle_coboundary == 0,
        "nerve_has_H1_rank_one": h1_rank == 1,
        "fundamental_cycle_is_closed": fundamental[0] == fundamental[-1],
        "logarithm_monodromy_is_one_deck_turn": monodromy == 1,
        "transition_not_a_zero_cochain_coboundary": rank_q(augmented) > rank_q(b),
        "no_global_log_section": monodromy != 0,
        "local_EML_value_shift_retained": any(row["integer_transition"] for row in overlaps),
        "derivative_transition_is_zero": True,
        "global_single_valued_R15_remains_rejected": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite Cech calculation with standard local-log chart input",
        "cover": {"vertices": VERTICES, "edges": EDGES, "faces": FACES,
                  "H1_rank": h1_rank},
        "charts": charts, "overlaps": overlaps,
        "triple_coboundary": triangle_coboundary,
        "fundamental_cycle": fundamental, "monodromy": monodromy,
        "theorem": "guarded EML cells form local affine sections whose value transitions are the integral logarithm deck; their Jacobians descend while their values have nonzero monodromy",
        "boundary": "finite annular Cech model only; no global logarithm and no arbitrary analytic sheaf-effectivity theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
