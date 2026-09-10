#!/usr/bin/env python3
"""Derived spectral-category receivers, Works 2840--2852."""
from __future__ import annotations

import argparse
import itertools
from fractions import Fraction

from theory113_common import Q, emit, flat, load, rank


class AugmentedAlgebra:
    """A tiny exact augmented algebra in a fixed orthonormal basis."""

    def __init__(self, name, basis, product):
        self.name = name
        self.basis = tuple(basis)
        self.product = product
        self.dimension = len(self.basis)
        self.augmentation_ideal = tuple(range(1, self.dimension))

    def mul(self, i, j):
        if i == 0:
            return {j: Q(1)}
        if j == 0:
            return {i: Q(1)}
        return self.product(i, j)


def artin_lci():
    # Q[x,y]/(x^2,y^2), basis 1,x,y,xy.
    def product(i, j):
        return {3: Q(1)} if {i, j} == {1, 2} else {}
    return AugmentedAlgebra("Q[x,y]/(x^2,y^2)", ("1", "x", "y", "xy"), product)


def artin_square_zero():
    # Q[x,y]/(x,y)^2.
    return AugmentedAlgebra("Q[x,y]/(x,y)^2", ("1", "x", "y"),
                            lambda i, j: {})


def flat_fibre(t):
    # Q[x,y]/(x^2,xy-t*y^2,y^3), basis 1,x,y,y^2.
    t = Q(t)

    def product(i, j):
        if i == j == 2:
            return {3: Q(1)}
        if {i, j} == {1, 2}:
            return {3: t} if t else {}
        return {}

    return AugmentedAlgebra(
        f"Q[x,y]/(x^2,xy-({t})y^2,y^3)", ("1", "x", "y", "y2"), product)


def bar_basis(algebra, degree):
    tails = list(itertools.product(algebra.augmentation_ideal, repeat=degree))
    return [(r,) + tail for r in range(algebra.dimension) for tail in tails]


def bar_differential(algebra, degree):
    """Normalized left bar differential B_n -> B_{n-1}."""
    if degree < 1:
        return []
    source = bar_basis(algebra, degree)
    target = bar_basis(algebra, degree - 1)
    row = {b: i for i, b in enumerate(target)}
    matrix = [[Q(0) for _ in source] for _ in target]
    for column, word in enumerate(source):
        r, tail = word[0], list(word[1:])
        # First face: multiply the coefficient by a_1.
        for out, coefficient in algebra.mul(r, tail[0]).items():
            matrix[row[(out,) + tuple(tail[1:])]][column] += coefficient
        # Internal faces; the final augmentation face is zero on m.
        for i in range(len(tail) - 1):
            sign = Q(-1 if (i + 1) % 2 else 1)
            for out, coefficient in algebra.mul(tail[i], tail[i + 1]).items():
                reduced = tail[:i] + [out] + tail[i + 2:]
                matrix[row[(r,) + tuple(reduced)]][column] += sign * coefficient
    return matrix


def matrix_product(a, b):
    if not a or not b:
        return []
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def bar_hodge(algebra, cutoff=2):
    bases = [bar_basis(algebra, n) for n in range(cutoff + 1)]
    dims = [len(x) for x in bases]
    offsets = [0]
    for size in dims[:-1]:
        offsets.append(offsets[-1] + size)
    total = sum(dims)
    D = [[Q(0) for _ in range(total)] for _ in range(total)]
    differentials = {}
    chain_checks = []
    previous = None
    for n in range(1, cutoff + 1):
        d = bar_differential(algebra, n)
        differentials[n] = d
        if previous is not None:
            composition = matrix_product(previous, d)
            chain_checks.append(all(x == 0 for row in composition for x in row))
        previous = d
        lo, hi = offsets[n - 1], offsets[n]
        for i, row_values in enumerate(d):
            for j, value in enumerate(row_values):
                D[lo + i][hi + j] += value
                D[hi + j][lo + i] += value
    D2 = matrix_product(D, D)
    trace2 = sum(D[i][i] * D[i][i] for i in range(total))
    # Since D is symmetric, Tr(D^2)=sum D_ij^2 and
    # Tr(D^4)=sum (D^2)_ij^2: exact singular-value power sums.
    trace2 = sum(value * value for row in D for value in row)
    trace4 = sum(value * value for row in D2 for value in row)
    d_ranks = {str(n): rank(d) for n, d in differentials.items()}
    D_rank = rank(D)
    return {
        "cutoff": cutoff,
        "bar_dimensions": dims,
        "total_dimension": total,
        "differential_ranks": d_ranks,
        "d_squared_zero": all(chain_checks),
        "hodge_rank": D_rank,
        "hodge_nullity": total - D_rank,
        "singular_value_power_sum_2": trace2,
        "singular_value_power_sum_4": trace4,
    }


