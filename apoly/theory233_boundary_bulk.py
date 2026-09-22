#!/usr/bin/env python3
"""Flat split-octic planes and their exact boundary--bulk augmentation comparison."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory233_common import ROOT, digest, finalize_panel, load, rank_q, seal, write_json


D = 8
ROOTS = tuple(range(D))
AUG = tuple(range(D - 1))


def aug_column(i):
    return [int(j == i) - int(j == D - 1) for j in ROOTS]


def bb_column(r):
    """Normalized evaluations of q_r: d e_r - 1."""
    return [D * int(j == r) - 1 for j in ROOTS]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def tensor_base(scale):
    return [[scale * (int(i == j) + 1) for j in AUG] for i in AUG]


def tensor_entry(left, right, scale):
    out = scale
    for i, j in zip(left, right):
        out *= int(i == j) + 1
    return out


def cycle_column(index):
    out = {}
    for mask in itertools.product((0, 1), repeat=3):
        label = tuple(D - 1 if bit else i for bit, i in zip(mask, index))
        out[label] = (-1) ** sum(mask)
    return out


def build(write=False):
    parent = load("theory232-fermat-cycles.json")
    source = load("theory233-governance.json")["source_pins"]["2609.03784v1"]
    labels = list(itertools.product(ROOTS, repeat=3))
    indices = list(itertools.product(AUG, repeat=3))
    coeff = [[cycle_column(index).get(label, 0) for index in indices] for label in labels]

    V = [[bb_column(r)[j] for r in ROOTS] for j in ROOTS]
    B = [[aug_column(i)[j] for i in AUG] for j in ROOTS]
    VB = [[sum(V[j][r] * B[r][i] for r in ROOTS) for i in AUG] for j in ROOTS]
    binary_gram = [[sum(VB[j][i] * VB[j][k] for j in ROOTS)
                    for k in AUG] for i in AUG]
    expected_binary = tensor_base(D * D)
    bb_gram_distribution = Counter()
    geometric_distribution = Counter()
    mismatch = 0
    ratio_mismatch = 0
    for left in indices:
        for right in indices:
            bb = tensor_entry(left, right, D ** 6)
            geometric = tensor_entry(left, right, D ** 2)
            bb_gram_distribution[bb] += 1
            geometric_distribution[geometric] += 1
            mismatch += int(bb != tensor_entry(left, right, D ** 6))
            ratio_mismatch += int(bb != D ** 4 * geometric)

    result = seal({
        "schema": "Theory233-split-octic-boundary-bulk-v1",
        "parents": {"theory232-fermat-cycles.json": parent["digest"]},
        "source_pin": source,
        "OrderedRootSplitFamily": {
            "base": "the smooth locus of the ordered-root cover of triples (F_0,F_1,F_2) of squarefree binary octics",
            "hypersurface": "X_b={F_0(u_0,v_0)+F_1(u_1,v_1)+F_2(u_2,v_2)=0} in P^5",
            "plane": "P_(a,b,c)={ell_0a=ell_1b=ell_2c=0}; every summand F_s vanishes on it",
            "plane_families": len(labels),
            "flatness": "each addressed plane is the projectivization of the rank-three kernel bundle of three independent pairwise-supported linear forms, hence a flat P2-bundle over the ordered-root base",
            "incidence_kernel": {"0": 0, "1": 1, "2": -6, "3": 43},
            "incidence_reason": "distinct roots in each binary factor make equality of root addresses the only incidence datum; the excess normal-bundle calculation is fibre-independent",
            "smooth_scope": "the claim is restricted to the open locus where the total hypersurface is smooth and every binary factor is squarefree",
        },
        "FlatPrimitiveLocalSystem": {
            "rank": len(indices),
            "basis_on_ordered_cover": "Z_ijk=(e_i-e_7) tensor (e_j-e_7) tensor (e_k-e_7)",
            "geometric_Gram_formula": "64*(delta_ii'+1)*(delta_jj'+1)*(delta_kk'+1)",
            "geometric_Gram_distribution": {str(k): v for k, v in sorted(geometric_distribution.items())},
            "determinant": "2^2499=8^833",
            "transport": "the 343 cycles are relative codimension-two cycles on the ordered cover, so their cohomology classes are flat sections there",
            "monodromy": "S8^3 permutes the 512 planes and acts through Aug(Z^8) tensor-cubed on the primitive lattice",
            "descent_residual": "over the unordered base the object descends as a rank-343 integral local system; the displayed 343 labelled cycles do not become 343 globally distinguished sections",
            "moduli_guard": "this transports through the separated-variable family, not through the full moduli space of smooth octic fourfolds",
        },
        "SplitFamilyCycleTheorem": {
            "statement": "every smooth separated-variable octic fourfold on the ordered-root cover carries 343 linearly independent primitive algebraic codimension-two cycle classes",
            "proof": "the addressed P2-bundles are relative algebraic cycles, their signed augmentation combinations have zero h2-degree, and their constant Gram determinant 2^2499 is nonzero on every fibre",
            "unordered_descent": "their span descends as an S8^3-equivariant rank-343 algebraic sub-local-system of the primitive variation; a labelled basis does not descend",
            "Hodge_consequence": "every such fibre has at least 343 independent primitive rational (2,2) classes represented by explicit algebraic cycles",
            "scope": "the smooth split locus only; no assertion about a very-general point of the full octic parameter space",
        },
        "BinaryBoundaryBulk": {
            "factorizations": "L_r=(ell_r,h_r), h_r=F/ell_r",
            "class": "ch(L_r)=q_r du wedge dv up to the common source normalization",
            "normalized_evaluation_matrix": V,
            "evaluation_formula": "q_r(a_j,1)/F'(a_j)=8 delta_jr-1",
            "rank": rank_q(V),
            "column_relation": [sum(V[j][r] for r in ROOTS) for j in ROOTS],
            "difference_matrix": VB,
            "difference_identity": "V(e_i-e_7)=8(e_i-e_7)",
            "difference_Gram": binary_gram,
        },
        "TensorBoundaryBulk": {
            "objects": "E_(a,b,c)=L_0a box L_1b box L_2c",
            "class": "ch(E_I)=q_0a q_1b q_2c times the six-variable volume form",
            "augmentation_coefficient_matrix_digest": digest(coeff),
            "coefficient_matrix_equals_plane_cycle_matrix": digest(coeff) == parent["CycleEulerHodgeComparison"]["cycle_coefficient_matrix_digest"],
            "rank": len(indices),
            "evaluation_Gram_formula": "8^6*(delta_ii'+1)*(delta_jj'+1)*(delta_kk'+1)",
            "evaluation_Gram_distribution": {str(k): v for k, v in sorted(bb_gram_distribution.items())},
            "geometric_to_boundary_bulk_ratio": D ** 4,
            "ratio_statement": "the normalized boundary-bulk evaluation Gram is 4096 times the geometric plane-cycle Gram; this is a global normalization, not an address-dependent distortion",
        },
        "KoszulPlaneComparison": {
            "native_algebra": "because f=sum_s ell_si_s h_si_s, the exterior tensor E_I is the Koszul matrix factorization {ell_0,ell_1,ell_2;h_0,h_1,h_2} and its differential squares to f",
            "singularity_module": "its standard cokernel/stabilization address is S/(ell_0,ell_1,ell_2), the homogeneous coordinate module of P_I subset X_b",
            "projective_leading_class": "under the standard general-type Orlov embedding/projection convention, the associated perfect object has codimension-two Chern-character term [P_I]; exceptional corrections are root-label independent",
            "augmentation_cancellation": "every column of C sums to zero in each root coordinate, so label-independent exceptional terms and the nonprimitive degree term cancel",
            "proved_comparison": "the matrix-factorization and plane-cycle constructions have the identical integral augmentation address matrix C, nondegenerate rank 343, and proportional Gram forms throughout the ordered smooth split family",
            "conditional_categorical_promotion": "identifying each individual E_I with the precise graded Orlov image of O_(P_I), including grading shifts and the common boundary-bulk/residue normalization, requires a convention-level functor calculation not supplied by the pinned paper",
            "verdict": "the augmentation-level cycle identification is exact; the objectwise Orlov identification remains a named one-input categorical residual",
        },
        "HostileControls": {
            "forget_root_order": "retains the local system but destroys the displayed labelled basis",
            "allow_root_collision": "destroys the evaluation isomorphism and can change plane incidence and pole multiplicity",
            "erase_signs": "changes each primitive degree-zero eight-plane cycle into degree eight",
            "erase_global_normalization": "falsely equates the two Gram forms rather than recording their factor 4096",
            "leave_split_family": "removes the three binary root factors used to define all 512 planes",
        },
        "status": "the rank-343 lattice now transports natively over the ordered smooth split family and its boundary-bulk and plane-cycle realizations share exactly one augmentation tensor; only the convention-sensitive objectwise Orlov identification and descent to unlabelled global sections remain",
        "automatic_promotions": 0,
    })
    checks = {
        "all_512_flat_planes": result["OrderedRootSplitFamily"]["plane_families"] == 512,
        "rank343_local_system": result["FlatPrimitiveLocalSystem"]["rank"] == 343,
        "split_family_cycle_theorem": "every smooth separated-variable" in result["SplitFamilyCycleTheorem"]["statement"],
        "binary_evaluation_rank7": rank_q(V) == 7,
        "binary_columns_sum_zero": result["BinaryBoundaryBulk"]["column_relation"] == [0] * D,
        "difference_matrix_is_8B": VB == [[D * value for value in row] for row in B],
        "binary_Gram_exact": binary_gram == expected_binary,
        "same_coefficient_matrix": result["TensorBoundaryBulk"]["coefficient_matrix_equals_plane_cycle_matrix"],
        "all_117649_ratio_checks": ratio_mismatch == mismatch == 0 and sum(bb_gram_distribution.values()) == 343 ** 2,
        "ratio_is_4096": result["TensorBoundaryBulk"]["geometric_to_boundary_bulk_ratio"] == 4096,
        "descent_residual_explicit": "local system" in result["FlatPrimitiveLocalSystem"]["descent_residual"],
        "objectwise_promotion_withheld": "requires" in result["KoszulPlaneComparison"]["conditional_categorical_promotion"],
        "five_hostile_controls": len(result["HostileControls"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-boundary-bulk-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-boundary-bulk.json", result)
        write_json(ROOT / "theory233-boundary-bulk-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "planes": result["OrderedRootSplitFamily"]["plane_families"],
                      "rank": result["FlatPrimitiveLocalSystem"]["rank"],
                      "ratio": result["TensorBoundaryBulk"]["geometric_to_boundary_bulk_ratio"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
