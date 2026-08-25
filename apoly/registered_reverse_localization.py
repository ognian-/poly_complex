"""Work 121 registered-reverse localization, executable Phase 1.

This module forms the *typed symmetric completion* of the exact Work-112
``v3.1`` generator inventory.  For every verified raw seed ``g : X -> Y`` it
adds two positive tokens

``F(g) : X -> Y`` and ``R(g) : Y -> X``.

``R(g)`` is new syntax indexed by the same raw seed.  It is deliberately not
a ``V31TotalStep`` and is not identified with any inverse payload already
registered by the raw presentation.  Two separately typed inverse-bigon
cells make the images of ``F(g)`` and ``R(g)`` mutually inverse in the
quotient.  The executable quotient normal form therefore rewrites positive
``R(g)`` as the formal inverse of positive ``F(g)`` and freely reduces.

The finite panels below are exact nonvacuity and mutation surfaces.  Lean
owns the universal construction in Phase 2.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import boundary_fibration as bf
from . import choice_free_localization as cf
from . import kernel_falsifier as kf
from . import literal_fibred_disposition as lf
from . import morse_localization as ml
from . import proof_relevant_choice_coherence as pc
from . import proof_relevant_localization as pr
from . import typed_two_quotient as tq


__all__ = [
    "REGISTERED_REVERSE_LOCALIZATION_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "TRANSITIVE_SOURCE_PIN_SETS",
    "GeneratorOrientation",
    "PathTraversal",
    "InverseBigonKind",
    "DescentImageRule",
    "DescentMorseImage",
    "RegisteredReverseGenerator",
    "RegisteredReverseLetter",
    "RegisteredReversePath",
    "VerticalHistoryObstructionCertificate",
    "NonRepresentativeSeedCertificate",
    "RegisteredReverseGeneratorPanel",
    "InverseBigonCellCertificate",
    "RegisteredReverseQuotientCertificate",
    "RegisteredReverseDescentCertificate",
    "DescentBigonRespectCertificate",
    "Work119DescentSeamCertificate",
    "RegisteredReverseLocalizationReport",
    "forward_generator",
    "registered_reverse",
    "inverse_bigon_cell",
    "path_identity",
    "path_generator",
    "path_compose",
    "path_inverse",
    "quotient_word",
    "quotient_paths_equal",
    "build_vertical_history_obstruction",
    "build_generator_panel",
    "build_inverse_bigon_cells",
    "build_quotient_certificate_panel",
    "build_descent_certificate_panel",
    "build_descent_bigon_panel",
    "build_work119_descent_seam",
    "build_registered_reverse_localization_report",
]


REGISTERED_REVERSE_LOCALIZATION_IDENTIFIER = (
    "M_path/v3.1-registered-reverse/typed-symmetric-completion/v1"
)

# Freeze every executable/formal predecessor plus the finalized Work-121 Lean
# module; transitive predecessor pin sets are replayed separately below.
FROZEN_SOURCE_PINS = (
    (
        "apoly/literal_fibred_disposition.py",
        "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5",
    ),
    (
        "apoly/proof_relevant_localization.py",
        "8ff62d5da413db91187e27811300e752d513969e4c9d20bf8e176cc4da42e3a0",
    ),
    (
        "apoly/proof_relevant_choice_coherence.py",
        "6f5ef8354c79450f14c39323aaf715bb4bd798972561b9008f85c116ef768790",
    ),
    (
        "apoly/choice_free_localization.py",
        "916620f8fb35f1532b13999128f6acb9fc84287874645d00a84185bb9a5887dc",
    ),
    (
        "apoly/typed_two_quotient.py",
        "c0abbc8a5a2fcd0a21f739c86c2785cd0fc329dac1c129e4a8c94381bc704134",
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
    (
        "env-lean/EnvLean/TypedTwoQuotient.lean",
        "17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60",
    ),
    (
        "env-lean/EnvLean/RegisteredReverseLocalization.lean",
        "14287da7a4f0fb914d12d619bfe16eaa297978b5b3e8c891286b810ca3d48986",
    ),
)

TRANSITIVE_SOURCE_PIN_SETS = (
    ("work112-runtime", lf.FROZEN_SOURCE_PINS),
    ("work117-runtime", pr.FROZEN_SOURCE_PINS),
    ("work118-runtime", pc.FROZEN_SOURCE_PINS),
    ("work119-runtime", cf.FROZEN_SOURCE_PINS),
    ("work120-runtime", tq.FROZEN_SOURCE_PINS),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    """Compare certificate syntax without subclass or coercion acceptance."""

    if left is right:
        return True
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, Enum):
        return left is right
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    if isinstance(left, dict):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact(left_key, right_key):
                    if not _exact(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return bool(left == right)


def _pins_verify(pins: object | None = None) -> bool:
    actual = FROZEN_SOURCE_PINS if pins is None else pins
    if type(actual) is not tuple or not _exact(actual, FROZEN_SOURCE_PINS):
        return False
    try:
        return all(
            type(relative) is str
            and _is_sha256(expected)
            and (_root() / relative).is_file()
            and hashlib.sha256((_root() / relative).read_bytes()).hexdigest()
                == expected
            for relative, expected in actual
        )
    except OSError:
        return False


def _pin_files_verify(pins: object) -> bool:
    if type(pins) is not tuple:
        return False
    try:
        return all(
            type(row) is tuple
            and len(row) == 2
            and type(row[0]) is str
            and _is_sha256(row[1])
            and (_root() / row[0]).is_file()
            and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
                == row[1]
            for row in pins
        )
    except OSError:
        return False


def _transitive_pins_verify(pin_sets: object = None) -> bool:
    actual = TRANSITIVE_SOURCE_PIN_SETS if pin_sets is None else pin_sets
    live = (
        ("work112-runtime", lf.FROZEN_SOURCE_PINS),
        ("work117-runtime", pr.FROZEN_SOURCE_PINS),
        ("work118-runtime", pc.FROZEN_SOURCE_PINS),
        ("work119-runtime", cf.FROZEN_SOURCE_PINS),
        ("work120-runtime", tq.FROZEN_SOURCE_PINS),
    )
    return (
        type(actual) is tuple
        and _exact(actual, TRANSITIVE_SOURCE_PIN_SETS)
        and _exact(live, TRANSITIVE_SOURCE_PIN_SETS)
        and all(
            type(label) is str
            and bool(label)
            and _pin_files_verify(pins)
            for label, pins in actual
        )
    )


def _predecessor_pins_replay() -> bool:
    """Fail closed across the warm Work-117--120 helper caches."""

    try:
        return (
            _pins_verify()
            and _transitive_pins_verify()
            and pr._pins_verify(pr.FROZEN_SOURCE_PINS) is True
            and pc._pins_verify(pc.FROZEN_SOURCE_PINS) is True
            and cf._pins_verify(cf.FROZEN_SOURCE_PINS) is True
            and tq._pins_verify(tq.FROZEN_SOURCE_PINS) is True
            and tq._predecessor_pins_verify() is True
        )
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _typed_digest(value: object) -> str:
    """Hash full exact certificate syntax, including replay transcripts."""

    return _sha256((
        "work121-exact-typed-certificate-token-v1",
        pc._typed_certificate_token(value),
    ))


_OBJECT_TOKEN_CACHE: dict[int, tuple[kf.CertifiedGBallObject, str]] = {}


def _object_token(value: kf.CertifiedGBallObject) -> str:
    if type(value) is not kf.CertifiedGBallObject:
        raise TypeError("an endpoint token needs one exact certified G-ball object")
    key = id(value)
    cached = _OBJECT_TOKEN_CACHE.get(key)
    if cached is not None:
        if cached[0] is not value:
            raise ValueError("a live endpoint identity key was reused")
        return cached[1]
    token = _typed_digest(value)
    _OBJECT_TOKEN_CACHE[key] = (value, token)
    return token


_VALID_OBJECT_CACHE: dict[str, tuple[kf.CertifiedGBallObject, bool]] = {}


def _valid_object(value: object) -> bool:
    if type(value) is not kf.CertifiedGBallObject:
        return False
    try:
        token = _object_token(value)
        cached = _VALID_OBJECT_CACHE.get(token)
        if cached is not None:
            if cached[0] is value or _exact(cached[0], value):
                return cached[1]
        result = value.verifies()
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        TypeError, ValueError,
    ):
        return False
    _VALID_OBJECT_CACHE[token] = (value, result)
    return result


_SEED_TOKEN_CACHE: dict[int, tuple[lf.V31TotalStep, str]] = {}


def _seed_token(value: lf.V31TotalStep) -> str:
    if type(value) is not lf.V31TotalStep:
        raise TypeError("a raw-seed token needs one exact V31TotalStep")
    key = id(value)
    cached = _SEED_TOKEN_CACHE.get(key)
    if cached is not None:
        if cached[0] is not value:
            raise ValueError("a live raw-seed identity key was reused")
        return cached[1]
    token = _typed_digest(value)
    _SEED_TOKEN_CACHE[key] = (value, token)
    return token


@lru_cache(maxsize=1)
def _v31_invariant() -> lf.V31InvariantCertificate:
    result = lf.build_v31_invariant()
    if type(result) is not lf.V31InvariantCertificate or not result.verifies():
        raise AssertionError("the universal v3.1 invariant failed replay")
    return result


@lru_cache(maxsize=1)
def _inventory_rows() -> tuple[tuple[str, lf.V31TotalStep], ...]:
    inventory = lf.build_generator_inventory()
    slot_ids = tuple(
        identifier for row in inventory.rows for identifier in row.entry_ids
    )
    seeds = lf.build_representative_steps()
    if (
        type(inventory) is not lf.V31GeneratorInventory
        or not inventory.verifies()
        or type(seeds) is not tuple
        or len(slot_ids) != len(seeds) != 0
        or len(seeds) != 21
        or any(type(seed) is not lf.V31TotalStep for seed in seeds)
        or not all(seed.verifies(inventory) for seed in seeds)
    ):
        raise AssertionError("the exact Work-112 21-slot inventory failed replay")
    for seed in seeds:
        seed_token = _seed_token(seed)
        _VALID_SEED_CACHE[seed_token] = (seed, True)
        for endpoint in (seed.source, seed.target):
            endpoint_token = _object_token(endpoint)
            _VALID_OBJECT_CACHE[endpoint_token] = (endpoint, True)
    return tuple(zip(slot_ids, seeds))


_VALID_SEED_CACHE: dict[str, tuple[lf.V31TotalStep, bool]] = {}


def _valid_seed(seed: object) -> bool:
    if type(seed) is not lf.V31TotalStep:
        return False
    try:
        token = _seed_token(seed)
        cached = _VALID_SEED_CACHE.get(token)
        if cached is not None:
            if cached[0] is seed or _exact(cached[0], seed):
                return cached[1]
        theorem = _v31_invariant()
        result = seed.verifies(theorem)
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        TypeError, ValueError,
    ):
        return False
    _VALID_SEED_CACHE[token] = (seed, result)
    if result:
        for endpoint in (seed.source, seed.target):
            endpoint_token = _object_token(endpoint)
            _VALID_OBJECT_CACHE[endpoint_token] = (endpoint, True)
    return result


class GeneratorOrientation(str, Enum):
    FORWARD = "F"
    REGISTERED_REVERSE = "R"

    def reverse(self) -> "GeneratorOrientation":
        return (
            GeneratorOrientation.REGISTERED_REVERSE
            if self is GeneratorOrientation.FORWARD
            else GeneratorOrientation.FORWARD
        )


class PathTraversal(str, Enum):
    POSITIVE = "positive-token"
    FORMAL_INVERSE = "formal-groupoid-inverse"

    def inverse(self) -> "PathTraversal":
        return (
            PathTraversal.FORMAL_INVERSE
            if self is PathTraversal.POSITIVE
            else PathTraversal.POSITIVE
        )


class InverseBigonKind(str, Enum):
    FORWARD_THEN_REVERSE = "F(g);R(g)=>id(source(g))"
    REVERSE_THEN_FORWARD = "R(g);F(g)=>id(target(g))"


class DescentImageRule(str, Enum):
    FORWARD_WORK119 = "F(g)-uses-exact-Work119-image"
    REGISTERED_REVERSE_FORMAL_INVERSE = (
        "R(g)-uses-formal-inverse-of-exact-Work119-image"
    )


@dataclass(frozen=True)
class RegisteredReverseGenerator:
    seed: lf.V31TotalStep
    orientation: GeneratorOrientation
    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    token_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-generator-v1",
            _seed_token(self.seed),
            self.orientation.value,
            _object_token(self.source),
            _object_token(self.target),
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReverseGenerator
            or not _is_sha256(self.token_digest)
            or type(self.seed) is not lf.V31TotalStep
            or type(self.orientation) is not GeneratorOrientation
            or type(self.source) is not kf.CertifiedGBallObject
            or type(self.target) is not kf.CertifiedGBallObject
            or not _valid_seed(self.seed)
        ):
            return False
        expected = (
            (self.seed.source, self.seed.target)
            if self.orientation is GeneratorOrientation.FORWARD
            else (self.seed.target, self.seed.source)
        )
        return (
            _exact((self.source, self.target), expected)
            and self.token_digest == _sha256(self.canonical_payload)
        )

    def reverse(self) -> "RegisteredReverseGenerator":
        return _seal_generator(self.seed, self.orientation.reverse())


_GENERATOR_BUILD_CACHE: dict[
    tuple[str, GeneratorOrientation],
    tuple[lf.V31TotalStep, RegisteredReverseGenerator],
] = {}


def _seal_generator(
    seed: lf.V31TotalStep,
    orientation: GeneratorOrientation,
) -> RegisteredReverseGenerator:
    if not _valid_seed(seed) or type(orientation) is not GeneratorOrientation:
        raise TypeError("a symmetric token needs one exact Work-112 seed")
    cache_key = (_seed_token(seed), orientation)
    cached = _GENERATOR_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is seed or _exact(cached[0], seed):
            return cached[1]
        raise ValueError("a generator cache key collided on unequal exact seeds")
    source, target = (
        (seed.source, seed.target)
        if orientation is GeneratorOrientation.FORWARD
        else (seed.target, seed.source)
    )
    provisional = RegisteredReverseGenerator(seed, orientation, source, target, "")
    result = replace(
        provisional, token_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a registered-reverse token failed replay")
    _GENERATOR_BUILD_CACHE[cache_key] = (seed, result)
    return result


def forward_generator(seed: lf.V31TotalStep) -> RegisteredReverseGenerator:
    return _seal_generator(seed, GeneratorOrientation.FORWARD)


def registered_reverse(
    generator: RegisteredReverseGenerator,
) -> RegisteredReverseGenerator:
    if type(generator) is not RegisteredReverseGenerator or not generator.verifies():
        raise TypeError("registered reversal needs one exact symmetric token")
    return generator.reverse()


@dataclass(frozen=True)
class RegisteredReverseLetter:
    generator: RegisteredReverseGenerator
    traversal: PathTraversal
    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    letter_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-letter-v1",
            self.generator.token_digest,
            self.traversal.value,
            _object_token(self.source),
            _object_token(self.target),
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReverseLetter
            or not _is_sha256(self.letter_digest)
            or type(self.generator) is not RegisteredReverseGenerator
            or not self.generator.verifies()
            or type(self.traversal) is not PathTraversal
            or type(self.source) is not kf.CertifiedGBallObject
            or type(self.target) is not kf.CertifiedGBallObject
        ):
            return False
        expected = (
            (self.generator.source, self.generator.target)
            if self.traversal is PathTraversal.POSITIVE
            else (self.generator.target, self.generator.source)
        )
        return (
            _exact((self.source, self.target), expected)
            and self.letter_digest == _sha256(self.canonical_payload)
        )

    def inverse(self) -> "RegisteredReverseLetter":
        return _seal_letter(self.generator, self.traversal.inverse())


_LETTER_BUILD_CACHE: dict[
    tuple[str, PathTraversal],
    tuple[RegisteredReverseGenerator, RegisteredReverseLetter],
] = {}


def _seal_letter(
    generator: RegisteredReverseGenerator,
    traversal: PathTraversal,
) -> RegisteredReverseLetter:
    if (
        type(generator) is not RegisteredReverseGenerator
        or not generator.verifies()
        or type(traversal) is not PathTraversal
    ):
        raise TypeError("a path letter needs one exact symmetric token")
    cache_key = (generator.token_digest, traversal)
    cached = _LETTER_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is generator or _exact(cached[0], generator):
            return cached[1]
        raise ValueError("a letter cache key collided on unequal exact tokens")
    source, target = (
        (generator.source, generator.target)
        if traversal is PathTraversal.POSITIVE
        else (generator.target, generator.source)
    )
    provisional = RegisteredReverseLetter(generator, traversal, source, target, "")
    result = replace(
        provisional, letter_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a registered-reverse path letter failed replay")
    _LETTER_BUILD_CACHE[cache_key] = (generator, result)
    return result


def _letters_cancel(
    left: RegisteredReverseLetter,
    right: RegisteredReverseLetter,
) -> bool:
    return (
        _exact(left.generator, right.generator)
        and left.traversal.inverse() is right.traversal
    )


def _reduce_free_word(
    letters: tuple[RegisteredReverseLetter, ...],
) -> tuple[RegisteredReverseLetter, ...]:
    stack: list[RegisteredReverseLetter] = []
    for letter in letters:
        if type(letter) is not RegisteredReverseLetter or not letter.verifies():
            raise TypeError("free reduction encountered a non-letter")
        if stack and _letters_cancel(stack[-1], letter):
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


@dataclass(frozen=True)
class RegisteredReversePath:
    source: kf.CertifiedGBallObject
    target: kf.CertifiedGBallObject
    letters: tuple[RegisteredReverseLetter, ...]
    reduced_letters: tuple[RegisteredReverseLetter, ...]
    length: int
    reduced_length: int
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-path-v1",
            _object_token(self.source),
            _object_token(self.target),
            tuple(letter.letter_digest for letter in self.letters),
            tuple(letter.letter_digest for letter in self.reduced_letters),
            self.length,
            self.reduced_length,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReversePath
            or not _is_sha256(self.path_digest)
            or type(self.source) is not kf.CertifiedGBallObject
            or type(self.target) is not kf.CertifiedGBallObject
            or not _valid_object(self.source)
            or not _valid_object(self.target)
            or type(self.letters) is not tuple
            or type(self.reduced_letters) is not tuple
            or type(self.length) is not int
            or type(self.reduced_length) is not int
            or any(
                type(letter) is not RegisteredReverseLetter
                or not letter.verifies()
                for letter in self.letters
            )
            or any(type(letter) is not RegisteredReverseLetter
                   for letter in self.reduced_letters)
        ):
            return False
        cursor = self.source
        for letter in self.letters:
            if not _exact(cursor, letter.source):
                return False
            cursor = letter.target
        try:
            reduced = _reduce_free_word(self.letters)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            _exact(cursor, self.target)
            and _exact(self.reduced_letters, reduced)
            and self.length == len(self.letters)
            and self.reduced_length == len(self.reduced_letters)
            and self.path_digest == _sha256(self.canonical_payload)
        )


_PATH_BUILD_CACHE: dict[
    tuple[str, str, tuple[str, ...]],
    tuple[
        kf.CertifiedGBallObject,
        kf.CertifiedGBallObject,
        tuple[RegisteredReverseLetter, ...],
        RegisteredReversePath,
    ],
] = {}


def _seal_path(
    source: kf.CertifiedGBallObject,
    target: kf.CertifiedGBallObject,
    letters: tuple[RegisteredReverseLetter, ...],
) -> RegisteredReversePath:
    if (
        type(source) is not kf.CertifiedGBallObject
        or type(target) is not kf.CertifiedGBallObject
        or type(letters) is not tuple
    ):
        raise TypeError("a symmetric path needs exact endpoints and a tuple word")
    cache_key = (
        _object_token(source),
        _object_token(target),
        tuple(letter.letter_digest for letter in letters),
    )
    cached = _PATH_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if (
            (cached[0] is source or _exact(cached[0], source))
            and (cached[1] is target or _exact(cached[1], target))
            and (cached[2] is letters or _exact(cached[2], letters))
        ):
            return cached[3]
        raise ValueError("a path cache key collided on unequal typed syntax")
    reduced = _reduce_free_word(letters)
    provisional = RegisteredReversePath(
        source, target, letters, reduced, len(letters), len(reduced), ""
    )
    result = replace(
        provisional, path_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise ValueError("the registered-reverse word is not exactly typed")
    _PATH_BUILD_CACHE[cache_key] = (source, target, letters, result)
    return result


def path_identity(object_: kf.CertifiedGBallObject) -> RegisteredReversePath:
    if not _valid_object(object_):
        raise TypeError("a path identity needs one exact literal object")
    return _seal_path(object_, object_, ())


def path_generator(
    generator: RegisteredReverseGenerator,
) -> RegisteredReversePath:
    letter = _seal_letter(generator, PathTraversal.POSITIVE)
    return _seal_path(letter.source, letter.target, (letter,))


def path_compose(
    left: RegisteredReversePath,
    right: RegisteredReversePath,
) -> RegisteredReversePath:
    if (
        type(left) is not RegisteredReversePath
        or type(right) is not RegisteredReversePath
        or not left.verifies()
        or not right.verifies()
        or not _exact(left.target, right.source)
    ):
        raise ValueError("registered-reverse paths need one exact middle object")
    return _seal_path(left.source, right.target, left.letters + right.letters)


def path_inverse(path: RegisteredReversePath) -> RegisteredReversePath:
    if type(path) is not RegisteredReversePath or not path.verifies():
        raise TypeError("formal inversion needs one exact symmetric path")
    return _seal_path(
        path.target,
        path.source,
        tuple(letter.inverse() for letter in reversed(path.letters)),
    )


CanonicalQuotientLetter = tuple[str, int]
CanonicalQuotientWord = tuple[CanonicalQuotientLetter, ...]


def _quotient_letter(
    letter: RegisteredReverseLetter,
) -> CanonicalQuotientLetter:
    if type(letter) is not RegisteredReverseLetter or not letter.verifies():
        raise TypeError("quotient compilation needs one exact typed letter")
    positive = (
        1 if letter.generator.orientation is GeneratorOrientation.FORWARD else -1
    )
    sign = positive if letter.traversal is PathTraversal.POSITIVE else -positive
    return (_seed_token(letter.generator.seed), sign)


def _reduce_quotient_word(
    word: tuple[CanonicalQuotientLetter, ...],
) -> CanonicalQuotientWord:
    if type(word) is not tuple:
        raise TypeError("a quotient word is one immutable tuple")
    stack: list[CanonicalQuotientLetter] = []
    for letter in word:
        if (
            type(letter) is not tuple
            or len(letter) != 2
            or not _is_sha256(letter[0])
            or type(letter[1]) is not int
            or letter[1] not in (-1, 1)
        ):
            raise TypeError("a quotient word contains malformed syntax")
        if stack and stack[-1][0] == letter[0] and stack[-1][1] == -letter[1]:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def quotient_word(path: RegisteredReversePath) -> CanonicalQuotientWord:
    """Compile ``R(g)`` positively as ``F(g)`` inverse, then freely reduce."""

    if type(path) is not RegisteredReversePath or not path.verifies():
        raise TypeError("quotient compilation needs one exact symmetric path")
    return _reduce_quotient_word(tuple(_quotient_letter(row) for row in path.letters))


def quotient_paths_equal(
    left: RegisteredReversePath,
    right: RegisteredReversePath,
) -> bool:
    return (
        type(left) is RegisteredReversePath
        and type(right) is RegisteredReversePath
        and left.verifies()
        and right.verifies()
        and _exact(left.source, right.source)
        and _exact(left.target, right.target)
        and quotient_word(left) == quotient_word(right)
    )


def _slot_matches(slot_id: object, seed: object) -> bool:
    return any(
        type(slot_id) is str
        and slot_id == expected_slot
        and _exact(seed, expected_seed)
        for expected_slot, expected_seed in _inventory_rows()
    )


_HISTORY_VALID_CACHE: dict[
    str, "VerticalHistoryObstructionCertificate"
] = {}


@dataclass(frozen=True)
class VerticalHistoryObstructionCertificate:
    forward_slot: str
    raw_inverse_slot: str
    forward_seed: lf.V31TotalStep
    raw_inverse_seed: lf.V31TotalStep
    registered_reverse_token: RegisteredReverseGenerator
    original_object: kf.CertifiedGBallObject
    middle_object: kf.CertifiedGBallObject
    raw_return_object: kf.CertifiedGBallObject
    history_lengths: tuple[int, int, int]
    current_fibre_state_restored: bool
    object_digest_restored: bool
    exact_certified_history_distinct: bool
    exact_object_distinct: bool
    raw_inverse_misses_original_exact_endpoint: bool
    registered_reverse_hits_original_exact_endpoint: bool
    registered_reverse_is_raw_v31_step: bool
    registered_reverse_equals_preexisting_inverse_payload: bool
    obstruction_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-vertical-history-obstruction-v1",
            self.forward_slot,
            self.raw_inverse_slot,
            _seed_token(self.forward_seed),
            _seed_token(self.raw_inverse_seed),
            self.registered_reverse_token.token_digest,
            _object_token(self.original_object),
            _object_token(self.middle_object),
            _object_token(self.raw_return_object),
            self.history_lengths,
            self.current_fibre_state_restored,
            self.object_digest_restored,
            self.exact_certified_history_distinct,
            self.exact_object_distinct,
            self.raw_inverse_misses_original_exact_endpoint,
            self.registered_reverse_hits_original_exact_endpoint,
            self.registered_reverse_is_raw_v31_step,
            self.registered_reverse_equals_preexisting_inverse_payload,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not VerticalHistoryObstructionCertificate
            or not _is_sha256(self.obstruction_digest)
        ):
            return False
        cached = _HISTORY_VALID_CACHE.get(self.obstruction_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.forward_slot) is not str
            or type(self.raw_inverse_slot) is not str
            or type(self.forward_seed) is not lf.V31TotalStep
            or type(self.raw_inverse_seed) is not lf.V31TotalStep
            or not _slot_matches(self.forward_slot, self.forward_seed)
            or not _slot_matches(self.raw_inverse_slot, self.raw_inverse_seed)
            or self.forward_seed.kind is not lf.V31StepKind.VERTICAL
            or self.raw_inverse_seed.kind is not lf.V31StepKind.VERTICAL
            or type(self.forward_seed.vertical_occurrence)
                is not bf.VerticalMoveOccurrence
            or type(self.raw_inverse_seed.vertical_occurrence)
                is not bf.VerticalMoveOccurrence
            or type(self.registered_reverse_token)
                is not RegisteredReverseGenerator
            or not self.registered_reverse_token.verifies()
            or type(self.original_object) is not kf.CertifiedGBallObject
            or type(self.middle_object) is not kf.CertifiedGBallObject
            or type(self.raw_return_object) is not kf.CertifiedGBallObject
            or type(self.history_lengths) is not tuple
            or any(type(length) is not int for length in self.history_lengths)
        ):
            return False
        try:
            actual_inverse = self.forward_seed.vertical_occurrence.inverse()
            expected_reverse = registered_reverse(
                forward_generator(self.forward_seed)
            )
            actual_lengths = (
                len(self.original_object.certified_fibre.steps),
                len(self.middle_object.certified_fibre.steps),
                len(self.raw_return_object.certified_fibre.steps),
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            _exact(self.raw_inverse_seed.vertical_occurrence, actual_inverse)
            and _exact(self.original_object, self.forward_seed.source)
            and _exact(self.middle_object, self.forward_seed.target)
            and _exact(self.middle_object, self.raw_inverse_seed.source)
            and _exact(self.raw_return_object, self.raw_inverse_seed.target)
            and _exact(self.registered_reverse_token, expected_reverse)
            and self.history_lengths == actual_lengths == (0, 1, 2)
            and self.current_fibre_state_restored is True
            and _exact(
                self.raw_return_object.certified_fibre.current,
                self.original_object.certified_fibre.current,
            )
            and self.object_digest_restored is True
            and self.raw_return_object.object_digest
                == self.original_object.object_digest
            and self.exact_certified_history_distinct is True
            and not _exact(
                self.raw_return_object.certified_fibre,
                self.original_object.certified_fibre,
            )
            and self.exact_object_distinct is True
            and not _exact(self.raw_return_object, self.original_object)
            and self.raw_inverse_misses_original_exact_endpoint is True
            and not _exact(self.raw_inverse_seed.target, self.forward_seed.source)
            and self.registered_reverse_hits_original_exact_endpoint is True
            and _exact(
                self.registered_reverse_token.target,
                self.forward_seed.source,
            )
            and self.registered_reverse_is_raw_v31_step is False
            and type(self.registered_reverse_token) is not lf.V31TotalStep
            and self.registered_reverse_equals_preexisting_inverse_payload is False
            and not _exact(self.registered_reverse_token, self.raw_inverse_seed)
            and self.obstruction_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_vertical_history_obstruction(
) -> VerticalHistoryObstructionCertificate:
    rows = _inventory_rows()
    forward_slot, forward_seed = rows[0]
    raw_inverse_slot, raw_inverse_seed = rows[1]
    reverse_token = registered_reverse(forward_generator(forward_seed))
    original = forward_seed.source
    middle = forward_seed.target
    raw_return = raw_inverse_seed.target
    provisional = VerticalHistoryObstructionCertificate(
        forward_slot,
        raw_inverse_slot,
        forward_seed,
        raw_inverse_seed,
        reverse_token,
        original,
        middle,
        raw_return,
        (
            len(original.certified_fibre.steps),
            len(middle.certified_fibre.steps),
            len(raw_return.certified_fibre.steps),
        ),
        _exact(
            raw_return.certified_fibre.current,
            original.certified_fibre.current,
        ),
        raw_return.object_digest == original.object_digest,
        not _exact(raw_return.certified_fibre, original.certified_fibre),
        not _exact(raw_return, original),
        not _exact(raw_inverse_seed.target, forward_seed.source),
        _exact(reverse_token.target, forward_seed.source),
        False,
        False,
        "",
    )
    result = replace(
        provisional,
        obstruction_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the vertical history obstruction failed replay")
    _HISTORY_VALID_CACHE[result.obstruction_digest] = result
    return result


_NONREP_VALID_CACHE: dict[str, "NonRepresentativeSeedCertificate"] = {}


@dataclass(frozen=True)
class NonRepresentativeSeedCertificate:
    representative_seed: lf.V31TotalStep
    seed: lf.V31TotalStep
    forward_token: RegisteredReverseGenerator
    absent_from_finite_panel: bool
    accepted_by_universal_validator: bool
    legacy_admission_digest_collides: bool
    exact_seed_history_distinct: bool
    typed_seed_token_distinguishes_history: bool
    finite_panel_proves_universality: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-nonrepresentative-valid-seed-v1",
            _seed_token(self.representative_seed),
            _seed_token(self.seed),
            self.forward_token.token_digest,
            self.absent_from_finite_panel,
            self.accepted_by_universal_validator,
            self.legacy_admission_digest_collides,
            self.exact_seed_history_distinct,
            self.typed_seed_token_distinguishes_history,
            self.finite_panel_proves_universality,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not NonRepresentativeSeedCertificate
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        cached = _NONREP_VALID_CACHE.get(self.certificate_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        rows = _inventory_rows()
        return (
            type(self.representative_seed) is lf.V31TotalStep
            and _exact(self.representative_seed, rows[0][1])
            and type(self.seed) is lf.V31TotalStep
            and _valid_seed(self.seed)
            and type(self.forward_token) is RegisteredReverseGenerator
            and self.forward_token.verifies()
            and self.forward_token.orientation is GeneratorOrientation.FORWARD
            and _exact(self.forward_token.seed, self.seed)
            and self.absent_from_finite_panel is True
            and not any(_exact(self.seed, row) for _, row in rows)
            and self.accepted_by_universal_validator is True
            and self.legacy_admission_digest_collides is True
            and self.seed.admission_digest
                == self.representative_seed.admission_digest
            and self.exact_seed_history_distinct is True
            and not _exact(self.seed, self.representative_seed)
            and self.typed_seed_token_distinguishes_history is True
            and _seed_token(self.seed) != _seed_token(self.representative_seed)
            and self.finite_panel_proves_universality is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def _build_nonrepresentative_seed() -> NonRepresentativeSeedCertificate:
    rows = _inventory_rows()
    inventory = lf.build_generator_inventory()
    representative = rows[0][1]
    obstruction = build_vertical_history_obstruction()
    occurrence = representative.vertical_occurrence
    if type(occurrence) is not bf.VerticalMoveOccurrence:
        raise AssertionError("the first frozen vertical seed lost its occurrence")
    seed = lf._vertical_step(
        obstruction.raw_return_object, occurrence, inventory
    )
    forward = forward_generator(seed)
    provisional = NonRepresentativeSeedCertificate(
        representative,
        seed,
        forward,
        True,
        True,
        seed.admission_digest == representative.admission_digest,
        not _exact(seed, representative),
        _seed_token(seed) != _seed_token(representative),
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError(
            "the nonrepresentative occurrence certificate failed replay"
        )
    _NONREP_VALID_CACHE[result.certificate_digest] = result
    return result


_PANEL_VALID_CACHE: dict[str, "RegisteredReverseGeneratorPanel"] = {}


@dataclass(frozen=True)
class RegisteredReverseGeneratorPanel:
    slot_ids: tuple[str, ...]
    seeds: tuple[lf.V31TotalStep, ...]
    tokens: tuple[RegisteredReverseGenerator, ...]
    kind_counts: tuple[tuple[str, int], ...]
    seed_count: int
    token_count: int
    orientation_pattern: tuple[GeneratorOrientation, ...]
    vertical_history_obstruction: VerticalHistoryObstructionCertificate
    nonrepresentative_seed: NonRepresentativeSeedCertificate
    finite_panel_is_nonvacuity_only: bool
    panel_proves_universal_occurrence_coverage: bool
    panel_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-generator-panel-v1",
            self.slot_ids,
            tuple(_seed_token(seed) for seed in self.seeds),
            tuple(token.token_digest for token in self.tokens),
            self.kind_counts,
            self.seed_count,
            self.token_count,
            tuple(row.value for row in self.orientation_pattern),
            self.vertical_history_obstruction.obstruction_digest,
            self.nonrepresentative_seed.certificate_digest,
            self.finite_panel_is_nonvacuity_only,
            self.panel_proves_universal_occurrence_coverage,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReverseGeneratorPanel
            or not _is_sha256(self.panel_digest)
        ):
            return False
        cached = _PANEL_VALID_CACHE.get(self.panel_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        rows = _inventory_rows()
        expected_slots = tuple(slot for slot, _ in rows)
        expected_seeds = tuple(seed for _, seed in rows)
        expected_tokens = tuple(
            token
            for seed in expected_seeds
            for token in (
                forward_generator(seed),
                registered_reverse(forward_generator(seed)),
            )
        )
        expected_counts = tuple(
            (kind.value, sum(seed.kind is kind for seed in expected_seeds))
            for kind in lf.V31StepKind
        )
        expected_orientations = tuple(
            orientation
            for _ in expected_seeds
            for orientation in (
                GeneratorOrientation.FORWARD,
                GeneratorOrientation.REGISTERED_REVERSE,
            )
        )
        return (
            type(self.slot_ids) is tuple
            and self.slot_ids == expected_slots
            and type(self.seeds) is tuple
            and _exact(self.seeds, expected_seeds)
            and type(self.tokens) is tuple
            and _exact(self.tokens, expected_tokens)
            and all(
                type(token) is RegisteredReverseGenerator and token.verifies()
                for token in self.tokens
            )
            and all(
                _exact(registered_reverse(registered_reverse(token)), token)
                and _exact(registered_reverse(token).source, token.target)
                and _exact(registered_reverse(token).target, token.source)
                for token in self.tokens
            )
            and self.kind_counts == expected_counts
            == (
                (lf.V31StepKind.VERTICAL.value, 4),
                (lf.V31StepKind.V2_HORIZONTAL.value, 4),
                (lf.V31StepKind.WORK85_STRUCTURAL.value, 2),
                (lf.V31StepKind.ZERO_PACHNER.value, 4),
                (lf.V31StepKind.TETRA_REINDEX.value, 1),
                (lf.V31StepKind.WALLET_COMPOUND.value, 6),
            )
            and type(self.seed_count) is int
            and self.seed_count == len(self.seeds) == 21
            and type(self.token_count) is int
            and self.token_count == len(self.tokens) == 42
            and self.orientation_pattern == expected_orientations
            and type(self.vertical_history_obstruction)
                is VerticalHistoryObstructionCertificate
            and self.vertical_history_obstruction.verifies()
            and type(self.nonrepresentative_seed)
                is NonRepresentativeSeedCertificate
            and self.nonrepresentative_seed.verifies()
            and self.finite_panel_is_nonvacuity_only is True
            and self.panel_proves_universal_occurrence_coverage is False
            and self.panel_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_generator_panel() -> RegisteredReverseGeneratorPanel:
    rows = _inventory_rows()
    slots = tuple(slot for slot, _ in rows)
    seeds = tuple(seed for _, seed in rows)
    tokens = tuple(
        token
        for seed in seeds
        for token in (
            forward_generator(seed),
            registered_reverse(forward_generator(seed)),
        )
    )
    counts = tuple(
        (kind.value, sum(seed.kind is kind for seed in seeds))
        for kind in lf.V31StepKind
    )
    orientations = tuple(token.orientation for token in tokens)
    provisional = RegisteredReverseGeneratorPanel(
        slots,
        seeds,
        tokens,
        counts,
        len(seeds),
        len(tokens),
        orientations,
        build_vertical_history_obstruction(),
        _build_nonrepresentative_seed(),
        True,
        False,
        "",
    )
    result = replace(
        provisional, panel_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the 21-seed/42-token panel failed replay")
    _PANEL_VALID_CACHE[result.panel_digest] = result
    return result


_CELL_VALID_CACHE: dict[str, "InverseBigonCellCertificate"] = {}
_CELL_BUILD_CACHE: dict[
    tuple[str, InverseBigonKind],
    tuple[lf.V31TotalStep, "InverseBigonCellCertificate"],
] = {}


@dataclass(frozen=True)
class InverseBigonCellCertificate:
    kind: InverseBigonKind
    seed: lf.V31TotalStep
    left_boundary: RegisteredReversePath
    right_boundary: RegisteredReversePath
    boundaries_parallel: bool
    primitive_cell: bool
    cell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-inverse-bigon-cell-v1",
            self.kind.value,
            _seed_token(self.seed),
            self.left_boundary.path_digest,
            self.right_boundary.path_digest,
            self.boundaries_parallel,
            self.primitive_cell,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not InverseBigonCellCertificate
            or not _is_sha256(self.cell_digest)
        ):
            return False
        cached = _CELL_VALID_CACHE.get(self.cell_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.kind) is not InverseBigonKind
            or type(self.seed) is not lf.V31TotalStep
            or not _valid_seed(self.seed)
            or type(self.left_boundary) is not RegisteredReversePath
            or type(self.right_boundary) is not RegisteredReversePath
            or not self.left_boundary.verifies()
            or not self.right_boundary.verifies()
        ):
            return False
        try:
            forward = path_generator(forward_generator(self.seed))
            reverse = path_generator(registered_reverse(forward_generator(self.seed)))
            expected_left, expected_right = (
                (
                    path_compose(forward, reverse),
                    path_identity(self.seed.source),
                )
                if self.kind is InverseBigonKind.FORWARD_THEN_REVERSE
                else (
                    path_compose(reverse, forward),
                    path_identity(self.seed.target),
                )
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            _exact(self.left_boundary, expected_left)
            and _exact(self.right_boundary, expected_right)
            and self.boundaries_parallel is True
            and _exact(self.left_boundary.source, self.right_boundary.source)
            and _exact(self.left_boundary.target, self.right_boundary.target)
            and self.left_boundary.length == 2
            and self.left_boundary.reduced_length == 2
            and self.right_boundary.length == 0
            and self.primitive_cell is True
            and quotient_word(self.left_boundary) == ()
            == quotient_word(self.right_boundary)
            and self.cell_digest == _sha256(self.canonical_payload)
        )


def inverse_bigon_cell(
    seed: lf.V31TotalStep,
    kind: InverseBigonKind,
) -> InverseBigonCellCertificate:
    """Build either primitive inverse bigon for any verified raw seed."""

    if not _valid_seed(seed) or type(kind) is not InverseBigonKind:
        raise TypeError("an inverse bigon needs one verified seed and exact kind")
    cache_key = (_seed_token(seed), kind)
    cached = _CELL_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is seed or _exact(cached[0], seed):
            return cached[1]
        raise ValueError("a cell cache key collided on unequal exact seeds")
    forward = path_generator(forward_generator(seed))
    reverse = path_generator(registered_reverse(forward_generator(seed)))
    left, right = (
        (path_compose(forward, reverse), path_identity(seed.source))
        if kind is InverseBigonKind.FORWARD_THEN_REVERSE
        else (path_compose(reverse, forward), path_identity(seed.target))
    )
    provisional = InverseBigonCellCertificate(
        kind, seed, left, right, True, True, ""
    )
    result = replace(provisional, cell_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("an inverse-bigon cell failed replay")
    _CELL_VALID_CACHE[result.cell_digest] = result
    _CELL_BUILD_CACHE[cache_key] = (seed, result)
    return result


@lru_cache(maxsize=1)
def build_inverse_bigon_cells() -> tuple[InverseBigonCellCertificate, ...]:
    result = tuple(
        inverse_bigon_cell(seed, kind)
        for _, seed in _inventory_rows()
        for kind in InverseBigonKind
    )
    if (
        type(result) is not tuple
        or len(tuple(InverseBigonKind)) != 2
        or len(result) != 42
        or not all(
            type(cell) is InverseBigonCellCertificate and cell.verifies()
            for cell in result
        )
        or tuple(cell.kind for cell in result)
            != tuple(kind for _ in _inventory_rows() for kind in InverseBigonKind)
    ):
        raise AssertionError("the exact 42-cell inverse-bigon panel is incomplete")
    return result


_QUOTIENT_VALID_CACHE: dict[
    str, "RegisteredReverseQuotientCertificate"
] = {}


@dataclass(frozen=True)
class RegisteredReverseQuotientCertificate:
    slot_id: str
    seed: lf.V31TotalStep
    forward_token: RegisteredReverseGenerator
    reverse_token: RegisteredReverseGenerator
    forward_path: RegisteredReversePath
    registered_reverse_path: RegisteredReversePath
    formal_inverse_forward_path: RegisteredReversePath
    forward_reverse_cell: InverseBigonCellCertificate
    reverse_forward_cell: InverseBigonCellCertificate
    registered_reverse_quotient_word: CanonicalQuotientWord
    formal_inverse_quotient_word: CanonicalQuotientWord
    distinct_free_words: bool
    quotient_words_equal: bool
    both_bigons_reduce_to_identity: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-quotient-certificate-v1",
            self.slot_id,
            _seed_token(self.seed),
            self.forward_token.token_digest,
            self.reverse_token.token_digest,
            self.forward_path.path_digest,
            self.registered_reverse_path.path_digest,
            self.formal_inverse_forward_path.path_digest,
            self.forward_reverse_cell.cell_digest,
            self.reverse_forward_cell.cell_digest,
            self.registered_reverse_quotient_word,
            self.formal_inverse_quotient_word,
            self.distinct_free_words,
            self.quotient_words_equal,
            self.both_bigons_reduce_to_identity,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReverseQuotientCertificate
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        cached = _QUOTIENT_VALID_CACHE.get(self.certificate_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.slot_id) is not str
            or type(self.seed) is not lf.V31TotalStep
            or not _slot_matches(self.slot_id, self.seed)
            or type(self.forward_token) is not RegisteredReverseGenerator
            or type(self.reverse_token) is not RegisteredReverseGenerator
            or type(self.forward_path) is not RegisteredReversePath
            or type(self.registered_reverse_path) is not RegisteredReversePath
            or type(self.formal_inverse_forward_path)
                is not RegisteredReversePath
            or type(self.forward_reverse_cell)
                is not InverseBigonCellCertificate
            or type(self.reverse_forward_cell)
                is not InverseBigonCellCertificate
        ):
            return False
        try:
            expected_forward = forward_generator(self.seed)
            expected_reverse = registered_reverse(expected_forward)
            expected_forward_path = path_generator(expected_forward)
            expected_reverse_path = path_generator(expected_reverse)
            expected_formal_inverse = path_inverse(expected_forward_path)
            expected_left_cell = inverse_bigon_cell(
                self.seed, InverseBigonKind.FORWARD_THEN_REVERSE
            )
            expected_right_cell = inverse_bigon_cell(
                self.seed, InverseBigonKind.REVERSE_THEN_FORWARD
            )
            reverse_word = quotient_word(expected_reverse_path)
            inverse_word = quotient_word(expected_formal_inverse)
            stored_reverse_word = _reduce_quotient_word(
                self.registered_reverse_quotient_word
            )
            stored_inverse_word = _reduce_quotient_word(
                self.formal_inverse_quotient_word
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            _exact(self.forward_token, expected_forward)
            and _exact(self.reverse_token, expected_reverse)
            and _exact(self.forward_path, expected_forward_path)
            and _exact(self.registered_reverse_path, expected_reverse_path)
            and _exact(
                self.formal_inverse_forward_path, expected_formal_inverse
            )
            and _exact(self.forward_reverse_cell, expected_left_cell)
            and _exact(self.reverse_forward_cell, expected_right_cell)
            and self.registered_reverse_quotient_word == reverse_word
            and stored_reverse_word == self.registered_reverse_quotient_word
            and self.formal_inverse_quotient_word == inverse_word
            and stored_inverse_word == self.formal_inverse_quotient_word
            and self.distinct_free_words is True
            and not _exact(
                self.registered_reverse_path.reduced_letters,
                self.formal_inverse_forward_path.reduced_letters,
            )
            and self.quotient_words_equal is True
            and reverse_word == inverse_word
            and quotient_paths_equal(
                self.registered_reverse_path,
                self.formal_inverse_forward_path,
            )
            and self.both_bigons_reduce_to_identity is True
            and quotient_word(self.forward_reverse_cell.left_boundary) == ()
            and quotient_word(self.reverse_forward_cell.left_boundary) == ()
            and self.forward_reverse_cell.verifies()
            and self.reverse_forward_cell.verifies()
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_quotient_certificate(
    slot_id: str,
    seed: lf.V31TotalStep,
) -> RegisteredReverseQuotientCertificate:
    if not _slot_matches(slot_id, seed):
        raise TypeError("a quotient panel row needs one frozen inventory slot")
    forward = forward_generator(seed)
    reverse = registered_reverse(forward)
    forward_path = path_generator(forward)
    reverse_path = path_generator(reverse)
    formal_inverse = path_inverse(forward_path)
    left_cell = inverse_bigon_cell(
        seed, InverseBigonKind.FORWARD_THEN_REVERSE
    )
    right_cell = inverse_bigon_cell(
        seed, InverseBigonKind.REVERSE_THEN_FORWARD
    )
    reverse_word = quotient_word(reverse_path)
    inverse_word = quotient_word(formal_inverse)
    provisional = RegisteredReverseQuotientCertificate(
        slot_id,
        seed,
        forward,
        reverse,
        forward_path,
        reverse_path,
        formal_inverse,
        left_cell,
        right_cell,
        reverse_word,
        inverse_word,
        not _exact(reverse_path.reduced_letters, formal_inverse.reduced_letters),
        reverse_word == inverse_word,
        quotient_word(left_cell.left_boundary) == ()
            == quotient_word(right_cell.left_boundary),
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a registered-reverse quotient row failed replay")
    _QUOTIENT_VALID_CACHE[result.certificate_digest] = result
    return result


@lru_cache(maxsize=1)
def build_quotient_certificate_panel(
) -> tuple[RegisteredReverseQuotientCertificate, ...]:
    result = tuple(
        _build_quotient_certificate(slot_id, seed)
        for slot_id, seed in _inventory_rows()
    )
    if (
        len(result) != 21
        or not all(
            type(row) is RegisteredReverseQuotientCertificate
            and row.verifies()
            for row in result
        )
        or tuple(row.slot_id for row in result)
            != tuple(slot for slot, _ in _inventory_rows())
    ):
        raise AssertionError("the exact 21-row quotient panel is incomplete")
    return result


_WORK119_REPORT_CACHE: cf.ChoiceFreeLocalizationReport | None = None
_VALID_MORSE_BASIS_CACHE: dict[str, tuple[pr.MorseFreePath, bool]] = {}


def _valid_morse_basis(path: object) -> bool:
    if type(path) is not pr.MorseFreePath or not _is_sha256(path.path_digest):
        return False
    cached = _VALID_MORSE_BASIS_CACHE.get(path.path_digest)
    if cached is not None:
        if cached[0] is path or _exact(cached[0], path):
            return cached[1]
    try:
        result = path.verifies()
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        TypeError, ValueError,
    ):
        return False
    _VALID_MORSE_BASIS_CACHE[path.path_digest] = (path, result)
    return result


def _work119_report() -> cf.ChoiceFreeLocalizationReport:
    global _WORK119_REPORT_CACHE
    if _WORK119_REPORT_CACHE is None:
        result = cf.build_choice_free_localization_report()
        if type(result) is not cf.ChoiceFreeLocalizationReport or not result.verifies():
            raise AssertionError("the exact Work119 report failed replay")
        for row in result.normal_rows:
            _VALID_MORSE_BASIS_CACHE[row.normal_path.path_digest] = (
                row.normal_path, True
            )
        for row in result.theta_rows:
            path = row.selected_roof.mapped_path
            _VALID_MORSE_BASIS_CACHE[path.path_digest] = (path, True)
        _WORK119_REPORT_CACHE = result
    return _WORK119_REPORT_CACHE


_WORK119_BASIS_CACHE: dict[
    tuple[str, str],
    tuple[
        lf.V31TotalStep,
        cf.NormalCoordinateGeneratorCertificate,
        tuple[cf.SelectedThetaFactorizationCertificate, ...],
    ],
] = {}


def _work119_basis_rows(
    slot_id: str,
    seed: lf.V31TotalStep,
) -> tuple[
    cf.NormalCoordinateGeneratorCertificate,
    tuple[cf.SelectedThetaFactorizationCertificate, ...],
]:
    cache_key = (slot_id, _seed_token(seed))
    cached = _WORK119_BASIS_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is seed or _exact(cached[0], seed):
            return cached[1], cached[2]
        raise ValueError("a Work119 basis key collided on unequal exact seeds")
    report = _work119_report()
    normal = tuple(
        row for row in report.normal_rows
        if row.slot_id == slot_id and _exact(row.generator, seed)
    )
    theta = tuple(
        row for section in pc.CHOICE_SECTIONS
        for row in report.theta_rows
        if row.section is section
        and row.slot_id == slot_id
        and _exact(row.generator, seed)
    )
    if (
        len(normal) != 1
        or len(theta) != 3
        or tuple(row.section for row in theta) != pc.CHOICE_SECTIONS
    ):
        raise AssertionError("the Work119 report lost one exact generator basis")
    _WORK119_BASIS_CACHE[cache_key] = (seed, normal[0], theta)
    return normal[0], theta


CanonicalMorseLetter = tuple[str, int]
CanonicalMorseWord = tuple[CanonicalMorseLetter, ...]


def _morse_basis_word(path: pr.MorseFreePath) -> CanonicalMorseWord:
    if not _valid_morse_basis(path):
        raise TypeError("a descent image needs one verified Work119 path")
    return tuple(
        (
            edge.contraction.sdr_digest,
            1
            if edge.direction is ml.LocalizedEdgeDirection.CONTRACT
            else -1,
        )
        for edge in path.edges
    )


def _reduce_morse_image_word(
    word: tuple[CanonicalMorseLetter, ...],
) -> CanonicalMorseWord:
    if type(word) is not tuple:
        raise TypeError("a Morse image word is one immutable tuple")
    stack: list[CanonicalMorseLetter] = []
    for letter in word:
        if (
            type(letter) is not tuple
            or len(letter) != 2
            or not _is_sha256(letter[0])
            or type(letter[1]) is not int
            or letter[1] not in (-1, 1)
        ):
            raise TypeError("a Morse image word contains malformed syntax")
        if stack and stack[-1][0] == letter[0] and stack[-1][1] == -letter[1]:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


_MORSE_IMAGE_VALID_CACHE: dict[str, "DescentMorseImage"] = {}
_MORSE_IMAGE_BUILD_CACHE: dict[
    tuple[str, bool], tuple[pr.MorseFreePath, "DescentMorseImage"]
] = {}


@dataclass(frozen=True)
class DescentMorseImage:
    work119_forward_basis: pr.MorseFreePath
    formal_inverse: bool
    source: ml.LocalizedObject
    target: ml.LocalizedObject
    signed_word: CanonicalMorseWord
    reduced_word: CanonicalMorseWord
    image_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-descent-morse-image-v1",
            self.work119_forward_basis.path_digest,
            tuple(edge.edge_digest for edge in self.work119_forward_basis.edges),
            self.formal_inverse,
            self.source.object_digest,
            self.target.object_digest,
            self.signed_word,
            self.reduced_word,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not DescentMorseImage
            or not _is_sha256(self.image_digest)
        ):
            return False
        cached = _MORSE_IMAGE_VALID_CACHE.get(self.image_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.work119_forward_basis) is not pr.MorseFreePath
            or not _valid_morse_basis(self.work119_forward_basis)
            or type(self.formal_inverse) is not bool
            or type(self.source) is not ml.LocalizedObject
            or type(self.target) is not ml.LocalizedObject
            or type(self.signed_word) is not tuple
            or type(self.reduced_word) is not tuple
        ):
            return False
        basis = self.work119_forward_basis
        try:
            forward_word = _morse_basis_word(basis)
            expected_word = (
                forward_word
                if self.formal_inverse is False
                else tuple((key, -sign) for key, sign in reversed(forward_word))
            )
            expected_reduced = _reduce_morse_image_word(expected_word)
            stored_word_reduced = _reduce_morse_image_word(self.signed_word)
            stored_reduced_reduced = _reduce_morse_image_word(
                self.reduced_word
            )
            expected_endpoints = (
                (basis.source, basis.target)
                if self.formal_inverse is False
                else (basis.target, basis.source)
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            _exact((self.source, self.target), expected_endpoints)
            and self.signed_word == expected_word
            and stored_word_reduced == self.reduced_word
            and self.reduced_word == expected_reduced
            and stored_reduced_reduced == self.reduced_word
            and self.image_digest == _sha256(self.canonical_payload)
        )


def _descent_morse_image(
    basis: pr.MorseFreePath,
    formal_inverse: bool,
) -> DescentMorseImage:
    if not _valid_morse_basis(basis) or type(formal_inverse) is not bool:
        raise TypeError("a descent image needs one exact Work119 path and polarity")
    cache_key = (basis.path_digest, formal_inverse)
    cached = _MORSE_IMAGE_BUILD_CACHE.get(cache_key)
    if cached is not None:
        if cached[0] is basis or _exact(cached[0], basis):
            return cached[1]
        raise ValueError("a Morse image key collided on unequal exact paths")
    forward_word = _morse_basis_word(basis)
    word = (
        forward_word
        if formal_inverse is False
        else tuple((key, -sign) for key, sign in reversed(forward_word))
    )
    source, target = (
        (basis.source, basis.target)
        if formal_inverse is False
        else (basis.target, basis.source)
    )
    provisional = DescentMorseImage(
        basis,
        formal_inverse,
        source,
        target,
        word,
        _reduce_morse_image_word(word),
        "",
    )
    result = replace(
        provisional, image_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a signed Work119 image failed replay")
    _MORSE_IMAGE_VALID_CACHE[result.image_digest] = result
    _MORSE_IMAGE_BUILD_CACHE[cache_key] = (basis, result)
    return result


_DESCENT_VALID_CACHE: dict[str, "RegisteredReverseDescentCertificate"] = {}
_DESCENT_BUILD_CACHE: dict[
    str, tuple[RegisteredReverseGenerator, "RegisteredReverseDescentCertificate"]
] = {}


@dataclass(frozen=True)
class RegisteredReverseDescentCertificate:
    slot_id: str
    token: RegisteredReverseGenerator
    image_rule: DescentImageRule
    work119_normal_basis: cf.NormalCoordinateGeneratorCertificate
    work119_theta_basis: tuple[cf.SelectedThetaFactorizationCertificate, ...]
    normal_coordinate_image: DescentMorseImage
    selected_functor_images: tuple[DescentMorseImage, ...]
    exact_work119_basis_recovered: bool
    normal_rule_holds: bool
    selected_rules_hold: tuple[bool, ...]
    finite_row_is_universal: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-descent-row-v1",
            self.slot_id,
            self.token.token_digest,
            self.image_rule.value,
            self.work119_normal_basis.certificate_digest,
            tuple(row.certificate_digest for row in self.work119_theta_basis),
            self.normal_coordinate_image.image_digest,
            tuple(path.image_digest for path in self.selected_functor_images),
            self.exact_work119_basis_recovered,
            self.normal_rule_holds,
            self.selected_rules_hold,
            self.finite_row_is_universal,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RegisteredReverseDescentCertificate
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        cached = _DESCENT_VALID_CACHE.get(self.certificate_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.slot_id) is not str
            or type(self.token) is not RegisteredReverseGenerator
            or not self.token.verifies()
            or not _slot_matches(self.slot_id, self.token.seed)
            or type(self.image_rule) is not DescentImageRule
            or type(self.work119_normal_basis)
                is not cf.NormalCoordinateGeneratorCertificate
            or type(self.work119_theta_basis) is not tuple
            or len(self.work119_theta_basis) != 3
            or any(
                type(row) is not cf.SelectedThetaFactorizationCertificate
                for row in self.work119_theta_basis
            )
            or type(self.normal_coordinate_image) is not DescentMorseImage
            or type(self.selected_functor_images) is not tuple
            or len(self.selected_functor_images) != 3
            or any(type(path) is not DescentMorseImage
                   for path in self.selected_functor_images)
        ):
            return False
        try:
            normal_basis, theta_basis = _work119_basis_rows(
                self.slot_id, self.token.seed
            )
            expected_rule = (
                DescentImageRule.FORWARD_WORK119
                if self.token.orientation is GeneratorOrientation.FORWARD
                else DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE
            )
            forward_normal = normal_basis.normal_path
            forward_selected = tuple(
                row.selected_roof.mapped_path for row in theta_basis
            )
            inverted = expected_rule \
                is DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE
            expected_normal = _descent_morse_image(forward_normal, inverted)
            expected_selected = tuple(
                _descent_morse_image(path, inverted)
                for path in forward_selected
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            self.image_rule is expected_rule
            and _exact(self.work119_normal_basis, normal_basis)
            and _exact(self.work119_theta_basis, theta_basis)
            and tuple(row.section for row in self.work119_theta_basis)
                == pc.CHOICE_SECTIONS
            and self.work119_normal_basis.verifies()
            and all(row.verifies() for row in self.work119_theta_basis)
            and _exact(self.normal_coordinate_image, expected_normal)
            and _exact(self.selected_functor_images, expected_selected)
            and self.normal_coordinate_image.verifies()
            and all(path.verifies() for path in self.selected_functor_images)
            and self.exact_work119_basis_recovered is True
            and self.normal_rule_holds is True
            and _exact(self.normal_coordinate_image, expected_normal)
            and self.selected_rules_hold == (True, True, True)
            and all(
                _exact(actual, expected)
                for actual, expected in zip(
                    self.selected_functor_images, expected_selected
                )
            )
            and self.finite_row_is_universal is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_descent_certificate(
    slot_id: str,
    token: RegisteredReverseGenerator,
) -> RegisteredReverseDescentCertificate:
    if (
        type(token) is not RegisteredReverseGenerator
        or not token.verifies()
        or not _slot_matches(slot_id, token.seed)
    ):
        raise TypeError("a descent row needs one exact frozen F/R token")
    cached = _DESCENT_BUILD_CACHE.get(token.token_digest)
    if cached is not None:
        if cached[0] is token or _exact(cached[0], token):
            return cached[1]
        raise ValueError("a descent cache key collided on unequal exact tokens")
    normal_basis, theta_basis = _work119_basis_rows(slot_id, token.seed)
    rule = (
        DescentImageRule.FORWARD_WORK119
        if token.orientation is GeneratorOrientation.FORWARD
        else DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE
    )
    forward_normal = normal_basis.normal_path
    forward_selected = tuple(
        row.selected_roof.mapped_path for row in theta_basis
    )
    inverted = rule is DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE
    normal_image = _descent_morse_image(forward_normal, inverted)
    selected_images = tuple(
        _descent_morse_image(path, inverted) for path in forward_selected
    )
    provisional = RegisteredReverseDescentCertificate(
        slot_id,
        token,
        rule,
        normal_basis,
        theta_basis,
        normal_image,
        selected_images,
        True,
        True,
        (True, True, True),
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a registered-reverse descent row failed replay")
    _DESCENT_VALID_CACHE[result.certificate_digest] = result
    _DESCENT_BUILD_CACHE[token.token_digest] = (token, result)
    return result


@lru_cache(maxsize=1)
def build_descent_certificate_panel(
) -> tuple[RegisteredReverseDescentCertificate, ...]:
    panel = build_generator_panel()
    result = tuple(
        _build_descent_certificate(slot, token)
        for slot, token in zip(
            tuple(slot for slot in panel.slot_ids for _ in (0, 1)),
            panel.tokens,
        )
    )
    if (
        len(result) != 42
        or not all(
            type(row) is RegisteredReverseDescentCertificate
            and row.verifies()
            for row in result
        )
        or tuple(row.token for row in result) != panel.tokens
        or tuple(row.image_rule for row in result)
            != tuple(
                rule
                for _ in panel.seeds
                for rule in (
                    DescentImageRule.FORWARD_WORK119,
                    DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE,
                )
            )
    ):
        raise AssertionError("the exact 42-row descent panel is incomplete")
    return result


_BIGON_DESCENT_VALID_CACHE: dict[
    str, "DescentBigonRespectCertificate"
] = {}


def _compose_descent_images(
    left: DescentMorseImage,
    right: DescentMorseImage,
) -> CanonicalMorseWord:
    if (
        type(left) is not DescentMorseImage
        or type(right) is not DescentMorseImage
        or not left.verifies()
        or not right.verifies()
        or not _exact(left.target, right.source)
    ):
        raise ValueError("descent images need one exact middle Morse object")
    return _reduce_morse_image_word(left.signed_word + right.signed_word)


@dataclass(frozen=True)
class DescentBigonRespectCertificate:
    cell: InverseBigonCellCertificate
    forward_descent: RegisteredReverseDescentCertificate
    reverse_descent: RegisteredReverseDescentCertificate
    normal_left_reduced_word: CanonicalMorseWord
    normal_right_reduced_word: CanonicalMorseWord
    selected_left_reduced_words: tuple[CanonicalMorseWord, ...]
    selected_right_reduced_words: tuple[CanonicalMorseWord, ...]
    normal_cell_respected: bool
    selected_cells_respected: tuple[bool, ...]
    finite_row_is_universal: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-descent-bigon-respect-v1",
            self.cell.cell_digest,
            self.forward_descent.certificate_digest,
            self.reverse_descent.certificate_digest,
            self.normal_left_reduced_word,
            self.normal_right_reduced_word,
            self.selected_left_reduced_words,
            self.selected_right_reduced_words,
            self.normal_cell_respected,
            self.selected_cells_respected,
            self.finite_row_is_universal,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not DescentBigonRespectCertificate
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        cached = _BIGON_DESCENT_VALID_CACHE.get(self.certificate_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            type(self.cell) is not InverseBigonCellCertificate
            or not self.cell.verifies()
            or type(self.forward_descent)
                is not RegisteredReverseDescentCertificate
            or type(self.reverse_descent)
                is not RegisteredReverseDescentCertificate
            or not self.forward_descent.verifies()
            or not self.reverse_descent.verifies()
            or type(self.normal_left_reduced_word) is not tuple
            or type(self.normal_right_reduced_word) is not tuple
            or type(self.selected_left_reduced_words) is not tuple
            or type(self.selected_right_reduced_words) is not tuple
            or len(self.selected_left_reduced_words) != 3
            or len(self.selected_right_reduced_words) != 3
        ):
            return False
        forward = self.forward_descent
        reverse = self.reverse_descent
        try:
            normal_first, normal_second = (
                (forward.normal_coordinate_image, reverse.normal_coordinate_image)
                if self.cell.kind is InverseBigonKind.FORWARD_THEN_REVERSE
                else (reverse.normal_coordinate_image, forward.normal_coordinate_image)
            )
            selected_first, selected_second = (
                (forward.selected_functor_images, reverse.selected_functor_images)
                if self.cell.kind is InverseBigonKind.FORWARD_THEN_REVERSE
                else (reverse.selected_functor_images, forward.selected_functor_images)
            )
            normal_left = _compose_descent_images(
                normal_first, normal_second
            )
            normal_right: CanonicalMorseWord = ()
            selected_left = tuple(
                _compose_descent_images(left, right)
                for left, right in zip(selected_first, selected_second)
            )
            selected_right: tuple[CanonicalMorseWord, ...] = ((), (), ())
            normal_equal = normal_left == normal_right
            selected_equal = tuple(
                left == right
                for left, right in zip(selected_left, selected_right)
            )
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return (
            _exact(forward.token.seed, self.cell.seed)
            and forward.token.orientation is GeneratorOrientation.FORWARD
            and _exact(reverse.token.seed, self.cell.seed)
            and reverse.token.orientation
                is GeneratorOrientation.REGISTERED_REVERSE
            and self.normal_left_reduced_word == normal_left
            and self.normal_right_reduced_word == normal_right
            and self.selected_left_reduced_words == selected_left
            and self.selected_right_reduced_words == selected_right
            and self.normal_cell_respected is True
            and normal_equal is True
            and self.selected_cells_respected == selected_equal
            == (True, True, True)
            and self.finite_row_is_universal is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_descent_bigon(
    cell: InverseBigonCellCertificate,
    forward: RegisteredReverseDescentCertificate,
    reverse: RegisteredReverseDescentCertificate,
) -> DescentBigonRespectCertificate:
    normal_first, normal_second = (
        (forward.normal_coordinate_image, reverse.normal_coordinate_image)
        if cell.kind is InverseBigonKind.FORWARD_THEN_REVERSE
        else (reverse.normal_coordinate_image, forward.normal_coordinate_image)
    )
    selected_first, selected_second = (
        (forward.selected_functor_images, reverse.selected_functor_images)
        if cell.kind is InverseBigonKind.FORWARD_THEN_REVERSE
        else (reverse.selected_functor_images, forward.selected_functor_images)
    )
    normal_left = _compose_descent_images(normal_first, normal_second)
    normal_right: CanonicalMorseWord = ()
    selected_left = tuple(
        _compose_descent_images(left, right)
        for left, right in zip(selected_first, selected_second)
    )
    selected_right: tuple[CanonicalMorseWord, ...] = ((), (), ())
    normal_equal = normal_left == normal_right
    selected_equal = tuple(
        left == right
        for left, right in zip(selected_left, selected_right)
    )
    provisional = DescentBigonRespectCertificate(
        cell,
        forward,
        reverse,
        normal_left,
        normal_right,
        selected_left,
        selected_right,
        normal_equal,
        selected_equal,
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a descended inverse bigon failed replay")
    _BIGON_DESCENT_VALID_CACHE[result.certificate_digest] = result
    return result


@lru_cache(maxsize=1)
def build_descent_bigon_panel(
) -> tuple[DescentBigonRespectCertificate, ...]:
    descents = build_descent_certificate_panel()
    cells = build_inverse_bigon_cells()
    by_key = {
        (_seed_token(row.token.seed), row.token.orientation): row
        for row in descents
    }
    result = tuple(
        _build_descent_bigon(
            cell,
            by_key[(_seed_token(cell.seed), GeneratorOrientation.FORWARD)],
            by_key[(
                _seed_token(cell.seed),
                GeneratorOrientation.REGISTERED_REVERSE,
            )],
        )
        for cell in cells
    )
    if (
        len(result) != 42
        or not all(
            type(row) is DescentBigonRespectCertificate and row.verifies()
            for row in result
        )
        or tuple(row.cell.kind for row in result)
            != tuple(kind for _ in _inventory_rows() for kind in InverseBigonKind)
    ):
        raise AssertionError("the exact 42-row descended-bigon panel is incomplete")
    return result


_WORK119_SEAM_VALID_CACHE: dict[str, "Work119DescentSeamCertificate"] = {}


@dataclass(frozen=True)
class Work119DescentSeamCertificate:
    work119_report: cf.ChoiceFreeLocalizationReport
    normal_row_count: int
    theta_factorization_row_count: int
    eta_factorization_count: int
    diagram_identity_count: int
    diagram_cocycle_count: int
    trivialization_naturality_count: int
    normal_coordinate_functor: bool
    discrete_factorization: bool
    selected_natural_isomorphism: bool
    eta_factorization: bool
    codiscrete_three_section_diagram: bool
    constant_trivialization: bool
    pi0_equals_c: bool
    pi0_surjective: bool
    pi0_noninjectivity_premise: str
    pi0_noninjective_under_named_premise: bool
    pi0_nonbijective_under_named_premise: bool
    finite_diagram_is_universal: bool
    cross_choice_family_comparison_claimed: bool
    seam_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-work119-descent-seam-v1",
            self.work119_report.report_digest,
            self.normal_row_count,
            self.theta_factorization_row_count,
            self.eta_factorization_count,
            self.diagram_identity_count,
            self.diagram_cocycle_count,
            self.trivialization_naturality_count,
            self.normal_coordinate_functor,
            self.discrete_factorization,
            self.selected_natural_isomorphism,
            self.eta_factorization,
            self.codiscrete_three_section_diagram,
            self.constant_trivialization,
            self.pi0_equals_c,
            self.pi0_surjective,
            self.pi0_noninjectivity_premise,
            self.pi0_noninjective_under_named_premise,
            self.pi0_nonbijective_under_named_premise,
            self.finite_diagram_is_universal,
            self.cross_choice_family_comparison_claimed,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Work119DescentSeamCertificate
            or not _is_sha256(self.seam_digest)
        ):
            return False
        cached = _WORK119_SEAM_VALID_CACHE.get(self.seam_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        report = _work119_report()
        diagram = report.finite_diagram
        return (
            type(self.work119_report) is cf.ChoiceFreeLocalizationReport
            and _exact(self.work119_report, report)
            and self.work119_report.verifies()
            and all(type(count) is int for count in (
                self.normal_row_count,
                self.theta_factorization_row_count,
                self.eta_factorization_count,
                self.diagram_identity_count,
                self.diagram_cocycle_count,
                self.trivialization_naturality_count,
            ))
            and self.normal_row_count == len(report.normal_rows) == 21
            and self.theta_factorization_row_count
                == len(report.theta_rows) == 63
            and self.eta_factorization_count
                == len(diagram.eta_factorization_holds) == 9
            and self.diagram_identity_count
                == len(diagram.identity_holds) == 3
            and self.diagram_cocycle_count
                == len(diagram.cocycle_holds) == 27
            and self.trivialization_naturality_count
                == len(diagram.trivialization_naturality_holds) == 9
            and all((*diagram.eta_factorization_holds,
                     *diagram.identity_holds,
                     *diagram.cocycle_holds,
                     *diagram.trivialization_naturality_holds))
            and self.normal_coordinate_functor is True
            and report.formal_normal_coordinate_functor is True
            and self.discrete_factorization is True
            and report.formal_discrete_factorization is True
            and self.selected_natural_isomorphism is True
            and report.formal_selected_natural_isomorphism is True
            and self.eta_factorization is True
            and report.formal_eta_factorization is True
            and self.codiscrete_three_section_diagram is True
            and report.formal_codiscrete_choice_diagram is True
            and self.constant_trivialization is True
            and report.formal_constant_trivialization is True
            and diagram.constant_diagram_uses_base_section is False
            and self.pi0_equals_c is True
            and report.formal_pi0_eq_c is True
            and self.pi0_surjective is True
            and report.formal_pi0_surjective is True
            and self.pi0_noninjectivity_premise
                == "UniformResidualStabilization plus one supplied SemanticPhiImage"
            and self.pi0_noninjective_under_named_premise is True
            and report.formal_pi0_not_injective is True
            and self.pi0_nonbijective_under_named_premise is True
            and report.formal_pi0_not_bijective is True
            and self.finite_diagram_is_universal is False
            and self.cross_choice_family_comparison_claimed is False
            and report.different_choice_families_compared is False
            and self.seam_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work119_descent_seam() -> Work119DescentSeamCertificate:
    report = _work119_report()
    diagram = report.finite_diagram
    provisional = Work119DescentSeamCertificate(
        work119_report=report,
        normal_row_count=len(report.normal_rows),
        theta_factorization_row_count=len(report.theta_rows),
        eta_factorization_count=len(diagram.eta_factorization_holds),
        diagram_identity_count=len(diagram.identity_holds),
        diagram_cocycle_count=len(diagram.cocycle_holds),
        trivialization_naturality_count=len(
            diagram.trivialization_naturality_holds
        ),
        normal_coordinate_functor=True,
        discrete_factorization=True,
        selected_natural_isomorphism=True,
        eta_factorization=True,
        codiscrete_three_section_diagram=True,
        constant_trivialization=True,
        pi0_equals_c=True,
        pi0_surjective=True,
        pi0_noninjectivity_premise=(
            "UniformResidualStabilization plus one supplied SemanticPhiImage"
        ),
        pi0_noninjective_under_named_premise=True,
        pi0_nonbijective_under_named_premise=True,
        finite_diagram_is_universal=False,
        cross_choice_family_comparison_claimed=False,
        seam_digest="",
    )
    result = replace(
        provisional, seam_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the exact Work119 descent seam failed replay")
    _WORK119_SEAM_VALID_CACHE[result.seam_digest] = result
    return result


_REPORT_VALID_CACHE: dict[str, "RegisteredReverseLocalizationReport"] = {}
_REPORT_BUILD_CACHE: RegisteredReverseLocalizationReport | None = None


@dataclass(frozen=True)
class RegisteredReverseLocalizationReport:
    identifier: str
    generator_panel: RegisteredReverseGeneratorPanel
    inverse_bigon_cells: tuple[InverseBigonCellCertificate, ...]
    quotient_certificates: tuple[RegisteredReverseQuotientCertificate, ...]
    descent_certificates: tuple[RegisteredReverseDescentCertificate, ...]
    descended_bigon_certificates: tuple[DescentBigonRespectCertificate, ...]
    work119_descent_seam: Work119DescentSeamCertificate
    seed_count: int
    token_count: int
    primitive_cell_kind_count: int
    primitive_cell_count: int
    quotient_certificate_count: int
    descent_certificate_count: int
    descended_bigon_certificate_count: int
    generator_panel_digest: str
    inverse_bigon_panel_digest: str
    quotient_panel_digest: str
    descent_panel_digest: str
    descended_cell_panel_digest: str
    work119_diagram_seam_digest: str
    source_pins: tuple[tuple[str, str], ...]
    transitive_source_pin_sets: tuple[tuple[str, tuple[tuple[str, str], ...]], ...]
    predecessor_pins_live: bool
    transitive_pins_live: bool
    lean_owns_universal_descent: bool
    registered_reverse_is_raw_v31_step: bool
    registered_reverse_equals_preexisting_inverse_payload: bool
    raw_inverse_payload_closes_exact_history_endpoint: bool
    endpoint_digest_equality_implies_exact_object_equality: bool
    finite_panel_proves_universal_completion: bool
    finite_descent_panel_is_universal: bool
    all_parallel_paths_quotiented: bool
    quotient_adds_geometric_face_cells: bool
    quotient_is_thin: bool
    occurrence_completeness_claimed: bool
    geometric_interactions_attached: bool
    square_cells_attached: bool
    pentagon_cells_attached: bool
    higher_cells_attached: bool
    cross_choice_family_comparison_claimed: bool
    descended_functor_faithfulness_claimed: bool
    quotient_equivalence_claimed: bool
    global_coherence_claimed: bool
    convergence_claimed: bool
    finite_derivation_type_claimed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work121-registered-reverse-localization-report-v2",
            self.identifier,
            self.generator_panel.panel_digest,
            tuple(cell.cell_digest for cell in self.inverse_bigon_cells),
            tuple(
                row.certificate_digest for row in self.quotient_certificates
            ),
            tuple(
                row.certificate_digest for row in self.descent_certificates
            ),
            tuple(
                row.certificate_digest
                for row in self.descended_bigon_certificates
            ),
            self.work119_descent_seam.seam_digest,
            self.seed_count,
            self.token_count,
            self.primitive_cell_kind_count,
            self.primitive_cell_count,
            self.quotient_certificate_count,
            self.descent_certificate_count,
            self.descended_bigon_certificate_count,
            self.generator_panel_digest,
            self.inverse_bigon_panel_digest,
            self.quotient_panel_digest,
            self.descent_panel_digest,
            self.descended_cell_panel_digest,
            self.work119_diagram_seam_digest,
            self.source_pins,
            self.transitive_source_pin_sets,
            self.predecessor_pins_live,
            self.transitive_pins_live,
            self.lean_owns_universal_descent,
            self.registered_reverse_is_raw_v31_step,
            self.registered_reverse_equals_preexisting_inverse_payload,
            self.raw_inverse_payload_closes_exact_history_endpoint,
            self.endpoint_digest_equality_implies_exact_object_equality,
            self.finite_panel_proves_universal_completion,
            self.finite_descent_panel_is_universal,
            self.all_parallel_paths_quotiented,
            self.quotient_adds_geometric_face_cells,
            self.quotient_is_thin,
            self.occurrence_completeness_claimed,
            self.geometric_interactions_attached,
            self.square_cells_attached,
            self.pentagon_cells_attached,
            self.higher_cells_attached,
            self.cross_choice_family_comparison_claimed,
            self.descended_functor_faithfulness_claimed,
            self.quotient_equivalence_claimed,
            self.global_coherence_claimed,
            self.convergence_claimed,
            self.finite_derivation_type_claimed,
        )

    def verifies(self) -> bool:
        # Pin replay deliberately precedes the warm-cache fast path.
        if (
            type(self) is not RegisteredReverseLocalizationReport
            or not _is_sha256(self.report_digest)
            or not all(_is_sha256(digest) for digest in (
                self.generator_panel_digest,
                self.inverse_bigon_panel_digest,
                self.quotient_panel_digest,
                self.descent_panel_digest,
                self.descended_cell_panel_digest,
                self.work119_diagram_seam_digest,
            ))
            or not all(type(count) is int for count in (
                self.seed_count,
                self.token_count,
                self.primitive_cell_kind_count,
                self.primitive_cell_count,
                self.quotient_certificate_count,
                self.descent_certificate_count,
                self.descended_bigon_certificate_count,
            ))
            or not _pins_verify(self.source_pins)
            or not _transitive_pins_verify(self.transitive_source_pin_sets)
            or not _predecessor_pins_replay()
        ):
            return False
        cached = _REPORT_VALID_CACHE.get(self.report_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        if (
            self.identifier != REGISTERED_REVERSE_LOCALIZATION_IDENTIFIER
            or type(self.generator_panel) is not RegisteredReverseGeneratorPanel
            or not self.generator_panel.verifies()
            or type(self.inverse_bigon_cells) is not tuple
            or type(self.quotient_certificates) is not tuple
            or type(self.descent_certificates) is not tuple
            or type(self.descended_bigon_certificates) is not tuple
            or type(self.work119_descent_seam)
                is not Work119DescentSeamCertificate
            or not all(
                type(cell) is InverseBigonCellCertificate and cell.verifies()
                for cell in self.inverse_bigon_cells
            )
            or not all(
                type(row) is RegisteredReverseQuotientCertificate
                and row.verifies()
                for row in self.quotient_certificates
            )
            or not all(
                type(row) is RegisteredReverseDescentCertificate
                and row.verifies()
                for row in self.descent_certificates
            )
            or not all(
                type(row) is DescentBigonRespectCertificate
                and row.verifies()
                for row in self.descended_bigon_certificates
            )
            or not self.work119_descent_seam.verifies()
        ):
            return False
        expected_cell_digest = _sha256((
            "work121-inverse-bigon-panel-v1",
            tuple(cell.cell_digest for cell in self.inverse_bigon_cells),
        ))
        expected_quotient_digest = _sha256((
            "work121-quotient-certificate-panel-v1",
            tuple(
                row.certificate_digest for row in self.quotient_certificates
            ),
        ))
        expected_descent_digest = _sha256((
            "work121-descent-certificate-panel-v1",
            tuple(
                row.certificate_digest for row in self.descent_certificates
            ),
        ))
        expected_descended_cell_digest = _sha256((
            "work121-descended-bigon-panel-v1",
            tuple(
                row.certificate_digest
                for row in self.descended_bigon_certificates
            ),
        ))
        return (
            _exact(self.inverse_bigon_cells, build_inverse_bigon_cells())
            and _exact(
                self.quotient_certificates,
                build_quotient_certificate_panel(),
            )
            and _exact(
                self.descent_certificates,
                build_descent_certificate_panel(),
            )
            and _exact(
                self.descended_bigon_certificates,
                build_descent_bigon_panel(),
            )
            and _exact(
                self.work119_descent_seam,
                build_work119_descent_seam(),
            )
            and self.seed_count == self.generator_panel.seed_count == 21
            and self.token_count == self.generator_panel.token_count == 42
            and self.primitive_cell_kind_count
                == len(tuple(InverseBigonKind)) == 2
            and self.primitive_cell_count
                == len(self.inverse_bigon_cells) == 42
            and self.quotient_certificate_count
                == len(self.quotient_certificates) == 21
            and self.descent_certificate_count
                == len(self.descent_certificates) == 42
            and self.descended_bigon_certificate_count
                == len(self.descended_bigon_certificates) == 42
            and self.generator_panel_digest == self.generator_panel.panel_digest
            and self.inverse_bigon_panel_digest == expected_cell_digest
            and self.quotient_panel_digest == expected_quotient_digest
            and self.descent_panel_digest == expected_descent_digest
            and self.descended_cell_panel_digest
                == expected_descended_cell_digest
            and self.work119_diagram_seam_digest
                == self.work119_descent_seam.seam_digest
            and self.source_pins == FROZEN_SOURCE_PINS
            and self.transitive_source_pin_sets == TRANSITIVE_SOURCE_PIN_SETS
            and self.predecessor_pins_live is True
            and self.transitive_pins_live is True
            and self.lean_owns_universal_descent is True
            and self.registered_reverse_is_raw_v31_step is False
            and self.registered_reverse_equals_preexisting_inverse_payload is False
            and self.raw_inverse_payload_closes_exact_history_endpoint is False
            and self.endpoint_digest_equality_implies_exact_object_equality is False
            and self.finite_panel_proves_universal_completion is False
            and self.finite_descent_panel_is_universal is False
            and self.all_parallel_paths_quotiented is False
            and self.quotient_adds_geometric_face_cells is False
            and self.quotient_is_thin is False
            and self.occurrence_completeness_claimed is False
            and self.geometric_interactions_attached is False
            and self.square_cells_attached is False
            and self.pentagon_cells_attached is False
            and self.higher_cells_attached is False
            and self.cross_choice_family_comparison_claimed is False
            and self.descended_functor_faithfulness_claimed is False
            and self.quotient_equivalence_claimed is False
            and self.global_coherence_claimed is False
            and self.convergence_claimed is False
            and self.finite_derivation_type_claimed is False
            and self.report_digest == _sha256(self.canonical_payload)
        )


def build_registered_reverse_localization_report(
) -> RegisteredReverseLocalizationReport:
    """Build the full Work121 report, replaying live pins while warm."""

    global _REPORT_BUILD_CACHE
    if not _predecessor_pins_replay():
        raise AssertionError("a frozen Work-117--120 predecessor pin failed")
    if _REPORT_BUILD_CACHE is not None:
        if not _REPORT_BUILD_CACHE.verifies():
            raise AssertionError("the warm Work121 report failed live replay")
        return _REPORT_BUILD_CACHE
    panel = build_generator_panel()
    cells = build_inverse_bigon_cells()
    certificates = build_quotient_certificate_panel()
    descent = build_descent_certificate_panel()
    descended_cells = build_descent_bigon_panel()
    work119_seam = build_work119_descent_seam()
    cell_digest = _sha256((
        "work121-inverse-bigon-panel-v1",
        tuple(cell.cell_digest for cell in cells),
    ))
    quotient_digest = _sha256((
        "work121-quotient-certificate-panel-v1",
        tuple(row.certificate_digest for row in certificates),
    ))
    descent_digest = _sha256((
        "work121-descent-certificate-panel-v1",
        tuple(row.certificate_digest for row in descent),
    ))
    descended_cell_digest = _sha256((
        "work121-descended-bigon-panel-v1",
        tuple(row.certificate_digest for row in descended_cells),
    ))
    provisional = RegisteredReverseLocalizationReport(
        identifier=REGISTERED_REVERSE_LOCALIZATION_IDENTIFIER,
        generator_panel=panel,
        inverse_bigon_cells=cells,
        quotient_certificates=certificates,
        descent_certificates=descent,
        descended_bigon_certificates=descended_cells,
        work119_descent_seam=work119_seam,
        seed_count=len(panel.seeds),
        token_count=len(panel.tokens),
        primitive_cell_kind_count=len(tuple(InverseBigonKind)),
        primitive_cell_count=len(cells),
        quotient_certificate_count=len(certificates),
        descent_certificate_count=len(descent),
        descended_bigon_certificate_count=len(descended_cells),
        generator_panel_digest=panel.panel_digest,
        inverse_bigon_panel_digest=cell_digest,
        quotient_panel_digest=quotient_digest,
        descent_panel_digest=descent_digest,
        descended_cell_panel_digest=descended_cell_digest,
        work119_diagram_seam_digest=work119_seam.seam_digest,
        source_pins=FROZEN_SOURCE_PINS,
        transitive_source_pin_sets=TRANSITIVE_SOURCE_PIN_SETS,
        predecessor_pins_live=True,
        transitive_pins_live=True,
        lean_owns_universal_descent=True,
        registered_reverse_is_raw_v31_step=False,
        registered_reverse_equals_preexisting_inverse_payload=False,
        raw_inverse_payload_closes_exact_history_endpoint=False,
        endpoint_digest_equality_implies_exact_object_equality=False,
        finite_panel_proves_universal_completion=False,
        finite_descent_panel_is_universal=False,
        all_parallel_paths_quotiented=False,
        quotient_adds_geometric_face_cells=False,
        quotient_is_thin=False,
        occurrence_completeness_claimed=False,
        geometric_interactions_attached=False,
        square_cells_attached=False,
        pentagon_cells_attached=False,
        higher_cells_attached=False,
        cross_choice_family_comparison_claimed=False,
        descended_functor_faithfulness_claimed=False,
        quotient_equivalence_claimed=False,
        global_coherence_claimed=False,
        convergence_claimed=False,
        finite_derivation_type_claimed=False,
        report_digest="",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the full registered-reverse report failed replay")
    _REPORT_VALID_CACHE[result.report_digest] = result
    _REPORT_BUILD_CACHE = result
    return result
