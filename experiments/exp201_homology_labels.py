"""Experiment 201 — the label contract and the founding torus square (Work 2-2).

Deterministic, fail-fast execution of the Work-2-2 cut of charter
``work2-1.md`` §9:

  §A  the frozen label contract: alphabets, equality conventions, inert
      mesh, explicit basis-change transport, Cayley commutativity;
  §B  the certified grid-torus fixture: screens, exact F_2 homology with
      named cycle basis and lift witnesses, Sage cross-checks;
  §C  the torus square in all four readings;
  §D  flatness and exactness on the square and on the carrier (path P2),
      with the non-flat forgery gate G1;
  §E  intersection: lattice determinant, mod-2 table, geometric parity,
      cup agreement (path P5), orientation controls;
  §F  both multiplication tables side by side and the G4 table forgery;
  §G  the first algebra-comparison instance: e_a -> 1 + alpha on T^2 and
      the RP^2 separation (path P7), with the RP^2 fixture certificates;
  §H  the M = pt regression surface against exp05 behaviour (charter §3).

Every check raises on failure; there is no soft path.  Sage is used only
for independent cross-checks of the certified computations (the pinned
backend of works 60/61 discipline), never inside the certificates.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from itertools import product

from apoly import homology_labels as hl
from apoly import make_vars, realize_glued


N = 3  # grid torus side; >= 3 keeps the grid simplicial


def banner(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except hl.HomologyLabelError as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:64]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


def sage_torus_crosscheck(fixture: hl.SimplicialSurfaceFixture) -> None:
    from sage.all import SimplicialComplex, GF, ZZ

    facets = [tuple(v + 1 for v in t) for t in fixture.triangles]
    S = SimplicialComplex(maximal_faces=facets)
    h2 = S.homology(dim=2, base_ring=GF(2)).dimension() if S.homology(dim=2, base_ring=GF(2)) else 0
    h1f2 = S.homology(dim=1, base_ring=GF(2))
    h1z = S.homology(dim=1, base_ring=ZZ)
    print(f"  Sage cross-check: H_1(.;F_2) = {h1f2}, H_1(.;Z) = {h1z}, H_2(.;F_2) dim = {h2}")
    assert str(h1f2) == "Vector space of dimension 2 over Finite Field of size 2"
    assert str(h1z) in ("Z^2", "Z x Z", "Free module of rank 2 over Integer Ring"), str(h1z)
    assert h2 == 1


def sage_rp2_crosscheck(fixture: hl.SimplicialSurfaceFixture) -> None:
    from sage.all import SimplicialComplex, GF, ZZ

    facets = [tuple(v + 1 for v in t) for t in fixture.triangles]
    S = SimplicialComplex(maximal_faces=facets)
    h1z = S.homology(dim=1, base_ring=ZZ)
    h1f2 = S.homology(dim=1, base_ring=GF(2))
    h2f2 = S.homology(dim=2, base_ring=GF(2))
    print(f"  Sage cross-check: H_1(.;Z) = {h1z}, H_1(.;F_2) = {h1f2}, H_2(.;F_2) = {h2f2}")
    assert "Z/2" in str(h1z) or "C2" in str(h1z), str(h1z)
    assert str(h1f2) == "Vector space of dimension 1 over Finite Field of size 2"
    assert str(h2f2) == "Vector space of dimension 1 over Finite Field of size 2"


def section_a() -> dict:
    banner("§A  The frozen label contract (charter §2)")
    contract = hl.label_contract()
    assert contract.verifies()
    print(f"  contract version : {contract.version}")
    print(f"  contract digest  : {contract.digest}")
    print(f"  alphabets        : {[k.name for k in hl.AlphabetKind]}")
    print(f"  coefficients     : {contract.coefficient_default} (default; Z-coeff A_cup deferred, repair D2)")
    print(f"  mesh policy      : {contract.mesh_policy}")

    basis = hl.F2Basis(("a", "b"), "H_1(T^2; F_2)")
    other = hl.F2Basis(("a", "a+b"), "H_1(T^2; F_2)")
    a_grp = hl.LabelAlphabet(hl.AlphabetKind.A_GRP, "H_1(T^2; F_2) potentials", basis=basis)
    ring = hl.torus_cohomology_f2()
    a_cup = hl.LabelAlphabet(hl.AlphabetKind.A_CUP, ring.name, ring=ring)
    galgebra, _ = hl.torus_group_algebra_f2()
    a_alg = hl.LabelAlphabet(hl.AlphabetKind.A_ALG, "R[H_1(T^2;F_2)]", group_algebra=galgebra)
    for alphabet in (a_grp, a_cup, a_alg):
        assert a_grp.accepts(basis.zero()) or alphabet is not a_grp
    assert a_grp.accepts(basis.zero()) and not a_grp.accepts(ring.unit())
    assert a_cup.accepts(ring.unit()) and not a_cup.accepts(basis.zero())
    assert a_alg.accepts(galgebra.unit()) and not a_alg.accepts(basis.zero())
    print("  alphabet typing  : A_grp/A_cup/A_alg accept exactly their own element types")

    # G3: the Work-73 trap, executable.
    same_bits = other.from_names(("a",))
    assert basis.from_names(("a",)) != same_bits
    expect_raise(lambda: basis.from_names(("a",)) + same_bits,
                 "G3 cross-basis addition")
    change = hl.F2BasisChange(
        basis, other,
        (other.from_names(("a",)), other.from_names(("a", "a+b"))),
    )
    inverse = hl.F2BasisChange(
        other, basis,
        (basis.from_names(("a",)), basis.from_names(("a", "b"))),
    )
    probes = [basis.element(bits) for bits in product((0, 1), repeat=2)]
    other_probes = [other.element(bits) for bits in product((0, 1), repeat=2)]
    assert change.verify_round_trip(inverse, other_probes)
    assert inverse.verify_round_trip(change, probes)
    transported = {v: change.transport(v) for v in probes}
    assert transported[basis.from_names(("a", "b"))] == other.from_names(("a+b",))
    assert transported[basis.from_names(("b",))] == other.from_names(("a", "a+b"))
    print("  G3 transport     : basis change (a,b)->(a,a+b) certified, round trip ok")

    # G2: mesh label leak.
    def mesh_leak():
        hl.HLabelledComplex(
            a_grp,
            ((0, hl.VertexKind.SEMANTIC), (1, hl.VertexKind.MESH),
             (2, hl.VertexKind.SEMANTIC), (3, hl.VertexKind.SEMANTIC)),
            ((0, 1), (1, 3), (3, 2), (2, 0)),
            ((0, 1, 3, 2),),
            {0: basis.zero(), 1: basis.from_names(("a",)),
             2: basis.from_names(("b",)), 3: basis.from_names(("a", "b"))},
        )
    expect_raise(mesh_leak, "G2 mesh vertex carries a label")

    cayley2 = hl.cayley_commutativity("H_1(T^2; F_2)", ("a", "b"))
    cayley3 = hl.cayley_commutativity("H_1(T^3; F_2)", ("a", "b", "c"))
    assert cayley2.verifies() and len(cayley2.squares) == 4
    assert cayley3.verifies() and len(cayley3.squares) == 24
    print(f"  Cayley cubes     : r=2 ({len(cayley2.squares)} squares), "
          f"r=3 ({len(cayley3.squares)} squares) — all commutative")
    return {"basis": basis, "alphabet": a_grp, "ring": ring, "galgebra": galgebra}


def section_b(basis) -> dict:
    banner("§B  The certified grid-torus fixture")
    T = hl.torus_grid(N)
    print(f"  fixture          : {T.name}")
    print(f"  cells            : {len(T.vertices)} vertices, {len(T.edges)} edges, {len(T.triangles)} triangles")
    print(f"  screens          : closed={T.is_closed_surface()}, links-circles={T.all_links_circles()}, "
          f"orientable={T.orientable()}, chi={T.euler_characteristic()}")
    d1, d2 = T.boundary1(), T.boundary2()
    print(f"  boundary digests : d1={d1.digest[:16]}..., d2={d2.digest[:16]}... (Work-83 snapshots)")

    z_a = hl.row_loop(N, 0)
    z_b = hl.col_loop(N, 0)
    cert = hl.certify_homology_f2(T, [("a", z_a), ("b", z_b)])
    print(f"  F_2 homology     : betti={cert.betti}, rank d1={cert.rank_d1}, rank d2={cert.rank_d2}")
    print(f"  cycle basis      : z_a = row loop at j=0 ({len(z_a)} edges), "
          f"z_b = column loop at i=0 ({len(z_b)} edges)")
    assert cert.betti == (1, 2, 1)
    assert cert.verifies(T)

    witness = hl.certify_cycle_class(
        T, T.edges_of_vector(
            tuple(x ^ y for x, y in zip(
                T.edge_subset_vector(z_a), T.edge_subset_vector(z_b)))
        ), cert)
    print(f"  z_a + z_b        : class coordinates {witness.coordinates} (no-lift for the other"
          f" three sub-combinations; trivial lift chain |W| = {sum(witness.bounding_chain)})")
    assert witness.coordinates == (1, 1)

    sage_torus_crosscheck(T)
    print("  -> H_1(T^2; F_2) = (Z/2)^2 certified with explicit cycle basis; Sage agrees.")
    return {"T": T, "cert": cert, "z_a": z_a, "z_b": z_b}


def section_c(basis, bundle) -> None:
    banner("§C  The founding square in its four readings (§1.1)")
    square = hl.TorusSquare(basis)
    T, cert, z_a, z_b = bundle["T"], bundle["cert"], bundle["z_a"], bundle["z_b"]
    assert square.verify(T, cert, z_a, z_b)

    names = ("0", "a", "b", "a+b")
    table = square.addition_table()
    print("  reading 1 (vector space): addition table")
    for name, row in zip(names, table):
        printed = " | ".join(
            {  (0, 0): "0 ", (1, 0): "a ", (0, 1): "b ", (1, 1): "a+b"}[tuple(cell)]
            for cell in row
        )
        print(f"      {name:>3} | {printed}")

    cayley = square.cayley_certificate()
    print(f"  reading 2 (Cayley square): {len(cayley.squares)} commutativity squares verified; "
          "both paths 0 -> a+b agree")
    for tail, head, direction in square.directed_edges():
        assert (head + tail) == (square.a if direction == "h" else square.b)

    sheets = square.sheet_certificate()
    print(f"  reading 3 (cover sheets): {len(sheets.transitions)} transitions; regular "
          "(Z/2)^2-action, no fixed sheets [full cover = P3, not claimed]")

    reading4 = square.cycle_reading(T, cert, z_a, z_b)
    print("  reading 4 (geometric cycles): edge-subset sizes",
          {name: sum(vector) for name, vector in reading4})
    assert sum(reading4[3][1]) == 2 * N  # symmetric difference of two N-edge loops

    # the identity potential on the square: flat by telescoping, exact by identity
    alphabet = hl.LabelAlphabet(hl.AlphabetKind.A_GRP, "H_1(T^2; F_2) potentials", basis=basis)
    labels = {
        0: square.zero, 1: square.a, 2: square.b, 3: square.apb,
    }
    carrier = hl.HLabelledComplex(
        alphabet,
        tuple((i, hl.VertexKind.SEMANTIC) for i in range(4)),
        ((0, 1), (1, 3), (3, 2), (2, 0)),
        ((0, 1, 3, 2),),
        labels,
    )
    potential = hl.PotentialLabelling(carrier, "identity torus square")
    flat = potential.flatness_certificate()
    exact = potential.exactness_certificate()
    assert flat.verifies() and exact.verifies_with(potential)
    print(f"  identity potential: flatness digest {flat.digest[:16]}..., "
          f"exactness = {exact.kind.value.split()[0]} (replayed)")
    print("  -> the square exists as certified data in all four readings.")


def section_d(basis, bundle) -> None:
    banner("§D  Potentials and flatness on the carrier (path P2)")
    T = bundle["T"]
    A, O, B = (1, 0), (0, 0), (0, 1)

    def edge_type(e):
        u, v = e
        if u // N == v // N:
            return "row"
        if u % N == v % N:
            return "col"
        return "diag"

    def build(row_v, col_v, diag_v, name):
        values = {
            e: {"row": row_v, "col": col_v, "diag": diag_v}[edge_type(e)] for e in T.edges
        }
        return hl.EdgeLambdaLabelling(
            basis,
            tuple((v, hl.VertexKind.SEMANTIC) for v in T.vertices),
            T.edges,
            T.triangles,
            tuple(sorted((e, c) for e, c in values.items())),
            name,
        )

    cases = [
        ((A, O, A), "lambda(row)=a", "flat, non-exact"),
        ((A, B, (1, 1)), "lambda(row)=a, lambda(col)=b", "flat, non-exact"),
        ((O, O, O), "zero lambda", "flat, exact"),
    ]
    for (row_v, col_v, diag_v), description, expectation in cases:
        labelling = build(row_v, col_v, diag_v, description)
        flat = labelling.flatness_certificate()
        exactness = labelling.exactness_certificate()
        assert flat.verifies() and exactness.verifies_with(labelling)
        kind = exactness.kind.value.split()[0]
        detail = ""
        if exactness.kind is hl.ExactnessKind.NON_EXACT:
            detail = f", witness cycle pairs to {exactness.cycle_value}"
            assert labelling.lam((0, 1)) is not None
        print(f"  {description:<28} -> {kind}{detail}   [{expectation}]")
        assert (kind == "exact") == (expectation == "flat, exact")

    expect_raise(lambda: build(A, O, O, "non-flat").flatness_certificate(),
                 "G1 non-flat labelling offered as flat")

    # orientation-reversal control (G6): F_2 certificates are orientation-blind;
    # the integral form is alternating / antisymmetric.
    reversed_faces = tuple(tuple(reversed(face)) for face in T.triangles)
    labelling = build(A, O, A, "lambda(row)=a")
    reversed_labelling = hl.EdgeLambdaLabelling(
        basis,
        tuple((v, hl.VertexKind.SEMANTIC) for v in T.vertices),
        T.edges,
        reversed_faces,
        labelling.lambda_values,
        "lambda(row)=a, faces reversed",
    )
    assert reversed_labelling.flatness_certificate().verifies()
    assert reversed_labelling.exactness_certificate().kind is hl.ExactnessKind.NON_EXACT
    for p, q, r, s in [(1, 0, 0, 1), (2, 1, 1, 1), (3, 2, 2, 3)]:
        left = hl.lattice_intersection(p, q, r, s)
        right = hl.lattice_intersection(r, s, p, q)
        assert left == -right
        assert left % 2 == right % 2
    print("  G6 orientation   : face reversal leaves every F_2 certificate intact;")
    print("                    integral form is antisymmetric (a.b = -b.a over Z, = mod 2)")
    print("  -> flatness is a check on raw edge labellings; potentials are flat by")
    print("     telescoping; the carrier sees flat-non-exact lambda that the square")
    print("     alone can never see (the square has no H^1).")


def section_e(basis, bundle) -> None:
    banner("§E  Intersection algebra (path P5)")
    T, cert, z_a, z_b = bundle["T"], bundle["cert"], bundle["z_a"], bundle["z_b"]

    vectors = hl.primitive_vectors(3)
    unimodular = sum(
        1
        for (p, q) in vectors
        for (r, s) in vectors
        if abs(hl.lattice_intersection(p, q, r, s)) == 1
    )
    alternating = all(hl.lattice_intersection(p, q, p, q) == 0 for (p, q) in vectors)
    print(f"  primitive vectors in [-3,3]^2: {len(vectors)}")
    print(f"  unimodular ordered pairs      : {unimodular}")
    print(f"  self-intersection (p,q).(p,q): all zero (alternating) = {alternating}")

    table = hl.mod2_intersection_table()
    names = ("0", "a", "b", "a+b")
    print("  mod-2 table (lattice det mod 2):")
    print("        " + " | ".join(f"{n:>3}" for n in names))
    for name, row in zip(names, table):
        print(f"      {name:>3} | " + " | ".join(f"{v:>3}" for v in row))

    # geometric parity with shifted (transverse) representatives
    z_a0 = T.edge_subset_vector(hl.row_loop(N, 0))
    z_a1 = T.edge_subset_vector(hl.row_loop(N, 1))
    z_b0 = T.edge_subset_vector(hl.col_loop(N, 0))
    z_b1 = T.edge_subset_vector(hl.col_loop(N, 1))
    z_ab0 = tuple(x ^ y for x, y in zip(z_a0, z_b0))
    z_ab1 = tuple(x ^ y for x, y in zip(z_a1, z_b1))
    empty = tuple(0 for _ in T.edges)
    reps_left = {"0": empty, "a": z_a0, "b": z_b0, "a+b": z_ab0}
    reps_right = {"0": empty, "a": z_a1, "b": z_b1, "a+b": z_ab1}
    for x in names:
        for y in names:
            parity = hl.geometric_intersection_parity(T, reps_left[x], reps_right[y])
            assert parity == table[names.index(x)][names.index(y)], (x, y, parity)
    print("  geometric parity (shifted reps): agrees entrywise with the mod-2 table")

    cup = hl.torus_cup_table(
        T, N,
        T.edge_subset_vector(bundle["z_a"]),
        T.edge_subset_vector(bundle["z_b"]),
    )
    alpha, beta = cup.alpha, cup.beta
    assert hl.cochain_pairing(alpha, T.edge_subset_vector(bundle["z_a"])) == 1
    assert hl.cochain_pairing(alpha, T.edge_subset_vector(bundle["z_b"])) == 0
    assert hl.cochain_pairing(beta, T.edge_subset_vector(bundle["z_a"])) == 0
    assert hl.cochain_pairing(beta, T.edge_subset_vector(bundle["z_b"])) == 1
    cup_table = {
        ("a", "a"): cup.values[0], ("b", "b"): cup.values[1], ("a", "b"): cup.values[2],
    }
    assert cup_table == {("a", "a"): 0, ("b", "b"): 0, ("a", "b"): 1}
    for (x, y), value in cup_table.items():
        assert value == table[names.index(x)][names.index(y)]
    print(f"  cup table (AW, F_2): alpha^2={cup.values[0]}, beta^2={cup.values[1]}, "
          f"alpha.beta={cup.values[2]} on [T^2]")
    # review repair R7: odd n only; even n must fail closed (seam mispricing)
    try:
        hl.torus_cup_table(hl.torus_grid(4), 4,
                           hl.torus_grid(4).edge_subset_vector(hl.row_loop(4, 0)),
                           hl.torus_grid(4).edge_subset_vector(hl.col_loop(4, 0)))
        raise SystemExit("FAIL: even-n cup table did not fail closed")
    except hl.HomologyLabelError as exc:
        print(f"  [gate ok] even-n grid cup table rejected: {str(exc)[:58]}")
    print("  -> triple agreement at fixture level: lattice det mod 2 = geometric")
    print("     parity = cup evaluation (the fixture instance of charter eq. 2).")
    print("     Recorded as a computed fixture fact; the general dictionary line")
    print("     remains a target (nonclaim).")


def section_f(basis) -> None:
    banner("§F  Both multiplication tables side by side (path P7)")
    galgebra, gbasis = hl.torus_group_algebra_f2()
    ring = hl.torus_cohomology_f2()
    e = {
        name: galgebra.basis_element(gbasis.from_names(tuple(name) if name != "a+b" else ("a", "b")))
        for name in ("0", "a", "b", "a+b")
    }
    print("  group algebra F_2[(Z/2)^2] (multiplication = addition of classes):")
    print("        " + " | ".join(f"{n:>3}" for n in e))
    for x in e:
        row = []
        for y in e:
            product_ = galgebra.multiply(e[x], e[y])
            label = next(name for name, element in e.items() if element == product_)
            row.append(label)
        print(f"      {x:>3} | " + " | ".join(f"{v:>3}" for v in row))
    assert galgebra.multiply(e["a"], e["b"]) == e["a+b"]
    assert galgebra.multiply(e["a"], e["a"]) == e["0"]

    alpha, beta = ring.generator("alpha"), ring.generator("beta")
    print(f"  cohomology F_2[alpha,beta]/(alpha^2,beta^2) (multiplication = intersection):")
    print(f"      alpha.alpha = {ring.multiply(alpha, alpha)}")
    print(f"      beta.beta   = {ring.multiply(beta, beta)}")
    print(f"      alpha.beta  = {ring.multiply(alpha, beta)}  (generates H^2; PD -> [pt])")
    assert ring.multiply(alpha, alpha).is_zero
    assert ring.multiply(beta, beta).is_zero
    assert not ring.multiply(alpha, beta).is_zero

    group_zero = galgebra.square_zero_count()
    ring_zero = ring.square_zero_count()
    print(f"  square-zero counts: group algebra {group_zero}/16, cohomology {ring_zero}/16")
    assert group_zero == ring_zero == 8
    print("      finding: the counts AGREE — no ungraded count can separate them,")
    print("      exactly because the two algebras are ungraded-isomorphic (§G).")

    # G4: semantic forgery — the group-algebra table read as intersection.
    names4 = ("0", "a", "b", "a+b")
    geometric_table = hl.mod2_intersection_table()
    cup_declaration = {(x, y): geometric_table[i][j]
                       for i, x in enumerate(names4) for j, y in enumerate(names4)}
    hl.intersection_consistency_gate(cup_declaration, geometric_table)
    group_declaration = dict(cup_declaration)
    group_declaration[("a", "a")] = 1  # e_a . e_a = e_0 = unit, read as a.a
    expect_raise(lambda: hl.intersection_consistency_gate(group_declaration, geometric_table),
                 "G4 group-algebra table passed off as intersection")
    print("  G4 forgery       : the cohomology declaration passes the intersection")
    print("                    consistency gate; the group-algebra reading claims")
    print("                    a.a = e_0 != 0 against the certified geometric 0")
    print("                    and fails closed.")


def section_g() -> None:
    banner("§G  The first algebra-comparison instance (path P7)")
    iso = hl.torus_ungraded_isomorphism()
    print(f"  psi: e_a -> 1 + alpha, e_b -> 1 + beta")
    print(f"      linear bijection verified; multiplicativity verified on all "
          f"{iso.checked_pairs} pairs of elements")
    print(f"      status: computed isomorphism of ungraded F_2-algebras at these two")
    print(f"      presented finite algebras (grading and intersection form forgotten)")

    R = hl.rp2_minimal()
    print(f"  RP^2 fixture     : {R.name}")
    print(f"      cells {len(R.vertices)}/{len(R.edges)}/{len(R.triangles)}, closed="
          f"{R.is_closed_surface()}, orientable={R.orientable()}, chi={R.euler_characteristic()}")
    certR = hl.certify_homology_f2(R, [])
    print(f"      F_2 betti {certR.betti} (ranks d1={certR.rank_d1}, d2={certR.rank_d2})")
    assert certR.betti == (1, 1, 1)
    sage_rp2_crosscheck(R)

    generator = hl.rp2_first_cohomology_generator(R)
    print(f"      H^1 generator x (lex-first, canonical): x^2 evaluates to "
          f"{generator.class_value} on [RP^2]")
    print(f"      exhaustive: value constant on all {generator.representative_count} "
          f"representatives of the class")
    ring = hl.rp2_cohomology_f2()
    x = ring.generator("x")
    x2 = ring.multiply(x, x)
    x3 = ring.multiply(x2, x)
    assert not x2.is_zero and x3.is_zero
    print(f"      ring F_2[x]/(x^3): x^2 = {x2} != 0, x^3 = {x3} (no degree 3); "
          f"presentation matches the fixture computation")

    separation = hl.rp2_algebra_separation()
    print(f"  separation at RP^2: span-of-squares dimension "
          f"{separation.left_square_span} (H^*(RP^2)) vs "
          f"{separation.right_square_span} (F_2[Z/2])")
    print(f"      square-zero counts (secondary, non-separating): "
          f"{separation.left_square_zero_count}/8 vs "
          f"{separation.right_square_zero_count}/4")
    assert separation.separated and separation.verifies(
        hl.rp2_cohomology_f2(),
        hl.GroupAlgebraF2(hl.F2Basis(("u",), "Z/2")),
    )
    print("      -> no ungraded algebra isomorphism exists (isomorphism invariant");  # noqa: E501
    print("         separates); the T^2 agreement is not a general phenomenon.")
    print("      Note: the homeomorphism claim 'fixture = RP^2' rests on the classical")
    print("      classification of closed surfaces (non-orientable, chi=1, H_1(Z)=Z/2);")
    print("      all ring computations replay on the fixture itself.")


def section_h() -> None:
    banner("§H  The M = pt regression surface (charter §3)")
    a, b, c = make_vars("a b c")
    cases = [
        ("a+b", realize_glued(a + b)),
        ("ab+ac+b", realize_glued(a * b + a * c + b)),
        ("a^7-3bc+1", realize_glued(a ** 7 - 3 * b * c + 1)),
        ("ab", realize_glued(a * b)),
        ("-a-b (signs)", realize_glued(-a - b)),
    ]
    names = hl.point_regression_gate(cases)
    print(f"  phi_point == K.value() == decorated_cup_value on: {list(names)}")
    assert hl.point_regression_negative_control(cases)
    print("  G5 negative control: a sign-dropping evaluator is caught (gate non-vacuous)")
    print("  -> at M = pt the label-contract evaluation reproduces exp05 behaviour;")
    print("     this is the descent regression every future Phi_M must keep passing.")


def main() -> None:
    print("=" * 70)
    print("Experiment 201 — label contract and the founding torus square (Work 2-2)")
    print("=" * 70)
    context = section_a()
    bundle = section_b(context["basis"])
    section_c(context["basis"], bundle)
    section_d(context["basis"], bundle)
    section_e(context["basis"], bundle)
    section_f(context["basis"])
    section_g()
    section_h()
    print("\n" + "=" * 70)
    print("PASS — all Work-2-2 certificates constructed and replayed; all gates")
    print("failed closed on forgeries; Sage cross-checks agree.")
    print("=" * 70)


if __name__ == "__main__":
    main()
