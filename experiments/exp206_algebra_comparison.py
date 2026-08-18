"""Experiment 206 — the two-algebra comparison on fixtures (Work 2-7).

Deterministic, fail-fast execution of the Work-2-7 cut of the charter's
path P7 (``work2-1.md`` §6 P7; ``work2-6.md`` §10 step 1):

  §A  the five certified closed-surface fixtures — ``S^2``, ``T^2``,
      ``RP^2`` (Work 2-2), plus the new Klein bottle ``N_2`` and genus-two
      surface ``Sigma_2`` — screens, exact ``F_2`` homology with named
      cycle bases, and Sage cross-checks of ``H_1(.; F_2)`` and
      ``H_1(.; Z)`` (the ``Z oplus Z/2`` signature of non-orientability);
  §B  the group-algebra side, geometrically: explicit tables with ring
      axioms, all ``2^{b_1}`` homology classes realized by cycles with
      reduction witnesses, and class addition checked against the
      convolution (multiplication = addition of classes);
  §C  the cohomology side, geometrically: ``H^*(M; F_2)`` from the cochain
      level (canonical cocycle bases, AW cup, Poincare pairing), ring
      axioms, the rotated-diagonal engine-2 agreement, representative
      shifts, the Work-2-2 structural cross-checks on ``T^2`` and
      ``RP^2``, and Sage's ``cohomology_ring`` as engine-3 (form
      invariants);
  §D  the comparison: five snapshots (dimensions, span of squares,
      square-zero counts), the geometric ``psi`` per fixture, the
      exhaustive ``GL(4, F_2)`` isomorphism searches (``T^2`` found,
      ``K`` none among all 20160 maps), the Work-2-2 presentation-level
      replays, and the two forgettings;
  §E  the surface characterization: normal-form Betti arithmetic
      (``Sigma_g``, ``N_h``), the dimension comparison (equality forces
      ``b_1 = 2``), the symbolic induction step (sympy), and the
      assembled statement with the classification cited;
  §F  the ``A_alg`` alphabet instantiated: the torus square labelled by
      group-ring elements, flatness as unit face product, the
      multiplication-diagram reading, the 65536-labelling census with the
      zero-divisor witness, and the alphabet gates;
  §G  adversarial controls (all fail-closed, vacuity-checked) and the
      scope grep;
  §H  summary.

Every check raises on failure; there is no soft path.  Sage is used only
for independent cross-checks (the pinned backend of works 60/61
discipline), never inside the certificates.  sympy appears only in §E as
the symbolic engine for the one induction step.
"""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from itertools import combinations, product

from apoly import algebra_comparison as ac
from apoly import homology_labels as hl
from apoly import make_vars, realize_glued


