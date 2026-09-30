"""Addressed face-union sources: actual local contractions, no global root.

Exact polynomial-singular companions to theory333-overlap.md. The public
receiver checks every nonempty face and its own probe domain. Smooth forms,
arbitrary Cech input multiplication and categorical arrows are not emitted.
"""
from argparse import ArgumentParser
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import json

import theory332_overlap as parent

forms, Form = parent.forms, parent.Form
SingularSimplex, E = parent.SingularSimplex, parent.E
BASELINE = "1c60af2fcaa8c462a83e342c850bb5debbe3ff3b"
SCHEMA = "Theory333FaceUnionOverlapInput-v1"
MODES = ("ring-prism", "facewise-prism", "common-reference")
SIGN = parent.SIGN


def faces_of(boxes):
    """Literal nerve: only genuinely nonempty open intersections occur."""
    n = len(boxes[0])
    return tuple(face for size in range(1, len(boxes)+1)
                 for face in combinations(range(len(boxes)), size)
                 if all(max(boxes[i][j][0] for i in face)
                        < min(boxes[i][j][1] for i in face) for j in range(n)))


def inside(point, boxes, face):
    return all(all(lo < point[j] < hi for j, (lo, hi) in enumerate(boxes[i]))
               for i in face)


def rank(matrix):
    """Exact rational elimination, including empty boundary matrices."""
    if not matrix:
        return 0
    rows = [list(map(Q, row)) for row in matrix]
    pivot = 0
    for col in range(len(rows[0])):
        pick = next((j for j in range(pivot, len(rows)) if rows[j][col]), None)
        if pick is None:
            continue
        rows[pivot], rows[pick] = rows[pick], rows[pivot]
        scalar = rows[pivot][col]
        rows[pivot] = [x/scalar for x in rows[pivot]]
        for j in range(len(rows)):
            if j != pivot and rows[j][col]:
                scalar = rows[j][col]
                rows[j] = [x-scalar*y for x, y in zip(rows[j], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def nerve_data(faces):
    levels = [tuple(f for f in faces if len(f) == k+1) for k in range(4)]
    boundaries = [None]
    for k in range(1, 4):
        rows = [[sum((-1)**j for j in range(len(high))
                     if high[:j]+high[j+1:] == low)
                 for high in levels[k]] for low in levels[k-1]]
        boundaries.append(rows)
    ranks = [0]+[rank(m) for m in boundaries[1:]]+[0]
    # Composition is checked, not inferred merely from the reported ranks.
    for k in range(2, 4):
        for row in boundaries[k-1]:
            for col in range(len(levels[k])):
                if sum(row[j]*boundaries[k][j][col] for j in range(len(levels[k-1]))):
                    raise ArithmeticError("nerve boundary squared is nonzero")
    return {"faces": [list(f) for f in faces],
            "chain_dimensions": [len(level) for level in levels],
            "boundary_ranks_d1_d2_d3": ranks[1:4],
            "rational_betti": [len(levels[k])-ranks[k]-ranks[k+1] for k in range(4)],
            "boundaries_d1_d2_d3": boundaries[1:], "boundary_squared_zero": True}


@dataclass(frozen=True)
class LocalForm:
    """Polynomial representative restricted to the actual open V_face."""
    source_face: tuple
    form: Form

    def restrict(self, smaller_face):
        smaller_face = tuple(smaller_face)
        if not set(smaller_face).issubset(self.source_face) or not smaller_face:
            raise ValueError("source restricts from V_J to V_I only for I subset J")
        # Restriction does not alter a polynomial expression, but changes its
        # allowed smooth domain. It is not continuation to a larger union.
        return LocalForm(smaller_face, self.form)


class FaceCoherence(parent.Coherence):
    def __init__(self, centers, source_references, target_references, mode="facewise-prism"):
        super().__init__(centers, None, target_references, "prism")
        self.sources = source_references
        self.native_mode = mode
        if mode == "common-reference":
            full = tuple(range(len(centers)))
            if full not in source_references:
                raise ValueError("common-reference alternative requires total intersection")
            self.reference_engine = parent.Coherence(centers, source_references[full],
                                                     target_references, "reference")

    def hom_restrict(self, source_face, target_face, alpha, beta, simplex):
        """rho_IJ T: source pre-restriction, target cochain restriction.

        A target simplex in X_J is the identical smooth map in X_I. Public
        probe containment and convex prism construction justify this inclusion.
        """
        source_face, target_face = tuple(source_face), tuple(target_face)
        if source_face not in self.references or target_face not in self.references:
            raise ValueError("nonempty registered source/target face required")
        if not set(source_face).issubset(target_face):
            raise ValueError("Hom restriction requires I subset J")
        a = LocalForm(target_face, alpha).restrict(source_face)
        b = LocalForm(target_face, beta).restrict(source_face)
        return self.operation(source_face, a.form, b.form, simplex)

    def residual(self, face, alpha, beta, simplex):
        return sum((-1)**j*self.hom_restrict(face[:j]+face[j+1:], face,
                                           alpha, beta, simplex)
                   for j in range(len(face)))

    def projector_correction(self, face, alpha, beta, simplex):
        if simplex.dimension != 0:
            return Q(0)
        point = SingularSimplex.affine((self.references[face],))
        return (-1)**(len(face)-1)*self.residual(
            face, parent.old.parent.radial(alpha, self.sources[face]), beta, point)

    def operation(self, face, alpha, beta, simplex):
        if face not in self.references:
            raise ValueError("an empty overlap is not a coherence component")
        if self.native_mode == "common-reference":
            return self.reference_engine.operation(face, alpha, beta, simplex)
        return super().operation(face, alpha, beta, simplex)


def cover_data(packet):
    n = packet["dimension"]
    if type(n) is not int or n not in (2, 3):
        raise ValueError("dimension2or3 required")
    rows = packet["open_boxes"]
    if type(rows) is not list or not 2 <= len(rows) <= 4:
        raise ValueError("literal2to4 distinct convex boxes required")
    boxes = []
    for box in rows:
        if type(box) is not list or len(box) != n:
            raise ValueError("same-dimensional open box required")
        intervals = []
        for interval in box:
            if type(interval) is not list or len(interval) != 2:
                raise ValueError("literal interval required")
            lo, hi = (parent.old.rational(v) for v in interval)
            if not -8 <= lo < hi <= 8:
                raise ValueError("bounded proper open interval required")
            intervals.append((lo, hi))
        boxes.append(tuple(intervals))
    boxes = tuple(boxes)
    if len(set(boxes)) != len(boxes):
        raise ValueError("distinct actual members required")
    expected = faces_of(boxes)
    raw_centers = packet["basepoints"]
    if type(raw_centers) is not list or len(raw_centers) != len(boxes):
        raise ValueError("one own-member radial point per cover member required")
    centers = tuple(parent.point(p, n) for p in raw_centers)
    if any(not inside(p, boxes, (i,)) for i, p in enumerate(centers)):
        raise ValueError("each center must belong to its own member")
    entries = packet["face_receivers"]
    if type(entries) is not list or len(entries) != len(expected):
        raise ValueError("one receiver for each nonempty face required")
    sources, targets, probes = {}, {}, {}
    for row in entries:
        if (type(row) is not dict or set(row) != {"face", "source_point", "target_point", "simplex_vertices"}
                or type(row["face"]) is not list or any(type(i) is not int for i in row["face"])):
            raise ValueError("literal ordered face/points/probe required")
        face = tuple(row["face"])
        if face not in expected or face in sources:
            raise ValueError("unique ordered nonempty face required; empty overlaps cannot be inserted")
        r, q = (parent.point(row[key], n) for key in ("source_point", "target_point"))
        if not inside(r, boxes, face) or not inside(q, boxes, face):
            raise ValueError("face source and target references must lie in that intersection")
        vertices = row["simplex_vertices"]
        if type(vertices) is not list or len(vertices) != n+1:
            raise ValueError("entered full-dimensional simplex per face required")
        vertices = tuple(parent.point(v, n) for v in vertices)
        if any(not inside(v, boxes, face) for v in vertices):
            raise ValueError("every probe vertex must be in its addressed intersection")
        matrix = tuple(tuple(vertices[j+1][i]-vertices[0][i] for j in range(n)) for i in range(n))
        if not parent.old.parent.determinant(matrix):
            raise ValueError("nondegenerate entered probe required")
        sources[face], targets[face], probes[face] = r, q, vertices
    if packet["mode"] == "common-reference" and tuple(range(len(boxes))) not in expected:
        raise ValueError("common-reference mode cannot manufacture a total-intersection point")
    return n, boxes, centers, sources, targets, probes


def _analyze(packet):
    n, boxes, centers, sources, targets, probes = cover_data(packet)
    alpha, beta = (parent.old.parse_form(packet[key], n) for key in ("alpha", "beta"))
    engine = FaceCoherence(centers, sources, targets, packet["mode"])
    outputs, checks, corrections, constant_checks = {name: [] for name in ("K", "J", "N", "Q")}, [], [], []
    constant = parent.old.parent.form(n, (0,)*n)
    total = alpha.degree+beta.degree
    for face in targets:
        size, vertices = len(face), probes[face]
        name = ("K", "J", "N", "Q")[size-1]
        outputs[name].append({"cover_face": list(face), "source_union_members": list(face),
            "target_intersection_members": list(face), "hom_degree": -size,
            "cochain": parent.rows_for(lambda s: engine.operation(face, alpha, beta, s), total-size, vertices)})
        residual = parent.rows_for(lambda s: engine.boundary(face, alpha, beta, s)-(
            E(alpha, beta, s) if size == 1 else engine.residual(face, alpha, beta, s)), total-size+1, vertices)
        checks.append({"cover_face": list(face), "partial_minus_named_residual": residual})
        killed = parent.rows_for(lambda s: engine.operation(face, constant, beta, s), beta.degree-size, vertices)
        constant_checks.append({"cover_face": list(face), "constant_first_input": killed})
        if size > 1 and packet["mode"] != "common-reference":
            corrections.append({"cover_face": list(face), "cochain": parent.rows_for(
                lambda s: engine.projector_correction(face, alpha, beta, s), total-size, vertices)})
    if any(row["partial_minus_named_residual"] for row in checks) or any(row["constant_first_input"] for row in constant_checks):
        raise ArithmeticError("native facewise Hom/constant equation failed")
    # Executed restriction-boundary squares, including nonclosed inputs.
    squares = []
    for small in targets:
        for large in targets:
            if small == large or not set(small).issubset(large):
                continue
            degree = total-len(small)+1
            def restricted_boundary(simplex):
                sign = -1 if len(small) % 2 else 1
                target = sum((-1)**j*engine.hom_restrict(small, large, alpha, beta, simplex.restrict(
                    tuple(i for i in range(simplex.dimension+1) if i != j)))
                             for j in range(simplex.dimension+1)) if simplex.dimension else Q(0)
                return (target-sign*engine.hom_restrict(small, large, forms.de_rham(alpha), beta, simplex)
                    -sign*(-1)**alpha.degree*engine.hom_restrict(small, large, alpha, forms.de_rham(beta), simplex))
            delta = parent.rows_for(lambda s: restricted_boundary(s)-engine.boundary(small, alpha, beta, s),
                                    degree, probes[large])
            squares.append({"from_face": list(small), "to_face": list(large), "Hom_boundary_square": delta})
    if any(row["Hom_boundary_square"] for row in squares):
        raise ArithmeticError("source-target Hom restriction square failed")
    nerve = nerve_data(tuple(targets))
    full = tuple(range(len(boxes)))
    next_input = forms.de_rham(beta)
    q_on_dbeta = [{"cover_face": list(face), "cochain": parent.rows_for(
        lambda s: engine.operation(face, alpha, next_input, s), total+1-4, probes[face])}
        for face in targets if len(face) == 4]
    return {"mode": packet["mode"], "cover_count": len(boxes), "dimension": n,
        "nerve": nerve, "total_intersection_nonempty": full in targets,
        "global_source_reference_required": packet["mode"] == "common-reference",
        "common_reference_available": full in targets,
        "facewise_source": "A_I=Omega(V_I) tensor Omega(V_I); V_I=union_{i in I} U_i",
        "facewise_target": "normalized C_sm(X_I); X_I=intersection_{i in I} U_i; ordered AW",
        "restriction": "rho_IJ(T)=res_C(X_I->X_J) o T o res_A(V_J->V_I), I subset J",
        "source_projector": "L_I(R)=S_qI R+(-1)^degree(R) P_qI R(h_rI tensor id)",
        "total_sign": SIGN, **outputs, "Q_on_d_beta": q_on_dbeta,
        "degree_zero_source_corrections": corrections, "coherence_checks": checks,
        "constant_first_input_checks": constant_checks, "restriction_squares": squares,
        "beta_nonclosed": bool(next_input.terms),
        "higher_zero_reason": "delta(B_j-B_i)=0 literally with available common reference" if packet["mode"] == "common-reference" else None,
        "native_facewise_coherence": True,
        "arbitrary_Cech_input_transfer": False, "all_arity_A_infinity_morphism": False,
        "compact_support_or_arbitrary_smooth_naturality": False,
        "global_source_contraction_constructed": False,
        "standing_hard_gate_discharged": False,
        "authority": "written smooth facewise proof plus finite exact polynomial companions; not kernel-checked analysis"}


def fixture(mode="ring-prism"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal overlap mode")
    if mode == "ring-prism":
        n = 2
        boxes = [[[-3, 3], [-3, -1]], [[1, 3], [-3, 3]],
                 [[-3, 3], [1, 3]], [[-3, -1], [-3, 3]]]
        centers = [[0, -2], [2, 0], [0, 2], [-2, 0]]
        alpha = parent.old.parent.form(n, (0, 0), (0, 1))
        beta = parent.old.parent.form(n, (0, 1))
    else:
        p = parent.fixture("prism")
        n, boxes, centers = p["dimension"], p["open_boxes"], p["basepoints"]
        alpha, beta = (parent.old.parse_form(p[key], n) for key in ("alpha", "beta"))
    parsed = tuple(tuple(tuple(map(Q, interval)) for interval in box) for box in boxes)
    receivers = []
    for face in faces_of(parsed):
        low = [max(parsed[i][j][0] for i in face) for j in range(n)]
        high = [min(parsed[i][j][1] for i in face) for j in range(n)]
        r = [(a+b)/2 for a, b in zip(low, high)]
        q = [(2*a+b)/3 for a, b in zip(low, high)]
        vertices = [r]+[tuple(r[j]+((high[j]-low[j])/8 if j == axis else 0)
                             for j in range(n)) for axis in range(n)]
        receivers.append({"face": list(face), "source_point": list(map(str, r)),
                          "target_point": list(map(str, q)),
                          "simplex_vertices": [list(map(str, v)) for v in vertices]})
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
        "receiver": "finite-convex-box-cover-addressed-face-union-sources-no-global-root",
        "dimension": n, "open_boxes": [[[str(x) for x in interval] for interval in box] for box in boxes],
        "basepoints": [[str(x) for x in p] for p in centers], "face_receivers": receivers,
        "alpha": parent.old.form_packet(alpha), "beta": parent.old.form_packet(beta),
        "ordering": "entered-simplex-vertex-order-front-back-AW", "total_sign": SIGN,
        "input_kind": "addressed-face-union-smooth-form-inputs-not-arbitrary-Cech-input",
        "output": "native-facewise-pair-triple-quadruple-Hom-coherence",
        "authority": "written smooth proof and exact companions; main adjudication required",
        "automatic_promotions": 0}


def analyze(packet):
    if type(packet) is not dict:
        raise ValueError("literal input packet required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variable = {"dimension", "open_boxes", "basepoints", "face_receivers", "alpha", "beta"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed receiver, ordering, signs, coefficients, authority or scope")
    return {"accepted": True, "analysis": {"input": packet, "result": _analyze(packet)},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


receive_packet = analyze


def certificate():
    modes = {mode: analyze(fixture(mode)) for mode in MODES}
    p = fixture("facewise-prism")
    n, _, centers, sources, targets, probes = cover_data(p)
    area = Form(3, 2, {(0, 2): {(0, 0, 0): Q(1)}})
    beta = parent.old.parse_form(p["beta"], n)
    class BareTargetPrism(FaceCoherence):
        def projector_correction(self, face, alpha, beta, simplex):
            return Q(0)
    bare = BareTargetPrism(centers, sources, targets)
    hostiles = [{"cover_face": list(face), "residual": parent.rows_for(
        lambda s: bare.boundary(face, area, beta, s)-bare.residual(face, area, beta, s), 0, probes[face])}
        for face in targets if len(face) == 3]
    if not any(row["residual"] for row in hostiles):
        raise ArithmeticError("source-projector omission hostile disappeared")
    return {"schema": "Theory333FaceUnionOverlapEvidence-v1", "baseline": BASELINE,
        "modes": modes, "projector_omission_hostile": {"alpha": parent.old.form_packet(area),
            "beta": p["beta"], "bare_prism_Hom_residuals": hostiles},
        "ring_geometry": {"union": "(-3,3)^2 minus [-1,1]^2",
            "strong_deformation_retract": "H(t,x)=((1-t)+2t/||x||_infinity)*x",
            "closed_angular_one_form": "(-y dx+x dy)/(x^2+y^2)",
            "period_on_radius_two_circle": "2*pi",
            "global_Poincare_contraction_exists": False,
            "authority": "written independent topology/period proof, not polynomial sample inference"},
        "all_fifteen_standing_obligations_unchanged_open": True, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), indent=2, sort_keys=True))
