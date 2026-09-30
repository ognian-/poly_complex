"""Actual Abel Dirichlet spectral receiver and exact central test-jet transport.

The all-mode theorem and noneffective chart choice are in theory336-pole.md.
The backend constructs a symbolic spectral inverse, not a numerical solution,
chart radius, current norm, heat coefficient, or global regulator.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json

import theory335_pole as prior

Gaussian, I, Series = prior.Gaussian, prior.I, prior.Series
BASELINE = "3ce7f0e559c0edfaf59bebc8e2f060825c047b4e"
SCHEMA = "Theory336AbelSpectralRealizationInput-v1"
DEGREES = prior.DEGREES
REGULARITIES = tuple(str(Q(k, 2)) for k in range(2, 13))


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply(left, right):
    return [[sum((left[i][k]*right[k][j] for k in range(len(right))), Series())
             for j in range(len(right[0]))] for i in range(len(left))]


def series_json(value):
    return [prior.gj(x) for x in value.coefficients]


def abel_germ(a, degree):
    """Actual normalized Abel map through pure sigma order3, nu=bar_sigma=0.

    Alpha1^2=F(1/a)/F(X+nu), alpha2^2=a/[(a*sigma^2+1)
    *(sigma^2+a)*(1-sigma^2)], with alpha1(0)=alpha2(0)=1.
    The anti-holomorphic Abel derivatives are1 on this formal slice. Their
    realification must not be replaced by taking conjugates of sigma-series.
    """
    if type(degree) is not int or degree not in (1, 2):
        raise ValueError("literal actual degree1 or2 required")
    x2 = (a*a-1)/(a*a)
    ell = prior.pole.L(a, 1/a)
    curvature = a+1/a-1
    alpha1 = Series([1, 0, -ell*x2])
    alpha2 = Series([1, 0, -curvature/2])
    b = Series([0, 2*x2, 0, -4*x2/a])
    holomorphic = [[alpha2, Series()], [alpha1*b, alpha1]]
    J = [[Series() for _ in range(4)] for _ in range(4)]
    for i, k in product(range(2), repeat=2):
        h, antih = holomorphic[i][k], Series([int(i == k)])
        J[2*i][2*k] = J[2*i+1][2*k+1] = (h+antih)/2
        J[2*i][2*k+1] = (h-antih)*I/2
        J[2*i+1][2*k] = (h-antih)/(2*I)
    zeta = Series([0, 1, 0, -curvature/6])
    tau = Series([0, 0, x2])
    coordinates = [zeta/2, zeta/(2*I), tau/2, tau/(2*I)]
    axes, K = prior.compound(transpose(J), degree)
    density = prior.determinant(J)
    if density.coefficients != (alpha1*alpha2).coefficients:
        raise ArithmeticError("actual Abel positive Jacobian germ failed")
    # Independent check against the inherited actual metric density jets.
    old_axes, old_jets = prior.normal_density_jets(a, degree)
    if axes != old_axes:
        raise ArithmeticError("actual form wedge axes changed")
    M = [[Series([old_jets[k][i][j]/factorial(k) for k in range(4)])
          for j in range(len(axes))] for i in range(len(axes))]
    identity = multiply(M, multiply(K, transpose(K)))
    if any(identity[i][j].coefficients != (density if i == j else Series()).coefficients
           for i in range(len(axes)) for j in range(len(axes))):
        raise ArithmeticError("M_q*pullback_q*pullback_q^T=Jacobian*Id failed")
    return {"axes": axes, "J": J, "K": K, "coordinates": coordinates,
            "density": density, "x2": x2, "curvature": curvature,
            "zeta": zeta, "tau": tau}


def monomial_compose(coordinates, powers):
    if (type(powers) is not tuple or len(powers) != 4 or
            any(type(x) is not int or x < 0 for x in powers) or sum(powers) > 3):
        raise ValueError("literal four-real-coordinate test monomial of total degree<=3 required")
    value = Series([1])
    for coordinate, power in zip(coordinates, powers):
        for _ in range(power):
            value = value*coordinate
        value = value/factorial(power)
    return value


def actual_test_jet_transport(a, current):
    """Frozen tangential-section test functional, not a delta in tangent axes.

    F_y(w)=sum <f_z,I,(Lambda^q J^T w_y o Abel)_I>. Derivatives of
    the complete form adapter and nonlinear map are retained. Tangential
    test derivatives below are integrated against the real tangential germ
    in the full current; this finite companion does not replace that germ.
    Coefficients omit the inherited common pi*R0 normalization, as335 did.
    """
    if type(current) is not str or current not in DEGREES:
        raise ValueError("named actual current required")
    degree, j = DEGREES[current], prior.prior.ORDERS[current]
    germ = abel_germ(a, degree)
    axes, K = germ["axes"], germ["K"]
    components = prior.real_current_components(a, current)
    rows, top = [], []
    for mu in product(range(j+1), repeat=4):
        if sum(mu) > j:
            continue
        composed = monomial_compose(germ["coordinates"], mu)
        for target, wedge in enumerate(axes):
            action = sum(((-1)**order*factorial(order)*coefficient*
                          (K[axes.index(source)][target]*composed).coefficients[order]
                          for (source, order), coefficient in components.items()), Gaussian())
            if action != Gaussian():
                row = {"abel_real_test_wedge": list(wedge), "test_derivative_multiindex": list(mu),
                       "functional_coefficient": prior.gj(action)}
                rows.append(row)
                if sum(mu) == j and mu[2] == mu[3] == 0:
                    top.append(row)
            if sum(mu) == j:
                expected = Gaussian()
                if mu[2] == mu[3] == 0:
                    expected = components.get((wedge, j), Gaussian())*(-1)**j*factorial(j)
                    expected *= Gaussian(Q(1, 2))**mu[0]*(-I/2)**mu[1]
                    expected /= factorial(mu[0])*factorial(mu[1])
                if action != expected:
                    raise ArithmeticError("actual highest normal Abel test jet changed")
    if not top:
        raise ArithmeticError("actual leading current was lost by Abel transport")
    return {"scope": "pure-normal-test-jets-at-nu0;actual-tangential-germ-and-rho-not-replaced-by-point-delta",
            "coefficient_normalization": "same-as335;R-and-H-over-pi-R0;ordinary-over-rho",
            "zeta_sigma_series": series_json(germ["zeta"]),
            "tau_sigma_series": series_json(germ["tau"]),
            "real_Jacobian_sigma_series": [[series_json(x) for x in row] for row in germ["J"]],
            "positive_density_sigma_series": series_json(germ["density"]),
            "form_pullback_sigma_series": [[series_json(x) for x in row] for row in K],
            "test_functional_rows": rows, "highest_normal_test_rows": top,
            "highest_normal_order_preserved": True,
            "nonlinear_map_and_form_adapter_lower_terms_retained": True,
            "metric_density_form_identity_checked_through_sigma_order": 3,
            "new_PV_computed_in_Abel_coordinate": False,
            "unchanged_numeric_PV_or_flat_Gamma_constants_claimed": False}


def spectral_mode(indices):
    if (type(indices) is not list or len(indices) != 4 or
            any(type(n) is not int or not 1 <= n <= 8 for n in indices)):
        raise ValueError("literal four Dirichlet indices in1..8 required")
    return {"indices": indices[:], "basis": "L^(-2)*product_k sin(pi*n_k*(Y_k+L)/(2L));times-increasing-unit-q-wedge",
            "eigenvalue": "1+pi^2*sum(n_k^2)/(4*L(a)^2)",
            "exact_coefficient_of_pi_squared_over_L_squared": str(sum(Q(n*n, 4) for n in indices)),
            "upper_first_face_normal_derivative_pi_over_L_coefficient": str(Q(indices[0], 2)*(-1)**indices[0]),
            "sine_eigenform_in_all_spectral_powers_but_not_H0_2": True,
            "L_is_actual_positive_existence_selected_half_length_not_entered_numeric_radius": True,
            "positive_mass": "1", "eigenmode_is_not_actual_current_coefficient_or_solution_evaluation": True}


def fixture(mode="spectral-inverse"):
    if type(mode) is not str or mode not in ("admission", "spectral-inverse", "old-poisson-hostile"):
        raise ValueError("literal admission, spectral-inverse or old-poisson-hostile mode required")
    packet = {"schema": SCHEMA, "input_sort": "AbelSpectralRealizationInput", "mode": mode,
              "baseline": BASELINE, "automatic_promotions": 0,
              "parameter": ["-1", "1/16"], "normal_coordinate": ["0", "0"],
              "current": "H_dR_Q", "s": "9/2", "mode_indices": [1, 2, 1, 2],
              "carrier": "same-S_a-free-actual-Psi-pole-neighborhood;not-irrational-Kummer-A1",
              "metric": "same335-normalized-product-Abel-metric;g=|d_zeta|^2+|d_tau|^2",
              "coordinate": "zeta=int(alpha2*d_sigma);tau=int((w10/w1)*dx1);both-center0;derivative-center-Id",
              "sheet": "actual-inherited-w1,w2;alpha1(0)=alpha2(0)=1;no-independent-elliptic-sheet",
              "rectangle_guard": "existence-selected-a-dependent-L>0;closed-Abel-cube-inside-actual-chart;no-effective-radius",
              "cutoff": "nonzero-smooth-tangential-rho;normal-chi=1-on-neighborhood-of-D-support;total-support-interior-Abel-cube",
              "current_convention": "same-circular-PV-current-pushed-by-test-action;never-new-Abel-PV-extension",
              "forcing_pairing": "F_y(w)=F_z(Abel^*w);F_z(v)=actual-current(star_flat_z(conjugate-v));full-form-test-adapter",
              "operator": "A_q=1+Friedrichs-connection-Laplacian;actual-Levi-Civita;all-component-Dirichlet-in-Abel-frame",
              "form_domain": "H0^1(actual-Abel-cube;q-forms);closure-Cc-smooth;not-relative-or-absolute-Hodge-boundary",
              "spectral_scale": "H_A^s:sum(lambda_n^s*|u_nI|^2)<infinity;negative-completion-in-metric-L2-pivot",
              "output": "NativeAbelSpectralRealization;local-covariant-spectral-inverse;not-global-regulator"}
    if mode == "old-poisson-hostile":
        packet["s"] = "1"
    return packet


def execute(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelSpectralRealizationInput required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variables = {"parameter", "current", "s", "mode_indices"}
    if packet["mode"] == "old-poisson-hostile":
        variables.remove("s")
    if set(packet) != set(expected) or any(type(packet[key]) is not type(value) or packet[key] != value
                                         for key, value in expected.items() if key not in variables):
        raise ValueError("changed carrier/Abel-chart/metric/PV/cutoff/operator/domain/pairing/authority guard")
    current = packet["current"]
    if type(current) is not str or current not in DEGREES:
        raise ValueError("named actual ordinary-divisor, R_Q or H_dR_Q current required")
    if type(packet["s"]) is not str or packet["s"] not in REGULARITIES:
        raise ValueError("bounded canonical half-integer spectral regularity1..6 required")
    s = Q(packet["s"])
    mode = spectral_mode(packet["mode_indices"])
    inherited = prior.prior.fixture()
    inherited["parameter"], inherited["s"], inherited["current"] = packet["parameter"], packet["s"], current
    actual = prior.prior.receive_packet(inherited)["analysis"]["result"]
    a = prior.gaussian(packet["parameter"])
    result = {"output_sort": "NativeAbelSpectralRealization", "actual_current": current,
              "form_degree": DEGREES[current], "same_actual_S_a_carrier": True,
              "genuinely_covariant_operator": True, "selfadjoint_positive_realization": True,
              "specified_form_domain": packet["form_domain"],
              "operator_domain": "D(A_q)=sum(lambda_n^2*|u_nI|^2)<infinity;not-assigned-H0^2",
              "spectral_scale": packet["spectral_scale"],
              "admission": actual["admission"], "root_germ": actual["root_germ"],
              "actual_inherited_complex_wedge_components": actual["actual_wedge_components"],
              "actual_Abel_test_jet_transport": actual_test_jet_transport(a, current),
              "spectral_mode_companion": mode,
              "all_modes_local_membership_authority": "written-odd-extension-periodic-Bessel-and-actual-transformed-jet-proof;not-finite-modes",
              "global_spectral_scale_equals_coordinate_H0_s": False,
              "spectral_A_power_is_theory335_marked_energy_operator": False,
              "metric_L2_forcing_is_silently_original_coefficient_force": False,
              "forcing_transport": "Riesz-metric-L2-distribution-F_z;T(A^-s F_y);in-z-RHS-M_q^-1*f-not-f",
              "cutoff_derivative_transition": "d(rho*R_Q)=rho*H+d(rho) wedge R_Q;rho*H-not-silently-closed",
              "old_Hminus1_and_A1_receivers_changed": False,
              "actual_solution_function_or_current_norm_evaluated": False,
              "spectral_heat_Mellin_identity": "||F_y||_H_A^minus_s^2=Gamma(s)^-1*integral_0^infinity t^(s-1)*||exp(-t*A_q/2)F_y||_L2^2 dt;extended-values;Tonelli",
              "spectral_heat_Mellin_integral_finite": actual["admission"]["Hminus_s_admitted"],
              "Gamma_continuation_or_finite_heat_modes_certify_admission": False,
              "heat_leading_constant_or_Mellin_residue_proved": False,
              "global_cycle_or_regulator_or_heat_debt_discharged": False,
              "standing_hard_gate_discharged": False}
    if packet["mode"] == "spectral-inverse":
        if not actual["admission"]["Hminus_s_admitted"]:
            raise ValueError("actual forcing fails strict spectral H_A^minus_s admission;no inverse emitted")
        result["native_solution"] = {"constructor": "u_nI=lambda_n^(-s)*F_y(e_nI);pull-back-Abel-to-same-chart",
              "equation": "A_q^s*u=Riesz_metric(F_z) in H_A^minus_s;not-A_q^s*u=f_z-without-adapter",
              "form_domain_of_A_power": f"H_A^{s};not-H0^{s}",
              "L2_operator_domain_of_A_power": f"H_A^{2*s}",
              "isometry": "||u||_H_A^s=||F_y||_H_A^minus_s;inverse-norm1-in-declared-scale",
              "unique_in_declared_space": True, "constructed_from_actual_current": True,
              "operator_order": str(2*s), "differential_operator_when_s_integer": s.denominator == 1,
              "fractional_power_when_s_noninteger": s.denominator != 1,
              "effective_sine_coefficients_or_solution_evaluated": False,
              "local_only_outer_boundary_forcing_on_extension_retained": True}
    if packet["mode"] == "old-poisson-hostile":
        result["old_Hminus1_gate_rejects_actual_current"] = True
        result["cross_carrier_A1_cast_and_marked_energy_to_Delta_cast_rejected"] = True
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


analyze = receive_packet = execute


def _certificate():
    pilots = {}
    for current, values in (("ordinary-divisor", ("1", "3/2")),
                            ("R_Q", ("3", "7/2", "4")),
                            ("H_dR_Q", ("4", "9/2", "5"))):
        for s in values:
            packet = fixture("admission")
            packet["current"], packet["s"] = current, s
            pilots[f"{current}_s{s}"] = execute(packet)
    r = fixture()
    r["current"], r["s"] = "R_Q", "7/2"
    return {"schema": "Theory336AbelSpectralRealizationEvidence-v1", "baseline": BASELINE,
            "actual_R_fractional_inverse": execute(r), "actual_H_fractional_inverse": execute(fixture()),
            "endpoint_and_strict_admission_pilots": pilots,
            "old_Hminus1_rejection": execute(fixture("old-poisson-hostile")),
            "authority": "receiver-local-written-selfadjoint-and-all-mode-proof-plus-exact-central-test-jets;not-Lean-or-solved-PDE",
            "automatic_promotions": 0}


certificate = _certificate


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(_certificate(), indent=2, sort_keys=True))
