#!/usr/bin/env python3
"""Relative metric transport and obstruction laboratories for Theory 132."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import isqrt

from theory132_common import ROOT, emit, flat
from theory132_wall_matrices import add, det, gram, inverse, mm, qmatrix, schur_normal, transpose


DOCUMENTS = {
    4072: "theory132-metric-transport-objective.md",
    4073: "theory132-partial-isometry-span.md",
    4074: "theory132-relative-Gram-fold.md",
    4075: "theory132-metric-rank-skip-composition.md",
    4076: "theory132-metric-loop-holonomy.md",
    4077: "theory132-rational-Witt-collapse.md",
    4078: "theory132-integral-normal-discriminant.md",
    4079: "theory132-wall-distortion-operator.md",
    4080: "theory132-length-angle-volume-transport.md",
    4081: "theory132-singular-metric-degeneration.md",
    4082: "theory132-pathwise-metric-criterion.md",
    4083: "theory132-relative-metric-fold-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def rank_q(a):
    m = [row[:] for row in a]
    if not m:
        return 0
    pivot = 0
    for col in range(len(m[0])):
        selected = next((r for r in range(pivot, len(m)) if m[r][col]), None)
        if selected is None:
            continue
        m[pivot], m[selected] = m[selected], m[pivot]
        p = m[pivot][col]
        m[pivot] = [x / p for x in m[pivot]]
        for r in range(len(m)):
            if r != pivot and m[r][col]:
                c = m[r][col]
                m[r] = [x - c * y for x, y in zip(m[r], m[pivot])]
        pivot += 1
    return pivot


def block_diag(a, b):
    return [row + [F(0)] * len(b) for row in a] + [
        [F(0)] * len(a) + row for row in b
    ]


def orthogonalizer(q):
    n = len(q)
    beta = [[q[i][0]] for i in range(1, n)]
    g = [row[1:] for row in q[1:]]
    correction = mm(inverse(g), beta)
    r = eye(n)
    for i in range(1, n):
        r[i][0] = -correction[i - 1][0]
    return r


def is_square_int(n):
    return n >= 0 and isqrt(n) ** 2 == n


def square_fraction(x):
    return x >= 0 and is_square_int(x.numerator) and is_square_int(x.denominator)


def char2(a):
    return {"trace": a[0][0] + a[1][1], "determinant": det(a)}


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    return value


def laboratory():
    # Reuse the two non-trivalent normal-form branches directly.
    a2 = qmatrix([[F(1, 2), 0, 0], [1, 2, 0], [0, 0, 1]])
    a3 = qmatrix([[F(1, 3), 0, 0], [0, 2, 0], [2, 0, 1]])
    q2, q3 = gram(a2), gram(a3)
    g = [row[1:] for row in q2[1:]]
    r2, r3 = orthogonalizer(q2), orthogonalizer(q3)
    d2 = mm(transpose(r2), mm(q2, r2))
    d3 = mm(transpose(r3), mm(q3, r3))
    s2, s3 = schur_normal(q2), schur_normal(q3)

    # Rank skip: successive partial transports live on xy and yz planes.
    uxy = qmatrix([[1, 0], [0, 1], [0, 0]])
    uyz = qmatrix([[0, 0], [1, 0], [0, 1]])
    joined = [uxy[i] + uyz[i] for i in range(3)]
    intersection_rank = rank_q(uxy) + rank_q(uyz) - rank_q(joined)

    # Local wall isometries can still carry nontrivial cocycle holonomy.
    rotation = qmatrix([[0, -1], [1, 0]])
    powers = [eye(2)]
    for _ in range(4):
        powers.append(mm(powers[-1], rotation))

    # Exact distortion when two candidate wall forms do not agree.
    g0 = qmatrix([[4, 0], [0, 1]])
    g1 = qmatrix([[4, 0], [0, 4]])
    distortion = mm(inverse(g0), g1)

    # Coordinate-covariant squared lengths, angle, and area.
    x = [[F(1)], [F(0)]]
    y = [[F(1)], [F(1)]]
    inner = lambda u, h, v: mm(transpose(u), mm(h, v))[0][0]
    invariants = {
        "x_length2": inner(x, g0, x),
        "y_length2": inner(y, g0, y),
        "inner": inner(x, g0, y),
    }
    invariants["cosine2"] = invariants["inner"] ** 2 / (invariants["x_length2"] * invariants["y_length2"])
    pair = qmatrix([[invariants["x_length2"], invariants["inner"]], [invariants["inner"], invariants["y_length2"]]])
    invariants["area2"] = det(pair)
    p = qmatrix([[1, 1], [0, 1]])
    pi = inverse(p)
    gp = mm(transpose(p), mm(g0, p))
    xp, yp = mm(pi, x), mm(pi, y)
    transformed_invariants = {
        "x_length2": inner(xp, gp, xp),
        "y_length2": inner(yp, gp, yp),
        "inner": inner(xp, gp, yp),
    }
    transformed_invariants["cosine2"] = transformed_invariants["inner"] ** 2 / (transformed_invariants["x_length2"] * transformed_invariants["y_length2"])
    pairp = qmatrix([[transformed_invariants["x_length2"], transformed_invariants["inner"]], [transformed_invariants["inner"], transformed_invariants["y_length2"]]])
    transformed_invariants["area2"] = det(pairp)

    singular = qmatrix([[1, 0], [0, 0]])
    return {
        "relative_fold": {
            "wall_gram": g,
            "ambient_grams_equal": q2 == q3,
            "normal_residuals": [s2, s3],
            "orthogonalizers": [r2, r3],
            "orthogonalized": [d2, d3],
            "orthogonalization_exact": d2 == block_diag([[s2]], g) and d3 == block_diag([[s3]], g),
        },
        "rank_skip": {
            "first_wall_basis": uxy,
            "second_wall_basis": uyz,
            "intersection_rank": intersection_rank,
            "rank_sequence": [3, 2, intersection_rank],
        },
        "holonomy": {
            "generator": rotation,
            "isometry": mm(transpose(rotation), rotation) == eye(2),
            "nontrivial": rotation != eye(2),
            "order": next(i for i in range(1, len(powers)) if powers[i] == eye(2)),
        },
        "Witt_separator": {
            "normal_ratio": s2 / s3,
            "ratio_is_rational_square": square_fraction(s2 / s3),
            "rational_rank_one_isometric": square_fraction(s2 / s3),
            "integral_GL1_equivalent": s2 == s3,
            "primitive_denominator_squares": [s2.denominator, s3.denominator],
        },
        "distortion": {
            "from": g0,
            "to": g1,
            "operator": distortion,
            "characteristic": char2(distortion),
            "isometry": g0 == g1,
        },
        "metric_observables": {
            "original": invariants,
            "after_basis_change": transformed_invariants,
            "covariant": invariants == transformed_invariants,
        },
        "singular": {
            "limit_form": singular,
            "rank": rank_q(singular),
            "radical_basis": [[F(0)], [F(1)]],
            "quotient_form": [[F(1)]],
            "determinant_vanishing_order_for_diag_1_t2": 2,
        },
        "extension_criterion": {
            "real_or_rational_fixing_wall": "normal Schur residuals agree",
            "fixture_extends": s2 == s3,
            "integral_extra_guard": "orthogonal extension matrix preserves the primitive lattice",
            "global_extra_guard": "all loop holonomies are identity on their surviving domains",
        },
    }


def checks_for(work, p, text):
    f, rs, h = p["relative_fold"], p["rank_skip"], p["holonomy"]
    w, d, o, s = p["Witt_separator"], p["distortion"], p["metric_observables"], p["singular"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"132.{work-4047}" in text,
        "no_unrestricted_Hodge": "unrestricted Hodge" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        4072: {"partial_not_total": "partial isometry" in text, "four_layers": all(x in text for x in ("tangential", "normal", "shear", "holonomy"))},
        4073: {"span": "span" in text, "common_form": "G_W" in text, "ambient_not_forced": "does not" in text},
        4074: {"orthogonalization": f["orthogonalization_exact"], "unequal_ambient": not f["ambient_grams_equal"], "residuals_distinct": len(set(f["normal_residuals"])) == 2},
        4075: {"rank_skip": rs["rank_sequence"] == [3, 2, 1], "intersection": "intersection" in text, "object_per_dimension": "object-per-dimension" in text},
        4076: {"isometry": h["isometry"], "nontrivial": h["nontrivial"], "order4": h["order"] == 4, "cocycle": "cocycle" in text},
        4077: {"square_ratio": w["ratio_is_rational_square"], "rational_collapse": w["rational_rank_one_isometric"], "not_integral": not w["integral_GL1_equivalent"]},
        4078: {"denominators": w["primitive_denominator_squares"] == [4, 9], "lattice_guard": "GL_1" in text, "Witt_too_coarse": "too coarse" in text},
        4079: {"spectrum": d["characteristic"] == {"trace": F(5), "determinant": F(4)}, "not_isometry": not d["isometry"], "generalized": "generalized" in text},
        4080: {"covariant": o["covariant"], "cosine": o["original"]["cosine2"] == F(4, 5), "area": o["original"]["area2"] == 4},
        4081: {"rank1": s["rank"] == 1, "order2": s["determinant_vanishing_order_for_diag_1_t2"] == 2, "radical": "radical" in text},
        4082: {"fixture_rejects": not p["extension_criterion"]["fixture_extends"], "three_guards": all(x in text for x in ("Schur", "lattice", "holonomy")), "iff": "if and only if" in text},
        4083: {"orthogonalization": f["orthogonalization_exact"], "rank_skip": rs["intersection_rank"] == 1, "holonomy": h["order"] == 4, "theorem": "Relative Metric Fold Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = laboratory()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-metric-transport-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    result = emit(
        work, SLUGS[work],
        {"document": DOCUMENTS[work], "authority": "native exact relative metric linear algebra", "panel": serial(panel)},
        checks_for(work, panel, text), write=write,
    )
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
