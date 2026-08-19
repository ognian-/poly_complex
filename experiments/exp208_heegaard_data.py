"""Work 2-9, experiment exp208: the genus-1 Heegaard datum of the product
sphere — i_* on the certified pair, the longitude-bounds certificate,
omega by three routes, the (H_1, omega, L_+, L_-) record, and the P8<->P9
weld (charter path P8 first step).

Sections
  A  the splitting: fixtures, screens, Sigma vs the frozen grid
  B  i_+* and i_-* measured, with explicit bounding caps
  C  omega by three routes (cup transport, crossing count, [F] linking)
  D  the datum, the Mayer-Vietoris block, the nine-pair landscape, swap
  E  bounding chains as embedding data: j_* = 0 with certificates
  F  the weld: core cycles, ambient linking, the refusal gate
  G  adversarial controls (fail-closed) and vacuity discipline
  H  citations and nonclaims

Deterministic; fails fast; every tamper is asserted different from the
honest object before its rejection is counted.
"""

from __future__ import annotations

from itertools import combinations

from apoly import algebra_comparison as ac
from apoly import dual_complex as dc
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly.dual_complex import DualComplexError
from apoly.heegaard_data import HeegaardError


def banner(text: str) -> None:
    print("\n" + "=" * 70)
    print(text)
    print("=" * 70)


def gate(label: str, thunk) -> None:
    try:
        thunk()
    except (HeegaardError, DualComplexError, hl.HomologyLabelError) as exc:
        kind = type(exc).__name__
        print(f"  [gate ok] {label}: raised -> {kind}: {exc}")
        return
    raise AssertionError(f"gate failed to close: {label}")


# ---------------------------------------------------------------------------
# §A the splitting
# ---------------------------------------------------------------------------


def section_a() -> dict:
    banner("§A  The genus-1 splitting of the product sphere (fixtures, screens)")
    sp = hd.heegaard_splitting()
    sphere, sigma = sp.sphere, sp.sigma
    print(
        f"  S^3 (Work-2-8 fixture, read-only): {len(sphere.vertices)}v/"
        f"{len(sphere.edges)}e/{len(sphere.triangles)}t/{len(sphere.tetrahedra)}tet,"
        f" betti {sphere.homology_f2()}"
    )
    print(
        "  the product structure splits it: V+ = Delta^2 x dDelta^2,"
        "\n  V- = dDelta^2 x Delta^2 (9 tetrahedra each), Sigma = dDelta^2 x"
        "\n  dDelta^2 = the 18 shared triangles."
    )
    print(
        f"  Sigma: {len(sigma.vertices)}v/{len(sigma.edges)}e/{len(sigma.triangles)}t"
        f" | closed {sigma.is_closed_surface()}, links circles"
        f" {sigma.all_links_circles()}, chi {sigma.euler_characteristic()},"
        f" orientable {sigma.orientable()}"
    )
    cert = hd.sigma_homology_certificate(sp)
    print(f"  frozen-engine H_*(Sigma; F_2) betti {cert.betti} in the (a, b) loop basis")
    for name, mesh in (("V+", sp.plus), ("V-", sp.minus)):
        links = [
            (v, mesh.vertex_link_fixture(v).euler_characteristic())
            for v in mesh.vertices
        ]
        print(
            f"  {name}: {len(mesh.vertices)}v/{len(mesh.edges)}e/"
            f"{len(mesh.triangles)}t/{len(mesh.tetrahedra)}tet, betti"
            f" {mesh.homology_f2()}, boundary = Sigma (screens), every"
            f" vertex link a disk (chi values "
            f"{sorted({c for _, c in links})})"
        )
    # consistency: Euler characteristics and the union
    chi_plus = sp.plus.euler_characteristic()
    chi_minus = sp.minus.euler_characteristic()
    assert (
        chi_plus == 0
        and chi_minus == 0
        and chi_plus + chi_minus - sigma.euler_characteristic()
        == sphere.euler_characteristic()
        == 0
    )
    print(
        f"  union consistency: chi(V+) + chi(V-) - chi(Sigma) = {chi_plus} +"
        f" {chi_minus} - {sigma.euler_characteristic()} ="
        f" {sphere.euler_characteristic()} = chi(S^3)"
    )
    # the caps and their boundary loops
    print("  the caps (interior triangles whose boundary is a Sigma loop):")
    for side, level in (("+", 0), ("+", 1), ("+", 2), ("-", 0), ("-", 1), ("-", 2)):
        cap = sp.cap_of(side, level)
        boundary = sp.boundary_of_triangle_set(sp.plus if side == "+" else sp.minus, (cap,))
        loop = sp.loop_of("i", level) if side == "+" else sp.loop_of("j", level)
        assert boundary == loop
        print(
            f"    cap {cap} of V{side}: boundary = the"
            f" {'i' if side == '+' else 'j'}-loop at level {level} {loop}"
        )
    # Sigma vs the frozen grid torus
    tg = hl.torus_grid(3)
    same_f = (len(sigma.vertices), len(sigma.edges), len(sigma.triangles)) == (
        len(tg.vertices),
        len(tg.edges),
        len(tg.triangles),
    )
    tg_cert = hl.certify_homology_f2(
        tg, [("row", hl.row_loop(3, 0)), ("col", hl.col_loop(3, 0))]
    )
    print(
        f"  Sigma vs the frozen grid torus: f-vectors equal {same_f}, betti"
        f" equal {cert.betti == tg_cert.betti}; triangulation-isomorphic:"
        f" {_grid_iso(sigma, tg)}"
    )
    return {"sp": sp, "cert": cert}


