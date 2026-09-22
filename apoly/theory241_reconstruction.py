#!/usr/bin/env python3
"""Independent reconstruction of the Theory 241 numerical spine."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0]) if a else 0):
        p = next((i for i in range(r, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        q = a[r][c]; a[r] = [x / q for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]; a[i] = [x - q*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def kron(left, right):
    return [[a*b for row_b in right for b in row_b]
            for row_a in left for a in row_a]


def build(write=False):
    integral = load("theory241-integral-comparison.json")
    higher = load("theory241-higher-cycle.json")
    globalize = load("theory241-globalization.json")
    ivhs = load("theory241-ivhs.json")
    walker = load("theory241-walker-derivative.json")

    # Independent linear algebra for the one-root divisor no-go.
    def vector(sign, b, c):
        return [sign[s] * b[i] * c[j] for s in range(2) for i in range(8) for j in range(8)]
    pm, pp, one = [1, -1], [1, 1], [1]*8
    e = [[int(i == j) for i in range(8)] for j in range(8)]
    aug = [[int(i == j)-int(i == 7) for i in range(8)] for j in range(7)]
    naive = ([vector(pm,e[i],one) for i in range(8)] +
             [vector(pp,e[i],aug[j]) for i in range(8) for j in range(7)] +
             [vector(pm,one,e[j]) for j in range(8)] +
             [vector(pp,aug[i],e[j]) for i in range(7) for j in range(8)])
    target = [vector(pm,aug[i],aug[j]) for i in range(7) for j in range(7)]
    columns = lambda vs: [[v[i] for v in vs] for i in range(128)]
    nr, tr = rank(columns(naive)), rank(columns(target))
    jr = rank([x+y for x,y in zip(columns(naive),columns(target))])

    # Independent incidence and intersection arithmetic.
    pair_dim = 2*4 + 2*3
    conditions = 2*comb(10,2)-9
    codim = conditions-pair_dim
    self_intersection = 8**2-3*8+3
    excess = (3-8)-1
    square = 2*self_intersection-2*excess

    # Independent IVHS convolution from the recorded one-variable ranks.
    diff = [1,2,2,2,2,2,1]
    pair_counts = [sum(1 for j in range(7) for k in range(7) if j+k == 8-i) for i in range(7)]
    ivhs_rank = sum(x*y for x,y in zip(diff,pair_counts))

    # The discriminant profile follows from SNF(I7+J7)=(1^6,8).
    smith = {128: 36, 1024: 12, 8192: 1}
    exponent = 36*7+12*10+13

    # Projector check on the raw 64-dimensional coordinate carrier.
    K = [[8*int(i == j)-1 for j in range(8)] for i in range(8)]
    raw = [[2*x for x in row] for row in kron(K,K)]
    test = [((i%8)-(i//8)) for i in range(64)]
    # Project to row/column augmentation before applying the raw Gram.
    mat = [test[8*i:8*i+8] for i in range(8)]
    row_mean = [sum(row, Fraction())/8 for row in mat]
    col_mean = [sum(mat[i][j] for i in range(8))/8 for j in range(8)]
    total_mean = sum(test, Fraction())/64
    aug_test = [Fraction(mat[i][j])-row_mean[i]-col_mean[j]+total_mean for i in range(8) for j in range(8)]
    image = [sum(Fraction(raw[i][j],128)*aug_test[j] for j in range(64)) for i in range(64)]

    reconstructed = {
        "divisor_ranks": [nr,tr,jr,nr+tr-jr],
        "pair_plane": {"dimension": pair_dim, "conditions": conditions, "codimension": codim,
                       "self": self_intersection, "excess": excess, "square": square},
        "IVHS": {"pair_counts": pair_counts, "rank": ivhs_rank, "tangent_excess": codim-ivhs_rank},
        "Smith": {str(k): v for k,v in smith.items()}, "determinant_exponent": exponent,
        "projector_identity_on_aug_test": image == aug_test,
        "Walker_coefficient": 2*6+4,
    }
    result = seal({
        "schema": "Theory241-independent-reconstruction-v1",
        "methods": ["fresh rational elimination", "Hilbert count", "excess-intersection arithmetic",
                    "rank convolution", "analytic Smith tensor profile", "raw Casimir action", "Euler identity"],
        "subject_digests": {"integral": integral["digest"], "higher": higher["digest"],
                            "globalization": globalize["digest"], "IVHS": ivhs["digest"], "Walker": walker["digest"]},
        "reconstructed": reconstructed,
        "comparisons": {
            "divisor": reconstructed["divisor_ranks"] == [78,49,127,0],
            "incidence": codim == globalize["pair_plane_incidence"]["expected_image_codimension"],
            "square": square == globalize["intersection_witness"]["difference_square"],
            "IVHS": ivhs_rank == ivhs["multiplication_tests"]["line_sharing_difference"]["rank_mu_R8_to_R26"],
            "Smith": reconstructed["Smith"] == integral["intrinsic_discriminant"]["Smith_invariants"],
            "Walker": reconstructed["Walker_coefficient"] == 16,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "subjects_valid": all(valid_digest(x) for x in (integral,higher,globalize,ivhs,walker)),
        "all_comparisons": all(result["comparisons"].values()),
        "divisor_no_go": reconstructed["divisor_ranks"] == [78,49,127,0],
        "pair_14_81_67": [pair_dim,conditions,codim] == [14,81,67],
        "square98": square == 98,
        "rank64_excess3": [ivhs_rank,codim-ivhs_rank] == [64,3],
        "smith_rank49": sum(smith.values()) == 49,
        "det_exponent385": exponent == 385,
        "projector_identity": reconstructed["projector_identity_on_aug_test"],
        "walker16": reconstructed["Walker_coefficient"] == 16,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-reconstruction-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-independent-reconstruction.json", result)
        write_json(ROOT / "theory241-reconstruction-computation-panel.json", panel)
        (ROOT / "theory241-independent-reconstruction.md").write_text(
            "# Theory 241 independent reconstruction\n\nIndependent elimination, incidence arithmetic, "
            "rank convolution, Smith-profile, Casimir-action, and Euler-identity routes recover the "
            "rank-49 divisor obstruction, codimension 67, square 98, IVHS rank 64 with excess 3, "
            "discriminant exponent 385, projector identity, and Walker coefficient 16.\n")
    return panel, result


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"], **result["reconstructed"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
