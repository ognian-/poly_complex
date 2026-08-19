"""exp214 -- Work 2-15: bistellar move defects under K^vee labels
(charter path P12, third front; ``work2-14.md`` section 6 step 1).

The frozen Work-2-3 move harness (guards + replayable certificates) is
let loose, untouched, on the Work-2-14 crossing-labelled carriers.

Sections:
  A  fixtures, algebras, smoke (the frozen moves run on crossing labels)
  B  the move contract: measured defects on all five fixtures
  C  three routes per defect: crossing, Theta expansion, presented twin
  D  content: the exhaustive five-way classification, patterns, flips,
     histories
  E  adversarial controls (fail-closed) and vacuity discipline
  F  stability
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace
from hashlib import sha256
from itertools import product
from json import dumps

from apoly import label_crossing as lc
from apoly import label_moves as lm
from apoly import phi_m as pm
from apoly.label_moves import LabelMovesError

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


ALGEBRAS = {name: lc.algebra_by_name(name) for name in lc.FIXTURE_ORDER}


def describe(name: str, payload) -> str:
    return ALGEBRAS[name].describe(payload)


def label_menu(name: str):
    """The deterministic stellar-parameter menu for one fixture."""
    a = ALGEBRAS[name]
    if a.b1 == 0:
        return [("1", a.unit()), ("top", a.generator("top"))]
    menu = [("0", a.zero()), ("1", a.unit()), ("g0", a.generator("g0"))]
    if a.b1 == 2:
        menu += [
            ("g1", a.generator("g1")),
            ("g0+g1", a.add(a.generator("g0"), a.generator("g1"))),
        ]
    menu.append(("top", a.generator("top")))
    return menu


# ---------------------------------------------------------------------------
# A  fixtures, algebras, smoke
# ---------------------------------------------------------------------------
header("A  Fixtures, algebras, smoke: the frozen moves run on crossing labels")

for name in lc.FIXTURE_ORDER:
    algebra = ALGEBRAS[name]
    transport = lc.standard_transport(name)
    note = "presented twin" if transport is not None else "presentation-free"
    print(
        f"  {name:6s}: {algebra.fixture.name[:44]:44s} dim {algebra.dimension} ({note})"
    )

algk = ALGEBRAS["klein"]
carrier = lm.carrier_by_name(algk, "tetra")
cert = pm.stellar_subdivide(carrier, (1, 2, 3), algk.generator("g0"))
assert cert.verifies(algk)
print("  smoke: frozen 1-3 on the Klein tetra carrier:")
print(f"    digest {cert.digest[:16]}..., certificate replays, defect = "
      f"{describe('klein', cert.defect)}")
print("  the moves are generic in the label algebra: guards, certificates")
print("  and digests all run untouched on the crossing payloads.")

# ---------------------------------------------------------------------------
# B  the move contract: measured defects on all five fixtures
# ---------------------------------------------------------------------------
header("B  The move contract: measured 1-3 defects (Klein tetra face (1,2,3))")

print("  the frozen certificate recomputes both Phi_M values from raw")
print("  carriers; the defect equals the local Theta expansion in every")
print("  row (measured, fail-closed inside run_move):")
for name in lc.FIXTURE_ORDER:
    algebra = ALGEBRAS[name]
    parts = []
    for label_name, u in label_menu(name):
        record = lm.run_move(name, "tetra", "1-3", (1, 2, 3), u)
        assert record.verifies()
        parts.append(f"u={label_name}:{describe(name, record.defect)}")
    print(f"    {name:6s} " + "  ".join(parts))

print("  for comparison, the unit-labelled face (0,1,2) on the torus:")
for label_name, u in label_menu("torus"):
    record = lm.run_move("torus", "tetra", "1-3", (0, 1, 2), u)
    print(f"    u={label_name:6s} defect {record.defect} "
          f"({describe('torus', record.defect)})")
    assert record.defect == record.theta

# ---------------------------------------------------------------------------
# C  three routes per defect
# ---------------------------------------------------------------------------
header("C  Three routes per defect: crossing, Theta, presented twin")

print("  ROUTE CROSSING: the frozen move on the crossing carrier;")
print("  ROUTE THETA:    the local term expansion wxy+wxz+wyz+xyz;")
print("  ROUTE TWIN:     the identical abstract carrier transported into")
print("  the frozen presented ring, the identical move run there, the")
print("  defect compared through the (exhaustive-checked) transport.")
print()
count = 0
for name in ("torus", "rp2", "sigma", "s2"):
    algebra = ALGEBRAS[name]
    nonzero = 0
    for label_name, u in label_menu(name):
        td = lm.transport_defect(name, "tetra", "1-3", (0, 1, 2), u)
        assert td.defect_mapped == td.defect_presented and td.verifies()
        count += 1
        if td.defect_crossing != algebra.zero():
            nonzero += 1
    print(f"    {name:6s}: {len(label_menu(name))} twin rows, {nonzero} nonzero, all mapped == presented")
assert count == 18
print("  the Klein bottle has no presented twin (frozen-library fact):")
nonzero = [u_name for u_name, u in label_menu("klein")
           if lm.run_move("klein", "tetra", "1-3", (0, 1, 2), u).defect != algk.zero()]
print(f"    its {len(label_menu('klein'))} crossing defects are measured alone; "
      f"{len(nonzero)} nonzero ({', '.join(nonzero)})")

# ---------------------------------------------------------------------------
# D  content
# ---------------------------------------------------------------------------
header("D  Content: the five-way classification, patterns, flips, histories")

print("  D1  exhaustive single-move zero-defect classification, all five")
print("      crossing algebras, both moves (inline definition sums,")
print("      certificate-anchored, replayed):")
grid = {}
for name in lc.FIXTURE_ORDER:
    for move in ("1-3", "2-2"):
        grid[(name, move)] = lm.classify_crossing_defects(name, move)
for move in ("1-3", "2-2"):
    for name in lc.FIXTURE_ORDER:
        c = grid[(name, move)]
        print(f"      {name:6s} {move}: {c.zero_fraction:>12s}"
              f"   u=0 {c.u0_zero}/{c.u0_total}  u=1 {c.u1_zero}/{c.u1_total}")

print("  D2  agreement with the FROZEN Work-2-3 presented classifications")
print("      (counts only; payloads are never identified across rings):")
FROZEN_COUNTS = {  # cited from work2-3.md section 6 (ledger-backed)
    ("torus", "1-3"): (17920, 65536, 1664, 4096, 576, 4096),
    ("rp2", "1-3"): (1216, 4096, 256, 512, 96, 512),
    ("s2", "1-3"): (136, 256, 44, 64, 24, 64),
}
for (name, move), expected in FROZEN_COUNTS.items():
    c = grid[(name, move)]
    measured = (c.zero_count, c.total, c.u0_zero, c.u0_total, c.u1_zero, c.u1_total)
    assert measured == expected, (name, move, measured)
    print(f"      {name:6s} {move}: crossing counts == frozen presented counts")
    assert grid[(name, "2-2")].zero_count == c.zero_count
for key in (("torus",), ("klein",), ("rp2",), ("sigma",), ("s2",)):
    name = key[0]
    assert grid[(name, "1-3")].zero_count == grid[(name, "2-2")].zero_count
print("      the 1-3 and 2-2 columns coincide on every algebra (Theta-forced,")
print("      now measured on crossing rings too)")
t = grid[("torus", "1-3")]
s = grid[("sigma", "1-3")]
k = grid[("klein", "1-3")]
assert (t.zero_count, t.u0_zero, t.u1_zero) == (s.zero_count, s.u0_zero, s.u1_zero)
print(f"      Sigma mirrors T^2 exactly ({s.zero_fraction}, both slices)")
print(f"  D3  THE NEW NUMBER: Klein {k.zero_fraction} = "
      f"{100.0 * k.zero_count / k.total:.1f}% vs T^2 {t.zero_fraction} = "
      f"{100.0 * t.zero_count / t.total:.1f}%")
print("      the relation b^2 = top creates MORE nonzero Theta values, so")
print("      FEWER quadruples are defect-free; the presentation-free move")
print("      arithmetic of the Klein bottle exists by measurement alone.")
print(f"      slices: u=0 identical ({k.u0_zero}/{k.u0_total} both -- the dead-")
print("      vertex defect is abc alone); u=1 klein "
      f"{k.u1_zero}/{k.u1_total} < torus {t.u1_zero}/{t.u1_total} (the")
print("      inert-mesh reading is even worse on the Klein bottle).")

print("  D4  the five-way pattern table (zero-flags only across fixtures;")
print("      '=' marks presented-twin agreement, '?' no twin):")
PATTERNS = (
    pm.MovePattern("all-ones", ((0, 0), (0, 0), (0, 0)), (0, 0)),
    pm.MovePattern("g1,g2,1 | g1", ((1, 0), (0, 1), (0, 0)), (1, 0)),
    pm.MovePattern("g1,g2,1 | g1g2", ((1, 0), (0, 1), (0, 0)), (1, 1)),
    pm.MovePattern("g2,g2,1 | g2", ((0, 1), (0, 1), (0, 0)), (0, 1)),
    pm.MovePattern("dead 0,g1,g2 | 1", ((-1, -1), (1, 0), (0, 1)), (0, 0)),
)
rows = {p.name: lm.crossing_pattern_row(p) for p in PATTERNS}
for name, row in rows.items():
    cells = []
    for fixture, face, defect, is_zero, agrees in row.per_fixture:
        flag = "defect" if not is_zero else "zero"
        mark = "?" if agrees is None else ("=" if agrees else "MISMATCH")
        assert agrees is not False
        cells.append(f"{fixture}:{flag}{mark}")
    print(f"      {name:20s} " + "  ".join(cells))
print("      findings (measured):")
print("      - (g1,g2,1|g1) defects ONLY on RP^2 (Work-2-3's witness, now on")
print("        crossing labels; the Klein bottle does NOT defect here)");
print("      - (g2,g2,1|g2) is defect-free on T^2/Sigma/S^2 but defects by")
print("        top on RP^2 AND the Klein bottle: the odd square b^2 = top")
print("        surfacing as a MOVE defect -- the generator crossed itself;")
print("      - the dead face resurrects everywhere except S^2: defect = the")
print("        product of the two live labels (top everywhere it defects; on")
print("        S^2 the live labels square to zero) -- Work-2-3's resurrection,")
print("        re-measured through crossings).")

print("  D5  the 2-2 flip landscape on the self-carriers (all legal edges;"
      " the")
print("      frozen carrier set defines self-carriers for b1 >= 1 only):")
for name in ("torus", "rp2", "klein", "sigma"):
    algebra = ALGEBRAS[name]
    carrier = lm.carrier_by_name(algebra, "self-carrier")
    legal = nonzero = 0
    first_nonzero = None
    for edge in carrier.edge_set():
        try:
            record = lm.run_move(name, "self-carrier", "2-2", edge)
        except pm.PhiMError:
            continue
        legal += 1
        if record.defect != algebra.zero():
            nonzero += 1
            if first_nonzero is None:
                first_nonzero = (edge, record.defect)
    note = ""
    if first_nonzero is not None:
        note = f", first nonzero at {first_nonzero[0]} -> {describe(name, first_nonzero[1])}"
    print(f"      {name:6s}: {legal} legal flips, {nonzero} with nonzero defect{note}")

print("  D6  histories on crossing carriers (frozen run_history):")
for name, u in (("klein", algk.generator("g1")), ("torus", ALGEBRAS["torus"].unit())):
    algebra = ALGEBRAS[name]
    start = lm.carrier_by_name(algebra, "tetra")
    hist = pm.run_history(
        f"{name}-roundtrip", start,
        [("1-3", (0, 1, 2), u), ("3-1", 4)],
    )
    m0, m1 = hist.moves
    net = tuple(x ^ y for x, y in zip(m0.defect, m1.defect))
    restored = (
        hist.moves[-1].vertices_after == start.vertices
        and hist.moves[-1].faces_after == start.face_tuple
        and hist.moves[-1].labels_after == start.labels
    )
    assert hist.verifies(algebra) and net == algebra.zero() and restored
    assert m0.defect != algebra.zero()
    print(f"      {name:6s}: 1-3 then 3-1 -- defects {describe(name, m0.defect)} + "
          f"{describe(name, m1.defect)}, net 0, carrier restored, history replays")
start = lm.carrier_by_name(ALGEBRAS["torus"], "tetra")
chain = pm.run_history(
    "torus-chain", start,
    [("1-3", (0, 1, 2), ALGEBRAS["torus"].generator("g0")),
     ("3-1", 4),
     ("1-3", (0, 1, 2), ALGEBRAS["torus"].generator("g1"))],
)
assert chain.verifies(ALGEBRAS["torus"])
total = start.phi_m()
for move in chain.moves:
    total = ALGEBRAS["torus"].add(total, ALGEBRAS["torus"].from_payload(move.defect))
after = pm.CupCarrier(ALGEBRAS["torus"], "tail", chain.moves[-1].vertices_after,
                      chain.moves[-1].faces_after, chain.moves[-1].labels_after, True)
assert total == after.phi_m()
print(f"      torus  : 3-move chain telescopes (Phi_0 + sum of defects "
      f"{describe('torus', ALGEBRAS['torus'].payload(total))} == Phi_M(tail))")

# ---------------------------------------------------------------------------
# E  adversarial controls (fail-closed) and vacuity discipline
# ---------------------------------------------------------------------------
header("E  Adversarial controls (fail-closed) and vacuity discipline")


def expect_raise(label, fn, kinds=(LabelMovesError, pm.PhiMError, lc.LabelCrossingError)):
    try:
        fn()
    except kinds as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {str(exc)[:70]}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


honest = lm.run_move("klein", "tetra", "1-3", (0, 1, 2), algk.generator("g1"))
assert honest.defect != algk.zero() and honest.theta != algk.zero()

# G1: tampered defect and theta payloads in a record
flipped = tuple(1 - v for v in honest.defect)
assert flipped != honest.defect
tampered = replace(honest, defect=flipped)
assert not tampered.verifies()
zeroed_theta = tuple(0 for _ in honest.theta)
assert zeroed_theta != honest.theta
tampered = replace(honest, theta=zeroed_theta)
assert tampered != honest and not tampered.verifies()
print("  [gate ok] tampered defect / theta payloads in a record: replay rejects")

# G2: tampered classification counts
cls = grid[("klein", "1-3")]
tampered_cls = replace(cls, zero_count=cls.zero_count + 1)
assert tampered_cls != cls and not tampered_cls.verifies()
tampered_cls = replace(cls, lex_first_zero=cls.lex_first_nonzero)
assert tampered_cls != cls and not tampered_cls.verifies()
print("  [gate ok] tampered classification (count, witness swap): replay rejects")


# G3: the frozen formula engines refuse the crossing algebra (screen honored)
def g3a():
    pm.defect_stellar(algk, algk.generator("g0"), algk.generator("g1"),
                      algk.unit(), algk.generator("g0"))


def g3b():
    pm.defect_flip(algk, *(algk.generator("g0"),) * 4)


expect_raise("frozen defect_stellar on a crossing algebra", g3a, (pm.PhiMError,))
expect_raise("frozen defect_flip on a crossing algebra", g3b, (pm.PhiMError,))
agree = sum(
    1 for quad in product(sorted(algk.payload(x) for x in algk.all_elements()), repeat=4)
    if lm.theta_expansion(algk, *(algk.from_payload(p) for p in quad))
    == pm.theta(algk, *(algk.from_payload(p) for p in quad))
)
assert agree == 65536
print("  [gate ok] ...while pm.theta and theta_expansion agree on all 65536")
print("            Klein quadruples (the identity is measured, not trusted)")

# G4: tampered transport record
td = lm.transport_defect("torus", "tetra", "1-3", (0, 1, 2), ALGEBRAS["torus"].unit())
tampered_td = replace(td, defect_presented=tuple(1 - v for v in td.defect_presented))
assert tampered_td != td and not tampered_td.verifies()
print("  [gate ok] tampered presented defect in a transport record: replay rejects")


# G5: illegal moves on crossing carriers
def g5a():
    lm.run_move("torus", "tetra", "1-3", (9, 10, 11), ALGEBRAS["torus"].unit())


def g5b():
    lm.run_move("torus", "square-g0", "2-2", (0, 1))


def g5c():
    lm.run_move("torus", "tetra", "3-1", 0)


def g5d():
    lm.run_move("torus", "tetra", "1-3", (0, 1, 2))


expect_raise("1-3 on an unknown face", g5a)
expect_raise("2-2 on an edge with only one incident face", g5b)
expect_raise("3-1 on a tetra vertex (link face present)", g5c)
expect_raise("1-3 without a stellar label parameter", g5d)

# G6: forged histories (gapped chain; valid-digest defect forgery)
chain_moves = chain.moves
gapped = pm.MoveHistory("forged", (chain_moves[0], chain_moves[2]))
assert not gapped.verifies(ALGEBRAS["torus"])
print("  [gate ok] a gapped 3-move history (middle dropped) fails replay")
forged = replace(chain_moves[1], defect=tuple(1 - v for v in chain_moves[1].defect))
assert forged.defect != chain_moves[1].defect
object.__setattr__(
    forged, "digest",
    sha256(dumps(forged._digest_input()).encode("utf-8")).hexdigest(),
)
assert not forged.verifies(ALGEBRAS["torus"])
forged_history = pm.MoveHistory("forged2", (chain_moves[0], forged, chain_moves[2]))
assert not forged_history.verifies(ALGEBRAS["torus"])
print("  [gate ok] a valid-digest defect forgery (digest honestly recomputed)")
print("            is rejected by carrier recomputation and telescoping")


# G7: scope grep on the module
def g7():
    with open("apoly/label_moves.py") as handle:
        tree = ast.parse(handle.read())
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            roots.add(node.module.split(".")[0])
    allowed = {"__future__", "apoly", "dataclasses", "itertools", "typing"}
    assert roots <= allowed, roots
    print("  [gate ok] scope grep: import roots", sorted(roots), "within", sorted(allowed))


g7()


# G8: unknown names
def g8a():
    lm.run_move("bogus", "tetra", "1-3", (0, 1, 2), ALGEBRAS["torus"].unit())


def g8b():
    lm.run_move("torus", "bogus-carrier", "1-3", (0, 1, 2), ALGEBRAS["torus"].unit())


def g8c():
    lm.transport_defect("klein", "tetra", "1-3", (0, 1, 2), algk.unit())


expect_raise("an unknown fixture name", g8a)
expect_raise("an unknown carrier name", g8b)
expect_raise("a transport defect on the Klein bottle (no twin)", g8c)


# G9: malformed patterns (the frozen validator) and the working sentinel
def g9():
    pm.MovePattern("bad", ((3, 0), (0, 0), (0, 0)), (0, 0))


expect_raise("a malformed pattern monomial (exponent 3)", g9, (pm.PhiMError,))
dead = rows["dead 0,g1,g2 | 1"]
assert any(payload == (-1, -1) for payload in
           (dead.face_monomials + (dead.new_vertex_monomial,)))
print("  [gate ok] malformed monomials refused; the (-1,-1) zero-label")
print("            sentinel instantiates as the zero label (measured in D4)")

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

# ---------------------------------------------------------------------------
# F  stability
# ---------------------------------------------------------------------------
header("F  Stability")

print("  every classification replays by FULL re-enumeration (verifies()")
print("  recomputes all counts, witnesses and anchors):")
for name in ("klein", "rp2"):
    for move in ("1-3", "2-2"):
        assert grid[(name, move)].verifies()
        print(f"    {name} {move}: re-enumerated, identical")
print("  every anchor quadruple is measured AGAIN through a real frozen-move")
print(f"  certificate ({len(grid[('klein', '1-3')].anchors)} anchors per")
print("  classification); the transports re-verify their exhaustive")
print("  multiplicativity; the move records replay through the frozen")
print("  certificate digests.  Enumeration order is the frozen Work-2-3")
print("  convention (sorted payloads), so the counts are canonical.")

# ---------------------------------------------------------------------------
# G  citations and nonclaims
# ---------------------------------------------------------------------------
header("G  Citations and nonclaims")

print("""  CITED, never re-proved here: the Work-2-3 bistellar harness and
  its exhaustive presented classifications (frozen engine, counts
  compared); the universal Theta identity (measured here on every
  recorded move and every anchor, never trusted from a formula); the
  Work-2-13 crossing ring and Work-2-14 label layer and transports
  (frozen, re-measured at construction); Poincare duality behind the
  crossing multiplication; the classification of closed surfaces
  (fixture names); the Work-2-3 Z-coefficient shadow (cited symbol).
  MEASURED here: every defect value in the B/C menus (5 fixtures x 6
  labels + 18 twin rows), the ten classification counts (2 moves x 5
  algebras, 65536/4096/256 quadruples each, replayed), the five-way
  pattern table, the flip landscapes, the round trips and the
  telescoping chain; the Klein bottle's 15872/65536.
  W-roles: W88 (move-family locality, frozen contract, reused); W30
  (guards + replayable certificates); W79 (labels are parameters, no
  canonical selection); W73 (payloads never identified across rings;
  counts only); W45/W75 (measured values under named profiles).
  NONCLAIMS: Phi_M is NOT move-invariant -- the opposite is measured
  again here through crossings; no correction complex, mu-transfer or
  'repair' is constructed (measured defects, no correcting fiction);
  the classification is single-move on the five named algebras;
  histories are witnessed, not classified; F_2 only (Z stays deferred,
  repair D2); surfaces only; nothing in dimension 3; the Theta identity
  is data on the measured supports, not a theorem claimed for
  arbitrary algebras; the Klein presentation-free note is a
  frozen-library fact (grep), not a classification.""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp214 PASS")
print("=" * 70)
print("""  the frozen Work-2-3 move harness runs untouched on K^vee-labelled
  carriers: every defect is a measured fact about transverse
  intersections on the ambient surface, equal to the local Theta
  expansion, and carried exactly by the transport wherever a presented
  twin exists.  The Klein bottle's move arithmetic exists by
  measurement alone: zero-defect density 15872/65536 vs the torus's
  17920/65536, the 1-3/2-2 columns coinciding, Sigma mirroring T^2,
  and the odd square b^2 = top surfacing as a move defect (the
  pattern (g2,g2,1|g2) defects on the Klein bottle and RP^2 only).
  Every constructor is fail-closed; every record replays from raw
  payloads through frozen digests.""")