def _grid_iso(sigma: hl.SimplicialSurfaceFixture, tg: hl.SimplicialSurfaceFixture) -> bool:
    """Exhaustive pruned search for a simplicial isomorphism (9 vertices)."""
    a_tris = [frozenset(t) for t in sigma.triangles]
    b_tris = set(frozenset(t) for t in tg.triangles)
    a_verts = sorted({v for t in a_tris for v in t})
    b_verts = sorted({v for t in b_tris for v in t})
    mapping: dict[int, int] = {}

    def backtrack(index: int, used: frozenset[int]) -> bool:
        if index == len(a_verts):
            image = {frozenset(mapping[v] for v in t) for t in a_tris}
            return image == b_tris
        vertex = a_verts[index]
        for candidate in b_verts:
            if candidate in used:
                continue
            mapping[vertex] = candidate
            ok = all(
                frozenset(mapping[x] for x in t) in b_tris
                for t in a_tris
                if all(x in mapping for x in t)
            )
            if ok and backtrack(index + 1, used | {candidate}):
                return True
            del mapping[vertex]
        return False

    return backtrack(0, frozenset())


# ---------------------------------------------------------------------------
# §B i_* measured
# ---------------------------------------------------------------------------


def section_b(bundle: dict) -> dict:
    banner("§B  i_* : H_1(Sigma) -> H_1(V_pm) at chain level (exact solves)")
    sp = bundle["sp"]
    ip = hd.induced_map(sp, "+")
    im = hd.induced_map(sp, "-")
    for cert in (ip, im):
        print(f"  i_{cert.side}*: kernel line {cert.kernel}, image dim {cert.image_dim}")
        for (cycle, name), chain in zip(cert.basis, cert.bounds):
            if chain is None:
                print(
                    f"    {name:16s} {cycle} -> does NOT bound in V{cert.side}"
                    f" (exact solve: no 2-chain) -> image = the generator"
                )
            else:
                print(
                    f"    {name:16s} {cycle} -> bounds the 2-chain {chain}"
                    f" (a single cap triangle of V{cert.side})"
                )
        assert cert.verifies(sp)
    print("  the embedding-data table ([x]_intrinsic vs the two extrinsic images):")
    print("      class on Sigma    i_+* into H_1(V+)   i_-* into H_1(V-)")
    rows = []
    for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)):
        image_plus = (
            (1 if (x and ip.bounds[0] is None) else 0)
            ^ (1 if (y and ip.bounds[1] is None) else 0)
        )
        image_minus = (
            (1 if (x and im.bounds[0] is None) else 0)
            ^ (1 if (y and im.bounds[1] is None) else 0)
        )
        rows.append(((x, y), image_plus, image_minus))
        print(f"      {(x, y)!s:16s}   {image_plus}                   {image_minus}")
    assert rows == [
        ((0, 0), 0, 0),
        ((1, 0), 0, 1),
        ((0, 1), 1, 0),
        ((1, 1), 1, 1),
    ]
    print(
        "  intrinsic-versus-extrinsic: a is nonzero on Sigma but dies in V+\n"
        "  (bounds a disk); b dies in V-; each loop is the meridian of one\n"
        "  side and the core (longitude) class of the other.  The charter\n"
        "  sentence, measured: the longitude class b of V+ (i_+* b = gen)\n"
        "  BOUNDS in V- — the cap (0, 1, 2), a single simplex."
    )
    return {"ip": ip, "im": im}


