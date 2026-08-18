"""Experiment 202 — cup-face evaluation Phi_M and the guarded Pachner-defect
measurement (Work 2-3; charter work2-1.md path P6, first open probe).

Deterministic, fail-fast execution of the Work-2-3 cut:

  §A  the label algebras: three presented rings H^*(T^2/S^2/RP^2; F_2)
      cross-checked against the pinned Sage backend, plus the descent
      algebra Z[X]; Phi_M on fully labelled carriers, the relation ideal in
      action at face level;
  §B  the M = pt descent regression (gate G5'): the generic evaluator
      against Work-2-2 phi_point, lineage-1 K.value(), and exp05's
      decorated_cup_value; negative control;
  §C  the same abstract label pattern in three manifolds: face values and
      1-3 defects, zero-flag comparison only (the manifold = relation
      ideal, executable);
  §D  Poincare duality on the grid-torus fixture: the cap-product table
      PD(alpha) = z_b, PD(beta) = z_a, PD(alphabeta) = [pt]; Z(K) =
      PD(Phi_M(K)) for the carriers; geometric drift of Z under a move;
  §E  guarded bistellar moves: 1-3 (label parameter), 3-1 round trip,
      2-2 flip; defect witnesses both signs; formula agreement with Theta;
      illegal-move gates (G8); replayable history with telescoping;
  §F  the universal defect Theta = Phi(partial Delta^3): identity checks,
      the exhaustive single-move classification on the three rings, the
      u-slices (zero label / unit label = inert-mesh reading), the
      Z-coefficient shadow of the Work-35/41 obstruction;
  §G  the untwisted label-sum remark (all zero), contrasted with W43;
  §H  adversarial controls: tampered certificates and forged tables fail
      closed; scope grep of the module.

Every check raises on failure; there is no soft path.  Sage is used only
for independent cross-checks (pinned backend, works 60/61 discipline),
never inside the certificates.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import re
from itertools import combinations, product

from apoly import homology_labels as hl
from apoly import phi_m as pm
from apoly import make_vars, realize_glued

N = 3  # grid torus side


def banner(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except (pm.PhiMError, hl.HomologyLabelError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


def sage_ring_crosscheck() -> None:
    """Pin the three presented rings against Sage's cohomology rings."""
    from sage.all import SimplicialComplex, GF

    def ring_of(fixture):
        SC = SimplicialComplex([tuple(v + 1 for v in t) for t in fixture.triangles])
        SC.set_immutable()
        return SC.cohomology_ring(GF(2))

    Rt = ring_of(hl.torus_grid(N))
    ga = Rt.gens()
    a1, b1 = ga[1], ga[2]
    top = ga[3]
    assert a1 * a1 == 0 and b1 * b1 == 0 and a1 * b1 == top and top != 0
    print("  Sage: H^*(T^2;F_2)   = F_2[a,b]/(a^2,b^2), a*b = top != 0  (matches)")
    Rr = ring_of(hl.rp2_minimal())
    x = Rr.gens()[1]
    xr_top = Rr.gens()[2]
    assert x * x == xr_top and xr_top != 0 and x ** 3 == 0
    print("  Sage: H^*(RP^2;F_2)  = F_2[x]/(x^3), x^2 = top != 0  (matches)")
    Rs = ring_of(pm.s2_boundary())
    u = Rs.gens()[1]
    us_top = Rs.gens()[2] if len(Rs.gens()) > 2 else None
    assert u != 0 and u * u == 0
    print("  Sage: H^*(S^2;F_2)   = F_2[u]/(u^2), |u| = 2  (matches)")


