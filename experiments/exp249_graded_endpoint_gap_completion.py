"""Fail-fast cold regression gates for Work 2-50."""

from __future__ import annotations

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_endpoint_gap_completion as eg


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = eg._build_certificate(
    progress=lambda value: print(value, flush=True), worker_count=8
)
slides = certificate.alternate_slides
connectors = certificate.connectors
schemas = certificate.schemas

print(f"certificate {certificate.digest}", flush=True)
print(f"alternate-slide-stream {certificate.alternate_slide_stream_digest}",
      flush=True)
print(f"connector-stream {certificate.connector_stream_digest}", flush=True)
print(f"schema-stream {certificate.schema_stream_digest}", flush=True)

check(certificate.verifies(), "certificate verification")
check(certificate.parent_work49_digest == eg.WORK49_DIGEST, "Work-2-49 parent")
check(certificate.fixture_name == "grid torus T^2 (3x3)", "fixture")

# All seven selected-slide misses receive a complete alternate search.
check(certificate.slide_miss_input_count == 7, "slide-miss input")
check(len(slides) == 7, "alternate slide rows")
check(tuple(row.index for row in slides) == tuple(range(7)), "slide order")
check(certificate.alternate_slide_count == 6, "alternate slides")
check(certificate.unit_slide_count == 1, "unit slide")
check(certificate.bounded_slide_miss_count == 0, "no bounded slide miss")
check(Counter(row.status for row in slides) == {
    "alternate-slide": 6, "unit-slide": 1,
}, "slide status partition")
check(certificate.alternate_slide_tier_profile == (
    ("exact-support", 1), ("source-one-ring", 5), ("unit", 1),
), "alternate slide tiers")
check(certificate.alternate_slide_depth_profile == (
    ((1, 0), 1), ((2, 1), 1), ((2, 2), 5),
), "alternate slide depths")
check(Counter((row.child_descriptor[0],
               None if row.parent_descriptor is None
               else row.parent_descriptor[0]) for row in slides) == {
    ("1-3", "1-3"): 4, ("2-2", "2-2"): 2, ("3-1", None): 1,
}, "kind-compatible alternate slides")
check(all(row.closes for row in slides), "all alternate slides replay")
check(sum(row.endpoint_map_identity for row in slides) == 3,
      "alternate slide identity maps")
check(all(row.digest == eg._digest(row._payload()) for row in slides),
      "alternate slide seals")
check(sum(profile[-1] for row in slides for profile in row.generated_profile
          if profile[0] != "unit") == 15_888_254,
      "alternate search generated count")
check(certificate.move_slide_saturation, "all 59 move types now slide")

# Every formerly open selected frame gets a freshly replayed common extension.
check(certificate.open_frame_input_count == 436, "open frame input")
check(len(connectors) == 436, "connector rows")
check(tuple(row.index for row in connectors) == tuple(range(436)),
      "connector order")
check(certificate.selected_carrier_equal_count == 0,
      "selected geometric sinks all differ")
check(certificate.selected_phi_equal_count == 426, "selected Phi matches")
check(certificate.selected_defect_equal_count == 426,
      "selected defect matches")
check(Counter((row.selected_carrier_equal, row.selected_phi_equal,
               row.selected_defect_equal) for row in connectors) == {
    (False, True, True): 426, (False, False, False): 10,
}, "selected mismatch decomposition")
check(certificate.connector_closed_count == 436, "closed connectors")
check(certificate.connector_miss_count == 0, "no connector miss")
check(certificate.connector_tier_profile == (("exact-support", 436),),
      "all connectors use exact support")
check(certificate.connector_depth_profile == (
    ((0, 1), 393), ((1, 1), 26), ((1, 2), 16), ((2, 0), 1),
), "connector depth profile")
check(all(row.closes and row.graph_edge_retained for row in connectors),
      "connector edge guard")
check(all(row.tier == "exact-support" for row in connectors),
      "no one-ring connector escalation")
check(sum(row.endpoint_map_identity for row in connectors) == 148,
      "connector identity maps")
check(all(row.digest == eg._digest(row._payload()) for row in connectors),
      "connector seals")
check(sum(sum(left) + sum(right)
          for row in connectors for (_tier, _bound, left, right,
                                      _candidate, _compared)
          in row.generated_profile) == 1_985_504,
      "connector search generated count")
check(certificate.selected_endpoint_gap_saturation,
      "productive endpoint-gap saturation")
check(certificate.critical_boundaries_closed,
      "all productive critical boundaries close")

# Closure is classified before, and kept separate from, 3-cell coherence.
check(certificate.critical_shape_profile == (
    ("long-stellar-prism-boundary", 346),
    ("mixed-stellar-prism-boundary", 15),
    ("same-face-stellar-prism-boundary", 5),
    ("square-stellar-prism-boundary", 70),
), "closed boundary shapes")
check(certificate.coherent_cube_count == 0, "no six-square cube")
check(certificate.schema_count == 16, "productive obstruction schemas")
check(len(schemas) == 16, "schema rows")
check(sum(row.multiplicity for row in schemas) == 436,
      "schema multiplicities")
check(certificate.uniform_schema_count == 16, "uniform schema verdicts")
check(certificate.new_three_cell_schema_count == 16,
      "new 3-cell candidate schemas")
check(all(row.connector_closed_count == row.multiplicity for row in schemas),
      "every schema closes concretely")
check(all(row.uniform_verdict for row in schemas), "uniform schema closure")
check(all(row.digest == eg._digest(row._payload()) for row in schemas),
      "schema seals")

# The law graph improves exactly on the 436 productive rows; the 157
# longer-side-cell laws remain a separate pasting obligation.
check(certificate.overlapping_transport_edge_count == 436,
      "overlapping transport edges")
check(certificate.graph_component_count == 392, "graph components")
check(certificate.depth_two_vertices_reaching_lower_generation == 499,
      "depth-two reach")
check(certificate.depth_two_vertices_not_reaching_lower_generation == 157,
      "depth-two residue")
check(499 + 157 == 656, "depth-two partition")
check(828 - 436 == 392, "component arithmetic")
check(not certificate.all_593_survivors_reduced,
      "157 laws remain outside simple frame construction")

# The finite success is not promoted beyond its established boundary.
check(not certificate.critical_triple_coherence, "3-cell coherence boundary")
check(not certificate.compatible_choice_lemma, "arbitrary compatible choice")
check(not certificate.arbitrary_descendant_locality, "descendant locality")
check(not certificate.finite_descendant_reduction, "finite reduction boundary")
check(not certificate.global_theorem, "global boundary")

check(certificate.alternate_slide_stream_digest ==
      "eaf5240fc08f2728461a4d7ef05003b5da9e689cda36f82cf0081202b7099d87",
      "alternate slide stream")
check(certificate.connector_stream_digest ==
      "41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467",
      "connector stream")
check(certificate.schema_stream_digest ==
      "ada744f4d6e51c7264ba5b4abcf6e88fb1bbf89624e2440d18395da9ae97cac2",
      "schema stream")
check(certificate.digest ==
      "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b",
      "certificate digest")

print(f"PASS {passed}")
