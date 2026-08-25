"""Fail-fast regression gates for Work 2-45."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_relative_schema_derivation as rs


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = rs._build_certificate(progress=lambda value: print(value, flush=True))
links = certificate.root_local_links
inverse = certificate.inverse_registry
schemas = certificate.seven_schema_derivation
locality = certificate.relative_locality

check(certificate.verifies(), "certificate verification")
check(certificate.digest == "dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425", "certificate digest")
check(certificate.parent_work44_digest == rs.WORK44_DIGEST, "Work-2-44 parent")
check(certificate.parent_h1_digest == rs.H1_DIGEST, "H1 parent")

check(links.root_face_count == 18, "root faces")
check(links.torus_label_count == 16, "label count")
check(links.unordered_distinct_label_pair_count == 120, "label pairs")
check(links.same_face_presentation_count == 12_960, "same-face count")
check(links.same_face_distinct_boundary_count == 12_960, "same-face distinct")
check(links.same_face_rooted_edge_boundary_count == 12_960, "same-face rooted")
check(links.same_face_exact_old_polygon_match_count == 12_960, "same-face polygon matches")
check(links.same_face_long_polygon_match_count == 12_960, "same-face long matches")
check(links.same_face_old_quotient_rank == 0, "same-face quotient rank")
check(links.root_flippable_edge_count == 27, "root flips")
check(links.mixed_pentagon_presentation_count == 864, "mixed count")
check(links.mixed_pentagon_distinct_boundary_count == 864, "mixed distinct")
check(links.mixed_pentagon_rooted_edge_boundary_count == 864, "mixed rooted")
check(links.mixed_pentagon_exact_old_polygon_match_count == 864, "mixed polygon matches")
check(links.mixed_pentagon_long_polygon_match_count == 864, "mixed long matches")
check(links.mixed_pentagon_old_quotient_rank == 0, "mixed quotient rank")
check(links.same_face_boundary_digest == "61937f310df11a79b858a7085a02a7428e5f3b311c5c850bf805a361d5bf144d", "same-face stream")
check(links.mixed_pentagon_boundary_digest == "60893ed84492c342313a6748fafd1c48e414cffb163bcba880068d76c9ac1917", "mixed stream")
check(links.digest == "3442e76e2e847e90994d8e537ab8e297257a4158ea37e90f327f44d462515125", "link audit digest")

check(inverse.rooted_vertex_count == 60_922, "rooted vertices")
check(inverse.rooted_edge_count == 142_803, "rooted edges")
check(inverse.rooted_graph_cycle_rank == 81_882, "rooted cycle rank")
check(inverse.old_polygon_count == 90_846, "old polygons")
check(inverse.old_polygon_boundary_rank == 81_567, "old boundary rank")
check(inverse.old_h1_rank == 315, "old H1")
check(inverse.exact_reverse_pair_count == 16_956, "reverse pairs")
check(inverse.equal_defect_pair_count == 16_956, "equal defects")
check(inverse.zero_total_defect_pair_count == 16_956, "zero defects")
check(inverse.evaluation_support_profile == ((0, 9_504), (1, 6_604), (3, 848)), "support profile")
check(inverse.distinct_evaluation_count == 316, "distinct evaluations")
check(inverse.zero_evaluation_pair_count == 9_504, "zero evaluations")
check(inverse.singleton_evaluation_pair_count == 6_604, "singleton evaluations")
check(inverse.singleton_class_count == 279, "singleton classes")
check(inverse.singleton_class_multiplicity_profile == ((20, 23), (24, 256)), "singleton multiplicities")
check(inverse.triple_evaluation_pair_count == 848, "triple evaluations")
check(inverse.triple_class_count == 36, "triple classes")
check(inverse.triple_class_multiplicity_profile == ((20, 4), (24, 32)), "triple multiplicities")
check(inverse.triple_support_prefix == (0, 1), "triple prefix")
check(inverse.evaluation_rank == 315, "registry rank")
check(inverse.selected_inverse_cell_count == 315, "selected inverse cells")
check(inverse.selected_singleton_count == 279, "selected singleton cells")
check(inverse.selected_triple_count == 36, "selected triple cells")
check(inverse.selected_evaluation_rank == 315, "selected rank")
check(inverse.completed_boundary_rank == 81_882, "completed boundary")
check(inverse.completed_h1_rank == 0, "completed H1")
check(inverse.completed_two_cell_count == 91_161, "completed C2")
check(inverse.completed_boundary_kernel_rank == 9_279, "completed kernel")
check(inverse.retained_three_cell_count == 9_279, "retained C3")
check(inverse.completed_h2_rank == inverse.completed_h3_rank == 0, "higher ranks")
check(inverse.pair_stream_digest == "f7b607e37e3a6725b0852f2eb0a86e37f41a0046a97dc1c514d641592bfdd733", "pair stream")
check(inverse.selected_stream_digest == "f3eee6c5dcc79cd6f5e515591d4da3de299e22ceb820175aa2c66d7a56e77cc6", "selected stream")
check(inverse.digest == "571856d575071177868086ebd9d7ce31302207385118ba25aa8ff6de284a7785", "registry digest")

check(schemas.directed_join_count == 267, "join count")
check(schemas.mixed_join_count == 256, "mixed joins")
check(schemas.flip_join_count == 11, "flip joins")
check(schemas.incidence_schema_count == 7, "schema count")
check(schemas.incidence_schema_multiplicities == (64, 64, 96, 32, 3, 5, 3), "schema multiplicities")
check(schemas.representative_class_indices == (28, 12, 61, 77, 44, 93, 127), "schema representatives")
check(schemas.representative_polygon_sectors == ("diamond", "diamond", "diamond", "square", "diamond", "diamond", "diamond"), "representative sectors")
check(len(schemas.derivation_witnesses) == 267, "witness count")
check(schemas.unique_literal_derivation_count == 267, "unique derivations")
check(schemas.underived_join_count == 0, "underived joins")
check(schemas.polygon_sector_profile == (("diamond", 235), ("square", 32)), "polygon sectors")
check(schemas.coefficient_cell_count_profile == ((2, 267),), "coefficient size")
check(schemas.inverse_cell_count == 267, "used inverse cells")
check(schemas.same_face_link_cell_count == 0, "used same-face cells")
check(schemas.mixed_pentagon_cell_count == 0, "used mixed cells")
check(schemas.target_evaluation_rank == 267, "target rank")
check(schemas.inverse_evaluation_rank_on_targets == 267, "inverse target rank")
check(schemas.all_267_join_relations_generated, "all joins generated")
check(schemas.all_seven_schema_representatives_generated, "all schemas generated")
check(all(row.literal_boundary_identity for row in schemas.derivation_witnesses), "literal identities")
check(all(row.exact_reverse_action for row in schemas.derivation_witnesses), "exact inverse actions")
check(all(row.equal_inverse_defects for row in schemas.derivation_witnesses), "witness equal defects")
check(all(row.zero_inverse_total_defect for row in schemas.derivation_witnesses), "witness zero defects")
check(all(row.inverse_defect == (1, 0, 1, 1) for row in schemas.derivation_witnesses), "witness defect value")
check(all(not row.polygon_evaluation_support for row in schemas.derivation_witnesses), "old polygon evaluations")
check(schemas.witness_stream_digest == "1db25375944d2d7f949d9694463b3810238278fd89f8d4dc7af41fc0e7a0c63f", "witness stream")
check(schemas.digest == "b97d253b56eb43960f8f4b53792507d625ece330e992536932a209e7f3e7df1a", "schema digest")

check(locality.old_resolution_families == ("square", "diamond"), "old locality families")
check(locality.new_completion_family == "guarded exact inverse/unit bigon", "new locality family")
check(locality.relative_coefficient_pattern == ("one old polygon", "one inverse bigon"), "coefficient pattern")
check(locality.square_diamond_constructor_local, "old constructor locality")
check(locality.guarded_inverse_constructor_local, "inverse constructor locality")
check(locality.exterior_context_identity_whiskering, "exterior whiskering")
check(locality.equal_defect_pasting, "defect pasting")
check(locality.arbitrary_descendant_for_guarded_factorization, "guarded descendant factorization")
check(locality.basis_selected_rows_have_basis_free_factorization, "basis-free factorization")
check(not locality.seven_incidence_keys_complete_local_links, "coarse quotient boundary")
check(not locality.full_descendant_critical_taxonomy_exhausted, "taxonomy boundary")
check(not locality.finite_descendant_reduction, "finite reduction boundary")
check(not locality.global_theorem, "global boundary")
check(locality.digest == "1b7b5b405b6b7fb1800e2e2e5be17fb419cd609e54bd604d8b9de8274c9928c9", "locality digest")

check(certificate.finite_alternative_homology_completion, "alternative homology completion")
check(certificate.original_267_relations_locally_generated, "local generation")
check(not certificate.finite_alternative_simple_connectivity, "alternative pi1 boundary")
check(not certificate.finite_descendant_reduction, "certificate reduction boundary")
check(not certificate.global_theorem, "certificate global boundary")

print(f"PASS {passed}")
