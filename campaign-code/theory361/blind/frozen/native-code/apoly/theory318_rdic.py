"""Actual right-module cochains, diffuse filling, and chart chain transport.

The finite arithmetic checks certificates for a written measured-operator
proof; it does not numerically certify closed range or infinite-dimensional
cohomology. All input fields are literal and receiver-bound.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path


SCHEMA = "Theory318RDICInput-v1"
RECEIVER = "weighted-marked-ruler-right-module-cochains"
COEFFICIENT = "L-infinity((0,t),M_n(C))"
J = [[-1, 1, -1], [-1, -3, 3], [2, 0, 0], [-1, 1, -1]]
S = [[-1, 0, 0, 1]]
V = [[0], [1], [1]]
H = [[3], [2], [4], [3]]
RESIDUAL = [[1], [-1], [1], [1]]


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("canonical bounded rational string required")
    if not value or any(c not in "-0123456789/" for c in value):
        raise ValueError("rational numeral, not an expression")
    try:
        q = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("rational numeral required") from None
    if str(q) != value or max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 128:
        raise ValueError("canonical rational within 128 bits required")
    return q


def matrix(value, rows, cols):
    if type(value) is not list or len(value) != rows:
        raise ValueError("literal matrix row count")
    if any(type(row) is not list or len(row) != cols for row in value):
        raise ValueError("literal matrix column count")
    return [[rational(x) for x in row] for row in value]


def transpose(a):
    return [list(row) for row in zip(*a)]


def zeros(m, n):
    return [[F(0) for _ in range(n)] for _ in range(m)]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def multiply(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scale(a, q):
    return [[q * x for x in row] for row in a]


def subtract(a, b):
    return add(a, scale(b, -1))


def rank(a):
    a = [[F(x) for x in row] for row in a]
    i = 0
    for j in range(len(a[0])):
        pivot = next((k for k in range(i, len(a)) if a[k][j]), None)
        if pivot is None:
            continue
        a[i], a[pivot] = a[pivot], a[i]
        v = a[i][j]
        a[i] = [x / v for x in a[i]]
        for k in range(len(a)):
            if k != i:
                q = a[k][j]
                a[k] = [x - q * y for x, y in zip(a[k], a[i])]
        i += 1
        if i == len(a):
            break
    return i


def inverse(a):
    n = len(a)
    b = [[F(x) for x in row] + unit for row, unit in zip(a, identity(n))]
    for j in range(n):
        pivot = next((i for i in range(j, n) if b[i][j]), None)
        if pivot is None:
            raise ValueError("invertible matrix required")
        b[j], b[pivot] = b[pivot], b[j]
        q = b[j][j]
        b[j] = [x / q for x in b[j]]
        for i in range(n):
            if i != j:
                q = b[i][j]
                b[i] = [x - q * y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b]


def encode(value):
    if isinstance(value, (F, int)):
        return str(value)
    return [encode(x) for x in value]


def rotation(n, k, u):
    """Smooth orthogonal gauge R(k*u), identity off its first two axes."""
    out = identity(n)
    if n == 1:
        return out
    s = k * u
    c, b = (1 - s * s) / (1 + s * s), 2 * s / (1 + s * s)
    out[0][0], out[0][1], out[1][0], out[1][1] = c, -b, b, c
    return out


def rotation_derivative(n, k, u):
    out = zeros(n, n)
    if n == 1:
        return out
    s = k * u
    c = -4 * k * s / (1 + s * s) ** 2
    b = 2 * k * (1 - s * s) / (1 + s * s) ** 2
    out[0][0], out[0][1], out[1][0], out[1][1] = c, -b, b, c
    return out


def constant_complex():
    j = [[F(x) for x in row] for row in J]
    s = [[F(x) for x in row] for row in S]
    p0 = scale(multiply(V, transpose(V)), F(1, 2))
    p1 = scale(multiply(H, transpose(H)), F(1, 38))
    q = multiply(transpose(j), j)
    k = multiply(inverse(add(q, p0)), transpose(j))
    b = scale(transpose(s), F(1, 2))
    assert multiply(s, j) == zeros(1, 3)
    assert multiply(k, j) == subtract(identity(3), p0)
    assert add(multiply(j, k), multiply(b, s)) == subtract(identity(4), p1)
    assert multiply(s, b) == identity(1)
    assert multiply(s, RESIDUAL) == zeros(1, 1)
    assert multiply([[3, 1, 2, 0]], j) == zeros(1, 3)
    assert multiply([[3, 1, 2, 0]], RESIDUAL) == [[4]]
    q2, q3 = multiply(q, q), multiply(multiply(q, q), q)
    assert add(subtract(q3, scale(q2, 29)), scale(q, 152)) == zeros(3, 3)
    assert rank(q) == 2 and sum(q[i][i] for i in range(3)) == 29
    return j, s, p0, p1, k, b


def chart_analysis(parameters, u, t, supplied):
    dims = [3, 4, 1]
    bs, dbs, connections = {}, {}, {}
    for i, degree in product(range(3), range(3)):
        k = parameters[i][degree] if degree < 2 else F(0)
        bs[i, degree] = rotation(dims[degree], k, u)
        dbs[i, degree] = rotation_derivative(dims[degree], k, u)
        connections[i, degree] = scale(multiply(dbs[i, degree], transpose(bs[i, degree])), -1)
    trans, deriv = {}, {}
    for i, j, degree in product(range(3), range(3), range(3)):
        trans[i, j, degree] = multiply(bs[j, degree], transpose(bs[i, degree]))
        deriv[i, j, degree] = add(multiply(dbs[j, degree], transpose(bs[i, degree])),
                                  multiply(bs[j, degree], transpose(dbs[i, degree])))
    ds = {}
    for i in range(3):
        ds[i, 0] = multiply(multiply(bs[i, 1], J), transpose(bs[i, 0]))
        ds[i, 1] = multiply(multiply(bs[i, 2], S), transpose(bs[i, 1]))
        assert multiply(ds[i, 1], ds[i, 0]) == zeros(1, 3)
    for i, j, k, degree in product(range(3), range(3), range(3), range(3)):
        assert multiply(trans[j, k, degree], trans[i, j, degree]) == trans[i, k, degree]
    for i, j, degree in product(range(3), range(3), range(2)):
        assert multiply(ds[j, degree], trans[i, j, degree]) == multiply(trans[i, j, degree + 1], ds[i, degree])
    for i, j, degree in product(range(3), range(3), range(3)):
        v = trans[i, j, degree]
        transformed = subtract(multiply(multiply(v, connections[i, degree]), transpose(v)),
                               multiply(deriv[i, j, degree], transpose(v)))
        assert connections[j, degree] == transformed
    for degree in range(2):
        if multiply(ds[1, degree], supplied[degree]) != multiply(supplied[degree + 1], ds[0, degree]):
            raise ValueError("supplied equal-size chart maps fail the chain intertwining equation")
    if any(supplied[degree] != trans[0, 1, degree] for degree in range(3)):
        raise ValueError("supplied maps do not match the named nonconstant gauge field at this fibre")
    offsets = [F(0), t / 4, t / 8]
    return {
        "base": "(0,t), U0=(0,3t/4), U1=(t/4,t), U2=(t/8,7t/8)",
        "chart_coordinates": [str(u - b) for b in offsets],
        "base_transition": "x_j=x_i+b_i-b_j; u=x_i+b_i; dx_i=du",
        "overlap_degree": 2,
        "real_base_dimension": 1,
        "local_unweighted_d0": [encode(ds[i, 0]) for i in range(3)],
        "local_d1": [encode(ds[i, 1]) for i in range(3)],
        "cochain_cocycle_checks": 81,
        "chain_intertwining_checks": 18,
        "connection_transformation_checks": 27,
        "transition_01": [encode(trans[0, 1, degree]) for degree in range(3)],
        "transition_derivative_01": [encode(deriv[0, 1, degree]) for degree in range(3)],
        "plain_spatial_derivative_has_overlap_defect": any(
            deriv[i, j, degree] != zeros(dims[degree], dims[degree])
            for i, j, degree in product(range(3), range(3), range(3))),
        "connection_domain": "smooth local sections only, not all L-infinity or L2 sections",
        "connection_parallel_d0": "nabla_Hom(d0_i)=w'(u) B_i^1 J (B_i^0)^*",
        "gauge_trivial_bundle": True,
        "spatial_differential_total_complex_constructed": False,
    }


def example_packet():
    t, u = F(1), F(1, 2)
    parameters = [[F(0), F(0)], [F(1), F(-1)], [F(-1), F(2)]]
    supplied = [multiply(rotation(n, parameters[1][degree] if degree < 2 else F(0), u),
                         transpose(rotation(n, parameters[0][degree] if degree < 2 else F(0), u)))
                for degree, n in enumerate([3, 4, 1])]
    return {
        "schema": SCHEMA, "receiver": RECEIVER, "coefficient": COEFFICIENT,
        "handedness": "right", "projection": [["1", "0"], ["0", "0"]],
        "support_measure": str(t), "weight_exponent": "1", "weight_amplitude": "1",
        "d0": encode(J), "d1": encode(S), "chart_gauges": encode(parameters),
        "fibre": str(u), "supplied_transition_01": encode(supplied),
    }


def receive_packet(packet):
    keys = {"schema", "receiver", "coefficient", "handedness", "projection",
            "support_measure", "weight_exponent", "weight_amplitude", "d0", "d1",
            "chart_gauges", "fibre", "supplied_transition_01"}
    if type(packet) is not dict or set(packet) != keys:
        raise ValueError("exact RDIC literal input fields required")
    if packet["schema"] != SCHEMA or packet["receiver"] != RECEIVER or packet["coefficient"] != COEFFICIENT:
        raise ValueError("named weighted marked-ruler coefficient receiver required")
    if packet["handedness"] != "right":
        raise ValueError("right-module handedness required")
    rawp = packet["projection"]
    if type(rawp) is not list or not 1 <= len(rawp) <= 4:
        raise ValueError("actual projection in M_n, 1<=n<=4")
    n = len(rawp)
    p = matrix(rawp, n, n)
    if multiply(p, p) != p or transpose(p) != p:
        raise ValueError("actual rational orthogonal projection required")
    k = rank(p)
    if not k or sum(p[i][i] for i in range(n)) != k:
        raise ValueError("nonzero projection with its actual rank required")
    j, s = matrix(packet["d0"], 4, 3), matrix(packet["d1"], 1, 4)
    if multiply(s, j) != zeros(1, 3):
        raise ValueError("nonzero square: d1 d0 != 0")
    if j != J or s != S:
        raise ValueError("the actual Theory306 deformation complex is required")
    t, a, c, u = (rational(packet[key]) for key in
                  ("support_measure", "weight_exponent", "weight_amplitude", "fibre"))
    if not 0 < t <= 1 or a < 0 or c <= 0:
        raise ValueError("0<t<=1, bounded power exponent a>=0, positive amplitude")
    if not t / 4 < u < 3 * t / 4:
        raise ValueError("fibre lies in the actual common triple overlap")
    parameters = matrix(packet["chart_gauges"], 3, 2)
    raw = packet["supplied_transition_01"]
    if type(raw) is not list or len(raw) != 3:
        raise ValueError("supplied transition in each integer cochain degree")
    supplied = [matrix(raw[degree], dim, dim) for degree, dim in enumerate([3, 4, 1])]
    _, _, p0, p1, contraction, section = constant_complex()
    charts = chart_analysis(parameters, u, t, supplied)
    taup, theta = F(k, n), F(k, n) * t
    return {
        "schema": "NativeRDICModuleCohomology-v1", "input": deepcopy(packet),
        "status": "constructed-cochain-complex-and-filling-analysis",
        "coefficient_algebra": COEFFICIENT, "module": "E=pA, right multiplication",
        "trace": "integral_0^t Tr_n(-)/n du; base measure is not renormalized",
        "projection_rank": k, "matrix_size": n, "fibre_projection_trace": str(taup),
        "module_trace_dimension": str(theta), "cochain_degrees": [0, 1, 2],
        "cochain_trace_dimensions": [str(m * theta) for m in [3, 4, 1]],
        "d0": "c*u^a*J", "d1": "S", "square_zero": True,
        "bounded_operator_domain": "all E^3->E^4->E and all corresponding L2 realizations",
        "reduction_topology": "L2 norm closure; equivalently the support projection, not L-infinity norm closure",
        "reduced_cohomology_trace_dimensions": [str(theta), str(theta), "0"],
        "harmonic_projections": [encode(p0), encode(p1), [["0"]]],
        "unweighted_contraction": encode(contraction), "degree2_section": encode(section),
        "weighted_contraction": "u^(-a)*K/c, on its actual multiplication-operator domain",
        "image_closed": a == 0,
        "all_reduced_zero_cycles_have_L2_primitive": a == 0,
        "constant_test_cycle": ["-1", "-1", "2", "-1"],
        "test_cycle_reduced_zero": True,
        "test_cycle_in_bounded_image_norm_closure": a == 0,
        "test_cycle_L2_primitive_exists": a < F(1, 2),
        "test_cycle_bounded_primitive_exists": a == 0,
        "test_cycle_minimal_primitive": "(1,0,0) tensor p /(c*u^a)",
        "test_cycle_minimal_primitive_norm_squared":
            "(rank(p)/n)*t^(1-2*a)/(c^2*(1-2*a))" if a < F(1, 2) else "infinity",
        "all_closed_cycles_fill": False,
        "native_obstruction_pairing": encode(scale(p, 4)),
        "native_obstruction_harmonic_part": ["12/19", "8/19", "16/19", "12/19"],
        "nonlinear_module_polynomial_lift_constructed": False,
        "uniform_minimal_filling_bound": a == 0,
        "optimal_uniform_bound": "1/(c*sqrt((29-sqrt(233))/2))" if a == 0 else None,
        "normalized_low_support_defect_squared": "7*c^2*epsilon^(2*a)/(2*a+1)",
        "degree1_hodge_laplacian": "w^2*J*J^*+S^*S",
        "degree1_spectral_branches": ["0", "2", "c^2*u^(2*a)*(29-sqrt(233))/2",
                                         "c^2*u^(2*a)*(29+sqrt(233))/2"],
        "degree1_positive_gap": "min(2,c^2*(29-sqrt(233))/2)" if a == 0 else "0",
        "degree1_reduced_log_determinant":
            "(rank(p)/n)*(t*log(304)+4*t*log(c)+4*a*(t*log(t)-t))",
        "degree1_determinant_class": True, "degree1_full_determinant_zero": True,
        "chart_transport": charts,
        "authority": "written operator proof with exact finite algebra and literal guard checks",
        "automatic_promotions": 0,
    }


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory306-deformation.md", "theory306-module.md", "theory318-rdic.md",
             "apoly/theory318_rdic.py", "tests/test_theory318_rdic.py"]
    cases = []
    for exponent in ["0", "1/4", "1/2", "1", "3/2"]:
        p = example_packet()
        p["weight_exponent"] = exponent
        result = receive_packet(p)
        cases.append({key: result[key] for key in
                      ["input", "module_trace_dimension", "reduced_cohomology_trace_dimensions",
                       "image_closed", "test_cycle_L2_primitive_exists", "test_cycle_bounded_primitive_exists",
                       "uniform_minimal_filling_bound", "degree1_positive_gap"]})
    return {
        "schema": "Theory318RDICCertificate-v1", "baseline": "bd5b584933c11071ea4db19db7654c45ce461434",
        "example": receive_packet(example_packet()), "power_cases": cases,
        "source_pins": [{"path": path, "sha256": hashlib.sha256((root / path).read_bytes()).hexdigest()}
                        for path in paths],
        "analytic_authority": "written proof, not numeric sampling or a Lean analytic kernel",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
