"""Exact companions for three genuine analytic receivers; stdlib only.

Proof authority: theory326-spectral.md and theory326-trace.md.  No external
metric theorem, sampled eigenvalue, or observer match is promoted by this code.
"""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

import theory325_rdic as prior

rdic = prior.prior
poly = rdic.prior
SCHEMA = "Theory326SpectralInput-v1"
RECEIVER = "actual-multiplication-t-coupled-cluster"
KIND = "off-diagonal-bottom-cluster"
REQUEST_KEYS = prior.REQUEST_KEYS | {"coupling", "coupling_radius", "coupling_operator"}


def fixture(branch="+", dimension="4"):
    p = prior.fixture(branch, dimension)
    p["schema"], p["receiver"] = SCHEMA, RECEIVER
    p["request"]["kind"] = KIND
    p["request"].update({"coupling": "1/4", "coupling_radius": "1/4",
                           "coupling_operator": "off-diagonal-multiplication-t"})
    return p


def analysis(spec):
    if type(spec) is not dict or set(spec) != poly.TOP_KEYS:
        raise ValueError("literal actual coupled operator fields required")
    if spec["schema"] != SCHEMA or spec["receiver"] != RECEIVER:
        raise ValueError("actual multiplication-t coupled receiver required")
    req = spec["request"]
    if type(req) is not dict or set(req) != REQUEST_KEYS or req["kind"] != KIND:
        raise ValueError("exact coupled request fields required")
    if req["coupling_operator"] != "off-diagonal-multiplication-t":
        raise ValueError("only the native norm-one multiplication-t coupling is implemented")
    coupling = poly.rational(req["coupling"])
    radius = poly.positive(req["coupling_radius"])
    if abs(coupling) > radius or radius > 1:
        raise ValueError("coupling must lie in radius at most one")
    inherited = deepcopy(spec)
    inherited["schema"], inherited["receiver"] = prior.SCHEMA, prior.RECEIVER
    inherited["request"] = {k: deepcopy(req[k]) for k in prior.REQUEST_KEYS}
    inherited["request"]["kind"] = prior.KIND
    packet = prior.analysis(inherited)
    ell, heat = [poly.positive(req[k]) for k in ("length", "heat_time")]
    bits = rdic.bounded_integer(req["precision_bits"], 8, 24)
    shift_radius = poly.positive(req["shift_radius"])
    base = packet["cluster"]["block_residual"]
    gap = F(base["outer_gap_lower"])-2*radius
    positive = F(9)-shift_radius-radius
    if gap <= 0 or positive <= 0:
        raise ValueError("strict positive spectrum and exterior cluster isolation required")
    witnesses = [s["trial_witnesses"][s["response"]["witness_index"]]
                 for s in packet["inherited_scalar_certificates"]]
    ws, wo = [list(map(F, w["polynomial"])) for w in witnesses]
    ns, no = rdic.dot(ws, ws), rdic.dot(wo, wo)
    cross = rdic.dot(ws, [F(0)]+wo)
    cross_squared = cross**2/(ns*no)
    slopes = [F(w["mean"][1]) for w in witnesses]
    extra = sum(slopes)-2*cross_squared
    if extra < 0:
        raise ValueError("exact coupling projection residual must be nonnegative")
    residual = F(base["residual_Hilbert_Schmidt_squared_upper"])+radius**2*extra
    leakage = residual/gap**2
    error = 2*rdic.sqrt_up(2*leakage, bits)
    response = [max(F(0), sum(slopes)-error), min(F(2), sum(slopes)+error)]
    exp_arg = heat*abs(coupling)/ell**2
    if exp_arg > 4:
        raise ValueError("bounded heat comparison exponent at most four required")
    exp_lo, exp_hi = rdic.exp_minus_interval(exp_arg, bits)
    if exp_lo <= 0:
        raise ValueError("strict positive rounded exponential required")
    heat0 = list(map(F, packet["block_square_heat_trace_interval"]))
    heat_interval = [exp_lo*heat0[0], heat0[1]/exp_lo]
    tail = F(packet["block_heat_omitted_tail_upper"])/exp_lo
    base_sum = list(map(F, packet["cluster"]["unit_sum_interval"]))
    result = {
        "schema": "Theory326CoupledClusterCertificate-v1", "input": deepcopy(spec),
        "actual_domain": packet["actual_domain"],
        "operator": "diag(A_s(a)+b,A_o(a)-b)+epsilon*[[0,M_t],[M_t,0]]",
        "coupling_operator_norm": F(1), "coupling_maps_operator_domain_to_itself_required": False,
        "bounded_perturbation_leaves_domain_unchanged": True,
        "original_sector_projection_commutator_nonzero": coupling != 0,
        "uniform_unit_potential_window": packet["uniform_unit_potential_window"],
        "unit_shift_window": packet["unit_shift_window"],
        "uniform_coupling_window": [-radius, radius],
        "inherited_scalar_certificates": packet["inherited_scalar_certificates"],
        "cluster": {
            "rank_before_coefficient_fibre": 2,
            "rank_after_coefficient_fibre": packet["cluster"]["rank_after_coefficient_fibre"],
            "all_response_bounds_before_coefficient_fibre": True,
            "positive_physical_spectrum_lower": positive/ell**2,
            "trial_compression_uniform_upper": F(base["trial_compression_uniform_upper"])+radius,
            "third_eigenvalue_uniform_lower": F(base["third_eigenvalue_uniform_lower"])-radius,
            "outer_gap_lower": gap,
            "normalized_trial_coupling_overlap_squared": cross_squared,
            "normalized_overlap_is_nonzero": cross != 0,
            "coupling_residual_coefficient": extra,
            "residual_Hilbert_Schmidt_squared_upper": residual,
            "outside_cluster_trial_mass_upper": leakage,
            "trial_trace_position": sum(slopes), "trace_response_error_upper": error,
            "d_unit_sum_d_unit_potential_interval": response,
            "unit_sum_interval": [base_sum[0]-2*abs(coupling), base_sum[1]+2*abs(coupling)],
            "uniform_potential_second_response_interval": [-1/gap, F(0)],
            "potential_projector_derivative_HS_upper": 1/gap,
            "unit_potential_Taylor_remainder_coefficient": 1/(2*gap),
            "physical_potential_Taylor_remainder_coefficient": 1/(2*gap*ell**2),
            "d_unit_sum_d_coupling_interval": [-min(F(2), error), min(F(2), error)],
            "uniform_coupling_second_response_interval": [-4/gap, F(0)],
            "coupling_projector_derivative_HS_upper": 2/gap,
            "unit_coupling_Taylor_remainder_coefficient": 2/gap,
            "internal_gap_required": False,
        },
        "uncoupled_crossing": packet["internal_crossing"],
        "coupled_individual_eigenvalue_crossing_claimed": False,
        "cluster_sum_even_in_coupling": True,
        "block_square_heat_trace_interval": heat_interval,
        "ordered_after_2N_heat_tail_upper": tail,
        "heat_comparison_exp_minus_interval": [exp_lo, exp_hi],
        "heat_tail_derivative_unit_potential_absolute_upper": heat/ell**2*tail,
        "ordered_tail_derivative_scope": "almost everywhere and one-sided bounds; cutoff crossings need not be differentiable",
        "ordered_heat_cutoff_differentiable_everywhere_claimed": False,
        "coefficient_fibre_complex_dimension": packet["coefficient_fibre_complex_dimension"],
        "coefficient_projection_normalized_trace": packet["coefficient_projection_normalized_trace"],
        "coefficient_trace_used_as_spatial_multiplicity": False,
        "new_first_order_Dirac_realization_claimed": False,
        "native_lattice_action_supplied": False,
        "solid_or_perfectoid_adapter_supplied": False,
        "authority": "written actual-domain bounded-perturbation proof and exact rational trial companion",
        "automatic_promotions": 0,
    }
    return rdic.encode(result)


