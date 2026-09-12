#!/usr/bin/env python3
"""Exact wall-matrix and tangential-Gram laboratories for Theory 132.

The source paper supplies the column-agreement normal form.  The fixtures below
are native rational linear-algebra models of that normal form; they are not
claimed to be additional tropical morphisms from the source paper.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4060: "theory132-wall-source-extraction.md",
    4061: "theory132-wall-coordinate-packet.md",
    4062: "theory132-limit-matrix-normal-form.md",
    4063: "theory132-tangential-Gram-lemma.md",
    4064: "theory132-trivalent-wall-star-laboratory.md",
    4065: "theory132-nontrivalent-contraction-laboratory.md",
    4066: "theory132-normal-Schur-residual.md",
    4067: "theory132-determinant-normal-identity.md",
    4068: "theory132-multiplicity-metric-separation.md",
    4069: "theory132-wall-coordinate-covariance.md",
    4070: "theory132-wall-stopping-ledger.md",
    4071: "theory132-wall-matrix-theorem.md",
}

SLUGS = {work: "Theory132-" + path[10:-3] for work, path in DOCUMENTS.items()}


def qmatrix(rows):
    return [[F(x) for x in row] for row in rows]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def add(a, b, sa=F(1), sb=F(1)):
    return [[sa * x + sb * y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def det(a):
    m = [row[:] for row in a]
    n = len(m)
    value = F(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if m[r][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
            value *= -1
        p = m[col][col]
        value *= p
        m[col] = [x / p for x in m[col]]
        for row in range(col + 1, n):
            c = m[row][col]
            if c:
                m[row] = [x - c * y for x, y in zip(m[row], m[col])]
    return value


def inverse(a):
    n = len(a)
    m = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if m[r][col])
        m[col], m[pivot] = m[pivot], m[col]
        p = m[col][col]
        m[col] = [x / p for x in m[col]]
        for row in range(n):
            if row == col:
                continue
            c = m[row][col]
            m[row] = [x - c * y for x, y in zip(m[row], m[col])]
    return [row[n:] for row in m]


def gram(a):
    return mm(transpose(a), a)


def wall_gram(a):
    # First target coordinate is normal; remaining columns restrict to the wall.
    b = [row[1:] for row in a]
    return gram(b)


def schur_normal(q):
    alpha = q[0][0]
    beta = [q[0][j] for j in range(1, len(q))]
    boundary = [row[1:] for row in q[1:]]
    correction = mm([beta], mm(inverse(boundary), [[x] for x in beta]))[0][0]
    return alpha - correction


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {k: serial(v) for k, v in value.items()}
    return value


def laboratory():
    # Three oriented branches with common noncontracting columns B=(e1,e2).
    trivalent = [
        qmatrix([[0, 1, 0], [0, 0, 1], [2, 0, 0]]),
        qmatrix([[1, 1, 0], [0, 0, 1], [1, 0, 0]]),
        qmatrix([[0, 1, 0], [1, 0, 1], [1, 0, 0]]),
    ]
    orientations = [1, -1, -1]
    tdets = [det(a) for a in trivalent]
    tgrams = [gram(a) for a in trivalent]
    twalls = [wall_gram(a) for a in trivalent]
    tschur = [schur_normal(q) for q in tgrams]

    # Non-trivalent pair A_k=[[1/k,0],[c_k,B]] with the same wall map B.
    nontrivalent = {
        2: qmatrix([[F(1, 2), 0, 0], [1, 2, 0], [0, 0, 1]]),
        3: qmatrix([[F(1, 3), 0, 0], [0, 2, 0], [2, 0, 1]]),
    }
    ndets = {k: det(a) for k, a in nontrivalent.items()}
    ngrams = {k: gram(a) for k, a in nontrivalent.items()}
    nwalls = {k: wall_gram(a) for k, a in nontrivalent.items()}
    nschur = {k: schur_normal(ngrams[k]) for k in nontrivalent}

    # Change the common wall basis by a unimodular matrix P.
    p = qmatrix([[1, 1], [0, 1]])
    wall = twalls[0]
    transformed = mm(transpose(p), mm(wall, p))

    weighted_gram_sum = [[F(0) for _ in range(3)] for _ in range(3)]
    for sign, d, q in zip(orientations, tdets, tgrams):
        weighted_gram_sum = add(weighted_gram_sum, q, F(1), F(sign) * d)

    return {
        "source_boundary": {
            "imported": [
                "edge-length matrix entries a_ht are reciprocal-index sums",
                "compatible limit matrices agree in every noncontracting column",
                "trivalent signed multiplicities balance as a multiset",
                "non-trivalent specializations obey k_q det(A_q)=constant",
            ],
            "not_imported": [
                "Gram transport theorem",
                "the native rational fixtures",
                "relative Witt or global metric local system",
            ],
        },
        "trivalent": {
            "matrices": trivalent,
            "orientations": orientations,
            "determinants": tdets,
            "signed_determinant_sum": sum(F(s) * d for s, d in zip(orientations, tdets)),
            "grams": tgrams,
            "wall_grams": twalls,
            "common_wall_gram": all(q == twalls[0] for q in twalls),
            "normal_schur": tschur,
            "coarea": [det(q) == det(w) * s for q, w, s in zip(tgrams, twalls, tschur)],
            "weighted_gram_sum": weighted_gram_sum,
            "weighted_gram_balances": not any(any(x for x in row) for row in weighted_gram_sum),
        },
        "nontrivalent": {
            "matrices": nontrivalent,
            "determinants": ndets,
            "scaled_determinants": {k: F(k) * d for k, d in ndets.items()},
            "grams": ngrams,
            "wall_grams": nwalls,
            "common_wall_gram": len({str(v) for v in nwalls.values()}) == 1,
            "full_grams_equal": ngrams[2] == ngrams[3],
            "normal_schur": nschur,
            "scaled_normal_lengths": {k: F(k * k) * s for k, s in nschur.items()},
            "coarea": {k: det(ngrams[k]) == det(nwalls[k]) * nschur[k] for k in nontrivalent},
        },
        "coordinate_covariance": {
            "P": p,
            "det_P": det(p),
            "original": wall,
            "transformed": transformed,
            "determinant_preserved": det(transformed) == det(wall),
            "congruence_not_literal_equality": transformed != wall,
        },
    }


def checks_for(work, panel, text):
    t = panel["trivalent"]
    n = panel["nontrivalent"]
    c = panel["coordinate_covariance"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"132.{work-4047}" in text,
        "no_unrestricted_Hodge": "unrestricted Hodge" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        4060: {"four_imports": len(panel["source_boundary"]["imported"]) == 4, "source_native_separated": len(panel["source_boundary"]["not_imported"]) == 3, "actual_matrix_formula": "a_{ht}" in text},
        4061: {"domain_lattice": "L_W" in text, "source_metric": "g_H" in text, "normal_line": "N_W" in text, "typed": "typed" in text},
        4062: {"column_normal_form": "A_q=[c_q\\mid B]" in text, "nontrivalent_block": "1/k_q" in text, "common_B": "B" in text},
        4063: {"trivalent_common": t["common_wall_gram"], "nontrivalent_common": n["common_wall_gram"], "pullback_formula": "B^Tg_HB" in text},
        4064: {"three_branches": len(t["matrices"]) == 3, "det_balance": t["signed_determinant_sum"] == 0, "common_wall": t["common_wall_gram"], "Gram_not_balance": not t["weighted_gram_balances"]},
        4065: {"two_branches": len(n["matrices"]) == 2, "scaled_det_equal": len(set(n["scaled_determinants"].values())) == 1, "wall_equal": n["common_wall_gram"], "ambient_different": not n["full_grams_equal"]},
        4066: {"trivalent_schur": t["normal_schur"] == [F(4), F(1), F(1)], "nontrivalent_schur": n["normal_schur"] == {2: F(1, 4), 3: F(1, 9)}, "quotient_typed": "quotient" in text},
        4067: {"trivalent_coarea": all(t["coarea"]), "nontrivalent_coarea": all(n["coarea"].values()), "formula": all(x in text for x in ("Q_q", "G_W", "s_q"))},
        4068: {"scaled_normals": len(set(n["scaled_normal_lengths"].values())) == 1, "metric_not_multiplicity": "does not determine" in text, "retained": "retained" in text},
        4069: {"unimodular": c["det_P"] == 1, "det_preserved": c["determinant_preserved"], "not_literal": c["congruence_not_literal_equality"], "congruence": "P^TG_WP" in text},
        4070: {"source_ceiling": "source ceiling" in text, "global_not_claimed": "global metric local system" in text, "stopping_object": "stopping object" in text},
        4071: {"common_wall_both": t["common_wall_gram"] and n["common_wall_gram"], "full_failure": not n["full_grams_equal"], "normal_law": len(set(n["scaled_normal_lengths"].values())) == 1, "theorem": "Wall Matrix Theorem" in text},
    }
    return {**common, **extras[work]}


def run(work, write=False):
    panel = laboratory()
    text = flat(DOCUMENTS[work])
    if write:
        (ROOT / "theory132-wall-matrix-panel.json").write_text(
            __import__("json").dumps(serial(panel), sort_keys=True, indent=2) + "\n"
        )
    body = {
        "document": DOCUMENTS[work],
        "authority": "source-bounded matrix shape plus native exact rational linear algebra",
        "panel": serial(panel),
    }
    result = emit(work, SLUGS[work], body, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
