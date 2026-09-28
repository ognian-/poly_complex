"""Exact certificates for the native octic's rank-24 correspondence sector.

The algebraicity argument is in theory295-correspondence.md.  These finite
checks do not implement resolution, Lefschetz (1,1), or cycle equations.
"""
from functools import lru_cache
from itertools import product

import sympy as q

BASELINE = "c4996fefc4a6a92a3be6655652651d16dc997d08"


def characters(length):
    return tuple(a for a in product(range(1, 8), repeat=length)
                 if sum(a) % 8 == 0)


@lru_cache(maxsize=1)
def domination_certificate():
    x, y, z, u, v, w, A, B, C, D, s, t = q.symbols(
        "x y z u v w A B C D s t")
    images = (A*w*x, A*w*y, C*z*w, B*z*u, B*z*v, D*z*w)
    X0, X1, X2, X3, X4, X5 = images
    pulled = X0**8+X1**8-X2**8+X3**8+X4**8-X5**8+s*X0**4*X1**4+t*X3**4*X4**4
    first = x**8+y**8+s*x**4*y**4-z**8
    second = u**8+v**8+t*u**4*v**4-w**8
    surface = A**8+B**8-C**8-D**8
    certificate = (A*w)**8*first+(B*z)**8*second+(z*w)**8*surface
    assert q.expand(pulled-certificate) == 0
    # The inverse on a generic target point has independent choices of A,B.
    return {"images": [str(a) for a in images], "containment_residual": 0,
            "generic_degree": 64, "generic_root_choices": [8, 8],
            "source_dimensions": [1, 1, 2],
            "not_a_global_morphism": True,
            "deck_generators": ["z -> zeta8*z, A -> zeta8*A",
                                "w -> zeta8*w, B -> zeta8*B"]}


@lru_cache(maxsize=1)
def group_annihilator():
    group = tuple(g for g in product(range(8), repeat=4)
                  if (2*(g[2]+g[3])-g[0]-g[1]) % 8 == 0)
    annihilator = tuple(a for a in product(range(8), repeat=4)
                        if all(sum(x*y for x, y in zip(a, g)) % 8 == 0
                               for g in group))
    expected = tuple(sorted(tuple(v % 8 for v in (-n, -n, 2*n, 2*n))
                            for n in range(8)))
    assert tuple(sorted(annihilator)) == expected
    assert len(group) == 512
    return {"group_order": len(group), "annihilator": list(expected),
            "rho_q_squared_minus_eigenspace": [a for a in expected if a[2] % 4 == 2]}


@lru_cache(maxsize=1)
def sector_character_audit():
    native = []
    for u, v, n in product(range(1, 8), range(1, 8), (1, 3, 5, 7)):
        alpha = (u, v, 2*n % 8, -n % 8, -n % 8, 2*n % 8)
        if sum(alpha) % 8 == 0:
            native.append(alpha)
    selected = sorted(a for a in native if a[0] == a[1])
    curve = characters(3)
    surface = characters(4)
    accepted = set(group_annihilator()["rho_q_squared_minus_eigenspace"])
    source = []
    for first, second in product(curve, repeat=2):
        if first[0] != first[1]:
            continue
        for beta in surface:
            if (second[0], second[1], beta[2], beta[3]) not in accepted:
                continue
            if (first[2]+beta[0]) % 8 or (second[2]+beta[1]) % 8:
                continue
            source.append((first, second, beta))
    lifted = [(a[:2]+((-a[0]-a[1]) % 8,), a[3:5]+((-a[3]-a[4]) % 8,),
               ((a[0]+a[1]) % 8, (a[3]+a[4]) % 8, a[2], a[5]))
              for a in selected]
    assert sorted(source) == sorted(lifted)
    surface_chars = sorted({a[2] for a in source})
    assert surface_chars == [(2, 2, 6, 6), (6, 6, 2, 2)]
    assert len(native) == 24 and len(selected) == 8
    assert all(sum(a) == 16 for a in surface_chars)
    return {"native_e_rank": 24, "diagonal_e_rank": 8,
            "native_characters": selected, "source_character_triples": source,
            "surface_characters": surface_chars,
            "surface_Hodge_types": [[1, 1], [1, 1]],
            "rational_surface_sector_rank": 2,
            "other_Kunneth_degrees_killed": True,
            "family_extension": "fixed finite geometric groups; character ranks constant in smooth proper families"}


@lru_cache(maxsize=1)
def full_e_sector_audit():
    """Drop p_diag, not any of e/deck constraints: the Tate receiver survives."""
    curve, surface = characters(3), characters(4)
    accepted = set(group_annihilator()["rho_q_squared_minus_eigenspace"])
    source = [(first, second, beta)
              for first, second in product(curve, repeat=2)
              for beta in surface
              if (second[0], second[1], beta[2], beta[3]) in accepted
              and (first[2]+beta[0]) % 8 == 0
              and (second[2]+beta[1]) % 8 == 0]
    target = sorted((first[0], first[1], beta[2], second[0], second[1], beta[3])
                    for first, second, beta in source)
    expected = sorted((u, v, 2*n % 8, -n % 8, -n % 8, 2*n % 8)
                      for u, v, n in product(range(1, 8), range(1, 8), (1, 3, 5, 7))
                      if (u+v+2*n) % 8 == 0)
    assert target == expected and len(source) == 24
    surface_chars = sorted({entry[2] for entry in source})
    assert surface_chars == [(2, 2, 6, 6), (6, 6, 2, 2)]
    assert any(first[0] != first[1] for first, _, _ in source)
    return {"native_e_rank": 24, "source_rank": 24,
            "target_characters": target, "source_character_triples": source,
            "surface_characters": surface_chars, "p_diag_required": False,
            "reason": "e and delta_t give B0=-2n,C0=D0=2n; the projective surface sum gives A0=-2n",
            "whole_e_pointwise_rational_algebraicity": True}