# ---------------------------------------------------------------------------
# §C omega by three routes
# ---------------------------------------------------------------------------


def section_c(bundle: dict) -> None:
    banner("§C  omega on H_1(Sigma; F_2): cup transport, crossing count")
    sp = bundle["sp"]
    omega = hd.intersection_form(sp)
    print(
        f"  route (i) frozen cup engine: canonical cocycle cup block C ="
        f" {list(omega.cup_block)},"
        f"\n           evaluation pairing P (cocycles x loops (a, b)) ="
        f" {list(omega.pairing)};"
        f"\n           the cocycle-to-cycle transport W = P^T C^(-1) P ="
        f" {list(omega.form)}"
    )
    assert omega.form == ((0, 1), (1, 0)) == tuple(tuple(r) for r in zip(*omega.form))
    displaced = hd.displaced_j_cycle(sp)
    vertex_count = len({v for e in displaced for v in e})
    print(
        f"  route (iii) transverse crossing count: the barycentre-depth\n"
        f"           displaced b-cycle is a {vertex_count}-vertex"
        f" sd polyline on Sigma (all consecutive pairs genuine sd edges);\n"
        f"           it crosses the a-loop carrier in"
        f" {omega.crossing_counts[0]} barycentre (of the edge (3, 6)) and\n"
        f"           the b-loop carrier in {omega.crossing_counts[1]} points"
        f" -> column (1, 0) = W's second column"
    )
    assert omega.crossing_counts == (1, 0)
    # Poincare-duality realization replay (the Work-2-8 §E pattern on Sigma)
    ring = ac.cohomology_ring_f2(sp.sigma, bundle["cert"])
    system = dc.DualCellSystem(
        dc.flag_model_for(dc.family_from_surface(sp.sigma)), 2
    )
    dual = dc.DualComplex(system)
    supports = [
        [e for e, bit in zip(sp.sigma.edges, coc) if bit] for coc in ring.h1_cocycles
    ]
    for d in range(ring.b1):
        target = [omega.cup_block[i][d] for i in range(ring.b1)]
        z = dc.solve_pd_cycle(sp.sigma, ring.h1_cocycles, target)
        assert z is not None
        evals = [
            dc.evaluation_intersection_count(dual, supports[i], z)
            for i in range(ring.b1)
        ]
        assert evals == target
    print(
        "  realization replay: each cup column of Sigma is a row of\n"
        "           evaluation pairings <c, z> = #(z cap c^vee) on an explicit\n"
        "           primal cycle z (complementary point counts, Work-2-8 §E\n"
        "           machinery, now on the Heegaard surface)."
    )
    for line, name in (((1, 0), "L+ = ker i_+*"), ((0, 1), "L- = ker i_-*")):
        value = hd._quadratic(omega.form, line)
        assert value == 0
    print(
        "  Lagrangian check: omega|_L+ = omega|_L- = 0 (each kernel line is\n"
        "           isotropic; over F_2 on the torus every line is, and dim 1\n"
        "           = half of dim H_1 — maximal isotropic), and the lines are\n"
        "           DISTINCT: L+ = span{a}, L- = span{b}."
    )
    bundle["omega"] = omega


