"""Experiment 205 — the three theory remedies as explicit constructions,
measured against Work 2-3's exhaustive single-move classification
(Work 2-6; charter work2-1.md path P6 continuation).

Deterministic, fail-fast execution of the Work-2-6 cut:

  §A  fixtures and initialization agreements: mu weights initialize at
      the vertex-label products (== Phi_M on every carrier); macroface
      readings of the founding square, the tetrahedron boundary, and the
      quad-paired octahedron — with the coarsening gap measured (choosing
      S is semantic data, not a computation);
  §B  remedy 1 (semantic macrofaces): mesh moves over fixed S are
      measured invariant with replayable certificates while the mesh
      diagnostic drifts by exactly Theta; the semantic stellar move
      drifts by the Work-2-3 defect (1-4 on the founding square
      included); cross-cell and inert-mesh guards fail closed;
  §C  remedy 2 (mu-transfer): conservation-law transfers with frozen
      distributions on the fixtures and the 3-move history; the naive
      recomputation still drifts by Theta (the disagreement is the
      point); the no-carry phenomenon for odd arity over F_2 measured;
  §D  remedy 3 (correction complexes): per-move monomial and universal
      tetrahedron patches restore Phi(before) exactly; port neutrality
      measured across every label-consistent port; mismatched ports
      refused; the corrected 3-move process with growth data;
  §E  the exhaustive falsifier: all three remedies on the full label
      spaces of all three rings x both moves, cross-checked against
      Work 2-3's classification (zero counts, u=1 slice, disagreement
      set), with the full certificate surface replayed on the lex-first
      witnesses and a deterministic strided sample;
  §F  engine-2 (sympy GF(2) quotient arithmetic): independent
      recomputation of defects, conservations, and patch values on all
      of RP^2/S^2 and a deterministic T^2 sample; histogram recomputed;
  §G  adversarial controls: tampered certificates (digests honestly
      recomputed) rejected, vacuity-checked; constructor screens;
      non-conserving distributions; scope grep;
  §H  summary banner.

Every check raises on failure; there is no soft path.  Sage is not
needed here; sympy is engine-2 only (never inside the certificates).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import re
from dataclasses import replace
from itertools import combinations, product

from apoly import homology_labels as hl
from apoly import phi_m as pm
from apoly import phi_remedies as pr
from apoly import make_vars, realize_glued


def banner(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except (pr.PhiRemedyError, pm.PhiMError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


# ---------------------------------------------------------------------------
# fixtures
# ---------------------------------------------------------------------------


def build_fixtures():
    alg = pm.torus_label_algebra()
    rp = pm.rp2_label_algebra()
    s2 = pm.s2_label_algebra()
    one, alpha, beta = alg.unit(), alg.generator("alpha"), alg.generator("beta")
    top = alg.multiply(alpha, beta)

    tri = pm.CupCarrier(
        alg, "triangle", (0, 1, 2), ((0, 1, 2),),
        ((0, alg.payload(one)), (1, alg.payload(alpha)), (2, alg.payload(beta))),
    )
    square = pm.CupCarrier(
        alg, "founding square", (0, 1, 2, 3), ((0, 1, 3, 2),),
        ((0, alg.payload(one)), (1, alg.payload(alpha)),
         (2, alg.payload(one)), (3, alg.payload(beta))),
    )
    tet = pm.CupCarrier(
        alg, "dT3-on-T2", (0, 1, 2, 3),
        tuple(sorted(pm.canonical_face(t) for t in combinations(range(4), 3))),
        ((0, alg.payload(one)), (1, alg.payload(alpha)),
         (2, alg.payload(beta)), (3, alg.payload(one))), closed=True,
    )
    octa_labels = {0: one, 1: alpha, 2: beta, 3: alpha, 4: one, 5: one}
    octa_faces = tuple(sorted(pm.canonical_face(t)
                              for t in product((0, 3), (1, 4), (2, 5))))
    octa = pm.CupCarrier(
        alg, "octahedron-on-T2", tuple(range(6)), octa_faces,
        tuple(sorted((v, alg.payload(l)) for v, l in octa_labels.items())),
        closed=True,
    )
    return {"alg": alg, "rp": rp, "s2": s2, "one": one, "alpha": alpha,
            "beta": beta, "top": top, "tri": tri, "square": square,
            "tet": tet, "octa": octa}


def quad_pairing(faces):
    """Deterministic greedy triangle pairing (mirrors the module helper)."""
    faces = sorted(pm.canonical_face(tuple(t)) for t in faces)
    used = [False] * len(faces)
    quads = {}
    for i, face in enumerate(faces):
        if used[i]:
            continue
        for j in range(i + 1, len(faces)):
            if used[j]:
                continue
            fi = {tuple(sorted((face[k], face[(k + 1) % 3]))) for k in range(3)}
            fj = {tuple(sorted((faces[j][k], faces[j][(k + 1) % 3]))) for k in range(3)}
            shared = fi & fj
            if not shared:
                continue
            (a, b), = shared
            c = next(v for v in face if v not in (a, b))
            d = next(v for v in faces[j] if v not in (a, b))
            quads[pm.canonical_face((c, a, d, b))] = (face, faces[j])
            used[i] = used[j] = True
            break
        else:
            raise SystemExit("pairing failed")
    return quads


def section_a(b) -> dict:
    banner("§A  Fixtures and initialization agreements")
    alg = b["alg"]
    print("  mu-initialization: mu(F) = prod ell(v) on every carrier ->")
    for carrier in (b["tri"], b["square"], b["tet"], b["octa"]):
        muc = pr.mu_from_cup(carrier)
        assert muc.phi_mu() == carrier.phi_m()
        print(f"    {carrier.name:<20} Phi_mu = Phi_M = {alg.describe(carrier.phi_m())}")
    # macroface readings
    sq_labels = b["square"].labels
    mc_square = pr.MacrofaceCarrier(
        alg, "S-square", ((0, 1, 3, 2),), sq_labels,
        (((0, 1, 3), (0, 2, 3)),), (),
    )
    assert mc_square.phi_semantic() == b["square"].phi_m() == b["top"]
    print(f"  founding square as S: Phi_sem = {alg.describe(mc_square.phi_semantic())}"
          f" == Phi_M(quad carrier); mesh diagnostic = "
          f"{alg.describe(mc_square.phi_mesh_diagnostic())} (the coarsening gap)")
    mc_tet = pr.MacrofaceCarrier(
        alg, "S-tet", b["tet"].face_tuple, b["tet"].labels,
        tuple((f,) for f in b["tet"].face_tuple), (), closed=True,
    )
    assert mc_tet.phi_semantic() == b["tet"].phi_m()
    print(f"  tetrahedron boundary as S (cells = triangles): Phi_sem = "
          f"{alg.describe(mc_tet.phi_semantic())} == Phi_M")
    quads = quad_pairing(b["octa"].face_tuple)
    assert tuple(sorted(quads)) == pr.pair_triangles_to_quads(b["octa"].face_tuple)
    mc_octa = pr.MacrofaceCarrier(
        alg, "S-octa-paired", tuple(sorted(quads)), b["octa"].labels,
        tuple(tuple(sorted(quads[q])) for q in sorted(quads)), (), closed=True,
    )
    assert mc_octa.phi_mesh_diagnostic() == b["octa"].phi_m()
    gap = alg.add(mc_octa.phi_semantic(), b["octa"].phi_m())
    print(f"  octahedron quad-paired as S: Phi_sem = "
          f"{alg.describe(mc_octa.phi_semantic())}, diagnostic = "
          f"{alg.describe(mc_octa.phi_mesh_diagnostic())} == Phi_M(fine);")
    print(f"    coarsening gap = {alg.describe(gap)} -- choosing S is semantic data,")
    print("    not a computation: the gap is measured, never silently zeroed")
    return {"mc_square": mc_square, "mc_tet": mc_tet, "mc_octa": mc_octa,
            "quads": quads}


def section_b(b, macros) -> dict:
    banner("§B  Remedy 1 — semantic macrofaces: mesh moves over fixed S")
    alg = b["alg"]
    one, alpha, beta, top = b["one"], b["alpha"], b["beta"], b["top"]

    # the founding square's two triangulations: a mesh flip over fixed S
    cert = pr.mesh_flip(macros["mc_square"], 0, (0, 3))
    assert cert.verifies(alg)
    print(f"  square mesh flip (the other diagonal): Phi_sem invariant "
          f"(certificate replay); diagnostic drift = "
          f"{alg.describe(alg.from_payload(cert.diag_drift))} = Theta(1,beta,alpha,1)")

    # mesh stellar + collapse round trip on the tetrahedron boundary
    c1 = pr.mesh_stellar(macros["mc_tet"], 0, (0, 1, 2))
    assert c1.verifies(alg)
    after = pr.MacrofaceCarrier(
        alg, "S-tet'", c1.polygons_after, c1.labels_after, c1.mesh_after,
        c1.inert_after, True,
    )
    c2 = pr.mesh_collapse(after, 0, 4)
    assert c2.verifies(alg)
    net = alg.add(alg.from_payload(c1.diag_drift), alg.from_payload(c2.diag_drift))
    print(f"  tet mesh 1-3 (inert centre): diagnostic drift "
          f"{alg.describe(alg.from_payload(c1.diag_drift))}; 3-1 back: net "
          f"diagnostic drift {alg.describe(net)}; Phi_sem never moved")

    # the octahedron flip, reread as a mesh move inside one quad cell
    quads = macros["quads"]
    q1 = pm.canonical_face((2, 0, 5, 1))
    q1_index = sorted(quads).index(q1)
    flip_cert = pr.mesh_flip(macros["mc_octa"], q1_index, (0, 1))
    assert flip_cert.verifies(alg)
    work23_flip = pm.edge_flip(b["octa"], (0, 1))
    assert (alg.from_payload(flip_cert.diag_drift)
            == alg.from_payload(work23_flip.defect))
    print(f"  octahedron flip inside its quad cell: Phi_sem invariant; the SAME")
    print(f"    geometric move drifts the diagnostic by "
          f"{alg.describe(alg.from_payload(flip_cert.diag_drift))} == the Work-2-3 defect")

    # semantic stellar: the remedy-crossing move
    cs = pr.semantic_stellar(macros["mc_square"], 0, one)
    assert cs.verifies(alg)
    sq14 = pm.stellar_subdivide(b["square"], (0, 1, 3, 2), one)
    assert alg.from_payload(cs.drift) == alg.from_payload(sq14.defect)
    print(f"  semantic 1-4 on the square: drift "
          f"{alg.describe(alg.from_payload(cs.drift))} == the Work-2-3 1-4 defect")
    ct = pr.semantic_stellar(macros["mc_tet"], 0, alg.zero())
    assert ct.verifies(alg)
    assert alg.from_payload(ct.drift) == b["top"]
    print(f"  semantic 1-3 on a tet cell (u = 0): drift = "
          f"{alg.describe(alg.from_payload(ct.drift))} = Theta(0,1,alpha,beta)")

    # guards
    expect_raise(lambda: pr.mesh_flip(macros["mc_tet"], 0, (0, 1)),
                 "cross-cell flip refused (cells are triangles)")
    expect_raise(lambda: pr.mesh_flip(macros["mc_octa"], q1_index, (0, 5)),
                 "polygon boundary edge refused")
    subdivided = pr.MacrofaceCarrier(
        alg, "S-tet'", c1.polygons_after, c1.labels_after, c1.mesh_after,
        c1.inert_after, True,
    )
    expect_raise(lambda: pr.semantic_stellar(subdivided, 0, one),
                 "semantic stellar on an inert-meshed cell refused")
    return {"octa_flip": flip_cert}


def section_c(b) -> dict:
    banner("§C  Remedy 2 — mu-transfer: weights as data, conservation by law")
    alg = b["alg"]
    one, alpha, beta, top = b["one"], b["alpha"], b["beta"], b["top"]

    muc = pr.mu_from_cup(b["tet"])
    for label, u in (("u = 0", alg.zero()), ("u = 1 (inert-mesh reading)", one)):
        parent = muc.weight_table[(0, 1, 2)]
        for name, dist in pr._stellar_distributions(alg, u, parent):
            payloads = tuple(alg.payload(element) for element in dist)
            cert = pr.mu_stellar(muc, (0, 1, 2), u, payloads)
            assert cert.verifies(alg)
        first = pr.mu_stellar(muc, (0, 1, 2), u, tuple(
            alg.payload(element) for element in
            pr._stellar_distributions(alg, u, parent)[0][1]))
        drift = alg.add(alg.from_payload(first.naive_after),
                        alg.from_payload(first.naive_before))
        print(f"  tet mu-1-3, {label:<26} Phi_mu invariant for all 3 frozen "
              f"distributions; naive drift = {alg.describe(drift)}")

    # the flip under mu
    mu_octa = pr.mu_from_cup(b["octa"])
    total = alg.add(mu_octa.weight_table[(0, 1, 2)], mu_octa.weight_table[(0, 1, 5)])
    for name, dist in pr._flip_distributions(alg, total):
        cert = pr.mu_flip(mu_octa, (0, 1), [alg.payload(d) for d in dist])
        assert cert.verifies(alg)
    flip_cert = pr.mu_flip(mu_octa, (0, 1), [alg.payload(total), alg.payload(alg.zero())])
    assert flip_cert.verifies(alg)
    print(f"  octa mu-flip edge (0,1): Phi_mu invariant for both frozen "
          f"distributions; naive drift = "
          f"{alg.describe(alg.add(alg.from_payload(flip_cert.naive_after), alg.from_payload(flip_cert.naive_before)))}")

    # the 3-move history under mu: transfer end to end
    current = mu_octa
    naive_start = current.naive_phi()
    steps = [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)]
    history = pm.run_history("octa sequence", b["octa"],
                             [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)])
    defects = alg.zero()
    for move, step in zip(history.moves, steps):
        if step[0] == "2-2":
            f1, f2 = (0, 1, 2), (0, 1, 5)
            total2 = alg.add(current.weight_table[f1], current.weight_table[f2])
            current_cert = pr.mu_flip(current, step[1],
                                      [alg.payload(total2), alg.payload(alg.zero())])
        elif step[0] == "1-3":
            parent = current.weight_table[pm.canonical_face(step[1])]
            dist = tuple(alg.payload(element) for element in
                         pr._stellar_distributions(alg, step[2], parent)[0][1])
            current_cert = pr.mu_stellar(current, step[1], step[2], dist)
        else:
            star = [f for f in current.face_tuple if step[1] in f]
            acc = alg.zero()
            for f in star:
                acc = alg.add(acc, current.weight_table[f])
            current_cert = pr.mu_collapse(current, step[1], alg.payload(acc))
        assert current_cert.verifies(alg)
        current = pr.MuCarrier(
            alg, current.name + "'", current_cert.vertices_after,
            current_cert.faces_after, current_cert.labels_after,
            current_cert.weights_after,
        )
        step_drift = alg.add(alg.from_payload(current_cert.naive_after),
                             alg.from_payload(current_cert.naive_before))
        defects = alg.add(defects, step_drift)
    naive_end = current.naive_phi()
    assert current.phi_mu() == mu_octa.phi_mu()
    assert alg.add(naive_end, naive_start) == defects
    print(f"  3-move history under mu: Phi_mu(end) = Phi_mu(start) = "
          f"{alg.describe(mu_octa.phi_mu())}; naive telescopes by "
          f"{alg.describe(defects)} (== the Work-2-3 history defect sum)")

    # the no-carry phenomenon for odd arity over F_2
    print("  no-carry measurement (odd arity over F_2):")
    for name, algebra in (("T^2", b["alg"]), ("RP^2", b["rp"]), ("S^2", b["s2"])):
        unit = algebra.unit()
        n = carry_ok = 0
        for parent in algebra.all_elements():
            n += 1
            acc = algebra.zero()
            for element in (algebra.add(parent, unit), unit, unit):
                acc = algebra.add(acc, element)
            carry_ok += acc == parent
        assert carry_ok == 0
        print(f"    {name}: (mu+1,1,1) conserves on {carry_ok}/{n} parents "
              f"(never: 1+1+1 = 1 over F_2) -- the conserving stellar")
        print(f"      distributions are the concentrating placements; the flip "
              f"(even arity) still carries")

    expect_raise(lambda: pr.mu_stellar(muc, (0, 1, 2), alg.zero(),
                                       [alg.payload(one), alg.payload(alg.zero()),
                                        alg.payload(alg.zero())]),
                 "non-conserving distribution refused (parent = alpha*beta)")
    print("  (note: (mu,1,1) DOES conserve over F_2 -- 1+1 = 0; the violated")
    print("   law above is sum(children) = mu(parent), recomputed)")
    return {"mu_history_end": current}


def section_d(b) -> dict:
    banner("§D  Remedy 3 — correction complexes: defects cancelled by patches")
    alg = b["alg"]
    one, alpha, beta = b["one"], b["alpha"], b["beta"]

    moves = []
    m_dead = pm.stellar_subdivide(b["tet"], (0, 1, 2), alg.zero())
    m_unit = pm.stellar_subdivide(b["tet"], (0, 1, 2), one)
    moves.append(("tet 1-3, u = 0", m_dead))
    moves.append(("tet 1-3, u = 1", m_unit))
    flip = pm.edge_flip(b["octa"], (0, 1))
    moves.append(("octa 2-2 flip", flip))
    sq14 = pm.stellar_subdivide(b["square"], (0, 1, 3, 2), one)
    moves.append(("square 1-4", sq14))
    print("  single-move corrections (monomial patch | universal tetrahedron patch):")
    for label, move in moves:
        cm = pr.correct_move(alg, move, "monomial")
        assert cm.verifies(alg, move)
        if len(move.descriptor[1]) == 3:
            ct = pr.correct_move(alg, move, "tetrahedron")
            assert ct.verifies(alg, move)
            tetra_note = (f"tetra faces {len(ct.patch_faces)} (port "
                          f"{'v' + str(ct.port_vid) if ct.port_vid is not None else 'disjoint'})")
        else:
            tetra_note = "tetra patch: n/a (non-triangular 1-4)"
        print(f"    {label:<16} defect {alg.describe(alg.from_payload(move.defect)):<14} "
              f"monomial faces {len(cm.patch_faces)} (port "
              f"{'v' + str(cm.port_vid) if cm.port_vid is not None else 'disjoint'}) | "
              f"{tetra_note}")
    print("  (the universal tetrahedron patch belongs to the TRIANGULAR bistellar")
    print("   family -- the 1-4 quad defect is not Theta and takes the monomial patch)")

    # port neutrality: attach the flip's correction through EVERY
    # label-consistent port; the union value is port-independent
    faces_p, labels_p, value = pr.monomial_correction_patch(
        alg, alg.from_payload(flip.defect), 7,
    )
    table = {vid: tuple(payload) for vid, payload in labels_p}
    carrier_labels = dict(flip.labels_after)
    ports_tried = 0
    for patch_vid, patch_label in sorted(table.items()):
        for carrier_vid, carrier_label in sorted(carrier_labels.items()):
            if patch_label != tuple(carrier_label):
                continue
            substituted = [
                tuple(carrier_vid if v == patch_vid else v for v in face)
                for face in faces_p
            ]
            kept = tuple((v, p) for v, p in labels_p if v != patch_vid)
            union = pm.CupCarrier(
                alg, "union", tuple(sorted(set(flip.vertices_after)
                                           | {v for f in substituted for v in f})),
                tuple(sorted(set(flip.faces_after)
                             | {pm.canonical_face(tuple(f)) for f in substituted})),
                tuple(sorted(list(flip.labels_after) + list(kept))), False,
            )
            before = pm.CupCarrier(alg, "b", flip.vertices_before,
                                   flip.faces_before, flip.labels_before, False)
            assert union.phi_m() == before.phi_m()
            ports_tried += 1
    print(f"  port neutrality: the flip's correction attached through all "
          f"{ports_tried} label-consistent (patch, carrier) ports --")
    print("    every union restores Phi(before): for the additive Phi_M sum the port")
    print("    is value-neutral (the lineage-1 zero-port discipline degenerates)")

    # the corrected 3-move process, both patch kinds, with growth data
    history = pm.run_history("octa sequence", b["octa"],
                             [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)])
    for kind in ("monomial", "tetrahedron"):
        proc = pr.corrected_history(alg, history, patch_kind=kind)
        assert proc.verifies(alg, history)
        print(f"  corrected 3-move process ({kind} patches): per-step patch faces "
              f"{proc.patch_face_counts}, final union "
              f"{len(proc.final_union_faces)} faces, Phi(final union) = "
              f"{alg.describe(alg.from_payload(proc.final_phi))} = Phi(initial) "
              f"-- growth is linear in the move count (the theory's caveat, measured)")
    return {"flip": flip}


def section_e(b) -> dict:
    banner("§E  The exhaustive falsifier: three remedies vs the classification")
    rows = []
    for name, algebra in (("T^2", b["alg"]), ("RP^2", b["rp"]), ("S^2", b["s2"])):
        for move in ("1-3", "2-2"):
            falsification = pr.classify_remedies(algebra, move)
            rows.append((name, move, falsification))
    print(f"  {'ring':<5} {'move':<4} {'zero/total':>14} {'diag0':>7} {'sem0':>7} "
          f"{'mu cons':>12} {'disagree':>9} {'mono ok':>8} {'tetra ok':>8}")
    for name, move, f in rows:
        print(f"  {name:<5} {move:<4} {f.zero_defect:>6}/{f.total:<7} "
              f"{f.mesh_diagnostic_zero:>7} {f.macro_semantic_zero:>7} "
              f"{f.mu_conservations:>6}/{f.mu_pairs_total:<5} {f.mu_disagreements:>9} "
              f"{f.corrections_monomial:>8} {f.corrections_tetra:>8}")
    print("  (all rows cross-checked against Work 2-3's classification inside")
    print("   classify_remedies: zero counts equal; diag0 = the u=1 slice per")
    print("   (a,b,c) triple for 1-3, = the zero count for 2-2; disagreement =")
    print("   total - zero; both patch kinds restore Phi(before) everywhere)")
    t2_13 = next(f for n, m, f in rows if n == "T^2" and m == "1-3")
    print(f"  T^2 correction-size histogram (0..4 faces): {t2_13.histogram}")
    print(f"  T^2 port availability: tetra {t2_13.port_tetra}/{t2_13.total}, "
          f"monomial {t2_13.port_monomial}/{t2_13.total}")
    print("  -> the monomial patch port is often unavailable on T^2 (generator")
    print("     factors need not be among the carrier labels); the tetrahedron")
    print("     patch port always exists; both attachments are value-neutral")

    # certificate surface replay: lex-first witnesses + strided samples
    print("  certificate-surface replay (witnesses + deterministic strides):")
    alg = b["alg"]
    for name, algebra, stride in (("T^2", b["alg"], 1024), ("RP^2", b["rp"], 256),
                                  ("S^2", b["s2"], 1)):
        for move in ("1-3", "2-2"):
            falsification = next(f for n, m, f in rows if n == name and m == move)
            elements = sorted(algebra.payload(x) for x in algebra.all_elements())
            samples = [falsification.lex_first_zero, falsification.lex_first_nonzero]
            samples += [q for i, q in enumerate(product(elements, repeat=4))
                        if i % stride == 0]
            for quad in samples:
                _replay_certificates(algebra, move, quad)
            print(f"    {name} {move}: {len(samples)} quadruples replayed with full "
                  f"certificates (mesh, semantic, mu, corrections)")
    return {"rows": rows}


def _replay_certificates(algebra, move, quad):
    w, x, y, z = [algebra.from_payload(tuple(p)) for p in quad]
    if move == "1-3":
        labels = ((0, tuple(quad[1])), (1, tuple(quad[2])), (2, tuple(quad[3])))
        before = pm.CupCarrier(algebra, "base", (0, 1, 2), ((0, 1, 2),), labels, False)
        move_cert = pm.stellar_subdivide(before, (0, 1, 2), w)
        macro = pr.MacrofaceCarrier(algebra, "S", ((0, 1, 2),), labels,
                                    (((0, 1, 2),),), (), False)
        mesh_cert = pr.mesh_stellar(macro, 0, (0, 1, 2))
        sem_cert = pr.semantic_stellar(macro, 0, w)
        parent = macro.polygon_value((0, 1, 2))
        dist = tuple(algebra.payload(element) for element in
                     pr._stellar_distributions(algebra, w, parent)[0][1])
        mu_cert = pr.mu_stellar(pr.mu_from_cup(before), (0, 1, 2), w, dist)
    else:
        labels = ((0, tuple(quad[0])), (1, tuple(quad[1])),
                  (2, tuple(quad[2])), (3, tuple(quad[3])))
        before = pm.CupCarrier(algebra, "base", (0, 1, 2, 3),
                               ((0, 1, 2), (0, 1, 3)), labels, False)
        move_cert = pm.edge_flip(before, (0, 1))
        quad_cell = pm.canonical_face((2, 0, 3, 1))
        macro = pr.MacrofaceCarrier(algebra, "S", (quad_cell,), labels,
                                    (((0, 1, 2), (0, 1, 3)),), (), False)
        mesh_cert = pr.mesh_flip(macro, 0, (0, 1))
        sem_cert = None
        mu_before = pr.mu_from_cup(before)
        total = algebra.add(mu_before.weight_table[(0, 1, 2)],
                            mu_before.weight_table[(0, 1, 3)])
        dist = [algebra.payload(element) for element in
                pr._flip_distributions(algebra, total)[0][1]]
        mu_cert = pr.mu_flip(mu_before, (0, 1), dist)
    assert move_cert.verifies(algebra)
    assert mesh_cert.verifies(algebra)
    if sem_cert is not None:
        assert sem_cert.verifies(algebra)
        assert algebra.from_payload(sem_cert.drift) == algebra.from_payload(move_cert.defect)
    assert mu_cert.verifies(algebra)
    assert mu_cert.phi_mu_payload == algebra.payload(before.phi_m())
    for kind in ("monomial", "tetrahedron"):
        corrected = pr.correct_move(algebra, move_cert, kind)
        assert corrected.verifies(algebra, move_cert)
    # the mesh certificate's semantic invariance and the drift agreement
    expected = (pm.theta(algebra, algebra.unit(), x, y, z) if move == "1-3"
                else algebra.from_payload(move_cert.defect))
    assert algebra.from_payload(mesh_cert.diag_drift) == expected


def section_f(b) -> dict:
    banner("§F  Engine-2 — sympy GF(2) quotient arithmetic (independent)")
    import sympy as sp
    from itertools import product as iproduct

    class SympyQuotientF2:
        """F_2[gens]/(gen_i^k = 0) by sympy Poly reduction mod 2 — a
        different engine from QuotientMonomialAlgebraF2 (work2-3 R2)."""

        def __init__(self, gens, truncations):
            syms = sp.symbols(" ".join(gens))
            self.syms = syms if isinstance(syms, tuple) else (syms,)
            self.truncations = truncations
            self.monomials = tuple(sorted(iproduct(*[range(k) for k in truncations])))

        def normal(self, expr):
            poly = sp.Poly(sp.expand(expr), *self.syms, modulus=2)
            out = sp.Integer(0)
            for mono, coeff in poly.terms():
                if coeff % 2 == 0:
                    continue
                if any(e >= k for e, k in zip(mono, self.truncations)):
                    continue
                out += _mono_expr(self.syms, mono)
            return sp.expand(out)

        def coefficients(self, expr):
            poly = sp.Poly(sp.expand(expr), *self.syms, modulus=2)
            terms = dict(poly.terms())
            return tuple(1 if terms.get(mono, 0) % 2 else 0
                         for mono in self.monomials)

    def _mono_expr(syms, mono):
        out = sp.Integer(1)
        for sym, exp in zip(syms, mono):
            out *= sym ** exp
        return out

    engines = (
        ("T^2", SympyQuotientF2(("alpha", "beta"), (2, 2)), b["alg"], 128),
        ("RP^2", SympyQuotientF2(("x",), (3,)), b["rp"], 1),
        ("S^2", SympyQuotientF2(("u",), (2,)), b["s2"], 1),
    )
    for name, engine, algebra, stride in engines:
        syms = engine.syms
        elements = sorted(algebra.payload(x) for x in algebra.all_elements())
        payload_to_expr = {}
        for payload in elements:
            element = algebra.from_payload(payload)
            expr = sp.Integer(0)
            for mono, bit in zip(engine.monomials, element.coefficients):
                if bit:
                    expr += _mono_expr(syms, mono)
            payload_to_expr[payload] = sp.expand(expr)
        checked = zero = 0
        histogram = [0] * 5
        for i, quad in enumerate(product(elements, repeat=4)):
            if i % stride:
                continue
            w, x, y, z = (payload_to_expr[p] for p in quad)
            u_, a_, b_, c_ = (algebra.from_payload(tuple(p)) for p in quad)
            # 1-3 and 2-2 defects recomputed by sympy, both compared to the
            # module's certified defect functions (payload-level agreement)
            defect13 = engine.normal(w * (x * y + y * z + z * x) + x * y * z)
            assert engine.coefficients(defect13) == tuple(
                pm.defect_stellar(algebra, a_, b_, c_, u_).coefficients)
            defect22 = engine.normal((w + x) * (y * z) + (w * x) * (y + z))
            assert engine.coefficients(defect22) == tuple(
                pm.defect_flip(algebra, u_, a_, b_, c_).coefficients)
            zero_flag = engine.coefficients(defect13) == tuple(
                0 for _ in engine.monomials)
            zero += zero_flag
            # the universal tetrahedron patch value equals Theta, whose
            # coefficients are the patch realization's terms by construction
            tetra = engine.normal(w * x * y + w * x * z + w * y * z + x * y * z)
            assert engine.normal(tetra + defect13) == 0
            assert engine.normal(tetra + defect22) == 0
            histogram[sum(engine.coefficients(defect13))] += 1
            checked += 1
        print(f"  {name}: {checked} quadruples recomputed by sympy quotient arithmetic")
        print(f"    (1-3 and 2-2 defect payloads, Theta identities, patch terms): "
              f"exact agreement; zero-defect {zero}")
        if stride == 1:
            falsification = pr.classify_remedies(algebra, "1-3")
            assert zero == falsification.zero_defect
            assert tuple(histogram) == tuple(falsification.histogram)
            print(f"    zero count and correction-size histogram match the falsifier: "
                  f"{tuple(histogram)}")
    return {}


def section_g(b, macros) -> None:
    banner("§G  Adversarial controls (fail-closed) and vacuity discipline")
    alg = b["alg"]
    one, alpha, beta = b["one"], b["alpha"], b["beta"]

    # G1: constructor screens
    good_labels = ((0, alg.payload(one)), (1, alg.payload(alpha)),
                   (2, alg.payload(beta)))
    expect_raise(
        lambda: pr.MacrofaceCarrier(
            alg, "S", ((0, 1, 2),), good_labels, (((0, 1, 5),),), ()),
        "mesh triangle with a foreign vertex")
    expect_raise(
        lambda: pr.MacrofaceCarrier(
            alg, "S", ((0, 1, 3, 2),),
            good_labels + ((3, alg.payload(one)),),
            (((0, 1, 3), (0, 2, 3), (1, 2, 3)),), ()),
        "mesh with a floating extra triangle breaks the mesh screen")
    expect_raise(
        lambda: pr.MacrofaceCarrier(
            alg, "S", ((0, 1, 2),), good_labels + ((3, alg.payload(one)),),
            (((0, 1, 2),),), ()),
        "a label on a non-semantic vertex refused")
    # a legitimate two-cell surface (two triangles sharing an edge as CELLS)
    two_cell = pr.MacrofaceCarrier(
        alg, "S", ((0, 1, 2), (0, 1, 3)),
        good_labels + ((3, alg.payload(one)),),
        (((0, 1, 2),), ((0, 1, 3),)), (),
    )
    expect_raise(lambda: pr.mesh_flip(two_cell, 0, (0, 1)),
                 "flip of a cell-boundary edge refused (edge not interior to one mesh)")

    # G2: tampered mesh certificate (label swapped, digest honestly recomputed)
    cert = pr.mesh_stellar(macros["mc_tet"], 0, (0, 1, 2))
    tampered_labels = tuple((vid, alg.payload(beta) if vid == 1 else payload)
                            for vid, payload in cert.labels_after)
    tampered = replace(cert, labels_after=tampered_labels, digest="pending")
    object.__setattr__(tampered, "digest", pr._digest(tampered._digest_input()))
    assert tampered != cert and not tampered.verifies(alg)
    print("  G2 tampered mesh certificate (label swapped, digest recomputed): "
          "rejected; asserted different first")

    # G3: tampered mu certificate (one child weight flipped, digest recomputed)
    muc = pr.mu_from_cup(b["tet"])
    dist = tuple(alg.payload(element) for element in
                 pr._stellar_distributions(alg, alg.zero(),
                                           muc.weight_table[(0, 1, 2)])[0][1])
    mu_cert = pr.mu_stellar(muc, (0, 1, 2), alg.zero(), dist)
    flipped = tuple(
        (face, alg.payload(alg.add(alg.from_payload(payload), one)))
        if i == 0 else (face, payload)
        for i, (face, payload) in enumerate(mu_cert.weights_after)
    )
    tampered_mu = replace(mu_cert, weights_after=flipped, digest="pending")
    object.__setattr__(tampered_mu, "digest", pr._digest(tampered_mu._digest_input()))
    assert tampered_mu != mu_cert and not tampered_mu.verifies(alg)
    print("  G3 tampered mu certificate (child weight flipped, digest "
          "recomputed): rejected; asserted different first")

    # G4: tampered correction + forged empty patch + mismatched port
    flip = pm.edge_flip(b["octa"], (0, 1))
    cm = pr.correct_move(alg, flip, "monomial")
    sub_labels = tuple(
        (vid, alg.payload(beta) if i == 0 else payload)
        for i, (vid, payload) in enumerate(cm.patch_labels)
    )
    tampered_cm = replace(cm, patch_labels=sub_labels, digest="pending")
    object.__setattr__(tampered_cm, "digest", pr._digest(tampered_cm._digest_input()))
    assert tampered_cm != cm and not tampered_cm.verifies(alg, flip)
    print("  G4 tampered correction (patch label substituted, digest "
          "recomputed): rejected; asserted different first")
    forged_empty = replace(cm, patch_faces=(), patch_labels=(), digest="pending")
    object.__setattr__(forged_empty, "digest", pr._digest(forged_empty._digest_input()))
    assert forged_empty != cm and not forged_empty.verifies(alg, flip)
    print("  G4 forged empty patch for a nonzero defect: rejected "
          "(empty iff defect = 0 is recomputed)")
    carrier_labels = dict(flip.labels_after)
    wrong_port = min(v for v, p in carrier_labels.items()
                     if tuple(p) != dict(cm.patch_labels)[cm.patch_port_vid])
    mismatched = replace(cm, port_vid=wrong_port, digest="pending")
    object.__setattr__(mismatched, "digest", pr._digest(mismatched._digest_input()))
    assert mismatched != cm and not mismatched.verifies(alg, flip)
    print("  G4 label-mismatched port: rejected by replay (the port rule is "
          "recomputed, not trusted)")

    # G5: tampered semantic certificate (drift payload altered)
    cs = pr.semantic_stellar(macros["mc_square"], 0, one)
    tampered_cs = replace(cs, drift=alg.payload(beta), digest="pending")
    object.__setattr__(tampered_cs, "digest", pr._digest(tampered_cs._digest_input()))
    assert tampered_cs != cs and not tampered_cs.verifies(alg)
    print("  G5 tampered semantic-stellar drift: rejected; asserted different first")

    # G6: scope grep of the module surface
    source = open("apoly/phi_remedies.py").read()
    for forbidden in ("sympy", "apoly.topology", "M_total", "decorated_cup",
                      "K.value", "phi_fiber"):
        assert forbidden not in source, forbidden
    roots = {re.match(r"\s*from (\w+)", line).group(1)
             for line in source.splitlines()
             if line.startswith("from ")}
    assert roots <= {"apoly", "dataclasses", "hashlib", "itertools", "typing",
                     "__future__"}, roots
    print(f"  G6 scope grep: no sympy/topology/M_total/decorated_cup/value oracles "
          f"in the module; import roots {sorted(roots)}")

    print("  vacuity: every tamper above was asserted to differ from the honest")
    print("  object before its rejection was counted (Work-2-3 R1 discipline)")


def main() -> None:
    print("exp205 — the three theory remedies vs the exhaustive classification")
    b = build_fixtures()

    # the standing descent regression (gate G5'; charter §3)
    a, c, u = make_vars("a c u")
    cases = [
        ("a+c", realize_glued(a + c)),
        ("ac+a*u+c", realize_glued(a * c + a * u + c)),
        ("-a-c (signs)", realize_glued(-a - c)),
    ]
    names = pm.point_regression_gate(cases)
    assert pm.point_regression_negative_control(cases)
    print(f"  G5' descent regression still green on {list(names)} "
          f"(negative control caught)")

    macros = section_a(b)
    section_b(b, macros)
    section_c(b)
    section_d(b)
    fals = section_e(b)
    section_f(b)
    section_g(b, macros)

    banner("exp205 PASS")
    print("  all three theory remedies exist as certified, replayable")
    print("  constructions, and the exhaustive falsifier measures each against")
    print("  Work 2-3's classification: macroface mesh moves are totally invariant")
    print("  while their diagnostic drifts by Theta; mu transfers conserve on every")
    print("  quadruple and disagree with the naive recomputation exactly on the")
    print("  nonzero-defect set; both correction patch kinds restore Phi(before)")
    print("  on every quadruple of every ring, with the correction size histogram")
    print("  a manifold-dependent measurement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
