"""Fail-fast cold regression gates for Work 2-49."""

from __future__ import annotations

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_stellar_transport_coherence as st


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


certificate = st._build_certificate(
    progress=lambda value: print(value, flush=True), worker_count=8
)
slides = certificate.slides
transports = certificate.transports
schemas = certificate.critical_schemas

print(f"certificate {certificate.digest}", flush=True)
print(f"slide-stream {certificate.slide_stream_digest}", flush=True)
print(f"transport-stream {certificate.transport_stream_digest}", flush=True)
print(f"graph-stream {certificate.graph_stream_digest}", flush=True)

check(certificate.verifies(), "certificate verification")
check(certificate.parent_work48_digest == st.WORK48_DIGEST, "Work-2-48 parent")
check(certificate.fixture_name == "grid torus T^2 (3x3)", "fixture")

check(certificate.history_witness_count == 900, "history witnesses")
check(certificate.surviving_depth_two_law_count == 593, "surviving laws")
check(certificate.surviving_family_profile == (
    ("disjoint-square", 124), ("inverse-unit", 30),
    ("mixed-pentagon", 18), ("overlap-diamond-long", 414),
    ("same-face-birth", 7),
), "survivor families")
check(len(transports) == 593, "transport rows")
check(tuple(row.index for row in transports) == tuple(range(593)), "transport order")
check(all(row.digest == st._digest(row._payload()) for row in transports), "transport seals")

check(certificate.child_descriptor_count == 59, "child moves")
check(len(slides) == 59, "slide rows")
check(tuple(row.index for row in slides) == tuple(range(59)), "slide order")
check(certificate.slide_closed_count == 52, "closed slides")
check(certificate.slide_miss_count == 7, "slide misses")
check(certificate.slide_tier_profile == (
    ("constructor", 18), ("exact-support", 34), ("miss", 7),
), "slide tiers")
check(certificate.slide_depth_profile == (
    ((1, -1), 7), ((1, 1), 50), ((1, 2), 2),
), "slide depths")
check(certificate.slide_kind_profile == (
    (("1-3", "1-3"), 25), (("1-3", None), 4),
    (("2-2", "2-2"), 27), (("2-2", None), 2),
    (("3-1", None), 1),
), "slide kinds")
check(certificate.parent_pair_cell_count == 347, "parent pair cells")
check(certificate.parent_pair_family_profile == (
    ("disjoint-square", 136), ("inverse-unit", 1),
    ("mixed-pentagon", 1), ("overlap-diamond-long", 194),
    ("same-face-birth", 15),
), "parent pair families")
check(all(row.digest == st._digest(row._payload()) for row in slides), "slide seals")
check(all(row.closes == row.productive for row in slides), "productive slide closure")
check(all((row.parent_descriptor is not None) == row.productive for row in slides), "slide parent descriptors")
check(sum(row.candidate_count for row in slides) >= 52, "slide candidate coverage")

check(certificate.transported_frame_count == 0, "no closed frames")
check(certificate.open_frame_count == 436, "open frames")
check(certificate.side_miss_transport_count == 157, "side-miss laws")
check(certificate.repeated_parent_move_count == 0, "no repeated parent move")
check(Counter(row.side_status for row in transports) == {
    "productive": 436, "side-miss": 157,
}, "transport status partition")
check(Counter(row.critical_shape for row in transports) == {
    "open-four-face-frame": 436, "side-miss": 157,
}, "critical shape partition")
check(certificate.transport_family_profile == (
    (("disjoint-square", False), 124),
    (("inverse-unit", False), 30),
    (("mixed-pentagon", False), 18),
    (("overlap-diamond-long", False), 414),
    (("same-face-birth", False), 7),
), "transport family verdicts")
check(certificate.critical_shape_profile == (
    ("open-four-face-frame", 436), ("side-miss", 157),
), "critical shapes")
check(all(not row.frame_closes for row in transports), "no frame closure")
check(all(not row.graph_edge_retained for row in transports), "no retained transport edge")
check(all(not row.strict_history_decrease for row in transports), "no overlapping decrease")
check(all(row.parent_witness_index is not None
          for row in transports if row.side_status == "productive"), "parent witnesses found")
check(all(row.parent_witness_index is None
          for row in transports if row.side_status == "side-miss"), "misses have no parent witness")

check(certificate.critical_schema_count == 44, "critical signatures")
check(len(schemas) == 44, "critical schema rows")
check(sum(row.multiplicity for row in schemas) == 593, "schema multiplicities")
check(all(row.digest == st._digest(row._payload()) for row in schemas), "schema seals")
check(certificate.coherent_cube_count == 0, "no coherent cubes")
check(certificate.new_three_cell_schema_count == 0, "no closed new 3-cell boundaries")
check(all(not row.coherent for row in schemas), "no coherent schema")
check(all(not row.requires_new_three_cell for row in schemas), "open frames not promoted")

check(certificate.graph_vertex_count == 900, "graph vertices")
check(certificate.disjoint_history_edge_count == 72, "disjoint edges")
check(certificate.overlapping_transport_edge_count == 0, "overlapping edges")
check(certificate.graph_component_count == 828, "graph components")
check(certificate.depth_two_vertex_count == 656, "depth-two vertices")
check(certificate.depth_two_vertices_reaching_lower_generation == 63, "depth-two reach")
check(certificate.depth_two_vertices_not_reaching_lower_generation == 593, "depth-two residue")
check(63 + 593 == 656, "depth-two partition")
check(900 - 72 == 828, "forest component arithmetic")

check(not certificate.relative_transport_saturation, "transport nonsaturation")
check(not certificate.newest_history_depth_decreases, "history measure boundary")
check(not certificate.all_transport_frames_exact, "frame boundary")
check(not certificate.critical_triple_coherence, "critical coherence boundary")
check(not certificate.stellar_pseudonaturality, "pseudonaturality boundary")
check(not certificate.finite_descendant_critical_taxonomy_exhausted, "taxonomy boundary")
check(not certificate.finite_descendant_reduction, "reduction boundary")
check(not certificate.global_theorem, "global boundary")

check(certificate.slide_stream_digest == "ac005131c03f2f9cbe2f59dd1b040a1bb3378c38b460c1e4756c20fb05e665eb", "slide stream")
check(certificate.transport_stream_digest == "e1cb4d65b871358c83d928b802bdb0b33aa972339d8cf7114600f8c5320f1ecb", "transport stream")
check(certificate.graph_stream_digest == "d944dbcc5023971e1c1f9996b6fadd7fbcf9e93ab86f982f344c089fa6049b74", "graph stream")
check(certificate.digest == "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1", "certificate digest")

print(f"PASS {passed}")