def rational(value):
    if type(value) is not str or len(value) > 160:
        raise ValueError("bounded canonical rational string required")
    return poly.rational(value)


def integer(value, lo, hi):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError(f"integer in {lo}..{hi} required")
    return value


def log_interval(value, bits=24):
    """Outward rational log enclosure; range reduction then atanh series."""
    value = F(value)
    if value <= 0 or type(bits) is not int or not 8 <= bits <= 32:
        raise ValueError("positive log argument and 8..32 bits required")
    k = value.numerator.bit_length()-value.denominator.bit_length()
    power = F(2**k) if k >= 0 else F(1, 2**(-k))
    y = value/power
    if y < 1:
        k -= 1
        y *= 2
    if not 1 <= y < 2:
        raise ValueError("binary logarithm range reduction failed")

    def unit_interval(z):
        total, term = F(0), z
        terms = bits+8
        for j in range(terms):
            total += 2*term/(2*j+1)
            term *= z*z
        tail = 2*term/((2*terms+1)*(1-z*z))
        return total, total+tail

    yl, yh = unit_interval((y-1)/(y+1))
    tl, th = unit_interval(F(1, 3))
    low, high = ((yl+k*tl, yh+k*th) if k >= 0 else (yl+k*th, yh+k*tl))
    return rdic.round_down(low, bits), rdic.round_up(high, bits)


