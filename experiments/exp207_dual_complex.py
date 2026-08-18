"""Work 2-8, experiment exp207: the barycentric dual complex, point
incidence, the constructor identity, evaluation as transverse
intersection, and mod-2 linking (charter path P9 first step).

Sections
  A  fixtures and screens (five frozen surfaces, the new S^3, sds)
  B  dual cells and the point-incidence certificates (exhaustive)
  C  the dual CW structure (regular, closed, composite-zero)
  D  the constructor identity  partial^vee = delta  and the duality table
  E  evaluation as transverse intersection; cup products via PD cycles
  F  linking on S^3: exhaustive table, belt meridians, sd invariance
  G  the W57-style plumbing-chain verification (E8 chain submatrix)
  H  adversarial controls (fail-closed) and vacuity discipline

Deterministic; fails fast; every tamper is asserted different from the
honest object before its rejection is counted.
"""

from __future__ import annotations

import time
from itertools import combinations

from apoly import algebra_comparison as ac
from apoly import dual_complex as dc
from apoly import homology_labels as hl
from apoly.dual_complex import DualComplexError

START = time.time()


def banner(text: str) -> None:
    print("\n" + "=" * 70)
    print(text)
    print("=" * 70)


def elapsed() -> float:
    return round(time.time() - START, 1)


def gate(label: str, thunk) -> None:
    try:
        thunk()
    except DualComplexError as exc:
        print(f"  [gate ok] {label}: raised -> DualComplexError: {exc}")
        return
    except hl.HomologyLabelError as exc:
        print(f"  [gate ok] {label}: raised -> HomologyLabelError: {exc}")
        return
    raise AssertionError(f"gate failed to close: {label}")


VID = lambda i, j: 3 * i + j
E = lambda a, b: tuple(sorted((a, b)))


def row_triangle(j: int) -> tuple[tuple[int, int], ...]:
    return tuple(sorted([E(VID(0, j), VID(1, j)), E(VID(1, j), VID(2, j)), E(VID(0, j), VID(2, j))]))


def column_triangle(i: int) -> tuple[tuple[int, int], ...]:
    return tuple(sorted([E(VID(i, 0), VID(i, 1)), E(VID(i, 1), VID(i, 2)), E(VID(i, 0), VID(i, 2))]))


def detoured_column(i: int, via: int) -> tuple[tuple[int, int], ...]:
    """The column triangle with its (i,1) corner pushed off to the via-side."""
    return tuple(sorted([
        E(VID(i, 0), VID(via, 0)),
        E(VID(via, 0), VID(via, 2)),
        E(VID(via, 2), VID(i, 2)),
        E(VID(i, 2), VID(i, 0)),
    ]))


# ---------------------------------------------------------------------------
# §A fixtures
# ---------------------------------------------------------------------------


def section_a() -> dict:
    banner("§A  Fixtures: five frozen surfaces, the new S^3, subdivisions")
    T = hl.torus_grid(3)
    R = hl.rp2_minimal()
    K = ac.klein_bottle(3)
    S2 = ac.sphere_boundary()
    S2g, removed, cycles = ac.genus_two_surface(3)
    certs = {
        "T^2": hl.certify_homology_f2(T, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]),
        "RP^2": hl.certify_homology_f2(R, [("a", ac.first_nonbounding_cycle(R)[0])]),
        "K": hl.certify_homology_f2(K, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))]),
        "S^2": hl.certify_homology_f2(S2, []),
        "Sigma_2": hl.certify_homology_f2(S2g, list(cycles)),
    }
    fixtures = {"T^2": T, "RP^2": R, "K": K, "S^2": S2, "Sigma_2": S2g}
    for name, fixture in fixtures.items():
        cert = certs[name]
        assert fixture.is_closed_surface() and fixture.all_links_circles()
        print(
            f"  {name:8s} {len(fixture.vertices)}v/{len(fixture.edges)}e/{len(fixture.triangles)}t "
            f"betti {cert.betti} (frozen engine)"
        )
    S3 = dc.product_sphere_boundary()
    assert S3.is_closed_three_manifold()
    print(
        f"  S^3      {len(S3.vertices)}v/{len(S3.edges)}e/{len(S3.triangles)}t/"
        f"{len(S3.tetrahedra)}tet links=S^2 (chi 2, cited) betti {S3.homology_f2()}"
    )
    assert S3.homology_f2() == (1, 0, 0, 1)
    assert all(S3.edge_link_is_circle(e) for e in S3.edges)
    sd = S3.barycentric()
    assert sd.is_closed_three_manifold() and sd.homology_f2() == (1, 0, 0, 1)
    print(
        f"  sd(S^3)  {len(sd.vertices)}v/{len(sd.edges)}e/{len(sd.triangles)}t/"
        f"{len(sd.tetrahedra)}tet betti {sd.homology_f2()} (ordinary invariance, cited)"
    )
    sdT = dc.sd_surface_fixture(T)
    assert sdT.is_closed_surface() and sdT.all_links_circles()
    assert hl.certify_homology_f2(sdT, []).betti == certs["T^2"].betti
    print(
        f"  sd(T^2)  {len(sdT.vertices)}v/{len(sdT.edges)}e/{len(sdT.triangles)}t "
        f"betti {hl.certify_homology_f2(sdT, []).betti} (frozen screens; the ordinary"
        "\n            subdivision-invariance side is Work 2-4/2-5 territory, cited here)"
    )
    print("  S^3 named by the cited polytope fact (the boundary of a convex")
    print("  4-polytope is S^3); the screens measure the combinatorial data.")
    return {
        "fixtures": fixtures,
        "certs": certs,
        "S3": S3,
        "sd": sd,
        "fam": S3.as_family(),
    }


