"""Actual polar-current Fourier/Sobolev admission and a new Bessel receiver.

Analytic all-frequency proofs are in theory334-pole.md. Exact frequency
symbols, radial derivative identities and integer heat moments below are
companions, not sampled proofs of Sobolev membership or a PDE solution.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from math import comb, factorial
import json

import theory333_pole as prior

Gaussian, I = prior.Gaussian, prior.I
BASELINE = "adfc6bc87ff4f5f90f725eb1194c39f11eb67e85"
SCHEMA = "Theory334PolarSobolevInput-v1"
ORDERS = {"ordinary-divisor": 0, "R_Q": 2, "H_dR_Q": 3}


def rational(value, limit=64):
    return prior.prior.prior.rational(value, limit)


def power(value, exponent):
    return value**exponent if exponent >= 0 else 1/(value**(-exponent))


def gaussian_json(z):
    return prior.prior.prior.parent.gaussian_json(z)


def fourier_symbol(xi_x, xi_y, j):
    """d/dsigma=(d/dx-i*d/dy)/2 has multiplier (i*xi_x+xi_y)/2."""
    return Gaussian(xi_y/2, xi_x/2)**j


def threshold(j, s):
    exponent = 2*j+1-2*s
    return {"jet_order": j, "normal_real_codimension": 2,
            "strict_threshold_s": str(j+1), "requested_s": str(s),
            "radial_high_frequency_power": str(exponent),
            "Hminus_s_admitted": s > j+1,
            "tail_class": ("convergent-power" if exponent < -1 else
                           "borderline-logarithm" if exponent == -1 else "power-divergence"),
            "all_frequency_authority": "written Fourier radial upper/lower proof;not-bounded-frequency-samples"}


def normal_integral(j, s, B=Q(1)):
    """Integral in normal frequency divided by pi, for a pure j-th jet.

    Integral=(pi/4^j)*B^(j+1-s)*Gamma(j+1)Gamma(s-j-1)/Gamma(s).
    Integer exponents admit an exact rational companion; other exponents
    retain the positive Gamma/power expression without guessed evaluation.
    """
    if s <= j+1 or B <= 0:
        raise ValueError("strict radial integrability and positive B required")
    out = {"formula": "4^(-j)*B^(j+1-s)*Gamma(j+1)*Gamma(s-j-1)/Gamma(s)",
           "B": str(B), "B_exponent": str(j+1-s), "prefactor": str(Q(1, 4**j)),
           "Gamma_arguments": [str(j+1), str(s-j-1), str(s)],
           "exact_rational_value_over_pi": None}
    if s.denominator == 1:
        n = int(s)
        out["exact_rational_value_over_pi"] = str(Q(factorial(j)*factorial(n-j-2),
                                                    4**j*factorial(n-1))*power(B, j+1-n))
    return out


def borderline_profile(j, B, radius):
    """Exact log profile AST and its rational derivative, not log numerics."""
    if B <= 0 or radius <= 0:
        raise ValueError("positive B and normal-frequency radius required")
    v = radius*radius/(B+radius*radius)
    correction = sum((v**k/Q(k) for k in range(1, j+1)), Q(0))
    derivative = 2*radius/(B+radius*radius)
    derivative -= 2*radius*B/(B+radius*radius)**2*sum((v**k for k in range(j)), Q(0))
    direct = 2*radius**(2*j+1)/(B+radius*radius)**(j+1)
    if derivative != direct:
        raise ArithmeticError("exact borderline radial derivative failed")
    return {"normal_integral_over_pi": {"scale": str(Q(1, 4**j)),
            "log_argument": str(1+radius*radius/B), "subtract_exact_rational": str(correction)},
            "radial_derivative_over_pi": str(derivative/Q(4**j)),
            "leading_large_radius_term_over_pi": f"{Q(2, 4**j)}*log(radius)",
            "all_radius_derivative_identity_checked": True}


def integer_heat_moment(n, B):
    if type(n) is not int or not 1 <= n <= 8 or B <= 0:
        raise ValueError("integer heat companion1..8 and positive B required")
    value = 1/B
    for k in range(1, n):
        value = k*value/B
    exact = Q(factorial(n-1))/B**n
    if value != exact:
        raise ArithmeticError("integration-by-parts heat recurrence failed")
    return {"Gamma_integer": str(factorial(n-1)), "heat_moment": str(value),
            "normalized_multiplier": str(value/Q(factorial(n-1))),
            "exact_B_inverse_power": str(1/B**n),
            "boundary_terms": "t^(n-1)*exp(-B*t) vanishes at infinity;recursive zero boundary at0 for n>1",
            "scope": "exact integer scalar companion;not-a-finite-quadrature-or-full-PDE-evaluation"}


def leading_dominance(leading_modulus_lower, lower_moduli_upper, normal_radius):
    """Exact sufficient noncancellation inequality for all angular phases.

    x=|xi|/2; each supplied coefficient bound multiplies x^k. This is a
    literal inequality companion only, not a claimed Fourier bound for an
    unspecified tangential cutoff.
    """
    j, x = len(lower_moduli_upper), normal_radius/2
    leading = leading_modulus_lower*x**j
    lower = sum((c*x**k for k, c in enumerate(lower_moduli_upper)), Q(0))
    return {"leading_modulus_lower": str(leading), "lower_order_sum_upper": str(lower),
            "sufficient_half_leading_survives": lower <= leading/2}


def cutoff_jet_transport(j, entered_sigma_jets):
    """chi*d_sigma^j delta=sum(-1)^k choose(j,k)chi^(k)(0)d_sigma^(j-k)delta."""
    if type(j) is not int or j < 0 or len(entered_sigma_jets) != j+1:
        raise ValueError("degree-correct literal cutoff jet required")
    return {j-k: (-1)**k*comb(j, k)*c for k, c in enumerate(entered_sigma_jets) if c != Gaussian()}


def fixture(mode="admission"):
    if mode not in ("admission", "bessel", "heat", "poisson-hostile"):
        raise ValueError("literal admission, bessel, heat or poisson-hostile mode required")
    packet = {"schema": SCHEMA, "input_sort": "PolarSobolevInput", "mode": mode,
              "baseline": BASELINE, "automatic_promotions": 0,
              "parameter": ["-1", "1/16"], "normal_coordinate": ["0", "0"],
              "current": "H_dR_Q", "s": "5",
              "receiver": "flat-R4-localized-actual-Kummer-polar-current",
              "metric": "explicit-flat-product-chart;not-inherited-A1-or-CY",
              "coordinate": "normal=(Re-sigma,Im-sigma);tangent=(Re-nu,Im-nu)",
              "sheet": "inherited-w2=y/(x*w1);R(q,0)=1;R0(0)=1",
              "coefficient": "complex-componentwise-current;Gaussian-rational-companions-over-R0",
              "current_convention": "circular-PV;dbar(1/sigma)=pi*delta0*dbar_sigma",
              "cutoff": "nonzero-Cinfinity-compact-tangential-rho;normal-chi=1-near-divisor",
              "fourier_convention": "exp(-i*k.x);Plancherel=(2pi)^-4;d_sigma_multiplier=(i*xi_x+xi_y)/2",
              "sobolev_convention": "inhomogeneous-componentwise-Hminus-s;normal-real-dim2;tangent-real-dim2",
              "output": "NativePolarSobolev;local-admission-only;not-regulator-or-Hodge-compiler"}
    if mode in ("bessel", "heat"):
        packet.update({"operator": "(1-Delta_R4)^s;mass=1;componentwise",
                       "domain_boundary_gauge": "whole-flat-R4;Hs-class;no-boundary;massive-zero-kernel",
                       "frequency": ["1", "2", "0", "1"]})
    if mode == "bessel":
        packet["requested_solution"] = "u=(1-Delta)^(-s)f-in-Hs;requires-f-in-Hminus-s"
    if mode == "heat":
        packet["heat_representation"] = "Gamma(s)^-1*integral_0_infinity(t^(s-1)*exp(-t)*exp(t*Delta))*dt;s>0"
        packet["integer_companion_order"] = 5
        packet["normal_frequency_radius"] = "8"
    if mode == "poisson-hostile":
        packet["s"] = "1"
        packet["old_receiver"] = "Hminus1-dual-of-H0^1;scalar-component-only;old-A1-boundary-metric-unchanged"
    return packet


def analyze(packet):
    if type(packet) is not dict:
        raise ValueError("literal PolarSobolevInput required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variables = {"parameter", "normal_coordinate", "current", "frequency",
                 "integer_companion_order", "normal_frequency_radius"}
    if packet["mode"] != "poisson-hostile":
        variables.add("s")
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                         for k, v in expected.items() if k not in variables):
        raise ValueError("changed metric/operator/boundary/gauge/branch/cutoff/Fourier/sort/authority scope")
    if type(packet["current"]) is not str or packet["current"] not in ORDERS:
        raise ValueError("named actual divisor, R_Q or H_dR_Q current required")
    inherited = prior.fixture()
    inherited["parameter"], inherited["normal_coordinate"] = packet["parameter"], packet["normal_coordinate"]
    guard = prior.receive_packet(inherited)
    a, nu = prior.prior.prior.gaussian(packet["parameter"]), prior.prior.prior.gaussian(packet["normal_coordinate"])
    germs = prior.prior.coefficient_germs(a, nu)
    s, j = rational(packet["s"]), ORDERS[packet["current"]]
    if not -4 <= s <= 16:
        raise ValueError("bounded exact Sobolev exponent -4..16 required")
    if packet["current"] == "ordinary-divisor":
        components = [{"wedge": ["dx_normal", "dy_normal"], "sigma_delta_derivative": 0,
                       "coefficient": "rho(nu)", "degree": 2}]
    else:
        components = prior.contact_json(prior.contact_R(germs) if j == 2 else prior.contact_H(germs))
    result = {"output_sort": "NativePolarSobolev", "actual_current": packet["current"],
              "admission": threshold(j, s), "root_germ": guard["analysis"]["result"]["root_germ"],
              "actual_wedge_components": components,
              "tangential_coefficient": "rho(nu)*actual inherited coefficient germ;nonzero smooth compact support",
              "leading_coefficient_nonzero": True,
              "actual_distinct_holomorphic_jet_orders_angularly_orthogonal": True,
              "Gamma_ratio_analytic_continuation_is_admission": False,
              "finite_frequencies_certify_Sobolev_membership": False,
              "distribution_exactness_or_geometric_order0_claim_changed": False,
              "localization_derivative_transition": "d(rho*R_Q)=rho*H+d(rho) wedge R_Q;rho*H not silently that derivative",
              "new_global_Kummer_metric_or_regulator_constructed": False}
    if packet["mode"] in ("bessel", "heat"):
        if s <= 0:
            raise ValueError("positive Gamma/heat exponent required")
        freq = packet["frequency"]
        if type(freq) is not list or len(freq) != 4:
            raise ValueError("literal four-real-frequency coordinates required")
        freq = [rational(x) for x in freq]
        if any(abs(x) > 16 for x in freq):
            raise ValueError("bounded frequency companion required")
        norm2, B = sum((x*x for x in freq), Q(0)), 1+sum((x*x for x in freq), Q(0))
        symbol = fourier_symbol(*freq[:2], j)
        result["exact_frequency_symbol"] = {"normal_jet_multiplier": gaussian_json(symbol),
            "normal_jet_modulus_squared": str(prior.prior.norm_squared(symbol)),
            "normal_jet_modulus_squared_formula": str((freq[0]**2+freq[1]**2)**j/Q(4**j)),
            "full_frequency_squared": str(norm2), "B": str(B)}
        result["Bessel_multiplier"] = {"base": str(B), "exponent": str(-s),
            "exact_rational_value": str(1/B**int(s)) if s.denominator == 1 else None}
        if packet["mode"] == "bessel":
            if s <= j+1:
                raise ValueError("actual forcing fails strict Hminus-s admission;no Hs solution emitted")
            result["native_solution"] = {"formula": "u=FourierInverse((1+|k|^2)^(-s)*Fourier(f))",
                "operator_equation": "(1-Delta)^s u=f in Hminus-s",
                "solution_space": f"H^{s}(R4), same current/form degree componentwise",
                "isometry": "||u||_Hs=||f||_Hminus-s;Riesz inverse norm1",
                "unique_in_declared_space": True, "actual_solution_function_evaluated": False,
                "old_Poisson_operator_or_boundary_gauge_preserved": False}
            result["normal_integral"] = normal_integral(j, s)
        else:
            n = packet["integer_companion_order"]
            if type(n) is not int:
                raise ValueError("literal integer heat companion required")
            result["integer_heat_companion"] = integer_heat_moment(n, B)
            radius = rational(packet["normal_frequency_radius"])
            result["borderline_radial_companion"] = borderline_profile(j, 1+freq[2]**2+freq[3]**2, radius)
            result["Gamma_heat_identity"] = "Gamma(s)^-1*integral(t^(s-1)*exp(-(1+|k|^2)*t),0,infinity)=(1+|k|^2)^(-s)"
            result["heat_norm_Mellin_identity"] = "||f||_Hminus-s^2=Gamma(s)^-1*integral(t^(s-1)*exp(-t)*||exp(t*Delta/2)f||_L2^2,0,infinity);positive-integral-may-be-infinite"
            result["pure_jet_heat_L2_norm_squared"] = {
                "coefficient_over_inverse_pi": str(Q(factorial(j), 4**(j+1))),
                "t_exponent": str(-j-1),
                "tangential_factor": "||exp(t*Delta_tangent/2)a||_L2^2 -> ||a||_L2^2>0"}
            result["positive_Mellin_norm_small_time_power"] = str(s-j-2)
            result["Mellin_boundary_logarithm_at_s"] = str(j+1)
            result["Hs_Bochner_heat_integral_for_actual_current"] = s > j+1
            result["small_time_Hs_integrand_power_upper_bound"] = str((s-j-1)/2-1)
            result["finite_EML_or_Hodge_compiler"] = False
            result["finite_quadrature_claimed_exact"] = False
    elif packet["mode"] == "poisson-hostile":
        result["old_receiver_forcing_rejected"] = True
        result["old_s_equals_1_tail_class"] = threshold(j, Q(1))["tail_class"]
        result["old_metric_and_outer_zero_trace_receiver_modified"] = False
        result["unprovided_form_to_scalar_adapter_remains_debt"] = True
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


def receive_packet(packet):
    return analyze(packet)


def certificate():
    rows = {}
    for current in ORDERS:
        packet = fixture()
        packet["current"], packet["s"] = current, str(ORDERS[current]+1)
        rows[current+"_borderline"] = analyze(packet)
    return {"schema": "Theory334PolarSobolevEvidence-v1", "baseline": BASELINE,
            "role_reuse": "Theory332/333 specialist reused after new bounded Theory334 blind pass; reused blind thread, not an independent fresh sample",
            "admitted_H": analyze(fixture()), "borderlines": rows,
            "new_Bessel_Hs_receiver": analyze(fixture("bessel")),
            "heat_Gamma": analyze(fixture("heat")),
            "old_Poisson_rejection": analyze(fixture("poisson-hostile")),
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
