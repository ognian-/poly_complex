"""Native convex-overlap prism coherence, with the degree-zero debt retained.

Exact polynomial-singular companions to theory332-overlap.md. Smooth singular
prisms, not extrapolation of polynomial radial formulas across missing domains,
define the native operations. No arbitrary Cech-input or A-infinity claim.
"""
from argparse import ArgumentParser
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial
import json

import theory331_hodge as old

forms = old.parent.prior
Form = old.Form
BASELINE = "4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7"
SCHEMA = "Theory332NativeOverlapInput-v1"
MODES = ("prism", "reference")
SIGN = "D=delta_Cech+(-1)^cech_degree*partial_Hom;F=K+J-N-Q"


def const(k, c):
    return {(0,)*k: Q(c)} if c else {}


def add(*values):
    result = {}
    for value in values:
        result = forms.poly_add(result, value)
    return result


def scale(value, c):
    return forms.poly_scale(value, c)


def substitute(polynomial, coordinates, k):
    result = {}
    for exponent, c in polynomial.items():
        term = const(k, c)
        for coordinate, power in zip(coordinates, exponent):
            for _ in range(power):
                term = forms.poly_mul(term, coordinate)
        result = add(result, term)
    return result


def derivative(polynomial, axis):
    return {tuple(e-int(j == axis) for j, e in enumerate(exponent)): c*exponent[axis]
            for exponent, c in polynomial.items() if exponent[axis]}


def poly_determinant(matrix, k):
    d = len(matrix)
    if not d:
        return const(k, 1)
    result = {}
    for p in permutations(range(d)):
        term = const(k, (-1)**sum(p[i] > p[j] for i in range(d) for j in range(i+1, d)))
        for i in range(d):
            term = forms.poly_mul(term, matrix[i][p[i]])
        result = add(result, term)
    return result


def simplex_integral(polynomial, k):
    total = Q(0)
    for powers, c in polynomial.items():
        numerator = 1
        for power in powers:
            numerator *= factorial(power)
        total += c*Q(numerator, factorial(k+sum(powers)))
    return total


@dataclass(frozen=True)
class SingularSimplex:
    """Literal polynomial map from an ordered standard simplex to R^n."""
    dimension: int
    coordinates: tuple

    def restrict(self, face):
        k = len(face)-1
        barycentric = [add(const(k, 1), *(
            scale({tuple(int(j == axis) for j in range(k)): Q(1)}, -1)
            for axis in range(k)))]
        barycentric += [{tuple(int(j == axis) for j in range(k)): Q(1)} for axis in range(k)]
        source_coordinates = []
        for j in range(1, self.dimension+1):
            source_coordinates.append(add(*(barycentric[l] for l, v in enumerate(face) if v == j)))
        return SingularSimplex(k, tuple(substitute(p, source_coordinates, k) for p in self.coordinates))

    def prism(self, point, cut):
        """Actual H(t,x)=q+t(x-q) on one oriented product-prism simplex.

        Product vertices are (0,v0)..(0,v_cut),(1,v_cut)..(1,v_k).
        The pulled-back map is generally nonlinear even for affine input.
        """
        k = self.dimension+1
        barycentric = [add(const(k, 1), *(
            scale({tuple(int(j == axis) for j in range(k)): Q(1)}, -1)
            for axis in range(k)))]
        barycentric += [{tuple(int(j == axis) for j in range(k)): Q(1)} for axis in range(k)]
        labels = [(0, j) for j in range(cut+1)]+[(1, j) for j in range(cut, self.dimension+1)]
        t = add(*(barycentric[l] for l, (top, _) in enumerate(labels) if top))
        source = [add(*(barycentric[l] for l, (_, j) in enumerate(labels) if j == axis))
                  for axis in range(1, self.dimension+1)]
        coordinates = tuple(add(const(k, q), forms.poly_mul(t, add(substitute(p, source, k), const(k, -q))))
                            for p, q in zip(self.coordinates, point))
        return SingularSimplex(k, coordinates)

    @classmethod
    def affine(cls, vertices):
        k = len(vertices)-1
        coordinates = tuple(add(const(k, vertices[0][j]), *(
            {tuple(int(l == axis) for l in range(k)): vertices[axis+1][j]-vertices[0][j]}
            for axis in range(k))) for j in range(len(vertices[0])))
        return cls(k, coordinates)