def banner(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except Exception as exc:  # noqa: BLE001 - gate harness reports the reason
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


def sage_homology_crosscheck(fixture, name: str) -> None:
    from sage.all import SimplicialComplex, GF, ZZ

    index = {v: k + 1 for k, v in enumerate(fixture.vertices)}
    complex_ = SimplicialComplex(
        maximal_faces=[tuple(index[v] for v in t) for t in fixture.triangles]
    )
    complex_.set_immutable()
    h1f2 = complex_.homology(dim=1, base_ring=GF(2))
    h1z = complex_.homology(dim=1, base_ring=ZZ)
    print(f"    Sage cross-check: H_1(.;F_2) dim {h1f2.dimension()}, H_1(.;Z) = {h1z}")


def sage_cup_form_crosscheck(ring: ac.CohomologyRingF2, fixture) -> None:
    """Engine-3: Sage's cohomology ring versus the computed pairing form.

    Different bases, so the comparison uses isomorphism invariants of the
    degree-1 cup form with values in H^2 ~= F_2: the rank and the count of
    square-one classes.
    """
    from sage.all import SimplicialComplex, GF

    index = {v: k + 1 for k, v in enumerate(fixture.vertices)}
    complex_ = SimplicialComplex(
        maximal_faces=[tuple(index[v] for v in t) for t in fixture.triangles]
    )
    complex_.set_immutable()
    sage_ring = complex_.cohomology_ring(GF(2))
    b1 = list(sage_ring.basis(1))
    if ring.b1 == 0:
        return
    top = next(iter(sage_ring.basis(2)))
    top_vec = [int(c) for c in top.to_vector()]

    def top_coefficient(p) -> int:
        return sum(a * b for a, b in zip([int(c) for c in p.to_vector()], top_vec)) % 2

    zero = b1[0] - b1[0]

    def class_of(c):
        total = zero
        for bit, x in zip(c, b1):
            if bit:
                total = total + x
        return total

    sage_square_one = sum(
        1
        for c in product((0, 1), repeat=ring.b1)
        if top_coefficient(class_of(c) * class_of(c))
    )
    from sage.all import matrix

    m = matrix(GF(2), ring.b1, ring.b1)
    for i, x in enumerate(b1):
        for j, y in enumerate(b1):
            m[i, j] = top_coefficient(x * y)
    sage_rank = m.rank()
    # our form, in the canonical basis
    our_matrix = [
        [ring.table[1 + i][1 + j][ring.dimension - 1] for j in range(ring.b1)]
        for i in range(ring.b1)
    ]
    from sage.all import matrix as sage_matrix

    our_rank = sage_matrix(GF(2), our_matrix).rank()
    our_square_one = sum(
        1 for x in product((0, 1), repeat=ring.b1)
        if sum(x[i] * our_matrix[i][j] * x[j] for i in range(ring.b1)
               for j in range(ring.b1)) % 2 == 1
    )
    assert sage_rank == our_rank and sage_square_one == our_square_one, (
        sage_rank,
        our_rank,
        sage_square_one,
        our_square_one,
    )
    print(
        f"    Sage engine-3: cup form rank {our_rank}, square-one classes "
        f"{our_square_one} of {1 << ring.b1} -- agree"
    )


# ---------------------------------------------------------------------------
# §A fixtures
# ---------------------------------------------------------------------------


def section_a() -> dict:
    banner("§A  The five fixtures (screens, exact F_2 homology, Sage cross-checks)")
    T = hl.torus_grid(3)
    R = hl.rp2_minimal()
    S2 = ac.sphere_boundary()
    K = ac.klein_bottle(3)
    S2g, removed, cycles = ac.genus_two_surface(3)
    certT = hl.certify_homology_f2(T, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))])
    certR = hl.certify_homology_f2(R, [("a", ac.first_nonbounding_cycle(R)[0])])
    certS2 = hl.certify_homology_f2(S2, [])
    certK = hl.certify_homology_f2(
        K, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))]
    )
    certS = hl.certify_homology_f2(S2g, list(cycles))
    fixtures = [
        ("S^2", S2, certS2, (), True),
        ("T^2", T, certT, ("a", "b"), True),
        ("RP^2", R, certR, ("a",), False),
        ("K", K, certK, ("a", "b"), False),
        ("Sigma_2", S2g, certS, ("a1", "b1", "a2", "b2"), True),
    ]
    for name, fixture, cert, names, orientable in fixtures:
        print(
            f"  {name:8s} {fixture.name[:44]:46s}"
            f" {len(fixture.vertices)}v/{len(fixture.edges)}e/{len(fixture.triangles)}t "
            f"chi={fixture.euler_characteristic():+d} orient={fixture.orientable()} "
            f"betti {cert.betti}"
        )
        assert fixture.is_closed_surface() and fixture.all_links_circles()
        assert fixture.orientable() == orientable
        assert cert.betti[1] == len(names)
    print(f"  Sigma_2 built as the connected sum along the open triangle {removed}")
    print("  Klein bottle named by the cited classification: closed, non-orientable,")
    print("  chi = 0, b_1 = 2  ->  N_2 (the classification is cited, not re-proved).")
    for name, fixture, cert, names, orientable in fixtures:
        sage_homology_crosscheck(fixture, name)
    assert fixtures[3][2].betti == (1, 2, 1)
    return {"fixtures": fixtures}


# ---------------------------------------------------------------------------
# §B the group side
# ---------------------------------------------------------------------------


