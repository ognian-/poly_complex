"""Literal c -> i*c transport through the changed degree-two isogeny.

The named native receiver and the Chow/class distinctions are proved in
theory319-hodge.md. Exact field checks do not prove the inherited geometry.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json

from sage.all import QQ, NumberField, PolynomialRing, matrix, vector, identity_matrix
import theory315_hodge as raw
import theory316_hodge as literal

SCHEMA = "Theory319NativeChangedIsogenyInput-v1"
RECEIVER = "native-octic-shared-fibre-c-to-ic-degree-two"
FIELDS = {"schema", "coefficient", "receiver", "old_map", "changed_map",
          "changed_sides", "combination"}


def changed_certificate():
    """Actual origin-preserving quotient by (0,0), not a same-j label."""
    S = PolynomialRing(QQ, "x"); x = S.gen()
    V = x + 8 + QQ(16)/(9*x); W = V.derivative()
    return {"field_modulus": [], "u": ["-7/9"],
            "x_numerator": raw.poly_coordinates(V.numerator(), QQ, 1),
            "x_denominator": raw.poly_coordinates(V.denominator(), QQ, 1),
            "y_numerator": raw.poly_coordinates(W.numerator(), QQ, 1),
            "y_denominator": raw.poly_coordinates(W.denominator(), QQ, 1),
            "target_coefficients": [["-16"], ["512/9"], ["0"]],
            "degree": 2, "differential_scalar": ["1"],
            "kernel_polynomial": [["0"], ["1"]]}


def fixture():
    return {"schema": SCHEMA, "coefficient": "Q", "receiver": RECEIVER,
            "old_map": raw.certificate("degree1-old"),
            "changed_map": changed_certificate(), "changed_sides": "both",
            "combination": ["1", "0"]}


@lru_cache(maxsize=1)
def _construction():
    R = PolynomialRing(QQ, "z")
    B = NumberField(R.gen()**4 + 1, "zeta319")
    zeta = B.gen(); ii = zeta**2; h = zeta-zeta**3
    P = PolynomialRing(B, "g"); polynomial = P.gen()**4-16*ii*h
    if not polynomial.is_irreducible():
        raise AssertionError("named degree-four cover changed")
    L = B.extension(polynomial, "gamma319")
    gamma = L.gen(); c = QQ(3)/8*gamma**2
    s = L(7*ii*h/4); cp = L(ii)*c; gp = (1-L(ii))*gamma
    if c**4 != s*s-4 or cp**4 != s*s-4 or s/c**2 != QQ(7)/9 or s/cp**2 != -QQ(7)/9:
        raise AssertionError("same-fibre changed-branch equations failed")
    if gamma**4 != QQ(64)/9*c*c or gp**4 != QQ(256)/9*cp*cp:
        raise AssertionError("changed combined-root normalization failed")
    if cp*cp == c*c:
        raise AssertionError("c -> i*c erroneously fixes its square")
    j = lambda u: 64*(5-3*u)**3/((1+u)**2*(1-u))
    old_j, changed_j = j(QQ(7)/9), j(-QQ(7)/9)
    if old_j != 1728 or changed_j != 287496:
        raise AssertionError("elliptic j-invariant audit failed")
    F = PolynomialRing(L, "v").fraction_field(); v = F.gen()
    Q = PolynomialRing(F, "W"); H = v**8-2*s*v**4+s*s-4
    A = Q.quotient(Q.gen()**2-H, "WH319"); W = A.gen()
    av, ai, ah = A(v), A(ii), A(h)

    def check_curve(point, cc):
        X, Y = point
        if Y*Y != X*(X*X+8*cc*X+8*(cc*cc+s)):
            raise AssertionError("literal native cubic identity failed")

    def channels(cc):
        answer = []
        for q in (av+cc/av, ai*(av-cc/av)):
            X = 2*(W/av**2+q*q)-4*cc; Y = 2*q*X
            check_curve((X, Y), cc); answer.append((X, Y))
        return answer

    def isogeny(point, cc, scale):
        X, Y = point; bb = 8*(cc*cc+s)
        return (scale**2*(X+8*cc+bb/X), scale**3*Y*(1-bb/X**2))

    def add(p, q, cc):
        X, Y = p; U, V = q
        if X == U:
            slope = (3*X*X+16*cc*X+8*(cc*cc+s))/(2*Y)
        else:
            slope = (V-Y)/(U-X)
        XX = slope*slope-8*cc-X-U
        return XX, -Y+slope*(X-XX)

    def translate_T(point, cc):
        X, Y = point; bb = 8*(cc*cc+s)
        return bb/X, -bb*Y/X**2

    old = channels(A(c)); changed = channels(A(cp))
    forward_scale, reverse_scale = (1-ai)/2, (1+ai)/2
    for point in old:
        image = isogeny(point, A(c), forward_scale)
        check_curve(image, A(cp))
        returned = isogeny(image, A(cp), reverse_scale)
        if returned != add(point, point, A(c)):
            raise AssertionError("dual degree-two composition is not [2]")
    transported = [isogeny(point, A(cp), reverse_scale) for point in changed]
    plus, minus = old
    difference = add(plus, (minus[0], -minus[1]), A(c))
    total = add(plus, minus, A(c))
    for actual, expected in zip(transported, (difference, total)):
        if actual != translate_T(expected, A(c)):
            raise AssertionError("literal changed-channel addition failed")
        if actual == expected:
            raise AssertionError("missing two-torsion translation hostile failed")

    def composite(point, cc, gg, degree):
        X, Y = point; x = X/cc
        if degree == 1:
            VV, WW, aa, pp = x, A(1), A(8), A(-QQ(64)/9)
        else:
            VV, WW = x+8+A(QQ(16)/9)/x, 1-A(QQ(16)/9)/x**2
            aa, pp = A(-16), A(-QQ(256)/9)
        D = VV+aa/3
        q = Y*WW/(cc*ah*gg*D)
        RR = cc*(D*D-pp)/(2*gg*gg*D)
        if RR*RR-q**4 != 1:
            raise AssertionError("literal quartic map identity failed")
        return q, RR

    for point, returned in zip(changed, transported):
        if composite(point, A(cp), A(gp), 2) != composite(returned, A(c), A(gamma), 1):
            raise AssertionError("changed raw isogeny composite differs from transported map")
    # Explicit holomorphic differentials give the signed channel matrix,
    # independently checked against the literal addition formulas above.
    differential_old = [v*v-c, L(ii)*(v*v+c)]
    differential_changed = [v*v-cp, L(ii)*(v*v+cp)]
    if [(1-L(ii))*x for x in differential_changed] != [differential_old[0]-differential_old[1],
                                                       differential_old[0]+differential_old[1]]:
        raise AssertionError("differential channel transport failed")
    J = matrix(QQ, [[0, -1], [1, 0]])
    U = identity_matrix(QQ, 2)-J
    if U.transpose()*U != 2*identity_matrix(QQ, 2) or U*U != -2*J:
        raise AssertionError("native signed channel quotient failed")
    return {"same_native_fibre": "s=t=7*i*sqrt(2)/4",
            "old_u": "7/9", "changed_u": "-7/9",
            "old_cubic_j": int(old_j), "changed_cubic_j": int(changed_j),
            "changed_c": "i*c", "changed_combined_root": "(1-i)*gamma",
            "coefficient_field": "B=Q(zeta8)", "channel_field": "K=B(c)",
            "map_field": "L=B(gamma), gamma^4=16*i*sqrt(2)",
            "c_to_ic_is_B_field_automorphism": False,
            "field_obstruction": "c^2=9*i*sqrt(2)/4 is in B, but (i*c)^2=-c^2",
            "literal_native_cubic_checks": 6,
            "literal_dual_composition_checks": 2,
            "literal_channel_addition_checks": 2,
            "literal_composite_checks": 2,
            "missing_translation_rejected": True,
            "channel_matrix_columns": [[1, 1], [-1, 1]],
            "curve_translation": "T=(0,0); psi f[ic,+]=f[c,+]-f[c,-]+T; psi f[ic,-]=f[c,+]+f[c,-]+T",
            "quartic_pointed_origin": {"q": "0", "R": "1"},
            "quartic_addition": ["e_new,+ = e_old,+ - e_old,-", "e_new,- = e_old,+ + e_old,-"],
            "Chow_four_channel_transport": True,
            "Chow_two_channel_reduction_asserted": False,
            "native_correspondence_degree": 64,
            "full_source_image_guard": "rank10836 entire invariant nonzero-pair receiver; Theory298",
            "Abel_Jacobi_of_codimension2_residual": "zero target: H^3 of smooth octic fourfold is zero",
            "original_Chow_generator_descent_asserted": False,
            "integral_saturation_asserted": False,
            "new_independent_Hodge_classes": 0,
            "automatic_promotions": 0}


def receive_packet(packet):
    literal._literal_budget(packet)
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact named changed-isogeny input fields required")
    if packet["schema"] != SCHEMA or packet["coefficient"] != "Q" or packet["receiver"] != RECEIVER:
        raise ValueError("named rational native changed-isogeny receiver required")
    checked = [raw.validate_map(packet[key]) for key in ("old_map", "changed_map")]
    if packet["old_map"] != raw.certificate("degree1-old") or packet["changed_map"] != changed_certificate():
        raise ValueError("literal old degree-one and changed degree-two adapters required")
    sides = packet["changed_sides"]
    if type(sides) is not str or sides not in ("left", "right", "both"):
        raise ValueError("changed_sides must be left, right, or both")
    values = packet["combination"]
    if type(values) is not list or len(values) != 2:
        raise ValueError("two canonical rational class coordinates required")
    v = vector(QQ, [raw.rational(x) for x in values])
    count = 2 if sides == "both" else 1
    J = matrix(QQ, [[0, -1], [1, 0]])
    action = (identity_matrix(QQ, 2)-J)**count
    gram = 4096*action.transpose()*action
    result = deepcopy(_construction())
    result.update({"schema": "Theory319NativeChangedIsogeny-v1",
                   "output_kind": "NativeOcticChangedIsogenyTransport",
                   "input": deepcopy(packet), "checked_raw_maps": checked,
                   "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
                   "native_class_action": [[str(x) for x in row] for row in action.rows()],
                   "selected_class_in_old_basis": [str(x) for x in action*v],
                   "inverse_class_action": [[str(x) for x in row] for row in action.inverse().rows()],
                   "marked_basis_determinant": str(action.det()),
                   "new_class_gram": [[str(x) for x in row] for row in gram.rows()],
                   "changed_map_degrees": [2 if sides in (side, "both") else 1 for side in ("left", "right")],
                   "Chow_expansion_of_new_C": {"left": "C++ - C-+", "right": "C++ - C+-",
                                                "both": "C++ - C+- - C-+ + C--"}[sides],
                   "minimal_nonzero_class_field": "K=B(c)",
                   "requested_class_representable_over_B": not any(v),
                   "requested_class_representable_over_K": True,
                   "geometry_authority": "written proof using actual elliptic Poincare correspondences and pinned native geometry; not kernel checked"})
    return result


def evidence():
    return receive_packet(fixture())
