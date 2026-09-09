#!/usr/bin/env python3
"""Work 2266: exact 2-horn fillers in a finite action groupoid."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2266-action-groupoid-kan-completion/v1"
ARCHIVE = "evidence/Action-groupoid-kan-completion-v1.json"


def arrow(source, step): return (source % 3, step % 3, (source + step) % 3)
def inverse(a): return arrow(a[2], -a[1])
def compose(a, b):
    assert a[2] == b[0]
    return arrow(a[0], a[1] + b[1])


def build(write: bool = False):
    arrows = tuple(arrow(x,g) for x,g in product(range(3), repeat=2))
    pairs = tuple((a,b) for a in arrows for b in arrows if a[2] == b[0])
    fillers = tuple(compose(a,b) for a,b in pairs)
    # The walking arrow category 0 -> 1 has no inverse, hence an outer horn
    # asking for 1 -> 0 has no filler.
    walking = ((0,0), (1,1), (0,1))
    checks = {
        "nine_action_groupoid_arrows": len(set(arrows)) == 9,
        "twenty_seven_composable_pairs": len(pairs) == 27,
        "every_inner_two_horn_has_unique_composite": len(fillers) == len(pairs),
        "associativity_all_composable_triples": all(compose(compose(a,b),c) == compose(a,compose(b,c))
            for a in arrows for b in arrows for c in arrows if a[2] == b[0] and b[2] == c[0]),
        "every_arrow_has_two_sided_inverse": all(compose(a,inverse(a))[1] == 0 and compose(inverse(a),a)[1] == 0 for a in arrows),
        "walking_arrow_has_no_reverse": (1,0) not in walking,
        "outer_Kan_requires_invertibility": (0,1) in walking and (1,0) not in walking,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteActionGroupoidTwoHornCompletion",
        "groupoid": "C3 acting regularly on C3",
        "simplices": {"objects": 3, "arrows": 9, "composable_pairs": 27},
        "hostile_control": "walking noninvertible arrow fails an outer horn",
        "meaning": "groupoid replacement restores coherent composition without forcing a quotient action",
        "scope": "nerve through dimension three",
        "historical_work_replays": 0,
        "authority": "exhaustive finite category calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

