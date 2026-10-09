"""One noncentral diffuse Gamma receiver; exact fibres and proof receipts.

No numerical integral is evaluated here.  The analytic authority lives in the
pinned written proof, not in the parameter receipt or the rational probe grid.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

BASELINE = "4a6c622c89bf83ec4c8e1172121af56cefdd0141"
INPUT_SORT = SCHEMA = "Theory348NoncentralDiffuseGammaInput-v1"
OUTPUT_SORT = "NativeNoncentralDiffuseGammaPilotReceipt-v1"
MODES = ("operator-domain", "heat-mellin", "determinant-response", "second-response")
ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES = {
    "theory348-diffuse.md": "6ff98266543458018a7e972a8e820e5196ea857af34dab902eb177cd97122d0a",
    "theory348-analytic-source-packet.json": "b19b44db8d87982078d0899c4a89bd7ab6bf81c171f9d89f0cd1c6ef0332e1bb",
}
V = ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 2)))


def verify_dependencies():
    for path, expected in DEPENDENCIES.items():
        if sha256((ROOT / path).read_bytes()).hexdigest() != expected:
            raise ValueError("changed diffuse written-proof/source packet pin: " + path)


def rational(value, label):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string required: " + label)
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational required: " + label) from None
    if (str(result) != value or abs(result.numerator) > 10**6
            or result.denominator > 10**6):
        raise ValueError("bounded canonical rational required: " + label)
    return result


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(2)), F(0))
                       for j in range(2)) for i in range(2))


def sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(2)) for i in range(2))


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def matrix(a, x):
    z = x * x
    return ((z + a / 2, a / 2), (a / 2, 2 * z + a / 2))


def positive_semidefinite(a):
    return a[0][1] == a[1][0] and a[0][0] >= 0 and a[1][1] >= 0 and det(a) >= 0


def encode(value):
    if isinstance(value, F):
        return str(value)
    if type(value) is dict:
        return {key: encode(item) for key, item in value.items()}
    if type(value) in (tuple, list):
        return [encode(item) for item in value]
    return value


def exact_fibre(a, x):
    """Only rational matrix identities at the supplied positive x."""
    if (type(a) is not F or type(x) is not F or not 0 <= a <= 4 or not 0 < x <= 8
            or any(abs(v.numerator) > 10**6 or v.denominator > 10**6 for v in (a, x))):
        raise ValueError("bounded exact Fraction fibre a>=0 and x>0 required")
    z = x * x
    aa = matrix(a, x)
    a0 = matrix(F(0), x)
    identity = ((F(1), F(0)), (F(0), F(1)))
    center = ((F(3) * z / 2 + a / 2, F(0)),
              (F(0), F(3) * z / 2 + a / 2))
    centered = sub(aa, center)
    square = tuple(tuple((z*z + a*a)/4 if i == j else F(0)
                         for j in range(2)) for i in range(2))
    lower = sub(aa, ((z, F(0)), (F(0), z)))
    upper = sub(((2*z + a, F(0)), (F(0), 2*z + a)), aa)
    commutator = sub(mm(a0, V), mm(V, a0))
    expected_commutator = ((F(0), -z/2), (z/2, F(0)))
    determinant = z * (2*z + F(3, 2)*a)
    if (mm(V, V) != V or mm(centered, centered) != square
            or det(aa) != determinant or commutator != expected_commutator
            or not positive_semidefinite(lower)
            or not positive_semidefinite(upper) or determinant <= 0):
        raise ArithmeticError("exact noncentral fibre identity failed")
    inverse = ((aa[1][1]/determinant, -aa[0][1]/determinant),
               (-aa[1][0]/determinant, aa[0][0]/determinant))
    if mm(aa, inverse) != identity:
        raise ArithmeticError("exact fibre inverse failed")
    response = mm(inverse, V)
    density = (response[0][0] + response[1][1])/2
    if density != F(3, 8)/(z + F(3, 4)*a):
        raise ArithmeticError("Jacobi rank-one response identity failed")
    return encode(dict(
        a=a, x=x, matrix=aa, projection_V=V, determinant=determinant,
        ordinary_matrix_trace=3*z+a, normalized_fibre_trace=(3*z+a)/2,
        centered_square=square, eigenvalue_discriminant=z*z+a*a,
        A0_V_commutator=commutator,
        A0_Aa_commutator=tuple(tuple(a*entry for entry in row) for row in commutator),
        inverse=inverse, normalized_logdet_derivative_density=density,
        exact_checks=dict(V_is_projection=True, characteristic_identity=True,
                         positive_determinant=True, lower_x2I=True,
                         upper_2x2_plus_a=True, Jacobi_response=True),
        authority="exact rational supplied-fibre identities; no continuum integration"))


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("named diffuse receiver mode required")
    return dict(
        schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
        receiver="M2(Linf((0,infinity),exp(-x)dx))",
        coefficient="complex-Hilbert; exact-rational-parameters",
        trace="normalized-matrix-half-probability",
        branch="positive-real-functional-calculus",
        domain="L2 and integral x^4 norm(psi)^2 exp(-x)dx finite",
        grading="spectral; no chain degree",
        a="0" if mode == "second-response" else "1",
        x="1", t="1", s="1/4", delta="1/16", R=8,
        automatic_promotions=0)


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal diffuse receiver packet required")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact diffuse receiver fields required")
    variable = {"a", "x", "t", "s", "delta", "R"}
    for key in set(expected) - variable:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed diffuse trace/domain/branch/authority guard: " + key)
    values = {key: rational(packet[key], key) for key in variable - {"R"}}
    if not 0 <= values["a"] <= 4:
        raise ValueError("bounded a in [0,4]")
    if not 0 < values["x"] <= 8 or not 0 < values["t"] <= 8:
        raise ValueError("positive bounded x,t in (0,8]")
    if not 0 < values["s"] < F(1, 2):
        raise ValueError("original heat-Mellin real probe strip 0<s<1/2")
    if not 0 < values["delta"] <= 1:
        raise ValueError("positive log-tail cutoff delta<=1")
    if type(packet["R"]) is not int or not 1 <= packet["R"] <= 32:
        raise ValueError("literal integer upper-tail cutoff R in [1,32]")
    if packet["mode"] == "second-response" and values["a"] != 0:
        raise ValueError("explicit endpoint second-response mode requires a=0")
    values["R"] = packet["R"]
    return values


def analytic_records(a, t, s, delta, R):
    """Symbolic parameter receipts for the separately proved analytic family."""
    return encode(dict(
        receipt_authority="parameters plus pinned written theorem statements; integrals unevaluated",
        normalized_trace=dict(tau_I=F(1), tau_A=3+a/2,
                              center_valued_trace="Tr2(B(x))*I2/2; not scalar average"),
        operator=dict(
            common_maximal_domain="L2(mu;C2) and integral x^4||psi||^2 exp(-x)dx finite",
            selfadjoint_affiliated="written proof section1; measurable matrix spectral projections",
            unbounded=True, noncentral=True, compact_resolvent=False,
            bottom_finite_cluster=False, kernel_trace=F(0), uniform_positive_gap=False,
            eigenvalues="(3x^2+a +/- sqrt(x^4+a^2))/2",
            operator_exponential_monotonicity_claimed=False),
        heat_mellin=dict(
            t=t, real_probe_s=s, branch="real logarithm of positive spectral values",
            exact_absolute_heat_strip={"left":"0", "right":"1/2", "endpoints_included":False},
            inverse_power_absolute_domain="Re(s)<1/2",
            positive_a_heat="one-half integral exp(-x)*(exp(-t lambda-)+exp(-t lambda+))dx",
            trace_domination="0<H_a(t)<=H_0(t)<=1; eigenvalue comparison or trace Duhamel",
            baseline_formula="Gamma(s)*Gamma(1-2s)*(1+2^(-s))/2",
            baseline_formula_applies_to_supplied_a=(a == 0),
            positive_a_Gamma_or_FoxH_closed_form_supplied=False,
            heat_tail_coefficient=("sqrt(pi)*(1+1/sqrt(2))/4" if a == 0
                                   else "sqrt(pi)/(4*sqrt(3/2))"),
            a0_and_t_infinity_limits_commute=False,
            crossover="sqrt(t)H_(b/t)(t)->C(b); C(0)=C0 and C(b)->C+"),
        determinant=dict(
            logdet="one-half integral exp(-x)*log(x^2*(2x^2+3a/2))dx",
            baseline_logdet="log(2)/2-2*EulerGamma",
            positive_a_first_derivative="(3/8)*integral exp(-x)/(x^2+3a/4)dx",
            positive_a_second_derivative="(-9/32)*integral exp(-x)/(x^2+3a/4)^2 dx",
            supplied_a_response="positive finite derivative" if a > 0 else "infinite right derivative",
            endpoint="c=sqrt(3a/4); F(a)-F0=pi*c/2+c^2*log(c)/2+(EulerGamma/2-3/4)*c^2+o(c^2)",
            endpoint_a_log_a_coefficient=F(3, 16), endpoint_Lipschitz=False,
            clipped_log_tail=dict(epsilon=delta*delta, exact_upper_bound=2*delta,
                                  uniform_over="all a>=0", authority="written integral bound"),
            upper_log_tail=dict(R=R, bounded_a_interval=["0","4"],
                                unevaluated_bound=f"exp(-{R})*(log(6)+{2*(R+1)})"),
            weak_convergence_alone_used=False,
            derivative_uniform_integrability=False),
        response=dict(
            endpoint_a=F(0), first_heat_response="-t*H0(t)/2",
            second_fibre_response="t^2/8*(exp(-q)+exp(-2q)+2*(exp(-q)-exp(-2q))/q); q=t*x^2",
            commuting_shortcut_valid=False,
            second_response_strictly_below_commuting_shortcut=True,
            derivative_Mellin_strip={"left":"-1", "right":"-1/2", "endpoints_included":False},
            original_strip_differentiation_at_a0_valid=False,
            original_real_probe_right_Mellin_derivative="-infinity",
            derivative_Mellin_formula="-Gamma(s+1)*Gamma(-1-2s)*(1+2^(-s-1))/4"),
        analytic_integrals_evaluated=False, numerical_quadrature_performed=False,
        transcendental_constants_evaluated=False,
        general_FoxH_RDIC_comparison_supplied=False))


def receive_packet(packet):
    values = checked(packet)
    verify_dependencies()
    result = dict(
        output_sort=OUTPUT_SORT, mode=packet["mode"],
        exact_supplied_fibre=exact_fibre(values["a"], values["x"]),
        analytic_receipt=analytic_records(values["a"], values["t"], values["s"],
                                         values["delta"], values["R"]),
        proof_dependencies=deepcopy(DEPENDENCIES),
        authority="exact rational fibre checks plus separate pinned receiver-local written proof",
        formal_verification=False, standing_hard_gate_discharged=False,
        automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result),
                automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    verify_dependencies()
    modes = {mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES}
    probes = [exact_fibre(a, x) for a in (F(0), F(1, 4), F(1), F(4))
              for x in (F(1, 8), F(1), F(3, 2))]
    return dict(
        schema="Theory348DiffuseReceiverCertificate-v1", baseline=BASELINE,
        proof_dependencies=deepcopy(DEPENDENCIES), modes=modes,
        exact_fibre_probes=probes, exact_fibre_probe_count=len(probes),
        companion_family_count=1,
        authority="one-family exact fibre companions and analytic parameter receipts",
        numerical_quadrature_performed=False, formal_verification=False,
        general_FoxH_RDIC_comparison_supplied=False, automatic_promotions=0)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    result = receive_packet(fixture(args.mode)) if args.mode else certificate()
    print(json.dumps(result, indent=2, sort_keys=True))
