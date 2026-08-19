"""exp209 -- Work 2-10: the Alexander table, meridian systems, and the
cup algebra of multi-component complements (charter P9 continuation).

Sections:
  A  fixtures and screens (mesh systems, the sd-mesh core systems, the
     sd^2 Heegaard torus)
  B  complements: f-vectors and measured homology
  C  the Alexander table: cited prediction vs measurement, all systems
  D  meridian systems: belts, the belt-dual identity, the carrier
     vacuity
  E  the cup algebra: the classical k = 2 anchors, the predicted-zero
     instances, the Heegaard-core weld (canonical basis, the torus
     value, the restriction route)
  F  fail-closed gates (forgeries) and vacuity discipline
  G  citations and nonclaims

Deterministic; fail-fast; no prior module is modified.
"""

from __future__ import annotations

import ast
from dataclasses import replace

from apoly import complement_homology as ch
from apoly import dual_complex as dc
from apoly.dual_complex import DualComplexError
from apoly.complement_homology import ComplementHomologyError

SEP = "=" * 70


def header(title: str) -> None:
    print(f"\n{SEP}\n{title}\n{SEP}")


# ---------------------------------------------------------------------------
# A  fixtures and screens
# ---------------------------------------------------------------------------
header("A  Fixtures and screens")

three = dc.product_sphere_boundary()
assert three.is_closed_three_manifold()
print("  base mesh (Work-2-8 fixture, read-only):",
      len(three.vertices), len(three.edges), len(three.triangles),
      len(three.tetrahedra), "closed:", three.is_closed_three_manifold())

# the Work-2-8 Hopf witness pair (lk = 1, vertex-disjoint, from the
# measured linking table of exp207 -- cited, not re-searched here)
A = ((0, 2), (0, 4), (2, 8), (4, 8))
B = ((1, 5), (1, 7), (3, 5), (3, 6), (6, 7))
a0 = ((0, 3), (0, 6), (3, 6))
a1 = ((1, 4), (1, 7), (4, 7))
a2 = ((2, 5), (2, 8), (5, 8))

# deterministic search: a linking-zero partner for a0 (first hit)
candidate = None
for cycle in dc.simple_cycles(three, max_length=6):
    verts = {v for e in cycle for v in e}
    if verts & {v for e in a0 for v in e} or cycle == a0:
        continue
    if dc.linking_number(three, a0, cycle).value == 0:
        candidate = cycle
        break
Z0 = candidate
assert Z0 is not None
print(
    "  the linking-zero partner for the i-loop at j = 0 (first hit of a"
    " deterministic search):",
    Z0,
)

systems = {
    "hopf": ch.system_from_cycles("hopf-witness", (A, B), three),
    "knot": ch.system_from_cycles("single-knot", (A,), three),
    "stack": ch.system_from_cycles("three-i-loops", (a0, a1, a2), three),
    "split": ch.system_from_cycles("zero-pair", (a0, Z0), three),
}
for name, system in systems.items():
    print(f"    {name:6s}: k = {system.declared_components}, measured "
          f"components = {system.measured_components()}, H(A) = "
          f"{system.homology_of_system()}, screens ok")

# the sd-mesh systems (Work-2-9 carriers)
sd3 = ch.sd_mesh(three)
core_system, sigma_indices = ch.core_pair_system(sd3)
from apoly import heegaard_data

split = heegaard_data.heegaard_splitting()
fam1 = three.as_family()
a_sd = dc.subdivided_cycle(split.loop_of("i", 0), fam1)
core3_system = ch.system_from_cycles(
    "cores-plus-a", (core_system.cycles[0], core_system.cycles[1], a_sd), sd3
)
torus = ch.sigma_torus_cycle(sd3, sigma_indices)
print(f"  sd mesh: {len(sd3.vertices)}v/{len(sd3.edges)}e/"
      f"{len(sd3.triangles)}t/{len(sd3.tetrahedra)}tet, closed:",
      sd3.is_closed_three_manifold())
print(f"    core pair system: k = 2 (the Work-2-9 Heegaard cores), "
      f"measured components = {core_system.measured_components()}")
print(f"    cores-plus-a system: k = 3 (cores + the on-torus a-cycle), "
      f"measured components = {core3_system.measured_components()}")
