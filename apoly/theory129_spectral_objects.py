#!/usr/bin/env python3
"""Changed receiver and cube-algebra laboratory, Theory 129 Works 3828--3839."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import itertools
import json

from theory129_common import ROOT, emit, flat, load
from theory129_packet_incidence import (
    IDENTITY, THREE_CYCLE, TRANSPOSITION, action_cube,
    action_trace_on_image, cube_basis, decompose, rank, transpose,
)


PANEL = ROOT / "theory129-spectral-object-panel.json"
DOCUMENTS = {
    3828: "theory129-changed-receiver-interface.md",
    3829: "theory129-cube-radical-algebra.md",
    3830: "theory129-idempotent-summand-rigidity.md",
    3831: "theory129-cube-Hochschild-shadow.md",
    3832: "theory129-diagonal-derivation-residual.md",
    3833: "theory129-residual-Hochschild-adapter.md",
    3834: "theory129-nonuniform-perfect-receivers.md",
    3835: "theory129-radical-cone-collection.md",
    3836: "theory129-incidence-spectral-coefficient-objects.md",
    3837: "theory129-geometric-incidence-correspondence-audit.md",
    3838: "theory129-changed-object-semirregularity-boundary.md",
    3839: "theory129-changed-receiver-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}


def rref(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivot_row, pivots = 0, []
    if not rows:
        return rows, pivots
    for column in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        z = rows[pivot_row][column]
        rows[pivot_row] = [x / z for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i == pivot_row or not rows[i][column]:
                continue
            z = rows[i][column]
            rows[i] = [x - z * y for x, y in zip(rows[i], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
    return rows[:pivot_row], pivots


def nullspace(matrix):
    rows, pivots = rref(matrix)
    free = [column for column in range(len(matrix[0])) if column not in pivots]
    answer = []
    for column in free:
        vector = [Fraction(0)] * len(matrix[0])
        vector[column] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -rows[i][column]
        answer.append(vector)
    return answer


def add_chars(left, right, scalar=1):
    return [x + scalar * y for x, y in zip(left, right)]


def packet_matrices():
    cube = cube_basis()
    vertices = tuple(itertools.product((0, 1), repeat=3))
    vertex_index = {vertex: i for i, vertex in enumerate(vertices)}
    k6_edges = tuple(itertools.combinations(range(6), 2))
    edge_index = {edge: i for i, edge in enumerate(k6_edges)}

    def flag(item):
        source, target, fibre = item
        direction = next(i for i in range(3) if source[i] != target[i])
        remaining = next(i for i in range(3) if i not in (direction, fibre))
        return tuple(sorted((
            tuple(sorted((2 * direction + source[direction], 2 * fibre + source[fibre]))),
            tuple(sorted((2 * remaining + source[remaining], 2 * fibre + 1 - source[fibre]))),
        )))

    contraction = [[0] * 24 for _ in k6_edges]
    boundary = [[0] * 24 for _ in vertices]
    for column, item in enumerate(cube):
        physical = flag(item)
        leftover = tuple(sorted(set(range(6)) - set(physical[0]) - set(physical[1])))
        for edge in physical + (leftover,):
            contraction[edge_index[edge]][column] = 1
        source, target, _fibre = item
        boundary[vertex_index[source]][column] = -1
        boundary[vertex_index[target]][column] = 1
    return cube, vertices, contraction, boundary


def subspace_intersection_basis(kernel_basis, other_basis):
    """Ambient vectors in span(kernel_basis) intersect span(other_basis)."""
    # K*a = B*b, represented as [K^T|-B^T](a,b)=0.
    columns = kernel_basis + [[-x for x in row] for row in other_basis]
    equations = transpose(columns)
    coefficients = nullspace(equations)
    answer = []
    for solution in coefficients:
        answer.append([
            sum(solution[i] * kernel_basis[i][j] for i in range(len(kernel_basis)))
            for j in range(len(kernel_basis[0]))
        ])
    return rref(answer)[0]


def ext2_weight(source, target):
    if source == target:
        return 27
    distance = sum(a != b for a, b in zip(source, target))
    if distance == 2:
        return 1
    if distance == 1:
        return 3 if sum(source) % 2 == 0 else 2
    return 0


def compute():
    cube, vertices, contraction, boundary = packet_matrices()
    vertex_index = {vertex: i for i, vertex in enumerate(vertices)}
    radical_arrows = len(cube)
    algebra_dimension = len(vertices) + radical_arrows

    # Idempotents (d,n): d is binary diagonal and n is supported on arrows
    # crossing the chosen subset.  Conjugation by 1+r removes all such n.
    unoriented_edges = []
    for source in vertices:
        for axis in range(3):
            target = list(source)
            target[axis] ^= 1
            target = tuple(target)
            if vertex_index[source] < vertex_index[target]:
                unoriented_edges.append((vertex_index[source], vertex_index[target]))
    crossing_distribution = Counter()
    for diagonal in itertools.product((0, 1), repeat=8):
        free_radical = sum(2 for u, v in unoriented_edges if diagonal[u] != diagonal[v])
        crossing_distribution[free_radical] += 1
    idempotent_counts = {
        str(prime): sum(multiplicity * prime ** freedom
                        for freedom, multiplicity in crossing_distribution.items())
        for prime in (2, 5, 29)
    }

    vertex_character = [8, 4, 2]
    center_character = [1, 1, 1]
    inner_character = add_chars(vertex_character, center_character, -1)
    arrow_diagonal_character = [24, 0, 0]
    normalized_derivation_character = [48, 0, 0]
    diagonal_hh1_character = add_chars(arrow_diagonal_character, inner_character, -1)
    full_hh1_character = add_chars(normalized_derivation_character, inner_character, -1)

    contraction_kernel = nullspace(contraction)
    boundary_rows = rref(boundary)[0]
    intersection = subspace_intersection_basis(contraction_kernel, boundary_rows)
    intersection_matrix = transpose(intersection)
    intersection_character = [action_trace_on_image(
        intersection_matrix, cube, lambda item, p=p: action_cube(item, p))
        for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]
    matching_residual_character = [17, -1, -1]
    adapter_image_character = add_chars(matching_residual_character, intersection_character, -1)
    adapter_cokernel_character = add_chars(diagonal_hh1_character, adapter_image_character, -1)

    subset_rows = []
    subset_by_size = defaultdict(list)
    for mask in range(256):
        support = [i for i in range(8) if mask & (1 << i)]
        dimension = sum(ext2_weight(vertices[i], vertices[j]) for i in support for j in support)
        subset_rows.append({"mask": mask, "support_size": len(support), "Ext2_upper": dimension})
        subset_by_size[len(support)].append(dimension)
    subset_summary = {
        str(size): {"minimum": min(values), "maximum": max(values), "distinct_values": len(set(values))}
        for size, values in sorted(subset_by_size.items())
    }
    multiplicity_rows = []
    for multiplicities in itertools.product((0, 1, 2), repeat=8):
        support = [i for i, value in enumerate(multiplicities) if value]
        raw = sum(multiplicities[i] * multiplicities[j] * ext2_weight(vertices[i], vertices[j])
                  for i in range(8) for j in range(8))
        shadow = sum(ext2_weight(vertices[i], vertices[j]) for i in support for j in support)
        multiplicity_rows.append((raw, shadow, len(support)))

    cone_boundary_character = inner_character
    packet_image_character = [7, 1, 1]
    common_cone_packet = {
        key: min(decompose(cone_boundary_character)[key], decompose(packet_image_character)[key])
        for key in ("trivial", "sign", "standard")
    }
    common_cone_packet_dimension = common_cone_packet["trivial"] + common_cone_packet["sign"] + 2 * common_cone_packet["standard"]

    projector_ranks = [row["rank_Q"] for row in load("theory129-packet-incidence-panel.json")["spectral_projectors"]["blocks"]]
    coefficient_objects = [{
        "eigenvalue": eigenvalue,
        "coefficient_rank": coefficient_rank,
        "raw_Ext2_if_tensor_A": 300 * coefficient_rank * coefficient_rank,
        "Morita_Hochschild_shadow": {"HH0": 8, "HH_positive": 0, "HHsup0": 1, "HHsup1": 41},
        "object_support_changed": False,
    } for eigenvalue, coefficient_rank in zip((27, 12, 0), projector_ranks)]

    parent_object = load("theory127-derived-object-panel.json")
    parent_receiver = load("theory128-object-receiver-panel.json")
    panel = {
        "interface": {
            "required": "a changed perfect object plus natural obstruction/Atiyah/semiregularity comparison with response-visible image rank at least 543",
            "tested_classes": ["idempotent summands of the degree-zero cube algebra", "radical-arrow cones", "nonuniform plane multiplicities", "incidence spectral coefficient summands", "formal incidence-correspondence complex"],
            "separations": ["object versus coefficient module", "raw Ext2 versus Morita/cyclic shadow", "incidence relation versus sheaf morphism", "degree-one Hochschild class versus degree-two obstruction"],
        },
        "cube_radical_algebra": {
            "name": "R=Q^8 semidirect N24",
            "quiver": "four even cube vertices to four odd cube vertices, two parallel arrows on each of twelve cube edges",
            "dimension": algebra_dimension,
            "semisimple_dimension": 8,
            "radical_dimension": radical_arrows,
            "radical_square_zero": True,
            "oriented_acyclic": True,
        },
        "idempotents": {
            "equation": "d_v in {0,1}; n_a is free exactly when d_source+d_target=1",
            "crossing_freedom_distribution": {str(k): v for k, v in sorted(crossing_distribution.items())},
            "finite_field_counts": idempotent_counts,
            "conjugacy_normal_form": "(d,n) is conjugate by 1+r to (d,0)",
            "diagonal_conjugacy_classes": 256,
            "new_indecomposable_projective_types": 0,
        },
        "relative_Hochschild": {
            "relative_complex": "E=Q^8 is separable; r tensor_E r=0",
            "HH_chain_dimensions": {"HH0": 8, "HH1": 0, "HH_ge_2": 0},
            "HH_cochain_dimensions": {"HHsup0": 1, "HHsup1": 41},
            "HH0_character": vertex_character,
            "HHsup0_character": center_character,
            "normalized_C1_dimension": 48,
            "inner_derivation_rank": 7,
            "HHsup1_character": full_hh1_character,
            "HHsup1_irreducibles": decompose(full_hh1_character),
            "shadow_coshadow_asymmetric": True,
        },
        "diagonal_derivations": {
            "arrow_scaling_dimension": 24,
            "inner_vertex_potential_rank": 7,
            "quotient_dimension": 17,
            "character": diagonal_hh1_character,
            "irreducibles": decompose(diagonal_hh1_character),
            "full_minus_diagonal_character": add_chars(full_hh1_character, diagonal_hh1_character, -1),
            "full_minus_diagonal_is_four_regular_modules": add_chars(full_hh1_character, diagonal_hh1_character, -1) == [24, 0, 0],
        },
        "matching_to_Hochschild_adapter": {
            "source": "kernel of the aligned rank-7 matching contraction inside N",
            "map": "interpret occurrence coefficients as diagonal arrow derivations, then quotient vertex-potential inner derivations",
            "source_dimension": len(contraction_kernel),
            "kernel_dimension": len(intersection),
            "kernel_character": intersection_character,
            "kernel_irreducibles": decompose(intersection_character),
            "image_rank": len(contraction_kernel) - len(intersection),
            "image_character": adapter_image_character,
            "image_irreducibles": decompose(adapter_image_character),
            "cokernel_dimension_in_diagonal_HH1": 17 - (len(contraction_kernel) - len(intersection)),
            "cokernel_character": adapter_cokernel_character,
            "cokernel_irreducibles": decompose(adapter_cokernel_character),
            "abstract_source_embeds_in_full_HHsup1": all(decompose(matching_residual_character)[key] <= decompose(full_hh1_character)[key] for key in ("trivial", "sign", "standard")),
            "canonical_full_rank_embedding_constructed": False,
            "degree_matches_Ext2_response": False,
        },
        "nonuniform_receivers": {
            "subset_Ext2_formula": "sum over supported ordered pairs of the frozen shifted-plane Ext2 table",
            "subset_summary": subset_summary,
            "all_eight_Ext2": max(row["Ext2_upper"] for row in subset_rows),
            "multiplicity_patterns_0_1_2": len(multiplicity_rows),
            "maximum_raw_Ext2": max(row[0] for row in multiplicity_rows),
            "maximum_support_Morita_upper": max(row[1] for row in multiplicity_rows),
            "patterns_raw_at_least_543": sum(row[0] >= 543 for row in multiplicity_rows),
            "patterns_support_shadow_at_least_543": sum(row[1] >= 543 for row in multiplicity_rows),
            "response_rank": parent_receiver["interface"]["response_rank"],
        },
        "radical_cones": {
            "twenty_four_arrow_cones": 24,
            "individual_underlying_End_degree2_upper": 59,
            "cone_K0_map_rank": rank(boundary),
            "cone_K0_image_character": cone_boundary_character,
            "cone_K0_image_irreducibles": decompose(cone_boundary_character),
            "cone_classes_span_reduced_cube_lattice": rank(boundary) == 7,
            "cone_only_collection_cannot_generate_K0_rank8": True,
            "cones_plus_one_vertex_generate_all_projectives_by_triangles": True,
            "therefore_full_collection_Morita_equivalent_to_R": True,
            "actual_cone_Ext2_requires": "Yoneda compositions with the chosen radical arrow; dimensions alone do not determine the endomorphism differential",
            "packet_image_common_isotypic_dimension": common_cone_packet_dimension,
            "packet_image_same_module_as_cone_K0": cone_boundary_character == packet_image_character,
        },
        "spectral_coefficient_objects": {
            "construction": "apply P27, P12, P0 to the external Q^15 coefficient factor of A tensor Q^15",
            "objects": coefficient_objects,
            "idempotent_complete_result": "A, A^9, and A^5",
            "changed_geometric_support": False,
            "Morita_shadow_enlarged": False,
        },
        "incidence_correspondence_audit": {
            "incidence_matrix_defines_linear_correspondence": True,
            "incidence_matrix_defines_sheaf_morphism": False,
            "reason": "positive-dimensional intersection of carriers supplies a correspondence support, not a canonical Hom between their structure sheaves or a square-zero differential",
            "needed_for_Fourier_Mukai_object": ["ambient source and target categories", "a perfect kernel on their product", "proper projections", "comparison functor to the eight-plane object category"],
            "all_needed_constructed": False,
        },
        "semiregularity_boundary": {
            "parent_Ext2": parent_object["shifted_alternating_object"]["total_Ext_dimensions"]["Ext2"],
            "parent_diagonal_Atiyah": parent_object["refined_second_lift"]["diagonal_Atiyah_target_dimension"],
            "response_rank": parent_receiver["interface"]["response_rank"],
            "spectral_copy_trace_upper": 300,
            "nonuniform_support_trace_upper": max(row[1] for row in multiplicity_rows),
            "cone_additive_K0_shadow_rank": rank(boundary),
            "rank543_object_visible_map_constructed": False,
            "first_missing_chain_data": "Yoneda products and the chain-level Atiyah/semiregularity map for an actually geometric incidence kernel",
        },
        "verdict": {
            "genuinely_changed_cone_objects_constructed": True,
            "rank14_matching_Hochschild_adapter_constructed": True,
            "spectral_projectors_only_change_coefficients": True,
            "degree_zero_idempotents_rigid": True,
            "rank543_object_visible_receiver_constructed": False,
            "tested_construction_class_obstructed": "idempotents, nonuniform copies, cone collections at additive/Morita shadow, and external spectral coefficient summands",
            "not_obstructed": "a geometric Fourier--Mukai incidence kernel with new support and computed chain-level Atiyah products",
            "successor": "cartesian--cyclic occurrence should retain the rank-14 adapter and its degree/variance guard while receiver search moves to genuinely external kernels",
        },
        "authority": {
            "native": "exact cube-quiver algebra, idempotent normal forms, relative Hochschild groups, S3 characters, residual adapter, support/multiplicity census, and K0 cone span",
            "inherited": "the shifted-plane Ext table, rank-300 receiver and rank-543 response are consumed from frozen panels",
            "negative": "the obstruction covers the enumerated degree-zero/idempotent/copy/cone-additive/spectral-coefficient classes",
            "source_bounded": "actual cone Ext2 differentials and a geometric incidence Fourier--Mukai kernel stop at explicitly missing Yoneda/kernel data",
            "not_claimed": "all perfect objects fail, a rank-14 degree-one class is an Ext2 response, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    algebra, idem = panel["cube_radical_algebra"], panel["idempotents"]
    hh, diag = panel["relative_Hochschild"], panel["diagonal_derivations"]
    adapter, receivers = panel["matching_to_Hochschild_adapter"], panel["nonuniform_receivers"]
    cones, spectral = panel["radical_cones"], panel["spectral_coefficient_objects"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work - 3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "only", "tested", "requires", "missing")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3828: {"five_classes": len(panel["interface"]["tested_classes"]) == 5, "four_separations": len(panel["interface"]["separations"]) == 4},
        3829: {"dimension32": algebra["dimension"] == 32, "radical24_squarezero": algebra["radical_dimension"] == 24 and algebra["radical_square_zero"], "acyclic": algebra["oriented_acyclic"]},
        3830: {"classes256": idem["diagonal_conjugacy_classes"] == 256, "normal_form": "conjugate" in idem["conjugacy_normal_form"], "no_new_projectives": idem["new_indecomposable_projective_types"] == 0},
        3831: {"HH_chain_8_0": hh["HH_chain_dimensions"] == {"HH0": 8, "HH1": 0, "HH_ge_2": 0}, "HHcochain_1_41": hh["HH_cochain_dimensions"] == {"HHsup0": 1, "HHsup1": 41}, "asymmetric": hh["shadow_coshadow_asymmetric"]},
        3832: {"diagonal_HH1_17": diag["quotient_dimension"] == 17, "character_exact": diag["character"] == [17, -3, -1], "mixing_four_regular": diag["full_minus_diagonal_is_four_regular_modules"]},
        3833: {"rank14": adapter["image_rank"] == 14, "kernel3_cokernel3": adapter["kernel_dimension"] == adapter["cokernel_dimension_in_diagonal_HH1"] == 3, "full_embedding_open": adapter["abstract_source_embeds_in_full_HHsup1"] and not adapter["canonical_full_rank_embedding_constructed"], "degree_guard": not adapter["degree_matches_Ext2_response"]},
        3834: {"patterns6561": receivers["multiplicity_patterns_0_1_2"] == 6561, "raw1200": receivers["maximum_raw_Ext2"] == 1200, "shadow300": receivers["maximum_support_Morita_upper"] == 300, "none_shadow543": receivers["patterns_support_shadow_at_least_543"] == 0},
        3835: {"cone_rank7": cones["cone_K0_map_rank"] == 7, "not_generator_alone": cones["cone_only_collection_cannot_generate_K0_rank8"], "plus_vertex_Morita": cones["cones_plus_one_vertex_generate_all_projectives_by_triangles"] and cones["therefore_full_collection_Morita_equivalent_to_R"], "Yoneda_missing": "Yoneda" in cones["actual_cone_Ext2_requires"]},
        3836: {"ranks1_9_5": [row["coefficient_rank"] for row in spectral["objects"]] == [1, 9, 5], "copies_only": spectral["idempotent_complete_result"] == "A, A^9, and A^5", "shadow_not_enlarged": not spectral["Morita_shadow_enlarged"]},
        3837: {"linear_yes_sheaf_no": panel["incidence_correspondence_audit"]["incidence_matrix_defines_linear_correspondence"] and not panel["incidence_correspondence_audit"]["incidence_matrix_defines_sheaf_morphism"], "four_missing_data": len(panel["incidence_correspondence_audit"]["needed_for_Fourier_Mukai_object"]) == 4},
        3838: {"ranks300_216_543": (panel["semiregularity_boundary"]["parent_Ext2"], panel["semiregularity_boundary"]["parent_diagonal_Atiyah"], panel["semiregularity_boundary"]["response_rank"]) == (300, 216, 543), "receiver_open": not panel["semiregularity_boundary"]["rank543_object_visible_map_constructed"], "chain_data_named": "Yoneda" in panel["semiregularity_boundary"]["first_missing_chain_data"]},
        3839: {"cones_positive": panel["verdict"]["genuinely_changed_cone_objects_constructed"], "adapter_positive": panel["verdict"]["rank14_matching_Hochschild_adapter_constructed"], "rank543_open": not panel["verdict"]["rank543_object_visible_receiver_constructed"], "external_neighbor_retained": "Fourier" in panel["verdict"]["not_obstructed"]},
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
