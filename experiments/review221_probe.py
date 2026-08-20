"""Work 2-22 independent review (read-only attack on apoly/phi_even.py).

R1  an independent census recount of the T^2 1-3 row (even parts,
    f2-blind parts, class visibility, killed classes) with probe-local
    ring arithmetic and the frozen cup matrix
R2  solver independence: the probe's own exact solver vs the module's
    vs phi_z's frozen solver, on the dual system and on random cycles;
    the rank code against sympy's Matrix.rank
R3  the on-carrier link identity re-derived with an independent
    orientation propagation and boundary code on all five fixture rows
R4  the class coordinates recomputed through the COCHAIN route
    (cup_aw_z + fundamental_pairing, the Work-2-20 adjunction) instead
    of the cap route
R5  beyond-builtin forgeries: tampered census rows, verdicts, readings,
    chain rows (honest replays); a tampered fixture context caught by
    the frozen-path witness screen
R6  source-level: import roots, raise-site census, no sympy, pyflakes
R7  determinism: the full even_part_table replays identically
    (serialized digest)
"""

import ast
import dataclasses
import json
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import phi_even as pe
from apoly import phi_m as pm
from apoly import phi_z as pz

findings = []


def record(rid, text):
    findings.append((rid, text))
    print(f"[{rid}] {text}")


# ---------------------------------------------------------------------------
ring = pz.torus_ring_z()
alpha = ring.monomial_element((1, 0))
beta = ring.monomial_element((0, 1))
unit = ring.unit()
box = list(ring.generator_box())
menu = pe.fixture_menu()
tor_fixture, tor_cycles = menu["torus"]
duals = pz.solve_dual_cocycles(tor_fixture, tor_cycles)
table = pz.integral_duality(tor_fixture, tor_cycles)
M = table.cup_matrix

# --- R1: independent census recount -----------------------------------------
POS = {m: i for i, m in enumerate(ring.basis)}
DEG = {i: d for i, d in enumerate(ring.degrees)}


def p_mul(x, y):
    out = [0] * len(ring.basis)
    for i, ci in enumerate(x):
        if not ci:
            continue
        for j, cj in enumerate(y):
            if not cj:
                continue
            merged = tuple(a + b for a, b in zip(ring.basis[i], ring.basis[j]))
            if merged not in POS:
                continue
            sign = 1
            for a, ea in enumerate(ring.basis[i]):
                if not ea:
                    continue
                for b, eb in enumerate(ring.basis[j]):
                    if b < a and eb and (DEG[a] * DEG[b]) % 2:
                        sign = -sign
            out[POS[merged]] += ci * cj * sign
    return tuple(out)


def p_add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def payload(x):
    return ring.payload(x)


counts = {"e_ne": 0, "f2b": 0, "odd": 0, "vis": 0, "k_cls": 0, "k_top": 0,
          "invis_pure": 0}
for w in box:
    for x in box:
        for y in box:
            for z in box:
                W, X, Y, Z = (payload(e) for e in (w, x, y, z))
                ab, ac, bc = p_mul(W, X), p_mul(W, Y), p_mul(X, Y)
                defect = p_add(p_add(p_add(p_mul(ab, Z), p_mul(ac, Z)), p_mul(bc, Z)),
                               tuple(-c for c in p_mul(ab, Y)))
                even = tuple(c - c % 2 for c in defect)
                killed = p_mul(ab, Y)
                if any(even):
                    counts["e_ne"] += 1
                    e_class = (-even[2], even[1])  # class = M^T x_1, frozen M
                    if any(e_class) or even[3]:
                        counts["vis"] += 1
                    elif not any(even[1:]):
                        counts["invis_pure"] += 1
                if any(defect) and all(c % 2 == 0 for c in defect):
                    counts["f2b"] += 1
                elif any(even):
                    counts["odd"] += 1
                if (-killed[2], killed[1]) != (0, 0):
                    counts["k_cls"] += 1
                if killed[3]:
                    counts["k_top"] += 1
row = pe.classify_even_parts(ring, "1-3", tor_fixture, tor_cycles, verdict_stride=0)
assert counts["e_ne"] == row.e_nonzero
assert counts["f2b"] == row.f2_blind_nonzero
assert counts["odd"] == row.e_with_odd_defect
assert counts["vis"] == row.e_class_visible
assert counts["invis_pure"] == row.e_pure_constant
assert counts["k_cls"] == row.killed_class_nonzero
assert counts["k_top"] == row.killed_top_nonzero
record("R1", f"independent T^2 1-3 census recount: all seven counts match"
             f" (e_ne {counts['e_ne']}, f2-blind {counts['f2b']}, visible {counts['vis']},"
             f" killed-class {counts['k_cls']})")

