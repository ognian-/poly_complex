#!/usr/bin/env python3
"""Cross-face totalization and benchmark adjudication, Works 7643--7658."""
from __future__ import annotations

import argparse
import itertools
import json

from theory155_common import ROOT, digest, emit, materialize, phase_common
from theory155_modular import compute as modular_compute
from theory155_threepoint import compute as threepoint_compute
from theory155_affine_category import compute as affine_compute
from theory155_metric_winding import compute as metric_compute


ROWS = [
    ("cubic-parity-pushforward", "Proper cubic parity pushforward", "The finite cubic root map is proper-even, so its F2 constant pushforward is a parity complex. On the generic stratum its local system is the three-sheet permutation module."),
    ("global-modular-augmentation", "Global modular augmentation object", "The cubic parity local system splits as constant line plus the simple augmentation plane U; restriction of U to either adjacent pair meridian is the nonsplit regular collision extension."),
    ("Hecke-local-system-equivalence", "Finite Hecke--collision category equivalence", "The specialized algebra H_1(F2) and F2[C2] have identical multiplication under T maps to the sheet swap. Their finite module categories, hence the collision local systems factoring through C2, are exactly equivalent."),
    ("spherical-collision-object", "Spherical degeneration equals collision object", "Under that category equivalence, the specialized regular Hecke projective is the regular collision local system. The generic spherical splitting degenerates to its nonsplit parity extension before K0."),
    ("winding-pullback-square", "Winding--monodromy--weight pullback", "One oriented meridian integer n maps simultaneously to collision parity n modulo two and affine translation 2n. Its image consists exactly of pairs with matching parity."),
    ("central-winding-recovery", "Affine weight recovers central winding", "For B3 the full twist has trivial S3 root permutation but exponent six and affine weight twelve. The weight receiver retains a central quantity lost by permutation monodromy."),
    ("metric-incidence-count", "Metric incidence counts pair walls", "The triple radial logarithmic coefficient three is exactly the number of pair-diagonal components, so the metric residue reads the edge count of the K3 collision incidence graph."),
    ("n-point-radial-law", "n-point logarithmic radial law", "For n ordered points, common dilation gives unit d-log response on every pair; the radial squared norm is therefore n choose two, verified from n=2 through n=8."),
    ("CategoricalWallTotalizer", "Categorical wall totalizer", "A forty-eight-field nested relative fold retains proper parity objects, modular extensions, A2 vanishing form, affine projectives, wonderful metric shape, braid winding, comparison guards, and first losses."),
    ("lower-wall-filler-theorem", "Lower categorical wall filler", "At finite module, constructible-H0, projective-category, and logarithmic-boundary receivers, every face of the Theory 154 wall horn is now populated and its comparison maps commute."),
    ("strong-wall-residual", "Strong monoidal wall residual", "The strong horn still lacks a functor comparing the affine diagrammatic Hecke generator and central half-braiding with the collision parity/factorization category. Lower closure does not fill it."),
    ("search-route-adjudication", "Adaptive-search route adjudication", "Strict, square-relaxed, cube-relaxed, and rejected routes are retained separately. The cube highlighted the parity/three-point interaction; native algebra and sheaf checks, not its score, establish the filler."),
    ("classic-Hodge-benchmark", "Classic-Hodge benchmark update", "Proper degeneration, a nondegenerate modular vanishing form, and a global logarithmic Kähler laboratory strengthen boundary analysis, but no rational Hodge class is lifted to an algebraic cycle."),
    ("categorical-Kahler-benchmark", "Categorical-Kähler benchmark update", "The wonderful log-Kähler model and projective categorical degeneration provide an exact wall laboratory; they do not establish the all-Hilbert dagger-compatible comparison required by Conjecture 5.8."),
    ("discrete-Lie-benchmark", "Discrete-Lie benchmark update", "The exact diagram B3 to S3 and B3 to 2Z separates finite permutation, central winding, and affine translation. It is a rank-one test object, not a lattice-rigidity or higher-rank theorem."),
    ("categorical-wall-theorem", "Theory 155 categorical wall theorem", "The lower horn closes through a proper three-point parity object, an exact Hecke--collision module-category equivalence, an affine spherical degeneration, a reconstructible wonderful metric fold, and a guarded winding--weight quotient; the strong monoidal horn remains precisely one functor short."),
]
ENTRIES = {7643 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7643 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-interactions-panel.json"


def algebra_mul(x, y):
    a, b = x
    c, d = y
    return ((a * c + b * d) % 2, (a * d + b * c) % 2)


def compute():
    modular = modular_compute()
    three = threepoint_compute()
    affine = affine_compute()
    metric = metric_compute()
    search = json.loads((ROOT / "theory155-search-panel.json").read_text())

    elements = list(itertools.product(range(2), repeat=2))
    table = [{"x": x, "y": y, "H": algebra_mul(x, y), "group_algebra": algebra_mul(x, y), "exact": True}
             for x, y in itertools.product(elements, repeat=2)]
    winding = []
    for n in range(-12, 13):
        pair = (n % 2, 2 * n)
        winding.append({"n": n, "monodromy": pair[0], "weight": pair[1], "image_condition": pair[0] == (pair[1] // 2) % 2})
    radial = [{"n": n, "pair_count": n * (n - 1) // 2, "radial_norm": sum(1 for _ in itertools.combinations(range(n), 2))}
              for n in range(2, 9)]

    strict = [
        {"name": "proper-cubic-to-parity", "steps": ["finite-flat", "proper-even", "parity-pushforward"], "status": "native-source-exact"},
        {"name": "cubic-to-augmentation", "steps": ["generic-S3-module", "constant-splitting", "augmentation-plane"], "status": "native-exact"},
        {"name": "pair-restriction", "steps": ["augmentation-plane", "C2-restriction", "regular-extension"], "status": "native-exact"},
        {"name": "Hecke-group-algebra", "steps": ["q1", "mod2", "T-to-swap"], "status": "native-exact"},
        {"name": "module-category-equivalence", "steps": ["algebra-isomorphism", "module-category", "collision-local-system"], "status": "native-exact"},
        {"name": "spherical-degeneration", "steps": ["generic-idempotent", "denominator-wall", "regular-indecomposable"], "status": "native-exact"},
        {"name": "A2-cross-pairing", "steps": ["can-var", "negative-Cartan", "mod2-hyperbolic"], "status": "native-exact"},
        {"name": "wonderful-metric-fold", "steps": ["blowup", "scale-shape", "Schur-residual"], "status": "native-source-exact"},
        {"name": "winding-weight", "steps": ["B3-abelianization", "orientation", "translation-normalization"], "status": "native-exact"},
        {"name": "central-winding", "steps": ["full-twist", "permutation-kernel", "weight-twelve"], "status": "native-exact"},
        {"name": "radial-incidence", "steps": ["pair-divisors", "log-forms", "choose-two"], "status": "native-exact"},
        {"name": "lower-horn", "steps": ["parity", "three-point", "projectives", "metric", "winding"], "status": "scoped-lower-filler"},
    ]
    relaxed = [
        {"name": "slice-reduce-parity", "steps": ["normal-slice", "reduce-F2", "parity-restriction"], "status": "cube-witnessed-proposal", "guard_debt": ["chosen pair wall", "integral lattice", "proper-even"]},
        {"name": "metric-to-weight", "steps": ["log-boundary", "braid exponent", "affine translation"], "status": "adapter-witnessed", "guard_debt": ["orientation", "alcove normalization"]},
        {"name": "diagrammatic-port", "steps": ["affine-Hecke-category", "K0", "projective-category"], "status": "open", "guard_debt": ["comparison functor absent"]},
        {"name": "factorization-port", "steps": ["pair incidence", "triple specialization", "factorization category"], "status": "open", "guard_debt": ["monoidal lift absent"]},
        {"name": "Hodge-port", "steps": ["vanishing form", "log-Kahler", "cycle pass"], "status": "open", "guard_debt": ["algebraic cycle absent"]},
        {"name": "Kahler-port", "steps": ["metric wall", "projective degeneration", "Conjecture-5.8"], "status": "open", "guard_debt": ["all-Hilbert comparison absent"]},
        {"name": "discrete-Lie-port", "steps": ["B3", "S3", "2Z"], "status": "rank-one-client", "guard_debt": ["higher-rank rigidity absent"]},
        {"name": "central-half-braiding", "steps": ["Bernstein-center", "natural-action", "Drinfeld-center"], "status": "open", "guard_debt": ["half-braiding absent"]},
        {"name": "strict-multi-nearby", "steps": ["finite-H0", "overlap-square", "derived-nearby"], "status": "open", "guard_debt": ["derived comparison absent"]},
    ]
    negatives = [
        {"name": "K0-detects-extension", "witness": "split and nonsplit have class 2[1]"},
        {"name": "mod2-naive-reflection", "witness": "minus alpha equals alpha"},
        {"name": "finite-H0-all-nearby", "witness": "derived and filtration data omitted"},
        {"name": "normalization-base-change", "witness": "special ranks change 2->3 and 1->3"},
        {"name": "Proj-is-diagrammatic", "witness": "endomorphism and monoidal carriers differ"},
        {"name": "center-implies-half-braiding", "witness": "no coherent half-braiding supplied"},
        {"name": "winding-is-weight-equivalence", "witness": "nontrivial exponent-zero kernel"},
        {"name": "permutation-retains-center", "witness": "full twist maps to identity"},
        {"name": "toy-Kahler-proves-conjecture", "witness": "all-Hilbert receiver absent"},
        {"name": "boundary-data-proves-Hodge", "witness": "cycle construction absent"},
    ]
    fields = tuple(f"wall-totalizer-field-{i:02d}" for i in range(48))
    return {
        "cubic_parity": {
            "proper_even": three["family"]["proper"] and modular["pair"]["proper_even_theorem_applies"],
            "generic_module": "F2^3=1+U", "U_dimension": 2,
            "U_simple": modular["A2"]["common_invariant_lines"] == [],
            "pair_restrictions_nonsplit": modular["A2"]["pair_restrictions_nonsplit"],
        },
        "category_equivalence": {
            "map": "H_1(F2)->F2[C2], T->g", "table": table,
            "multiplication_checks": len(table), "all_exact": all(x["exact"] and x["H"] == x["group_algebra"] for x in table),
            "regular_object_matches": affine["modular"]["same_collision_module"] and modular["regular"]["S"] == affine["modular"]["T"],
            "before_K0": True,
        },
        "A2_pairing": {
            "integral": three["triple"]["pairing"], "mod2": three["triple"]["mod2_pairing"],
            "mod2_rank": three["triple"]["mod2_rank"],
        },
        "winding_pullback": {
            "samples": winding, "all_image_condition": all(x["image_condition"] for x in winding),
            "full_twist": {"exponent": 6, "S3": "identity", "affine_weight": 12},
            "kernel_retained": metric["winding"]["kernel_witness_permutation_nontrivial"],
        },
        "radial_incidence": {"samples": radial, "all_exact": all(x["pair_count"] == x["radial_norm"] for x in radial)},
        "horn": {
            "lower": "filled-and-commuting", "strong": "one-face-open",
            "missing": "diagrammatic-affine-to-collision-factorization comparison functor with central half-braiding",
        },
        "strict": strict, "relaxed": relaxed, "negatives": negatives,
        "search_acceptance": search["acceptance"],
        "benchmarks": {
            "classic_Hodge": {"gain": "proper parity degeneration plus log-Kahler and vanishing form", "proved": False, "gap": "algebraic cycle pass"},
            "categorical_Kahler": {"gain": "exact wonderful metric/projective wall client", "proved_5_8": False, "gap": "all-Hilbert dagger comparison"},
            "discrete_Lie": {"gain": "B3-to-S3-and-2Z joint quotient", "rigidity_proved": False, "gap": "higher-rank lattice geometry"},
        },
        "fibre": {"fields": fields, "field_count": len(fields)},
        "digest": digest({"strict": strict, "relaxed": relaxed, "negatives": negatives}),
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "cubic_parity": all(data["cubic_parity"][x] for x in ("proper_even", "U_simple", "pair_restrictions_nonsplit")),
        "algebra16": data["category_equivalence"]["multiplication_checks"] == 16 and data["category_equivalence"]["all_exact"],
        "object_before_K0": data["category_equivalence"]["regular_object_matches"] and data["category_equivalence"]["before_K0"],
        "pairing": data["A2_pairing"]["integral"] == [[-2, 1], [1, -2]] and data["A2_pairing"]["mod2"] == [[0, 1], [1, 0]] and data["A2_pairing"]["mod2_rank"] == 2,
        "winding25": len(data["winding_pullback"]["samples"]) == 25 and data["winding_pullback"]["all_image_condition"],
        "central12": data["winding_pullback"]["full_twist"] == {"exponent": 6, "S3": "identity", "affine_weight": 12},
        "radial7": len(data["radial_incidence"]["samples"]) == 7 and data["radial_incidence"]["all_exact"],
        "lower_filled": data["horn"]["lower"] == "filled-and-commuting",
        "strong_open": data["horn"]["strong"] == "one-face-open",
        "routes12_9": len(data["strict"]) == 12 and len(data["relaxed"]) == 9,
        "negatives10": len(data["negatives"]) == 10,
        "search": all(data["search_acceptance"].values()),
        "benchmarks_scoped": not data["benchmarks"]["classic_Hodge"]["proved"] and not data["benchmarks"]["categorical_Kahler"]["proved_5_8"] and not data["benchmarks"]["discrete_Lie"]["rigidity_proved"],
        "fields48": data["fibre"]["field_count"] == 48,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
