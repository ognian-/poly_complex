"""Work 2-21 experiment: the three subdivision remedies over Z (the
Work-2-6 falsifier suite in the Z coefficient, where the even defects
live — work2-20.md section 8's named probe).

Deterministic, fail-fast.  Sections:
  A  the polygon fold convention over Z: the permutation law on
     n-gon witnesses (arities 3/4/5), the founding square's quad cell
     (mesh flip / inert stellar / collapse / semantic 1-4), the F_2
     invisibility of the even drift terms
  B  the macroface fixtures: the tetrahedron boundary, the octahedron
     quad coarsening (the measured gap), the Theta_Z separation
     identity, the mod-2 bridges to the frozen Work-2-6 module
  C  mu-transfer over Z: the frozen distributions, the REFUSED F_2
     carry, the uniform-carry census (zero at every arity), the
     antisymmetric lattice with negative weights, the 3-move history
  D  correction complexes over Z: the signed monomial patch, the
     tetra-naive failure (2 x star), the universal composite, ports
     (automatic preservation under the frozen rule + the outside-rule
     reordering hazard), the round trip and the corrected process,
     the all-ones row, the mod-2 patch bridge
  E  the falsifier table: every ring/move over the declared boxes,
     cross-checked against Work 2-20's classification
  F  engine-2 (sympy noncommutative): an independent recount of the
     torus falsifier counts and the quad drift formula
  G  adversarial controls: tampered certificates (digests honestly
     recomputed), refused guards, the source-level scope grep
  H  citations and nonclaims
"""

from __future__ import annotations

import ast
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from itertools import permutations

from apoly import make_vars, realize_glued
from apoly import phi_m as pm
from apoly import phi_remedies as pr
from apoly import phi_remedies_z as rz
from apoly import phi_z as pz

GATES = 0