# ---------------------------------------------------------------------------
# §B dual cells and point incidence
# ---------------------------------------------------------------------------


def section_b(bundle: dict) -> dict:
    banner("§B  Dual cells and the point-incidence certificates (exhaustive)")
    systems = {}
    for name, fixture in bundle["fixtures"].items():
        fam = dc.family_from_surface(fixture)
        model = dc.flag_model_for(fam)
        system = dc.DualCellSystem(model, 2)
        kinds = {0: "circle", 1: "two-points", 2: "empty"}
        ok_pt = all(
            dc.PointIncidenceCertificate(fam.name, s, 2).verifies(system)
            for s in fam.simplices
        )
        ok_ball = all(
            dc.DualBallCertificate(fam.name, s, 2, kinds[len(s) - 1]).verifies(system)
            for s in fam.simplices
        )
        nonempty = []
        empty_pairs = 0
        for s in fam.simplices:
            for t in fam.simplices:
                meet = system.intersection_with_primal(fam.index_of(s), fam.index_of(t))
                if meet:
                    nonempty.append((s, t, len(meet)))
                else:
                    empty_pairs += 1
        snap = dc.IncidenceSnapshot(fam.name, 2, tuple(nonempty), empty_pairs)
        pairs = []
        for s in fam.simplices:
            for t in fam.simplices:
                if (len(s) - 1) + (len(t) - 1) == 2:
                    meet = system.intersection_with_primal(fam.index_of(s), fam.index_of(t))
                    pts = 1 if meet == {model.flag_index[(fam.index_of(s),)]} else 0
                    pairs.append((s, t, pts))
        pair_snap = dc.ComplementaryPairingSnapshot(fam.name, 2, tuple(pairs))
        ones = sum(p for _, _, p in pairs)
        assert ok_pt and ok_ball and snap.verifies(system) and pair_snap.verifies(system)
        print(
            f"  {name:8s} {len(fam.simplices)} simplices: D(sigma) cap sd(sigma) ="
            f" {{b(sigma)}} for all {len(fam.simplices)}; balls certified;"
            f" incidence exhaustive"
            f" ({len(nonempty)} meets, {empty_pairs} empty: empty iff sigma not<= tau);"
            f" complementary pairing {len(pairs)} pairs,"
            f" {ones} one-points (= #edges)"
        )
        systems[name] = (fam, model, system)
    # S^3 (3-dimensional) sample-of-exhaustive: all point-incidence + balls
    S3 = bundle["S3"]
    fam3 = S3.as_family()
    model3 = dc.flag_model_for(fam3)
    system3 = dc.DualCellSystem(model3, 3)
    kinds3 = {0: "sphere-chi-2", 1: "circle", 2: "two-points", 3: "empty"}
    ok_pt = all(
        dc.PointIncidenceCertificate(fam3.name, s, 3).verifies(system3) for s in fam3.simplices
    )
    ok_ball = all(
        dc.DualBallCertificate(fam3.name, s, 3, kinds3[len(s) - 1]).verifies(system3)
        for s in fam3.simplices
    )
    pairs = []
    for s in fam3.simplices:
        for t in fam3.simplices:
            if (len(s) - 1) + (len(t) - 1) == 3:
                meet = system3.intersection_with_primal(fam3.index_of(s), fam3.index_of(t))
                pts = 1 if meet == {model3.flag_index[(fam3.index_of(s),)]} else 0
                pairs.append((s, t, pts))
    pair_snap = dc.ComplementaryPairingSnapshot(fam3.name, 3, tuple(pairs))
    assert ok_pt and ok_ball and pair_snap.verifies(system3)
    ones = sum(p for _, _, p in pairs)
    print(
        f"  S^3      {len(fam3.simplices)} simplices: point-incidence + balls"
        f" (vertex duals are cones on chi-2 spheres); complementary pairing"
        f" {len(pairs)} pairs, {ones} one-points"
    )
    print(
        "  in odd dimension no complementary pair has equal dimensions, so"
        "\n  the one-point pairing is empty (0 = correct); on surfaces the"
        "\n  middle dimension realizes it as [sigma = tau] (#edges points)."
        "\n  Point-incidence D(sigma) cap sd(sigma) = {{b(sigma)}} holds in"
        "\n  every dimension — that is the certificate, measured above."
    )
    systems["S^3"] = (fam3, model3, system3)
    return systems


