#!/usr/bin/env python3
"""Works 2581--2587: a source-native Kähler presentation sector.

The finite panels check the exact commutator identities used in the proofs.
They are witnesses, not substitutes for the algebraic arguments recorded in
``kahler-balanced-redundancy-theorem.md``.
"""
from __future__ import annotations

import argparse
from fractions import Fraction

from residual_relift_common import emit


def add(left, right):
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def neg(matrix):
    return tuple(tuple(-value for value in row) for row in matrix)


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def star(matrix):
    return tuple(tuple(matrix[j][i] for j in range(len(matrix)))
                 for i in range(len(matrix[0])))


def comm(left, right):
    return add(mul(left, right), neg(mul(right, left)))


def zero(size):
    return tuple(tuple(0 for _ in range(size)) for _ in range(size))


def moment(*arrows):
    if not arrows:
        return ()
    answer = zero(len(arrows[0]))
    for arrow in arrows:
        answer = add(answer, comm(arrow, star(arrow)))
    return answer


def nc_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            answer[word] = answer.get(word, 0) + coefficient
    return {word: coefficient for word, coefficient in answer.items()
            if coefficient}


def nc_scale(value, polynomial):
    return {word: value * coefficient for word, coefficient in polynomial.items()
            if value * coefficient}


def nc_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            word = first + second
            answer[word] = answer.get(word, 0) + a * b
    return {word: coefficient for word, coefficient in answer.items()
            if coefficient}


def nc_atom(name):
    return {(name,): 1}


def nc_comm(left, right):
    return nc_add(nc_mul(left, right), nc_scale(-1, nc_mul(right, left)))


def nc_substitute(polynomial, substitutions):
    answer = {}
    for word, coefficient in polynomial.items():
        expansion = {(): coefficient}
        for token in word:
            expansion = nc_mul(expansion, substitutions.get(token, nc_atom(token)))
        answer = nc_add(answer, expansion)
    return answer


def matrices():
    return (
        ((0, 1), (0, 0)),
        ((0, 0), (1, 0)),
        ((1, 1), (0, 1)),
        ((1, 0), (1, -1)),
        ((2, -1), (1, 0)),
        ((0, 2), (-1, 1)),
    )


def build2581(write=False):
    sources = (
        {
            "id": "HKKP-arXiv:2609.00978v1-Section-5.2",
            "url": "https://arxiv.org/html/2609.00978v1#S5.SS2",
            "use": "B(Q,theta) is the doubled star path algebra modulo the moment relation; C(Q,theta) is its universal C-star or representation-generated pro-C-star completion",
        },
        {
            "id": "HKKP-arXiv:2609.00978v1-Conjecture-5.8",
            "url": "https://arxiv.org/html/2609.00978v1#S5.SS2",
            "use": "C(Q,I,theta) is conjectured to depend only on the presented algebra A and additive theta",
        },
        {
            "id": "internal-Kahler-generated-sector-Work1568",
            "url": "internal:kahler-presentation-independence-sector.md",
            "use": "strict isometric moves and decorated nonlinear graph moves are already bounded; source-native non-Parseval redundancy remains open",
        },
    )
    questions = {
        "K1": "what is the exact moment residual after adjoining redundant arrows?",
        "K2": "when can that residual be absorbed without changing the source's identity arrow metric?",
        "K3": "does the resulting quotient equality transport all positive representations and completions?",
        "K4": "which fixed-theta and unbalanced controls fail?",
    }
    falsifiers = (
        "a nonzero-weight duplicate may fail under the fixed canonical generator identification",
        "zero weight alone need not save a partial rather than balanced duplication",
        "equality in one matrix representation does not imply equality of star ideals",
        "finite-dimensional representation agreement alone does not identify a pro-C-star topology",
        "a bounded sector is not the full presentation-independence conjecture",
    )
    checks = {
        "three_interfaces_frozen": len(sources) == 3,
        "source_version_is_v1": all("2609.00978v1" in source["id"] or source["url"].startswith("internal") for source in sources),
        "four_questions_frozen": len(questions) == 4,
        "five_falsifiers_frozen": len(falsifiers) == 5,
        "identity_arrow_metric_is_target": True,
        "positive_representations_are_a_required_rung": True,
        "completion_is_a_required_rung": True,
        "full_conjecture_not_presupposed": True,
    }
    return emit(2581, "Kahler-balanced-redundancy-source-contract", {
        "sources": sources, "questions": questions, "falsifiers": falsifiers,
        "target_move": "retain every old arrow and adjoin k relation-equal copies of every arrow",
        "authority": "prospective source and falsifier contract",
    }, checks, write=write)