print(f"    the sd^2 Heegaard torus: {len(torus.triangles)} triangles, "
      "closed (every 2-face in exactly two), carriers disjoint from cores")

all_systems = dict(systems)
all_systems["cores"] = core_system
all_systems["cores3"] = core3_system
mesh_of = dict.fromkeys(systems, three)
mesh_of["cores"] = sd3
mesh_of["cores3"] = sd3

# ---------------------------------------------------------------------------
# B  complements: f-vectors and measured homology
# ---------------------------------------------------------------------------
header("B  Complements: f-vectors and measured homology")

complements = {}
for name, system in all_systems.items():
    comp = ch.complement_of_system(mesh_of[name], system)
    complements[name] = comp
    f = comp.f_vector()
    print(f"  {name:7s}: kept f-vector {f[0]}v/{f[1]}e/{f[2]}t/{f[3]}tet"
          f"  (one barycentric level finer than the mesh)")

# ---------------------------------------------------------------------------
# C  the Alexander table
# ---------------------------------------------------------------------------
header("C  The Alexander table: cited prediction vs measurement")

records = {}
for name, system in all_systems.items():
    rec = ch.alexander_record(mesh_of[name], system)
    records[name] = rec
    pred = rec.predicted_reduced
    meas = rec.measured_betti
    reduced_meas = (meas[0] - 1, meas[1], meas[2])
    assert reduced_meas == pred, (name, reduced_meas, pred)
    assert meas[3] == 0
    print(f"  {name:7s}: k = {rec.k}; predicted reduced table {pred} -- "
          f"measured betti {meas} -> reduced {reduced_meas}  MATCH")
print("  the prediction is assembled from CITED Alexander duality "
      "(H~_i = H~^(2-i)(A),\n  never re-proved) with measured inputs "
      "H^1(A) = k and H~^0(A) = k - 1; H_3 = 0 measured in every\n  "
      "instance (the complement is a compact complex with boundary; the\n  "
      "standard reason is cited, not re-proved).")

# ---------------------------------------------------------------------------
# D  meridian systems
# ---------------------------------------------------------------------------
header("D  Meridian systems: belts, the belt-dual identity, vacuity")

meridians = {}
for name, system in all_systems.items():
    ms = ch.meridian_system(mesh_of[name], system)
    meridians[name] = ms
    sizes = [len(b) for b in ms.belts]
    print(f"  {name:7s}: belts {sizes} edges, pairing m_s x belt_t = "
          f"{ms.pairing} (identity), dim H^1 = {ms.h1_dim} = k")
for name in all_systems:
    ms = meridians[name]
    vac = ch.component_carrier_pairings(mesh_of[name], all_systems[name], ms)
    assert all(v == 0 for row in vac for v in row)
print("  vacuity, measured: <m_t, sd(r)> = 0 for every pair -- the\n"
      "  components' subdivided carriers are entirely forbidden, so in a\n"
      "  multi-component complement the system is characterized ON BELTS.\n"
      "  The complement remembers the components through their meridian\n"
      "  classes; that IS the Alexander-duality content, made concrete.")

# ---------------------------------------------------------------------------
# E  the cup algebra
# ---------------------------------------------------------------------------
header("E  The cup algebra: anchors, predicted-zero instances, the weld")

cups = {}
for name in ("hopf", "knot", "stack", "split"):
    cup = ch.cup_pairing(three, systems[name])
    cups[name] = cup
    assert cup.representative_stable
    print(f"  {name:7s}: cup matrix over the canonical H_2 basis "
          f"(size {cup.basis_size}):")
    for row in cup.entries:
        print("           ", row)

lk_hopf = dc.linking_number(three, A, B).value
lk_zero = dc.linking_number(three, a0, Z0).value
assert cups["hopf"].entries == (((0,), (1,)), ((1,), (0,)))
assert cups["split"].entries == (((0,), (0,)), ((0,), (0,)))
assert cups["knot"].basis_size == 0
assert cups["stack"].entries == tuple(
    tuple((0, 0) for _ in range(3)) for _ in range(3)
)
print(f"  the k = 2 classical anchor (cited: <m_1 u m_2, [F]> = lk on the\n"
      f"  unique H_2 generator): hopf {cups['hopf'].entries[0][1][0]} = lk = "
      f"{lk_hopf}; split 0 = lk = {lk_zero}.")
