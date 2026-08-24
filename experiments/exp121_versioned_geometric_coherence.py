#!/usr/bin/env python3
"""Work-106 gate for versioned coherence and FDT dispositions."""

from __future__ import annotations

from collections import deque
from dataclasses import replace
import hashlib
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_interchange as gi  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import versioned_geometric_coherence as vc  # noqa: E402
from apoly import versioned_geometric_presentation as vp  # noqa: E402
from apoly import versioned_kernel_paths as kp  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp121 accepts no arguments")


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


def independent_forward_distances(total: vp.VersionedTotalMovePresentation):
    cells = tuple(row for row in total.horizontal.semantic_generators
                  if row.direction is vp.HorizontalDirection.FORWARD)
    objects = total.horizontal.ground_object_identifiers
    target = "T0/v1/0011"
    adjacency = {identifier: [] for identifier in objects}
    for row in cells:
        adjacency[row.source_state.identifier].append(row.target_state.identifier)
    distances = {}
    for source in objects:
        queue = deque([(source, 0)])
        seen = {source}
        while queue:
            current, distance = queue.popleft()
            if current == target:
                distances[source] = distance
                break
            for neighbor in adjacency[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, distance + 1))
    return distances


def reseal_peak(value: vc.GroundHorizontalPeak):
    return replace(value, peak_digest=vc._sha256(value.canonical_payload))


def reseal_ground(value: vc.GroundHorizontalOrientationCertificate):
    return replace(value, certificate_digest=vc._sha256(value.canonical_payload))


def reseal_controls(value: vc.RetainedAncestryControls):
    return replace(value, controls_digest=vc._sha256(value.canonical_payload))


def reseal_profile(value: vc.VersionedFiniteComputadProfile):
    return replace(value, profile_digest=vc._sha256(value.canonical_payload))


def reseal_family(value: vc.VersionedCriticalFamilyRow):
    return replace(value, row_digest=vc._sha256(value.canonical_payload))


def reseal_role(value: vc.VersionedRoleAudit):
    return replace(value, audit_digest=vc._sha256(value.canonical_payload))


def reseal_globular(value: vc.VersionedGlobularizationGap):
    return replace(value, gap_digest=vc._sha256(value.canonical_payload))


def reseal_disposition(value: vc.VersionedGlobalDisposition):
    return replace(value, disposition_digest=vc._sha256(value.canonical_payload))


def reseal_report(value: vc.VersionedGeometricCoherenceReport):
    return replace(value, report_digest=vc._sha256(value.canonical_payload))


print("Experiment 121 -- Work-106 versioned geometric coherence")

report = vc.build_versioned_geometric_coherence_report()
profile = report.finite_profile
ground = report.ground_horizontal
controls = report.ancestry_controls
families = report.critical_families
role = report.role_audit
globular = report.globularization
dispositions = report.dispositions
total = vp.build_versioned_total_move_presentation()
paths = kp.build_versioned_kernel_path_report()


section("A. Exact versioned report boundary")

check("A1 the complete Work-106 report verifies", report.verifies())
check("A2 the Work-105 report boundary is exact",
      report.work105_report_digest == paths.report_digest
      == vc.WORK105_REPORT_DIGEST)
check("A3 the Work-105 production source remains byte-exact",
      report.work105_source_sha256 == vc.WORK105_SOURCE_SHA256
      == hashlib.sha256((ROOT / "apoly/versioned_kernel_paths.py")
                        .read_bytes()).hexdigest())
check("A4 the exact selected v2 identifier and digest are retained",
      report.presentation_identifier == vp.SELECTED_PRESENTATION_IDENTIFIER
      and report.presentation_digest == total.total_digest)
check("A5 exactly the three requested global properties are classified",
      tuple(row.target for row in dispositions) == tuple(vc.CoherenceProperty))
check("A6 all three independently remain OPEN",
      all(row.verdict is vc.CoherenceVerdict.OPEN for row in dispositions))
check("A7 no positive or negative global Boolean is promoted",
      not any((report.double_coherence_claim, report.globular_coherence_claim,
               report.fdt_claim, report.nonfdt_claim)))
check("A8 the scope boundary rejects both finiteness and missing-filler shortcuts",
      "finite computadicity does not imply" in report.nonclaims[0]
      and "neither noncoherence nor non-FDT" in report.nonclaims[2])


section("B. Exact finite-computad profile")

check("B1 the versioned finite-computad profile verifies", profile.verifies())
check("B2 the vertical schema count is exact", profile.vertical_schema_count == 4)
check("B3 horizontal family and direction counts are exact",
      (profile.horizontal_family_count, profile.horizontal_directed_count) == (2, 4))