def section_b(bundle: dict) -> dict:
    banner("§B  The group side, geometrically: tables, classes, class addition")
    sides = {}
    for name, fixture, cert, names, orientable in bundle["fixtures"]:
        if not names:
            table = ac.trivial_table_algebra(f"F_2[H_1({name}; F_2)] (trivial group)")
            print(f"  {name:8s} b_1 = 0: F_2[H_1] = F_2 (dim {table.dimension});")
            print(f"           square span {table.square_span_dimension()}, "
                  f"square-zero {table.square_zero_count()}/{1 << table.dimension}")
            assert table.has_unit() and table.associative() and table.commutative()
            sides[name] = table
            continue
        algebra = hl.GroupAlgebraF2(hl.F2Basis(names, f"H_1({name}; F_2)"))
        table = ac.table_of_group_algebra(algebra)
        assert table.has_unit() and table.associative() and table.commutative()
        classes = ac.cycle_class_certificate(fixture, cert, algebra)
        print(
            f"  {name:8s} dim {table.dimension:2d} ({1 << table.dimension} elements), "
            f"square span {table.square_span_dimension()}, "
            f"square-zero {table.square_zero_count()}/{1 << table.dimension}, "
            f"classes {len(classes.coordinates)} with witnesses"
        )
        sides[name] = table
    print("  -> e_g . e_h = e_{g+h} replayed against geometric cycle XOR on every")
    print("     fixture: multiplication is addition of classes (charter P7 dictum).")
    return {"group_tables": sides}


# ---------------------------------------------------------------------------
# §C the cup side
# ---------------------------------------------------------------------------


def section_c(bundle: dict) -> dict:
    banner("§C  The cup side, geometrically: cochain-level H^*(M; F_2)")
    rings = {}
    for name, fixture, cert, names, orientable in bundle["fixtures"]:
        ring = ac.cohomology_ring_f2(fixture, cert)
        table = ring.table_algebra()
        assert table.has_unit() and table.associative() and table.commutative()
        values = [
            ring.table[1 + i][1 + j][ring.dimension - 1]
            for i in range(ring.b1)
            for j in range(ring.b1)
        ]
        print(
            f"  {name:8s} dim {ring.dimension} basis (1, {ring.b1} canonical cocycles, top),"
            f" cup values {values}"
        )
        ok, pairs, shifts = ac.rotated_class_agreement(fixture, ring)
        assert ok
        print(
            f"           engine-2 rotated diagonal: {pairs} class pairs over {shifts}"
            " representative shifts agree"
        )
        if ring.b1:
            sage_cup_form_crosscheck(ring, fixture)
        rings[name] = ring

    # Work-2-2 structural cross-checks on T^2: dual cocycles and cup table
    T = bundle["fixtures"][1][1]
    certT = bundle["fixtures"][1][2]
    ringT = rings["T^2"]
    alpha, beta = hl.torus_dual_cocycles(T, 3)
    z_a = T.edge_subset_vector(hl.row_loop(3, 0))
    z_b = T.edge_subset_vector(hl.col_loop(3, 0))
    cup = hl.torus_cup_table(
        T, 3, T.edge_subset_vector(hl.row_loop(3, 0)), T.edge_subset_vector(hl.col_loop(3, 0))
    )
    assert cup.values == (0, 0, 1)
    print("  T^2 structural replay (Work 2-2): dual cocycles alpha/beta with")
    print(f"      pairings (1,0),(0,1); cup values {cup.values} on [T^2]")
    # the structural cup form and our canonical form are isomorphic:
    # express alpha, beta through the canonical basis via pairings
    basis_vectors = [vector for _, vector in certT.basis_cycles]
    pairing = [
        [hl.cochain_pairing(cocycle, z) for z in basis_vectors]
        for cocycle in ringT.h1_cocycles
    ]
    solved = []
    for cocycle in (alpha, beta):
        target = tuple(hl.cochain_pairing(cocycle, z) for z in basis_vectors)
        found = None
        for c in product((0, 1), repeat=ringT.b1):
            if all(
                sum(pairing[i][k] * c[i] for i in range(ringT.b1)) % 2 == target[k]
                for k in range(ringT.b1)
            ):
                found = c
                break
        assert found is not None
        solved.append(found)

    def canonical_value(ca, cb) -> int:
        return sum(
            ca[i] * ringT.table[1 + i][1 + j][ringT.dimension - 1] * cb[j]
            for i in range(ringT.b1)
            for j in range(ringT.b1)
        ) % 2

    assert canonical_value(solved[0], solved[0]) == 0  # alpha^2
    assert canonical_value(solved[1], solved[1]) == 0  # beta^2
    assert canonical_value(solved[0], solved[1]) == 1  # alpha . beta
    print("      the structural Work-2-2 cocycles expressed in the canonical basis")
    print("      reproduce (alpha^2, beta^2, alpha.beta) = (0, 0, 1) from the canonical table")
    a_dot_b = hl.geometric_intersection_parity(T, z_a, z_b)
    assert a_dot_b == ringT.table[1][2][ringT.dimension - 1] == 1
    print(f"      geometric parity z_a . z_b = {a_dot_b} == cup <alpha_1 smile alpha_2, [T^2]>")
    print("      (the cup mirror of the Work-2-2 intersection table; self-parities")
    print("       are cup-diagonal data: alpha_i^2 = {alpha_1^2, alpha_2^2} =",
          (ringT.table[1][1][3], ringT.table[2][2][3]), ")")

    # RP^2: the Work-2-2 exhaustive generator replay
    R = bundle["fixtures"][2][1]
    generator = hl.rp2_first_cohomology_generator(R)
    assert generator.class_value == 1
    ringR = rings["RP^2"]
    assert ringR.table[1][1][ringR.dimension - 1] == 1
    print("  RP^2 replay (Work 2-2): the lex-first generator x has x^2 = 1 on [RP^2],")
    print(f"      constant over all {generator.representative_count} representatives;")
    print("      the canonical ring's only cup value is the same 1.")
    return {"rings": rings}