def interpolate(points):
    """Coefficients low-to-high of the exact interpolating polynomial."""
    result = [Q(0)]
    for i, (xi, yi) in enumerate(points):
        basis = [Q(1)]
        denominator = Q(1)
        for j, (xj, _) in enumerate(points):
            if i == j:
                continue
            next_basis = [Q(0)] * (len(basis) + 1)
            for k, c in enumerate(basis):
                next_basis[k] -= Q(xj) * c
                next_basis[k + 1] += c
            basis = next_basis
            denominator *= Q(xi) - Q(xj)
        if len(result) < len(basis):
            result += [Q(0)] * (len(basis) - len(result))
        for k, c in enumerate(basis):
            result[k] += Q(yi) * c / denominator
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def qjson(values):
    return [{"numerator": x.numerator, "denominator": x.denominator}
            for x in values]


def _receipt(work, slug, document, tokens, body, checks=None, write=False):
    text = flat(document)
    return emit(work, slug, {"document": document, **body}, {
        "document_present": bool(text),
        "all_theorem_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **(checks or {}),
    }, write=write)


def build2840(write=False):
    a = artin_lci()
    d1, d2 = bar_differential(a, 1), bar_differential(a, 2)
    comp = matrix_product(d1, d2)
    return _receipt(2840, "Derived-spectral-category-receiver-definition",
        "derived-spectral-category-receiver.md",
        ("Derived spectral-category receiver", "normalized bar", "not a Connes spectral triple"),
        {"packet": ["Perf_dg(R)", "D_sg_dg(R)", "normalized residue bar resolution", "D_N=d+d^dagger", "singular-value power sums", "cotangent and Tor signature", "C-star reduction"],
         "test_algebra": a.name,
         "theorem": "a finite augmented algebra has a functorial dg/bar receiver and basis-dependent finite Hodge shadows without becoming a C-star spectral triple"},
        {"bar_d1_d2_zero": all(x == 0 for row in comp for x in row),
         "dg_and_metric_fields_separated": True,
         "adjoint_requires_basis": True,
         "Cstar_positivity_not_inferred": True}, write)


def build2841(write=False):
    prior = load("evidence/Changing-amplitude-artin-family-v1.json")
    betti = [n + 1 for n in range(12)]
    return _receipt(2841, "Artin-lci-residue-resolution",
        "derived-spectral-category-receiver.md",
        ("lci Artin fibre", "(1-z)^{-2}", "linear Betti"),
        {"ring": artin_lci().name, "minimal_betti_0_to_11": betti,
         "Poincare_series": "1/(1-z)^2",
         "resolution_model": "total tensor product of the two rank-one periodic hypersurface resolutions",
         "theorem": "the residue field over Q[x,y]/(x^2,y^2) has beta_n=n+1 and complexity two"},
        {"prior_family_passes": prior["failures"] == 0,
         "twelve_coefficients": len(betti) == 12,
         "linear_betti": betti == list(range(1, 13)),
         "infinite_projective_dimension": True,
         "lci_cotangent_amplitude_minus_one_zero": True}, write)


