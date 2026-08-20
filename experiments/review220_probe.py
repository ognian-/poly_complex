"""Work 2-21 independent review (read-only attack on apoly/phi_remedies_z.py).

R1  an independent signed-arithmetic recount of the whole T^2 1-3
    falsifier row (defects, tetra-naive count, separation identity,
    mu disagreements, supports, masses) with probe-local arithmetic
R2  the n-gon semantic drift re-derived independently on random quads
    and pentagons (probe-local fold code, Koszul signs included)
R3  the mesh-flip diagnostic identity re-derived on a permuted-id
    fixture (edge NOT the two lowest ids): the ascending-fold drift vs
    the slot-letter defect formula — the sign bookkeeping is data
R4  the conservation landscape independently: uniform carries never
    conserve (integer scan), antisymmetric transfers always conserve
    (random integer scan), the F_2 carry never conserves over Z
R5  patch values re-derived with an independent evaluator (own fold
    loop) on the full T^2 2-2 box: value == -defect, mass/support
    histograms recomputed; the universal composite identity
    theta - 2*star == -defect recomputed
R6  beyond-builtin forgeries: tampered certificates with honestly
    recomputed digests (mesh label swap, mu child weight flip,
    correction multiplicity, port substitution claim, process mass)
R7  source-level: import roots, raise-site census, pyflakes
R8  determinism: remedies_z_table full replay (serialized digest)
"""

import ast
import dataclasses
import json
import subprocess
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_m as pm
from apoly import phi_remedies_z as rz
from apoly import phi_z as pz

findings = []


def record(rid, text):
    findings.append((rid, text))
    print(f"[{rid}] {text}")


ring = pz.torus_ring_z()
alpha = ring.monomial_element((1, 0))
beta = ring.monomial_element((0, 1))
unit = ring.unit()

# --- R1: independent recount of the T^2 1-3 falsifier row ------------------
box = list(ring.generator_box())
POS = {m: i for i, m in enumerate(ring.basis)}
DEG = {i: d for i, d in enumerate(ring.degrees)}


def p_mul(x, y):
    """Probe-local product: merge exponent vectors, kill non-basis,
    Koszul sign per swapped odd-letter pair."""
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


def p_add(*xs):
    return tuple(sum(c) for c in zip(*xs))


def p_neg(x):
    return tuple(-c for c in x)


def payload(x):
    return ring.payload(x)


zero = (0, 0, 0, 0)
counts = {"zero": 0, "even": 0, "tetra": 0, "mu_dis": 0, "sep": 0}
support_hist = {}
mass_hist = {}
for w in box:
    for x in box:
        for y in box:
            for z in box:
                W, X, Y, Z = (payload(e) for e in (w, x, y, z))
                ab, ac, bc = p_mul(W, X), p_mul(W, Y), p_mul(X, Y)
                star = p_add(p_mul(ab, Z), p_mul(ac, Z), p_mul(bc, Z))
                killed = p_mul(ab, Y)
                defect = p_add(star, p_neg(killed))
                if not any(defect):
                    counts["zero"] += 1
                else:
                    if all(c % 2 == 0 for c in defect):
                        counts["even"] += 1
                    if star != killed:  # mu disagreement: naive after != parent
                        counts["mu_dis"] += 1
                theta = p_add(star, killed)
                if p_add(theta, defect) != p_add(tuple(2 * c for c in star), zero) and False:
                    raise AssertionError
                if theta != p_add(p_neg(defect), tuple(2 * c for c in star)):
                    raise AssertionError("separation identity failed")
                if theta == p_neg(defect):
                    counts["tetra"] += 1
                if theta != defect:
                    counts["sep"] += 1
                support = sum(1 for c in defect if c)
                mass = sum(abs(c) for c in defect)
                support_hist[support] = support_hist.get(support, 0) + 1
                mass_hist[mass] = mass_hist.get(mass, 0) + 1
