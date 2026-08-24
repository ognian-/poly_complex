#!/usr/bin/env python3
"""Work-105 gate for exact v2 paths and applicable path bounds."""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import replace
import hashlib
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import kernel_gadgets as kg  # noqa: E402
from apoly import minimal_generator_search as mg  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import versioned_geometric_normalization as vn  # noqa: E402
from apoly import versioned_geometric_presentation as vp  # noqa: E402
from apoly import versioned_kernel_classification as vk  # noqa: E402
from apoly import versioned_kernel_paths as kp  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp120 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def one_count(value: am.Macroball) -> int:
    return sum(vertex.label.kind is am.LabelKind.ONE
               for vertex in value.semantic.vertices)


def ground_distance(total: vp.VersionedTotalMovePresentation) -> int | None:
    source = (0, 0, 0, 0)
    target = (0, 0, 1, 1)
    adjacency: dict[tuple[int, ...], set[tuple[int, ...]]] = {}
    for row in total.horizontal.semantic_generators:
        left = row.source_state.bits
        right = row.target_state.bits
        adjacency.setdefault(left, set()).add(right)
        adjacency.setdefault(right, set()).add(left)
    queue = deque([(source, 0)])
    seen = {source}
    while queue:
        current, distance = queue.popleft()
        if current == target:
            return distance
        for neighbor in sorted(adjacency.get(current, ())):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1))
    return None


def reseal_step(value: kp.VersionedGroundPathStep):
    return replace(value, step_digest=kp._sha256(value.canonical_payload))


def reseal_minimality(value: kp.K0PathMinimalityCertificate):
    return replace(value, certificate_digest=kp._sha256(value.canonical_payload))


def reseal_positive(value: kp.CertifiedK0ShortestPath):
    return replace(value, certificate_digest=kp._sha256(value.canonical_payload))


def reseal_negative(value: kp.O0InvariantNoPath):
    return replace(value, certificate_digest=kp._sha256(value.canonical_payload))


def reseal_bounds(value: kp.VersionedPathBoundDisposition):
    return replace(value, disposition_digest=kp._sha256(value.canonical_payload))


def reseal_report(value: kp.VersionedKernelPathReport):
    return replace(value, report_digest=kp._sha256(value.canonical_payload))


print("Experiment 120 -- Work-105 versioned kernel paths")

report = kp.build_versioned_kernel_path_report()
positive = report.positive
negative = report.negative
minimality = positive.minimality
bounds = report.bounds
presentation = vp.build_versioned_presentation_report()
classification = vk.build_versioned_kernel_classification()


section("A. Exact report boundary and answer types")

check("A1 the complete Work-105 report verifies", report.verifies())
check("A2 the Work-104 report boundary is exact",
      report.work104_report_digest == classification.report_digest
      == kp.WORK104_REPORT_DIGEST)
check("A3 the Work-104 production source is byte-exact",
      report.work104_source_sha256 == kp.WORK104_SOURCE_SHA256
      == hashlib.sha256((ROOT / "apoly/versioned_kernel_classification.py")
                        .read_bytes()).hexdigest())
check("A4 the answer-kind registry is exact and disjoint",
      report.answer_kinds == tuple(kp.PathCertificateKind)
      and tuple(row.value for row in report.answer_kinds)
      == ("certified-shortest-path", "invariant-no-finite-path"))
check("A5 the positive object has the certified-shortest kind",
      positive.kind is kp.PathCertificateKind.CERTIFIED_SHORTEST_PATH)
check("A6 the negative object has the invariant-no-path kind",
      negative.kind is kp.PathCertificateKind.INVARIANT_NO_FINITE_PATH)
check("A7 both answers bind the same exact v2 presentation",
      positive.presentation_identifier == negative.presentation_identifier
      == vp.SELECTED_PRESENTATION_IDENTIFIER
      and positive.presentation_digest == negative.presentation_digest
      == presentation.total.total_digest)
check("A8 the report explicitly withholds downstream global bounds",
      "does not bound every reachable pair" in report.nonclaims[0]
      and all(word in report.nonclaims[2]
              for word in ("complexity", "coherence", "FDT", "path-uniqueness")))


section("B. Typed horizontal path steps")

