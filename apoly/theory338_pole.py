"""Same-Abel signed relative/absolute de Rham heat: exact companions.

Analytic domains, image estimates and full marked-force defect are proved in
theory338-pole.md. Finite blocks do not prove those infinite-mode assertions.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations
import json

import theory337_pole as prior

Gaussian, I = prior.Gaussian, prior.I
metric = prior.prior.prior
BASELINE = "3355aa3a12d488787c5e0efb7a75437ddb0d9ece"
SCHEMA = "Theory338AbelDeRhamHeatInput-v1"
MODES = ("relative", "absolute", "dirichlet-hostile")


def _wedge(axes, degree=None):
    if (type(axes) is not tuple or any(type(j) is not int or not 0 <= j < 4 for j in axes)
            or tuple(sorted(set(axes))) != axes or (degree is not None and len(axes) != degree)):
        raise ValueError("increasing literal real wedge tuple required")
    return axes


def eligible(boundary, frequency, axes):
    _wedge(axes)
    if type(boundary) is not str or boundary not in ("relative", "absolute"):
        raise ValueError("literal relative/absolute boundary required")
    if (type(frequency) is not tuple or len(frequency) != 4 or
            any(type(n) is not int or not 0 <= n <= 3 for n in frequency)):
        raise ValueError("four literal bounded nonnegative frequencies0..3 required")
    zeros = {j for j, n in enumerate(frequency) if n == 0}
    return zeros <= set(axes) if boundary == "relative" else not zeros.intersection(axes)


def boundary_pattern(boundary, axes):
    eligible(boundary, (1, 1, 1, 1), axes)
    return ["Neumann" if ((j in axes) == (boundary == "relative")) else "Dirichlet"
            for j in range(4)]


def scaled_differential(boundary, frequency, vector, *, adjoint=False):
    """d/kappa or delta/kappa in one actual admissible frequency block."""
    if type(adjoint) is not bool or type(vector) is not dict:
        raise ValueError("literal block vector and adjoint flag required")
    if not vector:
        eligible(boundary, frequency, ())
        return {}
    out = {}
    for axes, coefficient in vector.items():
        if not eligible(boundary, frequency, axes) or type(coefficient) is not Gaussian:
            raise ValueError("admissible wedge and exact Gaussian coefficient required")
        for j, n in enumerate(frequency):
            if not n or ((j in axes) != adjoint):
                continue
            target = tuple(i for i in axes if i != j) if adjoint else tuple(sorted(axes+(j,)))
            sign = (-1)**sum(i < j for i in axes)
            sign *= 1 if boundary == "relative" else -1
            if not eligible(boundary, frequency, target):
                raise ArithmeticError("differential created an invalid sine-zero mode")
            out[target] = out.get(target, Gaussian())+sign*n*coefficient
    return {axes: coefficient for axes, coefficient in out.items() if coefficient != Gaussian()}


def _sum(left, right):
    result = dict(left)
    for key, value in right.items():
        result[key] = result.get(key, Gaussian())+value
    return {key: value for key, value in result.items() if value != Gaussian()}


def block_companion(boundary, frequency, axes):
    if not eligible(boundary, frequency, axes):
        raise ValueError("basis vector violates relative/absolute zero-mode rule")
    vector = {axes: Gaussian(1)}
    d = lambda v: scaled_differential(boundary, frequency, v)
    delta = lambda v: scaled_differential(boundary, frequency, v, adjoint=True)
    squared = sum(n*n for n in frequency)
    anticommutator = _sum(d(delta(vector)), delta(d(vector)))
    expected = {axes: Gaussian(squared)} if squared else {}
    if d(d(vector)) or delta(delta(vector)) or anticommutator != expected:
        raise ArithmeticError("signed de Rham block identity failed")
    rows = lambda data: [{"wedge": list(ii), "coefficient_over_kappa": metric.gj(c)}
                         for ii, c in sorted(data.items())]
    return {"boundary": boundary, "frequency": list(frequency), "wedge": list(axes),
            "component_boundary_conditions": boundary_pattern(boundary, axes),
            "d": rows(d(vector)), "delta": rows(delta(vector)),
            "d_squared_zero": True, "delta_squared_zero": True,
            "Hodge_eigenvalue_over_kappa_squared": squared,
            "mass_shifted_eigenvalue": {"mass": 1, "kappa_squared_factor": squared},
            "frequency_preserved_by_d_and_delta": True,
            "heat_multiplier_shared_in_every_degree": "exp[-t*(1+kappa^2*|n|^2)/2]",
            "finite_block_is_analytic_domain_proof": False}


def exterior(left, right):
    out = {}
    for i, c in enumerate(left):
        for j, d in enumerate(right):
            if i == j:
                continue
            axes = tuple(sorted((i, j)))
            out[axes] = out.get(axes, Gaussian())+(1 if i < j else -1)*c*d
    return {axes: c for axes, c in out.items() if c != Gaussian()}


def metric_defect_companion(a):
    """Actual first metric jets check the non-cutoff shear in full real wedges.

    Coefficients here are over pi at nu0 and locally constant rho1; the full
    chart formula and all lower coefficients remain equation (10) of the proof.
    """
    sigma = [Gaussian(1), I, Gaussian(), Gaussian()]
    barsigma = [Gaussian(1), -I, Gaussian(), Gaussian()]
    nu = [Gaussian(), Gaussian(), Gaussian(1), I]
    barnu = [Gaussian(), Gaussian(), Gaussian(1), -I]
    germs = metric.pole.coefficient_germs(a, Gaussian())
    c = -germs["A"][-4]/6
    beta = 2*(a*a-1)/(a*a)
    ell = metric.pole.L(a, 1/a)
    axes1, jets1 = metric.normal_density_jets(a, 1, inverse=True)
    axes2, jets2 = metric.normal_density_jets(a, 2, inverse=True)
    r = metric.real_current_components(a, "R_Q")
    h = metric.real_current_components(a, "H_dR_Q")
    top_r = [r.get((ii, 2), Gaussian()) for ii in axes1]
    top_h = [h.get((ii, 3), Gaussian()) for ii in axes2]
    mv = lambda mat, v: [sum((z*w for z, w in zip(row, v)), Gaussian()) for row in mat]
    r_first = mv(jets1[1], top_r)
    h_first = mv(jets2[1], top_h)
    expected_r_first = [beta*c*z for z in barnu]
    expected_h_first = exterior(sigma, barnu)
    if r_first != expected_r_first or any(
            value != beta*c*expected_h_first.get(ii, Gaussian()) for ii, value in zip(axes2, h_first)):
        raise ArithmeticError("actual metric-density shear jet failed")
    h_order2_shear = {ii: -3*value for ii, value in zip(axes2, h_first) if value != Gaussian()}
    d_r_order2_shear = exterior(sigma, [-2*z for z in r_first])
    difference = _sum(h_order2_shear, {ii: -z for ii, z in d_r_order2_shear.items()})
    if difference != {ii: -beta*c*z for ii, z in expected_h_first.items()}:
        raise ArithmeticError("non-cutoff forcing shear difference failed")
    metric_germ = metric.central_metric_germ(a, 1)
    # M(0)=Id, so d(M^-1)=-dM. Verify both tangential density derivatives.
    dM = metric_germ["adjoint_zeroth_order_matrices"]
    tangent_nu = [sum(((Q(dM[2][i][j])-I*Q(dM[3][i][j]))/2*top_r[j]
                          for j in range(4)), Gaussian()) for i in range(4)]
    tangent_barnu = [sum(((Q(dM[2][i][j])+I*Q(dM[3][i][j]))/2*top_r[j]
                             for j in range(4)), Gaussian()) for i in range(4)]
    expected_nu = [ell*c*z for z in barsigma]
    expected_barnu = [metric.conjugate(ell)*c*z for z in barsigma]
    if [-z for z in tangent_nu] != expected_nu or [-z for z in tangent_barnu] != expected_barnu:
        raise ArithmeticError("actual full density tangential derivative failed")
    rows = lambda data: [{"wedge": list(ii), "coefficient_over_pi": metric.gj(z)}
                         for ii, z in sorted(data.items()) if z != Gaussian()]
    return {"beta": metric.gj(beta), "c_over_pi": metric.gj(c), "ell": metric.gj(ell),
            "metric_R_first_sigma_derivative_times_top_R": [metric.gj(z) for z in r_first],
            "metric_H_first_sigma_derivative_times_top_H": rows(dict(zip(axes2, h_first))),
            "pure_sigma_squared_shear_defect": rows(difference),
            "pure_sigma_squared_tangential_density_defect": rows(_sum(
                {ii: ell*c*z for ii, z in exterior(barsigma, nu).items()},
                {ii: metric.conjugate(ell)*c*z for ii, z in exterior(barsigma, barnu).items()})),
            "mixed_sigma_barsigma_defect": rows({ii: 2*beta*c*z for ii, z in exterior(barsigma, barnu).items()}),
            "nonzero_even_where_cutoff_locally_constant": beta*c != Gaussian(),
            "exact_normal_order": 2,
            "full_defect": "T_2[rho*M_2^-1*dR-d(rho*M_1^-1*R)];all-variable-metric-density-form-PV-and-cutoff-terms-retained",
            "finite_central_jet_is_full_defect_or_analytic_proof": False}


def fixture(mode="relative"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal relative, absolute or dirichlet-hostile mode required")
    return {"schema": SCHEMA, "input_sort": "AbelDeRhamHeatInput", "mode": mode,
            "baseline": BASELINE, "automatic_promotions": 0,
            "parameter": ["-1", "1/16"], "current": "H_dR_Q",
            "carrier": "same-S_a-free-actual-pole-chart;not-old-A1-or-global-Kummer",
            "domain": "same336-existence-selected-Abel-cube;strict-interior-force-support;no-effective-L",
            "operator": "1+relative-or-absolute-Hodge-Laplacian;actual-mixed-sin-cos-boundary-realization",
            "mass": 1, "boundary_family": "same-literal-mode-in-every-degree;Dirichlet-mode-is-hostile-only",
            "branch": "same-inherited-w1,w2-R0-and-center0-Abel-primitives;r(0)=1",
            "current_convention": "same-circular-PV-contact-current;no-reextension-in-zeta",
            "pairing": "same-F_Y(w)=F_z(Abel^*w);marked-star_flat_z;full-metric-density-and-form-adapter",
            "cutoff": "nonzero-smooth-compact-tangential-rho;normal-chi=1-near-D;strict-interior-total-support",
            "forcing_transition": "retain-F_H-dF_R=T_2[rho*M_2^-1*dR-d(rho*M_1^-1*R)];not-cutoff-only",
            "heat_convention": "E(t)=||exp(-t*A_B,q/2)F_Y||_L2^2;same337-Fourier-and-Gamma-normalization",
            "tangent_integrals": "same337-symbolic-T-and-W;no-numerical-value",
            "output": "NativeAbelDeRhamHeat;native-boundary-commutation-interior-first-residue-and-retained-force-defect"}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelDeRhamHeatInput required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in {"parameter", "current"}):
        raise ValueError("changed native boundary/carrier/mass/branch/PV/pairing/cutoff/forcing/authority guard")
    if type(packet["current"]) is not str or packet["current"] not in prior.ORDERS:
        raise ValueError("named inherited actual current required")
    a = metric.gaussian(packet["parameter"])
    if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
        raise ValueError("same actual upper-half punctured parameter sector required")
    current, mode = packet["current"], packet["mode"]
    j = prior.ORDERS[current]
    result = {"output_sort": "NativeAbelDeRhamHeat", "actual_current": current,
              "boundary_realization": mode, "leading": prior.leading_companion(a, current),
              "full_inherited_PV_transport": prior.full_transport_receipt(a, current),
              "full_metric_forcing_defect": metric_defect_companion(a),
              "heat_remainder": f"E_B(t)=C*t^(-{j+1})+O(t^(-{j}));same337-C",
              "boundary_comparison": "E_B-E_337Dirichlet=O(t^(-2-J)*exp(-c/t));strict-interior-support",
              "first_Mellin_pole": str(j+1), "first_residue_preserved": True,
              "Mellin_initial_half_plane": f"Re(s)>{j+1}",
              "Mellin_meromorphic_half_plane": f"Re(s)>{j}",
              "endpoint_positive_integral": "+infinity;continued-finite-part-is-not-admission",
              "full_actual_force_not_replaced_by_top_jet": True,
              "forcing_is_exact_unmodified_deRham_pair": False,
              "adapter_defect_is_only_cutoff": False,
              "defect_normal_order": 2, "defect_negative_scale_threshold": "s>3;strict",
              "defect_leading_C": "(2pi)^-2*int_du int exp(-|v|^2)*|P_defect,2(u,v)|^2dv>0;symbolic",
              "defect_first_residue": "C_defect/2",
              "global_Kummer_old_A1_cycles_regulators_or_hard_benchmark_gates_changed": False,
              "analytic_authority": "receiver-local-written-mixed-boundary-and-full-adapter-proof;not-finite-blocks-or-Lean",
              "numerical_cutoff_heat_constant_or_effective_cube_supplied": False}
    if mode == "dirichlet-hostile":
        result["d_and_delta_commute_with_heat"] = False
        result["hostile"] = {"witness": "first-sine-product-dY_I;derivative-in-one-axis-is-first-cosine",
                             "failure": "nonzero-target-face-trace;escapes-all-component-Dirichlet-form-domain",
                             "new_receiver_constructed_in_this_mode": False}
    else:
        result["d_and_delta_commute_with_heat"] = True
        result["signed_block"] = block_companion(mode, (1, 2, 0, 1), (0, 2) if mode == "relative" else (0, 1))
        result["corrected_transition"] = "heat_B,2(F_H)=d_B*heat_B,1(F_R)+heat_B,2(D_force)"
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    blocks = [block_companion(boundary, (1, 2, 0, 1), axes)
              for boundary in ("relative", "absolute")
              for q in range(5) for axes in combinations(range(4), q)
              if eligible(boundary, (1, 2, 0, 1), axes)]
    return {"schema": "Theory338AbelDeRhamHeatEvidence-v1", "baseline": BASELINE,
            "pilots": {mode: receive_packet(fixture(mode)) for mode in MODES},
            "signed_blocks": blocks,
            "zero_modes": [block_companion("relative", (0, 0, 0, 0), (0, 1, 2, 3)),
                           block_companion("absolute", (0, 0, 0, 0), ())],
            "automatic_promotions": 0,
            "authority": "written-all-mode-proof-plus-exact-signed-and-actual-metric-jet-companions"}


_certificate = certificate


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
