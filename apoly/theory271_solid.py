"""Exact shadows for Theory271's convergent cellular-envelope proof.

No native solid objects, attaching maps, presentation certificates, or infinite
category are evaluated. The closed arithmetic schedule is proved in the text.
"""

from dataclasses import dataclass
import json


def integer(value, name="integer"):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an exact integer")
    return value


def natural(value, name="nonnegative integer"):
    value = integer(value, name)
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def interval(value):
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise ValueError("a pair of integer cohomological bounds is required")
    lower, upper = (integer(x, "bound") for x in value)
    if lower > upper:
        raise ValueError("reversed cohomological interval")
    return lower, upper


def cofiber_window(source, target):
    """Cofib(U -> V): H^r receives H^r(V) and H^{r+1}(U)."""
    sl, su = interval(source)
    tl, tu = interval(target)
    return min(sl - 1, tl), max(su - 1, tu)


def shift_window(window, cohomological_shift):
    """The support of X[k] is the support of X minus k."""
    lower, upper = interval(window)
    cohomological_shift = integer(cohomological_shift, "shift")
    return lower - cohomological_shift, upper - cohomological_shift


def cell_windows(depth, placement):
    depth = natural(depth, "presentation depth")
    placement = integer(placement, "cell placement")
    return {
        "input": shift_window((-depth, 0), -placement),
        "output": shift_window((-depth - 1, 1), -placement),
        "membership_or_native_map_verified": False,
    }


