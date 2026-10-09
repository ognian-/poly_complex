"""All finite Abel-force heat orders and Gamma-normalized Mellin companions.

The infinite-dimensional analytic theorem is written in theory339-pole.md.
These exact coefficient recipes retain every normal-jet pair, not a principal
symbol surrogate; symbolic tangent integrals are never numerically evaluated.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial
import json

import theory338_pole as prior

Gaussian, I = prior.Gaussian, prior.I
metric, heat = prior.metric, prior.prior
BASELINE = "0bf3b5e4c062cf6dea2a504aee0be67dadee5f11"
SCHEMA = "Theory339AbelAllOrdersMellinInput-v1"
MODES = ("all-orders", "mellin-continuation", "top-only-hostile")


def _natural(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f"literal finite nonnegative {name} required")
    return value


def _multiindex(value):
    if type(value) is not tuple or len(value) != 2:
        raise ValueError("literal two-normal-coordinate multiindex required")
    for entry in value:
        _natural(entry, "multiindex entry")
    return value


def canonical_digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def normal_moment_over_sqrt_pi(power):
    """Exact arbitrary finite Gaussian moment, with odd powers rejected by parity."""
    _natural(power, "Gaussian power")
    return Q(0) if power % 2 else Q(factorial(power), 4**(power//2)*factorial(power//2))


def jet_pair_moment(alpha, beta):
    """Integral e^-|v|^2 (iv)^alpha conjugate((iv)^beta) dv / pi."""
    _multiindex(alpha)
    _multiindex(beta)
    return I**(sum(alpha) % 4)*heat.conjugate(I**(sum(beta) % 4))*normal_moment_over_sqrt_pi(
        alpha[0]+beta[0])*normal_moment_over_sqrt_pi(alpha[1]+beta[1])


def normal_indices(order):
    _natural(order, "normal order")
    return [(a, total-a) for total in range(order+1) for a in range(total+1)]


def coefficient_terms(order, index):
    """Lossless formula for C_index, overall common factor 1/(4*pi).

    Each a_alpha is the FULL actual compact tangent coefficient after all
    tangent integrations by parts. No coefficient is supplied or set to zero.
    """
    _natural(order, "normal order")
    _natural(index, "coefficient index")
    rows = []
    for alpha in normal_indices(order):
        for beta in normal_indices(order):
            moment = jet_pair_moment(alpha, beta)
            if moment == Gaussian():
                continue
            degree = (sum(alpha)+sum(beta))//2
            n = index-order+degree
            if n < 0:
                continue
            if moment.imag:
                raise ArithmeticError("nonzero parity-admissible Gaussian moment was not real")
            rows.append({"left_normal_multiindex": list(alpha), "right_normal_multiindex": list(beta),
                         "generator_power": n, "weight_over_common_1_over_4pi": str(moment.real/factorial(n)),
                         "tangent_pairing": "int a_alpha(u) dot conjugate[(Delta_tan-1)^n a_beta(u)] du"})
    return rows


def coefficient_family(order, through):
    _natural(through, "expansion order")
    return [{"index": k, "heat_power": k-order-1, "terms": coefficient_terms(order, k)}
            for k in range(through+1)]


def expansion_receipt(order, through):
    family = coefficient_family(order, through)
    return {"module": "apoly/theory339_pole.py", "call": f"coefficient_family({order},{through})",
            "canonical_json_sha256": canonical_digest(family), "coefficient_count": len(family),
            "retained_pairing_terms": sum(len(row["terms"]) for row in family),
            "common_scalar_factor": "1/(4*pi)", "all_normal_pairs_and_mass_terms_retained": True,
            "finite_recipe_is_analytic_remainder_proof": False}


def mass_generator_terms(power):
    """(Delta-1)^n/n!: independently reconstruct the mass1 bookkeeping."""
    _natural(power, "generator power")
    return [{"tangent_Laplacian_power": k,
             "coefficient": str(Q(comb(power, k)*(-1)**(power-k), factorial(power)))}
            for k in range(power+1)]


def possible_positive_poles(order):
    _natural(order, "normal order")
    return [{"s": p, "heat_coefficient_index": order+1-p,
             "residue": f"C_{order+1-p}/{factorial(p-1)}",
             "pole_exists_iff_coefficient_nonzero": True,
             "guaranteed_for_nonzero_actual_top": p == order+1}
            for p in range(1, order+2)]


def nonpositive_value(order, m):
    _natural(order, "normal order")
    _natural(m, "nonpositive-integer index")
    return {"s": -m, "heat_coefficient_index": order+1+m,
            "reciprocal_Gamma_first_zero_coefficient": str((-1)**m*factorial(m)),
            "continued_value": f"{(-1)**m*factorial(m)}*C_{order+1+m}",
            "pole_canceled": True, "continued_value_is_positive_norm_admission": False}


def actual_R_subleading_companion(a):
    """Check actual order1 tangent rows; the all-divisor formula is written.

    The compact central slice verifies coefficients, not the symbolic integral
    or the whole analytic current. Actual B1 is nonzero along the full divisor.
    """
    beta = 2*(a*a-1)/(a*a)
    a4 = -3*I*a/(2*(a-1)*(a+1)**2)
    c = -a4/6  # common pi omitted in the inherited finite companion
    transport = heat.prior.actual_test_jet_transport(a, "R_Q")
    rows = [row for row in transport["test_functional_rows"]
            if sum(row["test_derivative_multiindex"][:2]) == 1
            and sum(row["test_derivative_multiindex"][2:]) == 0]
    received = {(tuple(row["abel_real_test_wedge"]), tuple(row["test_derivative_multiindex"])):
                Gaussian(*(Q(x) for x in row["functional_coefficient"])) for row in rows}
    x, y = (1, 0, 0, 0), (0, 1, 0, 0)
    expected = {((2,), x): beta*c, ((3,), x): -I*beta*c,
                ((2,), y): -I*beta*c, ((3,), y): -beta*c}
    if received != expected or beta*c == Gaussian():
        raise ArithmeticError("actual R order1 tangent shear normalization failed")
    return {"actual_current": "R_Q", "beta": metric.gj(beta), "c_at_center_over_pi": metric.gj(c),
            "central_normal1_tangent_rows": len(rows), "central_rows_sha256": canonical_digest(rows),
            "reconstruction": "theory336_pole.actual_test_jet_transport(a,'R_Q');filter-pure-normal-order1-rows",
            "full_divisor_B1": "-2*beta*c(nu)*rho(nu)*r(nu)/|r(nu)|^2*(dY2-i*dY3);c(nu)=-pi*A[-4](nu)/6",
            "full_divisor_top_B2": "c(nu)*rho(nu)/|r(nu)|^2*(dY0-i*dY1)",
            "C1_top_only": "-1/(32*pi)*int(|B2|^2+|grad_tan B2|^2)du",
            "C1_full_minus_top_only": "1/(16*pi)*int|B1|^2du=pi*|beta|^2*|a4|^2/72*U",
            "U": "int|r(nu)|^2*|rho(nu)|^2dnu;positive-symbolic",
            "difference_strictly_positive": True, "same_leading_C_and_first_residue": True,
            "second_positive_pole_residue_changed": "Res_(s=2)Z_full-Res_(s=2)Z_top=pi*|beta|^2*|a4|^2*U/72>0",
            "second_positive_pole_itself_guaranteed_nonzero": False,
            "central_rows_are_full_force_or_analytic_proof": False,
            "cutoff_integral_numerically_evaluated": False}


def fixture(mode="mellin-continuation"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal all-orders, mellin-continuation or top-only-hostile mode required")
    return {"schema": SCHEMA, "input_sort": "AbelAllOrdersMellinInput", "mode": mode,
            "baseline": BASELINE, "automatic_promotions": 0,
            "parameter": ["-1", "1/16"], "current": "H_dR_Q", "boundary": "relative", "expansion_order": 6,
            "carrier": "same-S_a-free-actual-pole-chart;not-old-A1-or-global-Kummer",
            "domain": "same336-existence-selected-Abel-cube;strict-interior-force-support;no-effective-L-or-distance",
            "operator": "same338-mass1-relative-or-absolute-Hodge-realization;fixed-boundary-family-in-every-degree",
            "mass": 1, "branch": "same-inherited-w1,w2-R0-and-center0-Abel-primitives;r(0)=1",
            "current_convention": "same-circular-PV-contact-current;no-reextension-in-zeta",
            "pairing": "same-F_Y(w)=F_z(Abel^*w);marked-star_flat_z;all-variable-metric-density-form-minors-and-chain-terms",
            "full_jet": "every-normal-order0-through-J-with-Cc-infinity-tangent-coefficients;all-tangent-derivatives-integrated-by-parts;no-principal-jet-replacement",
            "cutoff": "nonzero-smooth-compact-tangential-rho;normal-chi=1-near-D;strict-interior-total-support",
            "forcing_transition": "retain-F_H-dF_R=T_2[rho*M_2^-1*dR-d(rho*M_1^-1*R)];not-cutoff-only",
            "heat_convention": "E_B(t)=||exp(-t*A_B,q/2)F_Y||_L2^2;Fourier-exp(-i*k*Y);inverse-(2pi)^-4",
            "Mellin_convention": "Z_B(s)=Gamma(s)^-1*int_0^infinity t^(s-1)E_B(t)dt;forcing-energy-not-trace-zeta",
            "tangent_integrals": "same-symbolic-rho,T,W-and-full-jet-pairings;no-numerical-value",
            "output": "NativeAbelAllOrdersMellin;arbitrary-finite-heat-orders-and-entire-plane-meromorphic-forcing-Mellin-continuation"}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelAllOrdersMellinInput required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variable = {"parameter", "current", "boundary", "expansion_order"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed actual carrier/domain/mass/branch/PV/full-jet/pairing/cutoff/forcing/Mellin/authority guard")
    if type(packet["current"]) is not str or packet["current"] not in heat.ORDERS:
        raise ValueError("named inherited actual current required")
    if type(packet["boundary"]) is not str or packet["boundary"] not in ("relative", "absolute"):
        raise ValueError("literal fixed relative or absolute boundary required")
    through = _natural(packet["expansion_order"], "expansion order")
    a = metric.gaussian(packet["parameter"])
    if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
        raise ValueError("same actual upper-half punctured parameter sector required")
    current, boundary = packet["current"], packet["boundary"]
    j = heat.ORDERS[current]
    defect = prior.metric_defect_companion(a)
    result = {"output_sort": "NativeAbelAllOrdersMellin", "actual_current": current,
              "boundary_realization": boundary, "normal_order": j,
              "leading": heat.leading_companion(a, current),
              "full_inherited_PV_transport": heat.full_transport_receipt(a, current),
              "full_metric_defect_receipt": {"call": "theory338_pole.metric_defect_companion(a)",
                                             "canonical_json_sha256": canonical_digest(defect),
                                             "normal_order": 2, "full_defect": defect["full_defect"]},
              "coefficient_reconstruction": expansion_receipt(j, through),
              "all_orders_formula": "C_k=(4pi)^-1 sum_(alpha,beta;n=k-J+d>=0) g_alpha_beta/n!*<a_alpha,(Delta_tan-1)^n a_beta>;d=(|alpha|+|beta|)/2;zero-odd-coordinate-moments-omitted-only",
              "requested_heat_expansion": f"E_B(t)=sum_(k=0)^{through} C_k*t^(k-{j+1})+O(t^({through-j}))",
              "arbitrary_finite_N_proved": True, "expansion_convergence_or_uniform_constants_claimed": False,
              "boundary_error": "O(t^(-2-J)*exp(-c_K/t));strict-interior-support;noneffective-c_K>0",
              "large_time": "E_B(t)<=exp(-(t-1))*E_B(1),t>=1;mass1;all-infinity-Mellin-integrals-entire",
              "Mellin_initial_half_plane": f"Re(s)>{j+1}",
              "requested_subtraction_half_plane": f"Re(s)>{j-through}",
              "Mellin_meromorphic_domain": "entire-complex-plane;possible-simple-poles-only-positive-integers1-through-J+1",
              "possible_positive_poles": possible_positive_poles(j),
              "nonpositive_values": [nonpositive_value(j, m) for m in range(3)],
              "higher_positive_poles_or_half_integer_poles": False,
              "all_local_coefficients_equal_for_relative_absolute_and337Dirichlet": True,
              "boundary_Mellin_difference": "Z_relative-Z_absolute-is-entire-and-zero-at-every-nonpositive-integer;spectra-not-identified",
              "positive_endpoint_integral": f"+infinity-at-s<={j+1};continued-values-and-finite-parts-are-not-admission",
              "actual_force_not_replaced_by_top_jet": True,
              "forcing_correction_retained": True, "automatic_promotions": 0,
              "trace_determinant_FoxH_global_Kummer_old_A1_cycles_regulators_or_hard_benchmark_gates_changed": False,
              "analytic_authority": "receiver-local-written-all-orders-Fourier-Taylor-image-and-Mellin-proof;not-finite-recipe-or-Lean",
              "numerical_cutoff_integral_or_effective_chart_radius_supplied": False}
    if packet["mode"] == "top-only-hostile":
        result["hostile"] = actual_R_subleading_companion(a)
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    pilots = {}
    for current in heat.ORDERS:
        packet = fixture()
        packet["current"] = current
        pilots[current] = receive_packet(packet)
    return {"schema": "Theory339AbelAllOrdersMellinEvidence-v1", "baseline": BASELINE,
            "pilots": pilots, "actual_R_subleading_hostile": actual_R_subleading_companion(metric.gaussian(["-1", "1/16"])),
            "Gaussian_moment_recurrence_checks": [{"power": 2*n,
                                                    "moment_over_sqrt_pi": str(normal_moment_over_sqrt_pi(2*n))}
                                                   for n in range(9)],
            "automatic_promotions": 0,
            "authority": "written-native-all-orders-and-Gamma-cancellation-proof-plus-exact-lossless-coefficient-recipes"}


_certificate = certificate


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