def trace_fixture():
    return {"receiver": "finite-cyclic-point-fibre-log-approximation", "degree": 32,
            "radius": "1025/1024", "trace": "normalized-point-fibre",
            "base_phase": 1, "kernel_convention": "reduced-pseudodeterminant",
            "gate_constant": "1/3", "gate_power": 1, "precision_bits": 24}


def trace_analysis(p):
    f = trace_fixture()
    if type(p) is not dict or set(p) != set(f):
        raise ValueError("literal cyclic approximation packet required")
    for key in ("receiver", "trace", "kernel_convention"):
        if p[key] != f[key]:
            raise ValueError("point trace and reduced kernel convention are fixed")
    if type(p["base_phase"]) is not int or p["base_phase"] != 1:
        raise ValueError("this approximation receiver uses the point z=1")
    n = integer(p["degree"], 1, 128)
    bits = integer(p["precision_bits"], 8, 32)
    exponent = integer(p["gate_power"], 1, 16)
    r, c = rational(p["radius"]), rational(p["gate_constant"])
    if not F(1, 2) <= r <= 2 or not 0 < c <= 1:
        raise ValueError("radius [1/2,2] and gate constant (0,1] required")
    determinant = (r**n-1)**2
    kernel = int(r == 1)
    reduced = F(n*n) if kernel else determinant
    logdet = [2*x/n for x in log_interval(F(n), bits)] if kernel else [x/n for x in log_interval(reduced, bits)]
    diffuse = [F(0), F(0)] if r <= 1 else [2*x for x in log_interval(r, bits)]
    gate = None if kernel else 1-min(r, 1/r)**n
    passed = None if kernel else gate >= c/F(n**exponent)
    if kernel:
        error = logdet
        rate = logdet[1]
    else:
        gl, gh = log_interval(gate, bits)
        error = [-2*gh/n, -2*gl/n]
        rate = 2*(exponent*log_interval(F(n), bits)[1]+log_interval(1/c, bits)[1])/n
    return rdic.encode({
        "schema": "Theory326CyclicLogApproximation-v1", "input": deepcopy(p),
        "finite_determinant": determinant, "finite_reduced_determinant": reduced,
        "finite_kernel_trace": F(kernel, n), "diffuse_kernel_trace": F(0),
        "normalized_logdet_interval": logdet, "diffuse_logdet_interval": diffuse,
        "absolute_error_interval": error, "gate_quantity": gate,
        "gate_threshold": c/F(n**exponent), "polynomial_separation_gate_passed": passed,
        "kernel_exception_handled_separately": bool(kernel),
        "certified_error_upper": rate if kernel or passed else error[1],
        "polynomial_rate_claimed": bool(kernel or passed),
        "rate_formula": "2*(p*log(n)+log(1/c))/n away from kernel; 2*log(n)/n at r=1",
        "finite_to_diffuse_difference_sign": "nonnegative-kernel-exception" if kernel else "nonpositive",
        "positive_family": "r_n=1+n^(-p-1) satisfies gate c=1/3 for every n>=1, p>=1",
        "gate_failure_is_divergence_claim": False,
        "point_trace_identified_with_Haar": False,
        "equivariant_chain_map_from_spectral_match": False,
        "authority": "exact determinant identity, local all-n logarithmic proof, rational enclosure companion",
        "automatic_promotions": 0,
    })


def hostile_sampling(n=16):
    n = integer(n, 1, 128)
    return {"degree": n, "radius": "(1+2^(-n^2))^(1/n)",
            "radius_power_minus_one": str(F(1, 2**(n*n))),
            "finite_determinant": str(F(1, 2**(2*n*n))),
            "normalized_logdet_log2_coefficient": str(-2*n),
            "finite_kernel_trace": "0", "weak_limit": "diffuse r=1",
            "logdet_tends_to_minus_infinity": True,
            "algebraic_radius_misrepresented_as_rational": False,
            "automatic_promotions": 0}


def contraction_fixture():
    return {"receiver": "actual-domain-semilinear-Newton-correction",
            "potential": "1", "shift": "0", "coupling": "1/4",
            "coupling_operator": "off-diagonal-multiplication-t",
            "domain": "inherited-singular-plus-Dirichlet", "norm": "L-infinity-vector-Euclidean",
            "trial_scale": "1/32", "residual_scale": "1/8", "ball_radius": "1/16",
            "iteration_bound": 8}


