"""Native anchor homotopies, pointed singular product homotopy and PF pole.

All word operations use the actual infinite Laurent Cech cone.  The written
proof establishes all arities; bounded tests do not promote analytic claims.
No regulator forcing value, global singular enhancement or automatic atlas
promotion is produced.  Polynomial simplex calculations use exact rationals.
"""
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import json

import theory328_hodge as parent

native = parent.native
BASELINE = "57bdceed7c490a302806eb0b39db406251657984"
BLIND_FREEZE_COMMIT = "29290e6a6"
SCHEMA = "Theory329NativeHodgeInput-v1"


def anchor_homotopy(word, gauge=Q(1, 2)):
    """T=-(Hbar tensor Rhat) Delta, degree zero; includes tensor Koszul sign."""
    out = {}
    for cut in range(1, len(word)):
        left, right = word[:cut], word[cut:]
        sign = -native.koszul(native.word_degree(left))
        out = native.add(out, *({(a, b): sign*c*d}
            for a, c in native.bar_homotopy(left, gauge).items()
            for b, d in parent.native_log_transfer(right, gauge).items()))
    return out


def anchor_ternary(word, gauge=Q(1, 2)):
    """S=(Hbar tensor Hbar tensor Rhat) Delta^3, degree minus one."""
    out = {}
    for i in range(1, len(word)-1):
        for j in range(i+1, len(word)):
            a, b, c = word[:i], word[i:j], word[j:]
            sign = native.koszul(native.word_degree(b))
            out = native.add(out, *({(x, y, z): sign*u*v*w}
                for x, u in native.bar_homotopy(a, gauge).items()
                for y, v in native.bar_homotopy(b, gauge).items()
                for z, w in parent.native_log_transfer(c, gauge).items()))
    return out


def tensor_d(vector):
    out = {}
    for words, coefficient in vector.items():
        prefix = 0
        for index, word in enumerate(words):
            for image, c in native.bar_d(word).items():
                key = words[:index]+(image,)+words[index+1:]
                out = native.add(out, {key: coefficient*c*native.koszul(prefix)})
            prefix += native.word_degree(word)
    return out


def identity_prefix(word, gauge=Q(1, 2)):
    out = {}
    for cut in range(1, len(word)):
        left, right = word[:cut], word[cut:]
        for image, c in parent.native_log_transfer(right, gauge).items():
            out = native.add(out, {(left, image): native.koszul(native.word_degree(left))*c})
    return out


def anchor_defect(word, gauge=Q(1, 2)):
    return native.add(native.coproduct(parent.native_log_transfer(word, gauge)),
                      native.scale(identity_prefix(word, gauge), -1))


def anchor_boundary(word, gauge=Q(1, 2)):
    return native.add(tensor_d(anchor_homotopy(word, gauge)),
        native.scale(native.extend(native.bar_d(word),
                     lambda w: anchor_homotopy(w, gauge)), -1))


def ternary_faces(word, gauge=Q(1, 2)):
    """(Delta tensor 1)T-(1 tensor Delta)T-(1 tensor T)Delta."""
    out = {}
    for (left, right), c in anchor_homotopy(word, gauge).items():
        for i in range(1, len(left)):
            out = native.add(out, {(left[:i], left[i:], right): c})
        for i in range(1, len(right)):
            out = native.add(out, {(left, right[:i], right[i:]): -c})
    for i in range(1, len(word)):
        for (left, right), c in anchor_homotopy(word[i:], gauge).items():
            out = native.add(out, {(word[:i], left, right): -c})
    return out


def ternary_boundary(word, gauge=Q(1, 2)):
    return native.add(tensor_d(anchor_ternary(word, gauge)),
        native.extend(native.bar_d(word), lambda w: anchor_ternary(w, gauge)))