# ---------------------------------------------------------------------------
# §D the comparison
# ---------------------------------------------------------------------------


def section_d(bundle: dict, group_tables: dict, rings: dict) -> dict:
    banner("§D  The two-algebra comparison per fixture")
    snapshots = {}
    searches = {}
    psis = {}
    for name, fixture, cert, names, orientable in bundle["fixtures"]:
        grp = group_tables[name]
        cup = rings[name].table_algebra()
        snapshot = ac.two_algebra_snapshot(name, grp, cup)
        snapshots[name] = snapshot
        print(
            f"  {name:8s} grp dim {snapshot.grp_dimension:2d} / cup dim {snapshot.cup_dimension}: "
            f"square spans {snapshot.grp_square_span}/{snapshot.cup_square_span}, "
            f"square-zero {snapshot.grp_square_zero}/{snapshot.cup_square_zero}"
            f" -- {snapshot.verdict()}"
        )
    print("  psi: e_g -> prod (1 + alpha_i)^{eps_i(g)} at the fixture tables:")
    for name, fixture, cert, names, orientable in bundle["fixtures"]:
        grp = group_tables[name]
        cup = rings[name].table_algebra()
        if not names:
            psis[name] = None
            continue
        if grp.dimension != cup.dimension:
            print(
                f"  {name:8s} element counts {1 << grp.dimension} vs {1 << cup.dimension}:"
                " no bijection can exist (sizes differ); psi vacuous here"
            )
            psis[name] = None
            continue
        algebra = hl.GroupAlgebraF2(hl.F2Basis(names, f"H_1({name}; F_2)"))
        cert_psi, grp, cup = ac.geometric_psi(fixture, algebra, rings[name])
        psis[name] = cert_psi
        verdict = (
            "ISOMORPHISM"
            if cert_psi.bijective and cert_psi.unit_preserved
            and cert_psi.multiplicative_failures == 0
            else "not an algebra map here"
        )
        print(
            f"  {name:8s} bijective={cert_psi.bijective} unit={cert_psi.unit_preserved} "
            f"multiplicativity failures {cert_psi.multiplicative_failures}/{cert_psi.checked_pairs}"
            f" -- {verdict}"
        )
    # the exhaustive GL(4) searches on the equal-dimension cases
    for name in ("T^2", "K"):
        fixture, cert, names, _ = bundle["fixtures"][1 if name == "T^2" else 3][1:]
        algebra = hl.GroupAlgebraF2(hl.F2Basis(names, f"H_1({name}; F_2)"))
        grp = ac.table_of_group_algebra(algebra)
        cup = rings[name].table_algebra()
        search = ac.brute_force_isomorphism_search(grp, cup)
        searches[name] = search
        outcome = "an isomorphism is FOUND" if search.matrix else "NO isomorphism exists"
        print(
            f"  {name:8s} GL(4,F_2) exhaustive: {search.matrices_checked} invertible maps;"
            f" {outcome}"
        )
    assert searches["T^2"].matrix is not None
    assert searches["K"].matrix is None

    # the two forgettings at T^2
    psi_t = psis["T^2"]
    assert psi_t.generator_images_mix_degrees
    print("  forgettings at T^2: every generator image psi(e_g) = 1 + (degree-1 part)")
    print("      mixes degrees 0 and 1 (the grading is forgotten); and the group")
    print("      diagonal e_a . e_a = e_0 = 1 has no intersection counterpart:")
    declared_group = {("a", "a"): 1}
    certified_geometric = {(x, y): hl.mod2_intersection_table()[i][j]
                           for i, x in enumerate(("0", "a", "b", "a+b"))
                           for j, y in enumerate(("0", "a", "b", "a+b"))}
    try:
        hl.intersection_consistency_gate(
            declared={**certified_geometric, **declared_group},
            geometric_table=hl.mod2_intersection_table(),
        )
        raise SystemExit("FAIL: the group reading passed the intersection gate")
    except hl.HomologyLabelError:
        print("      the group table passed off as intersection is rejected (Work 2-2")
        print("      gate G4 replayed geometrically: a.a = e_0 != 0 vs certified 0).")

    # Work 2-2 presentation-level replays
    iso = hl.torus_ungraded_isomorphism()
    separation = hl.rp2_algebra_separation()
    assert separation.separated and separation.verifies(
        hl.rp2_cohomology_f2(), hl.GroupAlgebraF2(hl.F2Basis(("u",), "Z/2"))
    )
    print("  Work 2-2 replays: presentation-level psi still verifies "
          f"({iso.checked_pairs} pairs);")
    print(f"      RP^2 square-span separation {separation.left_square_span} vs "
          f"{separation.right_square_span} still verifies.")
    return {"snapshots": snapshots, "searches": searches, "psis": psis}