steps = positive.steps
check("B1 exactly two typed ground steps are retained", len(steps) == 2)
check("B2 both steps replay against the total presentation",
      all(row.verifies(presentation.total) for row in steps))
check("B3 step ordinals are exact and ordered",
      tuple(row.ordinal for row in steps) == (0, 1))
check("B4 the selected lift identifiers are exact",
      tuple(row.lift_identifier for row in steps)
      == tuple(row.identifier for row in presentation.endpoint_path.directed_lifts))
check("B5 the three snapshots compose literally",
      steps[0].source == positive.source
      and steps[0].target == positive.intermediate == steps[1].source
      and steps[1].target == positive.target)
step_balls = (steps[0].source.rebuild(), steps[0].target.rebuild(),
              steps[1].target.rebuild())
check("B6 an independent label read gives words 0000,0001,0011",
      tuple(tuple(int(vertex.label.kind is am.LabelKind.ONE)
                  for vertex in value.semantic.vertices)
            for value in step_balls)
      == ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1)))
check("B7 every step changes one-count by exactly one",
      tuple((row.source_one_count, row.target_one_count) for row in steps)
      == ((0, 1), (1, 2)))
check("B8 every step independently preserves exact semantic Phi zero",
      all(am.phi_semantic(row.source.rebuild())
          == am.phi_semantic(row.target.rebuild()) == 0 for row in steps))
check("B9 all three independently reconstructed occurrence bags are empty",
      tuple(am.U(value) for value in step_balls) == ((), (), ()))
check("B10 every lift retains a common replayable carrier",
      all(row.common_carrier_digest
          == lift.source_fibre.carrier.digest
          == lift.target_fibre.carrier.digest
          for row, lift in zip(steps, presentation.endpoint_path.directed_lifts)))
check("B11 inverse lift identifiers are retained literally",
      all(row.inverse_identifier == lift.inverse_identifier
          for row, lift in zip(steps, presentation.endpoint_path.directed_lifts)))
check("B12 no context or whiskering is smuggled into a step",
      all(row.context_kind == "exact-closed-ground-object-no-whiskering"
          for row in steps)
      and presentation.total.computad.context_generators == ()
      and presentation.total.horizontal.permitted_whiskering == ())


section("C. Full-presentation shortest-length proof")

search = mg.build_minimal_generator_search()
check("C1 the K0 minimality certificate verifies", minimality.verifies())
check("C2 it binds the exact exhaustive Work-101 frontier",
      minimality.work101_report_digest == search.report_digest
      and minimality.frontier_digest == search.frontier.frontier_digest)
check("C3 endpoint one-counts are independently zero and two",
      minimality.source_one_count == one_count(positive.source.rebuild()) == 0
      and minimality.target_one_count == one_count(positive.target.rebuild()) == 2)
check("C4 the required semantic one-count change is exactly two",
      minimality.required_one_count_change == 2)
horizontal_deltas = tuple(
    abs(one_count(pc.tetra_macroball(row.source_state.bits))
        - one_count(pc.tetra_macroball(row.target_state.bits)))
    for row in presentation.total.horizontal.semantic_generators
)
check("C5 all four directed horizontal cells independently change one-count by one",
      horizontal_deltas == (1, 1, 1, 1)
      and minimality.maximum_horizontal_change_per_step == 1)
check("C6 all four exact vertical schemas are covered",
      tuple(row.identifier for row in presentation.total.computad.vertical_manifest)
      == tuple(row.identifier for row in bf.M_V)
      and minimality.vertical_one_count_change == 0)
vertical_carrier = bf.canonical_fibre_carrier(vn.all_zero_octa_macroball())
vertical_step = bf.vertical_occurrence(
    vertical_carrier.current,
    bf.VerticalMoveKind.ONE_FOUR,
    vertical_carrier.current.oriented_tetrahedra[0],
)
check("C7 an actual carrier-changing vertical step retains semantic one-count",
      vertical_step.verifies()
      and one_count(vertical_step.source.base.semantic_macroball.rebuild())
      == one_count(vertical_step.target.base.semantic_macroball.rebuild()))
old_total = kg.build_total_move_presentation()
check("C8 both structural equations independently preserve the vertex-label multiset",
      tuple(row.identifier for row in old_total.structural_theory.equations)
      == gn.FROZEN_STRUCTURAL_IDS
      and all(Counter(label for _, label in row.source.vertex_labels)
              == Counter(label for _, label in row.target.vertex_labels)
              for row in old_total.structural_theory.equations)
      and minimality.structural_one_count_change == 0)
