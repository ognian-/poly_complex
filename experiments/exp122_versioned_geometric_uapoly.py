#!/usr/bin/env python3
"""Work-107 gate for the exact v2 component map induced by Phi."""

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
from apoly import kernel_gadgets as kg  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import versioned_geometric_coherence as vc  # noqa: E402
from apoly import versioned_geometric_normalization as vn  # noqa: E402
from apoly import versioned_geometric_presentation as vp  # noqa: E402
from apoly import versioned_geometric_uapoly as vu  # noqa: E402
from apoly import versioned_kernel_paths as kp  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp122 accepts no arguments")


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


def reseal_soundness(value: vu.VersionedPhiStepSoundness):
    return replace(value, certificate_digest=vu._sha256(value.canonical_payload))


def reseal_relation(value: vu.VersionedComponentRelationCertificate):
    return replace(value, relation_digest=vu._sha256(value.canonical_payload))


def reseal_representative(value: vu.VersionedComponentRepresentative):
    return replace(value,
                   representative_digest=vu._sha256(value.canonical_payload))


def reseal_merged(value: vu.K0MergedComponentCertificate):
    return replace(value, certificate_digest=vu._sha256(value.canonical_payload))


def reseal_witness(value: vu.VersionedPi0NoninjectivityWitness):
    return replace(value, witness_digest=vu._sha256(value.canonical_payload))


def reseal_map(value: vu.VersionedInducedPhiMapCertificate):
    return replace(value, map_digest=vu._sha256(value.canonical_payload))


def reseal_crosslink(value: vu.VersionedCoherenceCrossLink):
    return replace(value, crosslink_digest=vu._sha256(value.canonical_payload))


def reseal_report(value: vu.VersionedGeometricUAPolyReport):
    return replace(value, report_digest=vu._sha256(value.canonical_payload))


print("Experiment 122 -- Work-107 versioned geometric UAPoly")

report = vu.build_versioned_geometric_uapoly_report()
soundness = vu.build_versioned_phi_step_soundness()
relation = report.relation
merged = report.merged_k0
witness = report.witness
induced = report.induced_phi
crosslink = report.coherence_crosslink
coherence = vc.build_versioned_geometric_coherence_report()
paths = kp.build_versioned_kernel_path_report()
total = vp.build_versioned_total_move_presentation()


section("A. Exact versioned component-map boundary")

check("A1 the complete Work-107 report verifies", report.verifies())
check("A2 the Work-106 report boundary is exact",
      report.work106_report_digest == coherence.report_digest
      == vu.WORK106_REPORT_DIGEST)
check("A3 the Work-106 production source remains byte-exact",
      report.work106_source_sha256 == vu.WORK106_SOURCE_SHA256
      == hashlib.sha256((ROOT / "apoly/versioned_geometric_coherence.py")
                        .read_bytes()).hexdigest())
check("A4 the component relation binds the exact selected v2 digest",
      relation.presentation_identifier == vp.SELECTED_PRESENTATION_IDENTIFIER
      and relation.presentation_digest == total.total_digest)
check("A5 the former K0 pair and replacement witness are distinct records",
      merged.source.object_identifier == "K0"
      and witness.left.object_identifier == "O0")
check("A6 the induced-map verdict is exact",
      induced.verdict
      is vu.VersionedQuotientVerdict.REFUTED_INJECTIVITY_FOR_MTOTAL_V2)
check("A7 the accepted scope names only the declared certified class and v2 map",
      report.accepted_scope.startswith("the induced semantic Phi map")
      and "exact v2 components" in report.accepted_scope)
check("A8 the nonclaims reject merge, surjectivity, locality, and coherence shortcuts",
      all(fragment in row for fragment, row in zip(
          ("does not imply injectivity", "does not imply kernel completeness",
           "not every finite locality", "neither proves nor is repaired"),
          report.nonclaims)))


section("B. Stepwise semantic Phi soundness")

