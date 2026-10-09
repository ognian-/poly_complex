"""Exact bottom-cluster certificates on the actual singular/regular domains.

The analytic authority is theory325-rdic.md.  The new receiver is the bounded
opposite-shift sum of the two actual scalar squares, not a new Dirac extension.
Only the outer cluster gap is divided by; internal crossings are retained.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

import theory324_rdic as prior

SCHEMA = "Theory325RDICInput-v1"
RECEIVER = "actual-right-cut-isolated-rank-two-cluster"
KIND = "opposite-shift-bottom-cluster"
REQUEST_KEYS = prior.REQUEST_KEYS | {"shift", "shift_radius"}


def fixture(branch="+", dimension="4"):
    result = prior.fixture(branch, dimension)
    result["schema"], result["receiver"] = SCHEMA, RECEIVER
    result["request"]["kind"] = KIND
    result["request"].update({"shift": "0", "shift_radius": "4"})
    return result


def enclosing_interval(lower, upper):
    if lower > upper:
        raise ValueError("consistent exact interval required")
    return [lower, upper]


def cluster_residual(witnesses, alo, ahi, shift_radius, bits):
    """Two orthonormal vectors in different actual scalar summands.

    Witness normalization is symbolic: all squared norms/inner products are
    rational, so no irrational normalized vector needs to be represented.
    """
    means, variances, slopes = [], [], []
    for witness in witnesses:
        mean = list(map(F, witness["mean"]))
        variance = list(map(F, witness["variance"]))
        if variance[2] < 0 or not 0 < mean[1] < 1:
            raise ValueError("positive-contraction residual data required")
        vl, vh = [prior.prior.evaluate(variance, a) for a in (alo, ahi)]
        if min(vl, vh) < 0:
            raise ValueError("nonnegative exact variance required")
        means.append(prior.prior.evaluate(mean, ahi))
        variances.append(max(vl, vh))
        slopes.append(mean[1])
    u = max(means)+shift_radius
    g = F(36)-shift_radius
    gap = g-u
    if gap <= 0:
        raise ValueError("strict outer cluster isolation required")
    residual_squared = sum(variances, F(0))
    leakage = residual_squared/gap**2
    error = 2*prior.sqrt_up(2*leakage, bits)
    slope = sum(slopes, F(0))
    return {
        "rank": 2,
        "trial_vectors_in_distinct_orthogonal_summands": True,
        "trial_compression_uniform_upper": u,
        "third_eigenvalue_uniform_lower": g,
        "outer_gap_lower": gap,
        "residual_Hilbert_Schmidt_squared_upper": residual_squared,
        "outside_cluster_trial_mass_upper": leakage,
        "trial_trace_position": slope,
        "trace_response_error_upper": error,
        "d_unit_cluster_sum_d_unit_potential_interval":
            enclosing_interval(max(F(0), slope-error), min(F(2), slope+error)),
        "inner_gap_assumed": False,
    }


def shifted_heat(square, shift, ell, heat, bits, terms):
    rows, low_sum, high_sum = [], F(0), F(0)
    first = None
    for item in square["heat"]["prefix"]:
        low, high = [F(x)+shift/ell**2 for x in item["square_interval"]]
        if low <= 0:
            raise ValueError("positive shifted scalar square required")
        elo = prior.exp_minus_interval(heat*high, bits)[0]
        ehi = prior.exp_minus_interval(heat*low, bits)[1]
        rows.append({"index": item["index"], "physical_square_interval": [low, high],
                     "heat_term_interval": [elo, ehi]})
        low_sum += elo
        high_sum += ehi
        if first is None:
            first = elo, ehi
    q = 9*heat/ell**2
    exponent = heat*(9*(terms+1)**2+shift)/ell**2
    numerator = prior.exp_minus_interval(exponent, bits)[1]
    ratio = prior.exp_minus_interval(q*(2*terms+3), bits)[1]
    if ratio >= 1:
        raise ValueError("positive rounded shifted heat-tail denominator required")
    tail = numerator/(1-ratio)
    dlo, dhi = map(F, square["response"]["d_unit_ground_d_unit_potential_interval"])
    derivative_sum_lo = dlo*first[0]
    derivative_sum_hi = dhi*first[1]+high_sum-first[1]+tail
    return {
        "kind": square["kind"], "unit_shift": shift, "prefix": rows,
        "trace_interval": [low_sum, high_sum+tail],
        "omitted_tail_upper": tail, "tail_geometric_ratio_upper": ratio,
        "d_trace_d_unit_potential_interval":
            [-heat/ell**2*derivative_sum_hi, -heat/ell**2*derivative_sum_lo],
        "omitted_derivative_tail_absolute_upper": heat/ell**2*tail,
    }


def analysis(spec):
    if type(spec) is not dict or set(spec) != prior.prior.TOP_KEYS:
        raise ValueError("exact literal isolated-cluster fields required")
    if (type(spec["schema"]) is not str or spec["schema"] != SCHEMA
            or type(spec["receiver"]) is not str or spec["receiver"] != RECEIVER):
        raise ValueError("literal isolated-cluster schema and receiver required")
    req = spec["request"]
    if (type(req) is not dict or set(req) != REQUEST_KEYS
            or type(req["kind"]) is not str or req["kind"] != KIND):
        raise ValueError("exact named isolated-cluster request required")
    shift = prior.prior.rational(req["shift"])
    shift_radius = prior.prior.positive(req["shift_radius"])
    if abs(shift) > shift_radius or shift_radius >= 9:
        raise ValueError("shift must lie in its positive square window of radius less than 9")
    inherited = deepcopy(spec)
    inherited["schema"], inherited["receiver"] = prior.SCHEMA, prior.RECEIVER
    inherited["request"] = {key: deepcopy(req[key]) for key in prior.REQUEST_KEYS}
    inherited["request"]["kind"] = prior.KIND
    packet = prior.analysis(inherited)  # Revalidates arrows, fields, domain and trace.
    ell, heat, radius = [prior.prior.positive(req[k]) for k in
                         ("length", "heat_time", "response_radius")]
    bits = prior.bounded_integer(req["precision_bits"], 8, 24)
    terms = prior.bounded_integer(req["heat_terms"], 1, 32)
    alo, ahi = map(F, packet["unit_potential_interval"])
    scalars = packet["scalar_squares"]
    witnesses = [x["trial_witnesses"][x["response"]["witness_index"]] for x in scalars]
    block = cluster_residual(witnesses, alo-radius, ahi+radius, shift_radius, bits)
    gap = block["outer_gap_lower"]
    ground = [list(map(F, x["unit_ground_interval"])) for x in scalars]
    slopes = [list(map(F, x["response"]["d_unit_ground_d_unit_potential_interval"]))
              for x in scalars]
    exact_sum = [sum((x[i] for x in ground), F(0)) for i in (0, 1)]
    split_response = [sum((x[i] for x in slopes), F(0)) for i in (0, 1)]
    response = enclosing_interval(
        max(split_response[0], block["d_unit_cluster_sum_d_unit_potential_interval"][0]),
        min(split_response[1], block["d_unit_cluster_sum_d_unit_potential_interval"][1]))
    crossing = [(ground[1][0]-ground[0][1])/2,
                (ground[1][1]-ground[0][0])/2]
    heat_packets = [shifted_heat(scalars[0], shift, ell, heat, bits, terms),
                    shifted_heat(scalars[1], -shift, ell, heat, bits, terms)]
    m = packet["coefficient_fibre_complex_dimension"]
    trace = [m*sum((x["trace_interval"][i] for x in heat_packets), F(0)) for i in (0, 1)]
    heat_response = [m*sum((x["d_trace_d_unit_potential_interval"][i] for x in heat_packets), F(0))
                     for i in (0, 1)]
    return prior.encode({
        "schema": "ActualIsolatedClusterCertificate-v1", "input": deepcopy(spec),
        "unit_potential_interval": [alo, ahi],
        "uniform_unit_potential_window": [alo-radius, ahi+radius],
        "unit_shift_window": [-shift_radius, shift_radius],
        "actual_domain": "Dom(A_s) direct-sum Dom(A_o), unchanged by bounded shifts/potential",
        "inherited_scalar_certificates": scalars,
        "cluster": {
            "rank_before_coefficient_fibre": 2,
            "rank_after_coefficient_fibre": 2*m,
            "all_sum_response_and_projector_bounds_before_coefficient_fibre": True,
            "positive_spectrum_uniform_lower": (9-shift_radius)/ell**2,
            "block_residual": block,
            "unit_sum_interval": exact_sum,
            "physical_sum_interval_before_coefficient_fibre": [x/ell**2 for x in exact_sum],
            "split_scalar_response_interval": split_response,
            "d_unit_sum_d_unit_potential_interval": response,
            "physical_d_sum_d_kappa_interval_before_coefficient_fibre": [ell**2*x for x in response],
            "d_unit_sum_d_shift": F(0),
            "uniform_second_response_interval": [-1/gap, F(0)],
            "unit_Taylor_remainder_coefficient": 1/(2*gap),
            "physical_Taylor_remainder_coefficient": 1/(2*gap*ell**2),
            "Taylor_rule": "-coefficient*delta^2 <= S(a+delta)-S(a)-delta*S'(a) <= 0, |delta|<=response_radius",
            "projector_d_unit_potential_Hilbert_Schmidt_norm_upper": 1/gap,
            "trace_response_is_exact_eigencluster_not_trial_derivative": True,
            "approximate_trial_trace_used_only_with_residual_bound": True,
        },
        "internal_crossing": {
            "exact_location_rule": "b_star=(mu_regular_1(a)-mu_singular_1(a))/2",
            "certified_location_interval": crossing,
            "entire_enclosure_inside_shift_window":
                -shift_radius < crossing[0] <= crossing[1] < shift_radius,
            "eigenvalue_difference_rule": "mu_singular_1+b-(mu_regular_1-b)=2*(b-b_star)",
            "cluster_projection_analytic_through_crossing": True,
            "global_analytic_ordered_individual_eigenvectors_claimed": False,
        },
        "heat_scalar_packets": heat_packets,
        "block_square_heat_trace_interval": trace,
        "block_heat_d_unit_potential_interval": heat_response,
        "block_heat_omitted_tail_upper": m*sum((x["omitted_tail_upper"] for x in heat_packets), F(0)),
        "block_heat_derivative_omitted_tail_absolute_upper":
            m*sum((x["omitted_derivative_tail_absolute_upper"] for x in heat_packets), F(0)),
        "coefficient_fibre_complex_dimension": m,
        "coefficient_projection_normalized_trace": packet["coefficient_projection_normalized_trace"],
        "coefficient_trace_used_as_spatial_multiplicity": False,
        "heat_quantity": "ordinary complex-Hilbert trace exp(-h*ell^-2*(A_s+b direct-sum A_o-b)) tensor pM_N(C)",
        "original_selected_Dirac_heat_at_shift_zero":
            [F(m)+2*x for x in trace] if shift == 0 else None,
        "shifted_receiver_claimed_to_be_original_Dirac_square": False,
        "new_selfadjoint_extension_selected": False,
        "inner_cluster_gap_required": False,
        "native_lattice_action_supplied": False,
        "solid_or_perfectoid_adapter_supplied": False,
        "floating_point_roots_or_quadrature_used": False,
        "authority": "written common-actual-domain cluster proof plus exact bounded witnesses; not kernel-checked analysis",
        "automatic_promotions": 0,
    })


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory325-blind-analysis.md", "theory324-rdic.md", "theory325-rdic.md",
             "apoly/theory324_rdic.py", "apoly/theory325_rdic.py", "apoly/test_theory325_rdic.py"]
    shifted = fixture()
    shifted["request"]["shift"] = "-3"
    return {"schema": "Theory325RDICCertificate-v1",
            "baseline": "c9a958f1e9db27dd32656d8d73c841dfdacd670d",
            "cases": [analysis(fixture()), analysis(shifted)],
            "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()}
                            for p in paths],
            "two_cases_are_one_mathematical_family": True,
            "Lie_and_condensed_hard_obligations_changed": False,
            "corpus_read": False, "external_theorems_transferred": False,
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
