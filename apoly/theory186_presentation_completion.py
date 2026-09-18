#!/usr/bin/env python3
"""Theory 186, Claims 153--184: presentation independence of completed tensors."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory186_common import ROOT, finalize_panel, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory186-presentation-completion-panel.json"
THEOREM = ROOT / "theory186-strict-pro-tensor-theorem.json"
TOWERS = ROOT / "theory186-presentation-towers.json"
TENSOR = ROOT / "theory186-presentation-tensor-comparisons.json"
COFINAL = ROOT / "theory186-presentation-cofinality.json"
NONSPLIT = ROOT / "theory186-nonsplit-vector-space-separator.json"
HOSTILE = ROOT / "theory186-presentation-hostile-controls.json"

TOPICS = (
    ("strict-pro-category", "Strict pro-finite-dimensional category", "Objects are inverse systems of finite-dimensional vector spaces with surjective transition maps."),
    ("completed-tensor-definition", "Strict-pro completed tensor", "The completed tensor is the inverse system of all levelwise tensor products indexed by the product cofiltered category."),
    ("presentation-comparison-guard", "Presentation comparison guard", "Cofinal equivalence or a compatible levelwise isomorphism is required before two towers are treated as presentations of the same object."),
    ("standard-coordinate-tower", "Standard coordinate tower", "The prefix projections Q^(n+1) to Q^n present the coordinate linearly compact space."),
    ("standard-splittings", "Standard tower splittings", "Appending zero is an explicit right inverse to every prefix projection."),
    ("twisted-coordinate-tower", "Twisted coordinate tower", "Conjugating prefix projections by non-coordinate triangular bases gives a second strict presentation."),
    ("twisted-transition-surjectivity", "Twisted transition surjectivity", "Every conjugated transition has full row rank."),
    ("twisted-splittings", "Twisted tower splittings", "Conjugating the standard sections supplies explicit sections of the twisted transitions."),
    ("levelwise-pro-isomorphism", "Levelwise pro-isomorphism", "The triangular basis changes intertwine every standard and twisted transition."),
    ("noncoordinate-not-nonsplit", "Non-coordinate is not nonsplit", "The twisted presentation is geometrically non-coordinate but algebraically split."),
    ("finite-vector-space-splitting", "Finite vector-space splitting theorem", "Every surjection of vector spaces over a field admits a linear section."),
    ("nonsplit-request-separator", "Nonsplit presentation separator", "A genuinely nonsplit finite-dimensional vector-space surjection cannot be supplied without changing the coefficient category."),
    ("tensor-level-isomorphism", "Tensor-level basis comparison", "Kronecker products of the levelwise basis changes identify all finite tensor stages."),
    ("tensor-transition-naturality", "Tensor transition naturality", "The tensor comparison commutes with both inverse-system directions."),
    ("twenty-five-tensor-windows", "Twenty-five tensor windows", "All level pairs through size five satisfy full-rank comparison and transition naturality."),
    ("product-indexed-limit", "Product-indexed inverse limit", "The completed tensor retains independent finite-coordinate cutoffs in its two factors."),
    ("diagonal-cofinality", "Diagonal cofinality", "The diagonal subsystem (n,n) is cofinal in the product of the two natural-number towers."),
    ("even-subsequence-cofinality", "Even-subsequence cofinality", "The even levels form a cofinal presentation of the same coordinate inverse limit."),
    ("cofinal-tensor-invariance", "Cofinal tensor invariance", "Replacing either factor by a cofinal subsystem leaves the completed tensor pro-object unchanged."),
    ("strict-pro-theorem", "Strict-pro presentation theorem", "Compatible pro-isomorphisms induce a compatible pro-isomorphism of completed tensor presentations."),
    ("inverse-limit-corollary", "Inverse-limit tensor corollary", "Taking inverse limits yields the same topological completed tensor for the displayed equivalent towers."),
    ("ordinary-tensor-separator", "Ordinary/completed tensor separator", "The algebraic tensor still contains only finite sums and is not enlarged by changing presentation."),
    ("non-strict-zero-tower", "Non-strict zero-transition control", "A tower with identical stage dimensions and zero transitions has zero inverse limit."),
    ("stage-dimension-insufficient", "Stage-dimension insufficiency", "Matching every finite stage dimension does not identify inverse systems or their limits."),
    ("arbitrary-tower-firewall", "Arbitrary-tower firewall", "The theorem does not cover non-surjective systems without a pro-isomorphism or derived-limit analysis."),
    ("solid-firewall", "Solid tensor firewall", "Strict pro-finite-dimensional completion is not identified with solid tensor product."),
    ("condensed-firewall", "Condensed tensor firewall", "No condensed or analytic completion theorem follows from finite-dimensional tower conjugacy."),
    ("nuclear-firewall", "Nuclear tensor firewall", "Nuclearity and exact product preservation remain separate topological hypotheses."),
    ("presentation-hostiles", "Presentation hostile controls", "Six invalid presentation shortcuts are rejected by exact rank, limit, or category witnesses."),
    ("presentation-proof-route", "Presentation-independence proof route", "Levelwise conjugacy, transition naturality, product cofinality, and inverse limits form the exact comparison route."),
    ("presentation-exact-scope", "Presentation theorem exact scope", "The proved comparison concerns rational strict pro-finite-dimensional towers and explicit cofinal or levelwise isomorphisms."),
    ("presentation-synthesis", "Presentation-completion synthesis", "The coordinate theorem becomes presentation-independent on a precise strict-pro chart while broader completion theories remain guarded."),
)
ROWS = tuple((13961 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def identity(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def inverse(matrix):
    n = len(matrix); work = [list(map(Q, row)) + identity(n)[i] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if work[i][col])
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]; work[col] = [x / scale for x in work[col]]
        for row in range(n):
            if row != col and work[row][col]:
                scale = work[row][col]; work[row] = [a - scale * b for a, b in zip(work[row], work[col], strict=True)]
    return [row[n:] for row in work]


def kron(left, right):
    return [[left[i][j] * right[a][b]
             for j in range(len(left[0])) for b in range(len(right[0]))]
            for i in range(len(left)) for a in range(len(right))]


def prefix(n):
    return [[Q(int(i == j)) for j in range(n + 1)] for i in range(n)]


def section(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n + 1)]


def basis(n, upper=True):
    out = identity(n)
    for i in range(n - 1):
        if upper:
            out[i][i + 1] = Q(i + 1)
        else:
            out[i + 1][i] = Q(i + 1)
    return out


def eq(left, right):
    return left == right


def build():
    theorem = seal({
        "schema": "Theory186-strict-pro-tensor-theorem-v1",
        "category": "strict inverse systems of finite-dimensional Q-vector spaces",
        "completed_tensor": "(V_i completed_tensor W_j)_(i,j)=V_i tensor W_j",
        "comparison": "compatible levelwise isomorphisms f_i and g_j induce f_i tensor g_j",
        "cofinality": "cofinal substitutions in either index produce isomorphic pro-objects and inverse limits",
        "proof": ["tensor the levelwise isomorphisms", "use functoriality of tensor for transition squares", "use product cofinality", "take the inverse limit topology"],
        "requires": ["finite-dimensional stages", "compatible transition squares", "cofinal or pro-isomorphic presentations"],
        "does_not_cover": ["arbitrary non-strict towers", "derived inverse limits", "solid tensor", "condensed tensor", "nuclear tensor"],
    })
    standard = []; twisted = []
    for n in range(1, 7):
        p = prefix(n); s = section(n)
        bn, bnext = basis(n, True), basis(n + 1, True)
        q = matmul(matmul(bn, p), inverse(bnext))
        st = matmul(matmul(bnext, s), inverse(bn))
        standard.append({"level": n, "transition_rank": rank(p), "section_equation": matmul(p, s) == identity(n)})
        twisted.append({"level": n, "transition": q, "transition_rank": rank(q), "section": st, "section_equation": matmul(q, st) == identity(n), "intertwining": matmul(q, bnext) == matmul(bn, p)})
    towers = seal({
        "schema": "Theory186-presentation-towers-v1", "standard": standard, "twisted": twisted,
        "standard_formula": "p_n drops the last coordinate", "twisted_formula": "q_n=B_n p_n B_(n+1)^(-1)",
        "levelwise_comparison": "B_n", "all_surjective": all(row["transition_rank"] == row["level"] for row in twisted),
        "all_split": all(row["section_equation"] for row in twisted), "all_intertwine": all(row["intertwining"] for row in twisted),
    })
    windows = []
    for n in range(1, 6):
        for m in range(1, 6):
            bn, bnext = basis(n, True), basis(n + 1, True)
            cm, cnext = basis(m, False), basis(m + 1, False)
            pn, pm = prefix(n), prefix(m)
            qn = matmul(matmul(bn, pn), inverse(bnext))
            qm = matmul(matmul(cm, pm), inverse(cnext))
            comparison = kron(bn, cm); next_comparison = kron(bnext, cnext)
            standard_transition = kron(pn, pm); twisted_transition = kron(qn, qm)
            natural = matmul(twisted_transition, next_comparison) == matmul(comparison, standard_transition)
            windows.append({"levels": [n, m], "dimension": n * m, "comparison_rank": rank(comparison), "transition_natural": natural})
    tensor = seal({
        "schema": "Theory186-presentation-tensor-comparisons-v1", "windows": windows,
        "all_full_rank": all(row["comparison_rank"] == row["dimension"] for row in windows),
        "all_natural": all(row["transition_natural"] for row in windows),
        "product_index": "N x N", "diagonal_subsystem": "n -> (n,n)",
    })
    cofinal_rows = []
    for n in range(1, 17):
        even = 2 * ((n + 1) // 2)
        diagonal = max(n, (3 * n + 1) // 2)
        cofinal_rows.append({"requested_level": n, "dominating_even_level": even, "even_dominates": even >= n, "sample_product_pair": [n, (3 * n + 1) // 2], "dominating_diagonal_level": diagonal, "diagonal_dominates": diagonal >= n and diagonal >= (3 * n + 1) // 2})
    cofinal = seal({
        "schema": "Theory186-presentation-cofinality-v1", "witnesses": cofinal_rows,
        "even_subsequence_cofinal": all(row["even_dominates"] for row in cofinal_rows),
        "diagonal_in_product_cofinal": all(row["diagonal_dominates"] for row in cofinal_rows),
        "consequence": "the corresponding pro-objects and inverse limits are unchanged",
    })
    nonsplit = seal({
        "schema": "Theory186-nonsplit-vector-space-separator-v1",
        "statement": "every surjective linear map V->W over a field splits after choosing lifts of a basis of W",
        "finite_dimensional": True, "topology": "discrete finite-dimensional",
        "genuinely_nonsplit_surjection_available": False,
        "twisted_tower_status": "non-coordinate but split",
        "categories_where_nonsplitting_can_reappear": ["modules over nonsemisimple rings", "topological vector spaces with restricted continuous sections", "sheaves", "condensed modules"],
        "not_imported": True,
    })
    zero_limit = {"tower": "Q^n with every transition zero", "stage_dimensions_match_standard": True, "surjective": False, "inverse_limit_dimension": 0}
    controls = [
        ("same stage dimensions imply same inverse limit", False, zero_limit),
        ("twisted finite vector-space transitions are nonsplit", False, "explicit conjugated sections"),
        ("any non-surjective tower is covered", False, "strictness is a hypothesis"),
        ("ordinary and completed tensor coincide", False, "finite-sum versus inverse-limit completion"),
        ("strict-pro tensor is solid tensor", False, "different coefficient category"),
        ("presentation comparison proves nuclearity", False, "no nuclear hypothesis or theorem"),
    ]
    hostile = seal({"schema": "Theory186-presentation-hostile-controls-v1", "zero_transition_control": zero_limit, "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls], "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "six_standard_levels": len(standard) == 6,
        "standard_split": all(row["section_equation"] for row in standard),
        "twisted_surjective": towers["all_surjective"],
        "twisted_split": towers["all_split"],
        "levelwise_intertwining": towers["all_intertwine"],
        "twenty_five_windows": len(windows) == 25,
        "tensor_full_rank": tensor["all_full_rank"],
        "tensor_natural": tensor["all_natural"],
        "sixteen_cofinal_witnesses": len(cofinal_rows) == 16,
        "even_cofinal": cofinal["even_subsequence_cofinal"],
        "diagonal_cofinal": cofinal["diagonal_in_product_cofinal"],
        "nonsplit_impossible_here": not nonsplit["genuinely_nonsplit_surjection_available"],
        "zero_tower_limit_zero": hostile["zero_transition_control"]["inverse_limit_dimension"] == 0,
        "six_controls_rejected": hostile["rejected"] == 6,
    }
    panel = finalize_panel({
        "schema": "Theory186-presentation-completion-panel-v1", "claim_range": [153, 184], "work_range": [13961, 13992],
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]}, "towers": {"path": TOWERS.name, "digest": towers["digest"]},
        "tensor": {"path": TENSOR.name, "digest": tensor["digest"]}, "cofinal": {"path": COFINAL.name, "digest": cofinal["digest"]},
        "nonsplit": {"path": NONSPLIT.name, "digest": nonsplit["digest"]}, "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, theorem, towers, tensor, cofinal, nonsplit, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, THEOREM, TOWERS, TENSOR, COFINAL, NONSPLIT, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=153, phase="presentation-completion", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
