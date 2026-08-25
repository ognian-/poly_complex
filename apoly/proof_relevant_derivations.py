"""Work 126: proof-relevant contextual derivations on the Work-125 panel.

The module deliberately classifies one frozen eight-law surface.  A step is
not accepted from its endpoints: its source law, simultaneous substitution,
direction, occurrence address, reconstructed one-hole context, and literal
replacement all replay.  Parallel paths remain distinct data.  The sole
comparison cell is an explicitly declared macro-expansion cell.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
from typing import Iterable

from . import equational_micro_atlas as ea


__all__ = [
    "Slot", "Direction", "ArtifactRole", "TermSubstitution",
    "ContextFrame", "RewriteStep", "DerivationPath",
    "NonderivabilityWitness", "ClassificationCell",
    "DerivationCatalogue", "ParallelFamily", "NamedPathMacro",
    "DeclaredComparisonCell", "CoherenceInventory",
    "BoundedOnlyObstruction", "BoundedObstructionCertificate",
    "Work126ProofRelevantReport", "subterm_at", "context_at",
    "build_derivation_catalogue", "build_coherence_inventory",
    "build_bounded_obstruction_certificate",
    "build_proof_relevant_derivation_report",
]


IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK125_COMMIT = "39780f95877c8fc0d53c07d99a10d3cd1e46834e"
WORK126_IDENTIFIER = "work126/proof-relevant-selected-panel/v1"
WORK126_LEAN_SOURCE_PATH = "env-lean/EnvLean/ProofRelevantDerivations.lean"
WORK126_LEAN_SOURCE_SHA256 = (
    "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4"
)

FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    (
        "work-125.md",
        "c188ac5cae5798881d8128e419432be73147551ef3bc470011d2d8b8426387db",
    ),
    (
        "apoly/equational_micro_atlas.py",
        "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046",
    ),
    (
        "env-lean/EnvLean/EquationalMicroAtlas.lean",
        "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e",
    ),
    (WORK126_LEAN_SOURCE_PATH, WORK126_LEAN_SOURCE_SHA256),
)

# Filled after the canonical builders are independently replayed.  The
# private assembler exists solely to calculate this release freeze once.
EXPECTED_SELECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "373050f79b8c6ffd92efba15bdc03952e2d17e69bfa1bf114ee6d76bb4f15293",
    "243f38c6bad1cc392c31c534442b49a4306b22f103fac0c527da79b5d651cb7a",
    "1ce990e309b5b1a0721d63e6052694e800758f99c9dee21654a318879af57c83",
)
EXPECTED_REPORT_DIGEST = (
    "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d"
)

VARIABLES = ("x", "y", "z", "w")
LAW_ORDER = ea.ETP_LAW_ORDER


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return [
            "enum", f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical payload: {type(value)!r}")


def _sha256(value: object) -> str:
    payload = json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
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
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    return bool(left == right)


def _fails_closed(check) -> bool:
    try:
        return check() is True
    except (
        AssertionError, AttributeError, IndexError, KeyError, OSError,
        TypeError, ValueError,
    ):
        return False


def _pins_verify() -> bool:
    try:
        return (
            _exact(FROZEN_SOURCE_PINS, (
                (
                    "work-125.md",
                    "c188ac5cae5798881d8128e419432be73147551ef3bc470011d2d8b8426387db",
                ),
                (
                    "apoly/equational_micro_atlas.py",
                    "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046",
                ),
                (
                    "env-lean/EnvLean/EquationalMicroAtlas.lean",
                    "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e",
                ),
                (
                    "env-lean/EnvLean/ProofRelevantDerivations.lean",
                    "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4",
                ),
            ))
            and all(
                type(row) is tuple and len(row) == 2
                and type(row[0]) is str and _is_sha256(row[1])
                and (_root() / row[0]).is_file()
                and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
                    == row[1]
                for row in FROZEN_SOURCE_PINS
            )
        )
    except OSError:
        return False


class Slot(str, Enum):
    LEFT = "left"
    RIGHT = "right"


class Direction(str, Enum):
    FORWARD = "forward"
    BACKWARD = "backward"


class ArtifactRole(str, Enum):
    SEMANTIC_OPERATION = "semantic-operation"
    REWRITE_PATH = "rewrite:1"
    COMPARISON_CELL = "rewrite:2"


def _term_ok(term: object) -> bool:
    return type(term) is ea.MagmaTerm and term.verifies()


def _v(name: str) -> ea.MagmaTerm:
    if type(name) is not str or name not in VARIABLES:
        raise ValueError("unknown Work-126 variable")
    return ea.MagmaTerm.var(name)


def _m(left: ea.MagmaTerm, right: ea.MagmaTerm) -> ea.MagmaTerm:
    return ea.MagmaTerm.mul(left, right)


X, Y, Z, W = (_v(name) for name in VARIABLES)


@dataclass(frozen=True, slots=True)
class TermSubstitution:
    bindings: tuple[tuple[str, ea.MagmaTerm], ...]

    def verifies(self) -> bool:
        return (
            type(self) is TermSubstitution
            and type(self.bindings) is tuple
            and len(self.bindings) == 4
            and tuple(name for name, _term in self.bindings) == VARIABLES
            and all(
                type(row) is tuple and len(row) == 2
                and type(row[0]) is str and _term_ok(row[1])
                for row in self.bindings
            )
        )

    def apply(self, term: ea.MagmaTerm) -> ea.MagmaTerm:
        if not self.verifies() or not _term_ok(term):
            raise TypeError("substitution needs exact valid data")
        mapping = dict(self.bindings)

        def visit(current: ea.MagmaTerm) -> ea.MagmaTerm:
            if current.variable is not None:
                return mapping[current.variable]
            return _m(visit(current.children[0]), visit(current.children[1]))

        return visit(term)


def _sub(
    x: ea.MagmaTerm, y: ea.MagmaTerm,
    z: ea.MagmaTerm | None = None, w: ea.MagmaTerm | None = None,
) -> TermSubstitution:
    z_term = x if z is None else z
    w_term = x if w is None else w
    result = TermSubstitution((("x", x), ("y", y), ("z", z_term), ("w", w_term)))
    if not result.verifies():
        raise AssertionError("invalid selected substitution")
    return result


@dataclass(frozen=True, slots=True)
class ContextFrame:
    slot: Slot
    sibling: ea.MagmaTerm

    def verifies(self) -> bool:
        return (
            type(self) is ContextFrame and type(self.slot) is Slot
            and _term_ok(self.sibling)
        )


def subterm_at(
    term: ea.MagmaTerm, address: tuple[Slot, ...]
) -> ea.MagmaTerm:
    if not _term_ok(term) or type(address) is not tuple or any(
        type(slot) is not Slot for slot in address
    ):
        raise TypeError("subterm lookup needs an exact term/address")
    current = term
    for slot in address:
        if current.variable is not None:
            raise ValueError("address leaves the term tree")
        current = current.children[0 if slot is Slot.LEFT else 1]
    return current


def context_at(
    term: ea.MagmaTerm, address: tuple[Slot, ...]
) -> tuple[ContextFrame, ...]:
    if not _term_ok(term) or type(address) is not tuple:
        raise TypeError("context lookup needs exact data")
    current = term
    rows: list[ContextFrame] = []
    for slot in address:
        if type(slot) is not Slot or current.variable is not None:
            raise ValueError("invalid context address")
        left, right = current.children
        rows.append(ContextFrame(
            slot, right if slot is Slot.LEFT else left
        ))
        current = left if slot is Slot.LEFT else right
    result = tuple(rows)
    if not all(row.verifies() for row in result):
        raise AssertionError("invalid reconstructed context")
    return result


def _fill_context(
    context: tuple[ContextFrame, ...], focus: ea.MagmaTerm
) -> ea.MagmaTerm:
    if type(context) is not tuple or not _term_ok(focus):
        raise TypeError("context filling needs exact data")
    current = focus
    for frame in reversed(context):
        if not frame.verifies():
            raise TypeError("invalid context frame")
        current = (
            _m(current, frame.sibling) if frame.slot is Slot.LEFT
            else _m(frame.sibling, current)
        )
    return current


def _law(identifier: str) -> ea.MagmaLaw:
    if type(identifier) is not str:
        raise TypeError("law identifier must be one exact string")
    return dict((law.identifier, law) for law in ea.curated_laws())[identifier]


@dataclass(frozen=True, slots=True)
class RewriteStep:
    law_identifier: str
    direction: Direction
    substitution: TermSubstitution
    address: tuple[Slot, ...]
    context: tuple[ContextFrame, ...]
    source: ea.MagmaTerm
    target: ea.MagmaTerm
    role: ArtifactRole
    digest: str

    def verifies(self) -> bool:
        def check() -> bool:
            law = _law(self.law_identifier)
            input_term = law.left if self.direction is Direction.FORWARD else law.right
            output_term = law.right if self.direction is Direction.FORWARD else law.left
            expected_focus = self.substitution.apply(input_term)
            expected_output = self.substitution.apply(output_term)
            return (
                type(self) is RewriteStep
                and type(self.law_identifier) is str
                and type(self.direction) is Direction
                and type(self.substitution) is TermSubstitution
                and self.substitution.verifies()
                and type(self.address) is tuple
                and all(type(slot) is Slot for slot in self.address)
                and type(self.context) is tuple
                and all(type(frame) is ContextFrame and frame.verifies()
                        for frame in self.context)
                and _term_ok(self.source) and _term_ok(self.target)
                and _exact(subterm_at(self.source, self.address), expected_focus)
                and _exact(context_at(self.source, self.address), self.context)
                and _exact(_fill_context(self.context, expected_output), self.target)
                and self.role is ArtifactRole.REWRITE_PATH
                and _is_sha256(self.digest)
                and self.digest == _sha256(replace(self, digest=""))
            )
        return _fails_closed(check)


def _step(
    law_identifier: str, direction: Direction,
    substitution: TermSubstitution, source: ea.MagmaTerm,
    address: tuple[Slot, ...] = (),
) -> RewriteStep:
    law = _law(law_identifier)
    output = law.right if direction is Direction.FORWARD else law.left
    context = context_at(source, address)
    provisional = RewriteStep(
        law_identifier, direction, substitution, address, context, source,
        _fill_context(context, substitution.apply(output)),
        ArtifactRole.REWRITE_PATH, "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid contextual rewrite step")
    return sealed


@dataclass(frozen=True, slots=True)
class DerivationPath:
    identifier: str
    source_law_identifier: str
    source: ea.MagmaTerm
    target: ea.MagmaTerm
    steps: tuple[RewriteStep, ...]
    role: ArtifactRole
    digest: str

    @property
    def address_trace(self) -> tuple[tuple[Slot, ...], ...]:
        return tuple(step.address for step in self.steps)

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is DerivationPath
            and type(self.identifier) is str
            and type(self.source_law_identifier) is str
            and self.source_law_identifier in LAW_ORDER
            and _term_ok(self.source) and _term_ok(self.target)
            and type(self.steps) is tuple and len(self.steps) > 0
            and all(
                type(step) is RewriteStep and step.verifies()
                and step.law_identifier == self.source_law_identifier
                for step in self.steps
            )
            and _exact(self.steps[0].source, self.source)
            and _exact(self.steps[-1].target, self.target)
            and all(
                _exact(left.target, right.source)
                for left, right in zip(self.steps, self.steps[1:])
            )
            and self.role is ArtifactRole.REWRITE_PATH
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
        ))


def _path(identifier: str, steps: Iterable[RewriteStep]) -> DerivationPath:
    rows = tuple(steps)
    if not rows:
        raise ValueError("selected derivations are nonempty")
    provisional = DerivationPath(
        identifier, rows[0].law_identifier, rows[0].source,
        rows[-1].target, rows, ArtifactRole.REWRITE_PATH, "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid selected derivation path")
    return sealed


def _reflexive_path(law_identifier: str) -> DerivationPath:
    law = _law(law_identifier)
    identity = _sub(X, Y, Z, W)
    return _path(
        f"derive/{law_identifier}/{law_identifier}",
        (_step(law_identifier, Direction.FORWARD, identity, law.left),),
    )


def _nonreflexive_paths() -> tuple[DerivationPath, ...]:
    rows: list[DerivationPath] = []

    rows.append(_path("derive/E3/E3722", (
        _step("E3", Direction.FORWARD, _sub(_m(X, Y), X), _m(X, Y)),
    )))
    rows.append(_path("derive/E4/E3", (
        _step("E4", Direction.FORWARD, _sub(X, X), X),
    )))
    rows.append(_path("derive/E4/E3722", (
        _step("E4", Direction.FORWARD,
              _sub(_m(X, Y), _m(X, Y)), _m(X, Y)),
    )))

    e4_left = _m(X, _m(Y, Z))
    e4_first = _step(
        "E4", Direction.BACKWARD, _sub(Y, Z), e4_left, (Slot.RIGHT,)
    )
    e4_second = _step(
        "E4", Direction.FORWARD, _sub(_m(X, Y), Z), e4_first.target
    )
    rows.append(_path("derive/E4/E4512/short", (e4_first, e4_second)))

    rows.append(_path("derive/E5/E3", (
        _step("E5", Direction.FORWARD, _sub(X, X), X),
    )))
    rows.append(_path("derive/E5/E3722", (
        _step("E5", Direction.FORWARD,
              _sub(_m(X, Y), _m(X, Y)), _m(X, Y)),
    )))
    e5_left = _m(X, _m(Y, Z))
    e5_first = _step(
        "E5", Direction.BACKWARD, _sub(_m(Y, Z), X), e5_left
    )
    e5_second = _step(
        "E5", Direction.BACKWARD, _sub(Z, Y), e5_first.target
    )
    e5_third = _step(
        "E5", Direction.FORWARD, _sub(Z, _m(X, Y)), e5_second.target
    )
    rows.append(_path(
        "derive/E5/E4512", (e5_first, e5_second, e5_third)
    ))

    rows.append(_path("derive/E46/E40", (
        _step("E46", Direction.FORWARD, _sub(X, X, Y, Y), _m(X, X)),
    )))
    rows.append(_path("derive/E46/E43", (
        _step("E46", Direction.FORWARD, _sub(X, Y, Y, X), _m(X, Y)),
    )))
    rows.append(_path("derive/E46/E3722", (
        _step("E46", Direction.FORWARD,
              _sub(X, Y, _m(X, Y), _m(X, Y)), _m(X, Y)),
    )))
    rows.append(_path("derive/E46/E4512/direct", (
        _step("E46", Direction.FORWARD,
              _sub(X, _m(Y, Z), _m(X, Y), Z), _m(X, _m(Y, Z))),
    )))
    return tuple(rows)


def _extra_paths() -> tuple[DerivationPath, ...]:
    left = _m(X, _m(Y, Z))
    first = _step("E4", Direction.BACKWARD, _sub(X, _m(Y, Z)), left)
    second = _step("E4", Direction.FORWARD, _sub(X, Y), first.target)
    third = _step("E4", Direction.FORWARD, _sub(_m(X, Y), Z), second.target)
    e4_long = _path("derive/E4/E4512/long", (first, second, third))

    h = _m(_m(X, Y), _m(Y, Z))
    k = _m(_m(Y, X), _m(Z, Y))
    to_h = _step(
        "E46", Direction.FORWARD,
        _sub(X, _m(Y, Z), _m(X, Y), _m(Y, Z)), left,
    )
    left_swap = _step(
        "E46", Direction.FORWARD, _sub(X, Y, Y, X), h,
        (Slot.LEFT,),
    )
    right_after_left = _step(
        "E46", Direction.FORWARD, _sub(Y, Z, Z, Y), left_swap.target,
        (Slot.RIGHT,),
    )
    to_target = _step(
        "E46", Direction.FORWARD,
        _sub(_m(Y, X), _m(Z, Y), _m(X, Y), Z), k,
    )
    left_first = _path(
        "derive/E46/E4512/peiffer-left-first",
        (to_h, left_swap, right_after_left, to_target),
    )

    right_swap = _step(
        "E46", Direction.FORWARD, _sub(Y, Z, Z, Y), h,
        (Slot.RIGHT,),
    )
    left_after_right = _step(
        "E46", Direction.FORWARD, _sub(X, Y, Y, X), right_swap.target,
        (Slot.LEFT,),
    )
    right_first = _path(
        "derive/E46/E4512/peiffer-right-first",
        (to_h, right_swap, left_after_right, to_target),
    )
    return (e4_long, left_first, right_first)


def _all_named_paths() -> tuple[DerivationPath, ...]:
    reflexive = tuple(_reflexive_path(identifier) for identifier in LAW_ORDER)
    return reflexive + _nonreflexive_paths() + _extra_paths()


def _canonical_path_map() -> dict[tuple[str, str], DerivationPath]:
    paths = _all_named_paths()
    result = {(identifier, identifier): paths[index]
              for index, identifier in enumerate(LAW_ORDER)}
    for path in paths[8:19]:
        bits = path.identifier.split("/")
        result[(bits[1], bits[2])] = path
    return result


@dataclass(frozen=True, slots=True)
class NonderivabilityWitness:
    source_identifier: str
    target_identifier: str
    countermodel: ea.MagmaCountermodel
    soundness_theorem: str
    scope: str
    digest: str

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is NonderivabilityWitness
            and type(self.source_identifier) is str
            and type(self.target_identifier) is str
            and type(self.countermodel) is ea.MagmaCountermodel
            and self.countermodel.verifies(
                _law(self.source_identifier), _law(self.target_identifier)
            )
            and self.soundness_theorem
                == "Path.sound -> derives_implies_unrestricted"
            and type(self.soundness_theorem) is str
            and self.scope == "selected-eight-law-source-equation-calculus"
            and type(self.scope) is str
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
        ))


def _negative_witnesses() -> tuple[NonderivabilityWitness, ...]:
    local = ea.build_local_atlas()
    rows = []
    for evidence in local.evidence:
        if evidence.bounded_local_holds:
            continue
        provisional = NonderivabilityWitness(
            evidence.source_identifier, evidence.target_identifier,
            evidence.countermodel,
            "Path.sound -> derives_implies_unrestricted",
            "selected-eight-law-source-equation-calculus", "",
        )
        sealed = replace(provisional, digest=_sha256(provisional))
        if not sealed.verifies():
            raise AssertionError("invalid negative derivability witness")
        rows.append(sealed)
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ClassificationCell:
    source_identifier: str
    target_identifier: str
    general_edge: bool
    derives: bool
    path_digest: str | None
    witness_digest: str | None

    def verifies(
        self, expected: bool, path: DerivationPath | None,
        witness: NonderivabilityWitness | None,
    ) -> bool:
        return (
            type(self) is ClassificationCell
            and type(self.source_identifier) is str
            and type(self.target_identifier) is str
            and type(self.general_edge) is bool
            and self.general_edge is expected
            and type(self.derives) is bool and self.derives is expected
            and _exact(self.path_digest, None if path is None else path.digest)
            and _exact(
                self.witness_digest, None if witness is None else witness.digest
            )
        )


@dataclass(frozen=True, slots=True)
class DerivationCatalogue:
    identifier: str
    law_order: tuple[str, ...]
    paths: tuple[DerivationPath, ...]
    classification: tuple[ClassificationCell, ...]
    negative_witnesses: tuple[NonderivabilityWitness, ...]
    canonical_positive_paths: int
    named_paths: int
    primitive_step_occurrences: int
    positive_cells: int
    negative_cells: int
    digest: str

    def verifies(self) -> bool:
        def check() -> bool:
            expected_paths = _all_named_paths()
            path_map = _canonical_path_map()
            witnesses = _negative_witnesses()
            witness_map = {
                (row.source_identifier, row.target_identifier): row
                for row in witnesses
            }
            matrix = ea.build_local_atlas().official_general_matrix
            expected_cells = tuple(
                ClassificationCell(
                    source, target, matrix[i][j], matrix[i][j],
                    path_map[(source, target)].digest if matrix[i][j] else None,
                    None if matrix[i][j]
                    else witness_map[(source, target)].digest,
                )
                for i, source in enumerate(LAW_ORDER)
                for j, target in enumerate(LAW_ORDER)
            )
            return (
                type(self) is DerivationCatalogue
                and type(self.identifier) is str
                and self.identifier == "work126/derivation-catalogue/8x8/v1"
                and _exact(self.law_order, LAW_ORDER)
                and _exact(self.paths, expected_paths)
                and _exact(self.classification, expected_cells)
                and _exact(self.negative_witnesses, witnesses)
                and self.canonical_positive_paths == 19
                and type(self.canonical_positive_paths) is int
                and self.named_paths == 22 and type(self.named_paths) is int
                and self.primitive_step_occurrences == 33
                and type(self.primitive_step_occurrences) is int
                and self.positive_cells == 19 and type(self.positive_cells) is int
                and self.negative_cells == 45 and type(self.negative_cells) is int
                and sum(len(path.steps) for path in self.paths) == 33
                and _is_sha256(self.digest)
                and self.digest == _sha256(replace(self, digest=""))
                and _pins_verify()
            )
        return _fails_closed(check)


def build_derivation_catalogue() -> DerivationCatalogue:
    paths = _all_named_paths()
    path_map = _canonical_path_map()
    witnesses = _negative_witnesses()
    witness_map = {
        (row.source_identifier, row.target_identifier): row
        for row in witnesses
    }
    matrix = ea.build_local_atlas().official_general_matrix
    cells = tuple(
        ClassificationCell(
            source, target, matrix[i][j], matrix[i][j],
            path_map[(source, target)].digest if matrix[i][j] else None,
            None if matrix[i][j] else witness_map[(source, target)].digest,
        )
        for i, source in enumerate(LAW_ORDER)
        for j, target in enumerate(LAW_ORDER)
    )
    provisional = DerivationCatalogue(
        "work126/derivation-catalogue/8x8/v1", LAW_ORDER, paths, cells,
        witnesses, 19, 22, 33, 19, 45, "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid Work-126 derivation catalogue")
    return sealed


@dataclass(frozen=True, slots=True)
class ParallelFamily:
    identifier: str
    path_digests: tuple[str, ...]
    lengths: tuple[int, ...]
    address_traces: tuple[tuple[tuple[Slot, ...], ...], ...]
    exhaustive: bool

    def verifies(self, paths: tuple[DerivationPath, ...]) -> bool:
        return (
            type(self) is ParallelFamily
            and type(self.identifier) is str
            and _exact(self.path_digests, tuple(path.digest for path in paths))
            and _exact(self.lengths, tuple(len(path.steps) for path in paths))
            and _exact(
                self.address_traces, tuple(path.address_trace for path in paths)
            )
            and all(_exact(path.source, paths[0].source) for path in paths)
            and all(_exact(path.target, paths[0].target) for path in paths)
            and self.exhaustive is False
        )


@dataclass(frozen=True, slots=True)
class NamedPathMacro:
    identifier: str
    expansion_path_digest: str
    primitive_equation: bool
    role: ArtifactRole
    digest: str

    def verifies(self, expansion: DerivationPath) -> bool:
        return (
            type(self) is NamedPathMacro
            and type(self.identifier) is str
            and self.identifier == "macro/E4/associativity-short"
            and self.expansion_path_digest == expansion.digest
            and type(self.expansion_path_digest) is str
            and self.primitive_equation is False
            and self.role is ArtifactRole.REWRITE_PATH
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
        )


@dataclass(frozen=True, slots=True)
class DeclaredComparisonCell:
    identifier: str
    declaration_identifier: str
    macro_digest: str
    expansion_path_digest: str
    inferred_from_parallel_endpoints: bool
    role: ArtifactRole
    digest: str

    def verifies(
        self, macro: NamedPathMacro, expansion: DerivationPath
    ) -> bool:
        return (
            type(self) is DeclaredComparisonCell
            and type(self.identifier) is str
            and self.identifier == "cell/macro-E4-assoc/definition-expansion"
            and self.declaration_identifier
                == "declared-definition-expansion/E4-assoc-short/v1"
            and type(self.declaration_identifier) is str
            and self.macro_digest == macro.digest
            and type(self.macro_digest) is str
            and self.expansion_path_digest == expansion.digest
            and type(self.expansion_path_digest) is str
            and self.inferred_from_parallel_endpoints is False
            and self.role is ArtifactRole.COMPARISON_CELL
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
        )


@dataclass(frozen=True, slots=True)
class CoherenceInventory:
    identifier: str
    parallel_families: tuple[ParallelFamily, ...]
    macro: NamedPathMacro
    declared_cells: tuple[DeclaredComparisonCell, ...]
    endpoint_cell_factory_exists: bool
    digest: str

    def verifies(self, catalogue: DerivationCatalogue) -> bool:
        def check() -> bool:
            paths = {path.identifier: path for path in catalogue.paths}
            e4 = (
                paths["derive/E4/E4512/short"],
                paths["derive/E4/E4512/long"],
            )
            e46 = (
                paths["derive/E46/E4512/direct"],
                paths["derive/E46/E4512/peiffer-left-first"],
                paths["derive/E46/E4512/peiffer-right-first"],
            )
            return (
                type(self) is CoherenceInventory
                and type(self.identifier) is str
                and self.identifier == "work126/coherence-inventory/v1"
                and type(self.parallel_families) is tuple
                and len(self.parallel_families) == 2
                and self.parallel_families[0].identifier
                    == "parallel/E4/E4512/short-long"
                and self.parallel_families[0].verifies(e4)
                and self.parallel_families[0].lengths == (2, 3)
                and self.parallel_families[1].identifier
                    == "parallel/E46/E4512/direct-peiffer"
                and self.parallel_families[1].verifies(e46)
                and self.parallel_families[1].lengths == (1, 4, 4)
                and e46[1].address_trace
                    == ((), (Slot.LEFT,), (Slot.RIGHT,), ())
                and e46[2].address_trace
                    == ((), (Slot.RIGHT,), (Slot.LEFT,), ())
                and self.macro.verifies(e4[0])
                and type(self.declared_cells) is tuple
                and len(self.declared_cells) == 1
                and self.declared_cells[0].verifies(self.macro, e4[0])
                and self.endpoint_cell_factory_exists is False
                and _is_sha256(self.digest)
                and self.digest == _sha256(replace(self, digest=""))
            )
        return _fails_closed(check)


def build_coherence_inventory(
    catalogue: DerivationCatalogue | None = None,
) -> CoherenceInventory:
    if catalogue is None:
        catalogue = build_derivation_catalogue()
    if type(catalogue) is not DerivationCatalogue or not catalogue.verifies():
        raise TypeError("coherence inventory needs the selected catalogue")
    paths = {path.identifier: path for path in catalogue.paths}
    e4 = (paths["derive/E4/E4512/short"], paths["derive/E4/E4512/long"])
    e46 = (
        paths["derive/E46/E4512/direct"],
        paths["derive/E46/E4512/peiffer-left-first"],
        paths["derive/E46/E4512/peiffer-right-first"],
    )
    families = (
        ParallelFamily(
            "parallel/E4/E4512/short-long",
            tuple(path.digest for path in e4), tuple(len(path.steps) for path in e4),
            tuple(path.address_trace for path in e4), False,
        ),
        ParallelFamily(
            "parallel/E46/E4512/direct-peiffer",
            tuple(path.digest for path in e46),
            tuple(len(path.steps) for path in e46),
            tuple(path.address_trace for path in e46), False,
        ),
    )
    macro_provisional = NamedPathMacro(
        "macro/E4/associativity-short", e4[0].digest, False,
        ArtifactRole.REWRITE_PATH, "",
    )
    macro = replace(macro_provisional, digest=_sha256(macro_provisional))
    cell_provisional = DeclaredComparisonCell(
        "cell/macro-E4-assoc/definition-expansion",
        "declared-definition-expansion/E4-assoc-short/v1",
        macro.digest, e4[0].digest, False, ArtifactRole.COMPARISON_CELL, "",
    )
    cell = replace(cell_provisional, digest=_sha256(cell_provisional))
    provisional = CoherenceInventory(
        "work126/coherence-inventory/v1", families, macro, (cell,), False, "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies(catalogue):
        raise AssertionError("invalid Work-126 coherence inventory")
    return sealed


@dataclass(frozen=True, slots=True)
class BoundedOnlyObstruction:
    source_identifier: str
    target_identifier: str
    magma: ea.MagmaTable
    failing_valuation: tuple[int, ...]
    left_value: int
    right_value: int
    scope: str
    verdict: str
    compatible_lower_tower_completions: int

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is BoundedOnlyObstruction
            and type(self.source_identifier) is str
            and type(self.target_identifier) is str
            and type(self.magma) is ea.MagmaTable and self.magma.verifies()
            and ea.law_satisfied(self.magma, _law(self.source_identifier))
            and _exact(
                (self.failing_valuation, self.left_value, self.right_value),
                ea.first_law_failure(self.magma, _law(self.target_identifier)),
            )
            and self.scope == "bounded-nondegenerate-tower-1-2-3"
            and type(self.scope) is str
            and self.verdict == "bounded-tower-only"
            and type(self.verdict) is str
            and type(self.compatible_lower_tower_completions) is int
            and self.compatible_lower_tower_completions == sum(
                1 for tower in ea.enumerate_nondegenerate_towers_123()
                if tower.lower == self.magma
            ) == 0
        ))


@dataclass(frozen=True, slots=True)
class BoundedObstructionCertificate:
    identifier: str
    controls: tuple[BoundedOnlyObstruction, ...]
    distinct_tables: int
    controls_count: int
    digest: str

    def verifies(self) -> bool:
        xor = ea.MagmaTable(2, (0, 1, 1, 0))
        nor = ea.MagmaTable(2, (1, 0, 0, 0))
        expected = (
            BoundedOnlyObstruction(
                "E43", "E3722", xor, (0, 1), 1, 0,
                "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
            ),
            BoundedOnlyObstruction(
                "E43", "E4512", nor, (0, 0, 1), 1, 0,
                "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
            ),
            BoundedOnlyObstruction(
                "E4512", "E3722", xor, (0, 1), 1, 0,
                "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
            ),
        )
        return _fails_closed(lambda: (
            type(self) is BoundedObstructionCertificate
            and type(self.identifier) is str
            and self.identifier == "work126/bounded-only-obstructions/v1"
            and _exact(self.controls, expected)
            and all(control.verifies() for control in self.controls)
            and self.distinct_tables == 2 and type(self.distinct_tables) is int
            and self.controls_count == 3 and type(self.controls_count) is int
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _pins_verify()
        ))


def build_bounded_obstruction_certificate() -> BoundedObstructionCertificate:
    xor = ea.MagmaTable(2, (0, 1, 1, 0))
    nor = ea.MagmaTable(2, (1, 0, 0, 0))
    controls = (
        BoundedOnlyObstruction(
            "E43", "E3722", xor, (0, 1), 1, 0,
            "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
        ),
        BoundedOnlyObstruction(
            "E43", "E4512", nor, (0, 0, 1), 1, 0,
            "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
        ),
        BoundedOnlyObstruction(
            "E4512", "E3722", xor, (0, 1), 1, 0,
            "bounded-nondegenerate-tower-1-2-3", "bounded-tower-only", 0,
        ),
    )
    provisional = BoundedObstructionCertificate(
        "work126/bounded-only-obstructions/v1", controls, 2, 3, "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid bounded obstruction certificate")
    return sealed


@dataclass(frozen=True, slots=True)
class Work126ProofRelevantReport:
    identifier: str
    immutable_campaign_root: str
    predecessor_commit: str
    catalogue: DerivationCatalogue
    coherence: CoherenceInventory
    bounded_obstructions: BoundedObstructionCertificate
    selected_child_digests: tuple[str, ...]
    roles: tuple[ArtifactRole, ...]
    lean_source_path: str
    lean_source_sha256: str
    retained_nonclaims: tuple[str, ...]
    digest: str

    def verifies(self) -> bool:
        children = (
            self.catalogue.digest, self.coherence.digest,
            self.bounded_obstructions.digest,
        )
        return _fails_closed(lambda: (
            type(self) is Work126ProofRelevantReport
            and type(self.identifier) is str
            and self.identifier == WORK126_IDENTIFIER
            and type(self.immutable_campaign_root) is str
            and self.immutable_campaign_root == IMMUTABLE_CAMPAIGN_ROOT
            and type(self.predecessor_commit) is str
            and self.predecessor_commit == WORK125_COMMIT
            and type(self.catalogue) is DerivationCatalogue
            and self.catalogue.verifies()
            and type(self.coherence) is CoherenceInventory
            and self.coherence.verifies(self.catalogue)
            and type(self.bounded_obstructions) is BoundedObstructionCertificate
            and self.bounded_obstructions.verifies()
            and _exact(self.selected_child_digests, children)
            and _exact(
                self.selected_child_digests, EXPECTED_SELECTED_CHILD_DIGESTS
            )
            and _exact(self.roles, (
                ArtifactRole.SEMANTIC_OPERATION,
                ArtifactRole.REWRITE_PATH,
                ArtifactRole.COMPARISON_CELL,
            ))
            and type(self.lean_source_path) is str
            and self.lean_source_path == WORK126_LEAN_SOURCE_PATH
            and type(self.lean_source_sha256) is str
            and self.lean_source_sha256 == WORK126_LEAN_SOURCE_SHA256
            and _exact(self.retained_nonclaims, (
                "selected-panel completeness is not global equational completeness",
                "parallel paths are not equal and do not manufacture fillers",
                "the macro cell is not a new primitive equation",
                "bounded tower effects are not source-law derivations",
                "rewrite rank is not geometric or chain-linearization rank",
                "no Work92, Work120, or Work123 object is identified directly",
                "no EML compiler, rank repair, geometry, Phi theorem, or Work97 reconnection",
            ))
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and self.digest == EXPECTED_REPORT_DIGEST
            and _pins_verify()
        ))


def _assemble_report() -> Work126ProofRelevantReport:
    catalogue = build_derivation_catalogue()
    coherence = build_coherence_inventory(catalogue)
    obstructions = build_bounded_obstruction_certificate()
    provisional = Work126ProofRelevantReport(
        WORK126_IDENTIFIER, IMMUTABLE_CAMPAIGN_ROOT, WORK125_COMMIT,
        catalogue, coherence, obstructions,
        (catalogue.digest, coherence.digest, obstructions.digest),
        (
            ArtifactRole.SEMANTIC_OPERATION,
            ArtifactRole.REWRITE_PATH,
            ArtifactRole.COMPARISON_CELL,
        ),
        WORK126_LEAN_SOURCE_PATH, WORK126_LEAN_SOURCE_SHA256,
        (
            "selected-panel completeness is not global equational completeness",
            "parallel paths are not equal and do not manufacture fillers",
            "the macro cell is not a new primitive equation",
            "bounded tower effects are not source-law derivations",
            "rewrite rank is not geometric or chain-linearization rank",
            "no Work92, Work120, or Work123 object is identified directly",
            "no EML compiler, rank repair, geometry, Phi theorem, or Work97 reconnection",
        ),
        "",
    )
    return replace(provisional, digest=_sha256(provisional))


def build_proof_relevant_derivation_report() -> Work126ProofRelevantReport:
    report = _assemble_report()
    if not report.verifies():
        raise AssertionError("invalid Work-126 proof-relevant report")
    return report