def anchor_checks(max_arity=3, gauge=Q(1, 2)):
    if type(max_arity) is not int or not 1 <= max_arity <= 4:
        raise ValueError("literal companion arity in 1..4 required")
    q = Q(gauge)
    alphabet = (("f0", 0), ("fi", 0), ("g", 0), ("c0", 0),
                ("ci", 0), ("b", -1), ("a0", 0), ("ai", -2))
    checked = nonzero_t = nonzero_s = 0
    for n in range(1, max_arity+1):
        words = product(alphabet, repeat=n) if n <= 3 else (
            tuple(alphabet[(i+j*k) % len(alphabet)] for j in range(n))
            for i in range(8) for k in range(8))
        for word in words:
            assert anchor_boundary(word, q) == anchor_defect(word, q)
            assert ternary_boundary(word, q) == ternary_faces(word, q)
            nonzero_t += bool(anchor_homotopy(word, q))
            nonzero_s += bool(anchor_ternary(word, q))
            checked += 1
    large = (("f0", 10001), ("g", -10003), ("c0", 0))
    assert anchor_boundary(large, q) == anchor_defect(large, q)
    assert ternary_boundary(large, q) == ternary_faces(large, q)
    hostile = (("f0", 1), ("c0", 0))
    assert anchor_defect(hostile, q)
    assert anchor_boundary(hostile, q) == anchor_defect(hostile, q)
    return {"receiver": "actual infinite Laurent Cech relative cone",
            "gauge": str(q), "native_words_checked": checked+1,
            "exhaustive_through_arity": min(3, max_arity),
            "arity4_scope": "64 crossed words when requested",
            "nonzero_T_words": nonzero_t, "nonzero_S_words": nonzero_s,
            "large_Laurent_exponents": [10001, -10003],
            "T_boundary_equals_actual_anchor_defect": True,
            "S_boundary_equals_actual_ternary_faces": True,
            "strict_identity_prefix_claim": False,
            "old_W_obstruction_removed": False,
            "full_singular_Tate_comparison_constructed": False,
            "all_arity_authority": "native finite-series SDR and written tensor differential proof"}


def poly_add(*values):
    out = {}
    for value in values:
        for exponent, c in value.items():
            out[exponent] = out.get(exponent, Q(0))+c
    return {e: c for e, c in out.items() if c}


def poly_scale(value, coefficient):
    return {e: coefficient*c for e, c in value.items() if coefficient*c}


def poly_mul(left, right):
    out = {}
    for a, c in left.items():
        for b, d in right.items():
            exponent = tuple(x+y for x, y in zip(a, b))
            out = poly_add(out, {exponent: c*d})
    return out


@dataclass(frozen=True)
class Form:
    """Homogeneous sparse polynomial form; zero retains its formal degree."""
    dimension: int
    degree: int
    terms: dict


def form_add(*values):
    if not values:
        raise ValueError("at least one typed form required")
    n, degree = values[0].dimension, values[0].degree
    if any((v.dimension, v.degree) != (n, degree) for v in values):
        raise ValueError("homogeneous form types must match")
    out = {}
    for value in values:
        for axes, polynomial in value.terms.items():
            out[axes] = poly_add(out.get(axes, {}), polynomial)
    return Form(n, degree, {a: p for a, p in out.items() if p})


def form_scale(value, coefficient):
    return Form(value.dimension, value.degree,
                {axes: poly_scale(p, coefficient) for axes, p in value.terms.items()
                 if coefficient and p})


def monomial_form(n, exponent, axes=(), coefficient=Q(1)):
    if type(n) is not int or not 1 <= n <= 2:
        raise ValueError("native polynomial companion dimension1 or2 required")
    if len(exponent) != n or any(type(k) is not int or k < 0 for k in exponent):
        raise ValueError("nonnegative literal polynomial exponents required")
    if tuple(sorted(set(axes))) != tuple(axes) or any(not 0 <= a < n for a in axes):
        raise ValueError("ordered distinct differential axes required")
    return Form(n, len(axes), {tuple(axes): {tuple(exponent): Q(coefficient)}} if coefficient else {})


def exterior_sign(left, right):
    return -1 if sum(a > b for a in left for b in right) % 2 else 1


def wedge(left, right):
    if left.dimension != right.dimension:
        raise ValueError("same polynomial carrier required")
    terms = {}
    for a, p in left.terms.items():
        for b, q in right.terms.items():
            if set(a) & set(b):
                continue
            key = tuple(sorted(a+b))
            terms[key] = poly_add(terms.get(key, {}),
                         poly_scale(poly_mul(p, q), exterior_sign(a, b)))
    return Form(left.dimension, left.degree+right.degree, {a:p for a,p in terms.items() if p})


def de_rham(value):
    terms = {}
    for axes, p in value.terms.items():
        for e, c in p.items():
            for j, power in enumerate(e):
                if not power or j in axes:
                    continue
                target_e = tuple(k-int(i == j) for i, k in enumerate(e))
                target_axes = tuple(sorted((j,)+axes))
                sign = exterior_sign((j,), axes)
                terms[target_axes] = poly_add(terms.get(target_axes, {}),
                                              {target_e: c*power*sign})
    return Form(value.dimension, value.degree+1, terms)


