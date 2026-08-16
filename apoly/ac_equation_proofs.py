"""Proof-producing polygraph modulo for the four-rule AC fragment.

This Work-92 module is intentionally distinct from the legacy endpoint object
in :mod:`apoly.ac_rewrite`.  The latter keeps a symmetric ``StepAC`` relation
on AC classes.  Here every object is a raw binary term and every equation or
rewrite edge retains its occurrence address, substitution, context, and proof
path.  A modulo step is literally an ``E^top ; R ; E^top`` decomposition and
also carries a checked bridge back to one legacy endpoint step.

The displayed orientation of commutativity is not convergent: swapped
substitution instances give a symbolic two-cycle.  We therefore expose an
``E^top`` canonicalization compiler but do not call it oriented-E
normalization, and no convergence, coherence, FDT, or finite-Tietze theorem is
claimed.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
import itertools
import ast
from pathlib import Path
import re
from typing import Iterable, Mapping, Sequence

from . import ac_completion as legacy_completion
from . import ac_rewrite as legacy
from . import coherence_modulo as legacy_coherence


FROZEN_AC_REWRITE_SHA256 = (
    "b4704932b045192be735ddd8cda8c64a1d523a89fa7f3ca828b0d2e4e17b1553"
)
FROZEN_AC_COMPLETION_SHA256 = (
    "e9be2df09c4904b4fb1773932a21f2d7dbc1956739d33f5a5297ae5965ed9e60"
)
FROZEN_COHERENCE_MODULO_SHA256 = (
    "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5"
)


def _sha256(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _module_sha256(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("a pinned legacy module has no Python source")
    return hashlib.sha256(Path(source).read_bytes()).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _require_term(term: object, noun: str = "term") -> legacy.Term:
    if type(term) not in (
        legacy.Var, legacy.Zero, legacy.One, legacy.Add, legacy.Mul,
    ):
        raise TypeError(f"{noun} must be one exact raw Work-51 term")
    return term


def raw_substitute(
    term: legacy.Term,
    substitution: Mapping[str, legacy.Term],
) -> legacy.Term:
    """Capture-free simultaneous substitution without AC normalization."""

    _require_term(term)
    if type(substitution) is not dict:
        substitution = dict(substitution)
    if any(type(name) is not str or not name for name in substitution):
        raise TypeError("raw substitution domains are nonempty exact strings")
    for name, value in substitution.items():
        _require_term(value, f"raw substitution value for {name}")

    def visit(current: legacy.Term) -> legacy.Term:
        if isinstance(current, legacy.Var) and current.name in substitution:
            # This is simultaneous metavariable substitution.  A variable in
            # a range is object syntax and is not chased through the domain.
            return substitution[current.name]
        if isinstance(current, (legacy.Var, legacy.Zero, legacy.One)):
            return current
        constructor = legacy.Add if isinstance(current, legacy.Add) else legacy.Mul
        return constructor(visit(current.left), visit(current.right))

    return visit(term)


@dataclass(frozen=True, slots=True)
class RawSubstitution:
    bindings: tuple[tuple[str, legacy.Term], ...]

    def __post_init__(self) -> None:
        if type(self.bindings) is not tuple:
            raise TypeError("raw substitution bindings form one exact tuple")
        names = []
        for row in self.bindings:
            if type(row) is not tuple or len(row) != 2:
                raise TypeError("each raw substitution row is a name/term pair")
            name, term = row
            if type(name) is not str or not name:
                raise TypeError("raw substitution names are nonempty exact strings")
            _require_term(term, f"binding for {name}")
            names.append(name)
        if tuple(sorted(names)) != tuple(names) or len(names) != len(set(names)):
            raise ValueError("raw substitution domains are sorted and unique")

    @property
    def mapping(self) -> dict[str, legacy.Term]:
        return dict(self.bindings)

    def apply(self, term: legacy.Term) -> legacy.Term:
        return raw_substitute(term, self.mapping)

    @classmethod
    def from_mapping(cls, mapping: Mapping[str, legacy.Term]) -> "RawSubstitution":
        return cls(tuple(sorted(mapping.items())))


class AddressSlot(str, Enum):
    LEFT = "left"
    RIGHT = "right"


@dataclass(frozen=True, slots=True)
class OccurrenceAddress:
    slots: tuple[AddressSlot, ...] = ()

    def __post_init__(self) -> None:
        if type(self.slots) is not tuple or any(
            type(slot) is not AddressSlot for slot in self.slots
        ):
            raise TypeError("an occurrence address is an exact tuple of typed slots")

    def child(self, slot: AddressSlot) -> "OccurrenceAddress":
        if type(slot) is not AddressSlot:
            raise TypeError("an occurrence child needs one exact slot")
        return OccurrenceAddress(self.slots + (slot,))


ROOT_ADDRESS = OccurrenceAddress()


def subterm_at(term: legacy.Term, address: OccurrenceAddress) -> legacy.Term:
    _require_term(term)
    if type(address) is not OccurrenceAddress:
        raise TypeError("subterm lookup needs one OccurrenceAddress")
    current = term
    for slot in address.slots:
        if not isinstance(current, (legacy.Add, legacy.Mul)):
            raise ValueError("occurrence address leaves the raw term tree")
        current = current.left if slot is AddressSlot.LEFT else current.right
    return current


def replace_at(
    term: legacy.Term,
    address: OccurrenceAddress,
    replacement: legacy.Term,
) -> legacy.Term:
    _require_term(term)
    _require_term(replacement, "occurrence replacement")
    if type(address) is not OccurrenceAddress:
        raise TypeError("raw replacement needs one OccurrenceAddress")

    def visit(current: legacy.Term, slots: tuple[AddressSlot, ...]) -> legacy.Term:
        if not slots:
            return replacement
        if not isinstance(current, (legacy.Add, legacy.Mul)):
            raise ValueError("occurrence address leaves the raw term tree")
        constructor = legacy.Add if isinstance(current, legacy.Add) else legacy.Mul
        if slots[0] is AddressSlot.LEFT:
            return constructor(visit(current.left, slots[1:]), current.right)
        return constructor(current.left, visit(current.right, slots[1:]))

    return visit(term, address.slots)


class ContextFrameKind(str, Enum):
    ADD_LEFT = "add-left"
    ADD_RIGHT = "add-right"
    MUL_LEFT = "mul-left"
    MUL_RIGHT = "mul-right"


@dataclass(frozen=True, slots=True)
class ContextFrame:
    kind: ContextFrameKind
    sibling: legacy.Term

    def __post_init__(self) -> None:
        if type(self.kind) is not ContextFrameKind:
            raise TypeError("context frames have one exact typed constructor slot")
        _require_term(self.sibling, "context sibling")

    def fill(self, term: legacy.Term) -> legacy.Term:
        _require_term(term)
        if self.kind is ContextFrameKind.ADD_LEFT:
            return legacy.Add(term, self.sibling)
        if self.kind is ContextFrameKind.ADD_RIGHT:
            return legacy.Add(self.sibling, term)
        if self.kind is ContextFrameKind.MUL_LEFT:
            return legacy.Mul(term, self.sibling)
        return legacy.Mul(self.sibling, term)

    @property
    def hole_slot(self) -> AddressSlot:
        return (
            AddressSlot.LEFT
            if self.kind in (ContextFrameKind.ADD_LEFT, ContextFrameKind.MUL_LEFT)
            else AddressSlot.RIGHT
        )


@dataclass(frozen=True, slots=True)
class RawContext:
    """Frames are ordered from the focus out toward the root."""

    frames: tuple[ContextFrame, ...] = ()

    def __post_init__(self) -> None:
        if type(self.frames) is not tuple or any(
            type(frame) is not ContextFrame for frame in self.frames
        ):
            raise TypeError("a raw context is one exact tuple of typed frames")

    def fill(self, term: legacy.Term) -> legacy.Term:
        _require_term(term)
        current = term
        for frame in self.frames:
            current = frame.fill(current)
        return current

    @property
    def address(self) -> OccurrenceAddress:
        return OccurrenceAddress(tuple(
            frame.hole_slot for frame in reversed(self.frames)
        ))

    def outside(self, outer: "RawContext") -> "RawContext":
        if type(outer) is not RawContext:
            raise TypeError("context composition needs one RawContext")
        return RawContext(self.frames + outer.frames)


EMPTY_CONTEXT = RawContext()


def context_at(term: legacy.Term, address: OccurrenceAddress) -> RawContext:
    """Extract the exact one-hole context at a raw occurrence address."""

    _require_term(term)
    if type(address) is not OccurrenceAddress:
        raise TypeError("context extraction needs one OccurrenceAddress")
    current = term
    outer_to_inner: list[ContextFrame] = []
    for slot in address.slots:
        if not isinstance(current, (legacy.Add, legacy.Mul)):
            raise ValueError("occurrence address leaves the raw term tree")
        if isinstance(current, legacy.Add):
            kind = (ContextFrameKind.ADD_LEFT if slot is AddressSlot.LEFT
                    else ContextFrameKind.ADD_RIGHT)
        else:
            kind = (ContextFrameKind.MUL_LEFT if slot is AddressSlot.LEFT
                    else ContextFrameKind.MUL_RIGHT)
        sibling = current.right if slot is AddressSlot.LEFT else current.left
        outer_to_inner.append(ContextFrame(kind, sibling))
        current = current.left if slot is AddressSlot.LEFT else current.right
    result = RawContext(tuple(reversed(outer_to_inner)))
    if result.fill(current) != term or result.address != address:
        raise AssertionError("raw context extraction failed literal replay")
    return result


@dataclass(frozen=True, slots=True)
class TermGrade:
    variables: int
    leaves: int
    constructors: int
    termination_weight: int


def term_grade(term: legacy.Term) -> TermGrade:
    _require_term(term)
    leaves, constructors = legacy.bidegree(term)
    return TermGrade(
        sum(legacy_completion.variable_counts(term).values()),
        leaves,
        constructors,
        legacy.termination_weight(term),
    )


class PrimaryRule(str, Enum):
    ADD_ZERO = "AZ"
    MUL_ONE = "MO"
    MUL_ZERO = "MZ"
    DISTRIBUTE = "D"


PRIMARY_TO_LEGACY = {
    PrimaryRule.ADD_ZERO: legacy.Rule.ADD_ZERO,
    PrimaryRule.MUL_ONE: legacy.Rule.MUL_ONE,
    PrimaryRule.MUL_ZERO: legacy.Rule.MUL_ZERO,
    PrimaryRule.DISTRIBUTE: legacy.Rule.DISTRIBUTE,
}


@dataclass(frozen=True, slots=True)
class RawRuleSchema:
    rule: PrimaryRule
    lhs: legacy.Term
    rhs: legacy.Term
    variables: tuple[str, ...]

    def verifies(self) -> bool:
        expected = {
            PrimaryRule.ADD_ZERO: legacy_completion.BASE_PATTERN_RULES[0],
            PrimaryRule.MUL_ONE: legacy_completion.BASE_PATTERN_RULES[1],
            PrimaryRule.MUL_ZERO: legacy_completion.BASE_PATTERN_RULES[2],
            PrimaryRule.DISTRIBUTE: legacy_completion.BASE_PATTERN_RULES[3],
        }[self.rule]
        return (
            self.lhs == expected.lhs and self.rhs == expected.rhs
            and self.variables == tuple(sorted(legacy_completion.variables(self.lhs)))
            and not (legacy_completion.variables(self.rhs)
                     - legacy_completion.variables(self.lhs))
        )


def _raw_rule_schemas() -> tuple[RawRuleSchema, ...]:
    return tuple(
        RawRuleSchema(rule, pattern.lhs, pattern.rhs,
                      tuple(sorted(legacy_completion.variables(pattern.lhs))))
        for rule, pattern in zip(PrimaryRule, legacy_completion.BASE_PATTERN_RULES)
    )


R_SCHEMAS = _raw_rule_schemas()


@dataclass(frozen=True, slots=True)
class RawRStep:
    schema: RawRuleSchema
    substitution: RawSubstitution
    context: RawContext
    address: OccurrenceAddress
    source: legacy.Term
    target: legacy.Term
    source_grade: TermGrade
    target_grade: TermGrade
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-R-step-v1", self.schema, self.substitution,
            self.context, self.address, legacy.term_key(self.source),
            legacy.term_key(self.target), self.source_grade, self.target_grade,
        )

    def verifies(self) -> bool:
        if (
            type(self.schema) is not RawRuleSchema or not self.schema.verifies()
            or type(self.substitution) is not RawSubstitution
            or tuple(name for name, _ in self.substitution.bindings)
            != self.schema.variables
            or type(self.context) is not RawContext
            or type(self.address) is not OccurrenceAddress
            or self.address != self.context.address
            or self.step_digest != _sha256(self.canonical_payload)
        ):
            return False
        root_source = self.substitution.apply(self.schema.lhs)
        root_target = self.substitution.apply(self.schema.rhs)
        return (
            self.source == self.context.fill(root_source)
            and self.target == self.context.fill(root_target)
            and subterm_at(self.source, self.address) == root_source
            and replace_at(self.source, self.address, root_target) == self.target
            and self.source_grade == term_grade(self.source)
            and self.target_grade == term_grade(self.target)
            and self.source_grade.termination_weight
            > self.target_grade.termination_weight
        )


def raw_r_step(
    schema: RawRuleSchema,
    substitution: RawSubstitution,
    context: RawContext = EMPTY_CONTEXT,
) -> RawRStep:
    if type(schema) is not RawRuleSchema or not schema.verifies():
        raise TypeError("raw R steps need one exact primary schema")
    if type(substitution) is not RawSubstitution:
        raise TypeError("raw R steps need one exact RawSubstitution")
    source = context.fill(substitution.apply(schema.lhs))
    target = context.fill(substitution.apply(schema.rhs))
    provisional = RawRStep(
        schema, substitution, context, context.address, source, target,
        term_grade(source), term_grade(target), "",
    )
    result = RawRStep(
        provisional.schema, provisional.substitution, provisional.context,
        provisional.address, provisional.source, provisional.target,
        provisional.source_grade, provisional.target_grade,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("raw primary step failed exact replay")
    return result


class EquationGenerator(str, Enum):
    ADD_ASSOC = "add-assoc-right"
    ADD_COMM = "add-comm"
    MUL_ASSOC = "mul-assoc-right"
    MUL_COMM = "mul-comm"


class EquationDirection(str, Enum):
    FORWARD = "forward"
    INVERSE = "inverse-in-Etop"


@dataclass(frozen=True, slots=True)
class EquationSchema:
    generator: EquationGenerator
    lhs: legacy.Term
    rhs: legacy.Term
    variables: tuple[str, ...]
    legacy_equation: str

    def verifies(self) -> bool:
        index = tuple(EquationGenerator).index(self.generator)
        expected = _equation_schemas_unchecked()[index]
        return self == expected


def _equation_schemas_unchecked() -> tuple[EquationSchema, ...]:
    a, b, c = legacy.Var("a"), legacy.Var("b"), legacy.Var("c")
    return (
        EquationSchema(EquationGenerator.ADD_ASSOC,
                       legacy.Add(legacy.Add(a, b), c),
                       legacy.Add(a, legacy.Add(b, c)),
                       ("a", "b", "c"), legacy.AC_EQUATIONS[0]),
        EquationSchema(EquationGenerator.ADD_COMM,
                       legacy.Add(a, b), legacy.Add(b, a),
                       ("a", "b"), legacy.AC_EQUATIONS[1]),
        EquationSchema(EquationGenerator.MUL_ASSOC,
                       legacy.Mul(legacy.Mul(a, b), c),
                       legacy.Mul(a, legacy.Mul(b, c)),
                       ("a", "b", "c"), legacy.AC_EQUATIONS[2]),
        EquationSchema(EquationGenerator.MUL_COMM,
                       legacy.Mul(a, b), legacy.Mul(b, a),
                       ("a", "b"), legacy.AC_EQUATIONS[3]),
    )


E_SCHEMAS = _equation_schemas_unchecked()


@dataclass(frozen=True, slots=True)
class RawEStep:
    schema: EquationSchema
    direction: EquationDirection
    substitution: RawSubstitution
    context: RawContext
    address: OccurrenceAddress
    source: legacy.Term
    target: legacy.Term
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-Etop-step-v1", self.schema.generator.value,
            self.direction.value, self.substitution, self.context, self.address,
            legacy.term_key(self.source), legacy.term_key(self.target),
        )

    def verifies(self) -> bool:
        if (
            type(self.schema) is not EquationSchema or not self.schema.verifies()
            or type(self.direction) is not EquationDirection
            or type(self.substitution) is not RawSubstitution
            or tuple(name for name, _ in self.substitution.bindings)
            != self.schema.variables
            or type(self.context) is not RawContext
            or self.address != self.context.address
            or self.step_digest != _sha256(self.canonical_payload)
        ):
            return False
        left = self.substitution.apply(self.schema.lhs)
        right = self.substitution.apply(self.schema.rhs)
        root_source, root_target = (
            (left, right) if self.direction is EquationDirection.FORWARD
            else (right, left)
        )
        return (
            self.source == self.context.fill(root_source)
            and self.target == self.context.fill(root_target)
            and subterm_at(self.source, self.address) == root_source
            and replace_at(self.source, self.address, root_target) == self.target
            and legacy.termination_weight(self.source)
            == legacy.termination_weight(self.target)
        )

    def inverse(self) -> "RawEStep":
        return raw_e_step(
            self.schema,
            (EquationDirection.INVERSE
             if self.direction is EquationDirection.FORWARD
             else EquationDirection.FORWARD),
            self.substitution,
            self.context,
        )


def raw_e_step(
    schema: EquationSchema,
    direction: EquationDirection,
    substitution: RawSubstitution,
    context: RawContext = EMPTY_CONTEXT,
) -> RawEStep:
    if type(schema) is not EquationSchema or not schema.verifies():
        raise TypeError("raw E steps need one exact equation schema")
    if type(direction) is not EquationDirection:
        raise TypeError("raw E steps need one exact direction")
    if type(substitution) is not RawSubstitution:
        raise TypeError("raw E steps need one exact RawSubstitution")
    left = substitution.apply(schema.lhs)
    right = substitution.apply(schema.rhs)
    root_source, root_target = (
        (left, right) if direction is EquationDirection.FORWARD
        else (right, left)
    )
    source, target = context.fill(root_source), context.fill(root_target)
    provisional = RawEStep(
        schema, direction, substitution, context, context.address,
        source, target, "",
    )
    result = RawEStep(
        provisional.schema, provisional.direction, provisional.substitution,
        provisional.context, provisional.address, provisional.source,
        provisional.target, _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("raw equation step failed exact replay")
    return result


@dataclass(frozen=True, slots=True)
class ETopPath:
    source: legacy.Term
    steps: tuple[RawEStep, ...]
    target: legacy.Term
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-Etop-path-v1", legacy.term_key(self.source),
            tuple(step.step_digest for step in self.steps),
            legacy.term_key(self.target),
        )

    def verifies(self) -> bool:
        return (
            all(type(step) is RawEStep and step.verifies() for step in self.steps)
            and (self.target == self.source if not self.steps else (
                self.steps[0].source == self.source
                and self.steps[-1].target == self.target
                and all(left.target == right.source
                        for left, right in zip(self.steps, self.steps[1:]))
            ))
            and legacy.ac_equivalent(self.source, self.target)
            and self.path_digest == _sha256(self.canonical_payload)
        )

    def inverse(self) -> "ETopPath":
        return e_top_path(self.target,
                          tuple(step.inverse() for step in reversed(self.steps)))


def e_top_path(source: legacy.Term, steps: tuple[RawEStep, ...]) -> ETopPath:
    _require_term(source)
    if type(steps) is not tuple:
        raise TypeError("an E^top path is one immutable step tuple")
    target = source if not steps else steps[-1].target
    provisional = ETopPath(source, steps, target, "")
    result = ETopPath(
        provisional.source, provisional.steps, provisional.target,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise ValueError("raw E^top steps do not compose")
    return result


def compose_e_paths(left: ETopPath, right: ETopPath) -> ETopPath:
    if type(left) is not ETopPath or type(right) is not ETopPath:
        raise TypeError("E^top composition needs two paths")
    if left.target != right.source:
        raise ValueError("E^top path endpoints do not compose literally")
    return e_top_path(left.source, left.steps + right.steps)


def _schema_for(constructor: type[legacy.Add] | type[legacy.Mul], assoc: bool) -> EquationSchema:
    if constructor is legacy.Add:
        return E_SCHEMAS[0 if assoc else 1]
    return E_SCHEMAS[2 if assoc else 3]


def _raw_operands(
    term: legacy.Term,
    constructor: type[legacy.Add] | type[legacy.Mul],
) -> tuple[legacy.Term, ...]:
    if isinstance(term, constructor):
        return (_raw_operands(term.left, constructor)
                + _raw_operands(term.right, constructor))
    return (term,)


def _step_at(
    whole: legacy.Term,
    address: OccurrenceAddress,
    schema: EquationSchema,
    direction: EquationDirection,
    bindings: Mapping[str, legacy.Term],
) -> RawEStep:
    context = context_at(whole, address)
    step = raw_e_step(schema, direction,
                      RawSubstitution.from_mapping(bindings), context)
    if step.source != whole:
        raise ValueError("equation occurrence does not match the displayed source")
    return step


def _normalize_e_steps(term: legacy.Term) -> tuple[RawEStep, ...]:
    """Compile a literal E^top path to the legacy AC canonical representative."""

    current = term
    out: list[RawEStep] = []

    def take(step: RawEStep) -> None:
        nonlocal current
        if step.source != current:
            raise AssertionError("E compiler emitted a disconnected step")
        out.append(step)
        current = step.target

    def normalize_at(address: OccurrenceAddress) -> None:
        nonlocal current
        focus = subterm_at(current, address)
        if not isinstance(focus, (legacy.Add, legacy.Mul)):
            return
        normalize_at(address.child(AddressSlot.LEFT))
        normalize_at(address.child(AddressSlot.RIGHT))
        reassociate_at(address)
        sort_at(address)

    def reassociate_at(address: OccurrenceAddress) -> None:
        nonlocal current
        focus = subterm_at(current, address)
        if not isinstance(focus, (legacy.Add, legacy.Mul)):
            return
        constructor = legacy.Add if isinstance(focus, legacy.Add) else legacy.Mul
        if isinstance(focus.left, constructor):
            step = _step_at(
                current, address, _schema_for(constructor, True),
                EquationDirection.FORWARD,
                {"a": focus.left.left, "b": focus.left.right,
                 "c": focus.right},
            )
            take(step)
            reassociate_at(address.child(AddressSlot.RIGHT))

    def swap_adjacent_at(address: OccurrenceAddress, index: int) -> None:
        nonlocal current
        suffix_address = OccurrenceAddress(
            address.slots + (AddressSlot.RIGHT,) * index
        )
        suffix = subterm_at(current, suffix_address)
        if not isinstance(suffix, (legacy.Add, legacy.Mul)):
            raise AssertionError("adjacent swap left the AC suffix")
        constructor = legacy.Add if isinstance(suffix, legacy.Add) else legacy.Mul
        if isinstance(suffix.right, constructor):
            a, b, tail = suffix.left, suffix.right.left, suffix.right.right
            take(_step_at(
                current, suffix_address, _schema_for(constructor, True),
                EquationDirection.INVERSE, {"a": a, "b": b, "c": tail},
            ))
            left_address = suffix_address.child(AddressSlot.LEFT)
            take(_step_at(
                current, left_address, _schema_for(constructor, False),
                EquationDirection.FORWARD, {"a": a, "b": b},
            ))
            take(_step_at(
                current, suffix_address, _schema_for(constructor, True),
                EquationDirection.FORWARD, {"a": b, "b": a, "c": tail},
            ))
        else:
            take(_step_at(
                current, suffix_address, _schema_for(constructor, False),
                EquationDirection.FORWARD,
                {"a": suffix.left, "b": suffix.right},
            ))

    def sort_at(address: OccurrenceAddress) -> None:
        nonlocal current
        while True:
            focus = subterm_at(current, address)
            if not isinstance(focus, (legacy.Add, legacy.Mul)):
                return
            constructor = legacy.Add if isinstance(focus, legacy.Add) else legacy.Mul
            operands = _raw_operands(focus, constructor)
            inversion = next(
                (index for index in range(len(operands) - 1)
                 if legacy.term_key(operands[index])
                 > legacy.term_key(operands[index + 1])),
                None,
            )
            if inversion is None:
                return
            swap_adjacent_at(address, inversion)

    normalize_at(ROOT_ADDRESS)
    if current != legacy.ac_normalize(term):
        raise AssertionError("E^top compiler missed the canonical AC representative")
    return tuple(out)


@lru_cache(maxsize=None)
def e_normalization_path(term: legacy.Term) -> ETopPath:
    """Canonicalization in the *groupoidal closure* E^top, not oriented E."""

    _require_term(term)
    result = e_top_path(term, _normalize_e_steps(term))
    if result.target != legacy.ac_normalize(term):
        raise AssertionError("E^top normalization has the wrong endpoint")
    return result


@lru_cache(maxsize=None)
def compile_equality(left: legacy.Term, right: legacy.Term) -> ETopPath:
    _require_term(left, "left equation endpoint")
    _require_term(right, "right equation endpoint")
    if not legacy.ac_equivalent(left, right):
        raise ValueError("E^top compiler accepts exactly legacy AC equality")
    left_path = e_normalization_path(left)
    right_path = e_normalization_path(right)
    return compose_e_paths(left_path, right_path.inverse())


@dataclass(frozen=True, slots=True)
class LegacyStepBridge:
    legacy_step: legacy.Reduction
    raw_source: legacy.Term
    raw_target: legacy.Term
    bridge_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-legacy-StepAC-bridge-v1", self.legacy_step,
            legacy.term_key(self.raw_source), legacy.term_key(self.raw_target),
        )

    def verifies(self) -> bool:
        return (
            type(self.legacy_step) is legacy.Reduction
            and self.legacy_step in legacy.one_step_reductions(
                self.legacy_step.source
            )
            and legacy.ac_equivalent(self.raw_source, self.legacy_step.source)
            and legacy.ac_equivalent(self.raw_target, self.legacy_step.target)
            and self.legacy_step.weight_drop > 0
            and self.bridge_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class ModuloStep:
    """One explicit ``E^top ; R ; E^top`` edge in ``S``."""

    source: legacy.Term
    pre_equations: ETopPath
    primary: RawRStep
    post_equations: ETopPath
    target: legacy.Term
    legacy_bridge: LegacyStepBridge
    inclusion_kind: str
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-explicit-S-step-v1", legacy.term_key(self.source),
            self.pre_equations.path_digest, self.primary.step_digest,
            self.post_equations.path_digest, legacy.term_key(self.target),
            self.legacy_bridge.bridge_digest, self.inclusion_kind,
        )

    def verifies(self) -> bool:
        return (
            type(self.pre_equations) is ETopPath
            and self.pre_equations.verifies()
            and type(self.primary) is RawRStep and self.primary.verifies()
            and type(self.post_equations) is ETopPath
            and self.post_equations.verifies()
            and self.source == self.pre_equations.source
            and self.pre_equations.target == self.primary.source
            and self.primary.target == self.post_equations.source
            and self.post_equations.target == self.target
            and type(self.legacy_bridge) is LegacyStepBridge
            and self.legacy_bridge.verifies()
            and self.legacy_bridge.raw_source == self.source
            and self.legacy_bridge.raw_target == self.target
            and PRIMARY_TO_LEGACY[self.primary.schema.rule]
            is self.legacy_bridge.legacy_step.rule
            and legacy.ac_equivalent(self.source, self.primary.source)
            and legacy.ac_equivalent(self.target, self.primary.target)
            and legacy.termination_weight(self.source)
            > legacy.termination_weight(self.target)
            and self.inclusion_kind in (
                "R-in-S-empty-E", "proper-E-R-E-conjugate",
            )
            and self.inclusion_kind == (
                "R-in-S-empty-E"
                if not self.pre_equations.steps and not self.post_equations.steps
                else "proper-E-R-E-conjugate"
            )
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _raw_compose(
    constructor: type[legacy.Add] | type[legacy.Mul],
    terms: Iterable[legacy.Term],
) -> legacy.Term:
    values = tuple(terms)
    if not values:
        raise ValueError("raw AC composition needs a nonempty operand family")
    result = values[-1]
    for value in reversed(values[:-1]):
        result = constructor(value, result)
    return result


def _outer_ac_context(
    constructor: type[legacy.Add] | type[legacy.Mul],
    siblings: tuple[legacy.Term, ...],
) -> RawContext:
    if not siblings:
        return EMPTY_CONTEXT
    sibling = _raw_compose(constructor, siblings)
    kind = (ContextFrameKind.ADD_LEFT if constructor is legacy.Add
            else ContextFrameKind.MUL_LEFT)
    return RawContext((ContextFrame(kind, sibling),))


def _schema_for_primary(rule: legacy.Rule) -> RawRuleSchema:
    matches = tuple(schema for schema in R_SCHEMAS
                    if PRIMARY_TO_LEGACY[schema.rule] is rule)
    if len(matches) != 1:
        raise ValueError("legacy step names no unique primary schema")
    return matches[0]


def _tuple_from_witness(value: str) -> tuple[int, ...]:
    parsed = ast.literal_eval(value)
    if type(parsed) is int:
        parsed = (parsed,)
    if type(parsed) is not tuple or any(type(item) is not int for item in parsed):
        raise ValueError("legacy matcher witness contains no exact index tuple")
    return parsed


@lru_cache(maxsize=None)
def _expose_legacy_reduction(reduction: legacy.Reduction) -> RawRStep:
    """Construct one raw primary occurrence represented by a legacy matcher."""

    if type(reduction) is not legacy.Reduction:
        raise TypeError("legacy lifting needs one exact Reduction")
    source = legacy.ac_normalize(reduction.source)
    if source != reduction.source:
        raise ValueError("legacy matcher sources must use their AC representative")
    witness = reduction.witness

    recursive = re.fullmatch(r"(add|mul)\[(\d+)\]/(.+)", witness)
    if recursive:
        constructor = legacy.Add if recursive.group(1) == "add" else legacy.Mul
        slot = int(recursive.group(2))
        inner_witness = recursive.group(3)
        operands = legacy.ac_operands(source, constructor)
        if slot >= len(operands):
            raise ValueError("legacy recursive matcher slot left the operand family")
        candidates = tuple(
            row for row in legacy.one_step_reductions(operands[slot])
            if row.rule is reduction.rule and row.witness == inner_witness
        )
        if len(candidates) != 1:
            raise ValueError("legacy recursive matcher did not select one inner step")
        inner = _expose_legacy_reduction(candidates[0])
        siblings = operands[:slot] + operands[slot + 1:]
        outer = _outer_ac_context(constructor, siblings)
        result = raw_r_step(
            inner.schema, inner.substitution, inner.context.outside(outer)
        )
    elif reduction.rule is legacy.Rule.ADD_ZERO:
        match = re.fullmatch(r"add-zero\[(\d+)\]", witness)
        if not match:
            raise ValueError("unrecognized add-zero matcher witness")
        operands = legacy.ac_operands(source, legacy.Add)
        slot = int(match.group(1))
        if slot >= len(operands) or operands[slot] != legacy.ZERO:
            raise ValueError("add-zero witness names no literal zero operand")
        x = _raw_compose(legacy.Add, operands[:slot] + operands[slot + 1:])
        result = raw_r_step(
            _schema_for_primary(reduction.rule),
            RawSubstitution.from_mapping({"x": x}),
        )
    elif reduction.rule is legacy.Rule.MUL_ONE:
        match = re.fullmatch(r"mul-one\[(\d+)\]", witness)
        if not match:
            raise ValueError("unrecognized mul-one matcher witness")
        operands = legacy.ac_operands(source, legacy.Mul)
        slot = int(match.group(1))
        if slot >= len(operands) or operands[slot] != legacy.ONE:
            raise ValueError("mul-one witness names no literal unit operand")
        x = _raw_compose(legacy.Mul, operands[:slot] + operands[slot + 1:])
        result = raw_r_step(
            _schema_for_primary(reduction.rule),
            RawSubstitution.from_mapping({"x": x}),
        )
    elif reduction.rule is legacy.Rule.MUL_ZERO:
        match = re.fullmatch(r"mul-zero\[(\d+);x=(.+)\]", witness)
        if not match:
            raise ValueError("unrecognized mul-zero matcher witness")
        operands = legacy.ac_operands(source, legacy.Mul)
        zero_slot = int(match.group(1))
        selected = _tuple_from_witness(match.group(2))
        if zero_slot >= len(operands) or operands[zero_slot] != legacy.ZERO:
            raise ValueError("mul-zero witness names no literal zero operand")
        x = _raw_compose(legacy.Mul, (operands[index] for index in selected))
        excluded = {zero_slot, *selected}
        outer_terms = tuple(
            operand for index, operand in enumerate(operands)
            if index not in excluded
        )
        result = raw_r_step(
            _schema_for_primary(reduction.rule),
            RawSubstitution.from_mapping({"x": x}),
            _outer_ac_context(legacy.Mul, outer_terms),
        )
    else:
        match = re.fullmatch(
            r"distribute\[factor=(\d+);x=(.+);split=(.+)\|(.+)\]", witness
        )
        if not match:
            raise ValueError("unrecognized distributivity matcher witness")
        operands = legacy.ac_operands(source, legacy.Mul)
        factor_slot = int(match.group(1))
        selected = _tuple_from_witness(match.group(2))
        left_indices = _tuple_from_witness(match.group(3))
        right_indices = _tuple_from_witness(match.group(4))
        if factor_slot >= len(operands) or not isinstance(
            operands[factor_slot], legacy.Add
        ):
            raise ValueError("distribute witness names no additive factor")
        summands = legacy.ac_operands(operands[factor_slot], legacy.Add)
        x = _raw_compose(legacy.Mul, (operands[index] for index in selected))
        y = _raw_compose(legacy.Add, (summands[index] for index in left_indices))
        z = _raw_compose(legacy.Add, (summands[index] for index in right_indices))
        excluded = {factor_slot, *selected}
        outer_terms = tuple(
            operand for index, operand in enumerate(operands)
            if index not in excluded
        )
        result = raw_r_step(
            _schema_for_primary(reduction.rule),
            RawSubstitution.from_mapping({"x": x, "y": y, "z": z}),
            _outer_ac_context(legacy.Mul, outer_terms),
        )

    if (
        not legacy.ac_equivalent(result.source, reduction.source)
        or not legacy.ac_equivalent(result.target, reduction.target)
    ):
        raise AssertionError("raw primary exposure changed a legacy endpoint class")
    return result


@lru_cache(maxsize=None)
def lift_legacy_step(reduction: legacy.Reduction) -> ModuloStep:
    if type(reduction) is not legacy.Reduction:
        raise TypeError("S lifting needs one exact legacy StepAC witness")
    if reduction not in legacy.one_step_reductions(reduction.source):
        raise ValueError("legacy bridge step is not in the exact endpoint relation")
    primary = _expose_legacy_reduction(reduction)
    pre = compile_equality(reduction.source, primary.source)
    post = compile_equality(primary.target, reduction.target)
    bridge_provisional = LegacyStepBridge(
        reduction, reduction.source, reduction.target, ""
    )
    bridge = LegacyStepBridge(
        bridge_provisional.legacy_step, bridge_provisional.raw_source,
        bridge_provisional.raw_target,
        _sha256(bridge_provisional.canonical_payload),
    )
    provisional = ModuloStep(
        reduction.source, pre, primary, post, reduction.target, bridge,
        ("R-in-S-empty-E" if not pre.steps and not post.steps
         else "proper-E-R-E-conjugate"),
        "",
    )
    result = ModuloStep(
        provisional.source, provisional.pre_equations, provisional.primary,
        provisional.post_equations, provisional.target,
        provisional.legacy_bridge, provisional.inclusion_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("legacy StepAC lift failed its E-R-E replay")
    return result


def modulo_step(
    pre_equations: ETopPath,
    primary: RawRStep,
    post_equations: ETopPath,
) -> ModuloStep:
    """Build an arbitrary checked E-R-E edge and its legacy StepAC bridge."""

    if (
        type(pre_equations) is not ETopPath or not pre_equations.verifies()
        or type(primary) is not RawRStep or not primary.verifies()
        or type(post_equations) is not ETopPath or not post_equations.verifies()
        or pre_equations.target != primary.source
        or primary.target != post_equations.source
    ):
        raise ValueError("an S edge needs one literally composable E-R-E decomposition")
    source, target = pre_equations.source, post_equations.target
    legacy_source = legacy.ac_normalize(source)
    candidates = tuple(
        row for row in legacy.one_step_reductions(legacy_source)
        if row.rule is PRIMARY_TO_LEGACY[primary.schema.rule]
        and legacy.ac_equivalent(row.target, target)
    )
    if not candidates:
        raise ValueError("raw E-R-E edge has no legacy StepAC bridge")
    chosen = min(candidates, key=lambda row: (row.witness, legacy.term_key(row.target)))
    bridge_provisional = LegacyStepBridge(chosen, source, target, "")
    bridge = LegacyStepBridge(
        bridge_provisional.legacy_step, bridge_provisional.raw_source,
        bridge_provisional.raw_target,
        _sha256(bridge_provisional.canonical_payload),
    )
    provisional = ModuloStep(
        source, pre_equations, primary, post_equations, target, bridge,
        ("R-in-S-empty-E" if not pre_equations.steps
         and not post_equations.steps else "proper-E-R-E-conjugate"),
        "",
    )
    result = ModuloStep(
        provisional.source, provisional.pre_equations, provisional.primary,
        provisional.post_equations, provisional.target,
        provisional.legacy_bridge, provisional.inclusion_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("arbitrary E-R-E modulo step failed replay")
    return result


def primary_in_s(primary: RawRStep) -> ModuloStep:
    """The literal inclusion R subset S with identity equation paths."""

    if type(primary) is not RawRStep or not primary.verifies():
        raise TypeError("R-in-S inclusion needs one exact RawRStep")
    return modulo_step(
        e_top_path(primary.source, ()), primary,
        e_top_path(primary.target, ()),
    )


@dataclass(frozen=True, slots=True)
class HorizontalSPath:
    source: legacy.Term
    steps: tuple[ModuloStep, ...]
    target: legacy.Term
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-horizontal-S-path-v1", legacy.term_key(self.source),
            tuple(step.step_digest for step in self.steps),
            legacy.term_key(self.target),
        )

    def verifies(self) -> bool:
        return (
            all(type(step) is ModuloStep and step.verifies()
                for step in self.steps)
            and (self.target == self.source if not self.steps else (
                self.steps[0].source == self.source
                and self.steps[-1].target == self.target
                and all(left.target == right.source
                        for left, right in zip(self.steps, self.steps[1:]))
            ))
            and self.path_digest == _sha256(self.canonical_payload)
        )


def horizontal_s_path(
    source: legacy.Term,
    steps: tuple[ModuloStep, ...],
) -> HorizontalSPath:
    _require_term(source)
    if type(steps) is not tuple:
        raise TypeError("a horizontal S path is one immutable tuple")
    target = source if not steps else steps[-1].target
    provisional = HorizontalSPath(source, steps, target, "")
    result = HorizontalSPath(
        provisional.source, provisional.steps, provisional.target,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise ValueError("horizontal S path steps do not compose")
    return result


def compose_s_paths(left: HorizontalSPath, right: HorizontalSPath) -> HorizontalSPath:
    if type(left) is not HorizontalSPath or type(right) is not HorizontalSPath:
        raise TypeError("horizontal path composition needs two S paths")
    if left.target != right.source:
        raise ValueError("horizontal S paths do not compose literally")
    return horizontal_s_path(left.source, left.steps + right.steps)


@lru_cache(maxsize=None)
def lift_legacy_path(
    source: legacy.Term,
    reductions: tuple[legacy.Reduction, ...],
) -> HorizontalSPath:
    _require_term(source)
    if type(reductions) is not tuple:
        raise TypeError("legacy path lifting needs one immutable reduction tuple")
    return horizontal_s_path(source, tuple(lift_legacy_step(row) for row in reductions))


@dataclass(frozen=True, slots=True)
class SymbolicTerminationCertificate:
    weight_definition: tuple[str, ...]
    root_drop_formulas: tuple[tuple[PrimaryRule, str, int], ...]
    minimum_term_weight: int
    context_induction: tuple[str, ...]
    all_raw_substitutions: bool
    all_raw_contexts: bool
    all_s_steps: bool
    ground_only: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-symbolic-S-termination-v1", self.weight_definition,
            self.root_drop_formulas, self.minimum_term_weight,
            self.context_induction, self.all_raw_substitutions,
            self.all_raw_contexts, self.all_s_steps, self.ground_only,
        )

    def verifies(self) -> bool:
        return (
            self.weight_definition == (
                "W(var)=W(0)=W(1)=2",
                "W(add(a,b))=W(a)+W(b)+1",
                "W(mul(a,b))=W(a)*W(b)",
            )
            and self.root_drop_formulas == (
                (PrimaryRule.ADD_ZERO, "3", 3),
                (PrimaryRule.MUL_ONE, "W(x)", 2),
                (PrimaryRule.MUL_ZERO, "2*W(x)-2", 2),
                (PrimaryRule.DISTRIBUTE, "W(x)-1", 1),
            )
            and self.minimum_term_weight == 2
            and self.context_induction == (
                "hole preserves drop d",
                "ADD-left and ADD-right preserve drop d",
                "MUL-left and MUL-right scale d by sibling weight >= 2",
                "E^top preserves W exactly, so E-R-E has the primary R drop",
            )
            and type(self.all_raw_substitutions) is bool
            and self.all_raw_substitutions is True
            and type(self.all_raw_contexts) is bool
            and self.all_raw_contexts is True
            and type(self.all_s_steps) is bool and self.all_s_steps is True
            and type(self.ground_only) is bool and self.ground_only is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )

    def verifies_step(self, step: ModuloStep) -> bool:
        return (
            self.verifies() and type(step) is ModuloStep and step.verifies()
            and all(legacy.termination_weight(row.source)
                    == legacy.termination_weight(row.target)
                    for row in (step.pre_equations.steps
                                + step.post_equations.steps))
            and legacy.termination_weight(step.source)
            > legacy.termination_weight(step.target)
        )


@lru_cache(maxsize=1)
def symbolic_termination_certificate() -> SymbolicTerminationCertificate:
    provisional = SymbolicTerminationCertificate(
        (
            "W(var)=W(0)=W(1)=2",
            "W(add(a,b))=W(a)+W(b)+1",
            "W(mul(a,b))=W(a)*W(b)",
        ),
        (
            (PrimaryRule.ADD_ZERO, "3", 3),
            (PrimaryRule.MUL_ONE, "W(x)", 2),
            (PrimaryRule.MUL_ZERO, "2*W(x)-2", 2),
            (PrimaryRule.DISTRIBUTE, "W(x)-1", 1),
        ),
        2,
        (
            "hole preserves drop d",
            "ADD-left and ADD-right preserve drop d",
            "MUL-left and MUL-right scale d by sibling weight >= 2",
            "E^top preserves W exactly, so E-R-E has the primary R drop",
        ),
        True, True, True, False, "",
    )
    result = SymbolicTerminationCertificate(
        provisional.weight_definition, provisional.root_drop_formulas,
        provisional.minimum_term_weight, provisional.context_induction,
        provisional.all_raw_substitutions, provisional.all_raw_contexts,
        provisional.all_s_steps, provisional.ground_only,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("symbolic termination certificate failed replay")
    return result


class ResourceCellKind(str, Enum):
    COPY = "copy"
    ERASE = "erase"
    SWAP = "swap"


@dataclass(frozen=True, slots=True)
class ResourceCell:
    identifier: str
    kind: ResourceCellKind
    source_arity: int
    target_arity: int

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.kind) is ResourceCellKind
            and type(self.source_arity) is int and self.source_arity >= 0
            and type(self.target_arity) is int and self.target_arity >= 0
            and (self.source_arity, self.target_arity) == {
                ResourceCellKind.COPY: (1, 2),
                ResourceCellKind.ERASE: (1, 0),
                ResourceCellKind.SWAP: (2, 2),
            }[self.kind]
        )


@dataclass(frozen=True, slots=True)
class ResourceUse:
    cell: ResourceCell
    variable: str
    before_occurrences: int
    after_occurrences: int
    route: str

    def verifies(self) -> bool:
        return (
            type(self.cell) is ResourceCell and self.cell.verifies()
            and type(self.variable) is str and bool(self.variable)
            and type(self.before_occurrences) is int
            and type(self.after_occurrences) is int
            and self.before_occurrences >= 0 and self.after_occurrences >= 0
            and type(self.route) is str and bool(self.route)
            and (self.before_occurrences, self.after_occurrences)
            == (self.cell.source_arity, self.cell.target_arity)
        )

    @property
    def display_name(self) -> str:
        suffix = self.variable if self.cell.kind is not ResourceCellKind.SWAP \
            else self.route
        return f"{self.cell.identifier}:{suffix}"


@dataclass(frozen=True, slots=True)
class PolygraphRuleTranslation:
    rule: PrimaryRule
    lhs_variable_counts: tuple[tuple[str, int], ...]
    rhs_variable_counts: tuple[tuple[str, int], ...]
    resource_uses: tuple[ResourceUse, ...]
    categorical_whiskering: str

    @property
    def resource_cells(self) -> tuple[str, ...]:
        """Stable display surface; the proof data live in ``resource_uses``."""

        return tuple(use.display_name for use in self.resource_uses)

    def verifies(
        self,
        schema: RawRuleSchema,
        cells: tuple[ResourceCell, ...],
    ) -> bool:
        lhs = tuple(sorted(legacy_completion.variable_counts(schema.lhs).items()))
        rhs = tuple(sorted(legacy_completion.variable_counts(schema.rhs).items()))
        lhs_map, rhs_map = dict(lhs), dict(rhs)
        delta: Counter[str] = Counter()
        for use in self.resource_uses:
            if not use.verifies() or use.cell not in cells:
                return False
            delta[use.variable] += (
                use.after_occurrences - use.before_occurrences
            )
        variables = set(lhs_map) | set(rhs_map) | set(delta)
        return (
            self.rule is schema.rule
            and self.lhs_variable_counts == lhs
            and self.rhs_variable_counts == rhs
            and all(rhs_map.get(name, 0) == lhs_map.get(name, 0) + delta[name]
                    for name in variables)
            and self.categorical_whiskering
            == "raw binary one-hole contexts compose by typed frames"
        )


def _expected_resource_cells() -> tuple[ResourceCell, ...]:
    return (
        ResourceCell("resource.copy", ResourceCellKind.COPY, 1, 2),
        ResourceCell("resource.erase", ResourceCellKind.ERASE, 1, 0),
        ResourceCell("resource.swap", ResourceCellKind.SWAP, 2, 2),
    )


def _expected_resource_translations(
    cells: tuple[ResourceCell, ...],
) -> tuple[PolygraphRuleTranslation, ...]:
    cell_by_kind = {cell.kind: cell for cell in cells}
    resource_by_rule: dict[PrimaryRule, tuple[ResourceUse, ...]] = {
        PrimaryRule.ADD_ZERO: (),
        PrimaryRule.MUL_ONE: (),
        PrimaryRule.MUL_ZERO: (
            ResourceUse(
                cell_by_kind[ResourceCellKind.ERASE], "x", 1, 0,
                "erase-unused-x",
            ),
        ),
        PrimaryRule.DISTRIBUTE: (
            ResourceUse(
                cell_by_kind[ResourceCellKind.COPY], "x", 1, 2,
                "copy-x-for-two-products",
            ),
            ResourceUse(
                cell_by_kind[ResourceCellKind.SWAP], "x", 2, 2,
                "route-x-y-x-z",
            ),
        ),
    }
    return tuple(
        PolygraphRuleTranslation(
            schema.rule,
            tuple(sorted(
                legacy_completion.variable_counts(schema.lhs).items()
            )),
            tuple(sorted(
                legacy_completion.variable_counts(schema.rhs).items()
            )),
            resource_by_rule[schema.rule],
            "raw binary one-hole contexts compose by typed frames",
        )
        for schema in R_SCHEMAS
    )


@dataclass(frozen=True, slots=True)
class ResourceManagementPresentation:
    cells: tuple[ResourceCell, ...]
    relations: tuple[str, ...]
    translations: tuple[PolygraphRuleTranslation, ...]
    complete_for_four_rules: bool
    presentation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-resource-management-v1", self.cells, self.relations,
            self.translations, self.complete_for_four_rules,
        )

    def verifies(self) -> bool:
        expected_cells = _expected_resource_cells()
        expected_translations = _expected_resource_translations(expected_cells)
        expected_relations = (
            "copy-coassociativity", "copy-cocommutativity",
            "left-counit", "right-counit", "swap-involution",
            "swap-Yang-Baxter", "copy/erase naturality under term constructors",
        )
        return (
            self.cells == expected_cells
            and all(cell.verifies() for cell in self.cells)
            and self.relations == expected_relations
            and self.translations == expected_translations
            and tuple(row.rule for row in self.translations) == tuple(PrimaryRule)
            and all(row.verifies(schema, self.cells)
                    for row, schema in zip(self.translations, R_SCHEMAS))
            and self.translations[0].resource_cells == ()
            and self.translations[1].resource_cells == ()
            and self.translations[2].resource_cells == ("resource.erase:x",)
            and self.translations[3].resource_cells
            == ("resource.copy:x", "resource.swap:route-x-y-x-z")
            and all(row.categorical_whiskering
                    == "raw binary one-hole contexts compose by typed frames"
                    for row in self.translations)
            and type(self.complete_for_four_rules) is bool
            and self.complete_for_four_rules is True
            and self.presentation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def resource_management_presentation() -> ResourceManagementPresentation:
    cells = _expected_resource_cells()
    translations = _expected_resource_translations(cells)
    provisional = ResourceManagementPresentation(
        cells,
        (
            "copy-coassociativity", "copy-cocommutativity",
            "left-counit", "right-counit", "swap-involution",
            "swap-Yang-Baxter", "copy/erase naturality under term constructors",
        ),
        translations, True, "",
    )
    result = ResourceManagementPresentation(
        provisional.cells, provisional.relations, provisional.translations,
        provisional.complete_for_four_rules,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("resource-management translation failed replay")
    return result


# ---------------------------------------------------------------------------
# The equation presentation and its deliberately failed orientation
# ---------------------------------------------------------------------------


class HypothesisStatus(str, Enum):
    PROVED = "proved"
    FAILED = "failed-by-witness"
    NOT_ESTABLISHED = "not-established"
    NOT_CONSTRUCTED = "not-constructed"
    INCOMPLETE = "incomplete-interface"


@dataclass(frozen=True, slots=True)
class EquationPresentationCertificate:
    generators: tuple[EquationSchema, ...]
    legacy_equations: tuple[str, ...]
    forward_soundness: str
    backward_compiler: str
    groupoidal_closure_exact: bool
    oriented_convergence_claim: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-Etop-presentation-v1", self.generators,
            self.legacy_equations, self.forward_soundness,
            self.backward_compiler, self.groupoidal_closure_exact,
            self.oriented_convergence_claim,
        )

    def verifies(self) -> bool:
        return (
            self.generators == E_SCHEMAS
            and self.legacy_equations == tuple(legacy.AC_EQUATIONS)
            and self.forward_soundness
            == "each typed E generator is one legacy AC congruence generator"
            and self.backward_compiler
            == "recursive reassociation and adjacent swaps compile both endpoints through ac_normalize"
            and self.groupoidal_closure_exact is True
            and self.oriented_convergence_claim is False
            and all(
                compile_equality(schema.lhs, schema.rhs).verifies()
                for schema in self.generators
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def equation_presentation_certificate() -> EquationPresentationCertificate:
    provisional = EquationPresentationCertificate(
        E_SCHEMAS,
        tuple(legacy.AC_EQUATIONS),
        "each typed E generator is one legacy AC congruence generator",
        "recursive reassociation and adjacent swaps compile both endpoints through ac_normalize",
        True,
        False,
        "",
    )
    result = EquationPresentationCertificate(
        provisional.generators, provisional.legacy_equations,
        provisional.forward_soundness, provisional.backward_compiler,
        provisional.groupoidal_closure_exact,
        provisional.oriented_convergence_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the E^top presentation certificate did not replay")
    return result


@dataclass(frozen=True, slots=True)
class OrientedETwoCycle:
    source: legacy.Term
    middle: legacy.Term
    first: RawEStep
    second: RawEStep
    cycle_path: ETopPath
    all_edges_forward: bool
    nontrivial: bool
    disproves_termination: bool
    cycle_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-oriented-E-two-cycle-v1", legacy.term_key(self.source),
            legacy.term_key(self.middle), self.first.step_digest,
            self.second.step_digest, self.cycle_path.path_digest,
            self.all_edges_forward, self.nontrivial,
            self.disproves_termination,
        )

    def verifies(self) -> bool:
        return (
            self.source == legacy.Add(legacy.Var("a"), legacy.Var("b"))
            and self.middle == legacy.Add(legacy.Var("b"), legacy.Var("a"))
            and self.source != self.middle
            and self.first.source == self.source
            and self.first.target == self.middle
            and self.second.source == self.middle
            and self.second.target == self.source
            and self.first.direction is EquationDirection.FORWARD
            and self.second.direction is EquationDirection.FORWARD
            and self.cycle_path.source == self.source
            and self.cycle_path.target == self.source
            and self.cycle_path.steps == (self.first, self.second)
            and self.cycle_path.verifies()
            and self.all_edges_forward is True
            and self.nontrivial is True
            and self.disproves_termination is True
            and self.cycle_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def oriented_e_two_cycle() -> OrientedETwoCycle:
    a, b = legacy.Var("a"), legacy.Var("b")
    schema = E_SCHEMAS[1]
    first = raw_e_step(
        schema, EquationDirection.FORWARD,
        RawSubstitution.from_mapping({"a": a, "b": b}),
    )
    second = raw_e_step(
        schema, EquationDirection.FORWARD,
        RawSubstitution.from_mapping({"a": b, "b": a}),
    )
    path = e_top_path(first.source, (first, second))
    provisional = OrientedETwoCycle(
        first.source, first.target, first, second, path,
        True, True, True, "",
    )
    result = OrientedETwoCycle(
        provisional.source, provisional.middle, provisional.first,
        provisional.second, provisional.cycle_path,
        provisional.all_edges_forward, provisional.nontrivial,
        provisional.disproves_termination,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the displayed oriented commutativity cycle failed")
    return result


# ---------------------------------------------------------------------------
# Raw first-order overlap enumeration
# ---------------------------------------------------------------------------


def _raw_variables(term: legacy.Term) -> frozenset[str]:
    if isinstance(term, legacy.Var):
        return frozenset((term.name,))
    if isinstance(term, (legacy.Zero, legacy.One)):
        return frozenset()
    return _raw_variables(term.left) | _raw_variables(term.right)


def _rename_raw(term: legacy.Term, prefix: str) -> legacy.Term:
    return raw_substitute(
        term, {name: legacy.Var(prefix + name) for name in _raw_variables(term)}
    )


def nonvariable_addresses(term: legacy.Term) -> tuple[OccurrenceAddress, ...]:
    """Every literal non-variable occurrence, in prefix/left/right order."""

    _require_term(term)
    found: list[OccurrenceAddress] = []

    def visit(current: legacy.Term, address: OccurrenceAddress) -> None:
        if isinstance(current, legacy.Var):
            return
        found.append(address)
        if isinstance(current, (legacy.Add, legacy.Mul)):
            visit(current.left, address.child(AddressSlot.LEFT))
            visit(current.right, address.child(AddressSlot.RIGHT))

    visit(term, ROOT_ADDRESS)
    return tuple(found)


def _recursive_apply(
    term: legacy.Term,
    substitution: Mapping[str, legacy.Term],
    active: frozenset[str] = frozenset(),
) -> legacy.Term:
    if isinstance(term, legacy.Var) and term.name in substitution:
        if term.name in active:
            raise ValueError("cyclic first-order substitution")
        return _recursive_apply(
            substitution[term.name], substitution, active | {term.name}
        )
    if isinstance(term, (legacy.Var, legacy.Zero, legacy.One)):
        return term
    constructor = legacy.Add if isinstance(term, legacy.Add) else legacy.Mul
    return constructor(
        _recursive_apply(term.left, substitution, active),
        _recursive_apply(term.right, substitution, active),
    )


@dataclass(frozen=True, slots=True)
class FirstOrderUnifier:
    left: legacy.Term
    right: legacy.Term
    domain: tuple[str, ...]
    substitution: RawSubstitution
    common_instance: legacy.Term
    unifier_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-first-order-unifier-v1", legacy.term_key(self.left),
            legacy.term_key(self.right), self.domain, self.substitution,
            legacy.term_key(self.common_instance),
        )

    def verifies(self) -> bool:
        mapping = self.substitution.mapping
        return (
            self.domain == tuple(sorted(_raw_variables(self.left)
                                        | _raw_variables(self.right)))
            and tuple(mapping) == self.domain
            and self.substitution.apply(self.left) == self.common_instance
            and self.substitution.apply(self.right) == self.common_instance
            and not any(
                name in _raw_variables(value) and value != legacy.Var(name)
                for name, value in self.substitution.bindings
            )
            and self.unifier_digest == _sha256(self.canonical_payload)
        )


def first_order_unifier(
    left: legacy.Term,
    right: legacy.Term,
) -> FirstOrderUnifier | None:
    """Deterministic Robinson unification on raw binary syntax."""

    _require_term(left, "unification left term")
    _require_term(right, "unification right term")
    domain = tuple(sorted(_raw_variables(left) | _raw_variables(right)))
    bindings: dict[str, legacy.Term] = {}
    equations: list[tuple[legacy.Term, legacy.Term]] = [(left, right)]
    while equations:
        first, second = equations.pop()
        first = _recursive_apply(first, bindings)
        second = _recursive_apply(second, bindings)
        if first == second:
            continue
        if isinstance(first, legacy.Var):
            if first.name in _raw_variables(second):
                return None
            bindings[first.name] = second
            continue
        if isinstance(second, legacy.Var):
            if second.name in _raw_variables(first):
                return None
            bindings[second.name] = first
            continue
        if type(first) is not type(second):
            return None
        if isinstance(first, (legacy.Zero, legacy.One)):
            return None
        equations.append((first.left, second.left))
        equations.append((first.right, second.right))

    solved = {
        name: _recursive_apply(legacy.Var(name), bindings)
        for name in domain
    }
    substitution = RawSubstitution.from_mapping(solved)
    common = substitution.apply(left)
    provisional = FirstOrderUnifier(
        left, right, domain, substitution, common, "",
    )
    result = FirstOrderUnifier(
        provisional.left, provisional.right, provisional.domain,
        provisional.substitution, provisional.common_instance,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("raw first-order unifier failed exact replay")
    return result


@dataclass(frozen=True, slots=True)
class RawOrbitCertificate:
    orbit_id: str
    members: tuple[str, ...]
    action_scope: str
    stabilizer_words: tuple[str, ...]

    def verifies(self) -> bool:
        return (
            type(self.orbit_id) is str and bool(self.orbit_id)
            and type(self.members) is tuple and bool(self.members)
            and len(set(self.members)) == len(self.members)
            and type(self.action_scope) is str and bool(self.action_scope)
            and type(self.stabilizer_words) is tuple
            and bool(self.stabilizer_words)
            and self.stabilizer_words[0] == "identity"
        )


@dataclass(frozen=True, slots=True)
class RawStrictBranching:
    index: int
    outer_rule: PrimaryRule
    inner_rule: PrimaryRule
    overlap_address: OccurrenceAddress
    unifier: FirstOrderUnifier
    source: legacy.Term
    outer_branch: ModuloStep
    inner_branch: ModuloStep
    orbit: RawOrbitCertificate
    branching_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-strict-branching-v1", self.index,
            self.outer_rule.value, self.inner_rule.value,
            self.overlap_address, self.unifier.unifier_digest,
            legacy.term_key(self.source), self.outer_branch.step_digest,
            self.inner_branch.step_digest, self.orbit.orbit_id,
            self.orbit.action_scope, self.orbit.stabilizer_words,
        )

    def verifies(self) -> bool:
        return (
            type(self.index) is int and self.index >= 0
            and type(self.outer_rule) is PrimaryRule
            and type(self.inner_rule) is PrimaryRule
            and type(self.overlap_address) is OccurrenceAddress
            and self.unifier.verifies()
            and self.outer_branch.verifies()
            and self.inner_branch.verifies()
            and self.outer_branch.source == self.source
            and self.inner_branch.source == self.source
            and self.outer_branch.primary.schema.rule is self.outer_rule
            and self.inner_branch.primary.schema.rule is self.inner_rule
            and self.inner_branch.primary.address == self.overlap_address
            and self.orbit.verifies()
            and self.orbit.members == (self.branching_digest,)
            and self.orbit.orbit_id == f"raw-strict-{self.index}"
            and self.orbit.action_scope
            == "identity action on literal indexed raw generator occurrences"
            and self.orbit.stabilizer_words == ("identity",)
            and _strict_branching_binding_verifies(self)
            and self.branching_digest == _sha256(self.canonical_payload)
        )


class MixedBranchKind(str, Enum):
    S_OUTER_E_INNER = "S-root/E-inner"
    E_OUTER_S_INNER = "E-root/S-inner"


@dataclass(frozen=True, slots=True)
class RawMixedBranching:
    index: int
    kind: MixedBranchKind
    rewrite_rule: PrimaryRule
    equation_generator: EquationGenerator
    equation_direction: EquationDirection
    overlap_address: OccurrenceAddress
    unifier: FirstOrderUnifier
    source: legacy.Term
    s_branch: ModuloStep
    e_branch: RawEStep
    orbit: RawOrbitCertificate
    branching_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-mixed-branching-v1", self.index, self.kind.value,
            self.rewrite_rule.value, self.equation_generator.value,
            self.equation_direction.value, self.overlap_address,
            self.unifier.unifier_digest, legacy.term_key(self.source),
            self.s_branch.step_digest, self.e_branch.step_digest,
        )

    def verifies(self) -> bool:
        return (
            type(self.index) is int and self.index >= 0
            and type(self.kind) is MixedBranchKind
            and type(self.rewrite_rule) is PrimaryRule
            and type(self.equation_generator) is EquationGenerator
            and self.equation_direction is EquationDirection.FORWARD
            and self.unifier.verifies()
            and self.s_branch.verifies() and self.e_branch.verifies()
            and self.s_branch.source == self.source == self.e_branch.source
            and self.s_branch.primary.schema.rule is self.rewrite_rule
            and self.e_branch.schema.generator is self.equation_generator
            and (
                self.s_branch.primary.address == ROOT_ADDRESS
                and self.e_branch.address == self.overlap_address
                if self.kind is MixedBranchKind.S_OUTER_E_INNER else
                self.e_branch.address == ROOT_ADDRESS
                and self.s_branch.primary.address == self.overlap_address
            )
            and self.orbit.verifies()
            and self.orbit.members == (self.branching_digest,)
            and self.orbit.orbit_id == f"raw-mixed-{self.index}"
            and self.orbit.action_scope
            == "identity action on literal indexed raw generator occurrences"
            and self.orbit.stabilizer_words == ("identity",)
            and _mixed_branching_binding_verifies(self)
            and self.branching_digest == _sha256(self.canonical_payload)
        )


def _restricted_substitution(
    unifier: FirstOrderUnifier,
    prefix: str,
    schema_variables: tuple[str, ...],
) -> RawSubstitution:
    mapping = unifier.substitution.mapping
    return RawSubstitution.from_mapping({
        name: mapping.get(prefix + name, legacy.Var(prefix + name))
        for name in schema_variables
    })


def _strict_branching_binding_verifies(row: RawStrictBranching) -> bool:
    """Rebuild the exact renamed overlap behind one stored strict row."""

    try:
        outer_index = tuple(PrimaryRule).index(row.outer_rule)
        inner_index = tuple(PrimaryRule).index(row.inner_rule)
        outer, inner = R_SCHEMAS[outer_index], R_SCHEMAS[inner_index]
        renamed_outer = _rename_raw(outer.lhs, f"rr_o{outer_index}_")
        renamed_inner = _rename_raw(inner.lhs, f"rr_i{inner_index}_")
        if row.overlap_address not in nonvariable_addresses(renamed_outer):
            return False
        expected_unifier = first_order_unifier(
            subterm_at(renamed_outer, row.overlap_address), renamed_inner
        )
        if expected_unifier is None or row.unifier != expected_unifier:
            return False
        outer_substitution = _restricted_substitution(
            expected_unifier, f"rr_o{outer_index}_", outer.variables
        )
        inner_substitution = _restricted_substitution(
            expected_unifier, f"rr_i{inner_index}_", inner.variables
        )
        source = outer_substitution.apply(outer.lhs)
        expected_outer = primary_in_s(raw_r_step(outer, outer_substitution))
        expected_inner = primary_in_s(raw_r_step(
            inner, inner_substitution,
            context_at(source, row.overlap_address),
        ))
        return (
            row.source == source
            and row.unifier.common_instance
            == subterm_at(source, row.overlap_address)
            and row.outer_branch == expected_outer
            and row.inner_branch == expected_inner
        )
    except (TypeError, ValueError, KeyError):
        return False


def _mixed_branching_binding_verifies(row: RawMixedBranching) -> bool:
    """Rebuild the exact renamed forward-E/R overlap behind a mixed row."""

    try:
        rule_index = tuple(PrimaryRule).index(row.rewrite_rule)
        equation_index = tuple(EquationGenerator).index(
            row.equation_generator
        )
        rule, equation = R_SCHEMAS[rule_index], E_SCHEMAS[equation_index]
        rule_prefix = f"mix_r{rule_index}_"
        equation_prefix = f"mix_e{equation_index}_"
        renamed_rule_lhs = _rename_raw(rule.lhs, rule_prefix)
        renamed_equation_lhs = _rename_raw(equation.lhs, equation_prefix)
        if row.kind is MixedBranchKind.S_OUTER_E_INNER:
            outer_lhs, inner_lhs = renamed_rule_lhs, renamed_equation_lhs
        else:
            outer_lhs, inner_lhs = renamed_equation_lhs, renamed_rule_lhs
        if row.overlap_address not in nonvariable_addresses(outer_lhs):
            return False
        expected_unifier = first_order_unifier(
            subterm_at(outer_lhs, row.overlap_address), inner_lhs
        )
        if expected_unifier is None or row.unifier != expected_unifier:
            return False
        rule_substitution = _restricted_substitution(
            expected_unifier, rule_prefix, rule.variables
        )
        equation_substitution = _restricted_substitution(
            expected_unifier, equation_prefix, equation.variables
        )
        if row.kind is MixedBranchKind.S_OUTER_E_INNER:
            source = rule_substitution.apply(rule.lhs)
            expected_s = primary_in_s(raw_r_step(rule, rule_substitution))
            expected_e = raw_e_step(
                equation, EquationDirection.FORWARD,
                equation_substitution, context_at(source, row.overlap_address),
            )
        else:
            source = equation_substitution.apply(equation.lhs)
            expected_e = raw_e_step(
                equation, EquationDirection.FORWARD, equation_substitution,
            )
            expected_s = primary_in_s(raw_r_step(
                rule, rule_substitution,
                context_at(source, row.overlap_address),
            ))
        return (
            row.source == source
            and row.unifier.common_instance
            == subterm_at(source, row.overlap_address)
            and row.s_branch == expected_s
            and row.e_branch == expected_e
        )
    except (TypeError, ValueError, KeyError):
        return False


def _strict_candidate(
    index: int,
    outer_index: int,
    inner_index: int,
    address: OccurrenceAddress,
    unifier: FirstOrderUnifier,
) -> RawStrictBranching:
    outer, inner = R_SCHEMAS[outer_index], R_SCHEMAS[inner_index]
    outer_substitution = _restricted_substitution(
        unifier, f"rr_o{outer_index}_", outer.variables
    )
    inner_substitution = _restricted_substitution(
        unifier, f"rr_i{inner_index}_", inner.variables
    )
    source = outer_substitution.apply(outer.lhs)
    outer_step = primary_in_s(raw_r_step(outer, outer_substitution))
    inner_step = primary_in_s(raw_r_step(
        inner, inner_substitution, context_at(source, address)
    ))
    provisional_orbit = RawOrbitCertificate(
        f"raw-strict-{index}", ("SELF",),
        "identity action on literal indexed raw generator occurrences",
        ("identity",),
    )
    provisional = RawStrictBranching(
        index, outer.rule, inner.rule, address, unifier, source,
        outer_step, inner_step, provisional_orbit, "",
    )
    digest = _sha256(provisional.canonical_payload)
    orbit = RawOrbitCertificate(
        f"raw-strict-{index}", (digest,),
        "identity action on literal indexed raw generator occurrences",
        ("identity",),
    )
    result = RawStrictBranching(
        index, outer.rule, inner.rule, address, unifier, source,
        outer_step, inner_step, orbit, digest,
    )
    if not result.verifies():
        raise AssertionError("raw strict critical branching failed replay")
    return result


@lru_cache(maxsize=1)
def raw_strict_branchings() -> tuple[RawStrictBranching, ...]:
    """Independent raw R/R generator overlaps; no legacy count is assumed."""

    rows: list[RawStrictBranching] = []
    for outer_index, outer in enumerate(R_SCHEMAS):
        renamed_outer = _rename_raw(outer.lhs, f"rr_o{outer_index}_")
        for inner_index, inner in enumerate(R_SCHEMAS):
            renamed_inner = _rename_raw(inner.lhs, f"rr_i{inner_index}_")
            for address in nonvariable_addresses(renamed_outer):
                unifier = first_order_unifier(
                    subterm_at(renamed_outer, address), renamed_inner
                )
                if unifier is not None:
                    rows.append(_strict_candidate(
                        len(rows), outer_index, inner_index, address, unifier
                    ))
    return tuple(rows)


def _mixed_candidate(
    index: int,
    kind: MixedBranchKind,
    rule_index: int,
    equation_index: int,
    address: OccurrenceAddress,
    unifier: FirstOrderUnifier,
) -> RawMixedBranching:
    rule, equation = R_SCHEMAS[rule_index], E_SCHEMAS[equation_index]
    rule_prefix = f"mix_r{rule_index}_"
    equation_prefix = f"mix_e{equation_index}_"
    rule_substitution = _restricted_substitution(
        unifier, rule_prefix, rule.variables
    )
    equation_substitution = _restricted_substitution(
        unifier, equation_prefix, equation.variables
    )
    if kind is MixedBranchKind.S_OUTER_E_INNER:
        source = rule_substitution.apply(rule.lhs)
        s_branch = primary_in_s(raw_r_step(rule, rule_substitution))
        e_branch = raw_e_step(
            equation, EquationDirection.FORWARD, equation_substitution,
            context_at(source, address),
        )
    else:
        source = equation_substitution.apply(equation.lhs)
        e_branch = raw_e_step(
            equation, EquationDirection.FORWARD, equation_substitution,
        )
        s_branch = primary_in_s(raw_r_step(
            rule, rule_substitution, context_at(source, address)
        ))
    provisional = RawMixedBranching(
        index, kind, rule.rule, equation.generator,
        EquationDirection.FORWARD, address, unifier, source,
        s_branch, e_branch,
        RawOrbitCertificate(
            f"raw-mixed-{index}", ("SELF",),
            "identity action on literal indexed raw generator occurrences",
            ("identity",),
        ),
        "",
    )
    digest = _sha256(provisional.canonical_payload)
    result = RawMixedBranching(
        provisional.index, provisional.kind, provisional.rewrite_rule,
        provisional.equation_generator, provisional.equation_direction,
        provisional.overlap_address, provisional.unifier,
        provisional.source, provisional.s_branch, provisional.e_branch,
        RawOrbitCertificate(
            f"raw-mixed-{index}", (digest,),
            "identity action on literal indexed raw generator occurrences",
            ("identity",),
        ),
        digest,
    )
    if not result.verifies():
        raise AssertionError("raw mixed critical branching failed replay")
    return result


@lru_cache(maxsize=1)
def raw_mixed_branchings() -> tuple[RawMixedBranching, ...]:
    """All forward-E/nonvariable-R overlaps in the declared raw generator cut."""

    rows: list[RawMixedBranching] = []
    for rule_index, rule in enumerate(R_SCHEMAS):
        renamed_rule_lhs = _rename_raw(rule.lhs, f"mix_r{rule_index}_")
        for equation_index, equation in enumerate(E_SCHEMAS):
            renamed_equation_lhs = _rename_raw(
                equation.lhs, f"mix_e{equation_index}_"
            )
            for address in nonvariable_addresses(renamed_rule_lhs):
                unifier = first_order_unifier(
                    subterm_at(renamed_rule_lhs, address),
                    renamed_equation_lhs,
                )
                if unifier is not None:
                    rows.append(_mixed_candidate(
                        len(rows), MixedBranchKind.S_OUTER_E_INNER,
                        rule_index, equation_index, address, unifier,
                    ))
            for address in nonvariable_addresses(renamed_equation_lhs):
                unifier = first_order_unifier(
                    subterm_at(renamed_equation_lhs, address),
                    renamed_rule_lhs,
                )
                if unifier is not None:
                    rows.append(_mixed_candidate(
                        len(rows), MixedBranchKind.E_OUTER_S_INNER,
                        rule_index, equation_index, address, unifier,
                    ))
    return tuple(rows)


# ---------------------------------------------------------------------------
# Proof-producing normalization and strict joins
# ---------------------------------------------------------------------------


def _modulo_step_with_legacy_bridge(
    pre_equations: ETopPath,
    primary: RawRStep,
    post_equations: ETopPath,
    reduction: legacy.Reduction,
) -> ModuloStep:
    """Assemble E-R-E while retaining one specifically requested StepAC row."""

    if (
        type(reduction) is not legacy.Reduction
        or reduction not in legacy.one_step_reductions(reduction.source)
        or PRIMARY_TO_LEGACY[primary.schema.rule] is not reduction.rule
        or not legacy.ac_equivalent(pre_equations.source, reduction.source)
        or not legacy.ac_equivalent(post_equations.target, reduction.target)
    ):
        raise ValueError("the requested legacy bridge does not match the raw R edge")
    bridge_provisional = LegacyStepBridge(
        reduction, pre_equations.source, post_equations.target, ""
    )
    bridge = LegacyStepBridge(
        bridge_provisional.legacy_step, bridge_provisional.raw_source,
        bridge_provisional.raw_target,
        _sha256(bridge_provisional.canonical_payload),
    )
    provisional = ModuloStep(
        pre_equations.source, pre_equations, primary, post_equations,
        post_equations.target, bridge,
        ("R-in-S-empty-E" if not pre_equations.steps
         and not post_equations.steps else "proper-E-R-E-conjugate"),
        "",
    )
    result = ModuloStep(
        provisional.source, provisional.pre_equations, provisional.primary,
        provisional.post_equations, provisional.target,
        provisional.legacy_bridge, provisional.inclusion_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("specific legacy bridge failed E-R-E replay")
    return result


def lift_legacy_step_from_raw_source(
    reduction: legacy.Reduction,
    raw_source: legacy.Term,
) -> ModuloStep:
    _require_term(raw_source, "raw source of lifted legacy step")
    if not legacy.ac_equivalent(raw_source, reduction.source):
        raise ValueError("raw lift source is outside the legacy source AC class")
    primary = _expose_legacy_reduction(reduction)
    return _modulo_step_with_legacy_bridge(
        compile_equality(raw_source, primary.source),
        primary,
        compile_equality(primary.target, reduction.target),
        reduction,
    )


@dataclass(frozen=True, slots=True)
class RawNormalizationCertificate:
    source: legacy.Term
    legacy_reductions: tuple[legacy.Reduction, ...]
    horizontal: HorizontalSPath
    vertical: ETopPath
    normal_form: legacy.Term
    normalization_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-normalization-v1", legacy.term_key(self.source),
            self.legacy_reductions, self.horizontal.path_digest,
            self.vertical.path_digest, legacy.term_key(self.normal_form),
        )

    def verifies(self) -> bool:
        current = legacy.ac_normalize(self.source)
        replay = True
        for reduction in self.legacy_reductions:
            replay = replay and reduction.source == current
            replay = replay and reduction in legacy.one_step_reductions(current)
            replay = replay and legacy.termination_weight(reduction.target) \
                < legacy.termination_weight(current)
            current = reduction.target
        return (
            replay
            and self.horizontal.verifies() and self.vertical.verifies()
            and self.horizontal.source == self.source
            and self.horizontal.target == self.vertical.source
            and self.vertical.target == self.normal_form
            and current == self.normal_form
            and not legacy.one_step_reductions(self.normal_form)
            and len(self.horizontal.steps) == len(self.legacy_reductions)
            and all(
                step.legacy_bridge.legacy_step == reduction
                for step, reduction in zip(
                    self.horizontal.steps, self.legacy_reductions
                )
            )
            and self.normalization_digest == _sha256(self.canonical_payload)
        )


def _normalization_from_path(
    raw_source: legacy.Term,
    reductions: tuple[legacy.Reduction, ...],
    normal_form: legacy.Term,
) -> RawNormalizationCertificate:
    _require_term(raw_source)
    _require_term(normal_form, "normal form")
    if type(reductions) is not tuple:
        raise TypeError("normalization reductions form one exact tuple")
    steps: list[ModuloStep] = []
    if reductions:
        steps.append(lift_legacy_step_from_raw_source(reductions[0], raw_source))
        steps.extend(lift_legacy_step(row) for row in reductions[1:])
    horizontal = horizontal_s_path(raw_source, tuple(steps))
    vertical = compile_equality(horizontal.target, normal_form)
    provisional = RawNormalizationCertificate(
        raw_source, reductions, horizontal, vertical, normal_form, ""
    )
    result = RawNormalizationCertificate(
        provisional.source, provisional.legacy_reductions,
        provisional.horizontal, provisional.vertical, provisional.normal_form,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("raw normalization certificate failed replay")
    return result


@lru_cache(maxsize=None)
def normalize_raw(term: legacy.Term) -> RawNormalizationCertificate:
    _require_term(term)
    reductions, normal_form = legacy_completion.deterministic_normalization(term)
    return _normalization_from_path(term, reductions, normal_form)


@dataclass(frozen=True, slots=True)
class RawJoinCertificate:
    branching_digest: str
    left_start: legacy.Term
    right_start: legacy.Term
    left_normalization: RawNormalizationCertificate
    right_normalization: RawNormalizationCertificate
    common_target: legacy.Term
    endpoint_join_only: bool
    filler_cell: None
    join_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-raw-endpoint-join-v1", self.branching_digest,
            legacy.term_key(self.left_start), legacy.term_key(self.right_start),
            self.left_normalization.normalization_digest,
            self.right_normalization.normalization_digest,
            legacy.term_key(self.common_target), self.endpoint_join_only,
            self.filler_cell,
        )

    def verifies(self, branching: RawStrictBranching) -> bool:
        return (
            type(branching) is RawStrictBranching
            and branching.verifies()
            and self.branching_digest == branching.branching_digest
            and self.left_start == branching.outer_branch.target
            and self.right_start == branching.inner_branch.target
            and self.left_normalization.verifies()
            and self.right_normalization.verifies()
            and self.left_normalization.source == self.left_start
            and self.right_normalization.source == self.right_start
            and self.left_normalization.normal_form == self.common_target
            and self.right_normalization.normal_form == self.common_target
            and self.endpoint_join_only is True
            and self.filler_cell is None
            and self.join_digest == _sha256(self.canonical_payload)
        )


def join_raw_strict_branching(branching: RawStrictBranching) -> RawJoinCertificate:
    if type(branching) is not RawStrictBranching or not branching.verifies():
        raise TypeError("raw join needs one checked strict branching")
    left = normalize_raw(branching.outer_branch.target)
    right = normalize_raw(branching.inner_branch.target)
    if left.normal_form != right.normal_form:
        raise ValueError("raw strict branching has distinct deterministic normal forms")
    provisional = RawJoinCertificate(
        branching.branching_digest,
        branching.outer_branch.target,
        branching.inner_branch.target,
        left, right, left.normal_form, True, None, "",
    )
    result = RawJoinCertificate(
        provisional.branching_digest, provisional.left_start,
        provisional.right_start, provisional.left_normalization,
        provisional.right_normalization, provisional.common_target,
        provisional.endpoint_join_only, provisional.filler_cell,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(branching):
        raise AssertionError("raw strict endpoint join failed replay")
    return result


@lru_cache(maxsize=1)
def raw_strict_joins() -> tuple[RawJoinCertificate, ...]:
    return tuple(join_raw_strict_branching(row) for row in raw_strict_branchings())


# ---------------------------------------------------------------------------
# Complete 814/190 transport table from the legacy AC-class calculation
# ---------------------------------------------------------------------------


class LiftStatus(str, Enum):
    LIFTED = "raw-lifted"
    NAMED_FAILURE = "named-lift-failure"


@dataclass(frozen=True, slots=True)
class NamedLiftFailure:
    record_kind: str
    record_index: int
    legacy_record_digest: str
    phase: str
    exception_type: str
    message: str
    failure_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-named-lift-failure-v1", self.record_kind,
            self.record_index, self.legacy_record_digest, self.phase,
            self.exception_type, self.message,
        )

    def verifies(self) -> bool:
        return (
            self.record_kind in ("ordered-origin", "alpha-ac-scheme")
            and type(self.record_index) is int and self.record_index >= 0
            and _is_digest(self.legacy_record_digest)
            and self.phase == (
                "raw branching lift" if self.record_kind == "ordered-origin"
                else "raw branching/join lift"
            )
            and all(type(value) is str and bool(value) for value in (
                self.phase, self.exception_type, self.message
            ))
            and self.failure_digest == _sha256(self.canonical_payload)
        )


def _named_failure(
    record_kind: str,
    record_index: int,
    legacy_record_digest: str,
    phase: str,
    error: BaseException,
) -> NamedLiftFailure:
    provisional = NamedLiftFailure(
        record_kind, record_index, legacy_record_digest, phase,
        type(error).__name__, str(error), ""
    )
    return NamedLiftFailure(
        provisional.record_kind, provisional.record_index,
        provisional.legacy_record_digest, provisional.phase,
        provisional.exception_type,
        provisional.message,
        _sha256(provisional.canonical_payload),
    )


def _legacy_base_rule(pattern_name: str) -> legacy.Rule:
    candidates = tuple(
        row.base_rule for row in legacy_completion.CRITICAL_PATTERN_RULES
        if row.name == pattern_name
    )
    if len(candidates) != 1:
        raise ValueError("legacy critical record names no unique pattern rule")
    return candidates[0]


@lru_cache(maxsize=None)
def _legacy_origin_digest(origin: legacy_completion.CriticalOrigin) -> str:
    if type(origin) is not legacy_completion.CriticalOrigin:
        raise TypeError("legacy origin digest needs one exact CriticalOrigin")
    return _sha256((
        "work92-frozen-legacy-origin-v1", origin.outer_rule,
        origin.inner_rule, origin.occurrence, origin.unifier,
    ))


@lru_cache(maxsize=None)
def _legacy_scheme_digest(scheme: legacy_completion.CriticalScheme) -> str:
    if type(scheme) is not legacy_completion.CriticalScheme:
        raise TypeError("legacy scheme digest needs one exact CriticalScheme")
    return _sha256((
        "work92-frozen-legacy-scheme-v1", scheme.outer_rule,
        scheme.inner_rule, scheme.occurrence, legacy.term_key(scheme.source),
        legacy.term_key(scheme.outer_target),
        legacy.term_key(scheme.inner_target), scheme.unifier,
        tuple(_legacy_origin_digest(origin) for origin in scheme.origins),
    ))


def _indexed_critical_rule(
    pattern_name: str,
) -> tuple[int, legacy_completion.PatternRule]:
    candidates = tuple(
        (index, row)
        for index, row in enumerate(legacy_completion.CRITICAL_PATTERN_RULES)
        if row.name == pattern_name
    )
    if len(candidates) != 1:
        raise ValueError("legacy pattern name is not uniquely indexed")
    return candidates[0]


@lru_cache(maxsize=None)
def _critical_occurrence_for_origin(
    origin: legacy_completion.CriticalOrigin,
) -> legacy_completion.ACCriticalOccurrence:
    outer_index, outer_generic = _indexed_critical_rule(origin.outer_rule)
    outer = legacy_completion.renamed_rule(outer_generic, f"o{outer_index}_")
    candidates = tuple(
        row for row in legacy_completion.ac_critical_occurrences(outer.lhs)
        if row.label == origin.occurrence
    )
    if len(candidates) != 1:
        raise ValueError("retained origin names no unique AC occurrence")
    return candidates[0]


def _instantiated_pattern_primary(
    pattern_index: int,
    pattern: legacy_completion.PatternRule,
    prefix: str,
    unifier: legacy_completion.ACSubstitution,
    outside_context: RawContext = EMPTY_CONTEXT,
) -> RawRStep:
    schema = _schema_for_primary(pattern.base_rule)
    substitution = RawSubstitution.from_mapping({
        name: unifier.apply(legacy.Var(prefix + name))
        for name in schema.variables
    })
    context = EMPTY_CONTEXT
    if pattern.extended:
        sibling = unifier.apply(legacy.Var(prefix + "ctx"))
        constructor = (
            legacy.Add if isinstance(pattern.lhs, legacy.Add) else legacy.Mul
        )
        context = _outer_ac_context(constructor, (sibling,))
    return raw_r_step(
        schema, substitution, context.outside(outside_context)
    )


def _occurrence_outer_context(
    occurrence: legacy_completion.ACCriticalOccurrence,
    unifier: legacy_completion.ACSubstitution,
) -> RawContext:
    context = EMPTY_CONTEXT
    for frame in occurrence.frames:
        siblings = tuple(unifier.apply(term) for term in frame.siblings)
        context = context.outside(_outer_ac_context(frame.constructor, siblings))
    return context


class LegacyBranchRole(str, Enum):
    OUTER = "outer-pattern-application"
    INNER = "inner-pattern-at-retained-occurrence"


@lru_cache(maxsize=None)
def _replay_legacy_origin(
    origin: legacy_completion.CriticalOrigin,
) -> legacy_completion.CriticalScheme:
    return legacy_completion.replay_critical_origin(origin)


@lru_cache(maxsize=None)
def _metadata_primary_for_origin(
    origin: legacy_completion.CriticalOrigin,
    role: LegacyBranchRole,
) -> RawRStep:
    if type(origin) is not legacy_completion.CriticalOrigin:
        raise TypeError("metadata primary needs one exact retained origin")
    if type(role) is not LegacyBranchRole:
        raise TypeError("metadata primary needs one exact branch role")
    outer_index, outer = _indexed_critical_rule(origin.outer_rule)
    inner_index, inner = _indexed_critical_rule(origin.inner_rule)
    if role is LegacyBranchRole.OUTER:
        return _instantiated_pattern_primary(
            outer_index, outer, f"o{outer_index}_", origin.unifier
        )
    occurrence = _critical_occurrence_for_origin(origin)
    return _instantiated_pattern_primary(
        inner_index, inner, f"i{inner_index}_", origin.unifier,
        _occurrence_outer_context(occurrence, origin.unifier),
    )


@dataclass(frozen=True, slots=True)
class LegacyOccurrenceBinding:
    role: LegacyBranchRole
    pattern_rule: str
    retained_occurrence: str
    retained_unifier: legacy_completion.ACSubstitution
    retained_origin_digest: str
    primary: RawRStep
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-exact-legacy-occurrence-binding-v1", self.role.value,
            self.pattern_rule, self.retained_occurrence,
            self.retained_unifier, self.retained_origin_digest,
            self.primary.step_digest,
        )

    def verifies(self, origin: legacy_completion.CriticalOrigin) -> bool:
        expected_rule = (
            origin.outer_rule if self.role is LegacyBranchRole.OUTER
            else origin.inner_rule
        )
        expected_occurrence = (
            "outer-pattern-root" if self.role is LegacyBranchRole.OUTER
            else origin.occurrence
        )
        return (
            type(origin) is legacy_completion.CriticalOrigin
            and self.pattern_rule == expected_rule
            and self.retained_occurrence == expected_occurrence
            and self.retained_unifier == origin.unifier
            and self.retained_origin_digest == _legacy_origin_digest(origin)
            and self.primary == _metadata_primary_for_origin(origin, self.role)
            and self.primary.verifies()
            and self.binding_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def _legacy_occurrence_binding(
    origin: legacy_completion.CriticalOrigin,
    role: LegacyBranchRole,
) -> LegacyOccurrenceBinding:
    primary = _metadata_primary_for_origin(origin, role)
    provisional = LegacyOccurrenceBinding(
        role,
        origin.outer_rule if role is LegacyBranchRole.OUTER else origin.inner_rule,
        "outer-pattern-root" if role is LegacyBranchRole.OUTER
        else origin.occurrence,
        origin.unifier, _legacy_origin_digest(origin), primary, "",
    )
    result = LegacyOccurrenceBinding(
        provisional.role, provisional.pattern_rule,
        provisional.retained_occurrence, provisional.retained_unifier,
        provisional.retained_origin_digest, provisional.primary,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(origin):
        raise AssertionError("retained occurrence/unifier binding failed replay")
    return result


@lru_cache(maxsize=None)
def _select_legacy_branch(
    source: legacy.Term,
    desired_target: legacy.Term,
    binding: LegacyOccurrenceBinding,
) -> legacy.Reduction:
    """Select a bridge only after binding the exact origin application.

    Several retained origins can induce the same legacy rule/endpoint row.
    The proof-producing primary is therefore derived from the retained
    occurrence and unifier first.  A Work-51 reduction is selected only as the
    endpoint comparison edge for that already-bound primary.
    """

    if not binding.primary.verifies():
        raise ValueError("legacy selection received no checked occurrence binding")
    candidates = tuple(
        reduction for reduction in legacy.one_step_reductions(source)
        if reduction.rule is _legacy_base_rule(binding.pattern_rule)
        and reduction.target == desired_target
    )
    if not candidates:
        candidates = tuple(
            reduction for reduction in legacy.one_step_reductions(source)
            if reduction.rule is _legacy_base_rule(binding.pattern_rule)
            and legacy.ac_equivalent(reduction.target, desired_target)
        )
    if not candidates:
        raise ValueError("legacy critical branch has no exact StepAC witness")
    compatible = []
    for reduction in candidates:
        exposed = _expose_legacy_reduction(reduction)
        if (
            exposed.schema.rule is binding.primary.schema.rule
            and legacy.ac_equivalent(exposed.source, binding.primary.source)
            and legacy.ac_equivalent(exposed.target, binding.primary.target)
        ):
            compatible.append((reduction, exposed))
    if not compatible:
        raise ValueError("no StepAC bridge realizes the bound occurrence application")
    # Literal agreement is preferred but is not invented when AC flattening
    # maps several exact provenance records to one endpoint matcher.
    return min(compatible, key=lambda pair: (
        pair[1] != binding.primary,
        pair[1].address != binding.primary.address,
        pair[1].substitution != binding.primary.substitution,
        pair[0].witness, legacy.term_key(pair[0].target),
    ))[0]


@dataclass(frozen=True, slots=True)
class LegacyLiftedBranching:
    record_kind: str
    record_index: int
    outer_rule: str
    inner_rule: str
    occurrence: str
    unifier: legacy_completion.ACSubstitution
    legacy_record: legacy_completion.CriticalScheme
    legacy_record_digest: str
    retained_origin: legacy_completion.CriticalOrigin
    outer_binding: LegacyOccurrenceBinding
    inner_binding: LegacyOccurrenceBinding
    source: legacy.Term
    outer_target: legacy.Term
    inner_target: legacy.Term
    outer_branch: ModuloStep
    inner_branch: ModuloStep
    branching_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-legacy-branching-raw-lift-v1", self.record_kind,
            self.record_index, self.outer_rule, self.inner_rule,
            self.occurrence, self.unifier, self.legacy_record_digest,
            _legacy_origin_digest(self.retained_origin),
            self.outer_binding.binding_digest, self.inner_binding.binding_digest,
            legacy.term_key(self.source),
            legacy.term_key(self.outer_target), legacy.term_key(self.inner_target),
            self.outer_branch.step_digest, self.inner_branch.step_digest,
        )

    def verifies(self) -> bool:
        replay = _replay_legacy_origin(self.retained_origin)
        record_bound = (
            self.record_kind == "ordered-origin"
            and self.legacy_record == replay
            and self.legacy_record.origins == (self.retained_origin,)
        ) or (
            self.record_kind == "alpha-ac-scheme"
            and self.legacy_record.origins
            and self.legacy_record.origins[0] == self.retained_origin
            and replay.source == self.legacy_record.source
            and replay.outer_target == self.legacy_record.outer_target
            and replay.inner_target == self.legacy_record.inner_target
            and replay.unifier == self.legacy_record.unifier
        )
        return (
            self.record_kind in ("ordered-origin", "alpha-ac-scheme")
            and type(self.record_index) is int and self.record_index >= 0
            and all(type(value) is str and bool(value) for value in (
                self.outer_rule, self.inner_rule, self.occurrence
            ))
            and type(self.unifier) is legacy_completion.ACSubstitution
            and type(self.legacy_record) is legacy_completion.CriticalScheme
            and self.legacy_record_digest
            == _legacy_scheme_digest(self.legacy_record)
            and record_bound
            and self.outer_rule == self.legacy_record.outer_rule
            and self.inner_rule == self.legacy_record.inner_rule
            and self.occurrence == self.legacy_record.occurrence
            and self.unifier == self.legacy_record.unifier
            and self.source == self.legacy_record.source
            and self.outer_target == self.legacy_record.outer_target
            and self.inner_target == self.legacy_record.inner_target
            and self.outer_binding.verifies(self.retained_origin)
            and self.inner_binding.verifies(self.retained_origin)
            and self.outer_branch.primary == self.outer_binding.primary
            and self.inner_branch.primary == self.inner_binding.primary
            and self.outer_branch.verifies() and self.inner_branch.verifies()
            and self.outer_branch.source == self.source
            and self.inner_branch.source == self.source
            and self.outer_branch.target == self.outer_target
            and self.inner_branch.target == self.inner_target
            and self.outer_branch.legacy_bridge.legacy_step.rule
            is _legacy_base_rule(self.outer_rule)
            and self.inner_branch.legacy_bridge.legacy_step.rule
            is _legacy_base_rule(self.inner_rule)
            and self.branching_digest == _sha256(self.canonical_payload)
        )

    @property
    def provenance_image_digest(self) -> str:
        """Image of exact provenance after forgetting its legacy row label."""

        return _sha256((
            "work92-provenance-to-raw-branch-image-v1",
            legacy.term_key(self.source), legacy.term_key(self.outer_target),
            legacy.term_key(self.inner_target),
            self.outer_binding.primary.step_digest,
            self.inner_binding.primary.step_digest,
        ))


def _lift_legacy_scheme(
    scheme: legacy_completion.CriticalScheme,
    record_kind: str,
    record_index: int,
) -> LegacyLiftedBranching:
    if not scheme.origins:
        raise ValueError("a legacy record has no retained origin")
    origin = scheme.origins[0]
    outer_binding = _legacy_occurrence_binding(origin, LegacyBranchRole.OUTER)
    inner_binding = _legacy_occurrence_binding(origin, LegacyBranchRole.INNER)
    outer_reduction = _select_legacy_branch(
        scheme.source, scheme.outer_target, outer_binding
    )
    inner_reduction = _select_legacy_branch(
        scheme.source, scheme.inner_target, inner_binding
    )
    outer = _modulo_step_with_legacy_bridge(
        compile_equality(scheme.source, outer_binding.primary.source),
        outer_binding.primary,
        compile_equality(outer_binding.primary.target, scheme.outer_target),
        outer_reduction,
    )
    inner = _modulo_step_with_legacy_bridge(
        compile_equality(scheme.source, inner_binding.primary.source),
        inner_binding.primary,
        compile_equality(inner_binding.primary.target, scheme.inner_target),
        inner_reduction,
    )
    # The retained target is already the canonical StepAC endpoint.  Refuse
    # to hide a future drift behind AC equivalence in this transport table.
    if outer.target != scheme.outer_target or inner.target != scheme.inner_target:
        raise ValueError("legacy target drifted during the raw E-R-E lift")
    provisional = LegacyLiftedBranching(
        record_kind, record_index, scheme.outer_rule, scheme.inner_rule,
        scheme.occurrence, scheme.unifier, scheme,
        _legacy_scheme_digest(scheme), origin, outer_binding, inner_binding,
        scheme.source,
        scheme.outer_target, scheme.inner_target, outer, inner, "",
    )
    result = LegacyLiftedBranching(
        provisional.record_kind, provisional.record_index,
        provisional.outer_rule, provisional.inner_rule,
        provisional.occurrence, provisional.unifier, provisional.legacy_record,
        provisional.legacy_record_digest, provisional.retained_origin,
        provisional.outer_binding, provisional.inner_binding,
        provisional.source,
        provisional.outer_target, provisional.inner_target,
        provisional.outer_branch, provisional.inner_branch,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("legacy critical branching lift failed replay")
    return result


@dataclass(frozen=True, slots=True)
class ProofProducingLegacyJoin:
    scheme_index: int
    branching_digest: str
    legacy_join: legacy_completion.JoinCertificate
    left: RawNormalizationCertificate
    right: RawNormalizationCertificate
    common_target: legacy.Term
    endpoint_join_only: bool
    filler_cell: None
    join_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-proof-producing-legacy-join-v1", self.scheme_index,
            self.branching_digest, self.legacy_join,
            self.left.normalization_digest, self.right.normalization_digest,
            legacy.term_key(self.common_target), self.endpoint_join_only,
            self.filler_cell,
        )

    def verifies(self, branching: LegacyLiftedBranching) -> bool:
        legacy_valid = False
        try:
            legacy_valid = legacy_completion.validate_join_certificate(
                branching.legacy_record, self.legacy_join, self.scheme_index
            )
        except (TypeError, ValueError):
            legacy_valid = False
        return (
            type(branching) is LegacyLiftedBranching and branching.verifies()
            and branching.record_kind == "alpha-ac-scheme"
            and branching.record_index == self.scheme_index
            and branching.branching_digest == self.branching_digest
            and self.legacy_join.scheme_index == self.scheme_index
            and legacy_valid
            and self.left.legacy_reductions == self.legacy_join.left_path
            and self.right.legacy_reductions == self.legacy_join.right_path
            and self.left.verifies() and self.right.verifies()
            and self.left.source == branching.outer_target
            and self.right.source == branching.inner_target
            and self.left.normal_form == self.common_target
            and self.right.normal_form == self.common_target
            and self.legacy_join.common_target == self.common_target
            and self.endpoint_join_only is True
            and self.filler_cell is None
            and self.join_digest == _sha256(self.canonical_payload)
        )


def _lift_legacy_join(
    branching: LegacyLiftedBranching,
    certificate: legacy_completion.JoinCertificate,
) -> ProofProducingLegacyJoin:
    left = _normalization_from_path(
        branching.outer_target, certificate.left_path,
        certificate.common_target,
    )
    right = _normalization_from_path(
        branching.inner_target, certificate.right_path,
        certificate.common_target,
    )
    provisional = ProofProducingLegacyJoin(
        branching.record_index, branching.branching_digest, certificate,
        left, right, certificate.common_target, True, None, "",
    )
    result = ProofProducingLegacyJoin(
        provisional.scheme_index, provisional.branching_digest,
        provisional.legacy_join, provisional.left, provisional.right,
        provisional.common_target, provisional.endpoint_join_only,
        provisional.filler_cell, _sha256(provisional.canonical_payload),
    )
    if not result.verifies(branching):
        raise AssertionError("proof-producing legacy join failed replay")
    return result


@dataclass(frozen=True, slots=True)
class LegacyTransportRow:
    record_kind: str
    record_index: int
    scheme_index: int
    legacy_record_digest: str
    status: LiftStatus
    lifted: LegacyLiftedBranching | None
    join: ProofProducingLegacyJoin | None
    failure: NamedLiftFailure | None
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-legacy-transport-row-v1", self.record_kind,
            self.record_index, self.scheme_index, self.status.value,
            self.legacy_record_digest,
            None if self.lifted is None else self.lifted.branching_digest,
            None if self.join is None else self.join.join_digest,
            None if self.failure is None else self.failure.failure_digest,
        )

    def verifies(self) -> bool:
        shape = (
            self.status is LiftStatus.LIFTED
            and self.lifted is not None and self.lifted.verifies()
            and self.lifted.record_kind == self.record_kind
            and self.lifted.record_index == self.record_index
            and self.failure is None
            and (self.join is None if self.record_kind == "ordered-origin"
                 else self.join is not None
                 and self.join.scheme_index == self.scheme_index
                 and self.join.verifies(self.lifted))
        ) or (
            self.status is LiftStatus.NAMED_FAILURE
            and self.lifted is None and self.join is None
            and self.failure is not None and self.failure.verifies()
            and self.failure.record_kind == self.record_kind
            and self.failure.record_index == self.record_index
            and self.failure.legacy_record_digest == self.legacy_record_digest
        )
        return (
            self.record_kind in ("ordered-origin", "alpha-ac-scheme")
            and type(self.record_index) is int and self.record_index >= 0
            and type(self.scheme_index) is int and self.scheme_index >= 0
            and _is_digest(self.legacy_record_digest)
            and (self.lifted is None
                 or self.lifted.legacy_record_digest
                 == self.legacy_record_digest)
            and shape
            and self.row_digest == _sha256(self.canonical_payload)
        )


def _transport_row(
    record_kind: str,
    record_index: int,
    scheme_index: int,
    legacy_record_digest: str,
    lifted: LegacyLiftedBranching | None,
    join: ProofProducingLegacyJoin | None,
    failure: NamedLiftFailure | None,
) -> LegacyTransportRow:
    status = (LiftStatus.LIFTED if failure is None
              else LiftStatus.NAMED_FAILURE)
    provisional = LegacyTransportRow(
        record_kind, record_index, scheme_index, legacy_record_digest, status,
        lifted, join, failure, "",
    )
    result = LegacyTransportRow(
        provisional.record_kind, provisional.record_index,
        provisional.scheme_index, provisional.legacy_record_digest,
        provisional.status, provisional.lifted,
        provisional.join, provisional.failure,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("legacy transport row failed replay")
    return result


@dataclass(frozen=True, slots=True)
class LegacyOrbitMap:
    scheme_index: int
    member_origin_indices: tuple[int, ...]
    member_origin_digests: tuple[str, ...]
    representative_scheme_digest: str
    quotient_relation: str
    stabilizer_scope: str
    stabilizer_words: tuple[str, ...]
    representative_source: legacy.Term
    orbit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-legacy-orbit-map-v1", self.scheme_index,
            self.member_origin_indices, self.quotient_relation,
            self.member_origin_digests, self.representative_scheme_digest,
            self.stabilizer_scope, self.stabilizer_words,
            legacy.term_key(self.representative_source),
        )

    def verifies(self) -> bool:
        return (
            type(self.scheme_index) is int and self.scheme_index >= 0
            and type(self.member_origin_indices) is tuple
            and bool(self.member_origin_indices)
            and tuple(sorted(self.member_origin_indices))
            == self.member_origin_indices
            and len(set(self.member_origin_indices))
            == len(self.member_origin_indices)
            and len(self.member_origin_digests)
            == len(self.member_origin_indices)
            and all(_is_digest(value) for value in self.member_origin_digests)
            and _is_digest(self.representative_scheme_digest)
            and self.quotient_relation
            == "legacy alpha-renaming + AC endpoints + branch exchange"
            and self.stabilizer_scope
            == "exact stabilizer in the declared two-element endpoint branch-exchange subgroup"
            and self.stabilizer_words in (
                ("identity",), ("identity", "branch-exchange"),
            )
            and self.orbit_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class LegacyTransportTable:
    origin_rows: tuple[LegacyTransportRow, ...]
    scheme_rows: tuple[LegacyTransportRow, ...]
    orbit_maps: tuple[LegacyOrbitMap, ...]
    origin_count_expected_from_rebuild: int
    scheme_count_expected_from_rebuild: int
    lifted_origin_count: int
    failed_origin_count: int
    lifted_scheme_count: int
    failed_scheme_count: int
    rebuilt_origin_inventory_digest: str
    rebuilt_scheme_inventory_digest: str
    raw_branch_image_count: int
    provenance_collision_fibre_count: int
    maximum_provenance_fibre_size: int
    distinct_provenance_claim: bool
    table_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-complete-legacy-transport-v1",
            tuple(row.row_digest for row in self.origin_rows),
            tuple(row.row_digest for row in self.scheme_rows),
            tuple(row.orbit_digest for row in self.orbit_maps),
            self.origin_count_expected_from_rebuild,
            self.scheme_count_expected_from_rebuild,
            self.lifted_origin_count, self.failed_origin_count,
            self.lifted_scheme_count, self.failed_scheme_count,
            self.rebuilt_origin_inventory_digest,
            self.rebuilt_scheme_inventory_digest,
            self.raw_branch_image_count,
            self.provenance_collision_fibre_count,
            self.maximum_provenance_fibre_size,
            self.distinct_provenance_claim,
        )

    def verifies(self) -> bool:
        rebuilt_origins = legacy_completion.strict_critical_origins()
        rebuilt_schemes = legacy_completion.strict_critical_schemes()
        origin_digests = tuple(
            _legacy_scheme_digest(row) for row in rebuilt_origins
        )
        scheme_digests = tuple(
            _legacy_scheme_digest(row) for row in rebuilt_schemes
        )
        images = Counter(
            row.lifted.provenance_image_digest
            for row in self.origin_rows if row.lifted is not None
        )
        origin_members = tuple(sorted(
            member for orbit in self.orbit_maps
            for member in orbit.member_origin_indices
        ))
        return (
            len(self.origin_rows) == self.origin_count_expected_from_rebuild
            and len(self.scheme_rows) == self.scheme_count_expected_from_rebuild
            and len(self.orbit_maps) == self.scheme_count_expected_from_rebuild
            and tuple(row.record_index for row in self.origin_rows)
            == tuple(range(len(self.origin_rows)))
            and tuple(row.record_index for row in self.scheme_rows)
            == tuple(range(len(self.scheme_rows)))
            and all(row.record_kind == "ordered-origin"
                    for row in self.origin_rows)
            and all(row.record_kind == "alpha-ac-scheme"
                    for row in self.scheme_rows)
            and tuple(row.legacy_record_digest for row in self.origin_rows)
            == origin_digests
            and tuple(row.legacy_record_digest for row in self.scheme_rows)
            == scheme_digests
            and all(
                row.scheme_index < len(rebuilt_schemes)
                and rebuilt_origins[row.record_index].origins[0]
                in rebuilt_schemes[row.scheme_index].origins
                for row in self.origin_rows
            )
            and all(row.scheme_index == row.record_index
                    for row in self.scheme_rows)
            and tuple(orbit.scheme_index for orbit in self.orbit_maps)
            == tuple(range(len(self.orbit_maps)))
            and origin_members == tuple(range(len(self.origin_rows)))
            and all(orbit.verifies() for orbit in self.orbit_maps)
            and all(
                orbit.representative_scheme_digest
                == scheme_digests[orbit.scheme_index]
                and orbit.member_origin_digests == tuple(
                    _legacy_origin_digest(
                        rebuilt_origins[index].origins[0]
                    ) for index in orbit.member_origin_indices
                )
                and frozenset(
                    rebuilt_origins[index].origins[0]
                    for index in orbit.member_origin_indices
                ) == frozenset(rebuilt_schemes[orbit.scheme_index].origins)
                and orbit.representative_source
                == rebuilt_schemes[orbit.scheme_index].source
                and orbit.stabilizer_words == (
                    ("identity", "branch-exchange")
                    if rebuilt_schemes[orbit.scheme_index].trivial
                    else ("identity",)
                )
                for orbit in self.orbit_maps
            )
            and all(row.verifies() for row in self.origin_rows + self.scheme_rows)
            and self.lifted_origin_count
            == sum(row.status is LiftStatus.LIFTED for row in self.origin_rows)
            and self.failed_origin_count
            == sum(row.status is LiftStatus.NAMED_FAILURE
                   for row in self.origin_rows)
            and self.lifted_scheme_count
            == sum(row.status is LiftStatus.LIFTED for row in self.scheme_rows)
            and self.failed_scheme_count
            == sum(row.status is LiftStatus.NAMED_FAILURE
                   for row in self.scheme_rows)
            and self.rebuilt_origin_inventory_digest
            == _sha256(("work92-rebuilt-origin-inventory-v1", origin_digests))
            and self.rebuilt_scheme_inventory_digest
            == _sha256(("work92-rebuilt-scheme-inventory-v1", scheme_digests))
            and self.raw_branch_image_count == len(images)
            and self.provenance_collision_fibre_count
            == sum(size > 1 for size in images.values())
            and self.maximum_provenance_fibre_size
            == max(images.values(), default=0)
            and self.distinct_provenance_claim is False
            and self.table_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def legacy_transport_table() -> LegacyTransportTable:
    origins = legacy_completion.strict_critical_origins()
    schemes = legacy_completion.strict_critical_schemes()
    joins, obstruction = legacy_completion.join_strict_schemes(schemes)
    if obstruction is not None or len(joins) != len(schemes):
        raise AssertionError("the frozen legacy scheme inventory no longer joins")

    origin_index = {
        scheme.origins[0]: index for index, scheme in enumerate(origins)
    }
    scheme_for_origin: dict[legacy_completion.CriticalOrigin, int] = {}
    orbit_maps: list[LegacyOrbitMap] = []
    for scheme_index, scheme in enumerate(schemes):
        members = tuple(sorted(origin_index[origin] for origin in scheme.origins))
        for origin in scheme.origins:
            if origin in scheme_for_origin:
                raise AssertionError("one legacy origin entered two quotient orbits")
            scheme_for_origin[origin] = scheme_index
        provisional_orbit = LegacyOrbitMap(
            scheme_index, members,
            tuple(_legacy_origin_digest(origins[index].origins[0])
                  for index in members),
            _legacy_scheme_digest(scheme),
            "legacy alpha-renaming + AC endpoints + branch exchange",
            "exact stabilizer in the declared two-element endpoint branch-exchange subgroup",
            (("identity", "branch-exchange") if scheme.trivial
             else ("identity",)),
            scheme.source, "",
        )
        orbit_maps.append(LegacyOrbitMap(
            provisional_orbit.scheme_index,
            provisional_orbit.member_origin_indices,
            provisional_orbit.member_origin_digests,
            provisional_orbit.representative_scheme_digest,
            provisional_orbit.quotient_relation,
            provisional_orbit.stabilizer_scope,
            provisional_orbit.stabilizer_words,
            provisional_orbit.representative_source,
            _sha256(provisional_orbit.canonical_payload),
        ))

    origin_rows: list[LegacyTransportRow] = []
    for index, origin_scheme in enumerate(origins):
        origin = origin_scheme.origins[0]
        scheme_index = scheme_for_origin[origin]
        try:
            replay = _replay_legacy_origin(origin)
            lifted = _lift_legacy_scheme(replay, "ordered-origin", index)
            origin_rows.append(_transport_row(
                "ordered-origin", index, scheme_index,
                _legacy_scheme_digest(replay), lifted, None, None
            ))
        except Exception as error:  # a serialized named failure, never a drop
            failure = _named_failure(
                "ordered-origin", index, _legacy_scheme_digest(origin_scheme),
                "raw branching lift", error
            )
            origin_rows.append(_transport_row(
                "ordered-origin", index, scheme_index,
                _legacy_scheme_digest(origin_scheme), None, None, failure,
            ))

    scheme_rows: list[LegacyTransportRow] = []
    for index, (scheme, join) in enumerate(zip(schemes, joins)):
        try:
            lifted = _lift_legacy_scheme(scheme, "alpha-ac-scheme", index)
            proof_join = _lift_legacy_join(lifted, join)
            scheme_rows.append(_transport_row(
                "alpha-ac-scheme", index, index,
                _legacy_scheme_digest(scheme), lifted, proof_join, None,
            ))
        except Exception as error:  # a serialized named failure, never a drop
            failure = _named_failure(
                "alpha-ac-scheme", index, _legacy_scheme_digest(scheme),
                "raw branching/join lift", error
            )
            scheme_rows.append(_transport_row(
                "alpha-ac-scheme", index, index,
                _legacy_scheme_digest(scheme), None, None, failure,
            ))

    image_counts = Counter(
        row.lifted.provenance_image_digest
        for row in origin_rows if row.lifted is not None
    )
    origin_inventory_digest = _sha256((
        "work92-rebuilt-origin-inventory-v1",
        tuple(row.legacy_record_digest for row in origin_rows),
    ))
    scheme_inventory_digest = _sha256((
        "work92-rebuilt-scheme-inventory-v1",
        tuple(row.legacy_record_digest for row in scheme_rows),
    ))
    provisional = LegacyTransportTable(
        tuple(origin_rows), tuple(scheme_rows), tuple(orbit_maps),
        len(origins), len(schemes),
        sum(row.status is LiftStatus.LIFTED for row in origin_rows),
        sum(row.status is LiftStatus.NAMED_FAILURE for row in origin_rows),
        sum(row.status is LiftStatus.LIFTED for row in scheme_rows),
        sum(row.status is LiftStatus.NAMED_FAILURE for row in scheme_rows),
        origin_inventory_digest, scheme_inventory_digest,
        len(image_counts), sum(size > 1 for size in image_counts.values()),
        max(image_counts.values(), default=0), False,
        "",
    )
    result = LegacyTransportTable(
        provisional.origin_rows, provisional.scheme_rows,
        provisional.orbit_maps, provisional.origin_count_expected_from_rebuild,
        provisional.scheme_count_expected_from_rebuild,
        provisional.lifted_origin_count, provisional.failed_origin_count,
        provisional.lifted_scheme_count, provisional.failed_scheme_count,
        provisional.rebuilt_origin_inventory_digest,
        provisional.rebuilt_scheme_inventory_digest,
        provisional.raw_branch_image_count,
        provisional.provenance_collision_fibre_count,
        provisional.maximum_provenance_fibre_size,
        provisional.distinct_provenance_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("complete legacy transport table failed replay")
    return result


# ---------------------------------------------------------------------------
# Exact hypothesis ledger, finite-Tietze interfaces, and P_AC bundle
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class SPresentationCertificate:
    family_definition: str
    primary_inclusions: tuple[ModuloStep, ...]
    proper_ere_witness: ModuloStep
    every_member_has_checked_decomposition: bool
    every_member_has_legacy_bridge: bool
    symbolic_termination: SymbolicTerminationCertificate
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-S-presentation-v1", self.family_definition,
            tuple(row.step_digest for row in self.primary_inclusions),
            self.proper_ere_witness.step_digest,
            self.every_member_has_checked_decomposition,
            self.every_member_has_legacy_bridge,
            self.symbolic_termination.certificate_digest,
        )

    def verifies(self) -> bool:
        return (
            self.family_definition
            == "S is the typed family of ModuloStep records E^top ; R ; E^top accepted by verifies()"
            and len(self.primary_inclusions) == len(R_SCHEMAS) == 4
            and all(row.verifies() for row in self.primary_inclusions)
            and tuple(row.primary.schema.rule for row in self.primary_inclusions)
            == tuple(PrimaryRule)
            and all(row.inclusion_kind == "R-in-S-empty-E"
                    for row in self.primary_inclusions)
            and self.proper_ere_witness.verifies()
            and self.proper_ere_witness.inclusion_kind
            == "proper-E-R-E-conjugate"
            and bool(self.proper_ere_witness.pre_equations.steps
                     or self.proper_ere_witness.post_equations.steps)
            and self.every_member_has_checked_decomposition is True
            and self.every_member_has_legacy_bridge is True
            and self.symbolic_termination.verifies()
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def s_presentation_certificate() -> SPresentationCertificate:
    generic = {
        name: legacy.Var(f"generic_{name}")
        for schema in R_SCHEMAS for name in schema.variables
    }
    inclusions = tuple(primary_in_s(raw_r_step(
        schema,
        RawSubstitution.from_mapping({
            name: generic[name] for name in schema.variables
        }),
    )) for schema in R_SCHEMAS)
    x = legacy.Var("proper_x")
    commute = raw_e_step(
        E_SCHEMAS[1], EquationDirection.FORWARD,
        RawSubstitution.from_mapping({"a": legacy.ZERO, "b": x}),
    )
    primary = raw_r_step(
        R_SCHEMAS[0], RawSubstitution.from_mapping({"x": x})
    )
    proper = modulo_step(
        e_top_path(commute.source, (commute,)), primary,
        e_top_path(primary.target, ()),
    )
    provisional = SPresentationCertificate(
        "S is the typed family of ModuloStep records E^top ; R ; E^top accepted by verifies()",
        inclusions, proper, True, True,
        symbolic_termination_certificate(), "",
    )
    result = SPresentationCertificate(
        provisional.family_definition, provisional.primary_inclusions,
        provisional.proper_ere_witness,
        provisional.every_member_has_checked_decomposition,
        provisional.every_member_has_legacy_bridge,
        provisional.symbolic_termination,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("S presentation certificate failed replay")
    return result


@dataclass(frozen=True, slots=True)
class CriticalInventoryCertificate:
    strict: tuple[RawStrictBranching, ...]
    mixed: tuple[RawMixedBranching, ...]
    strict_joins: tuple[RawJoinCertificate, ...]
    strict_count_from_rebuild: int
    mixed_count_from_rebuild: int
    indexed_scope: str
    inverse_etop_generators_indexed_separately: bool
    complete_for_declared_generator_cut: bool
    complete_for_all_ere_prefixes: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-independent-critical-inventory-v1",
            tuple(row.branching_digest for row in self.strict),
            tuple(row.branching_digest for row in self.mixed),
            tuple(row.join_digest for row in self.strict_joins),
            self.strict_count_from_rebuild, self.mixed_count_from_rebuild,
            self.indexed_scope, self.inverse_etop_generators_indexed_separately,
            self.complete_for_declared_generator_cut,
            self.complete_for_all_ere_prefixes,
        )

    def verifies(self) -> bool:
        return (
            self.strict == raw_strict_branchings()
            and self.mixed == raw_mixed_branchings()
            and self.strict_joins == raw_strict_joins()
            and self.strict_count_from_rebuild == len(self.strict)
            and self.mixed_count_from_rebuild == len(self.mixed)
            and tuple(row.index for row in self.strict)
            == tuple(range(len(self.strict)))
            and tuple(row.index for row in self.mixed)
            == tuple(range(len(self.mixed)))
            and all(row.verifies() for row in self.strict + self.mixed)
            and len(self.strict_joins) == len(self.strict)
            and all(join.verifies(branching)
                    for join, branching in zip(self.strict_joins, self.strict))
            and self.indexed_scope
            == "literal nonvariable overlaps of the four raw R generators and four forward oriented E generators"
            and self.inverse_etop_generators_indexed_separately is False
            and self.complete_for_declared_generator_cut is True
            and self.complete_for_all_ere_prefixes is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def critical_inventory_certificate() -> CriticalInventoryCertificate:
    strict, mixed, joins = (
        raw_strict_branchings(), raw_mixed_branchings(), raw_strict_joins()
    )
    provisional = CriticalInventoryCertificate(
        strict, mixed, joins, len(strict), len(mixed),
        "literal nonvariable overlaps of the four raw R generators and four forward oriented E generators",
        False, True, False, "",
    )
    result = CriticalInventoryCertificate(
        provisional.strict, provisional.mixed, provisional.strict_joins,
        provisional.strict_count_from_rebuild,
        provisional.mixed_count_from_rebuild, provisional.indexed_scope,
        provisional.inverse_etop_generators_indexed_separately,
        provisional.complete_for_declared_generator_cut,
        provisional.complete_for_all_ere_prefixes,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("independent critical inventory failed replay")
    return result


@dataclass(frozen=True, slots=True)
class HypothesisDisposition:
    identifier: str
    status: HypothesisStatus
    exact_scope: str
    evidence: str

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.status) is HypothesisStatus
            and type(self.exact_scope) is str and bool(self.exact_scope)
            and type(self.evidence) is str and bool(self.evidence)
        )


@lru_cache(maxsize=1)
def hypothesis_dispositions() -> tuple[HypothesisDisposition, ...]:
    return (
        HypothesisDisposition(
            "Etop-presents-legacy-AC", HypothesisStatus.PROVED,
            "all raw binary terms",
            "typed generator soundness plus the recursive compile_equality path constructor",
        ),
        HypothesisDisposition(
            "literal-oriented-E-termination", HypothesisStatus.FAILED,
            "the four displayed forward schemas under all substitutions",
            "oriented_e_two_cycle gives a+b -> b+a -> a+b using two forward ADD-comm instances",
        ),
        HypothesisDisposition(
            "literal-oriented-E-convergence", HypothesisStatus.FAILED,
            "the displayed orientation, not E^top",
            "termination is necessary and the exact forward two-cycle refutes it",
        ),
        HypothesisDisposition(
            "Etop-canonicalization-compiler", HypothesisStatus.PROVED,
            "symmetric groupoidal closure only",
            "e_normalization_path ends at ac_normalize and compile_equality composes with an inverse path",
        ),
        HypothesisDisposition(
            "symbolic-S-termination", HypothesisStatus.PROVED,
            "all raw substitutions and all typed one-hole contexts",
            "the W formulas strictly decrease on R and E^top preserves W",
        ),
        HypothesisDisposition(
            "finite-generator-critical-index", HypothesisStatus.PROVED,
            "literal nonvariable R/R and forward-E/R generator overlaps",
            "independent Robinson unification with raw addresses, singleton orbits, and identity stabilizers",
        ),
        HypothesisDisposition(
            "all-ERE-prefix-critical-index", HypothesisStatus.NOT_ESTABLISHED,
            "the full infinite typed family S subset E^top-R-E^top",
            "nonconvergent oriented E prevents reduction to the finite generator cut",
        ),
        HypothesisDisposition(
            "E-normalizing-P-and-diconvergence", HypothesisStatus.NOT_ESTABLISHED,
            "unrestricted symbolic P_AC",
            "symmetric E^top canonicalization is not an oriented-E normalization theorem",
        ),
        HypothesisDisposition(
            "coherent-extension-S(E)", HypothesisStatus.NOT_CONSTRUCTED,
            "unrestricted schematic ADD/MUL AC proofs",
            "Work 92 constructs paths and endpoint joins but no equation coherence cells",
        ),
        HypothesisDisposition(
            "Gamma-local-confluence-and-coherence", HypothesisStatus.NOT_ESTABLISHED,
            "strict plus mixed proof paths",
            "no mixed fillers are attached; Work 93 is the completion phase",
        ),
        HypothesisDisposition(
            "finite-derivation-type", HypothesisStatus.NOT_ESTABLISHED,
            "unrestricted P_AC",
            "endpoint joins do not provide a finite homotopy basis",
        ),
    )


@dataclass(frozen=True, slots=True)
class FiniteTietzeInterface:
    identifier: str
    source_presentation: str
    target_presentation: str
    candidate_generator_map: tuple[tuple[str, str], ...]
    candidate_relation_map: tuple[tuple[str, str], ...]
    certified_inverse_generator_map: tuple[tuple[str, str], ...]
    comparison_homotopies: tuple[str, ...]
    complete: bool
    transfer_claim: bool
    missing_requirements: tuple[str, ...]
    interface_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-finite-Tietze-interface-v1", self.identifier,
            self.source_presentation, self.target_presentation,
            self.candidate_generator_map, self.candidate_relation_map,
            self.certified_inverse_generator_map,
            self.comparison_homotopies, self.complete,
            self.transfer_claim, self.missing_requirements,
        )

    def verifies(self) -> bool:
        return (
            all(type(value) is str and bool(value) for value in (
                self.identifier, self.source_presentation,
                self.target_presentation,
            ))
            and type(self.complete) is bool and self.complete is False
            and type(self.transfer_claim) is bool
            and self.transfer_claim is False
            and not self.certified_inverse_generator_map
            and not self.comparison_homotopies
            and bool(self.missing_requirements)
            and self.interface_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def finite_tietze_interfaces() -> tuple[FiniteTietzeInterface, ...]:
    specs = (
        (
            "pac-to-legacy-StepAC", "raw P_AC", "legacy AC-class StepAC",
            tuple(
                (f"R.{schema.rule.value}",
                 f"StepAC.{PRIMARY_TO_LEGACY[schema.rule].value}")
                for schema in R_SCHEMAS
            ) + tuple(
                (f"E.{schema.generator.value}", schema.legacy_equation)
                for schema in E_SCHEMAS
            ),
            (
                ("E^top relation", "legacy AC equivalence"),
                ("S edge", "checked legacy StepAC bridge"),
            ),
            (
                "no proof-path-valued inverse from an AC quotient representative",
                "no comparison homotopies between raw equation paths",
            ),
        ),
        (
            "pac-to-geometric-total", "raw P_AC", "future G_total",
            (), (),
            (
                "G_total generators and relations are not yet frozen",
                "no inverse maps or comparison homotopies exist",
            ),
        ),
    )
    rows = []
    for identifier, source, target, generators, relations, missing in specs:
        provisional = FiniteTietzeInterface(
            identifier, source, target, generators, relations,
            (), (), False, False, missing, "",
        )
        row = FiniteTietzeInterface(
            provisional.identifier, provisional.source_presentation,
            provisional.target_presentation,
            provisional.candidate_generator_map,
            provisional.candidate_relation_map,
            provisional.certified_inverse_generator_map,
            provisional.comparison_homotopies, provisional.complete,
            provisional.transfer_claim, provisional.missing_requirements,
            _sha256(provisional.canonical_payload),
        )
        if not row.verifies():
            raise AssertionError("incomplete finite-Tietze interface malformed")
        rows.append(row)
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class FrozenSourceCertificate:
    ac_rewrite_sha256: str
    ac_completion_sha256: str
    coherence_modulo_sha256: str
    all_pins_match: bool

    def verifies(self) -> bool:
        return (
            self.ac_rewrite_sha256 == FROZEN_AC_REWRITE_SHA256
            and self.ac_completion_sha256 == FROZEN_AC_COMPLETION_SHA256
            and self.coherence_modulo_sha256 == FROZEN_COHERENCE_MODULO_SHA256
            and self.all_pins_match is True
            and _module_sha256(legacy) == self.ac_rewrite_sha256
            and _module_sha256(legacy_completion) == self.ac_completion_sha256
            and _module_sha256(legacy_coherence) == self.coherence_modulo_sha256
        )


@lru_cache(maxsize=1)
def frozen_source_certificate() -> FrozenSourceCertificate:
    values = (
        _module_sha256(legacy), _module_sha256(legacy_completion),
        _module_sha256(legacy_coherence),
    )
    result = FrozenSourceCertificate(
        values[0], values[1], values[2],
        values == (
            FROZEN_AC_REWRITE_SHA256,
            FROZEN_AC_COMPLETION_SHA256,
            FROZEN_COHERENCE_MODULO_SHA256,
        ),
    )
    if not result.verifies():
        raise AssertionError("a frozen Work-51/52/72 source pin changed")
    return result


@dataclass(frozen=True, slots=True)
class PACPresentation:
    name: str
    r_generators: tuple[RawRuleSchema, ...]
    e_generators: tuple[EquationSchema, ...]
    e_certificate: EquationPresentationCertificate
    s_certificate: SPresentationCertificate
    resource_management: ResourceManagementPresentation
    critical_inventory: CriticalInventoryCertificate
    legacy_transport: LegacyTransportTable
    e_two_cycle: OrientedETwoCycle
    dispositions: tuple[HypothesisDisposition, ...]
    tietze_interfaces: tuple[FiniteTietzeInterface, ...]
    source_pins: FrozenSourceCertificate
    endpoint_joins_are_cells: bool
    presentation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work92-P_AC-v1", self.name, self.r_generators,
            self.e_generators, self.e_certificate.certificate_digest,
            self.s_certificate.certificate_digest,
            self.resource_management.presentation_digest,
            self.critical_inventory.certificate_digest,
            self.legacy_transport.table_digest,
            self.e_two_cycle.cycle_digest, self.dispositions,
            tuple(row.interface_digest for row in self.tietze_interfaces),
            self.source_pins, self.endpoint_joins_are_cells,
        )

    def verifies(self) -> bool:
        return (
            self.name == "P_AC=(R,E,S)"
            and self.r_generators == R_SCHEMAS
            and self.e_generators == E_SCHEMAS
            and all(schema.verifies() for schema in self.r_generators)
            and all(schema.verifies() for schema in self.e_generators)
            and self.e_certificate.verifies()
            and self.s_certificate.verifies()
            and self.resource_management.verifies()
            and self.critical_inventory.verifies()
            and self.legacy_transport.verifies()
            and self.e_two_cycle.verifies()
            and all(row.verifies() for row in self.dispositions)
            and self.dispositions == hypothesis_dispositions()
            and all(row.verifies() for row in self.tietze_interfaces)
            and self.tietze_interfaces == finite_tietze_interfaces()
            and self.source_pins.verifies()
            and self.endpoint_joins_are_cells is False
            and self.presentation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_pac_presentation() -> PACPresentation:
    provisional = PACPresentation(
        "P_AC=(R,E,S)", R_SCHEMAS, E_SCHEMAS,
        equation_presentation_certificate(), s_presentation_certificate(),
        resource_management_presentation(), critical_inventory_certificate(),
        legacy_transport_table(), oriented_e_two_cycle(),
        hypothesis_dispositions(), finite_tietze_interfaces(),
        frozen_source_certificate(), False, "",
    )
    result = PACPresentation(
        provisional.name, provisional.r_generators, provisional.e_generators,
        provisional.e_certificate, provisional.s_certificate,
        provisional.resource_management, provisional.critical_inventory,
        provisional.legacy_transport, provisional.e_two_cycle,
        provisional.dispositions, provisional.tietze_interfaces,
        provisional.source_pins, provisional.endpoint_joins_are_cells,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("P_AC aggregate failed exact replay")
    return result


__all__ = [
    "FROZEN_AC_REWRITE_SHA256", "FROZEN_AC_COMPLETION_SHA256",
    "FROZEN_COHERENCE_MODULO_SHA256", "RawSubstitution", "raw_substitute",
    "AddressSlot", "OccurrenceAddress", "ROOT_ADDRESS", "subterm_at",
    "replace_at", "ContextFrameKind", "ContextFrame", "RawContext",
    "EMPTY_CONTEXT", "context_at", "TermGrade", "term_grade",
    "PrimaryRule", "RawRuleSchema", "R_SCHEMAS", "RawRStep", "raw_r_step",
    "EquationGenerator", "EquationDirection", "EquationSchema", "E_SCHEMAS",
    "RawEStep", "raw_e_step", "ETopPath", "e_top_path", "compose_e_paths",
    "e_normalization_path", "compile_equality", "LegacyStepBridge",
    "ModuloStep", "modulo_step", "primary_in_s", "lift_legacy_step",
    "lift_legacy_step_from_raw_source", "HorizontalSPath", "horizontal_s_path",
    "compose_s_paths", "lift_legacy_path", "SymbolicTerminationCertificate",
    "symbolic_termination_certificate", "ResourceCellKind", "ResourceCell",
    "ResourceUse",
    "PolygraphRuleTranslation", "ResourceManagementPresentation",
    "resource_management_presentation", "HypothesisStatus",
    "EquationPresentationCertificate", "equation_presentation_certificate",
    "OrientedETwoCycle", "oriented_e_two_cycle", "nonvariable_addresses",
    "FirstOrderUnifier", "first_order_unifier", "RawOrbitCertificate",
    "RawStrictBranching", "raw_strict_branchings", "MixedBranchKind",
    "RawMixedBranching", "raw_mixed_branchings", "RawNormalizationCertificate",
    "normalize_raw", "RawJoinCertificate", "join_raw_strict_branching",
    "raw_strict_joins", "LiftStatus", "NamedLiftFailure",
    "LegacyBranchRole", "LegacyOccurrenceBinding",
    "LegacyLiftedBranching", "ProofProducingLegacyJoin",
    "LegacyTransportRow", "LegacyOrbitMap", "LegacyTransportTable",
    "legacy_transport_table", "SPresentationCertificate",
    "s_presentation_certificate", "CriticalInventoryCertificate",
    "critical_inventory_certificate", "HypothesisDisposition",
    "hypothesis_dispositions", "FiniteTietzeInterface",
    "finite_tietze_interfaces", "FrozenSourceCertificate",
    "frozen_source_certificate", "PACPresentation", "build_pac_presentation",
]