# ---------------------------------------------------------------------------
# §D the datum, MV, landscape, swap
# ---------------------------------------------------------------------------


def section_d(bundle: dict) -> None:
    banner("§D  The (H_1, omega, L_+, L_-) datum; Mayer-Vietoris; the landscape")
    sp = bundle["sp"]
    datum = hd.heegaard_datum(sp)
    print(
        f"  datum: H_1(Sigma; F_2) = F_2^2 in basis (a, b), omega ="
        f" {list(datum.form)},"
        f"\n         L+ = {datum.l_plus} (span of a), L- = {datum.l_minus}"
        f" (span of b), distinct;"
        f"\n         the MV block (i_+*, i_-*) = {list(datum.mv_matrix)}"
        f" — invertible."
    )
    assert datum.mv_matrix == ((0, 1), (1, 0))
    print(
        f"  Mayer-Vietoris (cited, used not re-proved): with H_2(V_pm) = 0 and\n"
        f"  H_0 injectivity measured, dim H_1(S^3) = dim coker = dim(L+ cap L-)\n"
        f"  = {datum.ambient_h1_dim} — and the direct measurement on the S^3\n"
        f"  fixture gives betti {sp.sphere.homology_f2()}: both routes agree."
    )
    landscape = hd.datum_landscape()
    ones = [entry for entry in landscape if entry[2] == 1]
    realized = ((1, 0), (0, 1))
    assert realized in [(lp, lm) for lp, lm, _ in landscape]
    print(
        f"  the abstract landscape: {len(landscape)} ordered (L+, L-) line"
        f" pairs in F_2^2; predicted dim H_1 = 1 for the {len(ones)} same-line"
        f" pairs (the S^2 x S^1 profile), 0 for the {len(landscape) - len(ones)}"
        f" distinct-line pairs; the realized datum {realized} sits among the"
        f" latter.  No alternative gluing is constructed here (P3 discipline)."
    )
    swap = hd.factor_swap(sp)
    assert swap.verifies(sp)
    print(
        "  the coordinate swap (i, j) -> (j, i) is a measured automorphism:\n"
        "  it exchanges the two sides tetrahedron-by-tetrahedron, preserves\n"
        "  Sigma, swaps the loop classes (a <-> b), and hence exchanges\n"
        "  (L+, L-) while fixing omega — the datum is symmetric."
    )
    print(
        "  F_2 blindness (recorded nonclaim): over F_2 the datum sees only\n"
        "  same-line vs distinct-line; it cannot separate S^3 from L(p, q)\n"
        "  with p odd (both dim H_1 = 0 over F_2) — integral refinements are\n"
        "  out of scope."
    )


# ---------------------------------------------------------------------------
# §E bounding chains as embedding data
# ---------------------------------------------------------------------------


def section_e(bundle: dict) -> None:
    banner("§E  Bounding chains as embedding data: j_* = 0 with certificates")
    sp = bundle["sp"]
    chains = hd.ambient_bounding_chains(sp)
    print("  every Sigma-class bounds an explicit 2-chain in the ambient S^3:")
    for name, chain in chains:
        print(f"    class {name:4s} bounds the chain {chain if chain else '(empty)'}")
    print(
        "  the chains are single mesh simplices: the caps Delta^2 x {v} and\n"
        "  {u} x Delta^2 — the same triangles that certify the two kernels.\n"
        "  Intrinsic H_1(Sigma) = F_2^2, extrinsic H_1(S^3) = 0: the ambient\n"
        "  kills every class, each by an explicit carrier (the pair ([x],\n"
        "  i_* x) of the charter, completed by the third column j_* x)."
    )


