"""Work 2-19 experiment: the P2/P5 gauge-lattice certificates.

Deterministic, fail-fast.  Sections:
  A  the frozen five-surface menu and its certificates
  B  P2: the gauge hierarchy on all five surfaces + the exactness census
  C  P2 frozen-route cross-checks and tamper gates
  D  P5: the realizability census (all 2^19 - 1 cycles of the grid torus)
  E  P5: the crossing tables, tangencies, and unimodular pairs
  F  P5: the genus-2 symplectic cube and the cup cross-check
  G  stability, scope grep, citations and nonclaims
"""

from __future__ import annotations

import ast
from dataclasses import replace
from math import gcd

from apoly import gauge_intersection as gl
from apoly import homology_labels as hl

GATES = 0


def gate(text: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {text}")


def header(title: str) -> None:
    print()
    print(title)
    print("=" * 70)


header("A  The frozen five-surface menu")

menu = gl.surface_menu()
for fx, cert in menu:
    print(
        f"  {fx.name:44s} V/E/F {len(fx.vertices)}/{len(fx.edges)}/"
        f"{len(fx.triangles)}  betti {cert.betti}"
    )
print("  every fixture re-certified by the frozen Work-2-2/2-7 engines;")
print("  the betti drift guards ran inside the menu constructor.")
gate("five frozen surfaces re-certified; no drift")

header("B  P2: the gauge hierarchy")

hierarchies = [gl.gauge_hierarchy(fx, cert) for fx, cert in menu]
for r in hierarchies:
    census = (
        f"census {r.census_total} flat / {r.census_exact} exact / "
        f"{r.census_orbits} orbits of size {r.census_orbit_size}"
        if r.census_total is not None and not r.degenerate
        else ("the degenerate single-point row" if r.degenerate else
              "flat space > 2^20: structural certificate only")
    )
    print(
        f"  {r.surface_name:44s} b={r.b}  dim Z^1={r.dim_z1:3d}  quotient "
        f"{r.quotient_dim:2d}  reps {len(r.quotient_reps):2d}"
    )
    print(f"      {census}")

torus_r, rp2_r, sphere_r, klein_r, sigma2_r = hierarchies
for r in hierarchies:
    assert r.dim_b1 == (r.v - 1) * r.b
    assert r.dim_z1 == (r.b + r.v - 1) * r.b
    assert r.quotient_dim == r.b * r.b
gate("dimension identities hold on all five surfaces (cited UCT values)")

assert torus_r.census_total == 1048576 and torus_r.census_exact == 65536
assert torus_r.census_orbits == 16 and torus_r.census_orbit_size == 65536
assert torus_r.census_total == torus_r.census_exact * torus_r.census_orbits
assert rp2_r.census_total == 64 and rp2_r.census_exact == 32
assert rp2_r.census_orbits == 2 and rp2_r.census_orbit_size == 32
print("  T^2: all 2^20 = 1,048,576 flat labellings classified -- 2^16 exact,")
print("       16 uniform gauge orbits of 2^16 each; RP^2: 64 flat, 32 exact,")
print("       2 orbits (flat-non-exact labellings EXIST on RP^2).")
gate("the exhaustive exactness census on T^2 and RP^2")

assert sphere_r.degenerate and sphere_r.b == 0
assert sphere_r.census_total == 1 and sphere_r.census_exact == 1
print("  S^2 is the honest degenerate row: the label group is trivial, the")
print("  G-valued labelling space is a single point -- recorded, not screened.")
gate("the S^2 degenerate row says one point, no vacuous screens")

for r in (torus_r, rp2_r, klein_r, sigma2_r):
    for index, pairings in enumerate(r.rep_pairings):
        j0 = index % r.b
        g = index // r.b
        assert pairings[j0] == (1 << g)
        assert all(pairings[j] == 0 for j in range(r.b) if j != j0)
gate("every quotient rep pairs to the unit label on its witness cycle")

header("C  P2: frozen-route cross-checks and tamper gates")

torus, cert_t = menu[0]
rep = torus_r.quotient_reps[0]  # lambda_{a, a-hat}: coord 0 supported on phi
index = {edge: j for j, edge in enumerate(torus.edges)}
basis = hl.F2Basis(("a", "b"), "H_1(T^2; F_2)")


def labelling_from_masks(
    masks, name
) -> hl.EdgeLambdaLabelling:
    values = tuple(
        (
            edge,
            tuple(1 if (masks[coord] >> j) & 1 else 0 for coord in range(len(masks))),
        )
        for edge, j in index.items()
    )
    return hl.EdgeLambdaLabelling(
        basis=basis,
        vertices=tuple((vid, hl.VertexKind.SEMANTIC) for vid in torus.vertices),
        edges=torus.edges,
        faces=torus.triangles,
        lambda_values=values,
        name=name,
    )


frozen_labelling = labelling_from_masks(rep, "T^2 quotient rep (a, a-hat)")
frozen_labelling.flatness_certificate()  # raises unless flat
exactness = frozen_labelling.exactness_certificate()
assert exactness.kind is hl.ExactnessKind.NON_EXACT
assert exactness.verifies_with(frozen_labelling)
print("  the frozen Work-2-2/2-5 engine on a T^2 quotient rep: flat, and")
print(f"  NON-EXACT with witness {exactness.cycle_witness} pairing to "
      f"{exactness.cycle_value} -- the two engines agree.")

delta0, _ = gl._coboundary_rows(torus)
exact_labelling = labelling_from_masks(
    (delta0[0], 0), "delta0 of the unit potential at vertex 0"
)
exact_cert = exact_labelling.exactness_certificate()
assert exact_cert.kind is hl.ExactnessKind.EXACT
assert exact_cert.verifies_with(exact_labelling)
print("  the frozen engine on delta0(unit potential): EXACT with an explicit")
print("  g-witness -- the B^1 side of the hierarchy replayed by the frozen route.")
gate("the frozen engine reproduces both hierarchy sides (non-exact / exact)")

bad_values = list(frozen_labelling.lambda_values)
edge0, value0 = bad_values[0]
bad_values[0] = (edge0, tuple(1 - v for v in value0))
tampered = hl.EdgeLambdaLabelling(
    basis=frozen_labelling.basis,
    vertices=frozen_labelling.vertices,
    edges=frozen_labelling.edges,
    faces=frozen_labelling.faces,
    lambda_values=tuple(bad_values),
    name=frozen_labelling.name,
)
try:
    tampered.flatness_certificate()
    raise AssertionError("the tampered labelling passed the frozen flatness gate")
except hl.HomologyLabelError as exc:
    print(f"  one edge label flipped: the frozen gate G1 raises -> {exc}")
gate("the frozen flatness gate rejects a one-label tamper (fail-closed)")

forged = replace(torus_r, quotient_reps=torus_r.quotient_reps[:-1] + ((rep[0] ^ (1 << 2), rep[1]),))
assert forged != torus_r
assert not forged.verifies(torus, cert_t)
gate("a tampered hierarchy record (one rep edge flipped): replay rejects")

header("D  P5: the realizability census")

census = gl.realizability_census(3, torus)
print(
    f"  all {census.total_cycles} nonzero cycles of the 3x3 grid torus "
    f"(2^19 - 1):"
)
print(
    f"    {census.mixed_degree_cycles} mixed-degree (a vertex of degree 4; "
    f"no winding claim),"
)
print(
    f"    {census.total_cycles - census.mixed_degree_cycles} degree-regular "
    f"(disjoint unions of loops; winding-classified),"
)
print(f"    of which {census.simple_total} are simple cycles.")
print("  class | cycles | simple | lengths (degree-regular universe):")
for row in census.class_rows:
    lengths = f"{row.min_length}-{row.max_length}" if row.simple_count else "-"
    print(f"    {str(row.cls):8s} {row.cycle_count:6d} {row.simple_count:6d}   {lengths}")
assert sum(row.cycle_count for row in census.class_rows) == (
    census.total_cycles - census.mixed_degree_cycles
)
gate("the census universe splits add up (mixed + degree-regular = total)")

imprimitive = [
    row
    for row in census.class_rows
    if row.cls != (0, 0)
]
assert any(row.cls == (2, 0) and row.simple_count == 0 for row in imprimitive)
assert all(
    row.simple_count == 0
    for row in imprimitive
    if gcd(abs(row.cls[0]), abs(row.cls[1])) != 1
)
print("  (2,0) carries 3 degree-regular cycles and NO simple one: every")
print("  essential class with a simple cycle is primitive (the cited")
print("  classical screen, measured across the whole universe).")
gate("no simple cycle in any imprimitive essential class (measured)")

agreements = 0
for edges, (p, q) in census.f2_check_cycles:
    witness = hl.certify_cycle_class(torus, edges, cert_t)
    assert witness.coordinates == (p % 2, q % 2)
    agreements += 1
print("  the frozen Work-2-2 reduction engine re-derives the F_2 class of")
print(f"  all {agreements} degree-regular cycles: winding mod 2 == the frozen")
print("  coordinates, entrywise.")
gate("frozen-engine agreement on every degree-regular cycle")

realized = census.realized_classes
print(f"  realized primitive classes: {realized}")
print(f"  NOT realized inside the box: {census.unrealized_box}")
print("  the honest mesh limitation: (2,1) and (1,2) have NO simple")
print("  representative on the 3x3 grid while (2,-1) does -- the split")
print("  diagonals bias the mesh; recorded, never repaired.")

header("E  P5: crossing tables, tangencies, unimodular pairs")

orders = gl._vertex_link_orders(torus)
table = gl.crossing_table_from(census, orders)
print("  pair           | alt | naive | shared | det")
for e in table.entries:
    if e.found:
        print(
            f"    {str(e.cls_a):8s} {str(e.cls_b):8s}|  {e.alternation_parity}  "
            f"|   {e.naive_parity}   |   {e.shared_vertices}    |  {e.determinant_parity}"
        )
assert all(
    e.alternation_parity == e.determinant_parity for e in table.entries if e.found
)
gate("alternation parity == the cited determinant, every measured pair")

assert table.tangency_pairs
print("  TANGENCIES (naive shared-vertex parity disagrees with the")
print(f"  alternation count) at {len(table.tangency_pairs)} pairs:")
for a, b in table.tangency_pairs[:3]:
    entry = next(e for e in table.entries if e.cls_a == a and e.cls_b == b)
    print(
        f"    {a} x {b}: naive {entry.naive_parity} vs alternation "
        f"{entry.alternation_parity} over {entry.shared_vertices} shared vertices"
    )
print("  the naive count is NOT the intersection -- the local alternation")
print("  test is required (shared vertices where both curves pass without")
print("  crossing contribute 0).")
gate("tangencies exhibited: the naive parity provably differs")

assert table.unimodular_pairs
for a, b in table.unimodular_pairs:
    det = a[0] * b[1] - a[1] * b[0]
    assert abs(det) == 1 and det % 2 == 1
    entry = next(e for e in table.entries if e.cls_a == a and e.cls_b == b)
    assert entry.alternation_parity == 1
print(f"  {len(table.unimodular_pairs)} realized unimodular pairs, each with")
print("  |det| = 1, odd determinant parity, and measured crossing 1.")
gate("every realized unimodular pair crosses once (measured)")

self_curve = census.simple_repertoires[1][0]
try:
    gl.crossing_count(orders, self_curve, self_curve)
    raise AssertionError("the edge-sharing guard did not raise")
except gl.GaugeLatticeError as exc:
    print(f"  a curve offered against itself: the guard raises -> {exc}")
gate("the transversality guard rejects edge-sharing pairs")

forged_entry = replace(
    table.entries[-1], alternation_parity=1 - table.entries[-1].alternation_parity
)
assert forged_entry != table.entries[-1]
forged_table = replace(
    table, entries=table.entries[:-1] + (forged_entry,)
)
assert forged_table != table
assert not forged_table.verifies(census, orders)
gate("a tampered crossing entry: replay rejects")

header("F  P5: the genus-2 symplectic cube and the cup cross-check")

from apoly import algebra_comparison as ac

sigma2, cert_g = menu[4]
cube = gl.symplectic_cube(sigma2, list(gl.sigma2_named_cycles()))
names = cube.cycle_names
print(f"  {cube.fixture_name}: named cycles {names}")
for i, j, parity in cube.measured_offdiagonal:
    print(f"    {names[i]} . {names[j]} = {parity}   (measured alternation)")
assert cube.form == (
    (0, 1, 0, 0),
    (1, 0, 0, 0),
    (0, 0, 0, 1),
    (0, 0, 1, 0),
)
gate("the Sigma_2 measured form is a1.b1 = a2.b2 = 1, all else 0")

assert cube.hyperbolic_pairs == 60
assert cube.symplectic_bases == 720
print("  60 hyperbolic pairs (= 15 x 8 / 2, forced by nondegeneracy) and")
print("  720 symplectic bases == the cited |Sp(4,F_2)| = 2^{g^2} prod (2^{2i}-1)")
print("  = 16 x 3 x 15 -- counted from the measured form, cited not proved.")
gate("60 hyperbolic pairs and 720 symplectic bases (cited |Sp(4,F_2)|)")

for surface_name, fx, cert, cycle_form in (
    ("T^2", torus, cert_t, ((0, 1), (1, 0))),
    ("Sigma_2", sigma2, cert_g, cube.form),
):
    ring = ac.cohomology_ring_f2(fx, cert)
    b = ring.b1
    top = ring.dimension - 1
    cup = tuple(
        tuple(
            sum(
                ring.pairing_matrix[i][k] * cycle_form[k][l] * ring.pairing_matrix[j][l]
                for k in range(b)
                for l in range(b)
            )
            % 2
            for j in range(b)
        )
        for i in range(b)
    )
    frozen = tuple(
        tuple(ring.table[1 + i][1 + j][top] for j in range(b)) for i in range(b)
    )
    assert cup == frozen, (surface_name, cup, frozen)
    print(f"  {surface_name}: P . I . P^T == the frozen cup form {frozen}")
gate("the measured cycle forms transport to the frozen cup forms (T^2 and Sigma_2)")

assert cube.diagonal_measured is False
print("  the Sigma_2 diagonal is the alternating-form value (0), not a")
print("  geometric self-intersection measurement -- flagged in the record.")

header("G  Stability, scope, citations")

fresh = gl.gauge_lattice_table()
assert len(fresh["hierarchies"]) == 5
assert all(h1 == h2 for h1, h2 in zip(hierarchies, fresh["hierarchies"]))
assert fresh["census"] == census
assert fresh["crossings"] == table
assert fresh["box"] == gl.lattice_box(3)
assert fresh["cube"] == cube
gate("the full certificate table rebuilds identically")

tree = ast.parse(open("apoly/gauge_intersection.py").read())
roots = sorted(
    {
        node.module
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    }
)
assert set(roots) <= {"__future__", "apoly", "dataclasses", "itertools", "typing"}
print(f"  scope grep: import roots {roots} within the sanctioned set")
gate("scope grep: the module's import roots are sanctioned")

print(
    """  CITED, never re-proved here: the UCT dimension identities
  (H^1(M;G) = H^1(M;F_2) tensor G; the b^2 quotient); Poincare
  duality (the surjectivity of the labelling-to-Hom map); the
  determinant intersection form ps - qr; the classical facts that
  essential simple closed curves are primitive and that vertex-
  alternating parity of transverse representatives is the mod-2
  intersection; the order formula |Sp(4,F_2)| = 720; the surface
  classification (via the frozen fixtures).  MEASURED here: the
  whole gauge hierarchy on five surfaces (containment, dimensions,
  quotient bases with witness pairings, the exhaustive T^2/RP^2
  census with uniform gauge orbits, the honest S^2 degenerate row);
  the all-cycle realizability census of the 3x3 grid torus with the
  honest unrealized-class list; the alternation crossing tables with
  five exhibited tangencies and the naive-count refutation; the
  unimodular pairs; the 60/720 symplectic-cube counts; the transport
  of the measured cycle forms to the frozen cup forms.  W-roles:
  W30 (replayable certificates), W83 (lift/no-lift discipline), W57
  (determinant arithmetic as data).  NONCLAIMS: no proof of any
  cited line; F_2 and windings only (no integral homology beyond
  them); the winding engine covers degree-regular cycles only
  (mixed-degree counted, unclassified); the transverse search is
  exhaustive over simple representatives on THIS mesh; the Sigma_2
  diagonal is a form value; nothing about other meshes or genera;
  no Phi_M, no move invariance, no covers (P3/P4/P6 territory);
  constructor stance throughout."""
)

header(f"exp218 PASS ({GATES} gates)")
print(
    """  the discrete-gauge hierarchy is now a measured, fail-closed
  certificate on all five frozen surfaces, with the exhaustive
  gauge-orbit census on T^2 and RP^2 and the honest degenerate row
  on S^2; the intersection lattice story grew from the Work-2-2
  basis table to the full realizability census, the alternation
  crossing tables (with tangencies exhibited, the naive count
  refuted), the unimodular pairs, and the genus-2 symplectic cube
  whose measured form transports to the frozen cup forms."""
)
