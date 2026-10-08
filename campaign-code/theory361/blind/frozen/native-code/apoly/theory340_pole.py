"""Full marked-force Ward response and polarized Gaussian/Mellin companions.

The all-parameter Hilbert-domain and distribution theorem is written in
theory340-pole.md. Finite signed blocks and symbolic full-jet recipes are
checks, not actual global force coefficients or numerical cutoff integrals.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import json

import theory339_pole as prior

de_rham, heat, metric = prior.prior, prior.heat, prior.metric
Gaussian, I = prior.Gaussian, prior.I
BASELINE = "e1264655d5101306ff0989996aa358b5b85b6a3a"
SCHEMA = "Theory340AbelFullForceWardInput-v1"
MODES = ("full-force-Ward", "coefficient-polarization", "omitted-term-hostile")
digest = prior.canonical_digest


def mixed_coefficient_terms(left_order, right_order, index):
    """Mixed coefficient B_k, common factor1/(4pi), no actual jets omitted."""
    for value, name in ((left_order, "left order"), (right_order, "right order"), (index, "index")):
        prior._natural(value, name)
    reference = (left_order+right_order)//2
    rows = []
    for alpha in prior.normal_indices(left_order):
        for beta in prior.normal_indices(right_order):
            g = prior.jet_pair_moment(alpha, beta)
            if g == Gaussian():
                continue
            n = index-reference+(sum(alpha)+sum(beta))//2
            if n >= 0:
                if g.imag:
                    raise ArithmeticError("parity-admissible mixed Gaussian weight is not real")
                rows.append({"left_normal_multiindex": list(alpha), "right_normal_multiindex": list(beta),
                             "generator_power": n, "weight_over_common_1_over_4pi": str(g.real/factorial(n)),
                             "tangent_pairing": "int u_alpha dot conjugate[(Delta_tan-1)^n v_beta] du"})
    return rows


def mixed_coefficient_family(left_order, right_order, through):
    prior._natural(through, "expansion order")
    reference = (left_order+right_order)//2
    return [{"index": k, "heat_power": k-reference-1,
             "terms": mixed_coefficient_terms(left_order, right_order, k)} for k in range(through+1)]


def correction_coefficient_family(through):
    cross = mixed_coefficient_family(3, 2, through)
    square = mixed_coefficient_family(2, 2, through)
    return [{"index": k, "heat_power": k-3, "cross_multiplier": "2*Re",
             "cross_dR_Q": cross[k]["terms"], "square_Q_Q": square[k]["terms"],
             "coefficient_sign": "not-positive-in-general;possible-cancellation"} for k in range(through+1)]


def coefficient_identity(index):
    prior._natural(index, "Ward coefficient index")
    return {"heat_power": index-4, "H_index": index, "deltaR_index": index,
            "R_mass_index": index-1, "R_derivative_index": index,
            "R_derivative_multiplier": index-3, "correction_index": index-1,
            "negative_indices": "zero",
            "equation": f"C_H[{index}]+C_deltaR[{index}]+C_R[{index-1}]+({index-3})*C_R[{index}]=D_W[{index-1}]"}


def norm(vector):
    return sum((metric.norm(value) for value in vector.values()), Q(0))


def pairing(left, right):
    return sum((value*heat.conjugate(right.get(axes, Gaussian())) for axes, value in left.items()), Gaussian())


def ward_block(boundary, frequency, r, correction):
    """Exact polynomial control in the UNASSIGNED symbolic kappa.

    Inputs are finite admissible block probes, not the actual force's unknown
    global mode coefficients. The returned polynomials have degrees0,1,2.
    """
    for vector, degree in ((r, 1), (correction, 2)):
        if type(vector) is not dict or any(len(axes) != degree or type(value) is not Gaussian or
                not de_rham.eligible(boundary, frequency, axes) for axes, value in vector.items()):
            raise ValueError("actual eligible degree-one/two finite-block probes required")
    dr = de_rham.scaled_differential(boundary, frequency, r)
    delta = de_rham.scaled_differential(boundary, frequency, r, adjoint=True)
    n2 = sum(n*n for n in frequency)
    nr, nd, nc, nq = norm(r), norm(dr), norm(delta), norm(correction)
    cross = 2*pairing(dr, correction).real
    if nd+nc != n2*nr:
        raise ArithmeticError("same-boundary signed block Hodge energy decomposition failed")
    # EH=[nq,cross,nd], E_deltaR=[0,0,nc], ER=[nr,0,0],
    # ER'=[-nr,0,-n2*nr] after factoring the common heat multiplier.
    ward = [nq, cross, nd+nc-n2*nr]
    if ward != [nq, cross, Q(0)]:
        raise ArithmeticError("full finite-block Ward polynomial failed")
    return {"boundary": boundary, "frequency": list(frequency), "unassigned_variable": "kappa",
            "R_norm": str(nr), "dR_norm_over_kappa_squared": str(nd),
            "deltaR_norm_over_kappa_squared": str(nc), "Q_norm": str(nq),
            "EH_polynomial": [str(v) for v in (nq, cross, nd)],
            "Ward_polynomial": [str(v) for v in ward],
            "omit_deltaR_error_polynomial": ["0", "0", str(-nc)],
            "omit_mass1_error_polynomial": [str(-nr), "0", "0"],
            "finite_block_is_actual_full_force_or_domain_proof": False}


def symbol_differential(symbol, *, adjoint=False):
    """Normal real Fourier d=i xi wedge, delta=-i xi contraction."""
    out = {}
    for (axes, powers), coefficient in symbol.items():
        for axis in (0, 1):
            if (axis in axes) != adjoint:
                continue
            target = tuple(i for i in axes if i != axis) if adjoint else tuple(sorted(axes+(axis,)))
            exponent = tuple(v+int(i == axis) for i, v in enumerate(powers))
            value = (-I if adjoint else I)*(-1)**sum(i < axis for i in axes)*coefficient
            key = (target, exponent)
            out[key] = out.get(key, Gaussian())+value
    return {key: value for key, value in out.items() if value != Gaussian()}


def gaussian_symbol_pair(left, right):
    """Exact vector Fourier-polynomial pairing divided by pi."""
    return sum((a*heat.conjugate(b)*prior.normal_moment_over_sqrt_pi(pa[0]+pb[0])*
                prior.normal_moment_over_sqrt_pi(pa[1]+pb[1])
                for (wa, pa), a in left.items() for (wb, pb), b in right.items() if wa == wb), Gaussian())


def leading_Ward_companion(a):
    """Actual isotropic normal marked vector, not forced equal shares."""
    polynomial = heat.holomorphic_symbol(2)
    r = {(axes, powers): coefficient*scalar for axes, scalar in (((0,), Gaussian(1)), ((1,), -I))
         for powers, coefficient in polynomial.items()}
    dr, delta = symbol_differential(r), symbol_differential(r, adjoint=True)
    expected_h = {((0, 1), powers): -2*I*value for powers, value in heat.holomorphic_symbol(3).items()}
    expected_delta = {((), powers): -2*value for powers, value in heat.holomorphic_symbol(3).items()}
    if dr != expected_h or delta != expected_delta:
        raise ArithmeticError("actual normal marked R vector does not give the H/delta top symbols")
    square = gaussian_symbol_pair(r, r)
    d_square, delta_square = gaussian_symbol_pair(dr, dr), gaussian_symbol_pair(delta, delta)
    if square != Gaussian(Q(1, 4)) or d_square != Q(3, 2)*square or delta_square != Q(3, 2)*square:
        raise ArithmeticError("actual Gaussian normal-energy shares are not3/2 each")
    R, H = heat.leading_companion(a, "R_Q"), heat.leading_companion(a, "H_dR_Q")
    cR, cH = Q(R["leading_C"]["rational_factor"]), Q(H["leading_C"]["rational_factor"])
    if cH != Q(3, 2)*cR:
        raise ArithmeticError("actual full-divisor normalization conflicts with computed marked-symbol share")
    return {"R_normal_symbol_square_over_pi": "1/4", "dR_normal_symbol_square_over_pi": "3/8",
            "deltaR_normal_symbol_square_over_pi": "3/8", "each_leading_share_over_C_R0": "3/2",
            "actual_C_R0": R["leading_C"], "actual_C_H0_equals_C_dR0_equals_C_deltaR0": H["leading_C"],
            "s4_residue_H": str(cH/6), "s4_residue_deltaR": str(cH/6),
            "s4_residue_shifted_R": str(cR/2), "s4_residue_combination": "0",
            "common_residue_factor": "pi*T", "symbolic_cutoff_integral_evaluated": False,
            "normal_vector_is_actual_marked_R": "dY0-i*dY1;holomorphic-normal-square;full-rho/density-cancellation-inherited"}


def actual_correction_top_pilot(a):
    """Reconstruct the inspected actual central metric correction's order2."""
    data = de_rham.metric_defect_companion(a)
    pure_rows = data["pure_sigma_squared_shear_defect"]+data["pure_sigma_squared_tangential_density_defect"]
    pure = {}
    for row in pure_rows:
        axes = tuple(row["wedge"])
        pure[axes] = pure.get(axes, Gaussian())+Gaussian(*(Q(v) for v in row["coefficient_over_pi"]))
    symbol = {(axes, powers): coefficient*value for axes, coefficient in pure.items()
              for powers, value in heat.holomorphic_symbol(2).items()}
    for row in data["mixed_sigma_barsigma_defect"]:
        coefficient = Gaussian(*(Q(v) for v in row["coefficient_over_pi"]))
        for powers in ((2, 0), (0, 2)):
            key = (tuple(row["wedge"]), powers)
            symbol[key] = symbol.get(key, Gaussian())-coefficient/4
    square = gaussian_symbol_pair(symbol, symbol)
    r = {(axes, powers): coefficient*scalar for axes, scalar in (((0,), Gaussian(1)), ((1,), -I))
         for powers, coefficient in heat.holomorphic_symbol(2).items()}
    odd_cross = gaussian_symbol_pair(symbol_differential(r), symbol)
    if square.imag or square.real <= 0 or odd_cross != Gaussian():
        raise ArithmeticError("actual central order2 correction or odd-order5 cancellation failed")
    return {"reconstruction": "theory338_pole.metric_defect_companion(a);pure-and-mixed-order2-real-wedges",
            "metric_defect_sha256": digest(data), "full_defect": data["full_defect"],
            "exact_normal_order": 2, "central_Q_symbol_square_over_pi_cubed": str(square.real),
            "central_top_dR_Q_cross": ["0", "0"], "order5_cross_zero_by_coordinate_parity": True,
            "central_slice_is_full_force_or_global_cutoff_coefficient": False}