def section_a() -> dict:
    banner("§A  Label algebras and Phi_M (charter §1.7, path P6)")
    alg = pm.torus_label_algebra()
    rp = pm.rp2_label_algebra()
    s2 = pm.s2_label_algebra()
    zx = pm.ZXAlgebra()
    print(f"  presented rings : {alg.name}; {rp.name}; {s2.name}")
    print(f"  descent algebra : {zx.name} (M = pt; finite = {zx.finite})")
    sage_ring_crosscheck()

    one, alpha, beta = alg.unit(), alg.generator("alpha"), alg.generator("beta")
    # a single fully labelled triangle carrier
    tri = pm.CupCarrier(
        alg, "triangle",
        (0, 1, 2), ((0, 1, 2),),
        ((0, alg.payload(one)), (1, alg.payload(alpha)), (2, alg.payload(beta))),
    )
    print(f"  triangle carrier : labels (1, alpha, beta) -> m(F) = {tri.face_value((0,1,2))}"
          f", Phi_M = {tri.phi_m()}")
    # the relation ideal at face level: (alpha, alpha, beta) dies on T^2
    tri2 = pm.CupCarrier(
        alg, "triangle-sq",
        (0, 1, 2), ((0, 1, 2),),
        ((0, alg.payload(alpha)), (1, alg.payload(alpha)), (2, alg.payload(beta))),
    )
    x = rp.generator("x")
    rp_face = rp.multiply(rp.multiply(x, x), x)
    print(f"  relation ideal   : alpha^2*beta = {tri2.phi_m()} on T^2 (alpha^2 = 0);")
    print(f"                     x^2*x = x^3 = {rp_face} on RP^2 (x^3 = 0); the manifold")
    print(f"                     enforces its own relations on every face value.")
    # polygonal generality: the founding square as a quad carrier
    square = pm.CupCarrier(
        alg, "founding square (A_cup)",
        (0, 1, 2, 3), ((0, 1, 3, 2),),
        ((0, alg.payload(one)), (1, alg.payload(alpha)),
         (2, alg.payload(one)), (3, alg.payload(beta))),
    )
    print(f"  square carrier   : labels (1, alpha, 1, beta) -> Phi_M = {square.phi_m()}"
          f"  (quadrilateral face)")
    # tetrahedron boundary, closed
    faces = tuple(sorted(pm.canonical_face(t) for t in combinations(range(4), 3)))
    tet = pm.CupCarrier(
        alg, "dT3-on-T2",
        (0, 1, 2, 3), faces,
        ((0, alg.payload(one)), (1, alg.payload(alpha)),
         (2, alg.payload(beta)), (3, alg.payload(one))),
        closed=True,
    )
    print(f"  tetrahedron bdry : Phi_{{T^2}} = {tet.phi_m()} (closed carrier, screen replayed)")
    return {"alg": alg, "rp": rp, "s2": s2, "one": one, "alpha": alpha, "beta": beta,
            "tri": tri, "tet": tet, "square": square}


def section_b() -> None:
    banner("§B  The M = pt descent regression (charter §3; gate G5')")
    a, b, c = make_vars("a b c")
    cases = [
        ("a+b", realize_glued(a + b)),
        ("ab+ac+b", realize_glued(a * b + a * c + b)),
        ("a^7-3bc+1", realize_glued(a ** 7 - 3 * b * c + 1)),
        ("ab", realize_glued(a * b)),
        ("-a-b (signs)", realize_glued(-a - b)),
    ]
    names = pm.point_regression_gate(cases)
    print(f"  generic Phi_pt == phi_point == K.value() == decorated_cup_value on: {list(names)}")
    assert pm.point_regression_negative_control(cases)
    print("  G5' negative control: a sign-dropping evaluator is caught (non-vacuous)")
    print("  -> at M = pt the cup-face evaluator is the Work-2-2/lineage-1 arithmetic;")
    print("     this gate is the standing regression for every Phi_M implementation.")


