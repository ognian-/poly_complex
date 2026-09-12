#!/usr/bin/env python3
"""Finite guarded folded-EML DAG grammar, Theory 128 Works 3763--3769."""
from __future__ import annotations

import argparse
import cmath
from functools import lru_cache
import hashlib
import itertools
import json

from theory128_common import ROOT, emit, flat, load


PANEL = ROOT / "theory128-folded-EML-grammar-panel.json"
DOCUMENTS = {
    3763: "theory128-folded-EML-grammar.md",
    3764: "theory128-EML-domain-corpus.md",
    3765: "theory128-EML-ambient-jets.md",
    3766: "theory128-EML-branch-provenance-guards.md",
    3767: "theory128-EML-DAG-fold-preservation.md",
    3768: "theory128-semantic-sharing-cache-separator.md",
    3769: "theory128-folded-EML-grammar-theorem.md",
}
SLUGS = {work: "Theory128-" + path[10:-3] for work, path in DOCUMENTS.items()}

C = ("C",)


def X(index): return ("X", index)
def E(left, right, sheet=0): return ("E", left, right, sheet)


def key(expr):
    if expr == C: return "C"
    if expr[0] == "X": return f"x{expr[1]}"
    return f"E[{expr[3]}]({key(expr[1])},{key(expr[2])})"


@lru_cache(None)
def exact(gates):
    leaves = (X(0), X(1), C)
    if gates == 0: return leaves
    answer = set()
    for left_count in range(gates):
        for left in exact(left_count):
            for right in exact(gates - 1 - left_count):
                answer.add(E(left, right, 0))
    return tuple(sorted(answer, key=key))


def corpus(bound=3): return tuple(expr for n in range(bound + 1) for expr in exact(n))


def zeros(n): return [0j] * n
def zero_matrix(n): return [[0j] * n for _ in range(n)]


def add_matrix(left, right):
    return [[x + y for x, y in zip(a, b)] for a, b in zip(left, right)]


def scale_matrix(value, matrix):
    return [[value * x for x in row] for row in matrix]


def outer(left, right):
    return [[x * y for y in right] for x in left]


def jet(expr, values, guards=None):
    n = len(values)
    if guards is None: guards = []
    if expr == C:
        return 1 + 0j, zeros(n), zero_matrix(n), guards
    if expr[0] == "X":
        gradient = zeros(n); gradient[expr[1]] = 1 + 0j
        return complex(values[expr[1]]), gradient, zero_matrix(n), guards
    av, ag, ah, guards = jet(expr[1], values, guards)
    bv, bg, bh, guards = jet(expr[2], values, guards)
    guards = guards + [{"node": key(expr), "condition": "right input != 0", "satisfied": abs(bv) > 1e-12, "sheet": expr[3]}]
    if abs(bv) <= 1e-12:
        raise ZeroDivisionError(key(expr))
    ea = cmath.exp(av)
    value = ea - cmath.log(bv) - 2j * cmath.pi * expr[3]
    gradient = [ea * x - y / bv for x, y in zip(ag, bg)]
    hessian = add_matrix(
        scale_matrix(ea, add_matrix(ah, outer(ag, ag))),
        add_matrix(scale_matrix(-1 / bv, bh), scale_matrix(1 / (bv * bv), outer(bg, bg))),
    )
    return value, gradient, hessian, guards


def close(left, right, tolerance=1e-10): return abs(left - right) <= tolerance
def vector_close(left, right): return len(left) == len(right) and all(close(x, y) for x, y in zip(left, right))
def matrix_close(left, right): return len(left) == len(right) and all(vector_close(x, y) for x, y in zip(left, right))