def fixture(mode="full-force-Ward"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal full-force-Ward, coefficient-polarization or omitted-term-hostile mode required")
    packet = prior.fixture()
    packet.update(schema=SCHEMA, input_sort="AbelFullForceWardInput", baseline=BASELINE, mode=mode,
                  current="actual-full-marked-R_Q-and-H_dR_Q-with-Q=F_H-dF_R", expansion_order=6,
                  full_jet="entire-R-H-dR-deltaR-Q-finite-normal-jets;actual-variable-metric-density-PV-lower-contacts-cutoff-and-tangent-derivatives",
                  Ward_convention="EH+EdeltaR+ER+ERprime=2Re<Eheat(dR),Eheat(Q)>+EQ;mass1;fixed-same-B-every-degree",
                  Mellin_convention="Gamma-normalized-forcing-energy-Ward;ZH(s)+ZdeltaR(s)+ZR(s)-ZR(s-1)=ZW(s);not-trace",
                  output="NativeAbelFullForceWard;full-jet-polarization-same-boundary-Ward-and-guarded-pole-cancellation")
    return packet


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelFullForceWardInput required")
    expected = fixture(packet.get("mode"))
    variable = {"parameter", "boundary", "expansion_order"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed actual full-force, domain, mass, PV, metric, boundary, pairing, Ward or authority guard")
    packet = deepcopy(packet)
    if type(packet["boundary"]) is not str or packet["boundary"] not in ("relative", "absolute"):
        raise ValueError("one fixed relative or absolute family in every degree required")
    through = prior._natural(packet["expansion_order"], "expansion order")
    a = metric.gaussian(packet["parameter"])
    if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
        raise ValueError("same inherited upper-half punctured parameter sector required")
    family = correction_coefficient_family(through)
    r = {(0,): Gaussian(1), (1,): -I}
    q = {(0, 2): Gaussian(1), (1, 3): I}
    block = ward_block(packet["boundary"], (1, 2, 1, 1), r, q)
    result = {"output_sort": "NativeAbelFullForceWard", "profile": packet["mode"], "boundary": packet["boundary"],
              "energy_Ward": "-ERprime=EdR+EdeltaR+ER;EH+EdeltaR+ER+ERprime=2Re E(dR,Q)+EQ",
              "Mellin_Ward": "ZH(s)+ZdeltaR(s)+ZR(s)-ZR(s-1)=ZW(s)",
              "initial_joint_half_plane": "Re(s)>4;integration-by-parts-boundary-terms-zero",
              "signed_correction_Mellin_integral_half_plane": "Re(s)>3;not-an-absolute-positive-spectral-norm",
              "correction_heat_bound": "W(t)=O(t^-3);order5-odd-cross-vanishes;full-order4-and-lower-jets-retained",
              "coefficient_reconstruction": {"call": f"theory340_pole.correction_coefficient_family({through})",
                    "canonical_json_sha256": digest(family), "requested_coefficients": through+1},
              "coefficient_Ward": [coefficient_identity(k) for k in range(min(through+1, 5))],
              "actual_leading_shares": leading_Ward_companion(a),
              "actual_full_metric_correction": actual_correction_top_pilot(a),
              "inherited_full_force_receipts": {current: heat.full_transport_receipt(a, current) for current in ("R_Q", "H_dR_Q")},
              "signed_block_polynomial_control": block,
              "continued_domain": "entire-complex-plane;possible-simple-poles-for-W-only1,2,3",
              "correction_possible_poles": [{"s": p, "residue": f"D_W[{3-p}]/{factorial(p-1)}", "exists_iff_coefficient_nonzero": True} for p in (1, 2, 3)],
              "correction_s4_pole": False, "correction_is_positive_energy_or_norm": False,
              "nonpositive_values": "ZW(-m)=(-1)^m*m!*D_W[3+m];m>=0;not-positive-norm-admission",
              "same_boundary_comparison": "each-W-coefficient-and-residue-boundary-independent-on-same-interior-force;whole-functions-not-equal",
              "mass_codifferential_full_metric_and_lower_jets_retained": True,
              "full_parameter_analytic_authority": "written polarized Fourier-Taylor-mixed-domain-Ward-and-Mellin-proof;not-finite-companion-or-Lean",
              "numerical_cutoff_integral_or_effective_cube_supplied": False,
              "trace_determinant_global_geometry_cycles_or_standing_hard_gate_changed": False,
              "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    return {"schema": "Theory340FullForceWardEvidence-v1", "baseline": BASELINE,
            "mode_summaries": {mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
            "automatic_promotions": 0,
            "authority": "written all-parameter actual-force proof; compact exact symbolic recipes and finite block checks separate"}


_certificate = certificate


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))
