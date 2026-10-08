"""Supported Thom/Cech comparison on a punctured nonproduct Mobius surface.

All chains are literal oriented simplicial chains.  The ambient geometric
realization and admissibility proof are in theory318-geometry.md.  No general
moving lemma or arbitrary PL-to-Chow service is implemented.
"""
from collections import defaultdict
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json

from theory313_geometry import sphere, boundary, clean, product_chain

RECEIVER = "supported-punctured-Mobius-graph-surface"
SCHEMA = "Theory318SupportedGeometryInput-v1"
# h(z)=(z-i)/(1-i*z), a holomorphic quarter rotation fixing z=1.
ROTATION = (0, 4, 2, 5, 3, 1)


def _sign(values):
    return (-1) ** sum(values[i] > values[j] for i in range(len(values))
                       for j in range(i + 1, len(values)))


def subdivided_sphere():
    """Barycentric flags ordered edge, face, vertex (even cyclic reorder)."""
    out = defaultdict(int)
    for t, coefficient in sphere().items():
        for order in permutations(range(3)):
            a, b, c = (t[j] for j in order)
            simplex = (tuple(sorted((a, b))), tuple(sorted((a, b, c))), (a,))
            out[simplex] += coefficient * _sign(order)
    result = clean(out)
    if len(result) != 48 or boundary(result):
        raise AssertionError("barycentric orientation failed")
    return result


def rotate(vertex):
    return tuple(sorted(ROTATION[v] for v in vertex))


def literal_rotation_checks():
    # Gaussian integers and tiny sparse polynomials: no floating arithmetic
    # and no computer-algebra dependency for this literal degree-one check.
    def add(a, b):
        return a[0] + b[0], a[1] + b[1]
    def neg(a):
        return -a[0], -a[1]
    def mul(a, b):
        return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]
    one, zero, ii = (1, 0), (0, 0), (0, 1)
    homogeneous = ((one, one), (ii, one), (neg(one), one),
                   (neg(ii), one), (zero, one), (one, zero))
    for vertex, (u, v) in enumerate(homogeneous):
        U, V = add(u, neg(mul(ii, v))), add(v, neg(mul(ii, u)))
        a, b = homogeneous[ROTATION[vertex]]
        if add(mul(U, b), neg(mul(V, a))) != zero or (U == zero and V == zero):
            raise AssertionError("literal Mobius vertex transport failed")
    def pmul(A, B):
        out = {}
        for a, ca in A.items():
            for b, cb in B.items():
                monomial = tuple(a[j] + b[j] for j in range(3))
                out[monomial] = add(out.get(monomial, zero), mul(ca, cb))
        return {m: c for m, c in out.items() if c != zero}
    const, x, y, z = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    lhs = pmul({x: one, y: ii, const: neg(ii), z: neg(ii)}, {const: one, y: one})
    rhs = pmul({x: one, z: neg(ii)}, {const: one, z: one, x: neg(ii), y: one})
    defect = {m: add(lhs.get(m, zero), neg(rhs.get(m, zero))) for m in set(lhs) | set(rhs)}
    defect = {m: c for m, c in defect.items() if c != zero}
    if defect != {(2, 0, 0): ii, (0, 2, 0): ii, (0, 0, 2): ii, const: neg(ii)}:
        raise AssertionError("Mobius map is not the stated spatial rotation")
    return {"Mobius_matrix": [["1", "-i"], ["-i", "1"]],
            "determinant": 2, "homogeneous_vertex_checks": 6,
            "sphere_rotation": "(x,y,z)->(x,-z,y)",
            "stereographic_identity_checked": True,
            "rotation_vertex_permutation": list(ROTATION)}


def thom_flag(pole):
    # This simplex and its normal disk avoid deleted vertex 0.
    return ((1, pole), (1, 2, pole), (pole,))


@lru_cache(maxsize=2)
def _thom_value(pole):
    return subdivided_sphere()[thom_flag(pole)]


def oriented_value(vertices, named, value):
    if len(vertices) != len(named) or set(vertices) != set(named):
        return 0
    return value * _sign([named.index(v) for v in vertices])


def thom_on_factor(vertices, pole):
    flag = thom_flag(pole)
    return oriented_value(vertices, flag, _thom_value(pole))


def thom(simplex, axis, pole):
    if len(simplex) != 3:
        return 0
    return thom_on_factor(tuple(v[axis] for v in simplex), pole)


