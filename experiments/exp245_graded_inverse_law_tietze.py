"""Fail-fast regression gates for Work 2-46."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_inverse_law_tietze as il


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = il._build_certificate(progress=lambda value: print(value, flush=True))
words = certificate.alternative_words
tietze = certificate.alternative_tietze
stars = certificate.inverse_local_stars

check(certificate.verifies(), "certificate verification")
check(certificate.digest == "f78ebbf8359d33e1d07754464e5331ebd8bd8634de68145898189950b93fec35", "certificate digest")
check(certificate.parent_work45_digest == il.WORK45_DIGEST, "Work-2-45 parent")
check(certificate.parent_h1_digest == il.H1_DIGEST, "H1 parent")
check(certificate.parent_inverse_registry_digest == il.INVERSE_REGISTRY_DIGEST, "inverse parent")

check(words.generator_count == 81_882, "rooted generators")
check(words.spanning_tree_edge_count == 60_921, "tree edges")
check(words.old_relator_count == 90_846, "old relators")
check(words.inverse_relator_count == 315, "inverse relators")
check(words.total_relator_count == 91_161, "total relators")
check(words.old_word_profile == ((1, 900), (2, 12_732), (3, 42_510), (4, 19_986), (5, 13_463), (6, 1_255)), "old profile")
check(words.inverse_word_profile == ((1, 279), (2, 36)), "inverse profile")
check(words.full_word_profile == ((1, 1_179), (2, 12_768), (3, 42_510), (4, 19_986), (5, 13_463), (6, 1_255)), "full profile")
check(words.inverse_composable_loop_count == 315, "composable inverse loops")
check(words.inverse_exact_reverse_count == 315, "exact inverse loops")
check(words.inverse_equal_defect_count == 315, "equal inverse defects")
check(words.inverse_zero_total_defect_count == 315, "zero inverse defects")
check(words.selected_evaluation_support_profile == ((1, 279), (3, 36)), "selected support")
check(words.selected_evaluation_rank == 315, "selected rank")
check(words.complete_signed_word_stream_constructed, "word construction")
check(words.old_word_stream_digest == "d94ef2478862a0c11b51ce013ffaa4070127be91346af1632f15f5e2fc0f38a1", "old stream")
check(words.inverse_word_stream_digest == "f39d6463ed2ca2ce457b86078b0377412e3b10a530a259677913b604ad95c125", "inverse stream")
check(words.full_word_stream_digest == "5f5d926a346f146e4c201c53ab172477942e5440ebf40a07ef790b58a121c3c2", "full stream")
check(words.digest == "9d7ad7934a7bdea3e93b01692507c68a0814522995d8494471cfcee031e24521", "word audit digest")

check(tietze.initial_generator_count == 81_882, "Tietze generators")
check(tietze.initial_relator_count == 91_161, "Tietze relators")
check(tietze.initial_word_profile == words.full_word_profile, "Tietze initial profile")
check(tietze.initial_old_singleton_count == 900, "old singletons")
check(tietze.initial_old_length_two_count == 12_732, "old twos")
check(tietze.initial_inverse_singleton_count == 279, "inverse singletons")
check(tietze.initial_inverse_length_two_count == 36, "inverse twos")
check(tietze.singleton_pivot_count == 49_212, "singleton pivots")
check(tietze.two_generator_pivot_count == 32_670, "two-generator pivots")
check(tietze.total_generator_elimination_count == 81_882, "all eliminations")
check(tietze.trace_round_count == 3, "trace rounds")
check(tietze.trace_category_profile == (("inverse", 315), ("old", 81_567)), "trace categories")
check(tietze.identity_generator_count == 81_882, "identity generators")
check(tietze.surviving_generator_count == 0, "no generators")
check(tietze.pivot_relator_count == 81_882, "pivot relators")
check(tietze.trivial_nonpivot_relator_count == 9_279, "trivial nonpivots")
check(tietze.surviving_relator_count == 0, "no relators")
check(tietze.reduced_word_profile == (), "empty profile")
check(tietze.shortest_surviving_word_length == 0, "empty shortest")
check(tietze.maximum_surviving_word_length == 0, "empty maximum")
check(tietze.trace_replay_succeeded, "trace replay")
check(tietze.presentation_reduced_to_empty, "empty presentation")
check(tietze.simple_connectivity_proved, "alternative simple connectivity")
check(tietze.trace_digest == "5e8a76f2014ee72035d170f324166ad32a019df55d6ff026293a136c237eaaf6", "trace digest")
check(tietze.reduced_presentation_digest == "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945", "reduced digest")
check(tietze.digest == "109e5c7fdf50a10e689b3bf6eeaa259fea9bdca9d150c1fd9c01f9016b50fff8", "Tietze audit digest")

check(stars.inverse_pair_count == 16_956, "inverse pair count")
check(stars.exact_local_star_type_count == 16_119, "local-star type count")
check(stars.local_star_type_multiplicity_profile == ((1, 16_092), (32, 27)), "type multiplicities")
check(stars.move_kind_pair_profile == ((('2-2', '2-2'), 16_956),), "move-kind profile")
check(stars.descriptor_kind_pair_profile == ((('2-2', '2-2'), 16_956),), "descriptor profile")
check(len(stars.defect_pair_profile) == 16, "defect values")
check(sum(count for _defect, count in stars.defect_pair_profile) == 16_956, "defect partition")
check(all(left == right for (left, right), _count in stars.defect_pair_profile), "equal defect pairs")
check(stars.evaluation_support_profile == ((0, 9_504), (1, 6_604), (3, 848)), "evaluation support")
check(stars.selected_pair_count == 315, "selected pairs")
check(stars.selected_local_star_type_count == 284, "selected types")
check(stars.selected_type_multiplicity_profile == ((1, 283), (32, 1)), "selected multiplicities")
check(stars.torus_automorphism_count == 108, "torus automorphisms")
check(stars.torus_representative_image_check_count == 1_740_852, "torus checks")
check(stars.torus_exact_reverse_image_count == 1_740_852, "torus reverse images")
check(stars.torus_local_star_invariant_image_count == 1_740_852, "torus invariant images")
check(stars.torus_image_count_profile == ((108, 16_119),), "torus image profile")
check(stars.exact_finite_inverse_taxonomy_exhausted, "finite inverse taxonomy")
check(stars.torus_type_closure, "torus type closure")
check(stars.generic_law_separated_from_basis_selection, "generic/basis separation")
check(len(stars.type_representatives) == 16_119, "representative count")
check(all(row.index == index for index, row in enumerate(stars.type_representatives)), "representative order")
check(all(row.move_kind_pair == ('2-2', '2-2') for row in stars.type_representatives), "representative moves")
check(all(row.torus_image_count == 108 for row in stars.type_representatives), "representative images")
check(all(row.digest == il._digest(row._payload()) for row in stars.type_representatives), "representative digests")
check(stars.pair_type_stream_digest == "9a6dbe6164fd2e7ac9dd075fef040dfcb06a5429aab094222fbe6bb3be461293", "pair/type stream")
check(stars.torus_closure_stream_digest == "dd2bac1103d568c9e00ee5cf32e4b6b5fc6d994fe8213ea42dc663200ad0100a", "torus stream")
check(stars.digest == "6f0d6fa7b170c401b2f9cd5af8ad28c49e852bf2c59dc05c41a4d88dd86ce7ea", "local-star audit digest")

check(certificate.finite_alternative_simple_connectivity, "certificate simple connectivity")
check(certificate.exact_finite_inverse_taxonomy, "certificate inverse taxonomy")
check(certificate.torus_type_closure, "certificate torus closure")
check(not certificate.finite_descendant_critical_taxonomy_exhausted, "descendant taxonomy boundary")
check(not certificate.finite_descendant_reduction, "finite reduction boundary")
check(not certificate.global_theorem, "global boundary")

print(f"PASS {passed}")
