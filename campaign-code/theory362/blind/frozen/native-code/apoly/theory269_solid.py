"""Exact finite shadows of Theory269's upper-unbounded solid-tower proofs.

No solid-category evaluator is implemented. Closed symbolic-family receipts
refer to all-index proofs; finite samples never establish an infinite guard.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "33ab367f6ba307a31ec868f85157ea780819ee3c"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
SOURCE_SHA256 = "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c"
PINS = {
    "theory266-solid.md": "c2c1ac8dcc96584a27f546b0426e9ed3925b636255c88aad16dd1366f793dca7",
    "theory267-solid.md": "5798ae5dbdd5a20fa398ce051f99892d2997681851a179eee9ae7ac09e8bb562",
    "theory268-solid.md": "20d230fe3002ce1c866f231c64b35d484cdc6e99a02ecab34965852e0ea25ac6",
    "theory268-solid.json": "d055f1f489c09f8d54d257268630c5b4e86a407ecafb8c6a43a5dce092170b93",
    "theory268-solid-source-review.md": "a056456ee1a7b0da335d123f91fefed97c0088f62fb8420f4c2a3c82a2c7450f",
    "theory268-solid-independent-review.md": "2d35064b3aab98eb3871c618d7b5844a2fc7bef5370b3d269bc448542c0dd61c",
    "atlas-deltas/theory268/atlas/manifest.json": "f8f8bf46135ad8c2f0ce0a9bb68cff76df894d6865b815aa298486664a7c238c",
    "atlas-deltas/theory268/grammar-manifest.json": "c853d36705067e07949c06e0b5f79f54717bf239711d906c1035d8ba1a32566f",
    "theory269-blind-halo.md": "d618449918e70d1acd3ae61b9370ef79eeb4bf807f01c03e6d5ed35a75f70c06",
    "theory269-blind-halo.json": "5aa882a90ba09999ae032d4b840f051e532ec52462adce1c77f0431487850606",
}


def integer(value, name, minimum=0, maximum=256):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name}: exact integer in [{minimum}, {maximum}] required")
    return value


def matrix(value):
    """Validate a nonempty square matrix; floats, bools and coercion fail."""
    if type(value) not in (list, tuple) or not 1 <= len(value) <= 128:
        raise ValueError("a square exact matrix of size 1..128 is required")
    n = len(value)
    rows = []
    for row in value:
        if type(row) not in (list, tuple) or len(row) != n:
            raise ValueError("matrix must be square")
        if any(type(x) not in (int, Fraction) for x in row):
            raise ValueError("only literal integers or Fractions are exact coefficients")
        rows.append(tuple(Fraction(x) for x in row))
    return tuple(rows)


def identity(size):
    integer(size, "size", 1, 128)
    return tuple(tuple(Fraction(i == j) for j in range(size)) for i in range(size))


def zero(size):
    integer(size, "size", 1, 128)
    return tuple((Fraction(0),)*size for _ in range(size))


def add(left, right, sign=1):
    left, right = matrix(left), matrix(right)
    if type(sign) is not int or sign not in (-1, 1) or len(left) != len(right):
        raise ValueError("equal dimensions and a literal sign +1 or -1 required")
    return tuple(tuple(x + sign*y for x, y in zip(a, b))
                 for a, b in zip(left, right))


def multiply(left, right):
    left, right = matrix(left), matrix(right)
    if len(left) != len(right):
        raise ValueError("equal dimensions required")
    columns = tuple(zip(*right))
    return tuple(tuple(sum((a*b for a, b in zip(row, col)), Fraction(0))
                       for col in columns) for row in left)


def power(value, exponent):
    value = matrix(value)
    integer(exponent, "exponent", 0, 256)
    result = identity(len(value))
    while exponent:
        if exponent & 1:
            result = multiply(result, value)
        exponent //= 2
        if exponent:
            value = multiply(value, value)
    return result


def rank(value):
    rows = [list(row) for row in matrix(value)]
    pivot_row = 0
    for col in range(len(rows)):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][col]
        rows[pivot_row] = [x/scale for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row:
                scale = rows[i][col]
                rows[i] = [x-scale*y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def jordan(size):
    integer(size, "Jordan block size", 1, 32)
    return tuple(tuple(Fraction(j == i+1) for j in range(size))
                 for i in range(size))


def periodic_shift(block, period):
    """S on periodic time coordinates, so truncation cannot kill an identity bond."""
    block = matrix(block)
    integer(period, "period", 1, 8)
    size = len(block)
    integer(size*period, "total matrix size", 1, 64)
    answer = [[Fraction(0)]*(size*period) for _ in range(size*period)]
    for time in range(period):
        next_time = (time+1) % period
        for i in range(size):
            for j in range(size):
                answer[time*size+i][next_time*size+j] = block[i][j]
    return tuple(tuple(row) for row in answer)


def roos_fiber_shadow(shift):
    """Only a finite rational degree-zero F, not an arbitrary solid F."""
    shift = matrix(shift)
    n = len(shift)
    roos = add(identity(n), shift, -1)
    image_rank = rank(roos)
    return {
        "receiver": "finite rational shadow F=Q^n in cohomological degree zero",
        "dimension_F": n,
        "rank_1_minus_shift": image_rank,
        "H0_fiber_kernel_dimension": n-image_rank,
        "H1_fiber_cokernel_dimension": n-image_rank,
        "fiber_vanishes": image_rank == n,
        "solid_outer_defect_evaluated": False,
    }


def nilpotent_roos_shadow(size, period=3):
    block = jordan(size)
    shift = periodic_shift(block, period)
    n = len(shift)
    if power(block, size) != zero(size) or power(block, size-1) == zero(size):
        raise AssertionError("Jordan nilpotence or minimality failed")
    if power(shift, size) != zero(n):
        raise AssertionError("periodic shift inherited wrong exponent")
    inverse = zero(n)
    term = identity(n)
    for _ in range(size):
        inverse = add(inverse, term)
        term = multiply(term, shift)
    roos = add(identity(n), shift, -1)
    left = multiply(roos, inverse) == identity(n)
    right = multiply(inverse, roos) == identity(n)
    if not left or not right:
        raise AssertionError("finite geometric Roos inverse failed")
    good = roos_fiber_shadow(shift)
    hostile = roos_fiber_shadow(periodic_shift(identity(size), period))
    if not good["fiber_vanishes"] or hostile["H0_fiber_kernel_dimension"] != size:
        raise AssertionError("identity-persistence hostile not separated")
    return {
        "block_size": size, "temporal_period": period,
        "minimal_nilpotence_exponent": size,
        "periodic_time_not_terminal_truncation": True,
        "left_inverse": left, "right_inverse": right,
        "nilpotent_shadow": good, "identity_hostile": hostile,
        "infinite_claim_inferred": False,
    }


def lower_escape_certificate(cutoff):
    """Closed family C[-k], with the proved E support bound [-1,1]."""
    integer(cutoff, "cohomological cutoff", -100000, 100000)
    first = max(0, cutoff+1)
    return {
        "family": "positive_shift_unit_constant",
        "cutoff": cutoff,
        "all_indices_k_at_least": first,
        "input_lower_bound_at_first": first,
        "output_lower_bound_at_first": first-1,
        "output_E_amplitude_used": [-1, 1],
        "both_families_lower_escaping": True,
        "uniform_upper_bound": None,
        "arbitrary_input_Tor_amplitude_claimed": False,
        "authority": "symbolic closed family, Theorem 3; not sample inference",
    }


def no_uniform_nilpotence_witness(proposed_exponent):
    integer(proposed_exponent, "proposed exponent", 0, 100000)
    size = proposed_exponent+1
    # J_n^a sends last basis vector e_n to e_(n-a), for 0 <= a < n.
    return {
        "proposed_uniform_exponent": proposed_exponent,
        "coordinate_k": size-1,
        "block_size": size,
        "input_basis_index_one_based": size,
        "output_basis_index_one_based": size-proposed_exponent,
        "output_coefficient": 1,
        "power_is_nonzero": True,
        "all_index_formula": "J_n^a e_n = e_(n-a) for 0 <= a < n",
    }


def stage_shadow(stage):
    integer(stage, "stage", 1, 100000)
    return {
        "stage": stage, "cohomological_amplitude": [0, stage-1],
        "persistent_C_rank": stage,
        "disappearing_U_rank": stage*(stage+1)//2,
        "largest_nilpotence_exponent_at_target": stage,
        "stage_defect_nonzero_by_proof": True,
        "stage_defect_derived_limit_zero_by_Theorem_4": True,
        "native_solid_object_computed": False,
    }


def family_guard(family):
    base = {
        "family": family, "eventual_common_upper_bound": None,
        "outer_exchange_O": "zero by receiver-local proof",
        "positive_amplitude_genuinely_unbounded": True,
        "automatic_promotions": 0,
        "finite_checks_prove_infinite_theorem": False,
    }
    if family == "positive_shift_unit_constant":
        base.update({"proof": "Theorem 3", "stage_D": "zero",
                     "derived_limit_stage_D": "zero", "limit_D": "zero"})
    elif family == "growing_nilpotent_defect":
        base.update({"proof": "Theorem 4", "stage_D": "nonzero at every stage",
                     "derived_limit_stage_D": "zero", "limit_D": "zero",
                     "uniform_nilpotence_bound": None, "actual_limit_nonzero": True})
    elif family == "one_persistent_defect_block":
        base.update({"proof": "Theorem 4 hostile control", "stage_D": "nonzero",
                     "derived_limit_stage_D": "nonzero V^(h+1)[-h]",
                     "limit_D": "nonzero V^(h+1)[-h]",
                     "all_t_power_reductions_of_defect": "zero"})
    else:
        raise ValueError("unregistered family: no inferred infinite amplitude certificate")
    return base


def verify_pins():
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("mirrored source pin changed")
    for path, expected in PINS.items():
        if sha256((ROOT/path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"frozen evidence pin changed: {path}")


def source_review():
    verify_pins()
    return {
        "schema": "Theory269SolidSourceReview-v1", "baseline_commit": BASELINE,
        "role": "fresh independent attacker and exact-source reader; advisory only",
        "automatic_promotions": 0,
        "source": {"arxiv": "2403.08472v3", "file": str(SOURCE.relative_to(ROOT.parent)),
                   "sha256": SOURCE_SHA256, "lines_read": [1, 163],
                   "entire_file_read_after_parent_blind_freeze_signal": True,
                   "mirror_modified": False},
        "blind_pins": {k: v for k, v in PINS.items() if "blind-halo" in k},
        "anchors": [
            {"lines": [15, 26], "scope": "static finite-type base, continuous symmetric-monoidal embedding; not infinite-limit preserving"},
            {"lines": [27, 34], "scope": "compact solid product generators and product tensor formula"},
            {"lines": [117, 125], "scope": "compact coefficient plus uniform upper bound; not applied to new positive-growing tower"},
            {"lines": [137, 138], "scope": "left/right complete t-structure; exact products and filtered colimits"},
            {"lines": [140, 163], "scope": "source proof retains common upper bound; no arbitrary-product extension"},
        ],
        "new_local_not_source_theorems": [
            "outer defect is fiber of induced 1-shift on product-exchange cofiber",
            "two-sided lower-escape tensor/product criterion",
            "positive-shift unit-constant tower comparison",
            "growing nilpotent nonzero stage defects have zero derived limit",
            "one persistent identity block separates outer exchange from completion comparison",
        ],
        "E_object_amplitude_proved": [-1, 1],
        "E_uniform_Tor_amplitude_inferred": False,
        "native_solid_evaluator": False, "Gamma_conservative_asserted": False,
        "hard_benchmark_discharged": False,
        "independent_mathematical_lineages": 1,
        "residual": "explicit nonzero F with noninvertible 1-s_F in fixed B/E receiver, or a proved larger vanishing guard",
    }


def build():
    verify_pins()
    return {
        "schema": "Theory269Solid-v1", "baseline_commit": BASELINE,
        "authority": "advisory receiver-local proofs conditional on pinned solid foundations",
        "automatic_promotions": 0, "inherited_pins": PINS,
        "source": source_review()["source"],
        "new_local_proofs": [
            "outer_defect_Roos_fiber_on_product_exchange_cofiber",
            "two_sided_lower_escape_product_exchange",
            "upper_unbounded_positive_shift_unit_constant_tower",
            "nonzero_stage_defects_zero_derived_limit_without_uniform_nilpotence",
            "one_persistent_block_completion_failure_with_zero_outer_defect",
        ],
        "obstruction_formula": "O(M)=fib(1-s_F:F->F), F=cofib(L prod M_i -> prod L M_i)",
        "nilpotent_controls": [nilpotent_roos_shadow(n, 3) for n in (1, 2, 5, 9)],
        "local_finiteness_controls": [lower_escape_certificate(q) for q in (-2, 0, 1, 17, 1000)],
        "nonuniform_nilpotence_witnesses": [no_uniform_nilpotence_witness(n) for n in (0, 1, 7, 31, 1000)],
        "stage_controls": [stage_shadow(m) for m in (1, 2, 8, 32)],
        "families": [family_guard(f) for f in ("positive_shift_unit_constant",
                    "growing_nilpotent_defect", "one_persistent_defect_block")],
        "finite_Roos_shadows": [roos_fiber_shadow(a) for a in
                                (((1, 1), (0, 1)), ((2, 0), (0, 3)),
                                 ((1, 0), (0, 2)), ((Fraction(1, 2), 0), (0, -1)))],
        "guards": [
            "fixed S=Mod_Bsolid, B=Z[t,(1+t)^-1], countable derived outer towers",
            "both N_k and E tensor N_k lower-escaping for Theorem 3",
            "E itself has finite amplitude; arbitrary Tor amplitude not inferred",
            "literal block-diagonal integer bonds and exact coordinate splitting for Theorem 4",
            "nilpotence indices may depend on coordinate; no global bound required",
            "unit-constant C coefficients and nonzero prime-localized defect V inherited with source guards",
            "exact matrix arithmetic only; finite periodic shadows not infinite solid products",
        ],
        "unresolved": [
            "explicit nonzero outer defect in genuinely upper-unbounded fixed B/E receiver",
            "classification beyond explicitly nilpotent defect bonds",
            "native perfectoid descent and ComparisonNerve realization",
        ],
        "native_solid_category_evaluator": False,
        "finite_checks_prove_infinite_theorem": False,
        "E_object_amplitude_implies_uniform_Tor_amplitude": False,
        "arbitrary_upper_unbounded_exchange_claimed": False,
        "nonzero_outer_defect_constructed": False,
        "Gamma_conservative_asserted": False,
        "hard_benchmark_discharged": False,
        "lean_verified": False,
        "independent_mathematical_lineages": 1,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-review", action="store_true")
    args = parser.parse_args()
    print(json.dumps(source_review() if args.source_review else build(), indent=2, sort_keys=True))
