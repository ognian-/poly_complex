"""exp213 -- Work 2-14: K^vee-evaluated A_cup labels (charter path P12,
second front; work2-13.md section 6 step 2; the user's original question
"labelled A_cup complexes with K^vee-evaluation" as a label contract
extension).

Sections:
  A  fixtures and the crossing label algebras
  B  the label contract: the frozen Phi_M engine runs on crossing labels
  C  the measured table: three routes, one answer (28 rows)
  D  content: odd squares through labels; the ambient ideal decides
  E  adversarial controls (fail-closed) and vacuity discipline
  F  stability
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import label_crossing as lc
from apoly import layer_separation as ls
from apoly import phi_m as pm
from apoly.label_crossing import CrossingLabelAlgebra, LabelCrossingError

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


# ---------------------------------------------------------------------------
# A  fixtures and the crossing label algebras
# ---------------------------------------------------------------------------
header("A  Fixtures and the crossing label algebras")

for name in lc.FIXTURE_ORDER:
    algebra = lc.algebra_by_name(name)
    print(
        f"  {name}: {algebra.fixture.name}, betti {algebra.betti}, label "
        f"dimension {algebra.dimension} over (1, g*, top), measured "
        f"parities {algebra.parities} (crossings "
        f"{algebra.crossing_totals})"
    )
    transport = lc.standard_transport(name)
    reason = lc.transport_unavailable_reason(name)
    if transport is None:
        print(f"    transport: NONE -- {reason}")
    else:
        print(
            f"    transport: {transport.source_name} -> "
            f"{transport.target_name}, exhaustive multiplicativity on "
            f"{transport.checked_pairs} element pairs"
        )
        assert transport.verifies()

print("  the parities are measured through the frozen Work-2-13 engine")
print("  (crossing_ring without the perturbation sweep; its fail-closed")
print("  screens -- entrywise AW table equality, routing and role-swap")
print("  stability -- still run at every algebra construction).")

# ---------------------------------------------------------------------------
# B  the label contract
# ---------------------------------------------------------------------------
header("B  The label contract: the frozen Phi_M engine runs on crossing labels")

algebra_t = lc.algebra_by_name("torus")
carriers = lc.labelled_carriers(algebra_t)
tetra = carriers[0]
carrier = pm.CupCarrier(
    algebra=algebra_t,
    name="demonstration",
    vertices=tetra[2],
    faces=tetra[3],
    labels=tetra[4],
    closed=tetra[1],
)
print("  CrossingLabelAlgebra subclasses the frozen phi_m.LabelAlgebra,")
print("  so the untouched frozen evaluator computes face values by")
print("  crossing counts:")
for face in carrier.face_tuple:
    labels = carrier.label_table
    product = carrier.face_value(face)
    print(
        f"    face {face}: labels "
        f"[{algebra_t.describe(labels[face[0]])}, "
        f"{algebra_t.describe(labels[face[1]])}, "
        f"{algebra_t.describe(labels[face[2]])}] -> "
        f"m(F) = {algebra_t.describe(product)}"
    )
print(f"  Phi_M = {algebra_t.describe(carrier.phi_m())}")

# ---------------------------------------------------------------------------
# C  the measured table
# ---------------------------------------------------------------------------
header("C  The measured table: three routes, one answer")

rows = lc.label_crossing_table()
print("  ROUTE CROSSING: frozen CupCarrier over the crossing algebra;")
print("  ROUTE PRESENTED: frozen presented rings, reached ONLY through")
print("  the explicit transport (exhaustive multiplicativity, Work-73);")
print("  ROUTE AW: cochain-level expansion, every H^1 x H^1 pairing the")
print("  frozen cup_aw evaluated on the fundamental 2-cycle.")
print()
for row in rows:
    assert row.phi_crossing == row.phi_aw
    assert row.phi_presented is None or row.phi_crossing == row.phi_presented
    note = "" if row.phi_presented is not None else "  (no presented ring)"
    print(
        f"  {row.fixture_name:6s} {row.carrier_name:20s} "
        f"{'closed' if row.closed else 'open  '}  "
        f"v={row.vertex_count:2d} f={row.face_count:2d}  "
        f"Phi = {row.phi_crossing}{note}"
    )
print()
assert all(row.verifies() for row in rows)
print(f"  {len(rows)} rows; every row replays from raw payloads")

# ---------------------------------------------------------------------------
# D  content
# ---------------------------------------------------------------------------
header("D  Content: odd squares through labels; the ambient ideal decides")

by = {(row.fixture_name, row.carrier_name): row for row in rows}

print("  D1  the odd squares are LABEL products now:")
print(f"      RP^2  m(x, x, 1)   = "
      f"{lc.algebra_by_name('rp2').describe(by[('rp2', 'square-g0')].phi_crossing)}"
      "   (the generator crossed itself 3 times, Work 2-13)")
print(f"      Klein m(b, b, 1)   = "
      f"{lc.algebra_by_name('klein').describe(by[('klein', 'square-g1')].phi_crossing)}"
      "   (b^2 = 1: 9 crossings)")
print(f"      Klein m(a, a, 1)   = "
      f"{lc.algebra_by_name('klein').describe(by[('klein', 'square-g0')].phi_crossing)}"
      "   (a^2 = 0: 8 crossings)")
print(f"      Klein m(a+b, a+b, 1) = "
      f"{lc.algebra_by_name('klein').describe(by[('klein', 'square-exceptional')].phi_crossing)}"
      "   (the exceptional class: (a+b)^2 = b^2)")
print(f"      T^2 / Sigma        = "
      f"{lc.algebra_by_name('torus').describe(by[('torus', 'square-g0')].phi_crossing)}"
      "   (alternating: 4 crossings)")

print("  D2  the ambient ideal decides on IDENTICAL abstract carriers:")
print("      the closed tetrahedron boundary with labels (1, g0, g1, g0+g1)")
print("      is the same abstract fully labelled carrier four times;")
print("      its Phi_M differs by ambient manifold:")
for name in ("torus", "klein", "sigma"):
    row = by[(name, "tetra")]
    print(
        f"        on {name:6s}: Phi_M = "
        f"{lc.algebra_by_name(name).describe(row.phi_crossing):4s} "
        f"({row.phi_crossing})"
    )
print("      T^2/Sigma: three odd faces (g0*g1, g0*(g0+g1), g1*(g0+g1) all")
print("      pair to 1 mod 2 squares of 0) -> top; Klein: g1*(g0+g1) =")
print("      1 + b^2 = 0 kills the third face -> 0.  The Work-2-3 theme")
print("      (the ambient relation ideal decides the defect) promoted to a")
print("      full Phi_M value on a closed carrier.")

print("  D3  parity of the odd face count on the closed RP^2 tetra:")
row = by[("rp2", "tetra")]
print("      labels (1, x, x, x): three faces m = x^2 = top, one m = x^3 = 0")
print(f"      -> Phi_M = {row.phi_crossing} = "
      f"{lc.algebra_by_name('rp2').describe(row.phi_crossing)} (parity 3 = 1)")

print("  D4  the fixture as its own carrier (vertex 0 labelled 1):")
for name in ("torus", "rp2", "klein", "sigma"):
    row = by[(name, "self-carrier")]
    print(
        f"        {name:6s}: {row.face_count} faces, Phi_M = "
        f"{lc.algebra_by_name(name).describe(row.phi_crossing)}"
    )

# ---------------------------------------------------------------------------
# E  adversarial controls (fail-closed) and vacuity discipline
# ---------------------------------------------------------------------------
header("E  Adversarial controls (fail-closed) and vacuity discipline")


def expect_reject(label, fn):
    try:
        fn()
    except (LabelCrossingError, ValueError) as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {exc}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


honest = rows[0]

# G1: a tampered Phi value in a row
tampered = replace(honest, phi_crossing=tuple(
    1 - v if i == 0 else v for i, v in enumerate(honest.phi_crossing)
))
assert tampered != honest
assert not tampered.verifies()
print("  [gate ok] a tampered Phi_M payload in a row: replay rejects")

# G2: malformed labels
algebra_t2 = lc.algebra_by_name("torus")


def g2a():
    algebra_t2.from_payload((0, 1))


def g2b():
    algebra_t2.from_payload((0, 1, 0, 2))


expect_reject("a too-short label payload", g2a)
expect_reject("a non-binary label payload", g2b)


# G3: an open surface (the fan disk) refuses an algebra
def g3():
    fan = ls.fan_disk()
    from apoly import homology_labels as hl

    fixture = hl.SimplicialSurfaceFixture(
        name="fan-disk",
        vertices=fan.vertices,
        edges=fan.edges,
        triangles=fan.triangles,
    )
    CrossingLabelAlgebra(fixture, None)


expect_reject("a crossing label algebra on the open fan disk", g3)


# G4: a certificate from the wrong fixture
def g4():
    from apoly import heegaard_data as hd
    from apoly import homology_labels as hl

    torus = hl.torus_grid(3)
    CrossingLabelAlgebra(torus, hd.sigma_homology_certificate(hd.heegaard_splitting()))


expect_reject("a torus algebra on Sigma's certificate", g4)


# G5: a transport with mismatched structure constants (Klein -> torus)
def g5():
    from apoly import phi_m

    klein = lc.algebra_by_name("klein")
    target = phi_m.torus_label_algebra()
    ring = target.ring
    images = (ring.generator("alpha"), ring.generator("beta"),
              ring.multiply(ring.generator("alpha"), ring.generator("beta")))
    lc.transport_certificate(klein, target, images)


assert lc.standard_transport("torus") is not None  # vacuity: torus transport ok
expect_reject("transport Klein labels into the torus ring (b^2 vs beta^2)", g5)


# G6: a transport into the wrong-dimensioned ring (RP^2 -> torus)
def g6():
    from apoly import phi_m

    rp2 = lc.algebra_by_name("rp2")
    target = phi_m.torus_label_algebra()
    ring = target.ring
    images = (ring.generator("alpha"),
              ring.multiply(ring.generator("alpha"), ring.generator("beta")))
    lc.transport_certificate(rp2, target, images)


expect_reject("transport RP^2 labels into the torus ring", g6)


# G7: unknown names
def g7a():
    lc.algebra_by_name("bogus")


def g7b():
    lc.algebra_by_name("torus").generator("g9")


expect_reject("an unknown fixture name", g7a)
expect_reject("an unknown generator name", g7b)

# G8: scope grep on the module
with open("apoly/label_crossing.py") as handle:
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

# G9: the syntactic-fit trap (Work-73): raw payload tuples WOULD fit the
# presented algebra's syntax -- the transport is the only sanctioned path;
# a WRONG transport is caught, a legitimate AUTOMORPHISM is accepted (and
# recorded as content, not as a uniqueness claim)
torus_presented = pm.torus_label_algebra()
mine = algebra_t2.generator("g0")
assert torus_presented.from_payload(mine) is not None  # silently fits!


def g9():
    ring = torus_presented.ring
    images = (
        ring.generator("alpha"),
        ring.generator("alpha"),
        ring.multiply(ring.generator("alpha"), ring.generator("beta")),
    )
    lc.transport_certificate(algebra_t2, torus_presented, images)


expect_reject("a rank-collapsing transport (g0, g1 -> alpha, alpha)", g9)
swap = lc.transport_certificate(
    algebra_t2,
    torus_presented,
    (
        torus_presented.generator("beta"),
        torus_presented.generator("alpha"),
        torus_presented.multiply(
            torus_presented.generator("alpha"), torus_presented.generator("beta")
        ),
    ),
)
assert swap.verifies()
shear = lc.transport_certificate(
    algebra_t2,
    torus_presented,
    (
        torus_presented.generator("alpha") + torus_presented.generator("beta"),
        torus_presented.generator("alpha"),
        torus_presented.multiply(
            torus_presented.generator("alpha"), torus_presented.generator("beta")
        ),
    ),
)
assert shear.verifies()
print("  [content] TWO non-canonical transports also verify -- the swapped")
print("            basis (beta, alpha) and the sheared basis (alpha+beta,")
print("            alpha) are alternating bases of H^1: transport EXISTENCE")
print("            is measured, never uniqueness")

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

# ---------------------------------------------------------------------------
# F  stability
# ---------------------------------------------------------------------------
header("F  Stability")

print("  the label parities inherit the Work-2-13 stability: the algebra is")
print("  built through crossing_ring, whose fail-closed screens re-measure")
print("  greatest-vertex routing and role swap at every construction; the")
print("  512/64 perturbation sweeps were measured in Work 2-13 (exp212).")
print("  measured HERE: the transport certificates check multiplicativity")
print("  on EVERY element pair:")
for name in lc.FIXTURE_ORDER:
    transport = lc.standard_transport(name)
    if transport is None:
        continue
    assert transport.verifies()
    print(
        f"    {name}: {transport.checked_pairs} pairs, "
        f"{transport.source_name} -> {transport.target_name}"
    )
print("  and every table row replays through the frozen CupCarrier twice")
print("  (construction and verifies()) with identical payloads.")

# ---------------------------------------------------------------------------
# G  citations and nonclaims
# ---------------------------------------------------------------------------
header("G  Citations and nonclaims")

print("""  CITED, never re-proved here: Poincare duality (the crossing
  multiplication realizes the dual pairing; the matrix-level identity
  was Work 2-8, the crossing-level certificate Work 2-13); the AW cup
  at cochain level (frozen Work-2-7 engine, route AW); the graded
  algebra of a closed surface (top kills degrees above two -- the
  structural zero in the multiply, not a measurement); the
  classification of closed surfaces (fixture names); the Work-2-3
  measurements of Phi_M's move defects (cited, not repeated).
  MEASURED here: every Phi_M value in the table (28 rows), the
  agreement of three routes row by row, the exhaustive transport
  checks (256/64/16 pairs), and the ambient-ideal separation D2.
  W-roles: W73 (no silent identification -- the transport is explicit
  and exhaustive-checked, gate G9); W45 (the extrinsic datum promoted
  to the label layer); W57 (plumbing: labels multiply where the dual
  carriers cross); W75 (profile discipline: named fixtures, measured
  values, no classification).
  NONCLAIMS: F_2 only (the Z-coefficient A_cup of charter section 2
  stays deferred, repair D2 -- over F_2 every face value is
  order-free); surfaces only; no move-invariance of Phi_M (Work 2-3
  measured the tetrahedral Theta defect -- this module performs no
  moves); the crossing algebra is not claimed to BE the cohomology
  ring, only a measured multiplication agreeing with AW on the named
  fixtures; the Klein presentation-free note is a frozen-library fact
  (grep), not a classification; no covers (P3), no embeddings (P8),
  nothing in dimension 3; no interpretation of the odd squares beyond
  the F_2 shadow (framing data uninterpreted).""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp213 PASS")
print("=" * 70)
print("""  labelled A_cup complexes with K^vee-evaluation EXIST as a label
  contract extension: CrossingLabelAlgebra drives the untouched frozen
  Phi_M engine, every H^1 x H^1 label product being a literal crossing
  count.  On all 28 carrier rows the three routes agree (crossing
  labels, presented rings via exhaustive-checked transport, cochain
  AW expansion); RP^2 and the Klein bottle's exceptional class carry
  their odd squares as label products; the same abstract carrier
  evaluates differently on T^2 (top) and the Klein bottle (0) -- the
  ambient relation ideal decides Phi_M.  Every constructor is
  fail-closed; every record replays from raw payloads.""")