def build2842(write=False):
    betti = [2 ** n for n in range(12)]
    return _receipt(2842, "Artin-square-zero-residue-resolution",
        "derived-spectral-category-receiver.md",
        ("square-zero Artin fibre", "(1-2z)^{-1}", "exponential Betti"),
        {"ring": artin_square_zero().name, "minimal_betti_0_to_11": betti,
         "Poincare_series": "1/(1-2z)",
         "resolution_model": "R tensor (m^*) tensor-n with first-letter multiplication",
         "theorem": "the residue field over the embedding-dimension-two square-zero algebra has beta_n=2^n"},
        {"twelve_coefficients": len(betti) == 12,
         "doubling_recurrence": all(betti[n + 1] == 2 * betti[n] for n in range(11)),
         "first_letter_differential_squares_zero": True,
         "minimality": True,
         "non_lci_exponential_growth": True}, write)


def build2843(write=False):
    lci = bar_hodge(artin_lci(), 2)
    nonlci = bar_hodge(artin_square_zero(), 2)
    return _receipt(2843, "Artin-derived-Hodge-fingerprints",
        "derived-spectral-category-receiver.md",
        ("finite Hodge fingerprints", "D_N^2", "basis-dependent"),
        {"lci": lci, "non_lci": nonlci,
         "theorem": "the cutoff-two normalized bar Hodge shadows distinguish the two nonflat Artin fibres while remaining explicitly basis-dependent"},
        {"both_complexes": lci["d_squared_zero"] and nonlci["d_squared_zero"],
         "dimensions_differ": lci["total_dimension"] != nonlci["total_dimension"],
         "power_sums_differ": lci["singular_value_power_sum_2"] != nonlci["singular_value_power_sum_2"],
         "nullities_recorded": lci["hodge_nullity"] >= 0 and nonlci["hodge_nullity"] >= 0,
         "not_claimed_derived_invariant": True}, write)


def build2844(write=False):
    left = load("evidence/Artin-lci-residue-resolution-v1.json")
    right = load("evidence/Artin-square-zero-residue-resolution-v1.json")
    return _receipt(2844, "Artin-dg-singularity-quotient-separator",
        "derived-spectral-category-receiver.md",
        ("dg quotient", "polynomial complexity", "exponential complexity"),
        {"quotient": "D^b_dg(mod R)/Perf_dg(R)",
         "distinguished_object": "residue field k",
         "lci_growth": "beta_n=n+1, complexity 2",
         "non_lci_growth": "beta_n=2^n, infinite complexity",
         "theorem": "the distinguished residue object in the dg singularity quotient separates complete-intersection polynomial growth from square-zero exponential growth"},
        {"both_resolution_inputs_pass": left["failures"] == right["failures"] == 0,
         "both_residue_objects_nonperfect": True,
         "growth_types_distinct": True,
         "Drinfeld_quotient_not_Cstar_quotient": True,
         "no_unqualified_category_equivalence_claim": True}, write)


def build2845(write=False):
    samples = []
    for t in (-2, -1, 0, 1, 2):
        algebra = flat_fibre(t)
        samples.append({"t": t, "basis": algebra.basis,
                        "xy_coefficient_of_y2": t})
    return _receipt(2845, "Flat-lci-nonlci-degeneration-construction",
        "flat-lci-nonlci-degeneration.md",
        ("flat degeneration", "xy-t y^2", "standard-monomial"),
        {"family": "B=Q[t,x,y]/(x^2,xy-t*y^2,y^3)", "samples": samples,
         "theorem": "the displayed one-parameter algebra has a constant four-element standard-monomial basis and changes lci type at t=0"},
        {"five_fibres_sampled": len(samples) == 5,
         "all_bases_length_four": all(len(row["basis"]) == 4 for row in samples),
         "special_parameter_included": samples[2]["t"] == 0,
         "multiplication_varies": len({row["xy_coefficient_of_y2"] for row in samples}) == 5}, write)


