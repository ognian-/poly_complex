"""Exact companions for the actual two-fibre Kummer period/exactness wall.

The service does not accept asserted analytic certificates and never returns
a numerical regulator nonvanishing claim. The convergent-integral proofs and
source-scoped geometric inputs are recorded in theory325-hodge.md.
"""
from copy import deepcopy
from fractions import Fraction as F
from math import comb


BASELINE = "c9a958f1e9db27dd32656d8d73c841dfdacd670d"
RECEIVERS = {
    "geometry": "Kummer-fixed-two-fibre-domain-and-matching-coordinate",
    "period": "Kummer-actual-beta-period-certified-complex-disk",
    "regulator": "Kummer-normal-function-regular-data-separator",
}
ORDER = ["E_old", "C_plus", "E_new", "C_minus"]
COMPONENTS = [[1, 0, 0, 0], [0, 1, 1, 1],
              [0, 0, 1, 0], [1, 1, 0, 1]]
BETA = [0, 1, 0, -1]
GAMMA = [0, 1, 0, 0]


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string required")
    try:
        q = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational required") from None
    if str(q) != value or max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 128:
        raise ValueError("canonical rational within 128-bit budget required")
    return q


def integer(value, maximum=10**6):
    if type(value) is not int or abs(value) > maximum:
        raise ValueError("bounded literal integer required")
    return value


def enc(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, (tuple, list)):
        return [enc(x) for x in value]
    if isinstance(value, dict):
        return {k: enc(v) for k, v in value.items()}
    return value


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def det(a):
    a, out = [[F(x) for x in row] for row in a], F(1)
    for k in range(len(a)):
        p = next((j for j in range(k, len(a)) if a[j][k]), None)
        if p is None:
            return F(0)
        if p != k:
            a[k], a[p], out = a[p], a[k], -out
        d = a[k][k]
        out *= d
        for j in range(k+1, len(a)):
            q = a[j][k]/d
            a[j] = [x-q*y for x, y in zip(a[j], a[k])]
    return out


def quotient_coordinate(w):
    return w[1]-w[3]


def primitive_decomposition(w):
    """w = coefficients*(e,d,n,gamma), a unimodular integral basis."""
    return [w[0], w[3], w[2]-w[3], w[1]-w[3]]


def twist(v, multiplicity=2):
    """Positive convention T_(1,0)^m=[[1,m],[0,1]]."""
    x, y = v
    return [[1-multiplicity*x*y, multiplicity*x*x],
            [-multiplicity*y*y, 1+multiplicity*x*y]]


def trace_product(v, w):
    p = mm(twist(v), twist(w))
    return p[0][0]+p[1][1]


def binomial_coefficient(n):
    return F(comb(2*n, n), 4**n)


def period_lower_coefficient(r):
    if not F(0) < r <= F(1, 8):
        raise ValueError("positive certified radius at most 1/8 required")
    return F(4, 9)*(2-1/(1-r)**2)*(1-2*r)/(1-r)


def pf_identity(x, a):
    """Rational identity in (8); geometric differentiation is in the proof."""
    if x in (0, 1, a):
        raise ValueError("regular affine test point required")
    left = 3*a*(1-a)/(4*(x-a)**2)+(1-2*a)/(2*(x-a))-F(1, 4)
    rr = x*(x-1)/(2*(x-a))
    dr = (x*x-2*a*x+a)/(2*(x-a)**2)
    right = dr-rr*(1/x+1/(x-1)+1/(x-a))/2
    return left-right


def fixture(mode="geometry"):
    if mode not in RECEIVERS:
        raise ValueError("geometry, period or regulator fixture required")
    out = {
        "receiver": RECEIVERS[mode],
        "family": "smooth resolved Km(E_a x E_a), E_a:w^2=x*(x-1)*(x-a)",
        "base_coordinate": "epsilon=a+1",
        "coefficient": "integral homology; complex form; exact Q companions",
        "component_order": deepcopy(ORDER),
        "form": "Omega=dx wedge dt/y; pullback=omega1 wedge omega2",
        "orientation": "beta=C_plus-C_minus; B(-1)=i*A(-1); positive base loops",
        "quotient": "nearby component span V, not full central NS",
        "authority": "written local proof plus source-scoped geometric inputs; no automatic promotion",
    }
    if mode == "geometry":
        out.update({"epsilon_real": "1/16", "epsilon_imag": "0",
                    "domain": "fixed |t-1|<=1/2",
                    "phase": "given Omega; no scalar rescaling",
                    "requested_claim": "topological transport and exactness wall; no Weinstein family"})
    elif mode == "period":
        out.update({"radius": "1/8", "coefficient_order": 16,
                    "branch": "square roots positive at epsilon=0, continued on disk",
                    "requested_claim": "closed beta period modulus lower bound, not regulator bound"})
    else:
        out.update({"target_epsilon": "1/16", "loop_multiplicity": 1,
                    "normalization": "Asakura real quotient log|epsilon|/pi",
                    "membrane": "KLM arg(-pi,pi); minus membrane; period quotient retained",
                    "requested_claim": "regular extension data remain necessary; no numeric regulator"})
    return out


