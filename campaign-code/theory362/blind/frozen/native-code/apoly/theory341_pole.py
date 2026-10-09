"""Actual full-force Gram/Schur and exterior-square forcing companions.

All-parameter distribution injectivity, analytic remainders and Mellin claims
are written in theory341-pole.md. Exact finite Gram/Binet-Cauchy controls and
symbolic full-jet recipes neither evaluate cutoff integrals nor prove domains.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import json

import theory340_pole as prior

Gaussian, I = prior.Gaussian, prior.I
metric, heat = prior.metric, prior.heat
BASELINE = "949c1e310c211fb4120f48e9f986957bacd9cf43"
SCHEMA = "Theory341AbelFullForceGramInput-v1"
MODES = ("heat-Gram", "full-jet-Schur", "tensor-Mellin")
digest = prior.digest


def finite_Gram(b, q, weights):
    """Exact weighted Hilbert Gram; probes are not actual force coefficients."""
    if type(b) is not list or type(q) is not list or type(weights) is not list or not len(b) == len(q) == len(weights):
        raise ValueError("equal literal finite vector/weight lengths required")
    if any(type(v) is not Gaussian for v in b+q) or any(type(w) is not Q or w <= 0 for w in weights):
        raise ValueError("exact Gaussian vector entries and positive Fraction weights required")
    eb = sum((w*metric.norm(v) for w, v in zip(weights, b)), Q(0))
    eq = sum((w*metric.norm(v) for w, v in zip(weights, q)), Q(0))
    cross = sum((w*v*heat.conjugate(z) for w, v, z in zip(weights, b, q)), Gaussian())
    eh = eb+eq+2*cross.real
    bh = Gaussian(eb)+cross
    determinant = eb*eq-metric.norm(cross)
    tensor_terms = [weights[i]*weights[j]*metric.norm(b[i]*q[j]-q[i]*b[j])
                    for i in range(len(b)) for j in range(i+1, len(b))]
    if determinant != eb*eh-metric.norm(bh) or determinant != sum(tensor_terms, Q(0)) or determinant < 0:
        raise ArithmeticError("Gram change-of-basis or Binet-Cauchy identity failed")
    return {"EB": eb, "EQ": eq, "C_BQ": cross, "EH": eh, "G_BH": bh,
            "determinant": determinant, "Binet_Cauchy_terms": tensor_terms,
            "Schur": determinant/eb if eb else None,
            "positive_definite": determinant > 0,
            "finite_probe_is_actual_full_force": False}


def determinant_coefficient_terms(index):
    prior.prior._natural(index, "determinant coefficient index")
    return {"index": index, "heat_power": index-7,
            "EB_EQ_terms": [{"B_index": j, "Q_index": index-j, "multiplier": 1} for j in range(index+1)],
            "cross_squared_terms": [{"C_index": j, "conjugate_C_index": index-1-j, "multiplier": -1}
                                    for j in range(index)]}


def full_response_recipe(through):
    prior.prior._natural(through, "expansion order")
    return {"through": through,
            "B": prior.mixed_coefficient_family(3, 3, through),
            "Q": prior.mixed_coefficient_family(2, 2, through),
            "C_BQ": prior.mixed_coefficient_family(3, 2, through),
            "determinant": [determinant_coefficient_terms(k) for k in range(through+1)],
            "reciprocal_B": [{"index": k, "definition": "r0=1/b0" if k == 0 else
                                f"r[{k}]=-sum_(j=1..{k}) b[j]*r[{k}-j]/b0"} for k in range(through+1)],
            "Schur": [{"index": k, "heat_power": k-3,
                       "definition": f"s[{k}]=q[{k}]-sum_(a+b+c={k-1}) C[a]*conjugate(C[b])*r[c]"}
                      for k in range(through+1)],
            "reciprocal_guard": "actual b0=C_B0>0;all-negative-indices-zero",
            "full_actual_jet_bindings": "B=dF_R;Q=F_H-dF_R;all-metric-density-PV-cutoff-lower-jets-retained"}


def response_series(b, q, c, through):
    """Exact formal convolution/inversion control, not actual tangent integrals."""
    prior.prior._natural(through, "expansion order")
    if len(b) < through+1 or len(q) < through+1 or len(c) < through+1 or b[0] <= 0:
        raise ValueError("entered formal series need enough coefficients and positive b0")
    if any(type(v) is not Q for v in b+q) or any(type(v) is not Gaussian for v in c):
        raise ValueError("exact Fraction square coefficients and Gaussian cross coefficients required")
    reciprocal, determinants, schur = [], [], []
    for k in range(through+1):
        reciprocal.append(1/b[0] if k == 0 else -sum((b[j]*reciprocal[k-j] for j in range(1, k+1)), Q(0))/b[0])
        square = sum((c[j]*heat.conjugate(c[k-1-j]) for j in range(k)), Gaussian())
        if square.imag:
            raise ArithmeticError("mixed series square failed Hermitian reality")
        determinants.append(sum((b[j]*q[k-j] for j in range(k+1)), Q(0))-square.real)
        correction = sum((c[a]*heat.conjugate(c[bb])*reciprocal[k-1-a-bb]
                          for a in range(k) for bb in range(k-a)), Gaussian())
        if correction.imag:
            raise ArithmeticError("Schur series correction is not real")
        schur.append(q[k]-correction.real)
        if schur[k] != sum((determinants[j]*reciprocal[k-j] for j in range(k+1)), Q(0)):
            raise ArithmeticError("two exact Schur coefficient routes disagree")
    return {"reciprocal_B": reciprocal, "determinant": determinants, "Schur": schur}


def Schur_hostile_derivative(order, u):
    """d^order/dt^order [4 e^-2t/(1+e^-t)] at u=e^-t."""
    prior.prior._natural(order, "derivative order")
    if type(u) is not Q or not 0 < u <= 1:
        raise ValueError("exact Fraction u=exp(-t) in(0,1] required")
    numerator = {2: 4}
    for n in range(order):
        values = {}
        for k, v in numerator.items():
            if k:
                values[k] = values.get(k, 0)-k*v
                values[k+1] = values.get(k+1, 0)-k*v
            values[k+1] = values.get(k+1, 0)+(n+1)*v
        numerator = {k: v for k, v in values.items() if v}
    return sum((v*u**k for k, v in numerator.items()), Q(0))/(1+u)**(order+1)


def finite_Schur_spectral_hostile():
    u = Q(3, 4)
    probe = finite_Gram([Gaussian(1), Gaussian(1)], [Gaussian(1), Gaussian(-1)], [u, u*u])
    derivative = Schur_hostile_derivative(9, u)
    if probe["Schur"] != 4*u*u/(1+u) or derivative != Q(612313083, 40353607) or derivative <= 0:
        raise ArithmeticError("finite positive-Gram Schur complete-monotonicity hostile failed")
    return {"operator_eigenvalues": [1, 2], "b": [["1", "0"], ["1", "0"]],
            "q": [["1", "0"], ["-1", "0"]], "t": "log(4/3)",
            "Schur_formula": "4*exp(-2*t)/(1+exp(-t))", "Schur_value": str(probe["Schur"]),
            "ninth_derivative": str(derivative), "CM_required_ninth_derivative_nonpositive": True,
            "positive_fixed_spectral_measure_inference_refuted": True,
            "actual_Abel_Schur_measure_impossible_proved": False,
            "control_scope": "finite positive selfadjoint operator with mass>=1;not actual full-force eigencomponents or selected cube"}


def possible_poles(leading_power, label):
    return [{"s": p, "coefficient_index": leading_power-p,
             "residue": f"{label}[{leading_power-p}]/{factorial(p-1)}",
             "exists_iff_coefficient_nonzero": True, "leading_pole_guaranteed": p == leading_power}
            for p in range(1, leading_power+1)]


def fixture(mode="heat-Gram"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal heat-Gram, full-jet-Schur or tensor-Mellin profile required")
    packet = prior.fixture()
    packet.update(schema=SCHEMA, input_sort="AbelFullForceGramInput", mode=mode, baseline=BASELINE,
                  pair="same-B-and-t;B=dF_R,H=F_H=B+Q;Q-full-exact-normal2;B-normal3",
                  Gram_convention="Hermitian-linear-first;Delta=EB*EQ-|E(B,Q)|^2;Schur=EQ-|E(B,Q)|^2/EB",
                  tensor_operator="A_B,2-tensor-Id+Id-tensor-A_B,2;actual-Hilbert-product-domain;mass2;not-trace-or-FK",
                  tensor_force="Omega=B-tensor-Q-Q-tensor-B;Delta=half-norm-square-of-exp(-t*L/2)Omega",
                  Schur_spectral_guard="time-dependent-division-not-automatically-fixed-force-positive-spectral-measure",
                  Mellin_convention="Gamma-normalized-Delta-and-Schur-positive-integrals;continued-values-not-endpoint-admission",
                  output="NativeAbelFullForceGram;strict-actual-Gram-and-Schur-all-orders-and-positive-tensor-forcing-Mellin")
    return packet


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelFullForceGramInput required")
    expected = fixture(packet.get("mode"))
    variable = {"parameter", "boundary", "expansion_order"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed actual pair/Q/full-jet/domain/mass/boundary/tensor/Schur/Mellin/authority guard")
    packet = deepcopy(packet)
    if type(packet["boundary"]) is not str or packet["boundary"] not in ("relative", "absolute"):
        raise ValueError("same fixed relative or absolute heat family required")
    through = prior.prior._natural(packet["expansion_order"], "expansion order")
    a = metric.gaussian(packet["parameter"])
    if not a.imag > 0 or not 0 < (a.real+1)**2+a.imag**2 < Q(1, 64):
        raise ValueError("same inherited upper-half punctured parameter sector required")
    recipe = full_response_recipe(through)
    lead = prior.leading_Ward_companion(a)
    correction = prior.actual_correction_top_pilot(a)
    result = {"output_sort": "NativeAbelFullForceGram", "profile": packet["mode"], "boundary": packet["boundary"],
              "actual_pair": "B=dF_R,H=F_H=B+Q;Q=entire-T2[rho*M2^-1*dR-d(rho*M1^-1*R)]",
              "Gram_strictly_positive_for_all_t_gt0": True,
              "strictness_authority": "heat injective on compact finite-order spectral distributions;normal3 B and normal2 nonzero Q independent",
              "scalar_determinant": "Delta=EB*EH-|E(B,H)|^2=EB*EQ-|E(B,Q)|^2>0",
              "full_jet_Schur": "S=EQ-|E(B,Q)|^2/EB=Delta/EB>0;not-signed-Ward-correction",
              "actual_C_B0": lead["actual_C_H0_equals_C_dR0_equals_C_deltaR0"],
              "actual_C_Q0": "(4pi)^-1*sum_(|alpha|=|beta|=2)g_alpha_beta*int q_alpha dot conjugate(q_beta)du>0;full actual Q top;symbolic",
              "actual_correction_normal2_receipt": correction,
              "cross_bound": "E(B,Q)=O(t^-3);normal3+2 top parity zero;full lower jets retained",
              "determinant_expansion": f"Delta=sum_(k=0..{through})d[k]*t^(k-7)+O(t^({through-6}));d0=C_B0*C_Q0>0",
              "Schur_expansion": f"S=sum_(k=0..{through})s[k]*t^(k-3)+O(t^({through-2}));s0=C_Q0>0",
              "full_response_recipe": {"call": f"theory341_pole.full_response_recipe({through})", "canonical_json_sha256": digest(recipe),
                                       "all_pairs_products_and_inverse_routes_retained": True},
              "positive_tensor_spectral_measure": "sum_(i<j)|b_i*q_j-q_i*b_j|^2*delta_(lambda_i+lambda_j);actual forcing not trace",
              "tensor_force_identity": "Delta=1/2*||exp[-t*(A tensor Id+Id tensor A)/2](B tensor Q-Q tensor B)||^2",
              "tensor_large_time": "Delta(t)<=exp[-2*(t-1)]*Delta(1),t>=1;mass2",
              "tensor_complete_monotonicity": "(-1)^n*Delta^(n)(t)>0 for every finite n>=0,t>0",
              "Schur_large_time": "Sprime=-<A*w_t,w_t><=-S;S(t)<=exp[-(t-1)]*S(1);mass1-not-mass2;w_t=heat(Q)-alpha(t)*heat(B)",
              "determinant_Mellin": {"initial_half_plane": "Re(s)>7;positive tensor-forcing spectral series",
                  "possible_positive_poles": possible_poles(7, "d"), "nonpositive_values": "Z_Delta(-m)=(-1)^m*m!*d[7+m]",
                  "positive_integral_endpoint": "diverges-for-real-s<=7;no-continuation-admission"},
              "Schur_Mellin": {"initial_half_plane": "Re(s)>3;positive scalar integral-not-supplied-fixed-force-spectral-series",
                  "possible_positive_poles": possible_poles(3, "s"), "nonpositive_values": "Z_S(-m)=(-1)^m*m!*s[3+m]",
                  "positive_integral_endpoint": "diverges-for-real-s<=3;no-continuation-admission"},
              "continued_domain_both": "entire-complex-plane;possible-simple-positive-integer-poles-only",
              "Schur_positive_spectral_inference_hostile": finite_Schur_spectral_hostile(),
              "local_coefficients_boundary_independent_whole_functions_not_identified": True,
              "cutoff_integral_or_effective_cube_supplied": False,
              "operator_trace_FK_determinant_global_geometry_or_standing_hard_gate_changed": False,
              "analytic_authority": "written actual distribution-tensor-force and all-order product-division-Mellin proof;not finite matrices or Lean",
              "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    return {"schema": "Theory341FullForceGramEvidence-v1", "baseline": BASELINE,
            "mode_summaries": {mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
            "automatic_promotions": 0,
            "authority": "all-parameter written proof; finite exact Gram/Binet-Cauchy/series/Schur-hostile controls separate"}


_certificate = certificate


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))