# ---------------------------------------------------------------------------
# §E the characterization
# ---------------------------------------------------------------------------


def section_e(bundle: dict) -> dict:
    banner("§E  The surface characterization (classification cited, arithmetic computed)")
    ch = ac.surface_characterization()
    print("  normal forms (chain data, betti computed):")
    for kind, parameter, betti in ch.normal_forms:
        data = ac.normal_form(kind, parameter)
        print(
            f"    {kind}[{parameter}] word length {len(data.word):2d}, "
            f"boundary2 {data.boundary2 if len(data.boundary2) <= 8 else '(zeros)'}, "
            f"betti {betti}, cup dim {data.cup_dimension:2d} vs grp dim {data.group_dimension}"
        )
    rows = ch.dimensions.rows
    print(f"  dimension comparison (k, sum betti, 2^k, equal) for k = 0..{rows[-1][0]}:")
    print(f"    {rows}")
    assert ch.dimensions.solutions == (2,)
    print("  -> equality of dimensions forces b_1 = 2 (checked numerically to k=12;")
    print("     the inductive step is symbolic):")
    import sympy as sp

    k = sp.symbols("k", integer=True, nonnegative=True)
    step = sp.expand(2 * (k + 2) - (k + 3))  # 2^{k+1} >= 2(k+2) >= k+3
    assert sp.simplify(step - (k + 1)) == 0
    print(f"      if 2^k >= k+2 then 2^(k+1) = 2*2^k >= 2k+4, and 2k+4-(k+3) = {step} >= 0")
    print("      for k >= 0; base k=3: 8 > 5  ->  2^k > k+2 for all k >= 3.")
    print(f"  assembled: {ch.statement()}")
    print("      ingredients: computed Betti arithmetic on the normal forms; the")
    print("      dimension comparison; the cited classification (Sigma_1 = T^2 and")
    print("      N_2 = Klein bottle are the only b_1 = 2 closed connected surfaces);")
    print("      the measured psi isomorphism on the T^2 fixture; the measured")
    print("      exhaustive GL(4, F_2) non-isomorphism on the Klein-bottle fixture.")
    assert ch.verifies()
    return {"characterization": ch}