def validate(spec, mode, variable):
    expected = fixture(mode)
    if type(spec) is not dict or set(spec) != set(expected):
        raise ValueError("exact literal native fixture fields required; no asserted certificates")
    for key in set(expected)-set(variable):
        if type(spec[key]) is not type(expected[key]) or spec[key] != expected[key]:
            raise ValueError("native family, receiver, coefficient, orientation and quotient required")


def geometry(spec):
    validate(spec, "geometry", {"epsilon_real", "epsilon_imag"})
    er, ei = rational(spec["epsilon_real"]), rational(spec["epsilon_imag"])
    r = abs(er)+abs(ei)
    if r > F(1, 8):
        raise ValueError("certified L1 parameter bound at most 1/8 required")
    a = (er-1, ei)
    a_squared = (a[0]*a[0]-a[1]*a[1], 2*a[0]*a[1])
    basis = [COMPONENTS[0], COMPONENTS[1], COMPONENTS[2], GAMMA]
    if abs(det([list(row) for row in zip(*basis)])) != 1:
        raise ArithmeticError("primitive matching coordinate basis failed")
    if any(quotient_coordinate(w) != 0 for w in COMPONENTS):
        raise ArithmeticError("nearby component quotient failed")
    relation = [COMPONENTS[0][i]+COMPONENTS[1][i]-COMPONENTS[2][i]-COMPONENTS[3][i]
                for i in range(4)]
    beta_basis = [COMPONENTS[0], COMPONENTS[1], COMPONENTS[2], BETA]
    index = abs(det([list(row) for row in zip(*beta_basis)]))
    m2 = twist((1, 0))
    if relation != [0]*4 or index != 2 or mm(m2, m2) != [[1, 4], [0, 1]]:
        raise ArithmeticError("fibre relation, index or monodromy failed")
    return enc({
        "epsilon_L1_bound": r, "a": a, "a_squared": a_squared,
        "second_critical_value_distance_upper": 2*r+r*r,
        "excluded_t_a_distance_lower": 2-r, "boundary_radius": F(1, 2),
        "critical_fibres": ["I4 at t=1"] if r == 0 else ["I2 at t=1", "I2 at t=a^2"],
        "smooth_domain_bundle": True, "smooth_is_not_symplectic_transport": True,
        "homology_ranks": {"H0": 1, "H1": 1, "H2": 4},
        "nearby_component_classes": COMPONENTS, "nearby_component_rank": 3,
        "component_fibre_relation": relation, "component_image_saturated": True,
        "quotient_map": [0, 1, 0, -1], "quotient_beta": quotient_coordinate(BETA),
        "quotient_gamma": quotient_coordinate(GAMMA), "V_plus_beta_index": index,
        "marked_local_monodromy": m2, "outer_monodromy": mm(m2, m2),
        "trace_identity": "2-4*intersection(delta1,delta2)^2",
        "given_real_form_nonexact_certified": bool(ei == 0 and er != 0),
        "given_real_form_nonexact_scope": "certified on real punctured segment; generic complex nonexactness in proof",
        "phase_over_punctured_disk_can_kill_real_period": True,
        "nonzero_continuous_exact_phase_extending_over_center": False,
        "bulk_extension_missing_coordinate": "value on gamma; beta fixes its square only",
        "Weinstein_or_categorical_comparison_supplied": False,
    })


def period(spec):
    validate(spec, "period", {"radius", "coefficient_order"})
    r = rational(spec["radius"])
    order = integer(spec["coefficient_order"], 64)
    if order < 1:
        raise ValueError("coefficient order in 1..64 required")
    lower = period_lower_coefficient(r)
    tail_upper = 1/(1-r)**2-1
    finite_tail = sum((2*n*binomial_coefficient(n)*r**(n-1)
                       for n in range(2, order+1)), F(0))
    if not 0 <= finite_tail <= tail_upper < 1 or lower <= F(1, 4):
        raise ArithmeticError("analytic majorant companion failed")
    pf_samples = [(F(2), F(-1)), (F(3, 2), F(-15, 16)), (F(-2), F(-17, 16))]
    defects = [pf_identity(x, a) for x, a in pf_samples]
    if any(defects):
        raise ArithmeticError("rational Picard-Fuchs identity failed")
    return enc({
        "radius": r, "actual_period": "Z=integral_beta Omega=C^2-A^2=-(A^2+B^2)",
        "A": "2*integral_0^1 du/sqrt(u*(1-u)*(1+u-epsilon*u))",
        "C": "2*integral_0^1 du/sqrt(u*(1-u)*(1+u-epsilon))", "B": "i*C",
        "Kummer_quotient_degree": 2, "form_pullback_factor": 1,
        "beta_period_factor_after_graph_difference": 1,
        "difference_relative_tail_upper": tail_upper,
        "finite_tail_companion": finite_tail, "coefficient_order": order,
        "J0_lower_in_pi_units": F(2, 3), "d1_lower_in_pi_units": F(1, 6),
        "modulus_lower_in_pi_squared_times_abs_epsilon": lower,
        "uniform_weaker_lower": F(1, 4),
        "primitive_quotient_period_lower": lower/2,
        "K3_Hodge_norm_upper_in_pi_fourth_units": 32/(1-r)**2,
        "Hodge_coefficient_quadratic_lower": lower*lower*(1-r)**2/64,
        "Hodge_coefficient_uniform_weaker_quadratic_lower": F(49, 65536),
        "period_zero_at_center_order": 1, "other_zeros_in_certified_disk": False,
        "positive_real_epsilon_period_sign": 1, "negative_real_epsilon_period_sign": -1,
        "elliptic_operator": "a*(1-a)*D^2+(1-2*a)*D-1/4",
        "symmetric_square_operator": "a^2*(1-a)^2*D^3+3*a*(1-a)*(1-2*a)*D^2+(1-7*a+7*a^2)*D+(a-1/2)",
        "PF_rational_identity_sample_defects": defects,
        "proof_not_inferred_from_finite_samples": True,
        "normal_function_forcing_computed": False,
        "regulator_remainder_bound_computed": False,
    })


