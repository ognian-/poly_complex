"""exp204 — the mod-2 homology cover (Work 2-5; charter path P3).

One deterministic fail-fast experiment, sections A-H:

A  fixtures and certificates (read, never rebuilt)
B  the classifying labelling lambda: E -> H_1(X; F_2)
C  the cover complex: cells, screens, homology (hl engine + Sage engine-2)
D  the deck action: free, transitive, regular, projection-commuting
E  the pi_1 -> H_1 map: generator loops, the exhaustive classifying
   property, named cycles, doubled lifts, tree robustness
F  pullback exactness: lambda exact on the cover, non-exact on the base
G  functoriality under GL(2, F_2) basis change (Work-73 duty)
H  adversarial controls and scope grep
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from dataclasses import replace

from apoly import homology_labels as hl
from apoly import homology_rewrite as hr
from apoly import homology_cover as hc


def banner(title: str) -> None:
    print()
    print(title)
    print("=" * 70)


def main() -> None:
    banner("exp204  the mod-2 homology cover (charter P3, Work 2-5)")

    # ------------------------------------------------------------------ A
    banner("§A  fixtures and exact F_2 homology (read from Work 2-2/2-4 engines)")

    from apoly.phi_m import s2_boundary

    fixtures: dict[str, tuple] = {}
    T = hl.torus_grid(3)
    certT = hl.certify_homology_f2(
        T, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
    )
    dualT = hr.dual_cocycles(T, certT)
    fixtures["T^2"] = (T, certT, dualT)
    R = hl.rp2_minimal()
    zR = hr.first_nonbounding_cycle(R)
    certR = hl.certify_homology_f2(R, [("x", zR)])
    dualR = hr.dual_cocycles(R, certR)
    fixtures["RP^2"] = (R, certR, dualR)
    S = s2_boundary()
    certS = hl.certify_homology_f2(S, [])
    fixtures["S^2"] = (S, certS, hr.dual_cocycles(S, certS))
    for name, (f, cert, _) in fixtures.items():
        assert cert.verifies(f)
        print(
            f"  {name:<5} V {len(f.vertices):>2}  E {len(f.edges):>2}  "
            f"F {len(f.triangles):>2}  chi {f.euler_characteristic():>2}  "
            f"betti(F_2) {cert.betti}"
        )

    certs: dict[str, hc.HomologyCoverCertificate] = {}
    labellings: dict[str, hc.ClassifyingLabelling] = {}

    # ------------------------------------------------------------------ B
    banner("§B  the classifying labelling lambda (spanning tree, BFS frozen)")

    for name, (f, cert, dual) in fixtures.items():
        lam = hc.classify_labelling(f, cert, dual)
        labellings[name] = lam
        counts = Counter(value for _, value in lam.lambda_table)
        print(
            f"  {name:<5} tree edges {len(lam.tree_edges):>2}  generators "
            f"{len(lam.generator_edges):>2}  labels "
            + "  ".join(f"{k}:{v}" for k, v in sorted(counts.items()))
        )
        sums = lam.flatness_faces(f)
        assert all(not any(total) for _, total in sums)
        print(f"        flatness: {len(sums)} face sums all zero (gate P3-G1 replay)")
        if not lam.basis_names:
            print(
                "        b_1 = 0: the labelling is the empty one; the "
                "Work-2-2 labelling object needs a named basis and is not "
                "built (degenerate fixture, handled in-place)"
            )
            continue
        edge_labelling = lam.as_edge_labelling(f)
        flat = edge_labelling.flatness_certificate()
        assert flat.verifies()
        exactness = edge_labelling.exactness_certificate()
        assert exactness.kind is hl.ExactnessKind.NON_EXACT, (
            "the classifying labelling must be non-exact on the base"
        )
        witness = exactness.cycle_witness
        pairing = edge_labelling.lam(witness[0])
        for edge in witness[1:]:
            pairing = edge_labelling.lam(edge) + pairing
        edge_index = {edge: i for i, edge in enumerate(f.edges)}
        witness_mask = 0
        for edge in witness:
            witness_mask ^= 1 << edge_index[tuple(sorted(edge))]
        klass = hc.coordinates_from_masks(hc.dual_masks(f, dual), witness_mask)
        assert pairing.coefficients == klass == tuple(exactness.cycle_value)
        print(
            f"        non-exact on base: witness cycle of {len(witness)} "
            f"edges (a possibly self-intersecting graph loop) pairs to "
            f"{pairing.coefficients} == its class (Work-2-2 engine agrees "
            "with Work-2-4 dual coordinates)"
        )

    # ------------------------------------------------------------------ C
    banner("§C  the cover: cells, screens, homology")

    from sage.all import SimplicialComplex, GF

    expected_h1z = {
        "T^2": "Z x Z (a torus, the (2,2)-cover)",
        "RP^2": "0 (a 2-sphere: the universal cover)",
        "S^2": "0 (identity cover)",
    }
    for name, (f, cert, dual) in fixtures.items():
        lam = labellings[name]
        certificate = hc.homology_cover(f, cert, dual)
        certs[name] = certificate
        cover = certificate.cover
        print(
            f"  {name:<5} {cover.n_sheets} sheets  cells "
            f"{len(cover.cover.vertices)}/{len(cover.cover.edges)}/"
            f"{len(cover.cover.triangles)}  chi "
            f"{cover.cover.euler_characteristic()} = {cover.n_sheets} * "
            f"{f.euler_characteristic()}  orientable "
            f"{certificate.orientable_cover}"
        )
        assert certificate.verifies(f, cert, dual)
        assert len(cover.edge_lifts) == cover.n_sheets * len(f.edges)
        assert len(cover.face_lifts) == cover.n_sheets * len(f.triangles)
        # the cover's own rank data first (empty-basis certificate)
        cover_cert = hl.certify_homology_f2(cover.cover, [])
        named = hc.named_cover_cycles(f, cert, cover, lam)
        cols1, cols2 = cover.cover.as_chain_lists_f2()
        for cycle_name, edges in named:
            vector = cover.cover.edge_subset_vector(edges)
            assert not any(hl._f2_matvec(cols1, vector)), cycle_name
        if cover_cert.betti[1] and named:
            # the doubled lifts are the named H_1 basis of the cover
            cover_cert = hl.certify_homology_f2(cover.cover, list(named))
            print(
                f"        named cover cycles {[n for n, _ in named]} "
                f"certify cover betti(F_2) {cover_cert.betti}"
            )
        else:
            assert cover_cert.betti[1] == 0
            print(f"        cover betti(F_2) {cover_cert.betti} (b_1 = 0 cover)")
            for cycle_name, edges in named:
                # b_1 = 0 cover: the doubled lift must BOUND -- an explicit
                # 2-chain W with dW = double(z), the Work-72 doubled filler
                vector = cover.cover.edge_subset_vector(edges)
                solution = hl._f2_solve(cols2, vector)
                assert solution is not None, cycle_name
                print(
                    f"        {cycle_name} bounds through |W| = "
                    f"{sum(solution)} faces (the Work-72 doubled filler, "
                    "as certified cover data)"
                )
        K = SimplicialComplex([list(t) for t in cover.cover.triangles])
        h1z = K.homology(dim=1)
        h1f2 = K.homology(dim=1, base_ring=GF(2))
        print(
            f"        Sage H_1(cover; Z) = {h1z}  H_1(cover; F_2) dim "
            f"{h1f2.dimension()}  -- expected {expected_h1z[name]}"
        )
        assert h1f2.dimension() == cover_cert.betti[1]
        if name == "T^2":
            assert "Z x Z" in str(h1z)
        else:
            # Sage may return a trivial-group object that does not compare
            # equal to the int 0; its string form is the robust screen
            assert str(h1z) == "0", (name, h1z)
        if name == "S^2":
            assert cover.cover.edges == f.edges
            assert cover.cover.triangles == f.triangles

    covR = certs["RP^2"].cover
    assert (
        len(covR.cover.vertices) == 12
        and len(covR.cover.edges) == 30
        and len(covR.cover.triangles) == 20
        and covR.cover.orientable()
        and covR.cover.euler_characteristic() == 2
    )
    print(
        "  RP^2 cover screens: 12/30/20 orientable chi 2 -- icosahedron "
        "counts; = S^2 by the cited classification of closed surfaces"
    )

    # generality: the 4-sheet cover of the 5x5 grid torus builds and
    # certifies too (construction only; the 2^51 exhaustive cycle pass of
    # that fixture is out of scope by the Work 2-4 frozen guard)
    big = hl.torus_grid(5)
    big_cert = hl.certify_homology_f2(
        big, [("a", hl.row_loop(5, 0)), ("b", hl.col_loop(5, 0))]
    )
    big_cover = hc.homology_cover(
        big, big_cert, hr.dual_cocycles(big, big_cert)
    )
    big_named = hc.named_cover_cycles(
        big, big_cert, big_cover.cover, big_cover.labelling
    )
    big_cert_cover = hl.certify_homology_f2(big_cover.cover.cover, list(big_named))
    assert big_cert_cover.betti == (1, 2, 1)
    print(
        "  generality: 5x5 grid torus -> 4 sheets, "
        f"{len(big_cover.cover.cover.vertices)}/"
        f"{len(big_cover.cover.cover.edges)}/"
        f"{len(big_cover.cover.cover.triangles)}, cover betti "
        f"{big_cert_cover.betti}"
    )

    # ------------------------------------------------------------------ D
    banner("§D  the deck action: free, transitive, regular")

    for name, (f, cert, dual) in fixtures.items():
        certificate = certs[name]
        cover, deck = certificate.cover, certificate.deck
        assert deck.verifies(cover)
        assert certificate.cells_preserved
        print(
            f"  {name:<5} deck group order {cover.n_sheets} = 2^b_1: free "
            "on vertices, transitive on sheets, "
            "sigma_g . sigma_h = sigma_(g+h), p . sigma_g = p on "
            "vertices/edges/faces"
        )
        if cover.n_sheets == 1:
            print("        trivial deck group (b_1 = 0): the identity cover")
            continue
        lam = labellings[name]
        sheet_of = {
            vid: cover.sheets[si] for vid, (_, si) in enumerate(cover.vertex_sheets)
        }
        # every edge lift switches sheets by exactly lambda(e); the unit
        # labels give the section-4 transition table (non-vacuous)
        table_entries = []
        for i, basis_name in enumerate(lam.basis_names):
            unit = tuple(1 if j == i else 0 for j in range(len(lam.basis_names)))
            edge_count = sum(
                1 for _, value in lam.lambda_table if tuple(value) == unit
            )
            assert edge_count >= 1, "each unit label must occur (non-vacuous)"
            for sheet in cover.sheets:
                table_entries.append(
                    (sheet, basis_name, tuple(s ^ u for s, u in zip(sheet, unit)))
                )
        for _, sheet_idx, edge in cover.edge_lifts:
            a, b = edge
            switch = tuple(x ^ y for x, y in zip(sheet_of[a], sheet_of[b]))
            assert switch == tuple(lam.lam(cover.base_edge(edge)))
        print(
            f"        transition table {len(table_entries)} entries (s, g) "
            "-> s + g: "
            + "; ".join(f"{s}+{g}->{t}" for s, g, t in table_entries[:4])
            + (" ..." if len(table_entries) > 4 else "")
            + "; all edge lifts switch by lambda(e)"
        )

    # ------------------------------------------------------------------ E
    banner("§E  the pi_1 -> H_1 map: generators, exhaustive, doubled lifts")

    for name, (f, cert, dual) in fixtures.items():
        lam = labellings[name]
        cover = certs[name].cover
        root = f.vertices[0]

        def vertex_path(v: int) -> list[int]:
            path = [v]
            while v != root:
                v = lam.parents[v]
                path.append(v)
            return list(reversed(path))

        # generator loops: tree path to u, the edge, tree path back to root
        checked = 0
        for edge in lam.generator_edges:
            u, v = edge
            full = vertex_path(u) + [v] + list(reversed(vertex_path(v)))[1:]
            assert full[0] == root and full[-1] == root
            lifted = hc.lift_walk(cover, lam, full, cover.sheets[0])
            assert lifted[-1][1] == tuple(lam.lam(edge)), (edge, lifted[-1])
            checked += 1
        print(
            f"  {name:<5} {checked} generator loops: path-lift endpoints "
            "== lambda(e) == certified class (replayed)"
        )
        # the exhaustive classifying property: <lambda, z> = [z] for every
        # cycle of the fixture (full cycle space, never sampled)
        lam_masks = lam.lambda_masks(f)
        dual_m = hc.dual_masks(f, dual)
        states = hr.enumerate_cycles(f)
        for z in states:
            assert hc.coordinates_from_masks(lam_masks, z) == hc.coordinates_from_masks(
                dual_m, z
            )
        print(
            f"        exhaustive classifying property on all {len(states)} "
            "cycles: <lambda, z> = [z]"
        )
        # named cycles: single traversal open, doubled closed
        for cycle_name, vector in cert.basis_cycles:
            mask = sum(1 << i for i, bit in enumerate(vector) if bit)
            cycle_edges = hr.edges_of_mask(f, mask)
            walk = hc.walk_of_cycle(f, cycle_edges)
            lifted = hc.lift_walk(cover, lam, walk, cover.sheets[0])
            endpoint = lifted[-1][1]
            klass = hc.coordinates_from_masks(dual_m, mask)
            assert endpoint == klass
            doubled = hc.doubled_lift(cover, lam, walk)
            assert len(doubled) == 2 * len(cycle_edges)
            print(
                f"        {cycle_name}: lift ends on sheet {endpoint} "
                f"(open, class {klass}); doubled lift closes with "
                f"{len(doubled)} cover edges"
            )

    # tree robustness: BFS vs DFS trees classify the same cover
    from sage.all import Graph

    for name, (f, cert, dual) in fixtures.items():
        bfs = hc.build_homology_cover(f, hc.classify_labelling(f, cert, dual, "bfs"))
        dfs = hc.build_homology_cover(f, hc.classify_labelling(f, cert, dual, "dfs"))
        G1 = Graph([list(e) for e in bfs.cover.edges])
        G2 = Graph([list(e) for e in dfs.cover.edges])
        assert G1.is_isomorphic(G2)
        assert dfs.cover.euler_characteristic() == bfs.cover.euler_characteristic()
        print(
            f"  {name:<5} BFS-tree and DFS-tree covers: 1-skeleta "
            "isomorphic (Sage graph iso), chi agrees"
        )

    # Sage pi_1 abelianization of the bases (structural agreement)
    for name, expected in (("T^2", (0, 0)), ("RP^2", (2,)), ("S^2", ())):
        f = fixtures[name][0]
        K = SimplicialComplex([list(t) for t in f.triangles])
        invariants = tuple(K.fundamental_group().abelian_invariants())
        assert invariants == expected, (name, invariants)
        print(
            f"  {name:<5} Sage pi_1 abelianization {invariants} -- free "
            "rank / 2-torsion matches the certified b_1 and "
            "nonorientability data (structural agreement)"
        )

    # ------------------------------------------------------------------ F
    banner("§F  pullback exactness: the cover trivializes the class")

    for name in ("T^2", "RP^2"):
        f, cert, dual = fixtures[name]
        lam = labellings[name]
        cover = certs[name].cover
        pullback = hc.pullback_labelling(cover, lam, f)
        assert pullback.flatness_certificate().verifies()
        exactness = pullback.exactness_certificate()
        assert exactness.kind is hl.ExactnessKind.EXACT
        assert hc.sheet_potential(cover, exactness)
        print(
            f"  {name:<5} pullback lambda~ flat; exact with g = sheet "
            "coordinate (up to one global constant) -- while lambda is "
            "non-exact on the base (section B)"
        )
    print(
        "  Work-2-2 section 4 resolution, measured: flat-non-exact is a "
        "carrier phenomenon, and the classifying cover kills it exactly"
    )

    # ------------------------------------------------------------------ G
    banner("§G  functoriality under basis change (Work-73 duty)")

    f, cert, dual = fixtures["T^2"]
    lam = labellings["T^2"]
    certificate = certs["T^2"]
    cover, deck = certificate.cover, certificate.deck
    dual_m = hc.dual_masks(f, dual)
    states = hr.enumerate_cycles(f)
    changes = {
        "identity": ((1, 0), (0, 1)),
        "swap(a,b)": ((0, 1), (1, 0)),
        "shear(a->a+b)": ((1, 1), (0, 1)),
        "swap.shear": ((0, 1), (1, 1)),
    }
    for label, matrix in changes.items():
        transported = hc.transported_labelling(lam, matrix, ("a'", "b'"))
        transported.flatness_faces(f)
        masks = transported.lambda_masks(f)
        for z in states:
            mz = hc.coordinates_from_masks(dual_m, z)
            expected = tuple(
                sum(matrix[r][c] * mz[c] for c in range(2)) & 1 for r in range(2)
            )
            assert hc.coordinates_from_masks(masks, z) == expected
        cover2 = hc.build_homology_cover(f, transported)
        deck2 = hc.deck_action(cover2)
        # functoriality on canonical cells: represent every cover vertex by
        # its (base vertex, sheet coordinates) pair; the transported cover's
        # cells are exactly the M-images of the original cells
        def apply_m(sheet):
            return tuple(
                sum(matrix[r][c] * sheet[c] for c in range(2)) & 1
                for r in range(2)
            )

        def coord_cells(cover_data, deck_data):
            coords_of = {
                vid: (v, cover_data.sheets[si])
                for vid, (v, si) in enumerate(cover_data.vertex_sheets)
            }
            edges = {
                tuple(sorted((coords_of[a], coords_of[b])))
                for a, b in cover_data.cover.edges
            }
            faces = {
                tuple(sorted(coords_of[v] for v in face))
                for face in cover_data.cover.triangles
            }
            perms = [
                {coords_of[vid]: coords_of[perm[vid]] for vid in range(len(perm))}
                for perm in deck_data.permutations
            ]
            return coords_of, edges, faces, perms

        coords1, edges1, faces1, perms1 = coord_cells(cover, deck)
        coords2, edges2, faces2, perms2 = coord_cells(cover2, deck2)
        transported_edges = {
            tuple(sorted(((v, apply_m(s)), (w, apply_m(t)))))
            for (v, s), (w, t) in edges1
        }
        transported_faces = {
            tuple(sorted((v, apply_m(s)) for v, s in face)) for face in faces1
        }
        assert transported_edges == edges2
        assert transported_faces == faces2
        # deck conjugation: phi . sigma_(g) = sigma'_(M g) . phi, phi(v,s)=(v,Ms)
        for gi, perm_old in enumerate(perms1):
            g = cover.sheets[gi]
            g_new = apply_m(g)
            perm_new = perms2[cover2.sheets.index(g_new)]
            for vertex in coords1.values():
                image_old = perm_old[vertex]
                assert perm_new[(vertex[0], apply_m(vertex[1]))] == (
                    image_old[0],
                    apply_m(image_old[1]),
                )
        print(
            f"  T^2 basis change {label:<15} lambda' flat; <lambda', z> = "
            f"M[z] on all {len(states)} cycles; cells transported "
            "bijectively (v,s) -> (v, Ms); deck tables conjugated "
            "(phi . sigma_g = sigma'_(Mg) . phi)"
        )
    print(
        "  RP^2: GL(1, F_2) is trivial; there is no nontrivial relabelling "
        "to transport (recorded as vacuity, not skipped silently)"
    )

    # ------------------------------------------------------------------ H
    banner("§H  adversarial controls (fail-closed) and scope grep")

    lam = labellings["T^2"]
    certificate = certs["T^2"]

    # G1: a non-flat labelling has no cover (both gates)
    table = dict(lam.lambda_table)
    victim = lam.generator_edges[0]
    table[victim] = (1, 1) if tuple(table[victim]) != (1, 1) else (1, 0)
    nonflat = replace(lam, lambda_table=tuple(sorted(table.items())), digest="")
    try:
        nonflat.flatness_faces(f)
        raise SystemExit("FAIL: non-flat labelling passed the flatness gate")
    except hc.HomologyCoverError as error:
        assert "flatness failed" in str(error)
    try:
        hc.build_homology_cover(f, nonflat)
        raise SystemExit("FAIL: non-flat labelling produced a cover")
    except hc.HomologyCoverError:
        pass
    print("  G1  non-flat lambda (one label flipped): both gates raise")

    # G2: tampered payloads fail replay (each asserted different first)
    tampered_cover = replace(certificate.cover, face_lifts=certificate.cover.face_lifts[:-1])
    assert tampered_cover != certificate.cover
    assert not tampered_cover.verifies(f, lam)
    swapped = list(certificate.deck.permutations[1])
    swapped[0], swapped[1] = swapped[1], swapped[0]
    tampered_deck = replace(
        certificate.deck,
        permutations=(certificate.deck.permutations[0], tuple(swapped))
        + certificate.deck.permutations[2:],
        digest="",
    )
    assert tampered_deck != certificate.deck
    assert not tampered_deck.verifies(certificate.cover)
    wrong_table = dict(lam.lambda_table)
    wrong_table[tuple(sorted(f.edges[0]))] = (0, 1)
    tampered_lam = replace(lam, lambda_table=tuple(sorted(wrong_table.items())), digest="")
    assert tampered_lam != lam
    assert not tampered_lam.verifies(f, dual)
    parents = list(lam.parents)
    parents[1], parents[2] = parents[2], parents[1]
    tampered_parents = replace(lam, parents=tuple(parents), digest="")
    assert tampered_parents != lam
    assert not tampered_parents.verifies(f, dual)
    print(
        "  G2  tampered face lifts / deck permutation / lambda table / "
        "parents: replay -> False (all asserted different first)"
    )

    # G3: a forged exactness claim on the base is refuted by the engine
    edge_labelling = lam.as_edge_labelling(f)
    exactness = edge_labelling.exactness_certificate()
    assert exactness.kind is hl.ExactnessKind.NON_EXACT
    forged = replace(exactness, kind=hl.ExactnessKind.EXACT)
    assert forged != exactness
    assert not hc.sheet_potential(certificate.cover, forged)
    try:
        edge_labelling.as_potential_labelling(None)
        raise SystemExit("FAIL: non-exact labelling induced a potential")
    except hl.HomologyLabelError:
        pass
    print(
        "  G3  forged EXACT claim on the base: no potential replays; the "
        "engine itself refuses to materialize one"
    )

    # G4: scope guards
    try:
        hc.require_sheet_scope(7)
        raise SystemExit("FAIL: 2^7 sheets passed the scope guard")
    except hc.HomologyCoverError:
        print("  G4  require_sheet_scope(7) raises (2^7 > 2^6 frozen scope)")
    try:
        hc.transported_labelling(lam, ((1, 1), (1, 1)), ("a'", "b'"))
        raise SystemExit("FAIL: singular change of basis accepted")
    except hc.HomologyCoverError:
        print("  G4  singular change-of-basis matrix raises")

    # G5: a non-cycle edge subset cannot be walked
    try:
        hc.walk_of_cycle(f, f.edges[:2])
        raise SystemExit("FAIL: non-cycle subset produced a walk")
    except hc.HomologyCoverError:
        print("  G5  walk_of_cycle on a non-cycle subset raises")

    print(
        "  vacuity: S^2 (b_1 = 0) probes on named bases, exactness "
        "witnesses, and unit labels are not run as pass/fail gates; the "
        "degenerate fixture is handled in-place (Work 2-4 review lesson)"
    )

    # scope grep over the module surface: oracle names must not appear
    # outside the contract sentence that forbids them
    source = open("apoly/homology_cover.py").read()
    contract_scrub = source.replace("``Phi``", "")
    for forbidden in ("Phi", "bistellar", "M_total", "sympy", "decorated_cup"):
        assert forbidden not in contract_scrub, forbidden
    roots = {a or b for a, b in re.findall(r"^from (\S+)|^import (\S+)", source, re.M)}
    assert roots <= {
        "apoly",
        "dataclasses",
        "hashlib",
        "itertools",
        "typing",
        "json",
        "__future__",
    }, roots
    print(
        "  scope grep: no Phi / bistellar / M_total / sympy / cup oracles; "
        f"imports {sorted(roots)}"
    )

    banner("exp204 PASS")
    print(
        "  the mod-2 homology cover of each fixture is certified data: "
        "sheets are H_1(X; F_2) elements, edges switch sheets by lambda, "
        "the deck group acts freely transitively as (Z/2)^b_1, the "
        "pi_1 -> H_1 map is verified on generators and exhaustively on "
        "the full cycle spaces, and the classifying labelling is exact "
        "exactly on the cover (flat-non-exact dies in the cover)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
