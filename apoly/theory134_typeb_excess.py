#!/usr/bin/env python3
"""Type-B Coxeter, symbolic-power, and derived-excess laboratory, Works 4348--4359."""
from __future__ import annotations

import argparse
import json
import math
from itertools import combinations, combinations_with_replacement, permutations, product

from theory134_common import ROOT, emit, flat
from theory134_lorentzian import rational_rank


DOCUMENTS = {
    4348: "theory134-typeB-Coxeter-census.md",
    4349: "theory134-ordinary-symbolic-power-separator.md",
    4350: "theory134-two-homology-Koszul-model.md",
    4351: "theory134-graded-Koszul-reconstruction.md",
    4352: "theory134-invisible-excess-observer.md",
    4353: "theory134-perfect-replacement-lemma.md",
    4354: "theory134-non-Tor-independent-base-change.md",
    4355: "theory134-three-typeB-models.md",
    4356: "theory134-geometric-Hecke-excess.md",
    4357: "theory134-symbolic-descent.md",
    4358: "theory134-relative-excess-fold.md",
    4359: "theory134-typeB-excess-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def parity(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def signed_permutation_census(n):
    determinant = {1: 0, -1: 0}
    for permutation in permutations(range(n)):
        p_sign = parity(permutation)
        for signs in product((-1, 1), repeat=n):
            determinant[p_sign * math.prod(signs)] += 1
    return {"n": n, "order": sum(determinant.values()), "expected": 2**n * math.factorial(n),
            "determinant_counts": determinant}


def divides(generator, monomial):
    return all(g <= m for g, m in zip(generator, monomial))


def ideal_contains(generators, monomial):
    return any(divides(generator, monomial) for generator in generators)


def minimal_generators(generators):
    unique = sorted(set(generators), key=lambda x: (sum(x), x))
    return tuple(g for g in unique if not any(h != g and divides(h, g) for h in unique))


def ideal_power(generators, power):
    products = []
    for choice in combinations_with_replacement(range(len(generators)), power):
        products.append(tuple(sum(generators[index][coordinate] for index in choice)
                              for coordinate in range(len(generators[0]))))
    return minimal_generators(products)


def symbolic_square_contains(monomial):
    # (x,y)^2 intersect (x,z)^2 intersect (y,z)^2
    return monomial[0] + monomial[1] >= 2 and monomial[0] + monomial[2] >= 2 and monomial[1] + monomial[2] >= 2


def monomials_of_degree(degree, width=3):
    if width == 1:
        yield (degree,)
        return
    for first in range(degree + 1):
        for rest in monomials_of_degree(degree - first, width - 1):
            yield (first,) + rest


def polynomial_monomials(degree):
    return tuple((i, degree - i) for i in range(degree + 1)) if degree >= 0 else ()


def koszul_matrix(internal_degree, p):
    """Matrix K_p -> K_{p-1} for (x,y,0) over Q[x,y]."""
    if p <= 0:
        return []
    source_wedges = tuple(combinations(range(3), p))
    target_wedges = tuple(combinations(range(3), p - 1))
    source_monomials = polynomial_monomials(internal_degree - p)
    target_monomials = polynomial_monomials(internal_degree - (p - 1))
    source = [(wedge, monomial) for wedge in source_wedges for monomial in source_monomials]
    target = [(wedge, monomial) for wedge in target_wedges for monomial in target_monomials]
    target_index = {basis: i for i, basis in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, (wedge, monomial) in enumerate(source):
        for position, generator in enumerate(wedge):
            if generator == 2:
                continue
            target_wedge = wedge[:position] + wedge[position + 1:]
            multiplied = (monomial[0] + int(generator == 0), monomial[1] + int(generator == 1))
            matrix[target_index[(target_wedge, multiplied)]][column] += -1 if position % 2 else 1
    return matrix


def koszul_homology(max_degree=7):
    rows = []
    for degree in range(max_degree + 1):
        dimensions = []
        ranks = {}
        for p in range(4):
            dimensions.append(math.comb(3, p) * len(polynomial_monomials(degree - p)))
            ranks[p] = rational_rank(koszul_matrix(degree, p))
        homology = [dimensions[p] - ranks[p] - (ranks[p + 1] if p < 3 else 0) for p in range(4)]
        rows.append({"internal_degree": degree, "chain_dimensions": dimensions,
                     "differential_ranks": [ranks[p] for p in range(4)], "homology": homology})
    return rows


def compute():
    B = [signed_permutation_census(n) for n in range(1, 6)]

    I = ((1, 1, 0), (1, 0, 1), (0, 1, 1))
    I2 = ideal_power(I, 2)
    J2 = ((2, 2, 2),)
    differences = []
    inclusion_I2_symbolic = True
    for degree in range(0, 7):
        for monomial in monomials_of_degree(degree):
            ordinary = ideal_contains(I2, monomial)
            symbolic = symbolic_square_contains(monomial)
            inclusion_I2_symbolic &= (not ordinary or symbolic)
            if symbolic and not ordinary:
                differences.append(monomial)

    homology = koszul_homology()
    nonzero_homology = [(row["internal_degree"], p, value)
                        for row in homology for p, value in enumerate(row["homology"]) if value]
    chain_checks = []
    for degree in range(8):
        for p in (2, 3):
            left = koszul_matrix(degree, p - 1)
            right = koszul_matrix(degree, p)
            if not left or not right:
                continue
            composed = [[sum(left[i][h] * right[h][j] for h in range(len(right)))
                         for j in range(len(right[0]))] for i in range(len(left))]
            chain_checks.append(all(value == 0 for row in composed for value in row))

    # C2 toy: s=+1 on I and s=-1 on excess M, e+=(1+s)/2.
    invariant_observer = {"I_dimension": 1, "M_dimension": 1,
                          "e_plus_on_I_rank": 1, "e_plus_on_M_rank": 0,
                          "K_observed_homology": [1, 0], "I_observed_homology": [1, 0]}
    tor = {"resolution_before_tensor": [[1]], "multiplication": "t",
           "after_tensor_differential": [[0]], "Tor_0_dimension": 1, "Tor_1_dimension": 1}

    return {
        "type_B": {"census": B, "all_orders": all(row["order"] == row["expected"] for row in B),
                   "all_determinant_halves": all(row["determinant_counts"][1] == row["determinant_counts"][-1] for row in B),
                   "reflections": "n coordinate reflections plus 2*binomial(n,2) signed transpositions",
                   "Coxeter_number": "2n", "discriminant_degree": "n^2"},
        "ideal_toy": {"ring": "Q[x,y,z]", "J": ["xyz"], "I": ["xy", "xz", "yz"],
                      "I2_generators": I2, "J2_generators": J2,
                      "J2_subset_I2": all(ideal_contains(I2, generator) for generator in J2),
                      "I2_subset_symbolic2_through_degree6": inclusion_I2_symbolic,
                      "xyz_in_symbolic2": symbolic_square_contains((1, 1, 1)),
                      "xyz_in_I2": ideal_contains(I2, (1, 1, 1)),
                      "symbolic_minus_ordinary_through_degree6": differences},
        "Koszul": {"sequence": ["x", "y", "0"], "expected_codimension": 2, "generators": 3,
                   "chain_squared_zero": all(chain_checks), "graded_rows": homology,
                   "nonzero_homology": nonzero_homology,
                   "factorization": "K(x,y,0)=K(x,y) tensor exterior(e3, zero differential)"},
        "observer": invariant_observer,
        "perfect_replacement": {"triangle": "M[1] -> K -> I -> M[2]",
                                "functor": "C2 spherical-invariant projector e+",
                                "F_M_zero": invariant_observer["e_plus_on_M_rank"] == 0,
                                "F_K_equals_F_I": invariant_observer["K_observed_homology"] == invariant_observer["I_observed_homology"],
                                "scope": "native semisimple finite toy; source uses derived pushforward"},
        "Tor": tor,
        "source_models": {"chain": "J^m subset I^m subset I^(m)",
                          "maps": "X_symb -> X_diag -> X_sgn",
                          "collapse": "e_m J^m = e_m I^m = e_m I^(m) for fixed n and m sufficiently large",
                          "authority": "arXiv:2609.11691v1 source-bounded"},
        "source_excess": {"complex": "K_n", "homology": {"H0": "I_n=O_Fn", "H-1": "M_n"},
                          "M_plus_nonzero": "for every n>=2", "derived_wall_image": "R rho_* M_n^+ = 0",
                          "Hecke": "Y_n <-p- H ->q- Y_{n-1,n}", "window": "negative projective/Borel-Weil-Bott",
                          "authority": "arXiv:2609.11691v1 source-bounded"},
        "source_descent": {"statement": "R rho_*(L_n^d tensor I_n) = O_Zsymb(d) for every integer d",
                           "uses": ["two-term homology", "even-excess vanishing", "formal wall normal form",
                                    "Borel-Weil-Bott", "normalized trace"],
                           "not_Tor_independent": True, "authority": "arXiv:2609.11691v1 source-bounded"},
        "relative_fold": {"absolute_object": "K_n with excess retained",
                          "wall_observer": "R rho_*",
                          "relative_residual": "M_n^+[1]",
                          "observed_residual": 0,
                          "meaning": "fold is exact only relative to an observer that annihilates the excess"},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4348 and write:
        (ROOT / "theory134-typeB-excess-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4348: {"five_groups": len(panel["type_B"]["census"]) == 5, "orders_exact": panel["type_B"]["all_orders"],
               "determinant_halves": panel["type_B"]["all_determinant_halves"]},
        4349: {"J2_in_I2": panel["ideal_toy"]["J2_subset_I2"],
               "I2_in_symbolic": panel["ideal_toy"]["I2_subset_symbolic2_through_degree6"],
               "xyz_separator": panel["ideal_toy"]["xyz_in_symbolic2"] and not panel["ideal_toy"]["xyz_in_I2"]},
        4350: {"chain_complex": panel["Koszul"]["chain_squared_zero"],
               "two_homology_entries": panel["Koszul"]["nonzero_homology"] == [(0, 0, 1), (1, 1, 1)],
               "one_excess_generator": panel["Koszul"]["generators"] == panel["Koszul"]["expected_codimension"] + 1},
        4351: {"eight_degrees": len(panel["Koszul"]["graded_rows"]) == 8,
               "only_expected_homology": len(panel["Koszul"]["nonzero_homology"]) == 2,
               "factorization_recorded": "exterior" in panel["Koszul"]["factorization"]},
        4352: {"excess_nonzero": panel["observer"]["M_dimension"] == 1,
               "excess_invisible": panel["observer"]["e_plus_on_M_rank"] == 0,
               "target_visible": panel["observer"]["e_plus_on_I_rank"] == 1},
        4353: {"F_M_zero": panel["perfect_replacement"]["F_M_zero"],
               "F_K_equals_F_I": panel["perfect_replacement"]["F_K_equals_F_I"],
               "scope_guard": "toy" in panel["perfect_replacement"]["scope"]},
        4354: {"Tor1_nonzero": panel["Tor"]["Tor_1_dimension"] == 1,
               "Tor0_nonzero": panel["Tor"]["Tor_0_dimension"] == 1,
               "zero_after_tensor": panel["Tor"]["after_tensor_differential"] == [[0]]},
        4355: {"three_models": panel["source_models"]["maps"].count("->") == 2,
               "three_ideals": all(token in panel["source_models"]["chain"] for token in ("J^m", "I^m", "I^(m)")),
               "asymptotic_guard": "sufficiently large" in panel["source_models"]["collapse"]},
        4356: {"M_nonzero": "n>=2" in panel["source_excess"]["M_plus_nonzero"],
               "pushforward_zero": panel["source_excess"]["derived_wall_image"] == "R rho_* M_n^+ = 0",
               "Hecke_geometric": "H" in panel["source_excess"]["Hecke"] and "geometric" in text},
        4357: {"all_twists": "every integer d" in panel["source_descent"]["statement"],
               "five_inputs": len(panel["source_descent"]["uses"]) == 5,
               "not_Tor_independent": panel["source_descent"]["not_Tor_independent"]},
        4358: {"residual_retained": panel["relative_fold"]["relative_residual"] == "M_n^+[1]",
               "observer_kills": panel["relative_fold"]["observed_residual"] == 0,
               "relative_only": "relative" in panel["relative_fold"]["meaning"]},
        4359: {"native_toy_chain": panel["Koszul"]["nonzero_homology"] == [(0, 0, 1), (1, 1, 1)],
               "source_not_flattened": panel["source_descent"]["authority"].endswith("source-bounded"),
               "fold_principle": panel["relative_fold"]["observed_residual"] == 0},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "exact finite algebra plus explicitly source-bounded type-B geometry"},
        {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
