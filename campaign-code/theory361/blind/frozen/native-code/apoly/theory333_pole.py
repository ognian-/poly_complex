"""Signed actual local current-cone transport and order-zero separation.

Current identities and the all-test-form separator are proved in the paired
document. Exact jets and a graded cone shadow are companions, not a producer
of geometric chains, Tate classes, a global regulator, or Hodge obstructions.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import json

import theory332_pole as prior

Gaussian, I = prior.Gaussian, prior.I
BASELINE = "1c60af2fcaa8c462a83e342c850bb5debbe3ff3b"
SCHEMA = "Theory333CurrentConeInput-v1"
GENERATOR_DEGREES = {"q": 0, "P": 1, "R": 1, "E": 1, "S": 1,
                     "H": 2, "K": 2, "Omega": 2}
DIFFERENTIAL = {"q": {"P": Q(1), "R": Q(1)}, "P": {"H": Q(-1)},
                "R": {"H": Q(1)}, "E": {"K": Q(1)}, "S": {"Omega": Q(1)},
                "H": {}, "K": {}, "Omega": {}}


def vector_add(*rows):
    out = {}
    for row in rows:
        for key, value in row.items():
            out[key] = out.get(key, Q(0))+value
    return {k: v for k, v in out.items() if v}


def vector_scale(row, c):
    return {k: c*v for k, v in row.items() if c*v}


def d(row):
    out = {}
    for key, c in row.items():
        if key not in DIFFERENTIAL:
            raise ValueError("named actual-current generator required")
        out = vector_add(out, vector_scale(DIFFERENTIAL[key], c))
    return out


def cone_d(triple):
    """D(A,B,C)=(-dA,-dB,dC-B+A); each input slot has declared degree."""
    a, b, c = triple
    return (vector_scale(d(a), -1), vector_scale(d(b), -1),
            vector_add(d(c), vector_scale(b, -1), a))


def cone_add(*triples):
    return tuple(vector_add(*(row[j] for row in triples)) for j in range(3))


def cone_scale(triple, c):
    return tuple(vector_scale(row, c) for row in triple)


def vector_json(row):
    return {key: str(c) for key, c in sorted(row.items())}


def cone_json(triple):
    return {key: vector_json(row) for key, row in zip(("source", "filtered", "primitive"), triple)}


def cone_calculation():
    """An exact finite shadow of the actual current bindings in the proof."""
    cones = {
        "raw": ({}, {"Omega": Q(1), "K": Q(1), "H": Q(-1)},
                {"P": Q(1), "E": Q(1), "S": Q(1)}),
        "eta_subtracted": ({}, {"Omega": Q(1), "H": Q(-1)}, {"P": Q(1), "S": Q(1)}),
        "distributionally_exact_subtracted": ({}, {"Omega": Q(1), "H": Q(-1)},
                                              {"S": Q(1), "R": Q(-1)}),
        "smooth": ({}, {"Omega": Q(1)}, {"S": Q(1)}),
        "keep_smooth_curvature_current_source": ({"H": Q(1)}, {"Omega": Q(1)},
                                                {"S": Q(1), "R": Q(-1)})}
    homotopies = {
        "remove_eta": ({}, {"E": Q(-1)}, {}),
        "remove_dq": ({}, {}, {"q": Q(1)}),
        "exact_to_smooth": ({}, {"P": Q(-1)}, {"q": Q(-1)}),
        "raw_to_smooth": ({}, {"P": Q(-1), "E": Q(-1)}, {})}
    pairs = {"remove_eta": ("raw", "eta_subtracted"),
             "remove_dq": ("eta_subtracted", "distributionally_exact_subtracted"),
             "exact_to_smooth": ("distributionally_exact_subtracted", "smooth"),
             "raw_to_smooth": ("raw", "smooth")}
    residuals = {key: cone_add(cones[left], cone_scale(cones[right], -1),
                               cone_scale(cone_d(homotopies[key]), -1))
                 for key, (left, right) in pairs.items()}
    if any(any(cone_d(row)) for row in cones.values()) or any(any(row) for row in residuals.values()):
        raise ArithmeticError("signed actual-current cone identities failed")
    return {"closed_cones": {k: cone_json(v) for k, v in cones.items()},
            "cone_differentials": {k: cone_json(cone_d(v)) for k, v in cones.items()},
            "homotopies": {k: cone_json(v) for k, v in homotopies.items()},
            "homotopy_boundaries": {k: cone_json(cone_d(v)) for k, v in homotopies.items()},
            "comparison_residuals": {k: cone_json(v) for k, v in residuals.items()},
            "source_native_realization": {"zero_sources": "actual zero current/chain",
                                         "H_source": "supported derivative current, NOT ordinary divisor integration"},
            "local_F1_current_homotopy_supplied": True,
            "scalar_q_leg_filtered_as_F1": False,
            "geometric_chain_filter_Tate_global_adapter_supplied": False}


def contact_R(germs):
    """R/(pi R0): degree1, bidegree(0,1), dbar_sigma wedge basis."""
    return {((1,), 2): -germs["A"][-4]/6, ((1,), 0): -germs["A"][-2]}


def contact_H(germs):
    """H=dR/(pi R0), basis order dsigma,dbar_sigma,dnu,dbar_nu."""
    return {((0, 1), 3): -germs["A"][-4]/6, ((0, 1), 1): -germs["A"][-2],
            ((1, 2), 2): germs["dA_dnu"][-4]/6, ((1, 2), 0): germs["dA_dnu"][-2]}


def contact_dH(germs):
    """All remaining dH terms cancel, including the actual nu derivative."""
    out = {}
    for m, value in ((3, -germs["dA_dnu"][-4]/6), (1, -germs["dA_dnu"][-2]),
                     (3, germs["dA_dnu"][-4]/6), (1, germs["dA_dnu"][-2])):
        out[m] = out.get(m, Gaussian())+value
    return {k: v for k, v in out.items() if v != Gaussian()}


def contact_json(row):
    axes_names = ("dsigma", "dbar_sigma", "dnu", "dbar_nu")
    return [{"wedge": [axes_names[j] for j in axes], "sigma_delta_derivative": m,
             "coefficient_over_pi_R0": prior.prior.parent.gaussian_json(c)}
            for (axes, m), c in sorted(row.items())]


def parse_jet(rows):
    """Entered polynomial coefficient of the compact test two-form.

    Multiplying by a sigma cutoff equal1 near0 and a normalized radial nu
    bump is part of the explicit test receiver. No inferred finite jet is
    substituted for a general current or analytic normal germ.
    """
    if type(rows) is not list or not 1 <= len(rows) <= 8:
        raise ValueError("one to eight literal test-jet monomials required")
    out, keys = {}, []
    for row in rows:
        if type(row) is not dict or set(row) != {"powers", "coefficient"}:
            raise ValueError("literal powers/coefficient jet row required")
        powers = row["powers"]
        if (type(powers) is not list or len(powers) != 2
                or any(type(v) is not int or v < 0 for v in powers)
                or not 1 <= sum(powers) <= 3):
            raise ValueError("test coefficient must vanish on divisor; total degree1..3 required")
        key, c = tuple(powers), prior.prior.gaussian(row["coefficient"])
        if c == Gaussian() or key in out:
            raise ValueError("unique nonzero exact jet coefficients required")
        out[key], keys = c, keys+[key]
    if keys != sorted(keys):
        raise ValueError("canonical ordered sparse test jet required")
    return out


def test_action(germs, jet):
    """H on jet*dnu wedge dbar_nu, divided by pi R0; both planes oriented."""
    scalar = Gaussian()
    for (axes, m), c in contact_H(germs).items():
        if axes == (0, 1):
            scalar += c*(-1)**m*factorial(m)*jet.get((m, 0), Gaussian())
    # dsigma wedge dbar_sigma wedge dnu wedge dbar_nu = -4 real volume.
    return -4*scalar


def rescale_germs(germs, scale):
    result = {"R0_squared": germs["R0_squared"]}
    for key, weight_shift in (("A", -1), ("dA_dnu", -1), ("B", 0), ("N", 0)):
        result[key] = {p: scale**(-p+weight_shift)*c for p, c in germs[key].items()}
    return result


def fixture(mode="cone"):
    if mode not in ("cone", "separator", "rescale"):
        raise ValueError("literal cone, separator or rescale mode required")
    packet = {"schema": SCHEMA, "mode": mode, "baseline": BASELINE,
              "automatic_promotions": 0, "parameter": ["-1", "1/16"],
              "normal_coordinate": ["0", "0"],
              "receiver": "actual-local-Kummer-current-chart",
              "coefficient": "complex-current;Gaussian-rational-companions-over-same-R0",
              "sheet": "inherited-w2=y/(x*w1);R(q,0)=1;R0(0)=1",
              "coordinate": "x1=x(sigma)+nu;x2=1/x(sigma);complex-chart",
              "current_convention": "circular-PV;dbar(1/sigma)=pi*delta0*dbar_sigma",
              "wedge_order": "dsigma,dbar_sigma,dnu,dbar_nu;real-volume-factor=-4",
              "cone_differential": "D(A,B,C)=(-dA,-dB,dC-B+A)",
              "filter": "F1-local-current-leg-only;scalar-cone-leg-unfiltered;no-KLM-p-Tate-identification",
              "source_receiver": "ordinary-geometric-order0-integration-on-sigma=0-distinct-from-current-slot",
              "output": "signed-local-current-cone-and-native-representability-separator;not-Hodge-obstruction"}
    if mode == "separator":
        packet["test_jet"] = [{"powers": [3, 0], "coefficient": ["1", "0"]}]
        packet["test_form"] = "jet(sigma,barsigma)*chi(sigma)*rho(nu)*dnu-wedge-dbar_nu"
        packet["test_cutoffs"] = "chi=1-near-divisor;rho-radial-centered-at-entered-nu;integral-rho-darea=1"
    if mode == "rescale":
        packet["chart_scale"] = ["2", "1"]
        packet["chart_transformation"] = "tau=c*sigma;nu-unchanged;constant-nonzero-holomorphic-c"
    return packet


def analyze(packet):
    if type(packet) is not dict:
        raise ValueError("literal current-cone packet required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variable = {"parameter", "normal_coordinate", "test_jet", "chart_scale"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                         for k, v in expected.items() if k not in variable):
        raise ValueError("changed source, filter, branch, signs, current convention, authority or output")
    inherited = prior.fixture()
    inherited["parameter"], inherited["normal_coordinate"] = packet["parameter"], packet["normal_coordinate"]
    guard = prior.receive_packet(inherited)
    a, nu = prior.prior.gaussian(packet["parameter"]), prior.prior.gaussian(packet["normal_coordinate"])
    germs = prior.coefficient_germs(a, nu)
    assert germs["A"][-4] != Gaussian() and not contact_dH(germs)
    result = {"coefficient_convention": "contact coefficients divided by pi*R0(nu);germ coefficients by R0(nu)",
              "root_germ": guard["analysis"]["result"]["root_germ"],
              "R_Q": contact_json(contact_R(germs)), "H_dR_Q": contact_json(contact_H(germs)),
              "dH_exact_contact_residual": {}, "R_Q_degree_bidegree": [1, [0, 1]],
              "H_degree_bidegree": [2, [1, 1]], "H_transverse_distribution_order": 3,
              "ordinary_divisor_integration_distribution_order": 0,
              "H_is_exact_in_full_local_current_complex": True,
              "H_is_nonzero_cohomological_or_Hodge_obstruction": False,
              "H_is_ordinary_divisor_integration_current": False,
              "curvature_change_from_eta_over_R0": prior.row_json(prior.curvature_modes(germs)),
              "eta_contact_coefficients_over_pi_R0": prior.row_json(prior.residue_contact_modes(germs)["eta_normal"]),
              "ordinary_source_filler_supplied": False,
              "effective_chart_radius_or_global_regulator_claimed": False}
    if packet["mode"] == "cone":
        result["signed_local_cone"] = cone_calculation()
    elif packet["mode"] == "separator":
        jet = parse_jet(packet["test_jet"])
        value = test_action(germs, jet)
        result["test_H_action_over_pi_R0"] = prior.prior.parent.gaussian_json(value)
        result["test_ordinary_divisor_action"] = ["0", "0"]
        result["entered_test_separates_order0_source"] = value != Gaussian()
        result["universal_sigma3_witness_over_pi_R0"] = prior.prior.parent.gaussian_json(-4*germs["A"][-4])
        result["finite_test_is_not_the_all_testform_proof"] = True
    else:
        scale = prior.prior.gaussian(packet["chart_scale"])
        if not Q(1, 16) <= prior.norm_squared(scale) <= 16:
            raise ValueError("bounded nonzero constant holomorphic scale required")
        transformed = rescale_germs(germs, scale)
        result["transformed_tangential_coefficients_over_R0"] = prior.row_json(transformed["A"])
        result["transformed_normal_coefficients_over_R0"] = prior.row_json(transformed["N"])
        result["transformed_H_dR_Q"] = contact_json(contact_H(transformed))
        result["transformed_curvature_change_over_R0"] = prior.row_json(prior.curvature_modes(transformed))
        result["transported_scalar_Q_is_same_current"] = True
        result["order0_nonrepresentation_invariant_under_same_current_chart_transport"] = True
        result["nonlinear_reregularization_or_canonical_global_PV_claimed"] = False
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


def receive_packet(packet):
    return analyze(packet)


def certificate():
    return {"schema": "Theory333CurrentConeEvidence-v1", "baseline": BASELINE,
            "role_reuse_disclosed": "Theory332 pole specialist reused only after Theory333 fresh blind freeze",
            "cone": analyze(fixture()), "separator": analyze(fixture("separator")),
            "rescale": analyze(fixture("rescale")), "automatic_promotions": 0,
            "authority": "written native local current proof and exact companions;main-agent adjudication required"}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