def gate(text: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {text}")


def header(title: str) -> None:
    print()
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except (rz.PhiRemedyZError, pz.PhiZError, pm.PhiMError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


# ---------------------------------------------------------------------------

header("A  The polygon fold convention over Z")

torus = pz.torus_ring_z()
s2r = pz.s2_ring_z()
sig = pz.sigma2_ring_z()
pt = pz.point_ring_z()
alpha = torus.monomial_element((1, 0))
beta = torus.monomial_element((0, 1))
unit = torus.unit()

rows = {(name, arity): rz.polygon_permutation_row(ring, arity)
        for name, ring in (("torus", torus), ("s2", s2r), ("sigma2", sig))
        for arity in ((3, 4, 5) if name == "torus" else (3,))}
for (name, arity), row in sorted(rows.items()):
    print(f"  {name:7s} arity {arity}: perms {row.permutations_checked:3d}"
          f"  law {row.law}  reversal sign {row.reversal_sign}"
          f"  degrees {row.pattern_degrees}")
assert rows[("torus", 3)].reversal_sign == -1
assert rows[("torus", 4)].reversal_sign == -1
assert rows[("torus", 5)].reversal_sign == 1   # two odd labels at symmetric slots
assert rows[("s2", 3)].reversal_sign == 1      # no odd labels on S^2
assert rows[("sigma2", 3)].reversal_sign == -1
gate("the polygon permutation law holds over Z on every arity/ring witness")

# F_2 invisibility control: the same folds over the frozen F_2 ring
f2alg = pm.torus_label_algebra()
pattern = [unit, alpha, beta, unit][:4]
lifted = [torus.mod2_reduce(label) for label in pattern]


def f2_fold(order):
    value = f2alg.unit()
    for position in order:
        value = f2alg.multiply(value, lifted[position])
    return value


reference = f2_fold(tuple(range(4)))
assert all(f2_fold(order) == reference for order in permutations(range(4)))
gate("F_2 invisibility control: every 4-fold permutation agrees over the frozen F_2 ring")

# the founding square as a quad macroface cell
square = pz.frozen_carriers(torus)["square"]
mc = rz.MacrofaceCarrierZ(
    torus, "founding square (Z, quad cell)", ((0, 1, 3, 2),), square.labels,
    (((0, 1, 2), (1, 2, 3)),), (), False,
)
print(f"  square quad: Phi_sem = {mc.phi_semantic()}  Phi_mesh = {mc.phi_mesh_diagnostic()}")
assert str(mc.phi_semantic()) == "alpha*beta"
mesh_flip = rz.mesh_flip_z(mc, 0, (1, 2))
print(f"  mesh flip (1,2): diag drift = {torus.from_payload(mesh_flip.diag_drift)}"
      f"   (Work 2-6 measured Theta(1,beta,alpha,1) over F_2)")
assert str(torus.from_payload(mesh_flip.diag_drift)) == "beta - alpha"
mesh_st = rz.mesh_stellar_z(mc, 0, (0, 1, 2))
print(f"  mesh 1-3 (inert):  diag drift = {torus.from_payload(mesh_st.diag_drift)}"
      f"  inert vertices {mesh_st.inert_after}")
assert str(torus.from_payload(mesh_st.diag_drift)) == "1 + alpha"
after_st = rz.MacrofaceCarrierZ(
    torus, mc.name, mc.polygons, mc.labels, (tuple(mesh_st.mesh_after[0]),),
    mesh_st.inert_after, False,
)
mesh_col = rz.mesh_collapse_z(after_st, 0, mesh_st.inert_after[0])
assert str(torus.from_payload(mesh_col.diag_drift)) == "-1 - alpha"
gate("mesh moves: Phi_semantic invariant; diagnostic drifts recorded (1-3 vs 3-1 negate)")

sem_one = rz.semantic_stellar_z(mc, 0, unit)
sem_alpha = rz.semantic_stellar_z(mc, 0, alpha)
print(f"  semantic 1-4 drift u=1:     {torus.from_payload(sem_one.drift)}"
      f"   (Work 2-6: 1 + alpha + beta over F_2 — identical here)")
print(f"  semantic 1-4 drift u=alpha: {torus.from_payload(sem_alpha.drift)}"
      f"   (alpha - 2*alpha*beta: an EVEN term appears)")
assert str(torus.from_payload(sem_one.drift)) == "1 + beta + alpha"
assert str(torus.from_payload(sem_alpha.drift)) == "alpha - 2*alpha*beta"
gate("the semantic 1-4 drift: u=1 reproduces the Work-2-6 F_2 value; u=alpha exhibits the even term")

# the descent at M = pt (standing gate G5')
a, b, c = make_vars("a b c")
cases = [
    ("a+b", realize_glued(a + b)),
    ("ab+ac+b", realize_glued(a * b + a * c + b)),
    ("a^7-3bc+1", realize_glued(a ** 7 - 3 * b * c + 1)),
    ("ab", realize_glued(a * b)),
    ("-a-b (signs)", realize_glued(-a - b)),
]
pm.point_regression_gate(cases)
assert pm.point_regression_negative_control(cases)
gate("standing G5' descent regression green (negative control catches)")

# ---------------------------------------------------------------------------

header("B  The macroface fixtures and the Theta_Z separation")

carriers = pz.frozen_carriers(torus)
mtet = rz.macroface_from_cup(carriers["tetrahedron"])
print(f"  tetrahedron boundary: Phi_sem == Phi_Z: {mtet.phi_semantic() == carriers['tetrahedron'].phi_m()}"
      f"   Phi = {mtet.phi_semantic()}")
assert mtet.phi_semantic() == carriers["tetrahedron"].phi_m()
octa = carriers["octahedron"]
quads = rz.pair_triangles_to_quads_z(octa.face_tuple)
mesh_by_quad = tuple(tuple(t for t in octa.face_tuple if set(t) <= set(quad)) for quad in quads)
mocta = rz.MacrofaceCarrierZ(torus, "octahedron (Z, quad coarsening)",
                             quads, octa.labels, mesh_by_quad, (), True)
gap = torus.add(mocta.phi_semantic(), torus.negate(octa.phi_m()))
print(f"  octahedron quad coarsening: Phi_sem = {mocta.phi_semantic()}"
      f"  fine Phi = {octa.phi_m()}  gap = {gap}")
print("  -> the coarsening gap is EVEN-dominated (-1 - 2a - 2ab): its mod-2 shadow is the")
print("     Work-2-6 gap (1); the even part is new Z data")
assert str(gap) == "-1 - 2*alpha - 2*alpha*beta"
gate("macroface fixtures: the tet identity holds; the octahedron coarsening gap recorded")

# the Theta_Z separation identity on the square's inert stellar
square_labels = {v: torus.from_payload(p) for v, p in mc.labels}
a0, a1, a2 = square_labels[0], square_labels[1], square_labels[2]
theta_value = pz.theta_z(torus, unit, a0, a1, a2)
diag = torus.from_payload(mesh_st.diag_drift)
killed = torus.multiply(torus.multiply(a0, a1), a2)
assert torus.add(diag, torus.from_payload(tuple(2 * x for x in torus.payload(killed)))) == theta_value
print(f"  Theta_Z(1,a,b,c) = {theta_value}  diag drift = {diag}"
      f"  difference = 2*abc (the killed term)")
gate("the separation identity Theta_Z = diag drift + 2 x killed holds (the Work-2-6 'drift = Theta' is an F_2 phenomenon)")

# the mod-2 bridges to the frozen Work-2-6 module
f2_mc = pr.MacrofaceCarrier(
    f2alg, "founding square (F_2)", ((0, 1, 3, 2),),
    tuple((v, f2alg.payload(torus.mod2_reduce(torus.from_payload(p)))) for v, p in square.labels),
    (((0, 1, 2), (1, 2, 3)),), (), False,
)
assert f2_mc.phi_semantic() == torus.mod2_reduce(mc.phi_semantic())
f2_flip = pr.mesh_flip(f2_mc, 0, (1, 2))
assert f2alg.from_payload(f2_flip.diag_drift) == torus.mod2_reduce(
    torus.from_payload(mesh_flip.diag_drift)
)
print(f"  mod-2 bridge: Phi_sem and the mesh-flip drift reduce to the frozen F_2 values"
      f" (drift mod 2 = {torus.mod2_reduce(torus.from_payload(mesh_flip.diag_drift))})")
gate("the macroface layer reduces mod 2 onto the frozen Work-2-6 module (square fixture)")

# ---------------------------------------------------------------------------

header("C  mu-transfer over Z")

mu = rz.mu_from_cup_z(octa)
assert mu.phi_mu() == octa.phi_m()
gate("mu initialization: the weights agree with Phi_Z on the frozen octahedron")

# the frozen Z distributions conserve; the F_2 carry is refused
inc = [f for f in mu.face_tuple if set((0, 1)) <= set(f)]
flip_total = torus.add(mu.weight_table[inc[0]], mu.weight_table[inc[1]])
for name, dist in rz.flip_distributions_z(torus, flip_total):
    certificate = rz.mu_flip_z(mu, (0, 1), dist)
    assert certificate.kind == "mu-2-2"
print(f"  frozen flip distributions: {[n for n, _ in rz.flip_distributions_z(torus, flip_total)]}"
      f" — all conserve over Z (certificates replay)")
expect_raise(
    lambda: rz.mu_flip_z(mu, (0, 1), (torus.payload(torus.add(flip_total, unit)),
                                      torus.payload(unit))),
    "the Work-2-6 F_2 carry (total+1, 1) refused over Z",
)
gate("the F_2 carry is REFUSED by the Z conservation guard (2 != 0 over Z)")

for arity in (2, 3, 4):
    census = {ring.name: rz.uniform_carry_census(ring, arity)
              for ring in (pt, torus, s2r, sig)}
    print(f"  uniform-carry census arity {arity}: {census}")
    assert all(count == 0 for count in census.values())
gate("no uniform carry conserves over Z at ANY arity (n*t = 0 forces t = 0; F_2 admitted t = 1 at even arity)")

# the antisymmetric lattice: negative weights appear and conserve
carry = rz.flip_distributions_z(torus, flip_total)[2][1]
c1 = rz.mu_flip_z(mu, (0, 1), carry)
mu2 = rz.MuCarrierZ(torus, c1.name, c1.vertices_after, c1.faces_after,
                    c1.labels_after, c1.weights_after)
negatives = [(f, p) for f, p in c1.weights_after if any(x < 0 for x in p)]
assert negatives
print(f"  antisymmetric carry: negative weight {negatives[0][1]} on face {negatives[0][0]}"
      f" — Phi_mu still invariant ({torus.from_payload(c1.phi_mu_payload) == octa.phi_m()})")
assert torus.from_payload(c1.phi_mu_payload) == octa.phi_m()
gate("the antisymmetric transfer lattice conserves with NEGATIVE weights (invisible over F_2)")

# the 3-move octahedron history end-to-end
hist = pz.z_run_history("octa hist", octa, [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)])
star2 = [f for f in mu2.face_tuple if set((0, 2, 5)) <= set(f)][0]
c2 = rz.mu_stellar_z(mu2, (0, 2, 5), beta,
                     (torus.payload(mu2.weight_table[star2]),
                      torus.payload(torus.zero()), torus.payload(torus.zero())))
mu3 = rz.MuCarrierZ(torus, c2.name, c2.vertices_after, c2.faces_after,
                    c2.labels_after, c2.weights_after)
star3 = [f for f in mu3.face_tuple if 6 in f]
total3 = torus.zero()
for f in star3:
    total3 = torus.add(total3, mu3.weight_table[f])
c3 = rz.mu_collapse_z(mu3, 6, torus.payload(total3))
assert torus.from_payload(c3.phi_mu_payload) == octa.phi_m()
naive_drift = torus.add(torus.from_payload(c3.naive_after), torus.negate(octa.phi_m()))
defect_sum = torus.zero()
for move in hist.moves:
    defect_sum = torus.add(defect_sum, torus.from_payload(move.defect))
assert naive_drift == defect_sum
print(f"  3-move history: Phi_mu invariant end-to-end; naive Phi drifts by {naive_drift}"
      f" == the signed history defect sum")
gate("mu-transfer: end-to-end invariance on the 3-move history; the naive drift equals the signed defect sum")

# ---------------------------------------------------------------------------

header("D  Correction complexes over Z (signed 2-chains)")

triangle = carriers["triangle"]
mv = pz.z_stellar_subdivide(triangle, (0, 1, 2), unit)
corrected = rz.correct_move_z(torus, mv, "monomial")
patch = rz.SignedPatch(corrected.patch_faces, corrected.patch_labels,
                       corrected.patch_multiplicities)
print(f"  defect {torus.from_payload(mv.defect)} -> signed patch support {patch.support()}"
      f" mass {patch.mass()} multiplicity {patch.multiplicities} port {corrected.port_vid}")
assert patch.value(torus) == torus.negate(torus.from_payload(mv.defect))
gate("the signed monomial patch carries exactly -defect (the F_2 sign was invisible)")

# the tetra-naive patch fails exactly off star = 0 (payload measurement)
box = torus.generator_box()
tetra_ok = star_zero = 0
for w in box:
    for x in box:
        for y in box:
            for z in box:
                defect = pz.stellar_defect_z(torus, w, x, y, z)
                killed = torus.multiply(torus.multiply(w, x), y)
                star = torus.add(defect, killed)
                tetra_value = pz.theta_z(torus, w, x, y, z)
                if tetra_value == torus.negate(defect):
                    tetra_ok += 1
                if star.is_zero:
                    star_zero += 1
assert tetra_ok == star_zero == 470
print(f"  torus 1-3 box: the F_2-universal tetrahedron patch still cancels on {tetra_ok}/625"
      f" quadruples — exactly the star = 0 set")
gate("the Work-2-6 universal tetrahedron patch alone fails over Z (it cancels iff star = 0)")

# the universal composite restores everywhere (certificate level)
cu = rz.correct_move_z(torus, mv, "universal")
assert len(cu.patch_faces) == 7
print(f"  universal composite: support {len(cu.patch_faces)} (4 tetra + 3 chain)"
      f" value = {rz.corrected_patch_value(torus, cu)}")
gate("the universal composite (tetra + (-2)x star chain) restores Phi(before)")

# ports: automatic preservation under the frozen rule; the hazard outside it
after = pm.CupCarrier(torus, mv.name + "'", mv.vertices_after, mv.faces_after,
                      mv.labels_after, False)
after_labels = dict(after.labels)
port_label = dict(patch.labels)[min(dict(patch.labels))]
candidates = sorted(v for v, p in after_labels.items() if tuple(p) == port_label)
assert candidates
for candidate in candidates:
    assert patch.substituted_value(torus, min(dict(patch.labels)), candidate) == patch.value(torus)
print(f"  port candidates {candidates} for label {port_label}: every substitution preserves"
      f" the value (the port vertex is globally smallest — automatic under the frozen rule)")
hazard = rz.make_signed_patch(
    torus, ((10, 20, 30),),
    [(10, torus.payload(alpha)), (20, torus.payload(beta)), (30, torus.payload(unit))],
    (1,), torus.multiply(alpha, beta),
)
flipped = hazard.substituted_value(torus, 10, 25)
assert flipped == torus.negate(hazard.value(torus))
print(f"  outside-rule hazard: substituting the fold vertex 10 into id 25 (between the odd"
      f" pair 20/30) flips the value {hazard.value(torus)} -> {flipped}")
gate("ports: value-preservation automatic under the frozen rule; the reordering hazard exhibited outside it")

# the round trip and the corrected process
rt = pz.z_run_history("round trip", triangle, [("1-3", (0, 1, 2), alpha), ("3-1", 3)])
proc_rt = rz.corrected_history_z(torus, rt)
assert proc_rt.patch_values_sum == torus.payload(torus.zero())
print(f"  1-3/3-1 round trip: patches {proc_rt.patch_supports} masses {proc_rt.patch_masses}"
      f" net value 0 — zero net VALUE, positive MASS")
gate("the round trip: cumulative patch value exactly 0, mass 2 + 2 (the Z reading of the growth drawback)")

proc = rz.corrected_history_z(torus, hist)
assert str(torus.from_payload(proc.patch_values_sum)) == "-beta + alpha"
print(f"  octahedron 3-move process: supports {proc.patch_supports} masses {proc.patch_masses}"
      f" value sum {torus.from_payload(proc.patch_values_sum)} == -(history defect)")
gate("the corrected process restores Phi(initial); patch values sum to -(net defect)")

# the all-ones row: defect 2 over Z, 0 over F_2
ones_defect = pz.stellar_defect_z(torus, unit, unit, unit, unit)
ones_patch = rz.signed_monomial_patch(torus, ones_defect, 50)
assert ones_defect.coefficients == (2, 0, 0, 0)
assert ones_patch.support() == 1 and ones_patch.mass() == 2
assert torus.mod2_reduce(ones_defect).is_zero
f2_defect = pm.defect_stellar(f2alg, f2alg.unit(), f2alg.unit(), f2alg.unit(), f2alg.unit())
assert f2_defect.is_zero
print(f"  all-ones row: Z defect {ones_defect} (support 1, mass 2); the frozen F_2 defect is 0"
      f" — the even burden is exactly the work F_2 never saw")
gate("the all-ones row defects 2 over Z and 0 over F_2 (the even burden, measured)")

# the mod-2 patch bridge against the frozen Work-2-6 patch
bridged = 0
for w in box:
    for x in box:
        for y in box:
            for z in box:
                defect = pz.stellar_defect_z(torus, w, x, y, z)
                bridge_patch = rz.signed_monomial_patch(torus, defect, 0)
                reduced = torus.mod2_reduce(defect)
                if not reduced.is_zero:
                    f2_patch = pr.monomial_correction_patch(
                        f2alg, reduced, 0,
                    )
                    assert torus.mod2_reduce(bridge_patch.value(torus)) == f2_patch[2]
                    assert len(f2_patch[0]) == sum(
                        1 for coefficient in defect.coefficients if coefficient % 2
                    )
                else:
                    assert bridge_patch.support() == 0 or all(
                        c % 2 == 0 for c in defect.coefficients
                    )
                bridged += 1
print(f"  mod-2 patch bridge: {bridged}/625 quadruples — patch values reduce onto the frozen"
      f" F_2 patch values; supports match the odd-part support")
gate("the signed patch layer reduces mod 2 onto the frozen Work-2-6 monomial patch")

# ---------------------------------------------------------------------------

header("E  The Z falsifier table (cross-checked against Work 2-20)")

table = rz.remedies_z_table()
for (name, move), f in sorted(table["falsifications"].items()):
    print(f"  {name:7s} {move}  total {f.total:5d}  zero {f.zero_defect:5d}  even {f.even_burden:3d}"
          f"  theta-sep {f.theta_separation:4d}  tetra-naive {f.corrections_tetra_naive:5d}"
          f"  mu-dis {f.mu_disagreements:5d}  f2-ref {f.f2_carry_refusals:5d}"
          f"  cert-witnesses {f.certificate_witnesses:2d}")
print("  -> every zero/even count reproduces Work 2-20's classify_z_defects (same box, same order)")
print("  -> mu disagreements == nonzero-defect set; the F_2 carry refused everywhere;")
print("     the tetra-naive corrections == the star-zero set (the F_2 universality is gone)")
gate("the falsifier runs on every ring/move; all Work-2-20 cross-checks green (fail-closed)")

f = table["falsifications"][("torus", "1-3")]
print(f"  torus 1-3 support histogram {f.support_histogram}")
print(f"  torus 1-3 mass histogram   {f.mass_histogram}")
print(f"  torus 1-3 even burden {f.even_burden} with min mass {f.even_min_mass} (>= 2 always)")
assert f.even_min_mass == 2
gate("the correction-size histograms: support AND mass; the even burden always costs mass >= 2")

for move, fp in sorted(table["integer_box_pass"].items()):
    print(f"  pt integer box {move}: total {fp.total} zero {fp.zero_defect} even {fp.even_burden}"
          f" mass {dict(fp.mass_histogram)}")
assert table["integer_box_pass"]["1-3"].zero_defect == 149
assert table["integer_box_pass"]["1-3"].even_burden == 380
gate("the M = pt integer box ([-2,2]^4): 149/380/96 splits reproduced (the Work-2-3 Z shadow)")

# ---------------------------------------------------------------------------

header("F  Engine-2: an independent recount (sympy noncommutative)")

import sympy as sp

symbols = [sp.Symbol(f"{g}", commutative=False) for g in torus.gens]


def as_expr(element):
    expr = sp.Integer(0)
    for position, coefficient in enumerate(element.coefficients):
        if coefficient:
            mono = torus.basis[position]
            term = sp.Integer(coefficient)
            for i, exponent in enumerate(mono):
                for _ in range(exponent):
                    term = term * symbols[i]
            expr = expr + term
    return expr


def reduce_engine(expr):
    total = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        coeff, factors = term.as_coeff_Mul()
        atoms = list(factors.args) if isinstance(factors, sp.Mul) else (
            [factors] if factors != 1 else []
        )
        letters = []
        for atom in atoms:
            base, expo = atom.as_base_exp()
            letters.extend([base] * int(expo))
        if len(letters) != len(set(letters)):
            continue
        sign = 1
        for i in range(len(letters)):
            for j in range(i + 1, len(letters)):
                if letters[i] == symbols[1] and letters[j] == symbols[0]:
                    sign = -sign
        letters.sort(key=lambda s: s == symbols[1])
        key = "*".join(str(s) for s in letters) if letters else "1"
        total[key] = total.get(key, 0) + sign * int(coeff)
    return total


def engine_defect(w, x, y, z):
    a, b, c, u = (as_expr(e) for e in (w, x, y, z))
    return reduce_engine(sp.expand((a * b + a * c + b * c) * u - a * b * c))


KEY_MAP = {"1": "1", "alpha": "alpha", "beta": "beta", "alpha*beta": "alpha*beta"}


box_list = list(box)
engine_counts = {"zero": 0, "even": 0}
engine_support = {}
engine_mass = {}
for w in box_list:
    for x in box_list:
        for y in box_list:
            for z in box_list:
                payload_defect = pz.stellar_defect_z(torus, w, x, y, z)
                engine = engine_defect(w, x, y, z)
                payload = {torus.describe(torus.monomial_element(m)): c
                           for m, c in zip(torus.basis, payload_defect.coefficients) if c}
                engine_canonical = {KEY_MAP[k]: v for k, v in engine.items() if v}
                assert engine_canonical == payload, (w, x, y, z, engine_canonical, payload)
                if not any(engine_canonical.values()):
                    engine_counts["zero"] += 1
                elif all(v % 2 == 0 for v in engine_canonical.values()):
                    engine_counts["even"] += 1
                support = len(engine_canonical)
                mass = sum(abs(v) for v in engine_canonical.values())
                engine_support[support] = engine_support.get(support, 0) + 1
                engine_mass[mass] = engine_mass.get(mass, 0) + 1
assert engine_counts["zero"] == f.zero_defect and engine_counts["even"] == f.even_burden
assert tuple(sorted(engine_support.items())) == f.support_histogram
assert tuple(sorted(engine_mass.items())) == f.mass_histogram
print(f"  engine-2 recount (torus 1-3, 625 quadruples): zero {engine_counts['zero']}"
      f" even {engine_counts['even']} — histograms match exactly")
gate("engine-2 (sympy noncommutative): defects, supports and masses recounted independently")

# the quad semantic drift formula, re-derived by engine-2
for u_label in box_list:
    sem = rz.semantic_stellar_z(mc, 0, u_label)
    square_map = {v: torus.from_payload(p) for v, p in mc.labels}
    cell = (as_expr(square_map[0]) * as_expr(square_map[1])
            * as_expr(square_map[3]) * as_expr(square_map[2]))
    fan = (as_expr(square_map[0]) * as_expr(square_map[1])
           + as_expr(square_map[1]) * as_expr(square_map[3])
           + as_expr(square_map[2]) * as_expr(square_map[3])
           + as_expr(square_map[0]) * as_expr(square_map[2])) * as_expr(u_label)
    engine_drift = reduce_engine(sp.expand(fan - cell))
    module_drift = {torus.describe(torus.monomial_element(m)): c
                    for m, c in zip(torus.basis, sem.drift) if c}
    assert {KEY_MAP[k]: v for k, v in engine_drift.items() if v} == module_drift, u_label
gate("engine-2 re-derives the quad semantic drift formula on every box label (u)")

# ---------------------------------------------------------------------------

header("G  Adversarial controls")

# G1: constructor screens
expect_raise(
    lambda: rz.MacrofaceCarrierZ(
        torus, "foreign", ((0, 1, 2),), ((0, torus.payload(unit)), (1, torus.payload(alpha)),
        (2, torus.payload(beta))), (((0, 1, 9),),), (), False),
    "constructor: mesh triangle references a foreign vertex",
)
expect_raise(
    lambda: rz.MacrofaceCarrierZ(
        torus, "floating", ((0, 1, 2),), ((0, torus.payload(unit)), (1, torus.payload(alpha)),
        (2, torus.payload(beta))), (((0, 1, 2), (0, 1, 2)),), (), False),
    "constructor: a repeated mesh triangle breaks the interior-degree screen",
)
expect_raise(
    lambda: rz.MacrofaceCarrierZ(
        torus, "inert label", ((0, 1, 2),),
        ((0, torus.payload(unit)), (1, torus.payload(alpha)), (2, torus.payload(beta)),
         (9, torus.payload(unit))), (((0, 1, 2),),), (9,), False),
    "constructor: a label on an inert vertex is refused",
)
expect_raise(lambda: rz.macroface_from_cup(square), "the trivial coarsening refuses quad faces")
gate("macroface constructor screens fire (foreign vertex, broken mesh, inert label, quad face)")

# G2: tampered certificates (digests honestly recomputed)
import dataclasses


def redigest(certificate):
    object.__setattr__(certificate, "digest", rz._digest(certificate._digest_input()))
    return certificate


tampered_mesh = dataclasses.replace(
    mesh_flip, labels_after=tuple(
        (v, torus.payload(torus.add(torus.from_payload(p), unit)) if v == 0 else p)
        for v, p in mesh_flip.labels_after
    ),
)
redigest(tampered_mesh)
assert tampered_mesh != mesh_flip
assert not tampered_mesh.verifies(torus)
tampered_sem = dataclasses.replace(sem_alpha, drift=tuple(
    x if position != 1 else x + 1 for position, x in enumerate(sem_alpha.drift)))
redigest(tampered_sem)
assert tampered_sem != sem_alpha and not tampered_sem.verifies(torus)
gate("tampered mesh/semantic certificates rejected on replay (digests recomputed)")

# G3: tampered mu certificates and refused guards
tampered_mu = dataclasses.replace(
    c1, weights_after=tuple(
        (face, torus.payload(torus.add(torus.from_payload(p), unit)) if i == 0 else p)
        for i, (face, p) in enumerate(c1.weights_after)
    ),
)
redigest(tampered_mu)
assert tampered_mu != c1 and not tampered_mu.verifies(torus)
expect_raise(
    lambda: rz.mu_flip_z(mu, (0, 1), (torus.payload(flip_total), torus.payload(unit))),
    "non-conserving flip distribution refused",
)
expect_raise(
    lambda: rz.mu_stellar_z(mu, (0, 1, 2), unit,
                            (torus.payload(unit), torus.payload(unit), torus.payload(unit))),
    "non-conserving stellar distribution refused",
)
gate("tampered mu certificate rejected; non-conserving distributions refused at the guard")

# G4: tampered / forged corrections
tampered_corr = dataclasses.replace(
    corrected,
    patch_multiplicities=tuple(
        m + (1 if i == 0 else 0) for i, m in enumerate(corrected.patch_multiplicities)
    ),
)
redigest(tampered_corr)
assert tampered_corr != corrected and not tampered_corr.verifies(torus, mv)
expect_raise(
    lambda: rz.make_signed_patch(
        torus, ((1, 2, 3),),
        [(1, torus.payload(alpha)), (2, torus.payload(beta)), (3, torus.payload(unit))],
        (1,), torus.negate(torus.multiply(alpha, beta)),
    ),
    "a forged patch value is refused by the constructor screen",
)
wrong_port = dataclasses.replace(corrected, port_vid=0, patch_port_vid=min(dict(patch.labels)))
after_labels_table = dict(after.labels)
assert tuple(after_labels_table.get(wrong_port.port_vid)) != dict(patch.labels)[wrong_port.patch_port_vid], \
    "vacuous port tamper: the chosen port carries the same label"
redigest(wrong_port)
assert not wrong_port.verifies(torus, mv)
print("  [gate ok] a label-mismatched port is refused by the replay screen")
gate("tampered correction certificate rejected; forged patch value and mismatched port refused")

# G5: the scope grep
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
assert "sympy" not in source and "M_total" not in source
raise_sites = source.count("raise PhiRemedyZError(")
print(f"  module import roots {sorted(imported)}; {raise_sites} fail-closed raise sites;"
      f" no sympy, no M_total oracle")
gate("scope grep: the module reads phi_m and phi_z only (the two frozen layers)")

experiment_source = open(__file__).read()
tree2 = ast.parse(experiment_source)
imported2 = set()
for node in ast.walk(tree2):
    if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("apoly"):
        if node.module == "apoly":
            imported2.update(f"apoly.{alias.name}" for alias in node.names)
        else:
            imported2.add(node.module)
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name.startswith("apoly"):
                imported2.add(alias.name)
assert imported2 == {"apoly.phi_m", "apoly.phi_z", "apoly.phi_remedies",
                     "apoly.phi_remedies_z", "apoly.make_vars", "apoly.realize_glued"}, imported2
gate("experiment import roots frozen (phi_m, phi_z, phi_remedies, phi_remedies_z, descent helpers)")

# ---------------------------------------------------------------------------

header("H  Citations and nonclaims")

print("""  Cited (never re-proved here): the Work-2-3 carrier/move machinery and
  its guards; the Work-2-20 Z rings, ordered-face convention, signed
  defects, and their generator-box classifications; the Work-2-6
  remedy constructions over F_2 (bridged mod 2, never modified); the
  charter's theory section (the three remedies).
  Nonclaims: no invariance claim of any kind (every invariance here is
  a measured, replayed count on the declared boxes/fixtures); the
  classifications are box-scoped (the rings are infinite; Work-2-20
  screens the Z-multilinearity of the defects); no exhaustive
  multi-move classification; no Z labels on non-orientable carriers
  (charter repair D2); no state sums, no K^vee, no covers, no rewrite
  systems, no arithmetic-move combinations (P12); no Phi-recovery
  claims (W58); no succinctness claims (W91 - the signed correction
  mass is the measured opposite); constructor stance throughout.""")

print()
print(f"PASS — all {GATES} gates green; the Work-2-6 remedy suite over Z is")
print("  measured: the macroface diagnostic drift separates from Theta_Z by 2*killed,")
print("  the F_2 carry dies at the guard, no uniform carry conserves at any arity, the")
print("  antisymmetric lattice appears with negative weights, the universal tetrahedron")
print("  patch fails exactly off star=0, the Z correction is necessarily a signed")
print("  2-chain (odd and even parts cancelled separately), and the round trip carries")
print("  zero net value at positive mass.")