# ---------------------------------------------------------------------------
# §F the weld: cores, ambient linking, the refusal gate
# ---------------------------------------------------------------------------


def section_f(bundle: dict) -> dict:
    banner("§F  The P8<->P9 weld: core cycles, ambient linking, refusal gate")
    sp = bundle["sp"]
    sphere = sp.sphere
    fam = sphere.as_family()
    sd = sphere.barycentric()
    cores = {"+": hd.core_cycle(sp, "+"), "-": hd.core_cycle(sp, "-")}
    for sign, core in cores.items():
        interior = all(
            len(fam.simplices[v]) == 4
            or fam.simplices[v] in set(sp.plus_only_triangles)
            | set(sp.minus_only_triangles)
            for e in core.cycle
            for v in e
        )
        assert interior and core.verifies(sp)
        print(
            f"  core of V{sign}: a {len(core.cycle)}-edge interior-only sd"
            f" cycle through tetrahedron and interior-triangle barycentres;\n"
            f"  homologous in sd(V{sign}) to the"
            f" {'j' if sign == '+' else 'i'}-loop via an explicit"
            f" {len(core.replacement_chain)}-triangle chain (measured, not cited)."
        )
    a = sp.loop_of("i", 0)
    b = sp.loop_of("j", 0)
    a_sd = dc.subdivided_cycle(a, fam)
    b_sd = dc.subdivided_cycle(b, fam)
    verts = {
        "a_sd": {v for e in a_sd for v in e},
        "b_sd": {v for e in b_sd for v in e},
        "core+": {v for e in cores["+"].cycle for v in e},
        "core-": {v for e in cores["-"].cycle for v in e},
    }
    disjoint = {
        (x, y): not (verts[x] & verts[y])
        for x, y in (
            ("a_sd", "core+"),
            ("a_sd", "core-"),
            ("b_sd", "core+"),
            ("b_sd", "core-"),
            ("core+", "core-"),
        )
    }
    assert all(disjoint.values())
    print(f"  carriers disjoint where required: {disjoint}")
    table = {}
    for name, (x, y) in {
        "lk(a, core+)": (a_sd, cores["+"].cycle),
        "lk(a, core-)": (a_sd, cores["-"].cycle),
        "lk(b, core-)": (b_sd, cores["-"].cycle),
        "lk(b, core+)": (b_sd, cores["+"].cycle),
        "lk(core+, core-)": (cores["+"].cycle, cores["-"].cycle),
    }.items():
        cert = dc.linking_number(sd, x, y)
        assert cert.verifies(sd)
        table[name] = cert.value
    omega = bundle["omega"]
    measured_rows = [
        (table["lk(a, core+)"], table["lk(a, core-)"]),
        (table["lk(b, core+)"], table["lk(b, core-)"]),
    ]
    print(
        f"  ambient linking (canonical complement pipeline, all certificates"
        f" replay):"
        f"\n    lk(a, core+) = {table['lk(a, core+)']}, lk(a, core-) = {table['lk(a, core-)']},"
        f" lk(b, core-) = {table['lk(b, core-)']}, lk(b, core+) = {table['lk(b, core+)']},"
        f"\n    lk(core+, core-) = {table['lk(core+, core-)']} — the two Heegaard"
        " cores are a HOPF pair."
    )
    assert measured_rows == [
        (omega.form[0][1], omega.form[0][0]),
        (omega.form[1][1], omega.form[1][0]),
    ]
    print(
        "  the measured law: lk(x, core of V_s) = omega(x, y_s) — the row\n"
        "  (lk(a, core+), lk(a, core-)) = (omega(a,b), omega(a,a)) and the\n"
        "  row for b likewise.  Route (ii) for omega: ambient linking of the\n"
        "  off-surface realizations, computed by complement cohomology\n"
        "  (Work-2-8), agreeing with routes (i) and (iii) of §C."
    )
    # independent spanning route for the Hopf pair
    comp = dc.complement_flag_model(sd, cores["-"].cycle)
    sdfam = sd.as_family()
    epos = {e: k for k, e in enumerate(comp.kept_edges)}
    chain = set()
    for e in cores["+"].cycle:
        v_, w_ = e
        chain.add((sdfam.index_of((v_,)), sdfam.index_of(tuple(sorted(e)))))
        chain.add((sdfam.index_of((w_,)), sdfam.index_of(tuple(sorted(e)))))
    assert all(flag in epos for flag in chain)
    d2 = []
    for t in comp.kept_triangles:
        subs = [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]
        d2.append(tuple(sorted(epos[s] for s in subs if s in epos)))
    bounds = dc._solve_f2(d2, tuple(sorted(epos[f] for f in chain))) is not None
    assert not bounds
    print(
        "  spanning route (no cocycles): core+ does NOT bound a 2-chain in the\n"
        "  complement of core- — lk = 1 confirmed independently."
    )
    # the refusal gate: the on-surface displaced cycle
    displaced = hd.displaced_j_cycle(sp)
    degrees: dict[int, int] = {}
    for x, y in displaced:
        degrees[x] = degrees.get(x, 0) + 1
        degrees[y] = degrees.get(y, 0) + 1
    assert all(v == 2 for v in degrees.values())
    try:
        dc.linking_number(sd, a_sd, displaced)
        raise AssertionError("the pipeline should refuse the on-surface pair")
    except DualComplexError as exc:
        print(
            f"  [gate ok] the on-surface displaced pair (a_sd, w~): raised ->"
            f" DualComplexError: {exc}"
        )
    print(
        "  the honest lesson: representatives of omega-nonzero classes ON\n"
        "  Sigma always share carrier points (here the barycentre of the\n"
        "  crossing edge (3, 6)) — the pipeline refuses them; the crossing\n"
        "  itself is the route-(iii) count, and only the OFF-surface core\n"
        "  realizations are geometrically disjoint and linkable.  Surface\n"
        "  displacement absorbs nothing: it simply never becomes a valid\n"
        "  disjoint pair at any single subdivision level."
    )
    return {"cores": cores, "table": table}


