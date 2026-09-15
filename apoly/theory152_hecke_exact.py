#!/usr/bin/env python3
"""Exact symbolic-q and finite-quotient calculations for Theory 152."""
from __future__ import annotations

from fractions import Fraction

from theory152_exact import Poly, add, clean, mul, pow_poly, scale


ZERO2 = (0, 0)
ONE2: Poly = {ZERO2: Fraction(1)}
X: Poly = {(1, 0): Fraction(1)}
S2: Poly = {(0, 2): Fraction(1)}


def monomial(x: int = 0, s: int = 0, coefficient=1) -> Poly:
    return clean({(x, s): Fraction(coefficient)})


def hecke_T(limit: int) -> list[Poly]:
    """T_0=1, T_1=X, X T_n=T_(n+1)+s^2 T_(n-1)."""
    out = [ONE2, X]
    for n in range(1, limit):
        out.append(add(mul(X, out[n]), scale(-1, mul(S2, out[n-1]))))
    return out[:limit+1]


def shift_s(p: Poly, power: int) -> Poly:
    return {(a, b + power): c for (a, b), c in p.items()}


def hecke_bases(limit: int):
    T = hecke_T(limit)
    psi = []
    for n in range(limit + 1):
        psi.append(T[n] if n < 2 else add(T[n], scale(-1, T[n-2])))
    C = [shift_s(T[n], -n) for n in range(limit + 1)]
    phi = [shift_s(psi[n], -n) for n in range(limit + 1)]
    return T, psi, C, phi


def substitute_satake(p: Poly) -> Poly:
    """Substitute X=s(z+z^-1); output monomials are (z exponent,s exponent)."""
    zsum = {(1, 0): Fraction(1), (-1, 0): Fraction(1)}
    out: Poly = {}
    for (xp, sp), coefficient in p.items():
        term = pow_poly(zsum, xp)
        term = {(z, t + sp + xp): coefficient * c for (z, t), c in term.items()}
        out = add(out, term)
    return out


def sl2_character_as_zs(n: int) -> Poly:
    return {(n - 2*i, 0): Fraction(1) for i in range(n + 1)}


def poly_json(p: Poly) -> dict[str, str]:
    return {f"X^{x}*s^{s}": str(c) for (x, s), c in sorted(p.items())}


def dyck_moments(q: int, maximum: int = 12) -> list[Fraction]:
    """Vacuum moments for omega_1=(q+1)/q and omega_h=1 thereafter."""
    state = {0: Fraction(1)}
    moments = [Fraction(1)]
    for _ in range(maximum):
        nxt = {}
        for height, coefficient in state.items():
            nxt[height + 1] = nxt.get(height + 1, Fraction(0)) + coefficient
            if height:
                omega = Fraction(q + 1, q) if height == 1 else Fraction(1)
                nxt[height - 1] = nxt.get(height - 1, Fraction(0)) + coefficient * omega
        state = nxt
        moments.append(state.get(0, Fraction(0)))
    return moments


def mmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mscale(c, a):
    return [[c*x for x in row] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def eval_at_matrix(p: Poly, matrix, s_squared: int):
    """Evaluate a polynomial having even nonnegative s powers."""
    n = len(matrix)
    max_x = max((x for x, _ in p), default=0)
    powers = [identity(n)]
    for _ in range(max_x):
        powers.append(mmul(powers[-1], matrix))
    out = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for (xp, sp), coefficient in p.items():
        if sp < 0 or sp % 2:
            raise ValueError((xp, sp))
        out = madd(out, mscale(coefficient * Fraction(s_squared) ** (sp // 2), powers[xp]))
    return out


def finite_quotient(q_value: int, limit: int = 8):
    I = identity(3)
    O = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    T, psi, _, _ = hecke_bases(limit)
    images_T = [eval_at_matrix(p, O, q_value) for p in T]
    images_psi = [eval_at_matrix(p, O, q_value) for p in psi]
    zero = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    # X^2-X-2 = Psi_2-Psi_1+(q-1)Psi_0.
    kernel_relation = madd(madd(images_psi[2], mscale(-1, images_psi[1])),
                           mscale(q_value - 1, images_psi[0]))
    # Multiplication by X gives a second relation with a nonzero vacuum
    # coefficient even at the degenerate q=1 boundary.
    multiplied_relation = madd(
        madd(madd(images_psi[3], mscale(-1, images_psi[2])),
             mscale(2*q_value - 1, images_psi[1])),
        mscale(-(q_value + 1), images_psi[0]),
    )
    return {
        "q": q_value,
        "I": I, "O": O, "O2": mmul(O, O),
        "minimal_polynomial_zero": madd(madd(mmul(O, O), mscale(-1, O)), mscale(-2, I)) == zero,
        "T_images": images_T,
        "Psi_images": images_psi,
        "first_shell_collapse": images_psi[2] == images_psi[1],
        "arithmetic_basis_collapse": images_T[2] == images_T[1],
        "positive_cone_through_limit": all(
            x >= 0 for matrix in images_psi for row in matrix for x in row),
        "kernel_relation": kernel_relation,
        "kernel_relation_zero": kernel_relation == zero,
        "unit_coefficient_of_kernel_relation": q_value - 1,
        "multiplied_relation_zero": multiplied_relation == zero,
        "unit_coefficient_of_multiplied_relation": -(q_value + 1),
        "vacuum_functional_descends": False,
        "spectrum_O": [2, -1, -1],
    }


def hecke_panel(limit: int = 8):
    T, psi, C, phi = hecke_bases(limit)
    clebsch = []
    satake = []
    bulk = []
    C1 = C[1]
    for n in range(1, limit):
        rhs = add(C[n+1], C[n-1])
        clebsch.append({"n": n, "equal": mul(C1, C[n]) == rhs})
    for n in range(limit + 1):
        image = substitute_satake(C[n])
        satake.append({"n": n, "equal": image == sl2_character_as_zs(n),
                       "image": poly_json(image)})
    for n in range(2, limit):
        bulk.append({"n": n, "equal": mul(C1, phi[n]) == add(phi[n+1], phi[n-1])})
    boundary_rhs = add(phi[2], add(phi[0], shift_s(phi[0], -2)))
    return {
        "variables": {"q": "s^2", "X": "T_1", "normalized_generator": "X/s"},
        "T": [poly_json(x) for x in T],
        "Psi": [poly_json(x) for x in psi],
        "character_basis_C": [poly_json(x) for x in C],
        "radial_basis_Phi": [poly_json(x) for x in phi],
        "Clebsch_Gordan_recurrence": clebsch,
        "Satake_transform": satake,
        "radial_bulk_recurrence": bulk,
        "radial_boundary_equal": mul(C1, phi[1]) == boundary_rhs,
        "radial_boundary_coefficient": "(q+1)/q=1+s^-2",
        "moments_q2": [str(x) for x in dyck_moments(2, 12)],
        "finite_quotients": {
            "q1_degenerate_boundary": finite_quotient(1, limit),
            "q2_first_residue_size": finite_quotient(2, limit),
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(hecke_panel(), sort_keys=True, indent=2, default=str))
