"""Exact native-domain masks. These are not length caps or search pruning."""
from __future__ import annotations

from dataclasses import asdict, dataclass

import theory264_ac_receiver as ac


@dataclass
class MaskCost:
    validation_letter_visits: int = 0
    support_letter_visits: int = 0
    move_predicates: int = 0

    @property
    def charge(self):
        return sum(asdict(self).values())


def legal_mask(state, spec=ac.STABLE):
    """Exactly apply's domain on a validated state, in the frozen table order.

    Count per-generator occurrences once, so deletion does not rescan all
    other rows. A positive singleton g is deletable iff total_count[g]==1.
    Negative singletons, no-ops, empty words, and rank zero are not conflated.
    """
    ac.validate_state(state, spec)
    n = len(state)
    counts = [0] * (n + 1)
    total = sum(map(len, state))
    for word in state:
        for a in word:
            counts[abs(a)] += 1
    result = []
    table = ac.move_table(spec)
    for move in table:
        if move.kind == "stabilize":
            valid = n < 8
        elif move.i >= n:
            valid = False
        elif move.kind == "destabilize":
            w = state[move.i]
            valid = len(w) == 1 and w[0] > 0 and counts[w[0]] == 1
        elif move.kind == "multiply":
            valid = move.j < n
        elif move.kind == "conjugate":
            valid = abs(move.letter) <= n
        else:
            valid = True
        result.append(valid)
    # validate_state traverses each word once in free_reduce and once in its
    # alphabet check. Both passes are counted; support counting is a third.
    return tuple(result), MaskCost(2 * total, total, len(table))


def native_frame(move_id, spec=ac.ORDINARY):
    """Read/write row support for rank-preserving moves only."""
    move = ac.decode(move_id, spec)
    if move.kind not in ("invert", "multiply", "conjugate"):
        raise ac.GuardError("rank-changing moves have no fixed-row frame")
    reads = {move.i}
    if move.kind == "multiply":
        reads.add(move.j)
    return frozenset(reads), frozenset((move.i,))


def independent(move_a, move_b, spec=ac.ORDINARY):
    ra, wa = native_frame(move_a, spec)
    rb, wb = native_frame(move_b, spec)
    return not (wa & rb or wb & ra)