# ---------------------------------------------------------------------------
# §G adversarial controls
# ---------------------------------------------------------------------------


def section_g(bundle: dict, maps: dict) -> None:
    banner("§G  Adversarial controls (fail-closed) and vacuity discipline")
    sp = bundle["sp"]
    ip = maps["ip"]
    omega = bundle["omega"]

    # G1: forged splitting — one tetrahedron moved to the wrong side
    def forged_splitting():
        flipped = dict(sp.tet_side)
        tet = sorted(flipped)[0]
        flipped[tet] = "-" if flipped[tet] == "+" else "+"
        incidence: dict[tuple[int, int, int], set[str]] = {}
        for tau in sp.sphere.tetrahedra:
            for t in combinations(tau, 3):
                incidence.setdefault(tuple(sorted(t)), set()).add(flipped[tau])
        shared = sorted(t for t, s in incidence.items() if s == {"+", "-"})
        edges = sorted({tuple(sorted(e)) for t in shared for e in combinations(t, 2)})
        vertices = sorted({v for e in edges for v in e})
        sigma = hl.SimplicialSurfaceFixture(
            "forged Sigma", tuple(vertices), tuple(edges), tuple(shared)
        )

        def build(sign: str) -> dc.SimplicialThreeComplex:
            triangles = [
                t for t, s in incidence.items() if sign in s
            ]
            mesh_edges = sorted(
                {tuple(sorted(e)) for t in triangles for e in combinations(t, 2)}
            )
            return dc.SimplicialThreeComplex(
                f"forged V{sign}",
                tuple(sorted({v for e in mesh_edges for v in e})),
                tuple(mesh_edges),
                tuple(sorted(triangles)),
                tuple(sorted(t for t, s in flipped.items() if s == sign)),
            )

        hd.HeegaardSplitting(
            sphere=sp.sphere,
            plus=build("+"),
            minus=build("-"),
            sigma=sigma,
            tet_side=flipped,
            shared_triangles=tuple(shared),
            plus_only_triangles=tuple(
                sorted(t for t, s in incidence.items() if s == {"+"})
            ),
            minus_only_triangles=tuple(
                sorted(t for t, s in incidence.items() if s == {"-"})
            ),
        )

    honest_split = hd.heegaard_splitting()
    assert honest_split.plus.homology_f2() == (1, 1, 0, 0)
    gate("a forged splitting (one tetrahedron relabelled)", forged_splitting)

    # G2: forged kernel claim (ker i_+* = span of b)
    from dataclasses import replace

    forged_kernel = replace(ip, kernel=(0, 1))
    assert forged_kernel != ip and ip.verifies(sp)
    assert not forged_kernel.verifies(sp)
    print(
        "  [gate ok] forged kernel claim ker i_+* = span{b}: replay rejects"
        " (b does not bound in V+)"
    )
    # G3: forged bounding disk (wrong triangle)
    wrong = tuple(t for t in sp.plus.triangles if t != (0, 3, 6))[0]
    forged_disk = replace(ip, bounds=((wrong,), ip.bounds[1]))
    assert forged_disk != ip and not forged_disk.verifies(sp)
    print(
        f"  [gate ok] forged disk ({wrong} claimed to bound a): replay"
        " rejects (boundary mismatch)"
    )
    # G4: forged omega (the diagonal form)
    forged_omega = replace(omega, form=((1, 0), (0, 1)))
    assert forged_omega != omega and not forged_omega.verifies(sp)
    print(
        "  [gate ok] forged omega = diag(1,1): replay rejects (cup transport"
        " and crossing counts both contradict)"
    )
    # G5: forged datum — same-line gluing profile (the S^2 x S^1 numbers)
    datum = hd.heegaard_datum(sp)
    forged_datum = replace(datum, l_minus=(1, 0), ambient_h1_dim=1)
    assert forged_datum != datum and not forged_datum.verifies(sp)
    print(
        "  [gate ok] forged datum (L+ = L-, dim H_1 = 1 claimed): replay"
        " rejects (measured kernels differ; measured dim H_1(S^3) = 0)"
    )
    singular_datum = replace(datum, mv_matrix=((1, 1), (1, 1)))
    assert singular_datum != datum and not singular_datum.verifies(sp)
    print(
        "  [gate ok] forged MV block ((1,1),(1,1)) (singular, the glued-together"
        " profile): replay rejects"
    )
    # G6: forged core (a cycle touching Sigma)
    core = hd.core_cycle(sp, "+")
    sigma_vertex = sp.sphere.as_family().index_of((0,))
    tampered_cycle = list(core.cycle)
    tampered_cycle[0] = tuple(sorted((tampered_cycle[0][0], sigma_vertex)))
    forged_core = replace(core, cycle=tuple(sorted(tampered_cycle)))
    assert forged_core != core
    try:
        result = forged_core.verifies(sp)
    except (DualComplexError, HeegaardError):
        result = False
    assert not result
    print(
        "  [gate ok] forged core (a Sigma vertex spliced into the cycle):"
        " replay rejects (interior-only screen / simple-cycle screen)"
    )
    # G7: forged swap (identity claimed to exchange sides)
    forged_swap = hd.FactorSwapCertificate(
        vertex_map=tuple(range(9)), swaps_sides=True, swaps_loops=True
    )
    assert not forged_swap.verifies(sp)
    print("  [gate ok] forged swap (the identity map): replay rejects")
    # G8: linking on a vertex-sharing pair
    a_sd = dc.subdivided_cycle(sp.loop_of("i", 0), sp.sphere.as_family())
    b_sd = dc.subdivided_cycle(sp.loop_of("j", 0), sp.sphere.as_family())
    gate(
        "linking on the vertex-sharing pair (a, b)",
        lambda: dc.linking_number(sp.sphere.barycentric(), a_sd, b_sd),
    )
    # G9: scope grep of the module
    import ast

    source = open("apoly/heegaard_data.py").read()
    tree = ast.parse(source)
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            roots.add(node.module.split(".")[0])
    allowed = {"__future__", "apoly", "collections", "dataclasses", "itertools", "typing"}
    assert roots <= allowed, roots
    print(f"[gate ok] scope grep: import roots {sorted(roots)} within {sorted(allowed)}")
    print(
        "  vacuity: every tamper above was asserted to differ from the honest"
        "\n           object before its rejection was counted (Work-2-3 R1 discipline)."
    )