# ---------------------------------------------------------------------------
# §C the dual CW structure
# ---------------------------------------------------------------------------


def section_c(systems: dict) -> None:
    banner("§C  The dual CW structure: regular, closed, composite-zero")
    for name, (fam, model, system) in systems.items():
        n = system.n
        dual = dc.DualComplex(system)
        faces = []
        empty_pairs = 0
        for s in fam.simplices:
            for t in fam.simplices:
                if s == t:
                    continue
                meet = system.intersection_closed_closed(fam.index_of(s), fam.index_of(t))
                union = tuple(sorted(set(s) | set(t)))
                if meet:
                    faces.append((s, t, union))
                else:
                    empty_pairs += 1
        reg = dc.RegularCWSnapshot(fam.name, n, tuple(faces), empty_pairs)
        assert reg.verifies(system)
        zeros = [dual.composite_zero(k) for k in range(1, n + 1)]
        assert all(zeros)
        dims = [len(dual.cells_of_dim(k)) for k in range(0, n + 1)]
        print(
            f"  {name:8s} regular CW ({len(faces)} shared faces,"
            f" {empty_pairs} empty pairs: D(s) cap D(t) = D(s u t));"
            f" cell dims {dims}; partial^vee o partial^vee = 0 at all k"
        )
        if n == 2:
            ok, arcs = dual.dual_mesh_polygon_screen()
            assert ok
            print(
                f"           dual 2-cells are polygons: {arcs} cells, every"
                " dual 1-cell on exactly two of them (closed surface CW)"
            )
    print("  subdivision as *constructor*: the dual cells re-partition |sd K|")
    print("  into a regular CW complex — a new cell structure, not a claim")
    print("  that subdivision preserves arithmetic (theory §10's obstruction).")


# ---------------------------------------------------------------------------
# §D the constructor identity and duality
# ---------------------------------------------------------------------------


def section_d(systems: dict) -> dict:
    banner("§D  partial^vee = delta (the constructor identity) and the duality table")
    tables = {}
    for name, (fam, model, system) in systems.items():
        n = system.n
        dual = dc.DualComplex(system)
        snaps = []
        for k in range(1, n + 1):
            snap = dual.matrix_identity_snapshot(k)
            assert snap.identical and snap.verifies(dual)
            snaps.append(snap)
        duality = dual.duality_snapshot()
        assert duality.agrees and duality.verifies(dual)
        tables[name] = duality
        cols = ", ".join(f"k={s.k}:{s.columns}cols" for s in snaps)
        print(
            f"  {name:8s} boundary columns of K^vee == coboundary columns of K"
            f" ({cols}); betti_k(K^vee) vs betti^{n}-k(K):"
            f" {tuple(a for _, a, _ in duality.rows)}"
            f" == {tuple(b for _, _, b in duality.rows)}"
        )
    print("  RP^2 and K included: over F_2 the constructed duality needs no")
    print("  orientation — the non-orientable fixtures are first-class here.")
    print("  H_k(K^vee) = H^{n-k}(K) is *constructed data*: the dual cellular")
    print("  chain complex literally is the primal cochain complex.")
    return tables