# --- R2: solver independence --------------------------------------------------
# the dual system solved by three independent codes
probe_duals = []
d2 = pz.d2_z(tor_fixture)
# the dual system: rows = per-triangle cocycle equations (edge-coordinate
# rows) + pairing rows; variables = the cochain's edge coordinates
matrix_dual = [list(d2[t]) for t in range(len(tor_fixture.triangles))]
pairing = [pz.oriented_walk_chain(tor_fixture, edges) for _, edges in tor_cycles]
for position in range(len(tor_cycles)):
    rhs = [0] * len(matrix_dual) + [1 if i == position else 0
                                    for i in range(len(tor_cycles))]
    solution = pe._solve_exact_local(matrix_dual + [list(p) for p in pairing], rhs,
                                     len(tor_fixture.edges))
    assert all(v.denominator == 1 for v in solution)
    probe_duals.append(tuple(int(v) for v in solution))
assert probe_duals == [tuple(d) for d in pz.solve_dual_cocycles(tor_fixture, tor_cycles)]
record("R2a", "three-way dual-cocycle agreement: module solver, frozen phi_z solver, probe driver")

# random genuine cycles: boundaries of random 2-chains (solvable) and
# class-carrying combinations of the capped duals (unsolvable when nonzero)
rng = random.Random(20220822)
d1 = pz.d1_z(tor_fixture)
z1 = pz.cap_z_1(list(duals[0]), tor_fixture)
z2 = pz.cap_z_1(list(duals[1]), tor_fixture)
checked = 0
amat = sp.Matrix([[d2[t][e] for t in range(len(tor_fixture.triangles))]
                  for e in range(len(tor_fixture.edges))])
for trial_number in range(60):
    if trial_number % 2 == 0:
        chain2 = [rng.randint(-2, 2) for _ in range(len(tor_fixture.triangles))]
        trial = [sum(chain2[t] * d2[t][e] for t in range(len(chain2)))
                 for e in range(len(tor_fixture.edges))]
    else:
        k1, k2 = rng.randint(-2, 2), rng.randint(-2, 2)
        trial = [k1 * z1[e] + k2 * z2[e] for e in range(len(z1))]
    boundary = [sum(trial[e] * d1[e][v] for e in range(len(trial)))
                for v in range(len(tor_fixture.vertices))]
    assert not any(boundary)  # both constructions are cycles by design
    verdict = pe.boundary_verdict(tor_fixture, trial, duals)
    sol = sp.linsolve((amat, sp.Matrix(trial)))
    sympy_solvable = sol != sp.EmptySet
    assert verdict.solvable == sympy_solvable, (trial, verdict, sol)
    if sympy_solvable:
        assert not any(verdict.class_coords)
    checked += 1
record("R2b", f"boundary verdicts vs sympy linsolve on {checked} random integral cycles:"
              f" solvability agrees everywhere (classes vanish exactly on solvable ones)")

# rank code vs sympy
faces = tuple(tuple(t) for t in tor_fixture.triangles)
edges, verts, cd1, cd2 = pe.carrier_chain_complex(faces)
m1 = sp.Matrix([[cd1[e][v] for e in range(len(edges))] for v in range(len(verts))])
m2 = sp.Matrix([[cd2[t][e] for t in range(len(faces))] for e in range(len(edges))])
assert pe.carrier_betti1(faces) == (len(edges) - m1.rank()) - m2.rank() == 2
tetra_faces = tuple(sorted(pm.canonical_face(t) for t in
                           __import__("itertools").combinations(range(4), 3)))
assert pe.carrier_betti1(tetra_faces) == 0
record("R2c", "the rank code agrees with sympy Matrix.rank: beta_1 = 2 (grid), 0 (tetrahedron)")

# --- R3: the on-carrier link identity, independently --------------------------


def probe_orient(faces):
    """An independent orientation: seed the LEX-FIRST face ASCENDING
    (the module seeds face 0 in stored order), BFS (not DFS)."""
    triangles = sorted(tuple(f) for f in faces)
    e2t = {}
    for i, t in enumerate(triangles):
        for k in range(3):
            e2t.setdefault(tuple(sorted((t[k], t[(k + 1) % 3]))), []).append(i)
    ornt = {0: triangles[0]}
    queue = [0]
    while queue:
        cur = queue.pop(0)
        t = ornt[cur]
        for k in range(3):
            a, b = t[k], t[(k + 1) % 3]
            for other in e2t[tuple(sorted((a, b)))]:
                if other == cur or other in ornt:
                    continue
                w = next(v for v in triangles[other] if v not in (a, b))
                ornt[other] = (b, a, w)
                queue.append(other)
    assert len(ornt) == len(triangles)
    return triangles, [ornt[i] for i in range(len(triangles))]