check("B1 the complete step-soundness certificate verifies", soundness.verifies())
check("B2 all four exact vertical schemas are named",
      soundness.vertical_schema_ids == tuple(row.identifier for row in bf.M_V))
check("B3 all four horizontal cells and their semantic certificates are named",
      soundness.horizontal_cell_ids
      == tuple(row.identifier for row in total.horizontal.semantic_generators)
      and soundness.horizontal_phi_certificate_digests
      == tuple(row.semantic_certificate.certificate_digest
               for row in total.horizontal.semantic_generators))
check("B4 every horizontal semantic certificate independently verifies",
      all(row.semantic_certificate.verifies()
          for row in total.horizontal.semantic_generators))
check("B5 every horizontal endpoint pair independently has equal Phi zero",
      all(am.phi_semantic(pc.tetra_macroball(row.source_state.bits))
          == am.phi_semantic(pc.tetra_macroball(row.target_state.bits)) == 0
          for row in total.horizontal.semantic_generators))
old_total = kg.build_total_move_presentation()
check("B6 both exact structural identifiers are retained",
      soundness.structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS)
check("B7 every structural isomorphism independently preserves its polynomial",
      all(row.verifies() and row.source.polynomial == row.target.polynomial
          for row in old_total.structural_theory.equations))
vertical_carrier = bf.canonical_fibre_carrier(vn.all_zero_octa_macroball())
vertical_step = bf.vertical_occurrence(
    vertical_carrier.current,
    bf.VerticalMoveKind.ONE_FOUR,
    vertical_carrier.current.oriented_tetrahedra[0],
)
check("B8 an actual carrier-changing vertical occurrence retains one fibre base",
      vertical_step.verifies()
      and vertical_step.source.base == vertical_step.target.base)
check("B9 that vertical occurrence independently retains semantic Phi",
      vertical_step.source.base.semantic_phi_srepr
      == vertical_step.target.base.semantic_phi_srepr == "Integer(0)")
check("B10 all three step-family preservation fields are positive",
      soundness.vertical_semantic_base_literal
      and soundness.horizontal_phi_preservation
      and soundness.structural_oriented_label_preservation)
check("B11 arbitrary finite-path induction is explicit",
      soundness.arbitrary_finite_path_induction)
check("B12 the exact step-soundness digest is frozen",
      soundness.certificate_digest
      == "d67f15d73dcb30affb2b14ab2c2232326661b498c15e919d9a3fbb0e3e62b085")


section("C. Exact component relation")

check("C1 the component-relation certificate verifies", relation.verifies())
check("C2 its domain retains replayable certified fibres",
      relation.object_class
      == "certified arithmetic macroball semantic bases with replayable finite fibre carriers")
check("C3 its presentation identifier and digest are version-exact",
      relation.presentation_identifier == total.identifier
      and relation.presentation_digest == total.total_digest)
check("C4 the relation is the exact equivalence closure of typed occurrences",
      relation.relation.startswith("reflexive-symmetric-transitive closure"))
check("C5 vertical, horizontal, and structural generators all enter the closure",
      relation.generated_by_vertical_occurrences
      and relation.generated_by_exact_ground_horizontal_cells
      and relation.generated_by_structural_equations)
check("C6 path length is arbitrary finite", relation.arbitrary_finite_length)
check("C7 intermediate certified carriers have arbitrary size",
      relation.arbitrary_intermediate_carrier_size)
check("C8 the relation is explicitly an equivalence closure",
      relation.equivalence_closure)
check("C9 Phi constancy is bound to exact step soundness",
      relation.phi_constant_on_components
      and relation.phi_step_soundness_digest == soundness.certificate_digest)
check("C10 the exact relation digest is frozen",
      relation.relation_digest
      == "953fbf0299252c7fe748d0a5de4b005e402def8af2de9552c0a1dbe0d3f7872d")


section("D. Former K0 witness is one merged class")

