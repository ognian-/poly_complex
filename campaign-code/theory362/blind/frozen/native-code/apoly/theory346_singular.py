"""Bounded exact receipts for the flat Kummer orbifold and scalar perforations.

The analytic authority is the written proof in theory346-singular.md.  This
module enumerates invariant Fourier shells and supplies outward heat/capacity
and min--max bounds.  It constructs neither a smooth resolution metric nor an
entropy-controlled approximation and cannot promote a conditional comparison.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
import json
import re


SCHEMA = "Theory346SingularInput-v1"
INPUT_SORT = SCHEMA
OUTPUT_SORT = "NativeFlatKummerCapacitySpectralComparison"
RECEIVER = "flat-four-torus-minus-identity-orbifold"
TOP_KEYS = {"schema", "receiver", "metric", "quotient", "coefficient", "request"}
SOURCE_PIN = {
    "paper": "2609.28986v1",
    "path": "../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex",
    "sha256": "00c6519ceffd695c66571a952c9a8500b592aff3d99bbafc83619f38d4d6a601",
    "anchors": [[435, 481], [789, 839], [895, 943], [987, 993], [1038, 1221],
                [1492, 1529], [1570, 1758]],
}


def rational(value, positive=False):
    if (type(value) is not str or len(value) > 80 or
            re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", value) is None):
        raise ValueError("canonical bounded rational string required")
    result = F(value)
    if str(result) != value or max(abs(result.numerator).bit_length(),
                                   result.denominator.bit_length()) > 128:
        raise ValueError("canonical bounded rational string required")
    if positive and result <= 0:
        raise ValueError("strictly positive rational required")
    return result


def integer(value, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("bounded literal integer required")
    return value


def literal_object(value, keys):
    if type(value) is not dict or set(value) != set(keys):
        raise ValueError("exact named literal fields required")


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def fixture():
    return {
        "schema": SCHEMA,
        "receiver": RECEIVER,
        "metric": {"kind": "flat-homothety", "real_dimension": 4,
                   "complex_dimension": 2, "length": "1", "comparison_length": "2"},
        "quotient": {"action": "minus-identity", "fixed_points": 16},
        "coefficient": {"kind": "ordinary-complex", "dimension": 1},
        "request": {"kind": "invariant-spectrum-and-scalar-perforation",
                    "shell_cap": 4, "heat_time": "1/8", "precision_bits": 20,
                    "cutoff_radius": "1/128"},
    }


def invariant_shells(cap):
    """One actual integer representative of each nonzero k <-> -k orbit."""
    integer(cap, 1, 32)
    bound = isqrt(cap)
    rows = {n: [] for n in range(1, cap + 1)}
    for k in product(range(-bound, bound + 1), repeat=4):
        norm = sum(x*x for x in k)
        if 0 < norm <= cap and next(x for x in k if x) > 0:
            rows[norm].append(list(k))
    return [{"norm_squared": n, "orbit_count": len(rows[n]),
             "representatives": rows[n]} for n in rows if rows[n]]


def _round_down(value, bits):
    scale = 1 << bits
    return F(value.numerator * scale // value.denominator, scale)


def _round_up(value, bits):
    scale = 1 << bits
    return F(-(-value.numerator * scale // value.denominator), scale)


def exp_minus_interval(value, bits):
    """Alternating-series bounds, range reduction and outward dyadic squaring."""
    if value < 0:
        raise ValueError("nonnegative exponential argument required")
    integer(bits, 8, 24)
    if value == 0:
        return F(1), F(1)
    if value >= bits:  # e > 2, so exp(-value) < 2^(-bits).
        return F(0), F(1, 1 << bits)
    y, squarings = value, 0
    while y > 1:
        y /= 2
        squarings += 1
    term, total, low, high = F(1), F(1), F(0), F(1)
    internal = bits + squarings + 4
    for n in range(1, 100):
        term *= y / n
        total += term if n % 2 == 0 else -term
        if n % 2:
            low = total
        else:
            high = total
        if n % 2 == 0 and high-low <= F(1, 1 << internal):
            break
    else:
        raise ValueError("bounded exponential series budget exceeded")
    low, high = _round_down(low, internal), _round_up(high, internal)
    for _ in range(squarings):
        low = _round_down(low*low, internal)
        high = _round_up(high*high, internal)
    return max(F(0), _round_down(low, bits)), min(F(1), _round_up(high, bits))


def heat_certificate(shells, length, heat, bits, multiplicity):
    # 3 < pi < 4; all eigenvalue assertions retain their exact pi^2 coefficient.
    qlo, qhi = 36*heat/length**2, 64*heat/length**2
    prefix_low, prefix_high = F(0), F(0)
    for row in shells:
        n, count = row["norm_squared"], row["orbit_count"]
        prefix_low += count*exp_minus_interval(qhi*n, bits)[0]
        prefix_high += count*exp_minus_interval(qlo*n, bits)[1]
    # Outside the norm-squared prefix, at least one coordinate exceeds K.
    cap = shells[-1]["norm_squared"]
    k = isqrt(cap//4)
    ratio = exp_minus_interval(qlo*(2*k+3), bits)[1]
    theta_ratio = exp_minus_interval(3*qlo, bits)[1]
    if max(ratio, theta_ratio) >= 1:
        raise ValueError("positive rounded heat-tail denominator required")
    one_dim_tail = 2*exp_minus_interval(qlo*(k+1)**2, bits)[1]/(1-ratio)
    theta_upper = 1+2*exp_minus_interval(qlo, bits)[1]/(1-theta_ratio)
    # 4-coordinate union bound, then divide by 2 for nonzero sign orbits.
    orbit_tail = 2*one_dim_tail*theta_upper**3
    rows = []
    for degree in range(5):
        dimension = comb(4, degree)
        zero = dimension*multiplicity if degree % 2 == 0 else 0
        factor = dimension*multiplicity
        rows.append({"degree": degree, "ordinary_zero_mass": zero,
                     "trace_interval": [zero+factor*prefix_low,
                                        zero+factor*(prefix_high+orbit_tail)],
                     "omitted_tail_upper": factor*orbit_tail})
    return {"time": heat, "ordinary_form_traces": rows,
            "total_trace_interval": [sum(r["trace_interval"][i] for r in rows)
                                      for i in (0, 1)],
            "tail_cube_radius": k, "one_dimensional_tail_upper": one_dim_tail,
            "theta_upper": theta_upper, "sign_orbit_tail_upper": orbit_tail,
            "geometric_ratios_upper": [ratio, theta_ratio],
            "exact_trace_identity": "H_q(h)=C(4,q)*(Theta(4*pi^2*h/L^2)^4+(-1)^q)/2",
            "coefficient_multiplier": multiplicity,
            "finite_prefix_is_full_trace": False}


def capacity_and_perforation(shells, length, radius):
    if not 0 < radius <= length/16:
        raise ValueError("disjoint native cutoff radius at most length/16 required")
    volume = length**4/2
    removed_mass = 1024*radius**4  # 64*pi^2*radius^4, using pi^2 < 16.
    cutoff_energy = 4096*radius**2  # 256*pi^2*radius^2.
    scalar_dimension = 1+sum(s["orbit_count"] for s in shells)
    gram_loss = 4*scalar_dimension*removed_mass/length**4
    if gram_loss >= 1:
        raise ValueError("strict finite trial Gram lower bound required")
    alpha = radius/length
    norm_lower = volume-removed_mass
    if norm_lower <= 0:
        raise ValueError("strict cutoff norm lower bound required")
    energy_error = (1+1/alpha)*4*scalar_dimension*cutoff_energy/length**4
    max_n = shells[-1]["norm_squared"]
    return {
        "radius": radius, "quotient_volume": volume,
        "support_measure_pi_squared_coefficient_upper": 64*radius**4,
        "cutoff_energy_pi_squared_coefficient_upper": 256*radius**2,
        "support_measure_rational_upper": removed_mass,
        "cutoff_energy_rational_upper": cutoff_energy,
        "cutoff_L2_defect_squared_upper": removed_mass,
        "scalar_Dirichlet_ground_interval": [F(0), cutoff_energy/norm_lower],
        "trial_dimension": scalar_dimension,
        "trial_Gram_eigenvalue_lower": 1-gram_loss,
        "young_parameter": alpha,
        "last_index": scalar_dimension-1,
        "last_target_eigenvalue_pi_squared_coefficient": 4*max_n/length**2,
        "perforated_last_eigenvalue_upper_pi_squared_coefficient":
            (1+alpha)*4*max_n/length**2/(1-gram_loss),
        "perforated_last_eigenvalue_upper_additive_rational": energy_error/(1-gram_loss),
        "lower_comparison": "lambda_k(perforated Dirichlet)>=lambda_k(orbifold)",
        "limit_authority": "written capacity/minmax proof; no resolution approximation",
        "full_form_perforation_complex_asserted": False,
    }


def density_hostile(alpha=F(1, 2), sizes=(2, 4, 8, 16)):
    """Auxiliary probability-density control, not a Kähler-metric counterexample."""
    if not 0 < alpha < 1:
        raise ValueError("strict concentration fraction required")
    return {"kind": "auxiliary-interval-density-concentration",
            "density": "v_j=(1-alpha)+alpha*j*1_(0,1/j)",
            "normalized_functions": "f_j=1",
            "total_L2_mass": F(1), "regular_locus_limit_L2_mass": 1-alpha,
            "lost_mass": alpha, "uniform_function_sup_bound": F(1),
            "density_L2_squared": [{"j": j, "value": 1-alpha**2+alpha**2*j}
                                    for j in sizes],
            "failed_guard": "uniform L^r density bound for r>1",
            "geometric_approximation_asserted": False}


def no_mass_loss_r2(volume_reference, density_L2, eigenfunction_sup, bits=20):
    """Conditional Holder bound for supplied constants, not a family validator."""
    if min(volume_reference, density_L2, eigenfunction_sup) < 0:
        raise ValueError("nonnegative supplied constants required")
    integer(bits, 8, 24)
    scale = 1 << bits
    numerator = volume_reference.numerator*scale*scale
    denominator = volume_reference.denominator
    root = isqrt(numerator//denominator)
    if root*root*denominator < numerator:
        root += 1
    sqrt_upper = F(root, scale)
    return {"r": 2, "reference_volume": volume_reference,
            "density_L2_bound": density_L2, "function_sup_bound": eigenfunction_sup,
            "reference_volume_sqrt_upper": sqrt_upper,
            "product_mass_upper": eigenfunction_sup**2*density_L2*sqrt_upper,
            "authority": "conditional supplied-constant Holder estimate",
            "approximation_family_validated": False}


def analysis(spec):
    literal_object(spec, TOP_KEYS)
    if spec["schema"] != SCHEMA or spec["receiver"] != RECEIVER:
        raise ValueError("named flat Kummer receiver and schema required")
    metric, quotient, coefficient, request = (spec[k] for k in
                                              ("metric", "quotient", "coefficient", "request"))
    literal_object(metric, {"kind", "real_dimension", "complex_dimension", "length", "comparison_length"})
    literal_object(quotient, {"action", "fixed_points"})
    literal_object(coefficient, {"kind", "dimension"})
    literal_object(request, {"kind", "shell_cap", "heat_time", "precision_bits", "cutoff_radius"})
    if (metric["kind"] != "flat-homothety" or type(metric["real_dimension"]) is not int
            or type(metric["complex_dimension"]) is not int
            or metric["real_dimension"] != 4 or metric["complex_dimension"] != 2
            or quotient["action"] != "minus-identity" or type(quotient["fixed_points"]) is not int
            or quotient["fixed_points"] != 16 or coefficient["kind"] != "ordinary-complex"
            or request["kind"] != "invariant-spectrum-and-scalar-perforation"):
        raise ValueError("literal dimension, action, ordinary coefficient and request guards required")
    length = rational(metric["length"], True)
    comparison_length = rational(metric["comparison_length"], True)
    multiplicity = integer(coefficient["dimension"], 1, 16)
    cap = integer(request["shell_cap"], 1, 32)
    heat = rational(request["heat_time"], True)
    bits = integer(request["precision_bits"], 8, 24)
    radius = rational(request["cutoff_radius"], True)
    shells = invariant_shells(cap)
    for row in shells:
        n = row["norm_squared"]
        row["real_positive_Laplacian_pi_squared_coefficient"] = 4*n/length**2
        row["complex_positive_Laplacian_pi_squared_coefficient"] = 2*n/length**2
        row["ordinary_scalar_multiplicity"] = row["orbit_count"]*multiplicity
        row["ordinary_q_form_multiplicities"] = [comb(4,q)*row["orbit_count"]*multiplicity
                                                  for q in range(5)]
    return encode({
        "schema": "FlatKummerCapacitySpectralCertificate-v1", "receiver": RECEIVER,
        "output_sort": OUTPUT_SORT,
        "automatic_promotions": 0, "source_pin": SOURCE_PIN,
        "metric": metric, "quotient_volume": length**4/2,
        "fixed_points": 16, "ordinary_coefficient_dimension": multiplicity,
        "chain_degrees": list(range(5)), "geometric_dimensions": {"real": 4, "complex": 2},
        "laplacian_convention": "positive real Hodge; scalar real=2*complex",
        "ordinary_harmonic_dimensions": [comb(4,q)*multiplicity if q%2 == 0 else 0
                                          for q in range(5)],
        "scalar_positive_gap_pi_squared_coefficient": 4/length**2,
        "Dirac_nonzero_frequency": "+/-2*pi*sqrt(n)/L",
        "Dirac_multiplicity_per_sign_per_shell": [{"norm_squared": s["norm_squared"],
                                                  "multiplicity": 8*s["orbit_count"]*multiplicity}
                                                 for s in shells],
        "shells": shells,
        "heat": heat_certificate(shells, length, heat, bits, multiplicity),
        "capacity_perforation": capacity_and_perforation(shells, length, radius),
        "homothety": {"eigenvalue_ratio": (length/comparison_length)**2,
                      "volume_ratio": (comparison_length/length)**4,
                      "harmonic_dimensions_unchanged": True,
                      "heat_clock_ratio": (length/comparison_length)**2},
        "density_hostile": density_hostile(),
        "full_form_resolution_hostile": {
            "degree": 2, "orbifold_harmonic_dimension": 6*multiplicity,
            "A1_resolution_harmonic_dimension": 22*multiplicity,
            "new_exceptional_two_classes": 16*multiplicity,
            "proof": "rational Mayer-Vietoris over the sixteen RP3 links",
            "resolution_metric_approximation_constructed": False,
            "scalar_spectral_convergence_promotes_full_form_convergence": False},
        "conditional_no_mass_loss_example": no_mass_loss_r2(F(1,65536), F(2), F(3), bits),
        "entropy": {"target_negative_Ricci_entropy": "0",
                    "smooth_resolution_entropy_bound_constructed": False,
                    "entropy_is_spectrum_substitute": False},
        "residual": {"id": "T346-singular-smooth-resolution-approximation",
                     "status": "missing producer",
                     "requires": ["specified smooth compact resolution and Kahler metrics",
                                  "uniform bounded potentials and L^r density, r>1",
                                  "local smooth convergence off the exceptional set",
                                  "uniform heat/eigenfunction bounds",
                                  "uniform negative Ricci entropy for the Lipschitz lane"],
                     "reopening": "supply and verify the named approximation family"},
        "authority": {"finite_receipt": "exact arithmetic and finite orbit enumeration",
                      "infinite_spectrum_capacity_limit": "written receiver-local proof",
                      "source_general_results": "source-scoped; hypotheses retained",
                      "Lean_kernel_checked": False},
    })


def receive_packet(packet):
    result = analysis(packet)
    return {"accepted": True, "analysis": {"input": deepcopy(packet), "result": result},
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(receive_packet(fixture()), sort_keys=True, indent=2))