def radial_h(value):
    """Poincare contraction to the fixed vertex0, exact on every monomial."""
    terms = {}
    for axes, polynomial in value.terms.items():
        for exponent, c in polynomial.items():
            denominator = sum(exponent)+value.degree
            for j, axis in enumerate(axes):
                target_e = tuple(k+int(i == axis) for i, k in enumerate(exponent))
                target_axes = axes[:j]+axes[j+1:]
                terms[target_axes] = poly_add(terms.get(target_axes, {}),
                    {target_e: c*Q((-1)**j, denominator)})
    return Form(value.dimension, value.degree-1, terms)


def vertex_projection(value):
    c = value.terms.get((), {}).get((0,)*value.dimension, Q(0)) if value.degree == 0 else Q(0)
    return Form(value.dimension, value.degree, {(): {(0,)*value.dimension: c}} if c else {})


def simplex_vertices(n):
    return ((Q(0),)*n,)+tuple(tuple(Q(i == j) for i in range(n)) for j in range(n))


def face_integral(value, face):
    """Actual affine singular-simplex pullback, not a fitted class scalar."""
    k, n = len(face)-1, value.dimension
    if k != value.degree:
        return Q(0)
    vertices = simplex_vertices(n)
    start = vertices[face[0]]
    derivatives = tuple(tuple(vertices[face[j+1]][i]-start[i] for j in range(k))
                        for i in range(n))
    coordinate = []
    for i in range(n):
        p = {(0,)*k: start[i]} if start[i] else {}
        for j in range(k):
            if derivatives[i][j]:
                e = tuple(int(l == j) for l in range(k))
                p = poly_add(p, {e: derivatives[i][j]})
        coordinate.append(p)
    total = Q(0)
    for axes, p in value.terms.items():
        if k == 0:
            determinant = Q(1)
        elif k == 1:
            determinant = derivatives[axes[0]][0]
        elif k == 2:
            determinant = (derivatives[axes[0]][0]*derivatives[axes[1]][1]
                          -derivatives[axes[0]][1]*derivatives[axes[1]][0])
        else:
            raise ValueError("simplex companion dimension at most2")
        for exponent, coefficient in p.items():
            substituted = {(0,)*k: Q(1)}
            for i, power in enumerate(exponent):
                for _ in range(power):
                    substituted = poly_mul(substituted, coordinate[i])
            for e, c in substituted.items():
                volume = Q(1, factorial(k+sum(e)))
                for power in e:
                    volume *= factorial(power)
                total += coefficient*c*determinant*volume
    return total


def integration(value):
    if value.degree < 0 or value.degree > value.dimension:
        return {}
    return {face: c for face in combinations(range(value.dimension+1), value.degree+1)
            if (c := face_integral(value, face))}


def cochain_delta(vector, degree, n):
    if degree < 0 or degree >= n:
        return {}
    return {face: c for face in combinations(range(n+1), degree+2)
            if (c := sum((-1)**j*vector.get(face[:j]+face[j+1:], Q(0))
                         for j in range(len(face))))}


def aw_cup(left, degree_left, right, degree_right, n):
    degree = degree_left+degree_right
    if min(degree_left, degree_right) < 0 or degree > n:
        return {}
    return {face: c for face in combinations(range(n+1), degree+1)
            if (c := left.get(face[:degree_left+1], Q(0))
                     *right.get(face[degree_left:], Q(0)))}


def integration_defect(alpha, beta):
    return native.add(integration(wedge(alpha, beta)), native.scale(
        aw_cup(integration(alpha), alpha.degree, integration(beta), beta.degree,
               alpha.dimension), -1))


def integration_homotopy(alpha, beta):
    """K=E(h alpha,beta), degree minus one; fixed pointed radial receiver."""
    return integration_defect(radial_h(alpha), beta)


def integration_boundary(alpha, beta):
    n, p, q = alpha.dimension, alpha.degree, beta.degree
    return native.add(cochain_delta(integration_homotopy(alpha, beta), p+q-1, n),
          integration_homotopy(de_rham(alpha), beta),
          native.scale(integration_homotopy(alpha, de_rham(beta)), (-1)**p))


def polynomial_forms(n, max_degree=2):
    exponents = tuple(e for e in product(range(max_degree+1), repeat=n) if sum(e) <= max_degree)
    return tuple(monomial_form(n, e, axes) for p in range(n+1)
                 for axes in combinations(range(n), p) for e in exponents)


