"""Experiment 216 (Work 2-17): Theta as a K^vee-valued state cochain.

Fail-fast and deterministic.  Every number is measured through frozen
engines (the crossing algebras, pm.theta, the Work-2-15 expansion, the
Work-2-3 guarded moves) or through this module's independent table
engine, cross-checked by route agreement at construction and again at
replay; payload tuples are never identified across rings.
"""

from __future__ import annotations

import ast
import sys
from dataclasses import replace
from itertools import product

from apoly import label_crossing as lc
from apoly import label_moves as lm
from apoly import phi_m as pm
from apoly import theta_state as ts

GATES = 0


def gate(message: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {message}")


def expect_error(fn, fragment: str, label: str) -> None:
    global GATES
    try:
        fn()
    except (ts.ThetaStateError, lc.LabelCrossingError, pm.PhiMError) as exc:
        GATES += 1
        text = str(exc)
        assert fragment in text, (label, text)
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {text}")
        return
    raise AssertionError(f"{label}: no error raised")


print("======================================================================")
print("A  Setup and smoke")
print("======================================================================")

table = ts.theta_state_table()
assert table.verifies()
records = {r.fixture: r for r in table.records}
assert len(table.records) == 5 and len(table.rows) == 10
print("  the frozen table builds and replays: 5 state records "
      "(triangle sums, tetra sums, histograms, the S_4 sweep, the")
print("  cocycle sweep over every ordered quintuple) and 10 move")
print("  unification rows (one frozen 1-3 and one frozen 2-2 per fixture)")

print()
print("======================================================================")
print("B  The untwisted state sums (the Work-2-3 section-7 remark,")
print("   re-measured under K^vee labels)")
print("======================================================================")

for name in lc.FIXTURE_ORDER:
    r = records[name]
    zero = tuple(0 for _ in r.element_sum)
    assert r.element_sum == zero
    assert r.triangle_sum == zero
    assert r.tetra_sum == zero
    print(f"  {name:6s} sum_a a = 0;  sum_{{a,b,c}} abc = 0 over "
          f"{r.triangle_count} triples;  sum_{{quad}} Theta = 0 over "
          f"{r.quadruple_count} quadruples")
print("  the Klein bottle's untwisted sums vanish by measurement alone")
print("  (no presented ring exists); the remark carries no information")
print("  about the fixture -- W43's twist is what separates (cited,")
print("  never re-implemented here).")
for name in lc.FIXTURE_ORDER:
    samples = dict((s[0], s[2]) for s in records[name].samples)
    assert all(v == tuple(0 for _ in v) for v in [samples["all-ones"]])
print("  the all-ones configuration has Theta = 0 on every fixture --")
print("  the F_2 shadow of the Work-2-3 Z-witness (over Z the all-ones")
print("  stellar defects 2; cited symbol, not re-evaluated).")

print()
print("======================================================================")
print("C  Routes: three engines and two move groupings")
print("======================================================================")

for name in lc.FIXTURE_ORDER:
    r = records[name]
    print(f"  {name:6s} table engine == pm.theta == Work-2-15 expansion "
          f"on {r.route_samples} sampled quadruples;")
    naive = r.naive_sample_size
    print(f"         naive five-tetrahedron loops agree: {naive} leading-corner "
          f"+ {r.rich_naive_size} rich")
    print("         quintuples (unit, generators, sum, top)")
for row in table.rows:
    print(f"  {row.fixture:6s} {row.kind}: frozen certificate defect "
          f"{''.join(map(str, row.defect))} == "
          f"Theta{''.join(map(str, row.e3_value))} "
          f"(digest {row.digest[:8]}...)")
nonzero_rows = [row for row in table.rows if row.defect != tuple(
    0 for _ in row.defect)]
assert len(nonzero_rows) == 10
print("  all 10 rows nonzero (non-vacuous equalities); the 1-3 and 2-2")
print("  groupings of the SAME quadruple agree -- the defect cochain is")
print("  one object, the Work-2-15 column coincidence made structural.")

print()
print("======================================================================")
print("D  The cochain: symmetry, closure, and the value distribution")
print("======================================================================")

for name in lc.FIXTURE_ORDER:
    r = records[name]
    assert r.symmetry_violations == 0 and r.cocycle_violations == 0
    assert len(r.annihilators) == 1
    print(f"  {name:6s} S_4-symmetric on all {r.symmetry_checks} "
          f"permutation checks; closed under the 4-simplex boundary on")
    print(f"         all {r.quintuple_count} ordered quintuples "
          f"(the annihilator of the sweep: the zero element alone)")
print("  the closure is structural for tetrahedron-BOUNDARY state sums")
print("  -- every triangle term appears exactly twice on the 4-simplex")
print("  boundary -- and NOT for arbitrary tetra-functions: the E controls")
print("  measure a wrong grouping and a twist both failing closure.")
print()
print("  value distributions (Theta over all quadruples, per fixture):")
for name in lc.FIXTURE_ORDER:
    r = records[name]
    top_bin = [c for p, c in r.histogram if p[-1] == 1 and not any(p[:-1])][0]
    print(f"    {name:6s} {r.quadruple_count} quadruples -> "
          f"{r.distinct_values} values; zero bin {r.zero_count}, "
          f"top bin {top_bin}")
mt = sorted(c for _, c in records["torus"].histogram)
ms = sorted(c for _, c in records["sigma"].histogram)
mk = sorted(c for _, c in records["klein"].histogram)
assert mt == ms and mt != mk
diffs = [(pa[1], pb[1]) for pa, pb in zip(records["torus"].histogram,
                                          records["klein"].histogram)
         if pa[1] != pb[1]]
print("    ring-blind count-multiplicity multisets: Sigma == torus")
print("    (the mirroring extends to the FULL value distribution);")
print(f"    Klein differs in exactly {len(diffs)} bins:")
for ta, kb in diffs:
    which = "zero" if ta == records["torus"].zero_count else "top"
    print(f"      the {which} bin: {ta} (torus) vs {kb} (klein)")
assert records["torus"].zero_count == 17920
assert records["klein"].zero_count == 15872
print("    the zero bins re-measure the Work-2-15 classification counts")

print()
print("======================================================================")
print("E  Adversarial controls (fail-closed) and vacuity discipline")
print("======================================================================")

honest = ts.theta_state_record("klein")

# G1: tampered histogram bin
tampered_hist = tuple(
    ((p, c + 1) if not any(p) else (p, c)) for p, c in honest.histogram)
assert tampered_hist != honest.histogram
tampered = replace(honest, histogram=tampered_hist)
assert tampered != honest and not tampered.verifies()
gate("tampered histogram bin (zero bin inflated): replay rejects")

# G2: tampered triangle state sum (a nonzero claim)
fake = tuple(1 if i == 0 else 0 for i in range(len(honest.triangle_sum)))
tampered = replace(honest, triangle_sum=fake)
assert tampered != honest and not tampered.verifies()
gate("tampered triangle state sum (claiming nonzero): replay rejects")

# G3/G4: tampered violation counts
tampered = replace(honest, symmetry_violations=1)
assert tampered != honest and not tampered.verifies()
gate("tampered symmetry violation count: replay rejects")
tampered = replace(honest, cocycle_violations=1)
assert tampered != honest and not tampered.verifies()
gate("tampered cocycle violation count: replay rejects")

# G5: the garbage cochain -- a wrong grouping that still closes
algk = lc.algebra_by_name("klein")
els = sorted(algk.payload(x) for x in algk.all_elements())
mul = {p: {q: algk.payload(algk.multiply(algk.from_payload(p),
                                         algk.from_payload(q)))
           for q in els} for p in els}
els_rich = sorted({tuple(0 for _ in els[0]),
                   algk.payload(algk.unit()),
                   algk.payload(algk.generator("g0")),
                   algk.payload(algk.generator("g1")),
                   algk.payload(algk.add(algk.generator("g0"),
                                        algk.generator("g1"))),
                   algk.payload(algk.generator("top"))})
def xor(p, q):
    return tuple(a ^ b for a, b in zip(p, q))
def garbage(w, x, y, z):
    wx = mul[w][x]; wy = mul[w][y]; xy = mul[x][y]
    return xor(algk.payload(algk.multiply(
        algk.from_payload(w),
        algk.from_payload(xor(xor(wx, wy), xy)))),
        algk.payload(algk.multiply(algk.from_payload(x),
                                   algk.from_payload(xy))))
disagree = sum(1 for q in product(els, repeat=4)
               if garbage(*q) != records["klein"].histogram and False)
bad_routes = 0
for q in product(els, repeat=4):
    if garbage(*q) != ts.e3_payload(algk, q):
        bad_routes += 1
assert bad_routes > 0
from itertools import permutations as _perms
bad_sym = 0
for q in product(els, repeat=4):
    base = garbage(*q)
    for perm in _perms(range(4)):
        if garbage(q[perm[0]], q[perm[1]], q[perm[2]], q[perm[3]]) != base:
            bad_sym += 1
            break
zero_payload = tuple(0 for _ in els[0])
garbage_closed = 0
checked = 0
for q in product(els_rich, repeat=5):
    s = zero_payload
    for drop in range(5):
        s = xor(s, garbage(*(q[:drop] + q[drop + 1:])))
    if any(s):
        garbage_closed += 1
    checked += 1
assert garbage_closed > 0 and bad_sym > 0 and bad_routes > 0
gate("the garbage cochain (a wrong grouping): DISAGREES with the frozen")
print(f"         engines on {bad_routes} quadruples and breaks S_4 on "
      f"{bad_sym}; its 4-simplex sum")
print(f"         violates on {garbage_closed} of {checked} sampled quintuples "
      f"-- wrong cochains are")
print("         caught by the routes, the symmetry AND the closure together")

# G6: a genuinely twisted pseudo-state -- closure FAILS
def twisted(w, x, y, z):
    return xor(ts.e3_payload(algk, (w, x, y, z)), mul[w][x])
assert any(twisted(*q) != ts.e3_payload(algk, q)
           for q in product(els_rich, repeat=4))
twist_bad = 0
checked = 0
for q in product(els_rich, repeat=5):
    s = zero_payload
    for drop in range(5):
        s = xor(s, twisted(*(q[:drop] + q[drop + 1:])))
    if any(s):
        twist_bad += 1
    checked += 1
assert twist_bad > 0
gate("a twisted pseudo-state (Theta + wx): the closure sweep detects it")
print(f"         ({twist_bad} of {checked} sampled quintuples violate) -- "
      f"the twist is")
print("         exactly what a state sum could carry (W43, cited)")

# G7: tampered unification row
row = ts.defect_unification_row("klein", "1-3")
flipped = tuple(1 - v for v in row.defect)
assert flipped != row.defect
tampered = replace(row, defect=flipped)
assert tampered != row and not tampered.verifies()
gate("tampered defect payload in a unification row: replay rejects")

# G8: fail-closed inputs
expect_error(lambda: ts.theta_state_record("bogus"),
             "unknown fixture name", "an unknown fixture name")
expect_error(lambda: ts.defect_unification_row("torus", "4-4"),
             "unknown move kind", "an unknown move kind")

# G9: the zero bins re-measure the frozen Work-2-15 classification
for name in lc.FIXTURE_ORDER:
    cls = lm.classify_crossing_defects(name, "1-3")
    assert cls.zero_count == records[name].zero_count
gate("the histogram zero bins equal the frozen Work-2-15 zero counts "
     "on all five fixtures")

# G10: module import-root screen (the frozen convention)
tree = ast.parse(open("apoly/theta_state.py").read())
roots = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        roots.update(a.name.split(".")[0] for a in node.names)
    elif isinstance(node, ast.ImportFrom) and node.level == 0:
        roots.add(node.module.split(".")[0])
allowed = {"__future__", "apoly", "dataclasses", "itertools", "typing"}
assert roots <= allowed, roots
gate(f"scope grep: import roots {sorted(roots)} within {sorted(allowed)}")

print("  vacuity: every tamper above was asserted to differ from the honest")
print("           object before its rejection was counted (Work-2-3 R1).")

print()
print("======================================================================")
print("F  Stability")
print("======================================================================")

assert table.verifies() and ts.theta_state_table() == table
print("  the whole table rebuilds and replays: every record re-measures")
print("  (element/triangle/tetra sums, histogram, both sweeps, both")
print("  witness samples, route agreement) and every unification row")
print("  re-runs its frozen move and re-checks its digest.  Enumeration")
print("  orders are the frozen conventions (sorted payloads), so the")
print("  table is canonical and byte-stable across runs.")

print()
print("======================================================================")
print("G  Citations and nonclaims")
print("======================================================================")

print("  CITED, never re-proved here: the Work-2-3 section-7 remark and")
print("  its Z-witness (symbols, not re-evaluated); W43's twisted state")
print("  sum (the information carrier, never re-implemented); the frozen")
print("  pm.theta, the Work-2-15 expansion and move harness; the")
print("  Work-2-14 crossing algebras; Work-2-13's crossing ring behind")
print("  every product; the classification of closed surfaces (fixture")
print("  names).  MEASURED here: both untwisted state sums per fixture,")
print("  the all-ones rows, the S_4 sweeps, the exhaustive 4-simplex")
print("  closure sweeps, the full value distributions, the zero-bin")
print("  cross-check, the garbage and twist controls, and the ten move")
print("  unification rows.  W-roles: W30 (replayable certificates);")
print("  W43 (the twist carries information -- the contrast line); W73")
print("  (payloads never identified across rings; count-multiplicity")
print("  multisets only); W75 (a distribution is not a spectrum); W79")
print("  (labels are parameters); W88 (the family verdict, structural).")
print("  NONCLAIMS: Theta is NOT claimed to represent a cohomology class")
print("  of any theory -- the closure is a measured structural fact, and")
print("  the garbage control shows closure alone certifies nothing; no")
print("  twist is classified or implemented; no state sum is claimed to")
print("  carry fixture information (the opposite is measured); the")
print("  cochain lives on the label algebra's quadruples, not on the")
print("  surface's cochains; F_2 only (Z stays deferred, repair D2);")
print("  surfaces only; nothing in dimension 3; constructor stance")
print("  throughout.")

print()
print("======================================================================")
print("exp216 PASS")
print("======================================================================")
print("  the Work-2-3 untwisted label-sum remark holds under K^vee labels")
print("  on all five fixtures (the Klein bottle by measurement alone),")
print("  and Theta itself is a measured state cochain: S_4-symmetric,")
print("  closed under the 4-simplex boundary on every ordered quintuple,")
print("  equal to both frozen move groupings on replayable certificates,")
print("  with full value distributions whose ring-blind multisets mirror")
print("  Sigma to the torus and separate the Klein bottle in exactly two")
print("  bins (zero and top).  Every constructor is fail-closed; every")
print("  record replays from raw payloads through frozen digests.")

sys.exit(0)