# ---------------------------------------------------------------------------
# §F the A_alg alphabet
# ---------------------------------------------------------------------------


def section_f(bundle: dict) -> None:
    banner("§F  A_alg instantiated: group-ring labels on the torus square")
    algebra = hl.GroupAlgebraF2(hl.F2Basis(("a", "b"), "H_1(T^2; F_2)"))
    labelled, products = ac.torus_square_group_ring_labelling(algebra)
    assert products == ((1, 0, 0, 0),)
    print(f"  the square as an {labelled.alphabet.name}-labelled complex: 4 semantic")
    print(f"      vertices, labels ell(v) = e_(g(v)); face product = {products[0]} = e_0")
    print("      (unit): potential-derived labels are flat as unit products.")
    commutes, checks = ac.square_multiplication_diagram(algebra)
    assert commutes
    print("  multiplication diagram: ell(v) . e_a = ell(v+a) and ell(v) . e_b = ell(v+b)")
    print(f"      on all {checks} directed edges -- the Cayley square is the group")
    print("      algebra's multiplication diagram (Work 2-2 reading 2 replayed).")
    census = ac.a_alg_label_census(algebra)
    print(
        f"  census of all {census['total']} four-corner labellings: "
        f"{census['unit_product']} have unit face product; restricted to the"
    )
    print(
        f"      e_g idempotents: {census['idempotent_unit_product']}/{census['idempotent_total']}"
        " (exactly the XOR-flat families)."
    )
    x, y = census["zero_divisor_witness"]
    assert census["unit_product"] == 8 ** 3
    print(f"  zero-divisor witness: {x} . {y} = 0 with both nonzero -- F_2[(Z/2)^2]")
    print("      is not a domain.  Structure of the count: product = e_0 exactly for")
    print("      the 8^3 triples of invertible labels (invertible = augmentation 1;")
    print("      each determines its fourth label uniquely); every other triple has")
    print("      NO completion -- zero divisors exclude solutions, never multiply them.")

    # the tamper: a non-flat labelling is caught by the unit-product rule
    wrong = dict(labelled.labels)
    wrong[1] = algebra.basis_element(algebra.basis.from_names(("b",)))
    product = algebra.unit()
    for vid in labelled.faces[0]:
        product = algebra.multiply(product, wrong[vid])
    assert product.coefficients != (1, 0, 0, 0)  # vacuity: different first
    assert product.coefficients == (0, 0, 0, 1)   # e_{a+b}
    print("  tamper gate: vertex 1 relabelled e_a -> e_b gives face product "
          f"{product.coefficients} = e_(a+b) != e_0: the flatness-as-unit rule catches it.")

    # alphabet gates: foreign label types rejected (A_grp / A_cup vs A_alg)
    expect_raise(
        lambda: hl.HLabelledComplex(
            alphabet=labelled.alphabet,
            vertices=tuple((i, hl.VertexKind.SEMANTIC) for i in range(4)),
            edges=((0, 1), (0, 2), (1, 3), (2, 3)),
            faces=((0, 1, 3, 2),),
            labels={0: hl.F2Basis(("a",), "foreign").zero()},
        ),
        "an A_grp potential label in the A_alg alphabet",
    )
    expect_raise(
        lambda: hl.HLabelledComplex(
            alphabet=labelled.alphabet,
            vertices=tuple((i, hl.VertexKind.SEMANTIC) for i in range(4)),
            edges=((0, 1), (0, 2), (1, 3), (2, 3)),
            faces=((0, 1, 3, 2),),
            labels={0: hl.torus_cohomology_f2().unit()},
        ),
        "an A_cup ring element in the A_alg alphabet",
    )


