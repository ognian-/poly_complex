"""Exact local companions for Theory296's geometric construction.

These checks certify polynomial identities and finite character counts only.
They do not implement Hilbert/Picard representability, resolution, or a native
cycle-equation algorithm. The mathematical proofs are in theory296-relative.md.
"""
from functools import lru_cache
from itertools import product

import sympy as q

BASELINE = "d4e7d57b680e3e63533b83b3830dd0bb9b1f069a"
UNITS = (1, 3, 5, 7)


def orbit(beta):
    if (not isinstance(beta, tuple) or len(beta) != 4
            or any(type(v) is not int or not 1 <= v <= 7 for v in beta)
            or sum(beta) % 8):
        raise ValueError("a primitive mod-eight surface character is required")
    return tuple(sorted({tuple(u*v % 8 for v in beta) for u in UNITS}))


def is_rational_tate(beta):
    return all(sum(a) == 16 for a in orbit(beta))


@lru_cache(maxsize=1)
def tate_projector_audit():
    surface = tuple(a for a in product(range(1, 8), repeat=4)
                    if sum(a) % 8 == 0)
    tate = tuple(a for a in surface if is_rational_tate(a))
    native = tuple(a for a in product(range(1, 8), repeat=6)
                   if sum(a) % 8 == 0)
    counts = {b: 0 for b in surface}
    excluded_zero_pair_sums = 0
    for a in native:
        beta = ((a[0]+a[1]) % 8, (a[3]+a[4]) % 8, a[2], a[5])
        if beta[0] == 0 or beta[1] == 0:
            excluded_zero_pair_sums += 1
        else:
            counts[beta] += 1
    assert set(counts.values()) == {36}
    assert len(surface) == 301 and len(tate) == 175
    assert sum(counts[b] for b in tate) == 6300
    assert len(native) == 14707 and excluded_zero_pair_sums == 3871
    old_surface = ((2, 2, 6, 6), (6, 6, 2, 2))
    assert all(b in tate for b in old_surface)
    remaining = set(surface)
    orbit_rows = []
    while remaining:
        b = min(remaining)
        ob = orbit(b)
        orbit_rows.append({"representative": b, "orbit": ob,
                           "Tate": is_rational_tate(b),
                           "native_rank": 36*len(ob),
                           "surface_hodge_types": [(3-sum(a)//8, sum(a)//8-1)
                                                   for a in ob]})
        remaining.difference_update(ob)
    return {"group_order": 512, "surface_primitive_rank": 301,
            "surface_rational_Tate_rank": 175, "native_Tate_receiver_rank": 6300,
            "native_nonTate_nonzero_pair_rank": 4536,
            "native_zero_pair_sum_rank_not_adjudicated": 3871,
            "native_primitive_total": 14707,
            "native_rank_per_surface_character": 36,
            "old_e_containing_projector_rank": 72,
            "old_e_rank": 24, "orbits": orbit_rows,
            "authority": "exhaustive finite counts; geometric continuation is a separate proof"}


@lru_cache(maxsize=1)
def elliptic_certificates():
    x, y, X, Y, c, s, omega, u = q.symbols("x y X Y c s omega u")
    a, b = -4*c, 2*c*c-2*s
    U = 2*(y+x*x)+a
    V = 2*x*U
    quartic_residual = q.rem(q.expand(V*V-U*(U*U-2*a*U+a*a-4*b)),
                             y*y-(x**4+a*x*x+b), y)
    assert q.expand(quartic_residual) == 0
    A, B = 8*c, 8*(c*c+s)
    f = X*(X*X+A*X+B)
    xp = X+A+B/X
    yp = Y*(1-B/X**2)
    isogeny_residual = q.together(yp**2-xp*(xp*xp-2*A*xp+A*A-4*B))
    numerator = q.fraction(isogeny_residual)[0]
    assert q.expand(q.rem(numerator, Y*Y-f, Y)) == 0
    # X'=omega^2*X_new, Y'=omega^3*Y_new, omega^2=-2.
    assert q.expand((A*A-4*B)/4-8*(c*c-s)) == 0
    assert q.cancel(q.diff(xp, X)/(1-B/X**2)) == 1
    alpha = omega-2
    conjugate = -omega-2
    assert q.rem(q.expand(alpha*conjugate-6), omega*omega+2, omega) == 0
    kappa = (1-2*omega)/3
    assert q.rem(q.expand(alpha-kappa*conjugate), omega*omega+2, omega) == 0
    # Reconstruct the elliptic Gauss-Manin equation directly, not via j.
    cubic = x**3+8*x*x+8*(1+u)*x
    ca, cb, r0, r1, r2 = q.symbols("ca cb r0 r1 r2")
    variables = (ca, cb, r0, r1, r2)
    R = r0+r1*x+r2*x*x
    rows, exact_forms = [], []
    for N in (-4*x, -4*x*x):
        polynomial = q.Poly(N-(ca+cb*x)*cubic
                             -(q.diff(R, x)*cubic-R*q.diff(cubic, x)/2), x)
        sol = q.solve(polynomial.all_coeffs(), variables)
        rows.append([q.factor(sol[ca]), q.factor(sol[cb])])
        exact_forms.append(q.factor(R.subs(sol)))
        assert q.cancel(polynomial.as_expr().subs(sol)) == 0
    matrix = q.Matrix(rows)
    aa, bb, cc, dd = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
    P = q.factor(-aa-dd-q.diff(bb, u)/bb)
    Q = q.factor(-q.diff(aa, u)-bb*cc+aa*dd+aa*q.diff(bb, u)/bb)
    schwarzian_u = q.factor(2*Q-q.diff(P, u)-P*P/2)
    assert schwarzian_u == (3*u*u+13)/(8*(u-1)**2*(u+1)**2)
    # s=2*u/sqrt(u^2-1), locally with a consistent branch.
    ssquared = 4*u*u/(u*u-1)
    s_prime_squared = 4/(u*u-1)**3
    schwarzian_s_of_u = (6-3*u*u)/(2*(u*u-1)**2)
    inherited_pullback = ((ssquared+11)/(2*(ssquared-4)**2)
                          * s_prime_squared+schwarzian_s_of_u)
    assert q.cancel(schwarzian_u-inherited_pullback) == 0
    j = 64*(5-3*u)**3/((1-u)*(1+u)**2)
    assert j.subs(u, 0) == 8000 and q.diff(j, u).subs(u, 0) == -22400
    return {"quartic_to_cubic": {"X": "2*(Z+q^2)-4*c", "Y": "2*q*X",
                                 "equation": "Y^2=X*(X^2+8*c*X+8*(c^2+s))",
                                 "containment_residual": 0,
                                 "differential": "dX/Y=dq/Z"},
            "literal_degree2_isogeny": {
                "X_new": "-(X+8*c+8*(c^2+s)/X)/2",
                "Y_new": "Y*(1-8*(c^2+s)/X^2)/omega^3",
                "receiver": "J_-s with the same c", "omega_squared": -2,
                "differential_multiplier": "omega", "containment_residual": 0},
            "origin_endomorphism": {"phi_squared": "[-2]",
                                     "alpha": "phi-[2]", "degree": 6,
                                     "kernel_cyclic_reason": "squarefree order six",
                                     "multiplier_ratio": str(kappa)},
            "elliptic_connection_u": [[str(v) for v in row] for row in rows],
            "exact_reduction_forms": [str(v) for v in exact_forms],
            "period_equation_P": str(P), "period_equation_Q": str(Q),
            "schwarzian_u": str(schwarzian_u),
            "inherited_schwarzian_identity_residual": 0,
            "j_at_origin": 8000, "j_u_derivative_at_origin": -22400,
            "exact_degree6_germ": "r(t)=((1-2*omega)/3)*r(s)",
            "explicit_native_cycle_column_comparison": False}


def relative_scope(base_dimension, algebraic_base, invariant_marking,
                   every_fiber_algebraic, require_finite_everywhere=False):
    """Validate the scope of the Hilbert-spread theorem, not its premises."""
    if type(base_dimension) is not int or base_dimension < 0:
        raise ValueError("nonnegative algebraic base dimension required")
    if any(type(value) is not bool for value in (
            algebraic_base, invariant_marking, every_fiber_algebraic,
            require_finite_everywhere)):
        raise ValueError("exact Boolean premises and finite-cover requirement required")
    if not algebraic_base or not invariant_marking or not every_fiber_algebraic:
        raise ValueError("algebraic base, invariant marking and algebraicity are premises")
    if require_finite_everywhere and base_dimension > 1:
        raise ValueError("the proof supplies alteration, not a finite global cover in this dimension")
    return {"base_dimension": base_dimension,
            "global_base_change": "finite surjective" if base_dimension <= 1
                                  else "projective generically finite alteration",
            "finite_after_dense_open": True, "signed_rational_flat_cycles": True,
            "single_effective_cycle_claimed": False,
            "algorithm_or_degree_bound": False,
            "premises_independently_verified_by_program": False}


def receipt():
    return {"schema": "Theory296Relative-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local mathematical proof and exact finite companions; not formal verification",
            "relative_curve": relative_scope(1, True, True, True, True),
            "relative_higher_base": relative_scope(2, True, True, True),
            "elliptic": elliptic_certificates(),
            "Tate_projector": tate_projector_audit(),
            "nonclaims": ["universal Hodge conjecture", "an effective native representative",
                          "uniform denominator or cover-degree bound", "integral Pham comparison",
                          "explicit native cycle equations or calibrated graph-cycle columns",
                          "automatic algebraization of arbitrary analytic bases",
                          "finite global cover in every base dimension"]}
