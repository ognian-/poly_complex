#!/usr/bin/env python3
"""Work-103 gate for versioned normalization and its new obstruction."""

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


if len(sys.argv) != 1:
    raise SystemExit("exp118 accepts no arguments")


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


def reseal_occurrence(value: vn.OccurrenceTheoremImport):
    return replace(value, import_digest=vn._sha256(value.canonical_payload))


def reseal_repair(value: vn.K0RepairCertificate):
    return replace(value, certificate_digest=vn._sha256(value.canonical_payload))


def reseal_obstruction(value: vn.VersionedNormalizationObstruction):
    return replace(value, witness_digest=vn._sha256(value.canonical_payload))


def reseal_report(value: vn.VersionedNormalizationReport):
    return replace(value, report_digest=vn._sha256(value.canonical_payload))


print("Experiment 118 -- Work-103 versioned geometric normalization")

report = vn.build_versioned_normalization_report()
occurrence = report.occurrence_theorem
repair = report.k0_repair
obstruction = report.universal_obstruction
presentation = vp.build_versioned_presentation_report()


section("A. Exact versioned normalization branch")

check("A1 the complete Work-103 report verifies", report.verifies())
check("A2 the Work-102 report boundary is exact",
      report.work102_report_digest == presentation.report_digest
      == vn.WORK102_REPORT_DIGEST)
check("A3 the Work-102 production source pin is exact",
      report.work102_source_sha256 == vn.WORK102_SOURCE_SHA256)
check("A4 exact K0 normalization is proved under v2",
      report.exact_k0_disposition
      is vn.NormalizationDisposition.PROVED_FOR_EXACT_K0)
check("A5 universal normalization is refuted under exact v2",
      report.universal_disposition
      is vn.NormalizationDisposition.REFUTED_FOR_MTOTAL_V2)
check("A6 the two dispositions deliberately use different witnesses",
      not report.same_witness_used_for_both_dispositions
      and repair.source != obstruction.source)
check("A7 both dispositions bind the same exact v2 presentation",
      repair.presentation_digest == obstruction.presentation_digest
      == presentation.total.total_digest)


section("B. Presentation-independent occurrence theorem")

check("B1 the retained occurrence theorem import verifies", occurrence.verifies())
check("B2 the Work-86 source remains byte-exact",
      occurrence.work86_source_sha256 == vn.WORK86_SOURCE_SHA256)
check("B3 all four exact occurrence rules remain present and ordered",
      occurrence.rules == tuple(gn.OccurrenceRuleKind)
      and len(occurrence.rules) == 4)
check("B4 the zero control has an exact constructive path",
      occurrence.zero_connection.verifies()
      and occurrence.zero_connection.left.coefficient_table.entries == ()
      and occurrence.zero_connection.right == gn.OccurrenceWord(()))
check("B5 the unequal-table control has an exact separation",
      occurrence.separation.verifies()
      and occurrence.separation.left_table != occurrence.separation.right_table)
check("B6 the theorem remains universally quantified over finite exact words",
      occurrence.theorem_statement.startswith("every finite exact occurrence word"))
check("B7 occurrence connectivity explicitly has no geometric coercion",
      "does not imply connectivity in any geometric M_total presentation"
      in occurrence.geometric_nonimplication)

independent_word = gn.OccurrenceWord((
    gn.OrderedSignedOccurrence(1, (2, 0)),
    gn.OrderedSignedOccurrence(-1, (0, 2)),
    gn.OrderedSignedOccurrence(1, (1,)),
))
independent_nf = gn.normalize_occurrences(independent_word)
check("B8 an independent mixed word normalizes with a replayable transcript",
      independent_nf.verifies() and independent_nf.path.verifies())
check("B9 factor sorting and cancellation preserve its coefficient table",
      independent_nf.source.coefficient_table
      == independent_nf.normal_form.coefficient_table
      and independent_nf.normal_form.occurrences
      == (gn.OrderedSignedOccurrence(1, (1,)),))


section("C. Exact repaired K0 base case")

check("C1 the K0 repair certificate verifies", repair.verifies())
check("C2 its source is exact Work-86 K0",
      repair.source.rebuild() == gn.all_zero_tetra_macroball())
check("C3 its target is exact G(U(K0)) = G(empty)",
      repair.target.rebuild() == am.G(am.U(repair.source.rebuild()))
      == am.G(()))
check("C4 both exact occurrence bags are empty",
      repair.source_u == repair.target_u == ())
check("C5 the retained path is exactly two certified horizontal steps",
      repair.path_length == 2
      and repair.path_digest == presentation.endpoint_path.path_digest)
check("C6 the old Work-86 obstruction is not applied across versions",
      repair.old_work86_obstruction_applies_to_v2 is False)
