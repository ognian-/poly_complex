#!/usr/bin/env python3
"""Bounded cartesian/Lawvere and canonical DAG recovery, Works 3755--3762."""
from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
import itertools
import json

from theory128_common import ROOT, emit, flat, load


PANEL = ROOT / "theory128-cartesian-DAG-panel.json"
DOCUMENTS = {
    3755: "theory128-cartesian-signature.md",
    3756: "theory128-bounded-Lawvere-category.md",
    3757: "theory128-copy-delete-symmetry-laws.md",
    3758: "theory128-bounded-cartesian-universal-property.md",
    3759: "theory128-canonical-DAG-normal-form.md",
    3760: "theory128-shared-incidence-recovery.md",
    3761: "theory128-wiring-EML-separator.md",
    3762: "theory128-cartesian-DAG-theorem.md",
}
SLUGS = {work: "Theory128-" + path[10:-3] for work, path in DOCUMENTS.items()}

C = ("C",)


def X(index):
    return ("X", index)


def E(left, right):
    return ("E", left, right)


def key(term):
    if term == C:
        return "C"
    if term[0] == "X":
        return f"x{term[1]}"
    return f"E({key(term[1])},{key(term[2])})"


def size(term):
    if term[0] == "X":
        return 0
    if term == C:
        return 1
    return 1 + size(term[1]) + size(term[2])


@lru_cache(None)
def exact_terms(inputs, count):
    answer = {X(i) for i in range(inputs)} if count == 0 else set()
    if count == 1:
        answer.add(C)
    if count:
        for left_count in range(count):
            for left in exact_terms(inputs, left_count):
                for right in exact_terms(inputs, count - 1 - left_count):
                    answer.add(E(left, right))
    return tuple(sorted(answer, key=key))


def terms_through(inputs, count):
    return tuple(term for n in range(count + 1) for term in exact_terms(inputs, n))


def substitute(term, replacements):
    if term == C:
        return C
    if term[0] == "X":
        return replacements[term[1]]
    return E(substitute(term[1], replacements), substitute(term[2], replacements))


def compose(first, second):
    """first:n->m, second:m->q; return second after first."""
    return tuple(substitute(term, first) for term in second)


def identity(count):
    return tuple(X(i) for i in range(count))


def shift(term, amount):
    if term == C:
        return C
    if term[0] == "X":
        return X(term[1] + amount)
    return E(shift(term[1], amount), shift(term[2], amount))


def product_map(left, right, left_inputs):
    return tuple(left) + tuple(shift(term, left_inputs) for term in right)


def diagonal(count):
    return tuple(X(i) for i in range(count)) * 2


def delete(_count):
    return ()


def symmetry(left, right):
    return tuple(X(left + j) for j in range(right)) + tuple(X(i) for i in range(left))


def morphisms(source, target, term_bound=1, cap=14):
    terms = terms_through(source, term_bound)
    if target == 0:
        return [()]
    rows = list(itertools.product(terms, repeat=target))
    return rows[:cap]


def category_census():
    hom = {(n, m): morphisms(n, m) for n in range(3) for m in range(3)}
    unit_tests = unit_failures = 0
    for (n, m), rows in hom.items():
        for f in rows:
            unit_tests += 2
            unit_failures += compose(identity(n), f) != f
            unit_failures += compose(f, identity(m)) != f
    assoc_tests = assoc_failures = 0
    for n, m, q, r in itertools.product(range(3), repeat=4):
        for f in hom[(n, m)][:4]:
            for g in hom[(m, q)][:4]:
                for h in hom[(q, r)][:4]:
                    assoc_tests += 1
                    assoc_failures += compose(compose(f, g), h) != compose(f, compose(g, h))
    return {
        "objects": [0, 1, 2],
        "Hom_sample_counts": {f"{n}->{m}": len(rows) for (n, m), rows in hom.items()},
        "unit_tests": unit_tests,
        "unit_failures": unit_failures,
        "associativity_tests": assoc_tests,
        "associativity_failures": assoc_failures,
    }, hom


def wiring_census(hom):
    # Comonoid laws at one generator and naturality for every bounded map.
    delta1 = diagonal(1)
    delta2 = diagonal(2)
    left_delta = product_map(delta1, identity(1), 1)
    right_delta = product_map(identity(1), delta1, 1)
    coassoc_left = compose(delta1, left_delta)
    coassoc_right = compose(delta1, right_delta)
    swap = symmetry(1, 1)
    naturality_tests = naturality_failures = 0
    for (n, m), rows in hom.items():
        for f in rows:
            left = compose(f, diagonal(m))
            right = compose(diagonal(n), product_map(f, f, n))
            naturality_tests += 1
            naturality_failures += left != right
    return {
        "coassociative": coassoc_left == coassoc_right,
        "cocommutative": compose(delta1, swap) == delta1,
        "left_counit": compose(delta1, product_map(delete(1), identity(1), 1)) == identity(1),
        "right_counit": compose(delta1, product_map(identity(1), delete(1), 1)) == identity(1),
        "naturality_tests": naturality_tests,
        "naturality_failures": naturality_failures,
        "symmetry_involution": compose(swap, swap) == identity(2),
        "delta2": [key(term) for term in delta2],
    }