@dataclass(frozen=True)
class PolynomialDepthAffineGap:
    """d(n) has nonnegative integer coefficients; s(n)=d(n)+g*n+h.

    Validation is arithmetic, not validation of cell presentations. The strict
    condition g>0 proves both lower endpoints tend to infinity for all n>=0.
    """

    depth_coefficients: tuple
    gap_slope: int
    gap_intercept: int

    def __post_init__(self):
        if not isinstance(self.depth_coefficients, tuple) or not self.depth_coefficients:
            raise ValueError("nonempty tuple of polynomial coefficients required")
        for coefficient in self.depth_coefficients:
            natural(coefficient, "depth coefficient")
        if integer(self.gap_slope, "gap slope") <= 0:
            raise ValueError("strictly positive gap slope required; otherwise abstain")
        integer(self.gap_intercept, "gap intercept")

    def at(self, n):
        n = natural(n, "stage")
        depth = 0
        for coefficient in reversed(self.depth_coefficients):
            depth = depth * n + coefficient
        gap = self.gap_slope * n + self.gap_intercept
        return depth, depth + gap

    def stabilization_stage(self, degree):
        """For every n>=N, both cells have zero H^(r-1) and H^r.

        Output lower bound is g*n+h-1; requiring it >=r+1 suffices.
        This is an exact all-index inequality, not a finite sample.
        """
        degree = integer(degree, "observed degree")
        numerator = degree + 2 - self.gap_intercept
        return max(0, -((-numerator) // self.gap_slope))


def stage_depths(initial_depth, cell_depths):
    result = [natural(initial_depth, "initial depth")]
    for depth in cell_depths:
        result.append(max(result[-1], natural(depth, "cell depth")) + 1)
    return tuple(result)


def formal_dual_support(first_degree, last_degree):
    """D(sum_q P^q[-q]) has P-duals shifted by [q], hence degrees -q.

    This checks finite degree bookkeeping, not existence/compactness of D.
    """
    first_degree, last_degree = interval((first_degree, last_degree))
    return -last_degree, -first_degree


def dual_syzygy_depths(global_dimension_bound):
    """Reverse dual fiber reconstruction from formal terminal depth zero.

    This is arithmetic for a SUPPLIED finite resolution, not a test of a
    ring's global dimension or the synthetic dual embedding.
    """
    bound = natural(global_dimension_bound, "supplied global dimension bound")
    result = [0]
    for _ in range(bound):
        result.append(max(0, result[-1]) + 1)
    return tuple(result)


def independent_stage_choice(thresholds):
    """Finite shadow of independently indexed filtered choices, not AB6."""
    if not isinstance(thresholds, (tuple, list)):
        raise ValueError("a finite threshold sequence is required")
    choices = tuple(natural(n, "coordinate threshold") for n in thresholds)
    return {"independent_choice": choices,
            "smallest_diagonal_choice_for_this_finite_set": max(choices, default=0),
            "finite_max_extends_to_infinite_index_sets": False}


def convergence_guard(*, uniform_over_family, actual_cells_supplied,
                      input_tail_proved, output_tail_proved,
                      finite_stage_exchange_proved):
    guards = (uniform_over_family, actual_cells_supplied, input_tail_proved,
              output_tail_proved, finite_stage_exchange_proved)
    if any(type(flag) is not bool for flag in guards):
        raise ValueError("guard declarations must be Boolean")
    return {
        "decision": "conditional proof applies" if all(guards) else "abstain",
        "scope": "cellular alternate proof only; not the post-source all-object theorem",
        "guards_mathematically_validated_by_code": False,
        "outer_defect": "zero under all supplied theorem hypotheses" if all(guards) else "undecided",
        "completion_defect": "not decided by outer exchange",
        "nonmembership_in_finite_envelope_inferred": False,
        "automatic_promotions": 0,
    }


def diagonal_births(stage, index_count):
    """Finite view only of the all-index hostile X_i^n=B iff i<n."""
    stage = natural(stage, "stage")
    index_count = natural(index_count, "index count")
    return tuple(i < stage for i in range(index_count))


def deceptive_gap(stage, last_good_stage):
    stage = natural(stage, "stage")
    last_good_stage = natural(last_good_stage, "last good stage")
    return stage + 4 if stage <= last_good_stage else 0


def build():
    schedule = PolynomialDepthAffineGap((0, 1, 1), 1, 4)
    control_degrees = (-1000, -1, 0, 1, 17, 1000)
    return {
        "schema": "Theory271SolidFiniteShadows-v1",
        "closed_schedule": {
            "depth_coefficients_low_to_high": schedule.depth_coefficients,
            "gap_slope": schedule.gap_slope,
            "gap_intercept": schedule.gap_intercept,
            "samples": [dict(stage=n, depth=schedule.at(n)[0],
                             placement=schedule.at(n)[1],
                             **cell_windows(*schedule.at(n)))
                        for n in (0, 1, 2, 10, 1000)],
            "all_index_authority": "exact affine inequality plus proof in Section 4, not samples",
        },
        "stabilization": [
            {"degree": r, "first_sufficient_stage": schedule.stabilization_stage(r),
             "output_lower_bound_at_that_stage":
             cell_windows(*schedule.at(schedule.stabilization_stage(r)))["output"][0]}
            for r in control_degrees
        ],
        "stage_depth_prefix": stage_depths(0, [schedule.at(n)[0] for n in range(8)]),
        "diagonal_hostile": {
            "proof": "Section 7: sum B to product B misses all-ones sequence",
            "individual_stabilization_does_not_imply_uniform_stabilization": True,
            "ordinary_product_exchange_still_holds": True,
            "outer_defect_counterexample_claimed": False,
        },
        "finite_prefix_hostile": {
            "last_good_stage": 17,
            "first_bad_stage_gap": deceptive_gap(18, 17),
            "prefix_proves_tail": False,
        },
        "missing_output_guard": convergence_guard(
            uniform_over_family=True, actual_cells_supplied=True,
            input_tail_proved=True, output_tail_proved=False,
            finite_stage_exchange_proved=True),
        "all_object_proof_controls": {
            "dual_depth_reconstruction_for_supplied_global_dimension_two": dual_syzygy_depths(2),
            "varying_finite_formal_dual_supports": [
                {"input": (a, b), "dual": formal_dual_support(a, b)}
                for a, b in ((-1000, -999), (0, 0), (2, 10**12))],
            "independent_indices_shadow": independent_stage_choice((0, 2, 17, 1000)),
            "all_object_theorem_authority": "source-conditioned manual proof, not these controls",
            "source_statements_verified_by_this_code": False,
            "dualizability_inferred": False,
        },
        "native_solid_category_evaluator": False,
        "solid_Tor_amplitude_inferred": False,
        "nonzero_outer_defect_constructed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