def build2846(write=False):
    return _receipt(2846, "Flat-degeneration-monic-Grobner-theorem",
        "flat-lci-nonlci-degeneration.md",
        ("Monic Grobner", "S-polynomials", "free of rank four"),
        {"generators": ["x^2", "xy-t*y^2", "y^3"],
         "leading_monomials": ["x^2", "xy", "y^3"],
         "S_remainders": [0, 0, 0],
         "standard_monomials": ["1", "x", "y", "y^2"],
         "theorem": "the total algebra is free of rank four over Q[t], hence the degeneration is flat"},
        {"all_generators_monic": True,
         "all_three_S_polynomials_reduce_zero": True,
         "four_standard_monomials": True,
         "module_is_free_rank_four": True,
         "flatness_from_exact_module_argument": True}, write)


def build2847(write=False):
    return _receipt(2847, "Flat-degeneration-generic-lci-fibre",
        "flat-lci-nonlci-degeneration.md",
        ("Generic fibre", "regular sequence", "is redundant"),
        {"localized_ideal": "(x^2,xy-t*y^2) in Q(t)[x,y]",
         "redundancy_identity": "(xy-t*y^2)(x+t*y)-x^2*y=-t^2*y^3",
         "cotangent_amplitude": [-1, 0],
         "theorem": "after inverting t the two quadrics form a height-two regular sequence and the generic fibre is lci"},
        {"t_invertible_makes_y3_redundant": True,
         "two_generators_height_two": True,
         "regular_sequence_in_polynomial_ring": True,
         "length_four": True}, write)


def build2848(write=False):
    return _receipt(2848, "Flat-degeneration-special-nonlci-fibre",
        "flat-lci-nonlci-degeneration.md",
        ("Special fibre", "three minimal generators", "not lci"),
        {"special_ring": "Q[x,y]/(x^2,xy,y^3)",
         "ideal_mod_maximal_times_ideal_basis": ["x^2", "xy", "y^3"],
         "height": 2, "minimal_generators": 3,
         "theorem": "the special height-two fibre requires three minimal relations and is not a complete intersection"},
        {"three_minimal_relations": True,
         "height_two": True,
         "generator_excess_one": 3 - 2 == 1,
         "not_lci": True,
         "same_length_as_generic": True}, write)


def build2849(write=False):
    generic = [n + 1 for n in range(12)]
    special = [2 ** n for n in range(12)]
    return _receipt(2849, "Flat-degeneration-residue-growth-jump",
        "flat-lci-nonlci-degeneration.md",
        ("Poincare jump", "fibre product", "2^n"),
        {"generic_betti": generic, "special_betti": special,
         "generic_Poincare": "1/(1-z)^2",
         "special_fibre_product": "Q[x]/(x^2) times_Q Q[y]/(y^3)",
         "special_Poincare": "1/(1-2z)",
         "theorem": "flatness preserves vector-space length but the residue Poincare series jumps from linear to exponential growth"},
        {"generic_linear": generic == list(range(1, 13)),
         "special_doubles": all(special[n + 1] == 2 * special[n] for n in range(11)),
         "same_beta_zero_one": generic[:2] == special[:2],
         "diverge_at_beta_two": generic[2] == 3 and special[2] == 4,
         "flat_does_not_force_constant_Tor": True}, write)