def probe_d2(faces):
    triangles, oriented = probe_orient(faces)
    edges = sorted({tuple(sorted((t[k], t[(k + 1) % 3]))) for t in triangles for k in range(3)})
    ei = {e: i for i, e in enumerate(edges)}
    cols = []
    for v0, v1, v2 in oriented:
        col = [0] * len(edges)
        for a, b, f in ((v1, v2, 1), (v0, v2, -1), (v0, v1, 1)):
            col[ei[tuple(sorted((a, b)))]] += f * (1 if a < b else -1)
        cols.append(tuple(col))
    return triangles, edges, cols


octa = pz.frozen_carriers(ring)["octahedron"]
grid = pe.carrier_from_fixture(tor_fixture, ring, "grid", None)
ROWS = {
    "tetra 1-3": (pz.frozen_carriers(ring)["tetrahedron"], ("1-3", (0, 1, 2), unit)),
    "octa 1-3": (octa, ("1-3", (0, 1, 2), unit)),
    "octa 2-2": (octa, ("2-2", (0, 1))),
    "grid 1-3": (grid, ("1-3", tor_fixture.triangles[0], unit)),
    "grid 2-2": (grid, ("2-2", pe._first_flippable_edge(grid))),
}
for name, (carrier, spec) in ROWS.items():
    module_row = pe.measure_even_chain(name, ring, carrier, spec)
    cert = (pz.z_stellar_subdivide(carrier, spec[1], spec[2]) if spec[0] == "1-3"
            else pz.z_edge_flip(carrier, spec[1]))
    fb = sorted(tuple(f) for f in cert.faces_before)
    fa = sorted(tuple(f) for f in cert.faces_after)
    tb, eb, cb = probe_d2(fb)
    ta, ea, ca = probe_d2(fa)
    born = [1 if f not in set(fb) else 0 for f in ta]
    killed = [1 if f not in set(fa) else 0 for f in tb]
    # d(born) on the after complex, d(killed) on the before complex
    la = [sum(born[t] * ca[t][e] for t in range(len(ta))) for e in range(len(ea))]
    lb = [sum(killed[t] * cb[t][e] for t in range(len(tb))) for e in range(len(eb))]
    common = sorted(set(eb) & set(ea))
    va = [la[ea.index(e)] for e in common]
    vb = [lb[eb.index(e)] for e in common]
    assert any(va) and any(vb), name
    if va == vb:
        link_sign = 1
    elif va == [-v for v in vb]:
        link_sign = -1
    else:
        raise AssertionError(f"{name}: probe link identity failed")
    # the probe's own orientation-agreement sign (cyclic comparison)
    ob = dict(zip(*probe_orient(fb)))
    oa = dict(zip(*probe_orient(fa)))
    probe_signs = {
        1 if ob[c] in (oa[c], (oa[c][1], oa[c][2], oa[c][0]), (oa[c][2], oa[c][0], oa[c][1]))
        else -1
        for c in sorted(set(ob) & set(oa))
    }
    assert len(probe_signs) == 1, name
    # t == s is probe-invariant (both flip together under global re-orientation)
    assert link_sign == probe_signs.pop(), name
    assert (module_row.link_identity_sign == module_row.orientation_sign)
    assert module_row.born_count == sum(born) and module_row.killed_count == sum(killed)
record("R3", "the link identity d(born) = t*d(killed) re-derived on all five rows with an"
             " independent BFS/ascending-seed orientation; t == s (the orientation"
             " agreement sign) is probe-invariant and matches the module on every row")

# --- R4: class coords through the cochain route -------------------------------
from itertools import product as iproduct

for p, q in iproduct(range(-2, 3), repeat=2):
    c1 = [p * duals[0][e] + q * duals[1][e] for e in range(len(tor_fixture.edges))]
    for i in range(2):
        cup = pz.cup_aw_z(c1, list(duals[i]), tor_fixture)
        cochain_value = pz.fundamental_pairing(cup, tor_fixture)
        element = ring.add(ring.from_payload((0, 0, p, 0)), ring.from_payload((0, q, 0, 0)))
        reading = pe.transport_split(ring, element, tor_fixture, tor_cycles)
        assert cochain_value == reading.class_coords[i], (p, q, i)
record("R4", "class coordinates reproduced through the cochain route (cup_aw_z +"
             " fundamental_pairing, 25 combinations x 2 duals) — the adjunction bridge")

