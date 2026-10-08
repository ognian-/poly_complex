"""Literal weighted ruler cochains: strata, logarithmic connection, and moments.

The finite service checks exact coordinate identities. Infinite-dimensional
claims are classifications in the accompanying written proof, not samples.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

from theory318_rdic import (J, S, RESIDUAL, add, constant_complex, encode,
    identity, matrix, multiply, rank, rational, scale, subtract, transpose,
    zeros)

SCHEMA = "Theory319RDICInput-v1"
RECEIVER = "stratified-weighted-ruler-logarithmic-totalization"
COEFFICIENT = "L-infinity((0,t),M_n(C))"


def fixture():
    _, _, p0, _, _, _ = constant_complex()
    return {
        "schema": SCHEMA, "receiver": RECEIVER, "coefficient": COEFFICIENT,
        "handedness": "right", "metric": "fixed-standard",
        "projection": [["1", "0"], ["0", "0"]],
        "base_length": "1", "zero_length": "1/4",
        "weight_kind": "flat", "weight_exponent": "1",
        "weight_amplitude": "1", "d0": encode(J), "d1": encode(S),
        "connection_numerators": [encode(subtract(identity(3), p0)),
                                   encode(zeros(4, 4)), encode(zeros(1, 1))],
    }


def receive_packet(packet):
    keys = {"schema", "receiver", "coefficient", "handedness", "metric",
            "projection", "base_length", "zero_length", "weight_kind",
            "weight_exponent", "weight_amplitude", "d0", "d1",
            "connection_numerators"}
    if type(packet) is not dict or set(packet) != keys:
        raise ValueError("exact stratified RDIC literal fields required")
    for field, expected in [("schema", SCHEMA), ("receiver", RECEIVER),
                            ("coefficient", COEFFICIENT),
                            ("handedness", "right"), ("metric", "fixed-standard")]:
        if packet[field] != expected:
            raise ValueError("named receiver, right coefficients and fixed metric required")
    raw = packet["projection"]
    if type(raw) is not list or not 1 <= len(raw) <= 4:
        raise ValueError("actual projection in M_n with 1<=n<=4 required")
    n = len(raw)
    p = matrix(raw, n, n)
    if multiply(p, p) != p or transpose(p) != p:
        raise ValueError("actual rational orthogonal projection required")
    k = rank(p)
    if not k or sum(p[i][i] for i in range(n)) != k:
        raise ValueError("nonzero actual projection required")
    j, s = matrix(packet["d0"], 4, 3), matrix(packet["d1"], 1, 4)
    if multiply(s, j) != zeros(1, 3):
        raise ValueError("cochain square is nonzero")
    if j != J or s != S:
        raise ValueError("literal inherited marked-ruler arrows required")
    t, b, a, c = [rational(packet[x]) for x in
                  ["base_length", "zero_length", "weight_exponent", "weight_amplitude"]]
    if not 0 < t <= 1 or not 0 <= b <= t or a < 0 or c <= 0:
        raise ValueError("0<t<=1, 0<=b<=t, a>=0, c>0 required")
    kind = packet["weight_kind"]
    if kind not in ("power", "flat") or (kind == "flat" and a <= 0):
        raise ValueError("power a>=0 or flat a>0 required")
    _, _, p0, p1, contraction, section = constant_complex()
    q0 = subtract(identity(3), p0)
    image_projection = multiply(j, contraction)
    conn = packet["connection_numerators"]
    if type(conn) is not list or len(conn) != 3:
        raise ValueError("three degreewise literal connection numerators required")
    bs = [matrix(conn[q], d, d) for q, d in enumerate([3, 4, 1])]
    if add(j, subtract(multiply(bs[1], j), multiply(j, bs[0]))) != zeros(4, 3):
        raise ValueError("normalized logarithmic connection fails d0 parallelism")
    if subtract(multiply(bs[2], s), multiply(s, bs[1])) != zeros(1, 4):
        raise ValueError("normalized logarithmic connection fails d1 parallelism")
    if bs != [q0, zeros(4, 4), zeros(1, 1)]:
        raise ValueError("the named canonical logarithmic connection is required")
    assert multiply(q0, q0) == q0
    assert multiply(j, q0) == j
    assert multiply(image_projection, image_projection) == image_projection
    assert add(p1, image_projection) == subtract(identity(4), multiply(section, s))
    assert sum(x*x for row in j for x in row) == 29

    tau, length = F(k, n), t-b
    empty = length == 0
    constant_positive = kind == "power" and a == 0
    closed = empty or constant_positive
    l2_fill = empty or (kind == "power" and a < F(1, 2))
    bounded_fill = closed
    det_class = empty or kind == "power" or a < 1
    alpha = "a/x" if kind == "power" else "a/x^(a+1)"
    logdet = ("tau*t*log(2)" if empty else
              "tau*(t*log(2)+L*log(152)+4*L*log(c)+4*a*(L*log(L)-L))"
              if kind == "power" else
              "tau*(t*log(2)+L*log(152)+4*L*log(c)-4*L^(1-a)/(1-a))"
              if a < 1 else "-infinity")
    return {
        "schema": "NativeStratifiedRDIC-v1", "input": deepcopy(packet),
        "status": "constructed-stratum-totalization-and-moment-separators",
        "formula_parameters": {"t": str(t), "b": str(b), "L": str(length),
                               "a": str(a), "c": str(c), "tau": str(tau)},
        "coefficient_module": "pA with right multiplication",
        "trace": "integral_0^t Tr_n(-)/n du; no base renormalization",
        "positive_stratum": "(b,t)", "zero_stratum": "(0,b)",
        "weight": "0 on (0,b); c*x^a on x=u-b>0" if kind == "power"
                  else "0 on (0,b); c*exp(-1/x^a) on x=u-b>0",
        "square_zero": True, "cochain_degrees": [0, 1, 2],
        "cohomology_and_spectral_outputs_scope": "vertical bounded cochain complex only, not spatial totalization",
        "cochain_trace_dimensions": [str(m*tau*t) for m in [3, 4, 1]],
        "reduced_cohomology_trace_dimensions": [str(tau*(t+2*b))]*2+["0"],
        "closed_image_support_trace_dimension": str(2*tau*length),
        "reduction_topology": "L2 norm closure, not L-infinity norm closure",
        "harmonic_projections_positive_stratum": [encode(p0), encode(p1), [["0"]]],
        "harmonic_projections_zero_stratum": [encode(identity(3)),
            encode(add(p1, image_projection)), [["0"]]],
        "image_closed": closed,
        "all_reduced_zero_L2_cycles_have_primitive": closed,
        "support_test_cycle": "1_(b,t)*J*e1 tensor p",
        "support_test_cycle_reduced_zero": True,
        "support_test_cycle_L2_primitive_exists": l2_fill,
        "support_test_cycle_bounded_primitive_exists": bounded_fill,
        "support_test_cycle_minimal_primitive": "1_(b,t)*e1 tensor p/w",
        "support_test_cycle_minimal_primitive_norm_squared": "0" if empty else
            "tau*L^(1-2*a)/(c^2*(1-2*a))" if l2_fill else "infinity",
        "constant_test_cycle_reduced_zero": b == 0,
        "constant_test_cycle_harmonic_norm_squared": str(7*tau*b),
        "constant_test_cycle_L2_primitive_exists": b == 0 and l2_fill,
        "native_residual_harmonic_norm_squared": str(tau*(4*b+F(32, 19)*length)),
        "all_closed_cycles_fill": False,
        "degree1_kernel_trace": str(tau*(t+2*b)),
        "degree1_positive_spectral_branches": ["2 on (0,t)",
            "w^2*(29-sqrt(233))/2 on (b,t)", "w^2*(29+sqrt(233))/2 on (b,t)"],
        "degree1_positive_gap": "2" if empty else
            "min(2,c^2*(29-sqrt(233))/2)" if closed else "0",
        "degree1_determinant_class": det_class,
        "degree1_reduced_log_determinant": logdet,
        "degree1_full_determinant_zero": True,
        "parallelism": {
            "canonical_connection": [f"({alpha})*(I-P0)", "0", "0"],
            "normalized_d0_parallel_defect": encode(zeros(4, 3)),
            "normalized_d1_parallel_defect": encode(zeros(1, 4)),
            "metric_obstruction_invariant": "tr(d0^*d0)=29*w^2",
            "fixed_metric_parallel_on_positive_stratum": empty or constant_positive,
            "stratum_totalization_constructed": True,
            "totalization_sign": "D=d_cochain+(-1)^q*d_nabla on cochain degree q",
            "connection_domain": "smooth sections on each open stratum",
            "global_smooth_totalization_constructed": b == 0 or empty,
            "rank_jump_obstructs_any_global_smooth_parallel_connection": 0 < b < t,
            "fixed_metric_global_parallel_connection_exists": empty or (b == 0 and constant_positive),
            "closed_L2_total_operator_constructed": True,
            "closed_L2_total_domain": "minimal graph closure of compactly supported smooth sections of the open strata",
            "total_operator_right_A_linear": False,
            "total_cohomology_or_spectral_gap_computed": False,
            "internal_rank_jump_boundary_glued": False,
            "measurable_coefficient_linearity_of_connection": False,
            "weighted_metric_change": "G0=P0+w^2*(I-P0); different completion if essinf w=0",
        },
        "authority": "written analytic proof plus exact rational coordinate identities",
        "automatic_promotions": 0,
    }


def certificate():
    cases = []
    for kind, a, b in [("power", "0", "0"), ("power", "1/4", "0"),
                       ("power", "1/2", "0"), ("flat", "1/2", "0"),
                       ("flat", "1", "0"), ("power", "0", "1/4"),
                       ("power", "1/4", "1/4"), ("flat", "1", "1/4"),
                       ("flat", "1", "1")]:
        p = fixture()
        p.update(weight_kind=kind, weight_exponent=a, zero_length=b)
        out = receive_packet(p)
        fields = ["formula_parameters", "cochain_trace_dimensions", "reduced_cohomology_trace_dimensions",
                  "closed_image_support_trace_dimension", "image_closed", "all_reduced_zero_L2_cycles_have_primitive",
                  "support_test_cycle_L2_primitive_exists", "support_test_cycle_bounded_primitive_exists",
                  "constant_test_cycle_reduced_zero", "constant_test_cycle_harmonic_norm_squared",
                  "degree1_determinant_class", "degree1_reduced_log_determinant", "degree1_positive_gap",
                  "native_residual_harmonic_norm_squared", "parallelism"]
        cases.append({"weight_kind": kind, **{field: out[field] for field in fields}})
    root = Path(__file__).resolve().parents[1]
    paths = ["theory318-rdic.md", "theory318-rdic.json", "theory319-blind-rdic.md",
             "theory319-rdic.md", "apoly/theory318_rdic.py", "apoly/theory319_rdic.py",
             "tests/test_theory319_rdic.py"]
    return {
        "schema": "Theory319RDICCertificate-v1",
        "baseline": "1d72a693f0d4f70f5b0ef6819bb10860c16190ac",
        "example": receive_packet(fixture()), "cases": cases,
        "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()}
                        for p in paths],
        "authority": "exact finite checks and written moment/domain proofs; not formal analytic verification",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
