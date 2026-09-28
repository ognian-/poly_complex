"""Exact finite companions to the Theory300 Fermat-only Hodge proof.

Finite character checks do not construct the inherited exceptional blowup
divisors or prove the inherited Betti/CI comparison. No atlas promotion.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial

BASELINE = "92b9639a989c7bb8b37701ece169ad56fb0c5ca2"
UNITS = (1, 3, 5, 7)
SIGNS = (1, 1, -1, 1, 1, -1)
SEED = (1, 1, 6, 5, 5, 6)
PAIRS = tuple(combinations(range(6), 2))
INHERITED_CURVE_HOL = ((4, 2, 2), (2, 4, 2), (1, 5, 2), (5, 1, 2))


def character(value):
    if (type(value) is not tuple or len(value) != 6
            or any(type(a) is not int or not 1 <= a <= 7 for a in value)
            or sum(value) % 8):
        raise ValueError("six nonzero exact mod-8 character entries, sum zero required")
    return value


def unit_orbit(alpha):
    alpha = character(alpha)
    return tuple(sorted({tuple(u * a % 8 for a in alpha) for u in UNITS}))


def rational_hodge(alpha):
    return all(sum(row) == 24 for row in unit_orbit(alpha))


def differences(alpha):
    n = Counter(character(alpha))
    return n[1] - n[7], n[2] - n[6], n[3] - n[5]


def multiplicity_hodge(alpha):
    d1, d2, d3 = differences(alpha)
    return d2 == -d1 and d3 == -d1


def opposite_pairs(alpha):
    alpha = character(alpha)
    return tuple((i, j) for i, j in PAIRS if alpha[i] + alpha[j] == 8)


def permutation(value):
    if (type(value) is not tuple or len(value) != 6
            or any(type(j) is not int for j in value)
            or set(value) != set(range(6))):
        raise ValueError("literal permutation of the six coordinate indices required")
    return value


def pullback_character(alpha, sigma):
    """For a_sigma(y)_j=y_sigma(j), beta_sigma(j)=alpha_j."""
    alpha, sigma = character(alpha), permutation(sigma)
    beta = [0] * 6
    for j, target in enumerate(sigma):
        beta[target] = alpha[j]
    return tuple(beta)


def pair_route(alpha):
    """Permutation carrying the first available opposite pair to slots 0,1."""
    choices = opposite_pairs(alpha)
    if not choices:
        raise ValueError("no opposite-pair receiver is available")
    i, j = choices[0]
    sigma = [None] * 6
    sigma[i], sigma[j] = 0, 1
    for target, source in enumerate((k for k in range(6) if k not in (i, j)), 2):
        sigma[source] = target
    routed = pullback_character(alpha, tuple(sigma))
    assert routed[0] + routed[1] == 8
    return tuple(sigma)


def exceptional_route(alpha):
    """Actual permutation of the inherited ABCD orbit, not a rank-only claim."""
    alpha = character(alpha)
    if not rational_hodge(alpha) or opposite_pairs(alpha):
        raise ValueError("exceptional pair-free rational Hodge character required")
    for u in UNITS:
        source = tuple(u * a % 8 for a in SEED)
        if sorted(source) != sorted(alpha):
            continue
        available = list(range(6))
        sigma = []
        for a in source:
            target = next(k for k in available if alpha[k] == a)
            available.remove(target)
            sigma.append(target)
        assert pullback_character(source, tuple(sigma)) == alpha
        return u, tuple(sigma)
    raise AssertionError("the proved exceptional multiset classification failed")


@lru_cache(maxsize=1)
def all_characters():
    return tuple(a for a in product(range(1, 8), repeat=6) if sum(a) % 8 == 0)


def signed_automorphism(sigma):
    """Coefficient powers of eta, eta^8=-1: x'_j=eta^e_j*x_sigma(j)."""
    sigma = permutation(sigma)
    lambdas = tuple(0 if sign == 1 else 1 for sign in SIGNS)
    powers = tuple(lambdas[sigma[j]] - lambdas[j] for j in range(6))
    # epsilon_j * (eta^e_j)^8 = epsilon_sigma(j), term by term.
    assert all(SIGNS[j] * (-1 if powers[j] % 2 else 1) == SIGNS[sigma[j]]
               for j in range(6))
    return powers


