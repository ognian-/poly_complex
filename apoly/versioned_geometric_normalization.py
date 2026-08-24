"""Versioned normalization branch and replacement obstruction (Work 103).

The Work-102 presentation reconnects the old all-zero tetrahedral witness.
Universal normalization nevertheless remains false for that exact ``v2``
presentation.  An all-zero octahedral semantic sphere has empty occurrence bag
and value zero, but lies outside the exact four-vertex ground-horizontal
domain.  Vertical moves preserve its literal semantic boundary and structural
equations only reindex it, so no finite ``v2`` path can reach four-vertex
``G(empty)``.

The presentation-independent occurrence normal-form theorem is retained
separately.  It is not used as a substitute for a geometric path.
"""

from __future__ import annotations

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
from . import post_audit4_contracts as pc
from . import versioned_geometric_presentation as vp
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK102_REPORT_DIGEST",
    "WORK102_SOURCE_SHA256",
    "WORK86_SOURCE_SHA256",
    "NormalizationDisposition",
    "OccurrenceTheoremImport",
    "K0RepairCertificate",
    "GroundDomainSeparationTag",
    "VersionedNormalizationObstruction",
    "VersionedNormalizationReport",
    "all_zero_octa_macroball",
    "build_occurrence_theorem_import",
    "build_k0_repair_certificate",
    "build_versioned_normalization_obstruction",
    "build_versioned_normalization_report",
]


WORK102_REPORT_DIGEST = (
    "05ae97166ca72370b358e429a05f3a7f7f606a0373c403000c6e313e54663eae"
)
WORK102_SOURCE_SHA256 = (
    "ab281b689f158af72f943dada0db9ba8a9bf151f5a17c0787c41d51c775a5580"
)
WORK86_SOURCE_SHA256 = (
    "8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _module_sha256(name: str) -> str:
    return hashlib.sha256(Path(__file__).resolve().with_name(name).read_bytes()).hexdigest()


class NormalizationDisposition(str, Enum):
    PROVED_FOR_EXACT_K0 = "proved-for-exact-K0"
    REFUTED_FOR_MTOTAL_V2 = "refuted-for-Mtotal-v2"


def all_zero_octa_macroball() -> am.Macroball:
    """Canonical cone over an explicitly oriented all-zero octahedral sphere."""

    zero = am.AtomicLabel.zero()
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(identifier, zero) for identifier in range(6)),
        (
            am.SemanticFace(0, (0, 2, 3)),
            am.SemanticFace(1, (0, 3, 4)),
            am.SemanticFace(2, (0, 4, 5)),
            am.SemanticFace(3, (0, 5, 2)),
            am.SemanticFace(4, (1, 3, 2)),
            am.SemanticFace(5, (1, 4, 3)),
            am.SemanticFace(6, (1, 5, 4)),
            am.SemanticFace(7, (1, 2, 5)),
        ),
        "all-zero-octahedron",
    )
    result = am.canonical_macroball(sphere, am.ConeOrigin.DIRECT)
    if (
        len(sphere.vertices) != 6
        or sphere.edge_count != 12
        or len(sphere.faces) != 8
        or am.U(result) != ()
        or sp.expand(am.phi_semantic(result)) != 0
    ):
        raise AssertionError("the all-zero octahedral witness failed construction")
    return result