check("C7 the old profile separator visibly changes along the v2 path",
      presentation.endpoint_path.constant_incidence_profile_trace
      == ((12, 0, 0), (9, 3, 0), (6, 6, 0)))


section("D. Certified all-zero octahedral replacement witness")

source = vn.all_zero_octa_macroball()
target = am.G(am.U(source))
check("D1 the source is a valid oriented six-vertex octahedral sphere",
      len(source.semantic.vertices) == 6
      and source.semantic.edge_count == 12
      and len(source.semantic.faces) == 8
      and 6 - 12 + 8 == 2)
check("D2 every source semantic label is literal zero",
      all(vertex.label == am.AtomicLabel.zero() for vertex in source.semantic.vertices))
check("D3 all eight macroface products are literal zero",
      all(am.semantic_face_product(source.semantic, face.identifier) == 0
          for face in source.semantic.faces))
check("D4 source and target have empty occurrence bags and Phi zero",
      am.U(source) == am.U(target) == ()
      and am.phi_semantic(source) == am.phi_semantic(target) == 0)
check("D5 the target is exact four-vertex G(empty)", target == am.G(()))
check("D6 both endpoints retain independently verified certified fibres",
      obstruction.source_fibre.verifies()
      and obstruction.target_fibre.verifies()
      and obstruction.source_fibre == bf.canonical_fibre_carrier(source)
      and obstruction.target_fibre == bf.canonical_fibre_carrier(target))
check("D7 the exact source and target shapes differ 6-to-4 vertices",
      obstruction.source_shape == gn.MacroballShape(6, 12, 8, 24, 24)
      and obstruction.target_shape == gn.MacroballShape(4, 6, 4, 12, 12))
check("D8 the exact incidence profiles are retained",
      obstruction.source_tag.constant_incidence_profile == (24, 0, 0)
      and obstruction.target_tag.constant_incidence_profile == (6, 6, 0))
check("D9 the source is outside the selected ground-horizontal domain",
      obstruction.source_tag.kind
      == "outside-selected-ground-horizontal-domain"
      and obstruction.source_tag.ground_component_digest is None)
check("D10 the target lies in the selected ground-horizontal component",
      obstruction.target_tag.kind == "selected-ground-horizontal-component"
      and obstruction.target_tag.ground_component_digest
      == presentation.total.horizontal.presentation_digest)
check("D11 every horizontal endpoint has the exact four-vertex target shape",
      len(obstruction.horizontal_endpoint_shapes) == 3
      and all(row == obstruction.target_shape
              for row in obstruction.horizontal_endpoint_shapes))
check("D12 the octahedron is not oriented-isomorphic to any ground endpoint",
      all(not am.oriented_isomorphic(source, pc.tetra_macroball(bits))
          for bits in ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1))))


section("E. Arbitrary finite-path exclusion")

check("E1 all vertical schemas retain the literal semantic boundary",
      obstruction.vertical_semantic_boundary_literal
      and presentation.total.computad.vertical_manifest == bf.M_V)
check("E2 structural equations are only shape-preserving reindexings",
      obstruction.structural_reindexing_preserves_shape
      and presentation.total.computad.structural_equation_ids
      == gn.FROZEN_STRUCTURAL_IDS)
check("E3 horizontal cells have exact closed ground endpoints only",
      obstruction.horizontal_domain_exact_and_ground
      and presentation.total.horizontal.locality_kind
      == "finite-ground-closed-object"
      and presentation.total.horizontal.permitted_whiskering == ())
check("E4 no first horizontal step is enabled from a six-vertex semantic fibre",
      obstruction.source_shape.vertices == 6
      and all(row.vertices == 4 for row in obstruction.horizontal_endpoint_shapes))
check("E5 finite-step induction excludes every v2 path to the target",
      obstruction.arbitrary_finite_path_excluded)
check("E6 the exact universal relation is the refuted statement",
      obstruction.requested_relation
      == "Path_Mtotal/v2(B,G(U(B))) for every certified arithmetic macroball B")
check("E7 the replacement obstruction independently verifies",
      obstruction.verifies())
check("E8 the result is scoped to the exact selected v2 presentation",
      obstruction.presentation_identifier == vp.SELECTED_PRESENTATION_IDENTIFIER
      and obstruction.presentation_digest == presentation.total.total_digest)


section("F. Exact digest commitments and nonclaims")

check("F1 the occurrence import digest is exact",
      occurrence.import_digest
      == "94539a0932a95c88a0fec5fa81e7f80f9c670a8f9c8b9aace96cc17611377a00")