check("D1 the merged-K0 certificate verifies", merged.verifies())
check("D2 all three exact representatives independently replay",
      merged.source.verifies_for(merged.source.snapshot.rebuild())
      and merged.intermediate.verifies_for(merged.intermediate.snapshot.rebuild())
      and merged.target.verifies_for(merged.target.snapshot.rebuild()))
check("D3 the reconstructed label words are exactly 0000,0001,0011",
      tuple(tuple(int(vertex.label.kind is am.LabelKind.ONE)
                  for vertex in representative.snapshot.rebuild().semantic.vertices)
            for representative in (merged.source, merged.intermediate, merged.target))
      == ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1)))
check("D4 endpoints are exact K0 and G(empty)",
      merged.source.snapshot.rebuild() == gn.all_zero_tetra_macroball()
      and merged.target.snapshot.rebuild() == am.G(()))
check("D5 the exact Work-105 positive path is retained",
      merged.path_certificate_digest == paths.positive.certificate_digest)
check("D6 the merged path has exact length two", merged.path_length == 2)
check("D7 K0 and G(empty) are explicitly one component class",
      merged.equal_component_class)
check("D8 all three component representatives have common Phi zero",
      merged.common_phi_srepr == "Integer(0)"
      and len({row.phi_srepr
               for row in (merged.source, merged.intermediate, merged.target)}) == 1)
check("D9 all three selected ground representatives have one detector value",
      len({row.detector_digest
           for row in (merged.source, merged.intermediate, merged.target)}) == 1)
check("D10 distinct endpoint snapshots may nevertheless be connected",
      merged.source.snapshot != merged.target.snapshot
      and merged.equal_component_class)
check("D11 the former witness is explicitly not reused for noninjectivity",
      merged.former_witness_reused_for_noninjectivity is False)
check("D12 the exact merged-class digest is frozen",
      merged.certificate_digest
      == "808add9b459dff9d2ced1c5fc4a3b5d80f5953734cbcb74b78576b988b61d208")


section("E. Direct O0/G(empty) noninjectivity witness")

check("E1 the replacement noninjectivity witness verifies", witness.verifies())
check("E2 both exact representatives independently replay",
      witness.left.verifies_for(witness.left.snapshot.rebuild())
      and witness.right.verifies_for(witness.right.snapshot.rebuild()))
check("E3 its endpoints are exact O0 and G(empty)",
      witness.left.snapshot.rebuild() == vn.all_zero_octa_macroball()
      and witness.right.snapshot.rebuild() == am.G(()))
check("E4 its semantic endpoint shapes are exact",
      witness.left.semantic_shape == (6, 12, 8)
      and witness.right.semantic_shape == (4, 6, 4))
check("E5 endpoint snapshots are genuinely distinct",
      witness.left.snapshot != witness.right.snapshot)
check("E6 endpoint Phi values are common exact zero",
      witness.equal_phi
      and witness.left.phi_srepr == witness.right.phi_srepr == "Integer(0)")
check("E7 endpoint occurrence bags are both empty",
      witness.left.occurrence_bag == witness.right.occurrence_bag == ())
check("E8 the exact detector values differ",
      witness.left.detector_digest != witness.right.detector_digest)
check("E9 the v2 component classes are distinct",
      witness.distinct_component_classes)
check("E10 the exact Work-105 no-path certificate is retained",
      witness.no_path_certificate_digest == paths.negative.certificate_digest)
check("E11 the exact arbitrary-path invariant is retained",
      witness.invariant_detector_digest == paths.negative.invariant_theorem_digest)
check("E12 neither the old K0 pair nor all finite locality is claimed",
      witness.former_k0_pair_used is False
      and witness.all_finite_locality_claim is False)
check("E13 the exact witness digest is frozen",
      witness.witness_digest
      == "96753c62ce220e0eb4aa12f955be296cf569d0e69ba0e215563663e3aa093eca")


section("F. Induced semantic map")

check("F1 the induced-map certificate verifies",
      induced.verifies(relation, witness, merged))