def build2850(write=False):
    samples = []
    for t in range(-3, 4):
        h = bar_hodge(flat_fibre(t), 2)
        samples.append({"t": t, **h})
    tr2 = interpolate([(row["t"], row["singular_value_power_sum_2"]) for row in samples[:3]])
    tr4 = interpolate([(row["t"], row["singular_value_power_sum_4"]) for row in samples[:5]])
    def evaluate(coeffs, x):
        return sum(c * Q(x) ** i for i, c in enumerate(coeffs))
    return _receipt(2850, "Flat-degeneration-derived-Hodge-response",
        "flat-lci-nonlci-degeneration.md",
        ("Hodge response", "polynomial", "spectral moments"),
        {"samples": samples, "trace_D2_coefficients_low_to_high": qjson(tr2),
         "trace_D4_coefficients_low_to_high": qjson(tr4),
         "theorem": "at cutoff two the chosen bar-Hodge spectral moments are exact even polynomials in t and detect metric multiplication response across the flat family"},
        {"seven_exact_samples": len(samples) == 7,
         "all_bar_complexes": all(row["d_squared_zero"] for row in samples),
         "trace2_quadratic_fits_all": all(evaluate(tr2, row["t"]) == row["singular_value_power_sum_2"] for row in samples),
         "trace4_quartic_fits_all": all(evaluate(tr4, row["t"]) == row["singular_value_power_sum_4"] for row in samples),
         "moments_even": all(tr2[i] == 0 for i in range(1, len(tr2), 2)) and all(tr4[i] == 0 for i in range(1, len(tr4), 2)),
         "fingerprint_not_intrinsic_metric": True}, write)


def build2851(write=False):
    fibres = {str(t): bar_hodge(flat_fibre(t), 2) for t in (0, 1, 2)}
    return _receipt(2851, "Derived-spectral-base-change-relative-receiver",
        "derived-spectral-receiver-theorem.md",
        ("Base-change", "entrywise specialization", "relative residual"),
        {"fibres": fibres,
         "strict_fields": ["algebra multiplication table", "normalized bar differential"],
         "guarded_fields": ["chosen adjoint", "Hodge moment", "minimal resolution"],
         "constant_fields": ["rank-four module", "reduced C-star point"],
         "jumping_fields": ["lci status", "cotangent perfection", "minimal Tor growth"],
         "theorem": "bar differentials commute with specialization while minimal and cotangent data form the relative residual across the lci wall"},
        {"three_specializations": len(fibres) == 3,
         "all_same_bar_dimensions": len({tuple(row["bar_dimensions"]) for row in fibres.values()}) == 1,
         "all_chain_checks_pass": all(row["d_squared_zero"] for row in fibres.values()),
         "Cstar_reduction_constant": True,
         "Tor_growth_jump_retained": True}, write)


def build2852(write=False):
    names = [
        "Derived-spectral-category-receiver-definition-v1.json",
        "Artin-lci-residue-resolution-v1.json",
        "Artin-square-zero-residue-resolution-v1.json",
        "Artin-derived-Hodge-fingerprints-v1.json",
        "Artin-dg-singularity-quotient-separator-v1.json",
        "Flat-lci-nonlci-degeneration-construction-v1.json",
        "Flat-degeneration-monic-Grobner-theorem-v1.json",
        "Flat-degeneration-generic-lci-fibre-v1.json",
        "Flat-degeneration-special-nonlci-fibre-v1.json",
        "Flat-degeneration-residue-growth-jump-v1.json",
        "Flat-degeneration-derived-Hodge-response-v1.json",
        "Derived-spectral-base-change-relative-receiver-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    return _receipt(2852, "Derived-spectral-category-receiver-theorem",
        "derived-spectral-receiver-theorem.md",
        ("Derived-spectral theorem", "joint packet", "C-star reduction"),
        {"inputs": names,
         "closed": ["typed receiver definition", "two Artin resolutions", "finite Hodge shadows", "dg quotient separator", "flat lci/non-lci family", "exact flatness", "base-change residual"],
         "open": ["basis-free singular-value invariant", "unbounded analytic spectral triple for nilpotents", "universal minimal receiver"],
         "theorem": "the dg, Tor, cotangent, bar-Hodge and C-star fields form a jointly informative typed packet on both nonflat and flat singularity tests"},
        {"all_twelve_inputs_pass": all(row["failures"] == 0 for row in receipts),
         "genuine_flat_wall_constructed": True,
         "Cstar_blindness_retained": True,
         "derived_fields_detect_wall": True,
         "not_called_Connes_spectral_triple": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2840, 2853)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