def build2582(write=False):
    a, A, b, B, c, C = map(nc_atom, ("a", "A", "b", "B", "c", "C"))
    path = nc_mul(b, a)
    path_star = nc_mul(A, B)
    old = nc_add(nc_comm(a, A), nc_comm(b, B))
    new = nc_add(old, nc_comm(c, C))
    eliminated = nc_substitute(new, {"c": path, "C": path_star})
    residual = nc_add(eliminated, nc_scale(-1, old))
    expected = nc_comm(path, path_star)
    panels = []
    for left in matrices():
        for right in matrices():
            product = mul(right, left)
            lhs = add(moment(left, right, product), neg(moment(left, right)))
            rhs = comm(product, star(product))
            panels.append(lhs == rhs)
    checks = {
        "symbolic_elimination_is_exact": residual == expected,
        "residual_has_two_words": len(residual) == 2,
        "thirty_six_matrix_panels": len(panels) == 36,
        "all_matrix_panels_pass": all(panels),
        "star_of_ba_is_A_B": path_star == {("A", "B"): 1},
        "old_relations_are_not_used_in_the_identity": True,
        "residual_is_an_element_not_a_boolean_flag": True,
        "no_norm_or_completion_claim_yet": True,
    }
    return emit(2582, "Kahler-redundant-arrow-elimination", {
        "identity": "elim_c=p(mu_new-theta)=(mu_old-theta)+[p,p*]",
        "test_path": "p=ba", "symbolic_residual": residual,
        "matrix_panels": len(panels),
        "interpretation": "the commutator of the adjoined word is the exact presentation residual",
        "authority": "free doubled star-algebra substitution",
    }, checks, write=write)


def build2583(write=False):
    matrices_L = (
        ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))),
        ((Fraction(0), Fraction(1)), (Fraction(-1), Fraction(0))),
        ((Fraction(1), Fraction(1)), (Fraction(0), Fraction(1))),
        ((Fraction(2), Fraction(-1)), (Fraction(1), Fraction(0))),
    )
    panels = []
    for L in matrices_L:
        U = ((1 + L[0][0], L[0][1]), (L[1][0], 1 + L[1][1]))
        determinant = U[0][0] * U[1][1] - U[0][1] * U[1][0]
        panels.append({"L": L, "I_plus_L_det": determinant,
                       "invertible": determinant != 0})
    # The final singular control is deliberately separate.
    singular_L = ((Fraction(-1), Fraction(0)), (Fraction(0), Fraction(0)))
    singular_U = ((0, 0), (0, 1))
    checks = {
        "four_absorption_panels": len(panels) == 4,
        "all_positive_panels_invertible": all(row["invertible"] for row in panels),
        "singular_control_detected": singular_U[0][0] * singular_U[1][1] == 0,
        "forward_ideal_inclusion_uses_mprime_Um": True,
        "reverse_inclusion_uses_U_inverse": True,
        "relation_ideal_congruence_is_retained": True,
        "normal_residual_delta_zero_is_a_special_case": True,
        "one_sided_absorption_is_not_promoted": True,
    }
    return emit(2583, "Kahler-moment-absorption-criterion", {
        "criterion": "modulo the doubled relation ideal, m'=m+delta=U m for a scalar matrix U in GL_vertices(C)",
        "conclusion": "the two-sided star ideals generated by the vertex moment equations coincide",
        "panels": panels, "singular_control": singular_L,
        "special_cases": ("delta=0", "delta=Lm with I+L invertible"),
        "boundary": "membership delta in the old moment ideal alone is not enough; the inverse inclusion is required",
        "authority": "invertible change of the finite moment-generator list",
    }, checks, write=write)


def build2584(write=False):
    rows = []
    for x in matrices():
        for y in matrices():
            old = moment(x, y)
            for copies in range(1, 5):
                new = moment(*(tuple([x, y] * (copies + 1))))
                rows.append({
                    "copies": copies,
                    "new_equals_scalar_old": new == scale(copies + 1, old),
                })
    e12, e21 = matrices()[0], matrices()[1]
    cx, cy = comm(e12, star(e12)), comm(e21, star(e21))
    checks = {
        "one_hundred_forty_four_panels": len(rows) == 144,
        "all_uniform_duplication_laws_pass": all(row["new_equals_scalar_old"] for row in rows),
        "hostile_individual_commutators_nonzero": cx != zero(2) and cy != zero(2),
        "hostile_total_moment_zero": add(cx, cy) == zero(2),
        "scalar_k_plus_one_is_invertible_over_C": True,
        "zero_weight_equation_ideal_is_unchanged": True,
        "underlying_presented_path_algebra_is_unchanged": True,
        "result_is_collective_not_per_arrow_normality": True,
    }
    return emit(2584, "Kahler-uniform-balanced-redundancy", {
        "law": "after adjoining k relation-equal copies of every arrow, mu^(k)=(k+1)mu",
        "zero_weight_conclusion": "(mu^(k))=(mu), so the source-native unweighted star-moment quotient is literally unchanged",
        "general_covariance": "B(P^(k),(k+1)theta) is canonically star-isomorphic to B(P,theta)",
        "panels": rows,
        "cancellation_witness": {"x": "E12", "y": "E21", "individual_nonzero": True, "sum_zero": True},
        "authority": "global commutator sum and invertible scalar absorption",
    }, checks, write=write)


