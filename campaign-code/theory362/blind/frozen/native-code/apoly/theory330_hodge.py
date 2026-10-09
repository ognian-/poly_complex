"""Actual cut finite parts and changes of pointed singular product homotopy.

Stdlib exact companions. Written smooth/local proofs are in theory330-hodge.md.
No regulator normalization, global descent, or automatic promotion is emitted.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial
import json

import theory329_hodge as prior

Gaussian = prior.parent.Gaussian
Form = prior.Form
BASELINE = "02211a841a79365b8f6006e0e10470072aaa1857"
BLIND_FREEZE = "07a356ec8a173eb42709420ecea5ea987723e4f3"
SCHEMA = "Theory330NativeHodgeInput-v1"


def rational(value, limit=1024):
    if type(value) is not str:
        raise ValueError("canonical rational string required")
    result = Q(value)
    if str(result) != value or abs(result.numerator) > limit or result.denominator > limit:
        raise ValueError("canonical bounded rational required")
    return result


def gaussian(value):
    if type(value) is not list or len(value) != 2:
        raise ValueError("literal rational real/imag pair required")
    return Gaussian(*(rational(v) for v in value))


def gaussian_json(value):
    value = Gaussian.coerce(value)
    return [str(value.real), str(value.imag)]


def signed_power(value, exponent):
    return value**exponent if exponent >= 0 else 1/(value**(-exponent))


def cut_coefficients(a):
    """Exact coefficient of ds/i, powers -4,-2,0,2 on the actual D cut."""
    a = Gaussian.coerce(a)
    if a in (Gaussian(), Gaussian(Q(1)), Gaussian(Q(-1))):
        raise ValueError("nondegenerate cut parameter required")
    denominator = 2*(a-1)*(a+1)**2
    c4 = -3*a/denominator
    c2 = (-2*a*a+5*a-2)/denominator
    return {-4: c4, -2: c2, 0: -c2, 2: -c4}


def polar_primitive(a, s):
    """Coefficient of 1/i of P=-i(c[-4]/(3s^3)+c[-2]/s)."""
    if not s:
        raise ValueError("punctured coordinate required")
    c = cut_coefficients(a)
    return -c[-4]/(3*s**3)-c[-2]/s


def punctured_integral(a, epsilon):
    """Literal oriented integral over [-1,-eps] union [eps,1], divided by i."""
    if not 0 < epsilon < 1:
        raise ValueError("positive puncture less than one required")
    return sum(2*c*(1-signed_power(epsilon, power+1))/(power+1)
               for power, c in cut_coefficients(a).items())


def finite_part(a):
    c = cut_coefficients(a)
    return -2*c[-4]/3-2*c[-2]+2*c[0]+2*c[2]/3


def cut_analysis(a, epsilon, constant_jump=Gaussian()):
    """Prescribed symmetric finite part plus a declared *actual* constant jump."""
    c = cut_coefficients(a)
    divergences = 2*c[-4]/(3*epsilon**3)+2*c[-2]/epsilon
    residual = punctured_integral(a, epsilon)-divergences
    tail = 2*c[0]*epsilon+2*c[2]*epsilon**3/3
    assert residual+tail == finite_part(a)
    assert finite_part(a) == 4*(a-1)/(a+1)**2
    # Globally subtracting the polar primitive also changes endpoint values.
    regular_integral = 2*c[0]+2*c[2]/3
    assert regular_integral+polar_primitive(a, Q(1))-polar_primitive(a, Q(-1)) == finite_part(a)
    actual = Gaussian(Q(0), Q(1))*finite_part(a)
    return {
        "laurent_coefficients_over_i": {str(p): gaussian_json(v) for p,v in c.items()},
        "polar_primitive_over_i": "-c[-4]/(3*s^3)-c[-2]/s",
        "principal_part_has_logarithmic_residue": False,
        "punctured_integral_over_i": gaussian_json(punctured_integral(a, epsilon)),
        "subtracted_divergences_over_i": gaussian_json(divergences),
        "finite_epsilon_residual_over_i": gaussian_json(residual),
        "vanishing_tail_over_i": gaussian_json(tail),
        "prescribed_finite_part_over_i": gaussian_json(finite_part(a)),
        "prescribed_finite_part": gaussian_json(actual),
        "closed_formula_over_i": "4*(a-1)/(a+1)^2",
        "declared_actual_constant_jump": gaussian_json(constant_jump),
        "corrected_integral_with_independent_side_constants": gaussian_json(actual+constant_jump),
        "cutoff_independence": "same polar germ and matched side constants; cutoff vanishes at endpoints",
        "ordinary_unsubtracted_integral_exists": False,
        "ambient_smooth_primitive_constructed": False,
        "moving_boundary_forcing_constructed": False,
        "raw_to_Asakura_F2_Tate_gauge_normalization": False,
        "center_uniform_bound_or_regulator_nonvanishing": False,
    }


def form(n, exponent, axes=(), coefficient=Q(1)):
    if type(n) is not int or not 1 <= n <= 3:
        raise ValueError("companion dimension in 1..3 required")
    if len(exponent) != n or any(type(k) is not int or k < 0 for k in exponent):
        raise ValueError("literal nonnegative exponents required")
    if tuple(sorted(set(axes))) != tuple(axes) or any(type(a) is not int or not 0 <= a < n for a in axes):
        raise ValueError("ordered distinct differential axes required")
    return Form(n, len(axes), {tuple(axes): {tuple(exponent): Q(coefficient)}} if coefficient else {})


def translate_polynomial(polynomial, point):
    """Literal substitution x_i -> x_i + point_i."""
    n = len(point)
    out = {}
    for exponent, coefficient in polynomial.items():
        for powers in product(*(range(e+1) for e in exponent)):
            c = coefficient
            for e, k, p in zip(exponent, powers, point):
                c *= comb(e, k)*p**(e-k)
            out = prior.poly_add(out, {tuple(powers): c})
    return out


def translated(value, point):
    if len(point) != value.dimension:
        raise ValueError("same-dimensional point required")
    return Form(value.dimension, value.degree,
                {axes: p for axes,poly in value.terms.items()
                 if (p := translate_polynomial(poly, point))})


def radial(value, point):
    """Actual affine radial contraction to point, via two exact translations."""
    return translated(prior.radial_h(translated(value, point)), tuple(-p for p in point))


def epsilon_form(value, point):
    c = sum(coefficient*product_value(exponent, point)
            for exponent, coefficient in value.terms.get((), {}).items()) if value.degree == 0 else Q(0)
    return Form(value.dimension, value.degree, {(): {(0,)*value.dimension: c}} if c else {})


def product_value(exponent, point):
    result = Q(1)
    for e, p in zip(exponent, point):
        result *= p**e
    return result


def determinant(matrix):
    n = len(matrix)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1,n))
               *product_value((1,)*n, tuple(matrix[i][p[i]] for i in range(n)))
               for p in permutations(range(n)))


def face_integral(value, face):
    """Exact affine pullback and factorial integral through the tetrahedron."""
    k, n = len(face)-1, value.dimension
    if k != value.degree:
        return Q(0)
    vertices = prior.simplex_vertices(n)
    start = vertices[face[0]]
    derivatives = tuple(tuple(vertices[face[j+1]][i]-start[i] for j in range(k)) for i in range(n))
    coordinate = []
    for i in range(n):
        poly = {(0,)*k: start[i]} if start[i] else {}
        for j in range(k):
            poly = prior.poly_add(poly, {tuple(int(l == j) for l in range(k)): derivatives[i][j]})
        coordinate.append(poly)
    total = Q(0)
    for axes, polynomial in value.terms.items():
        det = determinant(tuple(derivatives[axis] for axis in axes))
        for exponent, coefficient in polynomial.items():
            substituted = {(0,)*k: Q(1)}
            for i, power in enumerate(exponent):
                for _ in range(power):
                    substituted = prior.poly_mul(substituted, coordinate[i])
            for powers, c in substituted.items():
                total += coefficient*c*det*Q(product_value((1,)*k, tuple(factorial(p) for p in powers)),
                                             factorial(k+sum(powers)))
    return total


def integrate(value):
    if value.degree < 0 or value.degree > value.dimension:
        return {}
    return {face: c for face in combinations(range(value.dimension+1), value.degree+1)
            if (c := face_integral(value, face))}


def E(alpha, beta):
    return prior.native.add(integrate(prior.wedge(alpha,beta)), prior.native.scale(
        prior.aw_cup(integrate(alpha),alpha.degree,integrate(beta),beta.degree,alpha.dimension), -1))


def K(alpha, beta, point):
    return E(radial(alpha, point), beta)


def J(alpha, beta, p, q):
    hp = radial(alpha,p)
    difference = prior.form_add(radial(hp,q), prior.form_scale(radial(hp,p),-1))
    return E(prior.form_scale(difference,-1), beta)


def triangle_defect(alpha, beta, p, q, r):
    return prior.native.add(J(alpha,beta,p,q), J(alpha,beta,q,r),
                            prior.native.scale(J(alpha,beta,p,r),-1))


def N(alpha, beta, p, q, r):
    return triangle_defect(radial(alpha,p), beta, p,q,r)


def hom_boundary(operation, degree, alpha, beta):
    p, q, n = alpha.degree, beta.degree, alpha.dimension
    sign = -1 if degree % 2 else 1
    return prior.native.add(prior.cochain_delta(operation(alpha,beta), p+q+degree,n),
        prior.native.scale(operation(prior.de_rham(alpha),beta), -sign),
        prior.native.scale(operation(alpha,prior.de_rham(beta)), -sign*((-1)**p)))


def forms(n, polynomial_degree):
    return tuple(form(n,e,axes) for degree in range(n+1)
                 for axes in combinations(range(n),degree)
                 for e in product(range(polynomial_degree+1),repeat=n) if sum(e) <= polynomial_degree)


def comparison_checks(n, points, polynomial_degree):
    p,q,r = points
    basis = forms(n,polynomial_degree)
    counts = {"K": 0, "J": 0, "N": 0, "nonzero_J": 0, "nonzero_N": 0}
    for alpha in basis:
        for point in points:
            assert prior.form_add(prior.de_rham(radial(alpha,point)), radial(prior.de_rham(alpha),point)) == prior.form_add(
                alpha, prior.form_scale(epsilon_form(alpha,point),-1))
        assert integrate(prior.de_rham(alpha)) == prior.cochain_delta(integrate(alpha),alpha.degree,n)
        for beta in basis:
            for point in points:
                assert hom_boundary(lambda a,b: K(a,b,point),-1,alpha,beta) == E(alpha,beta)
                counts["K"] += 1
            assert hom_boundary(lambda a,b: J(a,b,p,q),-2,alpha,beta) == prior.native.add(K(alpha,beta,q),prior.native.scale(K(alpha,beta,p),-1))
            assert hom_boundary(lambda a,b: N(a,b,p,q,r),-3,alpha,beta) == triangle_defect(alpha,beta,p,q,r)
            counts["J"] += 1
            counts["N"] += 1
            counts["nonzero_J"] += bool(J(alpha,beta,p,q))
            counts["nonzero_N"] += bool(N(alpha,beta,p,q,r))
    return {"dimension": n, "polynomial_degree": polynomial_degree, "basis_forms": len(basis),
            "all_degree_pairs": [list(x) for x in product(range(n+1),repeat=2)], **counts,
            "K_chain_identity": True, "J_boundary_equals_Kq_minus_Kp": True,
            "N_boundary_equals_Jpq_plus_Jqr_minus_Jpr": True,
            "authority": "written smooth contraction/Hom differential proof; exact affine polynomial companions",
            "global_overlap_gluing": False, "all_arity_A_infinity": False,
            "arbitrary_naturality_support_W_Tate_comparison": False}


def source_polar_checks():
    rows = []
    for rank in range(2,9):
        sign = (-1)**(rank*(rank-1)//2)
        c = sign*((-1)**(rank-1))*rank**rank
        d = -sign*(rank-1)**(rank-1)
        delta = {(0,rank-1): Q(c), (rank,0): Q(d)}
        assert prior.poly_add(delta, {(rank,0): Q(-d)}) == {(0,rank-1): Q(c)}
        rows.append({"r": rank, "delta_t_coefficient": c, "delta_epsilon_coefficient": d,
                     "nonzero_intersection_witness": "t^(r-2)/Delta",
                     "right_representation": "t^-1*(1-d*epsilon^r/Delta)/c"})
    return {"paper": "2609.36509v1", "tex_sha256": "3bf3d60e6b1d2f5e83a5bb77da4cf5703616b2c2f5a2e05f258c94e18d0c5df7",
            "archive_sha256": "ad12fb53985d02597bc9814b81c9ad537b1417c1ebfe49d5e69e6c505cc5686a",
            "read_spans": ["100-310", "665-725", "1210-1235", "3370-3597"],
            "false_direct_sum": True, "extension_conclusion_repaired": True,
            "repair": "A intersection B=Q[epsilon,t], by gcd(t,Delta)=1; extend on A+B then S as Q-vector spaces",
            "canonical_polar_projection_or_regulator_transport": False, "rows": rows}


def fixture(mode="cut"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "blind_freeze": BLIND_FREEZE,
              "mode": mode, "automatic_promotions": 0,
              "authority": "native written proofs and exact companions; not global benchmark discharge"}
    if mode == "cut":
        return {**common, "receiver": "actual-Kummer-D-cut-fixed-s-coordinate",
                "parameter_sector": "0<|a+1|<1/8;Im(a)>0", "parameter": ["-1","1/16"],
                "epsilon": "1/16", "constant_jump": ["0","0"],
                "branch_orientation": "Theory328-negative-axis-branch-product-roots-Eold-orientation",
                "output": "prescribed-symmetric-finite-part-and-side-constant-ambiguity;not-regulator"}
    if mode == "comparison":
        return {**common, "receiver": "common-convex-Rn-smooth-forms-standard-oriented-simplex",
                "dimension": 3, "basepoints": [["0","0","0"],["1","0","0"],["0","1","0"]],
                "polynomial_degree": 1, "ordering": "standard-front-back-AW",
                "output": "basepoint-change-J-and-triple-comparison-N;not-global-gluing"}
    raise ValueError("unknown literal mode")


def analysis(packet):
    if type(packet) is not dict:
        raise ValueError("literal native packet required")
    expected = fixture(packet.get("mode"))
    variable = {"parameter","epsilon","constant_jump"} if packet["mode"] == "cut" else {"dimension","basepoints","polynomial_degree"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                          for k,v in expected.items() if k not in variable):
        raise ValueError("changed native receiver, authority, branch, order or output scope")
    if packet["mode"] == "cut":
        a, epsilon, jump = gaussian(packet["parameter"]), rational(packet["epsilon"]), gaussian(packet["constant_jump"])
        if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1,64):
            raise ValueError("actual upper-half punctured parameter sector required")
        if not 0 < epsilon <= Q(1,4):
            raise ValueError("companion puncture in (0,1/4] required")
        result = cut_analysis(a,epsilon,jump)
    else:
        n, degree = packet["dimension"], packet["polynomial_degree"]
        if type(n) is not int or not 1 <= n <= 3 or type(degree) is not int or not 0 <= degree <= 1:
            raise ValueError("bounded companion dimension1..3 and polynomial degree0..1 required")
        if type(packet["basepoints"]) is not list or len(packet["basepoints"]) != 3:
            raise ValueError("three literal ambient basepoints required")
        points = []
        for row in packet["basepoints"]:
            if type(row) is not list or len(row) != n:
                raise ValueError("same-dimensional literal basepoint rows required")
            p = tuple(rational(x,32) for x in row)
            if any(abs(x) > 4 for x in p):
                raise ValueError("bounded basepoint companion required")
            points.append(p)
        result = comparison_checks(n,points,degree)
    return {"input": deepcopy(packet), "result": result,
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


def receive_packet(packet):
    try:
        return {"accepted": True, "analysis": analysis(packet)}
    except (ValueError,TypeError,ArithmeticError,AssertionError) as error:
        return {"accepted": False, "error": str(error), "automatic_promotions": 0}


def certificate():
    return {"schema": "Theory330NativeHodgeEvidence-v1", "baseline": BASELINE,
            "blind_freeze": BLIND_FREEZE, "cut": analysis(fixture("cut")),
            "comparison": analysis(fixture("comparison")), "source": source_polar_checks(),
            "all_standing_hard_obligations_unchanged_open": True, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    rendered = json.dumps(certificate(),indent=2,sort_keys=True)+"\n"
    if args.output:
        with open(args.output,"w",encoding="utf-8") as stream:
            stream.write(rendered)
        print(json.dumps({"generated": args.output,"schema": "Theory330NativeHodgeEvidence-v1","automatic_promotions":0}))
    else:
        print(rendered,end="")