def regulator(spec):
    validate(spec, "regulator", {"target_epsilon", "loop_multiplicity"})
    ep = rational(spec["target_epsilon"])
    m = integer(spec["loop_multiplicity"])
    if not 0 < abs(ep) <= F(1, 8):
        raise ValueError("nonzero target epsilon in certified geometric disk required")
    return enc({
        "target_epsilon": ep, "loop_multiplicity": m,
        "scalar_relation": "b_m=m*b_1; r_m=m*r_1",
        "nonzero_multiplicity_changes_zero_locus": False,
        "zero_cycle": m == 0,
        "projected_residue_coefficient_lower": 1,
        "geometric_period_radius": F(1, 8),
        "geometric_period_radius_is_regulator_radius": False,
        "Tate_countermodel": "b_K(epsilon)=log|epsilon|/pi+K",
        "countermodel_constant": "K=-log|target_epsilon|/pi",
        "countermodel_value_at_target": "0",
        "countermodel_same_residue_and_admissibility": True,
        "countermodel_is_fixed_geometric_cycle": False,
        "actual_variation_translation": "flat complex beta section shifts scalar by K*c(a)",
        "missing_native_data": ["actual cycle inhomogeneous Gauss-Manin forcing",
                                "branch/period-normalized initial extension data",
                                "certified quotient-compatible remainder enclosure"],
        "homogeneous_period_equation_supplied": True,
        "normal_function_forcing_supplied": False,
        "effective_regulator_radius_supplied": False,
        "numeric_regulator_nonzero_certified": False,
    })


def analysis(spec):
    if type(spec) is not dict or type(spec.get("receiver")) is not str:
        raise ValueError("literal receiver packet required")
    mode = next((k for k, v in RECEIVERS.items() if spec["receiver"] == v), None)
    if mode is None:
        raise ValueError("unknown native receiver")
    result = {"geometry": geometry, "period": period, "regulator": regulator}[mode](spec)
    return {"schema": "Theory325HodgeAnalysis-v1", "mode": mode,
            "result": result, "automatic_promotions": 0,
            "numeric_regulator_nonzero_certified": False,
            "categorical_equivalence_supplied": False,
            "standing_hard_gates_discharged": []}


def receive_packet(spec):
    try:
        return {"accepted": True, "analysis": analysis(spec)}
    except (ValueError, TypeError, KeyError, ArithmeticError) as exc:
        return {"accepted": False, "reason": str(exc), "automatic_promotions": 0}


def evidence():
    hostile = []
    for mode, key, value in [
        ("geometry", "quotient", "full central NS"),
        ("geometry", "form", "arbitrary exact form"),
        ("geometry", "epsilon_real", "1/4"),
        ("period", "coefficient_order", True),
        ("period", "radius", "1/4"),
        ("period", "radius", "2/16"),
        ("regulator", "loop_multiplicity", True),
        ("regulator", "remainder_bound", "1"),
        ("regulator", "membrane", "ignore period quotient"),
    ]:
        packet = fixture(mode)
        packet[key] = value
        receipt = receive_packet(packet)
        if receipt["accepted"]:
            raise ArithmeticError("hostile packet unexpectedly accepted")
        hostile.append({"mode": mode, "changed_field": key, "rejected": True})
    return {"schema": "Theory325HodgeEvidence-v1", "baseline_commit": BASELINE,
            "fixtures": {mode: fixture(mode) for mode in RECEIVERS},
            "analyses": {mode: analysis(fixture(mode)) for mode in RECEIVERS},
            "hostile_controls": hostile,
            "authority": "written integral/topological proofs with exact finite companions; source inputs separately pinned",
            "automatic_promotions": 0, "source_mirror_modified": False,
            "numeric_regulator_nonzero_certified": False,
            "categorical_equivalence_supplied": False}
