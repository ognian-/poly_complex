"""Actual diffuse Thorin/Lévy probability-law expression constructor.

Continuum authority is the separate receiver-local written proof. These
standard-library rational checks do not evaluate an integral, sample a law,
or provide a formally verified analytic kernel.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "937142c08b46b31496c58dabea421c98d2379122"
SCHEMA = "Theory353DiffuseLevyInput-v1"
INPUT_SORT = "Theory353DiffuseLevyInput"
OUTPUT_SORT = "Theory353DiffuseLevyConstruction"
MODES = ("stieltjes", "levy", "normalized-law", "bounded-resolvent")
DEPENDENCIES = {
    "apoly/theory348_diffuse.py": "1df9aeefbacfb0255b2b2de9e4e6d26e94781225fe00ae3e056f2c98b7ec1f83",
    "theory348-diffuse.md": "6ff98266543458018a7e972a8e820e5196ea857af34dab902eb177cd97122d0a",
    "apoly/theory352_gamma.py": "1c821d41aff7b2e3deab8188e423e471efe799c1e82e74cbd5ca9a05cffa2bbe",
    "theory352-gamma.md": "dd84b3db83a3f587d842fe11e9c4c2b44f4db6e32b6b10932950da0418bb15f5",
    "theory353-scope.md": "9e09efc0dd44bf2ecd36d0334f522c87bdf98f04665ca2555dd4ee29c4647dca",
    "theory353-blind-halo.json": "ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9",
    "theory353-levy.md": "ca1d63419735586b42241c9f161c0f6275d636cad3ae29a1f37c9973a99d61e7",
}
INGRESS = dict(canonical_rational_string_length=64, numerator_bound=10**6,
               denominator_bound=10**6, a_u_interval="[0,64]",
               lambda_t_x_interval="(0,64]", derived_arithmetic_capped=False)
I2 = ((F(1), F(0)), (F(0), F(1)))
V = ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 2)))


def verify_dependencies():
    for path, digest in DEPENDENCIES.items():
        if sha256((ROOT / path).read_bytes()).hexdigest() != digest:
            raise ValueError("changed actual-operator/proof dependency: " + path)


def rational(value, name, zero=False):
    if type(value) is not str or len(value) > INGRESS["canonical_rational_string_length"]:
        raise ValueError("bounded canonical rational string: " + name)
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational string: " + name) from None
    if (str(result) != value or abs(result.numerator) > INGRESS["numerator_bound"]
            or result.denominator > INGRESS["denominator_bound"]):
        raise ValueError("bounded canonical rational string: " + name)
    if result > 64 or result < 0 or (not zero and result == 0):
        raise ValueError("exact rational in " + ("[0,64]: " if zero else "(0,64]: ") + name)
    return result


def encode(value):
    if type(value) is F:
        return str(value)
    if type(value) is dict:
        return {key: encode(item) for key, item in value.items()}
    if type(value) in (tuple, list):
        return [encode(item) for item in value]
    return value


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(2)) for i in range(2))


def scale(c, a):
    return tuple(tuple(c*a[i][j] for j in range(2)) for i in range(2))


def multiply(a, b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(2)), F(0))
                       for j in range(2)) for i in range(2))


def determinant(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def inverse(a):
    d = determinant(a)
    if d == 0:
        raise ValueError("invertible exact matrix")
    return scale(1/d, ((a[1][1], -a[0][1]), (-a[1][0], a[0][0])))


def positive(a):
    return (a[0][1] == a[1][0] and a[0][0] >= 0 and a[1][1] >= 0
            and determinant(a) >= 0)


def actual_matrix(a, x):
    return ((x*x+a/2, a/2), (a/2, 2*x*x+a/2))


def exact_companions(a, u, x, t):
    """Uncapped exact algebra; transcendental/limit proofs remain separate."""
    if (any(type(v) is not F for v in (a, u, x, t)) or a < 0 or u < 0
            or x <= 0 or t <= 0):
        raise ValueError("nonnegative a,u and positive x,t exact Fractions")
    aa = actual_matrix(a, x)
    aa_inverse = inverse(aa)
    lam = 4*x*x/3
    jacobian = 8*x/3
    rho_pullback_prefactor = F(3, 16)/x
    response = (multiply(aa_inverse, V)[0][0]+multiply(aa_inverse, V)[1][1])/2
    second = -(multiply(multiply(aa_inverse, V), multiply(aa_inverse, V))[0][0]
               +multiply(multiply(aa_inverse, V), multiply(aa_inverse, V))[1][1])/2
    b, shift, q = 4*t/3, 3/(8*t), 3/(16*t)
    ba = inverse(add(I2, aa))
    bau = inverse(add(I2, actual_matrix(a+u, x)))
    m = sum((sum(row, F(0)) for row in ba), F(0))/2
    difference = add(ba, scale(-1, bau))
    rank_one = scale(u/(1+u*m), multiply(multiply(ba, V), ba))

    def h_s(z):
        return add(I2, scale(-t, inverse(add(z, scale(t, I2)))))

    midpoint = scale(F(1, 2), add(ba, bau))
    midpoint_gap = add(h_s(midpoint), scale(-F(1, 2), add(h_s(ba), h_s(bau))))
    order_gap = add(h_s(ba), scale(-1, h_s(bau)))
    # Finite formal-series companions to exp(-q)*exp(q)=1 and the
    # binomial exponential law. They do not prove the analytic limits.
    mass_coefficients = [sum((F((-1)**j, factorial(j)*factorial(n-j))
                              for j in range(n+1)), F(0)) for n in range(9)]
    convolution_coefficients = [sum((u**j*a**(n-j)/
                                     (factorial(j)*factorial(n-j))
                                     for j in range(n+1)), F(0)) for n in range(9)]
    checks = dict(
        actual_noncommuting_determinant=determinant(aa) == 2*x*x*(x*x+3*a/4),
        actual_inverse=multiply(aa, aa_inverse) == I2,
        pushforward_half_trace=rho_pullback_prefactor*jacobian == F(1, 2),
        pushforward_exponent_squared=3*lam/4 == x*x,
        cumulative_Thorin_derivative=(F(1, 2)/jacobian == rho_pullback_prefactor),
        Stieltjes_actual_Jacobi=response == 1/(2*(a+lam)),
        Stieltjes_actual_second=second == -1/(2*(a+lam)**2),
        Gaussian_linear_term=2*b*shift == 1,
        Gaussian_completed_constant=b*shift*shift == q,
        Gamma_half_argument=q == 1/(4*b),
        Gamma_half_prefactor_squared=1/(16*b*t*t) == F(3, 64)/t**3,
        compound_Poisson_mass_series=mass_coefficients == [F(1)]+[F(0)]*8,
        convolution_exponential_series=convolution_coefficients ==
            [(u+a)**n/factorial(n) for n in range(9)],
        actual_bounded_resolvent=multiply(add(I2, aa), ba) == I2,
        actual_rank_one_order_difference=difference == rank_one and positive(difference),
        bounded_resolvent_order=positive(order_gap),
        bounded_resolvent_midpoint_concavity=positive(midpoint_gap),
        normalized_Laplace_fibre_sign=(-u*response <= 0),
        hostile_positive_Laplace_fibre_sign=(u == 0 or u*response > 0))
    if not all(checks.values()):
        raise ArithmeticError("actual Thorin/Levy exact companion failed")
    return dict(checks=checks, exact_check_count=len(checks),
        actual_fibre=dict(a=a, x=x, matrix=aa, determinant=determinant(aa),
            inverse=aa_inverse, normalized_Jacobi_response=response,
            normalized_second_response=second,
            actual_A0_V_commutator=((F(0), -x*x/2), (x*x/2, F(0)))),
        pushforward=dict(lambda_from_x=lam, d_lambda_dx=jacobian,
            rho_pullback_prefactor=rho_pullback_prefactor, pullback_mass_prefactor=F(1, 2)),
        square_completion=dict(b=b, shift=shift, upper_Gamma_argument=q),
        probability_series=dict(through_degree=8, normalized_mass_coefficients=mass_coefficients,
            convolution_coefficients=convolution_coefficients),
        bounded_resolvent=dict(B_a=ba, B_a_plus_u=bau, a_plus_u=a+u, rank_one_denominator=1+u*m,
            order_difference=difference, resolvent_order_gap=order_gap,
            midpoint_concavity_gap=midpoint_gap, tested_s=t),
        derived_exact_arithmetic_unbounded=True,
        authority="exact actual rational companions; continuum identities proved separately")


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal diffuse Levy mode")
    packet = dict(schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
        receiver="M2(Linf((0,infinity),exp(-x)dx))",
        operator="A_a(x)=x^2*diag(1,2)+a*[[1,1],[1,1]]/2",
        trace="normalized-matrix-half-probability",
        domain="L2 and integral x^4 norm(psi)^2 exp(-x)dx finite",
        coefficient="complex-Hilbert; exact-rational-parameters",
        branch="matched-principal-upper-Gamma-and-Log; positive-real-Gamma-half",
        grading="spectral; no chain degree", thorin_mass="1/2", law_mass="1",
        cbf_normalization="sigma-density; no-1/pi-prefactor",
        laplace_sign="negative", drift="0", killing="0",
        law_realization="independent-positive-compound-Poisson-jump-annuli",
        bounded_operator="B_a=(I+A_a)^-1 in the actual M on the actual H",
        a="1", u="1", t="1", x="1", automatic_promotions=0)
    packet["lambda"] = "1"
    return packet


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal diffuse Levy packet")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact diffuse Levy packet fields")
    variables = {"a", "u", "lambda", "t", "x"}
    for key in set(expected)-variables:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed actual receiver/trace/domain/branch/law/authority guard: " + key)
    return {key: rational(packet[key], key, zero=key in {"a", "u"}) for key in variables}


def construction(values, mode):
    a, u, lam, t, x = (values[k] for k in ("a", "u", "lambda", "t", "x"))
    c_squared = 3*a/4
    c = "sqrt(" + str(c_squared) + ")"
    psi = ("0" if a == 0 else "log("+c+")+EulerGamma+Re(exp(i*("+c+
           "))*Gamma(0,i*("+c+")))")
    rho = "sqrt(3)/(8*sqrt("+str(lam)+"))*exp(-sqrt("+str(3*lam)+")/2)"
    q = str(3/(16*t))
    levy_gamma = "sqrt(3)/(8*("+str(t)+")^(3/2))*exp("+q+")*Gamma(1/2,"+q+")"
    law_laplace = "1" if a == 0 or u == 0 else "exp(-("+str(u)+")*("+psi+"))"
    stieltjes = dict(a=a, Psi=psi, F0="log(2)/2-2*EulerGamma", c_squared=c_squared,
        supplied_lambda=lam, supplied_rho=rho, thorin_total_mass=F(1, 2),
        integral_Psi="integral_0^infinity log(1+a/lambda)*rho(lambda) dlambda",
        derivative="integral_0^infinity rho(lambda)/(a+lambda) dlambda" if a > 0 else "+infinity (right derivative)",
        rho="sqrt(3)/(8*sqrt(lambda))*exp(-sqrt(3*lambda)/2)",
        derivative_signs="(-1)^n Psi^(n+1)(a)=n!*integral rho/(a+lambda)^(n+1)>0 for a>0",
        thorin_is_probability_density=False, thorin_is_actual_eigenvalue_law=False,
        cumulative_Thorin="(1-exp(-sqrt(3*s)/2))/2",
        sigma="(1-exp(-sqrt(3*s)/2))/(2*s)", integral_cbf="integral a/(a+s)*sigma(s) ds",
        cbf_prefactor="1", source_mu_convention="mu=pi*sigma only with integral prefactor 1/pi")
    levy = dict(t=t, supplied_k=levy_gamma,
        Gamma_half_argument=3/(16*t), positive_real_Gamma_half=True,
        density="sqrt(3)/(8*t^(3/2))*exp(3/(16*t))*Gamma(1/2,3/(16*t))",
        erfc_density="sqrt(3*pi)/(8*t^(3/2))*exp(3/(16*t))*erfc(sqrt(3)/(4*sqrt(t)))",
        integral_density="(1/(2*t))*integral exp(-x-(4*t/3)*x^2) dx",
        Laplace_mixture="(1/t)*integral exp(-lambda*t)*rho(lambda) dlambda",
        complete_monotonicity="k(t)=integral exp(-s*t)*T(s) ds; T(s)=(1-exp(-sqrt(3*s)/2))/2",
        near_zero="k(t)~1/(2*t)", tail="k(t)~sqrt(3*pi)/(8*t^(3/2))",
        exact_rational_integrability_bounds=dict(small_jump_first_moment=F(1, 2),
            large_jump_activity=F(2), min_one_t_total=F(5, 2)),
        total_activity="infinity", first_moment="infinity", small_jump_first_moment_finite=True,
        large_jump_activity_finite=True, drift=F(0), killing=F(0))
    law = dict(u=u, a=a, supplied_Laplace=law_laplace, Laplace="exp(-u*Psi(a))",
        support="[0,infinity)", total_mass=F(1), Laplace_at_zero=F(1),
        construction="pushforward of countable independent normalized compound-Poisson annuli by the almost-surely finite sum",
        annuli="E0=(1,infinity); En=(2^(-n),2^(-(n-1))] for n>=1",
        component="P_(u,n)=exp(-u*K_n)*sum_m (u*K_n)^m/m!*Q_n^(*m)",
        component_mass=F(1), small_jump_sum_expected_upper_bound=u/2,
        large_jump_count_mean_upper_bound=2*u, almost_surely_finite=True,
        law_at_u_zero="delta_0", supplied_mean="0" if u == 0 else "+infinity",
        supplied_atom_at_zero=F(1) if u == 0 else F(0),
        convolution="mu_u*mu_v=mu_(u+v)", weakly_continuous=True,
        continuity_probability_bound="Pr(S_h>epsilon)<=2*h+h/(2*epsilon)",
        uniqueness="Laplace integers -> moments on [0,1] -> polynomial density -> original measure",
        hostile_positive_sign="exp(+u*Psi(a))>1 for u,a>0; not a probability Laplace transform",
        process_paths_constructed=False)
    operator = dict(actual_H="L2((0,infinity),exp(-x)dx;C2)",
        actual_M="M2(Linf((0,infinity),exp(-x)dx))",
        input="B_a=(I+A_a)^-1", positive=True, bounded=True, norm_upper_bound=F(1),
        construction="Psi(B)=norm-integral B*(B+sI)^-1*sigma(s) ds on positive bounded B in this fixed M",
        monotone="B<=C implies Psi(B)<=Psi(C)",
        concave="Psi(theta*B+(1-theta)*C)>=theta*Psi(B)+(1-theta)*Psi(C), 0<=theta<=1",
        actual_parameter_order="Psi(B_(a+u))<=Psi(B_a) for u>=0",
        local_proof="variational inverse-order and inverse-convexity; positive norm-integrable resolvent mixture",
        unbounded_Psi_A_domain_supplied=False, Markov_killing_restriction_adapter=False,
        scalar_trace_determinant_identification=False)
    all_records = {"stieltjes": stieltjes, "levy": levy, "normalized-law": law,
                   "bounded-resolvent": operator}
    return dict(selected_analytic_construction=all_records[mode], stieltjes=stieltjes,
        levy=levy, normalized_law=law, bounded_operator=operator,
        exact_companions=exact_companions(a, u, x, t),
        endpoint=dict(Psi_0=F(0), continuous=True, finite_right_derivative=False,
            Lipschitz_at_zero=False, preserved_increment="pi*c/2+c^2*log(c)/2+(EulerGamma/2-3/4)*c^2+o(c^2)",
            a_log_a_coefficient=F(3, 16)),
        heat_mellin=dict(heat="0<Re(s)<1/2", endpoint_first_response="-1<Re(s)<-1/2",
            original_strip_endpoint_differentiation_valid=False),
        normalized_positive_law_constructed=True, formal_verification=False,
        numerical_Gamma_evaluation=False, numerical_quadrature_performed=False,
        certified_numerical_evaluation=False, sampler_supplied=False, numerical_CDF_supplied=False,
        heat_FoxH_formula=False, normalized_RDIC_identity=False, geometric_realization=False,
        standing_hard_gate_discharged=False, automatic_promotions=0)


def receive_packet(packet):
    values = checked(packet)
    verify_dependencies()
    result = dict(output_sort=OUTPUT_SORT, mode=packet["mode"],
        construction=encode(construction(values, packet["mode"])),
        ingress_budget=deepcopy(INGRESS), proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof="theory353-levy.md",
        authority="receiver-local written positive-law proof plus exact rational companions",
        automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result), automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    verify_dependencies()
    examples = []
    for a, u, x, t in (("0", "0", "1", "1"), ("0", "3/2", "2/3", "1/4"),
                         ("12", "2/3", "3/2", "3/2"),
                         ("64", "64", "999983/1000000", "1/1000000")):
        packet = fixture("normalized-law")
        packet.update(a=a, u=u, x=x, t=t)
        examples.append(receive_packet(packet))
    return dict(schema="Theory353DiffuseLevyEvidence-v1", baseline=BASELINE,
        blind_halo=dict(path="theory353-blind-halo.json", sha256=DEPENDENCIES["theory353-blind-halo.json"]),
        proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof_sha256=DEPENDENCIES["theory353-levy.md"],
        code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        modes={mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
        exact_parameter_examples=examples, companion_family_count=1,
        continuum_scope="all finite real a,u>=0; positive lambda,t; actual bounded resolvent receiver",
        discovery_origin="receiver-local proof of inherited Theory352 Thorin/Levy candidate",
        normalization_authority="explicit positive jump-annulus construction; no mass-escape bridge",
        independent_reconstruction="required root skeptical review; this packet is advisory",
        formal_verification=False, numerical_quadrature_performed=False,
        automatic_promotions=0)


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
            raise SystemExit("refuse to overwrite frozen Levy evidence")
        output.write_text(serialized)
    else:
        print(serialized)
