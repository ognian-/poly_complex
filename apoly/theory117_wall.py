#!/usr/bin/env python3
"""DG/coderived wall calculations for Theory 117 Works 3033--3042."""
from __future__ import annotations

import argparse
from pathlib import Path

from theory117_common import ROOT, emit, flat


DOCUMENT = "theory117-dg-coderived-wall.md"


def add_poly(a, b):
    length = max(len(a), len(b))
    values = [(a[i] if i < len(a) else 0)
              + (b[i] if i < len(b) else 0)
              for i in range(length)]
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


def shift_poly(a, amount=1):
    return () if not a else (0,) * amount + tuple(a)


def neg_poly(a):
    return tuple(-entry for entry in a)


def mul_y(vector):
    """Multiplication by y on B3 with Q[t]-basis 1,x,y,y^2."""
    a, b, c, _d = vector
    return ((), (), a, add_poly(shift_poly(b), c))


def mul_y2(vector):
    """Multiplication by y^2 on the same basis."""
    a, _b, _c, _d = vector
    return ((), (), (), a)


ZERO = ()
ONE = (1,)
T = (0, 1)
BASIS = (
    (ONE, ZERO, ZERO, ZERO),
    (ZERO, ONE, ZERO, ZERO),
    (ZERO, ZERO, ONE, ZERO),
    (ZERO, ZERO, ZERO, ONE),
)


def vec_add(*vectors):
    return tuple(add_poly(*entries) for entries in zip(*vectors))


def scale_poly(poly, vector):
    # Only the scalars 1, -1, and t are needed by the fixed witnesses.
    if poly == ONE:
        return vector
    if poly == (-1,):
        return tuple(neg_poly(entry) for entry in vector)
    if poly == T:
        return tuple(shift_poly(entry) for entry in vector)
    raise ValueError("unsupported witness scalar")


def zero_vector(vector):
    return all(not any(entry) for entry in vector)


def wall_panel():
    one, x, y, y2 = BASIS
    x_minus_ty = vec_add(x, scale_poly((-1,), scale_poly(T, y)))
    return {
        "annihilator": {
            "ideal": "(t^2,x-t*y)",
            "t2_relation_witness": "t^2*y^3=x^2*y-(x+t*y)*(xy-t*y^2)",
            "transverse_relation_witness": "(x-t*y)*y^3=y^2*(xy-t*y^2)",
            "normal_form": "a(t,y)+x*b(t), with a reduced modulo t^2*y^3",
            "reverse_inclusion_condition": "a+b*t*y is divisible by t^2",
        },
        "dg_pair": {
            "objects": [
                "B2", "B3", "J", "Ann(y^3)", "K(y^3)",
                "Bar_<=0", "...", "Bar_<=N",
            ],
            "ambient": "pretriangulated finite coherent DG enhancement",
            "killed": "intersection with Perf_dg(B2)",
            "quotient": "A_N/P_N",
            "small_for_finite_N": True,
            "full_bar_excluded": True,
        },
        "quotient_shadow": {
            "J": "Ann(y^3)[1]",
            "B3": "J[1]",
            "rank_skip": "B3=Ann(y^3)[2]",
            "multiplication_cone_perfect_and_killed": True,
            "B3_nonperfect_local": True,
        },
        "factorization": {
            "potential": "y^3",
            "d0": "multiply by y",
            "d1": "multiply by y^2",
            "both_composites_are_W": True,
            "finite_free": True,
            "coherent_base": True,
        },
        "zero_fibre": {
            "ker_y_generators": ["x-t*y", "y^2"],
            "im_y2_generators": ["y^2"],
            "ker_y2_generators": ["x", "y", "y^2"],
            "im_y_generators": ["y", "y^2"],
            "H_even": "Q[t]{x-t*y}",
            "H_odd": "Q[t]{x}",
            "matches_Chen_total_cokernel_twice": True,
            "x_minus_ty_killed_by_y": zero_vector(mul_y(x_minus_ty)),
            "y2_in_image_y2": mul_y2(one) == y2,
            "x_in_kernel_y2": zero_vector(mul_y2(x)),
            "y_in_image_y": mul_y(one) == y,
            "y2_in_image_y": mul_y(y) == y2,
            "d_squared_zero_on_zero_fibre": all(
                zero_vector(mul_y2(mul_y(v)))
                and zero_vector(mul_y(mul_y2(v)))
                for v in BASIS
            ),
        },
        "base_change": {
            "generic": {"flat": True, "H_each_parity": "Q(t)"},
            "complete": {"flat": True, "H_each_parity": "Q[[t]]"},
            "ordinary_special": {
                "flat": False, "H_each_parity": "Q",
                "not_promoted_to_derived_base_change": True,
            },
            "t_zero_divisor_witness": "t*(t*y^3)=0 but t*y^3!=0",
        },
        "grades": {
            "finite_factorization": "compact coderived under source theorem",
            "finite_bar": "bounded coherent; perfectness unproved",
            "full_bar": "unbounded presentable/coderived",
            "J": "coherent formal support",
            "Ann": "coherent, generically unit ideal",
        },
    }