def integral(value, simplex):
    k = simplex.dimension
    if value.degree != k or value.degree < 0:
        return Q(0)
    result = {}
    for axes, polynomial in value.terms.items():
        jacobian = [[derivative(simplex.coordinates[axis], j) for j in range(k)] for axis in axes]
        result = add(result, forms.poly_mul(substitute(polynomial, simplex.coordinates, k),
                                          poly_determinant(jacobian, k)))
    return simplex_integral(result, k)


def E(alpha, beta, simplex):
    p, q = alpha.degree, beta.degree
    if min(p, q) < 0 or p+q != simplex.dimension:
        return Q(0)
    return (integral(forms.wedge(alpha, beta), simplex)
            -integral(alpha, simplex.restrict(tuple(range(p+1))))
            *integral(beta, simplex.restrict(tuple(range(p, p+q+1)))))


def form_key(value):
    return (value.dimension, value.degree, tuple((axes, tuple(sorted(poly.items())))
                                               for axes, poly in sorted(value.terms.items())))


def simplex_key(value):
    return (value.dimension, tuple(tuple(sorted(p.items())) for p in value.coordinates))


class Coherence:
    def __init__(self, centers, source_reference, overlap_references, mode="prism"):
        self.centers = centers
        self.source_reference = source_reference
        self.references = overlap_references
        self.mode = mode
        self.cache = {}

    def residual(self, face, alpha, beta, simplex):
        return sum((-1)**j*self.operation(face[:j]+face[j+1:], alpha, beta, simplex)
                   for j in range(len(face)))

    def projector_correction(self, face, alpha, beta, simplex):
        if simplex.dimension != 0:
            return Q(0)
        q = self.references[face]
        point_simplex = SingularSimplex.affine((q,))
        return (-1)**(len(face)-1)*self.residual(
            face, old.parent.radial(alpha, self.source_reference), beta, point_simplex)

    def operation(self, face, alpha, beta, simplex):
        if alpha.degree+beta.degree-len(face) != simplex.dimension:
            return Q(0)
        key = (face, form_key(alpha), form_key(beta), simplex_key(simplex))
        if key in self.cache:
            return self.cache[key]
        if len(face) == 1:
            result = E(old.parent.radial(alpha, self.centers[face[0]]), beta, simplex)
        elif self.mode == "reference":
            if len(face) > 2:
                result = Q(0)  # delta(B_j-B_i)=0 literally, not an omitted coherence.
            else:
                h = old.parent.radial(alpha, self.source_reference)
                def B(i):
                    difference = forms.form_add(old.parent.radial(h, self.centers[i]),
                                      forms.form_scale(old.parent.radial(h, self.source_reference), -1))
                    return -E(difference, beta, simplex)
                result = B(face[1])-B(face[0])
        else:
            q = self.references[face]
            result = sum((-1)**j*self.residual(face, alpha, beta, simplex.prism(q, j))
                         for j in range(simplex.dimension+1))
            result += self.projector_correction(face, alpha, beta, simplex)
        self.cache[key] = result
        return result

    def boundary(self, face, alpha, beta, simplex):
        degree = -len(face)
        target = sum((-1)**j*self.operation(face, alpha, beta, simplex.restrict(
            tuple(i for i in range(simplex.dimension+1) if i != j)))
                     for j in range(simplex.dimension+1)) if simplex.dimension else Q(0)
        sign = -1 if degree % 2 else 1
        return (target-sign*self.operation(face, forms.de_rham(alpha), beta, simplex)
                -sign*(-1)**alpha.degree*self.operation(face, alpha, forms.de_rham(beta), simplex))


def point(raw, n):
    return old.point(raw, n)


