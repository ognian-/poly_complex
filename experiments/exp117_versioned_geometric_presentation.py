#!/usr/bin/env python3
"""Work-102 gate for the selected versioned geometric presentation."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import minimal_generator_search as mg  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import versioned_geometric_presentation as vp  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp117 accepts no arguments")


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


def reseal_semantic(value: vp.DirectedSemanticGenerator):
    return replace(value, generator_digest=vp._sha256(value.canonical_payload))


def reseal_lift(value: vp.DirectedCertifiedLift):
    return replace(value, lift_digest=vp._sha256(value.canonical_payload))


def reseal_horizontal(value: vp.VersionedHorizontalPresentation):
    return replace(value, presentation_digest=vp._sha256(value.canonical_payload))


def reseal_computad(value: vp.FiniteVersionedComputad):
    return replace(value, computad_digest=vp._sha256(value.canonical_payload))


def reseal_total(value: vp.VersionedTotalMovePresentation):
    digest = vp._sha256(value.canonical_payload)
    guard = vp.VersionedPresentationGuard(
        pc.AUDIT4_PRESENTATION,
        value.predecessor_total_digest,
        value.identifier,
        digest,
    )
    return replace(value, total_digest=digest, guard=guard)


def reseal_path(value: vp.VersionedEndpointPath):
    return replace(value, path_digest=vp._sha256(value.canonical_payload))


def reseal_report(value: vp.VersionedPresentationReport):
    return replace(value, report_digest=vp._sha256(value.canonical_payload))


print("Experiment 117 -- Work-102 versioned geometric presentation")

report = vp.build_versioned_presentation_report()
total = report.total
horizontal = total.horizontal
computad = total.computad
path = report.endpoint_path
search = mg.build_minimal_generator_search()


section("A. Selected branch and fresh version guard")

check("A1 the complete Work-102 report verifies", report.verifies())
check("A2 the Work-101 report and source pins remain exact",
      report.work101_report_digest == search.report_digest
      == vp.WORK101_REPORT_DIGEST
      and report.work101_source_sha256 == vp.WORK101_SOURCE_SHA256)
check("A3 the selected candidate is exactly mask 0x0011",
      horizontal.selected_candidate.mask == vp.SELECTED_MASK == 0x0011
      and horizontal.selected_candidate == search.selected_for_work102)
check("A4 the selected identifier uses the exact v2 namespace",
      total.identifier == vp.SELECTED_PRESENTATION_IDENTIFIER
      == "M_total/post-audit4/tetra-zero/v2/candidate-0011")
check("A5 the predecessor remains exact M_total/Work85/v1",
      total.guard.predecessor_identifier == pc.AUDIT4_PRESENTATION
      and total.predecessor_total_digest == gn.FROZEN_WORK85_TOTAL_DIGEST)
check("A6 the new digest is distinct from the predecessor digest",
      total.total_digest != total.predecessor_total_digest)
check("A7 the guard accepts only the new identifier/digest pair",
      total.guard.verifies()
      and total.guard.accepts(total.identifier, total.total_digest)
      and total.guard.rejects_predecessor())
check("A8 the old Work-85 horizontal family is not populated retroactively",
      gn.FROZEN_HORIZONTAL_DIGEST
      == "321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d"
      and horizontal.identifier != "M_h^sem")


section("B. Exact directed semantic presentation")

check("B1 the versioned horizontal presentation verifies", horizontal.verifies())
check("B2 exactly two reversible families and four directions are admitted",
      horizontal.family_count == 2
      and horizontal.directed_generator_count == 4
      and len(horizontal.semantic_generators) == 4)
check("B3 the selected family identifiers are exact",
      horizontal.selected_candidate.generator_identifiers == (
          "H0/v1/0000--0001", "H0/v1/0001--0011",
      ))
check("B4 every selected family retains its Work-100 disposition",
      tuple(row.generator_identifier for row in horizontal.selected_dispositions)
      == horizontal.selected_candidate.generator_identifiers
      and all(row.accepted_for_work101 for row in horizontal.selected_dispositions))
check("B5 directed cells are ordered forward/reverse by family",
      tuple(row.direction for row in horizontal.semantic_generators) == (
          vp.HorizontalDirection.FORWARD,
          vp.HorizontalDirection.REVERSE,
          vp.HorizontalDirection.FORWARD,
          vp.HorizontalDirection.REVERSE,
      ))
check("B6 every directed cell independently verifies",
      all(row.verifies() for row in horizontal.semantic_generators))
inverse = {row.identifier: row.inverse_identifier for row in horizontal.semantic_generators}
check("B7 inverse naming is mutual and total",
      len(inverse) == 4
      and all(inverse[inverse[row]] == row for row in inverse))
check("B8 the ground object registry is exactly the selected path component",
      horizontal.ground_object_identifiers
      == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011"))
check("B9 ground locality permits no variable-context whiskering",
      horizontal.locality_kind == "finite-ground-closed-object"
      and horizontal.permitted_whiskering == ())
check("B10 the complete semantic/lift vector commitment is frozen",
      hashlib.sha256(json.dumps(tuple(
          (semantic.generator_digest, lift.lift_digest)
          for semantic, lift in zip(
              horizontal.semantic_generators, horizontal.certified_lifts
          )
      ), separators=(",", ":")).encode("ascii")).hexdigest()
      == "86e082b9e25ece47680558afe269c5ed8af27b511a833ea0a2e3dcba14990f72")


section("C. Directed certified lifts")

check("C1 there is exactly one lift per directed semantic generator",
      len(horizontal.certified_lifts) == 4
      and tuple(row.semantic_generator.identifier for row in horizontal.certified_lifts)
      == tuple(row.identifier for row in horizontal.semantic_generators))
check("C2 all four directed lifts independently verify",
      all(row.verifies() for row in horizontal.certified_lifts))
check("C3 every lift retains a verified Work-100 carrier certificate",
      all(row.carrier_certificate.verifies(row.semantic_generator.semantic_certificate)
          for row in horizontal.certified_lifts))
check("C4 all lifts use the same certified carrier snapshot",
      len({row.common_carrier_digest for row in horizontal.certified_lifts}) == 1
      and horizontal.certified_lifts[0].common_carrier_digest
      == "f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70")
check("C5 forward and reverse lift endpoints swap literally",
      all(horizontal.certified_lifts[index].source_fibre
          == horizontal.certified_lifts[index + 1].target_fibre
          and horizontal.certified_lifts[index].target_fibre
          == horizontal.certified_lifts[index + 1].source_fibre
          for index in (0, 2)))
check("C6 lift inverse identifiers are mutual and total",
      all(next(other for other in horizontal.certified_lifts
               if other.identifier == row.inverse_identifier).inverse_identifier
          == row.identifier for row in horizontal.certified_lifts))
check("C7 the two forward lifts compose at exact state 0001",
      horizontal.certified_lifts[0].target_fibre
      == horizontal.certified_lifts[2].source_fibre)
check("C8 all source and target fibres remain certified",
      all(row.source_fibre.verifies() and row.target_fibre.verifies()
          for row in horizontal.certified_lifts))


section("D. Finite computad and total presentation")

check("D1 the finite versioned computad verifies", computad.verifies(horizontal))
check("D2 the vertical manifest remains the exact four Work-82 schemas",
      computad.vertical_manifest == bf.M_V
      and computad.vertical_manifest_digest == bf.M_V_DIGEST
      and computad.vertical_schema_count == 4)
check("D3 all four vertical schemas retain their exact identifiers",
      tuple(row.identifier for row in computad.vertical_manifest) == (
          "Mv/v1/dim3/1->4/interior/literal-tau/inert",
          "Mv/v1/dim3/4->1/interior/literal-tau/inert",
          "Mv/v1/dim3/2->3/interior/literal-tau/inert",
          "Mv/v1/dim3/3->2/interior/literal-tau/inert",
      ))
check("D4 the horizontal indexing has two families and four directions",
      computad.horizontal_family_count == 2
      and computad.horizontal_directed_count == 4)
check("D5 the structural registry remains the exact two Work-85 equations",
      computad.structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS
      and computad.structural_equation_count == 2)
check("D6 the ground horizontal label/context indices are exact",
      computad.label_generators == ("constant:0", "constant:1")
      and computad.context_generators == ()
      and computad.whiskering_generators == ("identity-whisker",))
check("D7 the finite-index derivation accounts for all four registries",
      len(computad.finite_index_derivation) == 4
      and computad.finite_computad)
check("D8 the complete versioned total presentation verifies", total.verifies())
check("D9 only the two selected families enter M_h/v2",
      total.nonclaims[2]
      == "only the two selected ground families enter the horizontal presentation")


section("E. Exact K0-to-G(empty) path")

check("E1 the versioned endpoint path verifies", path.verifies(total))
check("E2 the path has exact states 0000 -> 0001 -> 0011",
      path.state_identifiers
      == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011"))
check("E3 the source rebuilds exact Work-86 K0",
      path.source.rebuild() == gn.all_zero_tetra_macroball())
check("E4 the target rebuilds exact G(empty)",
      path.target.rebuild() == am.G(()))
check("E5 the path has exactly the two selected forward lifts",
      len(path.directed_lifts) == 2
      and tuple(row.semantic_generator.direction for row in path.directed_lifts)
      == (vp.HorizontalDirection.FORWARD, vp.HorizontalDirection.FORWARD))
check("E6 the two typed lift endpoints compose literally",
      path.directed_lifts[0].target_fibre
      == path.directed_lifts[1].source_fibre)
check("E7 semantic Phi remains exactly zero at every path object",
      (path.source_phi_srepr,
       path.intermediate_phi_srepr,
       path.target_phi_srepr)
      == ("Integer(0)", "Integer(0)", "Integer(0)"))
check("E8 every path object's raw occurrence bag remains empty",
      path.occurrence_bags == ((), (), ()))
check("E9 the old incidence profile changes on both horizontal steps",
      path.constant_incidence_profile_trace
      == ((12, 0, 0), (9, 3, 0), (6, 6, 0)))
check("E10 the exact former obstruction witness is reconnected",
      report.old_obstruction_witness_reconnected
      and path.requested_obligation
      == "Path_Mtotal/v2(K0,G(U(K0))) for the exact Work-86 certified endpoint K0")
check("E11 the old invariant is explicitly not preserved by new horizontal cells",
      report.old_invariant_preserved_by_new_horizontal_cells is False)
check("E12 the specific path does not promote universal normalization",
      report.universal_normalization_proved is False)


section("F. Exact digest commitments")

check("F1 the versioned horizontal digest is exact",
      horizontal.presentation_digest
      == "16dbbaf042ba42a00012aff1748994888554076aae02fe2d0d9d7d473b6d5c7c")
check("F2 the finite computad digest is exact",
      computad.computad_digest
      == "21bdf53e795749add7a2a1730c80e94d9afe56184b8f616ef090c83922e84fc1")
check("F3 the versioned M_total digest is exact",
      total.total_digest
      == "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1")
check("F4 the exact endpoint-path digest is exact",
      path.path_digest
      == "d5833105985f710717c3c24304bcb559869de84ef43bf5cb8226fb9b3e8aa52a")
check("F5 the complete Work-102 report digest is exact",
      report.report_digest
      == "05ae97166ca72370b358e429a05f3a7f7f606a0373c403000c6e313e54663eae")


section("G. Fully resealed adversarial mutations")

first_semantic = horizontal.semantic_generators[0]
wrong_state = horizontal.semantic_generators[1].source_state
check("G1 resealing cannot redirect a semantic source state",
      not reseal_semantic(replace(
          first_semantic, source_state=wrong_state
      )).verifies())
check("G2 resealing cannot break a semantic inverse name",
      not reseal_semantic(replace(
          first_semantic, inverse_identifier=first_semantic.identifier
      )).verifies())

first_lift = horizontal.certified_lifts[0]
check("G3 resealing cannot forge a lift source-fibre digest",
      not reseal_lift(replace(
          first_lift, source_fibre_digest="0" * 64
      )).verifies())
check("G4 resealing cannot bind a lift to the other family certificate",
      not reseal_lift(replace(
          first_lift,
          carrier_certificate=horizontal.certified_lifts[2].carrier_certificate,
      )).verifies())

check("G5 resealing cannot substitute the co-minimal but unselected candidate",
      not reseal_horizontal(replace(
          horizontal,
          selected_candidate=pc.candidate_from_mask(0x0082),
      )).verifies())
check("G6 resealing cannot omit a reverse semantic cell",
      not reseal_horizontal(replace(
          horizontal,
          semantic_generators=horizontal.semantic_generators[:-1],
          directed_generator_count=3,
      )).verifies())
check("G7 resealing cannot omit the corresponding certified lift",
      not reseal_horizontal(replace(
          horizontal,
          certified_lifts=horizontal.certified_lifts[:-1],
          directed_generator_count=3,
      )).verifies())

check("G8 resealing cannot remove a vertical schema",
      not reseal_computad(replace(
          computad,
          vertical_manifest=computad.vertical_manifest[:-1],
          vertical_schema_count=3,
      )).verifies(horizontal))
check("G9 resealing cannot replace the structural equation registry",
      not reseal_computad(replace(
          computad, structural_equation_ids=tuple(reversed(computad.structural_equation_ids))
      )).verifies(horizontal))
check("G10 resealing cannot deny finite indexing",
      not reseal_computad(replace(
          computad, finite_computad=False
      )).verifies(horizontal))

check("G11 resealing cannot identify the new total digest with its predecessor",
      not reseal_total(replace(
          total, predecessor_total_digest=total.total_digest
      )).verifies())
bad_guard = vp.VersionedPresentationGuard(
    total.guard.predecessor_identifier,
    total.guard.predecessor_digest,
    total.guard.predecessor_identifier,
    total.guard.predecessor_digest,
)
check("G12 a guard cannot accept the frozen predecessor as v2",
      not bad_guard.verifies())

check("G13 resealing cannot reverse the selected path steps",
      not reseal_path(replace(
          path, directed_lifts=tuple(reversed(path.directed_lifts))
      )).verifies(total))
check("G14 resealing cannot flatten the changing profile trace",
      not reseal_path(replace(
          path,
          constant_incidence_profile_trace=((12, 0, 0),) * 3,
      )).verifies(total))
check("G15 resealing cannot substitute a foreign intermediate object",
      not reseal_path(replace(
          path, intermediate=path.source
      )).verifies(total))
check("G16 resealing cannot promote universal normalization",
      not reseal_report(replace(
          report, universal_normalization_proved=True
      )).verifies())
check("G17 resealing cannot claim the old invariant survives v2",
      not reseal_report(replace(
          report, old_invariant_preserved_by_new_horizontal_cells=True
      )).verifies())


section("H. Exact predecessor boundary")

check("H1 the exact exp116 source commitment remains present",
      hashlib.sha256((ROOT / "experiments/exp116_minimal_generator_search.py")
                     .read_bytes()).hexdigest()
      == "28a2200580fae4c613a9148982ef4a60f18254b3425ee9412e1e280f6a34071e")
check("H2 the independently built Work-101 boundary still verifies",
      search.report_digest == vp.WORK101_REPORT_DIGEST
      and search.frontier.selected_mask == vp.SELECTED_MASK)


if PASS != 71:
    raise AssertionError(f"FAIL: expected exactly 71 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