def section_c(bundle) -> dict:
    banner("§C  The same abstract pattern in three manifolds (relation ideals)")
    patterns = [
        pm.MovePattern("all ones", ((0, 0),) * 3, (0, 0)),
        pm.MovePattern("(g1,g2,1 | g1)", ((1, 0), (0, 1), (0, 0)), (1, 0)),
        pm.MovePattern("(g1,g2,1 | g1g2)", ((1, 0), (0, 1), (0, 0)), (1, 1)),
        pm.MovePattern("dead face (0,g1,g2 | 1)", ((-1, -1), (1, 0), (0, 1)), (0, 0)),
    ]
    table = pm.pattern_table(patterns)
    header = f"  {'pattern':<24}" + "".join(f"{m:>22}" for m in ("T^2", "S^2", "RP^2"))
    print(header)
    for pattern in patterns:
        row = table[pattern.name]
        cells = []
        for manifold in ("T^2", "S^2", "RP^2"):
            entry = row[manifold]
            face = "0" if entry["face value zero"] else entry["value repr"]
            defect = "0" if entry["1-3 defect zero"] else entry["defect repr"]
            cells.append(f"{face}|{defect}")
        print(f"  {pattern.name:<24}" + "".join(f"{cell:>22}" for cell in cells))
    print("  (cell = face value | 1-3 defect; zero-flags only are compared across rings)")
    t2row = table["(g1,g2,1 | g1)"]
    assert t2row["T^2"]["1-3 defect zero"] and t2row["S^2"]["1-3 defect zero"]
    assert not t2row["RP^2"]["1-3 defect zero"]
    p4 = table["(g1,g2,1 | g1g2)"]
    assert p4["T^2"]["defect repr"] == "alpha*beta"
    assert p4["S^2"]["1-3 defect zero"] and not p4["RP^2"]["1-3 defect zero"]
    dead = table["dead face (0,g1,g2 | 1)"]
    assert dead["T^2"]["defect repr"] == "alpha*beta" and dead["RP^2"]["defect repr"] == "x^2"
    assert dead["S^2"]["1-3 defect zero"]
    assert dead["T^2"]["face value zero"] and not dead["T^2"]["1-3 defect zero"]
    print("  -> findings: (g1,g2,1|g1) defects only on RP^2; (g1,g2,1|g1g2) defects on")
    print("     T^2 and RP^2 but not S^2; a dead (0-labelled) face resurrects under a")
    print("     unit-labelled subdivision with defect g1*g2.  Whether a FIXED pattern")
    print("     defects is decided by the ambient manifold's relation ideal.")
    return {"table": table}


def section_d(bundle, torus_bundle) -> dict:
    banner("§D  Z(K) = PD(Phi_M(K)) on the grid-torus fixture (charter eq. 9)")
    T, cert = torus_bundle["T"], torus_bundle["cert"]
    pd = pm.certify_torus_duality(T, N, cert)
    alg = bundle["alg"]
    print(f"  duality table certified on {pd.fixture_name} (digests {pd.d1_digest[:12]}...,"
          f" {pd.d2_digest[:12]}...)")
    print(f"      PD(1)        = [T^2]   fundamental 2-cycle ({sum(pd.fundamental)} triangles)")
    print(f"      PD(alpha)    = z_b     |chain| = {sum(pd.pd_alpha)} edges, class "
          f"witness {pd.witness_alpha[0]}, |W| = {sum(pd.witness_alpha[1])}")
    print(f"      PD(beta)     = z_a     |chain| = {sum(pd.pd_beta)} edges, class "
          f"witness {pd.witness_beta[0]}, |W| = {sum(pd.witness_beta[1])}")
    print(f"      PD(alphabeta)= [pt]    0-chain of {sum(pd.pd_top)} vertices (odd -> point class)")
    print(f"      cap-associativity <y, x cap [M]> = <y smile x, [M]> verified on all"
          f" informative pairs")
    print("      (the duality is CROSSED: alpha counts rows, realizes the column cycle)")

    for carrier in (bundle["tri"], bundle["tet"]):
        reading = pm.geometric_cycle_reading(alg, carrier, pd)
        print(f"  {reading.describe()}   [Phi = {alg.describe(carrier.phi_m())}]")

    # geometric drift: subdivide the triangle carrier with a dead vertex
    alg2 = bundle["alg"]
    tri = bundle["tri"]
    move = pm.stellar_subdivide(tri, (0, 1, 2), alg2.zero())
    after = pm.CupCarrier(
        alg2, tri.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, tri.closed,
    )
    drift = pm.geometric_cycle_reading(alg2, after, pd)
    print(f"  drift under 1-3 with u = 0: {drift.describe()}")
    print(f"      defect = {alg2.describe(alg2.from_payload(move.defect))};"
          f" PD(defect) = [pt] -- the point class annihilates: Z_after + Z_before = [pt]")
    assert drift.coefficients == (0, 0, 0, 0)
    defect_reading = pm.GeometricCycleReading(
        "defect", move.defect,
        tuple(alg2.from_payload(move.defect).coefficients),
    )
    assert defect_reading.coefficients == (0, 0, 0, 1)
    print("  -> the pipeline labels -> cup faces -> Phi_M -> cap [T^2] -> geometric cycle")
    print("     is realized end to end as replayable fixture data (nonclaim: fixture-level).")
    return {"pd": pd}