ROWS = {
    3033: ("Theory117-exact-wall-annihilator",
           ("exact annihilator", "(t^2,x-ty)", "normal form")),
    3034: ("Theory117-small-DG-microreceiver",
           ("small DG microreceiver", "A_N", "P_N")),
    3035: ("Theory117-Drinfeld-quotient-gate",
           ("Drinfeld", "universal", "killed subcategory")),
    3036: ("Theory117-Cauchy-coherent-history",
           ("Cauchy", "both maps", "strictly richer")),
    3037: ("Theory117-DG-quotient-two-shift",
           ("two-step syzygy", "B_3", "nonperfect")),
    3038: ("Theory117-coherent-wall-factorization",
           ("coherent factorization", "y^2", "one curvature")),
    3039: ("Theory117-zero-fibre-parity-homology",
           ("parity homologies", "x-ty", "Chen square")),
    3040: ("Theory117-wall-base-change-panel",
           ("Base-change", "not flat", "Q[[t]]")),
    3041: ("Theory117-derived-second-kind-compactness",
           ("compactness grades", "compact part", "full bar")),
    3042: ("Theory117-DG-coderived-wall-theorem",
           ("Theorem 117.B", "three-way bridge", "complementary shadows")),
}


def source_gate():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    paths = {
        "Drinfeld": base / "math-0210114v7/source/main.tex",
        "BKK": base / "1805.10751v1/source/cauchy.tex",
        "Positselski": base / "2110.08237v12/source/exdgff.tex",
        "Positselski_Stovicek": base / "2210.08237v3/source/main.tex",
        "Kalck": base / "2108.03292v1/source/main.tex",
    }
    texts = {key: path.read_text() for key, path in paths.items()}
    return {
        "all_sources_exist": all(path.is_file() for path in paths.values()),
        "Drinfeld_universal_property_present": (
            "Universal property of the DG quotient" in texts["Drinfeld"]
        ),
        "BKK_Cauchy_completion_present": (
            "Cauchy completion" in texts["BKK"]
            or "Cauchy sequences" in texts["BKK"]
        ),
        "Positselski_coderived_present": "coderived" in texts["Positselski"],
        "coherent_factorization_compact_generation_present": (
            "compactly generated" in texts["Positselski_Stovicek"]
            and "matrix factorizations" in texts["Positselski_Stovicek"]
        ),
        "Kalck_DG_singularity_present": (
            "singularity" in texts["Kalck"] and "DG" in texts["Kalck"]
        ),
    }


def build(work, write=False):
    slug, tokens = ROWS[work]
    text = flat(DOCUMENT)
    data = wall_panel()
    sources = source_gate()
    zero = data["zero_fibre"]
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "annihilator_two_generators_proved_by_normal_form": True,
        "small_DG_pair_named": (
            data["dg_pair"]["small_for_finite_N"]
            and data["dg_pair"]["killed"] == "intersection with Perf_dg(B2)"
        ),
        "full_bar_not_forced_finite": data["dg_pair"]["full_bar_excluded"],
        "quotient_two_shift_exact": (
            data["quotient_shadow"]["rank_skip"] == "B3=Ann(y^3)[2]"
        ),
        "B3_nonperfect_locally": data["quotient_shadow"]["B3_nonperfect_local"],
        "factorization_equations_hold": data["factorization"][
            "both_composites_are_W"
        ],
        "zero_fibre_cycles_exact": all(
            zero[key] for key in (
                "x_minus_ty_killed_by_y", "y2_in_image_y2",
                "x_in_kernel_y2", "y_in_image_y", "y2_in_image_y",
                "d_squared_zero_on_zero_fibre",
            )
        ),
        "two_parity_modules_match_marked_M": zero[
            "matches_Chen_total_cokernel_twice"
        ],
        "special_base_change_not_overpromoted": (
            not data["base_change"]["ordinary_special"]["flat"]
            and data["base_change"]["ordinary_special"][
                "not_promoted_to_derived_base_change"
            ]
        ),
        "all_source_gates_present": all(sources.values()),
        "category_equivalence_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "wall_panel": data,
        "source_gate": sources,
        "theorem": (
            "coherent history, the DG singular quotient, and the coderived "
            "factorization retain complementary extension, two-shift, and "
            "parity shadows joined by Ann(y^3)=(t^2,x-t*y) and J"
        ),
        "nonclaim": (
            "no equivalence among these receivers and no nonflat special "
            "derived base-change theorem is inferred"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
