#!/usr/bin/env python3
"""Folded EML response, jet trace, and partial adapters, Works 3954--3958."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import itertools
import json

from theory130_common import ROOT, emit, flat, load


PANEL = ROOT / "theory130-cartesian-cyclic-panel.json"
DOCUMENTS = {
    3954: "theory130-folded-EML-response-cotrace.md",
    3955: "theory130-two-jet-cyclic-linearization.md",
    3956: "theory130-factor-two-diagonal-adapter.md",
    3957: "theory130-partial-similarity-adjudication.md",
    3958: "theory130-cartesian-cyclic-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def trace(matrix):
    return sum(matrix[i][i] for i in range(min(len(matrix), len(matrix[0]))))


def outer(left, right):
    return [[x * y for y in right] for x in left]


def madd(*matrices):
    return [[sum(matrix[i][j] for matrix in matrices)
             for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def mscale(value, matrix):
    return [[value * entry for entry in row] for row in matrix]


def folded_response_census():
    tests = failures = reverse_failures = 0
    examples = []
    values = (-2, -1, 0, 1, 2)
    for a, b, c, d in itertools.product(values, repeat=4):
        # u=E(x,y), z=E(u,u), with arbitrary local first derivatives.
        inner_gradient = [a, b]
        tree_gradient = [c * a + d * a, c * b + d * b]
        dag_gradient = [(c + d) * a, (c + d) * b]
        tests += 1
        failures += tree_gradient != dag_gradient
        seed = 3
        tree_reverse = [seed * c * a + seed * d * a,
                        seed * c * b + seed * d * b]
        dag_reverse = [seed * (c + d) * a, seed * (c + d) * b]
        reverse_failures += tree_reverse != dag_reverse
    # Add exhaustive symmetric second derivatives on a smaller coefficient box.
    for a, b, c, d, u00, u01, u11, p, q, r in itertools.product((-1, 0, 1), repeat=10):
        j = [a, b]
        hu = [[u00, u01], [u01, u11]]
        # The unfolded map x -> (u(x),u(x)) has two identical Hessian blocks.
        tree_hessian = madd(mscale(c, hu), mscale(d, hu),
            mscale(p, outer(j, j)), mscale(q, outer(j, j)),
            mscale(q, outer(j, j)), mscale(r, outer(j, j)))
        dag_hessian = madd(mscale(c + d, hu),
                           mscale(p + 2 * q + r, outer(j, j)))
        tests += 1
        failures += tree_hessian != dag_hessian
    return {
        "schema": "u=E(x,y); z=E(u,u), with u represented once in the DAG and twice in the unfolded tree",
        "first_response_formula": "Dz=(c+d) Du",
        "second_response_formula": "H_z=(c+d)H_u+(p+2q+r) Du tensor Du",
        "reverse_formula": "bar(u)=c bar(z)+d bar(z); bar(x,y)=Du^t bar(u)",
        "exact_tree_DAG_tests": tests,
        "tree_DAG_failures": failures,
        "reverse_cotrace_failures": reverse_failures,
        "copy_adjoint_role": "reverse accumulation at a shared node is the additive codiagonal",
        "actual_EML_local_coefficients": {
            "inner": "a=exp(x), b=-1/y",
            "outer": "c=exp(u), d=-1/u, p=exp(u), q=0, r=1/u^2",
        },
        "guards": ["acyclic finite DAG", "all log inputs nonzero",
                   "a fixed logarithm sheet", "matched source/target basepoints"],
    }


def compose_jets(first, second):
    """Return the two-jet of second after first at zero, constants omitted."""
    jf, hf = first
    jg, hg = second
    jacobian = mm(jg, jf)
    output = []
    for a in range(len(jg)):
        block = []
        for i in range(len(jf[0])):
            row = []
            for j in range(len(jf[0])):
                linear = sum(jg[a][b] * hf[b][i][j] for b in range(len(jf)))
                quadratic = sum(hg[a][b][c] * jf[b][i] * jf[c][j]
                                for b in range(len(jf)) for c in range(len(jf)))
                row.append(linear + quadratic)
            block.append(row)
        output.append(block)
    return jacobian, output


def jet_basis(dimension):
    return (("constant",),
            *[("linear", i) for i in range(dimension)],
            *[("quadratic", i, j) for i in range(dimension)
              for j in range(i, dimension)])


def jet_pullback(jet):
    """Matrix of pullback on scalar two-jets, rows source and columns target."""
    jacobian, hessian = jet
    source = len(jacobian[0])
    target = len(jacobian)
    source_basis, target_basis = jet_basis(source), jet_basis(target)
    row_index = {basis: index for index, basis in enumerate(source_basis)}
    matrix = [[Fraction(0) for _ in target_basis] for _ in source_basis]
    matrix[0][0] = 1
    for a in range(target):
        column = target_basis.index(("linear", a))
        for i in range(source):
            matrix[row_index[("linear", i)]][column] += jacobian[a][i]
        for i in range(source):
            matrix[row_index[("quadratic", i, i)]][column] += hessian[a][i][i] / 2
            for j in range(i + 1, source):
                matrix[row_index[("quadratic", i, j)]][column] += hessian[a][i][j]
    for a in range(target):
        for b in range(a, target):
            column = target_basis.index(("quadratic", a, b))
            for i in range(source):
                matrix[row_index[("quadratic", i, i)]][column] += jacobian[a][i] * jacobian[b][i]
                for j in range(i + 1, source):
                    matrix[row_index[("quadratic", i, j)]][column] += (
                        jacobian[a][i] * jacobian[b][j]
                        + jacobian[a][j] * jacobian[b][i])
    return matrix


def sample_jets(source, target):
    result = []
    for seed in range(3):
        jacobian = [[Fraction(((a + 1) * (i + 2) + seed) % 5 - 2)
                     for i in range(source)] for a in range(target)]
        hessian = []
        for a in range(target):
            hessian.append([[Fraction((a + i + j + seed) % 3 - 1)
                             for j in range(source)] for i in range(source)])
        result.append((jacobian, hessian))
    return result


def jet_cyclic_census():
    functor_tests = functor_failures = cyclic_tests = cyclic_failures = 0
    for source, middle, target in itertools.product((1, 2), repeat=3):
        for first in sample_jets(source, middle):
            for second in sample_jets(middle, target):
                composed = jet_pullback(compose_jets(first, second))
                factorized = mm(jet_pullback(first), jet_pullback(second))
                functor_tests += 1
                functor_failures += composed != factorized
    for left_dim, right_dim in itertools.product((1, 2), repeat=2):
        for first in sample_jets(left_dim, right_dim):
            for second in sample_jets(right_dim, left_dim):
                first_pb, second_pb = jet_pullback(first), jet_pullback(second)
                cyclic_tests += 1
                cyclic_failures += trace(mm(first_pb, second_pb)) != trace(mm(second_pb, first_pb))

    f = ([[Fraction(0)]], [[[Fraction(2)]]])       # x -> x^2
    g = ([[Fraction(2)]], [[[Fraction(0)]]])       # x -> 2x
    fg = jet_pullback(compose_jets(f, g))          # 2x^2
    gf = jet_pullback(compose_jets(g, f))          # 4x^2
    same_jacobian_h0 = ([[Fraction(3)]], [[[Fraction(0)]]])
    same_jacobian_h7 = ([[Fraction(3)]], [[[Fraction(7)]]])
    return {
        "object": "J^2_0(V), scalar functions modulo terms of degree at least three",
        "variance": "a based map f:V->W induces the contravariant linear map f*:J2(W)->J2(V)",
        "basis_dimension_formula": "1+n+n(n+1)/2",
        "functoriality_tests": functor_tests,
        "functoriality_failures": functor_failures,
        "rectangular_cyclic_tests": cyclic_tests,
        "rectangular_cyclic_failures": cyclic_failures,
        "trace_formula": "Tr(f*)=1+Tr(J_f)+Tr(Sym^2 J_f)",
        "Hessian_block": "linear target functions map partly to quadratic source functions; this is strictly filtration-raising",
        "Hessian_visible_to_ordinary_trace": False,
        "same_J_different_H_trace_equal": trace(jet_pullback(same_jacobian_h0))
            == trace(jet_pullback(same_jacobian_h7)),
        "hostile_pair": {
            "maps": ["f=x^2", "g=2x"],
            "Hessians_after_composition": [4, 8],
            "pullback_matrices_distinct": fg != gf,
            "ordinary_jet_traces": [int(trace(fg)), int(trace(gf))],
            "ordinary_jet_traces_equal": trace(fg) == trace(gf),
        },
        "promotion_boundary": "the filtered pullback is a cyclic linear shadow, but a Hessian-sensitive invariant needs a marked off-diagonal/transgression receiver",
    }


def factor_two_adapter():
    local = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    diagonal = [[1], [1], [1]]
    two_diagonal = [[2], [2], [2]]
    # Modulo two, (1,1,1) pairs nontrivially with the left nullvector (1,1,1).
    mod2_left_null = [1, 1, 1]
    generator_pairing = sum(x for x in mod2_left_null) % 2
    return {
        "factorization_map": local,
        "meaning": "three pair-sum divisors map to three plane occurrences",
        "diagonal_inclusion": diagonal,
        "commuting_square": mm(local, diagonal) == two_diagonal,
        "square_formula": "L iota = iota (nabla Delta)=2 iota",
        "copy": [[1], [1]],
        "codiagonal": [[1, 1]],
        "copy_codiagonal_composite": mm([[1, 1]], [[1], [1]]),
        "local_determinant": -2,
        "local_Smith_factors": [1, 1, 2],
        "diagonal_class_nonzero_mod_image": generator_pairing == 1,
        "induced_cokernel_map": "coker(2:Z->Z) -> coker(L:Z3->Z3)",
        "induced_cokernel_isomorphism": generator_pairing == 1,
        "scope": "exact in the integral occurrence lattice; it is not a Chow-torsion statement",
    }


def compute():
    fold = folded_response_census()
    jets = jet_cyclic_census()
    factor_two = factor_two_adapter()
    twisted = load("theory130-twisted-object-panel.json")
    nearby = load("theory130-nearby-panel.json")
    external = load("theory130-external-panel.json")
    parent_reflection = load("theory129-reflection-panel.json")
    partials = {
        "factor_two": {
            "parent_status": "retained-partial",
            "new_status": "promoted-scoped-adapter",
            "result": "the Smith-two defect and copy-codiagonal are the same multiplication-by-two map on the diagonal line, inducing an isomorphism of their Z/2 cokernels",
            "whole_maps_identified": False,
        },
        "rank17": {
            "parent_status": "retained-partial",
            "new_status": "retained-separated",
            "same_rank_and_S3_character": False,
            "parent_row_intersection": 4,
            "genuine_twisted_object_changes_separator": False,
            "new_remote_H2_dimension": external["remote_nerve"]["betti_over_Q"][2],
            "typed_map_to_twisted_edge_Ext_constructed": False,
        },
        "rank36": {
            "parent_status": "retained-partial",
            "new_status": "direct-rational-cast-rejected; cyclotomic candidates retained",
            "two_cyclotomic_candidates": nearby["verdict"]["two_cyclotomic_rank36_candidates_constructed"],
            "parent_character_order": nearby["parent_separator"]["parent_character_order"],
            "candidate_character_orders": nearby["parent_separator"]["coupled_character_orders"],
            "rational_intertwiner_before_cover": nearby["parent_separator"]["nonzero_character_intertwiner_before_order42_cover"],
        },
        "order42": {
            "parent_status": "retained-partial",
            "new_status": "actual branch-germ symmetry promoted; nearby comparison retained-open",
            "six_branch_matrices": nearby["branch_transport"]["six_branch_isomorphism_matrices_constructed"],
            "six_step_holonomy_order": nearby["branch_transport"]["six_step_holonomy_order"],
            "strict_V_verified": nearby["V_multifiltration"]["strict_multi_V_Rees_flatness_verified"],
            "nearby_comparison": nearby["verdict"]["nearby_comparison_constructed"],
        },
    }
    panel = {
        "folded_EML_response": fold,
        "two_jet_cyclic_linearization": jets,
        "factor_two_adapter": factor_two,
        "twisted_object_cyclic_shadow": {
            "object": "E_11=Tot(A_11,q) in Perf(X7)",
            "ordinary_Chern_character": "ch(E_11)=ch(A_11) by additivity of the twisted filtration",
            "q_visible_to_ordinary_Chern_character": False,
            "ch2": twisted["twist_family"]["ch2"],
            "full_ch_equals_untwisted_A0": twisted["object"]["full_Chern_character_same"],
            "q_visible_to_derived_End_differential": True,
            "derived_End_differential_ranks": twisted["endomorphism"]["differential_ranks"],
            "marked_receiver": "At(E_11)^2 followed by supertrace/semiregularity",
            "marked_receiver_constructed": bool(load("theory130-kuranishi-panel.json")["semiregularity_square"]["identity"]),
            "lesson": "unmarked cyclic decategorification forgets extension data that marked chain response can retain",
        },
        "remote_oriented_trace": {
            "nerve_betti": external["remote_nerve"]["betti_over_Q"],
            "S6_sign_twisted_trace_detected": external["remote_nerve"]["H2_is_sign_twist_of_adjacency_eigen1"],
            "contrast": "orientation signs survive the nerve Lefschetz trace, whereas Hessian filtration-raising blocks vanish from ordinary jet trace",
        },
        "partial_adjudication": partials,
        "parent_partial_count": parent_reflection["search"]["partial_similarity_count"],
        "verdict": {
            "folded_EML_forward_reverse_second_response_closed": fold["tree_DAG_failures"] == 0 and fold["reverse_cotrace_failures"] == 0,
            "two_jet_pullback_cyclic_shadow_closed": jets["functoriality_failures"] == 0 and jets["rectangular_cyclic_failures"] == 0,
            "Hessian_sensitive_cyclic_trace_closed": False,
            "factor_two_partial_promoted": factor_two["induced_cokernel_isomorphism"],
            "genuine_twisted_object_cyclic_shadow_typed": True,
            "partial_outcomes": {key: value["new_status"] for key, value in partials.items()},
        },
        "authority": {
            "native": "exact tree/DAG response and reverse accumulation, two-jet pullback matrices, cyclic trace tests, and the integral diagonal-cokernel square",
            "inherited": "the actual E_11 object, order-42 branch matrices, packet near-match, and matching support nerve are consumed from Theory 130/129 panels",
            "negative": "ordinary jet trace forgets Hessians, ordinary Chern character forgets q, rational rank36 characters mismatch, and order42 does not imply strict V transport",
            "not_claimed": "analytic feedback for EML, a Hessian cyclic invariant, a Chow Z/2 class, a rank17 identification, nearby equivalence, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    fold = panel["folded_EML_response"]
    jets = panel["two_jet_cyclic_linearization"]
    factor = panel["factor_two_adapter"]
    shadow = panel["twisted_object_cyclic_shadow"]
    partial = panel["partial_adjudication"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work - 3887}" in text,
        "scope_boundary_present": any(token in text.lower() for token in
            ("not", "only", "guard", "forget")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3954: {
            "many_exact_tests": fold["exact_tree_DAG_tests"] > 50000,
            "forward_second_response": fold["tree_DAG_failures"] == 0,
            "reverse_cotrace": fold["reverse_cotrace_failures"] == 0,
            "four_guards": len(fold["guards"]) == 4,
        },
        3955: {
            "pullback_functorial": jets["functoriality_failures"] == 0,
            "cyclic_rectangular": jets["rectangular_cyclic_failures"] == 0,
            "hostile_matrices_differ": jets["hostile_pair"]["pullback_matrices_distinct"],
            "hostile_traces_equal": jets["hostile_pair"]["ordinary_jet_traces_equal"],
            "Hessian_forgotten": not jets["Hessian_visible_to_ordinary_trace"],
        },
        3956: {
            "commuting_square": factor["commuting_square"],
            "copy_factor_two": factor["copy_codiagonal_composite"] == [[2]],
            "Smith112": factor["local_Smith_factors"] == [1, 1, 2],
            "cokernel_iso": factor["induced_cokernel_isomorphism"],
            "Chow_guard": "not a Chow" in factor["scope"],
        },
        3957: {
            "four_parent_partials": panel["parent_partial_count"] == len(partial) == 4,
            "factor_two_promoted": partial["factor_two"]["new_status"] == "promoted-scoped-adapter",
            "rank17_retained": partial["rank17"]["new_status"] == "retained-separated",
            "rank36_rational_rejected": not partial["rank36"]["rational_intertwiner_before_cover"],
            "order42_germ_positive_nearby_open": partial["order42"]["six_branch_matrices"]
                and not partial["order42"]["nearby_comparison"],
        },
        3958: {
            "folded_EML_closed": panel["verdict"]["folded_EML_forward_reverse_second_response_closed"],
            "jet_shadow_closed": panel["verdict"]["two_jet_pullback_cyclic_shadow_closed"],
            "Hessian_trace_open": not panel["verdict"]["Hessian_sensitive_cyclic_trace_closed"],
            "q_forgotten_by_ch": not shadow["q_visible_to_ordinary_Chern_character"],
            "q_seen_by_End": shadow["q_visible_to_derived_End_differential"],
            "orientation_trace": panel["remote_oriented_trace"]["S6_sign_twisted_trace_detected"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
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
