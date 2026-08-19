"""exp210 -- Work 2-11: the three-layer separation table (charter P11,
first step: for each adjacent pair of levels, one certified pair of
complexes agreeing at the weaker level and separated at the stronger).

Sections:
  A  fixtures and screens
  B  row phi-vs-hom (the fan disk and its free-diagonal variant)
  C  row hom-vs-ring (the grid torus and the Klein bottle)
  D  row ring-vs-embedded (the Hopf pair and the split pair)
  E  the bonus row ring-vs-iso (Sigma vs grid) and the chain audit
  F  adversarial controls (fail-closed) and vacuity discipline
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import algebra_comparison as ac
from apoly import dual_complex as dc
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly import layer_separation as ls
from apoly import phi_m
from apoly.layer_separation import LayerSeparationError

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


# ---------------------------------------------------------------------------
# A  fixtures and screens
# ---------------------------------------------------------------------------
header("A  Fixtures and screens")

fan = ls.fan_disk()
fand = ls.fan_disk_with_diagonal()
for complex_ in (fan, fand):
    print(
        f"  {complex_.name:22s}: {len(complex_.vertices)}v/{len(complex_.edges)}e/"
        f"{len(complex_.triangles)}t, betti {complex_.betti_f2()}, chi "
        f"{complex_.chi()}, components {len(complex_.components())} (screens: "
        "hereditary, sorted, distinct -- constructor)"
    )
assert fan.triangles == fand.triangles
assert set(fan.edges) < set(fand.edges) and (0, 2) in set(fand.edges) - set(fan.edges)
print("  the two differ by exactly the free boundary diagonal (0, 2): the "
      "2-face list is identical")

torus = hl.torus_grid(3)
klein = ac.klein_bottle(3)
for fixture in (torus, klein):
    print(
        f"  {fixture.name:24s}: {len(fixture.vertices)}v/{len(fixture.edges)}e/"
        f"{len(fixture.triangles)}t, closed {fixture.is_closed_surface()}, "
        f"links circles {fixture.all_links_circles()}, orientable "
        f"{fixture.orientable()}, chi {fixture.euler_characteristic()}"
    )

mesh = dc.product_sphere_boundary()
assert mesh.is_closed_three_manifold()
hopf_graph = ls._graph_of((ls._HOPF_A, ls._HOPF_B), "hopf-pair-graph")
split_graph = ls._graph_of((ls._SPLIT_A, ls._SPLIT_B), "split-pair-graph")
for graph in (hopf_graph, split_graph):
    print(
        f"  {graph.name:22s}: {len(graph.vertices)}v/{len(graph.edges)}e, "
        f"betti {graph.betti_f2()}, components {len(graph.components())}"
    )
print("  ambient mesh (Work-2-8 fixture, read-only):",
      len(mesh.vertices), len(mesh.edges), len(mesh.triangles),
      len(mesh.tetrahedra), "tets, closed:", mesh.is_closed_three_manifold())

splitting = hd.heegaard_splitting()
sigma = splitting.sigma
print(f"  {sigma.name:24s}: {len(sigma.vertices)}v/{len(sigma.edges)}e/"
      f"{len(sigma.triangles)}t, closed {sigma.is_closed_surface()}, "
      f"orientable {sigma.orientable()}, chi {sigma.euler_characteristic()}")

# ---------------------------------------------------------------------------
# B  row phi-vs-hom
# ---------------------------------------------------------------------------
header("B  Row phi-vs-hom: the fan disk and its free-diagonal variant")

row1 = ls.row_phi_vs_hom()
assert row1.verifies()
generic_fan = ls.layer_a_phi(fan, "generic")
unit_fan = ls.layer_a_phi(fan, "unit")
print("  Layer A (frozen Work-2-3 cup-face engine, ZX descent):")
print(f"    generic (vertex variables): Phi = {generic_fan.display}")
print(f"    unit (constant 1):          Phi = {unit_fan.display}")
for complex_ in (fan, fand):
    g = ls.layer_a_phi(complex_, "generic")
    u = ls.layer_a_phi(complex_, "unit")
    print(
        f"    {complex_.name:22s}: generic payload equal to fan's: "
        f"{g.payload == generic_fan.payload}, unit {u.payload}, faces "
        f"{g.face_count}, carrier edges {g.carrier_edge_count}"
    )
print("  the mechanism, measured: the arithmetic carrier re-derives its edge")
print("  set from the face list (8 edges for BOTH complexes) -- the free")
print("  diagonal is invisible to Layer A by construction, under BOTH descents.")
print("  Layer B (fresh exact F_2 elimination):")
print(f"    {fan.name:22s}: betti {fan.betti_f2()}, chi {fan.chi()}")
print(f"    {fand.name:22s}: betti {fand.betti_f2()}, chi {fand.chi()}")
print("  CERTIFIED: equal Layer-A values, different graded homology -- the")
print("  inclusion ~_hom subset ~_Phi is strict.  Even the strongest unlabelled")
print("  Layer-A reading (the full 2-face monomial list) cannot see the free")
print("  1-skeleton; H_1 can.")

# ---------------------------------------------------------------------------
# C  row hom-vs-ring
# ---------------------------------------------------------------------------
header("C  Row hom-vs-ring: the grid torus and the Klein bottle")

row2 = ls.row_hom_vs_ring()
assert row2.verifies()
cert_t = hl.certify_homology_f2(torus, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))])
cert_k = hl.certify_homology_f2(
    klein, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))]
)
print(f"  Layer B graded: betti T^2 {tuple(cert_t.betti)}, K {tuple(cert_k.betti)}"
      " -- AGREED over F_2")
ring_t = ac.cohomology_ring_f2(torus, cert_t)
ring_k = ac.cohomology_ring_f2(klein, cert_k)
cup_t = [[ring_t.table[1 + i][1 + j][ring_t.dimension - 1] for j in range(2)] for i in range(2)]
cup_k = [[ring_k.table[1 + i][1 + j][ring_k.dimension - 1] for j in range(2)] for i in range(2)]
print("  Layer B ring: canonical cup forms (H^1 basis, top-class coordinate):")
print(f"    T^2: {cup_t}   K: {cup_k}")
print(f"  square-zero counts: T^2 {ls._square_zero_count(ring_t.table_algebra())}/16,"
      f" K {ls._square_zero_count(ring_k.table_algebra())}/16")
print(f"  the frozen exhaustive GL(4, F_2) search: "
      f"{row2.matrices_checked} invertible maps, isomorphism found: "
      f"{row2.search_found} -- the ABSENCE replays (Work-2-7 engine)")
print("  CERTIFIED: equal betti, non-isomorphic cohomology rings -- the")
print("  inclusion ~_ring subset ~_hom is strict.")
print("  (over Z the pair is already Layer-B separated: H_1 = Z^2 vs")
print("   Z + Z/2, Work 2-7's Sage cross-check, cited -- the F_2 instance")
print("   is the harder measurement.)")

# ---------------------------------------------------------------------------
# D  row ring-vs-embedded
# ---------------------------------------------------------------------------
header("D  Row ring-vs-embedded: the Hopf pair and the split pair")

row3 = ls.row_ring_vs_embedded()
assert row3.verifies()
table_h = ls.graph_ring_table(hopf_graph)
table_s = ls.graph_ring_table(split_graph)
print("  Layer B ring, canonical tables (basis [1_a, 1_b, alpha, beta]):")
print("    hopf:")
for row in table_h.table:
    print("      ", row)
print(f"    split table identical: {table_h.table == table_s.table}; units "
      f"{table_h.unit}/{table_s.unit}; the frozen search finds the "
      f"isomorphism: {row3.search_found} ({row3.matrices_checked} maps)")
assert ls.replay_ring_axioms(table_h) and ls.replay_ring_axioms(table_s)
print("    ring axioms (unit, commutativity, associativity on basis triples)")
print("    replayed on both -- pass")
profile_h = ls.embedded_profile(mesh, (ls._HOPF_A, ls._HOPF_B))
profile_s = ls.embedded_profile(mesh, (ls._SPLIT_A, ls._SPLIT_B))
print(f"  Layer C, extrinsic: lk(hopf) = {profile_h[0][0]}, lk(split) = "
      f"{profile_s[0][0]} (frozen engine)")
print(f"    complement betti hopf {profile_h[1]}, split {profile_s[1]} -- the")
print("    Alexander tables AGREE (both reduced (0, 2, 1)): even the")
print("    complement's graded homology does not separate the pair")
print(f"    complement cup anchors hopf {profile_h[2]}, split {profile_s[2]}")
print("  CERTIFIED: identical intrinsic rings, different extrinsic data -- the")
print("  inclusion ~_embedded subset ~_ring is strict.  W45's shape (equal")
print("  intrinsic profile, different linking) inside one frozen fixture; the")
print("  finer extrinsic datum that separates is the complement's cup algebra")

# ---------------------------------------------------------------------------
# E  the bonus row and the chain audit
# ---------------------------------------------------------------------------
header("E  The bonus row (outside the chain) and the chain audit")

bonus = ls.bonus_ring_vs_iso()
assert bonus.verifies()
checked_s, form_s = ls.canonical_edge_form(sigma)
checked_g, form_g = ls.canonical_edge_form(torus)
print("  Sigma vs grid: betti agreed (1, 2, 1); the frozen ring search found")
print(f"  an isomorphism ({bonus.matrices_checked} maps); canonical edge forms")
print(f"  (lexicographic minimum over all 9! = {checked_s} relabellings each):")
print(f"    Sigma first edges: {form_s[:4]}")
print(f"    grid  first edges: {form_g[:4]}")
print(f"    forms equal: {form_s == form_g} (so: no combinatorial isomorphism)")
print("  the charter chain has NO combinatorial-isomorphism level; this row")
print("  is recorded outside it: ring agreement is strictly coarser than")
print("  combinatorial type (the Work-2-9 R4 finding, now as a canonical-form")
print("  certificate)")

print("  the registered chain:", ls.CHAIN_STATEMENT)
print("  (as sets of pairs: stronger equivalence identifies fewer pairs --")
print("   the charter's own D1 direction repair; the FORWARD inclusions are")
print("   structural citations, never re-proved here; what is certified")
print("   above is the STRICTNESS of each inclusion, by measured pairs)")
table = ls.level_table()
assert table.verifies()
print(f"  level_table(): {len(table.rows)} rows, all replay -- PASS")

# ---------------------------------------------------------------------------
# F  adversarial controls (fail-closed) and vacuity discipline
# ---------------------------------------------------------------------------
header("F  Adversarial controls (fail-closed) and vacuity discipline")


def expect_reject(label, fn):
    try:
        fn()
    except (LayerSeparationError, phi_m.PhiMError, hl.HomologyLabelError) as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {exc}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


# G1: a forged weaker payload on row 1
forged1 = replace(
    row1,
    weaker_payloads=(row1.weaker_payloads[0], ("phi", ("Integer(5)",), ("Integer(4)",), 4, 8)),
)
assert forged1 != row1
assert not forged1.verifies()
print("  [gate ok] a forged Layer-A payload on the fan row: replay rejects")

# G2: a forged stronger payload on row 2 (the square-zero counts swapped)
payload = row2.stronger_payloads
forged2 = replace(row2, stronger_payloads=(payload[0], payload[1][:2] + (3,)))
assert forged2 != row2
assert not forged2.verifies()
print("  [gate ok] a forged square-zero count on the torus/Klein row: replay"
      " rejects")

# G3: the row-semantics refusals
def g3a():
    ls._require_agreement_and_separation(
        "x", "phi", "hom", "L", "R", ((1,), (2,)), ((0,), (0,))
    )


def g3b():
    ls._require_agreement_and_separation(
        "x", "phi", "hom", "L", "R", ((1,), (1,)), ((0,), (0,))
    )


expect_reject("a pair with unequal weaker values", g3a)
expect_reject("a pair with equal stronger values (no separation)", g3b)

# G4: SmallComplex screens
def g4a():
    ls.SmallComplex("bad", (0, 1, 2), ((0, 1),), ((0, 1, 2),))


expect_reject("a triangle whose vertex pair is not an edge", g4a)


def g4b():
    ls.SmallComplex("bad", (0, 1, 2), ((1, 0),), ())


expect_reject("an unsorted edge", g4b)


def g4c():
    ls.SmallComplex("bad", (0, 0, 1), (), ())


expect_reject("duplicate vertices", g4c)

# G5: the graph ring on a complex with triangles
def g5():
    ls.graph_ring_table(ls.SmallComplex("t", (0, 1, 2), ((0, 1), (1, 2), (0, 2)), ((0, 1, 2),)))


expect_reject("the graph ring of a 2-complex", g5)

# G6: the ring-axiom replay catches a tampered table
tampered_table = [list(row) for row in table_h.table]
tampered_table[0][2] = (0, 0, 0, 1)
tampered = ac.TableAlgebra(
    name="tampered", dimension=table_h.dimension, unit=table_h.unit,
    table=tuple(tuple(row) for row in tampered_table),
)
assert tampered.table != table_h.table
assert not ls.replay_ring_axioms(tampered)
print("  [gate ok] a tampered graph-ring entry (1_a . alpha): the ring-axiom"
      " replay rejects")

# G7: a malformed Layer-A label payload (the frozen engine's shape gate:
# Z[X] payloads must be 1-tuples of exact sympy strings)
def g7():
    algebra = phi_m.ZXAlgebra()
    phi_m.CupCarrier(
        algebra=algebra,
        name="bogus",
        vertices=(0, 1, 2),
        faces=((0, 1, 2),),
        labels=((0, ("Integer(1)", "extra")), (1, ("Integer(1)",)), (2, ("Integer(1)",))),
    )


expect_reject("a malformed ZX label payload", g7)

# G8: a forged bonus certificate
forged8 = replace(bonus, permutations_checked=362880)
assert forged8 != bonus
assert not forged8.verifies()
print("  [gate ok] a truncated permutation count on the bonus row: replay"
      " rejects")
forged8b = replace(
    bonus, stronger_payloads=(bonus.stronger_payloads[1], bonus.stronger_payloads[1])
)
assert forged8b != bonus
assert not forged8b.verifies()
print("  [gate ok] the bonus row with the Sigma form overwritten by the grid's"
      " (fake iso): replay rejects")

# G9: the canonical-form search on a relabelled vertex set
def g9():
    from apoly.homology_labels import SimplicialSurfaceFixture

    edges = tuple(
        sorted({tuple(sorted(e)) for t in sigma.triangles for e in zip(t, t[1:] + t[:1])})
    )
    vertices = tuple(v + 10 for v in sigma.vertices)
    shifted = SimplicialSurfaceFixture(
        name="shifted", vertices=vertices,
        edges=tuple((a + 10, b + 10) for a, b in edges),
        triangles=tuple(tuple(sorted((a + 10, b + 10, c + 10))) for a, b, c in sigma.triangles),
    )
    ls.canonical_edge_form(shifted)


expect_reject("the canonical-form search on vertices 10..18", g9)

# G10: scope grep on the module
with open("apoly/layer_separation.py") as handle:
    tree = ast.parse(handle.read())
roots = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        roots.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        roots.add(node.module.split(".")[0])
allowed = {"__future__", "apoly", "dataclasses", "itertools", "typing"}
assert roots <= allowed, roots
print("  [gate ok] scope grep: import roots", sorted(roots), "within",
      sorted(allowed))

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

# ---------------------------------------------------------------------------
# G  citations and nonclaims
# ---------------------------------------------------------------------------
header("G  Citations and nonclaims")

print("""  CITED, never re-proved here: the FORWARD inclusions of the chain
  (isomorphic graded rings have equal graded dimensions; ambient-equal
  complexes have equal intrinsic invariants); the classification of
  closed surfaces (names T^2/N_2 and their closed-surface screens);
  Work 2-7's Sage cross-check H_1(K; Z) = Z + Z/2 (the integral
  separation remark); Alexander-Whitney cup splits at cochain level
  (the graph-ring products and the frozen ring engines); the
  canonical-form principle (relabellings compose, so the
  lexicographic minimum is an isomorphism invariant).
  W-roles: W45 (row 3: extrinsic linking refines the equal intrinsic
  ring -- now measured inside one frozen fixture); W75 (profile
  discipline: rows 1-3 are measured pairs, not classifications); W58
  (the Phi column is the arithmetic layer, evaluated through the
  frozen descent -- no recovery claims); W8/W46 (the Layer-A
  evaluator is presentation-level arithmetic; no move-invariance).
  NONCLAIMS: F_2 only (the Z remark is a citation); no claim that any
  strictness row generalizes beyond the measured pair (one certified
  pair per adjacent level is the charter's first step, exactly what is
  delivered); the fan complexes are not closed surfaces and no surface
  claim is made for them; no link classification; no Phi_M move
  invariance (Work 2-3 measured the opposite); the bonus row lives
  outside the registered chain by construction; no integral, framed,
  or Phi_M-preserving statements; constructor stance throughout.""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp210 PASS")
print("=" * 70)
print("""  the P11 first step is executable: the four-level chain
  ~_embedded subset ~_ring subset ~_hom subset ~_Phi with one
  certified strictness pair per adjacent level -- (fan disk, fan disk
  + free diagonal) at phi-vs-hom; (grid torus, Klein bottle) at
  hom-vs-ring (20160-map absence); (Hopf pair, split pair) at
  ring-vs-embedded (identical rings and Alexander tables, lk 1 vs 0,
  complement cup anchors differing) -- plus the out-of-chain bonus
  (Sigma vs grid: ring-isomorphic, different canonical edge forms over
  all 9! relabellings).  Every row replays from raw payloads; every
  constructor is fail-closed.""")
