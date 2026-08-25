"""Work 119 canonical normal-coordinate and choice-diagram certificates.

Lean proves the universal statements: the normal-coordinate functor factors
through the discrete category of realized coefficients, every selected
Work-117 functor is naturally isomorphic to it, the Work-118 comparisons form
a codiscrete diagram trivialized at that canonical functor, and all parallel
literal paths have equal Morse images.  This module supplies finite exact
nonvacuity and mutation evidence only.

In particular, the seven registered-reverse/formal-inverse rows below are
distinct reduced words in the executable literal free groupoid.  They are not
promoted to a formal Lean proof of nonfaithfulness, and no source two-cell is
created from their common endpoints.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import hashlib
from pathlib import Path

from . import arithmetic_macroball as am
from . import kernel_falsifier as kf
from . import literal_fibred_disposition as lf
from . import morse_localization as ml
from . import proof_relevant_localization as pr
from . import proof_relevant_choice_coherence as pc


__all__ = [
    "CHOICE_FREE_LOCALIZATION_IDENTIFIER",
    "NormalCoordinateGeneratorCertificate",
    "SelectedThetaFactorizationCertificate",
    "FiniteChoiceDiagramCertificate",
    "ParallelPathImageCertificate",
    "ChoiceFreeLocalizationReport",
    "build_normal_coordinate_generator",
    "build_selected_theta_factorization",
    "build_finite_choice_diagram",
    "build_parallel_path_image",
    "build_choice_free_localization_report",
]


CHOICE_FREE_LOCALIZATION_IDENTIFIER = (
    "M_path/choice-free-normal-coordinate/codiscrete-trivialization/v1"
)

FROZEN_SOURCE_PINS = (
    (
        "apoly/proof_relevant_localization.py",
        "8ff62d5da413db91187e27811300e752d513969e4c9d20bf8e176cc4da42e3a0",
    ),
    (
        "apoly/proof_relevant_choice_coherence.py",
        "6f5ef8354c79450f14c39323aaf715bb4bd798972561b9008f85c116ef768790",
    ),
    (
        "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean",
        "3d032108a2361fec1ccaed394900e733e2f393fcebb0aa44808eac7051b185ed",
    ),
    (
        "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean",
        "ec8f31a3334c8d748470f63421a5a80282add1bd65773b8811535c3f5c969758",
    ),
    (
        "env-lean/EnvLean/ChoiceFreeLocalization.lean",
        "5f366e348fa5214fd0ad47f284707be5a4b499880261145d85425695ef008a0e",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    return pr._sha256(payload)


def _exact(left: object, right: object) -> bool:
    return pr._exact_payload_equal(left, right)


def _pins_verify(pins: object) -> bool:
    if type(pins) is not tuple or not _exact(pins, FROZEN_SOURCE_PINS):
        return False
    for relative, expected in pins:
        if type(relative) is not str or not pr._is_sha256_digest(expected):
            return False
        path = _root() / relative
        try:
            if (
                not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest() != expected
            ):
                return False
        except OSError:
            return False
    return True


def _slot_representatives() -> tuple[tuple[str, lf.V31TotalStep], ...]:
    rows = pc._slot_representatives()
    if type(rows) is not tuple or len(rows) != 21:
        raise AssertionError("the frozen Work117 inventory no longer has 21 slots")
    return rows


def _slot_matches(slot_id: object, generator: object) -> bool:
    return any(
        type(slot_id) is str
        and slot_id == expected_slot
        and _exact(generator, expected_generator)
        for expected_slot, expected_generator in _slot_representatives()
    )


def _theta_path(
    object_: kf.CertifiedGBallObject,
    section: pc.ChoiceSection,
) -> pr.MorseFreePath:
    if type(section) is not pc.ChoiceSection:
        raise TypeError("theta needs one exact Work118 section")
    sdr = pc.choice_section_sdr(object_, section)
    return pr._seal_morse_path(
        pc._localized_original(sdr),
        pc._localized_normal(sdr.target),
        (pc._contraction(sdr),),
    )


def _normal_for(
    object_: kf.CertifiedGBallObject,
    section: pc.ChoiceSection,
) -> ml.LocalizedObject:
    return pc._localized_normal(pc.choice_section_sdr(object_, section).target)


_NORMAL_VALID_CACHE: dict[str, "NormalCoordinateGeneratorCertificate"] = {}


@dataclass(frozen=True)
class NormalCoordinateGeneratorCertificate:
    slot_id: str
    generator: lf.V31TotalStep
    common_normal: ml.LocalizedObject
    normal_path: pr.MorseFreePath
    exact_coefficient_preserved: bool
    section_independent: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work119-normal-coordinate-generator-v1",
            self.slot_id,
            self.generator.admission_digest,
            self.common_normal.object_digest,
            self.normal_path.path_digest,
            self.exact_coefficient_preserved,
            self.section_independent,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _NORMAL_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.slot_id) is not str
            or type(self.generator) is not lf.V31TotalStep
            or type(self.common_normal) is not ml.LocalizedObject
            or type(self.normal_path) is not pr.MorseFreePath
            or not self.common_normal.verifies()
            or not self.normal_path.verifies()
            or not _slot_matches(self.slot_id, self.generator)
        ):
            return False
        try:
            normals = tuple(
                (_normal_for(self.generator.source, section),
                 _normal_for(self.generator.target, section))
                for section in pc.CHOICE_SECTIONS
            )
            expected_normal = normals[0][0]
            expected_path = pr.morse_identity(expected_normal)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            all(_exact(left, expected_normal) and _exact(right, expected_normal)
                for left, right in normals)
            and _exact(self.common_normal, expected_normal)
            and _exact(self.normal_path, expected_path)
            and self.normal_path.length == 0
            and pr._step_preserves_component_key(self.generator)
            and self.exact_coefficient_preserved is True
            and self.section_independent is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_normal_coordinate_generator(
    slot_id: str,
    generator: lf.V31TotalStep,
) -> NormalCoordinateGeneratorCertificate:
    if not _slot_matches(slot_id, generator):
        raise TypeError("a normal-coordinate row needs one exact frozen slot")
    normals = tuple(
        (_normal_for(generator.source, section),
         _normal_for(generator.target, section))
        for section in pc.CHOICE_SECTIONS
    )
    common = normals[0][0]
    if not all(_exact(left, common) and _exact(right, common)
               for left, right in normals):
        raise AssertionError("a literal generator lost its exact normal coordinate")
    if not pr._step_preserves_component_key(generator):
        raise AssertionError("a literal generator lost its exact coefficient")
    normal_path = pr.morse_identity(common)
    provisional = NormalCoordinateGeneratorCertificate(
        slot_id, generator, common, normal_path, True, True, ""
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the normal-coordinate row failed replay")
    _NORMAL_VALID_CACHE[result.certificate_digest] = result
    return result


_THETA_VALID_CACHE: dict[str, "SelectedThetaFactorizationCertificate"] = {}


@dataclass(frozen=True)
class SelectedThetaFactorizationCertificate:
    slot_id: str
    section: pc.ChoiceSection
    generator: lf.V31TotalStep
    normal_coordinate: NormalCoordinateGeneratorCertificate
    selected_roof: pc.SectionedLiteralGeneratorMorseRoof
    source_theta: pr.MorseFreePath
    target_theta: pr.MorseFreePath
    roof_then_target_theta: pr.MorseFreePath
    source_theta_then_normal: pr.MorseFreePath
    common_reduced_path: pr.MorseFreePath
    factorization_holds: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work119-selected-theta-factorization-v1",
            self.slot_id,
            self.section.value,
            self.generator.admission_digest,
            self.normal_coordinate.certificate_digest,
            self.selected_roof.roof_digest,
            self.source_theta.path_digest,
            self.target_theta.path_digest,
            self.roof_then_target_theta.path_digest,
            self.source_theta_then_normal.path_digest,
            self.common_reduced_path.path_digest,
            self.factorization_holds,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _THETA_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.slot_id) is not str
            or type(self.section) is not pc.ChoiceSection
            or type(self.generator) is not lf.V31TotalStep
            or type(self.normal_coordinate) is not NormalCoordinateGeneratorCertificate
            or type(self.selected_roof) is not pc.SectionedLiteralGeneratorMorseRoof
            or any(type(path) is not pr.MorseFreePath or not path.verifies()
                   for path in (
                       self.source_theta,
                       self.target_theta,
                       self.roof_then_target_theta,
                       self.source_theta_then_normal,
                       self.common_reduced_path,
                   ))
            or not _slot_matches(self.slot_id, self.generator)
        ):
            return False
        try:
            normal = build_normal_coordinate_generator(
                self.slot_id, self.generator
            )
            roof = pc.build_sectioned_generator_morse_roof(
                self.section, self.generator
            )
            source_theta = _theta_path(self.generator.source, self.section)
            target_theta = _theta_path(self.generator.target, self.section)
            left = pr.morse_compose(roof.mapped_path, target_theta)
            right = pr.morse_compose(source_theta, normal.normal_path)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(self.normal_coordinate, normal)
            and _exact(self.selected_roof, roof)
            and _exact(self.source_theta, source_theta)
            and _exact(self.target_theta, target_theta)
            and _exact(self.roof_then_target_theta, left)
            and _exact(self.source_theta_then_normal, right)
            and _exact(self.common_reduced_path, source_theta)
            and pr.morse_paths_equal(left, right)
            and _exact(left.reduced_edges, source_theta.reduced_edges)
            and _exact(right.reduced_edges, source_theta.reduced_edges)
            and self.factorization_holds is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_selected_theta_factorization(
    slot_id: str,
    generator: lf.V31TotalStep,
    section: pc.ChoiceSection,
) -> SelectedThetaFactorizationCertificate:
    if type(section) is not pc.ChoiceSection or not _slot_matches(
        slot_id, generator
    ):
        raise TypeError("theta factorization needs an exact section and slot")
    normal = build_normal_coordinate_generator(slot_id, generator)
    roof = pc.build_sectioned_generator_morse_roof(section, generator)
    source_theta = _theta_path(generator.source, section)
    target_theta = _theta_path(generator.target, section)
    left = pr.morse_compose(roof.mapped_path, target_theta)
    right = pr.morse_compose(source_theta, normal.normal_path)
    if not pr.morse_paths_equal(left, right):
        raise AssertionError("the selected roof did not factor through theta")
    provisional = SelectedThetaFactorizationCertificate(
        slot_id,
        section,
        generator,
        normal,
        roof,
        source_theta,
        target_theta,
        left,
        right,
        source_theta,
        True,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the selected theta-factorization row failed replay")
    _THETA_VALID_CACHE[result.certificate_digest] = result
    return result


_DIAGRAM_VALID_CACHE: dict[str, "FiniteChoiceDiagramCertificate"] = {}


@dataclass(frozen=True)
class FiniteChoiceDiagramCertificate:
    literal_object: kf.CertifiedGBallObject
    sections: tuple[pc.ChoiceSection, ...]
    theta_paths: tuple[pr.MorseFreePath, ...]
    change_cells: tuple[pc.ChoiceChangeMorseCell, ...]
    eta_factorization_holds: tuple[bool, ...]
    identity_holds: tuple[bool, ...]
    cocycle_holds: tuple[bool, ...]
    trivialization_naturality_holds: tuple[bool, ...]
    common_normal: ml.LocalizedObject
    constant_diagram_uses_base_section: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work119-finite-choice-diagram-v1",
            pc._literal_object_token(self.literal_object),
            tuple(section.value for section in self.sections),
            tuple(path.path_digest for path in self.theta_paths),
            tuple(cell.cell_digest for cell in self.change_cells),
            self.eta_factorization_holds,
            self.identity_holds,
            self.cocycle_holds,
            self.trivialization_naturality_holds,
            self.common_normal.object_digest,
            self.constant_diagram_uses_base_section,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _DIAGRAM_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.literal_object) is not kf.CertifiedGBallObject
            or type(self.sections) is not tuple
            or not _exact(self.sections, pc.CHOICE_SECTIONS)
            or type(self.theta_paths) is not tuple
            or type(self.change_cells) is not tuple
            or type(self.eta_factorization_holds) is not tuple
            or type(self.identity_holds) is not tuple
            or type(self.cocycle_holds) is not tuple
            or type(self.trivialization_naturality_holds) is not tuple
            or type(self.common_normal) is not ml.LocalizedObject
            or type(self.constant_diagram_uses_base_section) is not bool
        ):
            return False
        try:
            theta = tuple(
                _theta_path(self.literal_object, section)
                for section in pc.CHOICE_SECTIONS
            )
            changes = tuple(
                pc.build_choice_change_cell(self.literal_object, left, right)
                for left in pc.CHOICE_SECTIONS
                for right in pc.CHOICE_SECTIONS
            )
            factorization = tuple(
                pr.morse_paths_equal(
                    pr.morse_compose(theta[i], pr.morse_inverse(theta[j])),
                    changes[3 * i + j].comparison_path,
                )
                for i in range(3) for j in range(3)
            )
            identity = tuple(
                pr.morse_paths_equal(
                    changes[3 * i + i].comparison_path,
                    pr.morse_identity(changes[3 * i + i].comparison_path.source),
                )
                for i in range(3)
            )
            cocycle = tuple(
                pr.morse_paths_equal(
                    pr.morse_compose(
                        changes[3 * i + j].comparison_path,
                        changes[3 * j + k].comparison_path,
                    ),
                    changes[3 * i + k].comparison_path,
                )
                for i in range(3) for j in range(3) for k in range(3)
            )
            trivialization = tuple(
                pr.morse_paths_equal(
                    pr.morse_compose(
                        changes[3 * i + j].comparison_path, theta[j]
                    ),
                    theta[i],
                )
                for i in range(3) for j in range(3)
            )
            normals = tuple(
                _normal_for(self.literal_object, section)
                for section in pc.CHOICE_SECTIONS
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            len(self.theta_paths) == 3
            and len(self.change_cells) == 9
            and all(type(path) is pr.MorseFreePath and path.verifies()
                    for path in self.theta_paths)
            and all(type(cell) is pc.ChoiceChangeMorseCell and cell.verifies()
                    for cell in self.change_cells)
            and _exact(self.theta_paths, theta)
            and _exact(self.change_cells, changes)
            and _exact(self.eta_factorization_holds, factorization)
            and _exact(self.identity_holds, identity)
            and _exact(self.cocycle_holds, cocycle)
            and _exact(self.trivialization_naturality_holds, trivialization)
            and all(value is True for value in (
                *self.eta_factorization_holds,
                *self.identity_holds,
                *self.cocycle_holds,
                *self.trivialization_naturality_holds,
            ))
            and all(_exact(normal, normals[0]) for normal in normals)
            and _exact(self.common_normal, normals[0])
            and self.constant_diagram_uses_base_section is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_finite_choice_diagram(
    object_: kf.CertifiedGBallObject,
) -> FiniteChoiceDiagramCertificate:
    theta = tuple(
        _theta_path(object_, section) for section in pc.CHOICE_SECTIONS
    )
    changes = tuple(
        pc.build_choice_change_cell(object_, left, right)
        for left in pc.CHOICE_SECTIONS
        for right in pc.CHOICE_SECTIONS
    )
    factorization = tuple(
        pr.morse_paths_equal(
            pr.morse_compose(theta[i], pr.morse_inverse(theta[j])),
            changes[3 * i + j].comparison_path,
        )
        for i in range(3) for j in range(3)
    )
    identity = tuple(
        pr.morse_paths_equal(
            changes[3 * i + i].comparison_path,
            pr.morse_identity(changes[3 * i + i].comparison_path.source),
        )
        for i in range(3)
    )
    cocycle = tuple(
        pr.morse_paths_equal(
            pr.morse_compose(
                changes[3 * i + j].comparison_path,
                changes[3 * j + k].comparison_path,
            ),
            changes[3 * i + k].comparison_path,
        )
        for i in range(3) for j in range(3) for k in range(3)
    )
    trivialization = tuple(
        pr.morse_paths_equal(
            pr.morse_compose(changes[3 * i + j].comparison_path, theta[j]),
            theta[i],
        )
        for i in range(3) for j in range(3)
    )
    normals = tuple(_normal_for(object_, section) for section in pc.CHOICE_SECTIONS)
    if not all((*factorization, *identity, *cocycle, *trivialization)):
        raise AssertionError("the finite choice diagram failed a strict law")
    if not all(_exact(normal, normals[0]) for normal in normals):
        raise AssertionError("the constant normal depended on a section")
    provisional = FiniteChoiceDiagramCertificate(
        object_,
        pc.CHOICE_SECTIONS,
        theta,
        changes,
        factorization,
        identity,
        cocycle,
        trivialization,
        normals[0],
        False,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the finite choice diagram failed replay")
    _DIAGRAM_VALID_CACHE[result.certificate_digest] = result
    return result


def _registered_reverse_pairs(
) -> tuple[tuple[str, lf.V31TotalStep, str, lf.V31TotalStep], ...]:
    def registered_inverse(left: lf.V31TotalStep,
                           right: lf.V31TotalStep) -> bool:
        if (
            type(left) is not lf.V31TotalStep
            or type(right) is not lf.V31TotalStep
            or left.kind is not right.kind
            or not _exact(left.source, right.target)
            or not _exact(left.target, right.source)
        ):
            return False
        if left.kind is lf.V31StepKind.VERTICAL:
            try:
                return _exact(left.vertical_occurrence.inverse(),
                              right.vertical_occurrence)
            except (TypeError, ValueError, AssertionError, AttributeError):
                return False
        if left.kind is lf.V31StepKind.V2_HORIZONTAL:
            return (
                left.v2_horizontal.inverse_identifier
                    == right.v2_horizontal.identifier
                and right.v2_horizontal.inverse_identifier
                    == left.v2_horizontal.identifier
            )
        if left.kind is lf.V31StepKind.ZERO_PACHNER:
            return (
                lf.cz._inverse_kind(left.zero_pachner.occurrence.kind)
                    is right.zero_pachner.occurrence.kind
                and lf.cz._inverse_kind(right.zero_pachner.occurrence.kind)
                    is left.zero_pachner.occurrence.kind
            )
        if left.kind is lf.V31StepKind.WALLET_COMPOUND:
            return (
                lf.dw._inverse_kind(left.wallet_compound.occurrence.kind)
                    is right.wallet_compound.occurrence.kind
                and lf.dw._inverse_kind(right.wallet_compound.occurrence.kind)
                    is left.wallet_compound.occurrence.kind
            )
        return False

    rows = _slot_representatives()
    pairs: list[tuple[str, lf.V31TotalStep, str, lf.V31TotalStep]] = []
    for index, (left_slot, left) in enumerate(rows):
        for right_slot, right in rows[index + 1:]:
            if registered_inverse(left, right):
                pairs.append((left_slot, left, right_slot, right))
    result = tuple(pairs)
    if len(result) != 7:
        raise AssertionError("the frozen panel no longer has seven reverse pairs")
    return result


def _literal_generator_path(generator: lf.V31TotalStep) -> pr.LiteralFreePath:
    occurrence = pr.literal_generator(generator)
    return pr._seal_literal_path(
        generator.source, generator.target, (occurrence,)
    )


def _map_sectioned_path(
    path: pr.LiteralFreePath,
    section: pc.ChoiceSection,
) -> pr.MorseFreePath:
    if (
        type(path) is not pr.LiteralFreePath
        or not path.verifies()
        or type(section) is not pc.ChoiceSection
    ):
        raise TypeError("a sectioned map needs an exact literal path and section")
    result = pr.morse_identity(
        pc._localized_original(pc.choice_section_sdr(path.source, section))
    )
    for occurrence in path.occurrences:
        roof = pc.build_sectioned_generator_morse_roof(
            section, occurrence.generator
        ).mapped_path
        image = (
            roof
            if occurrence.traversal is pr.LiteralTraversal.FORWARD
            else pr.morse_inverse(roof)
        )
        result = pr.morse_compose(result, image)
    expected_target = pc._localized_original(
        pc.choice_section_sdr(path.target, section)
    )
    if not _exact(result.target, expected_target):
        raise AssertionError("a sectioned path map lost its exact target")
    return result


_PARALLEL_VALID_CACHE: dict[str, "ParallelPathImageCertificate"] = {}


@dataclass(frozen=True)
class ParallelPathImageCertificate:
    forward_slot_id: str
    registered_reverse_slot_id: str
    forward_generator: lf.V31TotalStep
    registered_reverse_generator: lf.V31TotalStep
    forward_path: pr.LiteralFreePath
    formal_inverse_reverse_path: pr.LiteralFreePath
    forward_images: tuple[pr.MorseFreePath, ...]
    reverse_images: tuple[pr.MorseFreePath, ...]
    source_reduced_words_distinct: bool
    image_equalities: tuple[bool, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work119-parallel-path-image-v1",
            self.forward_slot_id,
            self.registered_reverse_slot_id,
            self.forward_generator.admission_digest,
            self.registered_reverse_generator.admission_digest,
            self.forward_path.path_digest,
            self.formal_inverse_reverse_path.path_digest,
            tuple(path.path_digest for path in self.forward_images),
            tuple(path.path_digest for path in self.reverse_images),
            self.source_reduced_words_distinct,
            self.image_equalities,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _PARALLEL_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        expected_pair = next((row for row in _registered_reverse_pairs()
            if row[0] == self.forward_slot_id
            and row[2] == self.registered_reverse_slot_id), None)
        if (
            expected_pair is None
            or type(self.forward_generator) is not lf.V31TotalStep
            or type(self.registered_reverse_generator) is not lf.V31TotalStep
            or type(self.forward_path) is not pr.LiteralFreePath
            or type(self.formal_inverse_reverse_path) is not pr.LiteralFreePath
            or type(self.forward_images) is not tuple
            or type(self.reverse_images) is not tuple
            or type(self.image_equalities) is not tuple
            or type(self.source_reduced_words_distinct) is not bool
        ):
            return False
        try:
            _, forward, _, reverse = expected_pair
            forward_path = _literal_generator_path(forward)
            inverse_reverse = pr.literal_inverse(_literal_generator_path(reverse))
            forward_images = tuple(
                _map_sectioned_path(forward_path, section)
                for section in pc.CHOICE_SECTIONS
            )
            reverse_images = tuple(
                _map_sectioned_path(inverse_reverse, section)
                for section in pc.CHOICE_SECTIONS
            )
            equalities = tuple(
                pr.morse_paths_equal(left, right)
                for left, right in zip(forward_images, reverse_images)
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(self.forward_generator, forward)
            and _exact(self.registered_reverse_generator, reverse)
            and self.forward_path.verifies()
            and self.formal_inverse_reverse_path.verifies()
            and _exact(self.forward_path, forward_path)
            and _exact(self.formal_inverse_reverse_path, inverse_reverse)
            and _exact(self.forward_path.source, self.formal_inverse_reverse_path.source)
            and _exact(self.forward_path.target, self.formal_inverse_reverse_path.target)
            and not pr.literal_paths_equal(
                self.forward_path, self.formal_inverse_reverse_path
            )
            and self.source_reduced_words_distinct is True
            and len(self.forward_images) == len(self.reverse_images) == 3
            and all(path.verifies() for path in (
                *self.forward_images, *self.reverse_images
            ))
            and _exact(self.forward_images, forward_images)
            and _exact(self.reverse_images, reverse_images)
            and _exact(self.image_equalities, equalities)
            and all(value is True for value in self.image_equalities)
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_parallel_path_image(
    forward_slot_id: str,
    registered_reverse_slot_id: str,
) -> ParallelPathImageCertificate:
    pair = next((row for row in _registered_reverse_pairs()
        if row[0] == forward_slot_id and row[2] == registered_reverse_slot_id), None)
    if pair is None:
        raise TypeError("a parallel-image row needs one frozen reverse pair")
    _, forward, _, reverse = pair
    forward_path = _literal_generator_path(forward)
    inverse_reverse = pr.literal_inverse(_literal_generator_path(reverse))
    if pr.literal_paths_equal(forward_path, inverse_reverse):
        raise AssertionError("the two source words unexpectedly freely reduced equal")
    forward_images = tuple(
        _map_sectioned_path(forward_path, section)
        for section in pc.CHOICE_SECTIONS
    )
    reverse_images = tuple(
        _map_sectioned_path(inverse_reverse, section)
        for section in pc.CHOICE_SECTIONS
    )
    equalities = tuple(
        pr.morse_paths_equal(left, right)
        for left, right in zip(forward_images, reverse_images)
    )
    if equalities != (True, True, True):
        raise AssertionError("a section failed the parallel-image equality")
    provisional = ParallelPathImageCertificate(
        forward_slot_id,
        registered_reverse_slot_id,
        forward,
        reverse,
        forward_path,
        inverse_reverse,
        forward_images,
        reverse_images,
        True,
        equalities,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the parallel-path image row failed replay")
    _PARALLEL_VALID_CACHE[result.certificate_digest] = result
    return result


_REPORT_VALID_CACHE: dict[str, "ChoiceFreeLocalizationReport"] = {}


@dataclass(frozen=True)
class ChoiceFreeLocalizationReport:
    identifier: str
    predecessor_identifier: str
    source_pins: tuple[tuple[str, str], ...]
    inventory_digest: str
    covered_slot_ids: tuple[str, ...]
    normal_rows: tuple[NormalCoordinateGeneratorCertificate, ...]
    theta_rows: tuple[SelectedThetaFactorizationCertificate, ...]
    finite_diagram: FiniteChoiceDiagramCertificate
    parallel_rows: tuple[ParallelPathImageCertificate, ...]
    formal_normal_coordinate_functor: bool
    formal_discrete_factorization: bool
    formal_selected_natural_isomorphism: bool
    formal_eta_factorization: bool
    formal_codiscrete_choice_diagram: bool
    formal_constant_trivialization: bool
    formal_parallel_path_image_equality: bool
    formal_pi0_eq_c: bool
    formal_pi0_surjective: bool
    formal_pi0_not_injective: bool
    formal_pi0_not_bijective: bool
    finite_parallel_panel_is_universal: bool
    finite_distinct_words_promoted_to_formal_nonfaithfulness: bool
    source_paths_declared_equal: bool
    target_homs_declared_subsingleton: bool
    selected_functors_declared_equal: bool
    unique_trivialization_claimed: bool
    automorphism_natural_selector_claimed: bool
    different_choice_families_compared: bool
    relation_cells_attached: bool
    higher_coherence_claimed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work119-choice-free-localization-report-v1",
            self.identifier,
            self.predecessor_identifier,
            self.source_pins,
            self.inventory_digest,
            self.covered_slot_ids,
            tuple(row.certificate_digest for row in self.normal_rows),
            tuple(row.certificate_digest for row in self.theta_rows),
            self.finite_diagram.certificate_digest,
            tuple(row.certificate_digest for row in self.parallel_rows),
            self.formal_normal_coordinate_functor,
            self.formal_discrete_factorization,
            self.formal_selected_natural_isomorphism,
            self.formal_eta_factorization,
            self.formal_codiscrete_choice_diagram,
            self.formal_constant_trivialization,
            self.formal_parallel_path_image_equality,
            self.formal_pi0_eq_c,
            self.formal_pi0_surjective,
            self.formal_pi0_not_injective,
            self.formal_pi0_not_bijective,
            self.finite_parallel_panel_is_universal,
            self.finite_distinct_words_promoted_to_formal_nonfaithfulness,
            self.source_paths_declared_equal,
            self.target_homs_declared_subsingleton,
            self.selected_functors_declared_equal,
            self.unique_trivialization_claimed,
            self.automorphism_natural_selector_claimed,
            self.different_choice_families_compared,
            self.relation_cells_attached,
            self.higher_coherence_claimed,
        )

    def verifies(self) -> bool:
        if (
            not pr._is_sha256_digest(self.report_digest)
            or not pr._is_sha256_digest(self.inventory_digest)
        ):
            return False
        if (
            type(self) is not ChoiceFreeLocalizationReport
            or type(self.identifier) is not str
            or type(self.predecessor_identifier) is not str
            or type(self.source_pins) is not tuple
            or type(self.covered_slot_ids) is not tuple
            or type(self.normal_rows) is not tuple
            or not all(
                type(row) is NormalCoordinateGeneratorCertificate
                for row in self.normal_rows
            )
            or type(self.theta_rows) is not tuple
            or not all(
                type(row) is SelectedThetaFactorizationCertificate
                for row in self.theta_rows
            )
            or type(self.finite_diagram) is not FiniteChoiceDiagramCertificate
            or type(self.parallel_rows) is not tuple
            or not all(
                type(row) is ParallelPathImageCertificate
                for row in self.parallel_rows
            )
        ):
            return False
        try:
            cached = _REPORT_VALID_CACHE.get(self.report_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return (
                _pins_verify(self.source_pins)
                and pc._pins_verify(pc.FROZEN_SOURCE_PINS)
                and pr._pins_verify(pr.FROZEN_SOURCE_PINS)
                and (self is cached or _exact(self, cached))
            )
        try:
            slots = _slot_representatives()
            inventory = lf.build_generator_inventory()
            reverse_pairs = _registered_reverse_pairs()
            expected_normal_keys = tuple(
                (slot, generator) for slot, generator in slots
            )
            stored_normal_keys = tuple(
                (row.slot_id, row.generator) for row in self.normal_rows
            )
            expected_theta_keys = tuple(
                (section, slot, generator)
                for section in pc.CHOICE_SECTIONS
                for slot, generator in slots
            )
            stored_theta_keys = tuple(
                (row.section, row.slot_id, row.generator)
                for row in self.theta_rows
            )
            expected_parallel_keys = tuple(
                (left_slot, right_slot)
                for left_slot, _, right_slot, _ in reverse_pairs
            )
            stored_parallel_keys = tuple(
                (row.forward_slot_id, row.registered_reverse_slot_id)
                for row in self.parallel_rows
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        boundary = (
            self.identifier == CHOICE_FREE_LOCALIZATION_IDENTIFIER
            and self.predecessor_identifier
                == pc.PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER
            and _pins_verify(self.source_pins)
            and pc._pins_verify(pc.FROZEN_SOURCE_PINS)
            and pr._pins_verify(pr.FROZEN_SOURCE_PINS)
            and _exact(self.inventory_digest, inventory.inventory_digest)
            and _exact(self.covered_slot_ids,
                       tuple(slot for slot, _ in slots))
            and len(self.normal_rows) == 21
            and len(self.theta_rows) == 63
            and len(self.parallel_rows) == 7
            and _exact(stored_normal_keys, expected_normal_keys)
            and _exact(stored_theta_keys, expected_theta_keys)
            and _exact(stored_parallel_keys, expected_parallel_keys)
            and self.formal_normal_coordinate_functor is True
            and self.formal_discrete_factorization is True
            and self.formal_selected_natural_isomorphism is True
            and self.formal_eta_factorization is True
            and self.formal_codiscrete_choice_diagram is True
            and self.formal_constant_trivialization is True
            and self.formal_parallel_path_image_equality is True
            and self.formal_pi0_eq_c is True
            and self.formal_pi0_surjective is True
            and self.formal_pi0_not_injective is True
            and self.formal_pi0_not_bijective is True
            and self.finite_parallel_panel_is_universal is False
            and self.finite_distinct_words_promoted_to_formal_nonfaithfulness
                is False
            and self.source_paths_declared_equal is False
            and self.target_homs_declared_subsingleton is False
            and self.selected_functors_declared_equal is False
            and self.unique_trivialization_claimed is False
            and self.automorphism_natural_selector_claimed is False
            and self.different_choice_families_compared is False
            and self.relation_cells_attached is False
            and self.higher_coherence_claimed is False
        )
        return (
            boundary
            and self.report_digest == _sha256(self.canonical_payload)
            and self.finite_diagram.verifies()
            and all(row.verifies() for row in self.normal_rows)
            and all(row.verifies() for row in self.theta_rows)
            and all(row.verifies() for row in self.parallel_rows)
        )


@lru_cache(maxsize=1)
def build_choice_free_localization_report() -> ChoiceFreeLocalizationReport:
    slots = _slot_representatives()
    inventory = lf.build_generator_inventory()
    reverse_pairs = _registered_reverse_pairs()
    normal_rows = tuple(
        build_normal_coordinate_generator(slot, generator)
        for slot, generator in slots
    )
    theta_rows = tuple(
        build_selected_theta_factorization(slot, generator, section)
        for section in pc.CHOICE_SECTIONS
        for slot, generator in slots
    )
    zero_object = lf.certified_object(am.G(()))
    finite_diagram = build_finite_choice_diagram(zero_object)
    parallel_rows = tuple(
        build_parallel_path_image(left_slot, right_slot)
        for left_slot, _, right_slot, _ in reverse_pairs
    )
    provisional = ChoiceFreeLocalizationReport(
        CHOICE_FREE_LOCALIZATION_IDENTIFIER,
        pc.PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER,
        FROZEN_SOURCE_PINS,
        inventory.inventory_digest,
        tuple(slot for slot, _ in slots),
        normal_rows,
        theta_rows,
        finite_diagram,
        parallel_rows,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work119 choice-free report failed replay")
    _REPORT_VALID_CACHE[result.report_digest] = result
    return result
