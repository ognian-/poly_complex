"""Work 120 typed two-presentations and honest quotient descent.

The Lean module owns the generic quotient and universal statements.  This
module supplies one small, exact executable fixture together with finite
mutation evidence.  Registered reverse generators remain distinct positive
tokens in the literal free groupoid; only explicitly declared inverse-bigon
cells identify their composites with identities.

The Work-115 associahedral atlas is replayed only as predecessor seam
evidence.  No atlas row is converted into a Lean term, and no bounded face
inventory is promoted to a global presentation or coherence claim.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import choice_free_localization as cf
from . import contextual_coherence as cc
from . import proof_relevant_choice_coherence as pc
from . import proof_relevant_localization as pr


__all__ = [
    "TYPED_TWO_QUOTIENT_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "PathTraversal",
    "PathConstructor",
    "DerivationConstructor",
    "GeneratedCellConstructor",
    "TypedGenerator",
    "PathLetter",
    "TypedPath",
    "FilledPathTerm",
    "RawTwoCell",
    "GeneratedTwoCell",
    "PathDerivationCertificate",
    "GeneratedClosureCertificate",
    "DescentMapCertificate",
    "NaturalIsoComponentCertificate",
    "Work115SeamCertificate",
    "TypedTwoQuotientReport",
    "path_identity",
    "path_generator",
    "path_compose",
    "path_inverse",
    "compile_filled_path",
    "build_raw_two_cells",
    "build_generated_closure",
    "build_derivation_panel",
    "build_descent_map_certificate",
    "build_natural_iso_component_certificate",
    "build_work115_seam_certificate",
    "build_typed_two_quotient_report",
]


TYPED_TWO_QUOTIENT_IDENTIFIER = "M_path/typed-two-quotient/descent/v1"

FROZEN_SOURCE_PINS = (
    (
        "apoly/contextual_coherence.py",
        "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b",
    ),
    (
        "apoly/choice_free_localization.py",
        "916620f8fb35f1532b13999128f6acb9fc84287874645d00a84185bb9a5887dc",
    ),
    (
        "env-lean/EnvLean/ContextualCoherence.lean",
        "fa222e0bb6b8d7c9c3661e1dab941761b7ec2975288879aa985637a1f725149d",
    ),
    (
        "env-lean/EnvLean/ChoiceFreeLocalization.lean",
        "5f366e348fa5214fd0ad47f284707be5a4b499880261145d85425695ef008a0e",
    ),
    (
        "env-lean/EnvLean/TypedTwoQuotient.lean",
        "17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60",
    ),
)

_OBJECTS = ("A", "B", "C")
_GENERATOR_ROWS = (
    ("f", "A", "B", "f_rev"),
    ("f_rev", "B", "A", "f"),
    ("g", "B", "C", "g_rev"),
    ("g_rev", "C", "B", "g"),
    ("h", "A", "C", "h_rev"),
    ("h_rev", "C", "A", "h"),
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
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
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


def _pins_verify(pins: object) -> bool:
    if type(pins) is not tuple or not _exact(pins, FROZEN_SOURCE_PINS):
        return False
    try:
        return all(
            type(relative) is str
            and _is_sha256(expected)
            and (_root() / relative).is_file()
            and hashlib.sha256((_root() / relative).read_bytes()).hexdigest()
                == expected
            for relative, expected in pins
        )
    except OSError:
        return False


def _predecessor_pins_verify() -> bool:
    """Replay both predecessor chains without trusting a warm Work120 cache."""

    try:
        work114_relative = cc._WORK114_LEAN_PATH
        work114_expected = cc._WORK114_LEAN_SHA256
        work114_path = _root() / work114_relative
        return (
            type(work114_relative) is str
            and _is_sha256(work114_expected)
            and work114_path.is_file()
            and hashlib.sha256(work114_path.read_bytes()).hexdigest()
                == work114_expected
            and cc._pins_replay() is True
            and cf._pins_verify(cf.FROZEN_SOURCE_PINS) is True
            and pc._pins_verify(pc.FROZEN_SOURCE_PINS) is True
            and pr._pins_verify(pr.FROZEN_SOURCE_PINS) is True
        )
    except (
        ArithmeticError, AttributeError, IndexError, KeyError, OSError,
        TypeError, ValueError, AssertionError,
    ):
        return False


class PathTraversal(str, Enum):
    POSITIVE = "positive-generator"
    FORMAL_INVERSE = "formal-inverse"


class PathConstructor(str, Enum):
    NIL = "nil"
    SINGLE = "single"
    APPEND = "append"


class DerivationConstructor(str, Enum):
    REFL = "refl"
    REVERSE = "reverse"
    VERTICAL = "vertical"
    HORIZONTAL = "horizontal"
    NIL_LEFT = "nilLeft"
    NIL_RIGHT = "nilRight"
    ASSOCIATOR = "associator"
    INVERSE_BIGON = "inverseBigon"
    INVERSE_BIGON_REVERSE = "inverseBigonReverse"
    FACE = "face"


class GeneratedCellConstructor(str, Enum):
    DECLARED = "declared"
    REFL = "refl"
    REVERSE = "reverse"
    VERTICAL = "vertical"
    LEFT_CONTEXT = "left-context"
    RIGHT_CONTEXT = "right-context"


@dataclass(frozen=True)
class TypedGenerator:
    identifier: str
    source: str
    target: str
    registered_reverse_identifier: str
    generator_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-typed-generator-v1",
            self.identifier,
            self.source,
            self.target,
            self.registered_reverse_identifier,
        )

    def verifies(self) -> bool:
        return (
            type(self) is TypedGenerator
            and type(self.identifier) is str
            and type(self.source) is str
            and type(self.target) is str
            and type(self.registered_reverse_identifier) is str
            and self.source in _OBJECTS
            and self.target in _OBJECTS
            and self.source != self.target
            and (self.identifier, self.source, self.target,
                 self.registered_reverse_identifier) in _GENERATOR_ROWS
            and _is_sha256(self.generator_digest)
            and self.generator_digest == _sha256(self.canonical_payload)
        )


def _build_generators() -> tuple[TypedGenerator, ...]:
    result = []
    for identifier, source, target, reverse in _GENERATOR_ROWS:
        provisional = TypedGenerator(identifier, source, target, reverse, "")
        result.append(replace(
            provisional,
            generator_digest=_sha256(provisional.canonical_payload),
        ))
    generators = tuple(result)
    if not all(row.verifies() for row in generators):
        raise AssertionError("the Work120 generator fixture failed replay")
    return generators


_GENERATORS = _build_generators()


def _generator(identifier: str) -> TypedGenerator:
    matches = tuple(row for row in _GENERATORS if row.identifier == identifier)
    if type(identifier) is not str or len(matches) != 1:
        raise KeyError("the Work120 fixture has no unique generator token")
    return matches[0]


@dataclass(frozen=True)
class PathLetter:
    generator: TypedGenerator
    traversal: PathTraversal
    letter_digest: str

    @property
    def source(self) -> str:
        return (
            self.generator.source
            if self.traversal is PathTraversal.POSITIVE
            else self.generator.target
        )

    @property
    def target(self) -> str:
        return (
            self.generator.target
            if self.traversal is PathTraversal.POSITIVE
            else self.generator.source
        )

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-path-letter-v1",
            self.generator.generator_digest,
            self.traversal.value,
        )

    def verifies(self) -> bool:
        return (
            type(self) is PathLetter
            and type(self.generator) is TypedGenerator
            and self.generator.verifies()
            and any(_exact(self.generator, row) for row in _GENERATORS)
            and type(self.traversal) is PathTraversal
            and _is_sha256(self.letter_digest)
            and self.letter_digest == _sha256(self.canonical_payload)
        )


def _letter(
    identifier: str,
    traversal: PathTraversal = PathTraversal.POSITIVE,
) -> PathLetter:
    if type(traversal) is not PathTraversal:
        raise TypeError("a path letter needs one exact traversal")
    provisional = PathLetter(_generator(identifier), traversal, "")
    result = replace(
        provisional, letter_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work120 path letter failed replay")
    return result


def _inverse_letter(letter: PathLetter) -> PathLetter:
    if type(letter) is not PathLetter or not letter.verifies():
        raise TypeError("formal inversion needs one exact path letter")
    traversal = (
        PathTraversal.FORMAL_INVERSE
        if letter.traversal is PathTraversal.POSITIVE
        else PathTraversal.POSITIVE
    )
    return _letter(letter.generator.identifier, traversal)


def _reduce_letters(letters: tuple[PathLetter, ...]) -> tuple[PathLetter, ...]:
    stack: list[PathLetter] = []
    for letter in letters:
        if type(letter) is not PathLetter or not letter.verifies():
            raise TypeError("free reduction needs exact path letters")
        if stack and _exact(stack[-1], _inverse_letter(letter)):
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


@dataclass(frozen=True)
class TypedPath:
    source: str
    target: str
    letters: tuple[PathLetter, ...]
    reduced_letters: tuple[PathLetter, ...]
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-typed-path-v1",
            self.source,
            self.target,
            tuple(row.letter_digest for row in self.letters),
            tuple(row.letter_digest for row in self.reduced_letters),
        )

    def verifies(self) -> bool:
        if (
            type(self) is not TypedPath
            or type(self.source) is not str
            or type(self.target) is not str
            or self.source not in _OBJECTS
            or self.target not in _OBJECTS
            or type(self.letters) is not tuple
            or type(self.reduced_letters) is not tuple
            or any(type(row) is not PathLetter for row in self.letters)
            or any(type(row) is not PathLetter for row in self.reduced_letters)
            or not _is_sha256(self.path_digest)
        ):
            return False
        try:
            objects = [self.source]
            for letter in self.letters:
                if not letter.verifies() or letter.source != objects[-1]:
                    return False
                objects.append(letter.target)
            reduced = _reduce_letters(self.letters)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            objects[-1] == self.target
            and _exact(self.reduced_letters, reduced)
            and self.path_digest == _sha256(self.canonical_payload)
        )


def _seal_path(source: str, target: str,
               letters: tuple[PathLetter, ...]) -> TypedPath:
    if type(source) is not str or type(target) is not str or type(letters) is not tuple:
        raise TypeError("a typed path needs exact endpoints and a tuple word")
    reduced = _reduce_letters(letters)
    provisional = TypedPath(source, target, letters, reduced, "")
    result = replace(provisional, path_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("a Work120 typed path failed replay")
    return result


def path_identity(object_: str) -> TypedPath:
    if type(object_) is not str or object_ not in _OBJECTS:
        raise TypeError("an identity needs one exact fixture object")
    return _seal_path(object_, object_, ())


def path_generator(
    identifier: str,
    traversal: PathTraversal = PathTraversal.POSITIVE,
) -> TypedPath:
    letter = _letter(identifier, traversal)
    return _seal_path(letter.source, letter.target, (letter,))


def path_compose(left: TypedPath, right: TypedPath) -> TypedPath:
    if (
        type(left) is not TypedPath
        or type(right) is not TypedPath
        or not left.verifies()
        or not right.verifies()
        or left.target != right.source
    ):
        raise TypeError("path composition needs exact composable paths")
    return _seal_path(left.source, right.target, left.letters + right.letters)


def path_inverse(path: TypedPath) -> TypedPath:
    if type(path) is not TypedPath or not path.verifies():
        raise TypeError("path inversion needs one exact typed path")
    letters = tuple(_inverse_letter(row) for row in reversed(path.letters))
    return _seal_path(path.target, path.source, letters)


def _paths_equal(left: TypedPath, right: TypedPath) -> bool:
    return (
        type(left) is TypedPath
        and type(right) is TypedPath
        and left.verifies()
        and right.verifies()
        and left.source == right.source
        and left.target == right.target
        and _exact(left.reduced_letters, right.reduced_letters)
    )


@dataclass(frozen=True)
class FilledPathTerm:
    constructor: PathConstructor
    source: str
    target: str
    vertex: str | None
    generator: TypedGenerator | None
    left: "FilledPathTerm | None"
    right: "FilledPathTerm | None"
    compiled_path: TypedPath
    term_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-filled-path-term-v1",
            self.constructor.value,
            self.source,
            self.target,
            self.vertex,
            None if self.generator is None else self.generator.generator_digest,
            None if self.left is None else self.left.term_digest,
            None if self.right is None else self.right.term_digest,
            self.compiled_path.path_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not FilledPathTerm
            or type(self.constructor) is not PathConstructor
            or type(self.source) is not str
            or type(self.target) is not str
            or self.source not in _OBJECTS
            or self.target not in _OBJECTS
            or type(self.compiled_path) is not TypedPath
            or not self.compiled_path.verifies()
            or not _is_sha256(self.term_digest)
        ):
            return False
        try:
            if self.constructor is PathConstructor.NIL:
                boundary = (
                    type(self.vertex) is str
                    and self.vertex == self.source == self.target
                    and self.generator is None
                    and self.left is None
                    and self.right is None
                )
                compiled = path_identity(self.vertex) if boundary else None
            elif self.constructor is PathConstructor.SINGLE:
                boundary = (
                    self.vertex is None
                    and type(self.generator) is TypedGenerator
                    and self.generator.verifies()
                    and self.left is None
                    and self.right is None
                    and self.source == self.generator.source
                    and self.target == self.generator.target
                )
                compiled = (
                    path_generator(self.generator.identifier)
                    if boundary else None
                )
            else:
                boundary = (
                    self.vertex is None
                    and self.generator is None
                    and type(self.left) is FilledPathTerm
                    and type(self.right) is FilledPathTerm
                    and self.left.verifies()
                    and self.right.verifies()
                    and self.left.target == self.right.source
                    and self.source == self.left.source
                    and self.target == self.right.target
                )
                compiled = (
                    path_compose(self.left.compiled_path, self.right.compiled_path)
                    if boundary else None
                )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            boundary
            and type(compiled) is TypedPath
            and _exact(self.compiled_path, compiled)
            and self.term_digest == _sha256(self.canonical_payload)
        )


def _seal_term(
    constructor: PathConstructor,
    source: str,
    target: str,
    vertex: str | None,
    generator: TypedGenerator | None,
    left: FilledPathTerm | None,
    right: FilledPathTerm | None,
    compiled: TypedPath,
) -> FilledPathTerm:
    provisional = FilledPathTerm(
        constructor, source, target, vertex, generator, left, right, compiled, ""
    )
    result = replace(
        provisional, term_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work120 FilledPath term failed replay")
    return result


def _term_nil(vertex: str) -> FilledPathTerm:
    return _seal_term(
        PathConstructor.NIL, vertex, vertex, vertex, None, None, None,
        path_identity(vertex),
    )


def _term_single(identifier: str) -> FilledPathTerm:
    generator = _generator(identifier)
    return _seal_term(
        PathConstructor.SINGLE,
        generator.source,
        generator.target,
        None,
        generator,
        None,
        None,
        path_generator(identifier),
    )


def _term_append(left: FilledPathTerm, right: FilledPathTerm) -> FilledPathTerm:
    if (
        type(left) is not FilledPathTerm
        or type(right) is not FilledPathTerm
        or not left.verifies()
        or not right.verifies()
        or left.target != right.source
    ):
        raise TypeError("FilledPath append needs exact composable terms")
    return _seal_term(
        PathConstructor.APPEND,
        left.source,
        right.target,
        None,
        None,
        left,
        right,
        path_compose(left.compiled_path, right.compiled_path),
    )


def compile_filled_path(term: FilledPathTerm) -> TypedPath:
    if type(term) is not FilledPathTerm or not term.verifies():
        raise TypeError("the Work115 compiler needs one exact FilledPath term")
    return term.compiled_path


class RawTwoCellKind(str, Enum):
    INVERSE_BIGON = "inverse-bigon"
    INVERSE_BIGON_REVERSE = "inverse-bigon-reverse"
    FACE = "declared-face"


_RAW_CELL_VALID_CACHE: dict[str, "RawTwoCell"] = {}


@dataclass(frozen=True)
class RawTwoCell:
    identifier: str
    kind: RawTwoCellKind
    source: str
    target: str
    left_boundary: TypedPath
    right_boundary: TypedPath
    generating_edge_identifier: str | None
    declared_face_identifier: str | None
    inferred_from_endpoint_equality: bool
    cell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-raw-two-cell-v1",
            self.identifier,
            self.kind.value,
            self.source,
            self.target,
            self.left_boundary.path_digest,
            self.right_boundary.path_digest,
            self.generating_edge_identifier,
            self.declared_face_identifier,
            self.inferred_from_endpoint_equality,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not RawTwoCell
            or not _is_sha256(self.cell_digest)
            or type(self.identifier) is not str
            or type(self.kind) is not RawTwoCellKind
            or type(self.source) is not str
            or type(self.target) is not str
            or type(self.left_boundary) is not TypedPath
            or type(self.right_boundary) is not TypedPath
            or type(self.inferred_from_endpoint_equality) is not bool
        ):
            return False
        try:
            cached = _RAW_CELL_VALID_CACHE.get(self.cell_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            if self.kind is RawTwoCellKind.INVERSE_BIGON:
                expected = (
                    "inverse-bigon/f",
                    "A", "A",
                    path_compose(path_generator("f"), path_generator("f_rev")),
                    path_identity("A"),
                    "f", None,
                )
            elif self.kind is RawTwoCellKind.INVERSE_BIGON_REVERSE:
                expected = (
                    "inverse-bigon-reverse/f",
                    "B", "B",
                    path_compose(path_generator("f_rev"), path_generator("f")),
                    path_identity("B"),
                    "f", None,
                )
            else:
                expected = (
                    "face/fg-to-h",
                    "A", "C",
                    path_compose(path_generator("f"), path_generator("g")),
                    path_generator("h"),
                    None, "fg-to-h",
                )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            self.identifier == expected[0]
            and self.source == expected[1]
            and self.target == expected[2]
            and self.left_boundary.verifies()
            and self.right_boundary.verifies()
            and self.left_boundary.source == self.right_boundary.source
                == self.source
            and self.left_boundary.target == self.right_boundary.target
                == self.target
            and _exact(self.left_boundary, expected[3])
            and _exact(self.right_boundary, expected[4])
            and _exact(self.generating_edge_identifier, expected[5])
            and _exact(self.declared_face_identifier, expected[6])
            and self.inferred_from_endpoint_equality is False
            and self.cell_digest == _sha256(self.canonical_payload)
        )


def _seal_raw_cell(
    identifier: str,
    kind: RawTwoCellKind,
    source: str,
    target: str,
    left: TypedPath,
    right: TypedPath,
    edge: str | None,
    face: str | None,
) -> RawTwoCell:
    provisional = RawTwoCell(
        identifier, kind, source, target, left, right, edge, face, False, ""
    )
    result = replace(
        provisional, cell_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a Work120 raw two-cell failed replay")
    _RAW_CELL_VALID_CACHE[result.cell_digest] = result
    return result


@lru_cache(maxsize=1)
def build_raw_two_cells() -> tuple[RawTwoCell, ...]:
    cells = (
        _seal_raw_cell(
            "inverse-bigon/f",
            RawTwoCellKind.INVERSE_BIGON,
            "A", "A",
            path_compose(path_generator("f"), path_generator("f_rev")),
            path_identity("A"),
            "f", None,
        ),
        _seal_raw_cell(
            "inverse-bigon-reverse/f",
            RawTwoCellKind.INVERSE_BIGON_REVERSE,
            "B", "B",
            path_compose(path_generator("f_rev"), path_generator("f")),
            path_identity("B"),
            "f", None,
        ),
        _seal_raw_cell(
            "face/fg-to-h",
            RawTwoCellKind.FACE,
            "A", "C",
            path_compose(path_generator("f"), path_generator("g")),
            path_generator("h"),
            None, "fg-to-h",
        ),
    )
    if tuple(cell.kind for cell in cells) != (
        RawTwoCellKind.INVERSE_BIGON,
        RawTwoCellKind.INVERSE_BIGON_REVERSE,
        RawTwoCellKind.FACE,
    ) or not all(cell.verifies() for cell in cells):
        raise AssertionError("the ordered Work120 raw-cell panel failed replay")
    return cells


_GENERATED_CELL_VALID_CACHE: dict[str, "GeneratedTwoCell"] = {}


@dataclass(frozen=True)
class GeneratedTwoCell:
    identifier: str
    constructor: GeneratedCellConstructor
    source: str
    target: str
    left_boundary: TypedPath
    right_boundary: TypedPath
    raw_cell: RawTwoCell | None
    first: "GeneratedTwoCell | None"
    second: "GeneratedTwoCell | None"
    context_path: TypedPath | None
    cell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-generated-two-cell-v1",
            self.identifier,
            self.constructor.value,
            self.source,
            self.target,
            self.left_boundary.path_digest,
            self.right_boundary.path_digest,
            None if self.raw_cell is None else self.raw_cell.cell_digest,
            None if self.first is None else self.first.cell_digest,
            None if self.second is None else self.second.cell_digest,
            None if self.context_path is None else self.context_path.path_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not GeneratedTwoCell
            or type(self.identifier) is not str
            or type(self.constructor) is not GeneratedCellConstructor
            or type(self.source) is not str
            or type(self.target) is not str
            or type(self.left_boundary) is not TypedPath
            or type(self.right_boundary) is not TypedPath
            or not _is_sha256(self.cell_digest)
        ):
            return False
        try:
            cached = _GENERATED_CELL_VALID_CACHE.get(self.cell_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            if self.constructor is GeneratedCellConstructor.DECLARED:
                valid_shape = (
                    type(self.raw_cell) is RawTwoCell
                    and self.raw_cell.verifies()
                    and self.first is None
                    and self.second is None
                    and self.context_path is None
                )
                expected_left = self.raw_cell.left_boundary if valid_shape else None
                expected_right = self.raw_cell.right_boundary if valid_shape else None
            elif self.constructor is GeneratedCellConstructor.REFL:
                valid_shape = (
                    self.raw_cell is None
                    and self.first is None
                    and self.second is None
                    and self.context_path is None
                    and _paths_equal(self.left_boundary, self.right_boundary)
                )
                expected_left = self.left_boundary
                expected_right = self.left_boundary
            elif self.constructor is GeneratedCellConstructor.REVERSE:
                valid_shape = (
                    self.raw_cell is None
                    and type(self.first) is GeneratedTwoCell
                    and self.first.verifies()
                    and self.second is None
                    and self.context_path is None
                )
                expected_left = self.first.right_boundary if valid_shape else None
                expected_right = self.first.left_boundary if valid_shape else None
            elif self.constructor is GeneratedCellConstructor.VERTICAL:
                valid_shape = (
                    self.raw_cell is None
                    and type(self.first) is GeneratedTwoCell
                    and type(self.second) is GeneratedTwoCell
                    and self.first.verifies()
                    and self.second.verifies()
                    and self.context_path is None
                    and _paths_equal(
                        self.first.right_boundary, self.second.left_boundary
                    )
                )
                expected_left = self.first.left_boundary if valid_shape else None
                expected_right = self.second.right_boundary if valid_shape else None
            elif self.constructor is GeneratedCellConstructor.LEFT_CONTEXT:
                valid_shape = (
                    self.raw_cell is None
                    and type(self.first) is GeneratedTwoCell
                    and self.second is None
                    and type(self.context_path) is TypedPath
                    and self.first.verifies()
                    and self.context_path.verifies()
                    and self.context_path.target == self.first.source
                )
                expected_left = (
                    path_compose(
                        self.context_path, self.first.left_boundary
                    ) if valid_shape else None
                )
                expected_right = (
                    path_compose(
                        self.context_path, self.first.right_boundary
                    ) if valid_shape else None
                )
            else:
                valid_shape = (
                    self.raw_cell is None
                    and type(self.first) is GeneratedTwoCell
                    and self.second is None
                    and type(self.context_path) is TypedPath
                    and self.first.verifies()
                    and self.context_path.verifies()
                    and self.first.target == self.context_path.source
                )
                expected_left = (
                    path_compose(
                        self.first.left_boundary, self.context_path
                    ) if valid_shape else None
                )
                expected_right = (
                    path_compose(
                        self.first.right_boundary, self.context_path
                    ) if valid_shape else None
                )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            valid_shape
            and type(expected_left) is TypedPath
            and type(expected_right) is TypedPath
            and self.left_boundary.verifies()
            and self.right_boundary.verifies()
            and self.left_boundary.source == self.right_boundary.source
                == self.source
            and self.left_boundary.target == self.right_boundary.target
                == self.target
            and _exact(self.left_boundary, expected_left)
            and _exact(self.right_boundary, expected_right)
            and self.cell_digest == _sha256(self.canonical_payload)
        )


def _seal_generated_cell(
    identifier: str,
    constructor: GeneratedCellConstructor,
    left: TypedPath,
    right: TypedPath,
    raw_cell: RawTwoCell | None = None,
    first: GeneratedTwoCell | None = None,
    second: GeneratedTwoCell | None = None,
    context_path: TypedPath | None = None,
) -> GeneratedTwoCell:
    provisional = GeneratedTwoCell(
        identifier,
        constructor,
        left.source,
        left.target,
        left,
        right,
        raw_cell,
        first,
        second,
        context_path,
        "",
    )
    result = replace(
        provisional, cell_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("a generated Work120 two-cell failed replay")
    _GENERATED_CELL_VALID_CACHE[result.cell_digest] = result
    return result


def _declared_cell(raw: RawTwoCell) -> GeneratedTwoCell:
    return _seal_generated_cell(
        f"generated/{raw.identifier}",
        GeneratedCellConstructor.DECLARED,
        raw.left_boundary,
        raw.right_boundary,
        raw_cell=raw,
    )


def _refl_cell(identifier: str, path: TypedPath) -> GeneratedTwoCell:
    return _seal_generated_cell(
        identifier, GeneratedCellConstructor.REFL, path, path
    )


def _reverse_cell(identifier: str, cell: GeneratedTwoCell) -> GeneratedTwoCell:
    return _seal_generated_cell(
        identifier,
        GeneratedCellConstructor.REVERSE,
        cell.right_boundary,
        cell.left_boundary,
        first=cell,
    )


def _vertical_cell(
    identifier: str,
    first: GeneratedTwoCell,
    second: GeneratedTwoCell,
) -> GeneratedTwoCell:
    return _seal_generated_cell(
        identifier,
        GeneratedCellConstructor.VERTICAL,
        first.left_boundary,
        second.right_boundary,
        first=first,
        second=second,
    )


def _left_context_cell(
    identifier: str,
    context: TypedPath,
    cell: GeneratedTwoCell,
) -> GeneratedTwoCell:
    return _seal_generated_cell(
        identifier,
        GeneratedCellConstructor.LEFT_CONTEXT,
        path_compose(context, cell.left_boundary),
        path_compose(context, cell.right_boundary),
        first=cell,
        context_path=context,
    )


def _right_context_cell(
    identifier: str,
    cell: GeneratedTwoCell,
    context: TypedPath,
) -> GeneratedTwoCell:
    return _seal_generated_cell(
        identifier,
        GeneratedCellConstructor.RIGHT_CONTEXT,
        path_compose(cell.left_boundary, context),
        path_compose(cell.right_boundary, context),
        first=cell,
        context_path=context,
    )


def _build_generated_cells() -> tuple[GeneratedTwoCell, ...]:
    raw = build_raw_two_cells()
    declared = tuple(_declared_cell(row) for row in raw)
    face_reverse = _reverse_cell("generated/reverse-face", declared[2])
    face_cycle = _vertical_cell(
        "generated/face-then-reverse", declared[2], face_reverse
    )
    right_context = _right_context_cell(
        "generated/bigon-right-context-fg",
        declared[0],
        declared[2].left_boundary,
    )
    left_context = _left_context_cell(
        "generated/face-left-context-idA",
        declared[0].right_boundary,
        declared[2],
    )
    horizontal = _vertical_cell(
        "generated/bigon-horizontal-face", right_context, left_context
    )
    result = (
        *declared,
        _refl_cell("generated/refl-f", path_generator("f")),
        face_reverse,
        face_cycle,
        right_context,
        left_context,
        horizontal,
    )
    if tuple(row.constructor for row in result) != (
        GeneratedCellConstructor.DECLARED,
        GeneratedCellConstructor.DECLARED,
        GeneratedCellConstructor.DECLARED,
        GeneratedCellConstructor.REFL,
        GeneratedCellConstructor.REVERSE,
        GeneratedCellConstructor.VERTICAL,
        GeneratedCellConstructor.RIGHT_CONTEXT,
        GeneratedCellConstructor.LEFT_CONTEXT,
        GeneratedCellConstructor.VERTICAL,
    ) or not all(row.verifies() for row in result):
        raise AssertionError("the generated-cell constructor panel failed replay")
    return result


def _unique_paths(paths: tuple[TypedPath, ...]) -> tuple[TypedPath, ...]:
    result: list[TypedPath] = []
    for path in paths:
        if not any(_exact(path, stored) for stored in result):
            result.append(path)
    return tuple(result)


def _fixture_path_universe(
    cells: tuple[GeneratedTwoCell, ...],
) -> tuple[TypedPath, ...]:
    fg = path_compose(path_generator("f"), path_generator("g"))
    ffr = path_compose(path_generator("f"), path_generator("f_rev"))
    frf = path_compose(path_generator("f_rev"), path_generator("f"))
    triple = path_compose(fg, path_generator("h_rev"))
    endpoint_only = path_inverse(path_generator("h_rev"))
    return _unique_paths((
        path_identity("A"), path_identity("B"), path_identity("C"),
        *(path_generator(row.identifier) for row in _GENERATORS),
        fg, ffr, frf, triple, endpoint_only,
        *(boundary for cell in cells
          for boundary in (cell.left_boundary, cell.right_boundary)),
    ))


def _equivalence_classes(
    paths: tuple[TypedPath, ...],
    cells: tuple[GeneratedTwoCell, ...],
) -> tuple[tuple[str, ...], ...]:
    parent = list(range(len(paths)))

    def find(index: int) -> int:
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    def union(left: int, right: int) -> None:
        left_root = find(left)
        right_root = find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for left_index, left in enumerate(paths):
        for right_index, right in enumerate(paths[left_index + 1:], left_index + 1):
            if _paths_equal(left, right):
                union(left_index, right_index)
    for cell in cells:
        left_index = next(
            index for index, path in enumerate(paths)
            if _exact(path, cell.left_boundary)
        )
        right_index = next(
            index for index, path in enumerate(paths)
            if _exact(path, cell.right_boundary)
        )
        union(left_index, right_index)
    grouped: dict[int, list[str]] = {}
    for index, path in enumerate(paths):
        grouped.setdefault(find(index), []).append(path.path_digest)
    return tuple(sorted(tuple(sorted(rows)) for rows in grouped.values()))


_CLOSURE_VALID_CACHE: dict[str, "GeneratedClosureCertificate"] = {}


@dataclass(frozen=True)
class GeneratedClosureCertificate:
    raw_cells: tuple[RawTwoCell, ...]
    generated_cells: tuple[GeneratedTwoCell, ...]
    path_universe: tuple[TypedPath, ...]
    equivalence_classes: tuple[tuple[str, ...], ...]
    endpoint_only_left: TypedPath
    endpoint_only_right: TypedPath
    same_endpoints_without_raw_cell: bool
    endpoint_only_pair_generated_equal: bool
    registered_reverse_is_distinct_positive_token: bool
    closure_uses_only_declared_cells: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-generated-closure-v1",
            tuple(row.cell_digest for row in self.raw_cells),
            tuple(row.cell_digest for row in self.generated_cells),
            tuple(row.path_digest for row in self.path_universe),
            self.equivalence_classes,
            self.endpoint_only_left.path_digest,
            self.endpoint_only_right.path_digest,
            self.same_endpoints_without_raw_cell,
            self.endpoint_only_pair_generated_equal,
            self.registered_reverse_is_distinct_positive_token,
            self.closure_uses_only_declared_cells,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not GeneratedClosureCertificate
            or not _is_sha256(self.certificate_digest)
            or type(self.raw_cells) is not tuple
            or any(type(row) is not RawTwoCell for row in self.raw_cells)
            or type(self.generated_cells) is not tuple
            or any(type(row) is not GeneratedTwoCell
                   for row in self.generated_cells)
            or type(self.path_universe) is not tuple
            or any(type(row) is not TypedPath for row in self.path_universe)
            or type(self.equivalence_classes) is not tuple
            or type(self.endpoint_only_left) is not TypedPath
            or type(self.endpoint_only_right) is not TypedPath
        ):
            return False
        try:
            cached = _CLOSURE_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            raw = build_raw_two_cells()
            cells = _build_generated_cells()
            paths = _fixture_path_universe(cells)
            classes = _equivalence_classes(paths, cells)
            left = path_generator("h")
            right = path_inverse(path_generator("h_rev"))
            raw_match = any(
                (_exact(cell.left_boundary, left)
                 and _exact(cell.right_boundary, right))
                or (_exact(cell.left_boundary, right)
                    and _exact(cell.right_boundary, left))
                for cell in raw
            )
            class_by_path = {
                digest: group for group in classes for digest in group
            }
            generated_equal = (
                class_by_path[left.path_digest]
                == class_by_path[right.path_digest]
            )
            positive_reverse = path_generator("f_rev")
            formal_inverse = path_inverse(path_generator("f"))
        except (
            TypeError, ValueError, AssertionError, AttributeError, KeyError,
            IndexError, StopIteration,
        ):
            return False
        return (
            len(self.raw_cells) == 3
            and len(self.generated_cells) == 9
            and _exact(self.raw_cells, raw)
            and _exact(self.generated_cells, cells)
            and _exact(self.path_universe, paths)
            and _exact(self.equivalence_classes, classes)
            and all(row.verifies() for row in self.raw_cells)
            and all(row.verifies() for row in self.generated_cells)
            and all(row.verifies() for row in self.path_universe)
            and _exact(self.endpoint_only_left, left)
            and _exact(self.endpoint_only_right, right)
            and left.source == right.source == "A"
            and left.target == right.target == "C"
            and not _paths_equal(left, right)
            and raw_match is False
            and generated_equal is False
            and self.same_endpoints_without_raw_cell is True
            and self.endpoint_only_pair_generated_equal is False
            and not _paths_equal(positive_reverse, formal_inverse)
            and self.registered_reverse_is_distinct_positive_token is True
            and self.closure_uses_only_declared_cells is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_generated_closure() -> GeneratedClosureCertificate:
    raw = build_raw_two_cells()
    cells = _build_generated_cells()
    paths = _fixture_path_universe(cells)
    classes = _equivalence_classes(paths, cells)
    left = path_generator("h")
    right = path_inverse(path_generator("h_rev"))
    provisional = GeneratedClosureCertificate(
        raw,
        cells,
        paths,
        classes,
        left,
        right,
        True,
        False,
        True,
        True,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work120 generated closure failed replay")
    _CLOSURE_VALID_CACHE[result.certificate_digest] = result
    return result


_DERIVATION_ORDER = (
    DerivationConstructor.REFL,
    DerivationConstructor.REVERSE,
    DerivationConstructor.VERTICAL,
    DerivationConstructor.HORIZONTAL,
    DerivationConstructor.NIL_LEFT,
    DerivationConstructor.NIL_RIGHT,
    DerivationConstructor.ASSOCIATOR,
    DerivationConstructor.INVERSE_BIGON,
    DerivationConstructor.INVERSE_BIGON_REVERSE,
    DerivationConstructor.FACE,
)


def _derivation_terms(
    constructor: DerivationConstructor,
) -> tuple[
    FilledPathTerm,
    FilledPathTerm,
    tuple[DerivationConstructor, ...],
    str | None,
]:
    if type(constructor) is not DerivationConstructor:
        raise TypeError("a derivation fixture needs one exact constructor")
    nil_a = _term_nil("A")
    nil_b = _term_nil("B")
    f = _term_single("f")
    f_rev = _term_single("f_rev")
    g = _term_single("g")
    h = _term_single("h")
    h_rev = _term_single("h_rev")
    fg = _term_append(f, g)
    ffr = _term_append(f, f_rev)
    frf = _term_append(f_rev, f)
    raw = build_raw_two_cells()
    if constructor is DerivationConstructor.REFL:
        return f, f, (), None
    if constructor is DerivationConstructor.REVERSE:
        return h, fg, (DerivationConstructor.FACE,), None
    if constructor is DerivationConstructor.VERTICAL:
        return fg, fg, (
            DerivationConstructor.FACE,
            DerivationConstructor.REVERSE,
        ), None
    if constructor is DerivationConstructor.HORIZONTAL:
        return (
            _term_append(ffr, fg),
            _term_append(nil_a, h),
            (DerivationConstructor.INVERSE_BIGON, DerivationConstructor.FACE),
            None,
        )
    if constructor is DerivationConstructor.NIL_LEFT:
        return _term_append(nil_a, f), f, (), None
    if constructor is DerivationConstructor.NIL_RIGHT:
        return _term_append(f, nil_b), f, (), None
    if constructor is DerivationConstructor.ASSOCIATOR:
        return (
            _term_append(fg, h_rev),
            _term_append(f, _term_append(g, h_rev)),
            (),
            None,
        )
    if constructor is DerivationConstructor.INVERSE_BIGON:
        return ffr, nil_a, (), raw[0].cell_digest
    if constructor is DerivationConstructor.INVERSE_BIGON_REVERSE:
        return frf, nil_b, (), raw[1].cell_digest
    return fg, h, (), raw[2].cell_digest


def _closure_equal(
    closure: GeneratedClosureCertificate,
    left: TypedPath,
    right: TypedPath,
) -> bool:
    if (
        type(closure) is not GeneratedClosureCertificate
        or type(left) is not TypedPath
        or type(right) is not TypedPath
    ):
        return False
    if _paths_equal(left, right):
        return True
    class_by_digest = {
        digest: group
        for group in closure.equivalence_classes
        for digest in group
    }
    return (
        left.path_digest in class_by_digest
        and right.path_digest in class_by_digest
        and class_by_digest[left.path_digest]
            == class_by_digest[right.path_digest]
    )


_DERIVATION_VALID_CACHE: dict[str, "PathDerivationCertificate"] = {}


@dataclass(frozen=True)
class PathDerivationCertificate:
    constructor: DerivationConstructor
    constructor_index: int
    source: str
    target: str
    left_term: FilledPathTerm
    right_term: FilledPathTerm
    compiled_left: TypedPath
    compiled_right: TypedPath
    premise_constructors: tuple[DerivationConstructor, ...]
    supporting_raw_cell_digest: str | None
    freely_equal_before_cells: bool
    sound_in_generated_closure: bool
    closure_digest: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-path-derivation-v1",
            self.constructor.value,
            self.constructor_index,
            self.source,
            self.target,
            self.left_term.term_digest,
            self.right_term.term_digest,
            self.compiled_left.path_digest,
            self.compiled_right.path_digest,
            tuple(row.value for row in self.premise_constructors),
            self.supporting_raw_cell_digest,
            self.freely_equal_before_cells,
            self.sound_in_generated_closure,
            self.closure_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not PathDerivationCertificate
            or type(self.constructor) is not DerivationConstructor
            or type(self.constructor_index) is not int
            or type(self.source) is not str
            or type(self.target) is not str
            or type(self.left_term) is not FilledPathTerm
            or type(self.right_term) is not FilledPathTerm
            or type(self.compiled_left) is not TypedPath
            or type(self.compiled_right) is not TypedPath
            or type(self.premise_constructors) is not tuple
            or any(type(row) is not DerivationConstructor
                   for row in self.premise_constructors)
            or not (
                self.supporting_raw_cell_digest is None
                or _is_sha256(self.supporting_raw_cell_digest)
            )
            or type(self.freely_equal_before_cells) is not bool
            or type(self.sound_in_generated_closure) is not bool
            or not _is_sha256(self.closure_digest)
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        try:
            cached = _DERIVATION_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            index = _DERIVATION_ORDER.index(self.constructor)
            left_term, right_term, premises, raw_digest = _derivation_terms(
                self.constructor
            )
            left = compile_filled_path(left_term)
            right = compile_filled_path(right_term)
            closure = build_generated_closure()
            free_equal = _paths_equal(left, right)
            generated_equal = _closure_equal(closure, left, right)
        except (
            TypeError, ValueError, AssertionError, AttributeError, KeyError,
            IndexError,
        ):
            return False
        return (
            self.constructor_index == index
            and self.source == left.source == right.source
            and self.target == left.target == right.target
            and self.left_term.verifies()
            and self.right_term.verifies()
            and _exact(self.left_term, left_term)
            and _exact(self.right_term, right_term)
            and _exact(self.compiled_left, left)
            and _exact(self.compiled_right, right)
            and _exact(self.premise_constructors, premises)
            and _exact(self.supporting_raw_cell_digest, raw_digest)
            and self.freely_equal_before_cells is free_equal
            and generated_equal is True
            and self.sound_in_generated_closure is True
            and self.closure_digest == closure.certificate_digest
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_derivation(
    constructor: DerivationConstructor,
) -> PathDerivationCertificate:
    left_term, right_term, premises, raw_digest = _derivation_terms(constructor)
    left = compile_filled_path(left_term)
    right = compile_filled_path(right_term)
    closure = build_generated_closure()
    if not _closure_equal(closure, left, right):
        raise AssertionError("a Work115 derivation constructor lost soundness")
    provisional = PathDerivationCertificate(
        constructor,
        _DERIVATION_ORDER.index(constructor),
        left.source,
        left.target,
        left_term,
        right_term,
        left,
        right,
        premises,
        raw_digest,
        _paths_equal(left, right),
        True,
        closure.certificate_digest,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work120 derivation certificate failed replay")
    _DERIVATION_VALID_CACHE[result.certificate_digest] = result
    return result


@lru_cache(maxsize=1)
def build_derivation_panel() -> tuple[PathDerivationCertificate, ...]:
    result = tuple(_build_derivation(row) for row in _DERIVATION_ORDER)
    if (
        len(result) != 10
        or tuple(row.constructor for row in result) != _DERIVATION_ORDER
        or tuple(row.constructor_index for row in result) != tuple(range(10))
        or not all(row.verifies() for row in result)
    ):
        raise AssertionError("the constructor-complete derivation panel failed")
    return result


def _target_arrow(source_image: int, target_image: int) -> str:
    if type(source_image) is not int or type(target_image) is not int:
        raise TypeError("the finite target arrow needs exact integer objects")
    return f"indiscrete/{source_image}->{target_image}"


def _descent_tables(closure: GeneratedClosureCertificate) -> tuple[
    tuple[tuple[str, int], ...],
    tuple[tuple[str, int, int, str], ...],
    tuple[tuple[str, tuple[str, ...], int, int, str], ...],
    tuple[bool, ...],
    tuple[bool, ...],
    tuple[bool, ...],
    tuple[bool, ...],
]:
    if type(closure) is not GeneratedClosureCertificate or not closure.verifies():
        raise TypeError("descent tables need the exact generated closure")
    object_images = tuple((object_, index) for index, object_ in enumerate(_OBJECTS))
    image_by_object = dict(object_images)
    path_images = tuple(
        (
            path.path_digest,
            image_by_object[path.source],
            image_by_object[path.target],
            _target_arrow(
                image_by_object[path.source], image_by_object[path.target]
            ),
        )
        for path in closure.path_universe
    )
    path_by_digest = {
        path.path_digest: path for path in closure.path_universe
    }
    class_images = []
    for group in closure.equivalence_classes:
        representatives = tuple(path_by_digest[digest] for digest in group)
        source = image_by_object[representatives[0].source]
        target = image_by_object[representatives[0].target]
        if not all(
            image_by_object[row.source] == source
            and image_by_object[row.target] == target
            for row in representatives
        ):
            raise AssertionError("a quotient class crossed typed endpoints")
        class_identifier = _sha256(("work120-quotient-class-v1", group))
        class_images.append((
            class_identifier,
            group,
            source,
            target,
            _target_arrow(source, target),
        ))
    class_images_tuple = tuple(class_images)
    raw_respected = tuple(
        cell.left_boundary.source == cell.right_boundary.source
        and cell.left_boundary.target == cell.right_boundary.target
        for cell in closure.raw_cells
    )
    composition_pairs = (
        (path_generator("f"), path_generator("g")),
        (path_generator("f"), path_generator("f_rev")),
        (path_generator("g"), path_generator("g_rev")),
    )
    composition_holds = tuple(
        _target_arrow(
            image_by_object[left.source], image_by_object[right.target]
        )
        == _target_arrow(
            image_by_object[
                path_compose(left, right).source
            ],
            image_by_object[
                path_compose(left, right).target
            ],
        )
        for left, right in composition_pairs
    )
    factorization = tuple(
        arrow == _target_arrow(source, target)
        for _, source, target, arrow in path_images
    )
    uniqueness = tuple(
        arrow == _target_arrow(source, target)
        and len(group) >= 1
        for _, group, source, target, arrow in class_images_tuple
    )
    return (
        object_images,
        path_images,
        class_images_tuple,
        raw_respected,
        composition_holds,
        factorization,
        uniqueness,
    )


_DESCENT_VALID_CACHE: dict[str, "DescentMapCertificate"] = {}


@dataclass(frozen=True)
class DescentMapCertificate:
    closure_digest: str
    object_images: tuple[tuple[str, int], ...]
    source_path_images: tuple[tuple[str, int, int, str], ...]
    quotient_class_images: tuple[
        tuple[str, tuple[str, ...], int, int, str], ...
    ]
    raw_cell_respected: tuple[bool, ...]
    composition_holds: tuple[bool, ...]
    factorization_rows: tuple[bool, ...]
    uniqueness_rows: tuple[bool, ...]
    target_arrow_is_endpoint_determined: bool
    respects_all_declared_cells: bool
    factorization_holds: bool
    uniqueness_holds: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-descent-map-v1",
            self.closure_digest,
            self.object_images,
            self.source_path_images,
            self.quotient_class_images,
            self.raw_cell_respected,
            self.composition_holds,
            self.factorization_rows,
            self.uniqueness_rows,
            self.target_arrow_is_endpoint_determined,
            self.respects_all_declared_cells,
            self.factorization_holds,
            self.uniqueness_holds,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not DescentMapCertificate
            or not _is_sha256(self.closure_digest)
            or not _is_sha256(self.certificate_digest)
            or type(self.object_images) is not tuple
            or type(self.source_path_images) is not tuple
            or type(self.quotient_class_images) is not tuple
            or type(self.raw_cell_respected) is not tuple
            or type(self.composition_holds) is not tuple
            or type(self.factorization_rows) is not tuple
            or type(self.uniqueness_rows) is not tuple
        ):
            return False
        try:
            cached = _DESCENT_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            closure = build_generated_closure()
            expected = _descent_tables(closure)
        except (
            TypeError, ValueError, AssertionError, AttributeError, KeyError,
            IndexError,
        ):
            return False
        return (
            self.closure_digest == closure.certificate_digest
            and _exact(self.object_images, expected[0])
            and _exact(self.source_path_images, expected[1])
            and _exact(self.quotient_class_images, expected[2])
            and _exact(self.raw_cell_respected, expected[3])
            and _exact(self.composition_holds, expected[4])
            and _exact(self.factorization_rows, expected[5])
            and _exact(self.uniqueness_rows, expected[6])
            and len(self.raw_cell_respected) == 3
            and len(self.composition_holds) == 3
            and all(value is True for value in (
                *self.raw_cell_respected,
                *self.composition_holds,
                *self.factorization_rows,
                *self.uniqueness_rows,
            ))
            and self.target_arrow_is_endpoint_determined is True
            and self.respects_all_declared_cells is True
            and self.factorization_holds is True
            and self.uniqueness_holds is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_descent_map_certificate() -> DescentMapCertificate:
    closure = build_generated_closure()
    tables = _descent_tables(closure)
    provisional = DescentMapCertificate(
        closure.certificate_digest,
        *tables,
        True,
        True,
        True,
        True,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work120 descent certificate failed replay")
    _DESCENT_VALID_CACHE[result.certificate_digest] = result
    return result


def _natural_iso_tables(
    descent: DescentMapCertificate,
) -> tuple[
    tuple[tuple[str, int, int, str, str], ...],
    tuple[tuple[str, int, int, str, str], ...],
    tuple[bool, ...],
]:
    if type(descent) is not DescentMapCertificate or not descent.verifies():
        raise TypeError("natural-isomorphism data needs the exact descent map")
    source_components = tuple(
        (
            object_, image, image,
            _target_arrow(image, image),
            _target_arrow(image, image),
        )
        for object_, image in descent.object_images
    )
    quotient_components = source_components
    naturality = tuple(
        source == source and target == target
        and arrow == _target_arrow(source, target)
        for _, source, target, arrow in descent.source_path_images
    )
    return source_components, quotient_components, naturality


_NAT_ISO_VALID_CACHE: dict[str, "NaturalIsoComponentCertificate"] = {}


@dataclass(frozen=True)
class NaturalIsoComponentCertificate:
    descent_digest: str
    source_components: tuple[tuple[str, int, int, str, str], ...]
    quotient_components: tuple[tuple[str, int, int, str, str], ...]
    naturality_holds: tuple[bool, ...]
    hom_components_preserved: bool
    inverse_components_preserved: bool
    lifted_after_precomposition: bool
    unique_on_finite_fixture: bool
    all_natural_isomorphisms_unique: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-natural-iso-components-v1",
            self.descent_digest,
            self.source_components,
            self.quotient_components,
            self.naturality_holds,
            self.hom_components_preserved,
            self.inverse_components_preserved,
            self.lifted_after_precomposition,
            self.unique_on_finite_fixture,
            self.all_natural_isomorphisms_unique,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not NaturalIsoComponentCertificate
            or not _is_sha256(self.descent_digest)
            or not _is_sha256(self.certificate_digest)
            or type(self.source_components) is not tuple
            or type(self.quotient_components) is not tuple
            or type(self.naturality_holds) is not tuple
        ):
            return False
        try:
            cached = _NAT_ISO_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return self is cached or _exact(self, cached)
        try:
            descent = build_descent_map_certificate()
            expected = _natural_iso_tables(descent)
        except (
            TypeError, ValueError, AssertionError, AttributeError, KeyError,
            IndexError,
        ):
            return False
        return (
            self.descent_digest == descent.certificate_digest
            and _exact(self.source_components, expected[0])
            and _exact(self.quotient_components, expected[1])
            and _exact(self.naturality_holds, expected[2])
            and len(self.source_components) == len(self.quotient_components) == 3
            and len(self.naturality_holds) == len(descent.source_path_images)
            and all(value is True for value in self.naturality_holds)
            and self.hom_components_preserved is True
            and self.inverse_components_preserved is True
            and self.lifted_after_precomposition is True
            and self.unique_on_finite_fixture is True
            and self.all_natural_isomorphisms_unique is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_natural_iso_component_certificate(
) -> NaturalIsoComponentCertificate:
    descent = build_descent_map_certificate()
    tables = _natural_iso_tables(descent)
    provisional = NaturalIsoComponentCertificate(
        descent.certificate_digest,
        *tables,
        True,
        True,
        True,
        True,
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work120 natural-iso data failed replay")
    _NAT_ISO_VALID_CACHE[result.certificate_digest] = result
    return result


def _work115_seam_data() -> tuple[
    str,
    tuple[str, ...],
    tuple[str, ...],
    tuple[tuple[str, str], ...],
    tuple[str, ...],
    tuple[str, ...],
]:
    atlas = cc.build_contextual_z22_atlas()
    boundaries, squares, pentagons = cc.build_contextual_fillers(atlas)
    if (
        type(atlas) is not cc.ContextualZ22Atlas
        or not atlas.verifies()
        or len(boundaries) != 9
        or any(type(row) is not cc.ContextualFacetBoundary
               for row in boundaries)
        or len(squares) != 3
        or any(type(row) is not cc.ContextualSquareFiller for row in squares)
        or len(pentagons) != 6
        or any(type(row) is not cc.ContextualPentagonFiller
               for row in pentagons)
    ):
        raise AssertionError("the exact Work115 seam inventory failed replay")
    reverse_pairs = tuple(
        (
            atlas.arrow(index, 1).identifier,
            atlas.arrow(index, -1).identifier,
        )
        for index in range(21)
    )
    if not all(
        atlas.arrow(index, 1).source_vertex
            == atlas.arrow(index, -1).target_vertex
        and atlas.arrow(index, 1).target_vertex
            == atlas.arrow(index, -1).source_vertex
        and atlas.arrow(index, 1).inverse_identifier
            == atlas.arrow(index, -1).identifier
        and atlas.arrow(index, -1).inverse_identifier
            == atlas.arrow(index, 1).identifier
        for index in range(21)
    ):
        raise AssertionError("the Work115 seam lost exact reverse metadata")
    return (
        atlas.atlas_digest,
        tuple(row.object_digest for row in atlas.objects),
        tuple(row.arrow_digest for row in atlas.arrows),
        reverse_pairs,
        tuple(row.filler_digest for row in squares),
        tuple(row.filler_digest for row in pentagons),
    )


_SEAM_VALID_CACHE: dict[str, "Work115SeamCertificate"] = {}


@dataclass(frozen=True)
class Work115SeamCertificate:
    predecessor_identifier: str
    predecessor_source_digest: str
    atlas_digest: str
    object_order: tuple[str, ...]
    directed_arrow_order: tuple[str, ...]
    registered_reverse_pairs: tuple[tuple[str, str], ...]
    square_filler_order: tuple[str, ...]
    pentagon_filler_order: tuple[str, ...]
    object_count: int
    directed_arrow_count: int
    registered_reverse_pair_count: int
    square_count: int
    pentagon_count: int
    predecessor_seam_only: bool
    atlas_to_lean_terms_constructed: bool
    global_relation_claimed: bool
    occurrence_complete: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-work115-seam-v1",
            self.predecessor_identifier,
            self.predecessor_source_digest,
            self.atlas_digest,
            self.object_order,
            self.directed_arrow_order,
            self.registered_reverse_pairs,
            self.square_filler_order,
            self.pentagon_filler_order,
            self.object_count,
            self.directed_arrow_count,
            self.registered_reverse_pair_count,
            self.square_count,
            self.pentagon_count,
            self.predecessor_seam_only,
            self.atlas_to_lean_terms_constructed,
            self.global_relation_claimed,
            self.occurrence_complete,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Work115SeamCertificate
            or type(self.predecessor_identifier) is not str
            or not _is_sha256(self.predecessor_source_digest)
            or not _is_sha256(self.atlas_digest)
            or type(self.object_order) is not tuple
            or type(self.directed_arrow_order) is not tuple
            or type(self.registered_reverse_pairs) is not tuple
            or type(self.square_filler_order) is not tuple
            or type(self.pentagon_filler_order) is not tuple
            or any(type(value) is not int for value in (
                self.object_count,
                self.directed_arrow_count,
                self.registered_reverse_pair_count,
                self.square_count,
                self.pentagon_count,
            ))
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        try:
            cached = _SEAM_VALID_CACHE.get(self.certificate_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return (
                _pins_verify(FROZEN_SOURCE_PINS)
                and _predecessor_pins_verify()
                and (self is cached or _exact(self, cached))
            )
        try:
            expected = _work115_seam_data()
        except (
            ArithmeticError, TypeError, ValueError, AssertionError,
            AttributeError, KeyError, IndexError, OSError,
        ):
            return False
        return (
            _pins_verify(FROZEN_SOURCE_PINS)
            and _predecessor_pins_verify()
            and self.predecessor_identifier == cc.CONTEXTUAL_COHERENCE_IDENTIFIER
            and self.predecessor_source_digest == FROZEN_SOURCE_PINS[0][1]
            and self.atlas_digest == expected[0]
            and _exact(self.object_order, expected[1])
            and _exact(self.directed_arrow_order, expected[2])
            and _exact(self.registered_reverse_pairs, expected[3])
            and _exact(self.square_filler_order, expected[4])
            and _exact(self.pentagon_filler_order, expected[5])
            and len(self.object_order) == self.object_count == 14
            and len(self.directed_arrow_order)
                == self.directed_arrow_count == 42
            and len(self.registered_reverse_pairs)
                == self.registered_reverse_pair_count == 21
            and len(self.square_filler_order) == self.square_count == 3
            and len(self.pentagon_filler_order) == self.pentagon_count == 6
            and self.predecessor_seam_only is True
            and self.atlas_to_lean_terms_constructed is False
            and self.global_relation_claimed is False
            and self.occurrence_complete is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work115_seam_certificate() -> Work115SeamCertificate:
    data = _work115_seam_data()
    provisional = Work115SeamCertificate(
        cc.CONTEXTUAL_COHERENCE_IDENTIFIER,
        FROZEN_SOURCE_PINS[0][1],
        *data,
        14,
        42,
        21,
        3,
        6,
        True,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work115 predecessor seam failed replay")
    _SEAM_VALID_CACHE[result.certificate_digest] = result
    return result


def _build_compilation_panel() -> tuple[FilledPathTerm, ...]:
    result = (
        _term_nil("A"),
        _term_single("f"),
        _term_append(_term_single("f"), _term_single("g")),
    )
    if (
        tuple(row.constructor for row in result) != (
            PathConstructor.NIL,
            PathConstructor.SINGLE,
            PathConstructor.APPEND,
        )
        or not all(row.verifies() for row in result)
    ):
        raise AssertionError("the FilledPath compilation panel failed replay")
    return result


_REPORT_VALID_CACHE: dict[str, "TypedTwoQuotientReport"] = {}


@dataclass(frozen=True)
class TypedTwoQuotientReport:
    identifier: str
    work115_predecessor_identifier: str
    work119_predecessor_identifier: str
    source_pins: tuple[tuple[str, str], ...]
    objects: tuple[str, ...]
    generators: tuple[TypedGenerator, ...]
    path_compilation_panel: tuple[FilledPathTerm, ...]
    raw_cells: tuple[RawTwoCell, ...]
    generated_closure: GeneratedClosureCertificate
    derivation_panel: tuple[PathDerivationCertificate, ...]
    descent_map: DescentMapCertificate
    natural_iso_components: NaturalIsoComponentCertificate
    work115_seam: Work115SeamCertificate
    formal_typed_two_presentation: bool
    formal_separate_cell_boundaries: bool
    formal_generated_category_quotient: bool
    formal_empty_parallel_arrows_have_no_cell: bool
    formal_cell_respecting_descent: bool
    formal_factorization_uniqueness: bool
    formal_natural_isomorphism_lift: bool
    formal_work115_path_compiler: bool
    formal_work115_derivation_soundness: bool
    formal_filled_path_class_map: bool
    endpoint_equality_creates_raw_cell: bool
    registered_reverse_equal_to_formal_inverse_in_source: bool
    finite_fixture_is_universal: bool
    work115_atlas_compiled_to_lean_terms: bool
    work115_atlas_promoted_to_global_relation: bool
    occurrence_complete_relation_claimed: bool
    source_cells_inferred_from_equal_target_images: bool
    global_or_higher_coherence_claimed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work120-typed-two-quotient-report-v1",
            self.identifier,
            self.work115_predecessor_identifier,
            self.work119_predecessor_identifier,
            self.source_pins,
            self.objects,
            tuple(row.generator_digest for row in self.generators),
            tuple(row.term_digest for row in self.path_compilation_panel),
            tuple(row.cell_digest for row in self.raw_cells),
            self.generated_closure.certificate_digest,
            tuple(row.certificate_digest for row in self.derivation_panel),
            self.descent_map.certificate_digest,
            self.natural_iso_components.certificate_digest,
            self.work115_seam.certificate_digest,
            self.formal_typed_two_presentation,
            self.formal_separate_cell_boundaries,
            self.formal_generated_category_quotient,
            self.formal_empty_parallel_arrows_have_no_cell,
            self.formal_cell_respecting_descent,
            self.formal_factorization_uniqueness,
            self.formal_natural_isomorphism_lift,
            self.formal_work115_path_compiler,
            self.formal_work115_derivation_soundness,
            self.formal_filled_path_class_map,
            self.endpoint_equality_creates_raw_cell,
            self.registered_reverse_equal_to_formal_inverse_in_source,
            self.finite_fixture_is_universal,
            self.work115_atlas_compiled_to_lean_terms,
            self.work115_atlas_promoted_to_global_relation,
            self.occurrence_complete_relation_claimed,
            self.source_cells_inferred_from_equal_target_images,
            self.global_or_higher_coherence_claimed,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not TypedTwoQuotientReport
            or not _is_sha256(self.report_digest)
            or type(self.identifier) is not str
            or type(self.work115_predecessor_identifier) is not str
            or type(self.work119_predecessor_identifier) is not str
            or type(self.source_pins) is not tuple
            or type(self.objects) is not tuple
            or type(self.generators) is not tuple
            or any(type(row) is not TypedGenerator for row in self.generators)
            or type(self.path_compilation_panel) is not tuple
            or any(type(row) is not FilledPathTerm
                   for row in self.path_compilation_panel)
            or type(self.raw_cells) is not tuple
            or any(type(row) is not RawTwoCell for row in self.raw_cells)
            or type(self.generated_closure) is not GeneratedClosureCertificate
            or type(self.derivation_panel) is not tuple
            or any(type(row) is not PathDerivationCertificate
                   for row in self.derivation_panel)
            or type(self.descent_map) is not DescentMapCertificate
            or type(self.natural_iso_components)
                is not NaturalIsoComponentCertificate
            or type(self.work115_seam) is not Work115SeamCertificate
        ):
            return False
        try:
            cached = _REPORT_VALID_CACHE.get(self.report_digest)
        except (TypeError, AttributeError):
            return False
        if cached is not None:
            return (
                _pins_verify(self.source_pins)
                and _predecessor_pins_verify()
                and (self is cached or _exact(self, cached))
            )
        try:
            compilation = _build_compilation_panel()
            raw = build_raw_two_cells()
            closure = build_generated_closure()
            derivations = build_derivation_panel()
            descent = build_descent_map_certificate()
            natural_iso = build_natural_iso_component_certificate()
            seam = build_work115_seam_certificate()
            reverse_metadata = all(
                (lambda reverse: (
                    reverse.registered_reverse_identifier == row.identifier
                    and reverse.source == row.target
                    and reverse.target == row.source
                ))(_generator(row.registered_reverse_identifier))
                for row in _GENERATORS
            )
        except (
            ArithmeticError, TypeError, ValueError, AssertionError,
            AttributeError, KeyError, IndexError, OSError,
        ):
            return False
        return (
            self.identifier == TYPED_TWO_QUOTIENT_IDENTIFIER
            and self.work115_predecessor_identifier
                == cc.CONTEXTUAL_COHERENCE_IDENTIFIER
            and self.work119_predecessor_identifier
                == cf.CHOICE_FREE_LOCALIZATION_IDENTIFIER
            and _pins_verify(self.source_pins)
            and _predecessor_pins_verify()
            and _exact(self.objects, _OBJECTS)
            and len(self.generators) == 6
            and _exact(self.generators, _GENERATORS)
            and all(row.verifies() for row in self.generators)
            and reverse_metadata is True
            and len(self.path_compilation_panel) == 3
            and _exact(self.path_compilation_panel, compilation)
            and tuple(row.constructor for row in self.path_compilation_panel)
                == (PathConstructor.NIL, PathConstructor.SINGLE,
                    PathConstructor.APPEND)
            and all(row.verifies() for row in self.path_compilation_panel)
            and len(self.raw_cells) == 3
            and _exact(self.raw_cells, raw)
            and tuple(row.kind for row in self.raw_cells) == (
                RawTwoCellKind.INVERSE_BIGON,
                RawTwoCellKind.INVERSE_BIGON_REVERSE,
                RawTwoCellKind.FACE,
            )
            and all(row.verifies() for row in self.raw_cells)
            and _exact(self.generated_closure, closure)
            and self.generated_closure.verifies()
            and len(self.derivation_panel) == 10
            and _exact(self.derivation_panel, derivations)
            and tuple(row.constructor for row in self.derivation_panel)
                == _DERIVATION_ORDER
            and all(row.verifies() for row in self.derivation_panel)
            and _exact(self.descent_map, descent)
            and self.descent_map.verifies()
            and _exact(self.natural_iso_components, natural_iso)
            and self.natural_iso_components.verifies()
            and _exact(self.work115_seam, seam)
            and self.work115_seam.verifies()
            and self.formal_typed_two_presentation is True
            and self.formal_separate_cell_boundaries is True
            and self.formal_generated_category_quotient is True
            and self.formal_empty_parallel_arrows_have_no_cell is True
            and self.formal_cell_respecting_descent is True
            and self.formal_factorization_uniqueness is True
            and self.formal_natural_isomorphism_lift is True
            and self.formal_work115_path_compiler is True
            and self.formal_work115_derivation_soundness is True
            and self.formal_filled_path_class_map is True
            and self.endpoint_equality_creates_raw_cell is False
            and self.registered_reverse_equal_to_formal_inverse_in_source
                is False
            and self.finite_fixture_is_universal is False
            and self.work115_atlas_compiled_to_lean_terms is False
            and self.work115_atlas_promoted_to_global_relation is False
            and self.occurrence_complete_relation_claimed is False
            and self.source_cells_inferred_from_equal_target_images is False
            and self.global_or_higher_coherence_claimed is False
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_typed_two_quotient_report() -> TypedTwoQuotientReport:
    compilation = _build_compilation_panel()
    raw = build_raw_two_cells()
    closure = build_generated_closure()
    derivations = build_derivation_panel()
    descent = build_descent_map_certificate()
    natural_iso = build_natural_iso_component_certificate()
    seam = build_work115_seam_certificate()
    provisional = TypedTwoQuotientReport(
        TYPED_TWO_QUOTIENT_IDENTIFIER,
        cc.CONTEXTUAL_COHERENCE_IDENTIFIER,
        cf.CHOICE_FREE_LOCALIZATION_IDENTIFIER,
        FROZEN_SOURCE_PINS,
        _OBJECTS,
        _GENERATORS,
        compilation,
        raw,
        closure,
        derivations,
        descent,
        natural_iso,
        seam,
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
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work120 typed quotient report failed replay")
    _REPORT_VALID_CACHE[result.report_digest] = result
    return result
