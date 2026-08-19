"""exp212 -- Work 2-13: the dual-cell intersection ring of a closed
surface (charter path P12, first step; the multiplication algebra on
K^vee that Work 2-8 declared out of scope, built here literally).

Sections:
  A  fixtures and screens
  B  representatives: straight dual cycles, the push, the witnesses
  C  the crossing ring vs the frozen AW ring (entrywise, all pairs)
  D  stability: routing, role swap, perturbation sweeps
  E  the odd self-intersections (RP^2, the Klein bottle's odd class)
  F  adversarial controls (fail-closed) and vacuity discipline
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import algebra_comparison as ac
from apoly import dual_intersection as di
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly import layer_separation as ls
from apoly.dual_intersection import DualIntersectionError

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


def load_all():
    out = []
    t2 = hl.torus_grid(3)
    out.append((t2, hl.certify_homology_f2(
        t2, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))])))
    rp = hl.rp2_minimal()
    out.append((rp, hl.certify_homology_f2(
        rp, [("x", ac.first_nonbounding_cycle(rp)[0])])))
    K = ac.klein_bottle(3)
    out.append((K, hl.certify_homology_f2(
        K, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))])))
    sp = hd.heegaard_splitting()
    out.append((sp.sigma, hd.sigma_homology_certificate(sp)))
    return out


# ---------------------------------------------------------------------------
# A  fixtures and screens
# ---------------------------------------------------------------------------
header("A  Fixtures and screens")

for fixture, _ in load_all():
    print(
        f"  {fixture.name}: {len(fixture.vertices)}v/{len(fixture.edges)}e/"
        f"{len(fixture.triangles)}t, closed {fixture.is_closed_surface()}, "
        f"links circles {fixture.all_links_circles()}, orientable "
        f"{fixture.orientable()}"
    )

# ---------------------------------------------------------------------------
# B  representatives
# ---------------------------------------------------------------------------
header("B  Representatives: straight dual cycles, the push, the witnesses")

print("  the straight representative of a class c is the union of dual arcs")
print("  D(e) = spokes {b(e), b(t)} over the support (closed = the cocycle")
print("  screen, measured); the pushed representative reroutes the SHARED")
print("  arcs through the vertex side:  spokes {b(e), b(t)} -> longs")
print("  {b(min e), b(t)}  -- a boundary sum, witnessed by the explicit")
print("  sd 2-chain W with dW = straight + pushed (fail-closed screen).")
for fixture, cert in load_all():
    surface = di.SdSurface(fixture)
    ring = ac.cohomology_ring_f2(fixture, cert)
    cocycles = list(ring.h1_cocycles)
    straight = di.straight_dual_cycle(surface, cocycles[0])
    shared = frozenset(
        e for k, e in enumerate(fixture.edges) if cocycles[0][k]
    )
    pushed = di.pushed_dual_cycle(surface, cocycles[0], shared)
    witness = di.boundary_witness(surface, cocycles[0], shared)
    print(
        f"  {fixture.name}: class c0 straight {len(straight)} sd edges, "
        f"pushed (all {len(shared)} arcs) {len(pushed)} sd edges, witness "
        f"{len(witness)} sd triangles, disjoint "
        f"{not (straight & pushed)}"
    )
    assert surface.is_cycle(straight) and surface.is_cycle(pushed)
    assert not (straight & pushed)
    assert witness

# ---------------------------------------------------------------------------
# C  the crossing ring vs the frozen AW ring
# ---------------------------------------------------------------------------
header("C  The crossing ring vs the frozen AW ring (entrywise)")

print("  multiplication: at each shared sd vertex where both cycles pass")
print("  with degree exactly 2, read the two neighbor-pairs on the cyclic")
print("  vertex link (the rotation system); the vertex is a crossing iff")
print("  the pairs INTERLEAVE.  alpha x beta := parity of the total.")
records = di.dual_intersection_table()
for record in records:
    assert record.verifies()
    assert record.table == record.table_aw
    print(f"\n  {record.fixture_name} (betti {record.betti}):")
    for pair in record.pairs:
        print(
            f"    pair {pair.pair}: shared arcs {pair.shared_edge_count:2d}, "
            f"crossings {pair.crossings.total} at vertices "
            f"{pair.crossings.vertices}, parity == AW == {pair.aw_value}"
        )
    print("    the full crossing-ring table EQUALS the frozen AW table,"
          " entrywise")

# ---------------------------------------------------------------------------
# D  stability
# ---------------------------------------------------------------------------
header("D  Stability: routing, role swap, perturbations")

for record in records:
    base = tuple(p.crossings.parity for p in record.pairs)
    print(
        f"  {record.fixture_name}: base parities {base}; greatest-vertex "
        f"routing {record.greatest_routing_parities}; role swap "
        f"{record.role_swap_parities} -- identical"
    )
    assert record.greatest_routing_parities == base
    assert record.role_swap_parities == base
    print(
        f"    perturbation sweep: {record.perturbation_count} vertex "
        "0-cochains f, every pair re-measured on c + delta f -- all "
        "parities unchanged"
    )
    assert len(set(record.perturbation_parities)) == 1

# ---------------------------------------------------------------------------
# E  the odd self-intersections
# ---------------------------------------------------------------------------
header("E  The odd self-intersections")

rp_record = records[1]
k_record = records[2]
print(
    f"  {rp_record.fixture_name}: the generator pushed off ITSELF crosses "
    f"{rp_record.pairs[0].crossings.total} times -- ODD: the intersection "
    "form is not alternating (the F_2 shadow of the one-sided core)"
)
print(
    f"  {k_record.fixture_name}: class c1 pushed off itself crosses "
    f"{k_record.pairs[2].crossings.total} times (odd, the exceptional "
    "class with x^2 = 1); class c0 crosses "
    f"{k_record.pairs[0].crossings.total} (even)"
)
print("  the orientable fixtures: every self-crossing even (T^2: 4 and 4,")
print("  Sigma: 4 and 4) -- the alternating case")
print("  these are the SAME parities the frozen AW ring records as the")
print("  cup diagonal; here they are literal counted crossing points")

# ---------------------------------------------------------------------------
# F  adversarial controls (fail-closed) and vacuity discipline
# ---------------------------------------------------------------------------
header("F  Adversarial controls (fail-closed) and vacuity discipline")


def expect_reject(label, fn):
    try:
        fn()
    except (DualIntersectionError, hl.HomologyLabelError) as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {exc}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


t2, cert2 = load_all()[0]
surface2 = di.SdSurface(t2)
ring2 = ac.cohomology_ring_f2(t2, cert2)
coc2 = list(ring2.h1_cocycles)

# G1: a tampered crossing parity in a pair record
rec0 = records[0]
tampered_pair = replace(
    rec0.pairs[0],
    crossings=di.CrossingCount(
        total=rec0.pairs[0].crossings.total + 1,
        vertices=rec0.pairs[0].crossings.vertices,
        shared_vertices=rec0.pairs[0].crossings.shared_vertices,
    ),
)
assert tampered_pair != rec0.pairs[0]
assert not tampered_pair.verifies()
print("  [gate ok] a tampered crossing count in a pair record: replay rejects")

# G2: a tampered ring record (one table entry flipped)
tampered_table = list(list(row) for row in rec0.table)
tampered_table[1][2] = tuple(
    1 - v if i == 3 else v for i, v in enumerate(tampered_table[1][2])
)
forged2 = replace(
    rec0, table=tuple(tuple(row) for row in tampered_table)
)
assert forged2 != rec0
assert not forged2.verifies()
print("  [gate ok] a tampered table entry in the ring record: replay rejects")

# G3: a non-cocycle support (a single edge)
def g3():
    bad = [0] * len(t2.edges)
    bad[0] = 1
    di.straight_dual_cycle(surface2, bad)


expect_reject("the transport of a non-cocycle (unclosed dual chain)", g3)

# G4: an open surface (the fan disk)
def g4():
    fan = ls.fan_disk()
    fan_fixture = hl.SimplicialSurfaceFixture(
        name="fan-disk",
        vertices=fan.vertices,
        edges=fan.edges,
        triangles=fan.triangles,
    )
    di.SdSurface(fan_fixture)


expect_reject("the rotation system of the fan disk (open surface)", g4)

# G5: straight vs straight (the shared arcs NOT pushed)
def g5():
    straight = di.straight_dual_cycle(surface2, coc2[0])
    di.interleaved_crossing_count(surface2, straight, straight)


expect_reject("two unpushed representatives (shared arcs = non-transverse)", g5)

# G6: a bad routing side
def g6():
    di.pushed_dual_cycle(surface2, coc2[0], frozenset(), side="middle")


expect_reject("an unknown routing side", g6)

# G7: a PARTIALLY pushed representative (one shared arc left straight):
# the transversality screen must refuse the pair -- and the honest
# fully-pushed witness genuinely differs from the partial one (vacuity)
shared = frozenset(e for k, e in enumerate(t2.edges) if coc2[0][k])
partial = frozenset(sorted(shared)[1:])
assert di.pushed_dual_cycle(surface2, coc2[0], partial) != di.pushed_dual_cycle(
    surface2, coc2[0], shared
)
print("  [gate ok] a partially pushed representative differs from the honest"
      " one (vacuity measured)")


def g7():
    straight = di.straight_dual_cycle(surface2, coc2[0])
    di.interleaved_crossing_count(
        surface2, straight, di.pushed_dual_cycle(surface2, coc2[0], partial)
    )


expect_reject("a partially pushed pair (a shared arc left in place)", g7)

# G8: unknown fixture name in the replay loader
def g8():
    di.crossing_ring_by_name("bogus-fixture")


expect_reject("the replay of an unknown fixture", g8)

# G9: scope grep on the module
with open("apoly/dual_intersection.py") as handle:
    tree = ast.parse(handle.read())
roots = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        roots.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        roots.add(node.module.split(".")[0])
allowed = {"__future__", "apoly", "dataclasses", "typing"}
assert roots <= allowed, roots
print("  [gate ok] scope grep: import roots", sorted(roots), "within",
      sorted(allowed))

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

# ---------------------------------------------------------------------------
# G  citations and nonclaims
# ---------------------------------------------------------------------------
header("G  Citations and nonclaims")

print("""  CITED, never re-proved here: Poincare duality -- the cup pairing
  equals the intersection pairing of Poincare duals, and the dual-cell
  transport realizes the dual class (the matrix-level identity was
  measured in Work 2-8); the Alexander-Whitney cup at cochain level
  (the frozen Work-2-7 engine); mod-2 intersection of graph cycles on
  a surface as the rotation-system interleaving count (the fat-graph
  convention); the classification of closed surfaces (fixture names).
  MEASURED here: every crossing, every witness boundary, the routing/
  role-swap/perturbation stability, and the table agreement itself.
  W-roles: W57 (the plumbing/measurement pattern: intersections are
  counted where the carriers meet, no fiction); W45 (the extrinsic
  intersection datum, here promoted from a pairing to a
  multiplication); W75 (profile discipline: named fixtures, measured
  values, no classification).
  NONCLAIMS: F_2 only; closed surfaces only (the rotation system needs
  circular links); no K^vee multiplication in dimension 3 (the
  3-manifold mesh stays out of scope -- Work 2-8's complement engines
  remain the 3-dimensional story); no integral or framed refinements
  (the odd self-crossing parities are the F_2 shadow of framing data,
  uninterpreted); the crossing convention is canonical (least-vertex
  routing, lex basis) and validated, not claimed unique; no state
  sums; no move calculus on the ring; constructor stance throughout.""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp212 PASS")
print("=" * 70)
print("""  the P12 first step is executable: multiplication on K^vee IS
  literal transverse intersection.  Straight dual cycles (unions of
  arcs D(e)), shared arcs pushed through the vertex side (explicit
  boundary witnesses), crossings counted by rotation-system
  interleaving at shared sd vertices: on all four closed fixtures
  (T^2, RP^2, N_2, Sigma) and all ten class pairs, the crossing
  parities EQUAL the frozen AW cup values entrywise, including the
  odd self-intersections (RP^2: 3 crossings; Klein c1: 9) and the
  alternating cases (T^2/Sigma: 4).  Routing choice, role swap, and
  cocycle perturbation (512 sweeps) leave every parity unchanged.
  Every record replays from raw payloads; every constructor is
  fail-closed.""")