def cover_data(packet):
    n = packet["dimension"]
    if type(n) is not int or n not in (2, 3):
        raise ValueError("native dimension2or3 required")
    rows = packet["open_boxes"]
    if type(rows) is not list or not 2 <= len(rows) <= 4:
        raise ValueError("literal2to4 convex boxes required")
    boxes = []
    for box in rows:
        if type(box) is not list or len(box) != n:
            raise ValueError("same-dimensional literal box required")
        intervals = []
        for interval in box:
            if type(interval) is not list or len(interval) != 2:
                raise ValueError("literal proper interval required")
            lo, hi = (old.rational(v) for v in interval)
            if not -8 <= lo < hi <= 8:
                raise ValueError("bounded proper open box required")
            intervals.append((lo, hi))
        boxes.append(tuple(intervals))
    if len(set(boxes)) != len(boxes):
        raise ValueError("distinct actual members required")
    centers = packet["basepoints"]
    if type(centers) is not list or len(centers) != len(boxes):
        raise ValueError("one own-member radial center per patch required")
    centers = tuple(point(p, n) for p in centers)
    inside = lambda p, face: all(all(lo < p[j] < hi for j, (lo, hi) in enumerate(boxes[i])) for i in face)
    if any(not inside(p, (i,)) for i, p in enumerate(centers)):
        raise ValueError("each original center must lie in its own member")
    r = point(packet["source_reference"], n)
    if not inside(r, tuple(range(len(boxes)))):
        raise ValueError("actual global source reference in total intersection required")
    expected = {f for size in range(2, len(boxes)+1) for f in combinations(range(len(boxes)), size)}
    entries = packet["overlap_references"]
    if type(entries) is not list or len(entries) != len(expected):
        raise ValueError("one native reference for every pair/triple/quad overlap required")
    references = {}
    for row in entries:
        if type(row) is not dict or set(row) != {"face", "point"} or type(row["face"]) is not list:
            raise ValueError("literal overlap face/point required")
        if any(type(i) is not int for i in row["face"]):
            raise ValueError("literal integer cover face required")
        f = tuple(row["face"])
        if f not in expected or f in references:
            raise ValueError("ordered unique complete overlap faces required")
        q = point(row["point"], n)
        if not inside(q, f):
            raise ValueError("overlap reference must lie in its own actual intersection")
        references[f] = q
    vertices = packet["simplex_vertices"]
    if type(vertices) is not list or len(vertices) != n+1:
        raise ValueError("full-dimensional entered ordered probe simplex required")
    vertices = tuple(point(p, n) for p in vertices)
    if any(not inside(p, tuple(range(len(boxes)))) for p in vertices):
        raise ValueError("probe vertices must lie in total intersection")
    matrix = tuple(tuple(vertices[j+1][i]-vertices[0][i] for j in range(n)) for i in range(n))
    if not old.parent.determinant(matrix):
        raise ValueError("nondegenerate probe required")
    return n, tuple(boxes), centers, r, references, vertices


def rows_for(operation, degree, vertices):
    if not 0 <= degree < len(vertices):
        return []
    rows = []
    for face in combinations(range(len(vertices)), degree+1):
        value = operation(SingularSimplex.affine(tuple(vertices[i] for i in face)))
        if value:
            rows.append({"face": list(face), "value": str(value)})
    return rows


def analysis(packet):
    n, boxes, centers, r, references, vertices = cover_data(packet)
    alpha, beta = (old.parse_form(packet[key], n) for key in ("alpha", "beta"))
    engine = Coherence(centers, r, references, packet["mode"])
    outputs, checks, corrections = {}, [], []
    total = alpha.degree+beta.degree
    for size, name in ((1, "K"), (2, "J"), (3, "N"), (4, "Q")):
        outputs[name] = []
        for face in combinations(range(len(boxes)), size):
            outputs[name].append({"cover_face": list(face), "cochain": rows_for(
                lambda s: engine.operation(face, alpha, beta, s), total-size, vertices)})
            degree = total-size+1
            residual = rows_for(lambda s: engine.boundary(face, alpha, beta, s)-(
                E(alpha, beta, s) if size == 1 else engine.residual(face, alpha, beta, s)), degree, vertices)
            checks.append({"cover_face": list(face), "partial_minus_named_residual": residual})
            if size > 1 and packet["mode"] == "prism":
                corrections.append({"cover_face": list(face), "cochain": rows_for(
                    lambda s: engine.projector_correction(face, alpha, beta, s), total-size, vertices)})
    if any(row["partial_minus_named_residual"] for row in checks):
        raise ArithmeticError("native prism/Hom coherence equation failed")
    next_input = forms.de_rham(beta)
    q_dbeta = [{"cover_face": list(face), "cochain": rows_for(
        lambda s: engine.operation(face, alpha, next_input, s), total+1-4, vertices)}
        for face in combinations(range(len(boxes)), 4)]
    return {"mode": packet["mode"], "cover_count": len(boxes), "dimension": n,
            "original_centers_in_all_members": all(all(lo < p[j] < hi for j, (lo, hi) in enumerate(b))
                    for p in centers for b in boxes),
            "source_reference_in_total_intersection": True,
            "overlap_references_only_require_own_intersections": True,
            "target_prism_formula": "H_q(t,x)=q+t(x-q);oriented product triangulation sum(-1)^j prism_j",
            "projector_correction": "L_q(F)=S_q F+(-1)^degree(F) P_q F(h_r tensor id)",
            "target": "normalized smooth singular cochains;ordered front/back AW",
            "fixed_input": "Omega(V) tensor Omega(V),V=union(U_i),global radial h_r supplied",
            "total_sign": SIGN, **outputs, "Q_on_d_beta": q_dbeta,
            "degree_zero_source_corrections": corrections, "coherence_checks": checks,
            "beta_nonclosed": bool(next_input.terms),
            "higher_zero_reason": "delta(B_j-B_i)=0 literally" if packet["mode"] == "reference" else None,
            "native_pair_triple_quadruple_coherence": True,
            "arbitrary_good_cover_without_global_source_contraction": False,
            "arbitrary_Cech_input_transfer": False, "all_arity_A_infinity_morphism": False,
            "compact_support_or_arbitrary_smooth_naturality": False,
            "standing_hard_gate_discharged": False,
            "authority": "written smooth proof plus finite exact polynomial-singular companions;not kernel-checked analysis"}


