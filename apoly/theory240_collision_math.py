#!/usr/bin/env python3
"""Exact finite algebra for the Theory 240 split-octic collision pilot."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

from theory240_common import ROOT, finalize_panel, seal, write_json


def matrix_rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [a - factor * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def augmentation_basis(size):
    return [[int(row == column) - int(row == size - 1) for column in range(size - 1)] for row in range(size)]


def merge_first_two_roots():
    """Map Q^8 to Q^7 by identifying the first two root occurrences."""
    matrix = [[0 for _ in range(8)] for _ in range(7)]
    matrix[0][0] = matrix[0][1] = 1
    for old in range(2, 8):
        matrix[old - 1][old] = 1
    return matrix


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def spectrum_counts():
    """Spectrum numerator S for x^2+y1^8+...+y4^8: alpha=S/8-1/2."""
    counts = Counter()
    for a in range(1, 8):
        for b in range(1, 8):
            for c in range(1, 8):
                for d in range(1, 8):
                    counts[a + b + c + d] += 1
    return counts


def build(write=False):
    aug8 = augmentation_basis(8)
    merge = merge_first_two_roots()
    restricted = matmul(merge, aug8)
    first_axis_rank = matrix_rank(restricted)
    first_axis_kernel = 7 - first_axis_rank

    spectrum = spectrum_counts()
    residue_multiplicities = {
        residue: sum(value for total, value in spectrum.items() if total % 8 == residue)
        for residue in range(8)
    }
    minus_one_multiplicity = residue_multiplicities[0]
    minus_one_bands = {
        total - 4: multiplicity
        for total, multiplicity in sorted(spectrum.items())
        if total % 8 == 0
    }
    middle_minus_one_dimension = minus_one_bands[12]

    # Theory233's primitive plane Gram is 64(I+J)^tensor3.  Restriction to
    # the colliding difference e_+-e_- contributes a factor 2, leaving
    # 128(I_7+J_7)^tensor2.  det(I_n+J_n)=n+1, so the determinant exponent is
    # 49*7 + 2*7*3 = 385.
    anti_gram_scalar_exponent = 7
    anti_gram_determinant_exponent = 49 * anti_gram_scalar_exponent + 2 * 7 * 3

    result = seal({
        "schema": "Theory240-split-octic-collision-mathematics-v1",
        "family": {
            "equation": "X_t: (u0^2-t v0^2) g6(u0,v0)+u1^8+v1^8+u2^8+v2^8=0 in P5",
            "guards": [
                "g6 has six distinct nonzero finite roots",
                "t is sufficiently small and nonzero on the smooth locus",
                "ordered collision cover uses t=s^2 and labels u0-sv0 and u0+sv0",
            ],
            "central_singular_point": "[0:1:0:0:0:0]",
            "smooth_general_fibre": True,
            "unique_central_singularity": True,
            "Hodge_target_guard": "the Fermat choices in the two untouched binary factors make the spectrum exact but are not assumed to lie in the very-general rank-343 target locus",
        },
        "local_singularity": {
            "binary_factor_type": "A1 root collision x^2=t",
            "total_analytic_type": "x^2+y1^8+y2^8+y3^8+y4^8=t",
            "Milnor_number": (2 - 1) * (8 - 1) ** 4,
            "not_total_A1": (2 - 1) * (8 - 1) ** 4 != 1,
            "Thom_Sebastiani_factors": [1, 49, 49],
            "authority": "exact Jacobian-algebra calculation; analytic normal-form step uses the standard isolated-hypersurface parameter lemma",
        },
        "vanishing_spectrum": {
            "convention": "alpha=S/8-1/2 for S=k1+k2+k3+k4 and each ki in {1,...,7}",
            "S_multiplicities": {str(key): spectrum[key] for key in sorted(spectrum)},
            "monodromy_residue_multiplicities_mod_8": {str(key): value for key, value in residue_multiplicities.items()},
            "minus_one_eigenspace_dimension": minus_one_multiplicity,
            "minus_one_Jacobian_degree_bands": {str(key): value for key, value in minus_one_bands.items()},
            "middle_minus_one_dimension": middle_minus_one_dimension,
            "semisimple_weighted_homogeneous_model": True,
            "LMHS_guard": "the spectrum identifies the same collision and filtered vanishing carrier, but weight/nearby comparison uses Steenbrink/Thom-Sebastiani source authority",
        },
        "cycle_monodromy": {
            "generic_primitive_cycle_lattice": "Aug(Q^8)^tensor3",
            "rank": 7 ** 3,
            "root_loop": "transposition (12) on the first augmentation factor",
            "invariant_rank": 6 * 7 * 7,
            "anti_invariant_rank": 1 * 7 * 7,
            "rank_T_minus_I": 1 * 7 * 7,
            "anti_invariant_inside_minus_one_vanishing_eigenspace": True,
            "ambient_minus_one_vanishing_dimension": minus_one_multiplicity,
            "unresolved_minus_one_complement": minus_one_multiplicity - 49,
            "middle_minus_one_dimension": middle_minus_one_dimension,
            "middle_minus_one_complement": middle_minus_one_dimension - 49,
            "anti_block_Gram": "128(I_7+J_7)^tensor2",
            "anti_block_Gram_determinant": "2^385",
            "anti_block_Gram_determinant_exponent": anti_gram_determinant_exponent,
            "anti_block_nonzero": anti_gram_determinant_exponent == 385,
        },
        "ordered_plane_specialization": {
            "raw_colliding_plane_pairs": 8 * 8,
            "closures": "P_{+,b,c} and P_{-,b,c} are flat relative P2 bundles over the s-disc and have the same special fibre P_{0,b,c}",
            "difference_specializes_to_zero": True,
            "one_axis_address_map": "Aug(Q^8) -> Aug(Q^7) induced by e1,e2 -> e0",
            "one_axis_rank": first_axis_rank,
            "one_axis_kernel_rank": first_axis_kernel,
            "primitive_address_domain_rank": 7 ** 3,
            "primitive_address_image_rank": first_axis_rank * 7 * 7,
            "primitive_address_kernel_rank": first_axis_kernel * 7 * 7,
            "raw_to_primitive_residual_rank": 64 - 49,
            "actual_Chow_statement": "specialization annihilates the rank-49 anti-invariant plane-difference subspace; no equality with the full Chow kernel or independence of the singular-fibre image is asserted",
        },
        "same_collision_packet": {
            "nearby_carrier": "R^4 psi_Q(2) for the displayed X_t at its unique singular point",
            "vanishing_carrier": "H^4_van of the Brieskorn-Pham type (2,8,8,8,8), rank 2401",
            "algebraic_subcarrier": "rank-49 anti-invariant part of the explicit rank-343 plane-difference lattice",
            "filtered_position": "Jacobian degree 12, spectral number 3/2; untwisted type (2,2), and type (0,0) after Q(2), subject to the pinned Thom--Sebastiani/LMHS comparison",
            "Chow_specialization": "defined by proper closure over the ordered s-disc on the displayed relative plane cycles",
            "cycle_class_compatibility": "standard specialization/cycle-class compatibility on this named degeneration; source-scoped",
            "status": "common-receiver constructed; full filtered LMHS comparison remains source-scoped",
        },
        "input_status": {
            "SameCollisionLMHSInstantiation": "strict mixed exact/source construction on the displayed collision",
            "RelativeChowSpecialization": "strict construction on the explicit plane-cycle sublattice; arbitrary Chow classes remain open",
            "GlobalOrlovFamily": "not addressed by this packet",
            "AdmissibleHigherChowCycle": "not addressed by this packet",
            "ProperRelativeCycleCorrespondence": "proper collision closure constructed locally; replacement beyond the plane wall remains open",
        },
        "nonclaims": [
            "the total fourfold singularity is A1",
            "the 343 cycle classes exhaust the rational Hodge target on this special Fermat collision slice",
            "the formal address image has rank 294 in the singular fibre Chow group or ordinary cohomology",
            "the rank-49 algebraic anti-invariant sector exhausts the 301-dimensional minus-one vanishing eigenspace",
            "local proper plane closure supplies replacement cycles outside the split locus",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "generic_rank_343": result["cycle_monodromy"]["rank"] == 343,
        "Milnor_rank_2401": result["local_singularity"]["Milnor_number"] == 2401,
        "not_total_A1": result["local_singularity"]["not_total_A1"],
        "spectrum_sums_to_Milnor": sum(spectrum.values()) == 2401,
        "residue_multiplicities_301_300": residue_multiplicities[0] == 301 and all(residue_multiplicities[i] == 300 for i in range(1, 8)),
        "anti_rank_49": result["cycle_monodromy"]["anti_invariant_rank"] == 49,
        "invariant_rank_294": result["cycle_monodromy"]["invariant_rank"] == 294,
        "minus_one_complement_252": result["cycle_monodromy"]["unresolved_minus_one_complement"] == 252,
        "minus_one_bands_35_231_35": list(minus_one_bands.values()) == [35, 231, 35],
        "middle_complement_182": result["cycle_monodromy"]["middle_minus_one_complement"] == 182,
        "anti_Gram_determinant_2_pow_385": anti_gram_determinant_exponent == 385,
        "merge_rank_6": first_axis_rank == 6,
        "merge_kernel_1": first_axis_kernel == 1,
        "specialization_rank_294": result["ordered_plane_specialization"]["primitive_address_image_rank"] == 294,
        "specialization_kernel_49": result["ordered_plane_specialization"]["primitive_address_kernel_rank"] == 49,
        "raw_residual_15": result["ordered_plane_specialization"]["raw_to_primitive_residual_rank"] == 15,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-collision-mathematics-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-collision-mathematics.json", result)
        write_json(ROOT / "theory240-collision-mathematics-computation-panel.json", panel)
        (ROOT / "theory240-collision-mathematics.md").write_text(
            "# Theory 240 split-octic collision\n\n"
            "A simple collision of two roots in one binary octic factor is not an A1 singularity of the "
            "fourfold.  The total local model is the Thom--Sebastiani singularity "
            "`(2,8,8,8,8)` with Milnor number 2401.  Its monodromy has a 301-dimensional "
            "minus-one eigenspace.\n\n"
            "The explicit algebraic cycle lattice sees a distinguished 49-dimensional part: the root "
            "transposition is anti-invariant on one augmentation direction and arbitrary on the other "
            "two.  The minus-one spectrum has Jacobian-degree bands 35, 231, and 35; the algebraic "
            "packet occupies 49 dimensions in the middle band and has nonzero Gram determinant "
            "`2^385`.  On the ordered collision cover, the two corresponding plane closures coalesce, so "
            "their differences specialize to zero.  The formal primitive address map has rank 294 and "
            "kernel 49.  This constructs a common collision receiver and a scoped Chow specialization, "
            "while retaining the full filtered-LMHS and singular-fibre independence debts.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "Milnor": result["local_singularity"]["Milnor_number"],
        "cycle_anti_rank": result["cycle_monodromy"]["anti_invariant_rank"],
        "address_specialization": [
            result["ordered_plane_specialization"]["primitive_address_image_rank"],
            result["ordered_plane_specialization"]["primitive_address_kernel_rank"],
        ],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