def cap(chain, axis, pole):
    out = defaultdict(int)
    for simplex, coefficient in chain.items():
        if len(simplex) >= 3:
            out[simplex[2:]] += coefficient * thom(simplex[:3], axis, pole)
    return clean(out)


def graph_vertex(v):
    return v, rotate(v)


def graph_chain(punctured=True):
    return {tuple(graph_vertex(v) for v in t): coefficient
            for t, coefficient in subdivided_sphere().items()
            if not punctured or (0,) not in t}


def surface_chain(punctured=True):
    shuffled = product_chain(graph_chain(punctured), subdivided_sphere())
    return {tuple((a[0], a[1], b) for a, b in simplex): c
            for simplex, c in shuffled.items()}


def encoded(chain):
    return [{"simplex": simplex, "coefficient": c}
            for simplex, c in sorted(chain.items())]


def digest(chain):
    return sha256(json.dumps(encoded(chain), sort_keys=True,
                             separators=(",", ":")).encode()).hexdigest()


def _sub(chain, other):
    answer = defaultdict(int, chain)
    for simplex, c in other.items():
        answer[simplex] -= c
    return clean(answer)


def disk_primitive(pole, rotated=False):
    """Integral dual-tree primitive; its boundary flux cannot be discarded."""
    disk = {t: c for t, c in subdivided_sphere().items() if (0,) not in t}
    incidences = defaultdict(list)
    for triangle in disk:
        for j in range(3):
            edge = triangle[:j] + triangle[j + 1:]
            canonical = tuple(sorted(edge))
            incidences[canonical].append((triangle, (-1) ** j * _sign([canonical.index(v) for v in edge])))
    parent = {}; order = []
    # Outside node meets every boundary edge; then expand across the dual graph.
    for edge, neighbors in sorted(incidences.items()):
        if len(neighbors) == 1 and neighbors[0][0] not in parent:
            t, sign = neighbors[0]
            parent[t] = edge; order.append(t)
    cursor = 0
    while cursor < len(order):
        t = order[cursor]; cursor += 1
        for j in range(3):
            edge = tuple(sorted(t[:j] + t[j + 1:]))
            for next_t, _ in incidences[edge]:
                if next_t not in parent:
                    parent[next_t] = edge; order.append(next_t)
    if len(parent) != len(disk):
        raise AssertionError("punctured disk dual graph disconnected")
    eta = {}
    for t in reversed(order):
        target = thom_on_factor(tuple(rotate(v) for v in t) if rotated else t, pole)
        current = 0
        for j in range(3):
            edge = t[:j] + t[j + 1:]; canonical = tuple(sorted(edge))
            current += (-1) ** j * _sign([canonical.index(v) for v in edge]) * eta.get(canonical, 0)
        pe = parent[t]
        incidence = next(sign for node, sign in incidences[pe] if node == t)
        eta[pe] = (target - current) * incidence
    eta = clean(eta)

    def evaluate(edge):
        canonical = tuple(sorted(edge))
        return _sign([canonical.index(v) for v in edge]) * eta.get(canonical, 0)

    for t in disk:
        delta = sum((-1) ** j * evaluate(t[:j] + t[j + 1:]) for j in range(3))
        target = thom_on_factor(tuple(rotate(v) for v in t) if rotated else t, pole)
        if delta != target:
            raise AssertionError("absolute punctured primitive equation failed")
    flux = sum(c * evaluate(e) for e, c in boundary(disk).items())
    if flux != 1:
        raise AssertionError("absolute primitive lost the relative boundary period")
    return {"primitive_edges": [{"edge": e, "value": c} for e, c in sorted(eta.items())],
            "d_eta_equals_Thom_on_punctured_disk": True,
            "oriented_boundary_flux": flux,
            "absolute_primitive_exists": True,
            "primitive_vanishing_on_boundary_exists": False}


