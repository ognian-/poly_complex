"""Work 118 proof-relevant coherence between fixed Morse choices.

Work 117 chooses one certified tree--cotree SDR for every semantic sphere and
extends its literal-generator roofs to a free-groupoid functor.  This module
keeps three deterministic choice sections ``A``, ``B``, and ``C`` visible.
For two sections ``q`` and ``r``, the component at a literal object is the
exact word

    contract(q); expand(r).

For each of the frozen 21 representative literal slots, both sides of the
naturality square reduce to ``contract(q_source); expand(r_target)``.  The
identity, reversal, and cocycle words are replayed on the canonical zero
tetrahedron.  Lean proves the corresponding natural isomorphism and all four
laws for arbitrary paths and arbitrary selections in one fixed choice family;
the finite Python panel is only an executable nonvacuity witness.

The result does not identify the choice-indexed functors, make the comparison
word an identity for distinct choices, compare different target groupoids, or
assert uniqueness, contractibility, automorphism-natural selection, higher
modifications, occurrence-complete fillers, or global globular coherence.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from pathlib import Path

from . import arithmetic_macroball as am
from . import kernel_falsifier as kf
from . import literal_fibred_disposition as lf
from . import morse_localization as ml
from . import proof_relevant_localization as pr


__all__ = [
    "PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER",
    "ChoiceSection",
    "ChoiceChangeMorseCell",
    "SectionedLiteralGeneratorMorseRoof",
    "GeneratorChoiceNaturalityCertificate",
    "ChoiceCoherenceLawCertificate",
    "ProofRelevantChoiceCoherenceReport",
    "choice_section_sdr",
    "build_choice_change_cell",
    "build_sectioned_generator_morse_roof",
    "build_generator_choice_naturality",
    "build_choice_coherence_laws",
    "build_proof_relevant_choice_coherence_report",
]


PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER = (
    "M_path/proof-relevant-choice-change/natural-iso-cocycle/v1"
)

FROZEN_SOURCE_PINS = (
    (
        "apoly/proof_relevant_localization.py",
        "8ff62d5da413db91187e27811300e752d513969e4c9d20bf8e176cc4da42e3a0",
    ),
    (
        "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean",
        "3d032108a2361fec1ccaed394900e733e2f393fcebb0aa44808eac7051b185ed",
    ),
    (
        "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean",
        "ec8f31a3334c8d748470f63421a5a80282add1bd65773b8811535c3f5c969758",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    return pr._sha256(payload)


def _exact(left: object, right: object) -> bool:
    return pr._exact_payload_equal(left, right)


def _typed_certificate_token(value: object) -> object:
    """Serialize exact certificate syntax with explicit runtime type tags."""

    if is_dataclass(value):
        return (
            "dataclass",
            type(value).__module__,
            type(value).__qualname__,
            tuple(
                (field.name, _typed_certificate_token(getattr(value, field.name)))
                for field in fields(value)
            ),
        )
    if isinstance(value, Enum):
        return (
            "enum",
            type(value).__module__,
            type(value).__qualname__,
            _typed_certificate_token(value.value),
        )
    if isinstance(value, tuple):
        return ("tuple", tuple(_typed_certificate_token(item) for item in value))
    if isinstance(value, list):
        return ("list", tuple(_typed_certificate_token(item) for item in value))
    if isinstance(value, dict):
        items = tuple(
            (_typed_certificate_token(key), _typed_certificate_token(item))
            for key, item in value.items()
        )
        return ("dict", tuple(sorted(items, key=repr)))
    if type(value) in (type(None), bool, int, float, str):
        return (type(value).__name__, value)
    raise TypeError("a certificate token encountered unsupported exact syntax")


_LITERAL_OBJECT_TOKEN_CACHE: dict[int, tuple[kf.CertifiedGBallObject, str]] = {}


def _literal_object_token(value: kf.CertifiedGBallObject) -> str:
    if type(value) is not kf.CertifiedGBallObject:
        raise TypeError("a literal object token needs the exact endpoint type")
    key = id(value)
    cached = _LITERAL_OBJECT_TOKEN_CACHE.get(key)
    if cached is not None:
        if cached[0] is not value:
            raise ValueError("a live literal-object identity key was reused")
        return cached[1]
    token = _sha256((
        "work118-exact-literal-object-token-v1",
        _typed_certificate_token(value),
    ))
    _LITERAL_OBJECT_TOKEN_CACHE[key] = (value, token)
    return token


def _pins_verify(pins: object) -> bool:
    if not _exact(pins, FROZEN_SOURCE_PINS):
        return False
    try:
        return all(
            (_root() / path).is_file()
            and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
            for path, digest in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


class ChoiceSection(str, Enum):
    """Three exact deterministic sections of the Work-113 choice family."""

    A = "min-vertex-min-face-lex-tree"
    B = "canonical-zero-max-max-else-default"
    C = "canonical-zero-min-max-else-default"


CHOICE_SECTIONS = (ChoiceSection.A, ChoiceSection.B, ChoiceSection.C)
CHOICE_NATURALITY_PAIRS = (
    (ChoiceSection.A, ChoiceSection.B),
    (ChoiceSection.B, ChoiceSection.C),
    (ChoiceSection.A, ChoiceSection.C),
)


_CHOICE_SDR_CACHE: dict[
    tuple[str, str],
    tuple[am.SemanticSphere, ChoiceSection, ml.IntegralMorseSDRCertificate],
] = {}


@lru_cache(maxsize=1)
def _canonical_zero_sphere() -> am.SemanticSphere:
    return am.G(()).semantic


def choice_section_sdr(
    object_: kf.CertifiedGBallObject,
    section: ChoiceSection,
) -> ml.IntegralMorseSDRCertificate:
    """Select an exact certified SDR, retaining the section in the cache key."""

    if type(section) is not ChoiceSection:
        raise TypeError("a choice section must be one exact Work118 enum tag")
    sphere = pr._literal_sphere(object_)
    sphere_digest = ml._sphere_literal_digest(sphere)
    if not pr._is_sha256_digest(sphere_digest):
        raise ValueError("the literal sphere did not have an exact digest")
    cache_key = (section.value, sphere_digest)
    cached = _CHOICE_SDR_CACHE.get(cache_key)
    if cached is not None:
        if not _exact((cached[0], cached[1]), (sphere, section)):
            raise ValueError("a sectioned SDR cache key collided on unequal payloads")
        # The cached certificate was replayed before insertion and all of its
        # dataclasses are frozen.  Exact sphere and section comparison above
        # is the collision boundary; replaying the large matrices here would
        # make every naturality square quadratic in certificate size.
        return cached[2]

    chain = ml.semantic_cellular_certificate(sphere)
    # It is enough for the executable sections to differ at one explicit
    # object.  Outside the canonical zero tetrahedron B and C deliberately
    # reuse A.  Lean establishes the theorem for arbitrary sections, so this
    # finite witness need not manufacture expensive alternate matrices at
    # every representative endpoint.
    is_canonical_zero = _exact(sphere, _canonical_zero_sphere())
    if section is ChoiceSection.A or not is_canonical_zero:
        result = pr.selected_morse_sdr(object_)
    elif section is ChoiceSection.B:
        result = ml.build_integral_morse_sdr(
            chain,
            root_vertex_id=max(chain.vertex_ids),
            root_face_id=max(chain.face_ids),
        )
    else:
        result = ml.build_integral_morse_sdr(
            chain,
            root_vertex_id=min(chain.vertex_ids),
            root_face_id=max(chain.face_ids),
        )
    if not pr._sdr_valid(result) or not _exact(result.source, chain):
        raise AssertionError("the deterministic Work118 choice failed SDR replay")
    _CHOICE_SDR_CACHE[cache_key] = (sphere, section, result)
    return result


_LOCALIZED_ORIGINAL_CACHE: dict[
    str, tuple[ml.IntegralMorseSDRCertificate, ml.LocalizedObject]
] = {}
_LOCALIZED_NORMAL_CACHE: dict[
    str, tuple[ml.PolynomialWeightedNormal, ml.LocalizedObject]
] = {}


def _localized_original(
    sdr: ml.IntegralMorseSDRCertificate,
) -> ml.LocalizedObject:
    if type(sdr) is not ml.IntegralMorseSDRCertificate or not pr._sdr_valid(sdr):
        raise TypeError("a Work118 original needs one replayed SDR")
    cached = _LOCALIZED_ORIGINAL_CACHE.get(sdr.sdr_digest)
    if cached is not None:
        if cached[0] is not sdr and not _exact(cached[0], sdr):
            raise ValueError("an original-object cache key collided")
        return cached[1]
    provisional = ml.LocalizedObject(
        ml.LocalizedObjectKind.ORIGINAL, sdr.source.sphere, sdr.target, ""
    )
    result = replace(
        provisional, object_digest=ml._sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work118 original object failed replay")
    _LOCALIZED_ORIGINAL_CACHE[sdr.sdr_digest] = (sdr, result)
    return result


def _localized_normal(
    normal: ml.PolynomialWeightedNormal,
) -> ml.LocalizedObject:
    if type(normal) is not ml.PolynomialWeightedNormal or not normal.verifies():
        raise TypeError("a Work118 normal needs one exact weighted object")
    cached = _LOCALIZED_NORMAL_CACHE.get(normal.object_digest)
    if cached is not None:
        if cached[0] is not normal and not _exact(cached[0], normal):
            raise ValueError("a normal-object cache key collided")
        return cached[1]
    provisional = ml.LocalizedObject(
        ml.LocalizedObjectKind.CRITICAL_NORMAL, None, normal, ""
    )
    result = replace(
        provisional, object_digest=ml._sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work118 critical normal failed replay")
    _LOCALIZED_NORMAL_CACHE[normal.object_digest] = (normal, result)
    return result


_SECTION_EDGE_CACHE: dict[
    tuple[str, str],
    tuple[
        ml.IntegralMorseSDRCertificate,
        ml.LocalizedEdgeDirection,
        ml.LocalizedMorseEdge,
    ],
] = {}


def _section_edge(
    sdr: ml.IntegralMorseSDRCertificate,
    direction: ml.LocalizedEdgeDirection,
) -> ml.LocalizedMorseEdge:
    if (
        type(sdr) is not ml.IntegralMorseSDRCertificate
        or type(direction) is not ml.LocalizedEdgeDirection
        or not pr._is_sha256_digest(sdr.sdr_digest)
    ):
        raise TypeError("a section edge needs one exact SDR and direction")
    key = (sdr.sdr_digest, direction.value)
    cached = _SECTION_EDGE_CACHE.get(key)
    if cached is not None:
        if (
            cached[0] is not sdr
            and not _exact(cached[0], sdr)
        ) or cached[1] is not direction:
            raise ValueError("a section-edge cache key collided on unequal payloads")
        return cached[2]
    original = _localized_original(sdr)
    normal = _localized_normal(sdr.target)
    source, target = (
        (original, normal)
        if direction is ml.LocalizedEdgeDirection.CONTRACT
        else (normal, original)
    )
    provisional = ml.LocalizedMorseEdge(direction, sdr, source, target, "")
    result = replace(
        provisional, edge_digest=ml._sha256(provisional.canonical_payload)
    )
    # This is the exact constructor used by Work 113, but its large SDR has
    # already replayed in ``choice_section_sdr``.  Recheck every remaining
    # field here and register the result in Work117's validation cache so
    # path sealing does not recompute a large tree determinant per edge.
    if not (
        pr._sdr_valid(sdr)
        and source.verifies()
        and target.verifies()
        and _exact(source.weight_key, target.weight_key)
        and result.edge_digest == ml._sha256(result.canonical_payload)
    ):
        raise AssertionError("the exact Work118 section edge failed replay")
    pr._EDGE_VALID_CACHE[result.edge_digest] = (result, True)
    _SECTION_EDGE_CACHE[key] = (sdr, direction, result)
    return result


def _contraction(sdr: ml.IntegralMorseSDRCertificate) -> ml.LocalizedMorseEdge:
    return _section_edge(sdr, ml.LocalizedEdgeDirection.CONTRACT)


def _expansion(sdr: ml.IntegralMorseSDRCertificate) -> ml.LocalizedMorseEdge:
    return _section_edge(sdr, ml.LocalizedEdgeDirection.EXPAND)


_CHANGE_CELL_VALID_CACHE: dict[str, "ChoiceChangeMorseCell"] = {}
_CHANGE_CELL_BUILD_CACHE: dict[
    tuple[str, str, str],
    tuple[
        kf.CertifiedGBallObject,
        ChoiceSection,
        ChoiceSection,
        "ChoiceChangeMorseCell",
    ],
] = {}


@dataclass(frozen=True)
class ChoiceChangeMorseCell:
    """The ordered proof-relevant word ``contract(left); expand(right)``."""

    literal_object: kf.CertifiedGBallObject
    left_section: ChoiceSection
    right_section: ChoiceSection
    left_sdr: ml.IntegralMorseSDRCertificate
    right_sdr: ml.IntegralMorseSDRCertificate
    common_normal: ml.LocalizedObject
    comparison_path: pr.MorseFreePath
    cell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work118-choice-change-morse-cell-v1",
            _literal_object_token(self.literal_object),
            self.left_section.value,
            self.right_section.value,
            self.left_sdr.sdr_digest,
            self.right_sdr.sdr_digest,
            self.common_normal.object_digest,
            self.comparison_path.path_digest,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.cell_digest):
            return False
        try:
            cached = _CHANGE_CELL_VALID_CACHE.get(self.cell_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.literal_object) is not kf.CertifiedGBallObject
            or type(self.left_section) is not ChoiceSection
            or type(self.right_section) is not ChoiceSection
            or type(self.left_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.right_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.common_normal) is not ml.LocalizedObject
            or type(self.comparison_path) is not pr.MorseFreePath
            or not self.comparison_path.verifies()
        ):
            return False
        try:
            expected_left = choice_section_sdr(
                self.literal_object, self.left_section
            )
            expected_right = choice_section_sdr(
                self.literal_object, self.right_section
            )
            left_normal = _localized_normal(expected_left.target)
            right_normal = _localized_normal(expected_right.target)
            expected_path = pr._seal_morse_path(
                _localized_original(expected_left),
                _localized_original(expected_right),
                (_contraction(expected_left), _expansion(expected_right)),
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(self.left_sdr, expected_left)
            and _exact(self.right_sdr, expected_right)
            and _exact(expected_left.source, expected_right.source)
            and _exact(left_normal, right_normal)
            and _exact(self.common_normal, left_normal)
            and _exact(self.comparison_path, expected_path)
            and self.cell_digest == _sha256(self.canonical_payload)
        )


def build_choice_change_cell(
    object_: kf.CertifiedGBallObject,
    left: ChoiceSection,
    right: ChoiceSection,
) -> ChoiceChangeMorseCell:
    if type(left) is not ChoiceSection or type(right) is not ChoiceSection:
        raise TypeError("a change cell needs an ordered pair of exact sections")
    if (
        type(object_) is not kf.CertifiedGBallObject
        or not pr._is_sha256_digest(object_.object_digest)
    ):
        raise TypeError("a change cell needs one exact literal object")
    cache_key = (_literal_object_token(object_), left.value, right.value)
    cached = _CHANGE_CELL_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if (
            (cached[0] is not object_ and not _exact(cached[0], object_))
            or cached[1] is not left
            or cached[2] is not right
        ):
            raise ValueError("a change-cell cache key collided on unequal payloads")
        return cached[3]
    left_sdr = choice_section_sdr(object_, left)
    right_sdr = choice_section_sdr(object_, right)
    left_normal = _localized_normal(left_sdr.target)
    right_normal = _localized_normal(right_sdr.target)
    if not _exact(left_sdr.source, right_sdr.source):
        raise ValueError("choice cells compare SDRs of one exact source sphere")
    if not _exact(left_normal, right_normal):
        raise ValueError("choice cells require one exact critical normal")
    path = pr._seal_morse_path(
        _localized_original(left_sdr),
        _localized_original(right_sdr),
        (_contraction(left_sdr), _expansion(right_sdr)),
    )
    provisional = ChoiceChangeMorseCell(
        object_, left, right, left_sdr, right_sdr, left_normal, path, ""
    )
    result = replace(provisional, cell_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the proof-relevant choice-change cell failed replay")
    _CHANGE_CELL_VALID_CACHE[result.cell_digest] = result
    _CHANGE_CELL_BUILD_CACHE[cache_key] = (object_, left, right, result)
    return result


@dataclass(frozen=True)
class SectionedLiteralGeneratorMorseRoof:
    section: ChoiceSection
    generator: lf.V31TotalStep
    source_sdr: ml.IntegralMorseSDRCertificate
    target_sdr: ml.IntegralMorseSDRCertificate
    common_normal: ml.LocalizedObject
    mapped_path: pr.MorseFreePath
    exact_component_key_preserved: bool
    roof_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work118-sectioned-literal-generator-roof-v1",
            self.section.value,
            self.generator.admission_digest,
            self.source_sdr.sdr_digest,
            self.target_sdr.sdr_digest,
            self.common_normal.object_digest,
            self.mapped_path.path_digest,
            self.exact_component_key_preserved,
        )

    def verifies(self) -> bool:
        if (
            not pr._is_sha256_digest(self.roof_digest)
            or
            type(self.section) is not ChoiceSection
            or type(self.generator) is not lf.V31TotalStep
            or type(self.source_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.target_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.common_normal) is not ml.LocalizedObject
            or type(self.mapped_path) is not pr.MorseFreePath
            or not pr._valid_step(self.generator)
            or not self.mapped_path.verifies()
        ):
            return False
        try:
            expected_source = choice_section_sdr(self.generator.source, self.section)
            expected_target = choice_section_sdr(self.generator.target, self.section)
            source_normal = _localized_normal(expected_source.target)
            target_normal = _localized_normal(expected_target.target)
            expected_path = pr._seal_morse_path(
                _localized_original(expected_source),
                _localized_original(expected_target),
                (_contraction(expected_source), _expansion(expected_target)),
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(self.source_sdr, expected_source)
            and _exact(self.target_sdr, expected_target)
            and pr._step_preserves_component_key(self.generator)
            and _exact(source_normal, target_normal)
            and _exact(self.common_normal, source_normal)
            and _exact(self.mapped_path, expected_path)
            and self.exact_component_key_preserved is True
            and self.roof_digest == _sha256(self.canonical_payload)
        )


_SECTIONED_ROOF_CACHE: dict[
    tuple[str, str],
    tuple[ChoiceSection, lf.V31TotalStep, SectionedLiteralGeneratorMorseRoof],
] = {}


def build_sectioned_generator_morse_roof(
    section: ChoiceSection,
    generator: lf.V31TotalStep,
) -> SectionedLiteralGeneratorMorseRoof:
    if type(section) is not ChoiceSection or not pr._valid_step(generator):
        raise TypeError("a sectioned roof needs one exact section and generator")
    cache_key = (section.value, generator.admission_digest)
    cached = _SECTIONED_ROOF_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is not section or (
            cached[1] is not generator and not _exact(cached[1], generator)
        ):
            raise ValueError("a sectioned roof cache key collided on unequal payloads")
        return cached[2]
    source_sdr = choice_section_sdr(generator.source, section)
    target_sdr = choice_section_sdr(generator.target, section)
    source_normal = _localized_normal(source_sdr.target)
    target_normal = _localized_normal(target_sdr.target)
    if not pr._step_preserves_component_key(generator):
        raise ValueError("the exact generator does not preserve its component key")
    if not _exact(source_normal, target_normal):
        raise AssertionError("a sectioned roof lost its common critical normal")
    path = pr._seal_morse_path(
        _localized_original(source_sdr),
        _localized_original(target_sdr),
        (_contraction(source_sdr), _expansion(target_sdr)),
    )
    provisional = SectionedLiteralGeneratorMorseRoof(
        section, generator, source_sdr, target_sdr, source_normal, path, True, ""
    )
    result = replace(provisional, roof_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the sectioned generator roof failed replay")
    _SECTIONED_ROOF_CACHE[cache_key] = (section, generator, result)
    return result


@lru_cache(maxsize=1)
def _slot_representatives() -> tuple[tuple[str, lf.V31TotalStep], ...]:
    inventory = lf.build_generator_inventory()
    slot_ids = tuple(
        identifier for row in inventory.rows for identifier in row.entry_ids
    )
    representatives = lf.build_representative_steps()
    if len(slot_ids) != 21 or len(representatives) != 21:
        raise AssertionError("the frozen literal inventory no longer has 21 slots")
    return tuple(zip(slot_ids, representatives))


def _slot_matches(slot_id: object, generator: object) -> bool:
    return any(
        type(slot_id) is str
        and slot_id == expected_slot
        and _exact(generator, expected_generator)
        for expected_slot, expected_generator in _slot_representatives()
    )


_NATURALITY_VALID_CACHE: dict[
    str, "GeneratorChoiceNaturalityCertificate"
] = {}


@dataclass(frozen=True)
class GeneratorChoiceNaturalityCertificate:
    slot_id: str
    left_section: ChoiceSection
    right_section: ChoiceSection
    generator: lf.V31TotalStep
    left_roof: SectionedLiteralGeneratorMorseRoof
    right_roof: SectionedLiteralGeneratorMorseRoof
    source_change: ChoiceChangeMorseCell
    target_change: ChoiceChangeMorseCell
    functor_then_change: pr.MorseFreePath
    change_then_functor: pr.MorseFreePath
    common_reduced_path: pr.MorseFreePath
    naturality_holds: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work118-generator-choice-naturality-v1",
            self.slot_id,
            self.left_section.value,
            self.right_section.value,
            self.generator.admission_digest,
            self.left_roof.roof_digest,
            self.right_roof.roof_digest,
            self.source_change.cell_digest,
            self.target_change.cell_digest,
            self.functor_then_change.path_digest,
            self.change_then_functor.path_digest,
            self.common_reduced_path.path_digest,
            self.naturality_holds,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _NATURALITY_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.slot_id) is not str
            or type(self.left_section) is not ChoiceSection
            or type(self.right_section) is not ChoiceSection
            or type(self.generator) is not lf.V31TotalStep
            or type(self.left_roof) is not SectionedLiteralGeneratorMorseRoof
            or type(self.right_roof) is not SectionedLiteralGeneratorMorseRoof
            or type(self.source_change) is not ChoiceChangeMorseCell
            or type(self.target_change) is not ChoiceChangeMorseCell
            or any(
                type(path) is not pr.MorseFreePath or not path.verifies()
                for path in (
                    self.functor_then_change,
                    self.change_then_functor,
                    self.common_reduced_path,
                )
            )
            or not _slot_matches(self.slot_id, self.generator)
        ):
            return False
        try:
            expected_left_roof = build_sectioned_generator_morse_roof(
                self.left_section, self.generator
            )
            expected_right_roof = build_sectioned_generator_morse_roof(
                self.right_section, self.generator
            )
            expected_source_change = build_choice_change_cell(
                self.generator.source, self.left_section, self.right_section
            )
            expected_target_change = build_choice_change_cell(
                self.generator.target, self.left_section, self.right_section
            )
            expected_left_composite = pr.morse_compose(
                expected_left_roof.mapped_path,
                expected_target_change.comparison_path,
            )
            expected_right_composite = pr.morse_compose(
                expected_source_change.comparison_path,
                expected_right_roof.mapped_path,
            )
            expected_common = pr._seal_morse_path(
                expected_left_composite.source,
                expected_left_composite.target,
                (
                    _contraction(expected_left_roof.source_sdr),
                    _expansion(expected_right_roof.target_sdr),
                ),
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(self.left_roof, expected_left_roof)
            and _exact(self.right_roof, expected_right_roof)
            and _exact(self.source_change, expected_source_change)
            and _exact(self.target_change, expected_target_change)
            and _exact(self.functor_then_change, expected_left_composite)
            and _exact(self.change_then_functor, expected_right_composite)
            and _exact(self.common_reduced_path, expected_common)
            and _exact(
                self.functor_then_change.reduced_edges,
                self.common_reduced_path.reduced_edges,
            )
            and _exact(
                self.change_then_functor.reduced_edges,
                self.common_reduced_path.reduced_edges,
            )
            and pr.morse_paths_equal(
                self.functor_then_change, self.change_then_functor
            )
            and self.naturality_holds is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_generator_choice_naturality(
    slot_id: str,
    generator: lf.V31TotalStep,
    left: ChoiceSection,
    right: ChoiceSection,
) -> GeneratorChoiceNaturalityCertificate:
    if (
        type(slot_id) is not str
        or type(left) is not ChoiceSection
        or type(right) is not ChoiceSection
        or not _slot_matches(slot_id, generator)
    ):
        raise TypeError("naturality needs one exact frozen slot and ordered pair")
    left_roof = build_sectioned_generator_morse_roof(left, generator)
    right_roof = build_sectioned_generator_morse_roof(right, generator)
    source_change = build_choice_change_cell(generator.source, left, right)
    target_change = build_choice_change_cell(generator.target, left, right)
    functor_then_change = pr.morse_compose(
        left_roof.mapped_path, target_change.comparison_path
    )
    change_then_functor = pr.morse_compose(
        source_change.comparison_path, right_roof.mapped_path
    )
    common = pr._seal_morse_path(
        functor_then_change.source,
        functor_then_change.target,
        (_contraction(left_roof.source_sdr), _expansion(right_roof.target_sdr)),
    )
    if not pr.morse_paths_equal(functor_then_change, change_then_functor):
        raise AssertionError("the generator naturality words did not cancel")
    provisional = GeneratorChoiceNaturalityCertificate(
        slot_id,
        left,
        right,
        generator,
        left_roof,
        right_roof,
        source_change,
        target_change,
        functor_then_change,
        change_then_functor,
        common,
        True,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the generator choice-naturality row failed replay")
    _NATURALITY_VALID_CACHE[result.certificate_digest] = result
    return result


_COHERENCE_VALID_CACHE: dict[str, "ChoiceCoherenceLawCertificate"] = {}


@dataclass(frozen=True)
class ChoiceCoherenceLawCertificate:
    literal_object: kf.CertifiedGBallObject
    identity_aa: ChoiceChangeMorseCell
    change_ab: ChoiceChangeMorseCell
    change_ba: ChoiceChangeMorseCell
    change_bc: ChoiceChangeMorseCell
    change_ac: ChoiceChangeMorseCell
    identity_path: pr.MorseFreePath
    inverse_ab: pr.MorseFreePath
    composite_ab_bc: pr.MorseFreePath
    identity_holds: bool
    reversal_holds: bool
    cocycle_holds: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work118-choice-coherence-laws-v1",
            _literal_object_token(self.literal_object),
            self.identity_aa.cell_digest,
            self.change_ab.cell_digest,
            self.change_ba.cell_digest,
            self.change_bc.cell_digest,
            self.change_ac.cell_digest,
            self.identity_path.path_digest,
            self.inverse_ab.path_digest,
            self.composite_ab_bc.path_digest,
            self.identity_holds,
            self.reversal_holds,
            self.cocycle_holds,
        )

    def verifies(self) -> bool:
        if not pr._is_sha256_digest(self.certificate_digest):
            return False
        try:
            cached = _COHERENCE_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.literal_object) is not kf.CertifiedGBallObject
            or any(
                type(cell) is not ChoiceChangeMorseCell or not cell.verifies()
                for cell in (
                    self.identity_aa,
                    self.change_ab,
                    self.change_ba,
                    self.change_bc,
                    self.change_ac,
                )
            )
            or any(
                type(path) is not pr.MorseFreePath or not path.verifies()
                for path in (
                    self.identity_path,
                    self.inverse_ab,
                    self.composite_ab_bc,
                )
            )
        ):
            return False
        try:
            expected_cells = (
                build_choice_change_cell(
                    self.literal_object, ChoiceSection.A, ChoiceSection.A
                ),
                build_choice_change_cell(
                    self.literal_object, ChoiceSection.A, ChoiceSection.B
                ),
                build_choice_change_cell(
                    self.literal_object, ChoiceSection.B, ChoiceSection.A
                ),
                build_choice_change_cell(
                    self.literal_object, ChoiceSection.B, ChoiceSection.C
                ),
                build_choice_change_cell(
                    self.literal_object, ChoiceSection.A, ChoiceSection.C
                ),
            )
            identity = pr.morse_identity(expected_cells[0].comparison_path.source)
            inverse = pr.morse_inverse(expected_cells[1].comparison_path)
            composite = pr.morse_compose(
                expected_cells[1].comparison_path,
                expected_cells[3].comparison_path,
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            _exact(
                (
                    self.identity_aa,
                    self.change_ab,
                    self.change_ba,
                    self.change_bc,
                    self.change_ac,
                ),
                expected_cells,
            )
            and _exact(self.identity_path, identity)
            and _exact(self.inverse_ab, inverse)
            and _exact(self.composite_ab_bc, composite)
            and pr.morse_paths_equal(
                self.identity_aa.comparison_path, self.identity_path
            )
            and pr.morse_paths_equal(
                self.inverse_ab, self.change_ba.comparison_path
            )
            and pr.morse_paths_equal(
                self.composite_ab_bc, self.change_ac.comparison_path
            )
            and self.identity_holds is True
            and self.reversal_holds is True
            and self.cocycle_holds is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_choice_coherence_laws(
    object_: kf.CertifiedGBallObject,
) -> ChoiceCoherenceLawCertificate:
    cells = (
        build_choice_change_cell(object_, ChoiceSection.A, ChoiceSection.A),
        build_choice_change_cell(object_, ChoiceSection.A, ChoiceSection.B),
        build_choice_change_cell(object_, ChoiceSection.B, ChoiceSection.A),
        build_choice_change_cell(object_, ChoiceSection.B, ChoiceSection.C),
        build_choice_change_cell(object_, ChoiceSection.A, ChoiceSection.C),
    )
    identity = pr.morse_identity(cells[0].comparison_path.source)
    inverse = pr.morse_inverse(cells[1].comparison_path)
    composite = pr.morse_compose(
        cells[1].comparison_path, cells[3].comparison_path
    )
    laws = (
        pr.morse_paths_equal(cells[0].comparison_path, identity),
        pr.morse_paths_equal(inverse, cells[2].comparison_path),
        pr.morse_paths_equal(composite, cells[4].comparison_path),
    )
    if laws != (True, True, True):
        raise AssertionError("the choice identity/reversal/cocycle laws failed")
    provisional = ChoiceCoherenceLawCertificate(
        object_, *cells, identity, inverse, composite, *laws, ""
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the choice coherence certificate failed replay")
    _COHERENCE_VALID_CACHE[result.certificate_digest] = result
    return result


_REPORT_VALID_CACHE: dict[str, "ProofRelevantChoiceCoherenceReport"] = {}


@dataclass(frozen=True)
class ProofRelevantChoiceCoherenceReport:
    identifier: str
    predecessor_identifier: str
    source_pins: tuple[tuple[str, str], ...]
    choice_sections: tuple[ChoiceSection, ...]
    naturality_pairs: tuple[tuple[ChoiceSection, ChoiceSection], ...]
    inventory_digest: str
    covered_slot_ids: tuple[str, ...]
    naturality_rows: tuple[GeneratorChoiceNaturalityCertificate, ...]
    coherence_laws: ChoiceCoherenceLawCertificate
    formal_naturality_for_all_paths: bool
    formal_natural_isomorphism: bool
    formal_identity_reversal_cocycle: bool
    formal_pi0_choice_independent: bool
    finite_panel_is_universal: bool
    choice_functors_declared_equal: bool
    comparison_unique_claimed: bool
    target_hom_contractible_claimed: bool
    selector_automorphism_natural_claimed: bool
    different_choice_families_compared: bool
    higher_coherence_claimed: bool
    occurrence_complete_fillers_claimed: bool
    global_globular_coherence_claimed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work118-proof-relevant-choice-coherence-report-v1",
            self.identifier,
            self.predecessor_identifier,
            self.source_pins,
            tuple(section.value for section in self.choice_sections),
            tuple((left.value, right.value) for left, right in self.naturality_pairs),
            self.inventory_digest,
            self.covered_slot_ids,
            tuple(row.certificate_digest for row in self.naturality_rows),
            self.coherence_laws.certificate_digest,
            self.formal_naturality_for_all_paths,
            self.formal_natural_isomorphism,
            self.formal_identity_reversal_cocycle,
            self.formal_pi0_choice_independent,
            self.finite_panel_is_universal,
            self.choice_functors_declared_equal,
            self.comparison_unique_claimed,
            self.target_hom_contractible_claimed,
            self.selector_automorphism_natural_claimed,
            self.different_choice_families_compared,
            self.higher_coherence_claimed,
            self.occurrence_complete_fillers_claimed,
            self.global_globular_coherence_claimed,
        )

    def verifies(self) -> bool:
        if (
            not pr._is_sha256_digest(self.report_digest)
            or not pr._is_sha256_digest(self.inventory_digest)
        ):
            return False
        try:
            cached = _REPORT_VALID_CACHE.get(self.report_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return (
                _pins_verify(self.source_pins)
                and pr._pins_verify(pr.FROZEN_SOURCE_PINS)
                and (self is cached or _exact(self, cached))
            )
        if (
            type(self.identifier) is not str
            or type(self.predecessor_identifier) is not str
            or type(self.source_pins) is not tuple
            or type(self.choice_sections) is not tuple
            or type(self.naturality_pairs) is not tuple
            or type(self.covered_slot_ids) is not tuple
            or type(self.naturality_rows) is not tuple
            or type(self.coherence_laws) is not ChoiceCoherenceLawCertificate
        ):
            return False
        try:
            inventory = lf.build_generator_inventory()
            expected_slots = tuple(slot for slot, _ in _slot_representatives())
            expected_rows = tuple(
                (left, right, slot, generator)
                for left, right in CHOICE_NATURALITY_PAIRS
                for slot, generator in _slot_representatives()
            )
            stored_rows = tuple(
                (row.left_section, row.right_section, row.slot_id, row.generator)
                for row in self.naturality_rows
            )
            zero_object = lf.certified_object(am.G(()))
            zero_sdrs = tuple(
                choice_section_sdr(zero_object, section)
                for section in CHOICE_SECTIONS
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        cheap_boundary = (
            self.identifier == PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER
            and self.predecessor_identifier == pr.PROOF_RELEVANT_LOCALIZATION_IDENTIFIER
            and _pins_verify(self.source_pins)
            and pr._pins_verify(pr.FROZEN_SOURCE_PINS)
            and _exact(self.choice_sections, CHOICE_SECTIONS)
            and _exact(self.naturality_pairs, CHOICE_NATURALITY_PAIRS)
            and _exact(self.inventory_digest, inventory.inventory_digest)
            and _exact(self.covered_slot_ids, expected_slots)
            and len(self.naturality_rows) == 63
            and _exact(stored_rows, expected_rows)
            and _exact(self.coherence_laws.literal_object, zero_object)
            and len({sdr.sdr_digest for sdr in zero_sdrs}) == 3
            and self.formal_naturality_for_all_paths is True
            and self.formal_natural_isomorphism is True
            and self.formal_identity_reversal_cocycle is True
            and self.formal_pi0_choice_independent is True
            and self.finite_panel_is_universal is False
            and self.choice_functors_declared_equal is False
            and self.comparison_unique_claimed is False
            and self.target_hom_contractible_claimed is False
            and self.selector_automorphism_natural_claimed is False
            and self.different_choice_families_compared is False
            and self.higher_coherence_claimed is False
            and self.occurrence_complete_fillers_claimed is False
            and self.global_globular_coherence_claimed is False
        )
        return (
            cheap_boundary
            and self.report_digest == _sha256(self.canonical_payload)
            and self.coherence_laws.verifies()
            and all(row.verifies() for row in self.naturality_rows)
        )


@lru_cache(maxsize=1)
def build_proof_relevant_choice_coherence_report(
) -> ProofRelevantChoiceCoherenceReport:
    inventory = lf.build_generator_inventory()
    slot_representatives = _slot_representatives()
    rows = tuple(
        build_generator_choice_naturality(slot, generator, left, right)
        for left, right in CHOICE_NATURALITY_PAIRS
        for slot, generator in slot_representatives
    )
    coherence = build_choice_coherence_laws(lf.certified_object(am.G(())))
    provisional = ProofRelevantChoiceCoherenceReport(
        PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER,
        pr.PROOF_RELEVANT_LOCALIZATION_IDENTIFIER,
        FROZEN_SOURCE_PINS,
        CHOICE_SECTIONS,
        CHOICE_NATURALITY_PAIRS,
        inventory.inventory_digest,
        tuple(slot for slot, _ in slot_representatives),
        rows,
        coherence,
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
        "",
    )
    result = replace(provisional, report_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the Work118 choice-coherence report failed replay")
    _REPORT_VALID_CACHE[result.report_digest] = result
    return result