def fixture(mode="prism"):
    if mode not in MODES:
        raise ValueError("unknown literal overlap mode")
    boxes = [[[-3, 1], [-3, 1], [-3, 1]], [[-1, 3], [-3, 1], [-3, 1]],
             [[-3, 1], [-1, 3], [-3, 1]], [[-3, 1], [-3, 1], [-1, 3]]]
    centers = [[-2, -2, -2], [2, -2, -2], [-2, 2, -2], [-2, -2, 2]]
    references = []
    for size in range(2, 5):
        for face in combinations(range(4), size):
            q = [Q(max(boxes[i][j][0] for i in face)+min(boxes[i][j][1] for i in face), 2)
                 for j in range(3)]
            references.append({"face": list(face), "point": [str(x) for x in q]})
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
            "receiver": "finite-convex-box-cover-own-centers-overlap-prisms-global-source-reference",
            "dimension": 3, "open_boxes": [[[str(x) for x in interval] for interval in box] for box in boxes],
            "basepoints": [[str(x) for x in p] for p in centers], "source_reference": ["0", "0", "0"],
            "overlap_references": references,
            "simplex_vertices": [["0", "0", "0"], ["1/2", "0", "0"],
                                 ["0", "1/2", "0"], ["0", "0", "1/2"]],
            "alpha": old.form_packet(old.parent.form(3, (0, 0, 0), (0, 1, 2))),
            "beta": old.form_packet(old.parent.form(3, (0, 0, 1))),
            "ordering": "entered-simplex-vertex-order-front-back-AW",
            "total_sign": SIGN, "input_kind": "fixed-global-smooth-forms-not-arbitrary-Cech-input",
            "output": "native-pair-triple-quadruple-Hom-coherence-with-degree-zero-debt",
            "authority": "written smooth proof and exact companions;main adjudication required",
            "automatic_promotions": 0}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal input required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variable = {"dimension", "open_boxes", "basepoints", "source_reference", "overlap_references",
                "simplex_vertices", "alpha", "beta"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed receiver,ordering,sign,input kind,authority or scope")
    return {"accepted": True, "analysis": {"input": packet, "result": analysis(packet)},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


def certificate():
    packet = fixture()
    n, _, centers, r, references, vertices = cover_data(packet)
    beta = old.parse_form(packet["beta"], n)
    area_xz = Form(3, 2, {(0, 2): {(0, 0, 0): Q(1)}})
    class BareTargetPrism(Coherence):
        def projector_correction(self, face, alpha, beta, simplex):
            return Q(0)
    bare = BareTargetPrism(centers, r, references)
    face = (0, 1, 3)
    hostile = rows_for(lambda s: bare.boundary(face, area_xz, beta, s)
                      -bare.residual(face, area_xz, beta, s), 0, vertices)
    if not hostile:
        raise ArithmeticError("projector-omission hostile disappeared")
    return {"schema": "Theory332NativeOverlapEvidence-v1", "baseline": BASELINE,
            "modes": {mode: receive_packet(fixture(mode)) for mode in MODES},
            "projector_omission_hostile": {"alpha": old.form_packet(area_xz),
                "beta": packet["beta"], "cover_face": list(face),
                "bare_prism_Hom_residual": hostile,
                "scope": "omitting P_q F(h_r tensor id),not an obstruction to the repaired producer"},
            "all_fifteen_standing_obligations_unchanged_open": True, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
