"""Work 2-20 experiment: the Z-coefficient A_cup contract (charter
repair D2): ordered faces, graded-commutative rings, signed Phi_M, the
signed move defects, the integral Poincare-duality table.

Deterministic, fail-fast.  Sections:
  A  the graded-commutative Z rings: contract screens, the sympy
     engine-2 cross-check, the mod-2 product bridges (frozen links +
     the frozen Work-2-7 Sigma_2 cup table transport)
  B  the ordered-face convention: the permutation law over Z, the F_2
     invisibility control, the M = pt descent (standing gate G5' +
     the point ring)
  C  Phi_Z on the frozen carriers, the mod-2 compatibility screen, the
     point-ring integer box (the Work-2-3 Z shadow, exhaustive on the
     declared box)
  D  the signed defects: the generator-box census, the even (F_2-blind)
     census, the Theta identities at certificate level, the mod-2
     bridge against the frozen theta, the S_4 finding, histories
  E  the integral duality: the determinant form on T^2, the Sigma_2
     ring certification, the S^2 row, adjunction, the PD readings
  F  adversarial controls: tampered certificates/tables (digests
     honestly recomputed), convention violations, non-orientable
     exclusions, the source-level scope grep
  G  citations and nonclaims
"""

from __future__ import annotations

import ast
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from itertools import permutations

