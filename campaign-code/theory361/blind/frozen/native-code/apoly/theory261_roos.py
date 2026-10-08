"""Exact finite-prefix pilots for homotopy-corrected cohomological Roos maps.

The mathematical countable-tower theorem is in theory261-homotopy-roos.md.
This module never infers an infinite tower from a checked finite prefix.
Matrices act on column vectors; all supplied coefficients are integral.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
import json

from theory258_constructors import (
    GuardError, Matrix, Q, fields, identity, integer, matrix, require, sequence, zero,
)
from theory260_receivers import graph_contraction


SCHEMA = "Theory261HomotopyRoos-v1"


class EquationFailure(Exception):
    """A well-shaped supplied mathematical equation fails, with exact defect."""

    def __init__(self, kind, index, degree, defect):
        self.receipt = {"kind": kind, "index": index, "degree": degree,
                        "defect": defect.encoded(True)}
        super().__init__(kind)


def equation(lhs, rhs, kind, index=None, degree=None):
    defect = lhs + -rhs
    if defect != zero(defect.rows, defect.cols):
        raise EquationFailure(kind, index, degree, defect)


def placed(rows, cols, pieces):
    """Assemble a matrix from disjoint addressed blocks (no implicit padding)."""
    data = [[Q(0) for _ in range(cols)] for _ in range(rows)]
    occupied = set()
    for r, c, a in pieces:
        assert 0 <= r <= rows-a.rows and 0 <= c <= cols-a.cols
        for i in range(a.rows):
            for j in range(a.cols):
                assert (r+i, c+j) not in occupied
                occupied.add((r+i, c+j))
                data[r+i][c+j] = a.data[i][j]
    return Matrix(rows, cols, tuple(map(tuple, data)))


def offsets(sizes):
    out, total = [], 0
    for n in sizes:
        out.append(total)
        total += n
    return out, total


def diagonal(maps):
    ro, nr = offsets([a.rows for a in maps])
    co, nc = offsets([a.cols for a in maps])
    return placed(nr, nc, [(r, c, a) for r, c, a in zip(ro, co, maps)])


@dataclass(frozen=True)
class Stage:
    name: str
    ranks: tuple[int, int]
    d: Matrix


@dataclass(frozen=True)
class Tower:
    stages: tuple[Stage, ...]
    bonds: tuple[tuple[Matrix, Matrix], ...]


@dataclass(frozen=True)
class Roos:
    ranks: tuple[int, int, int]
    differentials: tuple[Matrix, Matrix]
    vertices: tuple[int, int]
    edges: tuple[int, int]

    def encoded(self):
        return {"ranks": list(self.ranks),
                "differentials": [d.encoded(True) for d in self.differentials],
                "convention": "D(x,y)=(dx,delta*x-dy)",
                "boundary": "N stages and N-1 equations; terminal stage is free"}


def parse_tower(raw):
    fields(raw, "stages bonds")
    stages, bonds = sequence(raw["stages"]), sequence(raw["bonds"])
    require(1 <= len(stages) <= 12, "finite prefix requires 1 through 12 stages")
    require(len(bonds) == len(stages)-1, "one bond from stage n+1 to n")
    parsed = []
    for stage in stages:
        fields(stage, "name ranks differential")
        require(type(stage["name"]) is str and bool(stage["name"]), "nonempty stage name required")
        ranks = sequence(stage["ranks"])
        require(len(ranks) == 2, "two cochain degrees 0 and 1 required")
        ranks = tuple(integer(n) for n in ranks)
        require(all(0 <= n <= 32 for n in ranks), "per-stage rank cap: 0 through 32")
        parsed.append(Stage(stage["name"], ranks, matrix(stage["differential"], ranks[1], ranks[0], True)))
    require(all(sum(s.ranks[q] for s in parsed) <= 96 for q in (0, 1)),
            "prefix total rank cap: 96 in each internal cochain degree")
    arrows = []
    for n, bond in enumerate(bonds):
        fields(bond, "degree0 degree1")
        target, source = parsed[n], parsed[n+1]
        arrow = tuple(matrix(bond["degree"+str(q)], target.ranks[q], source.ranks[q], True)
                      for q in (0, 1))
        equation(target.d*arrow[0], arrow[1]*source.d, "bond-is-not-a-cochain-map", n, 0)
        arrows.append(arrow)
    return Tower(tuple(parsed), tuple(arrows))


def shifted(tower_source, tower_target, maps, source_degree, target_degree):
    """Edge-row map x |-> (maps[n] x[n+1]) from all source stages."""
    ro, nr = offsets([s.ranks[target_degree] for s in tower_target.stages[:-1]])
    co, nc = offsets([s.ranks[source_degree] for s in tower_source.stages])
    return placed(nr, nc, [(ro[n], co[n+1], a) for n, a in enumerate(maps)])


def roos(tower):
    ranks_v = tuple(sum(s.ranks[q] for s in tower.stages) for q in (0, 1))
    ranks_e = tuple(sum(s.ranks[q] for s in tower.stages[:-1]) for q in (0, 1))
    deltas = []
    for q in (0, 1):
        ro, nr = offsets([s.ranks[q] for s in tower.stages[:-1]])
        co, nc = offsets([s.ranks[q] for s in tower.stages])
        pieces = [(ro[n], co[n], identity(s.ranks[q])) for n, s in enumerate(tower.stages[:-1])]
        pieces += [(ro[n], co[n+1], -bond[q]) for n, bond in enumerate(tower.bonds)]
        deltas.append(placed(nr, nc, pieces))
    dv = diagonal([s.d for s in tower.stages])
    de = diagonal([s.d for s in tower.stages[:-1]])
    r = (ranks_v[0], ranks_v[1]+ranks_e[0], ranks_e[1])
    d0 = placed(r[1], r[0], [(0, 0, dv), (ranks_v[1], 0, deltas[0])])
    d1 = placed(r[2], r[1], [(0, 0, deltas[1]), (0, ranks_v[1], -de)])
    assert d1*d0 == zero(r[2], r[0])
    return Roos(r, (d0, d1), ranks_v, ranks_e)


def parse_maps(raw, source, target):
    require(len(source.stages) == len(target.stages), "source and target must use the same finite index prefix")
    maps = sequence(raw)
    require(len(maps) == len(source.stages), "one supplied map per stage")
    out = []
    for n, (a, s, t) in enumerate(zip(maps, source.stages, target.stages)):
        fields(a, "degree0 degree1")
        u = tuple(matrix(a["degree"+str(q)], t.ranks[q], s.ranks[q], True) for q in (0, 1))
        equation(t.d*u[0], u[1]*s.d, "stage-is-not-a-cochain-map", n, 0)
        out.append(u)
    return tuple(out)


def total_maps(source, target, maps, homotopies):
    """R(u,h)(x,y)=(U*x,U_edge*y+H*x); requires independently checked inputs."""
    sr, tr = roos(source), roos(target)
    uv = [diagonal([u[q] for u in maps]) for q in (0, 1)]
    ue = [diagonal([u[q] for u in maps[:-1]]) for q in (0, 1)]
    correction = shifted(source, target, homotopies, 1, 0)
    degree1 = placed(tr.ranks[1], sr.ranks[1], [
        (0, 0, uv[1]), (tr.vertices[1], 0, correction),
        (tr.vertices[1], sr.vertices[1], ue[0])])
    return (uv[0], degree1, ue[1])


def checked_map(payload):
    fields(payload, "coefficient source target maps homotopies")
    require(payload["coefficient"] == "Z", "integral cochain matrices require coefficient Z")
    source, target = parse_tower(payload["source"]), parse_tower(payload["target"])
    maps = parse_maps(payload["maps"], source, target)
    supplied = sequence(payload["homotopies"])
    require(len(supplied) == len(source.bonds), "one degree-minus-one homotopy per bond")
    homotopies = []
    for n, raw in enumerate(supplied):
        h = matrix(raw, target.stages[n].ranks[0], source.stages[n+1].ranks[1], True)
        f, g, u, v = source.bonds[n], target.bonds[n], maps[n], maps[n+1]
        equation(u[0]*f[0] + -(g[0]*v[0]), h*source.stages[n+1].d,
                 "bond-homotopy-equation-fails", n, 0)
        equation(u[1]*f[1] + -(g[1]*v[1]), target.stages[n].d*h,
                 "bond-homotopy-equation-fails", n, 1)
        homotopies.append(h)
    total = total_maps(source, target, maps, homotopies)
    sr, tr = roos(source), roos(target)
    for q in (0, 1):
        assert tr.differentials[q]*total[q] == total[q+1]*sr.differentials[q]
    return source, target, maps, tuple(homotopies), total


def homotopy_roos_map(payload):
    source, target, maps, homotopies, total = checked_map(payload)
    return {"status": "constructed", "source_roos": roos(source).encoded(),
            "target_roos": roos(target).encoded(),
            "maps": [u.encoded(True) for u in total],
            "edge_homotopies": [h.encoded(True) for h in homotopies],
            "chain_equations_verified": True,
            "equation": "u_n*f_n-g_n*u_(n+1)=d*h_n+h_n*d",
            "formula": "R(u,h)(x,y)=(U*x,U_edge*y+H*x)",
            "prefix_stages": len(source.stages), "countable_extension_certified": False}


def composite_payload(first, second):
    require(first["target"] == second["source"], "composition requires the exact supplied middle tower, including names")
    a, b = checked_map(first), checked_map(second)
    require(first["coefficient"] == second["coefficient"] == "Z", "coefficient mismatch")
    maps = [{"degree"+str(q): (v[q]*u[q]).encoded(True) for q in (0, 1)}
            for u, v in zip(a[2], b[2])]
    homotopies = [(b[2][n][0]*h + b[3][n]*a[2][n+1][1]).encoded(True)
                  for n, h in enumerate(a[3])]
    out = {"coefficient": "Z", "source": deepcopy(first["source"]),
           "target": deepcopy(second["target"]), "maps": maps, "homotopies": homotopies}
    c = checked_map(out)
    assert all(c[4][q] == b[4][q]*a[4][q] for q in range(3))
    return out


def homotopy_roos_composition(payload):
    fields(payload, "first second")
    first, second = payload["first"], payload["second"]
    # Validate outer records before asking for their middle-object fields.
    checked_map(first)
    checked_map(second)
    out = composite_payload(first, second)
    return {**homotopy_roos_map(out), "composite_payload": out,
            "strict_composition_verified": True,
            "composition_law": "h_(v*u),n=v_n*h_u,n+h_v,n*u_(n+1)"}


def total_homotopies(source, target, stage_homotopies):
    """Degree -1 map A(x,y)=(a*x,-a_edge*y) in the two-term pilot."""
    sr, tr = roos(source), roos(target)
    av, ae = diagonal(stage_homotopies), diagonal(stage_homotopies[:-1])
    k1 = placed(tr.ranks[0], sr.ranks[1], [(0, 0, av)])
    k2 = placed(tr.ranks[1], sr.ranks[2], [(tr.vertices[1], 0, -ae)])
    return k1, k2


def homotopy_roos_coherence(payload):
    fields(payload, "first second stage_homotopies")
    first, second = payload["first"], payload["second"]
    a, b = checked_map(first), checked_map(second)
    require(first["source"] == second["source"] and first["target"] == second["target"],
            "coherence requires identical named source and target towers")
    source, target = a[:2]
    raw = sequence(payload["stage_homotopies"])
    require(len(raw) == len(source.stages), "one degree-minus-one stage homotopy required per stage")
    hs = tuple(matrix(h, t.ranks[0], s.ranks[1], True)
               for h, s, t in zip(raw, source.stages, target.stages))
    for n, h in enumerate(hs):
        equation(b[2][n][0] + -a[2][n][0], h*source.stages[n].d,
                 "stage-comparison-homotopy-fails", n, 0)
        equation(b[2][n][1] + -a[2][n][1], target.stages[n].d*h,
                 "stage-comparison-homotopy-fails", n, 1)
    for n in range(len(source.bonds)):
        equation(b[3][n] + -a[3][n], hs[n]*source.bonds[n][1] + -(target.bonds[n][0]*hs[n+1]),
                 "edge-coherence-law-fails", n, -1)
    k1, k2 = total_homotopies(source, target, hs)
    sr, tr = roos(source), roos(target)
    differences = (k1*sr.differentials[0],
                   tr.differentials[0]*k1 + k2*sr.differentials[1],
                   tr.differentials[1]*k2)
    assert all(b[4][q] + -a[4][q] == differences[q] for q in range(3))
    return {"status": "constructed", "homotopies": [k1.encoded(True), k2.encoded(True)],
            "homotopy_identity_verified": True,
            "coherence_law": "h'_n-h_n=a_n*f_n-g_n*a_(n+1)",
            "scope": "two internal cochain degrees; degree-minus-two correction is zero",
            "countable_extension_certified": False}


def encoded_tower(stages, bonds):
    return {"stages": [{"name": s.name, "ranks": list(s.ranks), "differential": s.d.encoded(True)}
                       for s in stages],
            "bonds": [{"degree0": f[0].encoded(True), "degree1": f[1].encoded(True)} for f in bonds]}


def identity_payload(tower_raw):
    tower = parse_tower(tower_raw)
    return {"coefficient": "Z", "source": deepcopy(tower_raw), "target": deepcopy(tower_raw),
            "maps": [{"degree"+str(q): identity(s.ranks[q]).encoded(True) for q in (0, 1)}
                     for s in tower.stages],
            "homotopies": [zero(tower.stages[n].ranks[0], tower.stages[n+1].ranks[1]).encoded(True)
                            for n in range(len(tower.bonds))]}


def graph_roos_split(payload):
    fields(payload, "coefficient graphs bonds")
    require(payload["coefficient"] == "Z", "coefficient-natural graph Roos splitting requires Z matrices")
    graphs, bonds = sequence(payload["graphs"]), sequence(payload["bonds"])
    require(1 <= len(graphs) <= 12, "finite prefix requires 1 through 12 graphs")
    require(len(bonds) == len(graphs)-1, "one graph cochain bond from n+1 to n")
    # Check our tighter pilot cap before invoking the inherited graph constructor.
    for graph in graphs:
        fields(graph, "vertices edges")
        require(0 <= integer(graph["vertices"]) <= 32 and len(sequence(graph["edges"])) <= 32,
                "Roos graph pilot cap: at most 32 vertices and 32 edges per stage")
    require(sum(g["vertices"] for g in graphs) <= 96 and sum(len(g["edges"]) for g in graphs) <= 96,
            "Roos graph prefix total cap: 96 vertices and 96 edges")
    cs = [graph_contraction(g) for g in graphs]
    stages = tuple(Stage("graph-"+str(n), (c["d"].cols, c["d"].rows), c["d"]) for n, c in enumerate(cs))
    source_raw = {"stages": encoded_tower(stages, ())["stages"], "bonds": deepcopy(bonds)}
    source = parse_tower(source_raw)
    hs = tuple(Stage("cohomology-"+str(n), (c["i0"].cols, c["i1"].cols),
                     zero(c["i1"].cols, c["i0"].cols)) for n, c in enumerate(cs))
    h_bonds = tuple(tuple(cs[n]["p"+str(q)]*f[q]*cs[n+1]["i"+str(q)] for q in (0, 1))
                    for n, f in enumerate(source.bonds))
    target_raw = encoded_tower(hs, h_bonds)
    inclusion = {"coefficient": "Z", "source": target_raw, "target": source_raw,
                 "maps": [{"degree"+str(q): c["i"+str(q)].encoded(True) for q in (0, 1)} for c in cs],
                 "homotopies": [(-(cs[n]["s"]*f[1]*cs[n+1]["i1"])).encoded(True)
                                  for n, f in enumerate(source.bonds)]}
    projection = {"coefficient": "Z", "source": source_raw, "target": target_raw,
                  "maps": [{"degree"+str(q): c["p"+str(q)].encoded(True) for q in (0, 1)} for c in cs],
                  "homotopies": [(cs[n]["p0"]*f[0]*cs[n+1]["s"]).encoded(True)
                                   for n, f in enumerate(source.bonds)]}
    ir, pr = checked_map(inclusion), checked_map(projection)
    sr, tr = roos(source), roos(pr[1])
    assert all(pr[4][q]*ir[4][q] == identity(tr.ranks[q]) for q in range(3))
    ip = composite_payload(projection, inclusion)
    homotopy = homotopy_roos_coherence({"first": ip, "second": identity_payload(source_raw),
                                       "stage_homotopies": [c["s"].encoded(True) for c in cs]})
    k1, k2 = total_homotopies(source, source, [c["s"] for c in cs])
    assert k1*ir[4][1] == zero(sr.ranks[0], tr.ranks[1])
    assert k2*ir[4][2] == zero(sr.ranks[1], tr.ranks[2])
    assert pr[4][0]*k1 == zero(tr.ranks[0], sr.ranks[1])
    assert pr[4][1]*k2 == zero(tr.ranks[1], sr.ranks[2])
    assert k1*k2 == zero(sr.ranks[0], sr.ranks[2])
    uncorrected = {}
    for name, row in (("inclusion", ir), ("projection", pr)):
        a, b, maps, homs = row[:4]
        naive = total_maps(a, b, maps, [zero(h.rows, h.cols) for h in homs])
        ar, br = roos(a), roos(b)
        defects = [br.differentials[q]*naive[q] + -(naive[q+1]*ar.differentials[q]) for q in (0, 1)]
        uncorrected[name] = {"chain_map": all(d == zero(d.rows, d.cols) for d in defects),
                             "defects": [d.encoded(True) for d in defects]}
    return {"status": "constructed", "source_roos": sr.encoded(), "target_roos": tr.encoded(),
            "inclusion_payload": inclusion, "projection_payload": projection,
            "inclusion": [u.encoded(True) for u in ir[4]],
            "projection": [u.encoded(True) for u in pr[4]],
            "homotopy": homotopy["homotopies"],
            "strong_deformation_retraction_verified": True,
            "side_conditions_verified": ["P*I=1", "1-I*P=D*K+K*D", "K*I=0", "P*K=0", "K*K=0"],
            "uncorrected_maps": uncorrected,
            "prefix_stages": len(graphs), "countable_extension_certified": False,
            "ordinary_inverse_limit_comparison_claim": False,
            "solid_condensed_perfectoid_realization_claim": False}


CONSTRUCTORS = {"homotopy_roos_map": homotopy_roos_map,
                "homotopy_roos_composition": homotopy_roos_composition,
                "homotopy_roos_coherence": homotopy_roos_coherence,
                "graph_roos_split": graph_roos_split}


def construct(kind, payload):
    try:
        require(type(kind) is str and kind in CONSTRUCTORS, "unknown Theory261 Roos constructor")
        result = CONSTRUCTORS[kind](payload)
    except GuardError as error:
        result = {"status": "rejected", "reason": str(error)}
    except EquationFailure as error:
        result = {"status": "obstructed", "obstruction": error.receipt}
    return {**result, "schema": SCHEMA, "constructor": kind, "automatic_promotions": 0,
            "input_digest": sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
            "authority": "exact finite supplied-input equations; not an infinite-tower certificate"}