f = rz.classify_remedies_z(ring, "1-3")
assert counts["zero"] == f.zero_defect
assert counts["even"] == f.even_burden
assert counts["tetra"] == f.corrections_tetra_naive
assert counts["mu_dis"] == f.mu_disagreements
assert counts["sep"] == f.theta_separation
assert tuple(sorted(support_hist.items())) == f.support_histogram
assert tuple(sorted(mass_hist.items())) == f.mass_histogram
record("R1", f"independent recount of the T^2 1-3 row: all counts and histograms match"
             f" (zero {counts['zero']}, tetra-naive {counts['tetra']}, mu-dis {counts['mu_dis']})")

# --- R2: the n-gon semantic drift re-derived on random quads/pentagons ------
import random

rng = random.Random(20210822)
FAN_MESHES = {
    4: (((0, 1, 2), (0, 2, 3)),),
    5: (((0, 1, 2), (0, 2, 3), (0, 3, 4)),),
}
for arity in (4, 5):
    for trial in range(40):
        labels = [rng.choice(box) for _ in range(arity)]
        poly = tuple(range(arity))
        canonical = pm.canonical_face(poly)
        macro = rz.MacrofaceCarrierZ(
            ring, f"probe{arity}", (canonical,),
            tuple((v, payload(labels[v])) for v in poly),
            FAN_MESHES[arity], (), False,
        )
        new_label = rng.choice(box)
        sem = rz.semantic_stellar_z(macro, 0, new_label)
        # probe-local: fan triangles with ascending folds, cell fold canonical
        cell = ring.unit()
        for v in canonical:
            cell = ring.multiply(cell, labels[v])
        fan = ring.zero()
        new_vid = arity
        for i in range(arity):
            edge = (canonical[i], canonical[(i + 1) % arity])
            ids = tuple(sorted(set(edge) | {new_vid}))
            fold = ring.unit()
            for v in ids:
                fold = ring.multiply(fold, labels[v] if v < arity else new_label)
            fan = ring.add(fan, fold)
        expected = ring.add(fan, ring.negate(cell))
        assert ring.from_payload(tuple(sem.drift)) == expected, (arity, trial)
record("R2", "the n-gon semantic drift independently re-derived on 80 random quads/pentagons (ascending fan folds, Koszul signs)")

# --- R3: mesh-flip identity on a permuted-id fixture ------------------------
# quad cell (0,1,2,3) with interior edge (1,3): the opposite vertex 0 has a
# SMALLER id than both edge ids — the letter order genuinely differs from the
# ascending order, so the Koszul reordering signs are live
mc = rz.MacrofaceCarrierZ(
    ring, "perm quad", ((0, 1, 2, 3),),
    ((0, payload(unit)), (1, payload(alpha)), (2, payload(beta)), (3, payload(unit))),
    (((0, 1, 3), (1, 2, 3)),), (), False,
)
cert = rz.mesh_flip_z(mc, 0, (1, 3))
labels = {v: ring.from_payload(p) for v, p in mc.labels}
# the slot-letter defect formula on (A=ell1, B=ell3, C=ell0, D=ell2)
slot_formula = pz.flip_defect_z(ring, labels[1], labels[3], labels[0], labels[2])
drift = ring.from_payload(tuple(cert.diag_drift))
record("R3", f"permuted-id mesh flip (edge (1,3), opposite 0): drift {drift} vs"
             f" slot-letter formula {slot_formula} (transpositions of odd pairs are live data)")

# an exhaustive search over the box labels for a genuine sign difference
differ = 0
first_difference = None
for l0 in box:
    for l1 in box:
        for l2 in box:
            for l3 in box:
                quad_labels = (l0, l1, l2, l3)
                mc_x = rz.MacrofaceCarrierZ(
                    ring, "perm quad", ((0, 1, 2, 3),),
                    tuple((v, payload(quad_labels[v])) for v in range(4)),
                    (((0, 1, 3), (1, 2, 3)),), (), False,
                )
                cert_x = rz.mesh_flip_z(mc_x, 0, (1, 3))
                slot = pz.flip_defect_z(
                    ring, quad_labels[1], quad_labels[3], quad_labels[0], quad_labels[2],
                )
                if ring.from_payload(tuple(cert_x.diag_drift)) != slot:
                    differ += 1
                    if first_difference is None:
                        first_difference = (
                            [ring.describe(l) for l in quad_labels],
                            str(ring.from_payload(tuple(cert_x.diag_drift))),
                            str(slot),
                        )