def section_e(bundle) -> dict:
    banner("§E  Guarded bistellar moves: 1-3, 3-1, 2-2 (W30 discipline)")
    alg = bundle["alg"]
    one, alpha, beta = bundle["one"], bundle["alpha"], bundle["beta"]
    top = alg.multiply(alpha, beta)

    tet = bundle["tet"]
    print(f"  carrier: tetrahedron boundary, Phi_M = {alg.describe(tet.phi_m())}")

    # 1-3 with a dead vertex: nonzero defect (the killed face resurrects)
    m_dead = pm.stellar_subdivide(tet, (0, 1, 2), alg.zero())
    d = alg.from_payload(m_dead.defect)
    print(f"  1-3, u = 0       : defect = {alg.describe(d)} "
          f"[Theta(0,1,alpha,beta) = alpha*beta]")
    assert d == top and m_dead.verifies(alg)
    # 1-3 with the unit label: the inert-mesh reading
    m_unit = pm.stellar_subdivide(tet, (0, 1, 2), one)
    d_unit = alg.from_payload(m_unit.defect)
    print(f"  1-3, u = 1       : defect = {alg.describe(d_unit)} "
          f"[= Theta(1,a,b,c), the inert-mesh reading]")
    assert m_unit.verifies(alg)
    # formula agreement (certificates recompute; formulas agree)
    for move, formula in (
        (m_dead, pm.defect_stellar(alg, one, alpha, beta, alg.zero())),
        (m_unit, pm.theta(alg, one, one, alpha, beta)),
    ):
        assert alg.from_payload(move.defect) == formula

    # 3-1 round trip: net defect zero, back to the original carrier
    after = pm.CupCarrier(
        alg, tet.name + "'", m_dead.vertices_after, m_dead.faces_after,
        m_dead.labels_after, tet.closed,
    )
    m_back = pm.vertex_remove(after, 4)
    net = alg.add(alg.from_payload(m_dead.defect), alg.from_payload(m_back.defect))
    print(f"  3-1 round trip   : net defect = {alg.describe(net)}; after-carrier faces ="
          f" {m_back.faces_after == tet.face_tuple}")
    assert net == alg.zero() and m_back.verifies(alg)

    # 2-2 flip on the octahedron boundary: nonzero defect
    octa_faces = tuple(sorted(pm.canonical_face(t) for t in product((0, 3), (1, 4), (2, 5))))
    labels = {0: one, 1: alpha, 2: beta, 3: alpha, 4: one, 5: one}
    octa = pm.CupCarrier(
        alg, "octahedron-on-T2", tuple(range(6)), octa_faces,
        tuple(sorted((v, alg.payload(labels[v])) for v in labels)), closed=True,
    )
    print(f"  octahedron bdry  : Phi_M = {alg.describe(octa.phi_m())}")
    flip = pm.edge_flip(octa, (0, 1))
    df = alg.from_payload(flip.defect)
    print(f"  2-2 flip edge(0,1): defect = {alg.describe(df)} "
          f"[Theta(1,alpha,beta,1) = alpha+beta]")
    assert df == alg.add(alpha, beta) and flip.verifies(alg)
    a0, b0, c0, d0 = one, alpha, beta, one
    assert df == pm.defect_flip(alg, a0, b0, c0, d0) == pm.theta(alg, a0, b0, c0, d0)

    # a replayable history: flip, subdivide, remove — telescoping replay
    history = pm.run_history(
        "octahedron sequence", octa,
        [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)],
    )
    total = alg.zero()
    for move in history.moves:
        total = alg.add(total, alg.from_payload(move.defect))
    print(f"  history (3 moves): per-step defects "
          f"{[alg.describe(alg.from_payload(m.defect)) for m in history.moves]}")
    print(f"      telescoping replay: Phi_last = Phi_first + sum(defects) verified"
          f" ({history.verifies(alg)})")
    assert history.verifies(alg)

    # 1-4 stellar on the founding square (polygonal generality; Work-2-2 echo)
    sq = pm.stellar_subdivide(bundle["square"], (0, 1, 3, 2), one)
    dsq = alg.from_payload(sq.defect)
    print(f"  1-4 on square  : defect = {alg.describe(dsq)}  "
          f"[u*(a+ab+b+1) + ab at u=1 = 1+alpha+beta]")
    assert dsq == alg.add(alg.add(one, alpha), beta) and sq.verifies(alg)

    # G8: illegal moves fail closed
    expect_raise(lambda: pm.edge_flip(octa, (0, 3)), "G8 flip on antipodal non-edge")
    expect_raise(lambda: pm.stellar_subdivide(octa, (0, 1, 9), one), "G8 1-3 on unknown face")
    expect_raise(lambda: pm.vertex_remove(octa, 0), "G8 3-1 on degree-4 vertex")
    return {"octa": octa, "history": history}