def integration_checks(polynomial_degree=2):
    if type(polynomial_degree) is not int or not 0 <= polynomial_degree <= 3:
        raise ValueError("literal polynomial companion degree in 0..3 required")
    receipts = []
    for n in (1, 2):
        forms = polynomial_forms(n, polynomial_degree)
        checked = 0
        degree_pairs = set()
        for alpha in forms:
            assert form_add(de_rham(radial_h(alpha)), radial_h(de_rham(alpha))) == form_add(
                alpha, form_scale(vertex_projection(alpha), -1))
            assert integration(de_rham(alpha)) == cochain_delta(integration(alpha), alpha.degree, n)
            for beta in forms:
                assert integration_boundary(alpha, beta) == integration_defect(alpha, beta)
                degree_pairs.add((alpha.degree, beta.degree))
                checked += 1
        receipts.append({"simplex_dimension": n, "monomial_forms": len(forms),
                         "all_degree_combinations": [list(x) for x in sorted(degree_pairs)],
                         "bilinear_pairs_checked": checked})
    one = monomial_form(1, (0,), (0,))
    t = monomial_form(1, (1,))
    assert integration_homotopy(one, one) == {(0, 1): Q(1, 2)}
    assert integration_defect(t, one) == {(0, 1): Q(1, 2)}
    xdy = monomial_form(2, (1, 0), (1,))
    dx = monomial_form(2, (0, 0), (0,))
    area = monomial_form(2, (0, 0), (0, 1))
    # Independent hand-derived ordered/radial double integrals.
    assert integration_homotopy(xdy, dx) == {(1, 2): Q(-1, 12)}
    assert integration_homotopy(dx, area) == {(0, 1, 2): Q(1, 6)}
    assert integration_homotopy(area, dx) == {(0, 1, 2): Q(-1, 12)}
    return {"receiver": "pointed star-shaped de Rham forms to actual smooth singular cochains",
            "companion": "standard interval/triangle affine faces with exact polynomial integrals",
            "polynomial_degree": polynomial_degree, "receipts": receipts,
            "complete_chain_identity": "delta K+K(d alpha,beta)+(-1)^p K(alpha,d beta)=I(alpha wedge beta)-Ialpha cup Ibeta",
            "interval_ordered_double_integral": "1/2",
            "triangle_radial_edge_xdy_dx": "-1/12",
            "triangle_dx_area": "1/6", "triangle_area_dx": "-1/12",
            "source_cochain_identity_authority": "written contraction/Stokes/AW proof on every smooth simplex",
            "canonical_face_local_or_global_patching_claimed": False,
            "all_arity_A_infinity_comparison_constructed": False}


def pf_coefficients(a):
    """Polynomial symmetric-square operator, ordered D^0,D^1,D^2,D^3."""
    r = a*(1-a)
    return a-Q(1, 2), 1-7*a+7*a*a, 3*r*(1-2*a), r*r


def legendre_reduction(a, x):
    """Coefficients relative to eta; both sides have the same dx/w factor."""
    if a in (0, 1) or x in (0, 1, a):
        raise ValueError("smooth Legendre point off branch/polar divisor required")
    F = x*(x-1)*(x-a)
    Fx = 3*x*x-2*(1+a)*x+a
    f = x*(x-1)/(2*(x-a))
    fx = (x*x-2*a*x+a)/(2*(x-a)**2)
    lhs = 3*a*(1-a)/(4*(x-a)**2)+(1-2*a)/(2*(x-a))-Q(1, 4)
    rhs = fx-f*Fx/(2*F)
    return lhs, rhs


def cut_primitive_over_i(a, s):
    """Coefficient of ds/i of the actual polynomial-operator primitive.

    It is a rational identity on the punctured D cut, NOT a forcing integral.
    """
    if a in (0, 1, -1) or not s:
        raise ValueError("punctured cut and nondegenerate parameter required")
    r = a*(1-a)
    v = (2*a-1)/r
    theta_over_i = (1-s*s)/(a*(a-1)**2*(a+1)*s*s)
    scalar = -v+Q(3, 2)*(s*s+2*a+1/(s*s))/(1-a*a)
    return r*r*scalar*theta_over_i


def cut_laurent_coefficients(a):
    if a in (0, 1, -1):
        raise ValueError("nondegenerate actual cut parameter required")
    r = a*(1-a)
    v = (2*a-1)/r
    t = r*r/(a*(a-1)**2*(a+1))
    c = Q(3, 2)/(1-a*a)
    c0 = -v+3*a/(1-a*a)
    return {-4: t*c, -2: t*(c0-c), 0: t*(c-c0), 2: -t*c}


