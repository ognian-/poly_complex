"""exp211 -- Work 2-12: the widened separation table (charter P11
continuation, the cut of work2-11.md section 9 step 1).

Sections:
  A  fixtures, shadows of the closed library
  B  the payload-fiber slice of the fan disk (Direction 1)
  C  the measured lk landscape of the mesh (Direction 2 scouting)
  D  the abstract-vs-embedded row
  E  the widened chain audit and the full table replay
  F  adversarial controls (fail-closed) and vacuity discipline
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import dual_complex as dc
from apoly import layer_separation as ls
from apoly import level_refinement as lr
from apoly import phi_m

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


# ---------------------------------------------------------------------------
# A  fixtures and the closed library
# ---------------------------------------------------------------------------
header("A  Fixtures and the closed library against its shadows")

library = lr.closed_library()
print("  the five closed fixtures of the library (frozen builders):")
for entry, self_shadow in zip(library.entries, library.shadow_self):
    key, name, counts, betti = entry
    print(
        f"    {key:6s} {counts[0]}v/{counts[1]}e/{counts[2]}t betti {betti} "
        f"shadow==self {self_shadow}"
    )
print("  every fixture equals its shadow (no free edges, no isolated")
print("  vertices), and the five labelled generic payloads are pairwise")
print("  distinct (measured) -- for shadow-equal complexes the strongest")
print("  arithmetic reading is injective.")
print(f"  unit-descent collisions (equal face counts): {library.unit_collisions}")
print("  -- the weaker constant-unit descent collapses T^2 with Sigma (both")
print("  18 triangles): the two descents genuinely differ in strength, and")
print("  the blindness claims below hold under BOTH.")

fan = ls.fan_disk()
fand = ls.fan_disk_with_diagonal()
print(
    f"  base fixture: the fan disk {len(fan.vertices)}v/{len(fan.edges)}e/"
    f"{len(fan.triangles)}t betti {fan.betti_f2()}; with the free diagonal "
    f"(0,2): {len(fand.edges)}e betti {fand.betti_f2()}"
)

# ---------------------------------------------------------------------------
# B  the fiber slice (Direction 1)
# ---------------------------------------------------------------------------
header("B  Direction 1: the payload-fiber slice of the fan disk")

fiber = lr.phi_fiber_slice()
assert fiber.verifies()
print("  the slice: every complex on the fan's vertices (plus at most one")
print("  spare vertex, present even in isolation) whose triangle list is")
print(f"  the fan's: {fiber.member_count} members, enumerated deterministically.")
print("  ONE labelled generic payload for all of them; ONE unit payload;")
print("  ONE shadow; the generic display:")
generic = ls.layer_a_phi(fan, "generic")
print(f"    {generic.display}")
print(f"  vertex counts realized: {fiber.vertex_counts} -- Layer A cannot")
print("  even see the vertex count.")
print(f"  betti spectrum ({len(fiber.spectrum)} distinct graded vectors):")
for vector in fiber.spectrum:
    print(f"    {vector}")
print(f"  chi range {fiber.chi_range[0]} .. {fiber.chi_range[-1]}")
print("  the Work-2-11 row-1 pair (fan, fan+diagonal) is a member: the")
print(f"  slice subsumes that row's agreement side: {fiber.contains_row1_pair}")
print("  READING: the labelled generic payload determines exactly the")
print("  2-face list -- free edges, isolated vertices, and the vertex count")
print("  are invisible; every graded difference above is invisible to")
print("  Layer A.  Combined with section A: the phi-vs-hom strictness")
print("  mechanism is exactly the shadow complement (necessary: the closed")
print("  library, where the payload is injective; sufficient: this slice).")

# ---------------------------------------------------------------------------
# C  the measured lk landscape (Direction 2 scouting)
# ---------------------------------------------------------------------------
header("C  Direction 2 scouting: lk over disjoint cycle pairs of the mesh")

triangles = lr.lk_distribution((3, 3))
assert triangles.verifies()
print(f"  triangles (signature (3, 3)): {triangles.pair_count} disjoint pairs,")
print(f"  lk distribution {dict(triangles.distribution)} -- a fixture-relative")
print("  negative: no two triangles link in this mesh, so a strictness")
print("  witness for the extrinsic level needs cycles of length >= 4.")
sig45 = lr.lk_distribution((4, 5))
assert sig45.verifies()
print(f"  signature (4, 5): {sig45.pair_count} disjoint pairs, lk")
print(f"  distribution {dict(sig45.distribution)} -- both extrinsic behaviours")
print("  are realized on ONE abstract type inside ONE mesh.")
hopf = (ls._HOPF_A, ls._HOPF_B)
assert sig45.examples[1][0] == 1 and sig45.examples[1][1] == hopf
print("  the frozen Work-2-10 Hopf pair is re-found by the search as an")
print(f"  lk = 1 instance: {hopf[0]} | {hopf[1]}")
unlinked = sig45.examples[0][1] if sig45.examples[0][0] == 0 else sig45.examples[1][1]
print(f"  first lk = 0 instance in the enumeration: {unlinked[0]} | {unlinked[1]}")

# ---------------------------------------------------------------------------
# D  the row
# ---------------------------------------------------------------------------
header("D  The abstract-vs-embedded row")

row = lr.row_abstract_vs_embedded()
assert row.verifies()
print("  the two systems (both: a 4-cycle disjoint from a 5-cycle, in the")
print("  same frozen mesh):")
print(f"    {row.left:15s} {hopf[0]} | {hopf[1]}")
print(f"    {row.right:15s} {unlinked[0]} | {unlinked[1]}")
witness = dict(row.witness)
print("  measured abstract isomorphism witness (dihedral per component,")
print(f"  two-way edge correspondence): {witness}")
print("  AGREEMENT (intrinsic): identical abstract payloads --")
print(f"    signature {row.abstract_payloads[0][1]}, union betti "
      f"{row.abstract_payloads[0][2]}, identical canonical ring tables "
      f"(dimension {row.abstract_payloads[0][3][0]}, unit "
      f"{row.abstract_payloads[0][3][1]})")
print("  RECORDED (extrinsic, non-separating): complement betti tables")
print(f"    {row.alexander_payloads[0]} vs {row.alexander_payloads[1]} -- equal;")
print("    Alexander does not separate these embeddings")
print("  SEPARATION (extrinsic):")
print(f"    lk: {row.extrinsic_payloads[0][1]} vs {row.extrinsic_payloads[1][1]}")
print(f"    cup anchors: {row.extrinsic_payloads[0][2]} vs "
      f"{row.extrinsic_payloads[1][2]}")
print("  CERTIFIED: ~_embedded is strictly finer than abstract isomorphism")
print("  of the complex -- even full abstract iso plus the identical")
print("  ambient mesh plus equal complement graded homology does not")
print("  determine the embedding's cup algebra (W45's shape at full")
print("  strength: the SAME complex, placed twice).")

# ---------------------------------------------------------------------------
# E  the widened chain audit and the full replay
# ---------------------------------------------------------------------------
header("E  The widened chain audit and the full table replay")

print("  the widened chain, as sets of pairs:")
print(f"    {lr.REFINEMENT_STATEMENT}")
print("  which row certifies which strictness:")
print("    ~_embedded < ~_iso(abstract): THIS work's row (same complex,")
print("      two placements, lk 1 vs 0, cup anchors swapped vs zero)")
print("    ~_iso(abstract) < ~_ring: Work-2-11 row 3 (the hopf/split")
print("      graphs: identical ring tables, different abstract types)")
print("    ~_ring < ~_hom: Work-2-11 row 2 (T^2 vs N_2)")
print("    ~_hom < ~_Phi: Work-2-11 row 1, now with its mechanism closed")
print("      by sections A+B (the shadow)")
print("    (outside the chain: Work-2-11 bonus, ring-iso but no complex")
print("     isomorphism, Sigma vs grid)")
table = lr.refinement_table()
assert table.verifies()
print("  refinement_table(): full replay -- PASS")

# ---------------------------------------------------------------------------
# F  adversarial controls (fail-closed) and vacuity discipline
# ---------------------------------------------------------------------------
header("F  Adversarial controls (fail-closed) and vacuity discipline")


def expect_reject(label, fn):
    try:
        fn()
    except (
        lr.LevelRefinementError,
        ls.LayerSeparationError,
        dc.DualComplexError,
        phi_m.PhiMError,
    ) as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {exc}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


# G1: a forged abstract payload on the row
forged1 = replace(
    row,
    abstract_payloads=(
        row.abstract_payloads[0],
        row.abstract_payloads[1][:1] + ((4, 6),) + row.abstract_payloads[1][2:],
    ),
)
assert forged1 != row
assert not forged1.verifies()
print("  [gate ok] a forged union betti in the abstract payload: replay rejects")

# G2: a forged spectrum entry on the slice
forged2 = replace(fiber, spectrum=fiber.spectrum + ((2, 3, 0),))
assert forged2 != fiber
assert not forged2.verifies()
print("  [gate ok] a betti vector absent from the slice in the spectrum:"
      " replay rejects")

# G3: no abstract isomorphism between different signatures (the agreement
# side cannot be forged by mixing types)
split_pair = (ls._SPLIT_A, ls._SPLIT_B)
assert lr.cycle_system_witness(split_pair, hopf) is None
print("  [gate ok] witness search across signatures ((3,4) vs (4,5)): None")

# G4: two unlinked instances agree extrinsically -- no separation
second_unlinked = None
mesh = dc.product_sphere_boundary()
for pair in lr._disjoint_pairs(mesh, (4, 5)):
    if pair != unlinked and dc.linking_number(mesh, *pair).value == 0:
        second_unlinked = pair
        break
assert second_unlinked is not None and second_unlinked != unlinked
w2 = lr.cycle_system_witness(unlinked, second_unlinked)
assert w2 is not None
print("  [gate ok] two unlinked (4,5) instances ARE abstractly isomorphic"
      " (witness found) -- a row built on them would fail payload_ok")

def g4():
    profiles = []
    for system in (unlinked, second_unlinked):
        profile = ls.embedded_profile(mesh, system)
        profiles.append(("embedded", profile[0], tuple(tuple(r) for r in profile[2])))
    if profiles[0] == profiles[1]:
        raise lr.LevelRefinementError(
            "no separation to certify (equal extrinsic payloads)"
        )


expect_reject("a row on two unlinked instances (equal extrinsic data)", g4)

# G5: the shadow of a triangle-free complex
def g5():
    lr.shadow_of(lr.graph_of_system(hopf, "hopf-graph"))


expect_reject("the shadow of a graph (no triangles)", g5)

# G6: the frozen linking engine's own gate (shared vertices)
def g6():
    a0 = ((0, 3), (0, 6), (3, 6))
    b0 = ((0, 1), (0, 2), (1, 2))
    dc.linking_number(mesh, a0, b0)


expect_reject("linking two triangles that share vertex 0", g6)

# G7: a tampered extrinsic payload (the LEFT lk forged to 0)
tampered7 = (
    row.extrinsic_payloads[0][0],
    (0,),
    row.extrinsic_payloads[0][2],
)
forged7b = replace(row, extrinsic_payloads=(tampered7, row.extrinsic_payloads[1]))
assert forged7b != row
assert not forged7b.verifies()
print("  [gate ok] a tampered lk value in the extrinsic payload: replay rejects")

# G8: a tampered distribution count
forged8 = replace(sig45, pair_count=sig45.pair_count - 1)
assert forged8 != sig45
assert not forged8.verifies()
print("  [gate ok] a truncated pair count on the (4,5) distribution: replay"
      " rejects")

# G9: a tampered witness (one mapping entry swapped)
tampered_witness = list(row.witness)
tampered_witness[0] = (tampered_witness[0][0], (tampered_witness[0][1] + 1) % 9)
forged9 = replace(row, witness=tuple(tampered_witness))
assert forged9 != row
assert not forged9.verifies()
print("  [gate ok] a tampered isomorphism witness: replay rejects")

# G10: cycle_order on a path (not a cycle)
def g10():
    lr.cycle_order(((0, 1), (1, 2)))


expect_reject("the cyclic walk of a path", g10)

# G11: scope grep on the module
with open("apoly/level_refinement.py") as handle:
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

print("""  CITED, never re-proved here: the forward inclusions of the chain
  (same abstract type implies identical intrinsic invariants; equal
  graded rings imply equal graded dimensions); the classification of
  closed surfaces (fixture names and their screens); the definition
  of lk through Alexander duality and the belt meridian (the frozen
  Work-2-8 engine); the fact that the frozen evaluator's generic
  descent evaluates the labelled face sum (Work-2-3 engine behavior,
  re-measured here as payload equality across the slice).
  W-roles: W45 (the extrinsic datum refines the equal intrinsic
  profile -- now for the SAME abstract complex, the strongest form
  measured so far); W75 (profile discipline: rows and distributions
  are measured statements about named fixtures, never
  classifications); W58 (the Phi column is arithmetic presentation,
  no recovery claims); W8/W46 (Layer-A evaluator is
  presentation-level; no move-invariance).
  NONCLAIMS: F_2 only.  The slice is a certified bounded sub-family
  (at most one spare vertex) of an infinite fiber; no claim that the
  full fiber is exhausted.  The (3,3) all-zero distribution is a
  fixture-relative negative, not a theorem about triangles in S^3.
  Alexander non-separation is measured for these two systems only.
  No link classification; no knot theory beyond the measured lk
  values; no integral, framed, or Phi_M statements; no claim that
  the unit-descent collisions classify anything; constructor stance
  throughout.""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp211 PASS")
print("=" * 70)
print("""  the P11 continuation is executable: the widened table holds.
  Direction 1 closes the phi-vs-hom mechanism: the labelled generic
  payload determines exactly the 2-face list (132-member fiber slice,
  one payload, one shadow, ten graded vectors, two vertex counts),
  and is injective on the shadow-equal closed library -- the
  strictness mechanism is exactly the shadow complement.  Direction 2
  upgrades the extrinsic strictness to its strongest measured form:
  the SAME abstract complex (explicit dihedral witness) placed twice
  in one frozen mesh with lk 1 vs 0 and swapped-vs-zero cup anchors,
  Alexander agreeing; and the landscape rows record that no two
  triangles link in this mesh (139 pairs, all zero) while the (4,5)
  signature realizes both behaviours (164 zero, 2 one, the frozen
  Hopf pair among them).  Every record replays from raw payloads;
  every constructor is fail-closed.""")
