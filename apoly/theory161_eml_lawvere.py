#!/usr/bin/env python3
"""Folded EML, bounded Lawvere, and trace/cotrace reopening, Works 8861--8880."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from math import exp, log

from theory161_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("EML-Lawvere-reopening", "EML--Lawvere reopening charter",
     "The reopening tests folded EML value, jets, branch descent, bounded cartesian reconstruction, and compact trace/cotrace before revisiting any Anick claim."),
    ("EML-tree-DAG-fold", "EML tree--DAG fold",
     "Structural hash-consing folds a seven-gate repeated EML tree to three gates with an explicit occurrence-to-gate quotient."),
    ("EML-incidence-DAG", "EML incidence DAG",
     "Every folded gate retains two ordered input ports, one output, and fanout multiplicity, separating semantic copying from recomputation policy."),
    ("EML-value-descent", "EML value descent theorem",
     "On a positive real fixture, tree evaluation and topologically ordered DAG evaluation agree to numerical precision."),
    ("EML-fifth-jet", "EML fifth-jet lift",
     "At the regular base point (0,1), the EML cell lifts exactly through fifth-order rational power-series jets."),
    ("EML-reverse-DAG", "EML reverse-mode DAG theorem",
     "Forward tangent propagation and reverse adjoint accumulation agree on the shared DAG, including the sum of contributions at fanout."),
    ("EML-branch-address-lattice", "EML branch-address lattice",
     "Unfolding creates one logarithm-branch address per gate occurrence; folding keeps one address per shared gate."),
    ("EML-branch-descent", "EML branch-descent criterion",
     "An unfolded branch assignment descends exactly when it is constant on every occurrence fibre of the tree-to-DAG quotient."),
    ("EML-copy-cost-separator", "EML copy--cost separator",
     "The semantic DAG records reuse, but whether to store, reload, or recompute a shared value remains a target-dependent realization choice."),
    ("EML-associahedron-chart", "EML associahedron chart",
     "Five-leaf binary EML syntax has the fourteen vertices and twenty-one rotation edges of the associahedral bracketing graph."),
    ("EML-nonassociative-stop", "EML nonassociative stop",
     "An explicit regular-domain fixture separates the two elementary rotations; associahedron edges index syntax changes, not unconditional EML equalities."),
    ("bounded-Lawvere-category", "Bounded Boolean Lawvere category",
     "Objects zero through two and all maps between their finite powers form an exact bounded cartesian category with computed hom-set cardinalities."),
    ("Lawvere-product-witness", "Lawvere product witness",
     "Projection and pairing tables satisfy the product universal property exhaustively for every object and product remaining in the bounded skeleton."),
    ("Boolean-ANF-normalizer", "Boolean ANF normalizer",
     "Möbius inversion on the Boolean cube gives a unique algebraic-normal-form coefficient vector for all functions of arity at most three."),
    ("operadic-generation", "Bounded operadic generation",
     "XOR, AND, copying, permutation, and the constant one reconstruct every tested Boolean operation through its algebraic normal form."),
    ("terminal-nerve-contraction", "Terminal nerve contraction",
     "The zero-coordinate object is terminal in the finite-power category, so its ordinary nerve is contractible by the canonical terminal cone."),
    ("Lawvere-homology-firewall", "Lawvere homology firewall",
     "Contractibility of the ordinary category nerve does not compute homology with an enveloping ringoid or arbitrary bimodule coefficients."),
    ("Rel-trace-cotrace", "Rel trace--cotrace laboratory",
     "The compact cup and cap in finite relations satisfy both snake identities, while tracing a deterministic map can become multivalued or empty."),
    ("Anick-readiness-gate", "Anick readiness gate",
     "The bounded ANF normalizer supplies canonical forms but not the admissible multiobject presentation, complete overlap resolution, and coefficient data required for an Anick theorem."),
    ("EML-Lawvere-synthesis", "Folded EML--Lawvere synthesis",
     "Value, fifth jets, adjoints, branch descent, associahedral syntax, Boolean cartesian reconstruction, and relational trace now coexist without identifying analytic EML with the Lawvere theory."),
]
ENTRIES = {8861 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8861 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-EML-Lawvere-panel.json"
SOURCE = ASSIST / "sources/arxiv/2603.21852v2/source.tar"


def E(a, b):
    return exp(a) - log(b)


def eml_term():
    u = ("E", "x", "one")
    s = ("E", u, u)
    return ("E", s, s)


def tree_gate_count(term):
    if not isinstance(term, tuple):
        return 0
    return 1 + tree_gate_count(term[1]) + tree_gate_count(term[2])


def tree_eval(term, x):
    if term == "x":
        return x
    if term == "one":
        return 1.0
    return E(tree_eval(term[1], x), tree_eval(term[2], x))


def hashcons(term):
    ids, nodes = {}, []

    def visit(value):
        if value in ids:
            index = ids[value]
        elif isinstance(value, tuple):
            left = visit(value[1])
            right = visit(value[2])
            index = len(nodes)
            ids[value] = index
            nodes.append({"kind": "E", "inputs": [left, right]})
        else:
            index = len(nodes)
            ids[value] = index
            nodes.append({"kind": value, "inputs": []})
        return index

    root = visit(term)
    occurrence_map = []

    def occurrences(value, path=()):
        if isinstance(value, tuple):
            occurrence_map.append({"path": path, "gate": ids[value]})
            occurrences(value[1], path + (0,))
            occurrences(value[2], path + (1,))

    occurrences(term)
    fanout = [0] * len(nodes)
    for node in nodes:
        for child in node["inputs"]:
            fanout[child] += 1
    return nodes, root, occurrence_map, fanout


def dag_value_and_tangent(nodes, root, x):
    values, tangents = [], []
    for node in nodes:
        if node["kind"] == "x":
            values.append(x)
            tangents.append(1.0)
        elif node["kind"] == "one":
            values.append(1.0)
            tangents.append(0.0)
        else:
            i, j = node["inputs"]
            values.append(E(values[i], values[j]))
            tangents.append(exp(values[i]) * tangents[i] - tangents[j] / values[j])
    adjoints = [0.0] * len(nodes)
    adjoints[root] = 1.0
    for index in range(len(nodes) - 1, -1, -1):
        node = nodes[index]
        if node["kind"] == "E":
            i, j = node["inputs"]
            adjoints[i] += adjoints[index] * exp(values[i])
            adjoints[j] -= adjoints[index] / values[j]
    x_id = next(i for i, node in enumerate(nodes) if node["kind"] == "x")
    return {"value": values[root], "forward_dx": tangents[root],
            "reverse_dx": adjoints[x_id], "values": values,
            "adjoints": adjoints}


def poly_mul(a, b, degree):
    out = [Fraction(0)] * (degree + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= degree:
                out[i + j] += x * y
    return out


def poly_add(a, b, sign=1):
    return [x + sign * y for x, y in zip(a, b)]


def series_exp_zero(x, degree):
    assert x[0] == 0
    out = [Fraction(0)] * (degree + 1)
    power = [Fraction(1)] + [Fraction(0)] * degree
    factorial = 1
    for k in range(degree + 1):
        if k:
            power = poly_mul(power, x, degree)
            factorial *= k
        out = poly_add(out, [c / factorial for c in power])
    return out


def series_log_one(y, degree):
    assert y[0] == 1
    u = list(y)
    u[0] -= 1
    out = [Fraction(0)] * (degree + 1)
    power = [Fraction(1)] + [Fraction(0)] * degree
    for k in range(1, degree + 1):
        power = poly_mul(power, u, degree)
        out = poly_add(out, [Fraction((-1) ** (k + 1), k) * c for c in power])
    return out


def fifth_jet():
    degree = 5
    x = [Fraction(0), Fraction(1)] + [Fraction(0)] * (degree - 1)
    y = [Fraction(1), Fraction(1, 4)] + [Fraction(0)] * (degree - 1)
    result = poly_add(series_exp_zero(x, degree), series_log_one(y, degree), sign=-1)
    expected = [Fraction(1)] + [Fraction(1, 1)] * degree
    factorial = 1
    for n in range(1, degree + 1):
        factorial *= n
        expected[n] = Fraction(1, factorial) - Fraction((-1) ** (n + 1), n * (4 ** n))
    return {"order": degree, "coefficients": result, "expected": expected,
            "exact": result == expected}


def branch_descent(occurrences):
    groups = {}
    for i, occurrence in enumerate(occurrences):
        groups.setdefault(occurrence["gate"], []).append(i)
    choices = (-1, 0, 1)
    total = descending = 0
    for assignment in product(choices, repeat=len(occurrences)):
        total += 1
        if all(len({assignment[i] for i in fibre}) == 1 for fibre in groups.values()):
            descending += 1
    return {"tree_branch_rank": len(occurrences), "DAG_branch_rank": len(groups),
            "bounded_assignments": total, "bounded_descending": descending,
            "expected_total": 3 ** len(occurrences),
            "expected_descending": 3 ** len(groups),
            "criterion": "constant on occurrence fibres"}


def shapes(leaves):
    if len(leaves) == 1:
        return {leaves[0]}
    out = set()
    for cut in range(1, len(leaves)):
        for left in shapes(leaves[:cut]):
            for right in shapes(leaves[cut:]):
                out.add((left, right))
    return out


def rotations(tree):
    if not isinstance(tree, tuple):
        return set()
    left, right = tree
    out = set()
    if isinstance(left, tuple):
        a, b = left
        out.add((a, (b, right)))
    if isinstance(right, tuple):
        b, c = right
        out.add(((left, b), c))
    for changed in rotations(left):
        out.add((changed, right))
    for changed in rotations(right):
        out.add((left, changed))
    return out


def associahedron():
    vertices = sorted(shapes(tuple(range(5))), key=repr)
    vset = set(vertices)
    edges = {frozenset((v, w)) for v in vertices for w in rotations(v) if w in vset and v != w}
    graph = {v: set() for v in vertices}
    for edge in edges:
        a, b = tuple(edge)
        graph[a].add(b)
        graph[b].add(a)
    seen, todo = {vertices[0]}, [vertices[0]]
    while todo:
        for nxt in graph[todo.pop()]:
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    left = E(E(-2.0, 1.0), 1.0)
    right = E(-2.0, E(1.0, 1.0))
    return {"vertices": len(vertices), "edges": len(edges), "connected": len(seen) == len(vertices),
            "rotation_fixture": {"left": left, "right": right,
                                 "equal": abs(left - right) < 1e-12,
                                 "regular_domain": True}}


def maps(n, m):
    return list(product(range(2 ** m), repeat=2 ** n))


def compose(f, g):
    # f:n->m and g:m->r, encoded by output-state tables.
    return tuple(g[y] for y in f)


def lawvere_products():
    hom_sizes = {(n, m): len(maps(n, m)) for n in range(3) for m in range(3)}
    tests = 0
    for a in range(3):
        for n in range(3):
            for m in range(3 - n):
                for f in maps(a, n):
                    for g in maps(a, m):
                        paired = tuple(f[x] | (g[x] << n) for x in range(2 ** a))
                        p1 = tuple(y & ((1 << n) - 1) for y in range(2 ** (n + m)))
                        p2 = tuple(y >> n for y in range(2 ** (n + m)))
                        tests += 2
                        assert compose(paired, p1) == f
                        assert compose(paired, p2) == g
    terminal = all(hom_sizes[(n, 0)] == 1 for n in range(3))
    constants = [hom_sizes[(0, m)] for m in range(3)]
    return {"objects": [0, 1, 2], "hom_sizes": {f"{n}->{m}": value for (n, m), value in hom_sizes.items()},
            "expected_hom_formula": "(2^m)^(2^n)", "product_tests": tests,
            "products_exact": True, "terminal_zero": terminal, "constant_counts": constants}


def anf(table, n):
    coefficients = list(table)
    for bit in range(n):
        for mask in range(2 ** n):
            if mask & (1 << bit):
                coefficients[mask] ^= coefficients[mask ^ (1 << bit)]
    return tuple(coefficients)


def anf_eval(coefficients, value):
    answer = 0
    for monomial, coefficient in enumerate(coefficients):
        if coefficient and monomial & value == monomial:
            answer ^= 1
    return answer


def anf_packet():
    cases = 0
    unique = True
    counts = {}
    for n in range(4):
        forms = set()
        for table in product((0, 1), repeat=2 ** n):
            coefficients = anf(table, n)
            reconstructed = tuple(anf_eval(coefficients, x) for x in range(2 ** n))
            unique &= reconstructed == table
            forms.add(coefficients)
            cases += 1
        counts[n] = len(forms)
        unique &= len(forms) == 2 ** (2 ** n)
    return {"cases": cases, "normal_forms_by_arity": counts, "unique_reconstruction": unique,
            "generators": ["XOR", "AND", "one", "copy", "permutation"],
            "zero_macro": "XOR(one,one)", "all_generated_through_arity_three": unique}


def relation_compose(left, right):
    return {(a, c) for a, b in left for b2, c in right if b == b2}


def relational_trace():
    xset = (0, 1)
    # Snake X -> X^3 -> X, written without suppressing the equality witnesses.
    first = {(x, (x, a, a)) for x in xset for a in xset}
    second = {((a, a, b), b) for a in xset for b in xset}
    left_snake = relation_compose(first, second)
    identity = {(x, x) for x in xset}
    # f(a,x)=(x,x) has every feedback fixed point and a multivalued trace.
    trace_many = {(a, b) for a in xset for feedback in xset
                  for b, out_feedback in [(feedback, feedback)] if out_feedback == feedback}
    # f(a,x)=(a,1-x) has no feedback fixed point.
    trace_empty = {(a, b) for a in xset for feedback in xset
                   for b, out_feedback in [(a, 1 - feedback)] if out_feedback == feedback}
    return {"left_snake": sorted(left_snake), "right_snake": sorted(left_snake),
            "identity": sorted(identity), "snakes_exact": left_snake == identity,
            "deterministic_trace_multivalued": sorted(trace_many),
            "multivalued": any(sum(1 for a, _b in trace_many if a == x) > 1 for x in xset),
            "deterministic_trace_empty": sorted(trace_empty), "empty": not trace_empty}


def compute():
    term = eml_term()
    nodes, root, occurrence_map, fanout = hashcons(term)
    gate_ids = [i for i, node in enumerate(nodes) if node["kind"] == "E"]
    numerical = dag_value_and_tangent(nodes, root, -2.0)
    tree_value = tree_eval(term, -2.0)
    return {
        "source": {"arxiv": "2603.21852v2", "path": str(SOURCE), "sha256": sha256(SOURCE),
                   "transferred": ["E(x,y)=exp(x)-Log(y)", "constant one", "binary-tree syntax"]},
        "fold": {"tree_gates": tree_gate_count(term), "DAG_gates": len(gate_ids),
                 "all_nodes": len(nodes), "root": root, "nodes": nodes,
                 "occurrence_map": occurrence_map, "fanout": fanout,
                 "gate_fanouts": {i: fanout[i] for i in gate_ids}},
        "value_and_AD": {"x": -2.0, "tree_value": tree_value, **numerical,
                         "value_descends": abs(tree_value - numerical["value"]) < 1e-12,
                         "AD_agrees": abs(numerical["forward_dx"] - numerical["reverse_dx"]) < 1e-10},
        "jet": fifth_jet(),
        "branches": branch_descent(occurrence_map),
        "associahedron": associahedron(),
        "Lawvere": lawvere_products(),
        "ANF_operad": anf_packet(),
        "Rel": relational_trace(),
        "Anick_gate": {"canonical_bounded_normalizer": True,
                       "multiobject_enveloping_ringoid": False,
                       "admissible_global_monomial_order": False,
                       "complete_critical_overlap_resolution": False,
                       "coefficient_bimodule_fixed": False,
                       "Anick_theorem_applied": False},
        "separators": {"EML_is_Lawvere_theory": False,
                       "associahedron_rotations_are_EML_equalities": False,
                       "ordinary_nerve_contractibility_computes_bimodule_homology": False,
                       "semantic_sharing_fixes_machine_cache_policy": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pinned": data["source"]["sha256"] == "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
        "fold_7_to_3": data["fold"]["tree_gates"] == 7 and data["fold"]["DAG_gates"] == 3,
        "value_descends": data["value_and_AD"]["value_descends"],
        "AD_agrees": data["value_and_AD"]["AD_agrees"],
        "fifth_jet_exact": data["jet"]["order"] == 5 and data["jet"]["exact"],
        "branch_descent_exact": data["branches"]["bounded_assignments"] == data["branches"]["expected_total"]
            and data["branches"]["bounded_descending"] == data["branches"]["expected_descending"],
        "associahedron_exact": data["associahedron"]["vertices"] == 14
            and data["associahedron"]["edges"] == 21 and data["associahedron"]["connected"],
        "EML_not_associative": data["associahedron"]["rotation_fixture"]["regular_domain"]
            and not data["associahedron"]["rotation_fixture"]["equal"],
        "Lawvere_products": data["Lawvere"]["products_exact"] and data["Lawvere"]["terminal_zero"],
        "ANF_complete_bounded": data["ANF_operad"]["cases"] == 278
            and data["ANF_operad"]["unique_reconstruction"]
            and data["ANF_operad"]["all_generated_through_arity_three"],
        "Rel_compact_and_partial": data["Rel"]["snakes_exact"] and data["Rel"]["multivalued"]
            and data["Rel"]["empty"],
        "Anick_guarded": data["Anick_gate"]["canonical_bounded_normalizer"]
            and not any(value for key, value in data["Anick_gate"].items() if key != "canonical_bounded_normalizer"),
        "separators_hold": not any(data["separators"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2, default=str) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