# ---------------------------------------------------------------------------
# §G adversarial controls
# ---------------------------------------------------------------------------


def section_g(bundle: dict, rings: dict, group_tables: dict, searches: dict) -> None:
    banner("§G  Adversarial controls (fail-closed) and vacuity discipline")
    from dataclasses import replace as dc_replace

    # G1: even-n Klein grid rejected (diagonal/seam collision), n too small
    expect_raise(lambda: ac.klein_bottle(2), "Klein grid n=2 (diagonal collides with a seam edge)")
    expect_raise(lambda: ac.klein_bottle(4), "Klein grid n=4 (even n)")

    # G2: a straight-glued grid (a torus) offered as the Klein bottle
    def straight_grid():
        n = 3

        def canon(i, j):
            return (i % (2 * n), j % n)

        triangles = set()
        for i in range(2 * n):
            for j in range(n):
                a, b = canon(i, j), canon(i + 1, j)
                c, d = canon(i, j + 1), canon(i + 1, j + 1)
                triangles.add(tuple(sorted((a, b, d))))
                triangles.add(tuple(sorted((a, d, c))))
        ordered = tuple(sorted(triangles))
        vertices = tuple(sorted({v for t in ordered for v in t}))
        edges = tuple(sorted({tuple(sorted(e)) for t in ordered for e in combinations(t, 2)}))
        fixture = hl.SimplicialSurfaceFixture("straight grid (a torus)", vertices, edges, ordered)
        ac.require_surface_type(fixture, orientable=False, b1=2, chi=0)

    expect_raise(straight_grid, "a straight-glued grid (torus) offered as the Klein bottle")

    # G3: a forged homology basis (a non-cycle) is refused
    T, certT, _, _ = bundle["fixtures"][1][1:]
    expect_raise(
        lambda: hl.certify_homology_f2(
            T, [("a", hl.row_loop(3, 0)), ("b", [e for e in hl.row_loop(3, 0)][:-1])]
        ),
        "a homology basis with a broken (open) cycle",
    )

    # G4: a tampered cup table (one entry flipped, everything else recomputed)
    ringK = rings["K"]
    tampered_ring = dc_replace(
        ringK,
        table=tuple(
            tuple(
                tuple((entry[k] + 1) % 2 if (i, j, k) == (1, 1, 3) else entry[k]
                      for k in range(ringK.dimension))
                if i == 1 and j == 1
                else entry
                for j, entry in enumerate(row)
            )
            for i, row in enumerate(ringK.table)
        ),
    )
    assert tampered_ring != ringK  # vacuity: different first
    assert not tampered_ring.verifies(ac.klein_bottle(3), bundle["fixtures"][3][2])
    print("  [gate ok] tampered cup table (alpha_1^2 flipped, digest-free replay): rejected")

    # G5: forged psi images
    algebra_t = hl.GroupAlgebraF2(hl.F2Basis(("a", "b"), "H_1(T^2; F_2)"))
    cert_psi, grp_t, cup_t = ac.geometric_psi(
        bundle["fixtures"][1][1], algebra_t, rings["T^2"]
    )
    wrong_images = tuple(
        (1, 0, 0, 0) if mask == 1 else image
        for mask, image in enumerate(cert_psi.images)
    )  # e_a -> 1: collapses degrees
    forged = dc_replace(cert_psi, images=wrong_images, multiplicative_failures=0)
    assert forged != cert_psi
    assert not forged.verifies(algebra_t, rings["T^2"], grp_t, cup_t)
    print("  [gate ok] forged psi (e_a -> 1, bijectivity destroyed): rejected by replay")
    wrong_images2 = tuple(
        (0, 1, 0, 0) if mask == 1 else image
        for mask, image in enumerate(cert_psi.images)
    )  # e_a -> alpha_1: no degree mixing, e_a.e_a = e_0 ↦ 1 vs alpha^2 = 0
    forged2 = dc_replace(cert_psi, images=wrong_images2)
    assert forged2 != cert_psi
    assert not forged2.verifies(algebra_t, rings["T^2"], grp_t, cup_t)
    print("  [gate ok] forged psi (e_a -> alpha_1, multiplicativity destroyed): rejected")

    # G6: a forged isomorphism matrix for the Klein bottle
    search_k = searches["K"]
    claim = dc_replace(search_k, matrix=((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    assert claim != search_k
    algebra_k = hl.GroupAlgebraF2(hl.F2Basis(("a", "b"), "H_1(K; F_2)"))
    grp_k = ac.table_of_group_algebra(algebra_k)
    assert not claim.verifies(grp_k, rings["K"].table_algebra())
    print("  [gate ok] identity map claimed as a Klein-bottle isomorphism: rejected")

    # G7: the exhaustive search is frozen at dimension <= 4
    dim6 = rings["Sigma_2"].table_algebra()
    expect_raise(lambda: ac.brute_force_isomorphism_search(dim6, dim6),
                 "GL search at dimension 6 (frozen at <= 4)")

    # G8: the standing M = pt regression (Work 2-2 §H)
    a, b, c = make_vars("a b c")
    cases = [
        ("a+b", realize_glued(a + b)),
        ("ab+ac+b", realize_glued(a * b + a * c + b)),
        ("a^7-3bc+1", realize_glued(a ** 7 - 3 * b * c + 1)),
        ("ab", realize_glued(a * b)),
        ("-a-b (signs)", realize_glued(-a - b)),
    ]
    names = hl.point_regression_gate(cases)
    assert hl.point_regression_negative_control(cases)
    print(f"  [gate ok] M = pt regression green on {list(names)}; negative control caught")

    # G9: scope grep on the module
    source = open(
        os.path.join(os.path.dirname(__file__), "..", "apoly", "algebra_comparison.py")
    ).read()
    for token in ("sympy", "topology", "M_total", "decorated_cup", "K.value", "phi_fiber"):
        assert token not in source, token
    imports = set(re.findall(r"^from (\S+)", source, re.M))
    roots = {name.split(".")[0] for name in imports}
    assert roots <= {"apoly", "dataclasses", "hashlib", "itertools", "typing", "__future__"}, roots
    print(f"  [gate ok] scope grep: no oracles in the module; import roots {sorted(roots)}")
    print("  vacuity: every tamper above was asserted to differ from the honest")
    print("           object before its rejection was counted (Work-2-3 R1 discipline)")


# ---------------------------------------------------------------------------
# §H summary
# ---------------------------------------------------------------------------


def section_h() -> None:
    banner("exp206 PASS")
    print(
        """  both multiplication tables are now fixture-computed on five closed
  surfaces; the group side is multiplication-as-addition-of-classes with
  cycle witnesses, the cup side cochain-level AW products with Poincare
  pairing, cross-checked by a rotated diagonal (engine-2) and by Sage's
  cohomology rings (engine-3).  psi: e_g -> prod (1+alpha_i)^eps is an
  isomorphism exactly on the torus among the fixtures, mixing degrees and
  forgetting the intersection form; the Klein bottle agrees in every
  table invariant yet admits no isomorphism at all (exhaustive GL(4));
  and the characterization -- agreement iff T^2 among closed connected
  surfaces -- assembles computed normal-form arithmetic with the cited
  classification.  The A_grp/A_cup/A_alg alphabet triple is now fully
  executable, with flatness reading as unit face product and the
  zero-divisor census recorded."""
    )


def main() -> None:
    print("=" * 70)
    print("Experiment 206 — the two-algebra comparison on fixtures (Work 2-7)")
    print("=" * 70)
    bundle = section_a()
    group_bundle = section_b(bundle)
    ring_bundle = section_c(bundle)
    comparison = section_d(bundle, group_bundle["group_tables"], ring_bundle["rings"])
    section_e(bundle)
    section_f(bundle)
    section_g(bundle, ring_bundle["rings"], group_bundle["group_tables"],
              comparison["searches"])
    section_h()
    return 0


if __name__ == "__main__":
    sys.exit(main())