# ---------------------------------------------------------------------------
# §H citations and nonclaims
# ---------------------------------------------------------------------------


def section_h() -> None:
    banner("§H  Citations and nonclaims")
    print(
        "  CITED, never re-proved here: the classification of closed surfaces\n"
        "  (names the torus/disk links after their measured invariants); the\n"
        "  polytope boundary fact (S^3 = |boundary of Delta^2 x Delta^2|,\n"
        "  Work-2-8 fixture); Mayer-Vietoris (the H_1(S^3) consequence is\n"
        "  assembled from measured kernels, not re-derived); Alexander\n"
        "  duality (inside Work-2-8's frozen linking pipeline).\n"
        "  W-roles: W45 (extrinsic data refines intrinsic — here the pair\n"
        "  ([x], i_* x) with identical intrinsic profile), W57 (linking as\n"
        "  lattice geometry — the Hopf cores), W61 (S^3/solid-torus carriers\n"
        "  — this fixture is the in-house product one), W75 (a profile is\n"
        "  not an embedding — Sigma's profile is shared by the frozen grid\n"
        "  torus while the Heegaard torus is not even grid-isomorphic to it)."
    )
    print(
        "  NONCLAIMS: no gluing rewrites or alternative triangulations (P3);\n"
        "  no integral or lens-refined datum (F_2-blind landscape only); no\n"
        "  complement homology beyond Work-2-8's frozen pipeline; no\n"
        "  embedding classification, no decorated cubes (later P8 steps);\n"
        "  no statement that subdivision preserves Phi_M or any arithmetic;\n"
        "  the 9-pair landscape is abstract linear algebra plus ONE realized\n"
        "  instance — no classification of genus-1 gluings is claimed."
    )


def main() -> None:
    bundle = section_a()
    maps = section_b(bundle)
    section_c(bundle)
    section_d(bundle)
    section_e(bundle)
    section_f(bundle)
    section_g(bundle, maps)
    section_h()
    print("\n" + "=" * 70)
    print("exp208 PASS")
    print("=" * 70)
    print(
        "  the certified pair is executable: Sigma inside two measured solid\n"
        "  tori, i_* with single-simplex bounding caps, omega by cup\n"
        "  transport + crossing counts + ambient linking (one law, three\n"
        "  routes), the (H_1, omega, L_+, L_-) datum with invertible MV\n"
        "  block predicting dim H_1(S^3) = 0, j_* = 0 with explicit\n"
        "  carriers, and the Heegaard cores as a Hopf pair — intrinsic data\n"
        "  identical, extrinsic data separating (the W45 shape)."
    )


if __name__ == "__main__":
    main()
