"""Experiment 215 (Work 2-16): the P11 presentation-separation table.

Fail-fast and deterministic.  Every number is measured through the
frozen engines at construction and re-measured at replay; nothing is
trusted from a formula, and payload tuples are never compared across
rings (flags keyed by abstract labels only).
"""

from __future__ import annotations

import ast
import sys
from dataclasses import replace

from apoly import label_crossing as lc
from apoly import phi_m as pm
from apoly import presentation_separation as ps

GATES = 0


def gate(message: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {message}")


def expect_error(fn, fragment: str, label: str) -> None:
    global GATES
    try:
        fn()
    except (ps.PresentationSeparationError, lc.LabelCrossingError,
            pm.PhiMError) as exc:
        GATES += 1
        text = str(exc)
        assert fragment in text, (label, text)
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {text}")
        return
    raise AssertionError(f"{label}: no error raised")


print("======================================================================")
print("A  Setup and menu smoke")
print("======================================================================")

table = ps.separation_table()
assert table.verifies()
matrix = {(e.carrier, e.fixture): e for e in table.matrix}
for carrier in ps.CARRIER_ORDER:
    for fixture in lc.FIXTURE_ORDER:
        entry = matrix[(carrier, fixture)]
        fresh_payload, fresh_flag = ps.phim_measurement(fixture, carrier)
        assert entry.payload == fresh_payload and entry.flag == fresh_flag
print("  the frozen table builds and replays: "
      f"{len(table.matrix)} matrix entries, {len(table.rows)} level rows, "
      f"{len(table.trajectories)} trajectories")

# the Work-2-14 D2 headline re-measured at this layer (a frozen fact)
assert matrix[("delta", "torus")].flag == 1
assert matrix[("delta", "klein")].flag == 0
assert matrix[("delta", "sigma")].flag == 1
print("  re-measured through this layer: the identical abstract delta "
      "carrier is Phi_M-nonzero on T^2/Sigma and zero on the Klein bottle")

print()
print("======================================================================")
print("B  Section I: the Phi_M matrix (level PHI) and its separations")
print("======================================================================")

header = "carrier   " + "".join(f"{n:>8s}" for n in lc.FIXTURE_ORDER)
print(header)
for carrier in ps.CARRIER_ORDER:
    cells = []
    for fixture in lc.FIXTURE_ORDER:
        entry = matrix[(carrier, fixture)]
        cells.append(f"{''.join(map(str, entry.payload)):>6s}"
                     f"{'*' if entry.flag else ' '}")
    print(f"{carrier:9s}" + "".join(f"{c:>8s}" for c in cells))
print("  (* = Phi_M nonzero; payloads are per-fixture data, flags are the")
print("   comparable form)")

separated = []
agreeing = []
for i, fa in enumerate(lc.FIXTURE_ORDER):
    for fb in lc.FIXTURE_ORDER[i + 1:]:
        for carrier in ps.CARRIER_ORDER:
            pair = (matrix[(carrier, fa)].flag, matrix[(carrier, fb)].flag)
            if pair[0] != pair[1]:
                separated.append((fa, fb, carrier))
            else:
                agreeing.append((fa, fb, carrier))
print(f"  level-PHI controls: {len(separated)} separated fixture pairs "
      f"across the menu; the D2 pair (T^2 vs Klein, delta) among them")
for fa, fb, carrier in separated:
    if carrier == "delta" and {fa, fb} == {"torus", "klein"}:
        print(f"    e.g. {fa}/{fb} on delta: flags "
              f"{matrix[('delta', fa)].flag} vs {matrix[('delta', fb)].flag}")
print("  ambient collapses recorded honestly: the b_1 < 2 fixtures "
      "identify abstract labels")
for key in sorted(matrix):
    entry = matrix[key]
    if entry.identified:
        print(f"    {entry.fixture} / {entry.carrier}: {entry.identified} "
              f"identified")

print()
print("======================================================================")
print("C  Section II: adjacent-level rows (agree weaker, separate stronger)")
print("======================================================================")

for row in table.rows:
    print(f"  ({row.weaker} -> {row.stronger})  {row.fixture_a} / "
          f"{row.fixture_b}  on {row.carrier}")
    print(f"    Phi_M: {''.join(map(str, row.phim_a))} vs "
          f"{''.join(map(str, row.phim_b))}  flags {row.flags}")
    print("    ring (abstract-pair keyed zero-flags):")
    print(f"      {row.fixture_a}: " + " ".join(
        f"{''.join(p)},{f}" for p, f in row.ring_a))
    print(f"      {row.fixture_b}: " + " ".join(
        f"{''.join(p)},{f}" for p, f in row.ring_b))
    if row.weaker == "Phi_M":
        pair, fa_flag, fb_flag = row.witness
        print(f"    witness: the product {'.'.join(pair)} is "
              f"{'nonzero' if fa_flag else 'zero'} on {row.fixture_a} "
              f"but {'nonzero' if fb_flag else 'zero'} on {row.fixture_b}")
    else:
        index, tri_a, tri_b = row.witness
        print(f"    witness: distinct triangulations, first difference at "
              f"sorted-triangle {index}: {tri_a} vs {tri_b}")
    print(f"    profiles: {row.fixture_a} {row.profile_a[:3]} vs "
          f"{row.fixture_b} {row.profile_b[:3]}")
print("  discipline: cross-fixture comparisons are zero-flags keyed by")
print("  abstract labels and triangulation data; payload tuples are never")
print("  identified across rings (Work-73).  The T^2/Sigma rows agree at")
print("  BOTH weaker levels on every menu carrier yet carry distinct")
print("  triangulations; the Klein/RP^2 row agrees carrier-visibly while")
print("  the fixtures differ in b_1.")
fa = lc.algebra_by_name("torus").fixture
fb = lc.algebra_by_name("sigma").fixture
assert fa.vertices == fb.vertices
tria = sorted(tuple(sorted(t)) for t in fa.triangles)
trib = sorted(tuple(sorted(t)) for t in fb.triangles)
diffs = sum(1 for x, y in zip(tria, trib) if x != y)
assert diffs == 15
print("  the sharpest fixture witness: T^2 and Sigma share the very same")
print(f"  vertex index set (0..8) and differ only in gluing ({diffs} of 18")
print("  triangles) -- the label layer cannot see the triangulation at all")

print()
print("======================================================================")
print("D  Section III: trajectories (equal Phi_M under moves)")
print("======================================================================")

for traj in table.trajectories:
    print(f"  {traj.fixture_a} / {traj.fixture_b}  {traj.carrier}  "
          f"face {traj.face}  u = {traj.u_label}")
    for tag, fixture, before, defect, after in (
            ("a", traj.fixture_a, traj.phi_before_a, traj.defect_a,
             traj.phi_after_a),
            ("b", traj.fixture_b, traj.phi_before_b, traj.defect_b,
             traj.phi_after_b)):
        print(f"    {tag} ({fixture}): Phi_before {''.join(map(str, before))}"
              f"  defect {''.join(map(str, defect))}"
              f"  Phi_after {''.join(map(str, after))}")
    print(f"    flags: before {traj.before_flags}  defect {traj.defect_flags}"
          f"  after {traj.after_flags}  ->  {traj.verdict}")
convergent = [t for t in table.trajectories if t.verdict == "convergent"]
assert len(convergent) == 2
assert {t.after_flags for t in convergent} == {(1, 1), (0, 0)}
print("  the P11 tail row, literally: the two CONVERGENT trajectories land")
print("  on equal Phi_M flags (once nonzero, once zero) while every")
print("  labelled payload around them differs -- different Phi_before,")
print("  different defects, ring-separated ambients.  Equal Phi_M under a")
print("  move does not mean equal labelled payloads.")
assert [t.verdict for t in table.trajectories].count("diverged") == 2
assert [t.verdict for t in table.trajectories].count("inert") == 2
print("  controls: two diverged trajectories (one with zero defects, one")
print("  with defects 0 vs top) and two inert ones; the Sigma/T^2 row is")
print("  inert with equal defect flags -- the mirroring of Work 2-15")
print("  persists at trajectory level (flags only, never payloads).")

print()
print("======================================================================")
print("E  Adversarial controls (fail-closed) and vacuity discipline")
print("======================================================================")

honest = ps.phim_ring_row("torus", "klein", "square")

# G1: tampered Phi_M payload in a level row
flipped = tuple(1 - v for v in honest.phim_a)
assert flipped != honest.phim_a
tampered = replace(honest, phim_a=flipped)
assert tampered != honest and not tampered.verifies()
gate("tampered Phi_M payload in a level row: replay rejects")

# G2: tampered ring flag
pair, fa_flag, fb_flag = honest.witness
inverted = tuple(
    ((p, 1 - f) if p == pair else (p, f)) for p, f in honest.ring_a)
assert inverted != honest.ring_a
tampered = replace(honest, ring_a=inverted)
assert tampered != honest and not tampered.verifies()
gate("tampered ring flag (the witness pair flipped): replay rejects")

# G3/G4: the constructor refuses semantically wrong rows
assert ps.ring_measurement("torus", "delta") == ps.ring_measurement("sigma", "delta")
expect_error(lambda: ps.phim_ring_row("torus", "sigma", "delta"),
             "the carrier ring agrees",
             "a ring-separated row where the ring agrees")
expect_error(lambda: ps.ring_fixture_row("torus", "klein", "square"),
             "the carrier ring separates",
             "a fixture-level row where the ring separates")
expect_error(lambda: ps.phim_ring_row("torus", "rp2", "square"),
             "Phi_M separates",
             "a ring-separated row where Phi_M already separates")

# G5: tampered trajectory payload
traj = ps.trajectory_row("torus", "klein", "delta", (0, 1, 2), "g2")
zeroed = tuple(0 for _ in traj.phi_after_a)
assert zeroed != traj.phi_after_a
tampered = replace(traj, phi_after_a=zeroed)
assert tampered != traj and not tampered.verifies()
gate("tampered Phi_after payload in a trajectory: replay rejects")

# G6: tampered move digest (the frozen certificate digest must match)
forged = ("0" * 64, traj.digests[1])
assert forged != traj.digests
tampered = replace(traj, digests=forged)
assert tampered != traj and not tampered.verifies()
gate("forged move digests in a trajectory: replay rejects")

# G7: fail-closed inputs
expect_error(lambda: ps.phim_ring_row("torus", "klein", "bogus"),
             "unknown abstract carrier name",
             "an unknown carrier name")
expect_error(lambda: ps.phim_ring_row("torus", "bogus", "square"),
             "unknown fixture name",
             "an unknown fixture name")
expect_error(lambda: ps.trajectory_row("torus", "klein", "square",
                                       (9, 10, 11), "g2"),
             "a trajectory face must be one of the tetra faces",
             "a non-tetra trajectory face")
expect_error(lambda: ps.trajectory_row("torus", "torus", "square",
                                       (0, 1, 2), "g2"),
             "a trajectory needs two fixtures",
             "a trajectory on one fixture")
expect_error(lambda: ps.trajectory_row("torus", "klein", "square",
                                       (0, 1, 2), "g7"),
             "unknown abstract label name",
             "an unknown abstract label name")

# G8: tampered fixture witness on a fixture-level row
rf = ps.ring_fixture_row("sigma", "torus", "delta")
wrong_witness = (rf.witness[0], (0, 0, 0), rf.witness[2])
assert wrong_witness != rf.witness
tampered = replace(rf, witness=wrong_witness)
assert tampered != rf and not tampered.verifies()
gate("tampered fixture witness (first differing triangle): replay rejects")

# G9: tampered identification record
row_id = ps.phim_ring_row("s2", "torus", "square")
assert row_id.identified_a == (("g1", "g2"),)
tampered = replace(row_id, identified_a=())
assert tampered != row_id and not tampered.verifies()
gate("a suppressed ambient identification record: replay rejects")

# G10: module import-root screen (the frozen convention)
tree = ast.parse(open("apoly/presentation_separation.py").read())
roots = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        roots.update(a.name.split(".")[0] for a in node.names)
    elif isinstance(node, ast.ImportFrom) and node.level == 0:
        roots.add(node.module.split(".")[0])
allowed = {"__future__", "apoly", "dataclasses", "itertools", "typing"}
assert roots <= allowed, roots
gate(f"scope grep: import roots {sorted(roots)} within "
     f"{sorted(allowed)}")

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

print()
print("======================================================================")
print("F  Stability")
print("======================================================================")

assert table.verifies() and ps.separation_table() == table
assert ps.separation_table().verifies()
print("  the whole table rebuilds and replays: every matrix entry, level")
print("  row and trajectory re-measures through the frozen engines --")
print("  Phi_M via the untouched evaluator, products via the crossing")
print("  algebra, trajectories via the guarded move harness and digests.")
print("  Enumeration orders are the frozen conventions (carrier order,")
print("  fixture order, sorted abstract label pairs), so the table is")
print("  canonical and byte-stable across runs.")

print()
print("======================================================================")
print("G  Citations and nonclaims")
print("======================================================================")

print("  CITED, never re-proved here: the frozen Phi_M evaluator and its")
print("  guarded move harness (Work 2-3; certificates + digests, reused"); 
print("  untouched); the Work-2-14 crossing label algebras and carriers")
print("  (re-measured at construction); the Work-2-13 crossing ring behind")
print("  every product; Work-2-15's move-defect context (the trajectories")
print("  re-run the same moves); Poincare duality behind the crossing")
print("  multiplication; the classification of closed surfaces (fixture")
print("  names); the Work-2-14 D2 fact re-measured as Section I content.")
print("  MEASURED here: the 15-entry Phi_M matrix, the 16 separated and")
print("  the agreeing fixture pairs, all 7 adjacent-level rows with")
print("  witnesses, all 6 trajectories with per-fixture payloads and")
print("  verdicts, and every identification record.")
print("  W-roles: W45 (equal-Phi pairs separated by finer data -- this")
print("  table's very shape); W73 (payloads never identified across")
print("  rings; flags keyed by abstract labels only); W75 (a homology")
print("  profile is not a spectrum: the level discipline); W79 (labels")
print("  are parameters); W30 (guards + replayable certificates); W88.")
print("  NONCLAIMS: the three levels are the measured label-layer stack,")
print("  not a claimed-exhaustive hierarchy; no move-invariance (single")
print("  moves, witnessed, never classified); the menu is three abstract")
print("  carriers on the five named fixtures; F_2 only (Z stays deferred,")
print("  repair D2); surfaces only; nothing in dimension 3; the b_1 < 2")
print("  instantiation collapses are recorded, not interpreted; the")
print("  Sigma mirroring is a measured fact on this menu, not a theorem;")
print("  no claim that Phi_M does or does not determine the surface")
print("  beyond the exhibited rows; constructor stance throughout.")

print()
print("======================================================================")
print("exp215 PASS")
print("======================================================================")
print("  the P11 fixture table exists for the K^vee label layer: for each")
print("  adjacent pair of levels one certified pair of carriers agrees at")
print("  the weaker and is separated at the stronger -- equal Phi_M with")
print("  ring-separated ambients (square on Klein vs T^2, and vs S^2),")
print("  carrier-visibly equal rings with distinct triangulations")
print("  (Sigma vs T^2 on every menu carrier) and distinct b_1 (Klein vs")
print("  RP^2 on odd) -- and the trajectories show equal Phi_M under a")
print("  move with different labelled payloads on both convergent")
print("  flavours.  Every constructor is fail-closed; every record")
print("  replays from raw payloads through frozen digests.")

sys.exit(0)
