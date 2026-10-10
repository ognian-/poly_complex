"""Exact Theory347 Hamiltonian and finite-index correspondence pilots.

Only the named S1/S2 and SL3(Z), diag(2,1,1) receivers are constructed.
No Floer unobstructedness, arithmetic exhaustion or benchmark promotion occurs.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product

INPUT_SORT = SCHEMA = "Theory347ActionCorrespondenceInput-v1"
OUTPUT_SORT = "NativeHamiltonianAndLatticeCorrespondenceTests"
MODES = ("moment", "lattice")
AUTOMATIC_PROMOTIONS = 0


def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def tr(a):
    return tuple(zip(*a))


def plus(a, b):
    return tuple(tuple(x+y for x, y in zip(r, s)) for r, s in zip(a, b))


def scale(k, a):
    return tuple(tuple(k*x for x in r) for r in a)


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def pullback(j, form):
    return mm(mm(tr(j), form), j)


def symplectic_form(cotangent_sign=1):
    a = [[0]*6 for _ in range(6)]
    for i, j, s in ((0, 1, cotangent_sign), (2, 3, -1), (4, 5, 1)):
        a[i][j], a[j][i] = s, -s
    return tuple(map(tuple, a))


def moment_jacobian(moment_sign=-1):
    # Coordinates (theta,p,phi,z,psi,w) versus (theta,phi,z).
    return ((1, 0, 0), (0, 0, moment_sign), (0, 1, 0),
            (0, 0, 1), (1, 1, 0), (0, 0, 1))


INVERSION_JACOBIAN = ((1, 0, 0, 0, 0, 0), (0, -1, 0, -1, 0, -1),
                      (-1, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1),
                      (1, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0))


def multiplicativity_forms():
    # Composable-chart coordinates theta,p1,p2,phi1,z1,phi2,z2,psi2,w2.
    v = eye(9)
    q1 = (v[0], v[1], v[3], v[4], tuple(x+y for x, y in zip(v[0], v[5])), v[6])
    q2 = (v[0], v[2], v[5], v[6], v[7], v[8])
    comp = (v[0], tuple(x+y+z for x, y, z in zip(v[1], v[2], v[6])),
            v[3], v[4], v[7], v[8])
    form = symplectic_form()
    return pullback(comp, form), plus(pullback(q1, form), pullback(q2, form))


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("exact rational required")
    return F(x)


def circle(g):
    if len(g) != 2:
        raise ValueError("circle coordinate pair required")
    c, s = map(rational, g)
    if c*c+s*s != 1:
        raise ValueError("actual unit circle element required")
    return c, s


def sphere(y):
    if len(y) != 3:
        raise ValueError("sphere coordinate triple required")
    y = tuple(map(rational, y))
    if sum(t*t for t in y) != 1:
        raise ValueError("actual unit sphere point required")
    return y


def rotate(g, y):
    c, s = circle(g)
    x, t, z = sphere(y)
    return c*x-s*t, s*x+c*t, z


def unit(g, y):
    g, y = circle(g), sphere(y)
    return g, -y[2], y, rotate(g, y)


def source(q):
    g, p, y, z = q
    return g, rotate((g[0], -g[1]), z)


def target(q):
    return q[0], q[2]


def invert(q):
    g, p, y, z = q
    return g, -z[2]-y[2]-p, rotate((g[0], -g[1]), z), rotate(g, y)


def compose(q1, q2):
    if source(q1) != target(q2):
        raise ValueError("composable arrows required")
    g, p1, y1, z1 = q1
    _, p2, y2, z2 = q2
    return g, p1+p2+y2[2], y1, z2


def retract(q):
    return unit(*target(q))


def det(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def sl3(a):
    if len(a) != 3 or any(len(r) != 3 for r in a):
        raise ValueError("3 by 3 matrix required")
    if any(type(x) is not int for r in a for x in r) or det(a) != 1:
        raise ValueError("actual SL3(Z) matrix required")
    return tuple(map(tuple, a))


def inv(a):
    a = sl3(a)
    x, y, z = a[0]
    d, e, f0 = a[1]
    g, h0, k = a[2]
    return ((e*k-f0*h0, z*h0-y*k, y*f0-z*e),
            (f0*g-d*k, x*k-z*g, z*d-x*f0),
            (d*h0-e*g, y*g-x*h0, x*e-y*d))


def elementary(i, j, n=1):
    if i == j or i not in range(3) or j not in range(3) or type(n) is not int:
        raise ValueError("integral transvection required")
    a = [list(r) for r in eye(3)]
    a[i][j] = n
    return tuple(map(tuple, a))


def mod2(a):
    return tuple(tuple(x % 2 for x in r) for r in a)


def in_a(a):
    a = sl3(a)
    return a[1][0] % 2 == a[2][0] % 2 == 0


def in_b(b):
    b = sl3(b)
    return b[0][1] % 2 == b[0][2] % 2 == 0


def delta(a):
    a = sl3(a)
    if not in_a(a):
        raise ValueError("A requires even a21 and a31 (line stabilizer)")
    weights = (2, 1, 1)
    b = tuple(tuple(F(weights[i], weights[j])*a[i][j] for j in range(3))
              for i in range(3))
    b = sl3(tuple(tuple(int(x) for x in r) for r in b))
    if not in_b(b):
        raise ArithmeticError("delta target")
    return b


def delta_inverse(b):
    b = sl3(b)
    if not in_b(b):
        raise ValueError("B requires even b12 and b13 (plane stabilizer)")
    weights = (2, 1, 1)
    return sl3(tuple(tuple(int(F(weights[j], weights[i])*b[i][j])
                            for j in range(3)) for i in range(3)))


def reduction_lifts():
    """All168 mod2 matrices, each with a determinant-one integral word lift."""
    identity = eye(3)
    lifts = {identity: identity}
    queue = deque([identity])
    gens = [elementary(i, j) for i in range(3) for j in range(3) if i != j]
    while queue:
        a = queue.popleft()
        for t in gens:
            b = mod2(mm(t, a))
            if b not in lifts:
                lifts[b] = mm(t, lifts[a])
                queue.append(b)
    return lifts


def coset_label(a, subgroup="A"):
    a = sl3(a)
    if subgroup == "A":
        return tuple(a[i][0] % 2 for i in range(3))
    if subgroup == "B":
        return tuple(x % 2 for x in inv(a)[0])
    raise ValueError("named A or B subgroup required")


def coset_representatives(subgroup="A"):
    by_label = {}
    for lift in reduction_lifts().values():
        by_label.setdefault(coset_label(lift, subgroup), lift)
    # Identity representative is retained at the identity label.
    labels = sorted(by_label)
    return tuple(by_label[k] for k in labels)


def phase(x):
    return F(x) % 1


def f(a):
    return phase(F(sl3(a)[0][1], 5))


def h(a):
    return phase(F(sl3(a)[1][0], 7))


def mu(a, b):
    return phase(f(a)+f(b)-f(mm(a, b)))


def omega(a, b):
    return phase(h(a)+h(b)-h(mm(a, b)))


def sigma(a):
    return phase(f(a)-h(delta(a)))


def beta(a, b):
    return phase(mu(a, b)-omega(delta(a), delta(b)))


class LatticeCorrespondence:
    """Finite Fourier vectors in direct sum of seven copies of L2(N).

    A basis label is (coset index, Lambda matrix); returned phases represent
    exp(2 pi i phase). Completion gives the actual counting Hilbert space.
    """
    def __init__(self):
        self.reps = coset_representatives("A")
        self.labels = {coset_label(r): i for i, r in enumerate(self.reps)}

    def left(self, g, basis):
        g = sl3(g)
        i, lam = basis
        lam = sl3(lam)
        r = self.reps[i]
        gr = mm(g, r)
        j = self.labels[coset_label(gr)]
        rj = self.reps[j]
        a = mm(inv(rj), gr)
        if not in_a(a):
            raise ArithmeticError("coset correction outside A")
        d = delta(a)
        z = phase(mu(g, r)-mu(rj, a)+sigma(a)+omega(d, lam))
        return z, (j, mm(d, lam))

    def right(self, b, basis):
        i, lam = basis
        b, lam = sl3(b), sl3(lam)
        return omega(lam, b), (i, mm(lam, b))

    def right_adjoint(self, b, basis):
        z, out = self.right(inv(b), basis)
        return phase(z-omega(inv(b), b)), out


def string_matrix(a):
    return [[str(x) for x in r] for r in a]


def rotation_jets_at_meridian(z=F(3, 5), radius=F(4, 5)):
    """Extrinsic first/mixed action jets at theta=phi=0, away from poles."""
    z, radius = rational(z), rational(radius)
    if radius <= 0 or radius*radius+z*z != 1:
        raise ValueError("positive nonpolar latitude radius required")
    return {"point": (radius, F(0), z), "action_theta": (F(0), radius, F(0)),
            "action_theta_phi": (-radius, F(0), F(0)),
            "action_theta_z": (F(0), -z/radius, F(0)),
            "moment_dz": F(-1), "moment_mixed_theta_z": F(0)}


def moment_certificate():
    form = symplectic_form()
    isotropic = pullback(moment_jacobian(), form)
    wrong_moment = pullback(moment_jacobian(1), form)
    wrong_cotangent = pullback(moment_jacobian(), symplectic_form(-1))
    anti = plus(pullback(INVERSION_JACOBIAN, form), form)
    mult, parts = multiplicativity_forms()
    if any(x for row in isotropic+anti for x in row) or mult != parts:
        raise ArithmeticError("signed symplectic identity failed")
    if mm(INVERSION_JACOBIAN, INVERSION_JACOBIAN) != eye(6):
        raise ArithmeticError("inversion failed")
    g = (F(3, 5), F(4, 5))
    points = [(F(0), F(0), F(1)), (F(3, 5), F(0), F(4, 5)),
              (F(0), F(1), F(0)), (F(0), F(0), F(-1))]
    q = [(g, p, points[i], rotate(g, points[i+1]))
         for i, p in enumerate((F(1, 3), F(-2, 5), F(7, 11)))]
    laws = {
        "associativity": compose(compose(q[0], q[1]), q[2]) == compose(q[0], compose(q[1], q[2])),
        "left_unit": compose(unit(*target(q[0])), q[0]) == q[0],
        "right_unit": compose(q[0], unit(*source(q[0]))) == q[0],
        "left_inverse": compose(invert(q[0]), q[0]) == unit(*source(q[0])),
        "right_inverse": compose(q[0], invert(q[0])) == unit(*target(q[0])),
        "involution": invert(invert(q[0])) == q[0],
        "retraction": retract(unit(g, points[0])) == unit(g, points[0]),
        "unit_fixed": invert(unit(g, points[1])) == unit(g, points[1]),
        "nonunit_not_fixed": invert(q[0]) != q[0],
    }
    if not all(laws.values()):
        raise ArithmeticError("global rational groupoid pilot failed")
    jets = rotation_jets_at_meridian()
    return {
        "input_sort": "S1-S2HamiltonianCarrier",
        "output_sort": "NativeHamiltonianMomentGroupoid",
        "coefficient": "real symplectic geometry; exact rational global sample",
        "moment": "mu=-height; negative infinitesimal generator",
        "ambient_form": "dtheta wedge dp - dphi wedge dz + dpsi wedge dw",
        "embedding_pullback": string_matrix(isotropic),
        "inversion_antisymplectic_residual": string_matrix(anti),
        "multiplicativity_residual_zero": mult == parts,
        "global_rational_laws": laws,
        "wrong_moment_pullback": string_matrix(wrong_moment),
        "wrong_cotangent_pullback": string_matrix(wrong_cotangent),
        "dimensions": {"ambient": 6, "lagrangian": 3},
        "actual_response_jets": {k: [str(x) for x in v] if isinstance(v, tuple) else str(v)
                                 for k, v in jets.items()},
        "topology": {"lagrangian": "S1 x S2", "ambient": "S1 x R x S2 x S2",
                     "pi1_inclusion": "Z to Z, identity", "sphere_w2": 0,
                     "sphere_spin_structures": 1, "lagrangian_spin_structures": 2},
        "authority": "written receiver-local proof plus exact sample identities",
        "floer_unobstructedness_proved": False,
        "categorical_receiver_comparison_supplied": False,
    }


def lattice_certificate():
    lifts = reduction_lifts()
    # Independent exhaustive512-matrix enumeration checks the reduction group.
    exhaustive = {tuple(tuple(v[3*i+j] for j in range(3)) for i in range(3))
                  for v in product((0, 1), repeat=9)
                  if det(tuple(tuple(v[3*i+j] for j in range(3)) for i in range(3))) % 2}
    if set(lifts) != exhaustive or len(lifts) != 168:
        raise ArithmeticError("SL3(F2) enumeration mismatch")
    astab = [x for x in exhaustive if tuple(x[i][0] for i in range(3)) == (1, 0, 0)]
    bstab = [x for x in exhaustive if x[0] == (1, 0, 0)]
    for x, lift in lifts.items():
        if det(lift) != 1 or mod2(lift) != x:
            raise ArithmeticError("integral lift mismatch")
    if len(astab) != 24 or len(bstab) != 24:
        raise ArithmeticError("stabilizer counts")
    gens = [eye(3)]+[elementary(i, j, n) for i in range(3) for j in range(3)
                     if i != j for n in (-1, 1)]
    agens = [eye(3)]+[elementary(i, j, n*(2 if j == 0 else 1))
                      for i in range(3) for j in range(3)
                      if i != j for n in (-1, 1)]
    checks = {"endpoint_cocycle_triples": 0, "ratio_pairs": 0,
              "delta_pairs": 0, "left_projective_pairs": 0,
              "commuting_action_pairs": 0, "right_adjoint_projective_pairs": 0}
    for c in (mu, omega):
        for a, b, d in product(gens, repeat=3):
            if phase(c(a, b)+c(mm(a, b), d)) != phase(c(b, d)+c(a, mm(b, d))):
                raise ArithmeticError("cocycle failed")
            checks["endpoint_cocycle_triples"] += 1
    for a, b in product(agens, repeat=2):
        if phase(sigma(a)+sigma(b)) != phase(beta(a, b)+sigma(mm(a, b))):
            raise ArithmeticError("ratio representation failed")
        checks["ratio_pairs"] += 1
        if delta(mm(a, b)) != mm(delta(a), delta(b)) or delta_inverse(delta(a)) != a:
            raise ArithmeticError("subgroup isomorphism failed")
        checks["delta_pairs"] += 1
    model = LatticeCorrespondence()
    bases = [(i, lam) for i in range(7) for lam in gens[:4]]
    for s, t, basis in product(gens, gens, bases):
        zt, bt = model.left(t, basis)
        zs, bs = model.left(s, bt)
        zst, bst = model.left(mm(s, t), basis)
        if bs != bst or phase(zs+zt) != phase(mu(s, t)+zst):
            raise ArithmeticError("left module identity")
        checks["left_projective_pairs"] += 1
        zr, br = model.right(t, basis)
        zl, bl = model.left(s, br)
        zl2, bl2 = model.left(s, basis)
        zr2, br2 = model.right(t, bl2)
        if bl != br2 or phase(zr+zl) != phase(zl2+zr2):
            raise ArithmeticError("commuting left/right actions")
        checks["commuting_action_pairs"] += 1
        zt, bt = model.right_adjoint(t, basis)
        zs, bs = model.right_adjoint(s, bt)
        zst, bst = model.right_adjoint(mm(s, t), basis)
        if bs != bst or phase(zs+zt) != phase(-omega(s, t)+zst):
            raise ArithmeticError("right-adjoint multiplier")
        checks["right_adjoint_projective_pairs"] += 1
    # Explicit nonzero ratio, and a would-be transport outside A.
    a, b = elementary(1, 2), elementary(2, 0, 2)
    ratio = beta(a, b)
    if ratio != F(1, 7) or ratio == phase(mu(a, b)+omega(delta(a), delta(b))):
        raise ArithmeticError("ratio hostile lacks separating phase")
    return {
        "input_sort": "SL3ZFiniteIndexCocycleData",
        "output_sort": "NativeTwistedLatticeCorrespondence",
        "groups": "Gamma=Lambda=SL3(Z)", "conjugator": [[2, 0, 0], [0, 1, 0], [0, 0, 1]],
        "A": "a21,a31 even; mod2 line stabilizer of e1",
        "B": "b12,b13 even; mod2 plane stabilizer of span(e2,e3)",
        "reduction_group_order": 168, "stabilizer_orders": [24, 24], "indices": [7, 7],
        "integral_A_representatives": [list(map(list, r)) for r in model.reps],
        "left_dimension": 7, "right_dimension": 7, "fiber_dimension": 1,
        "trace_convention": "unnormalized matrix trace; regular factor module has dimension1",
        "hilbert_space": "direct sum of7 copies of l2(SL3(Z)); infinite-dimensional over C",
        "cocycles": {"mu": "d(exp(2pi i gamma12/5))", "omega": "d(exp(2pi i lambda21/7))",
                     "sigma": "exp(2pi i (a12/5 - delta(a)21/7))", "cohomology": "both endpoint classes and ratio class trivial"},
        "nonconstant_endpoint_phases": {
            "mu_E13_E32": str(mu(elementary(0, 2), elementary(2, 1))),
            "omega_E23_E31": str(omega(elementary(1, 2), elementary(2, 0)))},
        "exact_check_counts": checks,
        "hostile": {"ratio_phase": str(ratio), "wrong_product_phase": str(phase(mu(a, b)+omega(delta(a), delta(b)))),
                    "outside_A": list(map(list, elementary(1, 0))),
                    "outside_A_conjugate_entry21": "1/2"},
        "authority": "written elementary receiver-local reconstruction and exact finite checks",
        "arithmetic_exhaustion_proved": False,
        "nontrivial_cocycle_cohomology_produced": False,
        "boundary_or_building_comparison_supplied": False,
    }


def fixture(mode="moment"):
    if mode not in MODES:
        raise ValueError("named moment or lattice mode required")
    common = {"schema": INPUT_SORT, "mode": mode}
    if mode == "moment":
        return dict(common, moment_receiver="S1-S2-action-groupoid", coefficient="real",
                    negative_generator=True, cotangent_sign="+omega_can", moment="minus-height")
    return dict(common, lattice_receiver="SL3Z-diag211-correspondence",
                module_trace="unnormalized", cocycle_claim="explicit-coboundaries")


def receive_packet(packet):
    if not isinstance(packet, dict) or packet.get("mode") not in MODES:
        raise ValueError("named mode required")
    expected = fixture(packet["mode"])
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                         for k, v in expected.items()):
        raise ValueError("named receiver and exact guard declarations required")
    result = moment_certificate() if packet["mode"] == "moment" else lattice_certificate()
    result["native_output_sort"] = result["output_sort"]
    result["output_sort"] = OUTPUT_SORT
    result["mode"] = packet["mode"]
    return {"schema": "Theory347ActionCorrespondenceOutput-v1", "input_sort": INPUT_SORT,
            "output_sort": OUTPUT_SORT, "automatic_promotions": 0, "accepted": True,
            "analysis": {"result": result},
            "authority": "exact computational receipts plus written local proofs; no global imported promotion"}


def certificate():
    return {"schema": "Theory347ActionsCertificate-v1", "automatic_promotions": 0,
            "moment": receive_packet(fixture("moment")),
            "lattice": receive_packet(fixture("lattice"))}
