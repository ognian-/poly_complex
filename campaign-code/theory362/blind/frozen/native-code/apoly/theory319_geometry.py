"""Literal supported triple faces and overlap cube on a nonproduct six-chain.

The algebraic carrier is (P1)^3.  The semialgebraic chain support is NOT a
Cartesian product: one specified six-simplex away from all divisors is
removed.  This is not a nonproduct algebraic-threefold or generic moving
lemma service.  All finite-chain and cochain identities use integers.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json

from theory313_geometry import boundary, clean, product_chain
from theory318_geometry import digest, encoded

SCHEMA = "Theory319SupportedTripleInput-v1"
RECEIVER = "nonproduct-six-chain-supported-triple-overlap"
# A=1+i, B=-1+i, C=-i, q=2i/3, O=0.  O is terminal in every incident face.
POINTS = ((Q(1), Q(1)), (Q(-1), Q(1)), (Q(0), Q(-1)),
          (Q(0), Q(2, 3)), (Q(0), Q(0)))
ZERO = 4
THOM = (1, 2, 4)
ETA = (1, 2)
OFF_FACE = (0, 1, 3)


def disk():
    return {(0, 1, 3): 1, (1, 3, 4): -1, (0, 3, 4): 1,
            (1, 2, 4): 1, (0, 2, 4): -1}


def triple_product(first, second, third):
    nested = product_chain(product_chain(first, second), third)
    return {tuple((a[0], a[1], b) for a, b in simplex): c
            for simplex, c in nested.items()}


@lru_cache(maxsize=1)
def _whole():
    return triple_product(disk(), disk(), disk())


@lru_cache(maxsize=1)
def _removable():
    return tuple(sorted(triple_product({OFF_FACE: 1}, {OFF_FACE: 1},
                                       {OFF_FACE: 1}).items()))


def chain(shuffle_index=0):
    out = dict(_whole())
    simplex, coefficient = _removable()[shuffle_index]
    if out.pop(simplex) != coefficient:
        raise AssertionError("removed simplex orientation mismatch")
    return out


def cochain(simplex, axes_with_eta=()):
    """Ordered AW product of three pulled-back eta (deg1) or T (deg2)."""
    degrees = [1 if i in axes_with_eta else 2 for i in range(3)]
    if len(simplex) != 1 + sum(degrees):
        return 0
    offset = 0
    for axis, degree in enumerate(degrees):
        projected = tuple(v[axis] for v in simplex[offset:offset+degree+1])
        if projected != (ETA if degree == 1 else THOM):
            return 0
        offset += degree
    return 1


def cap(c, axis, pole=ZERO):
    if pole != ZERO:
        return {}
    out = defaultdict(int)
    for simplex, coefficient in c.items():
        if len(simplex) >= 3 and tuple(v[axis] for v in simplex[:3]) == THOM:
            out[simplex[2:]] += coefficient
    return clean(out)


def evaluate(c, eta_axes=()):
    return sum(coefficient * cochain(simplex, eta_axes)
               for simplex, coefficient in c.items())


def _faces_of_degree(c, degree):
    return {tuple(simplex[i] for i in indices)
            for simplex in c for indices in combinations(range(len(simplex)), degree+1)}


def _face_chain(axes):
    factors = [{(ZERO,): 1} if axis in axes else disk() for axis in range(3)]
    return triple_product(*factors)


def _dim(c, axes):
    largest = -1
    for simplex in c:
        selected = [v for v in simplex if all(v[a] == ZERO for a in axes)]
        largest = max(largest, len(selected)-1)
    return largest


def _rational_disk_checks():
    twice_area = Q(0)
    for t, coefficient in disk().items():
        p, q, r = (POINTS[v] for v in t)
        det = (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
        if coefficient*det <= 0:
            raise AssertionError("disk orientation differs from complex orientation")
        twice_area += coefficient*det
    if twice_area != 4 or boundary(disk()) != {(0,1):1, (1,2):1, (0,2):-1}:
        raise AssertionError("literal subdivided disk boundary or area failed")
    # The deleted point1 is strictly outside triangle ABC: x=1 forces A.
    if POINTS[0] != (1,1) or any(p[0] >= 1 for p in POINTS[1:]):
        raise AssertionError("deleted-point separator failed")
    # Every point of the removed factor triangle has Im(z)>=2/3 >0.
    if min(POINTS[v][1] for v in OFF_FACE) != Q(2,3):
        raise AssertionError("removed support meets the divisor")
    return {"vertices": [[str(a), str(b)] for a,b in POINTS],
            "oriented_triangles": encoded(disk()), "area": "2",
            "removed_factor_Im_lower_bound": "2/3",
            "deleted_point_one_outside_disk": True,
            "terminal_divisor_vertex": ZERO}


@lru_cache(maxsize=1)
def _overlap_checks():
    D = disk()
    V = {s:c for s,c in D.items() if ZERO in s}
    L = boundary(V)
    def eta(edge):
        return int(edge == ETA)
    for t in D:
        delta = sum((-1)**j * eta(t[:j]+t[j+1:]) for j in range(3))
        if delta != int(t == THOM):
            raise AssertionError("literal supported disk primitive failed")
    if sum(c*eta(e) for e,c in L.items()) != 1:
        raise AssertionError("local Cech link period lost")
    if sum(c*eta(e) for e,c in boundary(D).items()) != 1:
        raise AssertionError("absolute primitive boundary flux lost")
    # Every nontrivial member of the degree-lowering primitive cube.
    checks = []
    for size in range(1,4):
        degree = 6-size
        relevant = _faces_of_degree(_whole(), degree+1)
        for S in combinations(range(3), size):
            for simplex in relevant:
                lhs = sum((-1)**j * cochain(simplex[:j]+simplex[j+1:], S)
                          for j in range(len(simplex)))
                rhs = sum((-1)**j * cochain(simplex, tuple(a for a in S if a != axis))
                          for j,axis in enumerate(S))
                if lhs != rhs:
                    raise AssertionError("supported overlap cube differential failed")
            factors = [L if a in S else D for a in range(3)]
            period = evaluate(triple_product(*factors), S)
            if period != 1:
                raise AssertionError("higher overlap period lost")
            checks.append({"eta_axes": list(S), "cochain_degree": degree,
                           "coboundary_simplex_checks": len(relevant),
                           "ordered_link_product_period": period})
    torus = triple_product(L,L,L)
    if boundary(torus) or evaluate(torus,(0,1,2)) != 1:
        raise AssertionError("triple overlap torus class lost")
    return {"disk_Thom_period": 1, "disk_absolute_primitive_exists": True,
            "disk_relative_primitive_vanishing_on_boundary_exists": False,
            "primitive_edge": list(ETA), "primitive_value": 1,
            "local_star_triangles": len(V), "local_link_edges": len(L),
            "local_link_period": 1, "disk_boundary_flux": 1,
            "cube_checks": checks, "triple_overlap_torus_simplices": len(torus),
            "triple_overlap_torus_sha256": digest(torus),
            "triple_overlap_torus_period": 1,
            "cube_differential": "d A_S=sum_{i in S}(-1)^(number of earlier elements in S) A_(S minus i)"}


@lru_cache(maxsize=4)
def _checks(shuffle_index):
    disk_receipt = _rational_disk_checks()
    xi = chain(shuffle_index)
    bd = boundary(xi)
    removed, removed_coefficient = _removable()[shuffle_index]
    if not bd or boundary(bd):
        raise AssertionError("nonproduct ordinary boundary identity failed")
    if any(ZERO in v for v in removed):
        raise AssertionError("removed simplex meets a coordinate divisor")
    if any(cap({removed:removed_coefficient},a) for a in range(3)):
        raise AssertionError("support surgery changed a Thom cap")
    face_receipts=[]
    for r in range(1,4):
        for axes in combinations(range(3),r):
            expected = _face_chain(axes)
            bdexpected = boundary(expected)
            for order in permutations(axes):
                image, bdimage = xi, bd
                for axis in order:
                    image, bdimage = cap(image,axis), cap(bdimage,axis)
                if image != expected or bdimage != bdexpected:
                    raise AssertionError("actual supported face/order/boundary mismatch")
            dim, bdim = _dim(xi,axes), _dim(bd,axes)
            if dim > 6-2*r or bdim > 5-2*r:
                raise AssertionError("chain or ordinary boundary is not admissible")
            face_receipts.append({"axes":list(axes), "chain_dimension":dim,
                                  "boundary_dimension":bdim,
                                  "top_simplices":len(expected),
                                  "ordinary_boundary_simplices":len(bdexpected),
                                  "sha256":digest(expected),
                                  "all_factor_orders_equal":True})
    # The three six-dimensional primitive choices must retain ordinary flux.
    fluxes=[evaluate(bd,(a,)) for a in range(3)]
    if evaluate(xi) != 1 or fluxes != [1,1,1]:
        raise AssertionError("triple Thom period or boundary transgression lost")
    link=boundary({s:c for s,c in disk().items() if ZERO in s})
    torus=triple_product(link,link,link)
    if not set(torus).issubset(_faces_of_degree(xi,3)):
        raise AssertionError("triple overlap torus escaped nonproduct support")
    # Explicit hostile: a lone staircase has noncommuting triple caps, and
    # its ordinary boundary hits the triple point (not delta-admissible).
    h = ((1,1,1),(2,1,1),(4,1,1),(4,2,1),(4,4,1),(4,4,2),(4,4,4))
    forward, backward = {h:1}, {h:1}
    for a in (0,1,2):
        forward = cap(forward,a)
    for a in (2,1,0):
        backward = cap(backward,a)
    if forward == backward or _dim(boundary({h:1}),(0,1,2)) != 0:
        raise AssertionError("unsupported arbitrary-simplex hostile disappeared")
    return {"unit_product_top_simplices":len(_whole()),
            "unit_nonproduct_top_simplices":len(xi),
            "unit_nonproduct_sha256":digest(xi),
            "unit_ordinary_boundary_simplices":len(bd),
            "unit_ordinary_boundary_sha256":digest(bd),
            "ordinary_boundary_nonzero":True, "boundary_squared_zero":True,
            "removed_simplex":encoded({removed:removed_coefficient}),
            "removed_simplex_disjoint_all_divisors":True,
            "support_not_a_Cartesian_product":True,
            "all_coordinate_projections_are_full_disk":True,
            "algebraic_carrier_is_product":True,
            "disk_geometry":disk_receipt,
            "nonempty_coordinate_face_receipts":face_receipts,
            "infinity_face_intersections":0,
            "all_26_coordinate_face_choices_admissible":True,
            "nonempty_triple_intersections":1,
            "all_six_triple_cap_orders_equal":True,
            "unit_triple_intersection":encoded({((4,4,4),):1}),
            "unit_triple_Thom_period":1,
            "unit_boundary_primitive_fluxes":fluxes,
            "triple_overlap_torus_supported_on_nonproduct_chain":True,
            "supported_overlap_cube":deepcopy(_overlap_checks()),
            "hostile_lone_simplex":encoded({h:1}),
            "hostile_forward_triple_cap":encoded(forward),
            "hostile_reverse_triple_cap":encoded(backward),
            "hostile_boundary_triple_intersection_dimension":0,
            "hostile_required_boundary_dimension_upper_bound":-1,
            "all_unrestricted_caps_commute":False}


def fixture():
    return {"schema":SCHEMA, "receiver":RECEIVER, "coefficient":"Z",
            "endpoints":[[0,2],[3,5],[-1,4]], "multiplicity":1,
            "removed_shuffle":0}


def receive_packet(packet):
    fields={"schema","receiver","coefficient","endpoints","multiplicity","removed_shuffle"}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError("exact supported triple packet fields required")
    if packet["schema"] != SCHEMA or packet["receiver"] != RECEIVER or packet["coefficient"] != "Z":
        raise ValueError("named integral triple receiver required")
    ends=packet["endpoints"]
    if type(ends) is not list or len(ends) != 3 or any(
        type(pair) is not list or len(pair) != 2 or
        any(type(x) is not int or abs(x)>100 for x in pair) or pair[0] == pair[1]
        for pair in ends):
        raise ValueError("three bounded distinct integer endpoint pairs required")
    m=packet["multiplicity"]
    if type(m) is not int or not -10 <= m <= 10 or m == 0:
        raise ValueError("nonzero literal integral multiplicity bounded by ten required")
    k=packet["removed_shuffle"]
    if type(k) is not int or not 0 <= k < 90:
        raise ValueError("literal off-divisor shuffle index zero through89 required")
    from theory315_geometry import algebraic_local_comparison
    graphs=[algebraic_local_comparison(*pair) for pair in ends]
    result=deepcopy(_checks(k))
    result.update({"schema":"Theory319SupportedTriple-v1", "input":deepcopy(packet),
                   "output_kind":"SupportedNonproductTripleOverlapComparison",
                   "algebraic_graphs":graphs, "normal_degree":2, "chain_degree":6,
                   "deleted_support":"z0=1 or z1=1 or z2=1; entire chain avoids it",
                   "multiplicity":m, "triple_Thom_period":m,
                   "boundary_primitive_fluxes":[m,m,m],
                   "represented_chain_sha256":digest({s:m*c for s,c in chain(k).items()}),
                   "count_and_face_digest_scope":"unit generator; multiply all chains by input multiplicity",
                   "scope":"literal nonproduct semialgebraic six-chain and supported face/overlap cube",
                   "nonproduct_algebraic_threefold_claimed":False,
                   "arbitrary_PL_to_Chow":False,
                   "full_geometric_higher_comparison":False,
                   "automatic_promotions":0})
    return result


def evidence():
    result=receive_packet(fixture())
    root=Path(__file__).resolve().parents[1]
    result["baseline_commit"]="1d72a693f0d4f70f5b0ef6819bb10860c16190ac"
    result["local_evidence_pins"]=[
        {"path":path,"sha256":sha256((root/path).read_bytes()).hexdigest()}
        for path in ["theory319-geometry.md","apoly/theory319_geometry.py",
                     "tests/test_theory319_geometry.py","apoly/theory313_geometry.py",
                     "apoly/theory318_geometry.py","apoly/theory315_geometry.py"]]
    result["source_intake"]={
        "role":"post-blind exact-source/atlas-adapter guard challenge",
        "strict_blind_packet":"theory319-blind-geometry.md",
        "strict_blind_packet_sha256":"3a1706fcce78fd775fa70efba93598fce88cfd7c4ba95b4bd884db7e46c0b432",
        "read_only_mirror":True,
        "source":"arxiv:1907.01699v2, Kimura; revised2020-05-20",
        "path":"../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex",
        "sha256":"8e3079d58409c47307a334f121f2267b1383d002ffdf355236ec9a959e4d1ddc",
        "metadata_path":"../poly-assist/sources/arxiv/1907.01699v2/metadata.md",
        "metadata_sha256":"61545615cf7a2f6235c056c755dae0fc09a05adeac527a085f0eed2ca34512e1",
        "read_intervals":[[350,495],[608,812]],
        "new_source_theorem_imported":False,
        "guard_result":"literal full face subcomplexes; terminal poles; chain AND boundary admissibility; integral supported normal classes; source generic rational theorem not promoted"}
    return result


if __name__ == "__main__":
    print(json.dumps(evidence(),sort_keys=True,indent=2))