def contraction_analysis(p):
    f = contraction_fixture()
    if type(p) is not dict or set(p) != set(f):
        raise ValueError("literal actual semilinear receiver required")
    for key in ("receiver", "coupling_operator", "domain", "norm"):
        if p[key] != f[key]:
            raise ValueError("actual domain, coupling and Banach norm are fixed")
    a, b, e, scale, res, radius = [rational(p[k]) for k in
                                  ("potential", "shift", "coupling", "trial_scale", "residual_scale", "ball_radius")]
    steps = integer(p["iteration_bound"], 0, 16)
    if not 0 <= a <= 64 or abs(b) > 4 or abs(e) > 1 or not 0 <= scale <= F(1, 4):
        raise ValueError("native nonnegative potential, bounded shifts/coupling and positive trial required")
    if not 0 < res <= 1 or not 0 < radius <= 1:
        raise ValueError("positive bounded residual and ball radius required")
    delta = F(9)-abs(b)-abs(e)
    inverse = 3/delta
    alpha1, alpha3 = res/4, F(1)
    invariant = inverse*(alpha1+radius*radius)
    contraction = 2*inverse*radius
    if invariant > radius or contraction >= 1:
        raise ValueError("verified invariant-ball and strict contraction gates required")
    us = [F(0), F(0), scale, F(0), -3*scale/5]
    uo = [F(0), scale, -scale]
    hs = poly.poly_add(rdic.scalar_operator(us, "singular", a), poly.poly_scale(us, b))
    hs = poly.poly_add(hs, poly.poly_scale([F(0)]+uo, e))
    ho = poly.poly_add(rdic.scalar_operator(uo, "regular", a), poly.poly_scale(uo, -b))
    ho = poly.poly_add(ho, poly.poly_scale([F(0)]+us, e))
    residual = [F(0), res, -res]
    fs = poly.poly_add(poly.poly_add(hs, poly.poly_mul(us, us)), residual)
    fo = poly.poly_add(ho, poly.poly_mul(uo, uo))
    return rdic.encode({
        "schema": "Theory326NativeContractionCertificate-v1", "input": deepcopy(p),
        "equation": "H_epsilon u + u componentwise-squared = f",
        "trial_polynomials": [us, uo], "forcing_polynomials": [fs, fo],
        "actual_residual_polynomials": [poly.poly_scale(residual, F(-1)), [F(0)]],
        "linearization": "H_epsilon+2*diag(u0)",
        "coercivity_lower": delta, "inverse_Linfinity_bound": inverse,
        "alpha1": alpha1, "alpha2": inverse, "alpha3": alpha3,
        "invariant_ball_image_radius_upper": invariant, "contraction_constant": contraction,
        "solution_correction_norm_upper": min(radius, inverse*alpha1/(1-contraction)),
        "iteration_error_bounds": [contraction**k*inverse*alpha1/(1-contraction) for k in range(steps+1)],
        "iteration_rule": "v_(k+1)=L^-1(e-v_k componentwise-squared), v_0=0",
        "iterates_numerically_evaluated": False,
        "iteration_exists_on_actual_infinite_dimensional_receiver": True,
        "unique_in_certified_ball": True, "global_uniqueness_claimed": False,
        "source_mechanism": "2609.32655v1 theorem:fixed-point; locally reconstructed analytic constants",
        "source_global_KE_theorem_reproved": False, "output_is_Kahler_Einstein_metric": False,
        "authority": "local actual-domain coercivity, Sobolev bound and Banach contraction proof; exact polynomial residual",
        "automatic_promotions": 0,
    })


receive_packet = analysis


def evidence():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory326-spectral.md", "theory326-trace.md", "theory326-blind-lie-condensed.md",
             "apoly/theory326_spectral.py", "apoly/test_theory326_spectral.py",
             "theory325-rdic.md", "theory325-specialization.md"]
    traces = [trace_analysis({**trace_fixture(), "degree": n, "radius": str(1+F(1, n*n))})
              for n in (1, 2, 8, 16, 32, 64)]
    return {"schema": "Theory326SpectralEvidence-v1",
            "baseline": "784353b46c6bdc5e56673657d648206b800d9fcd",
            "spectral": analysis(fixture()), "trace_cases": traces,
            "kernel_trace_case": trace_analysis({**trace_fixture(), "radius": "1"}),
            "superexponential_hostile": hostile_sampling(),
            "native_contraction": contraction_analysis(contraction_fixture()),
            "source_global_theorems_reproved": False,
            "pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