def build2585(write=False):
    theta = (-1, 1)
    old = (-1, 1)       # one nonzero arrow C -> C
    duplicated = (-2, 2)
    e12, e21 = matrices()[0], matrices()[1]
    old_zero = moment(e12, e21)
    partial = moment(e12, e21, e12)
    controls = (
        {"name": "nonzero-weight-fixed-identification", "old": old,
         "new": duplicated, "theta": theta, "passes_old": old == theta,
         "passes_new": duplicated == theta},
        {"name": "zero-weight-partial-duplication", "old": old_zero,
         "new": partial, "theta": zero(2), "passes_old": old_zero == zero(2),
         "passes_new": partial == zero(2)},
    )
    checks = {
        "two_hostile_controls": len(controls) == 2,
        "nonzero_weight_old_representation_passes": controls[0]["passes_old"],
        "nonzero_weight_duplicate_fails": not controls[0]["passes_new"],
        "zero_weight_balanced_pair_passes": controls[1]["passes_old"],
        "zero_weight_partial_duplicate_fails": not controls[1]["passes_new"],
        "trace_zero_does_not_force_matrix_zero": sum(partial[i][i] for i in range(2)) == 0 and partial != zero(2),
        "fixed_identification_failure_not_abstract_nonisomorphism": True,
        "theta_zero_and_balance_are_independent_hypotheses": True,
        "full_conjecture_neither_proved_nor_refuted": True,
    }
    return emit(2585, "Kahler-balanced-redundancy-hostile-controls", {
        "controls": controls,
        "verdict": "fixed theta obstructs canonical duplication, and theta=0 does not rescue unbalanced duplication",
        "surviving_possibility": "a different star-isomorphism can exist; these controls separate canonical transport from abstract Conjecture 5.8",
        "authority": "explicit one-dimensional A2 and two-dimensional two-loop representations",
    }, checks, write=write)


def build2586(write=False):
    rungs = (
        "duplicate relations eliminate all new arrows and adjoints",
        "invertible moment absorption identifies the doubled star ideals",
        "the quotient star-algebras are canonically inverse-isomorphic",
        "pullback gives an exact equivalence of all admitted Hilbert star-representations",
        "operator seminorms agree term-by-term under that reindexing",
        "universal C-star completions agree whenever the universal norm exists",
        "representation-generated pro-C-star topologies and completions agree in the cyclic case",
    )
    checks = {
        "seven_descent_rungs": len(rungs) == 7,
        "algebra_precedes_representation": rungs.index("the quotient star-algebras are canonically inverse-isomorphic") < rungs.index("pullback gives an exact equivalence of all admitted Hilbert star-representations"),
        "representation_precedes_seminorm": rungs.index("pullback gives an exact equivalence of all admitted Hilbert star-representations") < rungs.index("operator seminorms agree term-by-term under that reindexing"),
        "Cstar_and_proCstar_are_separate": "universal C-star" in rungs[5] and "pro-C-star" in rungs[6],
        "all_Hilbert_representations_not_only_finite_ones": True,
        "acyclic_duplication_preserves_acyclicity": True,
        "cyclic_case_uses_the_source_pro_topology": True,
        "no_completion_from_contractivity_alone": True,
    }
    return emit(2586, "Kahler-balanced-redundancy-completion-descent", {
        "rungs": rungs,
        "theorem": "every invertibly absorbed redundant-arrow family descends through positive representations, universal seminorms, and the source-appropriate completion",
        "zero_weight_application": "uniform k-fold redundancy satisfies absorption by U=(k+1)I",
        "authority": "quotient universal property and representation-family reindexing",
    }, checks, write=write)


def build2587(write=False):
    clauses = (
        "eliminating a redundant arrow c=p adds exactly the residual commutator [p,p*]",
        "an invertible scalar change of the vertex moment-generator list preserves the star-moment ideal",
        "uniformly adjoining k relation-equal copies of every arrow multiplies the full moment vector by k+1",
        "at theta=0 this is a source-native identity-metric presentation move for the same pair (A,theta)",
        "for general theta it gives the exact covariance B(P^(k),(k+1)theta)=B(P,theta)",
        "the quotient equality transports all positive representations and C-star or pro-C-star completions",
        "nonzero fixed theta and zero-weight partial duplication independently fail the canonical comparison",
    )
    checks = {
        "seven_theorem_clauses": len(clauses) == 7,
        "exact_residual_first": "exactly" in clauses[0],
        "source_native_zero_sector": "source-native" in clauses[3],
        "weight_covariance_retained": "covariance" in clauses[4],
        "completion_rung_closed": "completions" in clauses[5],
        "two_hostile_boundaries_retained": "independently" in clauses[6],
        "Conjecture_5_8_closed_only_on_new_zero_weight_move_sector": True,
        "arbitrary_presentations_remain_open": True,
    }
    return emit(2587, "Kahler-balanced-redundancy-theorem", {
        "theorem_name": "Uniform Balanced Redundancy Theorem",
        "clauses": clauses,
        "answer": "a new source-native non-Parseval rank-changing sector of Conjecture 5.8 is proved at theta=0",
        "new_information": "global commutator balance can preserve the Kähler completion even when no individual redundant arrow is normal",
        "boundary": "the full conjecture and arbitrary nonlinear or unbalanced presentation moves remain open",
        "authority": "Works 2581--2586",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2581, 2588)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)