print("  the knot instance: H_2 = 0, the cup has nothing to evaluate on --\n"
      "  the F_2 framing blindness in its smallest form (the diagonal is\n"
      "  unmeasurable, recorded, not interpreted).")
print("  the stack instance: all pairwise lk = 0, so the classical formula\n"
      "  (entry = delta_sr lk_tr + delta_tr lk_sr in boundary-torus\n"
      "  coordinates) predicts the ZERO class -- basis-independent -- and\n"
      "  the measured matrix is zero on every canonical basis vector.")

# the Heegaard-core weld at sd^2
cup_cores = ch.cup_pairing(sd3, core_system)
assert cup_cores.representative_stable
torus_values = ch.cup_values_on_cycle(sd3, core_system, torus.triangles)
row_a, row_b = ch.restriction_pairings(three, sd3, core_system, torus)
lk_cores = dc.linking_number(sd3, core_system.cycles[0], core_system.cycles[1]).value
assert torus_values == ((0, 1), (1, 0))
assert (row_a, row_b) == ((1, 0), (0, 1)) and lk_cores == 1
print(f"  the weld (sd^2): canonical H_2 basis size {cup_cores.basis_size};")
for row in cup_cores.entries:
    print("           ", row)
print(f"  cup on the sd^2 Heegaard torus [Sigma~] = {torus_values} -- the\n"
      f"  anchor value 1 = lk(core+, core-) = {lk_cores}; the torus IS the\n"
      "  H_2 generator here (nonzero pairing, measured).")
print(f"  the restriction route (independent): <m_+, a2> = {row_a[0]}, "
      f"<m_+, b2> = {row_b[0]}, <m_-, a2> = {row_a[1]}, "
      f"<m_-, b2> = {row_b[1]} --\n  exactly the Work-2-9 measured "
      "linking law lk(x, core_s) = omega(x, y_s), now read as the\n"
      "  meridian system's pairings with the torus loops.")

# ---------------------------------------------------------------------------
# F  fail-closed gates and vacuity discipline
# ---------------------------------------------------------------------------
header("F  Adversarial controls (fail-closed) and vacuity discipline")


def expect_reject(label, fn):
    try:
        fn()
    except (ComplementHomologyError, DualComplexError) as exc:
        print(f"  [gate ok] {label}: raised -> {type(exc).__name__}: {exc}")
        return
    raise AssertionError(f"gate failed: {label} was accepted")


# G1: a declared component count different from the measured one
def g1():
    ch.CycleSystem(
        name="forged-k", cycles=systems["hopf"].cycles, declared_components=3
    )


expect_reject("a k = 2 system declared as k = 3", g1)

# G2: two components bridged by a path (the union graph merges)
def g2():
    bridged = list(systems["stack"].cycles)
    bridged[0] = tuple(sorted(set(bridged[0]) | {(0, 1), (1, 4)}))
    ch.CycleSystem(name="bridged", cycles=tuple(bridged), declared_components=3)


expect_reject("two stack components bridged by edges", g2)

# G3: a forged Alexander record (betti row tampered)
forged_rec = replace(records["hopf"], measured_betti=(1, 2, 0, 0))
assert forged_rec != records["hopf"]
assert not forged_rec.verifies(three, systems["hopf"])
print("  [gate ok] a forged betti row (H_2 = 0 claimed): replay rejects")

# G4: a tampered meridian support (one kept edge flipped)
ms = meridians["hopf"]
comp = complements["hopf"]
flipped = set(ms.cocycles[0])
edge = min(set(comp.kept_by_length[1]) - flipped)
flipped.symmetric_difference_update({edge})
tampered_ms = replace(
    ms, cocycles=(frozenset(flipped),) + ms.cocycles[1:]
)
assert tampered_ms != ms
assert not tampered_ms.verifies(three, systems["hopf"])
print("  [gate ok] a tampered meridian support (one edge flipped): "
      "replay rejects (the re-solved system differs)")

# G5: a non-cocycle 'meridian' (support not in ker delta^1)
positions = comp._position_maps()[1]
flipped_positions = {positions[e] for e in flipped}
assert not any(flipped_positions == set(v) for v in comp.cocycle_kernel())
print("  [gate ok] the tampered support is not a cocycle (not in "
      "ker delta^1): detected directly")

