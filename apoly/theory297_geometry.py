"""Exact companions for the Theory297 geometric attack.

No character computation alone proves a statement about integral cycles.
The named schemes, CI comparison, blowup geometry, and marking are premises
proved in the companion text or pinned predecessor records.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

import sympy as s

BASELINE = "2f35de456"
UNITS = (1, 3, 5, 7)
ZETA = s.Symbol("zeta8")


def cyclotomic_reduce(value):
    return s.rem(s.expand(value), ZETA**4 + 1, ZETA)


def orbit_phase(alpha, r, tau=False):
    if (type(alpha) is not tuple or len(alpha) != 6
            or any(type(a) is not int or not 1 <= a <= 7 for a in alpha)
            or sum(alpha) % 8 or type(r) is not int or type(tau) is not bool):
        raise ValueError("primitive native character, integral translate, Boolean tau required")
    return cyclotomic_reduce(ZETA**((r*(alpha[3]-alpha[4])
                                      + 2*alpha[2]*int(tau)) % 8))


def integral_eight_multiplier(alpha):
    return cyclotomic_reduce(
        sum(orbit_phase(alpha, r) for r in (0, 1, 4, 5))
        - sum(orbit_phase(alpha, r, True) for r in (2, 3, 6, 7)))


@lru_cache(maxsize=1)
def integral_eight_audit():
    # The entire raw CI determinant is necessary input, not merely its e part.
    from apoly.theory291_hodge_cycles import ANN, T, a, b, c, determinant, x
    raw = s.Poly(s.expand(determinant().subs(
        {T: 0, c: -2, b: a}, simultaneous=True)), *x)
    rows = []
    for monomial, coefficient in raw.terms():
        if max(monomial) > 6:
            continue  # exact Fermat Jacobian ideal (x_i^7)
        coefficient = s.rem(s.expand(coefficient), a**4 + 2, a)
        if coefficient == 0:
            continue
        alpha = tuple(v + 1 for v in monomial)
        e_selected = tuple(alpha[j] % 8 for j in (3, 4, 2, 5)) in ANN
        multiplier = integral_eight_multiplier(alpha)
        assert multiplier == 8*int(e_selected)
        rows.append({"character": list(alpha),
                     "raw_CI_coefficient": str(coefficient),
                     "Fourier_mode": (alpha[3]-alpha[4]) % 8,
                     "tau_sign": (-1)**(alpha[2]//2),
                     "signed_cycle_multiplier": int(multiplier),
                     "e_selected": e_selected})
    assert len(rows) == 36
    assert sum(row["e_selected"] for row in rows) == 4
    support = sorted({(row["Fourier_mode"], row["tau_sign"]) for row in rows})
    assert (2, 1) not in support and (6, 1) not in support
    assert all((n, -1) in support for n in range(8))
    return {
        "producer": "integral signed sums of the sixteen actual Z_r and tau^*Z_r schemes",
        "positive_Z_indices": [0, 1, 4, 5],
        "negative_tau_Z_indices": [2, 3, 6, 7],
        "signed_degree": 16*(4-4),
        "raw_primitive_character_count": len(rows),
        "support_mode_tau_sign": [list(v) for v in support],
        "complete_character_check": rows,
        "cycle_class_equality": "8*A=Z_0+Z_1+Z_4+Z_5-tau^*Z_2-tau^*Z_3-tau^*Z_6-tau^*Z_7",
        "transported_integral_basis": ["8*A", "8*B", "8*C", "8*D"],
        "rational_Chow_equality_claimed": False,
        "minimality_premise": "Theory296: V intersect H^4(X_0,Z)=8*(ZA+ZB+ZC+ZD)",
        "integral_algebraicity_obstruction_in_named_four_space": "zero",
    }


def native_beta(alpha):
    return ((alpha[0]+alpha[1]) % 8, (alpha[3]+alpha[4]) % 8,
            alpha[2], alpha[5])


def surface_orbit(beta):
    return tuple(sorted({tuple(u*v % 8 for v in beta) for u in UNITS}))


@lru_cache(maxsize=1)
def additional_projectors_audit():
    surface = tuple(a for a in product(range(1, 8), repeat=4) if sum(a) % 8 == 0)
    tate = {a for a in surface if all(sum(b) == 16 for b in surface_orbit(a))}
    # All possible T characters in all degrees, including ambient cohomology.
    surface_total_support = set(surface) | {(0, 0, 0, 0)}
    native = tuple(a for a in product(range(1, 8), repeat=6) if sum(a) % 8 == 0)
    counters = {name: Counter() for name in
                ("zero_first_only", "zero_second_only", "zero_both", "Tate", "nonTate")}
    beta_counts = Counter()
    for alpha in native:
        beta = native_beta(alpha)
        beta_counts[beta] += 1
        if not beta[0] or not beta[1]:
            assert beta not in surface_total_support
            key = ("zero_both" if not beta[0] and not beta[1] else
                   "zero_first_only" if not beta[0] else "zero_second_only")
        else:
            key = "Tate" if beta in tate else "nonTate"
        counters[key][sum(alpha)//8] += 1
    rows = {key: {"rank": sum(value.values()),
                  "Fermat_Hodge_profile_h40_h31_h22_h13_h04":
                      [value[k] for k in range(1, 6)]}
            for key, value in counters.items()}
    zero_rank = sum(rows[k]["rank"] for k in
                    ("zero_first_only", "zero_second_only", "zero_both"))
    assert zero_rank == 3871 and rows["Tate"]["rank"] == 6300
    assert rows["nonTate"]["rank"] == 4536
    assert all(beta_counts[beta] == 36 for beta in surface)
    remaining, orbit_rows = set(surface)-tate, []
    while remaining:
        beta = min(remaining)
        ob = surface_orbit(beta)
        orbit_rows.append({"representative": list(beta), "orbit": [list(a) for a in ob],
                           "surface_hodge_types": [[3-sum(a)//8, sum(a)//8-1] for a in ob],
                           "native_rank": 36*len(ob)})
        remaining.difference_update(ob)
    return {"strata": rows, "zero_pair_projector_rank": zero_rank,
            "zero_pair_graph_pullback": "zero on every smooth fibre, by actual H-equivariance",
            "enlarged_rational_Hodge_algebraicity_receiver_rank": zero_rank+6300,
            "all_nonzero_graph_degree_identity_rank": 6300+4536,
            "nonTate_surface_orbits": orbit_rows,
            "all_classes_Hodge_claimed": False,
            "universal_algebraicity_claimed": False}


@lru_cache(maxsize=1)
def principalization_chart_audit():
    A, B, z, w, h, b, k = s.symbols("A B z w h b k")
    ideal = (A*w, B*z, z*w)
    first = tuple(s.cancel(f.subs(w, z*h)/z) for f in ideal)
    assert first == (A*h, B, h*z)
    second_h = tuple(s.cancel(f.subs(B, h*b)/h) for f in first)
    second_B = tuple(s.cancel(f.subs(h, B*k)/B) for f in first)
    assert second_h == (A, b, z)
    assert second_B == (A*k, 1, k*z)
    # Last centre ideal (A,b,z) is smooth, and each affine blowup chart is a unit ideal.
    r, t = s.symbols("r t")
    third = []
    for variable, substitution in (
            (A, {b: A*r, z: A*t}),
            (b, {A: b*r, z: b*t}),
            (z, {A: z*r, b: z*t})):
        chart = tuple(s.cancel(f.subs(substitution, simultaneous=True)/variable)
                      for f in second_h)
        assert 1 in chart
        third.append(list(map(str, chart)))
    # The other first chart is obtained by exact interchange of the paired variables.
    swapped = tuple(f.xreplace({A: B, B: A, z: w, w: z}) for f in ideal)
    assert set(swapped) == set(ideal)
    return {"local_base_ideal": list(map(str, ideal)),
            "first_w_equals_z_h_chart": list(map(str, first)),
            "second_B_equals_h_b_chart": list(map(str, second_h)),
            "second_h_equals_B_k_chart": list(map(str, second_B)),
            "last_three_unit_charts": third,
            "centres": [
                {"name": "W", "count": 64, "variety": "T", "codimension": 2,
                 "exceptional_H4": "H2(T)(-1)",
                 "H_K_rejection": "K invariance forces beta0=beta1=0"},
                {"name": "S_s", "count": 8, "variety": "C_t x T_A", "codimension": 2,
                 "exceptional_H4": "H2(C_t x T_A)(-1)",
                 "H_K_rejection": "H_A acts identically, so beta0=0"},
                {"name": "S_t", "count": 8, "variety": "C_s x T_B", "codimension": 2,
                 "exceptional_H4": "H2(C_s x T_B)(-1)",
                 "H_K_rejection": "H_B acts identically, so beta1=0"},
                {"name": "R", "count": 512, "variety": "P1", "codimension": 3,
                 "exceptional_H4": "H2(P1)(-1) plus H0(P1)(-2)",
                 "H_K_rejection": "H_A and H_B act identically on the centre"}],
            "geometric_smoothness_and_global_gluing": "proved in companion, not by polynomial tests",
            "nonzero_pair_exceptional_H4_H_and_K_invariant": "zero",
            "graph_degree_identity": "Gamma_* Gamma^*=64 id on the rank10836 nonzero-pair receiver"}


def cm_isogeny_type(m):
    if type(m) is not int or m < 1:
        raise ValueError("a positive integral CM subtraction parameter is required")
    omega = s.Symbol("omega")
    degree = m*m+2
    ratio = (m*m-2-2*m*omega)/degree
    k = s.Rational(m, 2)
    native = -(1+omega*k)/(1-omega*k)
    difference = s.fraction(s.cancel(ratio-native))[0]
    assert s.rem(s.expand(difference), omega*omega+2, omega) == 0
    return {"endomorphism_at_origin": f"phi-[{m}]", "degree": degree,
            "squarefree_degree": all(exponent == 1 for exponent in s.factorint(degree).values()),
            "k": str(k), "multiplier_ratio": str(ratio),
            "marking": "flat continuation of the actual phi-[m] homomorphism",
            "native_ABCD_graph_column_calibrated": False}


def receipt():
    return {"schema": "Theory297Geometry-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local proofs and exact algebra; not formal verification",
            "integral_cycles": integral_eight_audit(),
            "projectors": additional_projectors_audit(),
            "resolution": principalization_chart_audit(),
            "bounded_isogenies": [cm_isogeny_type(2), cm_isogeny_type(1)],
            "nonclaims": ["integral Hodge conjecture outside the named four-space",
                          "Chow equality from cohomology equality", "effective primitive cycles",
                          "complete native marked graph-cycle constructor",
                          "algebraicity of the rank4536 nonTate receiver"]}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