def section_f(bundle) -> dict:
    banner("§F  The universal defect Theta and the exhaustive classification")
    alg, rp, s2 = bundle["alg"], bundle["rp"], bundle["s2"]
    one, alpha, beta = bundle["one"], bundle["alpha"], bundle["beta"]

    # identity checks on deterministic samples
    samples = [
        (one, alpha, beta, one), (alpha, beta, alg.multiply(alpha, beta), alg.zero()),
        (beta, one, one, alpha), (one, one, one, one),
    ]
    for a, b, c, u in samples:
        assert pm.defect_stellar(alg, a, b, c, u) == pm.theta(alg, u, a, b, c)
        assert pm.defect_flip(alg, a, b, c, u) == pm.theta(alg, a, b, c, u)
    print("  identity: defect_1-3(u,a,b,c) = Theta(u,a,b,c) = defect_2-2(a,b,c,u)")
    print("            on all sampled quadruples — the defects COINCIDE as cochains:")
    print("            every bistellar defect is Phi(partial Delta^3) of the four labels.")

    print("  exhaustive single-move classification (zero-defect tuples / total):")
    rows = []
    for name, algebra in (("T^2", alg), ("RP^2", rp), ("S^2", s2)):
        for move in ("1-3", "2-2"):
            cls = pm.classify_move_defects(algebra, move)
            rows.append((name, move, cls))
            note = ""
            if move == "1-3":
                note = (f"  [u=0: {cls.u0_zero}/{cls.u0_total},"
                        f" u=1: {cls.u1_zero}/{cls.u1_total}]")
            print(f"      {name:<5} {move}:  {cls.zero_count:>6}/{cls.total:<6}"
                  f" = {cls.zero_count / cls.total:6.1%}{note}")
    counts = {(name, move): cls.zero_count for name, move, cls in rows}
    assert counts[("T^2", "1-3")] == counts[("T^2", "2-2")] == 17920
    assert counts[("RP^2", "1-3")] == counts[("RP^2", "2-2")] == 1216
    assert counts[("S^2", "1-3")] == counts[("S^2", "2-2")] == 136
    cls13 = next(cls for name, move, cls in rows if name == "T^2" and move == "1-3")
    print(f"  lex-first zero tuple    : {cls13.lex_first_zero}")
    print(f"  lex-first nonzero tuple : {cls13.lex_first_nonzero}")
    print("  -> Phi_M is NOT move-invariant in general: on T^2 only "
          f"{cls13.zero_count}/{cls13.total} (= 35/128) of single-move")
    print("     configurations have zero defect; the zero-defect density itself is")
    print("     manifold-dependent (T^2 27.3%, RP^2 29.7%, S^2 53.1%).")
    print("     The u=1 (inert-mesh) slice is WORSE than u=0 on T^2"
          f" ({cls13.u1_zero}/{cls13.u1_total} vs {cls13.u0_zero}/{cls13.u0_total}).")

    zw = pm.theta_z_witness()
    print(f"  Z-coefficient shadow (M = pt): defect_Z = {zw['defect_z']}")
    print(f"      u = 0: {zw['u=0 defect']}  (the Work-35/41 non-invariance, symbolic)")
    print(f"      all-ones over Z: {zw['all-ones defect over Z']}, mod 2:"
          f" {zw['all-ones defect mod 2']}  -- a coefficient-ring effect, computed")
    return {"classification": rows}


