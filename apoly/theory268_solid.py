"""Exact finite controls for Theory268's guarded outer-tower proofs.

This is not a solid-category evaluator. Symbolic-family classifications
refer to the all-index proofs in theory268-solid.md, never sampled inference.
"""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "92f9a812d3531a80878ff65ad541db0a6b7bcedf"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
SOURCE_SHA256 = "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c"
PINS = {
    "theory266-solid.md": "c2c1ac8dcc96584a27f546b0426e9ed3925b636255c88aad16dd1366f793dca7",
    "theory267-solid.md": "5798ae5dbdd5a20fa398ce051f99892d2997681851a179eee9ae7ac09e8bb562",
    "theory267-solid-source-review.md": "642a5423b5489eae33af300bf587389eb6e6cd99c387ecfc3e6c730dbb0993b8",
    "theory267-ac-solid-independent-review.md": "9467db7266821a089d3e9437d5f0e3bf2c40b1cdb86434a262538cb32cc93342",
    "atlas-deltas/theory267/atlas/manifest-v3.json": "4689a334910d348f9ab9ca461132f606cb29545a8b915d4d9f65b7443cbac86f",
    "atlas-deltas/theory267/grammar-manifest.json": "506c68cb658680b1b4a57bc4eccc8b86a9a465d860af0f0c3e16d040507d502c",
}


def natural(value, name, maximum=256, positive=False):
    if type(value) is not int or not (1 if positive else 0) <= value <= maximum:
        raise ValueError(f"{name}: exact bounded {'positive ' if positive else ''}integer required")
    return value


def rational_prime(value):
    natural(value, "prime", maximum=997, positive=True)
    if value < 2 or any(value % d == 0 for d in range(2, int(value**0.5) + 1)):
        raise ValueError("a rational prime is required")
    return value


def multiply(left, right, precision):
    natural(precision, "precision", maximum=128, positive=True)
    answer = [Fraction(0)] * precision
    for i, x in enumerate(left[:precision]):
        for j, y in enumerate(right[:precision-i]):
            answer[i+j] += x*y
    return tuple(answer)


def linear_inverse(slope, precision):
    natural(slope, "slope", maximum=256, positive=True)
    natural(precision, "precision", maximum=128, positive=True)
    # Exact geometric coefficients; no numerical approximation.
    return tuple(Fraction((-slope)**j) for j in range(precision))


def gauge_shadow(stage, precision):
    """Check h_m f_m = h_(m+1) and two-step projection coherence mod t^n."""
    natural(stage, "stage", maximum=64, positive=True)
    natural(precision, "precision", maximum=64, positive=True)
    unit = (Fraction(1),) + (Fraction(0),)*(precision-1)
    gauges = [unit]
    for m in range(1, stage+2):
        inverse = linear_inverse(m+1, precision)
        if multiply((1, m+1), inverse, precision) != unit:
            raise AssertionError("finite geometric inverse failed")
        gauges.append(multiply(gauges[-1], inverse, precision))
    h_m, h_next, h_after = gauges[stage-1:stage+2]
    f_m = linear_inverse(stage+1, precision)
    f_next = linear_inverse(stage+2, precision)
    if multiply(h_m, f_m, precision) != h_next:
        raise AssertionError("gauge square failed")
    long_bond = multiply(f_m, f_next, precision)
    if multiply(h_m, long_bond, precision) != h_after:
        raise AssertionError("long-bond gauge coherence failed")
    # Actual projection on an arbitrary deterministic nonconstant vector.
    vector = [tuple(Fraction((k+1)*(j+1)) for j in range(precision))
              for k in range(stage+2)]
    sequential = [multiply(f_m, multiply(f_next, v, precision), precision)
                  for v in vector[:stage]]
    direct = [multiply(long_bond, v, precision) for v in vector[:stage]]
    if sequential != direct:
        raise AssertionError("projection bonding coherence failed")
    return {
        "stage": stage, "precision": precision,
        "gauge_square": True, "two_step_projection_coherence": True,
        "amplitude": [-(stage-1), 0], "total_coefficient_rank": stage,
        "coefficient_denominators_in_h_m": list(range(1, stage)),
        "finite_shadow_only": True, "infinite_claim_inferred": False,
    }