# ---------------------------------------------------------------------------
# §E evaluation as transverse intersection; cup via PD cycles
# ---------------------------------------------------------------------------


def section_e(bundle: dict, systems: dict) -> None:
    banner("§E  Evaluation as transverse intersection; cup products via PD cycles")
    for name in ("T^2", "RP^2", "K", "Sigma_2"):
        fixture = bundle["fixtures"][name]
        cert = bundle["certs"][name]
        ring = ac.cohomology_ring_f2(fixture, cert)
        fam, model, system = systems[name]
        dual = dc.DualComplex(system)
        cupmat = [
            [ring.table[1 + i][1 + j][ring.dimension - 1] for j in range(ring.b1)]
            for i in range(ring.b1)
        ]
        supports = [
            [e for e, bit in zip(fixture.edges, coc) if bit] for coc in ring.h1_cocycles
        ]
        transports = [
            len(dc.dual_cycle_from_cocycle(dual, support)) for support in supports
        ]
        ok = True
        rows = []
        for d in range(ring.b1):
            target = [cupmat[i][d] for i in range(ring.b1)]
            z = dc.solve_pd_cycle(fixture, ring.h1_cocycles, target)
            assert z is not None, (name, d)
            evals = [
                dc.evaluation_intersection_count(dual, supports[i], z)
                for i in range(ring.b1)
            ]
            ok = ok and evals == target
            rows.append((target, len(z)))
        assert ok
        print(
            f"  {name:8s} cup form (frozen engine) {cupmat}; cocycles transport to"
            f" closed dual 1-cycles (sizes {transports});"
        )
        print(
            f"           every cup column is realized as evaluation pairings on an"
            f" explicit primal cycle {rows}:"
        )
        print(
            "           <c, z> = #(z cap c^vee) — complementary point counts"
            " (§B), Poincare duality at matrix level."
        )


# ---------------------------------------------------------------------------
# §F linking on S^3
# ---------------------------------------------------------------------------


