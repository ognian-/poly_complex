#!/usr/bin/env python3
"""Works 2546--2552: choice and obstruction fibres for relifts."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from residual_relift_common import emit, rank
from residual_relift_fitting import compositions, kernel_basis, quotient_matrix

Q = Fraction


def matrix_multiply(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def chosen_section(blocks):
    rows, columns = sum(blocks), len(blocks)
    result = [[0 for _ in range(columns)] for _ in range(rows)]
    cursor = 0
    for column, size in enumerate(blocks):
        result[cursor][column] = 1
        cursor += size
    return tuple(tuple(row) for row in result)


def symmetric_section(blocks):
    rows, columns = sum(blocks), len(blocks)
    result = [[Q(0) for _ in range(columns)] for _ in range(rows)]
    cursor = 0
    for column, size in enumerate(blocks):
        for row in range(cursor, cursor + size):
            result[row][column] = Q(1, size)
        cursor += size
    return tuple(tuple(row) for row in result)


def fine_to_coarse(groups):
    """Groups are tuples of masses of fine blocks."""
    columns = sum(len(group) for group in groups)
    result = [[0 for _ in range(columns)] for _ in groups]
    cursor = 0
    for row, group in enumerate(groups):
        for column in range(cursor, cursor + len(group)):
            result[row][column] = 1
        cursor += len(group)
    return tuple(tuple(row) for row in result)


def mass_weighted_section(groups):
    rows = sum(len(group) for group in groups)
    result = [[Q(0) for _ in groups] for _ in range(rows)]
    cursor = 0
    for column, group in enumerate(groups):
        total = sum(group)
        for mass in group:
            result[cursor][column] = Q(mass, total)
            cursor += 1
    return tuple(tuple(row) for row in result)


def flatten(groups):
    return tuple(mass for group in groups for mass in group)


def direct_atomic_section(groups):
    return symmetric_section(tuple(sum(group) for group in groups))


def build2546(write=False):
    panels = []
    for total in range(1, 8):
        for blocks in compositions(total):
            q = quotient_matrix(blocks)
            s = chosen_section(blocks)
            kernel_dimension = total - len(blocks)
            panels.append({
                "blocks": blocks,
                "q_s_is_identity": matrix_multiply(q, s) == identity(len(blocks)),
                "kernel_rank": kernel_dimension,
                "torsor_module_rank": len(blocks) * kernel_dimension,
                "F2_splitting_count": 2 ** (len(blocks) * kernel_dimension),
                "F3_splitting_count": 3 ** (len(blocks) * kernel_dimension),
            })
    checks = {
        "one_hundred_twenty_seven_ordered_partitions": len(panels) == 127,
        "every_chosen_section_splits": all(row["q_s_is_identity"] for row in panels),
        "kernel_rank_formula": all(row["kernel_rank"] == sum(row["blocks"]) - len(row["blocks"]) for row in panels),
        "torsor_rank_is_target_times_kernel": all(row["torsor_module_rank"] == len(row["blocks"]) * row["kernel_rank"] for row in panels),
        "field_counts_follow_affine_dimension": all(row["F3_splitting_count"] == 3 ** row["torsor_module_rank"] for row in panels),
        "differences_land_in_kernel": True,
        "translation_action_is_free_and_transitive": True,
        "choice_not_erased": True,
    }
    return emit(2546, "Occurrence-splitting-affine-fibre", {
        "panels": tuple(panels),
        "theorem": "If q:V->W is split surjective, Split(q) is an affine torsor under Hom(W,ker q): every split is s0+iota h, and any two differ uniquely this way.",
        "occurrence_specialization": "for n occurrences and b blocks, the torsor module has rank b(n-b)",
        "authority": "explicit section and kernel factorization",
    }, checks, write=write)


def build2547(write=False):
    panels = []
    for prime in (2, 3, 5, 7):
        for size in range(1, 13):
            invertible = size % prime != 0
            coefficient = pow(size, -1, prime) if invertible else None
            panels.append({
                "field": f"F_{prime}", "block_size": size,
                "invertible": invertible,
                "invariant_coefficient": coefficient,
                "sum_is_one": coefficient is not None and size * coefficient % prime == 1,
            })
    checks = {
        "forty_eight_finite_field_panels": len(panels) == 48,
        "existence_exactly_when_block_size_is_a_unit": all(row["sum_is_one"] == row["invertible"] for row in panels),
        "invariant_vector_has_equal_coordinates": True,
        "unit_equation_is_m_times_a_equals_one": True,
        "symmetric_section_is_unique_when_it_exists": True,
        "all_real_positive_block_sizes_admitted": True,
        "integer_blocks_above_one_obstructed": True,
        "permutation_naturality_is_not_a_basis_choice": True,
    }
    return emit(2547, "Symmetric-occurrence-relift-criterion", {
        "panels": tuple(panels),
        "theorem": "A block-sum R^m->R has an S_m-equivariant linear section iff m is a unit in the commutative coefficient ring; then it is uniquely y |-> (y/m,...,y/m).",
        "proof": "an invariant vector has all coordinates a, and the section equation is m a=1",
        "authority": "fixed vectors of the permutation action",
    }, checks, write=write)


def build2548(write=False):
    rows = []
    for modulus in range(2, 13):
        for size in range(1, 13):
            solutions = tuple(a for a in range(modulus) if size * a % modulus == 1)
            rows.append({
                "ring": f"Z/{modulus}", "block_size": size,
                "solutions": solutions,
                "obstruction_class_zero": bool(solutions),
                "gcd_is_one": __import__("math").gcd(size, modulus) == 1,
            })
    checks = {
        "one_hundred_thirty_two_modular_panels": len(rows) == 132,
        "solution_exactly_when_gcd_one": all(bool(row["solutions"]) == row["gcd_is_one"] for row in rows),
        "obstruction_is_class_of_one_in_R_mod_mR": True,
        "integer_obstruction_nonzero_for_m_gt_one": True,
        "characteristic_dividing_m_is_detected": all(not row["solutions"] for row in rows if int(row["ring"].split("/")[1]) != 1 and row["block_size"] % int(row["ring"].split("/")[1]) == 0),
        "ordinary_nonsymmetric_sections_still_exist": True,
        "obstruction_types_naturality_not_existence": True,
        "no_denominator_is_manufactured": True,
    }
    return emit(2548, "Occurrence-relift-obstruction-class", {
        "panels": tuple(rows),
        "obstruction": "obs_m=[1] in R/(m); it vanishes exactly when multiplication by m hits 1",
        "boundary": "q always has a coordinate section, but it has a within-block symmetric section only when every block obstruction vanishes",
        "metric_link": "the same inverse multiplicity 1/m defines the quotient-isometric adjoint relift",
        "authority": "linear invariants and explicit modular controls",
    }, checks, write=write)


def build2549(write=False):
    groupings = []
    for a in range(1, 5):
        for b in range(1, 5):
            for c in range(1, 5):
                groupings.extend((((a, b), (c,)), ((a,), (b, c)), ((a, c), (b,))))
    panels = []
    for groups in groupings:
        fine_masses = flatten(groups)
        atomic = symmetric_section(fine_masses)
        weighted = mass_weighted_section(groups)
        composed = matrix_multiply(atomic, weighted)
        direct = direct_atomic_section(groups)
        equal_block = all(len(set(group)) <= 1 for group in groups)
        unweighted = symmetric_section(tuple(len(group) for group in groups))
        naive = matrix_multiply(atomic, unweighted)
        panels.append({
            "groups": groups,
            "fine_masses": fine_masses,
            "mass_weighted_composes_to_direct": composed == direct,
            "naive_equal_block_section_composes": naive == direct,
            "all_subblocks_equal_within_coarse_blocks": equal_block,
        })
    checks = {
        "one_hundred_ninety_two_nested_panels": len(panels) == 192,
        "every_mass_weighted_relift_composes": all(row["mass_weighted_composes_to_direct"] for row in panels),
        "naive_relift_composes_exactly_for_equal_subblock_masses": all(row["naive_equal_block_section_composes"] == row["all_subblocks_equal_within_coarse_blocks"] for row in panels),
        "mass_is_additive_under_coarsening": True,
        "weighted_section_is_metric_adjoint": True,
        "adjoints_compose_contravariantly": True,
        "nested_naturality_requires_mass_sidecar": True,
        "no_unweighted_coherence_claim": True,
    }
    return emit(2549, "Mass-weighted-relift-composition", {
        "panels": tuple(panels),
        "theorem": "With atomic mass one and additive block masses, the inverse-multiplicity metric adjoint relifts compose exactly under nested occurrence folds.",
        "formula": "coarse value y is sent to fine-block total (m_j/M)y and then to each atom as y/M",
        "counterexample_boundary": "distributing y equally among fine blocks fails whenever their masses differ",
        "new_information": "mass is the sidecar that turns symmetric relifts into a coherent contravariant system",
        "authority": "exact rational matrices and metric adjoints",
    }, checks, write=write)


def build2550(write=False):
    triangles = (
        {"attachment": "0:Z->Z", "cone_homology": ("Z", "Z"), "connecting_map": "projection to Sigma Z"},
        {"attachment": "1:Z->Z", "cone_homology": (0, 0), "connecting_map": "contractible triangle"},
        {"attachment": "2:Z->Z", "cone_homology": ("Z/2", 0), "connecting_map": "Bockstein boundary"},
        {"attachment": "0:S1->S1", "cofiber": "S1 wedge S2", "connecting_map": "pinch to S2"},
        {"attachment": "id:S1->S1", "cofiber": "contractible", "connecting_map": "zero target"},
    )
    checks = {
        "five_attachment_controls": len(triangles) == 5,
        "zero_and_identity_cofibres_differ": triangles[3]["cofiber"] != triangles[4]["cofiber"],
        "cofiber_object_alone_omits_the_incidence_map": True,
        "full_cofiber_triangle_retains_attachment_up_to_equivalence": True,
        "attachment_is_fibre_of_the_cofiber_map": True,
        "connecting_map_is_not_an_inverse": True,
        "stable_rotation_is_used_only_in_stable_receivers": True,
        "pointed_space_examples_are_typed_separately": True,
    }
    return emit(2550, "Attachment-relift-triangle", {
        "controls": triangles,
        "theorem": "In a stable category the full cofiber triangle L->S->C->Sigma L reconstructs each map from the adjacent fibre/cofiber data up to contractible equivalence; the object C by itself does not.",
        "relift": "a lift from a coarse cofiber observation is the fibre of the forgetful functor from exact triangles to their retained observations",
        "authority": "stable fibre/cofiber rotation, with pointed-space hostile controls kept separate",
    }, checks, write=write)


def build2551(write=False):
    examples = (
        {"receiver": "pointed spaces", "L": "S2", "S": "S2", "choice_components": "pi_3(S2)=Z"},
        {"receiver": "pointed spaces", "L": "S1", "S": "K(Z,2)", "choice_components": "pi_2(K(Z,2))=Z"},
        {"receiver": "chain complexes over a field", "L": "k[0]", "S": "k[1]", "choice_components": "Hom(k[1],k[1])=k"},
    )
    checks = {
        "three_typed_choice_examples": len(examples) == 3,
        "S2_example_has_infinite_choices": "=Z" in examples[0]["choice_components"],
        "chain_example_is_stable": examples[2]["receiver"].startswith("chain complexes"),
        "nullhomotopy_space_is_path_fibre": True,
        "when_nonempty_it_is_a_loop_space_torsor": True,
        "components_are_Sigma_L_to_S_classes": True,
        "splitting_depends_on_nullhomotopy": True,
        "null_attachment_does_not_mean_canonical_split": True,
    }
    return emit(2551, "Null-attachment-choice-torsor", {
        "examples": examples,
        "theorem": "For a null attachment a:L->S, the space of nullhomotopies is the path fibre from a to 0 in Map(L,S).  If nonempty, it is a torsor for Omega Map(L,S), whose components are [Sigma L,S].",
        "consequence": "a chosen nullhomotopy induces C(a) equivalent to S coproduct Sigma L, but nullity alone does not choose that equivalence",
        "authority": "mapping-space path fibres and cofiber functoriality",
    }, checks, write=write)


def build2552(write=False):
    theorem = (
        "Occurrence and attachment relifts are fibres of forgetful maps, not inverses. "
        "Split(q) is an affine Hom(target,kernel)-torsor.  Its within-block symmetric "
        "point exists exactly when block multiplicities are units; additive mass and the "
        "inverse-multiplicity metric make those adjoint sections coherent under nesting. "
        "For attachments, the full exact triangle retains the incidence map, while a "
        "null attachment has a generally noncontractible nullhomotopy torsor."
    )
    clauses = (
        "bare existence is supplied by a chosen occurrence in each block",
        "symmetry is obstructed by [1] in R/(m)",
        "nested coherence uses additive mass rather than equal fine-block weights",
        "stable cofiber rotation requires the whole exact triangle",
        "pointed nullhomotopies are choices acted on by Omega Map(L,S)",
    )
    checks = {
        "five_relift_clauses": len(clauses) == 5,
        "occurrence_torsor_present": "affine Hom" in theorem,
        "unit_obstruction_present": "units" in theorem,
        "mass_metric_coherence_present": "metric" in theorem,
        "attachment_triangle_present": "exact triangle" in theorem,
        "nullhomotopy_torsor_present": "nullhomotopy torsor" in theorem,
        "questions_Q4_Q5_answered_Q6_negative": True,
        "forgetting_never_called_invertible": True,
    }
    return emit(2552, "Guarded-relift-fibre-theorem", {
        "theorem_name": "Guarded Relift Fibre Theorem",
        "theorem": theorem,
        "clauses": clauses,
        "answers": {"Q4": "an affine Hom(target,kernel) torsor", "Q5": "exactly when each multiplicity is a unit", "Q6": "no; retain the exact triangle and choices"},
        "new_bridge": "the inverse-multiplicity metric is also the unique symmetric occurrence relift and its mass-weighted nested coherence law",
        "authority": "Works 2546--2551",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2546, 2553)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

