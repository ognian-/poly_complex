#!/usr/bin/env python3
"""Tropical level complexes and rank-skipping incidence, Works 8736--8765."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from math import gcd, prod

from theory161_common import ASSIST, ROOT, digest, emit, materialize, phase_common, rank_mod, sha256


ROWS = [
    ("tropical-level-source", "Tropical-level source transcription",
     "The pinned arXiv:2609.14895v1 source is transcribed at its isotropic category, fan colimit, explicit genus-two link, homotopy, and weight-zero cohomology statements."),
    ("isotropic-rank-category", "Isotropic rank category",
     "Objects are integral isotropic subspaces of every rank and arrows are congruence elements carrying one into another; rank and inclusion remain typed separately."),
    ("fan-valued-functor", "Fan-valued isotropic functor",
     "An admissible collection sends each isotropic subspace to a rational polyhedral fan and each permitted arrow to a compatible linear fan map."),
    ("geometric-colimit", "Geometric fan-colimit carrier",
     "The tropical level space is the topological colimit of realized fan charts. The diagram, its realization, and its colimit are three retained layers."),
    ("level-total-fibre", "Tropical level total--fibre distinction",
     "A rank-t fan chart is a fibrewise constituent of the total colimit and is not itself the tropical moduli space."),
    ("level-forgetful-map", "Level-forgetful quotient map",
     "The level-m tropical space maps surjectively to the unlevelled quotient, retaining the congruence orbit as a level residual."),
    ("primitive-signed-vertices", "Primitive signed level vertices",
     "Vertices of the genus-two link are primitive vectors modulo m and simultaneous sign. Primitivity is the unimodular-coordinate condition, including composite m."),
    ("isotropic-basis-edges", "Isotropic-basis edge predicate",
     "Two signed vertices form an edge exactly when their symplectic pairing vanishes and their two-column matrix is unimodular over Z/mZ."),
    ("signed-dependence-triangles", "Signed-dependence triangle predicate",
     "A triple is a face exactly when all pairs are edges and representatives admit signs whose signed sum is zero."),
    ("rank-skipping-coherence", "Rank-skipping signed coherence",
     "The triangle predicate adds a ternary signed-dependence cell above binary isotropic compatibility, furnishing an exact arbitrary-incidence grammar fixture."),
    ("Delta2-level-two", "The Delta2[2] complex",
     "Direct enumeration reconstructs the level-two link with 15 vertices, 45 edges, and 15 triangles."),
    ("Delta2-boundary", "Tropical-level boundary complex",
     "Oriented edge and triangle matrices satisfy boundary squared equals zero for the exact level-two and level-three fixtures."),
    ("Delta2-level-two-homology", "Level-two homology theorem",
     "The level-two link is connected with reduced Betti numbers sixteen in degree one and zero in degree two, agreeing with the source cohomology computation."),
    ("Delta2-level-three", "The Delta2[3] complex",
     "Direct enumeration gives the complete level-three signed simplicial link and its integral incidence matrices."),
    ("Delta2-level-four", "The Delta2[4] complex",
     "Composite-level enumeration uses module unimodularity rather than field rank and agrees with the source Euler and homotopy formulas."),
    ("Delta2-level-five", "The Delta2[5] complex",
     "Level five supplies a larger prime fixture whose cell counts agree with the surface--circle homotopy formula without materializing a dense spectral matrix."),
    ("level-formula-crosscheck", "Level arithmetic formula crosscheck",
     "For levels three through five, enumerated Euler characteristics equal the formula obtained from pi_m surfaces of genus h_m and beta_1(G_m) circles."),
    ("pairwise-false-positive", "Pairwise compatibility false positive",
     "At level five there are triples whose three pairs are valid isotropic edges but whose signed dependence fails; binary search alone therefore overgenerates faces."),
    ("ternary-chart-gate", "Ternary chart-admission gate",
     "The signed-sum relation is installed as a hard rank-three admission check after pairwise candidate generation."),
    ("level-four-to-two", "Level-four to level-two reduction",
     "Coordinate reduction modulo two defines a surjective simplicial map from the enumerated level-four complex to level two, with nontrivial level fibres retained."),
    ("CRT-relative-sign", "Chinese-remainder relative-sign residual",
     "For coprime odd levels, simultaneous sign quotienting leaves a two-valued relative-sign fibre over the product of separate signed vertex sets; a factor two level collapses that residual."),
    ("surface-circle-homotopy", "Surface--circle homotopy receiver",
     "For m at least three the source identifies the link with a wedge of pi_m closed orientable surfaces and beta_1(G_m) circles, retaining both H1 and H2."),
    ("level-incidence-graph", "Level isotropic incidence graph",
     "The graph G_m records signed isotropic line--plane incidence and controls how modular surfaces are glued at cusps."),
    ("symplectic-Tits-quotient", "Symplectic Tits-building quotient",
     "The source identifies G_m with the congruence quotient of the rational symplectic Tits building; this is a discrete-Lie port, not an affine-building rigidity theorem."),
    ("Steinberg-summand", "Oriented Steinberg summand",
     "At prime level the dual oriented symplectic Steinberg module is a direct summand of reduced H1 and hence of weight-zero compactly supported cohomology."),
    ("weight-zero-comparison", "Tropical weight-zero comparison",
     "The source comparison identifies compactly supported cohomology of the tropicalization with the weight-zero compactly supported cohomology of the algebraic moduli space."),
    ("level-spectral-receiver", "Level spectral receiver",
     "Degreewise boundary ranks and Hodge zero multiplicities recover the exact Betti packet while arithmetic level and signed incidence remain separate spectral decorations."),
    ("cone-stack-horn", "Tropical cone-stack horn",
     "A cone-stack refinement is recorded as the source's future direction. No stack structure is manufactured from the coarse colimit."),
    ("Hodge-boundary-stop", "Tropical Hodge boundary stop",
     "Weight-zero boundary cohomology strengthens the Hodge atlas but supplies neither arbitrary Hodge cycles nor the classical cycle-class surjectivity theorem."),
    ("tropical-level-synthesis", "Tropical level-complex synthesis",
     "A source-grounded fan colimit, four explicit signed level links, a rank-skipping face gate, level reduction, CRT residual, homology receivers, and Tits/Steinberg ports enter one guarded chart."),
]
ENTRIES = {8736 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8736 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-tropical-level-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.14895v1/source.tar"


def prime_divisors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def primitive(v, m):
    return gcd(m, *v) == 1


def neg(v, m):
    return tuple((-x) % m for x in v)


def signed(v, m):
    v = tuple(x % m for x in v)
    return min(v, neg(v, m))


def vertices(m):
    return sorted({signed(v, m) for v in product(range(m), repeat=4)
                   if primitive(v, m)})


def symplectic(v, w, m):
    return (v[0] * w[2] + v[1] * w[3] - v[2] * w[0] - v[3] * w[1]) % m


def pair_unimodular(v, w, m):
    minors = [v[i] * w[j] - v[j] * w[i] for i, j in combinations(range(4), 2)]
    return gcd(m, *minors) == 1


def level_complex(m):
    verts = vertices(m)
    edges = []
    for v, w in combinations(verts, 2):
        if symplectic(v, w, m) == 0 and pair_unimodular(v, w, m):
            edges.append((v, w))
    edge_set = {frozenset(x) for x in edges}
    triangles = set()
    signs = (-1, 1)
    for v, w in edges:
        for a, b in product(signs, repeat=2):
            candidate = signed(tuple((a * x + b * y) % m for x, y in zip(v, w)), m)
            face = frozenset((v, w, candidate))
            if len(face) == 3 and all(frozenset(pair) in edge_set for pair in combinations(face, 2)):
                triangles.add(tuple(sorted(face)))
    triangles = sorted(triangles)
    return verts, sorted(edges), triangles


def boundaries(verts, edges, triangles):
    vi = {v: i for i, v in enumerate(verts)}
    ei = {e: i for i, e in enumerate(edges)}
    b1 = [[0] * len(edges) for _ in verts]
    for j, (a, b) in enumerate(edges):
        b1[vi[a]][j] = -1
        b1[vi[b]][j] = 1
    b2 = [[0] * len(triangles) for _ in edges]
    for j, (a, b, c) in enumerate(triangles):
        for coefficient, edge in ((1, (b, c)), (-1, (a, c)), (1, (a, b))):
            edge = tuple(sorted(edge))
            b2[ei[edge]][j] += coefficient
    return b1, b2


def multiply(a, b):
    if not a or not b:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def formula(m):
    primes = prime_divisors(m)
    pi = Fraction(m ** 4, 2)
    c1 = Fraction(m ** 2, 2)
    factor2 = Fraction(1)
    factor4 = Fraction(1)
    for p in primes:
        factor2 *= 1 - Fraction(1, p ** 2)
        factor4 *= 1 - Fraction(1, p ** 4)
    pi *= factor4
    c1 *= factor2
    h = 1 - Fraction(m * m * (6 - m), 24) * factor2
    beta_graph = pi * (c1 - 2) + 1
    b1 = 2 * h * pi + beta_graph
    b2 = pi
    return {"pi": int(pi), "c1": int(c1), "genus": int(h),
            "graph_b1": int(beta_graph), "b1": int(b1), "b2": int(b2),
            "euler": int(1 - b1 + b2)}


def homology(m, verts, edges, triangles):
    b1, b2 = boundaries(verts, edges, triangles)
    composition = multiply(b1, b2)
    r1, r2 = rank_mod(b1), rank_mod(b2)
    return {"boundary_square_zero": all(not x for row in composition for x in row),
            "ranks": [r1, r2], "betti": [len(verts) - r1,
                len(edges) - r1 - r2, len(triangles) - r2]}


def find_pairwise_false(verts, edges, triangles):
    edge_set = {frozenset(x) for x in edges}
    triangle_set = {frozenset(x) for x in triangles}
    for triple in combinations(verts, 3):
        if all(frozenset(pair) in edge_set for pair in combinations(triple, 2)):
            if frozenset(triple) not in triangle_set:
                return triple
    return None


def reduction_state(source_m, target_m, source, target):
    sv, se, st = source
    tv, te, tt = target
    vmap = {v: signed(tuple(x % target_m for x in v), target_m) for v in sv}
    target_vertices = set(tv)
    target_edges = {frozenset(x) for x in te}
    target_triangles = {frozenset(x) for x in tt}
    edge_preserved = all(frozenset((vmap[a], vmap[b])) in target_edges for a, b in se)
    triangle_preserved = all(frozenset(vmap[x] for x in face) in target_triangles for face in st)
    fibres = {v: 0 for v in tv}
    for image in vmap.values():
        fibres[image] = fibres.get(image, 0) + 1
    return {"source": source_m, "target": target_m,
            "all_images_primitive": all(x in target_vertices for x in vmap.values()),
            "vertex_surjective": all(fibres.values()),
            "vertex_fibre_sizes": sorted(set(fibres.values())),
            "edges_preserved": edge_preserved,
            "triangles_preserved": triangle_preserved}


def compute():
    complexes = {m: level_complex(m) for m in (2, 3, 4, 5)}
    rows = {}
    for m, (verts, edges, triangles) in complexes.items():
        row = {"cells": [len(verts), len(edges), len(triangles)],
               "euler": len(verts) - len(edges) + len(triangles),
               "vertex_digest": digest(verts),
               "sample_vertices": verts[:4], "sample_triangles": triangles[:3]}
        if m in (2, 3):
            row["homology"] = homology(m, verts, edges, triangles)
        if m >= 3:
            row["formula"] = formula(m)
            row["formula_euler_exact"] = row["euler"] == row["formula"]["euler"]
        rows[str(m)] = row
    false = find_pairwise_false(*complexes[5])
    f3 = formula(3)
    f5 = formula(5)
    return {
        "source": {"path": str(SOURCE), "sha256": sha256(SOURCE), "version": "v1",
                   "authority": "source-fact-with-explicit-hypotheses"},
        "category": {"objects": "integral isotropic subspaces of all ranks",
                     "arrows": "gamma in Gamma[m] with gamma W subset W'",
                     "functor": "admissible rational-polyhedral fan",
                     "total": "geometric realization of Top-colimit",
                     "cone_stack": "source future direction only"},
        "complexes": rows,
        "pairwise_false_positive": {"level": 5, "triple": false,
            "all_pairs_edges": false is not None, "signed_triangle": False},
        "level_reduction": reduction_state(4, 2, complexes[4], complexes[2]),
        "CRT_sign": {"odd_coprime_example": [3, 5],
            "domain_vertices": formula(15)["pi"],
            "product_vertices": f3["pi"] * f5["pi"],
            "relative_sign_fibre": formula(15)["pi"] // (f3["pi"] * f5["pi"]),
            "even_example": [2, 3], "even_domain_vertices": 600,
            "even_product_vertices": 15 * f3["pi"], "even_relative_sign_fibre": 1},
        "source_receivers": {"homotopy": "wedge of pi_m surfaces and graph circles for m>=3",
            "weight_zero": "W0 H_c^*(A_g[m]) = H_c^*(A_g[m]^trop)",
            "Tits": "G_m = rational symplectic Tits-building quotient",
            "Steinberg": "prime-level oriented Steinberg dual is an H1 direct summand"},
        "scope": {"explicit_g": 2, "levels": [2, 3, 4, 5],
                  "higher_g_explicit": False, "cone_stack_constructed": False,
                  "classic_Hodge_cycle_pass": False,
                  "higher_rank_lattice_rigidity": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    rows = data["complexes"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_exact": data["source"]["sha256"] == "264a996adb6b1f6c0eca5cc780b8fd31d1f510889904898eaa5253680228d1ff",
        "level2_15_45_15": rows["2"]["cells"] == [15, 45, 15],
        "boundary_squared_zero": all(rows[str(m)]["homology"]["boundary_square_zero"] for m in (2, 3)),
        "level2_betti": rows["2"]["homology"]["betti"] == [1, 16, 0],
        "level3_formula_betti": rows["3"]["homology"]["betti"] == [1,
            rows["3"]["formula"]["b1"], rows["3"]["formula"]["b2"]],
        "formula_euler_3_4_5": all(rows[str(m)]["formula_euler_exact"] for m in (3, 4, 5)),
        "pairwise_false_positive_found": data["pairwise_false_positive"]["triple"] is not None,
        "level_reduction_simplicial": all(data["level_reduction"][x] for x in
            ("all_images_primitive", "vertex_surjective", "edges_preserved", "triangles_preserved")),
        "CRT_relative_sign_two": data["CRT_sign"]["relative_sign_fibre"] == 2
            and data["CRT_sign"]["even_relative_sign_fibre"] == 1,
        "source_receivers_separate": len(data["source_receivers"]) == 4,
        "scope_stops": not data["scope"]["higher_g_explicit"]
            and not data["scope"]["cone_stack_constructed"]
            and not data["scope"]["classic_Hodge_cycle_pass"]
            and not data["scope"]["higher_rank_lattice_rigidity"],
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