def section_f(bundle: dict) -> dict:
    banner("§F  Linking on S^3: exhaustive table, belt meridians, sd invariance")
    S3 = bundle["S3"]
    fam = bundle["fam"]
    sd = bundle["sd"]
    # (a) exhaustive disjoint-pair table on the raw mesh
    cycles = dc.simple_cycles(S3, max_length=8)
    entries, symmetric = dc.linking_table(S3, cycles)
    ones = [e for e in entries if e[2] == 1]
    assert symmetric and len(ones) == 8
    print(
        f"  raw mesh: {len(cycles)} simple cycles (<= 8 edges);"
        f" {len(entries)} vertex-disjoint pairs;"
        f" lk measured for all: {len(entries) - len(ones)} zeros,"
        f" {len(ones)} ones"
    )
    wi, wj, _ = ones[0]
    witness_a, witness_b = cycles[wi], cycles[wj]
    hopf = dc.linking_number(S3, witness_a, witness_b)
    assert hopf.value == 1 and hopf.verifies(S3)
    # independent route: lk = 1 iff A does NOT bound a 2-chain in the
    # complement of B (spanning-surface test, no cocycles)
    comp = dc.complement_flag_model(S3, witness_b)
    epos = {e: k for k, e in enumerate(comp.kept_edges)}
    a_chain = set()
    for e in witness_a:
        v_, w_ = e
        a_chain.add((fam.index_of((v_,)), fam.index_of(e)))
        a_chain.add((fam.index_of((w_,)), fam.index_of(e)))
    assert all(f in epos for f in a_chain)
    d2 = []
    for t in comp.kept_triangles:
        subs = [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]
        d2.append(tuple(sorted(epos[s] for s in subs if s in epos)))
    target = tuple(sorted(epos[f] for f in a_chain))
    bounds = dc._solve_f2(d2, target) is not None
    assert not bounds
    print(
        f"      a Hopf witness (exhaustive search): A = {witness_a}"
        f"\n      vs B = {witness_b}: lk = 1 by the meridian cocycle AND by"
        "\n      the spanning route (A does not bound in the complement);"
        "\n      symmetry lk(A,B) = lk(B,A) held on every pair."
    )
    chain = dc.chain_pattern_search(S3, cycles)
    assert chain is None
    print("      -> no A_3 plumbing chain among raw mesh cycles (searched;")
    print("         the 8 Hopf pairs do not extend to a disjoint triple).")
    # (b) belt meridians: lk(z, belt_e) = [e in z], measured at both scales
    A = row_triangle(1)
    R0 = row_triangle(0)
    belt_raw = dc.belt_meridian(S3, A[0], A)
    lk_raw = dc.linking_number_belt(S3, A, belt_raw, A[0])
    lk_raw_far = dc.linking_number_belt(S3, R0, belt_raw, A[0])
    assert lk_raw.value == 1 and lk_raw_far.value == 0
    assert lk_raw.verifies(S3) and lk_raw_far.verifies(S3)
    print(
        f"  belt meridian (raw level): lk(A, belt_e) = {lk_raw.value} for the row"
        f" triangle containing e; lk(row0, belt_e) = {lk_raw_far.value};"
        " both replay."
    )
    A_sd = dc.subdivided_cycle(A, fam)
    belt1 = dc.belt_meridian(sd, A_sd[0], A_sd)
    lk_sd = dc.linking_number_belt(sd, A_sd, belt1, A_sd[0])
    assert lk_sd.value == 1 and lk_sd.verifies(sd)
    print(
        f"  at one subdivision: lk(A_sd, belt') = {lk_sd.value} (the same"
        " construction at a finer mesh), replayed."
    )
    print(
        "      the edge-detector law lk(z, belt_e) = [e in z] is the 3-dim"
        "\n      face of §B's complementary pairing: linking IS intersection"
        "\n      with dual cells (the charter's 'dual linking cells')."
    )
    # (c) subdivision invariance of a measured value
    Bp = detoured_column(0, 1)
    lk0 = dc.linking_number(S3, A, Bp)
    assert lk0.value == 0 and lk0.verifies(S3)
    A_sd2 = dc.subdivided_cycle(A, fam)
    Bp_sd = dc.subdivided_cycle(Bp, fam)
    lk1 = dc.linking_number(sd, A_sd2, Bp_sd)
    assert lk1.value == 0 and lk1.verifies(sd)
    print(
        f"  subdivision invariance (measured): lk(A, B') = {lk0.value} on the raw"
        f" mesh, {lk1.value} after subdivision — same value."
    )
    print(
        "  no bounding chains anywhere: lk is the meridian class of the"
        "\n  complement evaluated on A (Alexander duality cited);"
        "\n  well-definedness is structural, not a choice among spanning surfaces."
    )
    return {
        "A": A,
        "A_sd": A_sd,
        "belt1": belt1,
        "cycles": cycles,
    }


# ---------------------------------------------------------------------------
# §G the W57-style plumbing chain
# ---------------------------------------------------------------------------


def section_g(bundle: dict, link_bundle: dict) -> None:
    banner("§G  The W57-style plumbing chain (E8 chain submatrix, mod 2)")
    sd = bundle["sd"]
    A_sd = link_bundle["A_sd"]
    belt1 = link_bundle["belt1"]
    belt2 = dc.belt_meridian(sd, A_sd[2], A_sd)
    lk_12 = dc.linking_number_belt(sd, A_sd, belt1, A_sd[0])  # c1 - c2
    lk_23 = dc.linking_number_belt(sd, A_sd, belt2, A_sd[2])  # c2 - c3
    lk_13 = dc.linking_number_belt_belt(sd, belt1, belt2, A_sd[0])  # c1 - c3
    assert lk_12.value == 1 and lk_23.value == 1 and lk_13.value == 0
    assert lk_12.verifies(sd) and lk_23.verifies(sd) and lk_13.verifies(sd)
    measured = ((None, 1, 0), (1, None, 1), (0, 1, None))
    print("  three pairwise-disjoint sd-mesh cycles: two belt meridians")
    print(f"  flanking the row-triangle cycle; measured lk matrix {measured}")
    # W57 cross-check: the E8 plumbing matrix restricted to a chain, mod 2
    from apoly.modular import e8_plumbing_linking_matrix

    e8 = e8_plumbing_linking_matrix(1)
    chain_indices = (0, 1, 2)  # a maximal chain in the E8 Dynkin diagram
    e8_mod2 = tuple(
        tuple(int(e8[i, j]) % 2 for j in chain_indices) for i in chain_indices
    )
    expected = ((0, 1, 0), (1, 0, 1), (0, 1, 0))
    assert e8_mod2 == expected, e8_mod2
    off_diag_ok = all(
        measured[i][j] == e8_mod2[i][j]
        for i in range(3)
        for j in range(3)
        if i != j
    )
    assert off_diag_ok
    print(f"  W57 (apoly/modular, exact): E8 chain submatrix mod 2 = {e8_mod2}")
    print(
        "  -> the off-diagonal (linking) pattern matches exactly.  The E8"
        "\n     diagonal (+-2 framings) is integral data, invisible mod 2 and"
        "\n     out of scope (no self-linking of disjoint cycles is claimed)."
    )