@dataclass(frozen=True)
class OccurrenceTheoremImport:
    work86_source_sha256: str
    rules: tuple[gn.OccurrenceRuleKind, ...]
    zero_connection: gn.OccurrenceConnectivityCertificate
    separation: gn.OccurrenceSeparationCertificate
    theorem_statement: str
    geometric_nonimplication: str
    import_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work103-occurrence-theorem-import-v1",
            self.work86_source_sha256,
            tuple(row.value for row in self.rules),
            self.zero_connection.coefficient_table.entries,
            tuple((row.kind.value, row.word_index, row.factor_index)
                  for row in self.zero_connection.connecting_path.steps),
            self.separation.left_table.entries,
            self.separation.right_table.entries,
            self.theorem_statement,
            self.geometric_nonimplication,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.work86_source_sha256
            == _module_sha256("geometric_normalization.py")
            == WORK86_SOURCE_SHA256
            and self.rules == tuple(gn.OccurrenceRuleKind)
            and self.zero_connection.verifies()
            and self.zero_connection.left.coefficient_table.entries == ()
            and self.zero_connection.right == gn.OccurrenceWord(())
            and self.separation.verifies()
            and self.separation.left_table != self.separation.right_table
            and self.theorem_statement
            == "every finite exact occurrence word normalizes by the four Work-86 occurrence rules to its coefficient-table normal word"
            and self.geometric_nonimplication
            == "occurrence connectivity does not imply connectivity in any geometric M_total presentation without certified horizontal lifts"
            and self.import_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_occurrence_theorem_import() -> OccurrenceTheoremImport:
    zero_left = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, (3, 1, 3)),
        gn.OrderedSignedOccurrence(-1, (3, 3, 1)),
    ))
    connection = gn.connect_equal_collections(zero_left, gn.OccurrenceWord(()))
    classified = gn.classify_occurrence_connectivity(
        (gn.OrderedSignedOccurrence(1, (0,)),),
        (gn.OrderedSignedOccurrence(-1, (0,)),),
    )
    if classified.separation is None:
        raise AssertionError("the Work-103 occurrence control lost its separation")
    provisional = OccurrenceTheoremImport(
        _module_sha256("geometric_normalization.py"),
        tuple(gn.OccurrenceRuleKind),
        connection,
        classified.separation,
        "every finite exact occurrence word normalizes by the four Work-86 occurrence rules to its coefficient-table normal word",
        "occurrence connectivity does not imply connectivity in any geometric M_total presentation without certified horizontal lifts",
        "",
    )
    result = OccurrenceTheoremImport(
        provisional.work86_source_sha256,
        provisional.rules,
        provisional.zero_connection,
        provisional.separation,
        provisional.theorem_statement,
        provisional.geometric_nonimplication,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-103 occurrence theorem import failed replay")
    return result


@dataclass(frozen=True)
class K0RepairCertificate:
    presentation_identifier: str
    presentation_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_u: tuple[am.SignedOccurrence, ...]
    target_u: tuple[am.SignedOccurrence, ...]
    path_digest: str
    path_length: int
    disposition: NormalizationDisposition
    old_work86_obstruction_applies_to_v2: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work103-K0-repair-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.source.digest,
            self.target.digest,
            tuple((row.sign, row.atoms) for row in self.source_u),
            tuple((row.sign, row.atoms) for row in self.target_u),
            self.path_digest,
            self.path_length,
            self.disposition.value,
            self.old_work86_obstruction_applies_to_v2,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        report = vp.build_versioned_presentation_report()
        path = report.endpoint_path
        source = gn.all_zero_tetra_macroball()
        target = am.G(am.U(source))
        return (
            report.report_digest == WORK102_REPORT_DIGEST
            and report.total.verifies()
            and path.verifies(report.total)
            and self.presentation_identifier == report.total.identifier
            and self.presentation_digest == report.total.total_digest
            and self.source == MacroballSnapshot.from_macroball(source) == path.source
            and self.target == MacroballSnapshot.from_macroball(target) == path.target
            and self.source_u == am.U(source) == ()
            and self.target_u == am.U(target) == ()
            and self.path_digest == path.path_digest
            and self.path_length == len(path.directed_lifts) == 2
            and self.disposition is NormalizationDisposition.PROVED_FOR_EXACT_K0
            and self.old_work86_obstruction_applies_to_v2 is False
            and path.constant_incidence_profile_trace[0]
            != path.constant_incidence_profile_trace[-1]
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_k0_repair_certificate() -> K0RepairCertificate:
    report = vp.build_versioned_presentation_report()
    path = report.endpoint_path
    source = gn.all_zero_tetra_macroball()
    target = am.G(am.U(source))
    provisional = K0RepairCertificate(
        report.total.identifier,
        report.total.total_digest,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        am.U(source),
        am.U(target),
        path.path_digest,
        len(path.directed_lifts),
        NormalizationDisposition.PROVED_FOR_EXACT_K0,
        False,
        "",
    )
    result = K0RepairCertificate(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.source,
        provisional.target,
        provisional.source_u,
        provisional.target_u,
        provisional.path_digest,
        provisional.path_length,
        provisional.disposition,
        provisional.old_work86_obstruction_applies_to_v2,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-103 K0 repair certificate failed replay")
    return result


@dataclass(frozen=True)
class GroundDomainSeparationTag:
    kind: str
    semantic_vertices: int
    semantic_edges: int
    semantic_faces: int
    constant_incidence_profile: tuple[int, int, int]
    ground_component_digest: str | None

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind,
            self.semantic_vertices,
            self.semantic_edges,
            self.semantic_faces,
            self.constant_incidence_profile,
            self.ground_component_digest,
        )


def _outside_tag(value: am.Macroball) -> GroundDomainSeparationTag:
    shape = gn.macroball_shape(value)
    return GroundDomainSeparationTag(
        "outside-selected-ground-horizontal-domain",
        shape.vertices,
        shape.edges,
        shape.faces,
        gn.semantic_boundary_invariant(value).constant_incidence_profile,
        None,
    )


def _ground_tag(
    value: am.Macroball,
    horizontal: vp.VersionedHorizontalPresentation,
) -> GroundDomainSeparationTag:
    shape = gn.macroball_shape(value)
    return GroundDomainSeparationTag(
        "selected-ground-horizontal-component",
        shape.vertices,
        shape.edges,
        shape.faces,
        gn.semantic_boundary_invariant(value).constant_incidence_profile,
        horizontal.presentation_digest,
    )


@dataclass(frozen=True)
class VersionedNormalizationObstruction:
    presentation_identifier: str
    presentation_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_fibre: bf.CertifiedFibreCarrier
    target_fibre: bf.CertifiedFibreCarrier
    source_u: tuple[am.SignedOccurrence, ...]
    target_u: tuple[am.SignedOccurrence, ...]
    source_phi_srepr: str
    target_phi_srepr: str
    source_shape: gn.MacroballShape
    target_shape: gn.MacroballShape
    source_tag: GroundDomainSeparationTag
    target_tag: GroundDomainSeparationTag
    horizontal_endpoint_shapes: tuple[gn.MacroballShape, ...]
    vertical_semantic_boundary_literal: bool
    structural_reindexing_preserves_shape: bool
    horizontal_domain_exact_and_ground: bool
    arbitrary_finite_path_excluded: bool
    requested_relation: str
    disposition: NormalizationDisposition
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work103-v2-normalization-obstruction-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.source.digest,
            self.target.digest,
            self.source_fibre.current.digest,
            self.target_fibre.current.digest,
            tuple((row.sign, row.atoms) for row in self.source_u),
            tuple((row.sign, row.atoms) for row in self.target_u),
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.source_shape.canonical_payload,
            self.target_shape.canonical_payload,
            self.source_tag.canonical_payload,
            self.target_tag.canonical_payload,
            tuple(row.canonical_payload for row in self.horizontal_endpoint_shapes),
            self.vertical_semantic_boundary_literal,
            self.structural_reindexing_preserves_shape,
            self.horizontal_domain_exact_and_ground,
            self.arbitrary_finite_path_excluded,
            self.requested_relation,
            self.disposition.value,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        report = vp.build_versioned_presentation_report()
        total = report.total
        source = all_zero_octa_macroball()
        target = am.G(am.U(source))
        ground_balls = tuple(
            pc_state.semantic_generator.source_state.bits
            for pc_state in total.horizontal.certified_lifts
        ) + tuple(
            pc_state.semantic_generator.target_state.bits
            for pc_state in total.horizontal.certified_lifts
        )
        unique_ground_bits = tuple(dict.fromkeys(ground_balls))
        ground_macroballs = tuple(pc.tetra_macroball(bits) for bits in unique_ground_bits)
        ground_shapes = tuple(gn.macroball_shape(row) for row in ground_macroballs)
        source_shape = gn.macroball_shape(source)
        target_shape = gn.macroball_shape(target)
        source_tag = _outside_tag(source)
        target_tag = _ground_tag(target, total.horizontal)
        try:
            source_fibre = bf.canonical_fibre_carrier(source)
            target_fibre = bf.canonical_fibre_carrier(target)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            report.verifies()
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.source == MacroballSnapshot.from_macroball(source)
            and self.target == MacroballSnapshot.from_macroball(target)
            and self.target == MacroballSnapshot.from_macroball(am.G(()))
            and self.source_fibre == source_fibre
            and self.target_fibre == target_fibre
            and self.source_fibre.verifies()
            and self.target_fibre.verifies()
            and self.source_u == am.U(source) == ()
            and self.target_u == am.U(target) == ()
            and self.source_phi_srepr
            == sp.srepr(sp.expand(am.phi_semantic(source))) == "Integer(0)"
            and self.target_phi_srepr
            == sp.srepr(sp.expand(am.phi_semantic(target))) == "Integer(0)"
            and self.source_shape == source_shape
            == gn.MacroballShape(6, 12, 8, 24, 24)
            and self.target_shape == target_shape
            == gn.MacroballShape(4, 6, 4, 12, 12)
            and self.source_tag == source_tag
            and self.target_tag == target_tag
            and self.source_tag != self.target_tag
            and self.source_tag.semantic_vertices == 6
            and self.target_tag.semantic_vertices == 4
            and self.horizontal_endpoint_shapes == ground_shapes
            and ground_shapes
            and all(row == target_shape for row in ground_shapes)
            and all(not am.oriented_isomorphic(source, row) for row in ground_macroballs)
            and self.vertical_semantic_boundary_literal is True
            and tuple(row.identifier for row in total.computad.vertical_manifest)
            == tuple(row.identifier for row in bf.M_V)
            and self.structural_reindexing_preserves_shape is True
            and total.computad.structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS
            and self.horizontal_domain_exact_and_ground is True
            and total.horizontal.locality_kind == "finite-ground-closed-object"
            and total.horizontal.permitted_whiskering == ()
            # Induction on any finite path: vertical steps retain the literal
            # six-vertex semantic boundary; structural steps retain its shape;
            # no horizontal source has six vertices.  Hence a horizontal step
            # is never enabled and the four-vertex target is unreachable.
            and self.arbitrary_finite_path_excluded is True
            and self.requested_relation
            == "Path_Mtotal/v2(B,G(U(B))) for every certified arithmetic macroball B"
            and self.disposition is NormalizationDisposition.REFUTED_FOR_MTOTAL_V2
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_normalization_obstruction() -> VersionedNormalizationObstruction:
    report = vp.build_versioned_presentation_report()
    total = report.total
    source = all_zero_octa_macroball()
    target = am.G(am.U(source))
    ground_bits = tuple(dict.fromkeys(
        tuple(row.semantic_generator.source_state.bits
              for row in total.horizontal.certified_lifts)
        + tuple(row.semantic_generator.target_state.bits
                for row in total.horizontal.certified_lifts)
    ))
    ground_shapes = tuple(
        gn.macroball_shape(pc.tetra_macroball(bits)) for bits in ground_bits
    )
    provisional = VersionedNormalizationObstruction(
        total.identifier,
        total.total_digest,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        bf.canonical_fibre_carrier(source),
        bf.canonical_fibre_carrier(target),
        am.U(source),
        am.U(target),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        gn.macroball_shape(source),
        gn.macroball_shape(target),
        _outside_tag(source),
        _ground_tag(target, total.horizontal),
        ground_shapes,
        True,
        True,
        True,
        True,
        "Path_Mtotal/v2(B,G(U(B))) for every certified arithmetic macroball B",
        NormalizationDisposition.REFUTED_FOR_MTOTAL_V2,
        "",
    )
    result = VersionedNormalizationObstruction(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.source,
        provisional.target,
        provisional.source_fibre,
        provisional.target_fibre,
        provisional.source_u,
        provisional.target_u,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.source_shape,
        provisional.target_shape,
        provisional.source_tag,
        provisional.target_tag,
        provisional.horizontal_endpoint_shapes,
        provisional.vertical_semantic_boundary_literal,
        provisional.structural_reindexing_preserves_shape,
        provisional.horizontal_domain_exact_and_ground,
        provisional.arbitrary_finite_path_excluded,
        provisional.requested_relation,
        provisional.disposition,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-103 normalization obstruction failed replay")
    return result


@dataclass(frozen=True)
class VersionedNormalizationReport:
    work102_report_digest: str
    work102_source_sha256: str
    occurrence_theorem: OccurrenceTheoremImport
    k0_repair: K0RepairCertificate
    universal_obstruction: VersionedNormalizationObstruction
    exact_k0_disposition: NormalizationDisposition
    universal_disposition: NormalizationDisposition
    same_witness_used_for_both_dispositions: bool
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work103-versioned-normalization-report-v1",
            self.work102_report_digest,
            self.work102_source_sha256,
            self.occurrence_theorem.import_digest,
            self.k0_repair.certificate_digest,
            self.universal_obstruction.witness_digest,
            self.exact_k0_disposition.value,
            self.universal_disposition.value,
            self.same_witness_used_for_both_dispositions,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        presentation = vp.build_versioned_presentation_report()
        return (
            presentation.report_digest == WORK102_REPORT_DIGEST
            and self.work102_report_digest == presentation.report_digest
            and self.work102_source_sha256
            == _module_sha256("versioned_geometric_presentation.py")
            == WORK102_SOURCE_SHA256
            and self.occurrence_theorem.verifies()
            and self.k0_repair.verifies()
            and self.universal_obstruction.verifies()
            and self.k0_repair.presentation_digest
            == self.universal_obstruction.presentation_digest
            == presentation.total.total_digest
            and self.exact_k0_disposition
            is self.k0_repair.disposition
            is NormalizationDisposition.PROVED_FOR_EXACT_K0
            and self.universal_disposition
            is self.universal_obstruction.disposition
            is NormalizationDisposition.REFUTED_FOR_MTOTAL_V2
            and self.k0_repair.source != self.universal_obstruction.source
            and self.same_witness_used_for_both_dispositions is False
            and self.nonclaims == (
                "repairing exact K0 does not prove the universally quantified normalization statement",
                "the all-zero octahedral witness refutes only the exact selected v2 presentation, not every finite local presentation",
                "occurrence normal forms do not manufacture geometric paths",
                "no convergence, coherence, FDT, complexity bound, or path uniqueness is claimed",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_normalization_report() -> VersionedNormalizationReport:
    presentation = vp.build_versioned_presentation_report()
    occurrence = build_occurrence_theorem_import()
    repair = build_k0_repair_certificate()
    obstruction = build_versioned_normalization_obstruction()
    nonclaims = (
        "repairing exact K0 does not prove the universally quantified normalization statement",
        "the all-zero octahedral witness refutes only the exact selected v2 presentation, not every finite local presentation",
        "occurrence normal forms do not manufacture geometric paths",
        "no convergence, coherence, FDT, complexity bound, or path uniqueness is claimed",
    )
    provisional = VersionedNormalizationReport(
        presentation.report_digest,
        _module_sha256("versioned_geometric_presentation.py"),
        occurrence,
        repair,
        obstruction,
        repair.disposition,
        obstruction.disposition,
        False,
        nonclaims,
        "",
    )
    result = VersionedNormalizationReport(
        provisional.work102_report_digest,
        provisional.work102_source_sha256,
        provisional.occurrence_theorem,
        provisional.k0_repair,
        provisional.universal_obstruction,
        provisional.exact_k0_disposition,
        provisional.universal_disposition,
        provisional.same_witness_used_for_both_dispositions,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-103 versioned normalization report failed replay")
    return result