check("F2 the K0 repair digest is exact",
      repair.certificate_digest
      == "a9dadd43ec0c7d56d85e6300ba9c3eea92bb643ed8932be7aa2c65899a238b5f")
check("F3 the replacement obstruction digest is exact",
      obstruction.witness_digest
      == "ca586627f176cd4896864eee10f62270854fa0fc569e97f2d6fbe1a272c41390")
check("F4 the complete Work-103 report digest is exact",
      report.report_digest
      == "93ee69b8f9b475d521ae58520bad56e398416cf1813f823680d9b8333cde34e9")
check("F5 K0 repair does not imply universal normalization",
      report.nonclaims[0].startswith("repairing exact K0 does not prove"))
check("F6 the obstruction has no all-finite-presentation quantifier",
      "only the exact selected v2 presentation" in report.nonclaims[1])
check("F7 no downstream coherence or complexity result is attached",
      all(word in report.nonclaims[3]
          for word in ("convergence", "coherence", "FDT", "complexity")))


section("G. Fully resealed adversarial mutations")

check("G1 resealing cannot remove one occurrence rule",
      not reseal_occurrence(replace(
          occurrence, rules=occurrence.rules[:-1]
      )).verifies())
check("G2 resealing cannot substitute the Work-86 source pin",
      not reseal_occurrence(replace(
          occurrence, work86_source_sha256="0" * 64
      )).verifies())
check("G3 resealing cannot erase the geometric nonimplication",
      not reseal_occurrence(replace(
          occurrence, geometric_nonimplication="occurrence connectivity is geometric"
      )).verifies())

check("G4 resealing cannot shorten the exact K0 path",
      not reseal_repair(replace(repair, path_length=1)).verifies())
check("G5 resealing cannot apply the frozen obstruction across versions",
      not reseal_repair(replace(
          repair, old_work86_obstruction_applies_to_v2=True
      )).verifies())
check("G6 resealing cannot replace the exact K0 source",
      not reseal_repair(replace(
          repair, source=obstruction.source
      )).verifies())

check("G7 resealing cannot forge the octahedral source shape",
      not reseal_obstruction(replace(
          obstruction, source_shape=obstruction.target_shape
      )).verifies())
bad_source_tag = replace(
    obstruction.source_tag,
    kind="selected-ground-horizontal-component",
    ground_component_digest=presentation.total.horizontal.presentation_digest,
)
check("G8 resealing cannot place the octahedron in the ground component",
      not reseal_obstruction(replace(
          obstruction, source_tag=bad_source_tag
      )).verifies())
check("G9 resealing cannot make horizontal endpoints six-vertex objects",
      not reseal_obstruction(replace(
          obstruction,
          horizontal_endpoint_shapes=(obstruction.source_shape,) * 3,
      )).verifies())
check("G10 resealing cannot disable vertical semantic preservation",
      not reseal_obstruction(replace(
          obstruction, vertical_semantic_boundary_literal=False
      )).verifies())
check("G11 resealing cannot disable the arbitrary-path exclusion",
      not reseal_obstruction(replace(
          obstruction, arbitrary_finite_path_excluded=False
      )).verifies())
check("G12 resealing cannot turn the obstruction into a K0 proof",
      not reseal_obstruction(replace(
          obstruction,
          disposition=vn.NormalizationDisposition.PROVED_FOR_EXACT_K0,
      )).verifies())
check("G13 resealing cannot weaken the requested universal relation",
      not reseal_obstruction(replace(
          obstruction, requested_relation="Path for one bounded panel"
      )).verifies())

check("G14 resealing cannot claim one witness proves both dispositions",
      not reseal_report(replace(
          report, same_witness_used_for_both_dispositions=True
      )).verifies())
check("G15 resealing cannot promote the universal branch to the K0 status",
      not reseal_report(replace(
          report,
          universal_disposition=vn.NormalizationDisposition.PROVED_FOR_EXACT_K0,
      )).verifies())
check("G16 resealing cannot remove the all-presentation nonclaim",
      not reseal_report(replace(
          report, nonclaims=report.nonclaims[:1] + report.nonclaims[2:]
      )).verifies())


section("H. Exact predecessor artifacts")

check("H1 the exp117 gate remains byte-exact",
      hashlib.sha256((ROOT / "experiments/exp117_versioned_geometric_presentation.py")
                     .read_bytes()).hexdigest()
      == "3ea7d5e282d24d12cee00efa427ff6ffe4b9e2d0cb3c5e2409c75ce264660c09")
check("H2 the versioned presentation still verifies independently",
      presentation.report_digest == vn.WORK102_REPORT_DIGEST
      and presentation.total.verifies())


if PASS != 68:
    raise AssertionError(f"FAIL: expected exactly 68 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
