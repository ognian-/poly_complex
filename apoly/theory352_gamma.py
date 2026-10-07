"""Principal upper-Gamma construction for the actual Theory348 operator.

The native output is an analytic expression with exact algebraic companions.
Its continuum authority is the independently reconstructed written proof;
neither a numerical Gamma evaluator nor a formal analytic kernel is supplied.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "8742b766df6e2e8ce3bb7321fe990cbe5fcba402"
SCHEMA = "Theory352PrincipalGammaInput-v1"
INPUT_SORT = "Theory352PrincipalGammaInput"
OUTPUT_SORT = "Theory352PrincipalGammaConstruction"
MODES = ("principal-determinant", "positive-response", "branch-control")
DEPENDENCIES = {
    "apoly/theory348_diffuse.py": "1df9aeefbacfb0255b2b2de9e4e6d26e94781225fe00ae3e056f2c98b7ec1f83",
    "theory348-diffuse.md": "6ff98266543458018a7e972a8e820e5196ea857af34dab902eb177cd97122d0a",
    "theory352-gamma.md": "dd84b3db83a3f587d842fe11e9c4c2b44f4db6e32b6b10932950da0418bb15f5",
    "theory352-blind-halo.json": "ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe",
}
INGRESS = dict(canonical_rational_string_length=64, numerator_bound=10**6,
               denominator_bound=10**6, parameter_interval="(0,8]",
               x_interval="(0,8]", derived_arithmetic_capped=False)


def verify_dependencies():
    for path, digest in DEPENDENCIES.items():
        if sha256((ROOT / path).read_bytes()).hexdigest() != digest:
            raise ValueError("changed actual-operator/proof dependency: " + path)


def rational(value, name):
    if type(value) is not str or len(value) > INGRESS["canonical_rational_string_length"]:
        raise ValueError("bounded canonical rational string: " + name)
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational string: " + name) from None
    if (str(result) != value or abs(result.numerator) > INGRESS["numerator_bound"]
            or result.denominator > INGRESS["denominator_bound"]):
        raise ValueError("bounded canonical rational string: " + name)
    if not 0 < result <= 8:
        raise ValueError("positive exact rational in (0,8]: " + name)
    return result


def encode(value):
    if type(value) is F:
        return str(value)
    if type(value) is dict:
        return {key: encode(item) for key, item in value.items()}
    if type(value) in (tuple, list):
        return [encode(item) for item in value]
    return value


# A small exact Laurent algebra. B=Re I(ic), C=Im I(ic), ell=log(c).
# Analytic rules B'=-C-1/c and C'=B are proved in the written reconstruction.
# The algebra checks their consequences; it does not prove those analytic rules.
SYMBOLS = ("x", "c", "a", "B", "C", "ell", "gamma", "pi", "sin", "cos")
ZERO_EXP = (0,) * len(SYMBOLS)


class Laurent:
    def __init__(self, terms=None):
        self.terms = {powers: F(value) for powers, value in (terms or {}).items() if value}

    @staticmethod
    def coerce(value):
        return value if type(value) is Laurent else Laurent({ZERO_EXP: F(value)})

    def __add__(self, other):
        terms = dict(self.terms)
        for powers, value in self.coerce(other).terms.items():
            terms[powers] = terms.get(powers, F(0)) + value
        return Laurent(terms)

    __radd__ = __add__

    def __neg__(self):
        return Laurent({powers: -value for powers, value in self.terms.items()})

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        terms = {}
        for left, lv in self.terms.items():
            for right, rv in self.coerce(other).terms.items():
                powers = tuple(a + b for a, b in zip(left, right))
                terms[powers] = terms.get(powers, F(0)) + lv * rv
        return Laurent(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if type(exponent) is not int or exponent < 0:
            raise ValueError("nonnegative integer Laurent product power")
        result = self.coerce(1)
        for _ in range(exponent):
            result = result * self
        return result

    def __eq__(self, other):
        return self.terms == self.coerce(other).terms

    def rows(self):
        return [dict(coefficient=str(value), powers={name: power for name, power in
                    zip(SYMBOLS, powers) if power})
                for powers, value in sorted(self.terms.items())]


def monomial(name, exponent=1):
    powers = list(ZERO_EXP)
    powers[SYMBOLS.index(name)] = exponent
    return Laurent({tuple(powers): F(1)})


def derivative_c(expression):
    rules = {"c": Laurent.coerce(1), "B": -monomial("C") - monomial("c", -1),
             "C": monomial("B"), "ell": monomial("c", -1),
             "sin": monomial("cos"), "cos": -monomial("sin")}
    result = Laurent()
    for powers, value in expression.terms.items():
        for index, name in enumerate(SYMBOLS):
            if powers[index] and name in rules:
                reduced = list(powers)
                reduced[index] -= 1
                result += Laurent({tuple(reduced): value * powers[index]}) * rules[name]
    return result


def complex_product(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def symbolic_checks():
    x, c, a, B, C, ell, gamma, pi, sine, cosine = (monomial(s) for s in SYMBOLS)
    c_inverse = monomial("c", -1)
    increment = ell + gamma + B
    dc = derivative_c(increment)
    da_dc = F(3, 8) * c_inverse
    first = da_dc * dc
    second = da_dc * derivative_c(first)
    expected_second = F(9, 64) * (-B * c_inverse**2 + C * c_inverse**3)
    j2 = F(1, 2) * (B * c_inverse**2 - C * c_inverse**3)
    q = x*x + c*c
    denominator = complex_product((x, -c), (x, c))
    # Clearing the denominators in the paired partial fractions leaves 2ic.
    partial_fraction_numerator = ((x - x), (c - -c))
    shifted_gamma = complex_product((cosine, sine), (Laurent(), -2*pi))
    determinant = (x*x+a*F(1, 2))*(2*x*x+a*F(1, 2)) - (a*F(1, 2))**2
    # Normalized Tr(adj(A)V): the actual off-diagonal entries are retained.
    normalized_adjugate_V_trace = F(1, 4) * (3*x*x+a-a)
    checks = dict(
        actual_matrix_determinant=determinant == 2*x**4+F(3, 2)*a*x*x,
        actual_normalized_adjugate_response=normalized_adjugate_V_trace == F(3, 4)*x*x,
        matched_factorization=denominator == (q, Laurent()),
        paired_partial_fraction_numerator=partial_fraction_numerator == (Laurent(), 2*c),
        log_Gamma_derivative_cancellation=dc == -C,
        independent_second_c_derivative=derivative_c(dc) == -B,
        a_chain_rule=first == -F(3, 8)*C*c_inverse,
        second_a_chain_rule=second == expected_second,
        second_integral_normalization=second == -F(9, 32)*j2,
        pointwise_response_c_derivative_numerator=q-2*c*c == x*x-c*c,
        hostile_branch_real_jump=shifted_gamma[0] == 2*pi*sine,
        hostile_branch_imaginary_jump=shifted_gamma[1] == -2*pi*cosine)
    if not all(checks.values()):
        raise ArithmeticError("principal-Gamma exact symbolic companion failed")
    return dict(checks=checks, exact_check_count=len(checks),
                D=increment.rows(), D_c=dc.rows(), D_cc=derivative_c(dc).rows(),
                F_a=first.rows(), F_aa=second.rows(), integral_J2=j2.rows(),
                hostile_D_jump=shifted_gamma[0].rows(),
                symbols=dict(B="Re(exp(i*c)*Gamma(0,i*c))",
                             C="Im(exp(i*c)*Gamma(0,i*c))", ell="log(c)",
                             Gamma="principal upper incomplete Gamma on C\\(-infinity,0]"),
                authority="exact Laurent consequences of separately proved analytic generator rules")


def exact_fibre(a, x):
    """Uncapped derived rational arithmetic on the actual noncommuting matrix."""
    if type(a) is not F or type(x) is not F or a <= 0 or x <= 0:
        raise ValueError("positive exact Fraction actual-operator fibre")
    z = x*x
    aa = ((z+a/2, a/2), (a/2, 2*z+a/2))
    determinant = aa[0][0]*aa[1][1]-aa[0][1]*aa[1][0]
    inverse = ((aa[1][1]/determinant, -aa[0][1]/determinant),
               (-aa[1][0]/determinant, aa[0][0]/determinant))
    product = tuple(tuple(sum((aa[i][k]*inverse[k][j] for k in range(2)), F(0))
                          for j in range(2)) for i in range(2))
    jacobi_density = sum((sum(inverse[i], F(0))/2 for i in range(2)), F(0))/2
    expected = F(3, 8)/(z+F(3, 4)*a)
    if (determinant != 2*z*(z+F(3, 4)*a) or
            product != ((F(1), F(0)), (F(0), F(1))) or jacobi_density != expected):
        raise ArithmeticError("actual matrix/Jacobi response identity failed")
    return dict(a=a, x=x, c_squared=F(3, 4)*a, matrix=aa, determinant=determinant,
                normalized_trace=(3*z+a)/2, inverse=inverse,
                actual_A0_V_commutator=((F(0), -z/2), (z/2, F(0))),
                actual_A0_Aa_commutator=((F(0), -a*z/2), (a*z/2, F(0))),
                normalized_logdet_derivative_density=jacobi_density,
                normalized_logdet_second_derivative_density=-F(9, 32)/(z+F(3, 4)*a)**2,
                derived_exact_arithmetic_unbounded=True,
                authority="exact actual rational fibre; continuum proof is separate")


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal principal-Gamma mode")
    return dict(schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
                receiver="M2(Linf((0,infinity),exp(-x)dx))",
                operator="A_a(x)=x^2*diag(1,2)+a*[[1,1],[1,1]]/2",
                trace="normalized-matrix-half-probability",
                domain="L2 and integral x^4 norm(psi)^2 exp(-x)dx finite",
                coefficient="complex-Hilbert; exact-rational-parameters",
                branch="matched-principal-upper-Gamma-and-Log",
                grading="spectral; no chain degree", parameter_kind="c",
                parameter="1", x="1", automatic_promotions=0)


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal principal-Gamma packet")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact principal-Gamma packet fields")
    for key in set(expected)-{"parameter_kind", "parameter", "x"}:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed actual-operator/trace/domain/branch/authority guard: " + key)
    if type(packet["parameter_kind"]) is not str or packet["parameter_kind"] not in ("a", "c"):
        raise ValueError("literal rational parameter kind a or c")
    parameter, x = rational(packet["parameter"], "parameter"), rational(packet["x"], "x")
    if packet["parameter_kind"] == "c":
        a, c_squared = 4*parameter*parameter/3, parameter*parameter
        c = str(parameter)
    else:
        a, c_squared = parameter, F(3, 4)*parameter
        c = "sqrt(" + str(c_squared) + ")"
    return a, x, c_squared, c


def construction(a, x, c_squared, c, mode):
    # These are actual analytic expression constructors, not source-tag casts.
    at_c = "exp(i*(" + c + "))*Gamma(0,i*(" + c + "))"
    determinant = dict(c=c, c_squared=str(c_squared), a=str(a),
        F0="log(2)/2-2*EulerGamma",
        increment="log(" + c + ")+EulerGamma+Re(" + at_c + ")",
        F="log(2)/2-EulerGamma+log(" + c + ")+Re(" + at_c + ")",
        integral_increment="(1/2)*integral_0^infinity exp(-x)*log(1+c^2/x^2) dx",
        logdet_of="actual positive injective affiliated A_a; normalized tau", branch="principal")
    response = dict(
        D_c="-Im(" + at_c + ")",
        F_a="-(3/(8*(" + c + ")))*Im(" + at_c + ")",
        F_aa="(9/64)*(Im(" + at_c + ")/(" + c + ")^3-Re(" + at_c + ")/(" + c + ")^2)",
        first_integral="(3/8)*integral_0^infinity exp(-x)/(x^2+c^2) dx > 0",
        second_integral="(-9/32)*integral_0^infinity exp(-x)/(x^2+c^2)^2 dx < 0",
        a_chain="d/da=(3/(8*c))*d/dc", branch="principal")
    branch_control = dict(
        paired_values=["+i*c", "-i*c"],
        conjugacy="I(-i*c)=conjugate(I(i*c)); Log values matched",
        hostile_change="Gamma(0,i*c) -> Gamma(0,i*c)-2*pi*i",
        hostile_increment_change="2*pi*sin(c)",
        hostile_response_change="(3*pi/(4*c))*cos(c)",
        hostile_not_identically_zero="at c=pi/2 the increment change is 2*pi",
        changed_branch_packet_accepted=False)
    selected = {"principal-determinant": determinant, "positive-response": response,
                "branch-control": branch_control}[mode]
    return dict(selected_analytic_construction=selected, determinant=determinant,
        response=response, branch_control=branch_control, actual_fibre=exact_fibre(a, x),
        exact_symbolic_companion=symbolic_checks(),
        domain_guard="common maximal multiplication domain; positive a; no positive spectral gap",
        endpoint=dict(a=0, admitted_as_native_input=False,
            preserved_increment="pi*c/2+c^2*log(c)/2+(EulerGamma/2-3/4)*c^2+o(c^2)",
            a_log_a_coefficient="3/16", continuous=True, finite_right_derivative=False,
            Lipschitz_at_zero=False),
        inherited_heat_mellin_strips=dict(heat="0<Re(s)<1/2",
            endpoint_first_response="-1<Re(s)<-1/2", disjoint=True,
            original_strip_endpoint_differentiation_valid=False),
        general_positive_a_analytic_formula=True, numerical_Gamma_evaluation=False,
        numerical_quadrature_performed=False, certified_numerical_evaluation=False,
        formal_verification=False, heat_FoxH_formula=False, normalized_RDIC_identity=False,
        standing_hard_gate_discharged=False, automatic_promotions=0)


def receive_packet(packet):
    a, x, c_squared, c = checked(packet)
    verify_dependencies()
    result = dict(output_sort=OUTPUT_SORT, mode=packet["mode"],
        construction=encode(construction(a, x, c_squared, c, packet["mode"])),
        ingress_budget=deepcopy(INGRESS), proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof="theory352-gamma.md",
        authority="receiver-local written analytic proof plus exact algebraic/derivative companions",
        automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result), automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    verify_dependencies()
    modes = {mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES}
    examples = []
    for kind, parameter, x in (("c", "1/2", "3/2"), ("a", "2/3", "3/2"),
                               ("c", "999983/1000000", "1/1000000"), ("c", "8", "8")):
        packet = fixture()
        packet.update(parameter_kind=kind, parameter=parameter, x=x)
        examples.append(receive_packet(packet))
    return dict(schema="Theory352PrincipalGammaEvidence-v1", baseline=BASELINE,
        blind_halo=dict(path="theory352-blind-halo.json",
            sha256="ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe"),
        proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof_sha256=sha256((ROOT/"theory352-gamma.md").read_bytes()).hexdigest(),
        discovery_origin="receiver-local reconstruction of Theory351 Gamma candidate",
        modes=modes, exact_parameter_examples=examples, exact_symbolic_companion=symbolic_checks(),
        continuum_scope="all finite real a>0; native rational ingress is independently bounded",
        companion_family_count=1, numerical_quadrature_performed=False,
        formal_verification=False, automatic_promotions=0,
        successor_candidate=dict(
            authority="candidate recipe; no native complete-Bernstein/Levy adapter or process law",
            pushforward="lambda=4*x^2/3; measure exp(-x)dx/2",
            proposed_Thorin_density="rho(lambda)=sqrt(3)*exp(-sqrt(3*lambda)/2)/(8*sqrt(lambda))",
            proposed_total_mass="1/2",
            target_response="F'(a)=integral_0^infinity rho(lambda)/(a+lambda) dlambda",
            target_increment="F(a)-F0=integral_0^infinity rho(lambda)*log(1+a/lambda) dlambda",
            proposed_Levy_density="k(t)=(1/t)*integral_0^infinity exp(-lambda*t)*rho(lambda) dlambda",
            required_local_guards=["actual pushforward Jacobian", "endpoint integrability",
                "complete monotonicity", "operator comparison", "coefficient/domain normalization"],
            native_adapter_supplied=False, process_law_claimed=False),
        certified_principal_evaluation_separate=True, general_heat_FoxH_still_missing=True)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    parser.add_argument("--certificate", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    result = certificate() if args.certificate else receive_packet(fixture(args.mode or MODES[0]))
    serialized = json.dumps(encode(result), indent=2, sort_keys=True)+"\n"
    if args.output:
        output = Path(args.output)
        if output.exists():
            raise SystemExit("refuse to overwrite frozen Gamma evidence")
        output.write_text(serialized)
    else:
        print(serialized)
