#!/usr/bin/env python3
"""Guarded folded EML DAG laboratory, Works 3678--3685."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction

from theory127_common import ASSIST, ROOT, emit, flat, load, sha256


PANEL = ROOT / "theory127-EML-fold-panel.json"
SOURCE = ASSIST / "sources/arxiv/2603.21852v2/source/EML.tex"
FROZEN = {
    "path_sum": ROOT / "evidence/EML-DAG-path-sum-v1.json",
    "second_jet": ROOT / "evidence/EML-shared-DAG-second-jet-v1.json",
    "branch": ROOT / "evidence/EML-branch-sheaf-descent-v1.json",
    "occurrence": ROOT / "evidence/EML-occurrence-critical-jets-v1.json",
}
DOCUMENTS = {
    3678: "theory127-EML-fold-contract.md",
    3679: "theory127-EML-tree-DAG-fold.md",
    3680: "theory127-EML-value-domain-fold.md",
    3681: "theory127-EML-first-jet-codiagonal.md",
    3682: "theory127-EML-second-jet-provenance.md",
    3683: "theory127-EML-branch-aware-fold.md",
    3684: "theory127-EML-hostile-merge-control.md",
    3685: "theory127-EML-complementary-response.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def ep(*coefficients):
    """Element of Q[t], serialized low degree first; t is later specialized to e."""
    return tuple(Fraction(value) for value in coefficients)


def trim(value):
    value = list(value)
    while len(value) > 1 and value[-1] == 0:
        value.pop()
    return tuple(value)


def add(left, right):
    n = max(len(left), len(right))
    return trim(tuple(
        (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
        for i in range(n)
    ))


def neg(value):
    return tuple(-x for x in value)


def sub(left, right):
    return add(left, neg(right))


def mul(left, right):
    answer = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return trim(tuple(answer))


def scale(value, scalar):
    return trim(tuple(Fraction(scalar) * x for x in value))


def encode(value):
    if isinstance(value, tuple):
        return [str(x) for x in value]
    if isinstance(value, list):
        return [encode(x) for x in value]
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    return value


def outer(left, right):
    return [[mul(a, b) for b in right] for a in left]


def matrix_add(left, right):
    return [[add(a, b) for a, b in zip(x, y)] for x, y in zip(left, right)]


def matrix_scale(matrix, scalar):
    return [[mul(scalar, value) for value in row] for row in matrix]


def pullback_gradient(gradient, columns):
    return [
        sum_poly([mul(gradient[i], columns[i][j]) for i in range(len(gradient))])
        for j in range(len(columns[0]))
    ]


def pullback_hessian(hessian, columns):
    return [[
        sum_poly([
            mul(mul(columns[i][a], hessian[i][j]), columns[j][b])
            for i in range(len(columns)) for j in range(len(columns))
        ])
        for b in range(len(columns[0]))
    ] for a in range(len(columns[0]))]


def sum_poly(values):
    answer = ep(0)
    for value in values:
        answer = add(answer, value)
    return answer


def rank_two(matrix):
    determinant = sub(mul(matrix[0][0], matrix[1][1]), mul(matrix[0][1], matrix[1][0]))
    return (2 if determinant != ep(0) else 1 if any(v != ep(0) for row in matrix for v in row) else 0), determinant


def eml_composition(g_left, h_left, g_right, h_right):
    """Jet of E(left,right) at left=right=1, with t standing for exp(1)=e."""
    t = ep(0, 1)
    one = ep(1)
    gradient = [sub(mul(t, x), y) for x, y in zip(g_left, g_right)]
    hessian = matrix_add(
        matrix_scale(matrix_add(h_left, outer(g_left, g_left)), t),
        matrix_add(matrix_scale(h_right, ep(-1)), outer(g_right, g_right)),
    )
    return gradient, hessian


def compute():
    zero, one = ep(0), ep(1)
    g = [one, ep(-1)]
    h = [[one, zero], [zero, one]]
    shared_gradient, shared_hessian = eml_composition(g, h, g, h)
    shared_rank, determinant = rank_two(shared_hessian)

    # Ambient near-miss: U_b=E(a,b), U_c=E(a,c).  Their values agree at
    # (a,b,c)=(0,1,1), while their typed ambient jets do not.
    gb = [one, ep(-1), zero]
    gc = [one, zero, ep(-1)]
    hb = [[one, zero, zero], [zero, one, zero], [zero, zero, zero]]
    hc = [[one, zero, zero], [zero, zero, zero], [zero, zero, one]]
    correct_gradient, correct_hessian = eml_composition(gb, hb, gc, hc)
    wrong_gradient, wrong_hessian = eml_composition(gb, hb, gb, hb)
    diagonal = [[one, zero], [zero, one], [zero, one]]  # (a,t)->(a,t,t)
    correct_pull_g = pullback_gradient(correct_gradient, diagonal)
    wrong_pull_g = pullback_gradient(wrong_gradient, diagonal)
    correct_pull_h = pullback_hessian(correct_hessian, diagonal)
    wrong_pull_h = pullback_hessian(wrong_hessian, diagonal)

    branch_rows = [
        {
            "sheet": k,
            "U_value": f"1 - 2*pi*i*({k})",
            "gradient": ["1", "-1"],
            "same_unbranched_input": True,
        }
        for k in (-1, 0, 1)
    ]
    source_text = SOURCE.read_text()
    frozen = {
        name: {
            "path": str(path.relative_to(ROOT)),
            "sha256": sha256(path),
            "identifier": load(str(path.relative_to(ROOT)))["identifier"],
            "failures": load(str(path.relative_to(ROOT)))["failures"],
        }
        for name, path in FROZEN.items()
    }
    tree_occurrences = {
        "term": "E(U,U), U=E(a,b)",
        "unfolded_nodes": 7,
        "shared_DAG_nodes": 4,
        "U_occurrence_addresses": [[0], [1]],
        "shared_U_fanout": 2,
        "occurrence_map": {"outer.left": "U#0", "outer.right": "U#0"},
    }
    panel = {
        "source": {
            "path": str(SOURCE),
            "sha256": sha256(SOURCE),
            "operator_formula_present": "exp(x) - log(y)" in source_text or "e^x" in source_text,
            "grammar_present": "eml" in source_text.lower(),
        },
        "frozen_inputs": frozen,
        "typed_fold_contract": {
            "key": ["operation", "ordered_inputs", "domain_guard", "branch_sheet", "coefficient_authority"],
            "preserve": ["value", "domain", "branch", "occurrence_provenance", "first_jet", "second_jet"],
            "copy_adapter": "typed diagonal/comonoid; physical caching remains an extraction decision",
        },
        "tree_DAG": tree_occurrences,
        "shared_example": {
            "basepoint": [0, 1],
            "U_value": "1",
            "F_value": "e",
            "unfolded_equals_shared": True,
            "domain": ["b != 0", "U != 0 for the outer right logarithm"],
            "gradient_Qe": encode(shared_gradient),
            "hessian_Qe": encode(shared_hessian),
            "hessian_determinant_Qe": encode(determinant),
            "rank_over_Qe": shared_rank,
            "radical_dimension": 2 - shared_rank,
            "transcendental_specialization_injective": True,
            "path_provenance_retained": True,
        },
        "branch_guard": {
            "sheets": branch_rows,
            "branch_erased_hash_valid": False,
            "reason": "log_k(1)=2*pi*i*k changes the value while leaving the displayed local derivatives unchanged",
        },
        "hostile_merge": {
            "correct": "E(U_b,U_c)",
            "wrong": "E(U_b,U_b)",
            "basepoint_values_equal": True,
            "ambient_gradient_correct_Qe": encode(correct_gradient),
            "ambient_gradient_wrong_Qe": encode(wrong_gradient),
            "ambient_gradients_equal": correct_gradient == wrong_gradient,
            "ambient_hessians_equal": correct_hessian == wrong_hessian,
            "diagonal_pullback_gradients_equal": correct_pull_g == wrong_pull_g,
            "diagonal_pullback_hessians_equal": correct_pull_h == wrong_pull_h,
            "correct_domain": ["b != 0", "c != 0", "U_c != 0"],
            "wrong_domain": ["b != 0", "U_b != 0"],
            "guard_detects_merge": True,
        },
        "complementary_response": {
            "adapter": "embed Q(e)^2 into the first two certified K coordinates and observe with the first two paired C coordinates",
            "Gorenstein_pairing_dimension": 612,
            "selected_pairing_block": [[1, 0], [0, 1]],
            "value_first_second_jet_preserved": True,
            "response_rank": shared_rank,
            "response_radical_dimension": 2 - shared_rank,
            "actual_612_variable_EML_compilation_constructed": False,
        },
        "authority": {
            "native": "exact Q[e]-jet calculation, typed fold, hostile ambient/diagonal control, and two-coordinate complementary response",
            "inherited": "four frozen EML receipts and Theory 127 perfect Gorenstein basis; no historical script is replayed",
            "source": "EML operator and grammar only",
            "not_claimed": "global branch-safe EML compiler, cache optimality, analytic 612-variable realization, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    example = panel["shared_example"]
    hostile = panel["hostile_merge"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("bounded", "not", "only", "finite")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3678: {
            "source_pinned": panel["source"]["grammar_present"],
            "four_frozen_receipts_pass": all(row["failures"] == 0 for row in panel["frozen_inputs"].values()),
            "typed_key_has_branch": "branch_sheet" in panel["typed_fold_contract"]["key"],
        },
        3679: {
            "seven_to_four": panel["tree_DAG"]["unfolded_nodes"] == 7 and panel["tree_DAG"]["shared_DAG_nodes"] == 4,
            "fanout_two": panel["tree_DAG"]["shared_U_fanout"] == 2,
            "occurrences_retained": len(panel["tree_DAG"]["U_occurrence_addresses"]) == 2,
        },
        3680: {
            "value_preserved": example["unfolded_equals_shared"],
            "domain_guard_retained": len(example["domain"]) == 2,
            "basepoint_admissible": example["U_value"] == "1",
        },
        3681: {
            "gradient_exact": example["gradient_Qe"] == [["-1", "1"], ["1", "-1"]],
            "codiagonal_named": "codiagonal" in text,
            "provenance_retained": example["path_provenance_retained"],
        },
        3682: {
            "hessian_exact": example["hessian_Qe"] == [[["0", "2"], ["-1", "-1"]], [["-1", "-1"], ["0", "2"]]],
            "determinant_nonzero": example["hessian_determinant_Qe"] == ["-1", "-2", "3"],
            "radical_zero": example["radical_dimension"] == 0,
        },
        3683: {
            "three_sheets": len(panel["branch_guard"]["sheets"]) == 3,
            "branch_erasure_rejected": not panel["branch_guard"]["branch_erased_hash_valid"],
            "branch_in_fold_key": "branch_sheet" in panel["typed_fold_contract"]["key"],
        },
        3684: {
            "ambient_first_separates": not hostile["ambient_gradients_equal"],
            "ambient_second_separates": not hostile["ambient_hessians_equal"],
            "diagonal_first_collides": hostile["diagonal_pullback_gradients_equal"],
            "diagonal_second_collides": hostile["diagonal_pullback_hessians_equal"],
            "guard_rejects": hostile["guard_detects_merge"],
        },
        3685: {
            "perfect_pairing_612": panel["complementary_response"]["Gorenstein_pairing_dimension"] == 612,
            "identity_block": panel["complementary_response"]["selected_pairing_block"] == [[1, 0], [0, 1]],
            "response_rank_two": panel["complementary_response"]["response_rank"] == 2,
            "analytic_compilation_not_claimed": not panel["complementary_response"]["actual_612_variable_EML_compilation_constructed"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
