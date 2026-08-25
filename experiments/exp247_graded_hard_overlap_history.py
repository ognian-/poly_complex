"""Fail-fast regression gates for Work 2-48."""

from __future__ import annotations

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_hard_overlap_history as hh


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = hh._build_certificate(
    progress=lambda value: print(value, flush=True), worker_count=8
)
templates = certificate.templates
members = certificate.member_replays
history = certificate.history_witnesses

print(f"certificate {certificate.digest}", flush=True)
print(f"search-stream {certificate.search_stream_digest}", flush=True)
print(f"member-stream {certificate.member_stream_digest}", flush=True)
print(f"history-stream {certificate.history_stream_digest}", flush=True)

check(certificate.verifies(), "certificate verification")
check(certificate.digest == "f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd", "certificate digest")
check(certificate.parent_work47_digest == hh.WORK47_DIGEST, "Work-2-47 parent")
check(certificate.fixture_name == "grid torus T^2 (3x3)", "fixture")

check(certificate.hard_signature_count == 52, "hard signatures")
check(certificate.hard_raw_pair_count == 146, "hard raw pairs")
check(len(templates) == 52, "template rows")
check(tuple(row.index for row in templates) == tuple(range(52)), "template order")
check(certificate.hard_generation_profile == ((1, 16), (2, 36)), "hard generations")
check(certificate.hard_support_size_profile == ((5, 36), (6, 16)), "hard supports")
check(certificate.hard_active_birth_profile == ((0, 47), (1, 4), (2, 1)), "hard active births")
check(certificate.hard_raw_multiplicity_profile == ((1, 7), (2, 24), (3, 9), (4, 4), (6, 8)), "hard multiplicities")
check(certificate.hard_move_kind_profile == ((('2-2', '2-2'), 52),), "hard move kinds")
check(sum(row.raw_member_count for row in templates) == 146, "template multiplicities")

check(certificate.resolved_template_count == 52, "all templates resolved")
check(certificate.unresolved_template_count == 0, "no template misses")
check(certificate.resolved_raw_pair_count == 146, "all hard raw pairs resolved")
check(certificate.unresolved_raw_pair_count == 0, "no hard raw misses")
check(certificate.tier_profile == (("exact-support", 21), ("source-one-ring", 31)), "search tiers")
check(certificate.minimal_depth_profile == (((2, 1), 5), ((2, 2), 47)), "minimal depths")
check(all(row.closes for row in templates), "template closure")
check(all(row.endpoint_map_identity for row in templates), "template endpoint identities")
check(all(row.minimal_depth_pair == tuple(map(len, row.selected_steps)) for row in templates), "selected path depths")
check(all(len(row.retained_branch_counts[0]) == len(row.retained_branch_counts[1]) == 3 for row in templates), "retained depth levels")
check(sum(count for _profile, count in certificate.retained_depth_two_endpoint_profile) == 52, "retained endpoint partition")
check(certificate.explored_depth_two_path_count == 8_900_662, "depth-two path census")
check(certificate.residual_kind_word_profile == (
    ((('1-3', '2-2'), ('1-3', '2-2')), 16),
    ((('2-2', '2-2'), ('2-2', '2-2')), 22),
    ((('2-2', '2-2'), ('2-2',)), 5),
    ((('3-1', '2-2'), ('3-1', '2-2')), 9),
), "residual kind words")
check(certificate.template_endpoint_identity_profile == ((True, 52),), "template identity profile")
check(certificate.template_source_birth_dependency_profile == ((0, 37), (1, 15)), "template birth dependency")
check(all(row.digest == hh._digest(row._payload()) for row in templates), "template seals")

check(certificate.member_replay_count == 146, "member replays")
check(len(members) == 146, "member rows")
check(certificate.member_closed_count == 146, "member closure")
check(certificate.member_failed_count == 0, "no member failure")
check(all(row.closes for row in members), "literal member closure")
check(certificate.member_endpoint_identity_profile == ((True, 146),), "member endpoint identities")
check(certificate.member_branch_swap_profile == ((False, 134), (True, 12)), "transported branch swaps")
check(sum(count for _defect, count in certificate.member_defect_profile) == 146, "member defect partition")
check(certificate.member_defect_profile == (
    ((0, 0, 0, 0), 43), ((0, 0, 0, 1), 58),
    ((0, 0, 1, 1), 6), ((0, 1, 0, 1), 2),
    ((0, 1, 1, 0), 3), ((0, 1, 1, 1), 2),
    ((1, 0, 1, 1), 16), ((1, 1, 1, 1), 16),
), "member defects")
check(Counter(row.template_index for row in members) == {
    row.index: row.raw_member_count for row in templates
}, "complete template/member fibers")
check(all(row.digest == hh._digest(row._payload()) for row in members), "member seals")

check(certificate.history_witness_count == 900, "history witnesses")
check(len(history) == 900, "history rows")
check(certificate.history_contraction_profile == (
    ((0, 0), 19), ((1, 0), 9), ((1, 1), 216),
    ((2, 0), 9), ((2, 1), 54), ((2, 2), 593),
), "history contractions")
check(certificate.history_reduced_generation_profile == ((0, 37), (1, 270), (2, 593)), "reduced generations")
check(Counter(len(row.contracted_births) for row in history) == {0: 828, 1: 63, 2: 9}, "contracted birth counts")
check(sum(row.strict_history_decrease for row in history) == 72, "strict history decreases")
check(all(row.reduced_generation <= row.generation for row in history), "history monotonicity")
check(all(row.digest == hh._digest(row._payload()) for row in history), "history seals")
check(certificate.conservative_history_contraction_natural, "history naturality")

check(certificate.depth_one_original_law_type_count == 225, "original depth one")
check(certificate.depth_two_original_law_type_count == 656, "original depth two")
check(certificate.depth_one_reduced_law_type_count == 225, "reduced depth one")
check(certificate.depth_two_reduced_law_type_count == 656, "reduced depth two")
check(certificate.depth_one_two_reduced_intersection_count == 63, "reduced intersection")
check(certificate.new_depth_two_reduced_law_type_count == 593, "new reduced depth-two types")
check(not certificate.history_reduced_saturation, "history nonsaturation")

check(certificate.hard_overlap_completion, "hard overlap completion")
check(certificate.complete_bounded_pair_resolution, "complete bounded pair resolution")
check(not certificate.exterior_context_resolution_factorization, "factorization boundary")
check(not certificate.lexicographic_history_measure_decreases, "measure boundary")
check(not certificate.finite_descendant_critical_taxonomy_exhausted, "taxonomy boundary")
check(not certificate.finite_descendant_reduction, "finite reduction boundary")
check(not certificate.global_theorem, "global boundary")
check(len(certificate.search_stream_digest) == 64, "search stream seal")
check(len(certificate.member_stream_digest) == 64, "member stream seal")
check(len(certificate.history_stream_digest) == 64, "history stream seal")

print(f"PASS {passed}")
