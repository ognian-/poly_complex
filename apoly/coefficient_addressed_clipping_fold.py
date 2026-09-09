#!/usr/bin/env python3
"""Work 2280: coefficient address restores clipping reconstruction."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import clip_excess

IDENTIFIER = "Coh_poly/work2280-coefficient-addressed-clipping-fold/v1"
ARCHIVE = "evidence/Coefficient-addressed-clipping-fold-v1.json"


def packet(base,shift):
    c,e=clip_excess(Fraction(base)+Fraction(shift)); return (Fraction(shift),c,e)
def reconstruct(row):
    shift,c,e=row; return c+e-shift


def build(write: bool = False):
    states=tuple((Fraction(r,2),Fraction(s,2)) for r in range(7) for s in range(-2,5))
    packets=tuple((state,packet(*state)) for state in states)
    a,b=(Fraction(0),Fraction(2)),(Fraction(1),Fraction(1))
    bare_a=packet(*a)[1:];bare_b=packet(*b)[1:]
    checks = {
        "addressed_reconstruction_all_states": all(reconstruct(p) == state[0] for state,p in packets),
        "effective_weight_reconstructed": all(p[1]+p[2] == state[0]+state[1] for state,p in packets),
        "bare_fold_collision_exists": bare_a == bare_b,
        "collision_bases_differ": a[0] != b[0],
        "coefficient_addresses_separate_collision": packet(*a) != packet(*b),
        "zero_shift_recovers_Theory103_fold": all(packet(r,0)[1:] == clip_excess(r) for r in range(5)),
        "finite_packet_map_is_injective": len({p for _,p in packets}) == len(states),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCoefficientAddressedClipExcessReconstruction",
        "formula": "base=clip+excess-coefficient_shift",
        "states_checked": len(states),
        "address_free_collision": {"state_a": tuple(map(str,a)), "state_b": tuple(map(str,b)), "common_bare_fold": tuple(map(str,bare_a))},
        "required_packet": ("coefficient shift", "clip", "excess", "angular/cancellation fibre when sums occur"),
        "historical_work_replays": 0,
        "authority": "exact rational finite theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

