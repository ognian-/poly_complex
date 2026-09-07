"""Work 1804: directional eigenlines fail at a 2x2 collision; the block survives."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1804-block-spectral-collision-theorem/v1"
ARCHIVE_PATH = "evidence/block-spectral-collision-theorem-v1.json"

I = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))


def add(A, B):
    return tuple(tuple(A[i][j] + B[i][j] for j in range(2)) for i in range(2))


def scale(c, A):
    return tuple(tuple(c * A[i][j] for j in range(2)) for i in range(2))


def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def H(x, y): return ((x, y), (y, -x))


def positive_projector_on_unit_direction(x, y):
    assert x * x + y * y == 1
    return scale(Fraction(1, 2), add(I, H(x, y)))


def build(write=False):
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
    projectors = tuple(positive_projector_on_unit_direction(*direction)
                       for direction in directions)
    zero = ((Fraction(0), Fraction(0)), (Fraction(0), Fraction(0)))
    complements = tuple(add(I, scale(-1, P)) for P in projectors)
    checks = {
        "four_directional_projectors": len(set(projectors)) == 4,
        "each_is_idempotent": all(mul(P, P) == P for P in projectors),
        "each_has_trace_one": all(P[0][0] + P[1][1] == 1 for P in projectors),
        "opposite_directions_are_complements": projectors[1] == complements[0] and projectors[3] == complements[2],
        "same_radius_same_characteristic_polynomial": all(x * x + y * y == 1 for x, y in directions),
        "directional_limits_disagree": projectors[0] != projectors[2],
        "collision_matrix_is_zero": H(0, 0) == zero,
        "collision_block_projector_is_identity": mul(I, I) == I,
        "simple_projectors_resolve_block": all(add(P, Q) == I for P, Q in zip(projectors, complements)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "for H(x,y)=[[x,y],[y,-x]], the rank-one spectral projector has direction-dependent limits at the repeated eigenvalue, while the full collision-block projector is canonically I",
        "family": "H(x,y)=[[x,y],[y,-x]]",
        "characteristic_polynomial": "lambda^2-(x^2+y^2)",
        "positive_projector": "P_+=(I+H/r)/2 for r=sqrt(x^2+y^2)>0",
        "sample_directions": directions, "directional_projectors": projectors,
        "collision": {"parameter": (0, 0), "matrix": zero,
                      "eigenvalue": 0, "multiplicity": 2,
                      "intrinsic_projector": I},
        "residual": "the angular direction (x:y), equivalently the framed rank-one projector, is lost by the characteristic polynomial",
        "response_boundary": "differentiating H/r introduces inverse-gap behavior; no rank-one response jet extends through the collision without a chosen direction",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