from apoly import algebra_comparison as ac
from apoly import gauge_intersection as gl
from apoly import homology_labels as hl
from apoly import make_vars, realize_glued
from apoly import phi_m as pm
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
    except (pz.PhiZError, pm.PhiMError, hl.HomologyLabelError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


# ---------------------------------------------------------------------------

header("A  The graded-commutative Z rings")

rings = {
    "point": pz.point_ring_z(),
    "torus": pz.torus_ring_z(),
    "s2": pz.s2_ring_z(),
    "sigma2": pz.sigma2_ring_z(),
}
for key, ring in rings.items():
    box = ring.generator_box()
    print(f"  {ring.name:22s} gens {ring.gens} degrees {ring.degrees}"
          f"  basis {len(ring.basis)} box {len(box)}")
gate("four Z rings constructed; every constructor screen green")

torus, s2r, sig = rings["torus"], rings["s2"], rings["sigma2"]
alpha = torus.monomial_element((1, 0))
beta = torus.monomial_element((0, 1))
unit = torus.unit()
print(f"  torus signed products: alpha*beta = {torus.multiply(alpha, beta)}"
      f"  beta*alpha = {torus.multiply(beta, alpha)}"
      f"  (alpha+beta)^2 = {torus.multiply(torus.add(alpha, beta), torus.add(alpha, beta))}")
assert str(torus.multiply(alpha, beta)) == "alpha*beta"
assert str(torus.multiply(beta, alpha)) == "-alpha*beta"
assert torus.multiply(torus.add(alpha, beta), torus.add(alpha, beta)).is_zero
print("  -> the graded signs are REAL data: ba = -ab, and (a+b)^2 = 0 over Z")
print("     (over F_2 both facts were invisible: 2ab = 0 there)")


def sympy_engine2(ring, x, y):
    """An independent product route: sympy NONCOMMUTATIVE expand (letter
    order preserved per term), then letter-sort with antisigns, exponent
    and relation-ideal killing (a different reduction engine)."""
    import sympy as sp

    symbols = [sp.Symbol(f"{g}", commutative=False) for g in ring.gens]
    degrees = ring.degrees

    def as_expr(element):
        expr = sp.Integer(0)
        for position, coefficient in enumerate(element.coefficients):
            if coefficient:
                mono = ring.basis[position]
                term = sp.Integer(coefficient)
                for i, exponent in enumerate(mono):
                    term = term * symbols[i] ** exponent
                expr = expr + term
        return expr

    product = sp.expand(as_expr(x) * as_expr(y))
    reduced = {}
    for term in sp.Add.make_args(product):
        coeff, factors = term.as_coeff_Mul()
        atoms = list(factors.args) if isinstance(factors, sp.Mul) else (
            [factors] if factors != 1 else []
        )
        letters = []
        for atom in atoms:
            base, exp = atom.as_base_exp()
            letters.extend([symbols.index(base)] * int(exp))
        if any(letters.count(p) >= 2 for p in set(letters)):
            continue  # x^2 terms die in these squarefree rings
        sign = 1
        for i in range(len(letters)):
            for j in range(i + 1, len(letters)):
                if letters[i] > letters[j] and (degrees[letters[i]] * degrees[letters[j]]) % 2:
                    sign *= -1
        exponent = tuple(letters.count(i) for i in range(len(ring.gens)))
        key = ring.monomial_index.get(exponent)
        if key is None:
            continue  # the relation ideal (cross-handle products)
        reduced[key] = reduced.get(key, 0) + sign * int(coeff)
    coefficients = [0] * len(ring.basis)
    for key, value in reduced.items():
        coefficients[key] = value
    return type(x)(ring, tuple(coefficients))


checked = 0
for key in ("torus", "s2", "sigma2"):
    ring = rings[key]
    box = ring.generator_box()
    for x in box:
        for y in box:
            assert sympy_engine2(ring, x, y) == ring.multiply(x, y), (key, x, y)
            checked += 1
    # deterministic signed pairs beyond the box
    basis_elements = [ring.monomial_element(m) for m in ring.basis]
    for i in range(len(basis_elements)):
        for j in range(len(basis_elements)):
            x = ring.add(ring._scale(basis_elements[i], 2), ring._scale(basis_elements[j], -3))
            y = ring.add(basis_elements[j], ring._scale(basis_elements[i], 5))
            assert sympy_engine2(ring, x, y) == ring.multiply(x, y)
            checked += 1
gate(f"engine-2 (sympy noncommutative expand + letter-sort): {checked} products agree")

# the mod-2 product bridge through the frozen links (torus, s2)
for key, f2alg in (("torus", pm.torus_label_algebra()), ("s2", pm.s2_label_algebra())):
    ring = rings[key]
    box = ring.generator_box()
    for x in box:
        for y in box:
            left = ring.mod2_reduce(ring.multiply(x, y))
            right = f2alg.ring.multiply(ring.mod2_reduce(x), ring.mod2_reduce(y))
            assert left == right, (key, x, y)
gate("mod-2 product bridge: Z products reduce to the frozen F_2 products (torus, s2)")

# the Sigma_2 mod-2 bridge through the frozen Work-2-7 cup table
sigma2_fixture, _, sigma2_cycles = ac.genus_two_surface(3)
sigma2_cert_f2 = hl.certify_homology_f2(sigma2_fixture, list(sigma2_cycles))
frozen_ring = ac.cohomology_ring_f2(sigma2_fixture, sigma2_cert_f2)
b1 = frozen_ring.b1
table = frozen_ring.table
top_of = lambda k, l: table[k][l][frozen_ring.dimension - 1]
named = list(gl.sigma2_named_cycles())
duality_sigma2 = pz.integral_duality(sigma2_fixture, named)
duals_sigma2 = pz.solve_dual_cocycles(sigma2_fixture, named)

# class coordinates of each integral dual (mod 2) in the frozen kept
# basis:  q_i = c_i . P  with  P = pairing(kept, basis cycles), so solve
# P^T c_i = q_i over F_2 (exact elimination, deterministic)
pairing = [list(row) for row in frozen_ring.pairing_matrix]
basis_cycles = [list(z) for _, z in sigma2_cert_f2.basis_cycles]


def solve_f2(matrix, rhs):
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    size = len(matrix)
    for column in range(size):
        pivot = next((r for r in range(column, size) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for r in range(size):
            if r != column and rows[r][column]:
                rows[r] = [(p + q) % 2 for p, q in zip(rows[r], rows[column])]
    solution = [0] * size
    for r in range(size):
        solution[r] = rows[r][-1]
    return tuple(solution)


transpose = [[pairing[k][b] for k in range(b1)] for b in range(b1)]
coords = []
for i in range(4):
    dual_mod2 = [value % 2 for value in duals_sigma2[i]]
    q = [hl.cochain_pairing(dual_mod2, z) % 2 for z in basis_cycles]
    coords.append(solve_f2(transpose, q))
for i in range(4):
    for j in range(4):
        predicted = sum(
            top_of(1 + k, 1 + l)
            for k in range(b1)
            for l in range(b1)
            if coords[i][k] and coords[j][l]
        ) % 2
        measured = duality_sigma2.cup_matrix[i][j] % 2
        assert predicted == measured, (i, j, predicted, measured)
print("  -> the Sigma_2 integral cup matrix reduces mod 2 to the frozen")
print("     Work-2-7 cohomology-ring table (transport along the duals)")
gate("Sigma_2 mod-2 bridge through the frozen cup table")

# ---------------------------------------------------------------------------

header("B  The ordered-face convention (charter repair D2)")

rows = {key: pz.permutation_law_row(rings[key]) for key in ("torus", "s2", "sigma2")}
for key, row in rows.items():
    print(f"  {row.ring_name:18s} pattern degrees {row.pattern_degrees}"
          f"  permutations {row.permutations_checked}"
          f"  z-law {row.z_law}  swap sign {row.sign_witness}")
assert rows["torus"].sign_witness == -1 and rows["sigma2"].sign_witness == -1
assert rows["s2"].sign_witness == 1  # no odd labels exist on S^2
gate("the ordered-face permutation law holds over Z on every ring")

# the F_2 invisibility control: the same permutations over the frozen ring
for key, f2alg in (("torus", pm.torus_label_algebra()), ("s2", pm.s2_label_algebra())):
    ring = rings[key]
    pattern = pz._witness_pattern(ring)
    lifted = [ring.mod2_reduce(label) for label in pattern]

    def fold(order):
        value = f2alg.unit()
        for position in order:
            value = f2alg.multiply(value, lifted[position])
        return value

    reference = fold(tuple(range(3)))
    assert all(fold(order) == reference for order in permutations(range(3)))
gate("F_2 invisibility control: every permutation agrees over the frozen F_2 rings")

# the descent at M = pt: the standing gate G5' plus the point ring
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

point = rings["point"]
point_carriers = [
    ((2, -3, 5), ((0, 1, 2),)),
    ((-1, 1, 4), ((0, 1, 2),)),
    ((0, 7, -2), ((0, 1, 2),)),
]
for labels, faces in point_carriers:
    carrier = pm.CupCarrier(
        point, "point witness", tuple(range(len(labels))), faces,
        tuple(sorted((v, (labels[v],)) for v in range(len(labels)))),
    )
    phi = carrier.phi_m()
    direct = sum(
        labels[f[0]] * labels[f[1]] * labels[f[2]] for f in faces
    )
    assert phi.coefficients == (direct,), (labels, phi, direct)
gate("point ring: Phi_Z(M=pt) == plain integer arithmetic on witnesses")

# ---------------------------------------------------------------------------

header("C  Phi_Z on the frozen carriers + the point integer box")

carriers = pz.frozen_carriers(torus)
f2t = pm.torus_label_algebra()


def lifted_carrier(carrier, f2alg, ring):
    table = carrier.label_table
    lift = {v: ring.mod2_reduce(label) for v, label in table.items()}
    return pm.CupCarrier(
        f2alg, carrier.name + " (F2)", carrier.vertices, carrier.faces,
        tuple(sorted((v, f2alg.payload(lift[v])) for v in lift)), closed=carrier.closed,
    )


for name, carrier in carriers.items():
    phi_z = carrier.phi_m()
    phi_f2 = lifted_carrier(carrier, f2t, torus).phi_m()
    assert torus.mod2_reduce(phi_z) == phi_f2, name
    print(f"  {name:12s} Phi_Z = {torus.describe(phi_z):32s}"
          f"  mod 2 == {f2t.describe(phi_f2)}")
print("  -> the tetrahedron carrier carries Phi_Z = alpha + beta + 2*alpha*beta:")
print("     the 2*alpha*beta term is the even shadow, invisible to F_2")
gate("mod-2 compatibility: Phi_Z reduces to the frozen Phi_M on every carrier")

# the point integer box: the Work-2-3 Z shadow, now exhaustive on a box
BOX = range(-2, 3)
totals = {"zero": 0, "even_nonzero": 0, "odd": 0}
for u in BOX:
    for x in BOX:
        for y in BOX:
            for z in BOX:
                defect = pz.stellar_defect_z(point, point.from_payload((x,)),
                                             point.from_payload((y,)),
                                             point.from_payload((z,)),
                                             point.from_payload((u,)))
                (coefficient,) = defect.coefficients
                if coefficient == 0:
                    totals["zero"] += 1
                elif coefficient % 2 == 0:
                    totals["even_nonzero"] += 1
                else:
                    totals["odd"] += 1
assert totals["zero"] + totals["even_nonzero"] + totals["odd"] == 625
u0 = pz.stellar_defect_z(point, point.from_payload((3,)), point.from_payload((5,)),
                         point.from_payload((7,)), point.from_payload((0,)))
assert u0.coefficients == (-105,)
ones = pz.stellar_defect_z(point, point.from_payload((1,)), point.from_payload((1,)),
                           point.from_payload((1,)), point.from_payload((1,)))
assert ones.coefficients == (2,)
print(f"  point box [-2,2]^4 (625 quadruples): zero {totals['zero']},"
          f" even-nonzero {totals['even_nonzero']}, odd {totals['odd']}")
print("  u=0 defect of (3,5,7): -105 = -abc (the Work-35/41 obstruction);"
          " all-ones defect: 2 over Z, 0 over F_2")
gate("point integer box: the Work-2-3 Z shadow re-measured exhaustively")

# ---------------------------------------------------------------------------

header("D  The signed defects: boxes, even census, Theta identities")

boxes = {
    (key, move): pz.classify_z_defects(rings[key], move)
    for key in ("torus", "s2", "sigma2")
    for move in ("1-3", "2-2")
}
print(f"  {'ring':10s} {'move':5s} {'zero/total':>14s} {'even-nonzero':>12s} ones")
for (key, move), box in sorted(boxes.items()):
    print(f"  {key:10s} {move:5s} {box.zero_count:>6d}/{box.total:<7d}"
          f" {box.even_nonzero:>12d}   {'2 (even)' if box.all_ones_even else '0 (zero)'}"
          f"   carrier agreement on {box.carrier_witnesses} witnesses")
    assert box.carrier_agreement
assert boxes[("torus", "1-3")].all_ones_even and boxes[("s2", "1-3")].all_ones_even
assert boxes[("sigma2", "1-3")].all_ones_even
assert not any(boxes[(k, "2-2")].all_ones_even for k in ("torus", "s2", "sigma2"))
gate("generator-box census: carrier-level agreement everywhere; even defects exist")

# the Theta identities at certificate level (real moves, real carriers)
for u_label in (unit, alpha, torus.zero()):
    carrier = pm.CupCarrier(
        torus, "theta witness", (0, 1, 2), ((0, 1, 2),),
        ((0, torus.payload(unit)), (1, torus.payload(alpha)), (2, torus.payload(beta))),
    )
    certificate = pz.z_stellar_subdivide(carrier, (0, 1, 2), u_label)
    defect = torus.from_payload(certificate.defect)
    killed = torus.multiply(torus.multiply(unit, alpha), beta)
    expected = torus.add(
        pz.theta_z_face_order(torus, unit, alpha, beta, u_label),
        torus._scale(killed, -2),
    )
    assert defect == expected
    assert defect == pz.stellar_defect_z(torus, unit, alpha, beta, u_label)
print("  stellar defect == Theta(face order) - 2*ABC (certificate level, all u)")
octa = carriers["octahedron"]
flip = pz.z_edge_flip(octa, (0, 1))
flip_defect = torus.from_payload(flip.defect)
labels = octa.label_table
incident = [f for f in octa.face_tuple if set((0, 1)) <= set(f) and len(f) == 3]
c_vertex = pm._opposite_vertex(incident[0], 0, 1)
d_vertex = pm._opposite_vertex(incident[1], 0, 1)
a_l, b_l = labels[0], labels[1]
c_l, d_l = labels[c_vertex], labels[d_vertex]
expected_flip = torus.add(
    pz.theta_z(torus, a_l, b_l, c_l, d_l),
    torus._scale(
        torus.add(
            torus.multiply(torus.multiply(a_l, b_l), c_l),
            torus.multiply(torus.multiply(a_l, b_l), d_l),
        ),
        -2,
    ),
)
assert flip_defect == expected_flip
assert flip_defect == pz.flip_defect_z(torus, a_l, b_l, c_l, d_l)
print(f"  flip defect = {torus.describe(flip_defect)}  == Theta_Z - 2*(killed faces)")
gate("the signed defect/Theta identities hold at certificate level")

# the mod-2 bridge against the frozen theta (whole generator boxes)
for key, f2alg in (("torus", pm.torus_label_algebra()), ("s2", pm.s2_label_algebra())):
    ring = rings[key]
    box = ring.generator_box()
    checked = 0
    for w in box:
        for x in box:
            for y in box:
                for z in box:
                    defect = pz.stellar_defect_z(ring, x, y, z, w)
                    lifted = [ring.mod2_reduce(label) for label in (w, x, y, z)]
                    frozen = pm.theta(f2alg, *lifted)
                    assert ring.mod2_reduce(defect) == frozen
                    checked += 1
    gate(f"mod-2 defect bridge on {key}: {checked} quadruples == frozen theta")

# the S_4 finding
multi = {
    (key, move): pz.multilinearity_screens(rings[key], move)
    for key in ("torus", "s2", "sigma2")
    for move in ("1-3",)
}
for key, data in multi.items():
    ring = rings[key[0]]
    print(f"  {data['swap_behaviour']:14s} on {ring.name}:"
          f"  Theta(first,second,1,1) = {ring.describe(ring.from_payload(data['swap_straight']))}"
          f"  vs swapped = {ring.describe(ring.from_payload(data['swap_swapped']))}")
assert multi[("torus", "1-3")]["swap_behaviour"] == "neither"
assert multi[("sigma2", "1-3")]["swap_behaviour"] == "neither"
assert multi[("s2", "1-3")]["swap_behaviour"] == "symmetric"
print("  -> the S_4 symmetry of the F_2 Theta (Work 2-17 R3) is an F_2 phenomenon:")
print("     over Z, theta_z is neither symmetric nor antisymmetric under odd swaps")
gate("the S_4 finding recorded (multilinearity screens green)")

# histories: telescoping and the exactly-zero round trip
history = pz.z_run_history(
    "z octahedron sequence", octa,
    [("2-2", (0, 1)), ("1-3", (0, 2, 5), beta), ("3-1", 6)],
)
total = torus.zero()
for move in history.moves:
    total = torus.add(total, torus.from_payload(move.defect))
print(f"  3-move history telescopes; net defect = {torus.describe(total)}")
roundtrip = pz.z_run_history(
    "z roundtrip", carriers["triangle"], [("1-3", (0, 1, 2), beta), ("3-1", 3)],
)
net = torus.add(torus.from_payload(roundtrip.moves[0].defect),
                torus.from_payload(roundtrip.moves[1].defect))
assert net.is_zero and roundtrip.moves[-1].faces_after == carriers["triangle"].faces
print("  1-3 + 3-1 round trip: net defect EXACTLY 0 over Z, carrier restored")
gate("signed histories telescope; the round trip nets exactly zero")

expect_raise(lambda: pz.z_edge_flip(octa, (0, 3)), "illegal flip (antipodal non-edge)")
expect_raise(lambda: pz.z_stellar_subdivide(octa, (0, 1, 9), unit), "1-3 on unknown face")
expect_raise(lambda: pz.z_vertex_remove(octa, 0), "3-1 on degree-4 vertex")

# ---------------------------------------------------------------------------

header("E  The integral Poincare-duality table")

torus_fixture = hl.torus_grid(3)
named_torus = [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
duality_torus = pz.integral_duality(torus_fixture, named_torus)
print(f"  {duality_torus.fixture_name}: kappa = {duality_torus.kappa},"
      f" matrix {duality_torus.cup_matrix}")
print(f"  determinant box [-2,2]^4: {duality_torus.det_table_checked} combinations"
      f" measured == kappa*(ps - qr) (fail-closed)")
assert duality_torus.kappa in (1, -1)
assert duality_torus.cup_matrix == ((0, duality_torus.kappa), (-duality_torus.kappa, 0))
gate("the determinant intersection form COMPUTED on the fixture (cited in 2-19)")

print(f"  Sigma_2 cup matrix {duality_sigma2.cup_matrix}")
print(f"      handle constants {duality_sigma2.cup_matrix[0][1]},"
      f" {duality_sigma2.cup_matrix[2][3]}; all cross-handle terms zero")
certification = pz.sigma2_ring_certification(sig, duality_sigma2)
assert certification.cross_terms_zero and certification.verifies(sig, duality_sigma2)
gate("the presented Sigma_2 Z ring's structure constants certified against the fixture")

s2_fixture = pm.s2_boundary()
s2_top = pz._top_representative(s2_fixture)
assert pz.fundamental_pairing(s2_top, s2_fixture) == 1
u_ring = s2r.monomial_element((1,))
assert s2r.multiply(u_ring, u_ring).is_zero
print("  S^2: the declared top representative pairs +1 with [S^2];"
      " u*u = 0 in the ring (degree 4 dies on a surface)")
gate("the S^2 row measured")

# the adjunction + the PD readings
readings = {
    name: pz.pd_reading_z(torus, carrier, torus_fixture, named_torus)
    for name, carrier in carriers.items()
}
for name, reading in readings.items():
    print(f"  Z({name:12s}): class coordinates {reading.pairings},"
          f" 0-chain weight {reading.total_zero_weight}")
assert tuple(p % 2 for p in readings["tetrahedron"].pairings) == (1, 1)
assert readings["triangle"].total_zero_weight % 2 == 1
assert readings["square"].total_zero_weight % 2 == 1
print("  -> mod 2 the tetrahedron reading is the a+b class (the frozen Work-2-3")
print("     reading); over Z it is -a + b: the sign is the adjunction-backed content")
gate("integral PD readings measured; mod-2 classes match the frozen readings")

# ---------------------------------------------------------------------------

header("F  Adversarial controls (digests honestly recomputed)")

import dataclasses
from hashlib import sha256
import json


def re_digest(certificate):
    payload = json.dumps(certificate._digest_input()).encode("utf-8")
    object.__setattr__(certificate, "digest", sha256(payload).hexdigest())
    return certificate


# 1: a Z certificate with the defect flipped (digest recomputed)
good = pz.z_stellar_subdivide(carriers["triangle"], (0, 1, 2), unit)
assert good.verifies(torus)
bad = dataclasses.replace(
    good, defect=torus.payload(torus.negate(torus.from_payload(good.defect)))
)
re_digest(bad)
assert bad != good and not bad.verifies(torus)
gate("flipped-defect certificate rejected (digest recomputed)")

# 2: a 2-2 certificate whose labels were substituted (digest recomputed)
flip_good = pz.z_edge_flip(octa, (0, 1))
labels_after = [list(pair) for pair in flip_good.labels_after]
labels_after[0][1] = torus.payload(beta)
bad2 = dataclasses.replace(flip_good, labels_after=tuple(tuple(p) for p in labels_after))
re_digest(bad2)
assert bad2 != flip_good and not bad2.verifies(torus)
gate("label-substituted flip certificate rejected")

# 3: a forged box census
box = boxes[("torus", "1-3")]
bad_box = dataclasses.replace(box, zero_count=box.zero_count + 1)
assert bad_box != box and not bad_box.verifies(torus)
bad_box2 = dataclasses.replace(box, even_nonzero=box.even_nonzero + 1)
assert not bad_box2.verifies(torus)
gate("forged box counts rejected on replay")

# 4: a tampered duality matrix entry (verifies recomputes everything)
bad_matrix = (list(list(row) for row in duality_torus.cup_matrix),)
tampered = dataclasses.replace(duality_torus, kappa=-duality_torus.kappa)
assert tampered != duality_torus and not tampered.verifies(torus_fixture, named_torus)
gate("tampered duality table rejected")

# 5: a tampered reading
reading = readings["tetrahedron"]
bad_reading = dataclasses.replace(reading, pairings=(1, 1))
assert bad_reading != reading and not bad_reading.verifies(
    torus, carriers["tetrahedron"], torus_fixture, named_torus
)
gate("tampered PD reading rejected")

# 6: the ordered-face convention is load-bearing: a wrong-order fold
#    claimed equal would fail the permutation screen (module) -- exhibit
ring = torus
pattern = pz._witness_pattern(ring)
straight = pz.ordered_face_value(ring, pattern)
swapped = pz.ordered_face_value(ring, [pattern[0], pattern[2], pattern[1]])
assert swapped == ring.negate(straight) and straight != ring.zero()
gate("the convention screen is non-vacuous (swap flips the sign, not the value)")

# 7: non-orientable fixtures are excluded fail-closed
from apoly import algebra_comparison as ac2
expect_raise(lambda: pz.oriented_triangles(ac2.klein_bottle(3)),
             "orientation of the Klein bottle")
expect_raise(lambda: pz.oriented_triangles(hl.rp2_minimal()),
             "orientation of RP^2")
note = pz.orientation_menu()
print(f"  orientation menu: {[(n[:26], ok) for n, ok in note.verdicts]}")
gate("the honest exclusions: Klein and RP^2 are F_2-only (charter repair D2)")

# 8: source-level scope grep
source = open(os.path.join(os.path.dirname(__file__), "..", "apoly", "phi_z.py")).read()
for forbidden in ("M_total", "decorated_cup", ".value()", "kernel_gap", "recognition"):
    assert forbidden not in source, forbidden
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
assert imported <= {"apoly.phi_m", "apoly.homology_labels",
                    "apoly.algebra_comparison", "apoly.gauge_intersection"}, imported
raise_sites = source.count("raise PhiZError(")
print(f"  module import roots: {sorted(imported)}; fail-closed raise sites: {raise_sites}")
gate("source-level scope grep clean (frozen import roots only)")

# ---------------------------------------------------------------------------

header("G  Citations and nonclaims")

print(
    """  CITED, never re-proved here: the cohomology rings of the frozen
  fixtures (computed only as measured tables with fail-closed screens);
  Poincare duality and the cap/cup adjunction (realized as measured
  fixture data, never a theorem); the determinant intersection form
  ps - qr (Work 2-19's citation -- here COMPUTED on the fixture via
  the signed cup, fail-closed); the surface classification via the
  frozen fixtures.  MEASURED here: the graded-commutative Z rings
  (contract screens + engine-2 + mod-2 bridges); the ordered-face
  permutation law (with the F_2 invisibility control); Phi_Z on the
  frozen carriers with the even shadow; the signed defects with the
  generator-box census, the even (F_2-blind) census, the certificate-
  level Theta identities, and the mod-2 bridge to the frozen theta;
  the S_4 finding; the integral duality tables (determinant box,
  Sigma_2 certification, S^2 row, adjunction, PD readings).
  W-roles: W30 (replayable move certificates), W79 (anti-forgery:
  no evaluator oracles, canonical witnesses by payload order),
  W83 (exact solve/lift discipline), W58/W91 (guardrails honored).
  NONCLAIMS: no proof of any cited line; the rings are presented as
  data (relation ideals as basis truncations); defect classifications
  exhaustive only over the declared generator/integer boxes (the
  rings are infinite; multilinearity screened on witnesses, densities
  box-scoped); no move-invariance claim (defects over Z are larger,
  never smaller); no Z-coefficient labels on non-orientable carriers
  (Klein/RP^2 excluded, recorded); no Z remedies, no state sums, no
  covers, no K^vee, nothing in dimension 3; constructor stance
  throughout."""
)

header(f"exp219 PASS ({GATES} gates)")
print(
    """  the Z-coefficient A_cup deferral (charter repair D2, standing
  since Work 2-2) is retired: the ordered-face convention and the
  closed-oriented-fixture requirement are frozen data, the graded
  signs are measured everywhere (and invisible over F_2, as
  controlled), the signed defects carry an even F_2-blind census
  with the all-ones row defecting 2 on every ring, and the integral
  cup computes the determinant form that Work 2-19 could only cite."""
)