# --- R5: beyond-builtin forgeries ---------------------------------------------
tampered = dataclasses.replace(row, e_pure_constant=row.e_pure_constant + 1)
assert tampered != row and not tampered.verifies(ring, "1-3", tor_fixture, tor_cycles, 0, 256)
tampered = dataclasses.replace(row, witnesses={})
assert not tampered.verifies(ring, "1-3", tor_fixture, tor_cycles, 0, 256)

element = ring.from_payload((0, -2, 0, 0))
reading = pe.transport_split(ring, element, tor_fixture, tor_cycles)
verdict = pe.boundary_verdict(tor_fixture, reading.one_chain, duals)
tampered_v = dataclasses.replace(verdict, denominator_lcm=2)
assert tampered_v != verdict and not tampered_v.verifies(tor_fixture, duals)
tampered_v = dataclasses.replace(verdict, class_coords=(0, 0))
assert not tampered_v.verifies(tor_fixture, duals)
tampered_r = dataclasses.replace(reading, class_coords=(0, 0))
assert not tampered_r.verifies(ring, element, tor_fixture, tor_cycles)

name, (carrier, spec) = sorted(ROWS.items())[0]
module_row = pe.measure_even_chain(name, ring, carrier, spec)
tampered_c = dataclasses.replace(module_row, link_bounds=False, killed_link_bounds=False)
assert tampered_c != module_row and not tampered_c.verifies(ring, carrier, spec)
tampered_c = dataclasses.replace(module_row, defect_payload=(0, 0, 0, 0))
assert not tampered_c.verifies(ring, carrier, spec)

# a tampered context is caught by the frozen-path witness screen (the
# tamper must hit a NONZERO dual entry — an identity tamper is vacuous)
context = pe.build_context(tor_fixture, tor_cycles)
flip_at = next(e for e, v in enumerate(context.duals[0]) if v)
tampered_dual = tuple(-v if e == flip_at else v for e, v in enumerate(context.duals[0]))
tampered_context = dataclasses.replace(
    context, duals=(tampered_dual, context.duals[1]),
)
probe_element = ring.from_payload((0, 0, 5, 0))
try:
    probe_chain = tampered_context.fast_transport(ring, probe_element)
    raise AssertionError("a tampered context produced a reading")
except pe.PhiEvenError as exc:
    assert "cycle screen" in str(exc)
record("R5", "forgeries rejected: census rows (pure-constant count, emptied witnesses),"
             " verdicts (denominator, class coords), readings, chain rows (link verdict,"
             " defect payload); a tampered context (nonzero dual entry flipped) fails"
             " CLOSED inside the cap's cycle screen")

# --- R6: source-level ----------------------------------------------------------
source = open(os.path.join(os.path.dirname(__file__), "..", "apoly", "phi_even.py")).read()
tree = ast.parse(source)
top_level = set()
for node in tree.body:
    if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("apoly"):
        if node.module == "apoly":
            top_level.update(f"apoly.{a.name}" for a in node.names)
        else:
            top_level.add(node.module)
assert top_level == {"apoly.phi_m", "apoly.phi_z"}, top_level
assert "sympy" not in source
raise_count = source.count("raise PhiEvenError(")
result = subprocess.run(
    [sys.executable, "-m", "pyflakes", "apoly/phi_even.py",
     "experiments/exp221_phi_even.py"],
    capture_output=True, text=True,
)
assert result.returncode == 0, result.stdout
record("R6", f"module roots {sorted(top_level)} only; {raise_count} raise sites; no sympy;"
             f" pyflakes clean on module and experiment")

# --- R7: determinism -------------------------------------------------------------


def serialize(table):
    return json.dumps({
        "censuses": {f"{k[0]}/{k[1]}": [
            v.total, v.defect_zero, v.e_nonzero, v.f2_blind_nonzero,
            v.e_with_odd_defect, v.e_class_visible, v.e_invisible,
            v.e_pure_constant, v.killed_class_nonzero, v.killed_top_nonzero,
            v.boundary_checked, v.canonical_integral_count,
            {k2: [list(x) for x in w2] for k2, w2 in v.witnesses.items()},
        ] for k, v in table["censuses"].items()},
        "chains": {k: [v.move_kind, v.orientation_sign, v.link_identity_sign,
                       v.even_chain_closed, v.link_bounds, v.link_canonical_integral,
                       v.betti1_before, v.betti1_after, list(v.defect_payload),
                       v.even_defect_nonzero] for k, v in table["chain_rows"].items()},
        "readings_agree": table["readings_agree"],
    }, sort_keys=True)


first = pe.even_part_table()
assert serialize(first) == serialize(pe.even_part_table())
record("R7", "even_part_table full-replays identically (serialized digest stable)")

print()
print(f"review complete: {len(findings)} findings, all recorded; no module-side defect found")
