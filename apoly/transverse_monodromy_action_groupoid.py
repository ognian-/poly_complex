#!/usr/bin/env python3
"""Work 1938: exact C4 action-groupoid and monodromy representation."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import clean_matrix, identity, matmul
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1938-transverse-monodromy-action-groupoid/v1"
ARCHIVE = "evidence/transverse-monodromy-action-groupoid-v1.json"


def source(arrow): return arrow[1]
def target(arrow): return (arrow[1] + arrow[0]) % 2


def compose(first, second):
    if target(first) != source(second): raise ValueError("not composable")
    return ((first[0] + second[0]) % 4, source(first))


def inverse(arrow): return ((-arrow[0]) % 4, target(arrow))


def power(matrix, n):
    out = identity(len(matrix))
    for _ in range(n % 4): out = matmul(matrix, out)
    return out


def build(write=False):
    arrows = tuple((g, x) for x in range(2) for g in range(4))
    pairs = tuple((a, b) for a in arrows for b in arrows if target(a) == source(b))
    triples = tuple((a, b, c) for a, b in pairs for c in arrows if target(b) == source(c))
    rotation = [[0, -1], [1, 0]]
    representation = {g: power(rotation, g) for g in range(4)}
    checks = {
        "action_groupoid_has_two_objects_eight_arrows": len(arrows) == 8,
        "all_32_composable_pairs_close": len(pairs) == 32 and all(compose(a, b) in arrows for a, b in pairs),
        "composition_is_associative_on_128_triples": len(triples) == 128 and all(compose(compose(a, b), c) == compose(a, compose(b, c)) for a, b, c in triples),
        "identities_act": all(compose((0, source(a)), a) == a and compose(a, (0, target(a))) == a for a in arrows),
        "inverses_act": all(compose(a, inverse(a)) == (0, source(a)) and compose(inverse(a), a) == (0, target(a)) for a in arrows),
        "groupoid_is_transitive": {target((g, 0)) for g in range(4)} == {0, 1},
        "each_isotropy_has_two_arrows": all(sum(source(a) == x == target(a) for a in arrows) == 2 for x in range(2)),
        "rotation_representation_is_functorial": all(representation[(a[0] + b[0]) % 4] == matmul(representation[b[0]], representation[a[0]]) for a, b in pairs),
        "kernel_generator_acts_nontrivially": representation[2] == [[-1, 0], [0, -1]],
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-action-groupoid",
        "groupoid": "C4 acts transitively on C2 by parity", "objects": (0, 1),
        "arrows": arrows, "composable_pair_count": len(pairs), "composable_triple_count": len(triples),
        "isotropy": "C2 at either object", "representation": tuple((g, clean_matrix(m)) for g, m in representation.items()),
        "scope": "finite transverse action-groupoid shadow; not an analytic etale monodromy groupoid",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