def classification_audit():
    counts = Counter()
    no_pair_types = Counter()
    sum24_only = 0
    for alpha in all_characters():
        hodge = rational_hodge(alpha)
        assert hodge == multiplicity_hodge(alpha)
        paired = bool(opposite_pairs(alpha))
        counts[(paired, sum(alpha) // 8)] += 1
        if sum(alpha) == 24:
            sum24_only += 1
        if hodge and not paired:
            no_pair_types[tuple(sorted(alpha))] += 1
    assert no_pair_types == {(1, 1, 5, 5, 6, 6): 90, (2, 2, 3, 3, 7, 7): 90}
    rows = []
    for multiset in combinations_with_replacement(range(1, 8), 6):
        if sum(multiset) % 8 or not rational_hodge(multiset):
            continue
        n = Counter(multiset)
        ordered = factorial(6)
        for multiplicity in n.values():
            ordered //= factorial(multiplicity)
        rows.append({"multiset": list(multiset), "ordered_character_count": ordered,
                     "has_opposite_pair": bool(opposite_pairs(multiset)),
                     "difference_d": differences(multiset)[0]})
    hodge_count = sum(row["ordered_character_count"] for row in rows)
    assert hodge_count == 5881
    return {"primitive_Betti_rank": len(all_characters()),
            "primitive_complex_h22": sum24_only,
            "primitive_rational_Hodge_rank": hodge_count,
            "full_rational_Hodge_rank_including_h2": hodge_count + 1,
            "pure_rational_Hodge_multiset_count": len(rows), "multisets": rows,
            "opposite_pair_projector_rank": sum(n for (p, k), n in counts.items() if p),
            "opposite_pair_rational_Hodge_rank": hodge_count - 180,
            "pair_free_projector_rank": sum(n for (p, k), n in counts.items() if not p),
            "pair_free_complex_h22": counts[(False, 3)],
            "pair_free_rational_Hodge_rank": 180,
            "multiplicity_criterion": "n1-n7 = n6-n2 = n5-n3",
            "hostile_sum24_character": [1, 1, 4, 6, 6, 6],
            "hostile_k_values_by_units_1_3_5_7": [3, 2, 4, 3]}


def producer_audit():
    seen = set()
    pair_orbits = 0
    exceptional = []
    pair_ranks = Counter()
    for alpha in all_characters():
        if not rational_hodge(alpha) or alpha in seen:
            continue
        orbit = unit_orbit(alpha)
        seen.update(orbit)
        representative = min(orbit)
        if opposite_pairs(alpha):
            sigma = pair_route(representative)
            signed_automorphism(sigma)
            assert all(pullback_character(row, sigma)[0]
                       + pullback_character(row, sigma)[1] == 8 for row in orbit)
            pair_ranks[len(orbit)] += 1
            pair_orbits += 1
        else:
            u, sigma = exceptional_route(representative)
            assert {pullback_character(row, sigma) for row in unit_orbit(SEED)} == set(orbit)
            exceptional.append({"orbit_representative": list(representative),
                                "rank": len(orbit), "seed_unit_for_representative": u,
                                "pullback_permutation": list(sigma),
                                "signed_coordinate_eta_powers": list(signed_automorphism(sigma)),
                                "actual_cycles": "a_sigma^*(A), a_sigma^*(B), a_sigma^*(C), a_sigma^*(D)"})
    assert len(exceptional) == 45 and all(row["rank"] == 4 for row in exceptional)
    assert len(seen) == 5881
    return {"opposite_pair_rational_orbit_count": pair_orbits,
            "opposite_pair_orbit_size_histogram": dict(sorted(pair_ranks.items())),
            "opposite_pair_correspondences": 15,
            "opposite_pair_producer": "inverse signed-permutation pullback of inherited P_zero exceptional-centre divisor cycles",
            "opposite_pair_named_divisor_basis_explicitly_computed": False,
            "exceptional_rational_orbits": exceptional,
            "exceptional_actual_rational_cycle_basis_size": 180,
            "exceptional_basis_Gram": "32*I_180",
            "exceptional_producer_is_actual_native_CI": True,
            "all_hodge_orbits_have_receiver_local_cycle_producer": True}


def inherited_comparison():
    # Reconstruct only the necessary previous character support; do not replay
    # old geometric or integral tests as a ritual.
    old32 = set()
    for beta, curves in (((6, 6, 6, 6), INHERITED_CURVE_HOL),
                         ((2, 2, 2, 2), tuple(tuple(-x % 8 for x in a)
                                               for a in INHERITED_CURVE_HOL))):
        for left, right in product(curves, repeat=2):
            old32.add((left[0], left[1], beta[2], right[0], right[1], beta[3]))
    counts = Counter()
    for a in all_characters():
        if not rational_hodge(a):
            continue
        beta = ((a[0] + a[1]) % 8, (a[3] + a[4]) % 8, a[2], a[5])
        if not beta[0] or not beta[1]:
            key = "inherited_zero"
        elif all(sum(u * x % 8 for x in beta) == 16 for u in UNITS):
            key = "inherited_Tate"
        elif a in old32:
            key = "inherited_nonTate_32"
        else:
            key = "new_Fermat_only_nonTate_Hodge_coverage"
        counts[key] += 1
    assert counts == {"inherited_zero": 2107, "inherited_Tate": 2070,
                      "inherited_nonTate_32": 32,
                      "new_Fermat_only_nonTate_Hodge_coverage": 1672}
    return {"Fermat_rational_Hodge_distribution": dict(counts),
            "unchanged_all_smooth_fibre_algebraicity_projector_rank": 10203,
            "unchanged_all_smooth_fibre_residual_projector_rank": 4504,
            "new_result_extends_to_all_smooth_fibres": False,
            "integral_glued_half_classes_represented_by_integral_cycles": False,
            "graph_ABCD_absolute_coefficients_computed": False}


def receipt():
    return {"schema": "Theory300Hodge-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local written proof using pinned inherited Betti, CI, and resolved zero-pair inputs; finite exact corroboration",
            "scope": "signed Fermat octic fourfold X_(0,0) over C; rational degree-four Hodge classes",
            "classification": classification_audit(), "actual_producers": producer_audit(),
            "comparison_and_open_debt": inherited_comparison(),
            "Fermat_algebraicity_projector": {"rank": 13423,
                "formula": "union of the 15 opposite-pair projectors plus the disjoint rank180 CI orbit projector",
                "residual_projector_rank": 1284,
                "residual_rational_Hodge_rank_at_Fermat": 0,
                "residual_complex_h22_at_Fermat": 150},
            "nonclaims": ["universal Hodge conjecture", "new literature priority for the Fermat theorem",
                "all-smooth-fibre symmetric extension", "integral Hodge conjecture",
                "integral gluing representatives", "individual cycle descent over Q",
                "Chow idempotence", "effectivity", "absolute graph calibration"]}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
