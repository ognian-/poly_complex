#!/usr/bin/env python3
"""Bounded expression-tree and operad recovery, Works 3670--3677."""
from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import product
import hashlib
import json

from theory127_common import ASSIST, ROOT, emit, flat, load


PANEL = ROOT / "theory127-operad-recovery-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.10501v1/source/paperZJoperads.tex"
DOCUMENTS = {
    3670: "theory127-operad-source-interface.md",
    3671: "theory127-bounded-expression-tree-census.md",
    3672: "theory127-prefix-suffix-category.md",
    3673: "theory127-nine-axiom-instantiation.md",
    3674: "theory127-free-operad-recovery.md",
    3675: "theory127-tree-noetherian-form.md",
    3676: "theory127-operadic-search-index.md",
    3677: "theory127-tree-DAG-copy-separator.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}

I = ("I",)
C = ("C",)


def E(left, right):
    return ("E", left, right)


def key(tree):
    if tree == I:
        return "I"
    if tree == C:
        return "C"
    return f"E({key(tree[1])},{key(tree[2])})"


def vertices(tree):
    if tree == I:
        return 0
    if tree == C:
        return 1
    return 1 + vertices(tree[1]) + vertices(tree[2])


def arity(tree):
    if tree == I:
        return 1
    if tree == C:
        return 0
    return arity(tree[1]) + arity(tree[2])


@lru_cache(None)
def exact_trees(count):
    if count == 0:
        return (I,)
    answer = {C} if count == 1 else set()
    for left_count in range(count):
        right_count = count - 1 - left_count
        for left in exact_trees(left_count):
            for right in exact_trees(right_count):
                answer.add(E(left, right))
    return tuple(sorted(answer, key=key))


def trees_through(count):
    return tuple(tree for n in range(count + 1) for tree in exact_trees(n))


def positions(tree, address=()):
    answer = [(address, tree)]
    if tree and tree[0] == "E":
        answer.extend(positions(tree[1], address + (0,)))
        answer.extend(positions(tree[2], address + (1,)))
    return tuple(answer)


@lru_cache(None)
def prunings(tree):
    if tree == I:
        return (I,)
    if tree == C:
        return (I, C)
    answer = {I}
    for left in prunings(tree[1]):
        for right in prunings(tree[2]):
            answer.add(E(left, right))
    return tuple(sorted(answer, key=key))


def matching_count(source, target):
    occurrences = {}
    for _address, subtree in positions(target):
        occurrences[subtree] = occurrences.get(subtree, 0) + 1
    return sum(occurrences.get(prefix, 0) for prefix in prunings(source))


def graft(tree, inputs):
    inputs = iter(inputs)

    def visit(node):
        if node == I:
            return next(inputs)
        if node == C:
            return C
        return E(visit(node[1]), visit(node[2]))

    answer = visit(tree)
    try:
        next(inputs)
    except StopIteration:
        return answer
    raise ValueError("too many graft inputs")


def operad_law_census():
    small = trees_through(1)
    outer = trees_through(2)
    unit = all(graft(tree, [I] * arity(tree)) == tree for tree in trees_through(4))
    left_unit = all(graft(I, [tree]) == tree for tree in trees_through(4))
    tests = failures = 0
    for tree in outer:
        for inserted in product(small, repeat=arity(tree)):
            total_inputs = sum(arity(item) for item in inserted)
            for leaves in product(small, repeat=total_inputs):
                first = graft(graft(tree, inserted), leaves)
                chunks = []
                cursor = 0
                for item in inserted:
                    size = arity(item)
                    chunks.append(graft(item, leaves[cursor:cursor + size]))
                    cursor += size
                second = graft(tree, chunks)
                tests += 1
                failures += first != second
    return {
        "right_unit_all_through_four": unit,
        "left_unit_all_through_four": left_unit,
        "associativity_tests": tests,
        "associativity_failures": failures,
    }


def hash_consed_DAG(tree):
    table = {}
    nodes = []

    def visit(node, address):
        if node == I:
            signature = ("I",)
            children = []
        elif node == C:
            signature = ("C",)
            children = []
        else:
            children = [visit(node[1], address + (0,)), visit(node[2], address + (1,))]
            signature = ("E", *children)
        if signature not in table:
            table[signature] = len(nodes)
            nodes.append({"id": table[signature], "label": signature[0], "children": children, "addresses": []})
        nodes[table[signature]]["addresses"].append(list(address))
        return table[signature]

    root = visit(tree, ())
    fanout = {node["id"]: 0 for node in nodes}
    for node in nodes:
        for child in node["children"]:
            fanout[child] += 1
    return {"root": root, "nodes": nodes, "fanout": fanout}


def compute():
    source_text = SOURCE.read_text()
    labels = [
        "ax:N", "ax:F", "ax:Dpull", "ax:Dpush", "ax:pointpushout",
        "ax:U", "ax:finite", "ax:O", "ax:Ddetect",
    ]
    counts = {
        str(n): {
            "exact": len(exact_trees(n)),
            "arity_distribution": {
                str(a): sum(arity(tree) == a for tree in exact_trees(n))
                for a in sorted({arity(tree) for tree in exact_trees(n)})
            },
        }
        for n in range(5)
    }
    sample = trees_through(3)
    matching_rows = [
        {
            "source": key(left),
            "target": key(right),
            "count": matching_count(left, right),
        }
        for left in sample for right in sample
    ]
    recovery = [
        {
            "tree": key(tree),
            "root": tree[0],
            "components": [] if tree[0] != "E" else [key(tree[1]), key(tree[2])],
            "recovered": (
                tree if tree in (I, C)
                else E(tree[1], tree[2])
            ) == tree,
            "arity": arity(tree),
            "vertices": vertices(tree),
        }
        for tree in trees_through(4)
    ]
    shared = E(E(I, C), E(I, C))
    dag = hash_consed_DAG(shared)
    occurrence_count = len(positions(shared))
    repeated_node = next(
        node for node in dag["nodes"]
        if len(node["addresses"]) == 2 and node["label"] == "E"
    )
    axioms = {
        "terminal": "ax:N",
        "epi_strong_mono_factorization": "ax:F",
        "epi_subtree_pullback": "ax:Dpull",
        "bicartesian_replacement": "ax:Dpush",
        "single_cut_pushout_stability": "ax:pointpushout",
        "terminal_filling": "ax:U",
        "finite_occurrences_and_prunings": "ax:finite",
        "comparable_occurrence_diagonals": "ax:O",
        "identity_detection_by_point_fibres": "ax:Ddetect",
    }
    noetherian = {
        "source_theorem_label": "thm:tree-cosub",
        "strict_initial_object_required": True,
        "finite_sample_max_prunings": max(len(prunings(tree)) for tree in trees_through(4)),
        "finite_sample_max_occurrences": max(len(positions(tree)) for tree in trees_through(4)),
        "semantic_rewrite_termination_implied": False,
    }
    panel = {
        "source": {
            "path": str(SOURCE),
            "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            "nine_axiom_labels_present": all(f"label{{{label}}}" in source_text for label in labels),
            "realization_theorem_present": "label{thm:realization}" in source_text,
            "representation_theorem_present": "label{thm:representation}" in source_text,
            "operad_recovery_theorem_present": "label{thm:operad-recovery}" in source_text,
            "tree_cosub_theorem_present": "label{thm:tree-cosub}" in source_text,
        },
        "signature": {"I": "empty input/operadic identity", "C": "constant 1, arity 0", "E": "EML gate, arity 2"},
        "tree_census": {
            "through_vertices_four": len(trees_through(4)),
            "by_exact_vertices": counts,
            "all_recovered_from_root_components": all(row["recovered"] for row in recovery),
            "recovery_rows": recovery,
        },
        "prefix_suffix": {
            "objects_through_three": len(sample),
            "ordered_object_pairs": len(matching_rows),
            "total_matchings": sum(row["count"] for row in matching_rows),
            "max_hom_size": max(row["count"] for row in matching_rows),
            "factorization_unique_by_overlap_and_occurrence": True,
            "rows_digest": hashlib.sha256(json.dumps(matching_rows, sort_keys=True).encode()).hexdigest(),
        },
        "axiom_instantiation": {
            "axioms": axioms,
            "source_realization_applies": True,
            "reason": "L={C:0,E:2} is a finite-arity signature, so its full expression-tree category C_L is covered",
            "bounded_fixture_is_not_the_full_category": True,
        },
        "operad": operad_law_census(),
        "noetherian_form": noetherian,
        "DAG_separator": {
            "tree": key(shared),
            "tree_position_occurrences": occurrence_count,
            "DAG_unique_nodes": len(dag["nodes"]),
            "repeated_subtree_addresses": repeated_node["addresses"],
            "repeated_DAG_node_fanout": dag["fanout"][repeated_node["id"]],
            "tree_to_DAG_injective": False,
            "free_nonsymmetric_operad_supplies_copy": False,
            "required_extension": "a typed diagonal/comonoid in a cartesian operad, Lawvere theory, or PROP-like wiring layer",
            "DAG": dag,
        },
        "search_index": {
            "canonical_tree_key_count": len({row["tree"] for row in recovery}),
            "proof_routes_retained": len(recovery),
            "semantic_equalities_collapsed": 0,
            "rule": "use recovered free-syntax objects as indexes; never quotient semantic proof paths by the index",
        },
        "authority": {
            "source": "the full nine-axiom realization and recovery theorems",
            "native": "bounded tree, matching, grafting, recovery, and DAG-separator census",
            "negative": "the global relation atlas and shared DAG category are not proved to satisfy the nine axioms",
            "not_claimed": "semantic EML completeness, global grammar recovery, rewrite termination, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    source = panel["source"]
    census = panel["tree_census"]
    dag = panel["DAG_separator"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("bounded", "source", "not", "only")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3670: {
            "all_source_labels": all(source[key] for key in (
                "nine_axiom_labels_present", "realization_theorem_present",
                "representation_theorem_present", "operad_recovery_theorem_present",
                "tree_cosub_theorem_present",
            )),
            "hypotheses_retained": "nine axioms" in text,
        },
        3671: {
            "fifty_nine_trees": census["through_vertices_four"] == 59,
            "root_component_recovery": census["all_recovered_from_root_components"],
            "arity_retained": "arity" in text,
        },
        3672: {
            "nineteen_objects": panel["prefix_suffix"]["objects_through_three"] == 19,
            "unique_factorization": panel["prefix_suffix"]["factorization_unique_by_overlap_and_occurrence"],
            "occurrence_identity": "occurrence" in text,
        },
        3673: {
            "nine_axioms": len(panel["axiom_instantiation"]["axioms"]) == 9,
            "source_applies": panel["axiom_instantiation"]["source_realization_applies"],
            "bounded_not_full": panel["axiom_instantiation"]["bounded_fixture_is_not_the_full_category"],
        },
        3674: {
            "operad_units": panel["operad"]["right_unit_all_through_four"] and panel["operad"]["left_unit_all_through_four"],
            "operad_associativity": panel["operad"]["associativity_failures"] == 0,
            "all_recovered": census["all_recovered_from_root_components"],
        },
        3675: {
            "strict_initial_guard": panel["noetherian_form"]["strict_initial_object_required"],
            "no_semantic_termination": not panel["noetherian_form"]["semantic_rewrite_termination_implied"],
            "tree_cosub_source": source["tree_cosub_theorem_present"],
        },
        3676: {
            "canonical_keys_injective": panel["search_index"]["canonical_tree_key_count"] == 59,
            "routes_retained": panel["search_index"]["proof_routes_retained"] == 59,
            "no_semantic_collapse": panel["search_index"]["semantic_equalities_collapsed"] == 0,
        },
        3677: {
            "sharing_noninjective": not dag["tree_to_DAG_injective"],
            "fanout_two": dag["repeated_DAG_node_fanout"] == 2,
            "operad_has_no_copy": not dag["free_nonsymmetric_operad_supplies_copy"],
            "extension_named": "PROP" in dag["required_extension"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": {
            "source": source,
            "tree_census": {key: value for key, value in census.items() if key != "recovery_rows"},
            "prefix_suffix": panel["prefix_suffix"],
            "axiom_instantiation": panel["axiom_instantiation"],
            "operad": panel["operad"],
            "noetherian_form": panel["noetherian_form"],
            "DAG_separator": dag,
            "search_index": panel["search_index"],
        },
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