def family_guard(family):
    """Closed symbolic families only; not a finite-data amplitude classifier."""
    if family == "negative_shift_unit_constant":
        return {
            "family": family, "stage_formula": "sum_{0<=k<m} C[k]",
            "uniform_upper_bound": 0, "uniform_lower_bound": None,
            "stage_comparison": "proved by perfect C construction",
            "outer_comparison": "proved by Theorem 2",
            "failure_asserted": False,
        }
    if family == "positive_shift_unit_constant":
        return {
            "family": family, "stage_formula": "sum_{0<=k<m} C[-k]",
            "uniform_upper_bound": None, "uniform_lower_bound": 0,
            "stage_comparison": "proved by perfect C construction",
            "outer_comparison": "unresolved by the bounded-above sufficient test",
            "failure_asserted": False,
        }
    if family == "prime_localized_degree_zero":
        return {
            "family": family, "stage_formula": "B[1/p]^m",
            "uniform_upper_bound": 0, "uniform_lower_bound": 0,
            "stage_comparison": "fails by rowwise denominator obstruction",
            "outer_exchange_alpha": "proved by Theorem 2",
            "outer_comparison_theta": "fails by persistent explicit stage defect",
            "failure_asserted": True,
        }
    if family == "zero_bond_prime_localized":
        return {
            "family": family, "stage_formula": "B[1/p], zero bonding maps",
            "uniform_upper_bound": 0, "uniform_lower_bound": 0,
            "stage_comparison": "fails by denominator obstruction",
            "outer_exchange_alpha": "proved by Theorem 2",
            "outer_comparison_theta": "equivalence: Roos identity fiber is zero",
            "failure_asserted": False,
        }
    raise ValueError("unregistered family: no amplitude certificate")


def exponent(family, row, degree, global_bound=3):
    natural(row, "row", maximum=100000, positive=True)
    natural(degree, "degree", maximum=100000)
    natural(global_bound, "global bound", maximum=100000)
    if family == "bounded":
        return global_bound
    if family == "row_growth":
        return row
    if family == "degree_growth":
        return degree if row == 1 else 0
    if family == "bilinear_growth":
        return row*degree
    raise ValueError("unregistered denominator array")


def denominator_witness(kind, proposed_bound, p=2):
    rational_prime(p)
    natural(proposed_bound, "proposed bound", maximum=1024)
    if kind == "global_to_rowwise":
        row, degree, family = proposed_bound+1, 0, "row_growth"
    elif kind == "rowwise_to_coefficientwise":
        row, degree, family = 1, proposed_bound+1, "degree_growth"
    else:
        raise ValueError("unknown denominator obstruction")
    needed = exponent(family, row, degree)
    residual = Fraction(p**proposed_bound, p**needed)
    if residual.denominator == 1:
        raise AssertionError("hostile coordinate unexpectedly satisfies bound")
    return {
        "kind": kind, "prime": p, "proposed_bound": proposed_bound,
        "row": row, "degree": degree, "required_exponent": needed,
        "after_clearing_proposed_bound": str(residual),
        "bound_refuted": True,
    }


def finite_window_bound(family, rows, precision, p=2, global_bound=3):
    rational_prime(p)
    natural(rows, "rows", maximum=64, positive=True)
    natural(precision, "precision", maximum=64, positive=True)
    needed = max(exponent(family, i, j, global_bound)
                 for i in range(1, rows+1) for j in range(precision))
    for i in range(1, rows+1):
        for j in range(precision):
            value = Fraction(1, p**exponent(family, i, j, global_bound))
            if (value*p**needed).denominator != 1:
                raise AssertionError("finite common denominator failed")
    return {
        "family": family, "rows": rows, "precision": precision,
        "finite_common_exponent": needed, "all_finite_coefficients_clear": True,
        "infinite_common_denominator_asserted": False,
    }