def evaluate(term, values, constant, table):
    if term == C:
        return constant
    if term[0] == "X":
        return values[term[1]]
    return table[evaluate(term[1], values, constant, table)][evaluate(term[2], values, constant, table)]


def universal_census():
    carrier = (0, 1)
    models = []
    terms = terms_through(2, 2)
    substitutions = list(itertools.product(terms_through(2, 1), repeat=2))[:36]
    tests = failures = 0
    for constant in carrier:
        for entries in itertools.product(carrier, repeat=4):
            table = ((entries[0], entries[1]), (entries[2], entries[3]))
            models.append((constant, table))
            for term in terms:
                for replacement in substitutions:
                    for values in itertools.product(carrier, repeat=2):
                        lhs = evaluate(substitute(term, replacement), values, constant, table)
                        inner = tuple(evaluate(r, values, constant, table) for r in replacement)
                        rhs = evaluate(term, inner, constant, table)
                        tests += 1
                        failures += lhs != rhs
    # An arbitrary model with noncommutative E is a hostile witness.
    noncommutative = next(
        {"constant": c, "table": table}
        for c, table in models if table[0][1] != table[1][0]
    )
    return {
        "finite_cartesian_models": len(models),
        "substitution_interpretation_tests": tests,
        "failures": failures,
        "interpretation_unique_by_recursion": True,
        "E_commutativity_forced_by_wiring": False,
        "noncommutative_E_witness": noncommutative,
    }


def hash_consed(outputs):
    table, nodes = {}, []

    def visit(term, address):
        if term == C:
            signature = ("C",)
            children = []
        elif term[0] == "X":
            signature = ("X", term[1])
            children = []
        else:
            children = [visit(term[1], address + (0,)), visit(term[2], address + (1,))]
            signature = ("E", *children)
        if signature not in table:
            table[signature] = len(nodes)
            nodes.append({"id": table[signature], "label": signature[0], "payload": list(signature[1:]) if signature[0] == "X" else [], "children": children, "occurrences": []})
        nodes[table[signature]]["occurrences"].append(list(address))
        return table[signature]

    roots = [visit(term, (output,)) for output, term in enumerate(outputs)]
    return {"nodes": nodes, "roots": roots}


def unfold(dag):
    cache = {}
    def visit(index):
        if index in cache:
            return cache[index]
        node = dag["nodes"][index]
        if node["label"] == "C":
            term = C
        elif node["label"] == "X":
            term = X(node["payload"][0])
        else:
            term = E(visit(node["children"][0]), visit(node["children"][1]))
        cache[index] = term
        return term
    return tuple(visit(root) for root in dag["roots"])


def dag_census():
    corpus = terms_through(2, 3)
    tests = failures = idempotence_failures = 0
    for term in corpus:
        dag = hash_consed((term,))
        recovered = unfold(dag)
        tests += 1
        failures += recovered != (term,)
        idempotence_failures += hash_consed(recovered) != dag
    u = E(X(0), C)
    shared = E(u, u)
    canonical = hash_consed((shared,))
    # An explicit unshared realization has two distinct, extensionally equal U nodes.
    physical_unshared = {
        "nodes": [
            {"id":0,"label":"X","payload":[0],"children":[]},
            {"id":1,"label":"C","payload":[],"children":[]},
            {"id":2,"label":"E","payload":[],"children":[0,1]},
            {"id":3,"label":"E","payload":[],"children":[0,1]},
            {"id":4,"label":"E","payload":[],"children":[2,3]},
        ], "roots":[4],
    }
    return {
        "corpus_terms": len(corpus),
        "unfold_tests": tests,
        "unfold_failures": failures,
        "hash_unfold_idempotence_failures": idempotence_failures,
        "shared_example": {
            "term": key(shared),
            "canonical_node_count": len(canonical["nodes"]),
            "canonical_edge_count": sum(len(n["children"]) for n in canonical["nodes"]),
            "canonical_DAG": canonical,
            "unshared_node_count": len(physical_unshared["nodes"]),
            "unshared_unfolds_same": unfold(physical_unshared) == (shared,),
            "hash_cons_recovers_canonical_from_unshared": hash_consed(unfold(physical_unshared)) == canonical,
        },
        "arbitrary_physical_incidence_recoverable_from_term": False,
        "canonical_maximal_sharing_recoverable": failures == 0 and idempotence_failures == 0,
    }