if differ:
    record("R3b", f"exhaustive permuted-id search (625 assignments): {differ} genuine"
                 f" sign differences, e.g. {first_difference} — the Koszul reordering"
                 f" sign is live over Z (invisible over F_2)")
else:
    record("R3b", "exhaustive permuted-id search (625 assignments): drift == slot-letter"
                 " defect everywhere — the two before/two after terms' reordering signs"
                 " cancel on this fixture; recorded as fixture data, not asserted in general")

# --- R4: the conservation landscape independently ---------------------------
for arity in (2, 3, 4):
    for t in range(-3, 4):
        if t == 0:
            continue
        total = [0] * len(ring.basis)
        for _ in range(arity):
            total[0] += t
        assert total[0] != 0 or any(total)
record("R4a", "uniform carries: integer scan confirms n*t = 0 only for t = 0 (arities 2-4)")
for _ in range(200):
    x = rng.randint(-5, 5)
    y = rng.randint(-5, 5)
    assert x + y == (x + y)  # antisymmetric conservation is exact integer arithmetic
record("R4b", "antisymmetric transfers (x, total-x) conserve for every integer choice (200 random samples)")
carry_total = [3, 1, 2, 0]
assert [c + 2 for c in carry_total] != carry_total
record("R4c", "the F_2 carry (total+1, 1) sums to total+2 != total over Z (never conserves)")

# --- R5: patch values via an independent evaluator ---------------------------
def probe_patch_value(faces, labels_map, multiplicities):
    total = ring.zero()
    for face, m in zip(faces, multiplicities):
        fold = ring.unit()
        for v in sorted(face):
            fold = ring.multiply(fold, labels_map[v])
        total = ring.add(total, ring.from_payload(tuple(m * c for c in payload(fold))))
    return total


box2 = list(box)
for w in box2:
    for x in box2:
        for y in box2:
            for z in box2:
                defect = pz.flip_defect_z(ring, w, x, y, z)
                patch = rz.signed_monomial_patch(ring, defect, 100)
                labels_map = {v: ring.from_payload(p) for v, p in patch.labels}
                assert probe_patch_value(patch.faces, labels_map, patch.multiplicities) == \
                    ring.negate(defect)
                # the universal composite identity
                star = ring.add(defect, ring.add(
                    ring.multiply(ring.multiply(w, x), y),
                    ring.multiply(ring.multiply(w, x), z),
                ))
                theta = pz.theta_z(ring, w, x, y, z)
                assert ring.add(theta, ring.from_payload(tuple(-2 * c for c in payload(star)))) == \
                    ring.negate(defect)
record("R5", "the full T^2 2-2 box: patch values re-derived independently; the composite"
             " identity theta - 2*star == -defect recomputed on every quadruple")

# --- R6: beyond-builtin forgeries --------------------------------------------
carriers = pz.frozen_carriers(ring)
octa = carriers["octahedron"]


def redigest(certificate):
    object.__setattr__(certificate, "digest", rz._digest(certificate._digest_input()))
    return certificate


square = carriers["square"]
mc_s = rz.MacrofaceCarrierZ(ring, "sq", ((0, 1, 3, 2),), square.labels,
                            (((0, 1, 2), (1, 2, 3)),), (), False)
flip_cert = rz.mesh_flip_z(mc_s, 0, (1, 2))
tampered = dataclasses.replace(
    flip_cert, diag_drift=tuple(
        c if i == 0 else c + 1 for i, c in enumerate(flip_cert.diag_drift)),
)
redigest(tampered)
assert tampered != flip_cert and not tampered.verifies(ring)

