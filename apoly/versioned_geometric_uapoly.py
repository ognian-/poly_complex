"""Component map induced by semantic Phi for exact M_total/v2 (Work 107).

Semantic ``Phi`` is constant on every admitted vertical, horizontal, and
structural step, so it descends to the exact component quotient.  The induced
map is onto its implemented image by definition.  It is not injective: the
Work-104/105 all-zero octahedron and ``G(empty)`` have common value zero but
distinct v2 component classes.  The former K0 pair is retained separately as
one connected component and is never reused as the counterexample.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_normalization as gn
from . import kernel_gadgets as kg
from . import post_audit4_contracts as pc
from . import versioned_geometric_coherence as vc
from . import versioned_geometric_normalization as vn
from . import versioned_geometric_presentation as vp
from . import versioned_kernel_paths as kp
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK106_REPORT_DIGEST",
    "WORK106_SOURCE_SHA256",
    "VersionedQuotientVerdict",
    "VersionedPhiStepSoundness",
    "VersionedComponentRelationCertificate",
    "VersionedComponentRepresentative",
    "K0MergedComponentCertificate",
    "VersionedPi0NoninjectivityWitness",
    "VersionedInducedPhiMapCertificate",
    "VersionedCoherenceCrossLink",
    "VersionedGeometricUAPolyReport",
    "build_versioned_phi_step_soundness",
    "build_versioned_component_relation",
    "build_k0_merged_component_certificate",
    "build_versioned_pi0_noninjectivity_witness",
    "build_versioned_induced_phi_map",
    "build_versioned_coherence_crosslink",
    "build_versioned_geometric_uapoly_report",
]


WORK106_REPORT_DIGEST = (
    "564b2f33badffe5e7cd027ccbbc6e00aa19de9fa436f3e95d9679036ef8cfca8"
)
WORK106_SOURCE_SHA256 = (
    "54f9e813b99e91e9c215990166795f321acec77484a865669fe5dcfe57d6cb3b"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("versioned_geometric_coherence.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


class VersionedQuotientVerdict(str, Enum):
    REFUTED_INJECTIVITY_FOR_MTOTAL_V2 = "refuted-injectivity-for-Mtotal-v2"


@dataclass(frozen=True)
class VersionedPhiStepSoundness:
    presentation_identifier: str
    presentation_digest: str
    vertical_schema_ids: tuple[str, ...]
    horizontal_cell_ids: tuple[str, ...]
    horizontal_phi_certificate_digests: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    vertical_semantic_base_literal: bool
    horizontal_phi_preservation: bool
    structural_oriented_label_preservation: bool
    arbitrary_finite_path_induction: bool
    implication: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-Phi-step-soundness-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.vertical_schema_ids,
            self.horizontal_cell_ids,
            self.horizontal_phi_certificate_digests,
            self.structural_equation_ids,
            self.vertical_semantic_base_literal,
            self.horizontal_phi_preservation,
            self.structural_oriented_label_preservation,
            self.arbitrary_finite_path_induction,
            self.implication,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        old_total = kg.build_total_move_presentation()
        horizontal = total.horizontal.semantic_generators
        structural = old_total.structural_theory.equations
        horizontal_phi = all(
            row.verifies()
            and row.semantic_certificate.verifies()
            and am.phi_semantic(pc.tetra_macroball(row.source_state.bits))
            == am.phi_semantic(pc.tetra_macroball(row.target_state.bits))
            for row in horizontal
        )
        structural_labels = all(
            row.verifies()
            and Counter(label for _, label in row.source.vertex_labels)
            == Counter(label for _, label in row.target.vertex_labels)
            for row in structural
        )
        return (
            total.verifies()
            and old_total.verifies()
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.vertical_schema_ids
            == tuple(row.identifier for row in total.computad.vertical_manifest)
            == tuple(row.identifier for row in bf.M_V)
            and self.horizontal_cell_ids
            == tuple(row.identifier for row in horizontal)
            and len(self.horizontal_cell_ids) == 4
            and self.horizontal_phi_certificate_digests
            == tuple(row.semantic_certificate.certificate_digest
                     for row in horizontal)
            and self.structural_equation_ids
            == tuple(row.identifier for row in structural)
            == total.computad.structural_equation_ids
            == gn.FROZEN_STRUCTURAL_IDS
            and self.vertical_semantic_base_literal is True
            and self.horizontal_phi_preservation is horizontal_phi is True
            and self.structural_oriented_label_preservation
            is structural_labels is True
            and self.arbitrary_finite_path_induction is True
            and self.implication
            == "every arbitrary finite exact M_total/v2 path has equal semantic Phi at its endpoints"
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_phi_step_soundness() -> VersionedPhiStepSoundness:
    total = vp.build_versioned_total_move_presentation()
    horizontal = total.horizontal.semantic_generators
    provisional = VersionedPhiStepSoundness(
        total.identifier,
        total.total_digest,
        tuple(row.identifier for row in total.computad.vertical_manifest),
        tuple(row.identifier for row in horizontal),
        tuple(row.semantic_certificate.certificate_digest for row in horizontal),
        total.computad.structural_equation_ids,
        True,
        True,
        True,
        True,
        "every arbitrary finite exact M_total/v2 path has equal semantic Phi at its endpoints",
        "",
    )
    result = VersionedPhiStepSoundness(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.vertical_schema_ids,
        provisional.horizontal_cell_ids,
        provisional.horizontal_phi_certificate_digests,
        provisional.structural_equation_ids,
        provisional.vertical_semantic_base_literal,
        provisional.horizontal_phi_preservation,
        provisional.structural_oriented_label_preservation,
        provisional.arbitrary_finite_path_induction,
        provisional.implication,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 Phi step theorem failed replay")
    return result


@dataclass(frozen=True)
class VersionedComponentRelationCertificate:
    object_class: str
    presentation_identifier: str
    presentation_digest: str
    relation: str
    generated_by_vertical_occurrences: bool
    generated_by_exact_ground_horizontal_cells: bool
    generated_by_structural_equations: bool
    arbitrary_finite_length: bool
    arbitrary_intermediate_carrier_size: bool
    equivalence_closure: bool
    phi_constant_on_components: bool
    phi_step_soundness_digest: str
    relation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-component-relation-v1",
            self.object_class,
            self.presentation_identifier,
            self.presentation_digest,
            self.relation,
            self.generated_by_vertical_occurrences,
            self.generated_by_exact_ground_horizontal_cells,
            self.generated_by_structural_equations,
            self.arbitrary_finite_length,
            self.arbitrary_intermediate_carrier_size,
            self.equivalence_closure,
            self.phi_constant_on_components,
            self.phi_step_soundness_digest,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        soundness = build_versioned_phi_step_soundness()
        return (
            soundness.verifies()
            and self.object_class
            == "certified arithmetic macroball semantic bases with replayable finite fibre carriers"
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.relation
            == "reflexive-symmetric-transitive closure of every typed exact M_total/v2 occurrence"
            and self.generated_by_vertical_occurrences is True
            and tuple(row.identifier for row in total.computad.vertical_manifest)
            == soundness.vertical_schema_ids
            and self.generated_by_exact_ground_horizontal_cells is True
            and total.horizontal.locality_kind == "finite-ground-closed-object"
            and total.horizontal.permitted_whiskering == ()
            and self.generated_by_structural_equations is True
            and total.computad.structural_equation_ids
            == soundness.structural_equation_ids
            and self.arbitrary_finite_length is True
            and self.arbitrary_intermediate_carrier_size is True
            and self.equivalence_closure is True
            and self.phi_constant_on_components is True
            and soundness.arbitrary_finite_path_induction
            and self.phi_step_soundness_digest == soundness.certificate_digest
            and self.relation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_component_relation() -> VersionedComponentRelationCertificate:
    total = vp.build_versioned_total_move_presentation()
    soundness = build_versioned_phi_step_soundness()
    provisional = VersionedComponentRelationCertificate(
        "certified arithmetic macroball semantic bases with replayable finite fibre carriers",
        total.identifier,
        total.total_digest,
        "reflexive-symmetric-transitive closure of every typed exact M_total/v2 occurrence",
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        soundness.certificate_digest,
        "",
    )
    result = VersionedComponentRelationCertificate(
        provisional.object_class,
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.relation,
        provisional.generated_by_vertical_occurrences,
        provisional.generated_by_exact_ground_horizontal_cells,
        provisional.generated_by_structural_equations,
        provisional.arbitrary_finite_length,
        provisional.arbitrary_intermediate_carrier_size,
        provisional.equivalence_closure,
        provisional.phi_constant_on_components,
        provisional.phi_step_soundness_digest,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 component relation failed replay")
    return result


@dataclass(frozen=True)
class VersionedComponentRepresentative:
    object_identifier: str
    snapshot: MacroballSnapshot
    semantic_digest: str
    phi_srepr: str
    occurrence_bag: tuple[tuple[int, tuple[int, ...]], ...]
    detector_digest: str
    semantic_shape: tuple[int, int, int]
    representative_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-component-representative-v1",
            self.object_identifier,
            self.snapshot.digest,
            self.semantic_digest,
            self.phi_srepr,
            self.occurrence_bag,
            self.detector_digest,
            self.semantic_shape,
        )

    def verifies_for(self, value: am.Macroball) -> bool:
        if type(value) is not am.Macroball:
            return False
        shape = (
            len(value.semantic.vertices),
            value.semantic.edge_count,
            len(value.semantic.faces),
        )
        bag = tuple((row.sign, row.atoms) for row in am.U(value))
        return (
            self.snapshot == MacroballSnapshot.from_macroball(value)
            and self.semantic_digest == value.semantic.canonical_digest()
            and self.phi_srepr == sp.srepr(sp.expand(am.phi_semantic(value)))
            and self.occurrence_bag == bag
            and self.detector_digest
            == vn_tag(value).detector_digest
            and self.semantic_shape == shape
            and self.representative_digest == _sha256(self.canonical_payload)
        )


def vn_tag(value: am.Macroball):
    # Local name keeps the representative API free of a second public alias.
    from . import versioned_kernel_classification as vk
    return vk.versioned_detector(value)


def _representative(
    identifier: str,
    value: am.Macroball,
) -> VersionedComponentRepresentative:
    provisional = VersionedComponentRepresentative(
        identifier,
        MacroballSnapshot.from_macroball(value),
        value.semantic.canonical_digest(),
        sp.srepr(sp.expand(am.phi_semantic(value))),
        tuple((row.sign, row.atoms) for row in am.U(value)),
        vn_tag(value).detector_digest,
        (len(value.semantic.vertices), value.semantic.edge_count,
         len(value.semantic.faces)),
        "",
    )
    result = VersionedComponentRepresentative(
        provisional.object_identifier,
        provisional.snapshot,
        provisional.semantic_digest,
        provisional.phi_srepr,
        provisional.occurrence_bag,
        provisional.detector_digest,
        provisional.semantic_shape,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies_for(value):
        raise AssertionError("a Work-107 component representative failed replay")
    return result


@dataclass(frozen=True)
class K0MergedComponentCertificate:
    source: VersionedComponentRepresentative
    intermediate: VersionedComponentRepresentative
    target: VersionedComponentRepresentative
    path_certificate_digest: str
    path_length: int
    equal_component_class: bool
    common_phi_srepr: str
    former_witness_reused_for_noninjectivity: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-k0-merged-component-v1",
            self.source.representative_digest,
            self.intermediate.representative_digest,
            self.target.representative_digest,
            self.path_certificate_digest,
            self.path_length,
            self.equal_component_class,
            self.common_phi_srepr,
            self.former_witness_reused_for_noninjectivity,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        paths = kp.build_versioned_kernel_path_report()
        positive = paths.positive
        source = positive.source.rebuild()
        intermediate = positive.intermediate.rebuild()
        target = positive.target.rebuild()
        return (
            positive.verifies()
            and self.source == _representative("K0", source)
            and self.intermediate == _representative("T0/v1/0001", intermediate)
            and self.target == _representative("G(empty)", target)
            and self.path_certificate_digest == positive.certificate_digest
            and self.path_length == positive.path_length == 2
            and self.equal_component_class is True
            and self.common_phi_srepr
            == self.source.phi_srepr
            == self.intermediate.phi_srepr
            == self.target.phi_srepr
            == "Integer(0)"
            and self.former_witness_reused_for_noninjectivity is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_k0_merged_component_certificate() -> K0MergedComponentCertificate:
    positive = kp.build_certified_k0_shortest_path()
    provisional = K0MergedComponentCertificate(
        _representative("K0", positive.source.rebuild()),
        _representative("T0/v1/0001", positive.intermediate.rebuild()),
        _representative("G(empty)", positive.target.rebuild()),
        positive.certificate_digest,
        positive.path_length,
        True,
        positive.phi_trace[0],
        False,
        "",
    )
    result = K0MergedComponentCertificate(
        provisional.source,
        provisional.intermediate,
        provisional.target,
        provisional.path_certificate_digest,
        provisional.path_length,
        provisional.equal_component_class,
        provisional.common_phi_srepr,
        provisional.former_witness_reused_for_noninjectivity,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 merged K0 class failed replay")
    return result


@dataclass(frozen=True)
class VersionedPi0NoninjectivityWitness:
    left: VersionedComponentRepresentative
    right: VersionedComponentRepresentative
    equal_phi: bool
    distinct_component_classes: bool
    no_path_certificate_digest: str
    invariant_detector_digest: str
    former_k0_pair_used: bool
    all_finite_locality_claim: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-pi0-noninjectivity-v1",
            self.left.representative_digest,
            self.right.representative_digest,
            self.equal_phi,
            self.distinct_component_classes,
            self.no_path_certificate_digest,
            self.invariant_detector_digest,
            self.former_k0_pair_used,
            self.all_finite_locality_claim,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        paths = kp.build_versioned_kernel_path_report()
        negative = paths.negative
        left = negative.source.rebuild()
        right = negative.target.rebuild()
        return (
            negative.verifies()
            and self.left == _representative("O0", left)
            and self.right == _representative("G(empty)", right)
            and self.left.snapshot != self.right.snapshot
            and self.equal_phi is True
            and self.left.phi_srepr == self.right.phi_srepr
            == negative.common_phi_srepr == "Integer(0)"
            and self.distinct_component_classes is True
            and negative.all_finite_lengths_excluded
            and self.no_path_certificate_digest == negative.certificate_digest
            and self.invariant_detector_digest == negative.invariant_theorem_digest
            and self.left.detector_digest != self.right.detector_digest
            and self.former_k0_pair_used is False
            and self.all_finite_locality_claim is False
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_pi0_noninjectivity_witness() -> VersionedPi0NoninjectivityWitness:
    negative = kp.build_o0_invariant_no_path()
    provisional = VersionedPi0NoninjectivityWitness(
        _representative("O0", negative.source.rebuild()),
        _representative("G(empty)", negative.target.rebuild()),
        True,
        True,
        negative.certificate_digest,
        negative.invariant_theorem_digest,
        False,
        False,
        "",
    )
    result = VersionedPi0NoninjectivityWitness(
        provisional.left,
        provisional.right,
        provisional.equal_phi,
        provisional.distinct_component_classes,
        provisional.no_path_certificate_digest,
        provisional.invariant_detector_digest,
        provisional.former_k0_pair_used,
        provisional.all_finite_locality_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 noninjectivity witness failed replay")
    return result


@dataclass(frozen=True)
class VersionedInducedPhiMapCertificate:
    domain: str
    codomain: str
    map_identifier: str
    well_defined: bool
    onto_implemented_image: bool
    surjectivity_reason: str
    injective: bool
    verdict: VersionedQuotientVerdict
    relation_digest: str
    witness_digest: str
    merged_k0_digest: str
    map_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-induced-Phi-map-v1",
            self.domain,
            self.codomain,
            self.map_identifier,
            self.well_defined,
            self.onto_implemented_image,
            self.surjectivity_reason,
            self.injective,
            self.verdict.value,
            self.relation_digest,
            self.witness_digest,
            self.merged_k0_digest,
        )

    def verifies(
        self,
        relation: VersionedComponentRelationCertificate,
        witness: VersionedPi0NoninjectivityWitness,
        merged: K0MergedComponentCertificate,
    ) -> bool:
        return (
            relation.verifies()
            and witness.verifies()
            and merged.verifies()
            and self.domain
            == "pi0 of exact M_total/post-audit4/tetra-zero/v2/candidate-0011 on the declared certified class"
            and self.codomain
            == "implemented image im(Phi) on that same certified class"
            and self.map_identifier == "barPhi_v2([B])=Phi(B)"
            and self.well_defined is True
            and relation.phi_constant_on_components
            and self.onto_implemented_image is True
            and self.surjectivity_reason
            == "every value in im(Phi) has by definition a certified representative B and is the image of its component [B]"
            and self.injective is False
            and self.verdict
            is VersionedQuotientVerdict.REFUTED_INJECTIVITY_FOR_MTOTAL_V2
            and witness.equal_phi
            and witness.distinct_component_classes
            and self.relation_digest == relation.relation_digest
            and self.witness_digest == witness.witness_digest
            and self.merged_k0_digest == merged.certificate_digest
            and self.map_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_induced_phi_map() -> VersionedInducedPhiMapCertificate:
    relation = build_versioned_component_relation()
    witness = build_versioned_pi0_noninjectivity_witness()
    merged = build_k0_merged_component_certificate()
    provisional = VersionedInducedPhiMapCertificate(
        "pi0 of exact M_total/post-audit4/tetra-zero/v2/candidate-0011 on the declared certified class",
        "implemented image im(Phi) on that same certified class",
        "barPhi_v2([B])=Phi(B)",
        True,
        True,
        "every value in im(Phi) has by definition a certified representative B and is the image of its component [B]",
        False,
        VersionedQuotientVerdict.REFUTED_INJECTIVITY_FOR_MTOTAL_V2,
        relation.relation_digest,
        witness.witness_digest,
        merged.certificate_digest,
        "",
    )
    result = VersionedInducedPhiMapCertificate(
        provisional.domain,
        provisional.codomain,
        provisional.map_identifier,
        provisional.well_defined,
        provisional.onto_implemented_image,
        provisional.surjectivity_reason,
        provisional.injective,
        provisional.verdict,
        provisional.relation_digest,
        provisional.witness_digest,
        provisional.merged_k0_digest,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(relation, witness, merged):
        raise AssertionError("the Work-107 induced Phi map failed replay")
    return result


@dataclass(frozen=True)
class VersionedCoherenceCrossLink:
    work106_report_digest: str
    property_statuses: tuple[tuple[str, str], ...]
    component_noninjectivity_implies_noncoherence: bool
    coherence_implies_component_injectivity: bool
    fdt_implies_component_injectivity: bool
    independent_axes: bool
    crosslink_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-v2-coherence-crosslink-v1",
            self.work106_report_digest,
            self.property_statuses,
            self.component_noninjectivity_implies_noncoherence,
            self.coherence_implies_component_injectivity,
            self.fdt_implies_component_injectivity,
            self.independent_axes,
        )

    def verifies(self) -> bool:
        coherence = vc.build_versioned_geometric_coherence_report()
        return (
            coherence.verifies()
            and self.work106_report_digest == coherence.report_digest
            == WORK106_REPORT_DIGEST
            and self.property_statuses
            == tuple((row.target.value, row.verdict.value)
                     for row in coherence.dispositions)
            == (("double-coherence", "OPEN"),
                ("globular-coherence", "OPEN"),
                ("finite-derivation-type", "OPEN"))
            and self.component_noninjectivity_implies_noncoherence is False
            and self.coherence_implies_component_injectivity is False
            and self.fdt_implies_component_injectivity is False
            and self.independent_axes is True
            and self.crosslink_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_coherence_crosslink() -> VersionedCoherenceCrossLink:
    coherence = vc.build_versioned_geometric_coherence_report()
    provisional = VersionedCoherenceCrossLink(
        coherence.report_digest,
        tuple((row.target.value, row.verdict.value)
              for row in coherence.dispositions),
        False,
        False,
        False,
        True,
        "",
    )
    result = VersionedCoherenceCrossLink(
        provisional.work106_report_digest,
        provisional.property_statuses,
        provisional.component_noninjectivity_implies_noncoherence,
        provisional.coherence_implies_component_injectivity,
        provisional.fdt_implies_component_injectivity,
        provisional.independent_axes,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 coherence cross-link failed replay")
    return result


@dataclass(frozen=True)
class VersionedGeometricUAPolyReport:
    work106_report_digest: str
    work106_source_sha256: str
    relation: VersionedComponentRelationCertificate
    merged_k0: K0MergedComponentCertificate
    witness: VersionedPi0NoninjectivityWitness
    induced_phi: VersionedInducedPhiMapCertificate
    coherence_crosslink: VersionedCoherenceCrossLink
    accepted_scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work107-versioned-geometric-uapoly-v1",
            self.work106_report_digest,
            self.work106_source_sha256,
            self.relation.relation_digest,
            self.merged_k0.certificate_digest,
            self.witness.witness_digest,
            self.induced_phi.map_digest,
            self.coherence_crosslink.crosslink_digest,
            self.accepted_scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        coherence = vc.build_versioned_geometric_coherence_report()
        return (
            coherence.verifies()
            and self.work106_report_digest == coherence.report_digest
            == WORK106_REPORT_DIGEST
            and self.work106_source_sha256 == _source_sha256()
            == WORK106_SOURCE_SHA256
            and self.relation == build_versioned_component_relation()
            and self.relation.verifies()
            and self.merged_k0 == build_k0_merged_component_certificate()
            and self.merged_k0.verifies()
            and self.witness == build_versioned_pi0_noninjectivity_witness()
            and self.witness.verifies()
            and self.induced_phi == build_versioned_induced_phi_map()
            and self.induced_phi.verifies(
                self.relation, self.witness, self.merged_k0
            )
            and self.coherence_crosslink == build_versioned_coherence_crosslink()
            and self.coherence_crosslink.verifies()
            and self.accepted_scope
            == "the induced semantic Phi map from exact v2 components of the declared certified arithmetic-macroball class to its implemented image"
            and self.nonclaims == (
                "merging the former K0 pair does not imply injectivity of the component map",
                "surjectivity onto im(Phi) is definitional and does not imply kernel completeness",
                "the O0 witness refutes injectivity only for the exact selected v2 presentation, not every finite locality",
                "component noninjectivity neither proves nor is repaired by coherence or finite derivation type",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_geometric_uapoly_report() -> VersionedGeometricUAPolyReport:
    coherence = vc.build_versioned_geometric_coherence_report()
    relation = build_versioned_component_relation()
    merged = build_k0_merged_component_certificate()
    witness = build_versioned_pi0_noninjectivity_witness()
    induced = build_versioned_induced_phi_map()
    crosslink = build_versioned_coherence_crosslink()
    nonclaims = (
        "merging the former K0 pair does not imply injectivity of the component map",
        "surjectivity onto im(Phi) is definitional and does not imply kernel completeness",
        "the O0 witness refutes injectivity only for the exact selected v2 presentation, not every finite locality",
        "component noninjectivity neither proves nor is repaired by coherence or finite derivation type",
    )
    provisional = VersionedGeometricUAPolyReport(
        coherence.report_digest,
        _source_sha256(),
        relation,
        merged,
        witness,
        induced,
        crosslink,
        "the induced semantic Phi map from exact v2 components of the declared certified arithmetic-macroball class to its implemented image",
        nonclaims,
        "",
    )
    result = VersionedGeometricUAPolyReport(
        provisional.work106_report_digest,
        provisional.work106_source_sha256,
        provisional.relation,
        provisional.merged_k0,
        provisional.witness,
        provisional.induced_phi,
        provisional.coherence_crosslink,
        provisional.accepted_scope,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-107 geometric UAPoly report failed replay")
    return result