def section_g(bundle) -> None:
    banner("§G  The untwisted label-sum remark (contrast with W43)")
    for name, algebra in (("T^2", bundle["alg"]), ("RP^2", bundle["rp"]),
                          ("S^2", bundle["s2"])):
        total = pm.face_label_sum(algebra)
        assert total == algebra.zero()
        print(f"      sum_{{(a,b,c)}} a*b*c = 0 on {algebra.name}"
              f"   [= (sum a)(sum b)(sum c), each monomial even]")
    print("  -> an UNTWISTED state sum over the label algebra carries no information;")
    print("     Work 43's separating Z_epsilon lives in its (-1)^<alpha^3,[M]> twist,")
    print("     not in the raw sum (cited as precedent; not re-implemented here).")


def section_h(bundle, torus_bundle) -> None:
    banner("§H  Adversarial controls (fail-closed)")
    alg = bundle["alg"]
    tet = bundle["tet"]
    T, cert = torus_bundle["T"], torus_bundle["cert"]

    # G7: tampered move certificates.  Vacuity discipline (review repair):
    # every tampered object is first asserted to DIFFER from the honest one,
    # so a passing gate is never a no-op probe in disguise.
    move = pm.stellar_subdivide(tet, (0, 1, 2), bundle["beta"])
    from dataclasses import replace
    flipped_defect = tuple(1 - b for b in move.defect)
    tampered = replace(move, defect=flipped_defect)
    assert tampered != move and not tampered.verifies(alg)
    tampered_faces = replace(move, faces_after=move.faces_after[:-1])
    assert tampered_faces != move and not tampered_faces.verifies(alg)
    print("  G7 tampered certificates (defect bits / face list): verifies() -> False")

    # a wrong-label substitution on the after-carrier, WITH the digest honestly
    # recomputed — the structural locality rule must reject it regardless of Phi
    wrong_labels = dict(move.labels_after)
    wrong_labels[4] = alg.payload(bundle["alpha"])
    tampered_labels = replace(move, labels_after=tuple(sorted(wrong_labels.items())))
    assert tampered_labels != move and not tampered_labels.verifies(alg)
    import json as _json
    import hashlib as _hashlib
    re_digest = lambda f: replace(
        f, digest=_hashlib.sha256(_json.dumps(f._digest_input()).encode()).hexdigest()
    )
    honest_digest_forgery = re_digest(tampered_labels)
    assert honest_digest_forgery.digest != move.digest  # the digest now matches the forgery
    assert not honest_digest_forgery.verifies(alg)      # and still it fails closed
    print("  G7 label substitution with recomputed digest: verifies() -> False")

    # G9: forged duality table (swap the two 1-dimensional caps)
    pd = pm.certify_torus_duality(T, N, cert)
    forged = replace(pd, pd_alpha=pd.pd_beta, pd_beta=pd.pd_alpha)
    assert forged != pd and not forged.verifies(T, cert)
    forged2 = replace(pd, pd_top=tuple(0 for _ in pd.pd_top))
    assert forged2 != pd and not forged2.verifies(T, cert)
    print("  G9 forged PD table (swapped caps / empty point class): verifies() -> False")

    # tampered classification
    cls = pm.classify_move_defects(bundle["s2"], "1-3")
    bad = replace(cls, zero_count=cls.zero_count + 1)
    assert bad != cls and not bad.verifies(bundle["s2"])
    # cross-ring replay must also fail
    assert not cls.verifies(alg)
    print("  tampered classification (count off by one / wrong ring): verifies() -> False")

    # tampered geometric reading (non-palindromic carrier; vacuity-checked)
    tri_reading = pm.geometric_cycle_reading(alg, bundle["tri"], pd)
    bad_reading = replace(tri_reading, coefficients=tri_reading.coefficients[::-1])
    assert bad_reading != tri_reading and not bad_reading.verifies(alg, bundle["tri"], pd)
    bad_phi = replace(tri_reading, phi_payload=alg.payload(bundle["one"]))
    assert bad_phi != tri_reading and not bad_phi.verifies(alg, bundle["tri"], pd)
    print("  tampered geometric cycle reading: verifies() -> False")

    # broken history chain: dropping a MIDDLE move breaks carrier chaining
    history = bundle["history"]
    if len(history.moves) >= 3:
        broken = pm.MoveHistory(history.name, (history.moves[0], history.moves[2]))
    else:
        broken = pm.MoveHistory(history.name, history.moves[:1])
    assert not broken.verifies(alg)  # the surviving moves no longer chain
    print("  gapped move history (middle move dropped): verifies() -> False")

    # scope grep on the module (W79 discipline): the *certificate surface* is
    # the module code up to the descent-regression helpers; the regression
    # gate itself is the sanctioned comparison point (charter §3) and the
    # module docstring is prose.
    source = open(os.path.join(os.path.dirname(__file__), "..", "apoly", "phi_m.py")).read()
    code = source.split('"""', 2)[2]  # drop the module docstring (prose)
    certificates_cut = code.split("def phi_pt_generic")[0]
    assert "def point_regression_gate" not in certificates_cut
    forbidden = {
        r"\.value\(": "lineage-1 evaluator oracle",
        r"decorated_cup": "exp05 oracle",
        r"M_total": "lineage-1 move generators (W88)",
        r"sympy\.equals|== *sp\.simplify": "polynomial-equality oracle",
    }
    for pattern, what in forbidden.items():
        assert re.search(pattern, certificates_cut) is None, f"scope leak: {what}"
    print("  scope grep: no evaluator oracles, no M_total import, no move schemata with")
    print("              metavariables inside the certificate surface (W79/W88 respected)")

    # phi_m only reads lineage modules
    import apoly.phi_m as module
    assert not hasattr(module, "M_total")
    print("  module imports: apoly.homology_labels + apoly.topology (gate only), read-only")


def main() -> None:
    print("=" * 70)
    print("Experiment 202 — Phi_M and the guarded Pachner-defect measurement (Work 2-3)")
    print("=" * 70)
    bundle = section_a()
    section_b()
    patterns = section_c(bundle)
    torus_bundle = {
        "T": hl.torus_grid(N),
    }
    torus_bundle["cert"] = hl.certify_homology_f2(
        torus_bundle["T"],
        [("a", hl.row_loop(N, 0)), ("b", hl.col_loop(N, 0))],
    )
    duality = section_d(bundle, torus_bundle)
    moves = section_e(bundle)
    bundle["history"] = moves["history"]
    classification = section_f(bundle)
    section_g(bundle)
    section_h({**bundle, **duality}, torus_bundle)
    print("\n" + "=" * 70)
    print("PASS — all Work-2-3 certificates constructed and replayed; all gates")
    print("failed closed on forgeries and illegal moves; the defect measurement is")
    print("recorded as data (not invariant in general; Theta = Phi(partial Delta^3)).")
    print("=" * 70)


if __name__ == "__main__":
    main()