# ---------------------------------------------------------------------------
# §H adversarial controls
# ---------------------------------------------------------------------------


def section_h(bundle: dict, systems: dict) -> None:
    banner("§H  Adversarial controls (fail-closed) and vacuity discipline")
    T = bundle["fixtures"]["T^2"]
    fam, model, system = systems["T^2"]
    S3 = bundle["S3"]
    assert S3 is not None

    # G1: a tampered flag model (one flag dropped) breaks heredity
    def g1() -> None:
        flags = list(model.flags)
        victim = next(f for f in flags if len(f) == 2)
        flags.remove(victim)

        class Tampered(dc.FlagModel):
            pass

        tampered = dc.FlagModel(fam)
        tampered.flags = tuple(flags)
        assert tampered.flags != model.flags  # vacuity
        dc.DualCellSystem(tampered, 2)

    gate("a dual-cell system from a flag model missing one flag", g1)

    # G2: forged complementary pairing (claim a tau != sigma pairs)
    def g2() -> None:
        pairs = []
        for s in fam.simplices:
            for t in fam.simplices:
                if (len(s) - 1) + (len(t) - 1) == 2:
                    meet = system.intersection_with_primal(fam.index_of(s), fam.index_of(t))
                    pts = 1 if meet == {model.flag_index[(fam.index_of(s),)]} else 0
                    pairs.append((s, t, pts))
        forged = list(pairs)
        idx = next(i for i, (s, t, p) in enumerate(forged) if p == 0)
        forged[idx] = (forged[idx][0], forged[idx][1], 1)
        snap = dc.ComplementaryPairingSnapshot(fam.name, 2, tuple(forged))
        assert snap.pairs != dc.ComplementaryPairingSnapshot(fam.name, 2, tuple(pairs)).pairs
        assert not snap.verifies(system)
        raise DualComplexError("forged complementary pairing rejected by replay")

    gate("forged complementary pairing (a non-equal pair claimed to meet once)", g2)

    # G3: forged incidence (claim a non-face pair meets)
    def g3() -> None:
        nonempty = []
        empty_pairs = 0
        for s in fam.simplices:
            for t in fam.simplices:
                meet = system.intersection_with_primal(fam.index_of(s), fam.index_of(t))
                if meet:
                    nonempty.append((s, t, len(meet)))
                else:
                    empty_pairs += 1
        s0 = next(s for s in fam.simplices if len(s) == 2)
        t0 = next(t for t in fam.simplices if len(t) == 1 and not set(t) < set(s0))
        forged = nonempty + [(s0, t0, 1)]
        snap = dc.IncidenceSnapshot(fam.name, 2, tuple(forged), empty_pairs - 1)
        assert (s0, t0, 1) not in nonempty  # vacuity
        assert not snap.verifies(system)
        raise DualComplexError("forged incidence table rejected by replay")

    gate("forged incidence table (a non-face pair claimed to meet)", g3)

    # G4: a non-manifold offering (edge in three triangles) breaks the ball certificate
    def g4() -> None:
        extra = tuple(sorted((T.triangles[0][0], T.triangles[0][1], 99)))
        triangles = tuple(sorted(set(T.triangles) | {extra}))
        edges = tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)}))
        vertices = tuple(sorted({v for e in edges for v in e}))
        bad = hl.SimplicialSurfaceFixture(
            name="tampered", vertices=vertices, edges=edges, triangles=triangles
        )
        counts = bad.edge_triangle_counts()
        fat = next(e for e, c in counts.items() if c == 3)
        assert any(c == 3 for c in counts.values())  # vacuity: genuinely non-manifold
        bad_fam = dc.family_from_surface(bad)
        bad_model = dc.flag_model_for(bad_fam)
        bad_system = dc.DualCellSystem(bad_model, 2)
        cert = dc.DualBallCertificate(bad_fam.name, fat, 2, "two-points")
        assert not cert.verifies(bad_system)
        raise DualComplexError("the fat edge's dual cell is not an arc (ball fails)")

    gate("a mesh with an edge in three triangles (non-manifold)", g4)

    # G5: lk on a vertex-sharing pair is refused
    def g5() -> None:
        A = row_triangle(1)
        B = column_triangle(1)  # shares vertex (1,1) with A
        assert set(v for e in A for v in e) & set(v for e in B for v in e)
        va = {v for e in A for v in e}
        vb = {v for e in B for v in e}
        assert va & vb  # vacuity
        dc.linking_number(S3, A, B)

    gate("linking on a vertex-sharing (non-disjoint) pair", g5)

    # G6: B offered as two disjoint cycles (not a single knot)
    def g6() -> None:
        B = tuple(sorted(set(row_triangle(0)) | set(row_triangle(2))))
        degrees: dict[int, int] = {}
        for e in B:
            degrees[e[0]] = degrees.get(e[0], 0) + 1
            degrees[e[1]] = degrees.get(e[1], 0) + 1
        assert all(v == 2 for v in degrees.values()) and len(degrees) == 6  # vacuity
        dc.linking_number(S3, row_triangle(1), B)

    gate("cycle B as two disjoint triangles (complement H^1 would be 2)", g6)

    # G7: forged linking value
    def g7() -> None:
        A = row_triangle(1)
        belt = dc.belt_meridian(S3, A[0], A)
        cert = dc.linking_number_belt(S3, A, belt, A[0])
        assert cert.value == 1
        from dataclasses import replace

        tampered = replace(cert, value=0)
        assert tampered != cert  # vacuity
        assert not tampered.verifies(S3)
        raise DualComplexError("forged linking value rejected by replay")

    gate("forged linking value (1 -> 0)", g7)

    # G8: forged cocycle support inside a linking certificate (the mesh-
    # certificate route, so the replay mismatch is a clean False)
    def g8() -> None:
        A = ((0, 2), (0, 4), (2, 8), (4, 8))
        B = ((1, 5), (1, 7), (3, 5), (3, 6), (6, 7))
        cert = dc.linking_number(S3, A, B)
        assert cert.value == 1 and cert.verifies(S3)  # the honest object
        from dataclasses import replace

        honest = cert.cocycle_support
        assert len(honest) > 1
        forged = tuple(sorted(honest[1:]))
        tampered = replace(cert, cocycle_support=forged)
        assert tampered.cocycle_support != honest  # vacuity
        assert not tampered.verifies(S3)
        raise DualComplexError("forged cocycle support rejected by replay")

    gate("forged cocycle support (one edge of the support dropped)", g8)

    # G9: scope grep of the module
    import ast

    def g9() -> None:
        source = open("apoly/dual_complex.py").read()
        for token in ("sympy", "topology", "M_total", "decorated_cup", "K.value", "phi_fiber"):
            assert token not in source, token
        tree = ast.parse(source)
        roots = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                roots.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                roots.add(node.module.split(".")[0])
        allowed = {"__future__", "apoly", "dataclasses", "hashlib", "itertools", "typing"}
        assert roots <= allowed, roots
        print(f"[gate ok] scope grep: no oracles in the module; import roots {sorted(roots)}")

    g9()

    print(
        "  vacuity: every tamper above was asserted to differ from the honest"
        "\n           object before its rejection was counted (Work-2-3 R1 discipline)."
    )


def main() -> None:
    bundle = section_a()
    assert bundle["fam"] is not None
    systems = section_b(bundle)
    section_c(systems)
    section_d(systems)
    section_e(bundle, systems)
    link_bundle = section_f(bundle)
    section_g(bundle, link_bundle)
    section_h(bundle, systems)
    print("\n" + "=" * 70)
    print("exp207 PASS")
    print("=" * 70)
    print(
        "  K^vee is executable: dual cells with one-point incidence"
        " certificates,\n  the constructor identity partial^vee = delta, and"
        " betti_k(K^vee) =\n  betti^{n-k}(K) on five surfaces plus S^3"
        " (non-orientables over F_2\n  included); evaluation pairings are"
        " transverse point counts and every\n  cup column is realized on an"
        " explicit cycle; lk is the meridian class\n  of the complement"
        " (no bounding chains), with the belt-detector law\n"
        "  lk(z, belt_e) = [e in z] and the W57 E8-chain pattern on three\n"
        "  pairwise-disjoint cycles."
    )


if __name__ == "__main__":
    main()