def pf_checks():
    checked = 0
    for a in (Q(-3, 2), Q(2), Q(3), Q(2, 3)):
        r, rp = a*(1-a), 1-2*a
        u, v = 1/(4*r), (2*a-1)/r
        up, vp = -rp/(4*r*r), (2*r-(2*a-1)*rp)/(r*r)
        c0, c1, c2, c3 = pf_coefficients(a)
        assert (c0, c1, c2, c3) == (
            -r*r*(2*up-4*u*v), -r*r*(4*u+vp-2*v*v), -3*r*r*v, r*r)
        for x in (Q(-2), Q(-1, 3), Q(3, 2), Q(7, 2)):
            if x in (0, 1, a):
                continue
            assert legendre_reduction(a, x)[0] == legendre_reduction(a, x)[1]
            checked += 1
        coefficients = cut_laurent_coefficients(a)
        assert coefficients[-4] == -3*a/(2*(a-1)*(a+1)**2)
        for s in (Q(-1, 2), Q(1, 3), Q(3, 4)):
            assert cut_primitive_over_i(a, s) == sum(c*s**power for power, c in coefficients.items())
    actual_a = parent.Gaussian(Q(-1), Q(1, 16))
    leading = -3*actual_a/(2*(actual_a-1)*(actual_a+1)**2)
    assert leading != parent.Gaussian()
    return {"receiver": "actual diagonal Legendre product/Kummer form and fixed D cut",
            "algebraic_reduction_points_checked": checked,
            "L2": "a(1-a)D^2+(1-2a)D-1/4",
            "L3": "a^2(1-a)^2 D^3+3a(1-a)(1-2a)D^2+(1-7a+7a^2)D+(a-1/2)",
            "meromorphic_native_primitive": "r^2 B; B=[-v+3/2((x1-a)^-1+(x2-a)^-1)](A1 eta2-A2 eta1)",
            "actual_D_cut_leading_term": "-3 i a/[2(a-1)(a+1)^2] s^-4 ds",
            "actual_sector_parameter_probe": ["-1", "1/16"],
            "leading_coefficient_over_i_probe": [str(leading.real), str(leading.imag)],
            "ordinary_boundary_integral_exists": False,
            "native_closed_period_transport": "actual local elliptic lambda2 satisfies L2; product/Kummer period ambiguity satisfies L3",
            "global_smooth_primitive_or_regulator_forcing_claimed": False,
            "normalized_Asakura_jet_or_numeric_bound_produced": False,
            "authority": "complete written rational-form/symmetric-square/pole proof; bounded companions only"}


def fixture(mode="relative"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
              "coefficient": "Q;geometric-period-extension-over-C",
              "authority": "native written proofs plus bounded exact companions; no automatic promotion"}
    if mode == "relative":
        return {**common, "receiver": "actual-infinite-Laurent-Cech-cone",
                "comparison": "J-anchor-chain-homotopy-and-ternary-coherence;not-strictification",
                "gauge": "1/2", "max_arity": 3, "periods": ["1", "2*pi*i"]}
    if mode == "integration":
        return {**common, "receiver": "pointed-star-shaped-smooth-singular-integration",
                "comparison": "first-product-homotopy;not-global-A-infinity",
                "basepoint": "fixed-origin0", "polynomial_degree": 2,
                "ordering": "standard-front-back-AW"}
    if mode == "regulator":
        return {**common, "receiver": "actual-Kummer-D-cut-meromorphic-PF-primitive",
                "parameter_sector": "0<|a+1|<1/8;Im(a)>0",
                "normalization": "raw-KLM-sign-Tate-period-gauge-retained",
                "output": "closed-period-transport-and-nonintegrable-boundary-pole;not-forcing"}
    raise ValueError("unknown literal mode")


def analysis(packet):
    if type(packet) is not dict:
        raise ValueError("literal native packet required")
    expected = fixture(packet.get("mode"))
    variable = {"gauge", "max_arity"} if packet["mode"] == "relative" else (
               {"polynomial_degree"} if packet["mode"] == "integration" else set())
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k not in variable):
        raise ValueError("changed native receiver, period, ordering or authority guard")
    if packet["mode"] == "relative":
        if type(packet["gauge"]) is not str:
            raise ValueError("canonical rational gauge string required")
        q = Q(packet["gauge"])
        if str(q) != packet["gauge"] or abs(q.numerator) > 64 or q.denominator > 64:
            raise ValueError("canonical bounded rational gauge required")
        result = anchor_checks(packet["max_arity"], q)
    elif packet["mode"] == "integration":
        result = integration_checks(packet["polynomial_degree"])
    else:
        result = pf_checks()
    return {"input": deepcopy(packet), "result": result,
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


def receive_packet(packet):
    try:
        return {"accepted": True, "analysis": analysis(packet)}
    except (ValueError, TypeError, ArithmeticError, AssertionError) as error:
        return {"accepted": False, "error": str(error), "automatic_promotions": 0}


def certificate():
    return {mode: analysis(fixture(mode)) for mode in ("relative", "integration", "regulator")}


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True))
