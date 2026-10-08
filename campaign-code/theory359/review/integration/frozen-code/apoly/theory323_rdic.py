"""Exact bounded companions for actual spectral perturbation and heat bounds.

The analytic proof is theory323-rdic.md. No numerical roots or heat sums,
coefficient-trace multiplicity substitution, or new operator extensions occur.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path

import theory322_rdic as old
from theory318_rdic import rational

SCHEMA = "Theory323RDICInput-v1"
RECEIVER = "actual-singular-transmission-parameter-heat-bounds"
TOP_KEYS = {"schema", "receiver", "coefficient", "handedness", "metric",
            "spatial_measure", "totalization_sign", "projection", "d0", "d1", "request"}
SINGULAR = "right-cut-power1-parameter-heat"
HARMONIC = "unequal-harmonic-parameter-heat"


def fixture(kind="singular", branch="+"):
    if kind not in ("singular", "harmonic"):
        raise ValueError("fixture kind must be singular or harmonic")
    p = old.fixture(kind, branch=branch)
    p["schema"], p["receiver"] = SCHEMA, RECEIVER
    p["request"] = ({
        "kind": SINGULAR, "branch": branch, "weight_kind": "power",
        "weight_exponent": "1", "boundary": "maximal-cut-free-primal",
        "initial_amplitude": "1", "final_amplitude": "3/4",
        "initial_length": "1", "final_length": "5/4",
        "sqrt_precision_bits": "16", "heat_time": "1/3",
    } if kind == "singular" else {
        "kind": HARMONIC, "cochain_degree": "0",
        "initial_left_length": "1", "initial_right_length": "2", "initial_rho": "2",
        "final_left_length": "3/2", "final_right_length": "5/2", "final_rho": "3",
        "boundary": "free-primal-outer", "orientation": "increasing-x-both",
        "heat_time": "1/3",
    })
    return p


def positive(value):
    x = rational(value)
    if x <= 0:
        raise ValueError("strictly positive canonical rational required")
    return x


def poly_add(a, b):
    return [(a[i] if i < len(a) else F(0))+(b[i] if i < len(b) else F(0))
            for i in range(max(len(a), len(b)))]


def poly_scale(a, c):
    return [c*x for x in a]


def poly_mul(a, b):
    result = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def integral(a):
    return sum((x/F(i+1) for i, x in enumerate(a)), F(0))


def derivative(a):
    return [F(i)*a[i] for i in range(1, len(a))]


def trial_data(kind):
    if kind not in ("singular", "regular"):
        raise ValueError("named scalar-square trial required")
    w = (list(map(F, [0, 0, 1, 0]))+[F(-3, 5)] if kind == "singular"
         else list(map(F, [0, 1, 0, -2, 1])))
    tw = poly_scale(derivative(derivative(w)), F(-1))
    if kind == "singular":
        if w[0] or w[1]:
            raise ValueError("singular polynomial must vanish to second order")
        tw = poly_add(tw, poly_scale(w[2:], F(2)))
        boundary = sum(derivative(w))+sum(w) == 0
    else:
        boundary = w[0] == 0 and sum(w) == 0
    if not boundary:
        raise ValueError("actual trial endpoint domain failed")
    x2w = [F(0), F(0)]+w
    norm = integral(poly_mul(w, w))
    mu0 = integral(poly_mul(w, tw))/norm
    mu1 = integral(poly_mul(w, x2w))/norm
    variance = [integral(poly_mul(tw, tw))/norm-mu0**2,
                2*integral(poly_mul(tw, x2w))/norm-2*mu0*mu1,
                integral(poly_mul(x2w, x2w))/norm-mu1**2]
    return {"polynomial": w, "norm_squared": norm, "mean": [mu0, mu1],
            "variance": variance, "actual_endpoint_condition_checked": boundary}


def evaluate(p, x):
    result = F(0)
    for coefficient in reversed(p):
        result = result*x+coefficient
    return result


def sqrt233_interval(bits):
    if type(bits) is not int or not 4 <= bits <= 32:
        raise ValueError("integer square-root precision must be 4..32 bits")
    scale = 1 << bits
    z = isqrt(233*scale*scale)
    lo, hi = F(z, scale), F(z+1, scale)
    if not lo*lo < 233 < hi*hi:
        raise ValueError("exact quadratic-field enclosure failed")
    return lo, hi


def pilot(branch, amplitude, length, bits):
    low, high = sqrt233_interval(bits)
    if branch == "+":
        slo, shi = (29+low)/2, (29+high)/2
    elif branch == "-":
        slo, shi = (29-high)/2, (29-low)/2
    else:
        raise ValueError("literal quadratic branch required")
    alo, ahi = slo*amplitude**2*length**4, shi*amplitude**2*length**4
    result = {}
    for kind in ("singular", "regular"):
        data = trial_data(kind)
        mean_lo, mean_hi = evaluate(data["mean"], alo), evaluate(data["mean"], ahi)
        variance_lo = evaluate(data["variance"], alo)
        if not mean_lo < 36:
            raise ValueError("polynomial Temple gate requires trial mean below 36")
        if variance_lo < 0:
            raise ValueError("exact trial variance cannot be negative")
        temple = mean_lo-variance_lo/(36-mean_lo)
        lower, upper = max(F(9), temple)/length**2, mean_hi/length**2
        if not lower < upper:
            raise ValueError("rational ground-state enclosure failed")
        result[kind] = {
            "trial_polynomial": [str(x) for x in data["polynomial"]],
            "trial_norm_squared": str(data["norm_squared"]),
            "mean_polynomial": [str(x) for x in data["mean"]],
            "variance_polynomial": [str(x) for x in data["variance"]],
            "actual_endpoint_condition_checked": data["actual_endpoint_condition_checked"],
            "mean_at_a_lower": str(mean_lo), "variance_at_a_lower": str(variance_lo),
            "second_eigenvalue_lower_bound": "36/ell^2",
            "unit_interval_Temple_gate_mean_below_36": True,
            "ground_square_interval": {"lower": str(lower), "upper": str(upper)},
        }
    return {
        "sqrt233_rational_interval": [str(low), str(high)],
        "unit_potential_rational_interval": [str(alo), str(ahi)],
        "scalar_squares": result,
        "pair_positive_gap_squared_interval": {
            "lower": str(min(F(x["ground_square_interval"]["lower"]) for x in result.values())),
            "upper": str(min(F(x["ground_square_interval"]["upper"]) for x in result.values())),
        },
        "numeric_roots_used": False,
    }


def old_packet(packet, request):
    result = {key: deepcopy(value) for key, value in packet.items() if key != "request"}
    result["schema"], result["receiver"] = old.SCHEMA, old.RECEIVER
    result["request"] = request
    return result


def validate_singular_end(packet, request, prefix):
    return old.receive_packet(old_packet(packet, {
        "kind": "right-cut-power1-J-singular-pair", "branch": request["branch"],
        "weight_kind": request["weight_kind"], "weight_exponent": request["weight_exponent"],
        "weight_amplitude": request[prefix+"_amplitude"], "length": request[prefix+"_length"],
        "boundary": request["boundary"], "series_terms": "2",
    }))


def singular(packet, request):
    keys = {"kind", "branch", "weight_kind", "weight_exponent", "boundary",
            "initial_amplitude", "final_amplitude", "initial_length", "final_length",
            "sqrt_precision_bits", "heat_time"}
    if set(request) != keys:
        raise ValueError("exact singular parameter fields required")
    c0, c1, l0, l1, h = [positive(request[key]) for key in
                          ("initial_amplitude", "final_amplitude", "initial_length", "final_length", "heat_time")]
    bits = rational(request["sqrt_precision_bits"])
    if bits.denominator != 1 or not 4 <= bits <= 32:
        raise ValueError("integer square-root precision must be 4..32 bits")
    first, last = [validate_singular_end(packet, request, prefix) for prefix in ("initial", "final")]
    s, _, _, checks = old.reducing_pair(request["branch"])
    unit_change_coefficient = c1**2*l1**4-c0**2*l0**4
    delta = old.qm(s, old.q(unit_change_coefficient/l1**2))
    lower_delta = delta if unit_change_coefficient < 0 else old.q()
    upper_delta = delta if unit_change_coefficient > 0 else old.q()
    scale = (l0/l1)**2
    ends = []
    for c, ell in ((c0, l0), (c1, l1)):
        kappa = old.qm(s, old.q(c*c))
        ends.append({
            "amplitude": str(c), "length": str(ell), "kappa": old.qe(kappa),
            "heat_envelope": {"zero_multiplicity": first["coefficient_fibre_complex_dimension"],
                              "theta_argument": str(h/ell**2),
                              "lower_exponential_penalty": old.qe(old.qm(kappa, old.q(h*ell**2))),
                              "positive_theta_multiplier": 4*first["coefficient_fibre_complex_dimension"],
                              "lower": "m+4*m*exp(-penalty)*Q(theta_argument)",
                              "upper": "m+4*m*Q(theta_argument)", "strict": True},
            "ground_state_pilot": pilot(request["branch"], c, ell, int(bits)),
        })
    return first, {
        "kind": SINGULAR, "branch": request["branch"], "heat_time": str(h),
        "fixed_domain_under_unitary_rescaling": True,
        "fixed_unit_potential": "a=kappa*ell^4",
        "exact_reducing_checks": checks,
        "all_n_eigenvalue_scale": str(scale), "all_n_additive_delta": old.qe(delta),
        "all_n_lower_additive_error": old.qe(lower_delta),
        "all_n_upper_additive_error": old.qe(upper_delta),
        "inequalities_strict": unit_change_coefficient != 0,
        "exact_spectral_dilation": unit_change_coefficient == 0,
        "reduced_heat_comparison": {
            "base_time": str(scale*h),
            "lower_exponent": old.qe(old.qm(upper_delta, old.q(-h))),
            "upper_exponent": old.qe(old.qm(lower_delta, old.q(-h))),
            "meaning": "exp(lower_exponent)*R0(base_time)<=R1(h)<=exp(upper_exponent)*R0(base_time)",
        },
        "endpoints": ends,
        "Dirac_zero_complex_multiplicity": first["coefficient_fibre_complex_dimension"],
        "each_scalar_square_signed_complex_multiplicity": first["coefficient_fibre_complex_dimension"],
        "overlap_rule": "add multiplicities from the two scalar lists",
        "endpoint_domains_preserved": first["spectral_certificate"]["Dirac_domain"] == last["spectral_certificate"]["Dirac_domain"],
        "singular_length_derivative_has_claimed_universal_sign": False,
    }


def validate_harmonic_end(packet, request, prefix):
    return old.receive_packet(old_packet(packet, {
        "kind": "unequal-length-harmonic-transmission", "cochain_degree": request["cochain_degree"],
        "left_length": request[prefix+"_left_length"], "right_length": request[prefix+"_right_length"],
        "rho": request[prefix+"_rho"], "boundary": request["boundary"], "orientation": request["orientation"],
    }))


def harmonic(packet, request):
    keys = {"kind", "cochain_degree", "initial_left_length", "initial_right_length", "initial_rho",
            "final_left_length", "final_right_length", "final_rho", "boundary", "orientation", "heat_time"}
    if set(request) != keys:
        raise ValueError("exact transmission parameter fields required")
    a0, b0, r0, a1, b1, r1, h = [positive(request[key]) for key in
                                ("initial_left_length", "initial_right_length", "initial_rho",
                                 "final_left_length", "final_right_length", "final_rho", "heat_time")]
    first, _ = [validate_harmonic_end(packet, request, prefix) for prefix in ("initial", "final")]
    er = [a0/a1, (r1/r0)**2*b0/b1]
    nr = [a1/a0, (r1/r0)**2*b1/b0]
    low, high = min(er)/max(nr), max(er)/min(nr)
    ends = []
    for a, b, rho in ((a0, b0, r0), (a1, b1, r1)):
        c = min(rho*rho, 1/(rho*rho))
        ends.append({
            "left_length": str(a), "right_length": str(b), "rho": str(rho),
            "common_form_energy_weights": [str(1/a), str(rho*rho/b)],
            "common_form_mass_weights": [str(a), str(rho*rho*b)],
            "rho_one_square_comparison": {"lower_factor": str(c), "upper_factor": str(1/c),
                                          "base_frequency": "n*pi/(left_length+right_length)"},
            "heat_envelope": {"zero_multiplicity": first["coefficient_fibre_complex_dimension"],
                              "positive_theta_multiplier": 2*first["coefficient_fibre_complex_dimension"],
                              "lower_theta_argument": str(h/(c*(a+b)**2)),
                              "upper_theta_argument": str(h*c/(a+b)**2),
                              "meaning": "m+2*m*Q(lower_argument)<=H<=m+2*m*Q(upper_argument)"},
        })
    return first, {
        "kind": HARMONIC, "heat_time": str(h), "common_form_domain": "H1(-1,1), continuous at zero",
        "physical_metric_replaced": False,
        "energy_weight_ratios": [str(x) for x in er], "mass_weight_ratios": [str(x) for x in nr],
        "all_n_square_lower_factor": str(low), "all_n_square_upper_factor": str(high),
        "reduced_heat_comparison": {"lower_base_time": str(high*h), "upper_base_time": str(low*h),
                                    "meaning": "R0(lower_base_time)<=R1(h)<=R0(upper_base_time)"},
        "exact_spectral_dilation": low == high,
        "positive_eigenvalues_strictly_decrease_in_each_length_at_fixed_other_parameters": True,
        "rho_derivative_has_claimed_universal_sign": False,
        "log_rho_log_positive_eigenvalue_derivative_absolute_bound": "2",
        "endpoints": ends,
        "Dirac_zero_complex_multiplicity": first["coefficient_fibre_complex_dimension"],
        "each_signed_nonzero_complex_multiplicity": first["coefficient_fibre_complex_dimension"],
    }


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != TOP_KEYS:
        raise ValueError("exact literal parameter/heat receiver fields required")
    if (type(packet["schema"]) is not str or packet["schema"] != SCHEMA
            or type(packet["receiver"]) is not str or packet["receiver"] != RECEIVER):
        raise ValueError("literal parameter/heat schema and receiver required")
    request = packet["request"]
    if type(request) is not dict or type(request.get("kind")) is not str:
        raise ValueError("literal typed parameter request required")
    if request["kind"] == SINGULAR:
        native, result = singular(packet, request)
    elif request["kind"] == HARMONIC:
        native, result = harmonic(packet, request)
    else:
        raise ValueError("only named actual singular or harmonic receivers are supported")
    return {
        "schema": "NativeSpectralParameterHeatBounds-v1", "input": deepcopy(packet),
        "coefficient_fibre_complex_dimension": native["coefficient_fibre_complex_dimension"],
        "coefficient_projection_normalized_trace": native["coefficient_projection_normalized_trace"],
        "spectral_parameter_certificate": result,
        "authority": "written actual-domain all-spectrum bounds plus exact rational companions; not formal analysis",
        "heat_quantity": "ordinary complex Hilbert trace of exp(-h*Dirac^2)",
        "theta_function": "Q(z)=sum(n>=1,exp(-pi^2*n^2*z)); z>0",
        "coefficient_trace_used_as_spatial_multiplicity": False,
        "numeric_heat_trace_or_root_finding_performed": False,
        "full_unrestricted_RDIC_spectrum_claimed": False,
        "native_lattice_action_supplied": False, "solid_or_perfectoid_adapter_supplied": False,
        "automatic_promotions": 0,
    }


def certificate():
    root = Path(__file__).resolve().parents[1]
    packets = [fixture(), fixture(branch="-"), fixture("harmonic")]
    dilation = fixture()
    dilation["request"].update(final_length="2", final_amplitude="1/4")
    packets.append(dilation)
    hdilation = fixture("harmonic")
    hdilation["request"].update(final_left_length="2", final_right_length="4", final_rho="2")
    packets.append(hdilation)
    paths = ["theory323-blind-analysis.md", "theory322-rdic.md", "theory323-rdic.md",
             "apoly/theory318_rdic.py", "apoly/theory322_rdic.py", "apoly/theory323_rdic.py",
             "tests/test_theory323_rdic.py"]
    return {
        "schema": "Theory323RDICCertificate-v1", "baseline": "5fb4ad11d03a58980123717a485b7cb2e1de5e44",
        "cases": [receive_packet(p) for p in packets],
        "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
        "all_spectrum_and_heat_authority": "written receiver-local proof, not a finite root sample",
        "Lie_and_condensed_hard_obligations_changed": False,
        "corpus_read": False, "external_theorems_transferred": False, "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
