"""Same-Abel actual-current heat normalization: compact exact companions.

The image-kernel/remainder and first-residue proofs are in theory337-pole.md.
No finite coefficient check proves a heat asymptotic, and the tangential
cutoff integral remains symbolic. The full inherited PV/test transport is
reconstructible from its dependency and digest, rather than repeated here.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial
import json

import theory336_pole as prior

Gaussian, I = prior.Gaussian, prior.I
BASELINE = "9e06002200d13e8e014ff57dd8d13ed7409696e6"
SCHEMA = "Theory337ActualCurrentHeatInput-v1"
MODES = ("normalization", "mellin-residue", "endpoint-hostile")
ORDERS = prior.prior.prior.ORDERS
DEGREES = prior.DEGREES


def conjugate(value):
    return Gaussian(value.real, -value.imag)


def normal_gaussian_moment(power):
    """Integral exp(-x^2)*x^power dx divided by sqrt(pi)."""
    if type(power) is not int or not 0 <= power <= 6:
        raise ValueError("literal bounded Gaussian power0..6 required")
    if power % 2:
        return Q(0)
    half = power//2
    return Q(factorial(power), 4**half*factorial(half))


def holomorphic_symbol(order):
    """The full real polynomial ((i*xi1+xi2)/2)^order, not |xi|^order."""
    if type(order) is not int or not 0 <= order <= 3:
        raise ValueError("literal actual normal order0..3 required")
    return {(k, order-k): Gaussian(Q(comb(order, k), 2**order))*I**k
            for k in range(order+1)}


def gaussian_cross(left_order, right_order):
    """Exact complex Gaussian symbol pairing divided by pi."""
    left, right = holomorphic_symbol(left_order), holomorphic_symbol(right_order)
    return sum((c*conjugate(d)*normal_gaussian_moment(p[0]+q[0])*
                normal_gaussian_moment(p[1]+q[1])
                for p, c in left.items() for q, d in right.items()), Gaussian())


def leading_companion(a, current):
    """All-divisor density cancellation algebra; no cutoff integral evaluated.

    A[-4]=a4*r with the inherited r=R0=alpha1(0,nu). Along D,
    du=|r|^2 dnu and the normal form adapter is Id. R/H top vectors
    therefore have their |r| factors cancelled in the integrated square.
    This is a consequence of the written all-nu identities, not nu0 sampling.
    """
    if type(current) is not str or current not in ORDERS:
        raise ValueError("named actual current required")
    j = ORDERS[current]
    a4 = -3*I*a/(2*(a-1)*(a+1)**2)
    germs = prior.prior.pole.coefficient_germs(a, Gaussian())
    if a4 != germs["A"][-4] or a4 == Gaussian():
        raise ArithmeticError("actual inherited A[-4]/R0 formula failed")
    moment = gaussian_cross(j, j)
    expected_moment = Q(factorial(j), 4**j)
    if moment != Gaussian(expected_moment):
        raise ArithmeticError("normal holomorphic Gaussian moment failed")
    if current == "ordinary-divisor":
        top = [{"wedge": [0, 1], "coefficient": "rho(nu)/|r(nu)|^2"}]
        integral = "W=int_R2 |rho(nu)|^2/|r(nu)|^2 dnu;positive-symbolic"
        lead, residue, pi_power = Q(1, 4), Q(1, 4), -1
        integrated_norm = "W"
    else:
        # Independently retain the inherited real wedge factors at the center.
        old = prior.prior.real_current_components(a, current)
        factors = {(0,): Gaussian(1), (1,): -I} if current == "R_Q" else {(0, 1): -2*I}
        c0 = -a4/6
        if any(old.get((axes, j), Gaussian()) != c0*c for axes, c in factors.items()):
            raise ArithmeticError("actual marked-star top wedge normalization failed")
        wedge_square = sum((prior.prior.norm(c) for c in factors.values()), Q(0))
        integrated_over_pi_squared_T = prior.prior.norm(a4)*wedge_square/36
        # Gaussian moment/(2pi)^2 times the integrated vector norm.
        lead = expected_moment*integrated_over_pi_squared_T/4
        residue = lead/factorial(j)
        pi_power = 1
        top = [{"wedge": list(axes), "constant_over_c": prior.prior.gj(c)}
               for axes, c in factors.items()]
        integral = "T=int_R2 |rho(nu)|^2 dnu;positive-symbolic"
        integrated_norm = f"pi^2*({integrated_over_pi_squared_T})*T"
    return {"normal_order": j, "form_degree": DEGREES[current],
            "A_minus4_over_same_R0": prior.prior.gj(a4),
            "tangential_Abel_derivative": "r(nu)=R0(nu);r^2=F_a(1/a)/F_a(1/a+nu);r(0)=1",
            "tangential_measure": "du=|r(nu)|^2*dnu",
            "top_Abel_scalar_R_H": "c(u)=-pi*a4*r(nu)*rho(nu)/(6*|r(nu)|^2);nu=tau_D^-1(u)",
            "top_Abel_real_wedges": top,
            "integrated_top_vector_norm_squared": integrated_norm,
            "unevaluated_tangential_integral": integral,
            "normal_symbol_terms": [{"powers": list(p), "coefficient": prior.prior.gj(c)}
                                    for p, c in holomorphic_symbol(j).items()],
            "normal_gaussian_moment_over_pi": str(expected_moment),
            "leading_C": {"rational_factor": str(lead), "pi_power": pi_power,
                          "integral_symbol": "W" if current == "ordinary-divisor" else "T"},
            "first_Mellin_residue": {"rational_factor": str(residue), "pi_power": pi_power,
                                     "integral_symbol": "W" if current == "ordinary-divisor" else "T"},
            "all_divisor_normalization_authority": "written-full-tangential-Abel-form-density-identity;not-central-sampling",
            "actual_cutoff_integral_or_heat_constant_numerically_evaluated": False}


def full_transport_receipt(a, current):
    """Compact address of the complete, lower-term-retaining finite companion."""
    transport = prior.actual_test_jet_transport(a, current)
    encoded = json.dumps(transport, sort_keys=True, separators=(",", ":")).encode()
    return {"module": "apoly/theory336_pole.py", "call": "actual_test_jet_transport(a,current)",
            "canonical_json_sha256": sha256(encoded).hexdigest(),
            "test_functional_rows": len(transport["test_functional_rows"]),
            "highest_normal_test_rows": len(transport["highest_normal_test_rows"]),
            "all_lower_form_and_composition_rows_retained_in_reconstruction": True,
            "finite_rows_are_not_full_tangential_force_or_heat_proof": True,
            "full_actual_force": "F_Y(w)=F_z(Abel^*w);entire-inherited-PV-contact-germs-and-rho;lower-jets-never-deleted"}


def fixture(mode="mellin-residue"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal normalization, mellin-residue or endpoint-hostile mode required")
    return {"schema": SCHEMA, "input_sort": "ActualAbelHeatNormalizationInput", "mode": mode,
            "baseline": BASELINE, "automatic_promotions": 0,
            "parameter": ["-1", "1/16"], "current": "H_dR_Q",
            "carrier": "same-S_a-free-actual-pole-chart;not-old-A1-or-global-Kummer",
            "operator": "same336-A_q=1+Friedrichs-connection-Laplacian;all-component-Dirichlet-Abel-cube",
            "domain": "same336-existence-selected-Abel-cube;closed-cube-inside-actual-chart;no-effective-L-or-distance",
            "branch": "same-inherited-w1,w2-and-R0;r(0)=1;actual-Abel-primitives-center0",
            "current_convention": "same-circular-PV-contact-current;no-reextension-in-zeta",
            "pairing": "same-F_Y(w)=F_z(Abel^*w);marked-star_flat_z;all-form-minors-and-chain-terms",
            "cutoff": "nonzero-smooth-compact-tangential-rho;normal-chi=1-near-D-support;total-support-strictly-interior",
            "tangential_input": "rho-and-T-or-W-symbolic;no-supplied-numerical-integral",
            "heat_convention": "E(t)=||exp(-t*A_q/2)F_Y||_L2^2;Fourier-exp(-i*k*Y);inverse-(2pi)^-4",
            "output": "NativeActualAbelHeatNormalization;local-leading-coefficient-formula-and-first-residue"}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal ActualAbelHeatNormalizationInput required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variables = {"parameter", "current"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                         for k, v in expected.items() if k not in variables):
        raise ValueError("changed actual carrier/domain/operator/branch/PV/pairing/cutoff/heat/authority guard")
    current = packet["current"]
    if type(current) is not str or current not in ORDERS:
        raise ValueError("named actual current required")
    a = prior.prior.gaussian(packet["parameter"])
    if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
        raise ValueError("same actual upper-half punctured parameter sector required")
    leading = leading_companion(a, current)
    j = ORDERS[current]
    result = {"output_sort": "NativeActualAbelHeatNormalization", "actual_current": current,
              "leading": leading, "full_transport": full_transport_receipt(a, current),
              "general_top_symbol_formula": "C=(2pi)^-2*int_du int_R2 exp(-|xi|^2)*||P_J(u,xi)||^2 dxi",
              "heat_remainder": f"E(t)=C*t^(-{j+1})+O(t^(-{j}));t-downarrow0",
              "remainder_authority": "written-Fourier-parity-tangential-Schwartz-and-Dirichlet-image-derivative-proof;not-finite-modes",
              "boundary_difference": "O(t^(-2-J)*exp(-c/t));some-c>0-from-strict-interior-support;noneffective",
              "C_strictly_positive": True,
              "Mellin_initial_half_plane": f"Re(s)>{j+1}",
              "Mellin_meromorphic_half_plane": f"Re(s)>{j}",
              "first_pole": str(j+1), "residue_relation": f"Res_at_{j+1} Z(s)=C/{factorial(j)}",
              "actual_force_not_replaced_by_top_jet": True,
              "new_PV_or_marked_star_metric_cast": False,
              "numerical_heat_constant_current_norm_solution_or_radius_evaluated": False,
              "old_Hminus1_global_cycle_regulator_or_standing_hard_gate_changed": False,
              "Gamma_continuation_is_finite_current_norm": False,
              "analytic_authority": "receiver-local-written-proof;not-Lean-kernel-or-finite-check"}
    if packet["mode"] == "endpoint-hostile":
        result["endpoint"] = {"s": str(j+1), "positive_Mellin_integral": "+infinity",
                              "Gamma_normalized_truncated_integral": "Gamma(J+1)^-1*int_epsilon^1 t^J*E(t)dt=(C/J!)*log(1/epsilon)+O(1)",
                              "unnormalized_truncated_integral": "int_epsilon^1 t^J*E(t)dt=C*log(1/epsilon)+O(1)",
                              "continuation_value_or_finite_part_is_admission": False}
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    pilots = {}
    for current in ORDERS:
        packet = fixture()
        packet["current"] = current
        pilots[current] = receive_packet(packet)
    return {"schema": "Theory337ActualAbelHeatEvidence-v1", "baseline": BASELINE,
            "pilots": pilots, "Gaussian_cross_moments_over_pi": [
                {"left_order": j, "right_order": k, "value": prior.prior.gj(gaussian_cross(j, k))}
                for j in range(4) for k in range(4)],
            "endpoint_hostile": receive_packet(fixture("endpoint-hostile")),
            "authority": "written-actual-local-heat-remainder-and-residue-proof-plus-exact-normalization-companions",
            "automatic_promotions": 0}


_certificate = certificate


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
