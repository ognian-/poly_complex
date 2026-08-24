#!/usr/bin/env python3
"""Work-104 gate for the exact v2 invariant and kernel classification."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import versioned_geometric_normalization as vn  # noqa: E402
from apoly import versioned_geometric_presentation as vp  # noqa: E402
from apoly import versioned_kernel_classification as vk  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp119 accepts no arguments")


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


def rejects_small_bipyramid(value: int) -> bool:
    try:
        vk.all_zero_bipyramid_macroball(value)
    except ValueError:
        return True
    return False


def reseal_invariant(value: vk.VersionedInvariantTheorem):
    return replace(value, theorem_digest=vk._sha256(value.canonical_payload))


def reseal_counterexample(value: vk.VersionedKernelCounterexample):
    return replace(value, certificate_digest=vk._sha256(value.canonical_payload))


def reseal_member(value: vk.BipyramidFamilyMember):
    return replace(value, member_digest=vk._sha256(value.canonical_payload))


def reseal_family(value: vk.BipyramidFamilyTheorem):
    return replace(value, theorem_digest=vk._sha256(value.canonical_payload))


def reseal_decision(value: vk.VersionedKernelDecision):
    return replace(value, decision_digest=vk._sha256(value.canonical_payload))


def reseal_report(value: vk.VersionedKernelClassificationReport):
    return replace(value, report_digest=vk._sha256(value.canonical_payload))


print("Experiment 119 -- Work-104 versioned kernel classification")

report = vk.build_versioned_kernel_classification()
theorem = report.invariant_theorem
decision = report.decision
counterexample = decision.decisive_counterexample
family = decision.supporting_family
normalization = vn.build_versioned_normalization_report()
presentation = vp.build_versioned_presentation_report()


section("A. Exact scoped classification")

check("A1 the complete Work-104 report verifies", report.verifies())
check("A2 the Work-103 report and production source are exact",
      report.work103_report_digest == normalization.report_digest
      == vk.WORK103_REPORT_DIGEST
      and report.work103_source_sha256 == vk.WORK103_SOURCE_SHA256)
check("A3 the selected presentation identifier and digest are exact",
      theorem.presentation_identifier == vp.SELECTED_PRESENTATION_IDENTIFIER
      and theorem.presentation_digest == presentation.total.total_digest)
check("A4 the versioned invariant theorem verifies", theorem.verifies())
check("A5 the versioned classification decision verifies", decision.verifies())
check("A6 the selected branch is negative for exact Mtotal v2",
      decision.selected_branch
      is vk.KernelClassificationBranch.NEGATIVE_FOR_MTOTAL_V2)
check("A7 neither semantic completeness nor an all-presentations theorem is claimed",
      decision.semantic_kernel_complete is False
      and decision.all_finite_presentations_quantified is False)
check("A8 the old K0 witness is retained as connected, not counterexample",
      decision.former_k0_status
      is vk.FormerWitnessStatus.CONNECTED_NOT_A_V2_COUNTEREXAMPLE
      and decision.former_k0_path_digest
      == presentation.endpoint_path.path_digest)


section("B. Fresh v2 invariant")

ground = tuple(
    pc.tetra_macroball(bits)
    for bits in ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1))
)
ground_values = tuple(vk.versioned_detector(value) for value in ground)
check("B1 the detector definition is version-specific and explicit",
      theorem.detector_definition.startswith(
          "collapse the selected three-object ground horizontal component"))
check("B2 exactly the three selected ground objects are named",
      theorem.ground_state_identifiers
      == presentation.total.horizontal.ground_object_identifiers
      and len(theorem.ground_state_identifiers) == 3)
check("B3 all three selected objects have one detector value",
      theorem.ground_detector_values == ground_values
      and len(set(ground_values)) == 1)
check("B4 that value is bound to the selected horizontal digest",
      ground_values[0].kind == "selected-ground-horizontal-component"
      and ground_values[0].ground_component_digest
      == presentation.total.horizontal.presentation_digest)
check("B5 all four vertical schemas are covered exactly",
      theorem.vertical_schema_ids == tuple(row.identifier for row in bf.M_V)
      and len(theorem.vertical_schema_ids) == 4)
check("B6 all four directed horizontal cells are covered exactly",
      theorem.directed_horizontal_ids
      == tuple(row.identifier
               for row in presentation.total.horizontal.semantic_generators)
      and len(theorem.directed_horizontal_ids) == 4)
check("B7 every directed horizontal endpoint has equal v2 detector",
      all(vk.versioned_detector(pc.tetra_macroball(row.source_state.bits))
          == vk.versioned_detector(pc.tetra_macroball(row.target_state.bits))
          for row in presentation.total.horizontal.semantic_generators))
check("B8 both structural equations are covered exactly",
      theorem.structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS
      and len(theorem.structural_equation_ids) == 2)
check("B9 the theorem closes by arbitrary finite-path induction",
      theorem.arbitrary_finite_path_preservation)
check("B10 the former profile changes while the new detector is constant",
      presentation.endpoint_path.constant_incidence_profile_trace
      == ((12, 0, 0), (9, 3, 0), (6, 6, 0))
      and len(set(ground_values)) == 1)
check("B11 exact K0 and G(empty) now have equal detector",
      vk.versioned_detector(gn.all_zero_tetra_macroball())
      == vk.versioned_detector(am.G(())))
vertical_carrier = bf.canonical_fibre_carrier(vn.all_zero_octa_macroball())
vertical_step = bf.vertical_occurrence(
    vertical_carrier.current,
    bf.VerticalMoveKind.ONE_FOUR,
    vertical_carrier.current.oriented_tetrahedra[0],
)
check("B12 an actual vertical move changes carrier size but not detector",
      vertical_step.verifies()
      and len(vertical_step.source.oriented_tetrahedra)
      != len(vertical_step.target.oriented_tetrahedra)
      and vk.versioned_detector(vertical_step.source)
      == vk.versioned_detector(vertical_step.target))
check("B13 macroball, semantic sphere, fibre base, and certified carrier agree",
      len({
          vk.versioned_detector(vn.all_zero_octa_macroball()),
          vk.versioned_detector(vn.all_zero_octa_macroball().semantic),
          vk.versioned_detector(vertical_carrier.base),
          vk.versioned_detector(vertical_carrier),
      }) == 1)


section("C. Decisive octahedral kernel counterexample")

source = counterexample.source.rebuild()
target = counterexample.target.rebuild()
check("C1 the counterexample certificate verifies", counterexample.verifies())
check("C2 its endpoints are exact O0 and G(empty)",
      source == vn.all_zero_octa_macroball() and target == am.G(()))
check("C3 source and target shapes are exact and distinct",
      gn.macroball_shape(source) == gn.MacroballShape(6, 12, 8, 24, 24)
      and gn.macroball_shape(target) == gn.MacroballShape(4, 6, 4, 12, 12))
check("C4 both semantic Phi values are exact zero",
      counterexample.source_phi_srepr
      == counterexample.target_phi_srepr == "Integer(0)")
check("C5 both occurrence bags are exact empty",
      counterexample.source_u == counterexample.target_u == ())
check("C6 both endpoints have replayable certified fibres",
      counterexample.source_certified and counterexample.target_certified
      and bf.canonical_fibre_carrier(source).verifies()
      and bf.canonical_fibre_carrier(target).verifies())
check("C7 O0 retains its outside-ground exact boundary detector",
      counterexample.source_detector.kind
      == "outside-ground-exact-semantic-invariant"
      and counterexample.source_detector.outside_shape
      == (6, 12, 8))
check("C8 G(empty) lies in the one selected ground component",
      counterexample.target_detector.kind
      == "selected-ground-horizontal-component")
check("C9 the exact v2 detector separates the endpoints",
      counterexample.source_detector != counterexample.target_detector)
check("C10 arbitrary finite v2 paths are excluded", counterexample.no_path)
check("C11 equal Phi therefore occurs in distinct v2 components",
      counterexample.equal_phi_distinct_components)
check("C12 the separation names the exact invariant theorem",
      counterexample.invariant_theorem_digest == theorem.theorem_digest)
check("C13 the decisive source is the exact Work-103 obstruction source",
      counterexample.source == normalization.universal_obstruction.source)


section("D. All-zero bipyramid family")

check("D1 the family theorem verifies", family.verifies())
check("D2 its domain and finite replay panel are exact",
      family.minimum_equator_size == 3
      and family.panel_sizes == (3, 4, 5, 8, 16))
check("D3 its five linear shape formulas are explicit",
      family.shape_formula
      == ("vertices=n+2", "edges=3*n", "faces=2*n",
          "tau_triangles=6*n", "carrier_tetrahedra=6*n"))
check("D4 every retained panel member verifies",
      all(member.verifies() for member in family.panel_members))
check("D5 the n=4 member is exactly the decisive octahedron",
      family.panel_members[1].source == counterexample.source)
check("D6 the smallest n=3 member has the derived shape",
      family.panel_members[0].source_shape
      == gn.MacroballShape(5, 9, 6, 18, 18))
check("D7 the n=16 member has the derived shape",
      family.panel_members[-1].source_shape
      == gn.MacroballShape(18, 48, 32, 96, 96))
check("D8 every panel source is literally all-zero labelled",
      all(all(vertex.label == am.AtomicLabel.zero()
              for vertex in member.source.rebuild().semantic.vertices)
          for member in family.panel_members))
samples = tuple(vk.all_zero_bipyramid_macroball(n) for n in (6, 10))
check("D9 independent n=6 and n=10 samples obey the all-n shape formulas",
      tuple(gn.macroball_shape(value).canonical_payload for value in samples)
      == ((8, 18, 12, 36, 36), (12, 30, 20, 60, 60)))
check("D10 the independent samples have empty U and Phi zero",
      all(am.U(value) == () and am.phi_semantic(value) == 0
          for value in samples))
check("D11 the independent samples remain detector-separated from G(empty)",
      all(vk.versioned_detector(value) != vk.versioned_detector(am.G(()))
          for value in samples))
check("D12 equator sizes below three are rejected", rejects_small_bipyramid(2))
check("D13 the theorem is explicitly universal over every integer n>=3",
      family.universally_quantified
      and family.theorem_statement.startswith("for every integer n>=3"))


section("E. Exact commitments and nonclaims")

check("E1 the invariant theorem digest is exact",
      theorem.theorem_digest
      == "4fc57b6f084070a1899ae3969524c998ee5788053153e6bfb56cc41accc08bbc")
check("E2 the decisive counterexample digest is exact",
      counterexample.certificate_digest
      == "d1f779031a615cd32bdcc16ce0ed96fdde895d6b716c70245d34ff743e33441e")
check("E3 the bipyramid-family digest is exact",
      family.theorem_digest
      == "b6893390d51d01d46751bbf70dc46e150edacf0ba6af54787a0b118c0d81f3d1")
check("E4 the classification-decision digest is exact",
      decision.decision_digest
      == "e5e90a2ea0f45f623f3fb33299f48ab80850ed08b1ecd381b6c18f1269e2017d")
check("E5 the complete Work-104 report digest is exact",
      report.report_digest
      == "2cf6f0ec17d9c8da01156c7a16672dab84f923e36dfe19a97dfa71403ac078b8")
check("E6 the Work-103 source boundary remains byte-exact",
      hashlib.sha256((ROOT / "apoly/versioned_geometric_normalization.py")
                     .read_bytes()).hexdigest() == vk.WORK103_SOURCE_SHA256)
check("E7 the accepted scope names only certified macroballs and exact v2",
      report.accepted_scope.startswith("certified arithmetic macroballs")
      and vp.SELECTED_PRESENTATION_IDENTIFIER in report.accepted_scope)
check("E8 no result for every finite local presentation is claimed",
      "not negative for every finite local presentation" in report.nonclaims[0])
check("E9 the former connected witness is explicitly inadmissible here",
      "connected" in report.nonclaims[1]
      and "not reused as a counterexample" in report.nonclaims[1])
check("E10 no convergence, coherence, FDT, or path bound is imported",
      all(word in report.nonclaims[2]
          for word in ("convergence", "coherence", "FDT", "path bounds")))


section("F. Fully resealed adversarial mutations")

bad_detector = replace(
    counterexample.source_detector,
    detector_digest="0" * 64,
)
check("F1 a corrupted detector digest fails replay",
      not bad_detector.verifies_for(source))
check("F2 resealing cannot omit one selected ground object",
      not reseal_invariant(replace(
          theorem, ground_state_identifiers=theorem.ground_state_identifiers[:-1]
      )).verifies())
check("F3 resealing cannot omit one vertical schema",
      not reseal_invariant(replace(
          theorem, vertical_schema_ids=theorem.vertical_schema_ids[:-1]
      )).verifies())
check("F4 resealing cannot omit one directed horizontal cell",
      not reseal_invariant(replace(
          theorem, directed_horizontal_ids=theorem.directed_horizontal_ids[:-1]
      )).verifies())
check("F5 resealing cannot disable finite-path preservation",
      not reseal_invariant(replace(
          theorem, arbitrary_finite_path_preservation=False
      )).verifies())
check("F6 resealing cannot identify the two counterexample detectors",
      not reseal_counterexample(replace(
          counterexample, source_detector=counterexample.target_detector
      )).verifies())
check("F7 resealing cannot alter one exact Phi value",
      not reseal_counterexample(replace(
          counterexample, source_phi_srepr="Integer(1)"
      )).verifies())
check("F8 resealing cannot disable the no-path theorem",
      not reseal_counterexample(replace(
          counterexample, no_path=False
      )).verifies())
check("F9 resealing cannot forge a family-member shape",
      not reseal_member(replace(
          family.panel_members[0], source_shape=family.panel_members[0].target_shape
      )).verifies())
check("F10 resealing cannot give a family member a path",
      not reseal_member(replace(
          family.panel_members[0], no_path=False
      )).verifies())
check("F11 resealing cannot erase the family quantifier",
      not reseal_family(replace(
          family, universally_quantified=False
      )).verifies())
check("F12 resealing cannot truncate the family replay panel",
      not reseal_family(replace(
          family,
          panel_sizes=family.panel_sizes[:-1],
          panel_members=family.panel_members[:-1],
      )).verifies())
check("F13 resealing cannot promote semantic kernel completeness",
      not reseal_decision(replace(
          decision, semantic_kernel_complete=True
      )).verifies())
check("F14 resealing cannot add an all-presentations quantifier",
      not reseal_decision(replace(
          decision, all_finite_presentations_quantified=True
      )).verifies())
check("F15 resealing cannot replace the repaired K0 path digest",
      not reseal_decision(replace(
          decision, former_k0_path_digest="0" * 64
      )).verifies())
check("F16 resealing cannot substitute the Work-103 report boundary",
      not reseal_report(replace(
          report, work103_report_digest="0" * 64
      )).verifies())
check("F17 resealing cannot remove a scope nonclaim",
      not reseal_report(replace(
          report, nonclaims=report.nonclaims[:-1]
      )).verifies())
check("F18 resealing cannot broaden the accepted scope",
      not reseal_report(replace(
          report, accepted_scope="all finite local presentations"
      )).verifies())


section("G. Exact predecessor artifacts")

check("G1 the exp118 gate remains byte-exact",
      hashlib.sha256((ROOT / "experiments/exp118_versioned_geometric_normalization.py")
                     .read_bytes()).hexdigest()
      == "3d1b52c7f110dcc557cb28b1943c932fbad3e65fe686a03a740f9627734344e4")
check("G2 the versioned normalization report still verifies independently",
      normalization.report_digest == vk.WORK103_REPORT_DIGEST
      and normalization.verifies())


if PASS != 77:
    raise AssertionError(f"FAIL: expected exactly 77 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
