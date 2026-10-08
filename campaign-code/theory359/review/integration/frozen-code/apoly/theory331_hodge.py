"""Actual Kummer tubular jets/separator and finite pointed overlap descent.

Exact stdlib companions to the smooth/local proofs in theory331-hodge.md.
receive_packet is strict and raises on rejection; it never emits a guessed
regulator, general cover comparison, or automatic atlas promotion.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import json

import theory330_hodge as parent

Gaussian = parent.Gaussian
Form = parent.Form
BASELINE = "0a9383c1ad20cd315671ee4c04470e5b1becb870"
BLIND_PACKET_SHA256 = "3c7540fbeab2fed9a064458704f9e096b4c28ce0b8d1ef193b983ba09935bdba"
SCHEMA = "Theory331NativeHodgeInput-v1"
I = Gaussian(Q(0), Q(1))


def rational(value, limit=64):
    return parent.rational(value, limit)


def gaussian(value):
    if type(value) is not list or len(value) != 2:
        raise ValueError("literal rational real/imaginary pair required")
    return Gaussian(*(rational(x, 1024) for x in value))


def cochain_json(value):
    return [{"face": list(face), "value": str(c)} for face, c in sorted(value.items())]


def normal_coefficients(a):
    """beta_nu/i along nu=0, with every Laurent coefficient retained."""
    a = Gaussian.coerce(a)
    den = 4*(a-1)**2*(a+1)**3
    return {-5: -3*a**3/den,
            -3: -(2*a**4-2*a**3+8*a**2)/den,
            -1: -(7*a**3-4*a**2+7*a)/den,
            1: -(8*a**2-2*a+2)/den,
            3: -3*a/den}


def normal_literal(a, s):
    """Evaluate the actual product beta=r^2 B on partial_nu=partial_x1."""
    if not s or abs(s) >= 1:
        raise ValueError("punctured interior cut sample required")
    x, _, y, x2 = parent.prior.parent.lift_coordinates(a, s)
    r = a*(1-a)
    v = (2*a-1)/r
    multiplier = -v+Q(3, 2)*(1/(x-a)+1/(x2-a))
    f2 = x2*(x2-1)/(2*(x2-a))
    return -r*multiplier*f2*x/y


def tubular_analysis(a, matched_constant, drift):
    x0 = 1/a
    w1_squared = x0*(x0-1)*(x0-a)
    k_squared = a*(a-1)*(1-a*a)
    w1_times_k = I*(a-1)**2*(a+1)/a
    assert w1_squared != Gaussian() and k_squared != Gaussian()
    assert w1_squared*k_squared == w1_times_k**2
    coeff = normal_coefficients(a)
    for s in (Q(-1, 4), Q(-1, 16), Q(1, 16), Q(1, 4)):
        assert normal_literal(a, s) == I*sum(c*parent.signed_power(s, p)
                                           for p, c in coeff.items())
    assert coeff[-5] != Gaussian() and coeff[-1] != Gaussian()
    cut = parent.cut_coefficients(a)
    return {
        "native_chart": {"source": "actual product sheet, then local regular Kummer quotient",
                         "formula": "Psi(sigma,nu)=(x1=x(sigma)+nu,w2=w2(sigma)); x2 branch near a, w1 branch near 1/a",
                         "cut_in_chart": "sigma=s real, nu=0",
                         "x1_at_pole": parent.gaussian_json(x0),
                         "w1_at_pole_squared": parent.gaussian_json(w1_squared),
                         "w2_prime_at_zero_squared": parent.gaussian_json(k_squared),
                         "w1_at_pole_times_w2_prime": parent.gaussian_json(w1_times_k),
                         "holomorphic_Jacobian": "-w2_prime(sigma), nonzero after local shrink",
                         "effective_radius_computed": False,
                         "entire_cut_global_tube_claimed": False},
        "smooth_cut_extension": {"coordinates": "(s,t,u,v)=(Re sigma,Im sigma,Re nu,Im nu)",
                                 "formula": "rho(t,u,v)*pi_s^*(omega-d(chi(s)*(P(s)+C)))",
                                 "cutoff": "chi=1 near zero, support inside local chart; rho=1 near normal zero",
                                 "matched_constant": parent.gaussian_json(matched_constant),
                                 "core_coefficient_ds": {str(p): parent.gaussian_json(I*cut[p]) for p in (0, 2)},
                                 "smooth_order_zero_current_on_actual_tube": True,
                                 "ambient_beta_regularized": False},
        "extension_nonuniqueness": {"added_form": "drift*u*ds (locally; with a compact cutoff if required)",
                                   "drift": parent.gaussian_json(drift),
                                   "cut_pullback": ["0", "0"],
                                   "exterior_derivative_du_wedge_ds_at_zero": parent.gaussian_json(drift),
                                   "canonical_extension_claimed": False},
        "ambient_separator": {"normal_coefficient_over_i": {str(p): parent.gaussian_json(c) for p, c in coeff.items()},
                              "normal_laurent_residue_not_Poincare_residue": parent.gaussian_json(I*coeff[-1]),
                              "d_beta_sigma_minus6_dsigma_wedge_dnu": parent.gaussian_json(-5*I*coeff[-5]),
                              "dnu_derivative_of_beta_sigma_pole_order_at_most": 4,
                              "any_scalar_exact_correction_can_make_beta_smooth": False,
                              "scope": "actual local meromorphic beta; d(beta-dQ)=d beta on punctured chart",
                              "arbitrary_nonexact_correction_or_regulator_impossible": False},
        "prescribed_cut_finite_part": parent.gaussian_json(I*parent.finite_part(a)),
        "global_moving_boundary_KLM_Tate_F2_normalization": False,
        "standing_hard_gate_discharged": False,
    }


def form_packet(value):
    return {"degree": value.degree,
            "terms": [{"axes": list(axes), "exponent": list(e), "coefficient": str(c)}
                      for axes, poly in sorted(value.terms.items()) for e, c in sorted(poly.items())]}


def parse_form(packet, n):
    if type(packet) is not dict or set(packet) != {"degree", "terms"}:
        raise ValueError("literal degree/terms form required")
    degree, rows = packet["degree"], packet["terms"]
    if type(degree) is not int or not 0 <= degree <= n or type(rows) is not list or len(rows) > 32:
        raise ValueError("native homogeneous form and at most32 terms required")
    out, seen = {}, set()
    for row in rows:
        if type(row) is not dict or set(row) != {"axes", "exponent", "coefficient"}:
            raise ValueError("literal sparse monomial row required")
        axes, exponent = row["axes"], row["exponent"]
        if (type(axes) is not list or len(axes) != degree
                or any(type(x) is not int or not 0 <= x < n for x in axes)
                or axes != sorted(set(axes))):
            raise ValueError("ordered degree-correct differential axes required")
        if (type(exponent) is not list or len(exponent) != n
                or any(type(x) is not int or x < 0 for x in exponent) or sum(exponent) > 2):
            raise ValueError("same-dimensional exponents of total degree at most2 required")
        key = (tuple(axes), tuple(exponent))
        c = rational(row["coefficient"])
        if not c or key in seen:
            raise ValueError("nonzero unique canonical monomial required")
        seen.add(key)
        out.setdefault(key[0], {})[key[1]] = c
    return Form(n, degree, out)


def point(row, n):
    if type(row) is not list or len(row) != n:
        raise ValueError("same-dimensional literal point required")
    result = tuple(rational(x) for x in row)
    if any(abs(x) > 8 for x in result):
        raise ValueError("bounded native coordinate required")
    return result


def cover_data(packet):
    n = packet["dimension"]
    if type(n) is not int or n not in (2, 3):
        raise ValueError("native overlap dimension2 or3 required")
    rows = packet["open_boxes"]
    if type(rows) is not list or not 2 <= len(rows) <= 3:
        raise ValueError("literal2 or3 convex overlapping open boxes required")
    boxes = []
    for box in rows:
        if type(box) is not list or len(box) != n:
            raise ValueError("same-dimensional box required")
        parsed = []
        for interval in box:
            if type(interval) is not list or len(interval) != 2:
                raise ValueError("literal open interval endpoints required")
            lo, hi = (rational(x) for x in interval)
            if not -8 <= lo < hi <= 8:
                raise ValueError("bounded proper open box interval required")
            parsed.append((lo, hi))
        boxes.append(tuple(parsed))
    if len(set(boxes)) != len(boxes):
        raise ValueError("distinct actual open cover members required")
    raw_points = packet["basepoints"]
    if type(raw_points) is not list or len(raw_points) != len(boxes):
        raise ValueError("one declared radial center per cover member required")
    points = tuple(point(p, n) for p in raw_points)
    if len(set(points)) != len(points):
        raise ValueError("distinct declared radial centers required")
    vertices = packet["simplex_vertices"]
    if type(vertices) is not list or len(vertices) != n+1:
        raise ValueError("literal full-dimensional probe simplex required")
    vertices = tuple(point(p, n) for p in vertices)
    for box in boxes:
        if any(not all(lo < p[j] < hi for j, (lo, hi) in enumerate(box))
               for p in points+vertices):
            raise ValueError("every declared center and probe vertex must lie in every overlap")
    matrix = tuple(tuple(vertices[j+1][i]-vertices[0][i] for j in range(n)) for i in range(n))
    if not parent.determinant(matrix):
        raise ValueError("nondegenerate entered ordered simplex required")
    return n, tuple(boxes), points, vertices


def face_integral(value, vertices, face):
    """Literal affine pullback on entered vertices and factorial integration."""
    k, n = len(face)-1, value.dimension
    if k != value.degree:
        return Q(0)
    start = vertices[face[0]]
    derivatives = tuple(tuple(vertices[face[j+1]][i]-start[i] for j in range(k)) for i in range(n))
    coordinates = []
    for i in range(n):
        poly = {(0,)*k: start[i]} if start[i] else {}
        for j in range(k):
            poly = parent.prior.poly_add(poly, {tuple(int(l == j) for l in range(k)): derivatives[i][j]})
        coordinates.append(poly)
    total = Q(0)
    for axes, polynomial in value.terms.items():
        det = parent.determinant(tuple(derivatives[a] for a in axes))
        for exponent, c in polynomial.items():
            substituted = {(0,)*k: Q(1)}
            for i, power in enumerate(exponent):
                for _ in range(power):
                    substituted = parent.prior.poly_mul(substituted, coordinates[i])
            for powers, coefficient in substituted.items():
                numerator = 1
                for power in powers:
                    numerator *= factorial(power)
                total += c*coefficient*det*Q(numerator, factorial(k+sum(powers)))
    return total


def integrate(value, vertices):
    if value.degree < 0 or value.degree > value.dimension:
        return {}
    return {face: c for face in combinations(range(value.dimension+1), value.degree+1)
            if (c := face_integral(value, vertices, face))}


def E(alpha, beta, vertices):
    return parent.prior.native.add(integrate(parent.prior.wedge(alpha, beta), vertices),
        parent.prior.native.scale(parent.prior.aw_cup(integrate(alpha, vertices), alpha.degree,
                    integrate(beta, vertices), beta.degree, alpha.dimension), -1))


def K(alpha, beta, p, vertices):
    return E(parent.radial(alpha, p), beta, vertices)


def J(alpha, beta, p, q, vertices):
    hp = parent.radial(alpha, p)
    difference = parent.prior.form_add(parent.radial(hp, q),
                                      parent.prior.form_scale(parent.radial(hp, p), -1))
    return E(parent.prior.form_scale(difference, -1), beta, vertices)


def A(alpha, beta, p, q, r, vertices):
    return parent.prior.native.add(J(alpha, beta, p, q, vertices), J(alpha, beta, q, r, vertices),
                                  parent.prior.native.scale(J(alpha, beta, p, r, vertices), -1))


def N(alpha, beta, p, q, r, vertices):
    return A(parent.radial(alpha, p), beta, p, q, r, vertices)


def hom_boundary(operation, degree, alpha, beta):
    p, q, n = alpha.degree, beta.degree, alpha.dimension
    sign = -1 if degree % 2 else 1
    return parent.prior.native.add(parent.prior.cochain_delta(operation(alpha, beta), p+q+degree, n),
        parent.prior.native.scale(operation(parent.prior.de_rham(alpha), beta), -sign),
        parent.prior.native.scale(operation(alpha, parent.prior.de_rham(beta)), -sign*(-1)**p))


def cech_delta(rows, cover_count, cech_degree):
    """Actual alternating restrictions; all evaluated faces are in the common overlap."""
    result = {}
    for face in combinations(range(cover_count), cech_degree+2):
        result[face] = parent.prior.native.add(*(parent.prior.native.scale(
            rows[face[:j]+face[j+1:]], (-1)**j) for j in range(len(face))))
    return result


def overlap_analysis(alpha, beta, points, vertices):
    count = len(points)
    k = {(i,): K(alpha, beta, p, vertices) for i, p in enumerate(points)}
    j = {(i, l): J(alpha, beta, points[i], points[l], vertices)
         for i, l in combinations(range(count), 2)}
    nn = {(i, l, m): N(alpha, beta, points[i], points[l], points[m], vertices)
          for i, l, m in combinations(range(count), 3)}
    target = E(alpha, beta, vertices)
    delta_k, delta_j = cech_delta(k, count, 0), cech_delta(j, count, 1)
    residual = {}
    for (i,), value in k.items():
        boundary = hom_boundary(lambda a, b: K(a, b, points[i], vertices), -1, alpha, beta)
        residual[(i,)] = parent.prior.native.add(boundary, parent.prior.native.scale(target, -1))
    for i, l in j:
        boundary = hom_boundary(lambda a, b: J(a, b, points[i], points[l], vertices), -2, alpha, beta)
        residual[(i, l)] = parent.prior.native.add(delta_k[i, l], parent.prior.native.scale(boundary, -1))
    for i, l, m in nn:
        boundary = hom_boundary(lambda a, b: N(a, b, points[i], points[l], points[m], vertices), -3, alpha, beta)
        residual[(i, l, m)] = parent.prior.native.add(delta_j[i, l, m], parent.prior.native.scale(boundary, -1))
    if any(residual.values()):
        raise ArithmeticError("actual signed overlap total equation failed")
    def rows_json(rows):
        return [{"cover_face": list(face), "cochain": cochain_json(value)} for face, value in sorted(rows.items())]
    return {"cover_count": count, "total_differential": "D=delta_Cech+(-1)^cech_degree*partial_Hom",
            "total_degree_minus1_homotopy": "F=(K_i,J_ij,-N_ijk)",
            "K": rows_json(k), "J": rows_json(j), "N": rows_json(nn),
            "delta_K": rows_json(delta_k), "delta_J": rows_json(delta_j),
            "E": cochain_json(target), "D_F_minus_E": rows_json(residual),
            "N_on_d_beta": rows_json({face: N(alpha, parent.prior.de_rham(beta),
                                  *(points[i] for i in face), vertices) for face in nn}),
            "alpha_nonclosed": bool(parent.prior.de_rham(alpha).terms),
            "beta_nonclosed": bool(parent.prior.de_rham(beta).terms),
            "coherent_finite_overlap_homotopy": True,
            "actual_scope": "fixed global smooth form inputs on V=union(U_i); all smooth simplices subordinate to overlaps",
            "arbitrary_Cech_input_bilinear_transfer": False,
            "arity3_A_infinity_operation": False,
            "arbitrary_cover_compact_support_naturality_Tate_or_categorical_arrow": False,
            "standing_hard_gate_discharged": False}


def fixture(mode="tube"):
    common = {"schema": SCHEMA, "baseline": BASELINE,
              "blind_packet_sha256": BLIND_PACKET_SHA256, "mode": mode,
              "automatic_promotions": 0,
              "authority": "written native proofs and exact companions; main adjudication required"}
    if mode == "tube":
        return {**common, "receiver": "local-actual-Kummer-D-tube-at-interior-pole",
                "parameter": ["-1", "1/16"], "side_constants": [["0", "0"], ["0", "0"]],
                "normal_extension_drift": ["1", "0"],
                "sheet_orientation": "Theory328-paired-product-roots-negative-axis-Eold-orientation",
                "coordinate": "sigma=analytic-continuation-of-marked-s;nu=x1-x(sigma)",
                "output": "smooth-cut-extension-current-and-ambient-exact-correction-separator;not-regulator"}
    if mode == "overlap":
        volume = parent.form(3, (0, 0, 0), (0, 1, 2))
        z = parent.form(3, (0, 0, 1))
        return {**common, "receiver": "actual-distinct-convex-box-cover-with-common-radial-centers",
                "dimension": 3, "open_boxes": [
                    [["-2", "2"], ["-2", "2"], ["-2", "2"]],
                    [["-1", "3"], ["-2", "2"], ["-2", "2"]],
                    [["-2", "2"], ["-1", "3"], ["-2", "2"]]],
                "basepoints": [["0", "0", "0"], ["1", "0", "0"], ["0", "1", "0"]],
                "simplex_vertices": [[str(x) for x in p] for p in parent.prior.simplex_vertices(3)],
                "alpha": form_packet(volume), "beta": form_packet(z),
                "ordering": "entered-simplex-vertex-order-front-back-AW",
                "total_sign": "delta_Cech+(-1)^cech_degree*partial_Hom;F=K+J-N",
                "output": "finite2or3-cover-native-Hom-total-descent;not-arity3-Ainfinity"}
    raise ValueError("unknown literal mode")


def receive_packet(packet):
    """Validate literal guards and execute; rejection raises, input/output never alias."""
    if type(packet) is not dict:
        raise ValueError("literal native packet required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variable = ({"parameter", "side_constants", "normal_extension_drift"} if packet["mode"] == "tube"
                else {"dimension", "open_boxes", "basepoints", "simplex_vertices", "alpha", "beta"})
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                          for k, v in expected.items() if k not in variable):
        raise ValueError("changed receiver, sheet, coordinate, ordering, authority or output scope")
    if packet["mode"] == "tube":
        a = gaussian(packet["parameter"])
        if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
            raise ValueError("actual upper-half punctured parameter sector required")
        constants = packet["side_constants"]
        if type(constants) is not list or len(constants) != 2:
            raise ValueError("two literal side-constant pairs required")
        left, right = map(gaussian, constants)
        if left != right:
            raise ValueError("single matched polar germ required; independent side jump changes the integral")
        result = tubular_analysis(a, left, gaussian(packet["normal_extension_drift"]))
    else:
        n, boxes, points, vertices = cover_data(packet)
        result = overlap_analysis(parse_form(packet["alpha"], n), parse_form(packet["beta"], n), points, vertices)
        result["actual_open_boxes"] = [[[str(lo), str(hi)] for lo, hi in box] for box in boxes]
        result["all_centers_in_all_overlaps"] = True
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


def source_packet():
    return {"mirror_modified": False, "downloaded": False,
            "sources": [
                {"paper": "2609.37665v1", "title": "A geometric rigidity estimate for codimension-1 immersions into spheres",
                 "tex_path": "../poly-assist/sources/arxiv/2609.37665v1/source/Li-Newell-V1-20260929-stretching_plus_bending.tex",
                 "tex_sha256": "03cd3c6dcc04a35cd95ff8dc50752851fcc010bb039bb3e099e5b51e06a7a438",
                 "archive_sha256": "952b822ed39442b0400501284371aa0b869fc01ea1a2a2fe73179580ed447637",
                 "read_spans": ["210-255", "315-375", "420-520", "515-625"],
                 "anchors": {"reference_immersion_guards": "238-255", "overlap_matrix_coercivity": "444-460", "rotation_edge_reconciliation": "483-514", "normal_thickening_differential": "519-553"},
                 "mechanism": "normal thickening requires an invertible differential before finite localization/patching",
                 "guards": "oriented smooth reference isometric immersion into round sphere, bounded reference shape operator on compact subset; 1<p<infinity and strongly Lipschitz domain for rigidity",
                 "transfer": "independent Kummer chart Jacobian proof only; no spherical metric, coercivity constant or rigidity theorem imported",
                 "authority": "source-scoped mechanism; Kummer proof independently reconstructed"},
                {"paper": "math/0409116v1", "title": "The Abel-Jacobi map for higher Chow groups",
                 "tex_path": "../poly-assist/sources/arxiv/math-0409116v1/source/AJKLM.tex",
                 "tex_sha256": "b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e",
                 "archive_sha256": "00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6",
                 "read_spans": ["846-906", "990-1068"],
                 "anchors": {"current_limit_and_branch": "853-890", "proper_real_cut_intersections": "994-1005", "moving_translation_and_homotopy": "1007-1038", "current_convergence_hypothesis": "1039-1058"},
                 "mechanism": "current convergence on every test form, logarithmic branch and proper real-cut intersections precede regulator passage",
                 "guards": "quasiprojective complex variety, oriented analytic support, logarithmic forms, branch arg in(-pi,pi), proper intersections with real cuts and faces",
                 "transfer": "smooth local tube form gives an ordinary current; no KLM cocycle, admissible moving boundary or Tate/F2 normalization follows",
                 "authority": "source-scoped current/admissibility hypotheses, not a normalized regulator"}],
            "orthogonal_historical_reopening": {
                "source": "math/0409116v1:1007-1038, Moving by Translation Lemma and homotopy T(z)-z=boundary H(z)+H(boundary z)",
                "hypothesis": "higher Chow cycles over a finitely generated field, coordinate multipliers algebraically independent over that field, proper real-cut and face intersections",
                "plausible_reopening": "admissible moved representatives can reopen current production when the mathematical client permits moving functions/coordinates and retains the comparison homotopy",
                "hostile_guard": "the moved cycle need not remain over the original field and does not preserve our fixed marked Kummer functions, sheet/cut and Eold attachments",
                "bounded_conclusion": "historical source-scoped reopening question, not a moving lemma implemented for the fixed receiver",
                "independent_proof_or_native_adapter_supplied": False},
            "automatic_promotions": 0}


def certificate():
    triple = fixture("overlap")
    two = deepcopy(triple)
    two["open_boxes"], two["basepoints"] = two["open_boxes"][:2], two["basepoints"][:2]
    two["alpha"] = form_packet(parent.form(3, (0, 0, 0), (0, 1)))
    two["beta"] = form_packet(parent.form(3, (0, 0, 0), (0,)))
    return {"schema": "Theory331NativeHodgeEvidence-v1", "baseline": BASELINE,
            "blind_packet_sha256": BLIND_PACKET_SHA256,
            "tube": receive_packet(fixture("tube")), "two_cover": receive_packet(two),
            "three_cover_nonclosed": receive_packet(triple), "source": source_packet(),
            "all_standing_broad_obligations_unchanged_open": True, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