check("C9 the derived lower bound is exactly two total steps",
      minimality.lower_bound == 2)
check("C10 the certified path attains that lower bound",
      minimality.achieved_length == positive.path_length == 2)
check("C11 shortestness is asserted for the full exact v2 presentation",
      minimality.shortest_in_full_v2_presentation)
check("C12 independent BFS in the selected ground graph also returns distance two",
      ground_distance(presentation.total) == 2)
check("C13 every Work-101 rank-zero/rank-one candidate failed connectivity",
      search.frontier.lower_rank_failure_masks
      == (0,) + tuple(1 << index for index in range(16))
      and len(search.frontier.lower_rank_failure_masks) == 17)


section("D. Certified positive path object")

check("D1 the positive path certificate verifies", positive.verifies())
check("D2 it imports the exact Work-102 endpoint path",
      positive.work102_path_digest == presentation.endpoint_path.path_digest)
check("D3 its endpoints are exact former K0 and G(empty)",
      positive.source.rebuild() == gn.all_zero_tetra_macroball()
      and positive.target.rebuild() == am.G(()))
check("D4 its intermediate is exact tetra word 0001",
      positive.intermediate.rebuild() == pc.tetra_macroball((0, 0, 0, 1)))
check("D5 its certified length is exactly two", positive.path_length == 2)
check("D6 its full Phi and occurrence traces are exact",
      positive.phi_trace == ("Integer(0)",) * 3
      and positive.occurrence_bags == ((), (), ()))
check("D7 both typed step digests are exact",
      tuple(row.step_digest for row in positive.steps)
      == ("7eff1436e58136643db2134d029ab5757eb35a19277f9d2b69c0556e330a2ea0",
          "7103643667c4920564d6ff8c9bf9be3af491d41bcf60212146d99f3b05e179c6"))
check("D8 the complete positive certificate digest is exact",
      positive.certificate_digest
      == "6267b44e08fb3dcf6b41f8a9ec4e0b27a2bf8ce57431600c2f2de8442c931d6e")


section("E. Search-free negative path object")

check("E1 the O0 no-path certificate verifies", negative.verifies())
check("E2 its endpoints are exact O0 and G(empty)",
      negative.source.rebuild() == vn.all_zero_octa_macroball()
      and negative.target.rebuild() == am.G(()))
check("E3 detector digests are independently reconstructed",
      negative.source_detector_digest
      == vk.versioned_detector(negative.source.rebuild()).detector_digest
      and negative.target_detector_digest
      == vk.versioned_detector(negative.target.rebuild()).detector_digest)
check("E4 the endpoint detector values are distinct",
      negative.source_detector_digest != negative.target_detector_digest)
check("E5 exact semantic Phi is common zero",
      negative.common_phi_srepr == "Integer(0)"
      and am.phi_semantic(negative.source.rebuild())
      == am.phi_semantic(negative.target.rebuild()) == 0)
check("E6 both exact occurrence bags are empty",
      negative.occurrence_bags == ((), ()))
check("E7 the exact Work-104 invariant theorem is named",
      negative.invariant_theorem_digest
      == classification.invariant_theorem.theorem_digest)
check("E8 no search was invoked", negative.search_invoked is False)
check("E9 no search radius is serialized", negative.search_radius is None)
check("E10 every finite length is excluded by invariant",
      negative.all_finite_lengths_excluded)
check("E11 neither a shortest length nor finite upper bound exists",
      negative.shortest_length is None and negative.finite_upper_bound is None)
check("E12 the complete negative certificate digest is exact",
      negative.certificate_digest
      == "ae185a5a88ae03f0582affcecbbb59c7cde1bd23b57bb689890ffbdfce70a2e5")


section("F. Applicable bounds and exact digests")

check("F1 the bound disposition verifies", bounds.verifies(positive, negative))
check("F2 the only positive endpoint bound is exact length two",
      bounds.k0_exact_shortest_length == 2)
check("F3 O0 has no finite path", bounds.o0_has_finite_path is False)
check("F4 no total finite bound exists over all equal-Phi pairs",
      bounds.all_equal_phi_pairs_have_finite_bound is False)
