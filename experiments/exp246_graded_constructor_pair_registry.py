"""Fail-fast regression gates for Work 2-47."""

from __future__ import annotations

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_constructor_pair_registry as cp


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = cp._build_certificate(progress=lambda value: print(value, flush=True))
rows = certificate.generation_audits
witnesses = certificate.resolution_witnesses
print(f"certificate {certificate.digest}", flush=True)
for row in rows:
    print(f"matrix {row.generation} {row.interaction_matrix}", flush=True)
print(f"exact-generation-profile {certificate.exact_germ_generation_profile}", flush=True)
print(f"law-generation-profile {certificate.parameterized_law_generation_profile}", flush=True)
print(f"candidate-measure {certificate.candidate_measure_decrease_type_count}", flush=True)
misses = tuple(row for row in witnesses if not row.resolution_closes)
print(f"miss-kind {tuple(sorted(Counter(row.move_kind_pair for row in misses).items(), key=repr))}", flush=True)
print(f"miss-generation {tuple(sorted(Counter(row.generation for row in misses).items()))}", flush=True)
print(f"miss-active-birth {tuple(sorted(Counter(row.active_birth_count for row in misses).items()))}", flush=True)
print(f"miss-support {tuple(sorted(Counter(row.active_support_size for row in misses).items()))}", flush=True)
print(f"miss-multiplicity {tuple(sorted(Counter(row.raw_pair_multiplicity for row in misses).items()))}", flush=True)

check(certificate.verifies(), "certificate verification")
check(certificate.digest == "3c4f7b2019b85878931135d54ae5ccd1a3b021ce22b82642b3b2472bc2a8e9ed", "certificate digest")
check(certificate.root_overlap_parent_digest == cp.WORK35_DIGEST, "root overlap parent")
check(certificate.fixture_name == "grid torus T^2 (3x3)", "fixture")

check(len(rows) == 3, "three generations")
check(tuple(row.generation for row in rows) == (0, 1, 2), "generation order")
check(tuple(row.source_vertex_count for row in rows) == (9, 10, 11), "source vertices")
check(tuple(row.source_face_count for row in rows) == (18, 20, 22), "source faces")
check(tuple(row.source_birth_count for row in rows) == (0, 1, 2), "source births")
check(tuple(row.menu_count for row in rows) == (315, 348, 382), "move menus")
check(tuple(row.unordered_pair_count for row in rows) == (49_455, 60_378, 72_771), "pair censuses")
check(tuple(row.inverse_move_count for row in rows) == (0, 1, 1), "last inverses")
check(tuple(row.exact_germ_type_count for row in rows) == (258, 12_738, 28_961), "exact germs")
check(tuple(row.parameterized_law_type_count for row in rows) == (19, 225, 656), "law germs")
check(all(row.guard_local_pair_count == row.unordered_pair_count for row in rows), "guard locality")
check(tuple(row.maximum_canonical_permutation_count for row in rows) == (216, 216, 216), "exact canonical budgets")

expected_families = (
    (("disjoint-square", 12_384), ("mixed-pentagon", 864),
     ("overlap-diamond-long", 34_047), ("same-face-birth", 2_160)),
    (("disjoint-square", 17_737), ("inverse-unit", 347),
     ("mixed-pentagon", 864), ("overlap-diamond-long", 39_030),
     ("same-face-birth", 2_400)),
    (("disjoint-square", 24_633), ("inverse-unit", 381),
     ("mixed-pentagon", 928), ("overlap-diamond-long", 44_189),
     ("same-face-birth", 2_640)),
)
check(tuple(row.family_profile for row in rows) == expected_families, "generation families")
check(certificate.total_menu_count == 1_045, "total moves")
check(certificate.total_unordered_pair_count == 182_604, "total pairs")
check(certificate.total_guard_local_pair_count == 182_604, "all guards local")
check(certificate.global_family_profile == (
    ("disjoint-square", 54_754), ("inverse-unit", 728),
    ("mixed-pentagon", 2_656), ("overlap-diamond-long", 117_266),
    ("same-face-birth", 7_200),
), "global family profile")

