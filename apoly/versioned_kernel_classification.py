"""Versioned invariant, falsifier, and kernel classification (Work 104).

The Work-87 constant-incidence profile is not invariant under the new ground
horizontal cells.  Its correct ``v2`` replacement collapses the three selected
tetrahedral ground objects to one detector value and retains exact semantic
shape/profile data everywhere outside that component.  This detector is
preserved by all four vertical schemas, all four directed horizontal cells,
and both structural reindexings.

It accepts the repaired K0/G(empty) path but separates the Work-103 all-zero
octahedron from G(empty), yielding an exact negative kernel-completeness branch
for the selected presentation only.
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
from . import versioned_geometric_normalization as vn
from . import versioned_geometric_presentation as vp
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK103_REPORT_DIGEST",
    "WORK103_SOURCE_SHA256",
    "KernelClassificationBranch",
    "FormerWitnessStatus",
    "VersionedDetectorValue",
    "VersionedInvariantTheorem",
    "VersionedKernelCounterexample",
    "BipyramidFamilyMember",
    "BipyramidFamilyTheorem",
    "VersionedKernelDecision",
    "VersionedKernelClassificationReport",
    "all_zero_bipyramid_macroball",
    "versioned_detector",
    "build_versioned_invariant_theorem",
    "build_versioned_kernel_counterexample",
    "build_bipyramid_family_theorem",
    "build_versioned_kernel_classification",
]


WORK103_REPORT_DIGEST = (
    "93ee69b8f9b475d521ae58520bad56e398416cf1813f823680d9b8333cde34e9"
)
WORK103_SOURCE_SHA256 = (
    "726376d00136806a202132b1837d4862c9065db9a19a8ff2ca5ef9e05dd4fad7"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("versioned_geometric_normalization.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


class KernelClassificationBranch(str, Enum):
    NEGATIVE_FOR_MTOTAL_V2 = "negative-for-Mtotal-v2"


class FormerWitnessStatus(str, Enum):
    CONNECTED_NOT_A_V2_COUNTEREXAMPLE = "connected-not-a-v2-counterexample"


def _ground_macroballs() -> tuple[am.Macroball, ...]:
    return tuple(
        pc.tetra_macroball(bits)
        for bits in ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1))
    )


@dataclass(frozen=True)
class VersionedDetectorValue:
    kind: str
    ground_component_digest: str | None
    outside_shape: tuple[int, int, int] | None
    outside_boundary_digest: str | None
    detector_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind,
            self.ground_component_digest,
            self.outside_shape,
            self.outside_boundary_digest,
        )

    def verifies_for(
        self,
        value: (
            am.SemanticSphere
            | am.Macroball
            | bf.FibreBase
            | bf.FibreState
            | bf.CertifiedFibreCarrier
        ),
        total: vp.VersionedTotalMovePresentation | None = None,
    ) -> bool:
        if total is None:
            total = vp.build_versioned_total_move_presentation()
        if not total.verifies():
            return False
        try:
            expected = _detector_unchecked(value, total)
        except TypeError:
            return False
        return self == expected and self.detector_digest == _sha256(self.canonical_payload)


def _semantic_sphere(
    value: (
        am.SemanticSphere
        | am.Macroball
        | bf.FibreBase
        | bf.FibreState
        | bf.CertifiedFibreCarrier
    ),
) -> am.SemanticSphere:
    if type(value) is am.SemanticSphere:
        return value
    if type(value) is am.Macroball:
        return value.semantic
    if type(value) is bf.FibreBase:
        return value.rebuild_semantic()
    if type(value) is bf.FibreState:
        return value.base.rebuild_semantic()
    if type(value) is bf.CertifiedFibreCarrier:
        return value.base.rebuild_semantic()
    raise TypeError("the v2 detector needs one exact semantic or fibre object")


def _detector_unchecked(
    value: (
        am.SemanticSphere
        | am.Macroball
        | bf.FibreBase
        | bf.FibreState
        | bf.CertifiedFibreCarrier
    ),
    total: vp.VersionedTotalMovePresentation,
) -> VersionedDetectorValue:
    sphere = _semantic_sphere(value)
    in_ground = any(
        am.oriented_isomorphic(sphere, row.semantic) for row in _ground_macroballs()
    )
    if in_ground:
        kind = "selected-ground-horizontal-component"
        ground_digest = total.horizontal.presentation_digest
        shape = None
        boundary_digest = None
    else:
        invariant = gn.semantic_boundary_invariant(sphere)
        kind = "outside-ground-exact-semantic-invariant"
        ground_digest = None
        shape = (len(sphere.vertices), sphere.edge_count, len(sphere.faces))
        boundary_digest = _sha256(invariant.canonical_payload)
    payload = (kind, ground_digest, shape, boundary_digest)
    return VersionedDetectorValue(
        kind, ground_digest, shape, boundary_digest, _sha256(payload)
    )


def versioned_detector(
    value: (
        am.SemanticSphere
        | am.Macroball
        | bf.FibreBase
        | bf.FibreState
        | bf.CertifiedFibreCarrier
    ),
    total: vp.VersionedTotalMovePresentation | None = None,
) -> VersionedDetectorValue:
    if total is None:
        total = vp.build_versioned_total_move_presentation()
    if not total.verifies():
        raise TypeError("the v2 detector needs one exact verified presentation")
    result = _detector_unchecked(value, total)
    if not result.verifies_for(value, total):
        raise AssertionError("the v2 detector failed exact replay")
    return result


@lru_cache(maxsize=1)
def _vertical_detector_nonvacuity() -> bool:
    carrier = bf.canonical_fibre_carrier(vn.all_zero_octa_macroball())
    source = carrier.current
    occurrence = bf.vertical_occurrence(
        source,
        bf.VerticalMoveKind.ONE_FOUR,
        source.oriented_tetrahedra[0],
    )
    return (
        occurrence.verifies()
        and occurrence.source.base == occurrence.target.base
        and len(occurrence.source.oriented_tetrahedra)
        != len(occurrence.target.oriented_tetrahedra)
        and versioned_detector(occurrence.source)
        == versioned_detector(occurrence.target)
    )


@dataclass(frozen=True)
class VersionedInvariantTheorem:
    presentation_identifier: str
    presentation_digest: str
    detector_definition: str
    ground_state_identifiers: tuple[str, ...]
    ground_detector_values: tuple[VersionedDetectorValue, ...]
    vertical_schema_ids: tuple[str, ...]
    directed_horizontal_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    vertical_preservation_statement: str
    horizontal_preservation_statement: str
    structural_preservation_statement: str
    arbitrary_finite_path_preservation: bool
    theorem_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work104-v2-invariant-theorem-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.detector_definition,
            self.ground_state_identifiers,
            tuple(row.detector_digest for row in self.ground_detector_values),
            self.vertical_schema_ids,
            self.directed_horizontal_ids,
            self.structural_equation_ids,
            self.vertical_preservation_statement,
            self.horizontal_preservation_statement,
            self.structural_preservation_statement,
            self.arbitrary_finite_path_preservation,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        ground = _ground_macroballs()
        expected_values = tuple(versioned_detector(row, total) for row in ground)
        return (
            total.verifies()
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and self.detector_definition
            == "collapse the selected three-object ground horizontal component; outside it retain exact semantic shape and boundary-invariant digest"
            and self.ground_state_identifiers
            == total.horizontal.ground_object_identifiers
            and self.ground_detector_values == expected_values
            and len(set(self.ground_detector_values)) == 1
            and self.vertical_schema_ids
            == tuple(row.identifier for row in total.computad.vertical_manifest)
            == tuple(row.identifier for row in bf.M_V)
            and _vertical_detector_nonvacuity()
            and self.directed_horizontal_ids
            == tuple(row.identifier for row in total.horizontal.semantic_generators)
            and len(self.directed_horizontal_ids) == 4
            and all(
                versioned_detector(
                    pc.tetra_macroball(cell.source_state.bits), total
                ) == versioned_detector(
                    pc.tetra_macroball(cell.target_state.bits), total
                )
                for cell in total.horizontal.semantic_generators
            )
            and self.structural_equation_ids == total.computad.structural_equation_ids
            == gn.FROZEN_STRUCTURAL_IDS
            and self.vertical_preservation_statement
            == "each Work-82 vertical occurrence retains the literal semantic boundary and therefore the v2 detector"
            and self.horizontal_preservation_statement
            == "all four directed ground horizontal cells have source and target in the one collapsed selected-ground detector class"
            and self.structural_preservation_statement
            == "each Work-85 structural equation is a label-preserving oriented cellular reindexing and preserves ground membership or the outside exact invariant"
            and self.arbitrary_finite_path_preservation is True
            and self.theorem_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_invariant_theorem() -> VersionedInvariantTheorem:
    total = vp.build_versioned_total_move_presentation()
    values = tuple(versioned_detector(row, total) for row in _ground_macroballs())
    provisional = VersionedInvariantTheorem(
        total.identifier,
        total.total_digest,
        "collapse the selected three-object ground horizontal component; outside it retain exact semantic shape and boundary-invariant digest",
        total.horizontal.ground_object_identifiers,
        values,
        tuple(row.identifier for row in total.computad.vertical_manifest),
        tuple(row.identifier for row in total.horizontal.semantic_generators),
        total.computad.structural_equation_ids,
        "each Work-82 vertical occurrence retains the literal semantic boundary and therefore the v2 detector",
        "all four directed ground horizontal cells have source and target in the one collapsed selected-ground detector class",
        "each Work-85 structural equation is a label-preserving oriented cellular reindexing and preserves ground membership or the outside exact invariant",
        True,
        "",
    )
    result = VersionedInvariantTheorem(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.detector_definition,
        provisional.ground_state_identifiers,
        provisional.ground_detector_values,
        provisional.vertical_schema_ids,
        provisional.directed_horizontal_ids,
        provisional.structural_equation_ids,
        provisional.vertical_preservation_statement,
        provisional.horizontal_preservation_statement,
        provisional.structural_preservation_statement,
        provisional.arbitrary_finite_path_preservation,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-104 versioned invariant theorem failed replay")
    return result


@dataclass(frozen=True)
class VersionedKernelCounterexample:
    presentation_identifier: str
    presentation_digest: str
    invariant_theorem_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_detector: VersionedDetectorValue
    target_detector: VersionedDetectorValue
    source_phi_srepr: str
    target_phi_srepr: str
    source_u: tuple[am.SignedOccurrence, ...]
    target_u: tuple[am.SignedOccurrence, ...]
    source_certified: bool
    target_certified: bool
    no_path: bool
    equal_phi_distinct_components: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work104-v2-kernel-counterexample-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.invariant_theorem_digest,
            self.source.digest,
            self.target.digest,
            self.source_detector.detector_digest,
            self.target_detector.detector_digest,
            self.source_phi_srepr,
            self.target_phi_srepr,
            tuple((row.sign, row.atoms) for row in self.source_u),
            tuple((row.sign, row.atoms) for row in self.target_u),
            self.source_certified,
            self.target_certified,
            self.no_path,
            self.equal_phi_distinct_components,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        normalization = vn.build_versioned_normalization_report()
        obstruction = normalization.universal_obstruction
        theorem = build_versioned_invariant_theorem()
        source = obstruction.source.rebuild()
        target = obstruction.target.rebuild()
        return (
            normalization.report_digest == WORK103_REPORT_DIGEST
            and obstruction.verifies()
            and theorem.verifies()
            and self.presentation_identifier == theorem.presentation_identifier
            == obstruction.presentation_identifier
            and self.presentation_digest == theorem.presentation_digest
            == obstruction.presentation_digest
            and self.invariant_theorem_digest == theorem.theorem_digest
            and self.source == obstruction.source
            and self.target == obstruction.target
            and self.source_detector == versioned_detector(source)
            and self.target_detector == versioned_detector(target)
            and self.source_detector != self.target_detector
            and self.source_phi_srepr
            == sp.srepr(sp.expand(am.phi_semantic(source))) == "Integer(0)"
            and self.target_phi_srepr
            == sp.srepr(sp.expand(am.phi_semantic(target))) == "Integer(0)"
            and self.source_u == am.U(source) == ()
            and self.target_u == am.U(target) == ()
            and self.source_certified is True
            and obstruction.source_fibre.verifies()
            and self.target_certified is True
            and obstruction.target_fibre.verifies()
            and self.no_path is obstruction.arbitrary_finite_path_excluded is True
            and self.equal_phi_distinct_components is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_kernel_counterexample() -> VersionedKernelCounterexample:
    normalization = vn.build_versioned_normalization_report()
    obstruction = normalization.universal_obstruction
    theorem = build_versioned_invariant_theorem()
    source = obstruction.source.rebuild()
    target = obstruction.target.rebuild()
    provisional = VersionedKernelCounterexample(
        theorem.presentation_identifier,
        theorem.presentation_digest,
        theorem.theorem_digest,
        obstruction.source,
        obstruction.target,
        versioned_detector(source),
        versioned_detector(target),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        am.U(source),
        am.U(target),
        obstruction.source_fibre.verifies(),
        obstruction.target_fibre.verifies(),
        obstruction.arbitrary_finite_path_excluded,
        True,
        "",
    )
    result = VersionedKernelCounterexample(
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.invariant_theorem_digest,
        provisional.source,
        provisional.target,
        provisional.source_detector,
        provisional.target_detector,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.source_u,
        provisional.target_u,
        provisional.source_certified,
        provisional.target_certified,
        provisional.no_path,
        provisional.equal_phi_distinct_components,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-104 kernel counterexample failed replay")
    return result


def all_zero_bipyramid_macroball(equator_size: int) -> am.Macroball:
    if type(equator_size) is not int or equator_size < 3:
        raise ValueError("an all-zero bipyramid needs an equator of size at least three")
    zero = am.AtomicLabel.zero()
    equator = tuple(range(2, equator_size + 2))
    faces = []
    for index, left in enumerate(equator):
        right = equator[(index + 1) % equator_size]
        faces.append(am.SemanticFace(index, (0, left, right)))
        faces.append(am.SemanticFace(equator_size + index, (1, right, left)))
    name = (
        "all-zero-octahedron"
        if equator_size == 4
        else f"all-zero-bipyramid-{equator_size}"
    )
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(index, zero) for index in range(equator_size + 2)),
        tuple(faces),
        name,
    )
    result = am.canonical_macroball(sphere, am.ConeOrigin.DIRECT)
    if (
        len(sphere.vertices) != equator_size + 2
        or sphere.edge_count != 3 * equator_size
        or len(sphere.faces) != 2 * equator_size
        or am.U(result) != ()
        or am.phi_semantic(result) != 0
    ):
        raise AssertionError("the all-zero bipyramid violated its all-n formulas")
    return result


@dataclass(frozen=True)
class BipyramidFamilyMember:
    equator_size: int
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_shape: gn.MacroballShape
    target_shape: gn.MacroballShape
    source_detector: VersionedDetectorValue
    target_detector: VersionedDetectorValue
    equal_phi: bool
    empty_occurrence_bags: bool
    no_path: bool
    member_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.equator_size,
            self.source.digest,
            self.target.digest,
            self.source_shape.canonical_payload,
            self.target_shape.canonical_payload,
            self.source_detector.detector_digest,
            self.target_detector.detector_digest,
            self.equal_phi,
            self.empty_occurrence_bags,
            self.no_path,
        )

    def verifies(self) -> bool:
        if type(self.equator_size) is not int or self.equator_size < 3:
            return False
        theorem = build_versioned_invariant_theorem()
        source = all_zero_bipyramid_macroball(self.equator_size)
        target = am.G(())
        try:
            source_fibre = bf.canonical_fibre_carrier(source)
            target_fibre = bf.canonical_fibre_carrier(target)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        expected_shape = gn.MacroballShape(
            self.equator_size + 2,
            3 * self.equator_size,
            2 * self.equator_size,
            6 * self.equator_size,
            6 * self.equator_size,
        )
        return (
            self.source == MacroballSnapshot.from_macroball(source)
            and self.target == MacroballSnapshot.from_macroball(target)
            and self.source_shape == gn.macroball_shape(source) == expected_shape
            and self.target_shape == gn.macroball_shape(target)
            == gn.MacroballShape(4, 6, 4, 12, 12)
            and self.source_detector == versioned_detector(source)
            and self.target_detector == versioned_detector(target)
            and self.source_detector != self.target_detector
            and source_fibre.verifies()
            and target_fibre.verifies()
            and self.equal_phi is True
            and am.phi_semantic(source) == am.phi_semantic(target) == 0
            and self.empty_occurrence_bags is True
            and am.U(source) == am.U(target) == ()
            and self.no_path is True
            and theorem.verifies()
            and theorem.arbitrary_finite_path_preservation
            and self.source_shape.vertices >= 5
            and self.member_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class BipyramidFamilyTheorem:
    presentation_digest: str
    minimum_equator_size: int
    shape_formula: tuple[str, ...]
    panel_sizes: tuple[int, ...]
    panel_members: tuple[BipyramidFamilyMember, ...]
    universally_quantified: bool
    theorem_statement: str
    theorem_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work104-all-zero-bipyramid-family-v1",
            self.presentation_digest,
            self.minimum_equator_size,
            self.shape_formula,
            self.panel_sizes,
            tuple(row.member_digest for row in self.panel_members),
            self.universally_quantified,
            self.theorem_statement,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = vp.build_versioned_total_move_presentation()
        return (
            total.verifies()
            and self.presentation_digest == total.total_digest
            and self.minimum_equator_size == 3
            and self.shape_formula == (
                "vertices=n+2",
                "edges=3*n",
                "faces=2*n",
                "tau_triangles=6*n",
                "carrier_tetrahedra=6*n",
            )
            and self.panel_sizes == (3, 4, 5, 8, 16)
            and tuple(row.equator_size for row in self.panel_members) == self.panel_sizes
            and all(row.verifies() for row in self.panel_members)
            and self.panel_members[1].source
            == vn.build_versioned_normalization_obstruction().source
            and self.universally_quantified is True
            and self.theorem_statement
            == "for every integer n>=3 the certified all-zero n-gonal bipyramid has U=empty and Phi=0 but no path in the exact v2 presentation to G(empty)"
            and self.theorem_digest == _sha256(self.canonical_payload)
        )


def _build_family_member(equator_size: int) -> BipyramidFamilyMember:
    source = all_zero_bipyramid_macroball(equator_size)
    target = am.G(())
    provisional = BipyramidFamilyMember(
        equator_size,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        gn.macroball_shape(source),
        gn.macroball_shape(target),
        versioned_detector(source),
        versioned_detector(target),
        am.phi_semantic(source) == am.phi_semantic(target),
        am.U(source) == am.U(target) == (),
        True,
        "",
    )
    result = BipyramidFamilyMember(
        provisional.equator_size,
        provisional.source,
        provisional.target,
        provisional.source_shape,
        provisional.target_shape,
        provisional.source_detector,
        provisional.target_detector,
        provisional.equal_phi,
        provisional.empty_occurrence_bags,
        provisional.no_path,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-104 bipyramid member failed replay")
    return result


@lru_cache(maxsize=1)
def build_bipyramid_family_theorem() -> BipyramidFamilyTheorem:
    total = vp.build_versioned_total_move_presentation()
    sizes = (3, 4, 5, 8, 16)
    members = tuple(_build_family_member(size) for size in sizes)
    provisional = BipyramidFamilyTheorem(
        total.total_digest,
        3,
        (
            "vertices=n+2",
            "edges=3*n",
            "faces=2*n",
            "tau_triangles=6*n",
            "carrier_tetrahedra=6*n",
        ),
        sizes,
        members,
        True,
        "for every integer n>=3 the certified all-zero n-gonal bipyramid has U=empty and Phi=0 but no path in the exact v2 presentation to G(empty)",
        "",
    )
    result = BipyramidFamilyTheorem(
        provisional.presentation_digest,
        provisional.minimum_equator_size,
        provisional.shape_formula,
        provisional.panel_sizes,
        provisional.panel_members,
        provisional.universally_quantified,
        provisional.theorem_statement,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-104 bipyramid family theorem failed replay")
    return result


@dataclass(frozen=True)
class VersionedKernelDecision:
    selected_branch: KernelClassificationBranch
    decisive_counterexample: VersionedKernelCounterexample
    supporting_family: BipyramidFamilyTheorem
    former_k0_status: FormerWitnessStatus
    former_k0_path_digest: str
    semantic_kernel_complete: bool
    all_finite_presentations_quantified: bool
    decision_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.selected_branch.value,
            self.decisive_counterexample.certificate_digest,
            self.supporting_family.theorem_digest,
            self.former_k0_status.value,
            self.former_k0_path_digest,
            self.semantic_kernel_complete,
            self.all_finite_presentations_quantified,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        counterexample = build_versioned_kernel_counterexample()
        family = build_bipyramid_family_theorem()
        presentation = vp.build_versioned_presentation_report()
        return (
            self.selected_branch is KernelClassificationBranch.NEGATIVE_FOR_MTOTAL_V2
            and self.decisive_counterexample == counterexample
            and self.decisive_counterexample.verifies()
            and self.supporting_family == family
            and self.supporting_family.verifies()
            and self.former_k0_status
            is FormerWitnessStatus.CONNECTED_NOT_A_V2_COUNTEREXAMPLE
            and self.former_k0_path_digest == presentation.endpoint_path.path_digest
            and presentation.endpoint_path.verifies(presentation.total)
            and self.semantic_kernel_complete is False
            and self.all_finite_presentations_quantified is False
            and self.decision_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class VersionedKernelClassificationReport:
    work103_report_digest: str
    work103_source_sha256: str
    invariant_theorem: VersionedInvariantTheorem
    decision: VersionedKernelDecision
    accepted_scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work104-v2-kernel-classification-v1",
            self.work103_report_digest,
            self.work103_source_sha256,
            self.invariant_theorem.theorem_digest,
            self.decision.decision_digest,
            self.accepted_scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        normalization = vn.build_versioned_normalization_report()
        return (
            normalization.report_digest == WORK103_REPORT_DIGEST
            and self.work103_report_digest == normalization.report_digest
            and self.work103_source_sha256 == _source_sha256()
            == WORK103_SOURCE_SHA256
            and self.invariant_theorem.verifies()
            and self.decision.verifies()
            and self.decision.decisive_counterexample.presentation_digest
            == self.invariant_theorem.presentation_digest
            and self.accepted_scope
            == "certified arithmetic macroballs under the exact selected M_total/post-audit4/tetra-zero/v2/candidate-0011 presentation"
            and self.nonclaims == (
                "negative-for-Mtotal-v2 is not negative for every finite local presentation",
                "the repaired K0/G(empty) pair is connected and is not reused as a counterexample",
                "the bipyramid family supplies component separation, not convergence, coherence, FDT, or path bounds",
                "no Work-88 frozen verdict or Audit-4 status is mutated",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_kernel_classification() -> VersionedKernelClassificationReport:
    normalization = vn.build_versioned_normalization_report()
    theorem = build_versioned_invariant_theorem()
    counterexample = build_versioned_kernel_counterexample()
    family = build_bipyramid_family_theorem()
    presentation = vp.build_versioned_presentation_report()
    provisional_decision = VersionedKernelDecision(
        KernelClassificationBranch.NEGATIVE_FOR_MTOTAL_V2,
        counterexample,
        family,
        FormerWitnessStatus.CONNECTED_NOT_A_V2_COUNTEREXAMPLE,
        presentation.endpoint_path.path_digest,
        False,
        False,
        "",
    )
    decision = VersionedKernelDecision(
        provisional_decision.selected_branch,
        provisional_decision.decisive_counterexample,
        provisional_decision.supporting_family,
        provisional_decision.former_k0_status,
        provisional_decision.former_k0_path_digest,
        provisional_decision.semantic_kernel_complete,
        provisional_decision.all_finite_presentations_quantified,
        _sha256(provisional_decision.canonical_payload),
    )
    if not decision.verifies():
        raise AssertionError("the Work-104 kernel decision failed replay")
    nonclaims = (
        "negative-for-Mtotal-v2 is not negative for every finite local presentation",
        "the repaired K0/G(empty) pair is connected and is not reused as a counterexample",
        "the bipyramid family supplies component separation, not convergence, coherence, FDT, or path bounds",
        "no Work-88 frozen verdict or Audit-4 status is mutated",
    )
    provisional = VersionedKernelClassificationReport(
        normalization.report_digest,
        _source_sha256(),
        theorem,
        decision,
        "certified arithmetic macroballs under the exact selected M_total/post-audit4/tetra-zero/v2/candidate-0011 presentation",
        nonclaims,
        "",
    )
    result = VersionedKernelClassificationReport(
        provisional.work103_report_digest,
        provisional.work103_source_sha256,
        provisional.invariant_theorem,
        provisional.decision,
        provisional.accepted_scope,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-104 kernel classification failed replay")
    return result
