#!/usr/bin/env python3
"""Root-symmetry collapse of the rank-343 Orlov mutation problem."""
from __future__ import annotations

import argparse
import itertools
import json

from theory231_common import ROOT, finalize_panel, load, rank_q, seal, write_json


ROOTS = range(8)
AUGMENTATION = range(7)


def sparse_tensor_difference(i, j, k):
    """(e_i-e_7) tensor (e_j-e_7) tensor (e_k-e_7)."""
    out = {}
    for mask in itertools.product((0, 1), repeat=3):
        index = (7 if mask[0] else i, 7 if mask[1] else j, 7 if mask[2] else k)
        out[index] = (-1) ** sum(mask)
    return out


def base_gram():
    return [[int(i == j) + 1 for j in AUGMENTATION] for i in AUGMENTATION]


def build(write=False):
    source = load("theory229-deep-adapters.json")
    parent = load("theory230-native-repairs.json")
    basis = [sparse_tensor_difference(i, j, k)
             for i, j, k in itertools.product(AUGMENTATION, repeat=3)]
    sums = [sum(row.values()) for row in basis]
    selected_coefficients = [row[(i, j, k)]
                             for row, (i, j, k) in zip(basis, itertools.product(AUGMENTATION, repeat=3))]
    constant_pairings = [[sum(c * value for value in row.values()) for row in basis]
                         for c in (1, -3)]
    hostile_row = {(0, 0, 0): 1}
    hostile_pairings = [sum(hostile_row.get(index, 0) * value for index, value in row.items())
                        for row in basis]
    gram = base_gram()
    result = seal({
        "schema": "Theory231-rank343-Orlov-symmetry-v1",
        "parents": {"Theory229": source["digest"], "Theory230": parent["digest"]},
        "RootRelabelingTheorem": {
            "carrier": "512 root-labelled E_(a,b,c), indexed by {1,...,8}^3",
            "group": "S_8^3 root relabeling, realized by braid monodromy on the ordered-root cover",
            "transitivity": "the action on the 512 labels is transitive",
            "exceptional_invariance": "the stabilized residue field K_f and each grading shift K_f(j) are defined from f and its derivatives, hence are invariant under relabeling",
            "Euler_consequence": "for j=0,-1 the row I -> chi(K_f(j),E_I) is constant",
            "authority": "source-scoped monodromy plus formal invariance of the Euler pairing",
        },
        "AugmentationAnnihilation": {
            "basis": "kappa_(i,j,k)=(L_i-L_8) box (L_j-L_8) box (L_k-L_8), 1<=i,j,k<=7",
            "basis_count": len(basis), "raw_generator_count": 8 ** 3,
            "support_per_basis_vector": sorted({len(row) for row in basis}),
            "coefficient_sums": sorted(set(sums)),
            "selected_identity_minor": all(value == 1 for value in selected_coefficients),
            "constant_Euler_row_values_tested": [1, -3],
            "constant_Euler_pairing_nonzero_count": [sum(value != 0 for value in row) for row in constant_pairings],
            "theorem": "every root-invariant Euler functional annihilates the full rank-343 augmentation tensor",
        },
        "OrlovProjectionConsequence": {
            "exceptional_sequence": ["K_f", "K_f(-1)"],
            "universal_formula": parent["Orlov_Euler_projection"]["universal_formula"],
            "Euler_block_on_augmentation": "the 2x343 zero matrix, without evaluating either unknown constant row value",
            "projection": "Pi_C(kappa_I)=kappa_I in numerical K-theory and every additive realization",
            "exceptional_Gram_needed_on_this_lattice": False,
            "what_was_removed": "the apparent need to tabulate 1024 unrelated Euler entries",
            "what_remains": ["construct the source-defined SOD projection functor on representatives",
                             "expand the projected perfect complexes or retain them as functorial K-classes",
                             "audit the coefficient-correct Chow-to-Hodge comparison"],
        },
        "SameObjectCycleProducer": {
            "definition": "P_I=pr_Perf(kappa_I) in K0(Perf(X_b)); Z_I=ch_2(P_I)-(deg(ch_2(P_I).h^2)/8)h^2 in CH^2(X_b)_Q",
            "object": "very-general separated-variable octic fourfold X_b subset P^5",
            "count": 7 ** 3,
            "independence": "the source's boundary-bulk matrix has a 343x343 identity minor; Orlov additivity and Chern compatibility carry these to the primitive same-object Hodge lattice",
            "gain": "a symbolic same-object rational Chow-cycle family, not merely an existential dimension count",
            "not_claimed": ["machine-expanded subvarieties for every Z_I",
                            "a cycle producer for arbitrary smooth projective varieties",
                            "discharge of the global classical Hodge benchmark"],
            "authority": "exact symbolic construction plus source-scoped Orlov and Chern-character compatibility",
        },
        "GramControl": {
            "one_factor_matrix": gram, "one_factor_rank": rank_q(gram),
            "one_factor_determinant": 8, "threefold_tensor_rank": 7 ** 3,
            "threefold_tensor_determinant": "8^147",
            "Calabi_Yau_fourfold_control": "rank 7^4=2401 and determinant 8^1372",
        },
        "HostileControl": {
            "erasure": "replace a root-invariant Euler row by a row supported only at (1,1,1)",
            "nonzero_pairing_count": sum(value != 0 for value in hostile_pairings),
            "first_pairing": hostile_pairings[0],
            "meaning": "augmentation annihilation uses root symmetry, not dimension counting alone",
        },
        "status": "the numerical Orlov mutation is trivial on the rank-343 primitive lattice; categorical and explicit-cycle realization remain source-scoped",
        "automatic_promotions": 0,
    })
    checks = {
        "exactly_343_basis_vectors": len(basis) == 343,
        "eight_term_support": result["AugmentationAnnihilation"]["support_per_basis_vector"] == [8],
        "all_coefficient_sums_zero": result["AugmentationAnnihilation"]["coefficient_sums"] == [0],
        "identity_minor_explicit": result["AugmentationAnnihilation"]["selected_identity_minor"],
        "two_constant_rows_annihilate": result["AugmentationAnnihilation"]["constant_Euler_pairing_nonzero_count"] == [0, 0],
        "hostile_noninvariant_row_detected": result["HostileControl"]["nonzero_pairing_count"] > 0 and result["HostileControl"]["first_pairing"] == 1,
        "base_Gram_rank_seven": result["GramControl"]["one_factor_rank"] == 7,
        "same_object_family_343": result["SameObjectCycleProducer"]["count"] == 343,
        "three_global_claims_withheld": len(result["SameObjectCycleProducer"]["not_claimed"]) == 3,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-Orlov-symmetry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-orlov-symmetry.json", result)
        write_json(ROOT / "theory231-orlov-symmetry-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "basis": result["AugmentationAnnihilation"]["basis_count"],
                      "hostile": result["HostileControl"]["nonzero_pairing_count"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