# G6: a forged cup anchor
forged_cup = replace(cups["hopf"], entries=(((0,), (0,)), ((0,), (0,))))
assert forged_cup != cups["hopf"]
assert not forged_cup.verifies(three, systems["hopf"])
print("  [gate ok] a forged cup anchor (the 1s zeroed out): replay rejects")

# G7: a torn torus payload
def g7():
    torn = set(torus.triangles)
    torn.discard(max(torn))
    ch.SigmaTorusCycle(triangles=frozenset(torn))


expect_reject("the torus with one triangle removed", g7)

# G8: a cycle outside the complement offered to the cup evaluation
def g8():
    fam2 = sd3.as_family()
    outside = set(torus.triangles)
    outside.add(tuple(sorted((fam2.index_of((0,)), fam2.index_of((0, 1))))))
    ch.cup_values_on_cycle(sd3, core_system, outside)


expect_reject("a torus-plus-forbidden-triangle payload", g8)

# G9: components sharing a vertex
def g9():
    b0 = ((0, 1), (0, 2), (1, 2))  # the j-loop at i = 0: meets a0 at vertex 0
    ch.system_from_cycles("shared", (a0, b0), three)


expect_reject("two components sharing a vertex (the a0/b0 loops meet at vertex 0)", g9)

# G10: scope grep on the module
with open("apoly/complement_homology.py") as handle:
    tree = ast.parse(handle.read())
roots = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        roots.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        roots.add(node.module.split(".")[0])
allowed = {"__future__", "apoly", "collections", "dataclasses", "itertools", "typing"}
assert roots <= allowed, roots
print("  [gate ok] scope grep: import roots", sorted(roots), "within",
      sorted(allowed))

print("  vacuity: every tamper above was asserted to differ from the "
      "honest\n           object before its rejection was counted "
      "(Work-2-3 R1 discipline).")

# ---------------------------------------------------------------------------
# G  citations and nonclaims
# ---------------------------------------------------------------------------
header("G  Citations and nonclaims")

print("""  CITED, never re-proved here: Alexander duality (the table's
  prediction); the classification of closed surfaces (names the
  base fixture's links); the polytope boundary fact (the Work-2-8
  S^3 fixture); Mayer-Vietoris is not needed here; the
  Alexander-Whitney cup formula on the canonically ordered flag
  complex (standard, used at cochain level); the classical k = 2
  evaluation <m_1 u m_2, [F]> = lk mod 2 on the unique H_2
  generator (boundary tori are homologous mod 2 in the exterior).
  W-roles: W57 (linking as lattice geometry -- the meridian system
  and the cup anchors), W61 (S^3/solid-torus carriers), W45
  (extrinsic data refines intrinsic: the same k-component 1-complex
  can sit with different lk profiles -- hopf vs split here, with
  identical Alexander tables and different cup algebra), W75
  (profile discipline: the Alexander table does NOT determine the
  cup class matrix at k >= 3 -- basis coordinates are recorded, not
  claimed canonical).
  NONCLAIMS: no link classification (the anchors are equalities of
  measured numbers, not type statements); no integral or framed
  refinements (the cup diagonal is the F_2 shadow of framings,
  recorded uninterpreted); for k >= 3 with nonzero lk patterns no
  entrywise classical prediction is asserted (the canonical basis
  is not boundary-torus coordinates); no construction of boundary
  tori for general components; no knot polynomials; F_2 only; one
  fixture family; no claim that subdivision preserves Phi_M or any
  arithmetic (constructor stance).""")

# ---------------------------------------------------------------------------
# verdict
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("exp209 PASS")
print("=" * 70)
print("""  the P9 continuation is executable: k-component systems with
  fail-closed component screens; the Alexander table (0, k, k-1)
  measured against the cited prediction for k = 1, 2, 3 at mesh
  level and k = 2, 3 at sd^2; meridian systems as the belt-dual
  bases of H^1; the cup algebra with the k = 2 anchor
  <m_1 u m_2, [F]> = lk, predicted-zero instances, and the
  Heegaard weld where the sd^2 torus carries the anchor and the
  restriction route recomputes the Work-2-9 linking law.""")