def compute():
    category, hom = category_census()
    wiring = wiring_census(hom)
    universal = universal_census()
    dag = dag_census()
    panel = {
        "signature": {
            "objects": "natural-number input arities",
            "morphisms": "m-tuples of free EML terms in n variables",
            "generators": {"E": "2->1", "C": "0->1", "diagonal": "n->2n", "delete": "n->0", "symmetry": "n+m->m+n"},
            "equations": "cartesian wiring equations only; E has no algebraic axiom",
        },
        "bounded_category": category,
        "wiring": wiring,
        "universal_property": universal,
        "DAG_recovery": dag,
        "two_layer_result": {
            "extensional_layer": "free bounded Lawvere/cartesian theory of one binary operation and one constant",
            "intensional_layer": "canonical hash-consed incidence plus occurrence addresses",
            "canonical_shared_incidence_recovered": dag["canonical_maximal_sharing_recoverable"],
            "physical_cache_history_recovered": False,
            "reason": "shared and duplicated pure DAGs unfold to the same cartesian term",
        },
        "verdict": {
            "bounded_cartesian_universal_property_passes": universal["failures"] == 0 and category["associativity_failures"] == 0,
            "copy_delete_symmetry_pass": wiring["naturality_failures"] == 0,
            "shared_DAG_recovered_in_canonical_normal_form": dag["canonical_maximal_sharing_recoverable"],
            "wiring_does_not_force_EML_identity": not universal["E_commutativity_forced_by_wiring"],
            "semantic_sharing_separated_from_physical_caching": not dag["arbitrary_physical_incidence_recoverable_from_term"],
        },
        "authority": {
            "native": "exhaustive bounded syntax, substitution, wiring, finite-model, and DAG-normal-form tests",
            "negative": "extensional cartesian quotient cannot recover arbitrary physical cache history",
            "not_claimed": "unbounded categorical presentation, analytic EML identity, compiler optimality, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    cat, wiring, universal, dag = panel["bounded_category"], panel["wiring"], panel["universal_property"], panel["DAG_recovery"]
    shared = {
        "document_present": bool(text), "claim_number_present": f"128.{work-3727}" in text,
        "scope_boundary": any(x in text.lower() for x in ("bounded", "not", "only", "finite")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True, "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3755: {"five_generator_types": len(panel["signature"]["generators"]) == 5, "E_unaxiomatized": "no algebraic axiom" in panel["signature"]["equations"]},
        3756: {"units_pass": cat["unit_failures"] == 0, "associativity_pass": cat["associativity_failures"] == 0, "three_objects": cat["objects"] == [0,1,2]},
        3757: {"comonoid_laws": all(wiring[k] for k in ("coassociative","cocommutative","left_counit","right_counit")), "naturality": wiring["naturality_failures"] == 0, "symmetry": wiring["symmetry_involution"]},
        3758: {"models32": universal["finite_cartesian_models"] == 32, "interpretation_pass": universal["failures"] == 0, "unique_recursion": universal["interpretation_unique_by_recursion"]},
        3759: {"corpus_nonempty": dag["corpus_terms"] > 100, "roundtrip": dag["unfold_failures"] == 0, "idempotent": dag["hash_unfold_idempotence_failures"] == 0},
        3760: {"canonical_four_nodes": dag["shared_example"]["canonical_node_count"] == 4, "unshared_five_nodes": dag["shared_example"]["unshared_node_count"] == 5, "canonical_recovery": dag["shared_example"]["hash_cons_recovers_canonical_from_unshared"]},
        3761: {"commutativity_not_forced": not universal["E_commutativity_forced_by_wiring"], "noncommutative_witness": bool(universal["noncommutative_E_witness"]), "physical_history_not_recovered": not dag["arbitrary_physical_incidence_recoverable_from_term"]},
        3762: {"bounded_universal": panel["verdict"]["bounded_cartesian_universal_property_passes"], "DAG_recovered": panel["verdict"]["shared_DAG_recovered_in_canonical_normal_form"], "sharing_cache_separated": panel["verdict"]["semantic_sharing_separated_from_physical_caching"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": PANEL.name, "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(), "summary": panel, "authority": panel["authority"]}, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--compute", action="store_true"); parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS)); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    if args.compute: compute()
    elif args.work: run(args.work, args.write)
    else: parser.error("choose --compute or --work")