check("F5 the remaining reachable-pair bound question stays open",
      bounds.reachable_pair_bound_status
      is kp.ReachablePairBoundStatus.OPEN_OUTSIDE_EXACT_ENDPOINT)
check("F6 no universal reachable-pair bound is forged",
      bounds.universal_reachable_pair_bound is None)
check("F7 the minimality and bound digests are exact",
      minimality.certificate_digest
      == "5341d586368b632a26f31d1f2cb956ae8a792fa5f5bdc0a4be99d6dc27cc4673"
      and bounds.disposition_digest
      == "c9ea94148ba4884a26d0426216015b92e443f8c479e56044059b7e837f0ece23")
check("F8 the complete Work-105 report digest is exact",
      report.report_digest
      == "8502c05183b1df2435f1afebbecbf0505b0a022e42f30ab423333d005687e6f0")


section("G. Fully resealed adversarial mutations")

check("G1 resealing cannot replace a live lift digest",
      not reseal_step(replace(
          steps[0], lift_digest="0" * 64
      )).verifies(presentation.total))
check("G2 resealing cannot add a context to a ground step",
      not reseal_step(replace(
          steps[0], context_kind="arbitrary-context"
      )).verifies(presentation.total))
check("G3 resealing cannot lower the proved bound to one",
      not reseal_minimality(replace(
          minimality, lower_bound=1
      )).verifies())
check("G4 resealing cannot let one horizontal cell change two labels",
      not reseal_minimality(replace(
          minimality, maximum_horizontal_change_per_step=2
      )).verifies())
check("G5 resealing cannot assign a semantic change to vertical moves",
      not reseal_minimality(replace(
          minimality, vertical_one_count_change=1
      )).verifies())
check("G6 resealing cannot assign a semantic change to structural moves",
      not reseal_minimality(replace(
          minimality, structural_one_count_change=1
      )).verifies())
check("G7 resealing cannot disable full-presentation shortestness",
      not reseal_minimality(replace(
          minimality, shortest_in_full_v2_presentation=False
      )).verifies())
check("G8 resealing cannot remove one positive path step",
      not reseal_positive(replace(
          positive, steps=positive.steps[:-1]
      )).verifies())
check("G9 resealing cannot replace the literal intermediate",
      not reseal_positive(replace(
          positive, intermediate=positive.source
      )).verifies())
check("G10 resealing cannot shorten the serialized positive path",
      not reseal_positive(replace(
          positive, path_length=1
      )).verifies())
check("G11 resealing cannot identify the negative endpoint detectors",
      not reseal_negative(replace(
          negative, source_detector_digest=negative.target_detector_digest
      )).verifies())
check("G12 resealing cannot turn the invariant proof into bounded search",
      not reseal_negative(replace(
          negative, search_invoked=True, search_radius=10
      )).verifies())
check("G13 resealing cannot restrict the no-path result to some lengths",
      not reseal_negative(replace(
          negative, all_finite_lengths_excluded=False
      )).verifies())
check("G14 resealing cannot attach a finite upper bound to O0",
      not reseal_negative(replace(
          negative, finite_upper_bound=0
      )).verifies())
check("G15 resealing cannot promote a bound for every equal-Phi pair",
      not reseal_bounds(replace(
          bounds, all_equal_phi_pairs_have_finite_bound=True
      )).verifies(positive, negative))
check("G16 resealing cannot forge a reachable-pair uniform bound",
      not reseal_bounds(replace(
          bounds, universal_reachable_pair_bound=2
      )).verifies(positive, negative))
check("G17 resealing cannot remove a path-bound nonclaim",
      not reseal_report(replace(
          report, nonclaims=report.nonclaims[:-1]
      )).verifies())


section("H. Exact predecessor artifacts")

check("H1 the exp119 gate remains byte-exact",
      hashlib.sha256((ROOT / "experiments/exp119_versioned_kernel_classification.py")
                     .read_bytes()).hexdigest()
      == "e3c880d7785c4991862a4ae78db786585b6bc1d4549fa9f575561512153cbb9a")
check("H2 the Work-104 classification still verifies independently",
      classification.report_digest == kp.WORK104_REPORT_DIGEST
      and classification.verifies())


if PASS != 80:
    raise AssertionError(f"FAIL: expected exactly 80 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