@lru_cache(maxsize=1)
def fermat_surface_lines():
    labels = list(product(range(8), repeat=2))
    gram = q.Matrix(64, 64, lambda j, k:
                    -6 if j == k else int(labels[j][0] == labels[k][0]
                                          or labels[j][1] == labels[k][1]))
    cosine = (1, 0, -1, 0)
    columns = q.Matrix(64, 2, lambda j, k:
                       q.Rational(cosine[(sum(labels[j])-k) % 4], 32))
    result = columns.T*gram*columns
    assert result == -q.eye(2)/4
    assert all(sum(columns[:, k]) == 0 for k in range(2))
    return {"lines": "L_ab: A=zeta8^a*C, B=zeta8^b*D",
            "line_count": 64, "line_self_intersection": -6,
            "basis_coefficients": [[str(columns[j, k]) for k in range(2)] for j in range(64)],
            "basis_formula": "D_k=(1/32) sum_ab cos(pi*(a+b-k)/2)*L_ab, k=0,1",
            "Gram": [[str(result[j, k]) for k in range(2)] for j in range(2)],
            "primitive": True, "rank": 2}


@lru_cache(maxsize=1)
def elliptic_quotients():
    x, z, v, W, c, s = q.symbols("x z v W c s")
    curve_poly = x**8+s*x**4+1
    # Clear denominators, then use the actual cyclic curve equation.
    first = q.together((x**4-x**-4)**2-((z**2/x)**8-2*s*(z**2/x)**4+s**2-4))
    numerator, denominator = q.fraction(first)
    first_remainder = q.rem(q.expand(numerator), z**8-curve_poly, z)
    assert q.expand(first_remainder) == 0
    dpoly = v**8-2*s*v**4+s**2-4
    qplus = v+c/v
    epoly = qplus**4-4*c*qplus**2+2*c**2-2*s
    residual = q.factor(dpoly/v**4-epoly)
    assert residual == -(c**4-s**2+4)/v**4
    pull_plus = q.cancel(q.diff(qplus, v)*v**2)
    pull_minus = q.cancel(q.diff(v-c/v, v)*v**2)
    assert pull_plus == v**2-c and pull_minus == v**2+c
    B, C = -4*c, 2*c**2-2*s
    I, J = q.expand(12*C+B**2), q.expand(72*B*C-2*B**3)
    jinvariant = q.cancel(6912*I**3/(4*I**3-J**2))
    assert q.cancel(jinvariant.subs(s, 0)) == 8000
    return {"cyclic_curve": "z^8=x^8+s*x^4+1", "genus": 21,
            "degree8_quotient": {"v": "z^2/x", "W": "x^4-x^-4",
                                   "equation": "W^2=v^8-2*s*v^4+s^2-4", "genus": 3},
            "elliptic_quotient": {"q": "v+c/v", "Z": "W/v^2", "root_guard": "c^4=s^2-4; c != 0",
                                    "equation": "Z^2=q^4-4*c*q^2+2*c^2-2*s", "degree": 2},
            "second_quotient": "q_minus=v-c/v; E_minus -> E_plus by q_plus=i*q_minus, Z_plus=Z_minus",
            "differential_pullbacks": [str(pull_plus)+"*dv/W", str(pull_minus)+"*dv/W"],
            "Prym_isogeny": "P_s ~ E_s x E_s, via the two explicit degree-two quotients",
            "j_invariant": str(jinvariant), "j_at_zero": 8000,
            "CM_or_isogeny_calibration_proved": False}


def receipt():
    return {"schema": "Theory295Correspondence-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local geometric proof with exact finite certificates; not formal verification",
            "domination": domination_certificate(), "group": group_annihilator(),
            "sector": sector_character_audit(), "full_e_sector": full_e_sector_audit(),
            "surface_lines": fermat_surface_lines(),
            "elliptic_geometry": elliptic_quotients(),
            "theorem": "Every rational (2,2) class in im(e) on every smooth X_s,t is algebraic over C",
            "scope": "entire rank24 e-sector; rank8 elliptic refinement; (s^2-4)(t^2-4) != 0",
            "cycle_authority": "existential signed rational cycles from divisor classes plus resolved graph and exceptional corrections",
            "explicit_cycle_equations_algorithm": False,
            "relative_family_of_cycles_on_marked_branch": False,
            "compact_integral_Pham_matrix": False,
            "nonclaims": ["primitive Hodge classes outside the e-sector", "effective or integral cycles", "general Hodge conjecture",
                          "graph-transpose composite equals degree64", "degree6 isogeny calibration for k=1"]}
