"""Work 2-18 experiment: boundary-torus representatives (the P9 tail).

Deterministic, fail-fast.  Sections:
  A  fixtures and screens (the frozen S^3 mesh, the sd^2 flag level)
  B  the coarse first level: the honest degeneracy, measured
  C  the certificate table (four systems)
  D  the frozen-engine cross-check (independent cup route)
  E  adversarial controls (fail-closed) and vacuity discipline
  F  stability (full rebuild, byte-stable records)
  G  citations and nonclaims
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import boundary_torus as bt
from apoly import complement_homology as ch
from apoly import dual_complex as dc

GATES = 0


def gate(text: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {text}")


def header(title: str) -> None:
    print()
    print(title)
    print("=" * 70)


header("A  Fixtures and screens")

three = bt.fixture_mesh()
assert three.is_closed_three_manifold()
assert three.homology_f2() == (1, 0, 0, 1)
print(
    "  the frozen Work-2-8 S^3 fixture (read-only):",
    (len(three.vertices), len(three.edges), len(three.triangles),
     len(three.tetrahedra)),
    "-- closed 3-manifold, betti (1,0,0,1),",
)
print("  S^3 and the Alexander/cup citations are theory facts, never outputs.")
assert dc.linking_number(three, bt.HOPF_CYCLES[0], bt.HOPF_CYCLES[1]).value == 1
assert dc.linking_number(three, bt.SPLIT_CYCLES[0], bt.SPLIT_CYCLES[1]).value == 0
from itertools import combinations

for i, j in combinations(range(3), 2):
    assert dc.linking_number(three, bt.STACK_CYCLES[i], bt.STACK_CYCLES[j]).value == 0
print("  the frozen Work-2-9 systems (hopf lk=1; stack/split lk=0): re-asserted.")

sd1 = ch.sd_mesh(three)
family = sd1.as_family()
model = dc.flag_model_for(family)
flags3 = model.by_length.get(3, ())
flags4 = model.by_length.get(4, ())
counts: dict[tuple[int, ...], int] = {}
for flag4 in flags4:
    for i in range(4):
        face = flag4[:i] + flag4[i + 1 :]
        counts[face] = counts.get(face, 0) + 1
assert all(counts[f3] == 2 for f3 in flags3)
print(
    f"  the sd^2 flag level: {len(flags3)} triangles / {len(flags4)} "
    "tetrahedra; every triangle in exactly two tetrahedra (measured) --"
)
print("  the frontier construction lives here; one level coarser it degenerates.")
gate("the ambient mesh and the sd^2 flag level pass every screen")

header("B  The coarse first level: an honest degeneracy, measured")

coarse_hopf = bt.coarse_frontier_note("hopf-witness", three, bt.HOPF_CYCLES)
coarse_stack = bt.coarse_frontier_note("three-i-loops", three, bt.STACK_CYCLES)
assert coarse_hopf.identical_pairs == ((0, 1),)
assert coarse_hopf.complement_boundary_size == 0
assert coarse_hopf.sizes[0] == coarse_hopf.sizes[1] == 136
print(
    f"  hopf at sd^1: the two coarse frontiers are the SAME set "
    f"({coarse_hopf.sizes[0]} triangles), both tori (chi "
    f"{coarse_hopf.eulers}), and the coarse complement boundary is "
    f"EMPTY ({coarse_hopf.complement_boundary_size}) --"
)
print("  the first-level star swallows everything between the two components.")
assert coarse_stack.eulers == (2, 2, 2)
assert all(size == 100 for size in coarse_stack.sizes)
assert coarse_stack.pairwise_intersections == ((0, 1, 50), (0, 2, 50), (1, 2, 50))
print(
    "  stack at sd^1: the coarse frontiers are 2-SPHERES (chi 2, "
    "100 triangles) that overlap in 50 triangles each --"
)
print("  not boundary tori at all.  Recorded, never repaired: the certificate")
print("  lives one level finer, and this degeneracy motivates it.")
assert coarse_hopf.verifies(three, bt.HOPF_CYCLES)
gate("the coarse-level degeneracy re-measures identically on replay")

header("C  The certificate table")

table = bt.boundary_torus_table()
records = {r.system_name: r for r in table}
for r in table:
    lk = ", ".join(
        f"lk({i},{j})={r.linking[i][j]}"
        for i, j in combinations(range(r.k), 2)
    ) or "(none)"
    print(
        f"  {r.system_name:14s} k={r.k}  {lk}  H^1={r.h1_dim} H_2={r.h2_dim}"
    )
    print(
        f"                 tori {r.torus_sizes} (chi {r.torus_euler}), "
        f"disjoint={r.pairwise_disjoint}, sum-relation={r.sum_relation},"
    )
    print(
        f"                 belts {r.belt_sizes} on-torus={all(r.belt_on_torus)}, "
        f"pairing-identity={r.belt_pairing_identity}, "
        f"rank={r.coordinate_rank}/{r.h2_dim}, ones={r.ones_relation},"
    )
    print(f"                 coordinates {r.coordinates}")
    nonzero = [
        (r_idx, s_idx, t_idx)
        for r_idx in range(r.k)
        for s_idx in range(r.k)
        for t_idx in range(r.k)
        if r.cup_table[r_idx][s_idx][t_idx]
    ]
    print(
        f"                 cup table nonzero entries: {nonzero} -- the "
        f"classical prediction {'MATCHES (fail-closed in the builder)' if r.cup_table == r.predicted_table else '???'}"
    )

hopf = records["hopf-witness"]
assert hopf.cup_table == (((0, 0), (1, 1)), ((1, 1), (0, 0)))
assert hopf.coordinates == ((1,), (1,))
assert hopf.h2_dim == 1 and hopf.coordinate_rank == 1
print("  hopf: <m_0 u m_1, [T_t]> = 1 on BOTH tori = lk -- the Work-2-10")
print("        k=2 anchor, now on explicit representatives; and [T_0] = [T_1]")
print("        (the 'boundary tori are homologous' remark, measured).")
knot = records["single-knot"]
assert knot.h2_dim == 0 and knot.coordinates == ((),)
assert knot.cup_table == (((0,),),)
print("  knot: H_2 = 0, the frontier torus BOUNDS (the kept-tet set is the")
print("        explicit witness chain); the diagonal cup value is the F_2")
print("        blindness (2 lk = 0), recorded, not interpreted.")
stack = records["three-i-loops"]
assert stack.cup_table == tuple(
    tuple(tuple(0 for _ in range(3)) for _ in range(3)) for _ in range(3)
)
assert stack.coordinates == ((1, 0), (0, 1), (1, 1))
assert stack.coordinate_rank == 2 and stack.h2_dim == 2
print("  stack (k=3): the FULL 3x3x3 torus-coordinate cup table is measured")
print("        zero, exactly as the classical formula predicts (all lk = 0);")
print("        the coordinates (1,0),(0,1),(1,1) have rank 2 = k-1 with the")
print("        all-ones combination zero -- T_2 is homologous to T_0 + T_1.")
split = records["zero-pair"]
assert split.coordinates == ((1,), (1,)) and split.h2_dim == 1
assert split.cup_table == tuple(
    tuple(tuple(0 for _ in range(2)) for _ in range(2)) for _ in range(2)
)
print("  split vs hopf: IDENTICAL coordinate structure, DIFFERENT cup tables")
print("        -- the linking data enters the cup, not the homology classes.")
gate("all four records measured; every fail-closed screen passed in-builder")

header("D  The frozen-engine cross-check (an independent cup route)")

carriers = tuple(
    dc.subdivided_cycle(c, three.as_family()) for c in bt.HOPF_CYCLES
)
system = ch.system_from_cycles("hopf-witness", carriers, sd1)
for t in (0, 1):
    torus = bt.frontier_torus(sd1, system, t)
    frozen = ch.cup_values_on_cycle(sd1, system, torus.triangles)
    measured = tuple(
        tuple(hopf.cup_table[r][s][t] for s in range(hopf.k))
        for r in range(hopf.k)
    )
    assert frozen == measured
print("  the frozen complement_homology.cup_values_on_cycle (own meridian")
print("  solve, own screens) reproduces the module's engine on BOTH hopf")
print("  tori: the direct table, the closure screen and the values agree.")
gate("the frozen cup engine matches the module's engine on both hopf tori")

header("E  Adversarial controls (fail-closed) and vacuity discipline")

# tampered cup entry
bad_cup = replace(
    hopf, cup_table=(((0, 0), (1, 1)), ((1, 1), (0, 1)))
)
assert bad_cup != hopf
assert not bad_cup.verifies(three, bt.HOPF_CYCLES)
gate("tampered cup entry (a t-column flipped): replay rejects")

# tampered predicted entry
bad_pred = replace(
    hopf, predicted_table=(((0, 0), (1, 1)), ((1, 1), (1, 0)))
)
assert bad_pred != hopf
assert not bad_pred.verifies(three, bt.HOPF_CYCLES)
gate("tampered predicted table: replay rejects (it is re-derived)")

# tampered linking payload
bad_lk = replace(hopf, linking=((0, 0), (0, 0)))
assert bad_lk != hopf
assert not bad_lk.verifies(three, bt.HOPF_CYCLES)
gate("tampered linking matrix (lk zeroed): replay rejects")

# tampered coordinates
bad_coords = replace(stack, coordinates=((1, 0), (0, 1), (1, 0)))
assert bad_coords != stack
assert not bad_coords.verifies(three, bt.STACK_CYCLES)
gate("tampered torus coordinates: replay rejects")

# a tampered frontier torus: adding one complement triangle breaks the screen
torus0 = bt.frontier_torus(sd1, system, 0)
extra = next(
    f3
    for f3 in model.by_length.get(3, ())
    if f3 not in torus0.triangles
    and not (set(f3) & set(family.index_of(s) for s in system.forbidden_simplices()))
)
try:
    bt.FrontierTorus(
        system_name=torus0.system_name,
        component=0,
        triangles=torus0.triangles | {extra},
        star_tet_count=torus0.star_tet_count,
        vertex_count=torus0.vertex_count + 1,
        face_count=torus0.face_count + 3,
        euler=torus0.euler + 1,
    )
    raise AssertionError("the tampered torus was accepted")
except bt.BoundaryTorusError:
    pass
gate("a forged frontier (one triangle added): the closed-surface screen rejects")

# an out-of-range component
try:
    bt.frontier_torus(sd1, system, 5)
    raise AssertionError("an unknown component index was accepted")
except bt.BoundaryTorusError as exc:
    print(f"  an unknown component index: raised -> {type(exc).__name__}: {exc}")
gate("an unknown component index raises (fail-closed)")

# a tampered coarse note
bad_coarse = replace(coarse_hopf, complement_boundary_size=1)
assert bad_coarse != coarse_hopf
assert not bad_coarse.verifies(three, bt.HOPF_CYCLES)
gate("tampered coarse-level payload: replay rejects")

# vacuity: the honest objects carry nonzero content
assert any(
    hopf.cup_table[r][s][t] for r in range(2) for s in range(2) for t in range(2)
)
assert hopf.coordinates[0] == (1,)
assert stack.coordinate_rank == 2
assert coarse_hopf.identical_pairs
gate("vacuity: hopf cup nonzero, coordinates nonzero, stack rank 2")

# the scope grep: the module's import roots
tree = ast.parse(open("apoly/boundary_torus.py").read())
roots = sorted(
    {
        node.module if isinstance(node, ast.ImportFrom) else ""
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    }
    - {""}
)
assert set(roots) <= {"__future__", "apoly", "dataclasses", "itertools", "typing"}
print(f"  scope grep: import roots {roots} within the sanctioned set")
gate("scope grep: the module's import roots are sanctioned")

print(
    "  vacuity: every tamper above was asserted to differ from the honest\n"
    "           object before its rejection was counted (Work-2-3 R1)."
)

header("F  Stability")

fresh = bt.boundary_torus_table()
assert fresh == table
print("  the whole table rebuilds: every record re-measures (frontiers,")
print("  screens, frozen meridian solves, cup tables, coordinates) and the")
print("  records compare equal -- deterministic and replay-stable.")
gate("full rebuild: byte-stable records across runs")

header("G  Citations and nonclaims")

print(
    """  CITED, never re-proved here: the classical boundary-torus cup
  formula <m_r u m_s, [T_t]> = delta_rt lk_st + delta_st lk_rt
  (the Work-2-10 k=2 anchor in its general form, from the standard
  exterior computation); Alexander duality (the h1 = k and h2 = k-1
  screens); the classification of closed surfaces (torus = closed
  surface with chi 0); S^3 and the Work-2-8/2-9 fixture facts.
  MEASURED here: the frontier tori (sizes, chi, disjointness, carrier
  avoidance, the sum relation with the explicit kept-tet witness),
  the belt welds, the full torus-coordinate cup tables on four
  systems (including the 3x3x3 stack table), the coordinate matrices
  with rank k-1 and the ones-kernel, and the coarse-level degeneracy.
  W-roles: W30 (replayable certificates -- every verifies() replays
  the whole measurement); W57 (linking as exact measured pairings).
  NONCLAIMS: the classical formula is a citation, not a theorem of
  this corpus; F_2 only; four systems on one mesh (no k >= 4, no
  other links, no classification of when the coarse level degenerates
  -- two instances measured, nothing generalized); no longitudes, no
  Seifert surfaces, no framings (the F_2 diagonal blindness stays
  recorded); nothing in dimension 3 beyond this mesh; the sd^2 level
  is a measured adequate level for THIS menu, not a general-position
  claim; constructor stance throughout."""
)

header(f"exp217 PASS ({GATES} gates)")
print(
    """  the boundary-torus representatives exist at sd^2: genuine tori,
  inside the complement, disjoint, welded to the frozen belts, and
  carrying the full classical cup table -- lk on the off-diagonal for
  hopf (both tori, homologous), zero everywhere for the k=3 stack
  exactly as predicted, with rank-(k-1) coordinate matrices whose
  all-ones combination is the zero class, and the unknot's frontier
  bounding with an explicit witness.  Every constructor is
  fail-closed; every record replays; the coarse level's degeneracy
  is recorded honestly as the motivation."""
)