def supported_cech(pole, rotated=False):
    """Construct U=costar(q), V=star(q), local primitive and link period."""
    fundamental = subdivided_sphere()
    q = ROTATION.index(pole) if rotated else pole
    V = {t: c for t, c in fundamental.items() if (q,) in t}
    U = {t: c for t, c in fundamental.items() if (q,) not in t}
    link = boundary(V)
    target_flag = thom_flag(pole)
    source_flag = tuple(tuple(sorted(ROTATION.index(x) for x in v))
                        if rotated else v for v in target_flag)
    value = fundamental[source_flag]
    eta_edge = source_flag[:2]

    def eta(edge):
        return oriented_value(edge, eta_edge, value)

    def T(triangle):
        image = tuple(rotate(v) for v in triangle) if rotated else triangle
        return thom_on_factor(image, pole)

    for triangle in V:
        delta = sum((-1) ** j * eta(triangle[:j] + triangle[j + 1:])
                    for j in range(3))
        if delta != T(triangle):
            raise AssertionError("local primitive equation failed")
    if any(T(t) for t in U):
        raise AssertionError("supported cochain failed to vanish on costar")
    period = sum(c * T(t) for t, c in fundamental.items())
    overlap_period = sum(c * eta(edge) for edge, c in link.items())
    if period != 1 or overlap_period != 1:
        raise AssertionError("relative/Cech period lost")
    return {"source_face_vertex": q, "target_pole": pole,
            "rotated_coordinate": rotated, "star_top_simplices": len(V),
            "costar_top_simplices": len(U), "link_edges": len(link),
            "local_primitive_edge": eta_edge, "local_primitive_value": value,
            "Thom_support_triangle": source_flag, "Thom_value": value,
            "global_Thom_period": period, "Cech_overlap_period": overlap_period,
            "local_d_eta_equals_Thom": True, "closed_sphere_global_primitive_exists": False,
            "punctured_disk_comparison": disk_primitive(pole, rotated)}


def _intersection_dimension(chain, labels):
    """Exact intersection dimensions: faces are full subcomplexes here."""
    largest = -1
    for simplex in chain:
        selected = [v for v in simplex
                    if all(v[axis] == (pole,) for axis, pole in labels)]
        largest = max(largest, len(selected) - 1)
    return largest


@lru_cache(maxsize=1)
def _checks():
    rotation_checks = literal_rotation_checks()
    whole = surface_chain(False)
    chain = surface_chain(True)
    bd = boundary(chain)
    if not bd or boundary(bd) or boundary(whole):
        raise AssertionError("ordinary boundary computation failed")
    # h fixes the deleted point, and removing its closed star removes D.
    if any(v[0] == (0,) or v[1] == (0,) for s in chain for v in s):
        raise AssertionError("punctured graph still contains its deleted point")
    admissibility = []
    for r in range(1, 4):
        for axes in combinations(range(3), r):
            for poles in product((4, 5), repeat=r):
                labels = tuple(zip(axes, poles))
                dim = _intersection_dimension(chain, labels)
                bdim = _intersection_dimension(bd, labels)
                if (dim >= 0 and dim > 4 - 2 * r) or (bdim >= 0 and bdim > 3 - 2 * r):
                    raise AssertionError("geometric delta-admissibility failed")
                admissibility.append({"faces": labels, "chain_dimension": dim,
                                      "boundary_dimension": bdim})
    faces = []
    for axis, pole in product(range(3), (4, 5)):
        image = cap(chain, axis, pole)
        if not image or boundary(image) != cap(bd, axis, pole):
            raise AssertionError("face or ordinary-boundary comparison failed")
        if axis < 2:
            q = pole if axis == 0 else ROTATION.index(pole)
            expected = {tuple(((q,), (ROTATION[q],), v) for v in t): c
                        for t, c in subdivided_sphere().items()}
        else:
            expected = {tuple((a, b, (pole,)) for a, b in t): c
                        for t, c in graph_chain(True).items()}
        if image != expected:
            raise AssertionError("cap is not the actual oriented divisor chain")
        faces.append({"axis": axis, "pole": pole, "simplices": len(image),
                      "sha256": digest(image), "ordinary_boundary_simplices": len(boundary(image))})
    double_checks = 0
    for a, b in combinations(range(3), 2):
        for p, q in product((4, 5), repeat=2):
            lhs = cap(cap(chain, a, p), b, q)
            rhs = cap(cap(chain, b, q), a, p)
            if lhs != rhs:
                raise AssertionError("named nonproduct face caps do not commute")
            if (a, b) == (0, 1):
                if lhs:
                    raise AssertionError("disjoint coordinate divisors gained intersection")
            elif len(lhs) != 1 or list(lhs.values()) != [1]:
                raise AssertionError("actual double intersection multiplicity failed")
            double_checks += 1
    deleted_chain = {tuple((a, b, (0,)) for a, b in t): c
                     for t, c in graph_chain(True).items()}
    for axis, pole in product(range(3), (4, 5)):
        image = cap(deleted_chain, axis, pole)
        if axis == 2 and image:
            raise AssertionError("third Thom cap did not vanish on deleted divisor")
        if any(v[2] != (0,) for t in image for v in t):
            raise AssertionError("cap did not preserve deleted relative support")
    return {"unpunctured_surface_top_simplices": len(whole),
            "literal_Mobius_comparison": rotation_checks,
            "nonproduct_chain_top_simplices": len(chain),
            "nonproduct_chain_sha256": digest(chain),
            "ordinary_boundary_simplices": len(bd), "ordinary_boundary_sha256": digest(bd),
            "ordinary_boundary_nonzero": True, "boundary_squared_zero": True,
            "relative_deleted_divisor": "z0=1 or z1=1 or z2=1",
            "punctured_first_two_coordinates_avoid_deleted_point": True,
            "third_coordinate_deleted_divisor_retained_relatively": True,
            "admissibility_checks": admissibility, "face_receipts": faces,
            "double_face_order_checks": double_checks,
            "relative_deleted_support_checks": 6,
            "nonempty_double_intersection_count": 8, "triple_intersections_empty": True,
            "supported_Cech_receipts": [supported_cech(p, a == 1)
                                        for a, p in product(range(2), (4, 5))]}


