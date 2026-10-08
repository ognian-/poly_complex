"""Work 124: typed dimension-indexed equational geometry kernel.

This module is the executable surface for the first stage of the
``magma-per-dimension.md`` detour.  It deliberately separates four notions
of rank, supplies intrinsically sorted finite signatures and terms, evaluates
total and partial algebras with explicit definedness, checks a nondegenerate
three-level globular magma tower, and replays the exact hypotheses needed for
transport of identities.

The selected finite fixtures are evidence for the interfaces, not the only
valid objects.  No implication atlas, higher filler, EML compiler, chain
repair, geometric realization, ``Phi`` theorem, or Work-97 reconnection is
constructed here.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
from itertools import product
import json
from pathlib import Path
from typing import Callable, Iterable


__all__ = [
    "DIMENSIONAL_EQUATIONAL_IDENTIFIER",
    "IMMUTABLE_ROOT_COMMIT",
    "FROZEN_SOURCE_PINS",
    "RankKind",
    "OperationRole",
    "TermKind",
    "EvaluationStatus",
    "LawScope",
    "TransportDirection",
    "RankRef",
    "VariableDecl",
    "OperationSymbol",
    "FiniteSignature",
    "Term",
    "Law",
    "FiniteCarrier",
    "OperationRow",
    "OperationTable",
    "FiniteAlgebra",
    "ValuationEntry",
    "EvaluationResult",
    "CarrierMapRow",
    "FiniteAlgebraMap",
    "GlobularTowerCertificate",
    "OperationInterpretation",
    "TermInterpretation",
    "InterpretationCertificate",
    "TransportWitness",
    "TransportSuiteCertificate",
    "Work124DimensionalEquationalReport",
    "magma_signature",
    "partial_category_signature",
    "boolean_signature",
    "build_partial_category_algebra",
    "build_bit_tower",
    "build_transport_suite",
    "build_interpretation_certificate",
    "build_dimensional_equational_report",
    "evaluate_term",
    "strongly_satisfies_at",
    "strongly_satisfies",
    "translate_term",
]


DIMENSIONAL_EQUATIONAL_IDENTIFIER = (
    "Coh_poly/work124-dimension-indexed-equational-kernel/v1"
)
IMMUTABLE_ROOT_COMMIT = "94f3f619047176746d0155f31ec6dce429e13dbd"

# Phase 2 binds the formal Work-124 surface after it has compiled.  The
# placeholder is replaced before any release certificate is accepted.
WORK124_PHASE2_ENABLED = True
WORK124_LEAN_SOURCE_PATH = "env-lean/EnvLean/DimensionalEquational.lean"
WORK124_LEAN_SOURCE_SHA256 = (
    "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374"
)

FROZEN_SOURCE_PINS = (
    (
        "magma-per-dimension.md",
        "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87",
    ),
    (
        "apoly/ac_equation_proofs.py",
        "adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1",
    ),
    (
        "env-lean/EnvLean/ACProofPresentation.lean",
        "33b03b82648d92b8ac4db47c59a437694002c6b043ea6a103e32e8e97e2ec71f",
    ),
    (
        "apoly/typed_two_quotient.py",
        "c0abbc8a5a2fcd0a21f739c86c2785cd0fc329dac1c129e4a8c94381bc704134",
    ),
    (
        "env-lean/EnvLean/TypedTwoQuotient.lean",
        "17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60",
    ),
    (
        "apoly/bounded_globular_three_cell.py",
        "1db5412b880eecfdd55a010acf17cb5535c411bd8f3b7dce8571e34c0d4d261f",
    ),
    (
        "env-lean/EnvLean/BoundedGlobularThreeCell.lean",
        "2ff7b565c87518ac3b20f7a3b69cb17d432093c1d1ce33eba5f81303f7085dcf",
    ),
    (WORK124_LEAN_SOURCE_PATH, WORK124_LEAN_SOURCE_SHA256),
)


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
            "enum",
            f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    if type(value) is dict:
        rows = [[_typed(key), _typed(item)] for key, item in value.items()]
        rows.sort(key=lambda row: json.dumps(row[0], sort_keys=True))
        return ["dict", rows]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(payload: object) -> str:
    encoded = json.dumps(
        _typed(payload), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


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
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    if type(left) is dict:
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


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return False


def _pins_verify(pins: object = None) -> bool:
    actual = FROZEN_SOURCE_PINS if pins is None else pins
    if type(actual) is not tuple or not _exact(actual, FROZEN_SOURCE_PINS):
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
            for row in actual
        )
    except OSError:
        return False


def _release_boundary_verify() -> bool:
    return (
        type(IMMUTABLE_ROOT_COMMIT) is str
        and IMMUTABLE_ROOT_COMMIT
            == "94f3f619047176746d0155f31ec6dce429e13dbd"
        and WORK124_PHASE2_ENABLED is True
        and type(WORK124_LEAN_SOURCE_PATH) is str
        and WORK124_LEAN_SOURCE_PATH
            == "env-lean/EnvLean/DimensionalEquational.lean"
        and _is_sha256(WORK124_LEAN_SOURCE_SHA256)
        and WORK124_LEAN_SOURCE_SHA256
            == "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374"
        and FROZEN_SOURCE_PINS[-1]
            == (WORK124_LEAN_SOURCE_PATH, WORK124_LEAN_SOURCE_SHA256)
        and _pins_verify()
    )


class RankKind(str, Enum):
    GEOMETRIC = "geometric"
    REWRITE = "rewrite"
    REPRESENTATION = "representation"
    CHAIN_LINEARIZATION = "chain-linearization"


class OperationRole(str, Enum):
    SEMANTIC = "semantic-operation"
    BOUNDARY_STRUCTURE = "boundary-structure"
    CELL_COMPOSITION = "cell-composition"
    AGGREGATION = "carrier-aggregation"
    CHAIN_LINEARIZATION = "chain-linearization"


class TermKind(str, Enum):
    VARIABLE = "variable"
    APPLICATION = "application"


class EvaluationStatus(str, Enum):
    DEFINED = "defined"
    UNDEFINED = "undefined"


class LawScope(str, Enum):
    GENERAL = "all-models"
    FINITE = "all-finite-models"
    BOUNDED_PANEL = "bounded-finite-panel"


class TransportDirection(str, Enum):
    IMAGE = "source-theory-to-image"
    SURJECTIVE = "source-theory-to-target-under-surjectivity"
    INJECTIVE = "target-theory-to-source-under-injectivity"
    ISOMORPHIC = "theory-equivalence-under-isomorphism"
    NEGATIVE_NON_SURJECTIVE = "no-full-target-without-surjectivity"
    NEGATIVE_NON_INJECTIVE = "no-reflection-without-injectivity"
    NEGATIVE_NON_HOMOMORPHIC = "no-transport-without-homomorphism"
    NEGATIVE_PARTIAL_FORWARD = "no-partial-reflection-without-domain-exactness"


@dataclass(frozen=True, slots=True)
class RankRef:
    kind: RankKind
    level: int

    def verifies(self) -> bool:
        return (
            type(self) is RankRef
            and type(self.kind) is RankKind
            and type(self.level) is int
            and self.level >= 0
        )


@dataclass(frozen=True, slots=True)
class VariableDecl:
    identifier: str
    sort: str

    def verifies(self, sorts: tuple[str, ...]) -> bool:
        return (
            type(self) is VariableDecl
            and type(self.identifier) is str
            and bool(self.identifier)
            and type(self.sort) is str
            and self.sort in sorts
        )


@dataclass(frozen=True, slots=True)
class OperationSymbol:
    identifier: str
    input_sorts: tuple[str, ...]
    output_sort: str
    partial: bool
    role: OperationRole

    def verifies(self, sorts: tuple[str, ...]) -> bool:
        return (
            type(self) is OperationSymbol
            and type(self.identifier) is str
            and bool(self.identifier)
            and type(self.input_sorts) is tuple
            and all(type(item) is str and item in sorts
                    for item in self.input_sorts)
            and type(self.output_sort) is str
            and self.output_sort in sorts
            and type(self.partial) is bool
            and type(self.role) is OperationRole
        )


_SIGNATURE_VALID_CACHE: dict[str, "FiniteSignature"] = {}


@dataclass(frozen=True, slots=True)
class FiniteSignature:
    identifier: str
    sorts: tuple[str, ...]
    operations: tuple[OperationSymbol, ...]
    signature_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-finite-signature-v1",
            self.identifier,
            self.sorts,
            self.operations,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not FiniteSignature
            or not _is_sha256(self.signature_digest)
            or not _release_boundary_verify()
        ):
            return False
        cached = _SIGNATURE_VALID_CACHE.get(self.signature_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        valid = (
            type(self.identifier) is str
            and bool(self.identifier)
            and type(self.sorts) is tuple
            and bool(self.sorts)
            and all(type(sort) is str and bool(sort) for sort in self.sorts)
            and len(set(self.sorts)) == len(self.sorts)
            and type(self.operations) is tuple
            and all(operation.verifies(self.sorts)
                    for operation in self.operations)
            and len({operation.identifier for operation in self.operations})
                == len(self.operations)
            and self.signature_digest == _sha256(self.canonical_payload)
        )
        if valid:
            _SIGNATURE_VALID_CACHE[self.signature_digest] = self
        return valid

    def operation(self, identifier: str) -> OperationSymbol:
        matches = tuple(
            operation for operation in self.operations
            if operation.identifier == identifier
        )
        if len(matches) != 1:
            raise KeyError(identifier)
        return matches[0]


@dataclass(frozen=True, slots=True)
class Term:
    kind: TermKind
    sort: str
    symbol: str
    children: tuple["Term", ...]

    @staticmethod
    def variable(identifier: str, sort: str) -> "Term":
        return Term(TermKind.VARIABLE, sort, identifier, ())

    @staticmethod
    def application(
        signature: FiniteSignature,
        operation_identifier: str,
        children: tuple["Term", ...],
    ) -> "Term":
        if type(children) is not tuple:
            raise TypeError("term children must be one exact tuple")
        operation = signature.operation(operation_identifier)
        if len(children) != len(operation.input_sorts):
            raise ValueError("operation arity does not match term children")
        if any(
            type(child) is not Term or child.sort != expected
            for child, expected in zip(children, operation.input_sorts)
        ):
            raise TypeError("operation input sorts do not match term children")
        return Term(
            TermKind.APPLICATION,
            operation.output_sort,
            operation_identifier,
            children,
        )

    def verifies(
        self,
        signature: FiniteSignature,
        context: tuple[VariableDecl, ...],
    ) -> bool:
        if (
            type(self) is not Term
            or type(context) is not tuple
            or any(not variable.verifies(signature.sorts)
                    for variable in context)
            or len({variable.identifier for variable in context})
                != len(context)
        ):
            return False
        if self.kind is TermKind.VARIABLE:
            return (
                type(self.sort) is str
                and type(self.symbol) is str
                and type(self.children) is tuple
                and not self.children
                and any(
                    variable.identifier == self.symbol
                    and variable.sort == self.sort
                    for variable in context
                )
            )
        if self.kind is not TermKind.APPLICATION:
            return False
        try:
            operation = signature.operation(self.symbol)
        except KeyError:
            return False
        return (
            type(self.sort) is str
            and self.sort == operation.output_sort
            and type(self.symbol) is str
            and type(self.children) is tuple
            and len(self.children) == len(operation.input_sorts)
            and all(
                child.sort == expected
                and child.verifies(signature, context)
                for child, expected in zip(
                    self.children, operation.input_sorts
                )
            )
        )

    def operation_node_count(self) -> int:
        if type(self) is not Term:
            raise TypeError("operation count needs one exact Term")
        if self.kind is TermKind.VARIABLE:
            return 0
        return 1 + sum(child.operation_node_count() for child in self.children)


@dataclass(frozen=True, slots=True)
class Law:
    """A typed equation with model-scope metadata.

    ``scope`` classifies evidence about the equation; it is deliberately not
    part of :attr:`syntactic_key`.  Work 125 implication nodes key typed
    equation syntax separately and place general/finite/bounded scope on
    evidence edges, so the same equation is not duplicated as three nodes.
    """

    identifier: str
    variables: tuple[VariableDecl, ...]
    left: Term
    right: Term
    scope: LawScope

    @property
    def syntactic_key(self) -> tuple[object, ...]:
        return (self.variables, self.left, self.right)

    def verifies(self, signature: FiniteSignature) -> bool:
        return (
            type(self) is Law
            and type(self.identifier) is str
            and bool(self.identifier)
            and type(self.variables) is tuple
            and all(variable.verifies(signature.sorts)
                    for variable in self.variables)
            and len({variable.identifier for variable in self.variables})
                == len(self.variables)
            and type(self.left) is Term
            and type(self.right) is Term
            and self.left.sort == self.right.sort
            and self.left.verifies(signature, self.variables)
            and self.right.verifies(signature, self.variables)
            and type(self.scope) is LawScope
        )


@dataclass(frozen=True, slots=True)
class FiniteCarrier:
    sort: str
    elements: tuple[str, ...]

    def verifies(self, signature: FiniteSignature) -> bool:
        return (
            type(self) is FiniteCarrier
            and type(self.sort) is str
            and self.sort in signature.sorts
            and type(self.elements) is tuple
            and bool(self.elements)
            and all(type(element) is str and bool(element)
                    for element in self.elements)
            and len(set(self.elements)) == len(self.elements)
        )


@dataclass(frozen=True, slots=True)
class OperationRow:
    inputs: tuple[int, ...]
    status: EvaluationStatus
    output_index: int

    def verifies(
        self,
        input_sizes: tuple[int, ...],
        output_size: int,
        partial: bool,
    ) -> bool:
        return (
            type(self) is OperationRow
            and type(self.inputs) is tuple
            and len(self.inputs) == len(input_sizes)
            and all(
                type(index) is int and 0 <= index < size
                for index, size in zip(self.inputs, input_sizes)
            )
            and type(self.status) is EvaluationStatus
            and type(self.output_index) is int
            and (
                self.status is EvaluationStatus.DEFINED
                and 0 <= self.output_index < output_size
                or self.status is EvaluationStatus.UNDEFINED
                and partial
                and self.output_index == -1
            )
        )


@dataclass(frozen=True, slots=True)
class OperationTable:
    operation_identifier: str
    rows: tuple[OperationRow, ...]


_ALGEBRA_VALID_CACHE: dict[str, "FiniteAlgebra"] = {}


@dataclass(frozen=True, slots=True)
class FiniteAlgebra:
    identifier: str
    signature_digest: str
    carriers: tuple[FiniteCarrier, ...]
    operation_tables: tuple[OperationTable, ...]
    algebra_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-finite-algebra-v1",
            self.identifier,
            self.signature_digest,
            self.carriers,
            self.operation_tables,
        )

    def verifies(self, signature: FiniteSignature) -> bool:
        if (
            type(self) is not FiniteAlgebra
            or not _is_sha256(self.algebra_digest)
            or not _release_boundary_verify()
            or not signature.verifies()
            or self.signature_digest != signature.signature_digest
        ):
            return False
        cached = _ALGEBRA_VALID_CACHE.get(self.algebra_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: self._uncached_verifies(signature))

    def _uncached_verifies(self, signature: FiniteSignature) -> bool:
        if (
            type(self.identifier) is not str
            or not self.identifier
            or type(self.carriers) is not tuple
            or len(self.carriers) != len(signature.sorts)
            or tuple(carrier.sort for carrier in self.carriers)
                != signature.sorts
            or any(not carrier.verifies(signature) for carrier in self.carriers)
            or type(self.operation_tables) is not tuple
            or len(self.operation_tables) != len(signature.operations)
            or tuple(table.operation_identifier
                     for table in self.operation_tables)
                != tuple(operation.identifier
                         for operation in signature.operations)
        ):
            return False
        carrier_sizes = {
            carrier.sort: len(carrier.elements) for carrier in self.carriers
        }
        for operation, table in zip(
            signature.operations, self.operation_tables
        ):
            if type(table) is not OperationTable or type(table.rows) is not tuple:
                return False
            input_sizes = tuple(
                carrier_sizes[sort] for sort in operation.input_sorts
            )
            expected_inputs = tuple(product(*(range(size) for size in input_sizes)))
            if not input_sizes:
                expected_inputs = ((),)
            if tuple(row.inputs for row in table.rows) != expected_inputs:
                return False
            output_size = carrier_sizes[operation.output_sort]
            if any(
                not row.verifies(input_sizes, output_size, operation.partial)
                for row in table.rows
            ):
                return False
        valid = self.algebra_digest == _sha256(self.canonical_payload)
        if valid:
            _ALGEBRA_VALID_CACHE[self.algebra_digest] = self
        return valid

    def carrier(self, sort: str) -> FiniteCarrier:
        matches = tuple(row for row in self.carriers if row.sort == sort)
        if len(matches) != 1:
            raise KeyError(sort)
        return matches[0]

    def table(self, operation_identifier: str) -> OperationTable:
        matches = tuple(
            row for row in self.operation_tables
            if row.operation_identifier == operation_identifier
        )
        if len(matches) != 1:
            raise KeyError(operation_identifier)
        return matches[0]


@dataclass(frozen=True, slots=True)
class ValuationEntry:
    variable_identifier: str
    sort: str
    value_index: int


@dataclass(frozen=True, slots=True)
class EvaluationResult:
    status: EvaluationStatus
    sort: str
    value_index: int

    @staticmethod
    def defined(sort: str, value_index: int) -> "EvaluationResult":
        return EvaluationResult(EvaluationStatus.DEFINED, sort, value_index)

    @staticmethod
    def undefined(sort: str) -> "EvaluationResult":
        return EvaluationResult(EvaluationStatus.UNDEFINED, sort, -1)

    def verifies(self, algebra: FiniteAlgebra) -> bool:
        if (
            type(self) is not EvaluationResult
            or type(self.status) is not EvaluationStatus
            or type(self.sort) is not str
            or type(self.value_index) is not int
        ):
            return False
        size = len(algebra.carrier(self.sort).elements)
        return (
            self.status is EvaluationStatus.DEFINED
            and 0 <= self.value_index < size
            or self.status is EvaluationStatus.UNDEFINED
            and self.value_index == -1
        )


def _valuation_dict(
    valuation: tuple[ValuationEntry, ...],
    context: tuple[VariableDecl, ...],
    algebra: FiniteAlgebra,
) -> dict[str, ValuationEntry]:
    if (
        type(valuation) is not tuple
        or len(valuation) != len(context)
        or any(type(entry) is not ValuationEntry for entry in valuation)
        or tuple((entry.variable_identifier, entry.sort)
                 for entry in valuation)
            != tuple((variable.identifier, variable.sort)
                     for variable in context)
    ):
        raise TypeError("valuation must exactly follow the declared context")
    answer: dict[str, ValuationEntry] = {}
    for entry in valuation:
        size = len(algebra.carrier(entry.sort).elements)
        if type(entry.value_index) is not int or not 0 <= entry.value_index < size:
            raise ValueError("valuation index is outside its typed carrier")
        answer[entry.variable_identifier] = entry
    return answer


def _evaluate_unchecked(
    signature: FiniteSignature,
    algebra: FiniteAlgebra,
    term: Term,
    context: tuple[VariableDecl, ...],
    valuation: tuple[ValuationEntry, ...],
) -> EvaluationResult:
    values = _valuation_dict(valuation, context, algebra)

    def visit(node: Term) -> EvaluationResult:
        if node.kind is TermKind.VARIABLE:
            entry = values[node.symbol]
            return EvaluationResult.defined(node.sort, entry.value_index)
        operation = signature.operation(node.symbol)
        child_results = tuple(visit(child) for child in node.children)
        if any(result.status is EvaluationStatus.UNDEFINED
               for result in child_results):
            return EvaluationResult.undefined(operation.output_sort)
        inputs = tuple(result.value_index for result in child_results)
        table = algebra.table(operation.identifier)
        rows = tuple(row for row in table.rows if row.inputs == inputs)
        if len(rows) != 1:
            raise AssertionError("verified operation table lost one input row")
        row = rows[0]
        if row.status is EvaluationStatus.UNDEFINED:
            return EvaluationResult.undefined(operation.output_sort)
        return EvaluationResult.defined(operation.output_sort, row.output_index)

    return visit(term)


def evaluate_term(
    signature: FiniteSignature,
    algebra: FiniteAlgebra,
    term: Term,
    context: tuple[VariableDecl, ...],
    valuation: tuple[ValuationEntry, ...],
) -> EvaluationResult:
    if (
        not signature.verifies()
        or not algebra.verifies(signature)
        or not term.verifies(signature, context)
    ):
        raise ValueError("evaluation needs verified typed syntax and algebra")
    result = _evaluate_unchecked(signature, algebra, term, context, valuation)
    if not result.verifies(algebra):
        raise AssertionError("term evaluation produced an invalid result")
    return result


def _all_valuations(
    law: Law, algebra: FiniteAlgebra
) -> tuple[tuple[ValuationEntry, ...], ...]:
    ranges = tuple(
        range(len(algebra.carrier(variable.sort).elements))
        for variable in law.variables
    )
    indices = tuple(product(*ranges)) if ranges else ((),)
    return tuple(
        tuple(
            ValuationEntry(variable.identifier, variable.sort, value)
            for variable, value in zip(law.variables, row)
        )
        for row in indices
    )


def strongly_satisfies_at(
    signature: FiniteSignature,
    algebra: FiniteAlgebra,
    law: Law,
    valuation: tuple[ValuationEntry, ...],
) -> bool:
    if (
        not signature.verifies()
        or not algebra.verifies(signature)
        or not law.verifies(signature)
    ):
        return False
    try:
        left = _evaluate_unchecked(
            signature, algebra, law.left, law.variables, valuation
        )
        right = _evaluate_unchecked(
            signature, algebra, law.right, law.variables, valuation
        )
    except (AssertionError, IndexError, KeyError, TypeError, ValueError):
        return False
    return (
        left.status is EvaluationStatus.DEFINED
        and right.status is EvaluationStatus.DEFINED
        and left.sort == right.sort
        and type(left.value_index) is int
        and type(right.value_index) is int
        and left.value_index == right.value_index
    )


def strongly_satisfies(
    signature: FiniteSignature,
    algebra: FiniteAlgebra,
    law: Law,
    guard: tuple[tuple[ValuationEntry, ...], ...] | None = None,
) -> bool:
    if (
        not signature.verifies()
        or not algebra.verifies(signature)
        or not law.verifies(signature)
        or guard is not None and type(guard) is not tuple
    ):
        return False
    valuations = _all_valuations(law, algebra) if guard is None else guard
    return bool(valuations) and all(
        strongly_satisfies_at(signature, algebra, law, valuation)
        for valuation in valuations
    )


def _seal_signature(
    identifier: str,
    sorts: tuple[str, ...],
    operations: tuple[OperationSymbol, ...],
) -> FiniteSignature:
    provisional = FiniteSignature(identifier, sorts, operations, "")
    return replace(
        provisional, signature_digest=_sha256(provisional.canonical_payload)
    )


def _defined_row(inputs: tuple[int, ...], output: int) -> OperationRow:
    return OperationRow(inputs, EvaluationStatus.DEFINED, output)


def _undefined_row(inputs: tuple[int, ...]) -> OperationRow:
    return OperationRow(inputs, EvaluationStatus.UNDEFINED, -1)


def _seal_algebra(
    identifier: str,
    signature: FiniteSignature,
    carriers: tuple[FiniteCarrier, ...],
    tables: tuple[OperationTable, ...],
) -> FiniteAlgebra:
    provisional = FiniteAlgebra(
        identifier, signature.signature_digest, carriers, tables, ""
    )
    return replace(
        provisional, algebra_digest=_sha256(provisional.canonical_payload)
    )


def magma_signature() -> FiniteSignature:
    return _seal_signature(
        "work124-one-sorted-magma",
        ("U",),
        (
            OperationSymbol(
                "mul", ("U", "U"), "U", False, OperationRole.SEMANTIC
            ),
        ),
    )


def partial_category_signature() -> FiniteSignature:
    return _seal_signature(
        "work124-partial-category-signature",
        ("O", "A"),
        (
            OperationSymbol("src", ("A",), "O", False,
                            OperationRole.BOUNDARY_STRUCTURE),
            OperationSymbol("tgt", ("A",), "O", False,
                            OperationRole.BOUNDARY_STRUCTURE),
            OperationSymbol("id", ("O",), "A", False,
                            OperationRole.CELL_COMPOSITION),
            OperationSymbol("comp", ("A", "A"), "A", True,
                            OperationRole.CELL_COMPOSITION),
        ),
    )


def boolean_signature(partial_and: bool = False) -> FiniteSignature:
    if type(partial_and) is not bool:
        raise TypeError("partial_and must be one exact Boolean")
    return _seal_signature(
        "work124-boolean-not-and-partial" if partial_and
        else "work124-boolean-not-and",
        ("U",),
        (
            OperationSymbol("not", ("U",), "U", False,
                            OperationRole.SEMANTIC),
            OperationSymbol("and", ("U", "U"), "U", partial_and,
                            OperationRole.SEMANTIC),
        ),
    )


def _magma_algebra(
    identifier: str,
    elements: tuple[str, ...],
    outputs: tuple[int, ...],
    *,
    undefined_inputs: tuple[tuple[int, int], ...] = (),
) -> FiniteAlgebra:
    signature = magma_signature()
    size = len(elements)
    inputs = tuple(product(range(size), repeat=2))
    if len(outputs) != len(inputs):
        raise ValueError("magma output table has the wrong cardinality")
    rows = tuple(
        _undefined_row(pair) if pair in undefined_inputs
        else _defined_row(pair, output)
        for pair, output in zip(inputs, outputs)
    )
    if undefined_inputs:
        partial_operation = replace(signature.operations[0], partial=True)
        signature = _seal_signature(
            f"{signature.identifier}-partial", signature.sorts,
            (partial_operation,)
        )
    return _seal_algebra(
        identifier,
        signature,
        (FiniteCarrier("U", elements),),
        (OperationTable("mul", rows),),
    )


def _binary_table(
    identifier: str,
    size: int,
    operation: Callable[[int, int], int],
) -> FiniteAlgebra:
    if type(size) is not int or size <= 0:
        raise ValueError("binary table needs a positive exact size")
    outputs = tuple(operation(left, right)
                    for left, right in product(range(size), repeat=2))
    return _magma_algebra(
        identifier,
        tuple(str(index) for index in range(size)),
        outputs,
    )


# ---------------------------------------------------------------------------
# Exact finite fixtures and checked carrier maps


def _partial_magma_signature() -> FiniteSignature:
    return _seal_signature(
        "work124-one-sorted-partial-magma",
        ("U",),
        (
            OperationSymbol(
                "mul", ("U", "U"), "U", True, OperationRole.SEMANTIC
            ),
        ),
    )


def build_partial_category_algebra() -> FiniteAlgebra:
    """Return the two-object indiscrete category as an extensional table.

    Composition is partial on the ambient product of arrows and is defined
    exactly on composable pairs.  Arrow index ``2 * source + target`` is used
    only as a finite encoding; the displayed carrier labels retain the typed
    meaning.
    """

    signature = partial_category_signature()
    objects = FiniteCarrier("O", ("0", "1"))
    arrows = FiniteCarrier("A", ("0->0", "0->1", "1->0", "1->1"))
    src_rows = tuple(
        _defined_row((arrow,), arrow // 2) for arrow in range(4)
    )
    tgt_rows = tuple(
        _defined_row((arrow,), arrow % 2) for arrow in range(4)
    )
    id_rows = tuple(
        _defined_row((obj,), 2 * obj + obj) for obj in range(2)
    )
    comp_rows = tuple(
        _defined_row((left, right), 2 * (left // 2) + (right % 2))
        if left % 2 == right // 2
        else _undefined_row((left, right))
        for left, right in product(range(4), repeat=2)
    )
    return _seal_algebra(
        "work124-two-object-partial-category",
        signature,
        (objects, arrows),
        (
            OperationTable("src", src_rows),
            OperationTable("tgt", tgt_rows),
            OperationTable("id", id_rows),
            OperationTable("comp", comp_rows),
        ),
    )


def _magma_terms(
    signature: FiniteSignature,
) -> tuple[Term, Term, Term]:
    return tuple(
        Term.variable(identifier, "U") for identifier in ("x", "y", "z")
    )  # type: ignore[return-value]


def _magma_laws(signature: FiniteSignature) -> tuple[Law, Law, Law]:
    x, y, z = _magma_terms(signature)
    mul = lambda left, right: Term.application(
        signature, "mul", (left, right)
    )
    unary = (VariableDecl("x", "U"),)
    binary = (VariableDecl("x", "U"), VariableDecl("y", "U"))
    ternary = binary + (VariableDecl("z", "U"),)
    return (
        Law("idempotence", unary, mul(x, x), x, LawScope.GENERAL),
        Law("commutativity", binary, mul(x, y), mul(y, x),
            LawScope.GENERAL),
        Law("associativity", ternary, mul(mul(x, y), z),
            mul(x, mul(y, z)), LawScope.GENERAL),
    )


def _partial_category_laws(
    signature: FiniteSignature,
) -> tuple[Law, Law, Law, Law]:
    f = Term.variable("f", "A")
    g = Term.variable("g", "A")
    h = Term.variable("h", "A")
    comp = lambda left, right: Term.application(
        signature, "comp", (left, right)
    )
    src = lambda arrow: Term.application(signature, "src", (arrow,))
    tgt = lambda arrow: Term.application(signature, "tgt", (arrow,))
    identity = lambda obj: Term.application(signature, "id", (obj,))
    one = (VariableDecl("f", "A"),)
    three = (
        VariableDecl("f", "A"),
        VariableDecl("g", "A"),
        VariableDecl("h", "A"),
    )
    return (
        Law(
            "partial-category-associativity",
            three,
            comp(comp(f, g), h),
            comp(f, comp(g, h)),
            LawScope.GENERAL,
        ),
        Law(
            "partial-category-left-identity",
            one,
            comp(identity(src(f)), f),
            f,
            LawScope.GENERAL,
        ),
        Law(
            "partial-category-right-identity",
            one,
            comp(f, identity(tgt(f))),
            f,
            LawScope.GENERAL,
        ),
        Law(
            "partial-category-undefined-is-not-evidence",
            (VariableDecl("f", "A"), VariableDecl("g", "A")),
            comp(f, g),
            comp(f, g),
            LawScope.GENERAL,
        ),
    )


@dataclass(frozen=True, slots=True)
class CarrierMapRow:
    sort: str
    source_index: int
    target_index: int

    def verifies(
        self,
        source: FiniteAlgebra,
        target: FiniteAlgebra,
    ) -> bool:
        if (
            type(self) is not CarrierMapRow
            or type(self.sort) is not str
            or type(self.source_index) is not int
            or type(self.target_index) is not int
        ):
            return False
        return (
            0 <= self.source_index < len(source.carrier(self.sort).elements)
            and 0 <= self.target_index < len(target.carrier(self.sort).elements)
        )


@dataclass(frozen=True, slots=True)
class FiniteAlgebraMap:
    identifier: str
    source_algebra_digest: str
    target_algebra_digest: str
    rows: tuple[CarrierMapRow, ...]
    domain_exact: bool

    def _row_map(self) -> dict[tuple[str, int], int]:
        return {
            (row.sort, row.source_index): row.target_index
            for row in self.rows
        }

    def verifies(
        self,
        source: FiniteAlgebra,
        target: FiniteAlgebra,
        signature: FiniteSignature,
        *,
        require_homomorphism: bool = True,
    ) -> bool:
        if type(require_homomorphism) is not bool:
            return False
        return _fails_closed(
            lambda: self._verifies_unchecked(
                source, target, signature, require_homomorphism
            )
        )

    def _verifies_unchecked(
        self,
        source: FiniteAlgebra,
        target: FiniteAlgebra,
        signature: FiniteSignature,
        require_homomorphism: bool,
    ) -> bool:
        if (
            type(self) is not FiniteAlgebraMap
            or type(self.identifier) is not str
            or not self.identifier
            or type(self.source_algebra_digest) is not str
            or self.source_algebra_digest != source.algebra_digest
            or type(self.target_algebra_digest) is not str
            or self.target_algebra_digest != target.algebra_digest
            or type(self.rows) is not tuple
            or type(self.domain_exact) is not bool
            or not source.verifies(signature)
            or not target.verifies(signature)
        ):
            return False
        expected_keys = tuple(
            (sort, source_index)
            for sort in signature.sorts
            for source_index in range(len(source.carrier(sort).elements))
        )
        if (
            tuple((row.sort, row.source_index) for row in self.rows)
            != expected_keys
            or any(not row.verifies(source, target) for row in self.rows)
        ):
            return False
        if not require_homomorphism:
            return True
        row_map = self._row_map()
        for operation in signature.operations:
            source_table = source.table(operation.identifier)
            target_table = target.table(operation.identifier)
            target_rows = {row.inputs: row for row in target_table.rows}
            for source_row in source_table.rows:
                target_inputs = tuple(
                    row_map[(sort, value)]
                    for sort, value in zip(
                        operation.input_sorts, source_row.inputs
                    )
                )
                target_row = target_rows[target_inputs]
                if source_row.status is EvaluationStatus.UNDEFINED:
                    if (
                        self.domain_exact
                        and target_row.status is not EvaluationStatus.UNDEFINED
                    ):
                        return False
                    continue
                if (
                    target_row.status is not EvaluationStatus.DEFINED
                    or row_map[(operation.output_sort,
                                source_row.output_index)]
                        != target_row.output_index
                ):
                    return False
        return True

    def is_injective(
        self, source: FiniteAlgebra, target: FiniteAlgebra,
        signature: FiniteSignature,
    ) -> bool:
        if not self.verifies(source, target, signature,
                             require_homomorphism=False):
            return False
        mapping = self._row_map()
        return all(
            len({mapping[(sort, index)] for index in range(
                len(source.carrier(sort).elements)
            )}) == len(source.carrier(sort).elements)
            for sort in signature.sorts
        )

    def is_surjective(
        self, source: FiniteAlgebra, target: FiniteAlgebra,
        signature: FiniteSignature,
    ) -> bool:
        if not self.verifies(source, target, signature,
                             require_homomorphism=False):
            return False
        mapping = self._row_map()
        return all(
            {mapping[(sort, index)] for index in range(
                len(source.carrier(sort).elements)
            )} == set(range(len(target.carrier(sort).elements)))
            for sort in signature.sorts
        )

    def is_isomorphism(
        self, source: FiniteAlgebra, target: FiniteAlgebra,
        signature: FiniteSignature,
    ) -> bool:
        return (
            self.verifies(source, target, signature)
            and self.is_injective(source, target, signature)
            and self.is_surjective(source, target, signature)
            and self.domain_exact
        )


def _seal_map(
    identifier: str,
    source: FiniteAlgebra,
    target: FiniteAlgebra,
    images: tuple[tuple[int, ...], ...],
    signature: FiniteSignature,
    *,
    domain_exact: bool = True,
) -> FiniteAlgebraMap:
    if len(images) != len(signature.sorts):
        raise ValueError("one carrier image tuple is required per sort")
    rows = tuple(
        CarrierMapRow(sort, source_index, target_index)
        for sort, sort_images in zip(signature.sorts, images)
        for source_index, target_index in enumerate(sort_images)
    )
    return FiniteAlgebraMap(
        identifier,
        source.algebra_digest,
        target.algebra_digest,
        rows,
        domain_exact,
    )


_TOWER_VALID_CACHE: dict[str, "GlobularTowerCertificate"] = {}


@dataclass(frozen=True, slots=True)
class GlobularTowerCertificate:
    identifier: str
    signature: FiniteSignature
    ranks: tuple[RankRef, ...]
    algebras: tuple[FiniteAlgebra, ...]
    source_one: FiniteAlgebraMap
    target_one: FiniteAlgebraMap
    source_two: FiniteAlgebraMap
    target_two: FiniteAlgebraMap
    carrier_sizes: tuple[int, ...]
    operation_row_count: int
    boundary_row_count: int
    homomorphism_pair_checks: int
    globularity_component_checks: int
    source_target_disagreements: tuple[int, int]
    tower_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-globular-tower-v1",
            self.identifier,
            self.signature,
            self.ranks,
            self.algebras,
            self.source_one,
            self.target_one,
            self.source_two,
            self.target_two,
            self.carrier_sizes,
            self.operation_row_count,
            self.boundary_row_count,
            self.homomorphism_pair_checks,
            self.globularity_component_checks,
            self.source_target_disagreements,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not GlobularTowerCertificate
            or not _is_sha256(self.tower_digest)
            or not _release_boundary_verify()
        ):
            return False
        cached = _TOWER_VALID_CACHE.get(self.tower_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        if (
            type(self.identifier) is not str
            or not self.identifier
            or type(self.signature) is not FiniteSignature
            or not self.signature.verifies()
            or not _exact(self.signature, magma_signature())
            or type(self.ranks) is not tuple
            or self.ranks != tuple(
                RankRef(RankKind.GEOMETRIC, level) for level in range(3)
            )
            or any(not rank.verifies() for rank in self.ranks)
            or type(self.algebras) is not tuple
            or len(self.algebras) != 3
            or any(type(algebra) is not FiniteAlgebra
                   or not algebra.verifies(self.signature)
                   for algebra in self.algebras)
        ):
            return False
        a0, a1, a2 = self.algebras
        maps = (
            (self.source_one, a1, a0),
            (self.target_one, a1, a0),
            (self.source_two, a2, a1),
            (self.target_two, a2, a1),
        )
        if any(
            type(mapping) is not FiniteAlgebraMap
            or not mapping.verifies(source, target, self.signature)
            or not mapping.is_surjective(source, target, self.signature)
            or mapping.is_injective(source, target, self.signature)
            for mapping, source, target in maps
        ):
            return False
        s1 = self.source_one._row_map()
        t1 = self.target_one._row_map()
        s2 = self.source_two._row_map()
        t2 = self.target_two._row_map()
        top_size = len(a2.carrier("U").elements)
        globular = all(
            s1[("U", s2[("U", value)])]
                == s1[("U", t2[("U", value)])]
            and t1[("U", s2[("U", value)])]
                == t1[("U", t2[("U", value)])]
            for value in range(top_size)
        )
        exact_metrics = (
            type(self.carrier_sizes) is tuple
            and self.carrier_sizes == (2, 8, 16)
            and type(self.operation_row_count) is int
            and self.operation_row_count == 324
            and type(self.boundary_row_count) is int
            and self.boundary_row_count == 48
            and type(self.homomorphism_pair_checks) is int
            and self.homomorphism_pair_checks == 640
            and type(self.globularity_component_checks) is int
            and self.globularity_component_checks == 32
            and type(self.source_target_disagreements) is tuple
            and self.source_target_disagreements == (4, 8)
        )
        valid = (
            globular
            and exact_metrics
            and self.tower_digest == _sha256(self.canonical_payload)
        )
        if valid:
            _TOWER_VALID_CACHE[self.tower_digest] = self
        return valid


def build_bit_tower() -> GlobularTowerCertificate:
    """Build the nondegenerate ``F2, F2^3, F2^4`` XOR tower."""

    signature = magma_signature()
    a0 = _binary_table("work124-xor-level-0", 2,
                       lambda left, right: left ^ right)
    a1 = _binary_table("work124-xor-level-1", 8,
                       lambda left, right: left ^ right)
    a2 = _binary_table("work124-xor-level-2", 16,
                       lambda left, right: left ^ right)
    s1_images = tuple((value >> 2) & 1 for value in range(8))
    t1_images = tuple((value >> 1) & 1 for value in range(8))
    s2_images = tuple(value >> 1 for value in range(16))
    t2_images = tuple(
        (((value >> 3) & 1) << 2)
        | (((value >> 2) & 1) << 1)
        | (value & 1)
        for value in range(16)
    )
    s1 = _seal_map("work124-s1", a1, a0, (s1_images,), signature)
    t1 = _seal_map("work124-t1", a1, a0, (t1_images,), signature)
    s2 = _seal_map("work124-s2", a2, a1, (s2_images,), signature)
    t2 = _seal_map("work124-t2", a2, a1, (t2_images,), signature)
    provisional = GlobularTowerCertificate(
        "work124-three-level-xor-globular-tower",
        signature,
        tuple(RankRef(RankKind.GEOMETRIC, level) for level in range(3)),
        (a0, a1, a2),
        s1,
        t1,
        s2,
        t2,
        (2, 8, 16),
        324,
        48,
        640,
        32,
        (
            sum(left != right for left, right in zip(s1_images, t1_images)),
            sum(left != right for left, right in zip(s2_images, t2_images)),
        ),
        "",
    )
    return replace(
        provisional, tower_digest=_sha256(provisional.canonical_payload)
    )


# ---------------------------------------------------------------------------
# Exact transport directions and sharp finite countermodels


def _law_by_identifier(
    laws: Iterable[Law], identifier: str,
) -> Law:
    matches = tuple(law for law in laws if law.identifier == identifier)
    if len(matches) != 1:
        raise KeyError(identifier)
    return matches[0]


def _law_holds_on_image(
    signature: FiniteSignature,
    target: FiniteAlgebra,
    law: Law,
    mapping: FiniteAlgebraMap,
) -> bool:
    image = {
        sort: {
            row.target_index for row in mapping.rows if row.sort == sort
        }
        for sort in signature.sorts
    }
    valuations = tuple(
        valuation
        for valuation in _all_valuations(law, target)
        if all(entry.value_index in image[entry.sort]
               for entry in valuation)
    )
    return bool(valuations) and all(
        strongly_satisfies_at(signature, target, law, valuation)
        for valuation in valuations
    )


def _first_failing_valuation(
    signature: FiniteSignature,
    algebra: FiniteAlgebra,
    law: Law,
) -> tuple[ValuationEntry, ...]:
    return next(
        (
            valuation for valuation in _all_valuations(law, algebra)
            if not strongly_satisfies_at(
                signature, algebra, law, valuation
            )
        ),
        (),
    )


@dataclass(frozen=True, slots=True)
class TransportWitness:
    identifier: str
    direction: TransportDirection
    law_identifier: str
    source: FiniteAlgebra
    target: FiniteAlgebra
    mapping: FiniteAlgebraMap
    source_satisfies: bool
    image_satisfies: bool
    target_satisfies: bool
    map_homomorphic: bool
    injective: bool
    surjective: bool
    domain_exact: bool
    failing_side: str
    failing_valuation: tuple[ValuationEntry, ...]

    def verifies(
        self,
        signature: FiniteSignature,
        law: Law,
    ) -> bool:
        if (
            type(self) is not TransportWitness
            or type(self.identifier) is not str
            or not self.identifier
            or type(self.direction) is not TransportDirection
            or type(self.law_identifier) is not str
            or self.law_identifier != law.identifier
            or type(self.source) is not FiniteAlgebra
            or type(self.target) is not FiniteAlgebra
            or type(self.mapping) is not FiniteAlgebraMap
            or any(type(flag) is not bool for flag in (
                self.source_satisfies,
                self.image_satisfies,
                self.target_satisfies,
                self.map_homomorphic,
                self.injective,
                self.surjective,
                self.domain_exact,
            ))
            or type(self.failing_side) is not str
            or self.failing_side not in ("", "source", "target")
            or type(self.failing_valuation) is not tuple
            or any(type(entry) is not ValuationEntry
                   for entry in self.failing_valuation)
            or not self.source.verifies(signature)
            or not self.target.verifies(signature)
            or not self.mapping.verifies(
                self.source, self.target, signature,
                require_homomorphism=False,
            )
        ):
            return False
        actual_hom = self.mapping.verifies(
            self.source, self.target, signature
        )
        actual = (
            strongly_satisfies(signature, self.source, law),
            _law_holds_on_image(
                signature, self.target, law, self.mapping
            ),
            strongly_satisfies(signature, self.target, law),
            actual_hom,
            self.mapping.is_injective(self.source, self.target, signature),
            self.mapping.is_surjective(self.source, self.target, signature),
            self.mapping.domain_exact,
        )
        declared = (
            self.source_satisfies,
            self.image_satisfies,
            self.target_satisfies,
            self.map_homomorphic,
            self.injective,
            self.surjective,
            self.domain_exact,
        )
        if not _exact(actual, declared):
            return False
        if self.failing_side == "":
            return self.failing_valuation == ()
        failing_algebra = (
            self.source if self.failing_side == "source" else self.target
        )
        return (
            bool(self.failing_valuation)
            and not strongly_satisfies_at(
                signature, failing_algebra, law, self.failing_valuation
            )
            and self.failing_valuation
                == _first_failing_valuation(signature, failing_algebra, law)
        )


_TRANSPORT_VALID_CACHE: dict[str, "TransportSuiteCertificate"] = {}


@dataclass(frozen=True, slots=True)
class TransportSuiteCertificate:
    identifier: str
    signature: FiniteSignature
    partial_signature: FiniteSignature
    law: Law
    partial_law: Law
    witnesses: tuple[TransportWitness, ...]
    theorem_directions: tuple[TransportDirection, ...]
    positive_witness_count: int
    countermodel_count: int
    transport_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-transport-suite-v1",
            self.identifier,
            self.signature,
            self.partial_signature,
            self.law,
            self.partial_law,
            self.witnesses,
            self.theorem_directions,
            self.positive_witness_count,
            self.countermodel_count,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not TransportSuiteCertificate
            or not _is_sha256(self.transport_digest)
            or not _release_boundary_verify()
        ):
            return False
        cached = _TRANSPORT_VALID_CACHE.get(self.transport_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        expected_directions = (
            TransportDirection.IMAGE,
            TransportDirection.SURJECTIVE,
            TransportDirection.INJECTIVE,
            TransportDirection.ISOMORPHIC,
            TransportDirection.NEGATIVE_NON_SURJECTIVE,
            TransportDirection.NEGATIVE_NON_INJECTIVE,
            TransportDirection.NEGATIVE_NON_HOMOMORPHIC,
            TransportDirection.NEGATIVE_PARTIAL_FORWARD,
        )
        if (
            type(self.identifier) is not str
            or not self.identifier
            or type(self.signature) is not FiniteSignature
            or not _exact(self.signature, magma_signature())
            or not self.signature.verifies()
            or type(self.partial_signature) is not FiniteSignature
            or not _exact(self.partial_signature, _partial_magma_signature())
            or not self.partial_signature.verifies()
            or type(self.law) is not Law
            or self.law != _law_by_identifier(
                _magma_laws(self.signature), "commutativity"
            )
            or not self.law.verifies(self.signature)
            or type(self.partial_law) is not Law
            or self.partial_law != _law_by_identifier(
                _magma_laws(self.partial_signature), "idempotence"
            )
            or not self.partial_law.verifies(self.partial_signature)
            or type(self.witnesses) is not tuple
            or len(self.witnesses) != 8
            or type(self.theorem_directions) is not tuple
            or self.theorem_directions != expected_directions[:4]
            or tuple(witness.direction for witness in self.witnesses)
                != expected_directions
            or type(self.positive_witness_count) is not int
            or self.positive_witness_count != 4
            or type(self.countermodel_count) is not int
            or self.countermodel_count != 4
        ):
            return False
        if any(
            not witness.verifies(
                self.partial_signature if witness.direction
                    is TransportDirection.NEGATIVE_PARTIAL_FORWARD
                else self.signature,
                self.partial_law if witness.direction
                    is TransportDirection.NEGATIVE_PARTIAL_FORWARD
                else self.law,
            )
            for witness in self.witnesses
        ):
            return False
        # Freeze the logical profile, not just the human-readable labels.
        expected_profiles = (
            (True, True, False, True, True, False, True),
            (True, True, True, True, False, True, True),
            (True, True, True, True, True, False, True),
            (True, True, True, True, True, True, True),
            (True, True, False, True, True, False, True),
            (False, True, True, True, False, True, True),
            (True, False, False, False, True, True, True),
            (False, True, True, True, True, True, False),
        )
        actual_profiles = tuple(
            (
                witness.source_satisfies,
                witness.image_satisfies,
                witness.target_satisfies,
                witness.map_homomorphic,
                witness.injective,
                witness.surjective,
                witness.domain_exact,
            )
            for witness in self.witnesses
        )
        valid = (
            _exact(actual_profiles, expected_profiles)
            and self.transport_digest == _sha256(self.canonical_payload)
        )
        if valid:
            _TRANSPORT_VALID_CACHE[self.transport_digest] = self
        return valid


def _make_transport_witness(
    identifier: str,
    direction: TransportDirection,
    signature: FiniteSignature,
    law: Law,
    source: FiniteAlgebra,
    target: FiniteAlgebra,
    mapping: FiniteAlgebraMap,
    failing_side: str = "",
) -> TransportWitness:
    failing_algebra = (
        source if failing_side == "source"
        else target if failing_side == "target"
        else None
    )
    return TransportWitness(
        identifier,
        direction,
        law.identifier,
        source,
        target,
        mapping,
        strongly_satisfies(signature, source, law),
        _law_holds_on_image(signature, target, law, mapping),
        strongly_satisfies(signature, target, law),
        mapping.verifies(source, target, signature),
        mapping.is_injective(source, target, signature),
        mapping.is_surjective(source, target, signature),
        mapping.domain_exact,
        failing_side,
        () if failing_algebra is None else _first_failing_valuation(
            signature, failing_algebra, law
        ),
    )


def build_transport_suite() -> TransportSuiteCertificate:
    signature = magma_signature()
    law = _law_by_identifier(_magma_laws(signature), "commutativity")

    singleton = _binary_table(
        "work124-singleton-magma", 1, lambda _left, _right: 0
    )
    left_zero = _binary_table(
        "work124-left-zero-magma", 2, lambda left, _right: left
    )
    max_two = _binary_table(
        "work124-two-chain-max", 2, lambda left, right: max(left, right)
    )
    max_three = _binary_table(
        "work124-three-chain-max", 3, lambda left, right: max(left, right)
    )
    min_two = _binary_table(
        "work124-renamed-two-chain-min", 2,
        lambda left, right: min(left, right),
    )
    xor_two = _binary_table(
        "work124-two-element-xor", 2, lambda left, right: left ^ right
    )

    non_surjective = _seal_map(
        "work124-singleton-into-left-zero",
        singleton, left_zero, ((0,),), signature,
    )
    surjective = _seal_map(
        "work124-max-three-onto-max-two",
        max_three, max_two, ((0, 1, 1),), signature,
    )
    injective = _seal_map(
        "work124-max-two-into-max-three",
        max_two, max_three, ((0, 1),), signature,
    )
    isomorphic = _seal_map(
        "work124-max-two-to-renamed-min-two",
        max_two, min_two, ((1, 0),), signature,
    )
    collapse = _seal_map(
        "work124-left-zero-collapse",
        left_zero, singleton, ((0, 0),), signature,
    )
    nonhom = _seal_map(
        "work124-xor-to-left-zero-bijection",
        xor_two, left_zero, ((0, 1),), signature,
    )

    # The first four rows are the four theorem directions.  The image row is
    # deliberately repeated as the sharp non-surjective control, so the
    # positive theorem and the failure of its unwarranted strengthening are
    # both explicit records.
    witnesses = (
        _make_transport_witness(
            "image-preservation", TransportDirection.IMAGE,
            signature, law, singleton, left_zero, non_surjective,
            "target",
        ),
        _make_transport_witness(
            "surjective-descent", TransportDirection.SURJECTIVE,
            signature, law, max_three, max_two, surjective,
        ),
        _make_transport_witness(
            "injective-reflection", TransportDirection.INJECTIVE,
            signature, law, max_two, max_three, injective,
        ),
        _make_transport_witness(
            "isomorphic-invariance", TransportDirection.ISOMORPHIC,
            signature, law, max_two, min_two, isomorphic,
        ),
        _make_transport_witness(
            "non-surjective-full-target-countermodel",
            TransportDirection.NEGATIVE_NON_SURJECTIVE,
            signature, law, singleton, left_zero, non_surjective,
            "target",
        ),
        _make_transport_witness(
            "non-injective-reflection-countermodel",
            TransportDirection.NEGATIVE_NON_INJECTIVE,
            signature, law, left_zero, singleton, collapse,
            "source",
        ),
        _make_transport_witness(
            "nonhomomorphic-bijection-countermodel",
            TransportDirection.NEGATIVE_NON_HOMOMORPHIC,
            signature, law, xor_two, left_zero, nonhom,
            "target",
        ),
    )

    partial_signature = _partial_magma_signature()
    partial_law = _law_by_identifier(
        _magma_laws(partial_signature), "idempotence"
    )
    undefined_source = _seal_algebra(
        "work124-singleton-everywhere-undefined",
        partial_signature,
        (FiniteCarrier("U", ("u",)),),
        (OperationTable("mul", (_undefined_row((0, 0)),)),),
    )
    defined_target = _seal_algebra(
        "work124-singleton-defined-product",
        partial_signature,
        (FiniteCarrier("U", ("v",)),),
        (OperationTable("mul", (_defined_row((0, 0), 0),)),),
    )
    forward_only = _seal_map(
        "work124-forward-only-partial-identity",
        undefined_source,
        defined_target,
        ((0,),),
        partial_signature,
        domain_exact=False,
    )
    witnesses += (
        _make_transport_witness(
            "partial-forward-reflection-countermodel",
            TransportDirection.NEGATIVE_PARTIAL_FORWARD,
            partial_signature,
            partial_law,
            undefined_source,
            defined_target,
            forward_only,
            "source",
        ),
    )
    provisional = TransportSuiteCertificate(
        "work124-exact-transport-directions",
        signature,
        partial_signature,
        law,
        partial_law,
        witnesses,
        (
            TransportDirection.IMAGE,
            TransportDirection.SURJECTIVE,
            TransportDirection.INJECTIVE,
            TransportDirection.ISOMORPHIC,
        ),
        4,
        4,
        "",
    )
    return replace(
        provisional,
        transport_digest=_sha256(provisional.canonical_payload),
    )


# ---------------------------------------------------------------------------
# Term-valued signature interpretations and evaluator squares


@dataclass(frozen=True, slots=True)
class OperationInterpretation:
    source_operation_identifier: str
    parameters: tuple[VariableDecl, ...]
    target_term: Term

    def verifies(
        self,
        source: FiniteSignature,
        target: FiniteSignature,
        sort_map: dict[str, str],
    ) -> bool:
        if (
            type(self) is not OperationInterpretation
            or type(self.source_operation_identifier) is not str
            or type(self.parameters) is not tuple
            or type(self.target_term) is not Term
        ):
            return False
        try:
            operation = source.operation(self.source_operation_identifier)
        except KeyError:
            return False
        expected_parameters = tuple(
            VariableDecl(f"p{index}", sort_map[sort])
            for index, sort in enumerate(operation.input_sorts)
        )
        return (
            self.parameters == expected_parameters
            and self.target_term.sort == sort_map[operation.output_sort]
            and self.target_term.verifies(target, self.parameters)
        )


@dataclass(frozen=True, slots=True)
class TermInterpretation:
    identifier: str
    source_signature_digest: str
    target_signature_digest: str
    sort_rows: tuple[tuple[str, str], ...]
    operation_rows: tuple[OperationInterpretation, ...]

    def verifies(
        self,
        source: FiniteSignature,
        target: FiniteSignature,
    ) -> bool:
        if (
            type(self) is not TermInterpretation
            or type(self.identifier) is not str
            or not self.identifier
            or type(self.source_signature_digest) is not str
            or self.source_signature_digest != source.signature_digest
            or type(self.target_signature_digest) is not str
            or self.target_signature_digest != target.signature_digest
            or type(self.sort_rows) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not str
                or type(row[1]) is not str
                for row in self.sort_rows
            )
            or tuple(row[0] for row in self.sort_rows) != source.sorts
            or any(row[1] not in target.sorts for row in self.sort_rows)
            or type(self.operation_rows) is not tuple
            or tuple(row.source_operation_identifier
                     for row in self.operation_rows)
                != tuple(operation.identifier
                         for operation in source.operations)
        ):
            return False
        sort_map = dict(self.sort_rows)
        return all(
            row.verifies(source, target, sort_map)
            for row in self.operation_rows
        )


def _substitute_target_term(
    term: Term,
    replacements: dict[str, Term],
) -> Term:
    if term.kind is TermKind.VARIABLE:
        if term.symbol not in replacements:
            raise KeyError(term.symbol)
        replacement = replacements[term.symbol]
        if replacement.sort != term.sort:
            raise TypeError("interpretation substitution changed a sort")
        return replacement
    return Term(
        TermKind.APPLICATION,
        term.sort,
        term.symbol,
        tuple(
            _substitute_target_term(child, replacements)
            for child in term.children
        ),
    )


def translate_term(
    source: FiniteSignature,
    target: FiniteSignature,
    interpretation: TermInterpretation,
    term: Term,
    context: tuple[VariableDecl, ...],
) -> Term:
    if (
        not source.verifies()
        or not target.verifies()
        or not interpretation.verifies(source, target)
        or not term.verifies(source, context)
    ):
        raise ValueError("translation needs verified typed syntax")
    sort_map = dict(interpretation.sort_rows)
    operation_map = {
        row.source_operation_identifier: row
        for row in interpretation.operation_rows
    }

    def visit(node: Term) -> Term:
        if node.kind is TermKind.VARIABLE:
            return Term.variable(node.symbol, sort_map[node.sort])
        row = operation_map[node.symbol]
        translated_children = tuple(visit(child) for child in node.children)
        replacements = {
            parameter.identifier: child
            for parameter, child in zip(row.parameters, translated_children)
        }
        answer = _substitute_target_term(row.target_term, replacements)
        target_context = tuple(
            VariableDecl(variable.identifier, sort_map[variable.sort])
            for variable in context
        )
        if not answer.verifies(target, target_context):
            raise AssertionError("verified interpretation produced bad syntax")
        return answer

    return visit(term)


def _translate_law(
    source: FiniteSignature,
    target: FiniteSignature,
    interpretation: TermInterpretation,
    law: Law,
) -> Law:
    sort_map = dict(interpretation.sort_rows)
    target_context = tuple(
        VariableDecl(variable.identifier, sort_map[variable.sort])
        for variable in law.variables
    )
    return Law(
        f"translated-{law.identifier}",
        target_context,
        translate_term(source, target, interpretation, law.left,
                       law.variables),
        translate_term(source, target, interpretation, law.right,
                       law.variables),
        law.scope,
    )


@dataclass(frozen=True, slots=True)
class EvaluatorSquareRow:
    source_inputs: tuple[int, ...]
    source_result: EvaluationResult
    target_result: EvaluationResult


def _boolean_algebra(
    signature: FiniteSignature,
    identifier: str,
    *,
    missing_and_input: tuple[int, int] | None = None,
) -> FiniteAlgebra:
    not_rows = tuple(
        _defined_row((value,), 1 - value) for value in range(2)
    )
    and_rows = tuple(
        _undefined_row((left, right))
        if missing_and_input == (left, right)
        else _defined_row((left, right), left & right)
        for left, right in product(range(2), repeat=2)
    )
    return _seal_algebra(
        identifier,
        signature,
        (FiniteCarrier("U", ("false", "true")),),
        (
            OperationTable("not", not_rows),
            OperationTable("and", and_rows),
        ),
    )


def _or_interpretation(
    source: FiniteSignature,
    target: FiniteSignature,
    *,
    bad_and_only: bool = False,
) -> TermInterpretation:
    parameters = (
        VariableDecl("p0", "U"), VariableDecl("p1", "U")
    )
    p0 = Term.variable("p0", "U")
    p1 = Term.variable("p1", "U")
    conjunction = Term.application(target, "and", (p0, p1))
    if bad_and_only:
        template = conjunction
        identifier = "work124-bad-and-interpretation"
    else:
        not_p0 = Term.application(target, "not", (p0,))
        not_p1 = Term.application(target, "not", (p1,))
        inner = Term.application(target, "and", (not_p0, not_p1))
        template = Term.application(target, "not", (inner,))
        identifier = "work124-or-by-de-morgan-interpretation"
    return TermInterpretation(
        identifier,
        source.signature_digest,
        target.signature_digest,
        (("U", "U"),),
        (OperationInterpretation("mul", parameters, template),),
    )


def _interpretation_square_rows(
    source_signature: FiniteSignature,
    target_signature: FiniteSignature,
    source_algebra: FiniteAlgebra,
    target_algebra: FiniteAlgebra,
    interpretation: TermInterpretation,
) -> tuple[EvaluatorSquareRow, ...]:
    x, y, _z = _magma_terms(source_signature)
    context = (VariableDecl("x", "U"), VariableDecl("y", "U"))
    source_term = Term.application(source_signature, "mul", (x, y))
    target_term = translate_term(
        source_signature, target_signature, interpretation,
        source_term, context,
    )
    rows = []
    for left, right in product(range(2), repeat=2):
        valuation = (
            ValuationEntry("x", "U", left),
            ValuationEntry("y", "U", right),
        )
        rows.append(EvaluatorSquareRow(
            (left, right),
            evaluate_term(source_signature, source_algebra, source_term,
                          context, valuation),
            evaluate_term(target_signature, target_algebra, target_term,
                          context, valuation),
        ))
    return tuple(rows)


_INTERPRETATION_VALID_CACHE: dict[str, "InterpretationCertificate"] = {}


@dataclass(frozen=True, slots=True)
class InterpretationCertificate:
    identifier: str
    source_signature: FiniteSignature
    target_signature: FiniteSignature
    source_algebra: FiniteAlgebra
    target_algebra: FiniteAlgebra
    interpretation: TermInterpretation
    carrier_rows: tuple[CarrierMapRow, ...]
    evaluator_rows: tuple[EvaluatorSquareRow, ...]
    translated_law_identifiers: tuple[str, ...]
    translated_valuation_count: int
    template_operation_node_count: int
    bad_interpretation_mismatches: int
    partial_definedness_mismatches: int
    interpretation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-interpretation-certificate-v1",
            self.identifier,
            self.source_signature,
            self.target_signature,
            self.source_algebra,
            self.target_algebra,
            self.interpretation,
            self.carrier_rows,
            self.evaluator_rows,
            self.translated_law_identifiers,
            self.translated_valuation_count,
            self.template_operation_node_count,
            self.bad_interpretation_mismatches,
            self.partial_definedness_mismatches,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not InterpretationCertificate
            or not _is_sha256(self.interpretation_digest)
            or not _release_boundary_verify()
        ):
            return False
        cached = _INTERPRETATION_VALID_CACHE.get(self.interpretation_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        if (
            type(self.identifier) is not str
            or not self.identifier
            or type(self.source_signature) is not FiniteSignature
            or not _exact(self.source_signature, magma_signature())
            or not self.source_signature.verifies()
            or type(self.target_signature) is not FiniteSignature
            or not _exact(self.target_signature, boolean_signature())
            or not self.target_signature.verifies()
            or type(self.source_algebra) is not FiniteAlgebra
            or not self.source_algebra.verifies(self.source_signature)
            or type(self.target_algebra) is not FiniteAlgebra
            or not self.target_algebra.verifies(self.target_signature)
            or type(self.interpretation) is not TermInterpretation
            or not self.interpretation.verifies(
                self.source_signature, self.target_signature
            )
            or not _exact(
                self.interpretation,
                _or_interpretation(
                    self.source_signature, self.target_signature
                ),
            )
            or type(self.carrier_rows) is not tuple
            or self.carrier_rows != (
                CarrierMapRow("U", 0, 0), CarrierMapRow("U", 1, 1)
            )
            or type(self.evaluator_rows) is not tuple
            or len(self.evaluator_rows) != 4
            or any(type(row) is not EvaluatorSquareRow
                   for row in self.evaluator_rows)
        ):
            return False
        recomputed_rows = _interpretation_square_rows(
            self.source_signature,
            self.target_signature,
            self.source_algebra,
            self.target_algebra,
            self.interpretation,
        )
        if (
            not _exact(self.evaluator_rows, recomputed_rows)
            or any(
                row.source_result.status is not EvaluationStatus.DEFINED
                or row.target_result.status is not EvaluationStatus.DEFINED
                or row.source_result.value_index
                    != row.target_result.value_index
                for row in self.evaluator_rows
            )
        ):
            return False
        source_laws = _magma_laws(self.source_signature)
        translated_laws = tuple(
            _translate_law(
                self.source_signature,
                self.target_signature,
                self.interpretation,
                law,
            )
            for law in source_laws
        )
        expected_law_ids = tuple(law.identifier for law in translated_laws)
        template = self.interpretation.operation_rows[0].target_term
        exact_metrics = (
            type(self.translated_law_identifiers) is tuple
            and self.translated_law_identifiers == expected_law_ids
            and all(strongly_satisfies(
                self.target_signature, self.target_algebra, law
            ) for law in translated_laws)
            and type(self.translated_valuation_count) is int
            and self.translated_valuation_count == 14
            and type(self.template_operation_node_count) is int
            and self.template_operation_node_count
                == template.operation_node_count() == 4
            and type(self.bad_interpretation_mismatches) is int
            and self.bad_interpretation_mismatches == 2
            and type(self.partial_definedness_mismatches) is int
            and self.partial_definedness_mismatches == 1
        )
        valid = (
            exact_metrics
            and self.interpretation_digest
                == _sha256(self.canonical_payload)
        )
        if valid:
            _INTERPRETATION_VALID_CACHE[self.interpretation_digest] = self
        return valid


def build_interpretation_certificate() -> InterpretationCertificate:
    source_signature = magma_signature()
    target_signature = boolean_signature()
    source_algebra = _binary_table(
        "work124-boolean-or-source", 2,
        lambda left, right: left | right,
    )
    target_algebra = _boolean_algebra(
        target_signature, "work124-boolean-not-and-target"
    )
    interpretation = _or_interpretation(
        source_signature, target_signature
    )
    rows = _interpretation_square_rows(
        source_signature,
        target_signature,
        source_algebra,
        target_algebra,
        interpretation,
    )

    bad_interpretation = _or_interpretation(
        source_signature, target_signature, bad_and_only=True
    )
    bad_rows = _interpretation_square_rows(
        source_signature,
        target_signature,
        source_algebra,
        target_algebra,
        bad_interpretation,
    )
    bad_mismatches = sum(
        row.source_result.status != row.target_result.status
        or row.source_result.value_index != row.target_result.value_index
        for row in bad_rows
    )

    partial_target_signature = boolean_signature(partial_and=True)
    partial_target = _boolean_algebra(
        partial_target_signature,
        "work124-partial-boolean-target",
        missing_and_input=(1, 1),
    )
    partial_interpretation = _or_interpretation(
        source_signature, partial_target_signature
    )
    partial_rows = _interpretation_square_rows(
        source_signature,
        partial_target_signature,
        source_algebra,
        partial_target,
        partial_interpretation,
    )
    partial_mismatches = sum(
        row.source_result.status != row.target_result.status
        or (
            row.source_result.status is EvaluationStatus.DEFINED
            and row.source_result.value_index
                != row.target_result.value_index
        )
        for row in partial_rows
    )
    translated_laws = tuple(
        _translate_law(
            source_signature, target_signature, interpretation, law
        )
        for law in _magma_laws(source_signature)
    )
    provisional = InterpretationCertificate(
        "work124-de-morgan-or-evaluator-square",
        source_signature,
        target_signature,
        source_algebra,
        target_algebra,
        interpretation,
        (CarrierMapRow("U", 0, 0), CarrierMapRow("U", 1, 1)),
        rows,
        tuple(law.identifier for law in translated_laws),
        sum(len(_all_valuations(law, target_algebra))
            for law in translated_laws),
        interpretation.operation_rows[0].target_term.operation_node_count(),
        bad_mismatches,
        partial_mismatches,
        "",
    )
    return replace(
        provisional,
        interpretation_digest=_sha256(provisional.canonical_payload),
    )


# ---------------------------------------------------------------------------
# Aggregate Work-124 certificate


def _partial_category_assoc_guard() -> tuple[
    tuple[ValuationEntry, ...], ...
]:
    rows = []
    for f, g, h in product(range(4), repeat=3):
        if f % 2 == g // 2 and g % 2 == h // 2:
            rows.append((
                ValuationEntry("f", "A", f),
                ValuationEntry("g", "A", g),
                ValuationEntry("h", "A", h),
            ))
    return tuple(rows)


_REPORT_VALID_CACHE: dict[str, "Work124DimensionalEquationalReport"] = {}


@dataclass(frozen=True, slots=True)
class Work124DimensionalEquationalReport:
    identifier: str
    immutable_root_commit: str
    rank_refs_at_one: tuple[RankRef, ...]
    magma_signature_certificate: FiniteSignature
    partial_category_signature_certificate: FiniteSignature
    partial_category_algebra: FiniteAlgebra
    tower: GlobularTowerCertificate
    transport: TransportSuiteCertificate
    interpretation: InterpretationCertificate
    partial_defined_compositions: int
    partial_undefined_compositions: int
    composable_triple_count: int
    guarded_associativity_holds: bool
    left_identity_holds: bool
    right_identity_holds: bool
    undefined_reflexive_rejected: bool
    selected_child_digests: tuple[str, ...]
    all_finite_magma_implications_classified: bool
    bounded_implication_atlas_complete: bool
    tower_relative_implication_atlas_complete: bool
    etp_cross_check_complete: bool
    ordinary_derivations_constructed: bool
    comparison_cells_attached: bool
    eml_compiler_constructed: bool
    rank_skip_repaired: bool
    geometric_realization_constructed: bool
    historical_audit_status_changed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work124-dimensional-equational-report-v1",
            self.identifier,
            self.immutable_root_commit,
            self.rank_refs_at_one,
            self.magma_signature_certificate,
            self.partial_category_signature_certificate,
            self.partial_category_algebra,
            self.tower,
            self.transport,
            self.interpretation,
            self.partial_defined_compositions,
            self.partial_undefined_compositions,
            self.composable_triple_count,
            self.guarded_associativity_holds,
            self.left_identity_holds,
            self.right_identity_holds,
            self.undefined_reflexive_rejected,
            self.selected_child_digests,
            self.all_finite_magma_implications_classified,
            self.bounded_implication_atlas_complete,
            self.tower_relative_implication_atlas_complete,
            self.etp_cross_check_complete,
            self.ordinary_derivations_constructed,
            self.comparison_cells_attached,
            self.eml_compiler_constructed,
            self.rank_skip_repaired,
            self.geometric_realization_constructed,
            self.historical_audit_status_changed,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Work124DimensionalEquationalReport
            or not _is_sha256(self.report_digest)
            or not _release_boundary_verify()
        ):
            return False
        cached = _REPORT_VALID_CACHE.get(self.report_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        exact_ranks = tuple(
            RankRef(kind, 1) for kind in (
                RankKind.GEOMETRIC,
                RankKind.REWRITE,
                RankKind.REPRESENTATION,
                RankKind.CHAIN_LINEARIZATION,
            )
        )
        if (
            type(self.identifier) is not str
            or self.identifier != DIMENSIONAL_EQUATIONAL_IDENTIFIER
            or type(self.immutable_root_commit) is not str
            or self.immutable_root_commit != IMMUTABLE_ROOT_COMMIT
            or type(self.rank_refs_at_one) is not tuple
            or self.rank_refs_at_one != exact_ranks
            or any(not rank.verifies() for rank in self.rank_refs_at_one)
            or len(set(self.rank_refs_at_one)) != 4
            or type(self.magma_signature_certificate)
                is not FiniteSignature
            or not self.magma_signature_certificate.verifies()
            or not _exact(
                self.magma_signature_certificate, magma_signature()
            )
            or type(self.partial_category_signature_certificate)
                is not FiniteSignature
            or not self.partial_category_signature_certificate.verifies()
            or not _exact(
                self.partial_category_signature_certificate,
                partial_category_signature(),
            )
            or type(self.partial_category_algebra) is not FiniteAlgebra
            or not self.partial_category_algebra.verifies(
                self.partial_category_signature_certificate
            )
            or type(self.tower) is not GlobularTowerCertificate
            or not self.tower.verifies()
            or type(self.transport) is not TransportSuiteCertificate
            or not self.transport.verifies()
            or type(self.interpretation) is not InterpretationCertificate
            or not self.interpretation.verifies()
        ):
            return False
        expected_children = (
            magma_signature().signature_digest,
            partial_category_signature().signature_digest,
            build_partial_category_algebra().algebra_digest,
            build_bit_tower().tower_digest,
            build_transport_suite().transport_digest,
            build_interpretation_certificate().interpretation_digest,
        )
        actual_children = (
            self.magma_signature_certificate.signature_digest,
            self.partial_category_signature_certificate.signature_digest,
            self.partial_category_algebra.algebra_digest,
            self.tower.tower_digest,
            self.transport.transport_digest,
            self.interpretation.interpretation_digest,
        )
        category_signature = self.partial_category_signature_certificate
        category_laws = _partial_category_laws(category_signature)
        assoc, left_identity, right_identity, undefined_reflexive = (
            category_laws
        )
        table = self.partial_category_algebra.table("comp")
        exact_metrics = (
            type(self.partial_defined_compositions) is int
            and self.partial_defined_compositions
                == sum(row.status is EvaluationStatus.DEFINED
                       for row in table.rows) == 8
            and type(self.partial_undefined_compositions) is int
            and self.partial_undefined_compositions
                == sum(row.status is EvaluationStatus.UNDEFINED
                       for row in table.rows) == 8
            and type(self.composable_triple_count) is int
            and self.composable_triple_count
                == len(_partial_category_assoc_guard()) == 16
            and type(self.guarded_associativity_holds) is bool
            and self.guarded_associativity_holds
                is strongly_satisfies(
                    category_signature,
                    self.partial_category_algebra,
                    assoc,
                    _partial_category_assoc_guard(),
                ) is True
            and type(self.left_identity_holds) is bool
            and self.left_identity_holds
                is strongly_satisfies(
                    category_signature,
                    self.partial_category_algebra,
                    left_identity,
                ) is True
            and type(self.right_identity_holds) is bool
            and self.right_identity_holds
                is strongly_satisfies(
                    category_signature,
                    self.partial_category_algebra,
                    right_identity,
                ) is True
            and type(self.undefined_reflexive_rejected) is bool
            and self.undefined_reflexive_rejected
                is (not strongly_satisfies(
                    category_signature,
                    self.partial_category_algebra,
                    undefined_reflexive,
                )) is True
            and type(self.selected_child_digests) is tuple
            and _exact(self.selected_child_digests, actual_children)
            and _exact(self.selected_child_digests, expected_children)
        )
        nonclaims = (
            self.all_finite_magma_implications_classified,
            self.bounded_implication_atlas_complete,
            self.tower_relative_implication_atlas_complete,
            self.etp_cross_check_complete,
            self.ordinary_derivations_constructed,
            self.comparison_cells_attached,
            self.eml_compiler_constructed,
            self.rank_skip_repaired,
            self.geometric_realization_constructed,
            self.historical_audit_status_changed,
        )
        valid = (
            exact_metrics
            and all(type(flag) is bool and flag is False
                    for flag in nonclaims)
            and self.report_digest == _sha256(self.canonical_payload)
        )
        if valid:
            _REPORT_VALID_CACHE[self.report_digest] = self
        return valid


def build_dimensional_equational_report(
) -> Work124DimensionalEquationalReport:
    magma = magma_signature()
    category_signature = partial_category_signature()
    category_algebra = build_partial_category_algebra()
    category_laws = _partial_category_laws(category_signature)
    assoc, left_identity, right_identity, undefined_reflexive = category_laws
    tower = build_bit_tower()
    transport = build_transport_suite()
    interpretation = build_interpretation_certificate()
    comp_rows = category_algebra.table("comp").rows
    selected_children = (
        magma.signature_digest,
        category_signature.signature_digest,
        category_algebra.algebra_digest,
        tower.tower_digest,
        transport.transport_digest,
        interpretation.interpretation_digest,
    )
    provisional = Work124DimensionalEquationalReport(
        DIMENSIONAL_EQUATIONAL_IDENTIFIER,
        IMMUTABLE_ROOT_COMMIT,
        tuple(
            RankRef(kind, 1) for kind in (
                RankKind.GEOMETRIC,
                RankKind.REWRITE,
                RankKind.REPRESENTATION,
                RankKind.CHAIN_LINEARIZATION,
            )
        ),
        magma,
        category_signature,
        category_algebra,
        tower,
        transport,
        interpretation,
        sum(row.status is EvaluationStatus.DEFINED for row in comp_rows),
        sum(row.status is EvaluationStatus.UNDEFINED for row in comp_rows),
        len(_partial_category_assoc_guard()),
        strongly_satisfies(
            category_signature, category_algebra, assoc,
            _partial_category_assoc_guard(),
        ),
        strongly_satisfies(
            category_signature, category_algebra, left_identity
        ),
        strongly_satisfies(
            category_signature, category_algebra, right_identity
        ),
        not strongly_satisfies(
            category_signature, category_algebra, undefined_reflexive
        ),
        selected_children,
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
    return replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