def nonconstant_witness(proposed_q_power):
    natural(proposed_q_power, "q power", maximum=100000)
    j = proposed_q_power+2
    bound = proposed_q_power+j
    if j*j <= bound:
        raise AssertionError("quadratic witness failed")
    return {
        "q": [2, -1], "proposed_q_power": proposed_q_power, "degree": j,
        "permitted_2_exponent_at_most": bound,
        "actual_2_exponent": j*j, "refutes_bound": True,
        "constant_prime_uniform_bound_misapplied": False,
    }


def omitted_unit_factor(indices):
    if type(indices) not in (list, tuple) or len(indices) > 128:
        raise ValueError("a finite list/tuple of denominator indices is required")
    for index in indices:
        natural(index, "denominator index", maximum=100000, positive=True)
    omitted = max(indices, default=0)+1
    # For q_i=1+(i+1)t, equal constant terms force any associates to be equal.
    # No q_i equals 1+t. The all-index UFD proof lives in the Markdown packet.
    return {
        "denominator_indices": list(indices), "omitted_index": omitted,
        "omitted_slope": omitted+1, "missing_factor": omitted not in indices,
        "finite_factor_receipt_not_UFD_formalization": True,
    }


def build():
    actual = sha256(SOURCE.read_bytes()).hexdigest()
    if actual != SOURCE_SHA256:
        raise ValueError("source pin changed")
    for path, expected in PINS.items():
        if sha256((ROOT/path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"inherited evidence pin changed: {path}")
    return {
        "schema": "Theory268Solid-v1", "baseline_commit": BASELINE,
        "automatic_promotions": 0,
        "authority": "advisory receiver-local proofs conditional on pinned foundations",
        "source": {"path": str(SOURCE.relative_to(ROOT.parent)), "sha256": actual,
                   "entire_file_read_after_blind_freeze": True, "mirror_modified": False},
        "inherited_pins": PINS,
        "new_local_proofs": [
            "outer_exchange_defect_E_local_and_t_invertible",
            "natural_outer_defect_triangle",
            "eventually_uniformly_upper_bounded_outer_exchange",
            "outer_comparison_iff_derived_limit_stage_defects_zero_under_bound",
            "noncompact_infinite_coefficient_growing_negative_amplitude_tower",
            "global_rowwise_coefficientwise_denominator_strict_inclusions",
            "unit_constant_product_localization_defect_nonzero_but_E_acyclic",
        ],
        "gauge_controls": [gauge_shadow(m, 17) for m in (1, 2, 5, 12)],
        "family_guards": [family_guard(f) for f in
                         ("negative_shift_unit_constant", "positive_shift_unit_constant",
                          "prime_localized_degree_zero", "zero_bond_prime_localized")],
        "denominator_hostiles": [denominator_witness(kind, e, p)
                                for kind in ("global_to_rowwise", "rowwise_to_coefficientwise")
                                for p in (2, 3) for e in (0, 1, 7, 31)],
        "finite_window_controls": [finite_window_bound(f, 9, 13) for f in
                                  ("bounded", "row_growth", "degree_growth", "bilinear_growth")],
        "nonconstant_hostiles": [nonconstant_witness(e) for e in (0, 1, 7, 31, 1000)],
        "omitted_factors": [omitted_unit_factor(v) for v in ([], [1, 2, 3], [2, 9, 27])],
        "guards": [
            "fixed solid B receiver, B=Z[t,(1+t)^-1]",
            "countable outer inverse tower; actual derived limits",
            "E compact imported from Theory266",
            "eventual common cohomological upper bound for source product lemma",
            "perfect C-stage comparison requires unit-constant polynomial generators",
            "no common lower bound or stage compactness required",
            "Gamma detects failures only; positive equivalences constructed in S",
            "absence of upper-bound certificate is abstention, not nonexistence",
        ],
        "unresolved": [
            "outer defect for genuinely upper-unbounded towers",
            "native perfectoid descent and ComparisonNerve realization",
            "classification of towers with nonzero stage defects and zero derived limit",
        ],
        "native_solid_category_evaluator": False,
        "infinite_theorem_inferred_from_finite_checks": False,
        "E_compact_implies_unrestricted_limit_exchange": False,
        "Gamma_conservative_asserted": False,
        "upper_bound_claimed_necessary": False,
        "hard_benchmark_discharged": False,
        "lean_verified": False,
        "independent_mathematical_families_for_training": 1,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