check("F2 its exact domain and codomain remain differently typed",
      induced.domain.startswith("pi0 of exact M_total")
      and induced.codomain.startswith("implemented image im(Phi)"))
check("F3 the map formula is exact", induced.map_identifier == "barPhi_v2([B])=Phi(B)")
check("F4 component Phi is well defined", induced.well_defined)
check("F5 the map is onto its implemented image", induced.onto_implemented_image)
check("F6 surjectivity is explicitly definitional",
      induced.surjectivity_reason.startswith("every value in im(Phi) has by definition"))
check("F7 injectivity is directly false", induced.injective is False)
check("F8 the selected verdict is v2-specific",
      induced.verdict
      is vu.VersionedQuotientVerdict.REFUTED_INJECTIVITY_FOR_MTOTAL_V2)
check("F9 relation, witness, and merged-class dependencies are exact",
      (induced.relation_digest, induced.witness_digest, induced.merged_k0_digest)
      == (relation.relation_digest, witness.witness_digest,
          merged.certificate_digest))
check("F10 O0 and G(empty) directly refute injectivity",
      witness.distinct_component_classes and witness.equal_phi)
check("F11 the exact induced-map digest is frozen",
      induced.map_digest
      == "f58db640521cfd09c61cc5c9f9f1c1a8a43274b24f9c9de53fbbdfe59ff02e29")


section("G. Coherence independence and aggregate digests")

check("G1 the Work-106 coherence cross-link verifies", crosslink.verifies())
check("G2 its exact status vector remains all OPEN",
      crosslink.property_statuses
      == (("double-coherence", "OPEN"),
          ("globular-coherence", "OPEN"),
          ("finite-derivation-type", "OPEN")))
check("G3 component and coherence questions are explicitly independent axes",
      crosslink.independent_axes)
check("G4 no implication in either direction is forged",
      not crosslink.component_noninjectivity_implies_noncoherence
      and not crosslink.coherence_implies_component_injectivity
      and not crosslink.fdt_implies_component_injectivity)
check("G5 coherence OPEN statuses were not premises of direct noninjectivity",
      witness.verifies() and all(status == "OPEN" for _, status in crosslink.property_statuses))
check("G6 the soundness digest is exact",
      soundness.certificate_digest
      == "d67f15d73dcb30affb2b14ab2c2232326661b498c15e919d9a3fbb0e3e62b085")
check("G7 relation and merged-class digests are exact",
      relation.relation_digest
      == "953fbf0299252c7fe748d0a5de4b005e402def8af2de9552c0a1dbe0d3f7872d"
      and merged.certificate_digest
      == "808add9b459dff9d2ced1c5fc4a3b5d80f5953734cbcb74b78576b988b61d208")
check("G8 witness and induced-map digests are exact",
      witness.witness_digest
      == "96753c62ce220e0eb4aa12f955be296cf569d0e69ba0e215563663e3aa093eca"
      and induced.map_digest
      == "f58db640521cfd09c61cc5c9f9f1c1a8a43274b24f9c9de53fbbdfe59ff02e29")
check("G9 the coherence cross-link digest is exact",
      crosslink.crosslink_digest
      == "da3b9ab51feca0f56c6931b0f9087a34c67920842cfdd1eabeaab9f717b79194")
check("G10 the complete Work-107 report digest is exact",
      report.report_digest
      == "9d13a884cadb707d40ad8648694364231e5d532fde846888d12bb560494235e1")


section("H. Fully resealed adversarial mutations")

check("H1 resealing cannot disable vertical Phi preservation",
      not reseal_soundness(replace(
          soundness, vertical_semantic_base_literal=False
      )).verifies())
check("H2 resealing cannot disable horizontal Phi preservation",
      not reseal_soundness(replace(
          soundness, horizontal_phi_preservation=False
      )).verifies())
check("H3 resealing cannot disable structural Phi preservation",
      not reseal_soundness(replace(
          soundness, structural_oriented_label_preservation=False
      )).verifies())
