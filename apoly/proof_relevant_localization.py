"""Work 117 proof-relevant literal-to-Morse free-groupoid functor.

The source is the free groupoid on exact selected-``v3.1`` total steps.  A
signed occurrence remembers both the registered step payload and whether it
is traversed forward or by its *formal* inverse.  A separately registered
reverse step is therefore a different generator.  Reduced words quotient by
only adjacent ``g;g^-1`` and ``g^-1;g`` cancellation.

The target is the analogous free groupoid on Work-113 certified SDR
contractions.  The fixed executable choice is Work 113's deterministic
tree--cotree selector.  Every admitted literal generator maps to the explicit
roof

    source --contract--> common critical normal --expand--> target.

The Work-112 theorem supplies equality of the exact Work-86 coefficient
tables, so the middle object is literal certificate data rather than a SymPy
comparison.  Mapping signed words and reducing proves identity, composition,
and inverse laws.  Lean proves the universal graph-to-free-groupoid extension
and identifies its induced component map with Work 114's comparison ``c``.

This module deliberately claims no fullness, faithfulness, conservativity,
reflection, occurrence-complete 21-slot filler, shell three-cell, global
globular coherence, or finite derivation type.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import arithmetic_macroball as am
from . import component_moduli as cm
from . import kernel_falsifier as kf
from . import literal_fibred_disposition as lf
from . import morse_localization as ml


__all__ = [
    "PROOF_RELEVANT_LOCALIZATION_IDENTIFIER",
    "LiteralTraversal",
    "SignedLiteralGenerator",
    "LiteralFreePath",
    "MorseFreePath",
    "LiteralGeneratorMorseRoof",
    "FreeGroupoidFunctorLawCertificate",
    "ComponentInformationLossCertificate",
    "ProofRelevantLocalizationReport",
    "literal_generator",
    "literal_identity",
    "literal_compose",
    "literal_inverse",
    "literal_paths_equal",
    "morse_identity",
    "morse_compose",
    "morse_inverse",
    "morse_paths_equal",
    "selected_morse_sdr",
    "build_literal_generator_morse_roof",
    "map_literal_path",
    "build_functor_law_certificate",
    "build_component_information_loss",
    "build_proof_relevant_localization_report",
]


PROOF_RELEVANT_LOCALIZATION_IDENTIFIER = (
    "M_path/literal-v3.1-to-generated-certified-sdr/free-groupoid/v1"
)

FROZEN_SOURCE_PINS = (
    (
        "apoly/literal_fibred_disposition.py",
        "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5",
    ),
    (
        "apoly/morse_localization.py",
        "8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3",
    ),
    (
        "apoly/component_moduli.py",
        "9096a8634890bad4b9ae64edc1c28dc10f509ff2684eaf7a200aad1fdee25e4d",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _is_sha256_digest(value: object) -> bool:
    """Recognize only the exact lowercase representation emitted by SHA-256."""

    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _pins_verify(pins: object) -> bool:
    if not _exact_payload_equal(pins, FROZEN_SOURCE_PINS):
        return False
    try:
        return all(
            (_root() / path).is_file()
            and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
            for path, digest in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


def _exact_payload_equal(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact_payload_equal(
                getattr(left, field.name), getattr(right, field.name)
            )
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact_payload_equal(a, b) for a, b in zip(left, right)
        )
    if isinstance(left, dict):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact_payload_equal(left_key, right_key):
                    if not _exact_payload_equal(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return bool(left == right)


def _literal_sphere(value: kf.CertifiedGBallObject) -> am.SemanticSphere:
    if type(value) is not kf.CertifiedGBallObject or not value.verifies():
        raise TypeError("a free-groupoid vertex must be one certified literal object")
    rebuilt = lf.certified_object(value.certified_fibre)
    if not _exact_payload_equal(value, rebuilt):
        raise ValueError("a literal vertex failed exact endpoint reconstruction")
    sphere = value.semantic_macroball.rebuild().semantic
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("a literal vertex did not rebuild a semantic sphere")
    return sphere


@lru_cache(maxsize=1)
def _invariant() -> lf.V31InvariantCertificate:
    result = lf.build_v31_invariant()
    if not result.verifies():
        raise AssertionError("the exact v3.1 invariant failed replay")
    return result


_VALID_STEP_CACHE: dict[str, tuple[lf.V31TotalStep, bool]] = {}


def _valid_step(step: lf.V31TotalStep) -> bool:
    if type(step) is not lf.V31TotalStep:
        return False
    try:
        if type(step.kind) is not lf.V31StepKind:
            return False
        admission_digest = step.admission_digest
        if not _is_sha256_digest(admission_digest):
            return False
        cached = _VALID_STEP_CACHE.get(admission_digest)
    except (TypeError, ValueError, AttributeError, KeyError):
        return False
    if cached is not None and _exact_payload_equal(cached[0], step):
        return cached[1]
    try:
        theorem = _invariant()
        result = (
            step.verifies(theorem)
            and _exact_payload_equal(
                step.active_spectrum, lf.active_polygon_spectrum(step.source)
            )
            and _exact_payload_equal(
                step.active_spectrum, lf.active_polygon_spectrum(step.target)
            )
            and _exact_payload_equal(
                step.polygon_spectrum_value, lf.polygon_spectrum(step.source)
            )
            and _exact_payload_equal(
                step.polygon_spectrum_value, lf.polygon_spectrum(step.target)
            )
        )
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        result = False
    _VALID_STEP_CACHE[admission_digest] = (step, result)
    return result


_SDR_VALID_CACHE: dict[str, tuple[ml.IntegralMorseSDRCertificate, bool]] = {}


def _sdr_valid(value: ml.IntegralMorseSDRCertificate) -> bool:
    if type(value) is not ml.IntegralMorseSDRCertificate:
        return False
    try:
        digest = value.sdr_digest
        if not _is_sha256_digest(digest):
            return False
        cached = _SDR_VALID_CACHE.get(digest)
    except (TypeError, ValueError, AttributeError, KeyError):
        return False
    if cached is not None and _exact_payload_equal(cached[0], value):
        return cached[1]
    try:
        result = value.verifies()
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        result = False
    _SDR_VALID_CACHE[digest] = (value, result)
    return result


_EDGE_VALID_CACHE: dict[str, tuple[ml.LocalizedMorseEdge, bool]] = {}


def _edge_valid(value: ml.LocalizedMorseEdge) -> bool:
    if type(value) is not ml.LocalizedMorseEdge:
        return False
    try:
        digest = value.edge_digest
        if not _is_sha256_digest(digest):
            return False
        cached = _EDGE_VALID_CACHE.get(digest)
    except (TypeError, ValueError, AttributeError, KeyError):
        return False
    if cached is not None and _exact_payload_equal(cached[0], value):
        return cached[1]
    try:
        result = value.verifies()
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        result = False
    _EDGE_VALID_CACHE[digest] = (value, result)
    return result


_STEP_KEY_CACHE: dict[str, tuple[lf.V31TotalStep, bool]] = {}


def _step_preserves_component_key(step: lf.V31TotalStep) -> bool:
    if not _valid_step(step):
        return False
    admission_digest = step.admission_digest
    cached = _STEP_KEY_CACHE.get(admission_digest)
    if cached is not None and _exact_payload_equal(cached[0], step):
        return cached[1]
    try:
        result = _exact_payload_equal(
            cm.literal_component_key(step.source),
            cm.literal_component_key(step.target),
        )
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        result = False
    _STEP_KEY_CACHE[admission_digest] = (step, result)
    return result


class LiteralTraversal(str, Enum):
    FORWARD = "registered-generator"
    FORMAL_INVERSE = "formal-free-groupoid-inverse"

    def inverse(self) -> "LiteralTraversal":
        return (
            LiteralTraversal.FORMAL_INVERSE
            if self is LiteralTraversal.FORWARD
            else LiteralTraversal.FORWARD
        )


@dataclass(frozen=True)
class SignedLiteralGenerator:
    """One typed occurrence of a registered generator or its formal inverse."""

    generator: lf.V31TotalStep
    traversal: LiteralTraversal
    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    occurrence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-signed-literal-generator-v1",
            self.generator.admission_digest,
            self.traversal.value,
            self.source.object_digest,
            self.target.object_digest,
        )

    @property
    def generator_key(self) -> str:
        return self.generator.admission_digest

    def verifies(self) -> bool:
        if (
            type(self.generator) is not lf.V31TotalStep
            or type(self.traversal) is not LiteralTraversal
            or type(self.source) is not kf.CertifiedGBallObject
            or type(self.target) is not kf.CertifiedGBallObject
            or not _valid_step(self.generator)
        ):
            return False
        expected = (
            (self.generator.source, self.generator.target)
            if self.traversal is LiteralTraversal.FORWARD
            else (self.generator.target, self.generator.source)
        )
        return (
            _exact_payload_equal((self.source, self.target), expected)
            and self.occurrence_digest == _sha256(self.canonical_payload)
        )

    def inverse(self) -> "SignedLiteralGenerator":
        return _seal_literal_generator(
            self.generator, self.traversal.inverse()
        )


def _seal_literal_generator(
    generator: lf.V31TotalStep,
    traversal: LiteralTraversal,
) -> SignedLiteralGenerator:
    if not _valid_step(generator) or type(traversal) is not LiteralTraversal:
        raise TypeError("a signed occurrence needs one admitted v3.1 generator")
    source, target = (
        (generator.source, generator.target)
        if traversal is LiteralTraversal.FORWARD
        else (generator.target, generator.source)
    )
    provisional = SignedLiteralGenerator(generator, traversal, source, target, "")
    result = replace(
        provisional, occurrence_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a signed literal generator failed replay")
    return result


def literal_generator(generator: lf.V31TotalStep) -> SignedLiteralGenerator:
    return _seal_literal_generator(generator, LiteralTraversal.FORWARD)


def _literal_inverse_pair(
    left: SignedLiteralGenerator,
    right: SignedLiteralGenerator,
) -> bool:
    return (
        left.generator_key == right.generator_key
        and left.traversal.inverse() is right.traversal
    )


def _reduce_literal_word(
    occurrences: tuple[SignedLiteralGenerator, ...],
) -> tuple[SignedLiteralGenerator, ...]:
    stack: list[SignedLiteralGenerator] = []
    for occurrence in occurrences:
        if stack and _literal_inverse_pair(stack[-1], occurrence):
            stack.pop()
        else:
            stack.append(occurrence)
    return tuple(stack)


@dataclass(frozen=True)
class LiteralFreePath:
    """A path in the free groupoid on exact literal generators."""

    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    occurrences: tuple[SignedLiteralGenerator, ...]
    reduced_occurrences: tuple[SignedLiteralGenerator, ...]
    length: int
    reduced_length: int
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-literal-free-path-v1",
            self.source.object_digest,
            self.target.object_digest,
            tuple(row.occurrence_digest for row in self.occurrences),
            tuple(row.occurrence_digest for row in self.reduced_occurrences),
            self.length,
            self.reduced_length,
        )

    def verifies(self) -> bool:
        if (
            type(self.source) is not kf.CertifiedGBallObject
            or type(self.target) is not kf.CertifiedGBallObject
            or type(self.occurrences) is not tuple
            or type(self.reduced_occurrences) is not tuple
            or type(self.length) is not int
            or type(self.reduced_length) is not int
            or any(
                type(row) is not SignedLiteralGenerator or not row.verifies()
                for row in self.occurrences
            )
            or any(type(row) is not SignedLiteralGenerator
                   for row in self.reduced_occurrences)
        ):
            return False
        try:
            _literal_sphere(self.source)
            _literal_sphere(self.target)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        cursor = self.source
        for occurrence in self.occurrences:
            if not _exact_payload_equal(cursor, occurrence.source):
                return False
            cursor = occurrence.target
        return (
            _exact_payload_equal(cursor, self.target)
            and _exact_payload_equal(
                self.reduced_occurrences,
                _reduce_literal_word(self.occurrences),
            )
            and self.length == len(self.occurrences)
            and self.reduced_length == len(self.reduced_occurrences)
            and self.path_digest == _sha256(self.canonical_payload)
        )


def _seal_literal_path(
    source: kf.CertifiedGBallObject,
    target: kf.CertifiedGBallObject,
    occurrences: tuple[SignedLiteralGenerator, ...],
) -> LiteralFreePath:
    if type(occurrences) is not tuple:
        raise TypeError("literal path occurrences form one immutable tuple")
    reduced = _reduce_literal_word(occurrences)
    provisional = LiteralFreePath(
        source, target, occurrences, reduced, len(occurrences), len(reduced), ""
    )
    result = replace(provisional, path_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise ValueError("the supplied literal generator word is not typed")
    return result


def literal_identity(object_: kf.CertifiedGBallObject) -> LiteralFreePath:
    _literal_sphere(object_)
    return _seal_literal_path(object_, object_, ())


def literal_compose(
    left: LiteralFreePath,
    right: LiteralFreePath,
) -> LiteralFreePath:
    if (
        type(left) is not LiteralFreePath
        or type(right) is not LiteralFreePath
        or not left.verifies()
        or not right.verifies()
        or not _exact_payload_equal(left.target, right.source)
    ):
        raise ValueError("literal free paths must meet at one exact object")
    return _seal_literal_path(
        left.source, right.target, left.occurrences + right.occurrences
    )


def literal_inverse(path: LiteralFreePath) -> LiteralFreePath:
    if type(path) is not LiteralFreePath or not path.verifies():
        raise TypeError("only an exact literal free path has a formal inverse")
    return _seal_literal_path(
        path.target,
        path.source,
        tuple(row.inverse() for row in reversed(path.occurrences)),
    )


def literal_paths_equal(left: LiteralFreePath, right: LiteralFreePath) -> bool:
    return (
        type(left) is LiteralFreePath
        and type(right) is LiteralFreePath
        and left.verifies()
        and right.verifies()
        and _exact_payload_equal(left.source, right.source)
        and _exact_payload_equal(left.target, right.target)
        and _exact_payload_equal(
            left.reduced_occurrences, right.reduced_occurrences
        )
    )


def _morse_edge_key(edge: ml.LocalizedMorseEdge) -> str:
    return edge.contraction.sdr_digest


def _morse_inverse_pair(
    left: ml.LocalizedMorseEdge,
    right: ml.LocalizedMorseEdge,
) -> bool:
    return (
        _morse_edge_key(left) == _morse_edge_key(right)
        and left.direction is not right.direction
    )


def _reduce_morse_word(
    edges: tuple[ml.LocalizedMorseEdge, ...],
) -> tuple[ml.LocalizedMorseEdge, ...]:
    stack: list[ml.LocalizedMorseEdge] = []
    for edge in edges:
        if stack and _morse_inverse_pair(stack[-1], edge):
            stack.pop()
        else:
            stack.append(edge)
    return tuple(stack)


def _inverse_morse_edge(edge: ml.LocalizedMorseEdge) -> ml.LocalizedMorseEdge:
    if type(edge) is not ml.LocalizedMorseEdge or not _edge_valid(edge):
        raise TypeError("only a certified SDR edge has a formal inverse")
    direction = (
        ml.LocalizedEdgeDirection.EXPAND
        if edge.direction is ml.LocalizedEdgeDirection.CONTRACT
        else ml.LocalizedEdgeDirection.CONTRACT
    )
    # Work 113 deliberately kept this constructor private because it did not
    # yet expose a category.  Work 117 pins that source and uses the exact
    # constructor while adding the missing free-groupoid layer here.
    return ml._localized_edge(edge.contraction, direction)


@dataclass(frozen=True)
class MorseFreePath:
    """A path in the free groupoid on certified SDR contractions."""

    source: ml.LocalizedObject
    target: ml.LocalizedObject
    edges: tuple[ml.LocalizedMorseEdge, ...]
    reduced_edges: tuple[ml.LocalizedMorseEdge, ...]
    length: int
    reduced_length: int
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-morse-free-path-v1",
            self.source.object_digest,
            self.target.object_digest,
            tuple(row.edge_digest for row in self.edges),
            tuple(row.edge_digest for row in self.reduced_edges),
            self.length,
            self.reduced_length,
        )

    def verifies(self) -> bool:
        if (
            type(self.source) is not ml.LocalizedObject
            or type(self.target) is not ml.LocalizedObject
            or not self.source.verifies()
            or not self.target.verifies()
            or type(self.edges) is not tuple
            or type(self.reduced_edges) is not tuple
            or type(self.length) is not int
            or type(self.reduced_length) is not int
            or any(
                type(edge) is not ml.LocalizedMorseEdge or not _edge_valid(edge)
                for edge in self.edges
            )
            or any(type(edge) is not ml.LocalizedMorseEdge
                   for edge in self.reduced_edges)
        ):
            return False
        cursor = self.source
        for edge in self.edges:
            if not _exact_payload_equal(cursor, edge.source):
                return False
            cursor = edge.target
        return (
            _exact_payload_equal(cursor, self.target)
            and _exact_payload_equal(self.reduced_edges, _reduce_morse_word(self.edges))
            and self.length == len(self.edges)
            and self.reduced_length == len(self.reduced_edges)
            and self.path_digest == _sha256(self.canonical_payload)
        )


def _seal_morse_path(
    source: ml.LocalizedObject,
    target: ml.LocalizedObject,
    edges: tuple[ml.LocalizedMorseEdge, ...],
) -> MorseFreePath:
    if type(edges) is not tuple:
        raise TypeError("Morse path edges form one immutable tuple")
    reduced = _reduce_morse_word(edges)
    provisional = MorseFreePath(
        source, target, edges, reduced, len(edges), len(reduced), ""
    )
    result = replace(provisional, path_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise ValueError("the supplied certified-SDR word is not typed")
    return result


def morse_identity(object_: ml.LocalizedObject) -> MorseFreePath:
    if type(object_) is not ml.LocalizedObject or not object_.verifies():
        raise TypeError("a Morse identity needs one exact localized object")
    return _seal_morse_path(object_, object_, ())


def morse_compose(left: MorseFreePath, right: MorseFreePath) -> MorseFreePath:
    if (
        type(left) is not MorseFreePath
        or type(right) is not MorseFreePath
        or not left.verifies()
        or not right.verifies()
        or not _exact_payload_equal(left.target, right.source)
    ):
        raise ValueError("Morse free paths must meet at one exact object")
    return _seal_morse_path(
        left.source, right.target, left.edges + right.edges
    )


def morse_inverse(path: MorseFreePath) -> MorseFreePath:
    if type(path) is not MorseFreePath or not path.verifies():
        raise TypeError("only an exact Morse free path has a formal inverse")
    return _seal_morse_path(
        path.target,
        path.source,
        tuple(_inverse_morse_edge(edge) for edge in reversed(path.edges)),
    )


def morse_paths_equal(left: MorseFreePath, right: MorseFreePath) -> bool:
    return (
        type(left) is MorseFreePath
        and type(right) is MorseFreePath
        and left.verifies()
        and right.verifies()
        and _exact_payload_equal(left.source, right.source)
        and _exact_payload_equal(left.target, right.target)
        and _exact_payload_equal(left.reduced_edges, right.reduced_edges)
    )


_SELECTED_SDR_CACHE: dict[
    str, tuple[am.SemanticSphere, ml.IntegralMorseSDRCertificate]
] = {}


def selected_morse_sdr(
    object_: kf.CertifiedGBallObject,
) -> ml.IntegralMorseSDRCertificate:
    """The fixed deterministic Work-113 tree--cotree selection."""

    sphere = _literal_sphere(object_)
    sphere_digest = ml._sphere_literal_digest(sphere)
    cached = _SELECTED_SDR_CACHE.get(sphere_digest)
    if cached is not None:
        if not _exact_payload_equal(cached[0], sphere):
            raise ValueError("a selected-SDR sphere key collided on unequal payloads")
        return cached[1]
    result = ml.build_integral_morse_sdr(sphere)
    if not _sdr_valid(result):
        raise AssertionError("the selected certified SDR failed replay")
    _SELECTED_SDR_CACHE[sphere_digest] = (sphere, result)
    return result


@dataclass(frozen=True)
class LiteralGeneratorMorseRoof:
    generator: lf.V31TotalStep
    source_sdr: ml.IntegralMorseSDRCertificate
    target_sdr: ml.IntegralMorseSDRCertificate
    common_normal: ml.LocalizedObject
    mapped_path: MorseFreePath
    exact_component_key_preserved: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-literal-generator-morse-roof-v1",
            self.generator.admission_digest,
            self.source_sdr.sdr_digest,
            self.target_sdr.sdr_digest,
            self.common_normal.object_digest,
            self.mapped_path.path_digest,
            self.exact_component_key_preserved,
        )

    def verifies(self) -> bool:
        if (
            not _valid_step(self.generator)
            or type(self.source_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.target_sdr) is not ml.IntegralMorseSDRCertificate
            or type(self.common_normal) is not ml.LocalizedObject
            or type(self.mapped_path) is not MorseFreePath
            or not _sdr_valid(self.source_sdr)
            or not _sdr_valid(self.target_sdr)
            or not self.common_normal.verifies()
            or not self.mapped_path.verifies()
        ):
            return False
        try:
            expected_source = selected_morse_sdr(self.generator.source)
            expected_target = selected_morse_sdr(self.generator.target)
            source_normal = ml.localized_normal(self.source_sdr.target)
            target_normal = ml.localized_normal(self.target_sdr.target)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        expected_edge_data = (
            (
                ml.LocalizedEdgeDirection.CONTRACT,
                self.source_sdr,
                ml.localized_original(self.source_sdr),
                source_normal,
            ),
            (
                ml.LocalizedEdgeDirection.EXPAND,
                self.target_sdr,
                target_normal,
                ml.localized_original(self.target_sdr),
            ),
        )
        return (
            _exact_payload_equal(self.source_sdr, expected_source)
            and _exact_payload_equal(self.target_sdr, expected_target)
            and _step_preserves_component_key(self.generator)
            and _exact_payload_equal(source_normal, target_normal)
            and _exact_payload_equal(self.common_normal, source_normal)
            and _exact_payload_equal(
                self.mapped_path.source, ml.localized_original(self.source_sdr)
            )
            and _exact_payload_equal(
                self.mapped_path.target, ml.localized_original(self.target_sdr)
            )
            and len(self.mapped_path.edges) == 2
            and all(
                _exact_payload_equal(
                    (edge.direction, edge.contraction, edge.source, edge.target),
                    expected,
                )
                for edge, expected in zip(
                    self.mapped_path.edges, expected_edge_data
                )
            )
            and self.exact_component_key_preserved is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


_ROOF_CACHE: dict[str, tuple[lf.V31TotalStep, LiteralGeneratorMorseRoof]] = {}


def build_literal_generator_morse_roof(
    generator: lf.V31TotalStep,
) -> LiteralGeneratorMorseRoof:
    if not _valid_step(generator):
        raise TypeError("a Morse roof needs one admitted exact v3.1 generator")
    cached = _ROOF_CACHE.get(generator.admission_digest)
    if cached is not None:
        if not _exact_payload_equal(cached[0], generator):
            raise ValueError("a generator-roof cache key collided on unequal payloads")
        return cached[1]
    if not _step_preserves_component_key(generator):
        raise ValueError("the literal generator did not preserve its exact component key")
    source_sdr = selected_morse_sdr(generator.source)
    target_sdr = selected_morse_sdr(generator.target)
    source_normal = ml.localized_normal(source_sdr.target)
    target_normal = ml.localized_normal(target_sdr.target)
    if not _exact_payload_equal(source_normal, target_normal):
        raise AssertionError("equal component keys did not yield one critical normal")
    edges = (
        ml._localized_edge(source_sdr, ml.LocalizedEdgeDirection.CONTRACT),
        ml._localized_edge(target_sdr, ml.LocalizedEdgeDirection.EXPAND),
    )
    path = _seal_morse_path(
        ml.localized_original(source_sdr),
        ml.localized_original(target_sdr),
        edges,
    )
    provisional = LiteralGeneratorMorseRoof(
        generator, source_sdr, target_sdr, source_normal, path, True, ""
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the selected literal-generator roof failed replay")
    _ROOF_CACHE[generator.admission_digest] = (generator, result)
    return result


def _map_signed_generator(occurrence: SignedLiteralGenerator) -> MorseFreePath:
    if type(occurrence) is not SignedLiteralGenerator or not occurrence.verifies():
        raise TypeError("the functor maps only exact signed literal generators")
    roof = build_literal_generator_morse_roof(occurrence.generator).mapped_path
    return (
        roof
        if occurrence.traversal is LiteralTraversal.FORWARD
        else morse_inverse(roof)
    )


def map_literal_path(path: LiteralFreePath) -> MorseFreePath:
    if type(path) is not LiteralFreePath or not path.verifies():
        raise TypeError("the functor maps only one exact literal free path")
    source_sdr = selected_morse_sdr(path.source)
    result = morse_identity(ml.localized_original(source_sdr))
    for occurrence in path.occurrences:
        result = morse_compose(result, _map_signed_generator(occurrence))
    expected_target = ml.localized_original(selected_morse_sdr(path.target))
    if not _exact_payload_equal(result.target, expected_target):
        raise AssertionError("the mapped path lost its selected target object")
    return result


@dataclass(frozen=True)
class FreeGroupoidFunctorLawCertificate:
    left: LiteralFreePath
    right: LiteralFreePath
    identity_source: MorseFreePath
    mapped_composite: MorseFreePath
    composite_of_maps: MorseFreePath
    mapped_inverse: MorseFreePath
    inverse_of_map: MorseFreePath
    preserves_identity: bool
    preserves_composition: bool
    preserves_inverse: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-free-groupoid-functor-laws-v1",
            self.left.path_digest,
            self.right.path_digest,
            self.identity_source.path_digest,
            self.mapped_composite.path_digest,
            self.composite_of_maps.path_digest,
            self.mapped_inverse.path_digest,
            self.inverse_of_map.path_digest,
            self.preserves_identity,
            self.preserves_composition,
            self.preserves_inverse,
        )

    def verifies(self) -> bool:
        if (
            type(self.left) is not LiteralFreePath
            or type(self.right) is not LiteralFreePath
            or not self.left.verifies()
            or not self.right.verifies()
            or not _exact_payload_equal(self.left.target, self.right.source)
            or any(
                type(path) is not MorseFreePath or not path.verifies()
                for path in (
                    self.identity_source,
                    self.mapped_composite,
                    self.composite_of_maps,
                    self.mapped_inverse,
                    self.inverse_of_map,
                )
            )
        ):
            return False
        literal_id = literal_identity(self.left.source)
        return (
            morse_paths_equal(self.identity_source, map_literal_path(literal_id))
            and _exact_payload_equal(
                self.mapped_composite,
                map_literal_path(literal_compose(self.left, self.right)),
            )
            and _exact_payload_equal(
                self.composite_of_maps,
                morse_compose(
                    map_literal_path(self.left), map_literal_path(self.right)
                ),
            )
            and _exact_payload_equal(
                self.mapped_inverse, map_literal_path(literal_inverse(self.left))
            )
            and _exact_payload_equal(
                self.inverse_of_map, morse_inverse(map_literal_path(self.left))
            )
            and self.preserves_identity is True
            and self.preserves_composition is True
            and self.preserves_inverse is True
            and morse_paths_equal(
                self.identity_source,
                morse_identity(ml.localized_original(selected_morse_sdr(self.left.source))),
            )
            and morse_paths_equal(
                self.mapped_composite, self.composite_of_maps
            )
            and morse_paths_equal(self.mapped_inverse, self.inverse_of_map)
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_functor_law_certificate(
    left: LiteralFreePath,
    right: LiteralFreePath,
) -> FreeGroupoidFunctorLawCertificate:
    if (
        type(left) is not LiteralFreePath
        or type(right) is not LiteralFreePath
        or not left.verifies()
        or not right.verifies()
        or not _exact_payload_equal(left.target, right.source)
    ):
        raise ValueError("the functor law needs two composable literal paths")
    identity_source = map_literal_path(literal_identity(left.source))
    mapped_composite = map_literal_path(literal_compose(left, right))
    composite_of_maps = morse_compose(
        map_literal_path(left), map_literal_path(right)
    )
    mapped_inverse = map_literal_path(literal_inverse(left))
    inverse_of_map = morse_inverse(map_literal_path(left))
    provisional = FreeGroupoidFunctorLawCertificate(
        left,
        right,
        identity_source,
        mapped_composite,
        composite_of_maps,
        mapped_inverse,
        inverse_of_map,
        True,
        True,
        True,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the executable free-groupoid functor laws failed")
    return result


@dataclass(frozen=True)
class ComponentInformationLossCertificate:
    realization: ml.IntegralMorseSDRCertificate
    left: cm.RealizedFibreStabilizationCertificate
    right: cm.RealizedFibreStabilizationCertificate
    common_component_key: cm.WeightKey
    left_separator: tuple[int, ...]
    right_separator: tuple[int, ...]
    component_map_injective: bool
    component_map_bijective: bool
    categorical_hom_claimed: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-component-information-loss-v1",
            self.realization.sdr_digest,
            self.left.certificate_digest,
            self.right.certificate_digest,
            self.common_component_key,
            self.left_separator,
            self.right_separator,
            self.component_map_injective,
            self.component_map_bijective,
            self.categorical_hom_claimed,
        )

    def verifies(self) -> bool:
        if (
            type(self.realization) is not ml.IntegralMorseSDRCertificate
            or not _sdr_valid(self.realization)
            or type(self.left) is not cm.RealizedFibreStabilizationCertificate
            or type(self.right) is not cm.RealizedFibreStabilizationCertificate
            or not self.left.verifies()
            or not self.right.verifies()
        ):
            return False
        return (
            self.left.degree == 0
            and self.right.degree == 1
            and _exact_payload_equal(self.left.realization, self.realization)
            and _exact_payload_equal(self.right.realization, self.realization)
            and _exact_payload_equal(
                self.common_component_key,
                self.left.image.coefficient_key,
            )
            and _exact_payload_equal(
                self.common_component_key,
                self.right.image.coefficient_key,
            )
            and _exact_payload_equal(
                self.left_separator, self.left.stabilized_long_active_spectrum
            )
            and _exact_payload_equal(
                self.right_separator, self.right.stabilized_long_active_spectrum
            )
            and self.left_separator != self.right_separator
            and cm.stabilizations_are_literal_separated(self.left, self.right)
            and self.component_map_injective is False
            and self.component_map_bijective is False
            and self.categorical_hom_claimed is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_component_information_loss() -> ComponentInformationLossCertificate:
    realization = ml.build_integral_morse_sdr(am.canonical_zero_macroball().semantic)
    left = cm.build_realized_fibre_stabilization(realization, 0)
    right = cm.build_realized_fibre_stabilization(realization, 1)
    provisional = ComponentInformationLossCertificate(
        realization,
        left,
        right,
        left.image.coefficient_key,
        left.stabilized_long_active_spectrum,
        right.stabilized_long_active_spectrum,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, certificate_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the component information-loss witness failed replay")
    return result


@dataclass(frozen=True)
class ProofRelevantLocalizationReport:
    identifier: str
    presentation_identifier: str
    inventory_digest: str
    source_pins: tuple[tuple[str, str], ...]
    generator_roofs: tuple[LiteralGeneratorMorseRoof, ...]
    covered_slot_ids: tuple[str, ...]
    functor_laws: FreeGroupoidFunctorLawCertificate
    information_loss: ComponentInformationLossCertificate
    universal_extension_is_formal: bool
    exact_pi0_equals_c_is_formal: bool
    only_free_groupoid_relations: bool
    registered_reverse_identified_with_formal_inverse: bool
    hom_set_property_claimed: bool
    occurrence_complete_fillers_claimed: bool
    global_coherence_claimed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work117-proof-relevant-localization-report-v1",
            self.identifier,
            self.presentation_identifier,
            self.inventory_digest,
            self.source_pins,
            tuple(row.certificate_digest for row in self.generator_roofs),
            self.covered_slot_ids,
            self.functor_laws.certificate_digest,
            self.information_loss.certificate_digest,
            self.universal_extension_is_formal,
            self.exact_pi0_equals_c_is_formal,
            self.only_free_groupoid_relations,
            self.registered_reverse_identified_with_formal_inverse,
            self.hom_set_property_claimed,
            self.occurrence_complete_fillers_claimed,
            self.global_coherence_claimed,
        )

    def verifies(self) -> bool:
        if not (
            self.identifier == PROOF_RELEVANT_LOCALIZATION_IDENTIFIER
            and self.presentation_identifier == lf.V31_PRESENTATION_IDENTIFIER
            and type(self.source_pins) is tuple
            and type(self.generator_roofs) is tuple
            and len(self.generator_roofs) == 21
            and self.universal_extension_is_formal is True
            and self.exact_pi0_equals_c_is_formal is True
            and self.only_free_groupoid_relations is True
            and self.registered_reverse_identified_with_formal_inverse is False
            and self.hom_set_property_claimed is False
            and self.occurrence_complete_fillers_claimed is False
            and self.global_coherence_claimed is False
        ):
            return False
        inventory = lf.build_generator_inventory()
        representatives = lf.build_representative_steps()
        expected_slots = tuple(
            identifier
            for row in inventory.rows
            for identifier in row.entry_ids
        )
        return (
            inventory.verifies()
            and self.inventory_digest == inventory.inventory_digest
            and _pins_verify(self.source_pins)
            and all(row.verifies() for row in self.generator_roofs)
            and _exact_payload_equal(
                tuple(row.generator for row in self.generator_roofs), representatives
            )
            and _exact_payload_equal(self.covered_slot_ids, expected_slots)
            and self.functor_laws.verifies()
            and self.information_loss.verifies()
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_proof_relevant_localization_report() -> ProofRelevantLocalizationReport:
    inventory = lf.build_generator_inventory()
    representatives = lf.build_representative_steps()
    roofs = tuple(build_literal_generator_morse_roof(step) for step in representatives)
    # The first representative and its formal inverse form a composable pair.
    forward = _seal_literal_path(
        representatives[0].source,
        representatives[0].target,
        (literal_generator(representatives[0]),),
    )
    backward = literal_inverse(forward)
    laws = build_functor_law_certificate(forward, backward)
    slots = tuple(
        identifier for row in inventory.rows for identifier in row.entry_ids
    )
    provisional = ProofRelevantLocalizationReport(
        PROOF_RELEVANT_LOCALIZATION_IDENTIFIER,
        lf.V31_PRESENTATION_IDENTIFIER,
        inventory.inventory_digest,
        FROZEN_SOURCE_PINS,
        roofs,
        slots,
        laws,
        build_component_information_loss(),
        True,
        True,
        True,
        False,
        False,
        False,
        False,
        "",
    )
    result = replace(provisional, report_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the Work-117 proof-relevant report failed replay")
    return result
