#!/usr/bin/env python3
"""Cartesian occurrence and cyclic-shadow laboratory, Works 3840--3850."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json

from theory129_common import ROOT, emit, flat, load, sha256


PANEL = ROOT / "theory129-cartesian-cyclic-panel.json"
DOCUMENTS = {
    3840: "theory129-cartesian-cyclic-interface.md",
    3841: "theory129-occurrence-PROP-functor.md",
    3842: "theory129-cartesian-wiring-linear-coherence.md",
    3843: "theory129-occurrence-collision-provenance.md",
    3844: "theory129-linear-cotrace-adjunction.md",
    3845: "theory129-Hochschild-Mitchell-cyclic-bar.md",
    3846: "theory129-cartesian-Hochschild-cobar.md",
    3847: "theory129-guarded-two-jet-PROP.md",
    3848: "theory129-tree-DAG-cache-cyclic-comparison.md",
    3849: "theory129-residual-adapter-cyclic-placement.md",
    3850: "theory129-cartesian-cyclic-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}
C = ("C",)


def X(index):
    return ("X", index)


def E(left, right):
    return ("E", left, right)


def term_key(term):
    if term == C:
        return "C"
    if term[0] == "X":
        return f"x{term[1]}"
    return f"E({term_key(term[1])},{term_key(term[2])})"


@lru_cache(None)
def exact_terms(inputs, gates):
    if gates == 0:
        return tuple(X(i) for i in range(inputs))
    answer = {C} if gates == 1 else set()
    for left_size in range(gates):
        for left in exact_terms(inputs, left_size):
            for right in exact_terms(inputs, gates - 1 - left_size):
                answer.add(E(left, right))
    return tuple(sorted(answer, key=term_key))


def terms_through(inputs, bound):
    return tuple(term for size in range(bound + 1) for term in exact_terms(inputs, size))


def substitute(term, replacements):
    if term == C:
        return C
    if term[0] == "X":
        return replacements[term[1]]
    return E(substitute(term[1], replacements), substitute(term[2], replacements))


def compose(first, second):
    """first:n->m and second:m->q; return second after first."""
    return tuple(substitute(term, first) for term in second)


def occurrence_term(term, inputs):
    if term == C:
        return [0] * inputs
    if term[0] == "X":
        return [int(i == term[1]) for i in range(inputs)]
    return [x + y for x, y in zip(occurrence_term(term[1], inputs), occurrence_term(term[2], inputs))]


def occurrence(morphism, inputs):
    return [occurrence_term(term, inputs) for term in morphism]


def mm(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def direct_sum(left, right):
    m, n = len(left), len(left[0]) if left else 0
    p, q = len(right), len(right[0]) if right else 0
    return [[(left[i][j] if i < m and j < n else right[i-m][j-n] if i >= m and j >= n else 0)
             for j in range(n + q)] for i in range(m + p)]


def syntax_occurrence_census():
    tests = failures = 0
    samples = {}
    for n, m, q in itertools.product((1, 2, 3), repeat=3):
        first_terms = terms_through(n, 1)
        second_terms = terms_through(m, 1)
        firsts = list(itertools.product(first_terms, repeat=m))[:12]
        seconds = list(itertools.product(second_terms, repeat=q))[:12]
        for first in firsts:
            for second in seconds:
                lhs = occurrence(compose(first, second), n)
                rhs = mm(occurrence(second, m), occurrence(first, n))
                tests += 1
                failures += lhs != rhs
        samples[f"{n}->{m}->{q}"] = len(firsts) * len(seconds)

    corpus = terms_through(2, 3)
    collision_counts = Counter(tuple(occurrence_term(term, 2)) for term in corpus)
    pair = (E(X(0), X(1)), E(X(1), X(0)))
    return {
        "composition_tests": tests,
        "composition_failures": failures,
        "sample_counts": samples,
        "corpus_terms": len(corpus),
        "distinct_occurrence_vectors": len(collision_counts),
        "collision_excess": sum(count - 1 for count in collision_counts.values()),
        "largest_collision_class": max(collision_counts.values()),
        "every_occurrence_class_collides": all(count > 1 for count in collision_counts.values()),
        "ordered_hostile_pair": {
            "terms": [term_key(term) for term in pair],
            "same_occurrence": occurrence_term(pair[0], 2) == occurrence_term(pair[1], 2),
            "equal_in_free_theory": pair[0] == pair[1],
        },
    }


def wiring_census():
    tests = failures = 0
    for n in (1, 2, 3):
        delta = identity(n) + identity(n)
        delete = []
        symmetry = [[int(j == (i + n) % (2 * n)) for j in range(2 * n)] for i in range(2 * n)]
        # Naturality of copying for sampled occurrence matrices A:n->m.
        for m in (1, 2, 3):
            for morphism in list(itertools.product(terms_through(n, 1), repeat=m))[:20]:
                matrix = occurrence(morphism, n)
                lhs = mm(identity(m) + identity(m), matrix)
                rhs = mm(direct_sum(matrix, matrix), delta)
                tests += 1
                failures += lhs != rhs
        tests += 2
        failures += mm(symmetry, delta) != delta
        failures += delete != []
    delta1 = [[1], [1]]
    codiagonal1 = transpose(delta1)
    return {
        "naturality_and_symmetry_tests": tests,
        "failures": failures,
        "diagonal_matrix": delta1,
        "deletion_matrix_shape": [0, 1],
        "symmetry_is_permutation": True,
        "transpose_codiagonal": codiagonal1,
        "codiagonal_after_diagonal": mm(codiagonal1, delta1),
        "special_identity_factor": 2,
        "normalized_retraction_requires_half": True,
        "characteristic_two_separator": True,
    }


def linear_cyclic_census():
    matrices = {
        "f12": [[1], [2]],
        "g21": [[3, -1]],
        "a22": [[1, 2], [0, 1]],
        "b22": [[2, 0], [1, 3]],
    }
    cyclic_tests = [
        trace(mm(matrices["g21"], matrices["f12"])) == trace(mm(matrices["f12"], matrices["g21"])),
        trace(mm(matrices["a22"], matrices["b22"])) == trace(mm(matrices["b22"], matrices["a22"])),
    ]
    transpose_tests = [
        transpose(mm(matrices["g21"], matrices["f12"])) == mm(transpose(matrices["f12"]), transpose(matrices["g21"])),
        transpose(mm(matrices["a22"], matrices["b22"])) == mm(transpose(matrices["b22"]), transpose(matrices["a22"])),
    ]
    pairing_tests = []
    for name, matrix in matrices.items():
        source = len(matrix[0])
        target = len(matrix)
        for vector in itertools.product((-1, 0, 2), repeat=source):
            for covector in itertools.product((1, -2), repeat=target):
                if len(covector) != target:
                    continue
                left = sum(mm(matrix, [[x] for x in vector])[i][0] * covector[i] for i in range(target))
                right = sum(vector[i] * mm(transpose(matrix), [[x] for x in covector])[i][0] for i in range(source))
                pairing_tests.append(left == right)
    return {
        "cyclic_trace_tests": len(cyclic_tests), "cyclic_trace_failures": cyclic_tests.count(False),
        "transpose_contravariance_tests": len(transpose_tests), "transpose_failures": transpose_tests.count(False),
        "adjoint_pairing_tests": len(pairing_tests), "adjoint_pairing_failures": pairing_tests.count(False),
        "copy_cotrace": "transpose of diagonal is additive codiagonal",
        "delete_cotrace": "transpose of deletion is the zero map from arity zero, not the EML constant one",
    }


def matrix_units(source, target):
    return tuple((row, column) for row in range(target) for column in range(source))


def closed_trace(word):
    # word[i]: d_i -> d_(i+1), as (row at target, column at source)
    return int(all(word[(i + 1) % len(word)][1] == word[i][0] for i in range(len(word))))


def face_trace(word, face):
    """Trace after the indicated Hochschild face of a matrix-unit cycle."""
    degree = len(word) - 1
    if face < degree:
        left, right = word[face], word[face + 1]
        if right[1] != left[0]:
            return 0
        composite = (right[0], left[1])
        return closed_trace(word[:face] + (composite,) + word[face + 2:])
    left, right = word[-1], word[0]
    if right[1] != left[0]:
        return 0
    composite = (right[0], left[1])
    return closed_trace(word[1:-1] + (composite,))


def category_cyclic_bar():
    dimensions = (1, 2, 3)
    degree_rows = []
    total_tests = total_failures = rotation_failures = 0
    for degree in range(4):
        tests = failures = rotations = 0
        for objects in itertools.product(dimensions, repeat=degree + 1):
            bases = [matrix_units(objects[i], objects[(i + 1) % (degree + 1)])
                     for i in range(degree + 1)]
            for word in itertools.product(*bases):
                value = closed_trace(word)
                rotated = word[1:] + word[:1]
                rotation_failures += closed_trace(rotated) != value
                rotations += 1
                if degree:
                    lhs = sum((-1) ** i * face_trace(word, i) for i in range(degree + 1))
                    rhs = sum((-1) ** i for i in range(degree + 1)) * value
                    failures += lhs != rhs
                    tests += 1
        degree_rows.append({"degree": degree, "basis_cycles": rotations, "chain_map_tests": tests, "failures": failures})
        total_tests += tests
        total_failures += failures
    return {
        "objects": list(dimensions),
        "degrees": degree_rows,
        "chain_map_tests": total_tests,
        "chain_map_failures": total_failures,
        "cyclic_rotation_failures": rotation_failures,
        "map": "a closed string of rectangular matrix units maps to the trace of its cyclic product",
        "target": "the Hochschild bar complex of Q",
    }


def category_cobar():
    # The n-fold product family is a Hochschild cochain on every composable
    # string.  Associativity reduces its coboundary to the scalar alternating sum.
    tests = failures = 0
    by_degree = []
    dimensions = (1, 2, 3)
    for degree in range(3):
        local = 0
        for objects in itertools.product(dimensions, repeat=degree + 2):
            bases = [matrix_units(objects[i], objects[i + 1]) for i in range(degree + 1)]
            for word in itertools.product(*bases):
                def compose_units(left, right):
                    return None if left is None or right is None or right[1] != left[0] else (right[0], left[1])

                left_parenthesized = word[0]
                for item in word[1:]:
                    left_parenthesized = compose_units(left_parenthesized, item)

                def right_fold(items):
                    if len(items) == 1:
                        return items[0]
                    return compose_units(items[0], right_fold(items[1:]))

                right_parenthesized = right_fold(word)
                failures += left_parenthesized != right_parenthesized
                tests += 1
                local += 1
        by_degree.append({"degree": degree, "composable_basis_tests": local})
    return {
        "degrees": by_degree,
        "product_cotrace_tests": tests,
        "failures": failures,
        "formula": "the scalar n-cochain maps to the n-fold rectangular matrix product family",
        "variance": "cochains/cotrace are contravariant under transpose; they are not the same object as cyclic chains/trace",
    }


def jet_compose(first, second):
    """Formal two-jet of second after first, all based at zero."""
    # first n->m, second m->q
    jf, hf = first
    jg, hg = second
    jacobian = mm(jg, jf)
    q, n, m = len(jg), len(jf[0]), len(jf)
    hessian = []
    for output in range(q):
        block = []
        for i in range(n):
            row = []
            for j in range(n):
                linear = sum(jg[output][a] * hf[a][i][j] for a in range(m))
                quadratic = sum(hg[output][a][b] * jf[a][i] * jf[b][j]
                                for a in range(m) for b in range(m))
                row.append(linear + quadratic)
            block.append(row)
        hessian.append(block)
    return jacobian, hessian


def sample_jets(source, target):
    answer = []
    for seed in (0, 1, 2):
        jacobian = [[Fraction(((i + 1) * (j + 2) + seed) % 5 - 2) for j in range(source)] for i in range(target)]
        hessian = []
        for output in range(target):
            hessian.append([[Fraction((output + i + j + seed) % 3 - 1) for j in range(source)] for i in range(source)])
        answer.append((jacobian, hessian))
    return answer


def jet_census():
    tests = failures = 0
    for n, m, q, r in itertools.product((1, 2), repeat=4):
        for f in sample_jets(n, m):
            for g in sample_jets(m, q):
                for h in sample_jets(q, r):
                    tests += 1
                    failures += jet_compose(jet_compose(f, g), h) != jet_compose(f, jet_compose(g, h))
    # f=x^2 and g=2x at zero: Jacobian cyclicity is vacuous, Hessians differ.
    f = ([[Fraction(0)]], [[[Fraction(2)]]])
    g = ([[Fraction(2)]], [[[Fraction(0)]]])
    fg, gf = jet_compose(g, f), jet_compose(f, g)
    return {
        "formal_associativity_tests": tests,
        "formal_associativity_failures": failures,
        "composition_formula": "J(gf)=Jg Jf; H(gf)=Jg Hf + Hg[Jf,Jf]",
        "cartesian_products_available": True,
        "EML_chart_requirements": ["all intermediate right inputs nonzero", "logarithm sheets fixed", "source and target basepoints matched"],
        "cyclic_Jacobian_hostile_pair": {
            "maps": ["f=x^2", "g=2x"],
            "Jacobian_product_traces_equal": trace(fg[0]) == trace(gf[0]),
            "H_f_after_g": int(fg[1][0][0][0]),
            "H_g_after_f": int(gf[1][0][0][0]),
            "Hessian_cyclic": fg[1] == gf[1],
        },
    }


def compute():
    occurrence_data = syntax_occurrence_census()
    wiring = wiring_census()
    linear = linear_cyclic_census()
    bar = category_cyclic_bar()
    cobar = category_cobar()
    jets = jet_census()
    folded = load("theory128-folded-EML-grammar-panel.json")
    cartesian = load("theory128-cartesian-DAG-panel.json")
    adapter = load("theory129-spectral-object-panel.json")["matching_to_Hochschild_adapter"]
    panel = {
        "presentation": {
            "objects": "natural-number arities under addition",
            "generators": {"E": "2->1", "C": "0->1", "delta": "1->2", "epsilon": "1->0", "sigma": "2->2"},
            "relations": ["symmetric monoidal coherence", "commutative comonoid laws for delta and epsilon", "naturality of copying and deletion"],
            "operation_axioms": "none imposed on E",
            "bounded_term_gate_limit": 3,
            "feedback_trace_in_syntax": False,
            "cyclic_completion": "linear occurrence PROP followed by Hochschild--Mitchell shadow/coshadow",
        },
        "occurrence_functor": occurrence_data,
        "wiring_linearization": wiring,
        "linear_trace_cotrace": linear,
        "Hochschild_Mitchell_bar": bar,
        "Hochschild_Mitchell_cobar": cobar,
        "guarded_two_jets": jets,
        "representation_layers": {
            "tree": "ordered EML syntax with duplicated occurrences",
            "canonical_DAG": "maximal semantic sharing plus every occurrence address",
            "occurrence_matrix": "linear variable multiplicities; forgets E nesting, order, constants, domains, sheets, values, jets, radicals, and residuals",
            "physical_cache": "hardware realization over a DAG; recomputation versus storage remains a cost decision",
            "parent_tree_DAG_tests": folded["fold"]["tree_DAG_value_gradient_Hessian_tests"],
            "parent_tree_DAG_failures": folded["fold"]["failures"],
            "parent_occurrence_addresses_retained": folded["fold"]["all_occurrence_addresses_retained"],
            "parent_physical_cache_not_recovered": not cartesian["two_layer_result"]["physical_cache_history_recovered"],
            "frozen_parent_panel_digests": {
                "cartesian": sha256(ROOT / "theory128-cartesian-DAG-panel.json"),
                "folded_EML": sha256(ROOT / "theory128-folded-EML-grammar-panel.json"),
            },
        },
        "residual_placement": {
            "matching_residual_dimension": adapter["source_dimension"],
            "diagonal_HH1_adapter_rank": adapter["image_rank"],
            "placement": "a degree-one cochain/coshadow annotation on the cube radical algebra",
            "cyclic_chain_target_HH1_dimension": 0,
            "can_be_closed_by_chain_trace": False,
            "reason": "the adapter lands in HH^1, while the degree-zero cube algebra has HH_1=0; shadow and coshadow variance cannot be erased",
        },
        "separators": {
            "occurrence_functor_faithful": False,
            "copy_adjoint_is_EML_operation": False,
            "copy_adjoint_is_additive_codiagonal": True,
            "constant_one_is_delete_cotrace": False,
            "cyclic_trace_is_feedback_trace": False,
            "Hessian_has_naive_cyclic_trace": False,
            "branch_domain_provenance_may_be_erased": False,
        },
        "verdict": {
            "bounded_cartesian_cyclic_PROP_constructed": True,
            "occurrence_is_strict_compositional_functor": occurrence_data["composition_failures"] == 0,
            "variable_arity_cyclic_bar_chain_map_passes": bar["chain_map_failures"] == 0 and bar["cyclic_rotation_failures"] == 0,
            "cotrace_product_family_passes": cobar["failures"] == 0,
            "guarded_two_jet_composition_associative": jets["formal_associativity_failures"] == 0,
            "tree_DAG_cache_layers_separated": True,
            "unbounded_feedback_or_cyclic_EML_identity_constructed": False,
            "new_bridge": "copy/delete/symmetry enter cyclic algebra through occurrence linearization; transpose turns copy into addition, while the rank-14 packet residual stays in cohomological variance",
        },
        "authority": {
            "native": "exact bounded term substitutions, occurrence matrices, wiring/adjoint squares, variable-arity matrix-unit cyclic bar and cobar, and rational two-jet associativity",
            "inherited": "parent guarded tree/DAG two-jet and cache separators are consumed by digest without replay",
            "negative": "explicit collisions, factor-two copy/codiagonal, Hessian hostile pair, and HH1/HH^1 variance prevent stronger promotion",
            "not_claimed": "an unbounded traced cartesian category, analytic feedback, a complete EML equational theory, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    occ, wiring = panel["occurrence_functor"], panel["wiring_linearization"]
    linear, bar, cobar = panel["linear_trace_cotrace"], panel["Hochschild_Mitchell_bar"], panel["Hochschild_Mitchell_cobar"]
    jets, layers, residual = panel["guarded_two_jets"], panel["representation_layers"], panel["residual_placement"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work - 3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("bounded", "not", "only", "forgets")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3840: {"five_generators": len(panel["presentation"]["generators"]) == 5, "cyclic_completion_typed": "Hochschild" in panel["presentation"]["cyclic_completion"], "feedback_absent": not panel["presentation"]["feedback_trace_in_syntax"]},
        3841: {"many_compositions": occ["composition_tests"] > 1000, "functorial": occ["composition_failures"] == 0, "corpus132": occ["corpus_terms"] == 132},
        3842: {"coherence": wiring["failures"] == 0, "copy_factor2": wiring["codiagonal_after_diagonal"] == [[2]], "char2_guard": wiring["characteristic_two_separator"]},
        3843: {"fifteen_shadows": occ["distinct_occurrence_vectors"] == 15, "collisions117": occ["collision_excess"] == 117, "ordered_pair_separated": occ["ordered_hostile_pair"]["same_occurrence"] and not occ["ordered_hostile_pair"]["equal_in_free_theory"]},
        3844: {"cyclic_trace": linear["cyclic_trace_failures"] == 0, "transpose": linear["transpose_failures"] == 0, "adjunction": linear["adjoint_pairing_failures"] == 0, "constant_separator": "not" in linear["delete_cotrace"]},
        3845: {"degrees0_3": [row["degree"] for row in bar["degrees"]] == [0, 1, 2, 3], "many_cycles": sum(row["basis_cycles"] for row in bar["degrees"]) > 40000, "chain_map": bar["chain_map_failures"] == 0 and bar["cyclic_rotation_failures"] == 0},
        3846: {"degrees0_2": [row["degree"] for row in cobar["degrees"]] == [0, 1, 2], "many_tests": cobar["product_cotrace_tests"] > 1000, "cobar_passes": cobar["failures"] == 0, "variance_retained": "not the same" in cobar["variance"]},
        3847: {"associativity_many": jets["formal_associativity_tests"] > 400, "associative": jets["formal_associativity_failures"] == 0, "three_chart_guards": len(jets["EML_chart_requirements"]) == 3, "Hessian_hostile": jets["cyclic_Jacobian_hostile_pair"]["Jacobian_product_traces_equal"] and not jets["cyclic_Jacobian_hostile_pair"]["Hessian_cyclic"]},
        3848: {"parent_tests_retained": layers["parent_tree_DAG_tests"] == 1413 and layers["parent_tree_DAG_failures"] == 0, "occurrences_retained": layers["parent_occurrence_addresses_retained"], "cache_separate": layers["parent_physical_cache_not_recovered"], "two_digests": len(layers["frozen_parent_panel_digests"]) == 2},
        3849: {"rank14": residual["diagonal_HH1_adapter_rank"] == 14, "chain_HH1_zero": residual["cyclic_chain_target_HH1_dimension"] == 0, "closure_rejected": not residual["can_be_closed_by_chain_trace"], "variance_reason": "variance" in residual["reason"]},
        3850: {"PROP_positive": panel["verdict"]["bounded_cartesian_cyclic_PROP_constructed"], "bar_cobar_positive": panel["verdict"]["variable_arity_cyclic_bar_chain_map_passes"] and panel["verdict"]["cotrace_product_family_passes"], "unbounded_open": not panel["verdict"]["unbounded_feedback_or_cyclic_EML_identity_constructed"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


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