check("B4 the structural equation count is exact",
      profile.structural_equation_count == 2)
check("B5 the exact ground-object registry has three objects",
      profile.ground_object_count == 3)
check("B6 the finite label-generator registry has two entries",
      profile.label_generator_count == 2)
check("B7 contexts and whiskering are exact",
      (profile.context_generator_count, profile.whiskering_generator_count)
      == (0, 1))
check("B8 exact finite computadicity is retained", profile.finite_computad)
check("B9 finite schemas are not occurrence exhaustion",
      profile.all_derived_occurrences_enumerated is False)
check("B10 finite convergence is not inferred",
      profile.finite_convergence_proved is False)
check("B11 no finite homotopy basis is forged",
      profile.finite_homotopy_basis_supplied is False)


section("C. Exact horizontal ground subsystem")

check("C1 the ground horizontal orientation certificate verifies", ground.verifies())
check("C2 its object registry is exact",
      ground.ground_object_identifiers
      == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011"))
check("C3 all four directed cells are retained",
      len(ground.directed_cell_identifiers) == 4)
check("C4 the directed cells form two literal inverse pairs",
      len(ground.inverse_pairs) == 2)
check("C5 the underlying graph has exactly two undirected edges",
      len(ground.undirected_edges) == 2)
vertices = {vertex for edge in ground.undirected_edges for vertex in edge}
check("C6 the underlying three-vertex graph is independently a tree",
      len(vertices) == 3 and len(ground.undirected_edges) == len(vertices) - 1)
check("C7 the full inverse-closed direction set has one nontrivial peak",
      len(ground.full_inverse_closed_peaks) == 1)
peak = ground.full_inverse_closed_peaks[0]
check("C8 that peak starts at 0001 and branches to both endpoints",
      peak.source_identifier == "T0/v1/0001"
      and {peak.left_target_identifier, peak.right_target_identifier}
      == {"T0/v1/0000", "T0/v1/0011"})
check("C9 both exact inverse joins return to the common peak source",
      peak.common_join_identifier == peak.source_identifier
      and peak.verifies(total))
check("C10 no coherence filler is attached to the inverse-closed peak",
      peak.filler_digest is None)
check("C11 exactly two forward cells enter the scoped orientation",
      len(ground.selected_forward_identifiers) == 2)
check("C12 the selected rank strictly rises zero-to-one-to-two",
      ground.selected_rank_transitions == ((0, 1), (1, 2)))
check("C13 the selected forward orientation has no nontrivial peak",
      ground.selected_nontrivial_peak_count == 0)
check("C14 independent forward BFS has normal form 0011 and maximum length two",
      independent_forward_distances(total)
      == {"T0/v1/0000": 2, "T0/v1/0001": 1, "T0/v1/0011": 0}
      and ground.maximum_selected_path_length == 2)
check("C15 scoped termination/confluence supply no fillers or global transfer",
      ground.finite_ground_termination and ground.finite_ground_confluence
      and not ground.coherence_fillers_supplied and not ground.global_transfer)


section("D. Retained ancestry controls")

atlas = gi.build_geometric_square_atlas()
check("D1 the retained ancestry controls verify", controls.verifies())
check("D2 old and new presentation digests remain distinct",
      controls.audit4_presentation_digest == gn.FROZEN_WORK85_TOTAL_DIGEST
      and controls.v2_presentation_digest == total.total_digest
      and controls.audit4_presentation_digest != controls.v2_presentation_digest)
check("D3 the exact Audit-4 atlas is independently replayed",
      atlas.verifies() and controls.audit4_atlas_digest == atlas.atlas_digest)
check("D4 only the unchanged vertical manifest is retained",
      controls.common_vertical_manifest_digest == bf.M_V_DIGEST)
check("D5 only the unchanged structural registry is retained",
      controls.common_structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS)
check("D6 exactly one vertical boundary fixture is retained",
      len(controls.vertical_boundary_digests) == 1)
check("D7 exactly two structural round-trip boundaries are retained",
      len(controls.equation_boundary_digests) == 2)
check("D8 no old filler or global conclusion crosses the version boundary",
      controls.filler_digests == ()
      and controls.imported_as_scoped_controls_only
      and not controls.conclusion_transferred)


section("E. Seven-family critical matrix")

check("E1 all seven versioned critical-family rows verify",
      len(families) == 7
      and all(row.verifies(ground, controls) for row in families))
check("E2 family order is exact",
      tuple(row.family for row in families) == tuple(vc.VersionedCriticalFamily))
check("E3 formal schema-pair counts are independently exact",
      tuple(row.schema_pair_count for row in families)
      == (16, 16, 16, 8, 8, 64, 2)
      and sum(row.schema_pair_count for row in families) == 130)
check("E4 constructed-boundary counts remain explicit",
      tuple(row.constructed_boundary_count for row in families)
      == (1, 1, 0, 0, 0, 1, 2)
      and sum(row.constructed_boundary_count for row in families) == 5)
check("E5 the complete matrix has zero admitted fillers",
      all(row.filler_count == 0 for row in families))
check("E6 horizontal/horizontal coverage is exact only on the ground registry",
      families[1].completeness is vc.FamilyCompleteness.EXACT_GROUND_REGISTRY
      and families[1].disposition is vc.PremiseDisposition.NOT_CONSTRUCTED)
check("E7 its sole boundary is the independently replayed peak",
      families[1].evidence_digests == (peak.peak_digest,))
check("E8 vertical/vertical remains one bounded fixture only",
      families[0].completeness is vc.FamilyCompleteness.BOUNDED_WITNESS_ONLY
      and families[0].disposition is vc.PremiseDisposition.NOT_ESTABLISHED)
check("E9 all vertical/horizontal naturality squares remain absent",
      families[2].schema_pair_count == 16
      and families[2].constructed_boundary_count == 0)
check("E10 both structural interaction families remain unconstructed",
      all(row.disposition is vc.PremiseDisposition.NOT_CONSTRUCTED
          for row in families[3:5]))
check("E11 the 64-pair Peiffer family retains only one bounded fixture",
      families[5].schema_pair_count == 64
      and families[5].completeness is vc.FamilyCompleteness.BOUNDED_WITNESS_ONLY)
check("E12 both equation boundaries still have no fillers",
      families[6].constructed_boundary_count == 2
      and families[6].filler_count == 0)


section("F. Role and globularization gaps")

check("F1 the full-presentation role audit verifies", role.verifies())
check("F2 it names exactly four vertical and four horizontal candidates",
      len(role.vertical_candidate_ids) == len(role.horizontal_candidate_ids) == 4)
check("F3 the scoped ground orientation is positively convergent",
      role.selected_ground_orientation_convergent)
check("F4 no full vertical orientation is selected",
      role.full_vertical_orientation_selected is False)
check("F5 full convergence remains unestablished",
      role.full_convergence_established is False)
check("F6 E is retained while S and complete fillers are absent",
      role.structural_equations_as_E
      and role.derived_S_identifiers == ()
      and not role.complete_family_fillers)
check("F7 the role audit returns neither double coherence nor FDT",
      not role.double_coherence_conclusion and not role.fdt_conclusion)
check("F8 the globularization gap verifies with three separate blockers",
      globular.verifies()
      and (globular.source_double_coherence,
           globular.quotient_compatibility,
           globular.comparison_homotopies)
      == (vc.PremiseDisposition.NOT_ESTABLISHED,
          vc.PremiseDisposition.NOT_CONSTRUCTED,
          vc.PremiseDisposition.INCOMPLETE))
check("F9 the double-to-globular adapter remains inapplicable",
      globular.applicable is False)
check("F10 it returns neither a positive nor negative conclusion",
      not globular.positive_conclusion and not globular.negative_conclusion)


section("G. Three independent OPEN dispositions")

check("G1 every global disposition independently verifies",
      all(row.verifies(profile, ground, role, families, globular)
          for row in dispositions))
check("G2 the exact verdict vector is OPEN/OPEN/OPEN",
      tuple(row.verdict.value for row in dispositions)
      == ("OPEN", "OPEN", "OPEN"))
check("G3 blocker counts are exact and property-specific",
      tuple(len(row.blockers) for row in dispositions) == (2, 3, 3))
check("G4 no positive or negative proof digest is serialized",
      all(row.positive_proof_digest is None and row.negative_proof_digest is None
          for row in dispositions))
check("G5 the double result retains only the scoped ground theorem",
      "forward horizontal ground orientation" in dispositions[0].strongest_scoped_result)
check("G6 FDT distinguishes finite computad from finite homotopy basis",
      "finite computad" in dispositions[2].strongest_scoped_result
      and "no finite homotopy basis" in dispositions[2].strongest_scoped_result)
check("G7 finite-profile and ground-orientation digests are exact",
      profile.profile_digest
      == "19be398c62c9c0a86cfdef6b66f943533aa86515206d97de45d3317c8ea04e4d"
      and ground.certificate_digest
      == "b154a3152fab754c2a41d4ff80c741e27a3faf963adcbe8cba44aba05a290cfa")
check("G8 controls, role, and globular digests are exact",
      controls.controls_digest
      == "dccb422c6c70624dc49aeb88a6aff82eece0e37b50fcd31e1f4457508f1b1fcf"
      and role.audit_digest
      == "b546301ab9129f38593fff9bc3e98314cb6a6924f2a80417eb65428faef8a1a6"
      and globular.gap_digest
      == "270a5182e8e064db7a234f79b26e356231622a5d9f05958cb71d16375c955f80")
check("G9 all three disposition digests are exact",
      tuple(row.disposition_digest for row in dispositions)
      == ("0c14c6622d7bc11a99a9cbe1445144cf2830e7d9ca7a1814d601988aa40b28ad",
          "65e3a205b3b68632cdc1d6770e404b41f61bb742a7a495f7213ad77a80da95cc",
          "76d8324f7201fcb7fb6b876fe5ea7305f2ec03c66fb611eab3b569a9efbc88b6"))
check("G10 the complete Work-106 report digest is exact",
      report.report_digest
      == "564b2f33badffe5e7cd027ccbbc6e00aa19de9fa436f3e95d9679036ef8cfca8")


section("H. Fully resealed adversarial mutations")

check("H1 resealing cannot attach a filler to the exact ground peak",
      not reseal_peak(replace(peak, filler_digest="0" * 64)).verifies(total))
check("H2 resealing cannot remove the inverse-closed peak census",
      not reseal_ground(replace(
          ground, full_inverse_closed_peaks=()
      )).verifies())
check("H3 resealing cannot claim scoped coherence fillers",
      not reseal_ground(replace(
          ground, coherence_fillers_supplied=True
      )).verifies())
check("H4 resealing cannot transfer the ground theorem globally",
      not reseal_ground(replace(
          ground, global_transfer=True
      )).verifies())
check("H5 resealing cannot transfer an Audit-4 conclusion across versions",
      not reseal_controls(replace(
          controls, conclusion_transferred=True
      )).verifies())
check("H6 resealing cannot invent an ancestry filler",
      not reseal_controls(replace(
          controls, filler_digests=("0" * 64,)
      )).verifies())
check("H7 resealing cannot erase exact finite computadicity",
      not reseal_profile(replace(
          profile, finite_computad=False
      )).verifies())
check("H8 resealing cannot infer finite convergence from the registry",
      not reseal_profile(replace(
          profile, finite_convergence_proved=True
      )).verifies())
check("H9 resealing cannot mark the unfilled HH family satisfied",
      not reseal_family(replace(
          families[1], disposition=vc.PremiseDisposition.SATISFIED
      )).verifies(ground, controls))
check("H10 resealing cannot assign a filler without evidence",
      not reseal_family(replace(
          families[1], filler_count=1
      )).verifies(ground, controls))
check("H11 resealing cannot alter a formal pair count",
      not reseal_family(replace(
          families[5], schema_pair_count=63
      )).verifies(ground, controls))
check("H12 resealing cannot select an unsupported full vertical orientation",
      not reseal_role(replace(
          role, full_vertical_orientation_selected=True
      )).verifies())
check("H13 resealing cannot promote full convergence",
      not reseal_role(replace(
          role, full_convergence_established=True
      )).verifies())
check("H14 resealing cannot promote complete critical fillers",
      not reseal_role(replace(
          role, complete_family_fillers=True
      )).verifies())
check("H15 resealing cannot apply the incomplete globular adapter",
      not reseal_globular(replace(
          globular, applicable=True
      )).verifies())
check("H16 resealing cannot add a positive proof to an OPEN row",
      not reseal_disposition(replace(
          dispositions[0], positive_proof_digest="0" * 64
      )).verifies(profile, ground, role, families, globular))
check("H17 resealing cannot erase all blockers from an OPEN row",
      not reseal_disposition(replace(
          dispositions[1], blockers=()
      )).verifies(profile, ground, role, families, globular))
check("H18 resealing cannot promote the report to FDT",
      not reseal_report(replace(
          report, fdt_claim=True
      )).verifies())


section("I. Exact predecessor artifacts")

check("I1 the exp120 gate remains byte-exact",
      hashlib.sha256((ROOT / "experiments/exp120_versioned_kernel_paths.py")
                     .read_bytes()).hexdigest()
      == "e799f757545bfee50bfdcf17487473158e110d3859aae20e47853ee29e15f8c6")
check("I2 the Work-105 path report still verifies independently",
      paths.report_digest == vc.WORK105_REPORT_DIGEST and paths.verifies())


if PASS != 94:
    raise AssertionError(f"FAIL: expected exactly 94 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