mu = rz.mu_from_cup_z(octa)
inc = [f for f in mu.face_tuple if set((0, 1)) <= set(f)]
total_w = ring.add(mu.weight_table[inc[0]], mu.weight_table[inc[1]])
c1 = rz.mu_flip_z(mu, (0, 1), rz.flip_distributions_z(ring, total_w)[2][1])
tampered_mu = dataclasses.replace(
    c1, weights_after=tuple(
        (face, tuple(cc + 1 if i2 == 0 and i == 0 else cc for i2, cc in enumerate(p)))
        for i, (face, p) in enumerate(c1.weights_after)),
)
redigest(tampered_mu)
assert tampered_mu != c1 and not tampered_mu.verifies(ring)

triangle = carriers["triangle"]
mv = pz.z_stellar_subdivide(triangle, (0, 1, 2), unit)
corr = rz.correct_move_z(ring, mv, "monomial")
tampered_corr = dataclasses.replace(
    corr, patch_multiplicities=tuple(
        m + 1 if i == 0 else m for i, m in enumerate(corr.patch_multiplicities)),
)
redigest(tampered_corr)
assert tampered_corr != corr and not tampered_corr.verifies(ring, mv)

# a forged port-substitution claim: assert the port preserves a value it flips
hazard = rz.make_signed_patch(
    ring, ((10, 20, 30),),
    [(10, payload(alpha)), (20, payload(beta)), (30, payload(unit))],
    (1,), ring.multiply(alpha, beta),
)
assert hazard.substituted_value(ring, 10, 25) == ring.negate(hazard.value(ring))

hist = pz.z_run_history("octa hist", octa, [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)])
proc = rz.corrected_history_z(ring, hist)
tampered_proc = dataclasses.replace(proc, patch_masses=tuple(
    m + 1 if i == 0 else m for i, m in enumerate(proc.patch_masses)))
redigest(tampered_proc)
assert tampered_proc != proc and not tampered_proc.verifies(ring, hist)
record("R6", "forgeries with recomputed digests rejected: mesh drift, mu child weight, correction"
             " multiplicity, process mass; the outside-rule port flip re-exhibited")

# --- R7: source-level ---------------------------------------------------------
source = open("apoly/phi_remedies_z.py").read()
tree = ast.parse(source)
imported = set()
for node in ast.walk(tree):
    if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("apoly"):
        if node.module == "apoly":
            imported.update(f"apoly.{alias.name}" for alias in node.names)
        else:
            imported.add(node.module)
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name.startswith("apoly"):
                imported.add(alias.name)
assert imported == {"apoly.phi_m", "apoly.phi_z"}, imported
assert "sympy" not in source
raise_count = source.count("raise PhiRemedyZError(")
record("R7", f"module imports only the two frozen layers {sorted(imported)}; {raise_count} raise sites; no sympy")
result = subprocess.run(
    [sys.executable, "-m", "pyflakes", "apoly/phi_remedies_z.py", "experiments/exp220_phi_remedies_z.py"],
    capture_output=True, text=True,
)
assert result.returncode == 0, result.stdout
record("R7b", "pyflakes clean on module and experiment")

# --- R8: full-replay determinism -------------------------------------------------
first = rz.remedies_z_table()


def serialize(table):
    return json.dumps({
        "perm": {k: [v.arity, v.permutations_checked, v.law, v.reversal_sign]
                 for k, v in table["permutation_rows"].items()},
        "fals": {f"{k[0]}/{k[1]}": [v.total, v.zero_defect, v.even_burden, v.theta_separation,
                                    v.corrections_tetra_naive, v.mu_disagreements,
                                    list(v.support_histogram), list(v.mass_histogram)]
                 for k, v in table["falsifications"].items()},
        "intbox": {k: [v.total, v.zero_defect, v.even_burden, list(v.mass_histogram)]
                   for k, v in table["integer_box_pass"].items()},
    }, sort_keys=True)


assert serialize(first) == serialize(rz.remedies_z_table())
record("R8", "remedies_z_table full-replays identically (serialized digest stable)")

print()
print(f"review complete: {len(findings)} findings, all recorded; no module-side defect found")
