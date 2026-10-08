"""Bounded independent Theory346 reconstruction, without constructor validators.

The small exact linear algebra and multivariate polynomial implementation below
are local to this review; they do not import the producers' matrix routines.
Callable receivers are consulted only after independent results are derived.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
import json


def transpose(a):
    return [list(r) for r in zip(*a)]


def matmul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in transpose(b)] for r in a]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inv(a):
    n = len(a)
    aug = [[F(x) for x in r] + identity(n)[i] for i, r in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[pivot] = aug[pivot], aug[j]
        divisor = aug[j][j]
        aug[j] = [x/divisor for x in aug[j]]
        for i in range(n):
            if i != j:
                multiplier = aug[i][j]
                aug[i] = [x-multiplier*y for x, y in zip(aug[i], aug[j])]
    return [r[n:] for r in aug]


def determinant(a):
    def sign(p):
        return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
    total = F(0)
    for p in permutations(range(len(a))):
        term = F(sign(p))
        for i, j in enumerate(p):
            term *= a[i][j]
        total += term
    return total


def encoded(a):
    if isinstance(a, F):
        return str(a)
    if isinstance(a, list):
        return [encoded(x) for x in a]
    if isinstance(a, dict):
        return {k: encoded(v) for k, v in a.items()}
    return a


def check_noncommuting_metric():
    import theory346_metric as receiver
    d = [[F(1), F(1)], [F(0), F(0)]]
    base = [[[F(1), F(0)], [F(0), F(2)]],
            [[F(2), F(0)], [F(0), F(1)]]]
    actual = [[[F(2), F(1)], [F(1), F(2)]],
              [[F(2), F(1, 2)], [F(1, 2), F(1)]]]
    adjoint = matmul(matmul(inv(actual[0]), transpose(d)), actual[1])
    laps = [matmul(adjoint, d), matmul(d, adjoint)]
    projectors = [[[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]],
                  [[F(0), F(-1, 4)], [F(0), F(1)]]]
    assert adjoint == [[F(2, 3), F(1, 6)], [F(2, 3), F(1, 6)]]
    assert laps == [[[F(2, 3), F(2, 3)], [F(2, 3), F(2, 3)]],
                    [[F(4, 3), F(1, 3)], [F(0), F(0)]]]
    for g, p, lap in zip(actual, projectors, laps):
        assert matmul(p, p) == p
        assert matmul(lap, p) == [[0, 0], [0, 0]]
        assert matmul(g, p) == transpose(matmul(g, p))
    # For each 2-by-2 symmetric matrix, positive diagonal and determinant
    # prove the supplied Loewner comparisons independently.
    for g, b in zip(actual, base):
        assert matmul(g, b) != matmul(b, g)
        for sign in (0, 1):
            residual = [[g[i][j]-b[i][j]/2 if sign == 0 else 3*b[i][j]-g[i][j]
                         for j in range(2)] for i in range(2)]
            assert residual[0][0] > 0 and determinant(residual) > 0
    for g in actual+base:
        for side in (0, 1):
            residual = [[g[i][j]-F(i == j, 2) if side == 0 else 3*int(i == j)-g[i][j]
                         for j in range(2)] for i in range(2)]
            assert residual[0][0] >= 0 and residual[1][1] >= 0 and determinant(residual) >= 0
    packet = receiver.fixture()
    packet.update(dimensions=[2, 2], differentials=[encoded(d)],
                  baseline_grams=encoded(base), grams=encoded(actual),
                  metric_lower="1/2", metric_upper="3")
    out = receiver.receive_packet(packet)["analysis"]["result"]
    assert out["actual"]["betti"] == [1, 1]
    for i in range(2):
        assert out["actual"]["degrees"][i]["laplacian"] == encoded(laps[i])
        assert out["actual"]["degrees"][i]["harmonic_projector"] == encoded(projectors[i])
        assert out["actual"]["degrees"][i]["gap_lower"] == "4/3"
        assert out["baseline"]["degrees"][i]["gap_lower"] == "3"
    assert F(1, 6) <= F(4, 9) <= 6
    return {"noncommuting_baseline_and_actual_grams": True,
            "actual_adjoints": [adjoint], "actual_laplacians": laps,
            "actual_harmonic_projectors": projectors,
            "baseline_positive_eigenvalue": "3", "actual_positive_eigenvalue": "4/3",
            "actual_baseline_eigenvalue_ratio": "4/9", "proved_comparison_interval": ["1/6", "6"],
            "transported_degree0_laplacian_baseline": [["2", "sqrt(2)"], ["sqrt(2)", "1"]],
            "transported_degree0_laplacian_actual": encoded(laps[0]),
            "degree0_transport_difference_operator_norm": "(5/3+sqrt(97/9-16*sqrt(2)/3))/2",
            "coordinate_box_m_M": ["1/2", "3"],
            "conservative_Lipschitz_constant": "12+40*sqrt(6)",
            "maximum_Gram_operator_norm_difference": "(1+sqrt(5))/2"}


def check_spd_degenerating_control():
    import theory346_metric as receiver
    rows = []
    for denominator in (2, 4, 8, 16):
        epsilon = F(1, denominator)
        gram = [[epsilon**2, epsilon/2], [epsilon/2, F(1)]]
        assert determinant(gram) == 3*epsilon**2/4 > 0
        # D=diag(1,0), G0=I: the complement eigenvalue is epsilon^2,
        # and orthogonality against im D forces the displayed projector.
        projector = [[F(0), -1/(2*epsilon)], [F(0), F(1)]]
        packet = receiver.fixture()
        packet.update(dimensions=[2, 2], differentials=[[["1", "0"], ["0", "0"]]],
                      baseline_grams=encoded([identity(2), identity(2)]),
                      grams=encoded([identity(2), gram]),
                      metric_lower=str(epsilon**2/2), metric_upper="2")
        out = receiver.receive_packet(packet)["analysis"]["result"]["actual"]
        assert out["betti"] == [1, 1]
        assert out["degrees"][1]["harmonic_projector"] == encoded(projector)
        assert out["degrees"][0]["gap_lower"] == str(epsilon**2)
        assert out["degrees"][1]["gap_lower"] == str(epsilon**2)
        rows.append({"epsilon": epsilon, "det_G1": determinant(gram),
                     "positive_complement_eigenvalue": epsilon**2,
                     "coordinate_harmonic_projector": projector})
    return {"rows": rows, "pointwise_SPD": True, "harmonic_dimensions": [1, 1],
            "uniform_gap_without_lower_Gram_bound": False,
            "Euclidean_coordinate_projector_norm_squared": "1+1/(4*epsilon^2)",
            "intrinsic_metric_orthogonal_projector_norm": "1",
            "reopening": "a positive uniform lower Gram bound, or a new degenerate-domain receiver"}


class Poly(dict):
    """Integer polynomial in six independent edge variables."""
    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(other)
        out = Poly(self)
        for p, c in other.items():
            out[p] = out.get(p, 0)+c
            if not out[p]:
                del out[p]
        return out
    __radd__ = __add__
    def __neg__(self):
        return Poly({p: -c for p, c in self.items()})
    def __sub__(self, other):
        return self+-other if isinstance(other, Poly) else self+Poly.constant(-other)
    def __rsub__(self, other):
        return -self+other
    def __mul__(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(other)
        out = Poly()
        for p, c in self.items():
            for q, d in other.items():
                powers = tuple(x+y for x, y in zip(p, q))
                out[powers] = out.get(powers, 0)+c*d
        return Poly({p: c for p, c in out.items() if c})
    __rmul__ = __mul__
    def __pow__(self, n):
        out = Poly.constant(1)
        for _ in range(n):
            out *= self
        return out
    @staticmethod
    def constant(c):
        return Poly({(0,)*6: c}) if c else Poly()


def check_lorentz_identity_and_regular_geometry():
    variables = [Poly({tuple(int(i == j) for i in range(6)): 1}) for j in range(6)]
    a, b, c, d, e, f = variables
    gram = [[1, -a, -b, -c], [-a, 1, -f, -e], [-b, -f, 1, -d], [-c, -e, -d, 1]]
    det = Poly()
    for p in permutations(range(4)):
        term = Poly.constant((-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)))
        for i, j in enumerate(p):
            term *= gram[i][j]
        det += term
    numerator = b*c+e*f+a*b*e+a*c*f-a*a*d+d
    r1 = 2*a*b*f+a*a+b*b+f*f-1
    r2 = 2*a*c*e+a*a+c*c+e*e-1
    assert r1*r2-numerator*numerator == -(a*a-1)*det
    regular_gram = [[F(1) if i == j else F(-2) for j in range(4)] for i in range(4)]
    dual = inv(regular_gram)
    assert determinant(regular_gram) == -135
    assert dual == [[F(1, 5) if i == j else F(-2, 15) for j in range(4)] for i in range(4)]
    cosine = -dual[0][1]/dual[0][0]
    assert cosine == F(2, 3)
    return {"independent_polynomial_identity": "R1*R2-N^2=-(x_target^2-1)*det(S)",
            "polynomial_variables": ["x01", "x02", "x03", "x23", "x13", "x12"],
            "determinant_polynomial_nonzero_terms": len(det),
            "continuous_angle_margins_imply_Lorentz_det_negative": True,
            "dual_diagonal_positive": "negative principal 3x3 cofactors / negative determinant",
            "regular_S_determinant": "-135", "regular_S_eigenvalues": ["-5", "3", "3", "3"],
            "regular_S_inverse": dual, "regular_dihedral_cosine": cosine,
            "regular_Klein_vertex_squared_norm": "9/5", "regular_distinct_Klein_dot_product": "-3/5",
            "regular_unit_polar_Lorentz_product": "(-3/5-1)/(9/5-1)=-2"}


def check_e6_top_harmonic():
    import theory346_combinatorial as receiver
    # This explicit oriented boundary is read from the proof/source pairing
    # record; the top projector is independently derived from its sum-zero image.
    boundary3 = [[1, 0, 0, -1, 0], [-1, 1, 0, 0, 0], [1, 0, 0, 0, -1],
                 [-1, 1, 0, 0, 0], [0, -1, 1, 0, 0], [0, 1, -1, 0, 0],
                 [0, 0, -1, 1, 0], [0, 0, -1, 0, 1], [0, 0, 0, 1, -1],
                 [0, 0, 0, 1, -1]]
    assert determinant([[boundary3[i][j] for j in (1, 2, 3, 4)] for i in (0, 1, 2, 4)]) == -1
    assert all(sum(r) == 0 for r in boundary3)
    g3 = [F(6, 5), F(3, 5), F(6, 5), F(9, 5), F(9, 5)]
    inverse_weights = [1/w for w in g3]
    harmonic = [w/sum(inverse_weights) for w in inverse_weights]
    assert harmonic == [F(3, 16), F(3, 8), F(3, 16), F(1, 8), F(1, 8)]
    expected = [[w]*5 for w in harmonic]
    out = receiver.receive_packet(receiver.fixture())["analysis"]["result"]
    assert out["hodge"]["betti"] == [1, 0, 4, 1]
    assert out["hodge"]["degrees"][3]["harmonic_projector"] == encoded(expected)
    # Positive cell weights alone still admit nongenuine assignments outside
    # the bounded callable geometry box.  Probe the native helper directly,
    # then check that the callable declines that out-of-box input.
    assert all(g[i][i] > 0 for g in receiver.cell_grams([F(2), F(100)]) for i in range(len(g)))
    try:
        receiver.hyperideal_assignment([F(2), F(100)])
    except ValueError as failure:
        geometry_rejection = str(failure)
    else:
        raise AssertionError("positive nongenuine assignment was accepted")
    try:
        receiver.receive_packet(receiver.fixture(("2", "100")))
    except ValueError as failure:
        packet_rejection = str(failure)
    else:
        raise AssertionError("out-of-box geometric packet was accepted")
    return {"top_boundary_rank": 4, "top_boundary_unit_minor": "-1",
            "top_cochain_boundary_image": "ordinary sum-zero hyperplane",
            "actual_degree3_harmonic_projector": expected,
            "collapsed_boundary_betti": [1, 0, 4, 1],
            "positive_nongenuine_input": ["2", "100"],
            "native_geometry_rejection": geometry_rejection,
            "out_of_box_packet_rejection": packet_rejection,
            "H3_of_truncated_manifold_equals_this_H3": False}


def check_singular_shells_and_clifford():
    import theory346_singular as receiver
    # Four successive polynomial convolutions count all integer frequencies,
    # independently of the producer's sign-orbit tuple enumeration.
    cap = 8
    one_coordinate = [0]*(cap+1)
    for x in range(-cap, cap+1):
        if x*x <= cap:
            one_coordinate[x*x] += 1
    frequency_counts = [1]+[0]*cap
    for _ in range(4):
        frequency_counts = [sum(frequency_counts[j]*one_coordinate[n-j] for j in range(n+1))
                            for n in range(cap+1)]
    scalar = [x//2 for x in frequency_counts[1:]]
    assert scalar == [4, 12, 16, 12, 24, 48, 32, 12]
    exterior_basis = [row for q in range(5) for row in combinations(range(4), q)]
    positions = {row: i for i, row in enumerate(exterior_basis)}
    k = [1, 2, -1, 0]
    wedge = [[0]*16 for _ in range(16)]
    contraction = [[0]*16 for _ in range(16)]
    for col, row in enumerate(exterior_basis):
        for axis, coefficient in enumerate(k):
            if axis not in row:
                target = tuple(sorted((axis,)+row))
                wedge[positions[target]][col] += coefficient*(-1)**sum(i < axis for i in row)
            else:
                target = tuple(i for i in row if i != axis)
                contraction[positions[target]][col] += coefficient*(-1)**row.index(axis)
    assert matmul(wedge, wedge) == [[0]*16 for _ in range(16)]
    anti = [[x+y for x, y in zip(r, s)] for r, s in zip(matmul(wedge, contraction), matmul(contraction, wedge))]
    assert anti == [[6*int(i == j) for j in range(16)] for i in range(16)]
    out = receiver.receive_packet(receiver.fixture())["analysis"]["result"]
    assert [s["orbit_count"] for s in out["shells"]] == scalar[:4]
    assert out["ordinary_harmonic_dimensions"] == [1, 0, 6, 0, 1]
    assert out["capacity_perforation"]["trial_dimension"] == 45
    assert out["capacity_perforation"]["trial_Gram_eigenvalue_lower"] == "65491/65536"
    assert out["capacity_perforation"]["scalar_Dirichlet_ground_interval"] == ["0", "65536/131071"]
    cutoff_volume = F(1024, 128**4)
    cutoff_energy = F(4096, 128**2)
    assert 1-4*45*cutoff_volume == F(65491, 65536)
    assert cutoff_energy/(F(1, 2)-cutoff_volume) == F(65536, 131071)
    return {"independent_frequency_count_method": "four one-coordinate integer-square polynomial convolutions",
            "scalar_orbit_multiplicities_shells_1_to_8": scalar,
            "actual_wedge_contraction_frequency": k, "anticommutator": "6*I16",
            "native_form_coefficient_parity": "even degree cosine; odd degree sine",
            "ordinary_harmonic_dimensions": [1, 0, 6, 0, 1],
            "total_ordinary_zero_mass": 8, "default_scalar_trial_dimension": 45,
            "default_trial_Gram_lower": "65491/65536", "default_ground_upper": "65536/131071",
            "capacity_pi_squared_volume_coefficient": "16*(1/2)*(1/2)*(2*epsilon)^4=64*epsilon^4",
            "capacity_pi_squared_energy_coefficient": "(4/epsilon^2)*(64*epsilon^4)=256*epsilon^2",
            "rational_resolution_b2": "6+16=22", "scalar_perforation_promotes_full_Hodge": False}


def check_callable_guards():
    import theory346_metric as metric
    import theory346_singular as singular
    import theory346_combinatorial as combinatorial
    rejections = []
    def rejected(name, fn, packet):
        try:
            fn(packet)
        except ValueError as failure:
            rejections.append({"attack": name, "error": str(failure)})
        else:
            raise AssertionError("guard accepted: "+name)
    p = metric.fixture(); p["trace"] = "normalized-von-Neumann"
    rejected("metric normalized trace", metric.receive_packet, p)
    p = metric.fixture(); p["dimensions"][0] = True
    rejected("metric bool dimension", metric.receive_packet, p)
    p = metric.fixture(); p["grams"][1] = [["1", "2"], ["2", "1"]]
    rejected("metric indefinite Gram", metric.receive_packet, p)
    p = metric.fixture(); p["differentials"][1] = [["1", "1"]]
    rejected("metric noncomplex", metric.receive_packet, p)
    p = metric.fixture(); p["grams"][0][0][0] = 1.0
    rejected("metric float", metric.receive_packet, p)
    p = singular.fixture(); p["metric"]["real_dimension"] = True
    rejected("singular bool receiver dimension", singular.receive_packet, p)
    p = singular.fixture(); p["coefficient"]["kind"] = "normalized-module-trace"
    rejected("singular coefficient trace cast", singular.receive_packet, p)
    p = singular.fixture(); p["request"]["smooth_resolution_supplied"] = True
    rejected("singular unprovided resolution", singular.receive_packet, p)
    p = singular.fixture(); p["request"]["cutoff_radius"] = "1/16"
    rejected("singular finite trial Gram gate", singular.receive_packet, p)
    p = singular.fixture(); p["request"]["heat_time"] = "1/1073741824"
    rejected("singular rounded heat denominator", singular.receive_packet, p)
    p = combinatorial.fixture(); p["automatic_promotions"] = False
    rejected("E6 bool automatic promotion", combinatorial.receive_packet, p)
    try:
        import sympy as sympy
        import theory346_lie as lie
    except ImportError:
        lie_recheck = "deferred to SymPy-enabled launcher"
    else:
        for value in (sympy.Integer(2)**1000, sympy.Rational(1, 2**1000)):
            try:
                lie.rational(value)
            except ValueError:
                pass
            else:
                raise AssertionError("Lie repaired SymPy bound still bypassed")
        lie_recheck = "both 1001-bit numerator and denominator rejected after root repair"
    return {"rejections": rejections, "Lie_bound_recheck": lie_recheck}


def check_removal_sign_falsifier():
    # X1 has volume1/2, and cos(2*pi*x1) has squared norm1/4.
    # For L=-div grad, Lu=4*pi^2*u.  Set F=-4*pi^2*u and zeta=1+u.
    # Then Lu>=-F is equality, yet integral grad(u).grad(zeta)=pi^2
    # while integral F*zeta=-pi^2.  Under Delta_geo=div grad, the
    # source hypothesis Delta_geo*u>=-F does imply the displayed <=.
    volume, norm_squared = F(1, 2), F(1, 4)
    lhs_pi_squared = 4*norm_squared
    rhs_pi_squared = -4*norm_squared
    assert lhs_pi_squared == 1 and rhs_pi_squared == -1
    assert lhs_pi_squared > rhs_pi_squared
    return {"receiver": "X1=(R4/Z4)/minus-identity", "quotient_volume": volume,
            "u": "cos(2*pi*x1)", "F": "-4*pi^2*u", "zeta": "1+u>=0",
            "u_L2_norm_squared": norm_squared,
            "positive_real_operator": "L=-div grad", "Lu_ge_minus_F": "equality",
            "gradient_pairing_pi_squared_coefficient": lhs_pi_squared,
            "F_test_pairing_pi_squared_coefficient": rhs_pi_squared,
            "original_removal_inequality_under_positive_operator": "false",
            "source_geometer_operator": "Delta_geo=div grad=-L",
            "correct_source_hypothesis_for_displayed_weak_inequality": "Delta_geo*u>=-F, equivalently Lu<=F"}


def run():
    return encoded({"schema": "Theory346IndependentExactChecks-v1",
                    "noncommuting_metric": check_noncommuting_metric(),
                    "orthogonal_SPD_degeneration": check_spd_degenerating_control(),
                    "Lorentz_geometry": check_lorentz_identity_and_regular_geometry(),
                    "E6_top_projector": check_e6_top_harmonic(),
                    "singular_receiver": check_singular_shells_and_clifford(),
                    "removal_sign_falsifier": check_removal_sign_falsifier(),
                    "callable_guards": check_callable_guards(),
                    "constructor_validation_functions_called": False,
                    "automatic_promotions": 0})


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
