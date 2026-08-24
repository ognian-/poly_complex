"""Work 114 literal-to-Morse component comparison and residual moduli.

This module compares two *object-component sets* which were deliberately kept
separate in Works 112 and 113.  It does not construct a functor or map literal
rewrite arrows to Morse contractions.

For an exact selected-``v3.1`` literal object ``B`` the executable comparison
key is Work 86's canonical coefficient table of ``U(B)``.  Work 112 proves
that ``Phi`` is constant on literal zigzags, while Work 113 proves that table
equality is equivalent to semantic-``Phi`` equality and classifies the
generated Morse components by that table.  The induced quotient-set map is
therefore well defined and onto the generated Morse components, but it is not
injective.

The stronger result is uniform over every *realized* target table.  Given one
certified Work-113 SDR with canonical normal-word occurrence bag ``a``, set

    S(a, n) = G(a ++ [+x_1^n, -x_1^n]).

Then ``S(a,n)`` has the same coefficient table and ``Phi`` as ``a``.  Its
long-active shifted-valence spectrum is exactly

    sort(degrees(a) ++ [n, n]).

This is injective in ``n`` for fixed ``a`` and is preserved by every selected
``v3.1`` step through Work 112's long-active spectrum theorem.  Hence every
realized comparison fibre contains an injected copy of ``Nat``.  Python
constructs one requested finite member at a time; no infinite collection is
materialized.  Lean receives this construction through the explicitly named
``FormalZeroPortSectionImplementation`` seam and proves the quotient-set
consequences from the supplied uniform stabilization record.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import arithmetic_macroball as am
from . import geometric_normalization as gn
from . import kernel_falsifier as kf
from . import literal_fibred_disposition as lf
from . import morse_localization as ml


__all__ = [
    "COMPONENT_MODULI_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "LiteralMorseImageCertificate",
    "MorseComponentPreimageCertificate",
    "RealizedFibreStabilizationCertificate",
    "FormalComparisonSeam",
    "EveryRealizedFibreModuliCertificate",
    "CountableZeroFibreCertificate",
    "ComponentModuliReport",
    "literal_component_key",
    "long_active_occurrence_spectrum",
    "canonical_g_occurrence_bag",
    "build_literal_morse_image",
    "v31_step_preserves_component_key",
    "build_morse_component_preimage",
    "build_realized_fibre_stabilization",
    "stabilizations_are_literal_separated",
    "build_zero_fibre_member",
    "build_component_moduli_report",
]


COMPONENT_MODULI_IDENTIFIER = "pi0/v3.1-to-generated-morse/work114/v1"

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
        "env-lean/EnvLean/LiteralFibredDisposition.lean",
        "04569992e7e7afb28a8da7a10a0e78dfee5f8908e9fbdb94adf8ca6c8b5f7668",
    ),
    (
        "env-lean/EnvLean/MorseLocalizedClassification.lean",
        "58bc4c4a50fdd8a3c79eea92bd39aee3f83de9c6bc036ba211e27651d94c7429",
    ),
)

WORK112_REPORT_DIGEST = (
    "f39e9ee496a258ca3a6ff609aeadd84cf062559131b64bece206fc4e987762fb"
)
WORK112_INVARIANT_DIGEST = (
    "d2407eae9a64619f60d75ecd307bc60d1c9c17ce797212ba485057929bc920d5"
)
WORK112_COMPONENT_INJECTION_DIGEST = (
    "f1d3677faf7011c1cf9453294e0821f869f210f49dfc8771f4d600988e53d5e9"
)
WORK112_CANCELLATION_THEOREM_DIGEST = (
    "210a3dd0039278b77c2ca61431c3ca79bcf3d27ba0927971465d369db5544830"
)
WORK113_REPORT_DIGEST = (
    "3a41ff7b3fd7cb9ba217f6301b058a89145e3310dfa3c255415c5ef409476f05"
)
WORK113_ZERO_NORMAL_DIGEST = (
    "677253c2a26471004083833c1abecd843fe2a17ce1379669182eef37fc957709"
)

WeightKey = tuple[tuple[tuple[int, ...], int], ...]
OccurrenceToken = tuple[int, tuple[int, ...]]


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact_payload_equal(left: object, right: object) -> bool:
    """Recursive certificate equality without ``True == 1`` coercion."""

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


def _pins_verify(pins: object) -> bool:
    if not _exact_payload_equal(pins, FROZEN_SOURCE_PINS):
        return False
    root = _root()
    try:
        return all(
            (root / path).is_file()
            and hashlib.sha256((root / path).read_bytes()).hexdigest() == digest
            for path, digest in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


def _degree(value: object) -> int:
    if type(value) is not int or value < 0:
        raise TypeError("a stabilization degree is one exact nonnegative integer")
    return value


def _literal_sphere(value: kf.CertifiedGBallObject) -> am.SemanticSphere:
    if type(value) is not kf.CertifiedGBallObject or not _literal_valid(value):
        raise TypeError("a component comparison needs one exact literal object")
    sphere = value.semantic_macroball.rebuild().semantic
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("a literal object did not rebuild an exact semantic sphere")
    return sphere


def _occurrence_tokens(
    occurrences: tuple[am.SignedOccurrence, ...],
) -> tuple[OccurrenceToken, ...]:
    if type(occurrences) is not tuple or any(
        type(row) is not am.SignedOccurrence for row in occurrences
    ):
        raise TypeError("an occurrence commitment needs one exact signed tuple")
    return tuple((row.sign, row.atoms) for row in occurrences)


@lru_cache(maxsize=1)
def _literal_report() -> lf.LiteralFibredDisposition:
    return lf.build_literal_fibred_disposition()


@lru_cache(maxsize=1)
def _morse_report() -> ml.MorseLocalizationReport:
    return ml.build_morse_localization_report()


@lru_cache(maxsize=1)
def _literal_report_valid() -> bool:
    return _literal_report().verifies()


@lru_cache(maxsize=1)
def _morse_report_valid() -> bool:
    return _morse_report().verifies()


@lru_cache(maxsize=1)
def _literal_invariant_valid() -> bool:
    return lf.build_v31_invariant().verifies()


def _sdr_valid(value: ml.IntegralMorseSDRCertificate) -> bool:
    return (
        type(value) is ml.IntegralMorseSDRCertificate
        and value.verifies()
    )


def _literal_valid(value: kf.CertifiedGBallObject) -> bool:
    """Replay a literal object without value-keyed cache aliasing.

    Frozen dataclass equality follows ordinary Python numeric equality, so a
    malformed ``True`` can compare and hash like the integer ``1``.  The
    predecessor verifier rejects stale digests, but one re-sealed occurrence
    token can still exploit that equality.  Rebuilding from the certified
    fibre and comparing recursively with exact types closes both routes.
    """

    if type(value) is not kf.CertifiedGBallObject or not value.verifies():
        return False
    try:
        expected = lf.certified_object(value.certified_fibre)
    except (TypeError, ValueError, AssertionError, AttributeError):
        return False
    return _exact_payload_equal(value, expected)


def literal_component_key(value: kf.CertifiedGBallObject) -> WeightKey:
    """Canonical Work-86 key of one literal representative.

    Equality of this key, rather than equality of parsed SymPy expressions,
    is the executable classifier used by the comparison.
    """

    sphere = _literal_sphere(value)
    normal = gn.normalize_occurrences(am.U(sphere))
    if not normal.verifies():
        raise AssertionError("the literal representative failed Work-86 replay")
    return normal.coefficient_table.entries


def long_active_occurrence_spectrum(
    value: am.SemanticSphere | am.Macroball | kf.CertifiedGBallObject,
) -> tuple[int, ...]:
    """Shift Work 112's cutoff-four active valences down by four.

    On a canonical occurrence section ``G(a)`` this is literally the sorted
    multiset of occurrence degrees in ``a``.  On a general literal object it
    remains a shifted semantic-face invariant; it is never reconstructed from
    a cancelled coefficient table.
    """

    values = lf.active_polygon_spectrum(value)
    if type(values) is not tuple or any(
        type(entry) is not int or entry < 4 for entry in values
    ):
        raise AssertionError("the long-active spectrum violated its cutoff")
    return tuple(entry - 4 for entry in values)


def canonical_g_occurrence_bag(
    realization: ml.IntegralMorseSDRCertificate,
) -> tuple[am.SignedOccurrence, ...]:
    """Canonical finite ``G`` bag of one *realized* Work-113 normal."""

    if (
        type(realization) is not ml.IntegralMorseSDRCertificate
        or not _sdr_valid(realization)
    ):
        raise TypeError("a canonical G bag needs one realized exact SDR")
    word = realization.target.coefficient_table.normal_word()
    signed = tuple(
        am.SignedOccurrence(row.sign, row.atoms) for row in word.occurrences
    )
    bag = am.raw_occurrence_bag(signed).occurrences
    if gn.OccurrenceWord.from_signed(bag).coefficient_table != (
        realization.target.coefficient_table
    ):
        raise AssertionError("the canonical G bag changed its coefficient table")
    return bag


@dataclass(frozen=True)
class LiteralMorseImageCertificate:
    """One representative-level witness for the quotient-set comparison."""

    source: kf.CertifiedGBallObject
    semantic_literal_digest: str
    component_realization: ml.IntegralMorseSDRCertificate
    localized_target: ml.LocalizedObject
    coefficient_key: WeightKey
    phi_srepr: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-literal-morse-image-v1",
            self.source.object_digest,
            self.semantic_literal_digest,
            self.component_realization.sdr_digest,
            self.localized_target.object_digest,
            self.coefficient_key,
            self.phi_srepr,
        )

    def verifies(self) -> bool:
        if (
            type(self.source) is not kf.CertifiedGBallObject
            or type(self.component_realization)
            is not ml.IntegralMorseSDRCertificate
            or type(self.localized_target) is not ml.LocalizedObject
            or not _literal_valid(self.source)
            or not _sdr_valid(self.component_realization)
            or not self.localized_target.verifies()
        ):
            return False
        try:
            sphere = _literal_sphere(self.source)
            expected_target = ml.localized_normal(
                self.component_realization.target
            )
            expected_key = literal_component_key(self.source)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            _exact_payload_equal(
                self.semantic_literal_digest, ml._sphere_literal_digest(sphere)
            )
            and _exact_payload_equal(self.localized_target, expected_target)
            and _exact_payload_equal(
                self.coefficient_key,
                self.component_realization.target.coefficient_table.entries,
            )
            and _exact_payload_equal(self.coefficient_key, expected_key)
            and _exact_payload_equal(self.phi_srepr, self.source.phi_srepr)
            and _exact_payload_equal(
                self.phi_srepr,
                self.component_realization.transferred_weight_srepr,
            )
            and _exact_payload_equal(
                self.phi_srepr, self.component_realization.target.weight_srepr
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_literal_morse_image(
    value: kf.CertifiedGBallObject,
    component_realization: ml.IntegralMorseSDRCertificate | None = None,
) -> LiteralMorseImageCertificate:
    sphere = _literal_sphere(value)
    if component_realization is None:
        component_realization = ml.build_integral_morse_sdr(sphere)
    elif (
        type(component_realization) is not ml.IntegralMorseSDRCertificate
        or not _sdr_valid(component_realization)
    ):
        raise TypeError("the supplied target-component realization is not exact")
    key = literal_component_key(value)
    if not _exact_payload_equal(
        key, component_realization.target.coefficient_table.entries
    ):
        raise ValueError("the supplied realization lies in a different component")
    provisional = LiteralMorseImageCertificate(
        value,
        ml._sphere_literal_digest(sphere),
        component_realization,
        ml.localized_normal(component_realization.target),
        key,
        value.phi_srepr,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the literal-to-Morse representative failed replay")
    return result


def v31_step_preserves_component_key(step: lf.V31TotalStep) -> bool:
    """Total six-family executable well-definedness check for one step."""

    if type(step) is not lf.V31TotalStep:
        return False
    try:
        invariant = lf.build_v31_invariant()
        return (
            _literal_invariant_valid()
            and step.admits(invariant.inventory)
            and invariant.proves_step(step)
            and _exact_payload_equal(
                literal_component_key(step.source),
                literal_component_key(step.target),
            )
        )
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        return False


@dataclass(frozen=True)
class MorseComponentPreimageCertificate:
    """A literal representative of one realized Morse component.

    The realization witnesses the ``Set.range`` condition.  The certificate
    does not assert that an arbitrary unverified polynomial normal is literal
    geometry.
    """

    realization: ml.IntegralMorseSDRCertificate
    literal_preimage: kf.CertifiedGBallObject
    image: LiteralMorseImageCertificate
    localized_target: ml.LocalizedObject
    same_component_by_weight_key: bool
    covers_original_kind: bool
    covers_normal_kind: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-morse-component-preimage-v1",
            self.realization.sdr_digest,
            self.literal_preimage.object_digest,
            self.image.certificate_digest,
            self.localized_target.object_digest,
            self.same_component_by_weight_key,
            self.covers_original_kind,
            self.covers_normal_kind,
        )

    def verifies(self) -> bool:
        if (
            type(self.realization) is not ml.IntegralMorseSDRCertificate
            or type(self.literal_preimage) is not kf.CertifiedGBallObject
            or type(self.image) is not LiteralMorseImageCertificate
            or type(self.localized_target) is not ml.LocalizedObject
            or not _sdr_valid(self.realization)
            or not _literal_valid(self.literal_preimage)
            or not self.image.verifies()
            or not self.localized_target.verifies()
        ):
            return False
        try:
            expected_literal = lf.certified_object(self.realization.source.sphere)
            normal = ml.localized_normal(self.realization.target)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            _exact_payload_equal(self.literal_preimage, expected_literal)
            and _exact_payload_equal(self.image.source, self.literal_preimage)
            and _exact_payload_equal(
                self.image.component_realization, self.realization
            )
            and _exact_payload_equal(
                self.image.coefficient_key,
                self.realization.target.coefficient_table.entries,
            )
            and _exact_payload_equal(self.localized_target, normal)
            and _exact_payload_equal(
                self.image.localized_target.weight_key, normal.weight_key
            )
            and self.same_component_by_weight_key is True
            and self.covers_original_kind is True
            and self.covers_normal_kind is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_morse_component_preimage(
    realization: ml.IntegralMorseSDRCertificate,
) -> MorseComponentPreimageCertificate:
    if (
        type(realization) is not ml.IntegralMorseSDRCertificate
        or not _sdr_valid(realization)
    ):
        raise TypeError("a component preimage needs one realized exact SDR")
    literal = lf.certified_object(realization.source.sphere)
    image = build_literal_morse_image(literal, realization)
    target = ml.localized_normal(realization.target)
    provisional = MorseComponentPreimageCertificate(
        realization, literal, image, target, True, True, True, ""
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a realized Morse component lacked its literal preimage")
    return result


@dataclass(frozen=True)
class RealizedFibreStabilizationCertificate:
    """One finite member of the uniform every-realized-fibre family."""

    realization: ml.IntegralMorseSDRCertificate
    degree: int
    canonical_occurrence_bag: tuple[am.SignedOccurrence, ...]
    stabilized_occurrence_bag: tuple[am.SignedOccurrence, ...]
    base_long_active_spectrum: tuple[int, ...]
    stabilized_long_active_spectrum: tuple[int, ...]
    literal: kf.CertifiedGBallObject
    image: LiteralMorseImageCertificate
    localized_target: ml.LocalizedObject
    same_morse_component_by_weight_key: bool
    invariant_digest: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-realized-fibre-stabilization-v1",
            self.realization.sdr_digest,
            self.degree,
            _occurrence_tokens(self.canonical_occurrence_bag),
            _occurrence_tokens(self.stabilized_occurrence_bag),
            self.base_long_active_spectrum,
            self.stabilized_long_active_spectrum,
            self.literal.object_digest,
            self.image.certificate_digest,
            self.localized_target.object_digest,
            self.same_morse_component_by_weight_key,
            self.invariant_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self.degree) is not int
            or self.degree < 0
            or type(self.realization) is not ml.IntegralMorseSDRCertificate
            or type(self.literal) is not kf.CertifiedGBallObject
            or type(self.image) is not LiteralMorseImageCertificate
            or type(self.localized_target) is not ml.LocalizedObject
            or not _sdr_valid(self.realization)
            or not _literal_valid(self.literal)
            or not self.image.verifies()
            or not self.localized_target.verifies()
        ):
            return False
        try:
            invariant = lf.build_v31_invariant()
            canonical = canonical_g_occurrence_bag(self.realization)
            pair = (
                am.SignedOccurrence(1, (0,) * self.degree),
                am.SignedOccurrence(-1, (0,) * self.degree),
            )
            stabilized = am.raw_occurrence_bag(canonical + pair).occurrences
            macroball = am.G(stabilized)
            expected_literal = lf.certified_object(macroball)
            expected_target = ml.localized_normal(self.realization.target)
            base_spectrum = tuple(sorted(len(row.atoms) for row in canonical))
            expected_spectrum = tuple(sorted(
                base_spectrum + (self.degree, self.degree)
            ))
            actual_bag = am.raw_occurrence_bag(
                am.U(self.literal.semantic_macroball.rebuild().semantic)
            ).occurrences
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            _literal_invariant_valid()
            and _exact_payload_equal(self.invariant_digest, invariant.certificate_digest)
            and _exact_payload_equal(self.invariant_digest, WORK112_INVARIANT_DIGEST)
            and _exact_payload_equal(self.canonical_occurrence_bag, canonical)
            and _exact_payload_equal(self.stabilized_occurrence_bag, stabilized)
            and _exact_payload_equal(self.base_long_active_spectrum, base_spectrum)
            and _exact_payload_equal(
                self.stabilized_long_active_spectrum, expected_spectrum
            )
            and _exact_payload_equal(actual_bag, stabilized)
            and _exact_payload_equal(self.literal, expected_literal)
            and _exact_payload_equal(
                long_active_occurrence_spectrum(self.literal), expected_spectrum
            )
            and _exact_payload_equal(self.image.source, self.literal)
            and _exact_payload_equal(
                self.image.coefficient_key,
                self.realization.target.coefficient_table.entries,
            )
            and _exact_payload_equal(
                self.image.phi_srepr, self.realization.transferred_weight_srepr
            )
            and _exact_payload_equal(self.localized_target, expected_target)
            and _exact_payload_equal(
                self.image.localized_target.weight_key,
                self.localized_target.weight_key,
            )
            and self.same_morse_component_by_weight_key is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_realized_fibre_stabilization(
    realization: ml.IntegralMorseSDRCertificate,
    degree: int,
) -> RealizedFibreStabilizationCertificate:
    degree = _degree(degree)
    if (
        type(realization) is not ml.IntegralMorseSDRCertificate
        or not _sdr_valid(realization)
    ):
        raise TypeError("a fibre stabilization needs one realized exact SDR")
    canonical = canonical_g_occurrence_bag(realization)
    stabilized = am.raw_occurrence_bag(canonical + (
        am.SignedOccurrence(1, (0,) * degree),
        am.SignedOccurrence(-1, (0,) * degree),
    )).occurrences
    literal = lf.certified_object(am.G(stabilized))
    image = build_literal_morse_image(literal, realization)
    target = ml.localized_normal(realization.target)
    base_spectrum = tuple(sorted(len(row.atoms) for row in canonical))
    provisional = RealizedFibreStabilizationCertificate(
        realization,
        degree,
        canonical,
        stabilized,
        base_spectrum,
        tuple(sorted(base_spectrum + (degree, degree))),
        literal,
        image,
        target,
        True,
        lf.build_v31_invariant().certificate_digest,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the every-fibre stabilization member failed replay")
    return result


def stabilizations_are_literal_separated(
    left: RealizedFibreStabilizationCertificate,
    right: RealizedFibreStabilizationCertificate,
) -> bool:
    """Derive literal component separation from the preserved spectrum."""

    if (
        type(left) is not RealizedFibreStabilizationCertificate
        or type(right) is not RealizedFibreStabilizationCertificate
        or not left.verifies()
        or not right.verifies()
        or not _exact_payload_equal(left.realization, right.realization)
        or left.degree == right.degree
    ):
        return False
    return (
        left.stabilized_long_active_spectrum
        != right.stabilized_long_active_spectrum
        and _exact_payload_equal(left.image.coefficient_key, right.image.coefficient_key)
        and left.same_morse_component_by_weight_key is True
        and right.same_morse_component_by_weight_key is True
        and _literal_invariant_valid()
    )


@dataclass(frozen=True)
class FormalComparisonSeam:
    """Hash-bound formal result and the honest Python/Lean instantiation seam."""

    lean_path: str
    lean_sha256: str
    theorem_names: tuple[str, ...]
    executable_literal_type: str
    formal_literal_type: str
    supplied_bridge_data: tuple[str, ...]
    formal_zero_port_section_implementation: str
    executable_objects_are_lean_terms: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-formal-comparison-seam-v1",
            self.lean_path,
            self.lean_sha256,
            self.theorem_names,
            self.executable_literal_type,
            self.formal_literal_type,
            self.supplied_bridge_data,
            self.formal_zero_port_section_implementation,
            self.executable_objects_are_lean_terms,
        )

    def verifies(self) -> bool:
        expected_names = (
            "literalComponentPhi",
            "literalComponentPhi_surjective",
            "literalToMorseComponent",
            "literalToMorseComponent_triangle",
            "literalToMorseComponent_surjective",
            "literalToMorseComponent_eq_iff_phi_eq",
            "literalComponentsEquivSigmaPhiResidualModuli",
            "morseFibreEquivPhiResidualModuli",
            "literalToMorseComponent_injective_iff",
            "residualFibreEmbedding",
            "stabilizedValenceSpectrum_injective",
            "UniformResidualStabilization",
            "uniformResidualStabilizationOfCancellationFormula",
            "everyPhiResidualFibreEmbedding",
            "everyMorseComparisonFibreEmbedding",
            "literalToMorseComponent_not_injective_of_uniform_stabilization",
        )
        path = _root() / self.lean_path
        try:
            text = path.read_text()
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
        except OSError:
            return False
        return (
            self.lean_path
            == "env-lean/EnvLean/ComponentModuliComparison.lean"
            and _is_digest(self.lean_sha256)
            and self.lean_sha256 == digest
            and _exact_payload_equal(self.theorem_names, expected_names)
            and all(name in text for name in self.theorem_names)
            and "FormalZeroPortSectionImplementation" in text
            and self.executable_literal_type
            == "kernel_falsifier.CertifiedGBallObject in exact selected v3.1"
            and self.formal_literal_type
            == "a parameter of LiteralSemanticPresentation, not a Python datatype"
            and self.supplied_bridge_data == (
                "semantic projection rebuilds the exact Work80 SemanticSphere",
                "canonical certified-object construction sections every Work80 SemanticSphere",
                "six-family Work112 replay proves semantic Phi and long-active spectrum preservation",
                "canonical G of the Work86 normal-word bag plus an opposite degree-n pair realizes the uniform source",
            )
            and self.formal_zero_port_section_implementation
            == "executable Python construction supplied to the formal UniformResidualStabilization hypotheses; no cross-language definitional equality is claimed"
            and self.executable_objects_are_lean_terms is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_formal_seam() -> FormalComparisonSeam:
    path = _root() / "env-lean/EnvLean/ComponentModuliComparison.lean"
    provisional = FormalComparisonSeam(
        "env-lean/EnvLean/ComponentModuliComparison.lean",
        hashlib.sha256(path.read_bytes()).hexdigest(),
        (
            "literalComponentPhi",
            "literalComponentPhi_surjective",
            "literalToMorseComponent",
            "literalToMorseComponent_triangle",
            "literalToMorseComponent_surjective",
            "literalToMorseComponent_eq_iff_phi_eq",
            "literalComponentsEquivSigmaPhiResidualModuli",
            "morseFibreEquivPhiResidualModuli",
            "literalToMorseComponent_injective_iff",
            "residualFibreEmbedding",
            "stabilizedValenceSpectrum_injective",
            "UniformResidualStabilization",
            "uniformResidualStabilizationOfCancellationFormula",
            "everyPhiResidualFibreEmbedding",
            "everyMorseComparisonFibreEmbedding",
            "literalToMorseComponent_not_injective_of_uniform_stabilization",
        ),
        "kernel_falsifier.CertifiedGBallObject in exact selected v3.1",
        "a parameter of LiteralSemanticPresentation, not a Python datatype",
        (
            "semantic projection rebuilds the exact Work80 SemanticSphere",
            "canonical certified-object construction sections every Work80 SemanticSphere",
            "six-family Work112 replay proves semantic Phi and long-active spectrum preservation",
            "canonical G of the Work86 normal-word bag plus an opposite degree-n pair realizes the uniform source",
        ),
        "executable Python construction supplied to the formal UniformResidualStabilization hypotheses; no cross-language definitional equality is claimed",
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work114 formal comparison seam failed replay")
    return result


@dataclass(frozen=True)
class EveryRealizedFibreModuliCertificate:
    identifier: str
    literal_invariant_digest: str
    morse_report_digest: str
    canonical_base_formula: str
    stabilization_formula: str
    separator_formula: str
    fibre_formula: str
    index_domain: str
    all_realized_phi_fibres: bool
    nat_injection_in_each_fibre: bool
    finite_panel_is_universal_proof: bool
    formal_seam_digest: str
    panel_coordinates: tuple[tuple[int, int], ...]
    panel: tuple[RealizedFibreStabilizationCertificate, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-every-realized-fibre-moduli-v1",
            self.identifier,
            self.literal_invariant_digest,
            self.morse_report_digest,
            self.canonical_base_formula,
            self.stabilization_formula,
            self.separator_formula,
            self.fibre_formula,
            self.index_domain,
            self.all_realized_phi_fibres,
            self.nat_injection_in_each_fibre,
            self.finite_panel_is_universal_proof,
            self.formal_seam_digest,
            self.panel_coordinates,
            tuple(row.certificate_digest for row in self.panel),
        )

    def verifies(self, seam: FormalComparisonSeam | None = None) -> bool:
        formal = _build_formal_seam() if seam is None else seam
        morse = _morse_report()
        if (
            type(formal) is not FormalComparisonSeam
            or not formal.verifies()
            or type(self.panel_coordinates) is not tuple
            or type(self.panel) is not tuple
            or len(self.panel_coordinates) != len(self.panel)
            or any(
                type(row) is not RealizedFibreStabilizationCertificate
                or not row.verifies()
                for row in self.panel
            )
        ):
            return False
        expected_coordinates = ((0, 0), (0, 1), (1, 0), (1, 3), (2, 1), (2, 4))
        coordinates_ok = all(
            type(index) is int
            and type(degree) is int
            and 0 <= index < len(morse.panel_sdrs)
            and degree >= 0
            and _exact_payload_equal(row.realization, morse.panel_sdrs[index])
            and row.degree == degree
            for (index, degree), row in zip(self.panel_coordinates, self.panel)
        )
        grouped = {
            index: tuple(
                row for (candidate, _), row in zip(self.panel_coordinates, self.panel)
                if candidate == index
            )
            for index in (0, 1, 2)
        }
        separation_ok = all(
            len(rows) == 2 and stabilizations_are_literal_separated(*rows)
            for rows in grouped.values()
        )
        return (
            _morse_report_valid()
            and self.identifier == "uniform-canonical-G-opposite-pair/v1"
            and self.literal_invariant_digest == WORK112_INVARIANT_DIGEST
            and self.literal_invariant_digest
            == lf.build_v31_invariant().certificate_digest
            and self.morse_report_digest == WORK113_REPORT_DIGEST
            and self.morse_report_digest == morse.report_digest
            and self.canonical_base_formula
            == "a_p is the finite signed normal_word of the realized Work86 coefficient table p"
            and self.stabilization_formula
            == "S(p,n)=G(raw_bag(a_p ++ [(+1,(0,)^n),(-1,(0,)^n)]))"
            and self.separator_formula
            == "L(S(p,n))=sort(map degree a_p ++ [n,n]); Work112 H=map (.+4) L"
            and self.fibre_formula
            == "Phi(S(p,n))=p and compare([S(p,n)]) is the Morse component indexed by p"
            and self.index_domain == "every exact n in Nat, constructed one finite member at a time"
            and self.all_realized_phi_fibres is True
            and self.nat_injection_in_each_fibre is True
            and self.finite_panel_is_universal_proof is False
            and self.formal_seam_digest == formal.certificate_digest
            and _exact_payload_equal(self.panel_coordinates, expected_coordinates)
            and coordinates_ok
            and separation_ok
            and len({row.image.coefficient_key for row in self.panel}) >= 3
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class CountableZeroFibreCertificate:
    cancellation_theorem_digest: str
    component_injection_digest: str
    zero_realization_digest: str
    zero_normal_digest: str
    family_formula: str
    index_domain: str
    finite_panel_degrees: tuple[int, ...]
    finite_panel: tuple[RealizedFibreStabilizationCertificate, ...]
    nat_injection: bool
    exactly_countable_claimed: bool
    materialized_infinite_family: bool
    finite_panel_is_universal_proof: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-countable-zero-fibre-v1",
            self.cancellation_theorem_digest,
            self.component_injection_digest,
            self.zero_realization_digest,
            self.zero_normal_digest,
            self.family_formula,
            self.index_domain,
            self.finite_panel_degrees,
            tuple(row.certificate_digest for row in self.finite_panel),
            self.nat_injection,
            self.exactly_countable_claimed,
            self.materialized_infinite_family,
            self.finite_panel_is_universal_proof,
        )

    def verifies(self) -> bool:
        family = lf.build_cancellation_family_theorem()
        zero = _morse_report().panel_sdrs[0]
        if (
            not family.verifies()
            or not _sdr_valid(zero)
            or type(self.finite_panel_degrees) is not tuple
            or any(type(degree) is not int or degree < 0
                   for degree in self.finite_panel_degrees)
            or type(self.finite_panel) is not tuple
            or len(self.finite_panel) != len(self.finite_panel_degrees)
            or any(
                type(row) is not RealizedFibreStabilizationCertificate
                or not row.verifies()
                for row in self.finite_panel
            )
        ):
            return False
        panel_ok = all(
            row.degree == degree
            and _exact_payload_equal(row.realization, zero)
            and _exact_payload_equal(
                row.literal, lf.build_cancellation_witness(degree).source
            )
            and _exact_payload_equal(row.image.coefficient_key, ())
            and _exact_payload_equal(row.image.phi_srepr, "Integer(0)")
            for degree, row in zip(self.finite_panel_degrees, self.finite_panel)
        )
        pairwise = all(
            stabilizations_are_literal_separated(left, right)
            for index, left in enumerate(self.finite_panel)
            for right in self.finite_panel[index + 1:]
        )
        return (
            self.cancellation_theorem_digest
            == family.theorem_digest == WORK112_CANCELLATION_THEOREM_DIGEST
            and self.component_injection_digest
            == family.component_injection.certificate_digest
            == WORK112_COMPONENT_INJECTION_DIGEST
            and self.zero_realization_digest == zero.sdr_digest
            and self.zero_normal_digest
            == zero.target.object_digest == WORK113_ZERO_NORMAL_DIGEST
            and self.family_formula == "n |-> G([+x_1^n,-x_1^n]) in the zero comparison fibre"
            and self.index_domain
            == "Nat; the certificate stores only requested finite audit members"
            and _exact_payload_equal(self.finite_panel_degrees, (0, 1, 5))
            and len(set(self.finite_panel_degrees)) == len(self.finite_panel_degrees)
            and panel_ok
            and pairwise
            and self.nat_injection is True
            and self.exactly_countable_claimed is False
            and self.materialized_infinite_family is False
            and self.finite_panel_is_universal_proof is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_zero_fibre_member(
    degree: int,
) -> RealizedFibreStabilizationCertificate:
    degree = _degree(degree)
    zero = _morse_report().panel_sdrs[0]
    if not _exact_payload_equal(zero.target.coefficient_table.entries, ()):
        raise AssertionError("the Work113 zero realization lost its empty table")
    result = build_realized_fibre_stabilization(zero, degree)
    expected = lf.build_cancellation_witness(degree).source
    if not _exact_payload_equal(result.literal, expected):
        raise AssertionError("the zero stabilization left the Work112 family")
    return result


@dataclass(frozen=True)
class ComponentModuliReport:
    identifier: str
    literal_presentation_identifier: str
    literal_presentation_digest: str
    morse_presentation_identifier: str
    literal_report_digest: str
    morse_report_digest: str
    domain: str
    intermediate: str
    codomain: str
    map_definition: str
    fibre_rule: str
    comparison_well_defined: bool
    comparison_surjective_on_components: bool
    comparison_injective: bool
    source_pins: tuple[tuple[str, str], ...]
    formal_seam: FormalComparisonSeam
    preimage_panel: tuple[MorseComponentPreimageCertificate, ...]
    every_realized_fibre: EveryRealizedFibreModuliCertificate
    zero_fibre: CountableZeroFibreCertificate
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work114-component-moduli-report-v1",
            self.identifier,
            self.literal_presentation_identifier,
            self.literal_presentation_digest,
            self.morse_presentation_identifier,
            self.literal_report_digest,
            self.morse_report_digest,
            self.domain,
            self.intermediate,
            self.codomain,
            self.map_definition,
            self.fibre_rule,
            self.comparison_well_defined,
            self.comparison_surjective_on_components,
            self.comparison_injective,
            self.source_pins,
            self.formal_seam.certificate_digest,
            tuple(row.certificate_digest for row in self.preimage_panel),
            self.every_realized_fibre.certificate_digest,
            self.zero_fibre.certificate_digest,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        literal = _literal_report()
        morse = _morse_report()
        expected_nonclaims = (
            "the comparison is a function of object-component quotient sets, not a functor or arrow map",
            "no certified SDR contraction or expansion is a literal v3.1 geometric path",
            "the comparison is neither component-injective nor a faithful or conservative reflection",
            "residual Phi fibres are identified as sets but their literal components are not enumerated or completely classified by H",
            "the Nat embeddings are lower bounds; no fibre is proved exactly countable or exhausted by the displayed families",
            "the set-theoretic component section and tree-cotree choices are not canonical or automorphism-natural",
            "the FormalZeroPortSectionImplementation is an explicit cross-language hypothesis seam, not definitional equality of Python and Lean objects",
            "no Work82 external PL adapter or arbitrary interior-carrier normalization is discharged",
            "no hom-set classification, coherence, convergence, path bound, or finite derivation type follows",
            "the scope is the exact selected v3.1 literal relation and Work113 generated Morse relation only",
        )
        if (
            not _literal_report_valid()
            or not _morse_report_valid()
            or type(self.formal_seam) is not FormalComparisonSeam
            or not self.formal_seam.verifies()
            or type(self.preimage_panel) is not tuple
            or any(
                type(row) is not MorseComponentPreimageCertificate
                or not row.verifies()
                for row in self.preimage_panel
            )
            or type(self.every_realized_fibre)
            is not EveryRealizedFibreModuliCertificate
            or not self.every_realized_fibre.verifies(self.formal_seam)
            or type(self.zero_fibre) is not CountableZeroFibreCertificate
            or not self.zero_fibre.verifies()
        ):
            return False
        expected_preimages = tuple(morse.panel_sdrs[index] for index in (0, 2, 7))
        return (
            self.identifier == COMPONENT_MODULI_IDENTIFIER
            and self.literal_presentation_identifier
            == literal.presentation_identifier == lf.V31_PRESENTATION_IDENTIFIER
            and self.literal_presentation_digest
            == literal.presentation_digest == lf.V31_PRESENTATION_DIGEST
            and self.morse_presentation_identifier
            == morse.identifier == ml.MORSE_LOCALIZATION_IDENTIFIER
            and self.literal_report_digest
            == literal.report_digest == WORK112_REPORT_DIGEST
            and self.morse_report_digest
            == morse.report_digest == WORK113_REPORT_DIGEST
            and self.domain == "pi0 of the exact selected literal v3.1 EqvGen relation"
            and self.intermediate == "the realized image im(Phi) of Work80 SemanticSphere"
            and self.codomain == "pi0 of M_poly/generated-certified-tree-cotree-sdr/v1"
            and self.map_definition
            == "[B]_literal |-> Phi(B) in im(Phi) |-> Work113Equiv.symm(Phi(B))"
            and self.fibre_rule
            == "compare(c1)=compare(c2) iff literalComponentPhi(c1)=literalComponentPhi(c2); each target fibre is the corresponding residual Phi-moduli set"
            and self.comparison_well_defined is True
            and self.comparison_surjective_on_components is True
            and self.comparison_injective is False
            and _pins_verify(self.source_pins)
            and len(self.preimage_panel) == 3
            and all(
                _exact_payload_equal(row.realization, expected)
                for row, expected in zip(self.preimage_panel, expected_preimages)
            )
            and self.every_realized_fibre.all_realized_phi_fibres is True
            and self.every_realized_fibre.nat_injection_in_each_fibre is True
            and self.zero_fibre.nat_injection is True
            and _exact_payload_equal(self.nonclaims, expected_nonclaims)
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_component_moduli_report() -> ComponentModuliReport:
    literal = _literal_report()
    morse = _morse_report()
    seam = _build_formal_seam()

    coordinates = ((0, 0), (0, 1), (1, 0), (1, 3), (2, 1), (2, 4))
    panel = tuple(
        build_realized_fibre_stabilization(morse.panel_sdrs[index], degree)
        for index, degree in coordinates
    )
    every_provisional = EveryRealizedFibreModuliCertificate(
        "uniform-canonical-G-opposite-pair/v1",
        literal.invariant.certificate_digest,
        morse.report_digest,
        "a_p is the finite signed normal_word of the realized Work86 coefficient table p",
        "S(p,n)=G(raw_bag(a_p ++ [(+1,(0,)^n),(-1,(0,)^n)]))",
        "L(S(p,n))=sort(map degree a_p ++ [n,n]); Work112 H=map (.+4) L",
        "Phi(S(p,n))=p and compare([S(p,n)]) is the Morse component indexed by p",
        "every exact n in Nat, constructed one finite member at a time",
        True,
        True,
        False,
        seam.certificate_digest,
        coordinates,
        panel,
        "",
    )
    every = replace(
        every_provisional,
        certificate_digest=_sha256(every_provisional.canonical_payload),
    )
    if not every.verifies(seam):
        raise AssertionError("the every-realized-fibre theorem failed replay")

    zero_panel = tuple(build_zero_fibre_member(degree) for degree in (0, 1, 5))
    cancellation = literal.cancellation_family
    zero_provisional = CountableZeroFibreCertificate(
        cancellation.theorem_digest,
        cancellation.component_injection.certificate_digest,
        morse.panel_sdrs[0].sdr_digest,
        morse.panel_sdrs[0].target.object_digest,
        "n |-> G([+x_1^n,-x_1^n]) in the zero comparison fibre",
        "Nat; the certificate stores only requested finite audit members",
        (0, 1, 5),
        zero_panel,
        True,
        False,
        False,
        False,
        "",
    )
    zero = replace(
        zero_provisional,
        certificate_digest=_sha256(zero_provisional.canonical_payload),
    )
    if not zero.verifies():
        raise AssertionError("the countable zero-fibre specialization failed replay")

    preimages = tuple(
        build_morse_component_preimage(morse.panel_sdrs[index])
        for index in (0, 2, 7)
    )
    provisional = ComponentModuliReport(
        COMPONENT_MODULI_IDENTIFIER,
        literal.presentation_identifier,
        literal.presentation_digest,
        morse.identifier,
        literal.report_digest,
        morse.report_digest,
        "pi0 of the exact selected literal v3.1 EqvGen relation",
        "the realized image im(Phi) of Work80 SemanticSphere",
        "pi0 of M_poly/generated-certified-tree-cotree-sdr/v1",
        "[B]_literal |-> Phi(B) in im(Phi) |-> Work113Equiv.symm(Phi(B))",
        "compare(c1)=compare(c2) iff literalComponentPhi(c1)=literalComponentPhi(c2); each target fibre is the corresponding residual Phi-moduli set",
        True,
        True,
        False,
        FROZEN_SOURCE_PINS,
        seam,
        preimages,
        every,
        zero,
        (
            "the comparison is a function of object-component quotient sets, not a functor or arrow map",
            "no certified SDR contraction or expansion is a literal v3.1 geometric path",
            "the comparison is neither component-injective nor a faithful or conservative reflection",
            "residual Phi fibres are identified as sets but their literal components are not enumerated or completely classified by H",
            "the Nat embeddings are lower bounds; no fibre is proved exactly countable or exhausted by the displayed families",
            "the set-theoretic component section and tree-cotree choices are not canonical or automorphism-natural",
            "the FormalZeroPortSectionImplementation is an explicit cross-language hypothesis seam, not definitional equality of Python and Lean objects",
            "no Work82 external PL adapter or arbitrary interior-carrier normalization is discharged",
            "no hom-set classification, coherence, convergence, path bound, or finite derivation type follows",
            "the scope is the exact selected v3.1 literal relation and Work113 generated Morse relation only",
        ),
        "",
    )
    result = replace(provisional, report_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the Work114 component-moduli report failed replay")
    return result