def fixture():
    return {"schema": SCHEMA, "coefficient": "Z", "receiver": RECEIVER,
            "endpoints": [[0, 2], [3, 5], [-1, 4]], "multiplicity": 1}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != {"schema", "coefficient", "receiver", "endpoints", "multiplicity"}:
        raise ValueError("exact supported geometric packet required")
    if packet["schema"] != SCHEMA or packet["coefficient"] != "Z" or packet["receiver"] != RECEIVER:
        raise ValueError("named integral supported receiver required")
    ends = packet["endpoints"]
    if type(ends) is not list or len(ends) != 3 or any(
            type(p) is not list or len(p) != 2 or
            any(type(x) is not int or abs(x) > 100 for x in p) or p[0] == p[1] for p in ends):
        raise ValueError("three bounded distinct integer endpoint pairs required")
    m = packet["multiplicity"]
    if type(m) is not int or not -10 <= m <= 10 or m == 0:
        raise ValueError("nonzero literal multiplicity bounded by ten required")
    from theory315_geometry import algebraic_local_comparison
    graphs = [algebraic_local_comparison(*p) for p in ends]
    result = deepcopy(_checks())
    result.update({"schema": "Theory318SupportedGeometry-v1", "input": deepcopy(packet),
                   "output_kind": "SupportedNonproductThomCechComparison",
                   "algebraic_graphs": graphs,
                   "nonproduct_surface": "z1=(z0-i)/(1-i*z0), z2 free",
                   "normal_degree": 2, "chain_degree": 4,
                   "multiplicity": m, "divisor_and_Cech_periods_scaled": [m] * 4,
                   "count_and_face_digest_scope": "unit generator; multiply all chains by input multiplicity",
                   "represented_chain_sha256": digest({t: m * c for t, c in surface_chain(True).items()}),
                   "scope": "displayed nonproduct surface chain, its ordinary boundary and coordinate faces",
                   "all_unrestricted_caps_commute": False, "arbitrary_PL_to_Chow": False,
                   "nested_exact_decoration_identification": False, "automatic_promotions": 0})
    return result


def evidence():
    result = receive_packet(fixture())
    result["source_intake"] = {
        "role": "post-blind exact-source and atlas-adapter challenge",
        "strict_blind_packet_sha256": "49fa96433ebc380926d3532648dde98ab914037850ed6949eca328c0db49f001",
        "read_only_mirror": True,
        "source": "arxiv:1907.01699v2, Kimura; revised 2020-05-20",
        "path": "../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex",
        "sha256": "8e3079d58409c47307a334f121f2267b1383d002ffdf355236ec9a959e4d1ddc",
        "metadata_path": "../poly-assist/sources/arxiv/1907.01699v2/metadata.md",
        "metadata_sha256": "61545615cf7a2f6235c056c755dae0fc09a05adeac527a085f0eed2ca34512e1",
        "read_intervals": [[350, 445], [460, 495], [608, 812]],
        "guards": ["smooth projective complex receiver", "named deleted support",
                   "chain and ordinary boundary admissible", "real dimension vs complex codimension",
                   "full face subcomplex", "good terminal ordering", "supported Thom cocycle"],
        "new_source_theorem_imported": False,
        "not_imported": ["general integral cap commutation", "moving lemma implementation",
                         "arbitrary PL-to-Chow return"],
        "orthogonal_reopening": "puncture permits an absolute primitive but forces boundary flux one; the relative obstruction survives",
        "origin": "manual actual Mobius graph and supported cochain construction; source sharpens guards"}
    return result


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
