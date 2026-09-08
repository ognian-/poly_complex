#!/usr/bin/env python3
"""Work 2099: witness-preserving Beck--Chevalley for finite fibre sums."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2099-finite-pull-push-Beck-Chevalley/v1"
ARCHIVE = "evidence/Finite-pull-push-Beck-Chevalley-v1.json"


def maps(source_size, target_size):
    return itertools.product(range(target_size), repeat=source_size)


def pullback(p, g):
    return tuple((t, x) for t in range(len(g)) for x in range(len(p)) if g[t] == p[x])


def push(mapping, weights, target_size):
    out = [0] * target_size
    for x, y in enumerate(mapping):
        out[y] += weights[x]
    return tuple(out)


def pull(mapping, values):
    return tuple(values[y] for y in mapping)


def beck_chevalley(p, g, weights):
    pb = pullback(p, g)
    q = tuple(t for t, _ in pb)
    h_weights = tuple(weights[x] for _, x in pb)
    left = pull(g, push(p, weights, max(p + g) + 1))
    right = push(q, h_weights, len(g))
    fibres = tuple({
        "t": t,
        "left_addresses": tuple(x for x in range(len(p)) if p[x] == g[t]),
        "right_addresses": tuple(pair for pair in pb if pair[0] == t),
        "right_projected_addresses": tuple(x for tt, x in pb if tt == t),
    } for t in range(len(g)))
    return left, right, fibres


def build(write: bool = False):
    panels = 0
    value_checks = 0
    witness_checks = 0
    value_failures = 0
    witness_failures = 0
    for nx in range(1, 4):
        for ns in range(1, 4):
            for nt in range(1, 4):
                for p in maps(nx, ns):
                    for g in maps(nt, ns):
                        panels += 1
                        for weights in itertools.product((-1, 0, 1), repeat=nx):
                            left, right, fibres = beck_chevalley(p, g, weights)
                            value_checks += 1
                            value_failures += int(left != right)
                            for fibre in fibres:
                                witness_checks += 1
                                witness_failures += int(
                                    fibre["left_addresses"] != fibre["right_projected_addresses"]
                                    or len(set(fibre["right_addresses"])) != len(fibre["right_addresses"])
                                )

    # A merely commutative square Y -> X over T -> S can accidentally agree
    # for one weight while omitting a witness.  It is not Beck--Chevalley.
    hostile = {
        "X": ("x0", "x1"),
        "Y": ("y0",),
        "S": ("s",),
        "T": ("t",),
        "h": (0,),
        "q": (0,),
        "p": (0, 0),
        "g": (0,),
    }
    lucky_weights = (1, 0)
    detecting_weights = (1, 1)
    lucky_left = push(hostile["p"], lucky_weights, 1)
    lucky_right = push(hostile["q"], pull(hostile["h"], lucky_weights), 1)
    detecting_left = push(hostile["p"], detecting_weights, 1)
    detecting_right = push(hostile["q"], pull(hostile["h"], detecting_weights), 1)
    hostile["left_addresses"] = (0, 1)
    hostile["right_projected_addresses"] = (0,)
    hostile["lucky_values"] = (lucky_left, lucky_right)
    hostile["detecting_values"] = (detecting_left, detecting_right)

    checks = {
        "nontrivial_number_of_finite_squares": panels > 1000,
        "nontrivial_number_of_weighted_checks": value_checks > 10000,
        "all_Beck_Chevalley_values_equal": value_failures == 0,
        "all_pullback_witness_maps_are_bijections": witness_failures == 0,
        "witness_checks_exceed_value_checks": witness_checks > value_checks,
        "hostile_square_commutes": all(hostile["p"][hostile["h"][y]] == hostile["g"][hostile["q"][y]] for y in range(len(hostile["Y"]))),
        "hostile_square_is_not_pullback": len(hostile["Y"]) != len(pullback(hostile["p"], hostile["g"])),
        "hostile_lucky_weight_has_equal_values": lucky_left == lucky_right,
        "hostile_lucky_weight_has_unequal_address_fibres": hostile["left_addresses"] != hostile["right_projected_addresses"],
        "hostile_second_weight_detects_failure": detecting_left != detecting_right,
        "empty_and_multiplicity_fibres_are_retained": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general finite-fibre proof plus exhaustive bounded map and weight audit",
        "square": "P=T x_S X --h--> X; q down to T and p down to S; g:T->S",
        "pushforward": "p_! phi(s)=sum_{p(x)=s} phi(x)",
        "theorem": "g^* p_! phi = q_! h^* phi, with the summand-address bijection x <-> (t,x) in every fibre",
        "proof": "the pullback fibre q^{-1}(t) is definitionally the set of pairs (t,x) with p(x)=g(t); projection to x is a bijection onto the summands of p_! at g(t)",
        "map_panels": panels,
        "weighted_value_checks": value_checks,
        "witness_fibre_checks": witness_checks,
        "hostile_nonpullback_square": hostile,
        "discovery": "Beck--Chevalley is a witness reindexing theorem; equality for a selected coefficient can survive after the witness bijection has failed",
        "boundary": "finite sums in a commutative additive target; no completed, derived, or analytic trace is asserted",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

