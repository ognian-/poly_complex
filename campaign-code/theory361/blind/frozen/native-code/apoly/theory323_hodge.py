"""Literal K3 degeneration, branch-fixed regulator residual and product retract.

Finite exact checks never certify analytic nonvanishing at a numeric parameter.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

import theory322_hodge as inherited


BASELINE = "5fb4ad11d03a58980123717a485b7cb2e1de5e44"
PRODUCT = "resolved-Kummer-K3-times-marked-split-quadric"
DEGENERATION = "resolved-Kummer-I2-to-I4-loop-boundary"
DETECTOR = "resolved-Kummer-branch-fixed-membrane-residual"


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string required")
    q = inherited.rational(value)
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 128:
        raise ValueError("128-bit rational budget exceeded")
    return q


def multiplicity(value):
    if type(value) is not int or abs(value) > 10**6:
        raise ValueError("bounded literal integer loop multiplicity required")
    return value


def fixture(mode="product"):
    if mode == "product":
        return {
            "receiver": PRODUCT, "coefficient": "Q",
            "surface_packet": inherited.fixture("higher"),
            "quadric_packet": inherited.fixture(),
            "product": "Y=S_a x Q; dim S_a=2, dim Q=4",
            "polarization": "L=p^*ell+q^*h; ell ample on S_a",
            "primitive_class": "q^*(A-B)",
            "source_grading": "CH^2(S_a,1)_Q",
            "target_grading": "CH^4(Y,1)_Q",
            "retraction": "(1/2)*p_*(- . q^*(A-B))",
            "retraction_normalization": "1/2",
            "requested_claim": "split correspondence and conditional regulator transport only",
        }
    if mode == "degeneration":
        return {
            "receiver": DEGENERATION, "coefficient": "Q",
            "base_coordinate": "epsilon=a+1",
            "central_parameter": "-1",
            "conic": "z^2=(x-a*h)*(a*x-h)",
            "function": "(z-i*(x-a))/(z+i*(x-a))",
            "old_exceptional_function": "(v-1)/(v+1)",
            "resolution": "smooth projective K3; resolve old node and new conic A1 point",
            "component_order": ["E_old", "C_plus", "E_new", "C_minus"],
            "component_multiplicities": [1, 1],
            "requested_claim": "exact localization boundary only",
        }
    if mode == "detector":
        return {
            "receiver": DETECTOR, "coefficient": "Q",
            "surface_packet": inherited.fixture("higher"),
            "log_branch": "arg in (-pi,pi); cut negative real axis",
            "cut_orientation": "negative infinity to zero; D:u=i*s, E:v=s, -1<=s<=1",
            "membrane_boundary": "gamma_D+gamma_E with actual resolved attachments",
            "test_form": "Omega=dx wedge dt/y",
            "cut_sample": "0",
            "requested_claim": "explicit regulator functional and unevaluated membrane period only",
        }
    raise ValueError("product, degeneration or detector fixture required")


def validate_shape(packet, mode, variable):
    expected = fixture(mode)
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError("exact literal packet fields required")
    for key in set(expected) - set(variable):
        if packet[key] != expected[key]:
            raise ValueError("named receiver, grading, coefficient, branch and claim required")


def surface(packet):
    if type(packet) is not dict or "parameter" not in packet:
        raise ValueError("resolved surface packet required")
    rational(packet["parameter"])
    return inherited.receive_higher(packet)


def clean(poly):
    return {key: F(value) for key, value in poly.items() if value}


def padd(left, right, scale=F(1)):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, F(0)) + scale * value
    return clean(out)


def pmul(left, right):
    """Two-variable polynomial product; keys are (a exponent, x exponent)."""
    out = {}
    for (a, x), c in left.items():
        for (b, y), d in right.items():
            key = (a+b, x+y)
            out[key] = out.get(key, F(0)) + c*d
    return clean(out)


def norm_identity():
    # z^2+(x-a)^2 = (a+1)(x-a)(x-1), modulo the conic equation.
    x_minus_a = {(0, 1): F(1), (1, 0): F(-1)}
    ax_minus_one = {(1, 1): F(1), (0, 0): F(-1)}
    lhs = padd(pmul(x_minus_a, ax_minus_one), pmul(x_minus_a, x_minus_a))
    rhs = pmul(pmul({(1, 0): F(1), (0, 0): F(1)}, x_minus_a),
               {(0, 1): F(1), (0, 0): F(-1)})
    return padd(lhs, rhs, F(-1))


def qproduct(a, b):
    """Integral Chow ring of the named split quadric on cellular basis."""
    if a == "1":
        return {b: F(1)}
    if b == "1":
        return {a: F(1)}
    pair = tuple(sorted((a, b)))
    table = {
        ("h", "h"): {"A": F(1), "B": F(1)},
        ("A", "h"): {"l": F(1)}, ("B", "h"): {"l": F(1)},
        ("h", "l"): {"p": F(1)},
        ("A", "A"): {"p": F(1)}, ("B", "B"): {"p": F(1)},
    }
    return table.get(pair, {})


def chow_product(left, right):
    """Formal ell powers on S (ell^3=0) tensor the exact quadric ring."""
    out = {}
    for (s, a), c in left.items():
        for (t, b), d in right.items():
            if s+t > 2:
                continue
            for q, e in qproduct(a, b).items():
                key = (s+t, q)
                out[key] = out.get(key, F(0)) + c*d*e
    return clean(out)


def receive_product(packet):
    validate_shape(packet, "product", {"surface_packet", "quadric_packet"})
    s = surface(packet["surface_packet"])
    q = inherited.receive_quadric(packet["quadric_packet"])
    if packet["quadric_packet"] != inherited.fixture():
        raise ValueError("the fixed marked quadric eta=A-B and its literal family required")
    eta = {(0, "A"): F(1), (0, "B"): F(-1)}
    h = {(0, "h"): F(1)}
    ample = {(1, "1"): F(1), (0, "h"): F(1)}
    lhs = eta
    for _ in range(3):
        lhs = chow_product(ample, lhs)
    if lhs or chow_product(h, eta) or chow_product(eta, eta) != {(0, "p"): F(2)}:
        raise ArithmeticError("primitive Chow identity failed")
    inc = [[F(1)], [F(-1)]]
    retract = [[F(1, 2), F(-1, 2)]]
    marked = [[F(1), F(0)]]
    projector = inherited.multiply(inc, retract)
    marked_projector = inherited.multiply(inc, marked)
    for r in (retract, marked):
        if inherited.multiply(r, inc) != [[F(1)]]:
            raise ArithmeticError("trace/cotrace normalization failed")
    for p in (projector, marked_projector):
        if inherited.multiply(p, p) != p:
            raise ArithmeticError("projector identity failed")
    m = s["loop_valuation_with_fixed_orientation"]
    return {
        "schema": "NativeK3QuadricTraceCotrace-v1", "input": deepcopy(packet),
        "dimensions": {"S": 2, "Q": 4, "Y": 6},
        "surface_closed_cycle": s["closed_higher_cycle"],
        "nonTate_witness": "H^(2,0)(Y)=H^(2,0)(S)=C; actual pulled-back K3 form",
        "primitive_annihilator": "L^3*q^*eta=0 in CH^5(Y)",
        "primitive_polynomial_defect": [], "h_eta_defect": [],
        "eta_square": q["eta_square"],
        "full_divisor_span_separator": "restriction to {s} x Q sends divisors to Q*h but eta not in Q*h^2",
        "product_supports": [
            {"curve": "D", "plane": "A", "coefficient": m, "function": "(u-i)/(u+i)"},
            {"curve": "D", "plane": "B", "coefficient": -m, "function": "(u-i)/(u+i)"},
            {"curve": "E", "plane": "A", "coefficient": m, "function": "(v-1)/(v+1)"},
            {"curve": "E", "plane": "B", "coefficient": -m, "function": "(v-1)/(v+1)"},
        ],
        "boundary_by_marked_plane": {"A": [0, 0], "B": [0, 0]},
        "higher_degree": 1, "higher_codimension": 4,
        "retraction_codimension_arithmetic": [4, 2, -4, 2],
        "inclusion_column": inherited.encode(inc),
        "symmetric_retraction_row": inherited.encode(retract),
        "symmetric_projector": inherited.encode(projector),
        "marked_integral_retraction_row": inherited.encode(marked),
        "marked_integral_projector": inherited.encode(marked_projector),
        "retract_after_inclusion": "1", "symmetric_denominator": 2,
        "denominator_scope": "symmetric orthogonal eta projector only; marked-plane integral left inverse also exists",
        "indecomposable_quotient": "ordinary codimension-(p-1) cycles times constant units",
        "quotient_split": "written projection formula in both directions",
        "regulator_degrees": {"source": [3, 2], "target": [7, 4]},
        "regulator_transport": "conditional on source nonzero class; functorial split preserves the decomposable quotient",
        "regulator_nonzero_at_supplied_parameter_certified": False,
        "native_octic_map_supplied": False, "automatic_promotions": 0,
    }


def receive_degeneration(packet):
    validate_shape(packet, "degeneration", {"component_multiplicities"})
    ms = packet["component_multiplicities"]
    if type(ms) is not list or len(ms) != 2:
        raise ValueError("two literal loop multiplicities required")
    m, n = map(multiplicity, ms)
    if m != n:
        raise ValueError("uncancelled generic function-cycle boundary")
    if norm_identity():
        raise ArithmeticError("universal norm identity failed")
    intersection = [[-2 if i == j else 1 if (i-j) % 4 in (1, 3) else 0
                     for j in range(4)] for i in range(4)]
    beta = [0, m, 0, -m]
    square = sum(beta[i]*intersection[i][j]*beta[j] for i in range(4) for j in range(4))
    if square != -4*m*m:
        raise ArithmeticError("central intersection normalization failed")
    return {
        "schema": "NativeKummerExactDegeneration-v1", "input": deepcopy(packet),
        "norm_identity": "(z-i*(x-a))*(z+i*(x-a))=(a+1)*(x-a)*(x-1)",
        "norm_polynomial_defect": [],
        "central_strict_lines": ["z=i*(x+h)", "z=-i*(x+h)"],
        "A1_local_equation": "z^2+r^2-epsilon^2-epsilon*r^2+epsilon^2*r=0",
        "quadratic_matrix_z_r_epsilon": [[1, 0, 0], [0, 1, 0], [0, 0, -1]],
        "quadratic_determinant": -1,
        "new_exceptional_orders_N_D": [1, 1], "new_exceptional_function_order": 0,
        "old_exceptional_function_order": 0,
        "infinity_check": "[1:+/-i:0] are distinct smooth points; no extra vertical component",
        "vertical_valuation_vector": beta,
        "central_I4_intersection_matrix": intersection,
        "central_I4_rank": inherited.rank(intersection),
        "central_beta_square": square,
        "boundary_nonzero_in_cohomology": m != 0,
        "localization_boundary": "m*(C_plus-C_minus) on the smooth central K3",
        "lifted_boundary": "m*(C_plus-C_minus) x (A-B) in CH^3(S_-1 x Q)",
        "lifted_boundary_retracts_to": "m*(C_plus-C_minus)",
        "regulator_log_residue": "explicit nonzero m*beta when m!=0; analytic expansion remains source-scoped",
        "fixed_parameter_missing_input": "effective projected residue lower bound, remainder bound and neighborhood, or membrane-period certificate",
        "regulator_nonzero_at_supplied_parameter_certified": False,
        "automatic_promotions": 0,
    }


def receive_detector(packet):
    validate_shape(packet, "detector", {"surface_packet", "cut_sample"})
    s = surface(packet["surface_packet"])
    a = rational(packet["surface_packet"]["parameter"])
    if a <= 1:
        raise ValueError("real a>1 required for this pole-free explicit cut chart")
    t = rational(packet["cut_sample"])
    if not -1 < t < 1:
        raise ValueError("interior rational cut sample required")
    x = (a*t*t+1)/(t*t+a)
    z_imag = -t*(a*a-1)/(t*t+a)
    cut_value = (t-1)/(t+1)
    if -z_imag*z_imag != (x-a)*(a*x-1) or cut_value >= 0:
        raise ArithmeticError("actual cut normalization failed")
    return {
        "schema": "NativeKummerRegulatorResidual-v1", "input": deepcopy(packet),
        "closed_higher_cycle": s["closed_higher_cycle"],
        "cut_sample": {"s": str(t), "x": str(x), "z_over_i": str(z_imag),
                       "y_over_i": str((x-1)*z_imag), "f_and_g": str(cut_value)},
        "cut_D_endpoints": ["P_minus", "P_plus"],
        "cut_E_endpoints": ["P_plus", "P_minus"],
        "cut_total_boundary": [0, 0],
        "membrane_exists": "H_1(S_a,Z)=0; choose integral Gamma with boundary gamma_D+gamma_E",
        "holomorphic_form": "dx wedge dt/y",
        "curve_pullbacks_of_holomorphic_form": ["0", "0"],
        "KLM_normalization": "1/(2*pi*i) times logarithmic curve integrals minus membrane period",
        "holomorphic_pairing": "-m*integral_Gamma dx wedge dt/y, modulo normalized periods",
        "membrane_evaluated": False, "period_lattice_quotient_decided": False,
        "decomposable_regulator_quotient_decided": False,
        "elliptic_j_invariant": s["elliptic_j_invariant"],
        "nonCM_is_not_generality": True,
        "analytic_bounds_accepted_from_input": False,
        "regulator_nonzero_at_supplied_parameter_certified": False,
        "regulator_indec_at_supplied_parameter_certified": False,
        "automatic_promotions": 0,
    }


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal dictionary required")
    dispatch = {PRODUCT: receive_product, DEGENERATION: receive_degeneration,
                DETECTOR: receive_detector}
    if packet.get("receiver") not in dispatch:
        raise ValueError("named product, degeneration or detector receiver required")
    return dispatch[packet["receiver"]](packet)


def evidence():
    cases = [fixture("product"), fixture("degeneration"), fixture("detector")]
    for m in (-2, 0, 3):
        p = fixture("degeneration")
        p["component_multiplicities"] = [m, m]
        cases.append(p)
    for a, t in (("2", "1/2"), ("7/3", "-2/3")):
        p = fixture("detector")
        p["surface_packet"]["parameter"], p["cut_sample"] = a, t
        cases.append(p)
    root = Path(__file__).resolve().parents[1]
    paths = ["theory323-hodge.md", "apoly/theory323_hodge.py",
             "tests/test_theory323_hodge.py", "theory323-corpus-hodge.md",
             "theory323-corpus-hodge.json", "theory322-hodge.md",
             "apoly/theory322_hodge.py"]
    return {"schema": "Theory323Hodge-v2", "baseline_commit": BASELINE,
            "authority": "written receiver-local geometry plus exact companions; analytic source results remain source-scoped",
            "cases": [receive_packet(p) for p in cases],
            "source_pins": [{"path": path, "sha256": hashlib.sha256((root/path).read_bytes()).hexdigest()}
                            for path in paths],
            "previous_receipt": {"path": "theory323-hodge.json",
                                 "sha256": hashlib.sha256((root/"theory323-hodge.json").read_bytes()).hexdigest()},
            "revision": "v2 pins the explicit moving-node blowup ideal and retraction equivariance clarification; v1 retained",
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
