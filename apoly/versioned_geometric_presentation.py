"""Selected versioned move presentation and exact endpoint path (Work 102).

The old ``M_total/Work85/v1`` remains frozen.  This module constructs a new
finite presentation for the Work-101 selected mask ``0x0011``.  Its two
reversible ground families become four directed horizontal cells, each bound
to the exact Work-100 semantic and certified-carrier certificates.  The
frozen Work-82 vertical schema manifest and Work-85 structural equation IDs
are retained as inputs under a fresh digest guard.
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
from . import minimal_generator_search as mg
from . import post_audit4_contracts as pc
from . import tetra_generator_validation as tv
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK101_REPORT_DIGEST",
    "WORK101_SOURCE_SHA256",
    "SELECTED_MASK",
    "SELECTED_PRESENTATION_IDENTIFIER",
    "HorizontalDirection",
    "DirectedSemanticGenerator",
    "DirectedCertifiedLift",
    "VersionedHorizontalPresentation",
    "FiniteVersionedComputad",
    "VersionedPresentationGuard",
    "VersionedTotalMovePresentation",
    "VersionedEndpointPath",
    "VersionedPresentationReport",
    "build_versioned_horizontal_presentation",
    "build_versioned_total_move_presentation",
    "build_versioned_endpoint_path",
    "build_versioned_presentation_report",
]


WORK101_REPORT_DIGEST = (
    "10cb5387f80680224cf6df2e7b081dd2d9acce03c934b259d6a0d08ee8671425"
)
WORK101_SOURCE_SHA256 = (
    "742b010a2728f1911ec03b720a0a976db4d6536241c65d0ac0f6e1b55803f4f0"
)
SELECTED_MASK = 0x0011
SELECTED_PRESENTATION_IDENTIFIER = (
    "M_total/post-audit4/tetra-zero/v2/candidate-0011"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("minimal_generator_search.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _state_lookup() -> dict[str, pc.BinaryTetraState]:
    return {
        row.identifier: row for row in pc.build_candidate_universe().states
    }


def _generator_lookup() -> dict[str, pc.GroundHorizontalGenerator]:
    return {
        row.identifier: row for row in pc.build_candidate_universe().generators
    }


def _disposition_lookup() -> dict[str, tv.GeneratorValidationDisposition]:
    return {
        row.generator_identifier: row
        for row in tv.build_atomic_generator_validation().dispositions
    }


class HorizontalDirection(str, Enum):
    FORWARD = "forward"
    REVERSE = "reverse"


@dataclass(frozen=True)
class DirectedSemanticGenerator:
    identifier: str
    family_identifier: str
    direction: HorizontalDirection
    source_state: pc.BinaryTetraState
    target_state: pc.BinaryTetraState
    semantic_certificate: tv.PhiPreservationCertificate
    inverse_identifier: str
    generator_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.family_identifier,
            self.direction.value,
            self.source_state.canonical_payload,
            self.target_state.canonical_payload,
            self.semantic_certificate.certificate_digest,
            self.inverse_identifier,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        generator = _generator_lookup().get(self.family_identifier)
        disposition = _disposition_lookup().get(self.family_identifier)
        if generator is None or disposition is None:
            return False
        states = _state_lookup()
        if self.direction is HorizontalDirection.FORWARD:
            expected_source = states[generator.lower_state_identifier]
            expected_target = states[generator.upper_state_identifier]
            suffix = "forward"
            inverse_suffix = "reverse"
        elif self.direction is HorizontalDirection.REVERSE:
            expected_source = states[generator.upper_state_identifier]
            expected_target = states[generator.lower_state_identifier]
            suffix = "reverse"
            inverse_suffix = "forward"
        else:
            return False
        prefix = f"Mh/v2/{generator.identifier}"
        return (
            generator.verifies()
            and disposition.verifies(generator)
            and self.identifier == f"{prefix}/{suffix}"
            and self.family_identifier == generator.identifier
            and self.source_state == expected_source
            and self.target_state == expected_target
            and self.source_state.verifies()
            and self.target_state.verifies()
            and self.semantic_certificate == disposition.semantic
            and self.semantic_certificate.verifies()
            and self.inverse_identifier == f"{prefix}/{inverse_suffix}"
            and self.generator_digest == _sha256(self.canonical_payload)
        )


def _build_semantic_cell(
    generator: pc.GroundHorizontalGenerator,
    disposition: tv.GeneratorValidationDisposition,
    direction: HorizontalDirection,
) -> DirectedSemanticGenerator:
    states = _state_lookup()
    if direction is HorizontalDirection.FORWARD:
        source = states[generator.lower_state_identifier]
        target = states[generator.upper_state_identifier]
        suffix, inverse = "forward", "reverse"
    elif direction is HorizontalDirection.REVERSE:
        source = states[generator.upper_state_identifier]
        target = states[generator.lower_state_identifier]
        suffix, inverse = "reverse", "forward"
    else:
        raise TypeError("a directed semantic cell needs an exact direction")
    prefix = f"Mh/v2/{generator.identifier}"
    provisional = DirectedSemanticGenerator(
        f"{prefix}/{suffix}",
        generator.identifier,
        direction,
        source,
        target,
        disposition.semantic,
        f"{prefix}/{inverse}",
        "",
    )
    result = DirectedSemanticGenerator(
        provisional.identifier,
        provisional.family_identifier,
        provisional.direction,
        provisional.source_state,
        provisional.target_state,
        provisional.semantic_certificate,
        provisional.inverse_identifier,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a versioned directed semantic generator failed replay")
    return result


@dataclass(frozen=True)
class DirectedCertifiedLift:
    identifier: str
    semantic_generator: DirectedSemanticGenerator
    carrier_certificate: tv.CertifiedCarrierIdentityLift
    source_fibre_digest: str
    target_fibre_digest: str
    common_carrier_digest: str
    inverse_identifier: str
    lift_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.semantic_generator.generator_digest,
            self.carrier_certificate.certificate_digest,
            self.source_fibre_digest,
            self.target_fibre_digest,
            self.common_carrier_digest,
            self.inverse_identifier,
        )

    @property
    def source_fibre(self) -> bf.CertifiedFibreCarrier:
        if self.semantic_generator.direction is HorizontalDirection.FORWARD:
            return self.carrier_certificate.source
        return self.carrier_certificate.target

    @property
    def target_fibre(self) -> bf.CertifiedFibreCarrier:
        if self.semantic_generator.direction is HorizontalDirection.FORWARD:
            return self.carrier_certificate.target
        return self.carrier_certificate.source

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        semantic = self.semantic_generator
        if not semantic.verifies():
            return False
        disposition = _disposition_lookup().get(semantic.family_identifier)
        if disposition is None:
            return False
        return (
            disposition.verifies(_generator_lookup()[semantic.family_identifier])
            and self.identifier == f"lift/{semantic.identifier}"
            and self.carrier_certificate == disposition.carrier
            and self.carrier_certificate.verifies(semantic.semantic_certificate)
            and self.source_fibre.verifies()
            and self.target_fibre.verifies()
            and self.source_fibre_digest == self.source_fibre.current.digest
            and self.target_fibre_digest == self.target_fibre.current.digest
            and self.source_fibre.carrier == self.target_fibre.carrier
            and self.common_carrier_digest
            == self.carrier_certificate.common_carrier_digest
            == self.source_fibre.carrier.digest
            == self.target_fibre.carrier.digest
            and self.inverse_identifier == f"lift/{semantic.inverse_identifier}"
            and self.lift_digest == _sha256(self.canonical_payload)
        )


def _build_lift_cell(
    semantic: DirectedSemanticGenerator,
    disposition: tv.GeneratorValidationDisposition,
) -> DirectedCertifiedLift:
    certificate = disposition.carrier
    source = (
        certificate.source
        if semantic.direction is HorizontalDirection.FORWARD
        else certificate.target
    )
    target = (
        certificate.target
        if semantic.direction is HorizontalDirection.FORWARD
        else certificate.source
    )
    provisional = DirectedCertifiedLift(
        f"lift/{semantic.identifier}",
        semantic,
        certificate,
        source.current.digest,
        target.current.digest,
        certificate.common_carrier_digest,
        f"lift/{semantic.inverse_identifier}",
        "",
    )
    result = DirectedCertifiedLift(
        provisional.identifier,
        provisional.semantic_generator,
        provisional.carrier_certificate,
        provisional.source_fibre_digest,
        provisional.target_fibre_digest,
        provisional.common_carrier_digest,
        provisional.inverse_identifier,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a versioned directed certified lift failed replay")
    return result


@dataclass(frozen=True)
class VersionedHorizontalPresentation:
    identifier: str
    work101_report_digest: str
    selected_candidate: pc.CandidatePresentation
    selected_dispositions: tuple[tv.GeneratorValidationDisposition, ...]
    semantic_generators: tuple[DirectedSemanticGenerator, ...]
    certified_lifts: tuple[DirectedCertifiedLift, ...]
    ground_object_identifiers: tuple[str, ...]
    locality_kind: str
    permitted_whiskering: tuple[str, ...]
    family_count: int
    directed_generator_count: int
    presentation_digest: str
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work102-versioned-Mh-v2",
            self.identifier,
            self.work101_report_digest,
            self.selected_candidate.canonical_payload,
            tuple(row.disposition_digest for row in self.selected_dispositions),
            tuple(row.generator_digest for row in self.semantic_generators),
            tuple(row.lift_digest for row in self.certified_lifts),
            self.ground_object_identifiers,
            self.locality_kind,
            self.permitted_whiskering,
            self.family_count,
            self.directed_generator_count,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        try:
            search = mg.build_minimal_generator_search()
            universe = pc.build_candidate_universe()
            atomic = tv.build_atomic_generator_validation()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        candidate = pc.candidate_from_mask(SELECTED_MASK, universe)
        disposition_map = {
            row.generator_identifier: row for row in atomic.dispositions
        }
        expected_dispositions = tuple(
            disposition_map[identifier] for identifier in candidate.generator_identifiers
        )
        expected_semantic = tuple(
            _build_semantic_cell(generator, disposition_map[generator.identifier], direction)
            for generator in universe.generators
            if generator.identifier in set(candidate.generator_identifiers)
            for direction in (HorizontalDirection.FORWARD, HorizontalDirection.REVERSE)
        )
        expected_lifts = tuple(
            _build_lift_cell(semantic, disposition_map[semantic.family_identifier])
            for semantic in expected_semantic
        )
        inverse_map = {row.identifier: row.inverse_identifier for row in self.semantic_generators}
        return (
            search.report_digest == WORK101_REPORT_DIGEST
            and search.selected_for_work102.mask == SELECTED_MASK
            and self.identifier
            == "M_h/post-audit4/tetra-zero/v2/candidate-0011"
            and self.work101_report_digest == search.report_digest
            == WORK101_REPORT_DIGEST
            and self.selected_candidate == candidate == search.selected_for_work102
            and self.selected_dispositions == expected_dispositions
            and all(row.verifies(_generator_lookup()[row.generator_identifier])
                    for row in self.selected_dispositions)
            and self.semantic_generators == expected_semantic
            and all(row.verifies() for row in self.semantic_generators)
            and self.certified_lifts == expected_lifts
            and all(row.verifies() for row in self.certified_lifts)
            and len(inverse_map) == 4
            and all(inverse_map.get(inverse) == identifier
                    for identifier, inverse in inverse_map.items())
            and tuple(row.semantic_generator.identifier for row in self.certified_lifts)
            == tuple(row.identifier for row in self.semantic_generators)
            and self.ground_object_identifiers
            == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011")
            and self.locality_kind == "finite-ground-closed-object"
            and self.permitted_whiskering == ()
            and self.family_count == 2
            and self.directed_generator_count == 4
            and self.nonclaims == (
                "ground horizontal cells have no variable-context whiskering or schema closure",
                "the selected family repairs only its exact three-object tetrahedral subgraph",
                "admission into M_h/v2 does not mutate or retroactively populate Work-85 M_h",
            )
            and self.presentation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_horizontal_presentation() -> VersionedHorizontalPresentation:
    search = mg.build_minimal_generator_search()
    universe = pc.build_candidate_universe()
    atomic = tv.build_atomic_generator_validation()
    candidate = search.selected_for_work102
    disposition_map = {
        row.generator_identifier: row for row in atomic.dispositions
    }
    dispositions = tuple(
        disposition_map[identifier] for identifier in candidate.generator_identifiers
    )
    semantic = tuple(
        _build_semantic_cell(generator, disposition_map[generator.identifier], direction)
        for generator in universe.generators
        if generator.identifier in set(candidate.generator_identifiers)
        for direction in (HorizontalDirection.FORWARD, HorizontalDirection.REVERSE)
    )
    lifts = tuple(
        _build_lift_cell(row, disposition_map[row.family_identifier]) for row in semantic
    )
    nonclaims = (
        "ground horizontal cells have no variable-context whiskering or schema closure",
        "the selected family repairs only its exact three-object tetrahedral subgraph",
        "admission into M_h/v2 does not mutate or retroactively populate Work-85 M_h",
    )
    provisional = VersionedHorizontalPresentation(
        "M_h/post-audit4/tetra-zero/v2/candidate-0011",
        search.report_digest,
        candidate,
        dispositions,
        semantic,
        lifts,
        ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011"),
        "finite-ground-closed-object",
        (),
        len(dispositions),
        len(semantic),
        "",
        nonclaims,
    )
    result = VersionedHorizontalPresentation(
        provisional.identifier,
        provisional.work101_report_digest,
        provisional.selected_candidate,
        provisional.selected_dispositions,
        provisional.semantic_generators,
        provisional.certified_lifts,
        provisional.ground_object_identifiers,
        provisional.locality_kind,
        provisional.permitted_whiskering,
        provisional.family_count,
        provisional.directed_generator_count,
        _sha256(provisional.canonical_payload),
        provisional.nonclaims,
    )
    if not result.verifies():
        raise AssertionError("the Work-102 horizontal presentation failed replay")
    return result


@dataclass(frozen=True)
class FiniteVersionedComputad:
    identifier: str
    horizontal_presentation_digest: str
    vertical_manifest: tuple[bf.VerticalSchema, ...]
    vertical_manifest_digest: str
    horizontal_directed_generator_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    ground_horizontal_object_ids: tuple[str, ...]
    label_generators: tuple[str, ...]
    context_generators: tuple[str, ...]
    whiskering_generators: tuple[str, ...]
    finite_index_derivation: tuple[str, ...]
    vertical_schema_count: int
    horizontal_family_count: int
    horizontal_directed_count: int
    structural_equation_count: int
    finite_computad: bool
    computad_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.horizontal_presentation_digest,
            tuple(row.identifier for row in self.vertical_manifest),
            self.vertical_manifest_digest,
            self.horizontal_directed_generator_ids,
            self.structural_equation_ids,
            self.ground_horizontal_object_ids,
            self.label_generators,
            self.context_generators,
            self.whiskering_generators,
            self.finite_index_derivation,
            self.vertical_schema_count,
            self.horizontal_family_count,
            self.horizontal_directed_count,
            self.structural_equation_count,
            self.finite_computad,
        )

    @lru_cache(maxsize=None)
    def verifies(self, horizontal: VersionedHorizontalPresentation) -> bool:
        return (
            type(horizontal) is VersionedHorizontalPresentation
            and horizontal.verifies()
            and self.identifier
            == "G(M_v.Work82,M_h.post-audit4.v2,E_geom.Work85)/v2"
            and self.horizontal_presentation_digest == horizontal.presentation_digest
            and self.vertical_manifest == bf.M_V
            and all(type(row) is bf.VerticalSchema for row in self.vertical_manifest)
            and tuple(row.kind.inverse for row in self.vertical_manifest)
            == (self.vertical_manifest[1].kind, self.vertical_manifest[0].kind,
                self.vertical_manifest[3].kind, self.vertical_manifest[2].kind)
            and self.vertical_manifest_digest == bf.M_V_DIGEST
            and self.horizontal_directed_generator_ids
            == tuple(row.identifier for row in horizontal.semantic_generators)
            and self.structural_equation_ids == gn.FROZEN_STRUCTURAL_IDS
            and self.ground_horizontal_object_ids == horizontal.ground_object_identifiers
            and self.label_generators == ("constant:0", "constant:1")
            and self.context_generators == ()
            and self.whiskering_generators == ("identity-whisker",)
            and self.finite_index_derivation == (
                "four vertical schema generators are the exact Work-82 M_V manifest",
                "four directed horizontal generators are the two selected inverse-closed Work-100 ground families",
                "two structural equations are the frozen Work-85 label-preserving reindexing registry",
                "ground horizontal cells admit only identity whiskering and no context metavariable",
            )
            and self.vertical_schema_count == len(bf.M_V) == 4
            and self.horizontal_family_count == horizontal.family_count == 2
            and self.horizontal_directed_count == horizontal.directed_generator_count == 4
            and self.structural_equation_count == len(gn.FROZEN_STRUCTURAL_IDS) == 2
            and self.finite_computad is True
            and self.computad_digest == _sha256(self.canonical_payload)
        )


def _build_computad(
    horizontal: VersionedHorizontalPresentation,
) -> FiniteVersionedComputad:
    provisional = FiniteVersionedComputad(
        "G(M_v.Work82,M_h.post-audit4.v2,E_geom.Work85)/v2",
        horizontal.presentation_digest,
        bf.M_V,
        bf.M_V_DIGEST,
        tuple(row.identifier for row in horizontal.semantic_generators),
        gn.FROZEN_STRUCTURAL_IDS,
        horizontal.ground_object_identifiers,
        ("constant:0", "constant:1"),
        (),
        ("identity-whisker",),
        (
            "four vertical schema generators are the exact Work-82 M_V manifest",
            "four directed horizontal generators are the two selected inverse-closed Work-100 ground families",
            "two structural equations are the frozen Work-85 label-preserving reindexing registry",
            "ground horizontal cells admit only identity whiskering and no context metavariable",
        ),
        4,
        2,
        4,
        2,
        True,
        "",
    )
    result = FiniteVersionedComputad(
        provisional.identifier,
        provisional.horizontal_presentation_digest,
        provisional.vertical_manifest,
        provisional.vertical_manifest_digest,
        provisional.horizontal_directed_generator_ids,
        provisional.structural_equation_ids,
        provisional.ground_horizontal_object_ids,
        provisional.label_generators,
        provisional.context_generators,
        provisional.whiskering_generators,
        provisional.finite_index_derivation,
        provisional.vertical_schema_count,
        provisional.horizontal_family_count,
        provisional.horizontal_directed_count,
        provisional.structural_equation_count,
        provisional.finite_computad,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(horizontal):
        raise AssertionError("the Work-102 finite computad failed replay")
    return result


@dataclass(frozen=True)
class VersionedPresentationGuard:
    predecessor_identifier: str
    predecessor_digest: str
    accepted_identifier: str
    accepted_digest: str

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.predecessor_identifier == pc.AUDIT4_PRESENTATION
            and self.predecessor_digest == gn.FROZEN_WORK85_TOTAL_DIGEST
            and self.accepted_identifier == SELECTED_PRESENTATION_IDENTIFIER
            and type(self.accepted_digest) is str
            and len(self.accepted_digest) == 64
            and self.accepted_digest != self.predecessor_digest
        )

    def accepts(self, identifier: str, digest: str) -> bool:
        return (
            type(identifier) is str
            and type(digest) is str
            and identifier == self.accepted_identifier
            and digest == self.accepted_digest
        )

    def rejects_predecessor(self) -> bool:
        return not self.accepts(self.predecessor_identifier, self.predecessor_digest)


@dataclass(frozen=True)
class VersionedTotalMovePresentation:
    identifier: str
    predecessor_total_digest: str
    horizontal: VersionedHorizontalPresentation
    computad: FiniteVersionedComputad
    total_digest: str
    guard: VersionedPresentationGuard
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work102-versioned-Mtotal-v2",
            self.identifier,
            self.predecessor_total_digest,
            self.horizontal.presentation_digest,
            self.computad.computad_digest,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.identifier == SELECTED_PRESENTATION_IDENTIFIER
            and self.predecessor_total_digest == gn.FROZEN_WORK85_TOTAL_DIGEST
            and self.horizontal.verifies()
            and self.computad.verifies(self.horizontal)
            and self.computad.horizontal_presentation_digest
            == self.horizontal.presentation_digest
            and self.total_digest == _sha256(self.canonical_payload)
            and self.total_digest != self.predecessor_total_digest
            and self.guard == VersionedPresentationGuard(
                pc.AUDIT4_PRESENTATION,
                self.predecessor_total_digest,
                self.identifier,
                self.total_digest,
            )
            and self.guard.verifies()
            and self.guard.accepts(self.identifier, self.total_digest)
            and self.guard.rejects_predecessor()
            and self.nonclaims == (
                "M_total/v2 extends a version namespace and does not alter M_total/Work85/v1",
                "finite computad data do not prove universal kernel generation, convergence, coherence, or FDT",
                "only the two selected ground families enter the horizontal presentation",
            )
        )


@lru_cache(maxsize=1)
def build_versioned_total_move_presentation() -> VersionedTotalMovePresentation:
    horizontal = build_versioned_horizontal_presentation()
    computad = _build_computad(horizontal)
    nonclaims = (
        "M_total/v2 extends a version namespace and does not alter M_total/Work85/v1",
        "finite computad data do not prove universal kernel generation, convergence, coherence, or FDT",
        "only the two selected ground families enter the horizontal presentation",
    )
    payload = (
        "work102-versioned-Mtotal-v2",
        SELECTED_PRESENTATION_IDENTIFIER,
        gn.FROZEN_WORK85_TOTAL_DIGEST,
        horizontal.presentation_digest,
        computad.computad_digest,
        nonclaims,
    )
    total_digest = _sha256(payload)
    result = VersionedTotalMovePresentation(
        SELECTED_PRESENTATION_IDENTIFIER,
        gn.FROZEN_WORK85_TOTAL_DIGEST,
        horizontal,
        computad,
        total_digest,
        VersionedPresentationGuard(
            pc.AUDIT4_PRESENTATION,
            gn.FROZEN_WORK85_TOTAL_DIGEST,
            SELECTED_PRESENTATION_IDENTIFIER,
            total_digest,
        ),
        nonclaims,
    )
    if not result.verifies():
        raise AssertionError("the Work-102 total move presentation failed replay")
    return result


@dataclass(frozen=True)
class VersionedEndpointPath:
    presentation_identifier: str
    presentation_digest: str
    source: MacroballSnapshot
    intermediate: MacroballSnapshot
    target: MacroballSnapshot
    directed_lifts: tuple[DirectedCertifiedLift, ...]
    state_identifiers: tuple[str, ...]
    source_phi_srepr: str
    intermediate_phi_srepr: str
    target_phi_srepr: str
    occurrence_bags: tuple[tuple[am.SignedOccurrence, ...], ...]
    constant_incidence_profile_trace: tuple[tuple[int, int, int], ...]
    requested_obligation: str
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work102-versioned-endpoint-path-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.source.digest,
            self.intermediate.digest,
            self.target.digest,
            tuple(row.lift_digest for row in self.directed_lifts),
            self.state_identifiers,
            self.source_phi_srepr,
            self.intermediate_phi_srepr,
            self.target_phi_srepr,
            tuple(tuple((row.sign, row.atoms) for row in bag) for bag in self.occurrence_bags),
            self.constant_incidence_profile_trace,
            self.requested_obligation,
        )

    @lru_cache(maxsize=None)
    def verifies(self, total: VersionedTotalMovePresentation | None = None) -> bool:
        if total is None:
            total = build_versioned_total_move_presentation()
        if type(total) is not VersionedTotalMovePresentation or not total.verifies():
            return False
        expected_cells = tuple(
            row for row in total.horizontal.certified_lifts
            if row.semantic_generator.identifier in (
                "Mh/v2/H0/v1/0000--0001/forward",
                "Mh/v2/H0/v1/0001--0011/forward",
            )
        )
        balls = (
            pc.tetra_macroball((0, 0, 0, 0)),
            pc.tetra_macroball((0, 0, 0, 1)),
            pc.tetra_macroball((0, 0, 1, 1)),
        )
        snapshots = tuple(MacroballSnapshot.from_macroball(row) for row in balls)
        phi = tuple(sp.srepr(sp.expand(am.phi_semantic(row))) for row in balls)
        bags = tuple(am.U(row) for row in balls)
        profiles = tuple(
            gn.semantic_boundary_invariant(row).constant_incidence_profile
            for row in balls
        )
        return (
            self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and (self.source, self.intermediate, self.target) == snapshots
            and self.source.rebuild() == balls[0]
            and self.intermediate.rebuild() == balls[1]
            and self.target.rebuild() == balls[2] == am.G(())
            and self.directed_lifts == expected_cells
            and len(self.directed_lifts) == 2
            and all(row.verifies() for row in self.directed_lifts)
            and self.directed_lifts[0].target_fibre
            == self.directed_lifts[1].source_fibre
            and self.state_identifiers
            == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011")
            and (self.source_phi_srepr,
                 self.intermediate_phi_srepr,
                 self.target_phi_srepr) == phi
            and phi == ("Integer(0)", "Integer(0)", "Integer(0)")
            and self.occurrence_bags == bags == ((), (), ())
            and self.constant_incidence_profile_trace == profiles
            == ((12, 0, 0), (9, 3, 0), (6, 6, 0))
            and self.requested_obligation
            == "Path_Mtotal/v2(K0,G(U(K0))) for the exact Work-86 certified endpoint K0"
            and self.path_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_endpoint_path() -> VersionedEndpointPath:
    total = build_versioned_total_move_presentation()
    cells = tuple(
        row for row in total.horizontal.certified_lifts
        if row.semantic_generator.identifier in (
            "Mh/v2/H0/v1/0000--0001/forward",
            "Mh/v2/H0/v1/0001--0011/forward",
        )
    )
    balls = (
        pc.tetra_macroball((0, 0, 0, 0)),
        pc.tetra_macroball((0, 0, 0, 1)),
        pc.tetra_macroball((0, 0, 1, 1)),
    )
    snapshots = tuple(MacroballSnapshot.from_macroball(row) for row in balls)
    phi = tuple(sp.srepr(sp.expand(am.phi_semantic(row))) for row in balls)
    bags = tuple(am.U(row) for row in balls)
    profiles = tuple(
        gn.semantic_boundary_invariant(row).constant_incidence_profile for row in balls
    )
    provisional = VersionedEndpointPath(
        total.identifier,
        total.total_digest,
        snapshots[0],
        snapshots[1],
        snapshots[2],
        cells,
        ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011"),
        phi[0],
        phi[1],
        phi[2],
        bags,
        profiles,
        "Path_Mtotal/v2(K0,G(U(K0))) for the exact Work-86 certified endpoint K0",
        "",
    )
    result = VersionedEndpointPath(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.source,
        provisional.intermediate,
        provisional.target,
        provisional.directed_lifts,
        provisional.state_identifiers,
        provisional.source_phi_srepr,
        provisional.intermediate_phi_srepr,
        provisional.target_phi_srepr,
        provisional.occurrence_bags,
        provisional.constant_incidence_profile_trace,
        provisional.requested_obligation,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(total):
        raise AssertionError("the Work-102 endpoint path failed replay")
    return result


@dataclass(frozen=True)
class VersionedPresentationReport:
    work101_report_digest: str
    work101_source_sha256: str
    total: VersionedTotalMovePresentation
    endpoint_path: VersionedEndpointPath
    old_obstruction_witness_reconnected: bool
    old_invariant_preserved_by_new_horizontal_cells: bool
    universal_normalization_proved: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work102-versioned-presentation-report-v1",
            self.work101_report_digest,
            self.work101_source_sha256,
            self.total.total_digest,
            self.endpoint_path.path_digest,
            self.old_obstruction_witness_reconnected,
            self.old_invariant_preserved_by_new_horizontal_cells,
            self.universal_normalization_proved,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        try:
            search = mg.build_minimal_generator_search()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            search.report_digest == WORK101_REPORT_DIGEST
            and search.selected_for_work102.mask == SELECTED_MASK
            and self.work101_report_digest == search.report_digest
            == WORK101_REPORT_DIGEST
            and self.work101_source_sha256 == _source_sha256()
            == WORK101_SOURCE_SHA256
            and self.total.verifies()
            and self.endpoint_path.verifies(self.total)
            and self.endpoint_path.presentation_digest == self.total.total_digest
            and self.old_obstruction_witness_reconnected is True
            and self.old_invariant_preserved_by_new_horizontal_cells is False
            and len(set(self.endpoint_path.constant_incidence_profile_trace)) == 3
            and self.universal_normalization_proved is False
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_presentation_report() -> VersionedPresentationReport:
    search = mg.build_minimal_generator_search()
    total = build_versioned_total_move_presentation()
    path = build_versioned_endpoint_path()
    provisional = VersionedPresentationReport(
        search.report_digest,
        _source_sha256(),
        total,
        path,
        True,
        False,
        False,
        "",
    )
    result = VersionedPresentationReport(
        provisional.work101_report_digest,
        provisional.work101_source_sha256,
        provisional.total,
        provisional.endpoint_path,
        provisional.old_obstruction_witness_reconnected,
        provisional.old_invariant_preserved_by_new_horizontal_cells,
        provisional.universal_normalization_proved,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-102 versioned presentation report failed replay")
    return result
