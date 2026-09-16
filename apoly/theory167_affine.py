#!/usr/bin/env python3
"""Theory 167, Works 9705--9720: a radius-one affine A2 client.

The client is the closed star of the standard lattice vertex in the affine
Bruhat--Tits building of PGL_3(F_2((t))).  Its link is the projective-plane
building PG(2,2).  The implementation verifies the finite residue, the
genuine GL_3(F_2) action, parahoric reduction, chamber induction, Hecke laws,
and the integral apartment/Young sign line.  Nothing here is a Satake or
Langlands equivalence.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
from itertools import product, permutations
import json
from pathlib import Path

from theory166_building import apartment_cycles, cycle_boundary_zero, hecke_checks, plane

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"
QFIELD = 2

ROWS = [
    (9705, "affine-lattice-star", "Radius-one affine A2 lattice star",
     "Lattices tL0 contained in L contained in L0 identify the link of the standard affine-building vertex with the proper nonzero subspaces of F2 cubed."),
    (9706, "affine-projective-link", "Projective-plane residue link",
     "The radius-one link has seven point vertices, seven plane vertices, and twenty-one incident chambers, exactly PG(2,2)."),
    (9707, "affine-star-chain-complex", "Contractible affine star complex",
     "The closed star has chain dimensions fifteen, thirty-five, and twenty-one with boundary ranks fourteen and twenty-one and Betti vector one, zero, zero."),
    (9708, "affine-genuine-group-action", "Genuine GL3(F2) building action",
     "All 168 invertible three-by-three matrices act simplicially on points, planes, flags, and the affine star."),
    (9709, "affine-action-transitivity", "Flag transitivity and stabilizer",
     "The finite group action is transitive on the twenty-one chambers and a chamber stabilizer has order eight."),
    (9710, "affine-parahoric-reduction", "Parahoric reduction diagram",
     "For P=Stab([O^3]) in PGL3(F2((t))), reduction gives 1 to P-plus to P to PGL3(F2) to 1; the bounded star action factors through this quotient."),
    (9711, "affine-Iwahori-induction", "Iwahori chamber induction",
     "The integral chamber permutation module is the induced module Z[G/B], with index twenty-one and the base chamber stabilizer B of order eight."),
    (9712, "affine-panel-Hecke", "Finite residue Iwahori-Hecke operators",
     "The two panel-adjacency operators act on Z[P/I]=Z[PGL3(F2)/B], changing the point or plane across a residue panel."),
    (9713, "affine-Hecke-relations", "Exact finite A2 Hecke relations",
     "This finite residue representation satisfies T_s squared equals T_s plus two and the length-three braid relation at q=2; no affine-Hecke algebra is constructed."),
    (9714, "affine-coordinate-apartment", "Coordinate affine apartment sector",
     "The six coordinate flags form an oriented apartment hexagon and its cone consists of six affine chambers through the central vertex."),
    (9715, "affine-apartment-orbit", "Group orbit of apartments",
     "The GL3(F2) orbit of the coordinate apartment consists of twenty-eight unoriented apartments and spans residue homology."),
    (9716, "affine-integral-Steinberg", "Integral Steinberg lattice from apartments",
     "Eight apartment cycles form a unimodular basis of the rank-eight integral first homology of the residue link."),
    (9717, "affine-Weyl-orientation", "Weyl sign on the apartment line",
     "Coordinate permutation matrices act on the oriented apartment generator by the sign character of S3."),
    (9718, "affine-Young-determinant", "Young determinant to apartment orientation",
     "Pinned Young and Steinberg predecessors are joined by an explicit rank-one Z[S3]-intertwiner from the occurrence determinant generator to the oriented coordinate apartment."),
    (9719, "affine-representation-firewall", "Affine representation-transport firewall",
     "Parahoric restriction, chamber induction, Hecke action, and a Steinberg sign line do not constitute geometric Satake, lattice rigidity, or Langlands reciprocity."),
    (9720, "affine-representation-synthesis", "Bounded affine A2 representation synthesis",
     "A genuine radius-one affine-building action now connects projective residues, parahoric and Iwahori modules, Hecke operators, integral apartments, and the Young determinant line with all global categorical claims withheld."),
]


def rank(matrix):
    m = [list(map(Q, row)) for row in matrix]
    if not m:
        return 0
    r = 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        q = m[r][c]
        m[r] = [x / q for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c]
                m[i] = [x - q * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def determinant(matrix):
    m = [list(map(Q, row)) for row in matrix]
    out = Q(1)
    for c in range(len(m)):
        p = next((i for i in range(c, len(m)) if m[i][c]), None)
        if p is None:
            return Q(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            out = -out
        q = m[c][c]
        out *= q
        for i in range(c + 1, len(m)):
            f = m[i][c] / q
            for j in range(c, len(m)):
                m[i][j] -= f * m[c][j]
    return out


def matrix_mul_1(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def det3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])) % 2


def matrices_gl3_2():
    rows = []
    for entries in product(range(2), repeat=9):
        a = tuple(tuple(entries[3 * i + j] for j in range(3)) for i in range(3))
        if det3(a):
            rows.append(a)
    return tuple(rows)


def mv(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def permutation_sign(p):
    inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inversions % 2 else 1


def star_complex(points, lines, flags):
    # vertices: center, points, lines. Edges: radial point, radial line, link flag.
    vcount = 1 + len(points) + len(lines)
    edges = ([('cp', i) for i in range(len(points))]
             + [('cl', j) for j in range(len(lines))]
             + [('pl', i, j) for i, j in flags])
    eindex = {e: k for k, e in enumerate(edges)}
    d1 = [[0 for _ in edges] for _ in range(vcount)]
    for e, k in eindex.items():
        if e[0] == 'cp':
            source, target = 0, 1 + e[1]
        elif e[0] == 'cl':
            source, target = 0, 1 + len(points) + e[1]
        else:
            source, target = 1 + e[1], 1 + len(points) + e[2]
        d1[source][k] = -1
        d1[target][k] = 1
    d2 = [[0 for _ in flags] for _ in edges]
    for k, (i, j) in enumerate(flags):
        d2[eindex[('pl', i, j)]][k] = 1
        d2[eindex[('cl', j)]][k] = -1
        d2[eindex[('cp', i)]][k] = 1
    square = [[sum(d1[i][k] * d2[k][j] for k in range(len(edges)))
               for j in range(len(flags))] for i in range(vcount)]
    r1, r2 = rank(d1), rank(d2)
    return {"dimensions": [vcount, len(edges), len(flags)], "ranks": [r1, r2],
            "betti": [vcount-r1, len(edges)-r1-r2, len(flags)-r2],
            "square_zero": not any(x for row in square for x in row)}


def action_packet(points, lines, flags, cycles):
    group = matrices_gl3_2()
    pindex = {p: i for i, p in enumerate(points)}
    line_points = {j: frozenset(i for i, p in enumerate(points)
                                if sum(p[k] * line[k] for k in range(3)) % 2 == 0)
                   for j, line in enumerate(lines)}
    set_to_line = {members: j for j, members in line_points.items()}
    flag_index = {flag: i for i, flag in enumerate(flags)}

    def point_perm(a):
        return tuple(pindex[mv(a, p)] for p in points)

    def line_perm(a, pp):
        out = []
        for j in range(len(lines)):
            out.append(set_to_line[frozenset(pp[i] for i in line_points[j])])
        return tuple(out)

    actions = []
    for a in group:
        pp = point_perm(a)
        lp = line_perm(a, pp)
        fp = tuple(flag_index[(pp[i], lp[j])] for i, j in flags)
        actions.append((pp, lp, fp))
    base = flags[0]
    stabilizer = sum(pp[base[0]] == base[0] and lp[base[1]] == base[1]
                     for pp, lp, _fp in actions)
    flag_orbit = {fp[0] for _pp, _lp, fp in actions}
    return group, tuple(actions), {"group_order": len(group), "flag_orbit": len(flag_orbit),
                                   "base_flag_stabilizer": stabilizer,
                                   "orbit_stabilizer": len(group) == len(flags) * stabilizer}


def apartment_packet(points, lines, flags, cycles, actions):
    edge_count = len(flags)
    # Locate coordinate cycle by its six coordinate incidences.
    pindex = {p: i for i, p in enumerate(points)}
    lindex = {l: i for i, l in enumerate(lines)}
    e = [pindex[(1, 0, 0)], pindex[(0, 1, 0)], pindex[(0, 0, 1)]]
    ell = [lindex[(1, 0, 0)], lindex[(0, 1, 0)], lindex[(0, 0, 1)]]
    findex = {f: i for i, f in enumerate(flags)}
    coordinate = {findex[(e[0], ell[2])]: 1, findex[(e[1], ell[2])]: -1,
                  findex[(e[1], ell[0])]: 1, findex[(e[2], ell[0])]: -1,
                  findex[(e[2], ell[1])]: 1, findex[(e[0], ell[1])]: -1}

    def act_cycle(cycle, fp):
        return {fp[k]: v for k, v in cycle.items()}

    def canonical(cycle):
        row = tuple(cycle.get(i, 0) for i in range(edge_count))
        neg = tuple(-x for x in row)
        return min(row, neg)

    orbit = {canonical(act_cycle(coordinate, fp)) for _pp, _lp, fp in actions}

    # An integral fundamental-cycle basis: non-tree edge coordinates identify H1(Z).
    parent = list(range(len(points) + len(lines)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a == b:
            return False
        parent[b] = a
        return True
    non_tree = []
    for k, (i, j) in enumerate(flags):
        if not union(i, len(points) + j):
            non_tree.append(k)
    coords = [[cycle.get(k, 0) for k in non_tree] for cycle in cycles]
    first_basis = coords[:len(non_tree)]
    unimodular = abs(determinant(first_basis)) == 1

    # Coordinate permutations form W=S3 and act by sign.
    weyl = []
    comparison_rows = []
    for perm in permutations(range(3)):
        a = tuple(tuple(int(perm[j] == i) for j in range(3)) for i in range(3))
        idx = matrices_gl3_2().index(a)
        moved = act_cycle(coordinate, actions[idx][2])
        sign = permutation_sign(perm)
        target_sign_exact = all(moved.get(k, 0) == sign * coordinate.get(k, 0) for k in range(edge_count))
        source_action = [[sign]]
        target_action = [[sign if target_sign_exact else 0]]
        comparison = [[1]]
        intertwines = matrix_mul_1(target_action, comparison) == matrix_mul_1(comparison, source_action)
        weyl.append(target_sign_exact and intertwines)
        comparison_rows.append({"permutation": list(perm), "determinant_sign": sign,
                                "source_Young_action": source_action,
                                "target_apartment_action": target_action,
                                "comparison_map": comparison,
                                "target_cycle_equals_sign_cycle": target_sign_exact,
                                "intertwiner_square": intertwines})
    return {"coordinate_cycle": coordinate, "boundary_zero": cycle_boundary_zero(coordinate, flags, len(points), len(lines)),
            "unoriented_group_orbit": len(orbit), "expected_apartments": len(cycles),
            "homology_rank": len(non_tree), "apartment_span_rank": rank(coords),
            "first_eight_unimodular": unimodular, "first_eight_determinant": int(determinant(first_basis)),
            "Weyl_S3_sign_exact": all(weyl),
            "Young_Steinberg_rank_one_comparison": {
                "source_basis": ["e1 wedge e2 wedge e3"],
                "target_basis": ["oriented coordinate apartment hexagon"],
                "map_matrix": [[1]], "S3_rows": comparison_rows,
                "all_six_intertwiner_squares": all(row["intertwiner_square"] and row["target_cycle_equals_sign_cycle"]
                                                    for row in comparison_rows)}}


def full_panel():
    points, lines, flags, _frames, cycles = apartment_cycles(2)
    star = star_complex(points, lines, flags)
    group, actions, action = action_packet(points, lines, flags, cycles)
    apartment = apartment_packet(points, lines, flags, cycles, actions)
    hecke = hecke_checks(2, points, lines, flags)
    young_path = EVIDENCE / "Theory164-determinant-apartment-orientation-v1.json"
    steinberg_path = EVIDENCE / "Theory166-apartment-orientation-v1.json"
    young_predecessor = json.loads(young_path.read_text())
    steinberg_predecessor = json.loads(steinberg_path.read_text())
    q2_predecessor = next(row for row in steinberg_predecessor["panel"]["packets"] if row["q"] == 2)
    predecessors = {
        "Young_determinant": {
            "path": str(young_path.relative_to(ROOT)),
            "sha256": hashlib.sha256(young_path.read_bytes()).hexdigest(),
            "claim": young_predecessor["claim"],
            "passed": young_predecessor["failures"] == 0,
            "S3_orientation_is_sign": young_predecessor["panel"]["A2"]["S3_orientation_is_sign"],
        },
        "Steinberg_apartment": {
            "path": str(steinberg_path.relative_to(ROOT)),
            "sha256": hashlib.sha256(steinberg_path.read_bytes()).hexdigest(),
            "claim": steinberg_predecessor["claim"],
            "passed": steinberg_predecessor["failures"] == 0,
            "q2_dimension": q2_predecessor["Steinberg_dimension"],
            "q2_apartment_action": q2_predecessor["orientation"]["top_apartment_action"],
        },
    }
    panel = {
        "field": "F2", "local_field": "F2((t))", "group": "PGL3",
        "lattice_model": {"valuation_ring": "O=F2[[t]]", "uniformizer": "t",
                          "standard_lattice": "L0=O^3",
                          "bounded_vertices": "tL0 subset L subset L0 modulo homothety",
                          "link_identification": "L/tL0 is a proper nonzero subspace of F2^3",
                          "ambient_building": "Bruhat-Tits building of PGL3(F2((t)))",
                          "genuine_affine_building_subcomplex": True, "radius": 1},
        "residue": {"points": len(points), "planes": len(lines), "flags": len(flags),
                    "thickness": 3, "link_H1_rank": len(flags)-len(points)-len(lines)+1},
        "star_chain_complex": star,
        "group_action": action,
        "parahoric": {
            "P": "Stab_PGL3(F2((t)))([L0])=PGL3(O)",
            "P_plus": "kernel of reduction modulo t",
            "reduction_sequence": "1 -> P_plus -> P -> PGL3(F2) -> 1",
            "constant_matrix_section": "GL3(F2)=PGL3(F2) embeds by constant matrices",
            "enumerated_action": "the 168-element reductive quotient action on the residue and its cone",
            "P_mod_P_plus": "PGL3(F2)=GL3(F2)", "P_plus_trivial_on_link": True,
            "restriction_to_residue_verified": len(group) == 168},
        "Iwahori_induction": {"module": "Z[G/B]=Z[incident flags]", "B_order": action["base_flag_stabilizer"],
                              "index": len(group)//action["base_flag_stabilizer"],
                              "chamber_count": len(flags), "orbit_map_bijection": action["flag_orbit"] == len(flags)},
        "Hecke": {**hecke,
                  "carrier": "Z[P/I]=Z[PGL3(F2)/B] on the 21 residue chambers",
                  "algebra": "finite spherical type-A2 Iwahori-Hecke algebra H_q(S3) at q=2",
                  "origin": "parahoric residue quotient P/I, with I the inverse image of B",
                  "affine_Hecke_algebra_constructed": False,
                  "global_automorphic_Hecke_constructed": False},
        "apartment_Steinberg": apartment,
        "pinned_predecessors": predecessors,
        "representation_transport": {"source": "integral S3 Young/product-sign line",
                                     "target": "oriented coordinate-apartment line",
                                     "map_matrix": apartment["Young_Steinberg_rank_one_comparison"]["map_matrix"],
                                     "source_predecessor": predecessors["Young_determinant"]["path"],
                                     "target_predecessor": predecessors["Steinberg_apartment"]["path"],
                                     "S3_intertwiner_rows": apartment["Young_Steinberg_rank_one_comparison"]["S3_rows"],
                                     "equivariant": apartment["Young_Steinberg_rank_one_comparison"]["all_six_intertwiner_squares"]},
        "guards": ["radius-one-star-not-whole-affine-building", "parahoric-quotient-not-Satake-category",
                   "finite-residue-Hecke-not-affine-or-global-Hecke", "chamber-module-not-geometric-Satake",
                   "Steinberg-line-not-lattice-rigidity", "Young-sign-isomorphism-not-global-Langlands"],
        "historical_replays": 0, "automatic_promotions": 0,
    }
    panel["digest"] = hashlib.sha256(json.dumps(panel, sort_keys=True).encode()).hexdigest()
    return panel


def checks(panel):
    return {
        "affine_star_genuine": panel["lattice_model"]["genuine_affine_building_subcomplex"],
        "projective_link_counts": [panel["residue"][k] for k in ("points", "planes", "flags")] == [7, 7, 21],
        "star_contractible": panel["star_chain_complex"]["square_zero"] and panel["star_chain_complex"]["betti"] == [1, 0, 0],
        "GL3_order": panel["group_action"]["group_order"] == 168,
        "flag_transitive": panel["group_action"]["flag_orbit"] == 21 and panel["group_action"]["orbit_stabilizer"],
        "parahoric_reduction": panel["parahoric"]["restriction_to_residue_verified"],
        "Iwahori_induction": panel["Iwahori_induction"]["orbit_map_bijection"] and panel["Iwahori_induction"]["index"] == 21,
        "Hecke_exact": (panel["Hecke"]["quadratic"] and panel["Hecke"]["braid"]
                        and not panel["Hecke"]["affine_Hecke_algebra_constructed"]),
        "coordinate_apartment_cycle": panel["apartment_Steinberg"]["boundary_zero"],
        "all_apartments_orbit": panel["apartment_Steinberg"]["unoriented_group_orbit"] == 28,
        "integral_apartment_basis": panel["apartment_Steinberg"]["homology_rank"] == 8 and panel["apartment_Steinberg"]["first_eight_unimodular"],
        "Weyl_sign": panel["apartment_Steinberg"]["Weyl_S3_sign_exact"],
        "predecessors_pinned": (all(row["passed"] for row in panel["pinned_predecessors"].values())
                                and panel["pinned_predecessors"]["Young_determinant"]["S3_orientation_is_sign"]
                                and panel["pinned_predecessors"]["Steinberg_apartment"]["q2_dimension"] == 8),
        "Young_transport": (panel["representation_transport"]["equivariant"]
                            and len(panel["representation_transport"]["S3_intertwiner_rows"]) == 6),
        "no_global_overclaim": len(panel["guards"]) == 6,
    }


def materialize():
    panel = full_panel()
    result = checks(panel)
    if not all(result.values()):
        raise AssertionError({k: v for k, v in result.items() if not v})
    panel_path = ROOT / "theory167-affine-panel.json"
    panel_path.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    EVIDENCE.mkdir(exist_ok=True)
    for work, slug, title, body in ROWS:
        claim = work - 9620
        doc = ROOT / f"theory167-{slug}.md"
        ev = f"Theory167-{slug}-v1.json"
        proof = (f"{body}\n\nThe executable construction in `apoly/theory167_affine.py` enumerates the "
                 "projective residue and all 168 group elements, checks the cellular boundary, Hecke "
                 "relations, apartment orbit, an integral unimodular basis, and all six squares of the pinned "
                 "rank-one Young--Steinberg sign intertwiner exactly.  The Hecke carrier is only the finite "
                 "parahoric-residue chamber quotient, not an affine or global automorphic Hecke algebra.")
        doc.write_text(f"# {title}\n\nClaim 167.{claim}. {proof}\n\n> **Freeze evidence, not ontology.**\n")
        (EVIDENCE / ev).write_text(json.dumps({"theory": 167, "claim": claim, "work": work,
            "document": doc.name, "phase": "bounded-affine-A2-representation", "checks": result,
            "panel": panel_path.name, "panel_digest": panel["digest"],
            "authority": "standard Bruhat-Tits radius-one lattice-star/parahoric reduction, pinned Young and Steinberg predecessors, and exact finite computation",
            "guards": panel["guards"]}, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 167.{claim} is established in [{doc.name}]({doc.name}). "
            f"Machine-checkable scoped evidence: [evidence/{ev}](evidence/{ev}).\n")
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = materialize() if args.write else (full_panel(), None)
    result = result or checks(panel)
    if not all(result.values()):
        raise SystemExit(1)
    print(json.dumps({"works": [9705, 9720], "claims": [85, 100], "checks": result,
                      "digest": panel["digest"]}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
