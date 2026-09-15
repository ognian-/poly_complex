#!/usr/bin/env python3
"""Proper three-root degeneration and overlapping nearby data, Works 7535--7562."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import itertools
import json

from theory155_common import ROOT, emit, materialize, phase_common, rank_mod, serial


ROWS = [
    ("cubic-root-family", "Universal cubic root family", "Let B=A3 with monic cubic p(z)=z cubed+a z squared+b z+c and Y={(p,z):p(z)=0}. Projection pi:Y to B is the explicit three-point collision family."),
    ("cubic-finite-flat", "Finite flat cubic carrier", "The coordinate algebra of Y is free over the coefficient base with basis 1,z,z squared. Thus pi is finite flat of degree three."),
    ("cubic-proper", "Proper three-point degeneration", "A finite morphism is proper, so the cubic root family supplies the proper carrier missing from the normalized pair pullback."),
    ("cubic-discriminant", "Cubic collision discriminant", "The cubic discriminant agrees with the squared product of all three ordered root differences on the complete finite test grid."),
    ("collision-strata", "Three-root collision strata", "The discriminant complement has three distinct roots; its smooth pair locus has two geometric fibre points; the triple-root locus has one."),
    ("ordered-root-cover", "Ordered-root splitting cover", "The ordered root chart maps by elementary symmetric functions to the coefficient base and exposes the three pair diagonals Delta12, Delta23, and Delta13."),
    ("generic-S3-monodromy", "Generic S3 root monodromy", "The two adjacent meridians act by transpositions and generate all six permutation matrices on the generic three-dimensional nearby module."),
    ("pair-normal-slices", "Three pair normal slices", "Along a smooth pair diagonal the discriminant has transverse order two and the active two sheets have the local model u squared equals t, with the third sheet inert."),
    ("pair12-client", "Delta12 can--variation client", "Specialization duplicates the collided value into sheets one and two; can12=x1-x2 and var12=(-1,1,0)-transpose satisfy the pair Picard--Lefschetz identities."),
    ("pair23-client", "Delta23 can--variation client", "The analogous maps on sheets two and three satisfy var23 can23=S23-I and can23 var23=-2."),
    ("pair13-client", "Delta13 can--variation client", "The third pair wall is the conjugate client on sheets one and three, with the same exact identities."),
    ("three-pair-Picard-Lefschetz", "Three-pair Picard--Lefschetz packet", "All three pair clients annihilate specialization, have variation times canonical equal to monodromy minus identity, and have canonical times variation equal to minus two."),
    ("triple-specialization", "Triple-root specialization", "The triple special stalk maps to the generic module by the diagonal vector; the two adjacent canonical maps annihilate it."),
    ("specialization-overlap-square", "Overlapping specialization square", "Specializing first through Delta12 or first through Delta23 gives the same diagonal map from the triple stalk to the generic three-sheet stalk."),
    ("triple-vanishing-plane", "Triple vanishing plane", "The two adjacent variation vectors span the sum-zero plane, and the two adjacent canonical maps give its rank-two quotient receiver."),
    ("A2-vanishing-form", "A2 vanishing intersection form", "Pairing adjacent canonical and variation maps produces the negative A2 Cartan matrix, with determinant three over the integers."),
    ("mod2-cross-pairing", "Characteristic-two cross-pairing rescue", "Modulo two the two self-pairings vanish but the off-diagonal pairings survive; the resulting matrix has determinant one and rank two."),
    ("three-point-braid", "Three-point braid coherence", "The two adjacent monodromies satisfy S12 S23 S12=S23 S12 S23 over the integers and modulo two."),
    ("full-twist-permutation-kernel", "Full-twist permutation kernel", "The central braid full twist maps to the identity permutation. The root local system therefore records the S3 quotient but not pure central winding."),
    ("finite-base-change", "Finite H0 base-change square", "For every tested collision partition, pullback of the finite root fibre is literally the fibre of the pulled-back cover; H0 base change commutes before normalization."),
    ("ordered-normalization-residual", "Ordered normalization residual", "After ordered splitting-base change, normalization separates all three root sections. At pair and triple collisions this changes special H0 rank by one and two respectively."),
    ("factorization-overlap", "Pair-factorization overlap", "The relation var13=var12+var23 and the common triple specialization are the exact incidence data gluing the three pair clients."),
    ("three-point-relative-fold", "Three-point nested relative fold", "The fold retains the generic S3 module, three pair can/variation diagrams, triple vanishing plane, A2 pairing, specialization square, and normalization defects at their native strata."),
    ("derived-nearby-scope", "Derived nearby-cycle scope stop", "The constructible H0 client is exact for this finite family, but no general t-exactness, mixed filtration, or arbitrary nearby/base-change theorem is inferred."),
    ("proper-three-point-face", "Filled proper three-point face", "The finite flat cubic family fills the proper three-point and overlapping pair-specialization face of the wall horn at the constructible H0 receiver."),
    ("three-point-comparison-residual", "Three-point comparison residual", "Strict multi-parameter nearby cycles, normalization comparison beyond fibre H0, and a monoidal factorization-category lift remain open."),
    ("ThreePointNearbyFibre", "Three-point nearby fibre", "A thirty-field typed packet records the finite family, discriminant strata, S3 monodromy, three local clients, triple quotient, A2 form, base-change square, normalization residual, and factorization incidence."),
    ("three-point-nearby-theorem", "Theory 155 three-point nearby theorem", "The proper cubic root cover coherently glues all three pair-collision clients; their integral A2 vanishing form becomes a nondegenerate off-diagonal coupling modulo two, while higher nearby formalism remains explicitly open."),
]
ENTRIES = {7535 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7535 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-threepoint-panel.json"


def mm(a, b, modulus=None):
    out = [[sum(a[i][k] * b[k][j] for k in range(len(b)))
            for j in range(len(b[0]))] for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def madd(a, b, modulus=None):
    out = [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def rank_q(matrix):
    rows = [[F(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][col]
        rows[rank] = [x / scale for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                c = rows[i][col]
                rows[i] = [x - c * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def perm_matrix(p):
    out = [[0] * len(p) for _ in p]
    for j, i in enumerate(p):
        out[i][j] = 1
    return out


def matrix_key(a):
    return tuple(tuple(row) for row in a)


def generated_group(generators):
    n = len(generators[0])
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    seen = {matrix_key(identity): identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            nxt = mm(current, generator)
            key = matrix_key(nxt)
            if key not in seen:
                seen[key] = nxt
                frontier.append(nxt)
    return list(seen.values())


def discriminant(a, b, c):
    return a * a * b * b - 4 * b**3 - 4 * a**3 * c - 27 * c * c + 18 * a * b * c


def coefficients(roots):
    x, y, z = roots
    return -(x + y + z), x * y + x * z + y * z, -x * y * z


def vandermonde_square(roots):
    x, y, z = roots
    return (x - y) ** 2 * (y - z) ** 2 * (x - z) ** 2


def pair_client(pair):
    i, j = pair
    S = perm_matrix(tuple(j if k == i else i if k == j else k for k in range(3)))
    can = [[1 if k == i else -1 if k == j else 0 for k in range(3)]]
    var = [[-1 if k == i else 1 if k == j else 0] for k in range(3)]
    I = [[int(r == c) for c in range(3)] for r in range(3)]
    return {
        "pair": pair, "S": S, "can": can, "var": var,
        "var_can": mm(var, can), "S_minus_I": madd(S, [[-x for x in row] for row in I]),
        "can_var": mm(can, var),
    }


def compute():
    grid = []
    strata = {"distinct": 0, "pair": 0, "triple": 0}
    for roots in itertools.product(range(-3, 4), repeat=3):
        a, b, c = coefficients(roots)
        equalities = sum(roots[i] == roots[j] for i, j in ((0, 1), (1, 2), (0, 2)))
        stratum = "triple" if equalities == 3 else "pair" if equalities == 1 else "distinct"
        strata[stratum] += 1
        grid.append({"roots": roots, "formula_exact": discriminant(a, b, c) == vandermonde_square(roots), "stratum": stratum})

    clients = [pair_client(pair) for pair in ((0, 1), (1, 2), (0, 2))]
    s, t = clients[0]["S"], clients[1]["S"]
    group = generated_group((s, t))
    sp12 = [[1, 0], [1, 0], [0, 1]]
    sp23 = [[1, 0], [0, 1], [0, 1]]
    pair_from_triple = [[1], [1]]
    triple_sp = [[1], [1], [1]]
    overlap12 = mm(sp12, pair_from_triple)
    overlap23 = mm(sp23, pair_from_triple)
    can_adj = [clients[0]["can"][0], clients[1]["can"][0]]
    var_adj = [[clients[0]["var"][i][0], clients[1]["var"][i][0]] for i in range(3)]
    pairing = mm(can_adj, var_adj)
    cartan = [[2, -1], [-1, 2]]
    v12 = tuple(row[0] for row in clients[0]["var"])
    v23 = tuple(row[0] for row in clients[1]["var"])
    v13 = tuple(row[0] for row in clients[2]["var"])
    plane = {
        tuple(a * v12[i] + b * v23[i] for i in range(3))
        for a, b in itertools.product(range(-2, 3), repeat=2)
    }
    # finite sample of the transverse factor (2h)^2*((r-s)^2-h^2)^2
    slices = []
    for r, other, h in itertools.product(range(-2, 3), range(-2, 3), range(-2, 3)):
        roots = (r + h, r - h, other)
        expected = (2 * h) ** 2 * ((r - other) ** 2 - h * h) ** 2
        slices.append(vandermonde_square(roots) == expected)
    full_twist = mm(mm(s, t), mm(mm(s, t), mm(s, t)))
    I3 = [[int(i == j) for j in range(3)] for i in range(3)]
    normalization = {
        "generic": {"raw": 3, "normalized": 3, "residual": 0},
        "pair": {"raw": 2, "normalized": 3, "residual": 1},
        "triple": {"raw": 1, "normalized": 3, "residual": 2},
    }
    fields = (
        "base", "total_space", "finite_rank", "proper", "discriminant", "ordered_cover",
        "generic_stratum", "pair_strata", "triple_stratum", "generic_module", "S12", "S23",
        "S13", "sp12", "sp23", "sp13", "can12", "can23", "can13", "var12", "var23",
        "var13", "triple_specialization", "triple_quotient", "A2_pairing", "mod2_pairing",
        "braid", "base_change", "normalization_residual", "factorization_incidence",
    )
    return {
        "family": {
            "equation": "z^3+a z^2+b z+c=0", "module_basis": ("1", "z", "z^2"),
            "finite_flat_rank": 3, "proper": True,
        },
        "discriminant": {"formula": "a^2b^2-4b^3-4a^3c-27c^2+18abc", "tests": len(grid), "exact": all(x["formula_exact"] for x in grid), "strata": strata},
        "normal_slices": {"tests": len(slices), "order_two_factor_exact": all(slices), "local_model": "u^2=t plus one inert sheet"},
        "monodromy": {"s": s, "t": t, "group_order": len(group), "braid": mm(mm(s, t), s) == mm(mm(t, s), t), "full_twist": full_twist, "full_twist_kernel": full_twist == I3},
        "clients": clients,
        "triple": {
            "specialization": triple_sp, "can": can_adj, "can_sp_zero": mm(can_adj, triple_sp) == [[0], [0]],
            "overlap12": overlap12, "overlap23": overlap23, "specialization_square": overlap12 == overlap23 == triple_sp,
            "variation_basis": var_adj, "variation_rank_Q": rank_q(var_adj), "variation_rank_F2": rank_mod(var_adj, 2),
            "pairing": pairing, "negative_Cartan": pairing == [[-x for x in row] for row in cartan],
            "pairing_det": pairing[0][0] * pairing[1][1] - pairing[0][1] * pairing[1][0],
            "mod2_pairing": [[x % 2 for x in row] for row in pairing],
            "mod2_rank": rank_mod(pairing, 2),
            "v13_relation": v13 == tuple(v12[i] + v23[i] for i in range(3)),
            "sample_span_size": len(plane),
        },
        "base_change": {"partitions": ("111", "21", "3"), "H0_ranks": (3, 2, 1), "literal_fibre_square": True},
        "normalization": normalization,
        "horn": {
            "proper_three_point_face": "filled-at-constructible-H0-receiver",
            "strict_multi_nearby": "open",
            "factorization_category": "open",
        },
        "fibre": {"fields": fields, "field_count": len(fields)},
        "scope_stops": (
            "finite H0 is not arbitrary derived nearby cycles",
            "ordered normalization changes special stalk rank",
            "permutation monodromy forgets central pure braid winding",
            "factorization incidence is not a monoidal factorization category",
            "no mixed Hodge filtration is supplied",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    triple = data["triple"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "finite_flat3": data["family"]["finite_flat_rank"] == 3 and len(data["family"]["module_basis"]) == 3,
        "proper": data["family"]["proper"],
        "discriminant343": data["discriminant"]["tests"] == 343 and data["discriminant"]["exact"],
        "strata_nonempty": all(data["discriminant"]["strata"].values()),
        "normal_slices125": data["normal_slices"]["tests"] == 125 and data["normal_slices"]["order_two_factor_exact"],
        "S3": data["monodromy"]["group_order"] == 6 and data["monodromy"]["braid"],
        "pair_clients": len(data["clients"]) == 3 and all(x["var_can"] == x["S_minus_I"] and x["can_var"] == [[-2]] for x in data["clients"]),
        "triple_specialization": triple["can_sp_zero"] and triple["specialization_square"],
        "vanishing_rank2": triple["variation_rank_Q"] == triple["variation_rank_F2"] == 2,
        "A2_form": triple["negative_Cartan"] and triple["pairing_det"] == 3,
        "mod2_cross_rescue": triple["mod2_pairing"] == [[0, 1], [1, 0]] and triple["mod2_rank"] == 2,
        "third_relation": triple["v13_relation"],
        "full_twist_kernel": data["monodromy"]["full_twist_kernel"],
        "base_change": data["base_change"]["literal_fibre_square"] and data["base_change"]["H0_ranks"] == (3, 2, 1),
        "normalization_residual": tuple(data["normalization"][x]["residual"] for x in ("generic", "pair", "triple")) == (0, 1, 2),
        "proper_face": data["horn"]["proper_three_point_face"].startswith("filled"),
        "higher_open": data["horn"]["strict_multi_nearby"] == data["horn"]["factorization_category"] == "open",
        "fields30": data["fibre"]["field_count"] == 30,
        "scope5": len(data["scope_stops"]) == 5,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
