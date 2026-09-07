"""Work 1806: equal-slope HN blocks and framed leading residues."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1806-Rees-HN-collision-block/v1"
ARCHIVE_PATH = "evidence/Rees-HN-collision-block-v1.json"

I = ((1, 0), (0, 1))
D = ((1, 0), (0, -1))
O = ((0, 1), (1, 0))
U = ((Fraction(1, 1), Fraction(1, 1)),
     (Fraction(1, 1), Fraction(-1, 1)))
U_INV = ((Fraction(1, 2), Fraction(1, 2)),
         (Fraction(1, 2), Fraction(-1, 2)))


def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def add(A, B):
    return tuple(tuple(A[i][j] + B[i][j] for j in range(2)) for i in range(2))


def scale(c, A):
    return tuple(tuple(c * A[i][j] for j in range(2)) for i in range(2))


def projector(A): return scale(Fraction(1, 2), add(I, A))


def model(order, residue):
    A = D if residue == "diagonal" else O
    return {
        "order": order, "HN_slopes": (order, order),
        "HN_equal_slope_block_dimension": 2,
        "Rees_leading_residue": A,
        "positive_projector_in_fixed_frame": projector(A),
        "determinant_order": 2 * order,
        "trace_leading_residue": A[0][0] + A[1][1],
    }


def build(write=False):
    diagonal = model(3, "diagonal"); off_diagonal = model(3, "off-diagonal")
    checks = {
        "both_residues_square_to_identity": mul(D, D) == I and mul(O, O) == I,
        "residues_are_conjugate": mul(mul(U_INV, D), U) == O,
        "same_HN_polygon": diagonal["HN_slopes"] == off_diagonal["HN_slopes"] == (3, 3),
        "same_equal_slope_block": diagonal["HN_equal_slope_block_dimension"] == off_diagonal["HN_equal_slope_block_dimension"] == 2,
        "same_determinant_order": diagonal["determinant_order"] == off_diagonal["determinant_order"] == 6,
        "same_residue_characteristic_data": diagonal["trace_leading_residue"] == off_diagonal["trace_leading_residue"] == 0,
        "different_framed_residues": diagonal["Rees_leading_residue"] != off_diagonal["Rees_leading_residue"],
        "different_framed_projectors": diagonal["positive_projector_in_fixed_frame"] != off_diagonal["positive_projector_in_fixed_frame"],
        "HN_does_not_choose_line": diagonal["HN_slopes"][0] == diagonal["HN_slopes"][1],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "an equal-slope HN polygon canonically retains the two-dimensional collision block but not a line; the Rees leading residue can split that block only after a frame/trivialization is retained",
        "models": (diagonal, off_diagonal),
        "families": "t^3 D and t^3 O",
        "conjugating_change_of_basis": {"U": U, "U_inverse": U_INV,
                                         "identity": "U_inverse D U = O"},
        "intrinsic_packet": ("valuation order", "HN slope multiset", "equal-slope block"),
        "relative_framed_packet": ("Rees leading residue in chosen lattice frame", "residue eigensplitting", "projector response"),
        "object_per_dimension": "the whole equal-slope block is intrinsic at valuation rank; its eigenline is a relative residual at residue/frame rank",
        "boundary": "equal HN polygons or isomorphic residue operators do not identify framed projectors",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