check("H4 resealing cannot remove arbitrary-path induction",
      not reseal_soundness(replace(
          soundness, arbitrary_finite_path_induction=False
      )).verifies())
check("H5 resealing cannot make Phi nonconstant on declared components",
      not reseal_relation(replace(
          relation, phi_constant_on_components=False
      )).verifies())
check("H6 resealing cannot omit horizontal generators from the relation",
      not reseal_relation(replace(
          relation, generated_by_exact_ground_horizontal_cells=False
      )).verifies())
check("H7 resealing cannot restrict the relation to bounded path length",
      not reseal_relation(replace(
          relation, arbitrary_finite_length=False
      )).verifies())
check("H8 resealing cannot alter a representative Phi value",
      not reseal_representative(replace(
          witness.left, phi_srepr="Integer(1)"
      )).verifies_for(witness.left.snapshot.rebuild()))
check("H9 resealing cannot alter a representative detector value",
      not reseal_representative(replace(
          witness.left, detector_digest="0" * 64
      )).verifies_for(witness.left.snapshot.rebuild()))
check("H10 resealing cannot shorten the merged K0 path",
      not reseal_merged(replace(
          merged, path_length=1
      )).verifies())
check("H11 resealing cannot split the proved merged K0 class",
      not reseal_merged(replace(
          merged, equal_component_class=False
      )).verifies())
check("H12 resealing cannot reuse K0 as the new witness",
      not reseal_merged(replace(
          merged, former_witness_reused_for_noninjectivity=True
      )).verifies())
check("H13 resealing cannot remove equal Phi from the decisive witness",
      not reseal_witness(replace(
          witness, equal_phi=False
      )).verifies())
check("H14 resealing cannot identify the decisive component classes",
      not reseal_witness(replace(
          witness, distinct_component_classes=False
      )).verifies())
check("H15 resealing cannot replace O0 by the target representative",
      not reseal_witness(replace(
          witness, left=witness.right
      )).verifies())
check("H16 resealing cannot claim that the former K0 pair was used",
      not reseal_witness(replace(
          witness, former_k0_pair_used=True
      )).verifies())
check("H17 resealing cannot broaden the witness to every finite locality",
      not reseal_witness(replace(
          witness, all_finite_locality_claim=True
      )).verifies())
check("H18 resealing cannot make the induced map ill-defined",
      not reseal_map(replace(
          induced, well_defined=False
      )).verifies(relation, witness, merged))
check("H19 resealing cannot erase definitional surjectivity",
      not reseal_map(replace(
          induced, onto_implemented_image=False
      )).verifies(relation, witness, merged))
check("H20 resealing cannot promote injectivity",
      not reseal_map(replace(
          induced, injective=True
      )).verifies(relation, witness, merged))
check("H21 resealing cannot replace the exact surjectivity argument",
      not reseal_map(replace(
          induced, surjectivity_reason="surjective therefore injective"
      )).verifies(relation, witness, merged))
check("H22 resealing cannot infer noncoherence from noninjectivity",
      not reseal_crosslink(replace(
          crosslink, component_noninjectivity_implies_noncoherence=True
      )).verifies())
check("H23 resealing cannot remove the exact locality nonclaim",
      not reseal_report(replace(
          report, nonclaims=report.nonclaims[:2] + report.nonclaims[3:]
      )).verifies())


section("I. Exact predecessor artifacts")

check("I1 the exp121 gate remains byte-exact",
      hashlib.sha256((ROOT / "experiments/exp121_versioned_geometric_coherence.py")
                     .read_bytes()).hexdigest()
      == "a90c1656380c1f2e89fcc1eb691878ffc6f992bc447b65d6b6afc68f57d64ea2")
check("I2 the Work-106 coherence report still verifies independently",
      coherence.report_digest == vu.WORK106_REPORT_DIGEST and coherence.verifies())


if PASS != 101:
    raise AssertionError(f"FAIL: expected exactly 101 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
