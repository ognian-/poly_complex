"""Versioned double/globular coherence and FDT dispositions (Work 106).

This module recomputes the three global obligations for the exact selected
``v2`` presentation.  Its finite computad and three-object horizontal ground
subsystem are positive scoped facts.  They do not supply a convergent role for
the complete vertical/horizontal presentation, mixed critical fillers, a
globular comparison, or a finite homotopy basis.  Double coherence, globular
coherence, and finite derivation type therefore remain independently ``OPEN``.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import boundary_fibration as bf
from . import geometric_interchange as gi
from . import geometric_normalization as gn
from . import versioned_geometric_presentation as vp
from . import versioned_kernel_paths as kp


__all__ = [
    "WORK105_REPORT_DIGEST",
    "WORK105_SOURCE_SHA256",
    "CoherenceProperty",
    "CoherenceVerdict",
    "PremiseDisposition",
    "VersionedCriticalFamily",
    "FamilyCompleteness",
    "GroundHorizontalPeak",
    "GroundHorizontalOrientationCertificate",
    "RetainedAncestryControls",
    "VersionedFiniteComputadProfile",
    "VersionedCriticalFamilyRow",
    "VersionedRoleAudit",
    "VersionedGlobularizationGap",
    "VersionedGlobalDisposition",
    "VersionedGeometricCoherenceReport",
    "build_ground_horizontal_orientation",
    "build_retained_ancestry_controls",
    "build_versioned_finite_computad_profile",
    "build_versioned_critical_family_matrix",
    "build_versioned_role_audit",
    "build_versioned_globularization_gap",
    "build_versioned_geometric_coherence_report",
]


WORK105_REPORT_DIGEST = (
    "8502c05183b1df2435f1afebbecbf0505b0a022e42f30ab423333d005687e6f0"
)
WORK105_SOURCE_SHA256 = (
    "6e9276bc408f61c1cf732124a09c0d59737486075fdc7c48f77e5b970e5a7b7b"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("versioned_kernel_paths.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CoherenceProperty(str, Enum):
    DOUBLE_COHERENCE = "double-coherence"
    GLOBULAR_COHERENCE = "globular-coherence"
    FINITE_DERIVATION_TYPE = "finite-derivation-type"


class CoherenceVerdict(str, Enum):
    OPEN = "OPEN"


class PremiseDisposition(str, Enum):
    SATISFIED = "satisfied"
    NOT_ESTABLISHED = "not-established"
    NOT_CONSTRUCTED = "not-constructed"
    INCOMPLETE = "incomplete"


class VersionedCriticalFamily(str, Enum):
    VERTICAL_VERTICAL = "vertical/vertical"
    HORIZONTAL_HORIZONTAL = "horizontal/horizontal"
    VERTICAL_HORIZONTAL = "vertical/horizontal"
    STRUCTURAL_VERTICAL = "structural/vertical"
    STRUCTURAL_HORIZONTAL = "structural/horizontal"
    PEIFFER_INTERCHANGE = "Peiffer/interchange"
    EQUATION_COHERENCE = "equation-coherence"


class FamilyCompleteness(str, Enum):
    EXACT_GROUND_REGISTRY = "exact-ground-registry"
    BOUNDED_WITNESS_ONLY = "bounded-witness-only"
    NOT_ESTABLISHED = "not-established"


def _state_identifier(bits: tuple[int, int, int, int]) -> str:
    return f"T0/v1/{''.join(str(bit) for bit in bits)}"


def _directed_cells(
    total: vp.VersionedTotalMovePresentation,
) -> tuple[vp.DirectedSemanticGenerator, ...]:
    return total.horizontal.semantic_generators


@dataclass(frozen=True)
class GroundHorizontalPeak:
    source_identifier: str
    left_cell_identifier: str
    right_cell_identifier: str
    left_target_identifier: str
    right_target_identifier: str
    left_join_identifier: str
    right_join_identifier: str
    common_join_identifier: str
    filler_digest: str | None
    peak_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-ground-horizontal-peak-v1",
            self.source_identifier,
            self.left_cell_identifier,
            self.right_cell_identifier,
            self.left_target_identifier,
            self.right_target_identifier,
            self.left_join_identifier,
            self.right_join_identifier,
            self.common_join_identifier,
            self.filler_digest,
        )

    def verifies(self, total: vp.VersionedTotalMovePresentation) -> bool:
        cells = {row.identifier: row for row in _directed_cells(total)}
        left = cells.get(self.left_cell_identifier)
        right = cells.get(self.right_cell_identifier)
        left_join = cells.get(self.left_join_identifier)
        right_join = cells.get(self.right_join_identifier)
        if None in (left, right, left_join, right_join):
            return False
        assert left is not None and right is not None
        assert left_join is not None and right_join is not None
        return (
            left.source_state == right.source_state
            and left.identifier < right.identifier
            and left.target_state != right.target_state
            and left_join.identifier == left.inverse_identifier
            and right_join.identifier == right.inverse_identifier
            and left_join.source_state == left.target_state
            and right_join.source_state == right.target_state
            and left_join.target_state == right_join.target_state
            == left.source_state
            and self.source_identifier == left.source_state.identifier
            and self.left_target_identifier == left.target_state.identifier
            and self.right_target_identifier == right.target_state.identifier
            and self.common_join_identifier == left.source_state.identifier
            and self.filler_digest is None
            and self.peak_digest == _sha256(self.canonical_payload)
        )


def _full_ground_peaks(
    total: vp.VersionedTotalMovePresentation,
) -> tuple[GroundHorizontalPeak, ...]:
    outgoing: dict[str, list[vp.DirectedSemanticGenerator]] = {}
    for cell in _directed_cells(total):
        outgoing.setdefault(cell.source_state.identifier, []).append(cell)
    rows = []
    cells = {row.identifier: row for row in _directed_cells(total)}
    for source, candidates in sorted(outgoing.items()):
        ordered = sorted(candidates, key=lambda row: row.identifier)
        for left_index, left in enumerate(ordered):
            for right in ordered[left_index + 1:]:
                if left.target_state == right.target_state:
                    continue
                provisional = GroundHorizontalPeak(
                    source,
                    left.identifier,
                    right.identifier,
                    left.target_state.identifier,
                    right.target_state.identifier,
                    left.inverse_identifier,
                    right.inverse_identifier,
                    source,
                    None,
                    "",
                )
                rows.append(GroundHorizontalPeak(
                    provisional.source_identifier,
                    provisional.left_cell_identifier,
                    provisional.right_cell_identifier,
                    provisional.left_target_identifier,
                    provisional.right_target_identifier,
                    provisional.left_join_identifier,
                    provisional.right_join_identifier,
                    provisional.common_join_identifier,
                    provisional.filler_digest,
                    _sha256(provisional.canonical_payload),
                ))
    result = tuple(rows)
    if not all(row.verifies(total) for row in result):
        raise AssertionError("the exact ground peak census failed replay")
    return result


@dataclass(frozen=True)
class GroundHorizontalOrientationCertificate:
    presentation_digest: str
    ground_object_identifiers: tuple[str, ...]
    directed_cell_identifiers: tuple[str, ...]
    inverse_pairs: tuple[tuple[str, str], ...]
    undirected_edges: tuple[tuple[str, str], ...]
    full_inverse_closed_peaks: tuple[GroundHorizontalPeak, ...]
    selected_forward_identifiers: tuple[str, ...]
    rank_name: str
    selected_rank_transitions: tuple[tuple[int, int], ...]
    selected_nontrivial_peak_count: int
    selected_normal_form_identifier: str
    maximum_selected_path_length: int
    finite_ground_termination: bool
    finite_ground_confluence: bool
    coherence_fillers_supplied: bool
    global_transfer: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-ground-horizontal-orientation-v1",
            self.presentation_digest,
            self.ground_object_identifiers,
            self.directed_cell_identifiers,
            self.inverse_pairs,
            self.undirected_edges,
            tuple(row.peak_digest for row in self.full_inverse_closed_peaks),
            self.selected_forward_identifiers,
            self.rank_name,
            self.selected_rank_transitions,
            self.selected_nontrivial_peak_count,
            self.selected_normal_form_identifier,
            self.maximum_selected_path_length,
            self.finite_ground_termination,
            self.finite_ground_confluence,
            self.coherence_fillers_supplied,
            self.global_transfer,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        cells = _directed_cells(total)
        forward = tuple(
            row for row in cells if row.direction is vp.HorizontalDirection.FORWARD
        )
        inverse_pairs = tuple(sorted(
            tuple(sorted((row.identifier, row.inverse_identifier)))
            for row in cells
        ))
        inverse_pairs = tuple(dict.fromkeys(inverse_pairs))
        edges = tuple(sorted(
            tuple(sorted((row.source_state.identifier, row.target_state.identifier)))
            for row in forward
        ))
        transitions = tuple(
            (sum(row.source_state.bits), sum(row.target_state.bits)) for row in forward
        )
        adjacency: dict[str, list[str]] = {
            identifier: [] for identifier in total.horizontal.ground_object_identifiers
        }
        for row in forward:
            adjacency[row.source_state.identifier].append(row.target_state.identifier)
        target = "T0/v1/0011"
        distances = []
        for source in adjacency:
            queue = deque([(source, 0)])
            seen = {source}
            found = None
            while queue:
                current, distance = queue.popleft()
                if current == target:
                    found = distance
                    break
                for neighbor in adjacency[current]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        queue.append((neighbor, distance + 1))
            if found is None:
                return False
            distances.append(found)
        selected_peaks = sum(
            len(rows) * (len(rows) - 1) // 2 for rows in adjacency.values()
        )
        return (
            total.verifies()
            and self.presentation_digest == total.total_digest
            and self.ground_object_identifiers
            == total.horizontal.ground_object_identifiers
            == ("T0/v1/0000", "T0/v1/0001", "T0/v1/0011")
            and self.directed_cell_identifiers
            == tuple(row.identifier for row in cells)
            and len(self.directed_cell_identifiers) == 4
            and self.inverse_pairs == inverse_pairs
            and len(self.inverse_pairs) == 2
            and self.undirected_edges == edges
            and len(self.undirected_edges) == 2
            and len(set(vertex for edge in edges for vertex in edge)) == 3
            and self.full_inverse_closed_peaks == _full_ground_peaks(total)
            and len(self.full_inverse_closed_peaks) == 1
            and self.selected_forward_identifiers
            == tuple(row.identifier for row in forward)
            and len(self.selected_forward_identifiers) == 2
            and self.rank_name == "number of one-labelled semantic vertices"
            and self.selected_rank_transitions == transitions == ((0, 1), (1, 2))
            and self.selected_nontrivial_peak_count == selected_peaks == 0
            and self.selected_normal_form_identifier == target
            and self.maximum_selected_path_length == max(distances) == 2
            and self.finite_ground_termination is True
            and self.finite_ground_confluence is True
            and self.coherence_fillers_supplied is False
            and self.global_transfer is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_ground_horizontal_orientation() -> GroundHorizontalOrientationCertificate:
    total = vp.build_versioned_total_move_presentation()
    cells = _directed_cells(total)
    forward = tuple(
        row for row in cells if row.direction is vp.HorizontalDirection.FORWARD
    )
    pairs = tuple(sorted(
        tuple(sorted((row.identifier, row.inverse_identifier))) for row in cells
    ))
    pairs = tuple(dict.fromkeys(pairs))
    edges = tuple(sorted(
        tuple(sorted((row.source_state.identifier, row.target_state.identifier)))
        for row in forward
    ))
    provisional = GroundHorizontalOrientationCertificate(
        total.total_digest,
        total.horizontal.ground_object_identifiers,
        tuple(row.identifier for row in cells),
        pairs,
        edges,
        _full_ground_peaks(total),
        tuple(row.identifier for row in forward),
        "number of one-labelled semantic vertices",
        tuple((sum(row.source_state.bits), sum(row.target_state.bits))
              for row in forward),
        0,
        "T0/v1/0011",
        2,
        True,
        True,
        False,
        False,
        "",
    )
    result = GroundHorizontalOrientationCertificate(
        provisional.presentation_digest,
        provisional.ground_object_identifiers,
        provisional.directed_cell_identifiers,
        provisional.inverse_pairs,
        provisional.undirected_edges,
        provisional.full_inverse_closed_peaks,
        provisional.selected_forward_identifiers,
        provisional.rank_name,
        provisional.selected_rank_transitions,
        provisional.selected_nontrivial_peak_count,
        provisional.selected_normal_form_identifier,
        provisional.maximum_selected_path_length,
        provisional.finite_ground_termination,
        provisional.finite_ground_confluence,
        provisional.coherence_fillers_supplied,
        provisional.global_transfer,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 horizontal orientation failed replay")
    return result


@dataclass(frozen=True)
class RetainedAncestryControls:
    audit4_presentation_digest: str
    audit4_atlas_digest: str
    v2_presentation_digest: str
    common_vertical_manifest_digest: str
    common_structural_equation_ids: tuple[str, ...]
    vertical_boundary_digests: tuple[str, ...]
    equation_boundary_digests: tuple[str, ...]
    filler_digests: tuple[str, ...]
    imported_as_scoped_controls_only: bool
    conclusion_transferred: bool
    controls_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-retained-audit4-controls-v1",
            self.audit4_presentation_digest,
            self.audit4_atlas_digest,
            self.v2_presentation_digest,
            self.common_vertical_manifest_digest,
            self.common_structural_equation_ids,
            self.vertical_boundary_digests,
            self.equation_boundary_digests,
            self.filler_digests,
            self.imported_as_scoped_controls_only,
            self.conclusion_transferred,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        atlas = gi.build_geometric_square_atlas()
        total = vp.build_versioned_total_move_presentation()
        return (
            atlas.verifies()
            and total.verifies()
            and self.audit4_presentation_digest == atlas.total_presentation_digest
            == gn.FROZEN_WORK85_TOTAL_DIGEST
            and self.audit4_atlas_digest == atlas.atlas_digest
            and self.v2_presentation_digest == total.total_digest
            and self.v2_presentation_digest != self.audit4_presentation_digest
            and self.common_vertical_manifest_digest
            == atlas.mv_digest == total.computad.vertical_manifest_digest
            == bf.M_V_DIGEST
            and self.common_structural_equation_ids
            == atlas.egeom_ids == total.computad.structural_equation_ids
            == gn.FROZEN_STRUCTURAL_IDS
            and self.vertical_boundary_digests
            == tuple(row.square_digest for row in atlas.vv_peiffer)
            and len(self.vertical_boundary_digests) == 1
            and self.equation_boundary_digests
            == tuple(row.boundary_digest for row in atlas.equation_boundaries)
            and len(self.equation_boundary_digests) == 2
            and self.filler_digests == ()
            and self.imported_as_scoped_controls_only is True
            and self.conclusion_transferred is False
            and self.controls_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_retained_ancestry_controls() -> RetainedAncestryControls:
    atlas = gi.build_geometric_square_atlas()
    total = vp.build_versioned_total_move_presentation()
    provisional = RetainedAncestryControls(
        atlas.total_presentation_digest,
        atlas.atlas_digest,
        total.total_digest,
        total.computad.vertical_manifest_digest,
        total.computad.structural_equation_ids,
        tuple(row.square_digest for row in atlas.vv_peiffer),
        tuple(row.boundary_digest for row in atlas.equation_boundaries),
        (),
        True,
        False,
        "",
    )
    result = RetainedAncestryControls(
        provisional.audit4_presentation_digest,
        provisional.audit4_atlas_digest,
        provisional.v2_presentation_digest,
        provisional.common_vertical_manifest_digest,
        provisional.common_structural_equation_ids,
        provisional.vertical_boundary_digests,
        provisional.equation_boundary_digests,
        provisional.filler_digests,
        provisional.imported_as_scoped_controls_only,
        provisional.conclusion_transferred,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 ancestry controls failed replay")
    return result


@dataclass(frozen=True)
class VersionedFiniteComputadProfile:
    presentation_identifier: str
    presentation_digest: str
    vertical_schema_count: int
    horizontal_family_count: int
    horizontal_directed_count: int
    structural_equation_count: int
    ground_object_count: int
    label_generator_count: int
    context_generator_count: int
    whiskering_generator_count: int
    finite_computad: bool
    all_derived_occurrences_enumerated: bool
    finite_convergence_proved: bool
    finite_homotopy_basis_supplied: bool
    profile_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-finite-computad-profile-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.vertical_schema_count,
            self.horizontal_family_count,
            self.horizontal_directed_count,
            self.structural_equation_count,
            self.ground_object_count,
            self.label_generator_count,
            self.context_generator_count,
            self.whiskering_generator_count,
            self.finite_computad,
            self.all_derived_occurrences_enumerated,
            self.finite_convergence_proved,
            self.finite_homotopy_basis_supplied,
        )

    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        computad = total.computad
        return (
            total.verifies()
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.vertical_schema_count == computad.vertical_schema_count == 4
            and self.horizontal_family_count == computad.horizontal_family_count == 2
            and self.horizontal_directed_count
            == computad.horizontal_directed_count == 4
            and self.structural_equation_count
            == computad.structural_equation_count == 2
            and self.ground_object_count
            == len(computad.ground_horizontal_object_ids) == 3
            and self.label_generator_count == len(computad.label_generators) == 2
            and self.context_generator_count == len(computad.context_generators) == 0
            and self.whiskering_generator_count
            == len(computad.whiskering_generators) == 1
            and self.finite_computad is computad.finite_computad is True
            and self.all_derived_occurrences_enumerated is False
            and self.finite_convergence_proved is False
            and self.finite_homotopy_basis_supplied is False
            and self.profile_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_finite_computad_profile() -> VersionedFiniteComputadProfile:
    total = vp.build_versioned_total_move_presentation()
    computad = total.computad
    provisional = VersionedFiniteComputadProfile(
        total.identifier,
        total.total_digest,
        computad.vertical_schema_count,
        computad.horizontal_family_count,
        computad.horizontal_directed_count,
        computad.structural_equation_count,
        len(computad.ground_horizontal_object_ids),
        len(computad.label_generators),
        len(computad.context_generators),
        len(computad.whiskering_generators),
        computad.finite_computad,
        False,
        False,
        False,
        "",
    )
    result = VersionedFiniteComputadProfile(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.vertical_schema_count,
        provisional.horizontal_family_count,
        provisional.horizontal_directed_count,
        provisional.structural_equation_count,
        provisional.ground_object_count,
        provisional.label_generator_count,
        provisional.context_generator_count,
        provisional.whiskering_generator_count,
        provisional.finite_computad,
        provisional.all_derived_occurrences_enumerated,
        provisional.finite_convergence_proved,
        provisional.finite_homotopy_basis_supplied,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 finite-computad profile failed replay")
    return result


@dataclass(frozen=True)
class VersionedCriticalFamilyRow:
    family: VersionedCriticalFamily
    schema_pair_count: int
    constructed_boundary_count: int
    filler_count: int
    completeness: FamilyCompleteness
    disposition: PremiseDisposition
    exact_scope: str
    evidence_digests: tuple[str, ...]
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-critical-family-v1",
            self.family.value,
            self.schema_pair_count,
            self.constructed_boundary_count,
            self.filler_count,
            self.completeness.value,
            self.disposition.value,
            self.exact_scope,
            self.evidence_digests,
        )

    def verifies(
        self,
        ground: GroundHorizontalOrientationCertificate,
        controls: RetainedAncestryControls,
    ) -> bool:
        expected = _family_specs(ground, controls).get(self.family)
        return (
            expected is not None
            and (
                self.schema_pair_count,
                self.constructed_boundary_count,
                self.filler_count,
                self.completeness,
                self.disposition,
                self.exact_scope,
                self.evidence_digests,
            ) == expected
            and self.row_digest == _sha256(self.canonical_payload)
        )


def _family_specs(
    ground: GroundHorizontalOrientationCertificate,
    controls: RetainedAncestryControls,
) -> dict[VersionedCriticalFamily, tuple[object, ...]]:
    peak_digests = tuple(row.peak_digest for row in ground.full_inverse_closed_peaks)
    return {
        VersionedCriticalFamily.VERTICAL_VERTICAL: (
            16, 1, 0, FamilyCompleteness.BOUNDED_WITNESS_ONLY,
            PremiseDisposition.NOT_ESTABLISHED,
            "one retained Audit-4 certified vertical square; no occurrence-complete v2 census",
            controls.vertical_boundary_digests,
        ),
        VersionedCriticalFamily.HORIZONTAL_HORIZONTAL: (
            16, 1, 0, FamilyCompleteness.EXACT_GROUND_REGISTRY,
            PremiseDisposition.NOT_CONSTRUCTED,
            "all four directed closed-ground cells; one inverse-closed peak and no admitted coherence filler",
            peak_digests,
        ),
        VersionedCriticalFamily.VERTICAL_HORIZONTAL: (
            16, 0, 0, FamilyCompleteness.NOT_ESTABLISHED,
            PremiseDisposition.NOT_CONSTRUCTED,
            "four vertical schemas by four directed horizontal cells; mixed naturality squares absent",
            (),
        ),
        VersionedCriticalFamily.STRUCTURAL_VERTICAL: (
            8, 0, 0, FamilyCompleteness.NOT_ESTABLISHED,
            PremiseDisposition.NOT_CONSTRUCTED,
            "two structural equations by four vertical schemas; action squares absent",
            (),
        ),
        VersionedCriticalFamily.STRUCTURAL_HORIZONTAL: (
            8, 0, 0, FamilyCompleteness.NOT_ESTABLISHED,
            PremiseDisposition.NOT_CONSTRUCTED,
            "two structural equations by four directed horizontal cells; action squares absent",
            (),
        ),
        VersionedCriticalFamily.PEIFFER_INTERCHANGE: (
            64, 1, 0, FamilyCompleteness.BOUNDED_WITNESS_ONLY,
            PremiseDisposition.NOT_ESTABLISHED,
            "eight directed move schemas give 64 formal pairs; one retained vertical fixture and no complete filler atlas",
            controls.vertical_boundary_digests,
        ),
        VersionedCriticalFamily.EQUATION_COHERENCE: (
            2, 2, 0, FamilyCompleteness.EXACT_GROUND_REGISTRY,
            PremiseDisposition.NOT_CONSTRUCTED,
            "both retained structural round-trip boundaries have no admitted fillers",
            controls.equation_boundary_digests,
        ),
    }


@lru_cache(maxsize=1)
def build_versioned_critical_family_matrix() -> tuple[VersionedCriticalFamilyRow, ...]:
    ground = build_ground_horizontal_orientation()
    controls = build_retained_ancestry_controls()
    rows = []
    specs = _family_specs(ground, controls)
    for family in VersionedCriticalFamily:
        spec = specs[family]
        provisional = VersionedCriticalFamilyRow(family, *spec, "")
        rows.append(VersionedCriticalFamilyRow(
            provisional.family,
            provisional.schema_pair_count,
            provisional.constructed_boundary_count,
            provisional.filler_count,
            provisional.completeness,
            provisional.disposition,
            provisional.exact_scope,
            provisional.evidence_digests,
            _sha256(provisional.canonical_payload),
        ))
    result = tuple(rows)
    if not (
        len(result) == 7
        and all(row.verifies(ground, controls) for row in result)
        and sum(row.schema_pair_count for row in result) == 130
        and sum(row.constructed_boundary_count for row in result) == 5
        and sum(row.filler_count for row in result) == 0
    ):
        raise AssertionError("the Work-106 critical-family matrix failed replay")
    return result


@dataclass(frozen=True)
class VersionedRoleAudit:
    presentation_digest: str
    vertical_candidate_ids: tuple[str, ...]
    horizontal_candidate_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    selected_ground_orientation_digest: str
    selected_ground_orientation_convergent: bool
    full_vertical_orientation_selected: bool
    full_convergence_established: bool
    structural_equations_as_E: bool
    derived_S_identifiers: tuple[str, ...]
    complete_family_fillers: bool
    double_coherence_conclusion: bool
    fdt_conclusion: bool
    audit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-role-audit-v1",
            self.presentation_digest,
            self.vertical_candidate_ids,
            self.horizontal_candidate_ids,
            self.structural_equation_ids,
            self.selected_ground_orientation_digest,
            self.selected_ground_orientation_convergent,
            self.full_vertical_orientation_selected,
            self.full_convergence_established,
            self.structural_equations_as_E,
            self.derived_S_identifiers,
            self.complete_family_fillers,
            self.double_coherence_conclusion,
            self.fdt_conclusion,
        )

    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        ground = build_ground_horizontal_orientation()
        families = build_versioned_critical_family_matrix()
        return (
            total.verifies()
            and self.presentation_digest == total.total_digest
            and self.vertical_candidate_ids
            == tuple(row.identifier for row in total.computad.vertical_manifest)
            and self.horizontal_candidate_ids
            == tuple(row.identifier for row in total.horizontal.semantic_generators)
            and self.structural_equation_ids
            == total.computad.structural_equation_ids
            and self.selected_ground_orientation_digest == ground.certificate_digest
            and self.selected_ground_orientation_convergent
            is ground.finite_ground_termination
            is ground.finite_ground_confluence
            is True
            and self.full_vertical_orientation_selected is False
            and self.full_convergence_established is False
            and self.structural_equations_as_E is True
            and self.derived_S_identifiers == ()
            and self.complete_family_fillers is False
            and sum(row.filler_count for row in families) == 0
            and self.double_coherence_conclusion is False
            and self.fdt_conclusion is False
            and self.audit_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_role_audit() -> VersionedRoleAudit:
    total = vp.build_versioned_total_move_presentation()
    ground = build_ground_horizontal_orientation()
    provisional = VersionedRoleAudit(
        total.total_digest,
        tuple(row.identifier for row in total.computad.vertical_manifest),
        tuple(row.identifier for row in total.horizontal.semantic_generators),
        total.computad.structural_equation_ids,
        ground.certificate_digest,
        True,
        False,
        False,
        True,
        (),
        False,
        False,
        False,
        "",
    )
    result = VersionedRoleAudit(
        provisional.presentation_digest,
        provisional.vertical_candidate_ids,
        provisional.horizontal_candidate_ids,
        provisional.structural_equation_ids,
        provisional.selected_ground_orientation_digest,
        provisional.selected_ground_orientation_convergent,
        provisional.full_vertical_orientation_selected,
        provisional.full_convergence_established,
        provisional.structural_equations_as_E,
        provisional.derived_S_identifiers,
        provisional.complete_family_fillers,
        provisional.double_coherence_conclusion,
        provisional.fdt_conclusion,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 role audit failed replay")
    return result


@dataclass(frozen=True)
class VersionedGlobularizationGap:
    presentation_digest: str
    source_double_coherence: PremiseDisposition
    quotient_compatibility: PremiseDisposition
    comparison_homotopies: PremiseDisposition
    source_double_evidence: str
    quotient_evidence: str
    comparison_evidence: str
    applicable: bool
    positive_conclusion: bool
    negative_conclusion: bool
    gap_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-globularization-gap-v1",
            self.presentation_digest,
            self.source_double_coherence.value,
            self.quotient_compatibility.value,
            self.comparison_homotopies.value,
            self.source_double_evidence,
            self.quotient_evidence,
            self.comparison_evidence,
            self.applicable,
            self.positive_conclusion,
            self.negative_conclusion,
        )

    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        return (
            self.presentation_digest == total.total_digest
            and self.source_double_coherence
            is PremiseDisposition.NOT_ESTABLISHED
            and self.quotient_compatibility
            is PremiseDisposition.NOT_CONSTRUCTED
            and self.comparison_homotopies is PremiseDisposition.INCOMPLETE
            and self.source_double_evidence
            == "double coherence for the complete exact v2 presentation remains open"
            and self.quotient_evidence
            == "no quotient functor from the versioned double presentation to a globular presentation is constructed"
            and self.comparison_evidence
            == "no path-preserving and path-reflecting comparison homotopies are supplied"
            and self.applicable is False
            and self.positive_conclusion is False
            and self.negative_conclusion is False
            and self.gap_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_globularization_gap() -> VersionedGlobularizationGap:
    total = vp.build_versioned_total_move_presentation()
    provisional = VersionedGlobularizationGap(
        total.total_digest,
        PremiseDisposition.NOT_ESTABLISHED,
        PremiseDisposition.NOT_CONSTRUCTED,
        PremiseDisposition.INCOMPLETE,
        "double coherence for the complete exact v2 presentation remains open",
        "no quotient functor from the versioned double presentation to a globular presentation is constructed",
        "no path-preserving and path-reflecting comparison homotopies are supplied",
        False,
        False,
        False,
        "",
    )
    result = VersionedGlobularizationGap(
        provisional.presentation_digest,
        provisional.source_double_coherence,
        provisional.quotient_compatibility,
        provisional.comparison_homotopies,
        provisional.source_double_evidence,
        provisional.quotient_evidence,
        provisional.comparison_evidence,
        provisional.applicable,
        provisional.positive_conclusion,
        provisional.negative_conclusion,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 globularization gap failed replay")
    return result


@dataclass(frozen=True)
class VersionedGlobalDisposition:
    presentation_digest: str
    target: CoherenceProperty
    verdict: CoherenceVerdict
    blockers: tuple[str, ...]
    strongest_scoped_result: str
    positive_proof_digest: str | None
    negative_proof_digest: str | None
    disposition_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-global-disposition-v1",
            self.presentation_digest,
            self.target.value,
            self.verdict.value,
            self.blockers,
            self.strongest_scoped_result,
            self.positive_proof_digest,
            self.negative_proof_digest,
        )

    def verifies(
        self,
        profile: VersionedFiniteComputadProfile,
        ground: GroundHorizontalOrientationCertificate,
        role: VersionedRoleAudit,
        families: tuple[VersionedCriticalFamilyRow, ...],
        globular: VersionedGlobularizationGap,
    ) -> bool:
        expected = _disposition_specs(profile, ground, role, families, globular)
        spec = expected.get(self.target)
        return (
            spec is not None
            and self.presentation_digest == profile.presentation_digest
            and self.verdict is CoherenceVerdict.OPEN
            and (self.blockers, self.strongest_scoped_result) == spec
            and self.blockers
            and self.positive_proof_digest is None
            and self.negative_proof_digest is None
            and self.disposition_digest == _sha256(self.canonical_payload)
        )


def _disposition_specs(
    profile: VersionedFiniteComputadProfile,
    ground: GroundHorizontalOrientationCertificate,
    role: VersionedRoleAudit,
    families: tuple[VersionedCriticalFamilyRow, ...],
    globular: VersionedGlobularizationGap,
) -> dict[CoherenceProperty, tuple[tuple[str, ...], str]]:
    family_digest = _sha256(tuple(row.row_digest for row in families))
    return {
        CoherenceProperty.DOUBLE_COHERENCE: (
            (
                f"full-convergent-R-role={PremiseDisposition.NOT_ESTABLISHED.value}@{role.audit_digest}",
                f"complete-critical-family-fillers={PremiseDisposition.NOT_CONSTRUCTED.value}@{family_digest}",
            ),
            "the selected two-edge forward horizontal ground orientation is terminating and confluent, but supplies no global mixed fillers",
        ),
        CoherenceProperty.GLOBULAR_COHERENCE: (
            (
                f"source-double-coherence={globular.source_double_coherence.value}@{globular.gap_digest}",
                f"quotient-compatibility={globular.quotient_compatibility.value}@{globular.gap_digest}",
                f"comparison-homotopies={globular.comparison_homotopies.value}@{globular.gap_digest}",
            ),
            "the double-to-globular adapter remains inapplicable with all three obligations recorded separately",
        ),
        CoherenceProperty.FINITE_DERIVATION_TYPE: (
            (
                f"full-convergence={PremiseDisposition.NOT_ESTABLISHED.value}@{role.audit_digest}",
                f"finite-homotopy-basis={PremiseDisposition.NOT_CONSTRUCTED.value}@{profile.profile_digest}",
                f"finite-Tietze-comparison={PremiseDisposition.INCOMPLETE.value}@{family_digest}",
            ),
            "the exact v2 registry is a finite computad, but no finite homotopy basis or complete comparison is supplied",
        ),
    }


def _build_dispositions(
    profile: VersionedFiniteComputadProfile,
    ground: GroundHorizontalOrientationCertificate,
    role: VersionedRoleAudit,
    families: tuple[VersionedCriticalFamilyRow, ...],
    globular: VersionedGlobularizationGap,
) -> tuple[VersionedGlobalDisposition, ...]:
    rows = []
    specs = _disposition_specs(profile, ground, role, families, globular)
    for target in CoherenceProperty:
        blockers, strongest = specs[target]
        provisional = VersionedGlobalDisposition(
            profile.presentation_digest,
            target,
            CoherenceVerdict.OPEN,
            blockers,
            strongest,
            None,
            None,
            "",
        )
        rows.append(VersionedGlobalDisposition(
            provisional.presentation_digest,
            provisional.target,
            provisional.verdict,
            provisional.blockers,
            provisional.strongest_scoped_result,
            provisional.positive_proof_digest,
            provisional.negative_proof_digest,
            _sha256(provisional.canonical_payload),
        ))
    result = tuple(rows)
    if not all(row.verifies(profile, ground, role, families, globular)
               for row in result):
        raise AssertionError("the Work-106 global dispositions failed replay")
    return result


@dataclass(frozen=True)
class VersionedGeometricCoherenceReport:
    work105_report_digest: str
    work105_source_sha256: str
    presentation_identifier: str
    presentation_digest: str
    finite_profile: VersionedFiniteComputadProfile
    ground_horizontal: GroundHorizontalOrientationCertificate
    ancestry_controls: RetainedAncestryControls
    critical_families: tuple[VersionedCriticalFamilyRow, ...]
    role_audit: VersionedRoleAudit
    globularization: VersionedGlobularizationGap
    dispositions: tuple[VersionedGlobalDisposition, ...]
    double_coherence_claim: bool
    globular_coherence_claim: bool
    fdt_claim: bool
    nonfdt_claim: bool
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work106-versioned-geometric-coherence-v1",
            self.work105_report_digest,
            self.work105_source_sha256,
            self.presentation_identifier,
            self.presentation_digest,
            self.finite_profile.profile_digest,
            self.ground_horizontal.certificate_digest,
            self.ancestry_controls.controls_digest,
            tuple(row.row_digest for row in self.critical_families),
            self.role_audit.audit_digest,
            self.globularization.gap_digest,
            tuple(row.disposition_digest for row in self.dispositions),
            self.double_coherence_claim,
            self.globular_coherence_claim,
            self.fdt_claim,
            self.nonfdt_claim,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        paths = kp.build_versioned_kernel_path_report()
        total = vp.build_versioned_total_move_presentation()
        expected_dispositions = _build_dispositions(
            self.finite_profile,
            self.ground_horizontal,
            self.role_audit,
            self.critical_families,
            self.globularization,
        )
        return (
            paths.verifies()
            and self.work105_report_digest == paths.report_digest
            == WORK105_REPORT_DIGEST
            and self.work105_source_sha256 == _source_sha256()
            == WORK105_SOURCE_SHA256
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.finite_profile == build_versioned_finite_computad_profile()
            and self.finite_profile.verifies()
            and self.ground_horizontal == build_ground_horizontal_orientation()
            and self.ground_horizontal.verifies()
            and self.ancestry_controls == build_retained_ancestry_controls()
            and self.ancestry_controls.verifies()
            and self.critical_families == build_versioned_critical_family_matrix()
            and all(row.verifies(self.ground_horizontal, self.ancestry_controls)
                    for row in self.critical_families)
            and self.role_audit == build_versioned_role_audit()
            and self.role_audit.verifies()
            and self.globularization == build_versioned_globularization_gap()
            and self.globularization.verifies()
            and self.dispositions == expected_dispositions
            and tuple(row.target for row in self.dispositions)
            == tuple(CoherenceProperty)
            and all(row.verdict is CoherenceVerdict.OPEN
                    for row in self.dispositions)
            and self.double_coherence_claim is False
            and self.globular_coherence_claim is False
            and self.fdt_claim is False
            and self.nonfdt_claim is False
            and self.nonclaims == (
                "finite computadicity does not imply convergence, coherence, or finite derivation type",
                "the convergent forward horizontal ground orientation has no global or mixed-family transfer",
                "missing fillers prove neither noncoherence nor non-FDT",
                "no Audit-4 OPEN disposition is copied as proof for the new presentation",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_geometric_coherence_report() -> VersionedGeometricCoherenceReport:
    paths = kp.build_versioned_kernel_path_report()
    total = vp.build_versioned_total_move_presentation()
    profile = build_versioned_finite_computad_profile()
    ground = build_ground_horizontal_orientation()
    controls = build_retained_ancestry_controls()
    families = build_versioned_critical_family_matrix()
    role = build_versioned_role_audit()
    globular = build_versioned_globularization_gap()
    dispositions = _build_dispositions(profile, ground, role, families, globular)
    nonclaims = (
        "finite computadicity does not imply convergence, coherence, or finite derivation type",
        "the convergent forward horizontal ground orientation has no global or mixed-family transfer",
        "missing fillers prove neither noncoherence nor non-FDT",
        "no Audit-4 OPEN disposition is copied as proof for the new presentation",
    )
    provisional = VersionedGeometricCoherenceReport(
        paths.report_digest,
        _source_sha256(),
        total.identifier,
        total.total_digest,
        profile,
        ground,
        controls,
        families,
        role,
        globular,
        dispositions,
        False,
        False,
        False,
        False,
        nonclaims,
        "",
    )
    result = VersionedGeometricCoherenceReport(
        provisional.work105_report_digest,
        provisional.work105_source_sha256,
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.finite_profile,
        provisional.ground_horizontal,
        provisional.ancestry_controls,
        provisional.critical_families,
        provisional.role_audit,
        provisional.globularization,
        provisional.dispositions,
        provisional.double_coherence_claim,
        provisional.globular_coherence_claim,
        provisional.fdt_claim,
        provisional.nonfdt_claim,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-106 coherence report failed replay")
    return result