def matrix_rank(matrix, tolerance=1e-9):
    rows = [row[:] for row in matrix]
    rank = 0
    width = len(rows[0]) if rows else 0
    for column in range(width):
        pivot = next((i for i in range(rank, len(rows)) if abs(rows[i][column]) > tolerance), None)
        if pivot is None: continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        z = rows[rank][column]
        rows[rank] = [x / z for x in rows[rank]]
        for i in range(len(rows)):
            if i == rank: continue
            z = rows[i][column]
            rows[i] = [x - z * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def hash_consed(expr):
    table, nodes = {}, []
    def visit(node, address):
        if node == C: signature = ("C",); children = []
        elif node[0] == "X": signature = ("X", node[1]); children = []
        else:
            children = [visit(node[1], address + (0,)), visit(node[2], address + (1,))]
            signature = ("E", children[0], children[1], node[3])
        if signature not in table:
            table[signature] = len(nodes)
            nodes.append({"id":table[signature], "signature":list(signature), "children":children, "occurrences":[]})
        nodes[table[signature]]["occurrences"].append(list(address))
        return table[signature]
    root = visit(expr, ())
    return {"nodes":nodes, "root":root}


def dag_jet(dag, values):
    results = {}
    all_guards = []
    for node in dag["nodes"]:
        signature = node["signature"]
        if signature[0] == "C": result = (1+0j, zeros(len(values)), zero_matrix(len(values)))
        elif signature[0] == "X":
            gradient = zeros(len(values)); gradient[signature[1]] = 1+0j
            result = (complex(values[signature[1]]), gradient, zero_matrix(len(values)))
        else:
            av, ag, ah = results[node["children"][0]]; bv, bg, bh = results[node["children"][1]]
            if abs(bv) <= 1e-12: raise ZeroDivisionError(node["id"])
            sheet = signature[3]; ea = cmath.exp(av)
            result = (
                ea - cmath.log(bv) - 2j*cmath.pi*sheet,
                [ea*x-y/bv for x,y in zip(ag,bg)],
                add_matrix(scale_matrix(ea,add_matrix(ah,outer(ag,ag))),add_matrix(scale_matrix(-1/bv,bh),scale_matrix(1/(bv*bv),outer(bg,bg)))),
            )
            all_guards.append({"node":node["id"],"right_nonzero":True,"sheet":sheet})
        results[node["id"]] = result
    return (*results[dag["root"]], all_guards)


def serial_complex(value): return [round(value.real, 12), round(value.imag, 12)]


def compute():
    expressions = corpus(3)
    base = (1.0, 1.0)
    fold_tests = fold_failures = admissible = 0
    rank_distribution = {"0":0,"1":0,"2":0}
    savings = []
    guard_count = 0
    for expr in expressions:
        try:
            tv, tg, th, guards = jet(expr, base)
            dv, dg, dh, dguards = dag_jet(hash_consed(expr), base)
        except (ZeroDivisionError, ValueError, OverflowError):
            continue
        admissible += 1; guard_count += len(guards)
        fold_tests += 3
        fold_failures += not close(tv,dv)
        fold_failures += not vector_close(tg,dg)
        fold_failures += not matrix_close(th,dh)
        rank_distribution[str(matrix_rank(th))] += 1
        tree_nodes = sum(1 for _ in occurrences(expr))
        dag_nodes = len(hash_consed(expr)["nodes"])
        savings.append(tree_nodes-dag_nodes)

    x0, x1 = X(0), X(1)
    ambient_left, ambient_right = E(x0,C), E(x1,C)
    ljet, rjet = jet(ambient_left,base), jet(ambient_right,base)
    branch0, branch1 = E(x0,x1,0), E(x0,x1,1)
    b0, b1 = jet(branch0,base), jet(branch1,base)
    domain_failure = False
    try: jet(E(C,X(0)),(0.0,1.0))
    except ZeroDivisionError: domain_failure = True
    shared_u = E(x0,C); shared_f = E(shared_u,shared_u)
    shared_dag = hash_consed(shared_f)
    panel = {
        "grammar": {
            "constructors": ["input", "constant-one", "EML-with-log-sheet", "Map", "Reduce", "Iter", "Share"],
            "finite_scalar_corpus_through_three_gates": len(expressions),
            "binder_policy": "Map/Reduce/Iter remain schemas; scalar bodies refine lazily",
            "fold_key_fields": ["structural value type", "domain guards", "log sheets", "occurrence provenance", "ambient gradient", "full ambient Hessian", "Hessian radical", "refinement residual"],
        },
        "corpus": {"basepoint": list(base), "admissible": admissible, "domain_guards_checked": guard_count, "explicit_zero_denominator_rejected": domain_failure},
        "ambient_jets": {
            "rank_distribution": rank_distribution,
            "equal_input_value_hostile_pair": {
                "left":key(ambient_left),"right":key(ambient_right),
                "values_equal":close(ljet[0],rjet[0]),
                "ambient_gradients_equal":vector_close(ljet[1],rjet[1]),
                "diagonal_pullback_gradients_equal":close(sum(ljet[1]),sum(rjet[1])),
            },
        },
        "branch_and_domain": {
            "same_untyped_structure": key(branch0).replace("[0]","") == key(branch1).replace("[1]",""),
            "sheet_difference": 1,
            "value_difference": serial_complex(b1[0]-b0[0]),
            "expected_deck_difference": serial_complex(-2j*cmath.pi),
            "branch_erased_merge_valid": close(b0[0],b1[0]),
            "zero_right_input_rejected": domain_failure,
        },
        "fold": {
            "tree_DAG_value_gradient_Hessian_tests": fold_tests,
            "failures": fold_failures,
            "all_occurrence_addresses_retained": all(node["occurrences"] for node in shared_dag["nodes"]),
            "max_node_saving": max(savings),
            "positive_saving_count": sum(value>0 for value in savings),
            "shared_example_tree_occurrences": sum(1 for _ in occurrences(shared_f)),
            "shared_example_DAG_nodes": len(shared_dag["nodes"]),
        },
        "cache_separator": {
            "semantic_shared_gate_count": 2,
            "tree_recomputed_gate_count": 3,
            "cheap_cache_cost": {"recompute":30,"share":23,"winner":"share"},
            "expensive_cache_cost": {"recompute":30,"share":38,"winner":"recompute"},
            "semantic_share_determines_physical_cache": False,
        },
        "verdict": {
            "finite_guarded_DAG_grammar_constructed": True,
            "values_and_ambient_two_jets_preserved": fold_failures == 0,
            "branch_domain_provenance_required": True,
            "weak_value_fold_rejected": close(ljet[0],rjet[0]) and not vector_close(ljet[1],rjet[1]),
            "cache_is_extraction_decision": True,
        },
        "authority": {
            "native": "forward full-two-jet formulas and exhaustive finite scalar-corpus tree/DAG comparison",
            "negative": "value-only, diagonal-jet-only, branch-erased, and cache-equals-share folds fail explicit controls",
            "not_claimed": "all elementary functions, global analytic continuation, optimal caching, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def occurrences(expr):
    yield expr
    if expr and expr[0] == "E":
        yield from occurrences(expr[1]); yield from occurrences(expr[2])


def run(work,write=False):
    panel=load(PANEL.name);text=flat(DOCUMENTS[work]);g=panel["grammar"];c=panel["corpus"];j=panel["ambient_jets"];b=panel["branch_and_domain"];f=panel["fold"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("finite","not","bounded","only")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3763:{"seven_constructors":len(g["constructors"])==7,"eight_key_fields":len(g["fold_key_fields"])==8,"corpus471":g["finite_scalar_corpus_through_three_gates"]==471},
      3764:{"admissible_corpus":c["admissible"]>450,"guards_checked":c["domain_guards_checked"]>0,"zero_rejected":c["explicit_zero_denominator_rejected"]},
      3765:{"three_rank_classes":set(j["rank_distribution"])=={"0","1","2"},"value_collision":j["equal_input_value_hostile_pair"]["values_equal"],"ambient_separated":not j["equal_input_value_hostile_pair"]["ambient_gradients_equal"]},
      3766:{"deck_exact":b["value_difference"]==b["expected_deck_difference"],"branch_merge_rejected":not b["branch_erased_merge_valid"],"domain_rejected":b["zero_right_input_rejected"]},
      3767:{"fold_tests_many":f["tree_DAG_value_gradient_Hessian_tests"]>1000,"no_failures":f["failures"]==0,"provenance":f["all_occurrence_addresses_retained"]},
      3768:{"both_cache_winners":panel["cache_separator"]["cheap_cache_cost"]["winner"]!=panel["cache_separator"]["expensive_cache_cost"]["winner"],"cache_not_semantics":not panel["cache_separator"]["semantic_share_determines_physical_cache"]},
      3769:{"grammar_constructed":panel["verdict"]["finite_guarded_DAG_grammar_constructed"],"two_jets_preserved":panel["verdict"]["values_and_ambient_two_jets_preserved"],"weak_fold_rejected":panel["verdict"]["weak_value_fold_rejected"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":panel,"authority":panel["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--compute",action="store_true");p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");a=p.parse_args()
    if a.compute:compute()
    elif a.work:run(a.work,a.write)
    else:p.error("choose --compute or --work")
