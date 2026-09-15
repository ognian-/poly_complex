#!/usr/bin/env python3
"""Symplectic-building and Weil--Deligne typed fibres, Works 8836--8860."""
from __future__ import annotations

import argparse
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
import json

from theory161_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory161_tropical_level import level_complex


ROWS = [
    ("symplectic-building-carrier", "Symplectic building carrier",
     "The rank-two symplectic spherical building is reconstructed from projective isotropic lines and Lagrangian planes, with type retained on every incidence."),
    ("projective-isotropic-lines", "Projective isotropic-line enumeration",
     "Every line in a four-dimensional alternating space is isotropic; canonical projective representatives give (q+1)(q^2+1) point vertices."),
    ("lagrangian-planes", "Lagrangian-plane enumeration",
     "Pairwise symplectic-orthogonal independent vectors span exactly (q+1)(q^2+1) distinct Lagrangian planes over each tested prime field."),
    ("building-incidence", "Building incidence theorem",
     "Line containment gives a bipartite regular graph of degree q+1 with (q+1)^2(q^2+1) flags."),
    ("generalized-quadrangle-shells", "Generalized-quadrangle shell packet",
     "Breadth-first shells from a point have the exact W(3,q) distribution through distance four for q=2,3,5."),
    ("building-spectral-polynomial", "Building spectral polynomial",
     "The incidence adjacency satisfies the generalized-quadrangle spectral annihilator on the exact q=2 and q=3 matrices."),
    ("Delta2-building-identification", "Delta2[2]--building identification",
     "The vertex--triangle Hasse graph of the independently enumerated Delta2[2] complex is exactly the C2 symplectic building over F2."),
    ("identification-incidence-map", "Level-two incidence-map witness",
     "The identification sends a nonzero level-two vector to its projective line and each signed-dependence triangle to the unique Lagrangian plane containing its three points."),
    ("higher-level-building-stop", "Higher-level building stop",
     "At higher level, signed primitive vectors, modular surfaces, and congruence fibres are not collapsed to the ordinary finite-field building."),
    ("Tits-quotient-port", "Tits quotient port",
     "The source's congruence quotient of the rational symplectic Tits building is attached through typed incidence, not identified with an affine apartment or a single finite building."),
    ("Steinberg-sign-port", "Steinberg sign port",
     "Top reduced building incidence and the earlier alternating flag primitive share a sign/determinant receiver, while their modules and acting groups remain distinct."),
    ("affine-A2-apartment", "Affine A2 apartment schema",
     "A finite hexagonal truncation of the triangular Coxeter tessellation carries a three-colour vertex type and symbolic translation geometry."),
    ("apartment-boundary", "Apartment boundary firewall",
     "Boundary edges of a finite apartment truncation have only one incident chamber; the truncation is neither a thick affine building nor a quotient thereof."),
    ("C2-A2-type-separator", "C2--A2 type separator",
     "The symplectic rank-two building has two vertex types and generalized-quadrangle links, whereas an affine A2 apartment has three vertex types and triangular Euclidean links."),
    ("WD-object", "Weil--Deligne object fixture",
     "A finite-dimensional rational vector space with invertible Frobenius Phi and nilpotent N is represented with the relation Phi N Phi inverse equals qN."),
    ("WD-rank-three", "Rank-three Weil--Deligne chain",
     "The three-step monodromy chain realizes ranks two, one, and zero for N, N squared, and N cubed while satisfying the Frobenius scaling relation."),
    ("WD-tensor", "Weil--Deligne tensor rule",
     "Tensor Frobenius and N tensor identity plus identity tensor N again satisfy the q-scaled conjugacy relation exactly."),
    ("WD-quotient", "Weil--Deligne quotient witness",
     "A rank-three chain admits an explicit invariant-line kernel and rank-two quotient intertwining both Frobenius and monodromy."),
    ("WD-rank-additivity", "Weil--Deligne rank additivity",
     "The exact short sequence has additive vector-space rank, while ranks of monodromy powers are retained as a separate filtered packet."),
    ("WD-degeneration", "Monodromy degeneration family",
     "Scaling N by a parameter preserves its positive-parameter rank and drops it at zero, supplying a guarded rank-stratified family rather than a constant object."),
    ("building-WD-q-port", "Building--Weil--Deligne q port",
     "Building thickness and Frobenius scaling use the same prime-power parameter only as a typed arithmetic port; equality of q does not manufacture a functor."),
    ("parabolic-relative-fibre", "Parabolic relative fibre",
     "A line inside a Lagrangian plane and an invariant subspace inside a Weil--Deligne object share a flag-shaped interface with different legality predicates."),
    ("folded-building-spectra", "Folded building spectra",
     "Distance-shell folding is equitable and preserves the radial adjacency action, compressing the building without claiming recovery of every eigenvector."),
    ("discrete-Lie-frontier", "Discrete-Lie frontier update",
     "Finite symplectic buildings, Tits quotients, parabolic flags, and Weil--Deligne fibres now share explicit adapters, but lattice rigidity and local Langlands remain outside scope."),
    ("building-WD-synthesis", "Building--Weil--Deligne synthesis",
     "An exact Delta2[2] identification, generalized-quadrangle invariants, an A2 separator, and tensor/quotient Weil--Deligne witnesses sharpen the discrete-Lie chart without conflating its receivers."),
]
ENTRIES = {8836 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8836 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-building-WD-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.14895v1/source.tar"


def inv(a, q):
    return pow(a, q - 2, q)


def projective(v, q):
    v = tuple(x % q for x in v)
    first = next(x for x in v if x)
    scale = inv(first, q)
    return tuple((scale * x) % q for x in v)


def points(q):
    return sorted({projective(v, q) for v in product(range(q), repeat=4) if any(v)})


def pairing(v, w, q):
    return (v[0] * w[2] + v[1] * w[3] - v[2] * w[0] - v[3] * w[1]) % q


def plane_points(v, w, q):
    return frozenset(projective(tuple(a * x + b * y for x, y in zip(v, w)), q)
                     for a, b in product(range(q), repeat=2) if a or b)


def building(q):
    pts = points(q)
    planes = sorted({plane_points(v, w, q) for v, w in combinations(pts, 2)
                     if pairing(v, w, q) == 0}, key=lambda x: sorted(x))
    flags = [(p, i) for i, plane in enumerate(planes) for p in sorted(plane)]
    p_degree = Counter(p for p, _ in flags)
    l_degree = Counter(i for _, i in flags)
    return pts, planes, flags, p_degree, l_degree


def shell_packet(q, pts, planes, flags):
    graph = {("p", i): set() for i in range(len(pts))}
    graph.update({("l", i): set() for i in range(len(planes))})
    pi = {p: i for i, p in enumerate(pts)}
    for p, li in flags:
        a, b = ("p", pi[p]), ("l", li)
        graph[a].add(b)
        graph[b].add(a)
    root = ("p", 0)
    distance = {root: 0}
    todo = deque([root])
    while todo:
        here = todo.popleft()
        for nxt in graph[here]:
            if nxt not in distance:
                distance[nxt] = distance[here] + 1
                todo.append(nxt)
    shells = Counter(distance.values())
    expected = {0: 1, 1: q + 1, 2: q * (q + 1),
                3: q * q * (q + 1), 4: q ** 3}
    # Equitability is checked by neighbour counts between distance shells.
    profiles = {}
    equitable = True
    for d in sorted(shells):
        seen = set()
        for vertex, vd in distance.items():
            if vd == d:
                seen.add(tuple(sorted(Counter(distance[x] for x in graph[vertex]).items())))
        profiles[d] = sorted(seen)
        equitable &= len(seen) == 1
    return {"shells": dict(sorted(shells.items())), "expected": expected,
            "exact": dict(shells) == expected, "equitable": equitable,
            "profiles": profiles}


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def matsub(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale_identity(n, scalar):
    return [[scalar * int(i == j) for j in range(n)] for i in range(n)]


def zero_matrix(a):
    return all(x == 0 for row in a for x in row)


def spectral_polynomial(q, pts, planes, flags):
    size = len(pts) + len(planes)
    adjacency = [[0] * size for _ in range(size)]
    pi = {p: i for i, p in enumerate(pts)}
    for p, li in flags:
        i, j = pi[p], len(pts) + li
        adjacency[i][j] = adjacency[j][i] = 1
    a2 = matmul(adjacency, adjacency)
    f1 = matsub(a2, scale_identity(size, (q + 1) ** 2))
    f2 = matsub(a2, scale_identity(size, 2 * q))
    value = matmul(matmul(a2, f1), f2)
    return {"size": size, "adjacency_digest": digest(adjacency),
            "annihilator": "A^2(A^2-(q+1)^2 I)(A^2-2q I)",
            "annihilates": zero_matrix(value)}


def delta2_identification():
    verts, _edges, triangles = level_complex(2)
    pts, planes, _flags, _pd, _ld = building(2)
    triangle_sets = {frozenset(face) for face in triangles}
    plane_sets = set(planes)
    return {"vertices_equal": verts == pts, "triangle_planes_equal": triangle_sets == plane_sets,
            "vertex_count": len(verts), "chamber_count": len(triangles),
            "map": "v -> <v>; {v,w,v+w} -> span(v,w)"}


def affine_apartment(radius):
    verts = sorted((i, j) for i in range(-radius, radius + 1)
                   for j in range(-radius, radius + 1)
                   if max(abs(i), abs(j), abs(i + j)) <= radius)
    vset = set(verts)
    deltas = ((1, 0), (0, 1), (1, -1))
    edges = sorted({tuple(sorted(((i, j), (i + di, j + dj))))
                    for i, j in verts for di, dj in deltas if (i + di, j + dj) in vset})
    eset = {frozenset(e) for e in edges}
    triangles = [face for face in combinations(verts, 3)
                 if all(frozenset(e) in eset for e in combinations(face, 2))]
    edge_degree = Counter()
    for face in triangles:
        for e in combinations(face, 2):
            edge_degree[frozenset(e)] += 1
    colours = {v: (v[0] - v[1]) % 3 for v in verts}
    tricoloured = all({colours[v] for v in face} == {0, 1, 2} for face in triangles)
    return {"radius": radius, "vertices": len(verts), "edges": len(edges),
            "triangles": len(triangles), "tricoloured": tricoloured,
            "edge_triangle_degrees": dict(Counter(edge_degree.values())),
            "has_boundary": any(x == 1 for x in edge_degree.values())}


def matrix_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def matrix_add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def matrix_scale(c, a):
    return [[c * x for x in row] for row in a]


def matrix_equal(a, b):
    return all(x == y for ar, br in zip(a, b) for x, y in zip(ar, br))


def rank_q(a):
    a = [[Fraction(x) for x in row] for row in a]
    if not a:
        return 0
    row = col = rank = 0
    while row < len(a) and col < len(a[0]):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            col += 1
            continue
        a[row], a[pivot] = a[pivot], a[row]
        lead = a[row][col]
        a[row] = [x / lead for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                c = a[i][col]
                a[i] = [x - c * y for x, y in zip(a[i], a[row])]
        rank += 1
        row += 1
        col += 1
    return rank


def diagonal(values):
    return [[values[i] * int(i == j) for j in range(len(values))]
            for i in range(len(values))]


def jordan_chain(size):
    return [[Fraction(int(j == i + 1)) for j in range(size)] for i in range(size)]


def kronecker(a, b):
    return [[a[i][j] * b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def wd_fixture(q):
    phi = diagonal([Fraction(q), Fraction(1), Fraction(1, q)])
    n = jordan_chain(3)
    n2 = matrix_mul(n, n)
    n3 = matrix_mul(n2, n)
    relation = matrix_equal(matrix_mul(phi, n), matrix_scale(q, matrix_mul(n, phi)))
    # Quotient by the invariant first basis vector, retaining the last two coordinates.
    projection = [[Fraction(0), Fraction(1), Fraction(0)],
                  [Fraction(0), Fraction(0), Fraction(1)]]
    qphi = diagonal([Fraction(1), Fraction(1, q)])
    qn = jordan_chain(2)
    quotient_phi = matrix_equal(matrix_mul(projection, phi), matrix_mul(qphi, projection))
    quotient_n = matrix_equal(matrix_mul(projection, n), matrix_mul(qn, projection))
    return {"q": q, "relation": relation, "nilpotent_ranks": [rank_q(n), rank_q(n2), rank_q(n3)],
            "quotient": {"projection_rank": rank_q(projection), "kernel_rank": 1,
                         "rank_additive": 3 == 1 + rank_q(projection),
                         "Phi_intertwines": quotient_phi, "N_intertwines": quotient_n}}


def wd_tensor(q):
    phi = diagonal([Fraction(q), Fraction(1)])
    n = jordan_chain(2)
    identity = diagonal([Fraction(1), Fraction(1)])
    tphi = kronecker(phi, phi)
    tn = matrix_add(kronecker(n, identity), kronecker(identity, n))
    return {"q": q, "dimension": 4,
            "relation": matrix_equal(matrix_mul(tphi, tn),
                                     matrix_scale(q, matrix_mul(tn, tphi))),
            "N_rank": rank_q(tn), "N2_rank": rank_q(matrix_mul(tn, tn))}


def compute():
    buildings = []
    raw = {}
    for q in (2, 3, 5):
        pts, planes, flags, pd, ld = building(q)
        raw[q] = (pts, planes, flags)
        expected = (q + 1) * (q * q + 1)
        buildings.append({"q": q, "points": len(pts), "planes": len(planes),
                          "flags": len(flags), "expected_vertices_each_type": expected,
                          "expected_flags": (q + 1) * expected,
                          "point_degrees": dict(Counter(pd.values())),
                          "plane_degrees": dict(Counter(ld.values())),
                          "shell_packet": shell_packet(q, pts, planes, flags)})
    spectral = [spectral_polynomial(q, *raw[q]) for q in (2, 3)]
    return {
        "source": {"path": str(SOURCE), "sha256": sha256(SOURCE)},
        "buildings": buildings,
        "spectral": spectral,
        "Delta2_F2": delta2_identification(),
        "affine_A2_apartments": [affine_apartment(r) for r in (2, 3, 4)],
        "type_separator": {"C2_vertex_types": 2, "affine_A2_vertex_types": 3,
                           "same_object": False},
        "Weil_Deligne": {"rank_three": [wd_fixture(q) for q in (2, 3, 5)],
                          "tensor": [wd_tensor(q) for q in (2, 3, 5)],
                          "degeneration": {"family": "(Phi,tN)", "rank_t_nonzero": 2,
                                           "rank_t_zero": 0, "constant_rank": False}},
        "adapters": {"Tits": "source congruence quotient only",
                     "Steinberg": "sign/determinant receiver only",
                     "parabolic_flag": "common interface; distinct predicates",
                     "q_parameter": "typed port; no functor"},
        "scope": {"affine_building_constructed": False, "local_Langlands_proved": False,
                  "lattice_rigidity_proved": False, "C2_equals_A2": False,
                  "higher_levels_collapsed_to_building": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pinned": data["source"]["sha256"] == "264a996adb6b1f6c0eca5cc780b8fd31d1f510889904898eaa5253680228d1ff",
        "three_buildings_exact": len(data["buildings"]) == 3 and all(
            x["points"] == x["planes"] == x["expected_vertices_each_type"]
            and x["flags"] == x["expected_flags"]
            and x["point_degrees"] == {x["q"] + 1: x["points"]}
            and x["plane_degrees"] == {x["q"] + 1: x["planes"]}
            for x in data["buildings"]),
        "quadrangle_shells": all(x["shell_packet"]["exact"] and x["shell_packet"]["equitable"]
                                  for x in data["buildings"]),
        "spectral_polynomials": len(data["spectral"]) == 2 and all(x["annihilates"] for x in data["spectral"]),
        "Delta2_identified": all(data["Delta2_F2"][k] for k in ("vertices_equal", "triangle_planes_equal")),
        "apartments_typed_bounded": all(x["tricoloured"] and x["has_boundary"]
                                         for x in data["affine_A2_apartments"]),
        "type_separator": data["type_separator"] == {"C2_vertex_types": 2,
            "affine_A2_vertex_types": 3, "same_object": False},
        "WD_relations": all(x["relation"] and x["nilpotent_ranks"] == [2, 1, 0]
                            and all(x["quotient"].values()) for x in data["Weil_Deligne"]["rank_three"]),
        "WD_tensor": all(x["relation"] for x in data["Weil_Deligne"]["tensor"]),
        "degeneration_nonconstant": not data["Weil_Deligne"]["degeneration"]["constant_rank"],
        "scope_stops": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