check(certificate.exact_germ_type_count == 39_106, "global exact germs")
check(certificate.depth_one_type_count == 12_738, "depth-one exact germs")
check(certificate.depth_two_type_count == 28_961, "depth-two exact germs")
check(certificate.depth_one_two_intersection_count == 2_661, "exact intersection")
check(certificate.new_depth_two_type_count == 26_300, "new exact depth-two germs")
check(certificate.new_depth_two_family_profile == (
    ("disjoint-square", 9_497), ("inverse-unit", 249),
    ("mixed-pentagon", 374), ("overlap-diamond-long", 15_626),
    ("same-face-birth", 554),
), "new exact family profile")
check(certificate.new_depth_two_active_birth_profile == (
    (0, 13_822), (1, 6_743), (2, 5_735),
), "new exact active births")
check(not certificate.depth_one_to_two_exact_germ_saturation, "exact nonsaturation")

check(certificate.parameterized_law_type_count == 828, "global law types")
check(certificate.depth_one_law_type_count == 225, "depth-one law types")
check(certificate.depth_two_law_type_count == 656, "depth-two law types")
check(certificate.depth_one_two_law_intersection_count == 63, "law intersection")
check(certificate.new_depth_two_law_type_count == 593, "new depth-two laws")
check(certificate.new_depth_two_law_family_profile == (
    ("disjoint-square", 124), ("inverse-unit", 30),
    ("mixed-pentagon", 18), ("overlap-diamond-long", 414),
    ("same-face-birth", 7),
), "new law families")
check(not certificate.depth_one_to_two_parameterized_law_saturation, "law nonsaturation")

check(certificate.resolution_type_count == 900, "generation-law witnesses")
check(len(witnesses) == 900, "witness count")
check(certificate.resolved_type_count == 848, "resolved law witnesses")
check(certificate.unresolved_type_count == 52, "depth-two obligations")
check(certificate.resolved_raw_pair_count == 182_458, "resolved raw peaks")
check(certificate.unresolved_raw_pair_count == 146, "unresolved raw peaks")
check(certificate.bounded_search_type_count == 621, "descendant overlap types")
check(certificate.bounded_search_raw_pair_count == 83_219, "descendant overlap peaks")
check(sum(row.raw_pair_multiplicity for row in witnesses) == 182_604, "witness multiplicities")
check(sum(row.raw_pair_multiplicity for row in witnesses if not row.resolution_closes) == 146, "miss multiplicities")
check(sum(not row.resolution_closes for row in witnesses if row.generation == 1) == 16, "generation-one misses")
check(sum(not row.resolution_closes for row in witnesses if row.generation == 2) == 36, "generation-two misses")
check(all(row.family == "overlap-diamond-long" for row in witnesses if not row.resolution_closes), "miss family")
check(all(row.resolution_kind == "depth-two-obligation" for row in witnesses if not row.resolution_closes), "miss classification")
check(all(row.resolution_closes for row in witnesses if row.direct_constructor_law), "direct constructor replay")
check(all(row.resolution_closes for row in witnesses if row.inherited_root_exhaustion), "root inheritance")
check(certificate.resolution_family_profile == (
    (("disjoint-square", "literal-square", True), 54_754),
    (("inverse-unit", "guarded-backtrack-whisker", True), 728),
    (("mixed-pentagon", "generic-mixed-pentagon", True), 2_656),
    (("overlap-diamond-long", "depth-two-obligation", False), 146),
    (("overlap-diamond-long", "exact-support-depth-one", True), 83_073),
    (("overlap-diamond-long", "inherited-Work2-33--35-root-exhaustion", True), 34_047),
    (("same-face-birth", "generic-birth-cell", True), 7_200),
), "resolution profile")

check(certificate.label_parameter_replay_count == 900, "label parameter checks")
check(certificate.label_parameter_failed_count == 0, "label parameter invariance")
check(certificate.provenance_renaming_replay_count == 900, "provenance checks")
check(certificate.provenance_renaming_failed_count == 0, "provenance invariance")
check(certificate.complete_guard_neighborhood_retained, "complete guard germs")
check(certificate.concrete_labels_quotiented_to_equality_parameters, "symbolic labels")
check(certificate.old_and_birth_names_quotiented, "symbolic provenance")
check(not certificate.exterior_context_identity_factorization, "factorization boundary")
check(not certificate.finite_descendant_critical_taxonomy_exhausted, "taxonomy boundary")
check(not certificate.finite_descendant_reduction, "reduction boundary")
check(not certificate.global_theorem, "global boundary")
check(all(row.digest == cp._digest(row._payload()) for row in rows), "generation seals")
check(all(row.digest == cp._digest(row._payload()) for row in witnesses), "witness seals")
check(len(certificate.germ_stream_digest) == 64, "germ stream seal")
check(len(certificate.resolution_stream_digest) == 64, "resolution stream seal")

print(f"PASS {passed}")
