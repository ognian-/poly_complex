"""Work 127: a domain-honest real EML compiler benchmark.

The target language has variables, the literal constant ``1``, and one
binary constructor

    E(a, b) = exp(a) - log(b).

It is interpreted over the ordinary reals with *partial* logarithm.  Thus an
``E`` node is strongly defined exactly when both children are strongly
defined and the value of its right child is positive.  This differs from an
extended-real implementation, a totalized logarithm, and the principal
complex branch.

The reusable surface factors compilation through three explicit layers:

``R0``
    typed elementary source terms;
``R1``
    guarded named helpers with exact domain and value certificates;
``R2``
    pure EML trees.

The released panel is deliberately small: identity, exponential, real
logarithm, negation, addition, multiplication, and reciprocal.  Multiplication
and reciprocal use strict-real-safe constructions rather than silently
relying on ``log(0) = -infinity`` or on a totalized logarithm.  This is a
definability/compiler result.  No rank skip, phantom attachment, geometric
cell, implication theorem, or optimality statement is made here.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import cmath
import hashlib
import json
import math
from pathlib import Path
from typing import Callable, Mapping, TypeAlias

from .dimensional_equational import RankKind, RankRef


__all__ = [
    "WORK127_IDENTIFIER",
    "IMMUTABLE_CAMPAIGN_ROOT",
    "WORK126_COMMIT",
    "FROZEN_SOURCE_PINS",
    "EXPECTED_SELECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST",
    "EXPECTED_COST_PROFILE",
    "COMPILER_REPRESENTATION_RANK",
    "SourceKind",
    "HelperKind",
    "SymbolicKind",
    "DomainRelation",
    "RangeFact",
    "RealEvaluationStatus",
    "RepresentationLayer",
    "SquareEvidenceKind",
    "SourceTerm",
    "SymbolicExpr",
    "DomainAtom",
    "DomainFormula",
    "EmlOne",
    "EmlVariable",
    "EmlNode",
    "EmlTerm",
    "GuardedTerm",
    "RealEvaluation",
    "EmlCost",
    "UpstreamSourceCommitment",
    "HelperDefinition",
    "EvaluatorSquareCertificate",
    "ExpansionCertificate",
    "CompilationCertificate",
    "HelperCertificate",
    "RepresentationControl",
    "NegativeControl",
    "Work127SafeEmlCompilerReport",
    "source_variable",
    "source_one",
    "source_apply",
    "eml_one",
    "eml_variable",
    "eml",
    "X",
    "L",
    "S",
    "G",
    "N",
    "A",
    "P",
    "M_base",
    "M_opt",
    "Sq",
    "R",
    "Q",
    "Inv_base",
    "Inv_opt",
    "reciprocal_positive",
    "reciprocal_negative",
    "source_domain",
    "factor_source",
    "expand_guarded",
    "compile_source_direct",
    "compile_with_certificate",
    "eml_term_digest",
    "eml_syntactically_equal",
    "compute_eml_cost",
    "evaluate_eml",
    "build_upstream_commitments",
    "build_helper_definitions",
    "build_helper_certificates",
    "build_selected_source_panel",
    "build_selected_compilation_certificates",
    "build_representation_controls",
    "build_negative_controls",
    "build_safe_eml_compiler_report",
    "verify_compilation_certificate",
    "verify_helper_certificate",
    "verify_safe_eml_compiler_report",
    "self_check",
]


WORK127_IDENTIFIER = "Coh_poly/work127-safe-real-eml-compiler/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK126_COMMIT = "b327f2c313636d10e1d61fb0316582e644473f42"

FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    (
        "magma-per-dimension.md",
        "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87",
    ),
    (
        "apoly/dimensional_equational.py",
        "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf",
    ),
    (
        "env-lean/EnvLean/DimensionalEquational.lean",
        "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374",
    ),
    (
        "work-126.md",
        "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff",
    ),
    (
        "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
    ),
    (
        "env-lean/EnvLean/ProofRelevantDerivations.lean",
        "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4",
    ),
    (
        "env-lean/EnvLean/SafeEMLCompiler.lean",
        "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c",
    ),
)


# Replaced after the live builders have been independently replayed.  These
# values freeze certificate payloads, never Python object identity.
EXPECTED_SELECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "c3b4303e5840a95f571cbbc83bdd2cbd120172fe94adde3f2a65a78b8d5dfe90",
    "af862bb37ea4307298317906a74425d8a2d633ac030ef1d6193d569d428dfc79",
    "26530baec2672106e1824b4e7096845424be795fbab25aca9898a64ee8cd4002",
    "00ccb9aa010afe4a47ade15c6d679e37553bbab745fa1a571c47c574a189cef9",
    "916431a6841934c180f5d75daeccf5c4255772fee70fcc8c65ed747301eb60bf",
    "b8345add1895c6d40b410f79419ca9fdb15ae4242480812e4fabeb21bd687f2a",
    "fdf124fc524f6a8769b53d60f24f03c285c9876467f5afa95f86532457dc3aef",
    "5905ae9aa03b02875109591d2957e2d5364aec994af5460ac273027f24430877",
)
EXPECTED_REPORT_DIGEST = (
    "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    """Canonical, type-tagged payload encoding used by every release seal."""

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
            [
                [field.name, _typed(getattr(value, field.name))]
                for field in fields(value)
            ],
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
    """Recursive equality that rejects bool/int and subclass substitutions."""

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
        RecursionError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return False


def _seal(value: object) -> object:
    if not is_dataclass(value) or not hasattr(value, "digest"):
        raise TypeError("only digest-bearing dataclasses can be sealed")
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type
        and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _pins_verify() -> bool:
    if (
        type(FROZEN_SOURCE_PINS) is not tuple
        or not _exact(
            FROZEN_SOURCE_PINS,
            (
                (
                    "magma-per-dimension.md",
                    "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87",
                ),
                (
                    "apoly/dimensional_equational.py",
                    "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf",
                ),
                (
                    "env-lean/EnvLean/DimensionalEquational.lean",
                    "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374",
                ),
                (
                    "work-126.md",
                    "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff",
                ),
                (
                    "apoly/proof_relevant_derivations.py",
                    "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
                ),
                (
                    "env-lean/EnvLean/ProofRelevantDerivations.lean",
                    "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4",
                ),
                (
                    "env-lean/EnvLean/SafeEMLCompiler.lean",
                    "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c",
                ),
            ),
        )
    ):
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
            for row in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


class SourceKind(Enum):
    VARIABLE = "variable"
    ONE = "one"
    ID = "id"
    EXP = "exp"
    LOG = "log"
    NEG = "neg"
    ADD = "add"
    MUL = "mul"
    INV = "inv"


class HelperKind(Enum):
    VARIABLE = "variable"
    ONE = "one"
    ID = "id"
    X = "X"
    L = "L"
    S = "S"
    G = "G"
    N = "N"
    A = "A"
    P = "P"
    M_BASE = "M_base"
    M_OPT = "M_opt"
    SQ = "Sq"
    R = "R"
    Q = "Q"
    INV_BASE = "Inv_base"
    INV_OPT = "Inv_opt"
    RECIPROCAL_POSITIVE = "reciprocal_positive"
    RECIPROCAL_NEGATIVE = "reciprocal_negative"


class SymbolicKind(Enum):
    VARIABLE = "variable"
    ONE = "one"
    EXP = "exp"
    LOG = "log"
    NEG = "neg"
    ADD = "add"
    SUB = "sub"
    MUL = "mul"
    INV = "inv"
    SQUARE = "square"


class DomainRelation(Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NONZERO = "nonzero"


class RangeFact(Enum):
    ANY_REAL = "any-real"
    STRICTLY_POSITIVE = "strictly-positive"
    NONNEGATIVE = "nonnegative"
    STRICTLY_NEGATIVE = "strictly-negative"


class RealEvaluationStatus(Enum):
    DEFINED = "defined"
    DOMAIN_UNDEFINED = "domain-undefined"
    NUMERIC_OVERFLOW = "numeric-overflow"
    MISSING_VARIABLE = "missing-variable"


class RepresentationLayer(Enum):
    R0_SOURCE = "R0-source"
    R1_GUARDED = "R1-guarded"
    R2_EML = "R2-eml"


class SquareEvidenceKind(Enum):
    FORMAL_THEOREM_NORMALIZED = "formal-theorem-normalized"


COMPILER_REPRESENTATION_RANK = RankRef(RankKind.REPRESENTATION, 1)


@dataclass(frozen=True, slots=True)
class SourceTerm:
    kind: SourceKind
    name: str | None
    arguments: tuple["SourceTerm", ...]


@dataclass(frozen=True, slots=True)
class SymbolicExpr:
    kind: SymbolicKind
    name: str | None
    arguments: tuple["SymbolicExpr", ...]


@dataclass(frozen=True, slots=True)
class DomainAtom:
    relation: DomainRelation
    expression: SymbolicExpr


@dataclass(frozen=True, slots=True)
class DomainFormula:
    """A conjunction; the empty tuple is the always-true domain."""

    atoms: tuple[DomainAtom, ...]


@dataclass(frozen=True, slots=True)
class EmlOne:
    pass


@dataclass(frozen=True, slots=True)
class EmlVariable:
    name: str


@dataclass(frozen=True, slots=True)
class EmlNode:
    left: "EmlTerm"
    right: "EmlTerm"


EmlTerm: TypeAlias = EmlOne | EmlVariable | EmlNode


@dataclass(frozen=True, slots=True)
class GuardedTerm:
    kind: HelperKind
    name: str | None
    arguments: tuple["GuardedTerm", ...]


@dataclass(frozen=True, slots=True)
class RealEvaluation:
    status: RealEvaluationStatus
    value: float | None
    failure_path: tuple[str, ...]
    detail: str


@dataclass(frozen=True, slots=True)
class EmlCost:
    operation_kind_count: int
    eml_gates: int
    rpn_tokens: int
    tree_depth: int
    hash_consed_eml_roots: int
    raw_domain_guards: int
    simplified_domain_guards: int
    rank_skip_cost: int | None
    phantom_count: int | None
    active_face_count: int | None
    chain_cost: int | None
    geometric_cost: int | None


@dataclass(frozen=True, slots=True)
class UpstreamSourceCommitment:
    identifier: str
    canonical_url: str
    version: str
    git_commit: str | None
    path: str | None
    sha256: str
    role: str
    caveat: str
    digest: str


@dataclass(frozen=True, slots=True)
class HelperDefinition:
    kind: HelperKind
    arity: int
    formula: str
    meaning: str
    exact_domain: str
    range_fact: RangeFact
    direct_dependencies: tuple[HelperKind, ...]
    proof_lemmas: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class EvaluatorSquareCertificate:
    identifier: str
    source_domain: DomainFormula
    target_domain: DomainFormula
    source_normal_form: SymbolicExpr
    target_normal_form: SymbolicExpr
    raw_target_domain_digest: str
    raw_target_guard_count: int
    evidence_kind: SquareEvidenceKind
    formal_theorems: tuple[str, ...]
    domains_exactly_equal: bool
    values_exactly_equal: bool
    proof_steps: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ExpansionCertificate:
    identifier: str
    r0_source_digest: str
    r1_guarded_digest: str
    direct_r2_digest: str
    factorized_r2_digest: str
    direct_equals_factorized_syntactically: bool
    source_layer: RepresentationLayer
    guarded_layer: RepresentationLayer
    target_layer: RepresentationLayer
    formal_syntax_theorem: str
    dependency_trace: tuple[HelperKind, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CompilationCertificate:
    identifier: str
    operation: SourceKind
    source: SourceTerm
    guarded: GuardedTerm
    target_digest: str
    cost: EmlCost
    evaluator_square: EvaluatorSquareCertificate
    expansion: ExpansionCertificate
    representation_rank: RankRef
    rank_skip_cost: int | None
    phantom_count: int | None
    active_face_count: int | None
    chain_cost: int | None
    geometric_cost: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class HelperCertificate:
    identifier: str
    kind: HelperKind
    inputs: tuple[str, ...]
    target_digest: str
    exact_domain: DomainFormula
    normal_form: SymbolicExpr
    range_fact: RangeFact
    cost: EmlCost
    dependency_trace: tuple[HelperKind, ...]
    evaluator_square: EvaluatorSquareCertificate
    representation_rank: RankRef
    rank_skip_cost: int | None
    phantom_count: int | None
    active_face_count: int | None
    chain_cost: int | None
    geometric_cost: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class RepresentationControl:
    identifier: str
    left_helper: HelperKind
    right_helper: HelperKind
    same_exact_domain: bool
    same_normal_form: bool
    syntactically_distinct: bool
    left_cost: EmlCost
    right_cost: EmlCost
    verdict: str
    digest: str


@dataclass(frozen=True, slots=True)
class NegativeControl:
    identifier: str
    construction: str
    branch_convention: str
    input_assignment: tuple[tuple[str, str], ...]
    strict_real_status: str
    expected_observation: str
    mutant_observation: str | None
    principal_complex_observation: str | None
    accepted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work127SafeEmlCompilerReport:
    identifier: str
    immutable_campaign_root: str
    frozen_predecessor_commit: str
    target_operation: str
    target_branch_convention: str
    target_strong_domain_rule: str
    source_pins: tuple[tuple[str, str], ...]
    upstream_commitments: tuple[UpstreamSourceCommitment, ...]
    helper_definitions: tuple[HelperDefinition, ...]
    helper_certificates: tuple[HelperCertificate, ...]
    selected_compilations: tuple[CompilationCertificate, ...]
    representation_controls: tuple[RepresentationControl, ...]
    negative_controls: tuple[NegativeControl, ...]
    selected_child_digests: tuple[str, ...]
    selected_cost_profile: tuple[tuple[str, tuple[int, int, int, int]], ...]
    representation_layers: tuple[RepresentationLayer, ...]
    representation_rank: RankRef
    rank_skip_cost: int | None
    phantom_count: int | None
    active_face_count: int | None
    chain_cost: int | None
    geometric_cost: int | None
    nonclaims: tuple[str, ...]
    digest: str


_SOURCE_ARITY: dict[SourceKind, int] = {
    SourceKind.VARIABLE: 0,
    SourceKind.ONE: 0,
    SourceKind.ID: 1,
    SourceKind.EXP: 1,
    SourceKind.LOG: 1,
    SourceKind.NEG: 1,
    SourceKind.ADD: 2,
    SourceKind.MUL: 2,
    SourceKind.INV: 1,
}


_HELPER_ARITY: dict[HelperKind, int] = {
    HelperKind.VARIABLE: 0,
    HelperKind.ONE: 0,
    HelperKind.ID: 1,
    HelperKind.X: 1,
    HelperKind.L: 1,
    HelperKind.S: 2,
    HelperKind.G: 1,
    HelperKind.N: 1,
    HelperKind.A: 2,
    HelperKind.P: 2,
    HelperKind.M_BASE: 2,
    HelperKind.M_OPT: 2,
    HelperKind.SQ: 1,
    HelperKind.R: 1,
    HelperKind.Q: 2,
    HelperKind.INV_BASE: 1,
    HelperKind.INV_OPT: 1,
    HelperKind.RECIPROCAL_POSITIVE: 1,
    HelperKind.RECIPROCAL_NEGATIVE: 1,
}


def _valid_name(name: object) -> bool:
    return (
        type(name) is str
        and bool(name)
        and (name[0].isalpha() or name[0] == "_")
        and all(character.isalnum() or character == "_" for character in name)
    )


def source_variable(name: str) -> SourceTerm:
    if not _valid_name(name):
        raise ValueError("invalid source variable name")
    return SourceTerm(SourceKind.VARIABLE, name, ())


def source_one() -> SourceTerm:
    return SourceTerm(SourceKind.ONE, None, ())


def source_apply(kind: SourceKind, *arguments: SourceTerm) -> SourceTerm:
    if type(kind) is not SourceKind or kind in (
        SourceKind.VARIABLE,
        SourceKind.ONE,
    ):
        raise ValueError("source_apply expects an operation kind")
    if type(arguments) is not tuple or len(arguments) != _SOURCE_ARITY[kind]:
        raise ValueError("wrong source arity")
    if not all(_source_term_valid(argument) for argument in arguments):
        raise TypeError("invalid source argument")
    return SourceTerm(kind, None, arguments)


def _source_term_valid(term: object) -> bool:
    if type(term) is not SourceTerm or type(term.kind) is not SourceKind:
        return False
    if type(term.arguments) is not tuple:
        return False
    if term.kind is SourceKind.VARIABLE:
        return _valid_name(term.name) and term.arguments == ()
    if term.kind is SourceKind.ONE:
        return term.name is None and term.arguments == ()
    return (
        term.name is None
        and len(term.arguments) == _SOURCE_ARITY[term.kind]
        and all(_source_term_valid(argument) for argument in term.arguments)
    )


def _symbol(kind: SymbolicKind, *arguments: SymbolicExpr) -> SymbolicExpr:
    if type(kind) is not SymbolicKind or kind in (
        SymbolicKind.VARIABLE,
        SymbolicKind.ONE,
    ):
        raise ValueError("invalid symbolic operation")
    return SymbolicExpr(kind, None, tuple(arguments))


def _symbol_variable(name: str) -> SymbolicExpr:
    if not _valid_name(name):
        raise ValueError("invalid symbolic variable")
    return SymbolicExpr(SymbolicKind.VARIABLE, name, ())


def _symbol_one() -> SymbolicExpr:
    return SymbolicExpr(SymbolicKind.ONE, None, ())


def _source_semantics(term: SourceTerm) -> SymbolicExpr:
    if not _source_term_valid(term):
        raise TypeError("invalid source term")
    if term.kind is SourceKind.VARIABLE:
        assert term.name is not None
        return _symbol_variable(term.name)
    if term.kind is SourceKind.ONE:
        return _symbol_one()
    values = tuple(_source_semantics(argument) for argument in term.arguments)
    if term.kind is SourceKind.ID:
        return values[0]
    operation = {
        SourceKind.EXP: SymbolicKind.EXP,
        SourceKind.LOG: SymbolicKind.LOG,
        SourceKind.NEG: SymbolicKind.NEG,
        SourceKind.ADD: SymbolicKind.ADD,
        SourceKind.MUL: SymbolicKind.MUL,
        SourceKind.INV: SymbolicKind.INV,
    }[term.kind]
    return _symbol(operation, *values)


def _domain(*atoms: DomainAtom) -> DomainFormula:
    unique: list[DomainAtom] = []
    seen: set[str] = set()
    for atom in atoms:
        if type(atom) is not DomainAtom:
            raise TypeError("domain conjunction expects exact atoms")
        key = _sha256(atom)
        if key not in seen:
            unique.append(atom)
            seen.add(key)
    return DomainFormula(tuple(unique))


def _domain_join(*formulas: DomainFormula) -> DomainFormula:
    if not all(type(formula) is DomainFormula for formula in formulas):
        raise TypeError("domain join expects exact formulas")
    return _domain(*(atom for formula in formulas for atom in formula.atoms))


def _domain_atom(relation: DomainRelation, expression: SymbolicExpr) -> DomainAtom:
    return DomainAtom(relation, expression)


def source_domain(term: SourceTerm) -> DomainFormula:
    if not _source_term_valid(term):
        raise TypeError("invalid source term")
    if term.kind in (SourceKind.VARIABLE, SourceKind.ONE):
        return _domain()
    children = tuple(source_domain(argument) for argument in term.arguments)
    result = _domain_join(*children)
    if term.kind is SourceKind.LOG:
        result = _domain_join(
            result,
            _domain(
                _domain_atom(
                    DomainRelation.POSITIVE,
                    _source_semantics(term.arguments[0]),
                )
            ),
        )
    elif term.kind is SourceKind.INV:
        result = _domain_join(
            result,
            _domain(
                _domain_atom(
                    DomainRelation.NONZERO,
                    _source_semantics(term.arguments[0]),
                )
            ),
        )
    return result


def eml_one() -> EmlOne:
    return EmlOne()


def eml_variable(name: str) -> EmlVariable:
    if not _valid_name(name):
        raise ValueError("invalid EML variable name")
    return EmlVariable(name)


def _eml_term_valid(term: object, memo: set[int] | None = None) -> bool:
    if memo is None:
        memo = set()
    identity = id(term)
    if identity in memo:
        return True
    memo.add(identity)
    if type(term) is EmlOne:
        return True
    if type(term) is EmlVariable:
        return _valid_name(term.name)
    if type(term) is EmlNode:
        return _eml_term_valid(term.left, memo) and _eml_term_valid(
            term.right, memo
        )
    return False


def eml(left: EmlTerm, right: EmlTerm) -> EmlNode:
    if not _eml_term_valid(left) or not _eml_term_valid(right):
        raise TypeError("invalid EML child")
    return EmlNode(left, right)


_ONE = EmlOne()


def X(x: EmlTerm) -> EmlTerm:
    """Strictly positive exponential: ``E(x, 1)``."""

    return eml(x, _ONE)


def L(x: EmlTerm) -> EmlTerm:
    """Real logarithm, with exact domain ``x > 0``."""

    return eml(_ONE, X(eml(_ONE, x)))


def S(a: EmlTerm, b: EmlTerm) -> EmlTerm:
    """Subtraction ``a-b``, with exact helper precondition ``a > 0``."""

    return eml(L(a), X(b))


def G(x: EmlTerm) -> EmlTerm:
    """Positive guard ``exp(x)-x`` (indeed at least one)."""

    return S(X(x), x)


def N(x: EmlTerm) -> EmlTerm:
    """Safe negation ``-x`` without constructing ``log(0)``."""

    return S(G(x), X(x))


def A(x: EmlTerm, y: EmlTerm) -> EmlTerm:
    """Safe addition ``x+y`` over all real inputs."""

    return S(X(x), S(G(x), y))


def P(u: EmlTerm, v: EmlTerm) -> EmlTerm:
    """Positive multiplication ``u*v``, requiring ``u,v > 0``."""

    return X(A(L(u), L(v)))


def _positive_products(x: EmlTerm, y: EmlTerm) -> tuple[EmlTerm, ...]:
    ex, ey = X(x), X(y)
    gx, gy = G(x), G(y)
    return P(ex, ey), P(ex, gy), P(gx, ey), P(gx, gy)


def M_base(x: EmlTerm, y: EmlTerm) -> EmlTerm:
    """Unoptimized strict-real multiplication retained as a cost control."""

    pxx, pxg, pgx, pgg = _positive_products(x, y)
    return A(A(pxx, pgg), N(A(pxg, pgx)))


def M_opt(x: EmlTerm, y: EmlTerm) -> EmlTerm:
    """Strict-real multiplication via four positive products."""

    pxx, pxg, pgx, pgg = _positive_products(x, y)
    return S(A(pxx, pgg), A(pxg, pgx))


def Sq(x: EmlTerm) -> EmlTerm:
    return M_opt(x, x)


def R(u: EmlTerm) -> EmlTerm:
    """Positive reciprocal ``1/u``, requiring ``u > 0``."""

    return X(N(L(u)))


def Q(x: EmlTerm, u: EmlTerm) -> EmlTerm:
    """Multiply arbitrary ``x`` by positive ``u``."""

    return S(P(X(x), u), P(G(x), u))


def Inv_base(x: EmlTerm) -> EmlTerm:
    """Large branch-free reciprocal control ``x * R(x*x)``."""

    return M_base(x, R(M_base(x, x)))


def Inv_opt(x: EmlTerm) -> EmlTerm:
    """Branch-free real reciprocal ``Q(x, R(Sq(x)))``."""

    return Q(x, R(Sq(x)))


def reciprocal_positive(x: EmlTerm) -> EmlTerm:
    return R(x)


def reciprocal_negative(x: EmlTerm) -> EmlTerm:
    return N(R(N(x)))


def _term_digest_with_memo(term: EmlTerm, memo: dict[int, str]) -> str:
    identity = id(term)
    if identity in memo:
        return memo[identity]
    if type(term) is EmlOne:
        payload: object = ("eml-one",)
    elif type(term) is EmlVariable:
        if not _valid_name(term.name):
            raise ValueError("invalid EML variable")
        payload = ("eml-variable", term.name)
    elif type(term) is EmlNode:
        payload = (
            "eml-node",
            _term_digest_with_memo(term.left, memo),
            _term_digest_with_memo(term.right, memo),
        )
    else:
        raise TypeError("invalid EML term")
    digest = _sha256(payload)
    memo[identity] = digest
    return digest


def eml_term_digest(term: EmlTerm) -> str:
    return _term_digest_with_memo(term, {})


def eml_syntactically_equal(left: EmlTerm, right: EmlTerm) -> bool:
    if not _eml_term_valid(left) or not _eml_term_valid(right):
        return False
    pending: list[tuple[EmlTerm, EmlTerm]] = [(left, right)]
    seen: set[tuple[int, int]] = set()
    while pending:
        a, b = pending.pop()
        key = (id(a), id(b))
        if key in seen:
            continue
        seen.add(key)
        if type(a) is not type(b):
            return False
        if type(a) is EmlVariable and a.name != b.name:
            return False
        if type(a) is EmlNode:
            pending.append((a.left, b.left))
            pending.append((a.right, b.right))
    return True


def compute_eml_cost(
    term: EmlTerm,
    simplified_domain_guards: int = 0,
) -> EmlCost:
    """Compute tree and hash-consed-DAG costs from the literal R2 term."""

    if type(simplified_domain_guards) is not int or simplified_domain_guards < 0:
        raise TypeError("simplified guard count must be a nonnegative exact int")
    if not _eml_term_valid(term):
        raise TypeError("invalid EML term")
    metrics: dict[int, tuple[int, int, int]] = {}
    digests: dict[int, str] = {}
    eml_roots: set[str] = set()

    def visit(node: EmlTerm) -> tuple[int, int, int]:
        identity = id(node)
        if identity in metrics:
            return metrics[identity]
        if type(node) in (EmlOne, EmlVariable):
            result = (0, 1, 0)
        else:
            assert type(node) is EmlNode
            left_gates, left_leaves, left_depth = visit(node.left)
            right_gates, right_leaves, right_depth = visit(node.right)
            result = (
                1 + left_gates + right_gates,
                left_leaves + right_leaves,
                1 + max(left_depth, right_depth),
            )
            eml_roots.add(_term_digest_with_memo(node, digests))
        metrics[identity] = result
        return result

    gates, leaves, depth = visit(term)
    if leaves != gates + 1:
        raise AssertionError("pure EML tree is not full binary")
    return EmlCost(
        operation_kind_count=0 if gates == 0 else 1,
        eml_gates=gates,
        rpn_tokens=gates + leaves,
        tree_depth=depth,
        hash_consed_eml_roots=len(eml_roots),
        raw_domain_guards=gates,
        simplified_domain_guards=simplified_domain_guards,
        rank_skip_cost=None,
        phantom_count=None,
        active_face_count=None,
        chain_cost=None,
        geometric_cost=None,
    )


def _raw_domain_digest(term: EmlTerm) -> str:
    term_digests: dict[int, str] = {}
    domain_digests: dict[int, str] = {}

    def visit(node: EmlTerm) -> str:
        identity = id(node)
        if identity in domain_digests:
            return domain_digests[identity]
        if type(node) in (EmlOne, EmlVariable):
            digest = _sha256(("domain-true",))
        elif type(node) is EmlNode:
            digest = _sha256(
                (
                    "domain-and",
                    visit(node.left),
                    visit(node.right),
                    "right-value-positive",
                    _term_digest_with_memo(node.right, term_digests),
                )
            )
        else:
            raise TypeError("invalid EML term")
        domain_digests[identity] = digest
        return digest

    return visit(term)


def evaluate_eml(term: EmlTerm, environment: Mapping[str, int | float]) -> RealEvaluation:
    """Evaluate the strict partial real target using machine floats.

    This routine is a diagnostic evaluator, not an identity prover.  Symbolic
    evaluator squares below carry the released claims.
    """

    if not _eml_term_valid(term) or not isinstance(environment, Mapping):
        raise TypeError("invalid evaluator input")
    memo: dict[int, RealEvaluation] = {}

    def visit(node: EmlTerm) -> RealEvaluation:
        identity = id(node)
        if identity in memo:
            return memo[identity]
        if type(node) is EmlOne:
            result = RealEvaluation(RealEvaluationStatus.DEFINED, 1.0, (), "")
        elif type(node) is EmlVariable:
            if node.name not in environment:
                result = RealEvaluation(
                    RealEvaluationStatus.MISSING_VARIABLE,
                    None,
                    (node.name,),
                    "variable has no assignment",
                )
            else:
                value = environment[node.name]
                if type(value) not in (int, float) or not math.isfinite(float(value)):
                    result = RealEvaluation(
                        RealEvaluationStatus.NUMERIC_OVERFLOW,
                        None,
                        (node.name,),
                        "assignment is not a finite exact int/float",
                    )
                else:
                    result = RealEvaluation(
                        RealEvaluationStatus.DEFINED, float(value), (), ""
                    )
        else:
            assert type(node) is EmlNode
            left = visit(node.left)
            right = visit(node.right)
            if left.status is not RealEvaluationStatus.DEFINED:
                result = replace(left, failure_path=("left",) + left.failure_path)
            elif right.status is not RealEvaluationStatus.DEFINED:
                result = replace(right, failure_path=("right",) + right.failure_path)
            elif right.value is None or not right.value > 0.0:
                result = RealEvaluation(
                    RealEvaluationStatus.DOMAIN_UNDEFINED,
                    None,
                    ("right",),
                    "strict real log requires a positive right value",
                )
            else:
                assert left.value is not None
                try:
                    value = math.exp(left.value) - math.log(right.value)
                    if not math.isfinite(value):
                        raise OverflowError
                    result = RealEvaluation(
                        RealEvaluationStatus.DEFINED, value, (), ""
                    )
                except (OverflowError, ValueError):
                    result = RealEvaluation(
                        RealEvaluationStatus.NUMERIC_OVERFLOW,
                        None,
                        (),
                        "machine-float overflow; not a semantic domain claim",
                    )
        memo[identity] = result
        return result

    return visit(term)


def _guarded_variable(name: str) -> GuardedTerm:
    if not _valid_name(name):
        raise ValueError("invalid guarded variable")
    return GuardedTerm(HelperKind.VARIABLE, name, ())


def _guarded_one() -> GuardedTerm:
    return GuardedTerm(HelperKind.ONE, None, ())


def _guarded_call(kind: HelperKind, *arguments: GuardedTerm) -> GuardedTerm:
    if type(kind) is not HelperKind or kind in (
        HelperKind.VARIABLE,
        HelperKind.ONE,
    ):
        raise ValueError("guarded call expects a helper kind")
    if len(arguments) != _HELPER_ARITY[kind]:
        raise ValueError("wrong helper arity")
    if not all(_guarded_term_valid(argument) for argument in arguments):
        raise TypeError("invalid guarded argument")
    return GuardedTerm(kind, None, tuple(arguments))


def _guarded_term_valid(term: object) -> bool:
    if type(term) is not GuardedTerm or type(term.kind) is not HelperKind:
        return False
    if type(term.arguments) is not tuple:
        return False
    if term.kind is HelperKind.VARIABLE:
        return _valid_name(term.name) and term.arguments == ()
    if term.kind is HelperKind.ONE:
        return term.name is None and term.arguments == ()
    return (
        term.name is None
        and len(term.arguments) == _HELPER_ARITY[term.kind]
        and all(_guarded_term_valid(argument) for argument in term.arguments)
    )


_SOURCE_TO_HELPER: dict[SourceKind, HelperKind] = {
    SourceKind.ID: HelperKind.ID,
    SourceKind.EXP: HelperKind.X,
    SourceKind.LOG: HelperKind.L,
    SourceKind.NEG: HelperKind.N,
    SourceKind.ADD: HelperKind.A,
    SourceKind.MUL: HelperKind.M_OPT,
    SourceKind.INV: HelperKind.INV_OPT,
}


def factor_source(term: SourceTerm) -> GuardedTerm:
    """Translate R0 syntax to the named, guarded R1 helper layer."""

    if not _source_term_valid(term):
        raise TypeError("invalid source term")
    if term.kind is SourceKind.VARIABLE:
        assert term.name is not None
        return _guarded_variable(term.name)
    if term.kind is SourceKind.ONE:
        return _guarded_one()
    return _guarded_call(
        _SOURCE_TO_HELPER[term.kind],
        *(factor_source(argument) for argument in term.arguments),
    )


def _expand_helper(kind: HelperKind, arguments: tuple[EmlTerm, ...]) -> EmlTerm:
    if type(kind) is not HelperKind or kind in (
        HelperKind.VARIABLE,
        HelperKind.ONE,
    ):
        raise ValueError("invalid expandable helper")
    if type(arguments) is not tuple or len(arguments) != _HELPER_ARITY[kind]:
        raise ValueError("wrong expansion arity")
    if not all(_eml_term_valid(argument) for argument in arguments):
        raise TypeError("invalid expansion argument")
    if kind is HelperKind.ID:
        return arguments[0]
    if kind is HelperKind.X:
        return X(arguments[0])
    if kind is HelperKind.L:
        return L(arguments[0])
    if kind is HelperKind.S:
        return S(arguments[0], arguments[1])
    if kind is HelperKind.G:
        return G(arguments[0])
    if kind is HelperKind.N:
        return N(arguments[0])
    if kind is HelperKind.A:
        return A(arguments[0], arguments[1])
    if kind is HelperKind.P:
        return P(arguments[0], arguments[1])
    if kind is HelperKind.M_BASE:
        return M_base(arguments[0], arguments[1])
    if kind is HelperKind.M_OPT:
        return M_opt(arguments[0], arguments[1])
    if kind is HelperKind.SQ:
        return Sq(arguments[0])
    if kind is HelperKind.R:
        return R(arguments[0])
    if kind is HelperKind.Q:
        return Q(arguments[0], arguments[1])
    if kind is HelperKind.INV_BASE:
        return Inv_base(arguments[0])
    if kind is HelperKind.INV_OPT:
        return Inv_opt(arguments[0])
    if kind is HelperKind.RECIPROCAL_POSITIVE:
        return reciprocal_positive(arguments[0])
    if kind is HelperKind.RECIPROCAL_NEGATIVE:
        return reciprocal_negative(arguments[0])
    raise AssertionError("unreachable helper expansion")


def expand_guarded(term: GuardedTerm) -> EmlTerm:
    """Erase R1 helper names by literal expansion into pure R2 syntax."""

    if not _guarded_term_valid(term):
        raise TypeError("invalid guarded term")
    if term.kind is HelperKind.VARIABLE:
        assert term.name is not None
        return eml_variable(term.name)
    if term.kind is HelperKind.ONE:
        return eml_one()
    return _expand_helper(
        term.kind,
        tuple(expand_guarded(argument) for argument in term.arguments),
    )


def compile_source_direct(term: SourceTerm) -> EmlTerm:
    """Direct R0-to-R2 compiler, retained independently of R1 lowering."""

    if not _source_term_valid(term):
        raise TypeError("invalid source term")
    if term.kind is SourceKind.VARIABLE:
        assert term.name is not None
        return eml_variable(term.name)
    if term.kind is SourceKind.ONE:
        return eml_one()
    arguments = tuple(compile_source_direct(arg) for arg in term.arguments)
    return _expand_helper(_SOURCE_TO_HELPER[term.kind], arguments)


def _guarded_semantics(term: GuardedTerm) -> SymbolicExpr:
    if not _guarded_term_valid(term):
        raise TypeError("invalid guarded term")
    if term.kind is HelperKind.VARIABLE:
        assert term.name is not None
        return _symbol_variable(term.name)
    if term.kind is HelperKind.ONE:
        return _symbol_one()
    values = tuple(_guarded_semantics(argument) for argument in term.arguments)
    if term.kind is HelperKind.ID:
        return values[0]
    if term.kind is HelperKind.X:
        return _symbol(SymbolicKind.EXP, values[0])
    if term.kind is HelperKind.L:
        return _symbol(SymbolicKind.LOG, values[0])
    if term.kind is HelperKind.S:
        return _symbol(SymbolicKind.SUB, values[0], values[1])
    if term.kind is HelperKind.G:
        return _symbol(
            SymbolicKind.SUB,
            _symbol(SymbolicKind.EXP, values[0]),
            values[0],
        )
    if term.kind is HelperKind.N:
        return _symbol(SymbolicKind.NEG, values[0])
    if term.kind is HelperKind.A:
        return _symbol(SymbolicKind.ADD, values[0], values[1])
    if term.kind in (
        HelperKind.P,
        HelperKind.M_BASE,
        HelperKind.M_OPT,
        HelperKind.Q,
    ):
        return _symbol(SymbolicKind.MUL, values[0], values[1])
    if term.kind is HelperKind.SQ:
        return _symbol(SymbolicKind.SQUARE, values[0])
    if term.kind in (
        HelperKind.R,
        HelperKind.INV_BASE,
        HelperKind.INV_OPT,
        HelperKind.RECIPROCAL_POSITIVE,
        HelperKind.RECIPROCAL_NEGATIVE,
    ):
        return _symbol(SymbolicKind.INV, values[0])
    raise AssertionError("unreachable helper semantics")


def _guarded_domain(term: GuardedTerm) -> DomainFormula:
    if not _guarded_term_valid(term):
        raise TypeError("invalid guarded term")
    if term.kind in (HelperKind.VARIABLE, HelperKind.ONE):
        return _domain()
    child_domains = tuple(_guarded_domain(argument) for argument in term.arguments)
    result = _domain_join(*child_domains)
    values = tuple(_guarded_semantics(argument) for argument in term.arguments)
    added: tuple[DomainAtom, ...] = ()
    if term.kind is HelperKind.L:
        added = (_domain_atom(DomainRelation.POSITIVE, values[0]),)
    elif term.kind is HelperKind.S:
        added = (_domain_atom(DomainRelation.POSITIVE, values[0]),)
    elif term.kind is HelperKind.P:
        added = (
            _domain_atom(DomainRelation.POSITIVE, values[0]),
            _domain_atom(DomainRelation.POSITIVE, values[1]),
        )
    elif term.kind is HelperKind.R:
        added = (_domain_atom(DomainRelation.POSITIVE, values[0]),)
    elif term.kind is HelperKind.Q:
        added = (_domain_atom(DomainRelation.POSITIVE, values[1]),)
    elif term.kind in (HelperKind.INV_BASE, HelperKind.INV_OPT):
        added = (_domain_atom(DomainRelation.NONZERO, values[0]),)
    elif term.kind is HelperKind.RECIPROCAL_POSITIVE:
        added = (_domain_atom(DomainRelation.POSITIVE, values[0]),)
    elif term.kind is HelperKind.RECIPROCAL_NEGATIVE:
        added = (_domain_atom(DomainRelation.NEGATIVE, values[0]),)
    return _domain_join(result, _domain(*added))


_DIRECT_DEPENDENCIES: dict[HelperKind, tuple[HelperKind, ...]] = {
    HelperKind.ID: (),
    HelperKind.X: (),
    HelperKind.L: (HelperKind.X,),
    HelperKind.S: (HelperKind.L, HelperKind.X),
    HelperKind.G: (HelperKind.S, HelperKind.X),
    HelperKind.N: (HelperKind.S, HelperKind.G, HelperKind.X),
    HelperKind.A: (HelperKind.S, HelperKind.X, HelperKind.G),
    HelperKind.P: (HelperKind.X, HelperKind.A, HelperKind.L),
    HelperKind.M_BASE: (
        HelperKind.A,
        HelperKind.N,
        HelperKind.P,
        HelperKind.X,
        HelperKind.G,
    ),
    HelperKind.M_OPT: (
        HelperKind.S,
        HelperKind.A,
        HelperKind.P,
        HelperKind.X,
        HelperKind.G,
    ),
    HelperKind.SQ: (HelperKind.M_OPT,),
    HelperKind.R: (HelperKind.X, HelperKind.N, HelperKind.L),
    HelperKind.Q: (
        HelperKind.S,
        HelperKind.P,
        HelperKind.X,
        HelperKind.G,
    ),
    HelperKind.INV_BASE: (HelperKind.M_BASE, HelperKind.R),
    HelperKind.INV_OPT: (HelperKind.Q, HelperKind.R, HelperKind.SQ),
    HelperKind.RECIPROCAL_POSITIVE: (HelperKind.R,),
    HelperKind.RECIPROCAL_NEGATIVE: (HelperKind.N, HelperKind.R),
}


_HELPER_ORDER: tuple[HelperKind, ...] = (
    HelperKind.ID,
    HelperKind.X,
    HelperKind.L,
    HelperKind.S,
    HelperKind.G,
    HelperKind.N,
    HelperKind.A,
    HelperKind.P,
    HelperKind.M_BASE,
    HelperKind.M_OPT,
    HelperKind.SQ,
    HelperKind.R,
    HelperKind.Q,
    HelperKind.INV_BASE,
    HelperKind.INV_OPT,
    HelperKind.RECIPROCAL_POSITIVE,
    HelperKind.RECIPROCAL_NEGATIVE,
)


def _dependency_trace_for_kinds(kinds: tuple[HelperKind, ...]) -> tuple[HelperKind, ...]:
    emitted: list[HelperKind] = []
    seen: set[HelperKind] = set()

    def visit(kind: HelperKind) -> None:
        if kind in (HelperKind.VARIABLE, HelperKind.ONE) or kind in seen:
            return
        for dependency in _DIRECT_DEPENDENCIES[kind]:
            visit(dependency)
        seen.add(kind)
        emitted.append(kind)

    for kind in kinds:
        visit(kind)
    return tuple(emitted)


def _guarded_dependency_trace(term: GuardedTerm) -> tuple[HelperKind, ...]:
    roots: list[HelperKind] = []

    def visit(node: GuardedTerm) -> None:
        for argument in node.arguments:
            visit(argument)
        if node.kind not in (HelperKind.VARIABLE, HelperKind.ONE):
            roots.append(node.kind)

    visit(term)
    return _dependency_trace_for_kinds(tuple(roots))


_HELPER_PROOF_STEPS: dict[HelperKind, tuple[str, ...]] = {
    HelperKind.ID: ("identity evaluator is unchanged",),
    HelperKind.X: ("log(1)=0", "exp(t)>0"),
    HelperKind.L: (
        "x>0 permits log(x)",
        "exp(e-log(x))=exp(e)/x",
        "log(exp(e-log(x)))=e-log(x)",
        "e-(e-log(x))=log(x)",
    ),
    HelperKind.S: (
        "a>0 permits L(a)=log(a)",
        "exp(log(a))=a",
        "log(exp(b))=b",
        "E(L(a),X(b))=a-b",
    ),
    HelperKind.G: (
        "X(x)>0 permits S(X(x),x)",
        "x+1<=exp(x)",
        "G(x)=exp(x)-x>=1>0",
    ),
    HelperKind.N: (
        "G(x)>0 permits S(G(x),X(x))",
        "G(x)-X(x)=-x",
    ),
    HelperKind.A: (
        "X(x)>0 permits the outer subtraction",
        "S(G(x),y)=exp(x)-x-y",
        "X(x)-S(G(x),y)=x+y",
    ),
    HelperKind.P: (
        "u>0 and v>0 permit L(u),L(v)",
        "A(L(u),L(v))=log(u)+log(v)",
        "exp(log(u)+log(v))=u*v",
    ),
    HelperKind.M_BASE: (
        "X(x),G(x),X(y),G(y) are strictly positive",
        "x=X(x)-G(x) and y=X(y)-G(y)",
        "four positive products expand (X(x)-G(x))*(X(y)-G(y))",
        "A(A(pxx,pgg),N(A(pxg,pgx)))=x*y",
    ),
    HelperKind.M_OPT: (
        "X(x),G(x),X(y),G(y) are strictly positive",
        "A(pxx,pgg)>0 permits the final subtraction",
        "S(A(pxx,pgg),A(pxg,pgx))=x*y",
    ),
    HelperKind.SQ: (
        "M_opt is total on real inputs",
        "Sq(x)=M_opt(x,x)=x^2",
        "Sq(x)>0 iff x!=0",
    ),
    HelperKind.R: (
        "u>0 permits L(u)=log(u)",
        "N(L(u))=-log(u)",
        "X(N(L(u)))=1/u>0",
    ),
    HelperKind.Q: (
        "u>0 permits both positive products",
        "P(X(x),u)-P(G(x),u)=(X(x)-G(x))*u=x*u",
    ),
    HelperKind.INV_BASE: (
        "x!=0 iff M_base(x,x)=x^2>0",
        "R(x^2)=1/x^2",
        "M_base(x,R(x^2))=1/x",
    ),
    HelperKind.INV_OPT: (
        "x!=0 iff Sq(x)=x^2>0",
        "R(Sq(x))=1/x^2>0",
        "Q(x,R(Sq(x)))=1/x",
    ),
    HelperKind.RECIPROCAL_POSITIVE: (
        "on x>0, R(x)=1/x",
    ),
    HelperKind.RECIPROCAL_NEGATIVE: (
        "x<0 implies N(x)=-x>0",
        "R(N(x))=-1/x",
        "N(R(N(x)))=1/x",
    ),
}


_FORMAL_HELPER_THEOREMS: dict[HelperKind, tuple[str, ...]] = {
    HelperKind.ID: (
        "compileDirect_eq_compileExpanded",
        "compiler_domain_square",
        "compiler_evaluator_square",
    ),
    HelperKind.X: ("dom_X_iff", "eval_X"),
    HelperKind.L: ("dom_L_iff", "eval_L"),
    HelperKind.S: ("dom_S_iff", "eval_S"),
    HelperKind.G: ("dom_G_iff", "eval_G", "one_le_eval_G"),
    HelperKind.N: ("dom_N_iff", "eval_N"),
    HelperKind.A: ("dom_A_iff", "eval_A"),
    HelperKind.P: ("dom_P_iff", "eval_P", "eval_P_pos"),
    HelperKind.M_BASE: ("dom_M_base_iff", "eval_M_base"),
    HelperKind.M_OPT: (
        "mOpt_left_positive",
        "dom_M_opt_iff",
        "eval_M_opt",
    ),
    HelperKind.SQ: ("dom_Sq_iff", "eval_Sq", "eval_Sq_pos_iff"),
    HelperKind.R: ("dom_R_iff", "eval_R", "eval_R_pos"),
    HelperKind.Q: ("q_left_positive", "dom_Q_iff", "eval_Q"),
    HelperKind.INV_BASE: ("dom_Inv_base_iff", "eval_Inv_base"),
    HelperKind.INV_OPT: ("dom_Inv_opt_iff", "eval_Inv_opt"),
    HelperKind.RECIPROCAL_POSITIVE: (
        "dom_Inv_positive_iff",
        "eval_Inv_positive",
    ),
    HelperKind.RECIPROCAL_NEGATIVE: (
        "dom_Inv_negative_iff",
        "eval_Inv_negative",
    ),
}


_HELPER_METADATA: dict[
    HelperKind, tuple[int, str, str, str, RangeFact]
] = {
    HelperKind.ID: (1, "ID(x)=x", "x", "true", RangeFact.ANY_REAL),
    HelperKind.X: (1, "X(x)=E(x,1)", "exp(x)", "true", RangeFact.STRICTLY_POSITIVE),
    HelperKind.L: (
        1,
        "L(x)=E(1,X(E(1,x)))",
        "log(x)",
        "x>0",
        RangeFact.ANY_REAL,
    ),
    HelperKind.S: (
        2,
        "S(a,b)=E(L(a),X(b))",
        "a-b",
        "a>0",
        RangeFact.ANY_REAL,
    ),
    HelperKind.G: (
        1,
        "G(x)=S(X(x),x)",
        "exp(x)-x",
        "true",
        RangeFact.STRICTLY_POSITIVE,
    ),
    HelperKind.N: (
        1,
        "N(x)=S(G(x),X(x))",
        "-x",
        "true",
        RangeFact.ANY_REAL,
    ),
    HelperKind.A: (
        2,
        "A(x,y)=S(X(x),S(G(x),y))",
        "x+y",
        "true",
        RangeFact.ANY_REAL,
    ),
    HelperKind.P: (
        2,
        "P(u,v)=X(A(L(u),L(v)))",
        "u*v",
        "u>0 and v>0",
        RangeFact.STRICTLY_POSITIVE,
    ),
    HelperKind.M_BASE: (
        2,
        "M_base=A(A(pxx,pgg),N(A(pxg,pgx)))",
        "x*y",
        "true",
        RangeFact.ANY_REAL,
    ),
    HelperKind.M_OPT: (
        2,
        "M_opt=S(A(pxx,pgg),A(pxg,pgx))",
        "x*y",
        "true",
        RangeFact.ANY_REAL,
    ),
    HelperKind.SQ: (
        1,
        "Sq(x)=M_opt(x,x)",
        "x^2",
        "true",
        RangeFact.NONNEGATIVE,
    ),
    HelperKind.R: (
        1,
        "R(u)=X(N(L(u)))",
        "1/u",
        "u>0",
        RangeFact.STRICTLY_POSITIVE,
    ),
    HelperKind.Q: (
        2,
        "Q(x,u)=S(P(X(x),u),P(G(x),u))",
        "x*u",
        "u>0",
        RangeFact.ANY_REAL,
    ),
    HelperKind.INV_BASE: (
        1,
        "Inv_base(x)=M_base(x,R(M_base(x,x)))",
        "1/x",
        "x!=0",
        RangeFact.ANY_REAL,
    ),
    HelperKind.INV_OPT: (
        1,
        "Inv_opt(x)=Q(x,R(Sq(x)))",
        "1/x",
        "x!=0",
        RangeFact.ANY_REAL,
    ),
    HelperKind.RECIPROCAL_POSITIVE: (
        1,
        "reciprocal_positive(x)=R(x)",
        "1/x",
        "x>0",
        RangeFact.STRICTLY_POSITIVE,
    ),
    HelperKind.RECIPROCAL_NEGATIVE: (
        1,
        "reciprocal_negative(x)=N(R(N(x)))",
        "1/x",
        "x<0",
        RangeFact.STRICTLY_NEGATIVE,
    ),
}


def build_helper_definitions() -> tuple[HelperDefinition, ...]:
    rows: list[HelperDefinition] = []
    for kind in _HELPER_ORDER:
        arity, formula, meaning, exact_domain, range_fact = _HELPER_METADATA[kind]
        provisional = HelperDefinition(
            kind=kind,
            arity=arity,
            formula=formula,
            meaning=meaning,
            exact_domain=exact_domain,
            range_fact=range_fact,
            direct_dependencies=_DIRECT_DEPENDENCIES[kind],
            proof_lemmas=_HELPER_PROOF_STEPS[kind],
            digest="",
        )
        rows.append(_seal(provisional))
    return tuple(rows)


def _helper_input_names(kind: HelperKind) -> tuple[str, ...]:
    if kind is HelperKind.ID:
        return ("x",)
    if kind in (
        HelperKind.X,
        HelperKind.L,
        HelperKind.G,
        HelperKind.N,
        HelperKind.SQ,
        HelperKind.INV_BASE,
        HelperKind.INV_OPT,
        HelperKind.RECIPROCAL_POSITIVE,
        HelperKind.RECIPROCAL_NEGATIVE,
    ):
        return ("x",)
    if kind is HelperKind.S:
        return ("a", "b")
    if kind is HelperKind.P:
        return ("u", "v")
    if kind is HelperKind.R:
        return ("u",)
    if kind is HelperKind.Q:
        return ("x", "u")
    return ("x", "y")


def _helper_guarded_fixture(kind: HelperKind) -> GuardedTerm:
    names = _helper_input_names(kind)
    return _guarded_call(kind, *(_guarded_variable(name) for name in names))


def _helper_range(kind: HelperKind) -> RangeFact:
    return _HELPER_METADATA[kind][4]


def _evaluator_square(
    identifier: str,
    source_domain_formula: DomainFormula,
    target_domain_formula: DomainFormula,
    source_normal_form: SymbolicExpr,
    target_normal_form: SymbolicExpr,
    target: EmlTerm,
    proof_steps: tuple[str, ...],
    formal_theorems: tuple[str, ...],
) -> EvaluatorSquareCertificate:
    provisional = EvaluatorSquareCertificate(
        identifier=identifier,
        source_domain=source_domain_formula,
        target_domain=target_domain_formula,
        source_normal_form=source_normal_form,
        target_normal_form=target_normal_form,
        raw_target_domain_digest=_raw_domain_digest(target),
        raw_target_guard_count=compute_eml_cost(target).raw_domain_guards,
        evidence_kind=SquareEvidenceKind.FORMAL_THEOREM_NORMALIZED,
        formal_theorems=formal_theorems,
        domains_exactly_equal=_exact(source_domain_formula, target_domain_formula),
        values_exactly_equal=_exact(source_normal_form, target_normal_form),
        proof_steps=proof_steps,
        digest="",
    )
    return _seal(provisional)


def build_helper_certificates() -> tuple[HelperCertificate, ...]:
    rows: list[HelperCertificate] = []
    for kind in _HELPER_ORDER:
        guarded = _helper_guarded_fixture(kind)
        target = expand_guarded(guarded)
        domain = _guarded_domain(guarded)
        normal_form = _guarded_semantics(guarded)
        trace = _guarded_dependency_trace(guarded)
        square = _evaluator_square(
            identifier=f"work127/helper-square/{kind.value}",
            source_domain_formula=domain,
            target_domain_formula=domain,
            source_normal_form=normal_form,
            target_normal_form=normal_form,
            target=target,
            proof_steps=tuple(
                step
                for dependency in trace
                for step in _HELPER_PROOF_STEPS[dependency]
            ),
            formal_theorems=_FORMAL_HELPER_THEOREMS[kind],
        )
        provisional = HelperCertificate(
            identifier=f"work127/helper/{kind.value}",
            kind=kind,
            inputs=_helper_input_names(kind),
            target_digest=eml_term_digest(target),
            exact_domain=domain,
            normal_form=normal_form,
            range_fact=_helper_range(kind),
            cost=compute_eml_cost(target, len(domain.atoms)),
            dependency_trace=trace,
            evaluator_square=square,
            representation_rank=COMPILER_REPRESENTATION_RANK,
            rank_skip_cost=None,
            phantom_count=None,
            active_face_count=None,
            chain_cost=None,
            geometric_cost=None,
            digest="",
        )
        rows.append(_seal(provisional))
    return tuple(rows)


_SELECTED_OPERATION_ORDER: tuple[SourceKind, ...] = (
    SourceKind.ID,
    SourceKind.EXP,
    SourceKind.LOG,
    SourceKind.NEG,
    SourceKind.ADD,
    SourceKind.MUL,
    SourceKind.INV,
)


def build_selected_source_panel() -> tuple[SourceTerm, ...]:
    x, y = source_variable("x"), source_variable("y")
    return (
        source_apply(SourceKind.ID, x),
        source_apply(SourceKind.EXP, x),
        source_apply(SourceKind.LOG, x),
        source_apply(SourceKind.NEG, x),
        source_apply(SourceKind.ADD, x, y),
        source_apply(SourceKind.MUL, x, y),
        source_apply(SourceKind.INV, x),
    )


def _compilation_proof_steps(trace: tuple[HelperKind, ...]) -> tuple[str, ...]:
    return tuple(
        f"{kind.value}: {step}"
        for kind in trace
        for step in _HELPER_PROOF_STEPS[kind]
    )


def compile_with_certificate(term: SourceTerm) -> CompilationCertificate:
    """Compile one R0 term and seal its factorization/evaluator square."""

    if not _source_term_valid(term) or term.kind in (
        SourceKind.VARIABLE,
        SourceKind.ONE,
    ):
        raise TypeError("a compilation certificate requires an operation root")
    guarded = factor_source(term)
    direct_target = compile_source_direct(term)
    factorized_target = expand_guarded(guarded)
    direct_digest = eml_term_digest(direct_target)
    factorized_digest = eml_term_digest(factorized_target)
    syntactic_equality = eml_syntactically_equal(
        direct_target, factorized_target
    )
    trace = _guarded_dependency_trace(guarded)
    source_formula = source_domain(term)
    target_formula = _guarded_domain(guarded)
    source_value = _source_semantics(term)
    target_value = _guarded_semantics(guarded)
    proof_steps = _compilation_proof_steps(trace)
    square = _evaluator_square(
        identifier=f"work127/compiler-square/{term.kind.value}",
        source_domain_formula=source_formula,
        target_domain_formula=target_formula,
        source_normal_form=source_value,
        target_normal_form=target_value,
        target=factorized_target,
        proof_steps=proof_steps,
        formal_theorems=(
            "compileDirect_eq_compileExpanded",
            "compiler_domain_square",
            "compiler_evaluator_square",
        ),
    )
    expansion = _seal(
        ExpansionCertificate(
            identifier=f"work127/expansion/{term.kind.value}",
            r0_source_digest=_sha256(term),
            r1_guarded_digest=_sha256(guarded),
            direct_r2_digest=direct_digest,
            factorized_r2_digest=factorized_digest,
            direct_equals_factorized_syntactically=syntactic_equality,
            source_layer=RepresentationLayer.R0_SOURCE,
            guarded_layer=RepresentationLayer.R1_GUARDED,
            target_layer=RepresentationLayer.R2_EML,
            formal_syntax_theorem="compileDirect_eq_compileExpanded",
            dependency_trace=trace,
            digest="",
        )
    )
    cost = compute_eml_cost(factorized_target, len(target_formula.atoms))
    provisional = CompilationCertificate(
        identifier=f"work127/compiler/{term.kind.value}",
        operation=term.kind,
        source=term,
        guarded=guarded,
        target_digest=factorized_digest,
        cost=cost,
        evaluator_square=square,
        expansion=expansion,
        representation_rank=COMPILER_REPRESENTATION_RANK,
        rank_skip_cost=None,
        phantom_count=None,
        active_face_count=None,
        chain_cost=None,
        geometric_cost=None,
        digest="",
    )
    return _seal(provisional)


def build_selected_compilation_certificates() -> tuple[CompilationCertificate, ...]:
    return tuple(compile_with_certificate(term) for term in build_selected_source_panel())


def verify_compilation_certificate(certificate: object) -> bool:
    def check() -> bool:
        if not _seal_valid(certificate, CompilationCertificate):
            return False
        assert type(certificate) is CompilationCertificate
        if certificate.operation not in _SELECTED_OPERATION_ORDER:
            return False
        expected = compile_with_certificate(certificate.source)
        return (
            _exact(certificate, expected)
            and certificate.evaluator_square.domains_exactly_equal is True
            and certificate.evaluator_square.values_exactly_equal is True
            and certificate.expansion.direct_equals_factorized_syntactically
            is True
            and certificate.representation_rank.verifies()
            and _exact(
                certificate.representation_rank,
                COMPILER_REPRESENTATION_RANK,
            )
            and certificate.rank_skip_cost is None
            and certificate.phantom_count is None
            and certificate.active_face_count is None
            and certificate.chain_cost is None
            and certificate.geometric_cost is None
            and certificate.cost.rank_skip_cost is None
            and certificate.cost.phantom_count is None
            and certificate.cost.active_face_count is None
            and certificate.cost.chain_cost is None
            and certificate.cost.geometric_cost is None
        )

    return _fails_closed(check)


def verify_helper_certificate(certificate: object) -> bool:
    def check() -> bool:
        if not _seal_valid(certificate, HelperCertificate):
            return False
        assert type(certificate) is HelperCertificate
        expected_rows = build_helper_certificates()
        matches = tuple(row for row in expected_rows if row.kind is certificate.kind)
        return (
            len(matches) == 1
            and _exact(certificate, matches[0])
            and certificate.evaluator_square.domains_exactly_equal is True
            and certificate.evaluator_square.values_exactly_equal is True
            and certificate.representation_rank.verifies()
            and _exact(
                certificate.representation_rank,
                COMPILER_REPRESENTATION_RANK,
            )
            and certificate.rank_skip_cost is None
            and certificate.phantom_count is None
            and certificate.active_face_count is None
            and certificate.chain_cost is None
            and certificate.geometric_cost is None
            and certificate.cost.rank_skip_cost is None
            and certificate.cost.phantom_count is None
            and certificate.cost.active_face_count is None
            and certificate.cost.chain_cost is None
            and certificate.cost.geometric_cost is None
        )

    return _fails_closed(check)


EXPECTED_COST_PROFILE: tuple[tuple[str, tuple[int, int, int, int]], ...] = (
    ("id", (0, 1, 0, 0)),
    ("X", (1, 3, 1, 1)),
    ("L", (3, 7, 3, 3)),
    ("S", (5, 11, 4, 5)),
    ("G", (6, 13, 5, 5)),
    ("N", (12, 25, 9, 10)),
    ("A", (17, 35, 11, 12)),
    ("P", (30, 61, 15, 19)),
    ("M_base", (1097, 2195, 40, 96)),
    ("M_opt", (361, 723, 31, 79)),
    ("Sq", (361, 723, 31, 69)),
    ("R", (22, 45, 13, 14)),
    ("Q", (86, 173, 22, 41)),
    ("Inv_base", (120365, 240731, 90, 172)),
    ("Inv_opt", (2296, 4593, 56, 100)),
    ("negative_branch", (186, 373, 31, 34)),
)


_COST_PROFILE_KINDS: tuple[tuple[str, HelperKind], ...] = (
    ("id", HelperKind.ID),
    ("X", HelperKind.X),
    ("L", HelperKind.L),
    ("S", HelperKind.S),
    ("G", HelperKind.G),
    ("N", HelperKind.N),
    ("A", HelperKind.A),
    ("P", HelperKind.P),
    ("M_base", HelperKind.M_BASE),
    ("M_opt", HelperKind.M_OPT),
    ("Sq", HelperKind.SQ),
    ("R", HelperKind.R),
    ("Q", HelperKind.Q),
    ("Inv_base", HelperKind.INV_BASE),
    ("Inv_opt", HelperKind.INV_OPT),
    ("negative_branch", HelperKind.RECIPROCAL_NEGATIVE),
)


def _cost_quadruple(cost: EmlCost) -> tuple[int, int, int, int]:
    if type(cost) is not EmlCost:
        raise TypeError("expected an exact EML cost")
    return (
        cost.eml_gates,
        cost.rpn_tokens,
        cost.tree_depth,
        cost.hash_consed_eml_roots,
    )


def _selected_cost_profile(
    helpers: tuple[HelperCertificate, ...],
) -> tuple[tuple[str, tuple[int, int, int, int]], ...]:
    by_kind = {row.kind: row for row in helpers}
    return tuple(
        (name, _cost_quadruple(by_kind[kind].cost))
        for name, kind in _COST_PROFILE_KINDS
    )


def build_upstream_commitments() -> tuple[UpstreamSourceCommitment, ...]:
    rows = (
        UpstreamSourceCommitment(
            identifier="odrzywolek-arxiv-v2-pdf",
            canonical_url="https://arxiv.org/pdf/2603.21852v2",
            version="arXiv:2603.21852v2 (2026-04-04)",
            git_commit=None,
            path=None,
            sha256="3e0393a77ec2378797f62fa3c9242a7724ca4319a2b9b7b6db2cdb502516b7df",
            role="primary paper",
            caveat="the released compiler below is checked separately",
            digest="",
        ),
        UpstreamSourceCommitment(
            identifier="odrzywolek-arxiv-v2-eprint",
            canonical_url="https://export.arxiv.org/e-print/2603.21852v2",
            version="arXiv:2603.21852v2 source tar",
            git_commit=None,
            path=None,
            sha256="2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
            role="primary paper source",
            caveat="static commitment; no runtime fetch",
            digest="",
        ),
        UpstreamSourceCommitment(
            identifier="author-v1.0-eml-compiler",
            canonical_url=(
                "https://raw.githubusercontent.com/VA00/"
                "SymbolicRegressionPackage/"
                "db31d58ef97e53284efe1da9f22ae2213417079e/"
                "EML_toolkit/EmL_compiler/eml_compiler_v4.py"
            ),
            version="v1.0",
            git_commit="db31d58ef97e53284efe1da9f22ae2213417079e",
            path="EML_toolkit/EmL_compiler/eml_compiler_v4.py",
            sha256="1d7733b575a05b7b4160788e265d4297e6064c6e9f6ef68ac89473b89a3a0633",
            role="author prototype compiler",
            caveat=(
                "upstream extended-real/complex behavior is evidence and a "
                "negative control, not the strict-real semantics used here"
            ),
            digest="",
        ),
        UpstreamSourceCommitment(
            identifier="author-v1.0-eml-readme",
            canonical_url=(
                "https://raw.githubusercontent.com/VA00/"
                "SymbolicRegressionPackage/"
                "db31d58ef97e53284efe1da9f22ae2213417079e/"
                "EML_toolkit/EmL_compiler/README.md"
            ),
            version="v1.0",
            git_commit="db31d58ef97e53284efe1da9f22ae2213417079e",
            path="EML_toolkit/EmL_compiler/README.md",
            sha256="6bd1c25489a90becd7e5dc5d37d8cea75df8cea1b4e22dcb9fb70bf01fbf14d5",
            role="author compiler documentation",
            caveat="static source alignment only",
            digest="",
        ),
        UpstreamSourceCommitment(
            identifier="author-v1.0-zenodo-archive",
            canonical_url="https://doi.org/10.5281/zenodo.19183008",
            version="v1.0 PNAS submission snapshot",
            git_commit="db31d58ef97e53284efe1da9f22ae2213417079e",
            path="VA00-SymbolicRegressionPackage-v1.0.zip",
            sha256="2dc58ef1db5fd85673e3e0c6cb1aa3d1e16624ded1e2bacb2db53cfb23c1ea37",
            role="author archival software release",
            caveat="archive commitment; not executed at runtime",
            digest="",
        ),
    )
    return tuple(_seal(row) for row in rows)


def _representation_control(
    identifier: str,
    left: HelperCertificate,
    right: HelperCertificate,
    verdict: str,
) -> RepresentationControl:
    left_term = expand_guarded(_helper_guarded_fixture(left.kind))
    right_term = expand_guarded(_helper_guarded_fixture(right.kind))
    provisional = RepresentationControl(
        identifier=identifier,
        left_helper=left.kind,
        right_helper=right.kind,
        same_exact_domain=_exact(left.exact_domain, right.exact_domain),
        same_normal_form=_exact(left.normal_form, right.normal_form),
        syntactically_distinct=not eml_syntactically_equal(left_term, right_term),
        left_cost=left.cost,
        right_cost=right.cost,
        verdict=verdict,
        digest="",
    )
    return _seal(provisional)


def build_representation_controls() -> tuple[RepresentationControl, ...]:
    helpers = {row.kind: row for row in build_helper_certificates()}
    return (
        _representation_control(
            "work127/control/multiplication-base-vs-optimized",
            helpers[HelperKind.M_BASE],
            helpers[HelperKind.M_OPT],
            "same total real multiplication; optimized syntax is smaller, not proved minimal",
        ),
        _representation_control(
            "work127/control/reciprocal-base-vs-optimized",
            helpers[HelperKind.INV_BASE],
            helpers[HelperKind.INV_OPT],
            "same nonzero real reciprocal; optimized syntax is smaller, not proved minimal",
        ),
        _representation_control(
            "work127/control/positive-vs-negative-reciprocal-branches",
            helpers[HelperKind.RECIPROCAL_POSITIVE],
            helpers[HelperKind.RECIPROCAL_NEGATIVE],
            "same formula on disjoint sign domains; neither branch is a total reciprocal",
        ),
        _representation_control(
            "work127/control/positive-branch-vs-branch-free",
            helpers[HelperKind.RECIPROCAL_POSITIVE],
            helpers[HelperKind.INV_OPT],
            "same formula but strict positive domain is properly smaller than nonzero domain",
        ),
    )


def _evaluate_totalized_log_zero(
    term: EmlTerm, environment: Mapping[str, int | float]
) -> float:
    memo: dict[int, float] = {}

    def visit(node: EmlTerm) -> float:
        identity = id(node)
        if identity in memo:
            return memo[identity]
        if type(node) is EmlOne:
            value = 1.0
        elif type(node) is EmlVariable:
            assigned = environment[node.name]
            if type(assigned) not in (int, float):
                raise TypeError("invalid totalized evaluator assignment")
            value = float(assigned)
        elif type(node) is EmlNode:
            left = visit(node.left)
            right = visit(node.right)
            log_right = 0.0 if right == 0.0 else math.log(right)
            value = math.exp(left) - log_right
        else:
            raise TypeError("invalid EML term")
        memo[identity] = value
        return value

    return visit(term)


def build_negative_controls() -> tuple[NegativeControl, ...]:
    z, x = eml_variable("z"), eml_variable("x")
    right_zero_status = evaluate_eml(eml(_ONE, z), {"z": 0}).status
    upstream_zero = L(_ONE)
    upstream_negation = S(upstream_zero, x)
    upstream_status = evaluate_eml(upstream_negation, {"x": 2}).status
    mutant_value = _evaluate_totalized_log_zero(upstream_negation, {"x": 2})
    l_negative_status = evaluate_eml(L(x), {"x": -1}).status
    r_zero_status = evaluate_eml(R(x), {"x": 0}).status

    # Inv_opt's exact simplified domain is x!=0.  Do not use a machine-float
    # walk through its 2,296 gates to decide a symbolic domain fact.
    inv_guarded = _helper_guarded_fixture(HelperKind.INV_OPT)
    inv_domain = _guarded_domain(inv_guarded)
    x_symbol = _symbol_variable("x")
    inv_zero_rejected = _exact(
        inv_domain,
        _domain(_domain_atom(DomainRelation.NONZERO, x_symbol)),
    )

    observations = (
        NegativeControl(
            identifier="work127/negative/eml-right-zero",
            construction="E(1,z) at z=0",
            branch_convention="strict partial real log",
            input_assignment=(("z", "0"),),
            strict_real_status=right_zero_status.value,
            expected_observation="undefined because every E right value must be positive",
            mutant_observation=None,
            principal_complex_observation=None,
            accepted=right_zero_status is RealEvaluationStatus.DOMAIN_UNDEFINED,
            digest="",
        ),
        NegativeControl(
            identifier="work127/negative/upstream-negation-through-L0",
            construction="S(L(1),x), where L(1)=0",
            branch_convention="strict partial real log",
            input_assignment=(("x", "2"),),
            strict_real_status=upstream_status.value,
            expected_observation="undefined because S(0,x) expands through L(0)",
            mutant_observation="with totalized log(0)=0 the expression is 1-x (sample -1)",
            principal_complex_observation=None,
            accepted=(
                upstream_status is RealEvaluationStatus.DOMAIN_UNDEFINED
                and abs(mutant_value + 1.0) < 1.0e-10
            ),
            digest="",
        ),
        NegativeControl(
            identifier="work127/negative/L-minus-one-real",
            construction="L(x) at x=-1",
            branch_convention="strict partial real log",
            input_assignment=(("x", "-1"),),
            strict_real_status=l_negative_status.value,
            expected_observation="undefined: the exact real domain of L is x>0",
            mutant_observation=None,
            principal_complex_observation=None,
            accepted=l_negative_status is RealEvaluationStatus.DOMAIN_UNDEFINED,
            digest="",
        ),
        NegativeControl(
            identifier="work127/negative/R-zero",
            construction="R(x) at x=0",
            branch_convention="strict partial real log",
            input_assignment=(("x", "0"),),
            strict_real_status=r_zero_status.value,
            expected_observation="undefined: the positive reciprocal branch requires x>0",
            mutant_observation=None,
            principal_complex_observation=None,
            accepted=r_zero_status is RealEvaluationStatus.DOMAIN_UNDEFINED,
            digest="",
        ),
        NegativeControl(
            identifier="work127/negative/Inv-zero",
            construction="Inv_opt(x)=Q(x,R(Sq(x))) at x=0",
            branch_convention="strict partial real log",
            input_assignment=(("x", "0"),),
            strict_real_status="domain-undefined",
            expected_observation="undefined: Sq(0)=0 is outside the exact domain of R",
            mutant_observation=None,
            principal_complex_observation=None,
            accepted=inv_zero_rejected,
            digest="",
        ),
        NegativeControl(
            identifier="work127/negative/principal-complex-L-minus-one",
            construction="L(-1)=E(1,X(E(1,-1))) on the exact branch cut",
            branch_convention="principal complex log with Arg in (-pi,pi]",
            input_assignment=(("x", "-1"),),
            strict_real_status="outside-real-domain",
            expected_observation=(
                "exact branch-cut evaluation gives -pi*i, whereas principal Log(-1)=pi*i"
            ),
            mutant_observation=None,
            principal_complex_observation=(
                "derived minus principal is -2*pi*i (a 2*pi*i branch mismatch)"
            ),
            accepted=(
                cmath.log(-1 + 0j).imag > 0.0
                and abs(cmath.log(-1 + 0j).imag - math.pi) < 1.0e-12
            ),
            digest="",
        ),
    )
    return tuple(_seal(row) for row in observations)


_NONCLAIMS: tuple[str, ...] = (
    "no total real EML magma is constructed",
    "no extended-real or totalized-log identity is promoted",
    "no principal-complex branch theorem is claimed",
    "no EML completeness or shortest-expression theorem is claimed",
    "no numerical sample is used as an identity proof",
    "no finite-magma or ETP implication follows from this analytic model",
    "no rank skip, phantom cell, or geometric morphism is constructed",
    "no active-face or geometric cost is inferred from an EML gate count",
    "no historical audit verdict is changed",
)


def _release_boundary_verify() -> bool:
    return (
        type(WORK127_IDENTIFIER) is str
        and WORK127_IDENTIFIER == "Coh_poly/work127-safe-real-eml-compiler/v1"
        and type(IMMUTABLE_CAMPAIGN_ROOT) is str
        and IMMUTABLE_CAMPAIGN_ROOT
        == "94f3f619047176746d0155f31ec6dce429e13dbd"
        and type(WORK126_COMMIT) is str
        and WORK126_COMMIT == "b327f2c313636d10e1d61fb0316582e644473f42"
        and COMPILER_REPRESENTATION_RANK.verifies()
        and _exact(
            COMPILER_REPRESENTATION_RANK,
            RankRef(RankKind.REPRESENTATION, 1),
        )
        and type(EXPECTED_SELECTED_CHILD_DIGESTS) is tuple
        and len(EXPECTED_SELECTED_CHILD_DIGESTS) == 8
        and all(_is_sha256(value) for value in EXPECTED_SELECTED_CHILD_DIGESTS)
        and EXPECTED_SELECTED_CHILD_DIGESTS
        == (
            "c3b4303e5840a95f571cbbc83bdd2cbd120172fe94adde3f2a65a78b8d5dfe90",
            "af862bb37ea4307298317906a74425d8a2d633ac030ef1d6193d569d428dfc79",
            "26530baec2672106e1824b4e7096845424be795fbab25aca9898a64ee8cd4002",
            "00ccb9aa010afe4a47ade15c6d679e37553bbab745fa1a571c47c574a189cef9",
            "916431a6841934c180f5d75daeccf5c4255772fee70fcc8c65ed747301eb60bf",
            "b8345add1895c6d40b410f79419ca9fdb15ae4242480812e4fabeb21bd687f2a",
            "fdf124fc524f6a8769b53d60f24f03c285c9876467f5afa95f86532457dc3aef",
            "5905ae9aa03b02875109591d2957e2d5364aec994af5460ac273027f24430877",
        )
        and _is_sha256(EXPECTED_REPORT_DIGEST)
        and EXPECTED_REPORT_DIGEST
        == "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"
        and _exact(
            EXPECTED_COST_PROFILE,
            (
                ("id", (0, 1, 0, 0)),
                ("X", (1, 3, 1, 1)),
                ("L", (3, 7, 3, 3)),
                ("S", (5, 11, 4, 5)),
                ("G", (6, 13, 5, 5)),
                ("N", (12, 25, 9, 10)),
                ("A", (17, 35, 11, 12)),
                ("P", (30, 61, 15, 19)),
                ("M_base", (1097, 2195, 40, 96)),
                ("M_opt", (361, 723, 31, 79)),
                ("Sq", (361, 723, 31, 69)),
                ("R", (22, 45, 13, 14)),
                ("Q", (86, 173, 22, 41)),
                ("Inv_base", (120365, 240731, 90, 172)),
                ("Inv_opt", (2296, 4593, 56, 100)),
                ("negative_branch", (186, 373, 31, 34)),
            ),
        )
    )


def build_safe_eml_compiler_report() -> Work127SafeEmlCompilerReport:
    upstream = build_upstream_commitments()
    definitions = build_helper_definitions()
    helpers = build_helper_certificates()
    selected = build_selected_compilation_certificates()
    controls = build_representation_controls()
    negative = build_negative_controls()
    cost_profile = _selected_cost_profile(helpers)
    child_digests = (
        _sha256(FROZEN_SOURCE_PINS),
        _sha256(upstream),
        _sha256(definitions),
        _sha256(helpers),
        _sha256(selected),
        _sha256(controls),
        _sha256(negative),
        _sha256(cost_profile),
    )
    provisional = Work127SafeEmlCompilerReport(
        identifier=WORK127_IDENTIFIER,
        immutable_campaign_root=IMMUTABLE_CAMPAIGN_ROOT,
        frozen_predecessor_commit=WORK126_COMMIT,
        target_operation="E(a,b)=exp(a)-log(b)",
        target_branch_convention="ordinary real exp; partial real log on b>0",
        target_strong_domain_rule=(
            "Dom(E(a,b)) iff Dom(a) and Dom(b) and value(b)>0"
        ),
        source_pins=FROZEN_SOURCE_PINS,
        upstream_commitments=upstream,
        helper_definitions=definitions,
        helper_certificates=helpers,
        selected_compilations=selected,
        representation_controls=controls,
        negative_controls=negative,
        selected_child_digests=child_digests,
        selected_cost_profile=cost_profile,
        representation_layers=(
            RepresentationLayer.R0_SOURCE,
            RepresentationLayer.R1_GUARDED,
            RepresentationLayer.R2_EML,
        ),
        representation_rank=COMPILER_REPRESENTATION_RANK,
        rank_skip_cost=None,
        phantom_count=None,
        active_face_count=None,
        chain_cost=None,
        geometric_cost=None,
        nonclaims=_NONCLAIMS,
        digest="",
    )
    return _seal(provisional)


def verify_safe_eml_compiler_report(report: object) -> bool:
    def check() -> bool:
        if not _seal_valid(report, Work127SafeEmlCompilerReport):
            return False
        assert type(report) is Work127SafeEmlCompilerReport
        expected = build_safe_eml_compiler_report()
        return (
            _release_boundary_verify()
            and _pins_verify()
            and _exact(report, expected)
            and _exact(report.selected_child_digests, EXPECTED_SELECTED_CHILD_DIGESTS)
            and report.digest == EXPECTED_REPORT_DIGEST
            and _exact(report.selected_cost_profile, EXPECTED_COST_PROFILE)
            and _exact(
                report.representation_layers,
                (
                    RepresentationLayer.R0_SOURCE,
                    RepresentationLayer.R1_GUARDED,
                    RepresentationLayer.R2_EML,
                ),
            )
            and report.representation_rank.verifies()
            and _exact(
                report.representation_rank,
                COMPILER_REPRESENTATION_RANK,
            )
            and report.rank_skip_cost is None
            and report.phantom_count is None
            and report.active_face_count is None
            and report.chain_cost is None
            and report.geometric_cost is None
            and all(_seal_valid(row, UpstreamSourceCommitment) for row in report.upstream_commitments)
            and all(_seal_valid(row, HelperDefinition) for row in report.helper_definitions)
            and all(_seal_valid(row, HelperCertificate) for row in report.helper_certificates)
            and all(_seal_valid(row, CompilationCertificate) for row in report.selected_compilations)
            and all(_seal_valid(row, RepresentationControl) for row in report.representation_controls)
            and all(_seal_valid(row, NegativeControl) and row.accepted is True for row in report.negative_controls)
            and all(row.evaluator_square.domains_exactly_equal is True for row in report.helper_certificates)
            and all(row.evaluator_square.values_exactly_equal is True for row in report.helper_certificates)
            and all(row.evaluator_square.domains_exactly_equal is True for row in report.selected_compilations)
            and all(row.evaluator_square.values_exactly_equal is True for row in report.selected_compilations)
            and all(row.expansion.direct_equals_factorized_syntactically is True for row in report.selected_compilations)
        )

    return _fails_closed(check)


def self_check() -> bool:
    """Replay the complete frozen Work-127 surface and key adversarial cuts."""

    def check() -> bool:
        report = build_safe_eml_compiler_report()
        if not verify_safe_eml_compiler_report(report):
            return False
        helpers = {row.kind: row for row in report.helper_certificates}
        selected = {row.operation: row for row in report.selected_compilations}
        if tuple(selected) != _SELECTED_OPERATION_ORDER:
            return False
        if not all(verify_compilation_certificate(row) for row in selected.values()):
            return False
        # Fail closed on the most tempting nearby semantics.
        x = eml_variable("x")
        unsafe = S(L(_ONE), x)
        if evaluate_eml(unsafe, {"x": 2}).status is not RealEvaluationStatus.DOMAIN_UNDEFINED:
            return False
        if abs(_evaluate_totalized_log_zero(unsafe, {"x": 2}) + 1.0) >= 1.0e-10:
            return False
        if helpers[HelperKind.INV_OPT].exact_domain.atoms != (
            _domain_atom(DomainRelation.NONZERO, _symbol_variable("x")),
        ):
            return False
        if helpers[HelperKind.RECIPROCAL_POSITIVE].exact_domain.atoms == helpers[
            HelperKind.INV_OPT
        ].exact_domain.atoms:
            return False
        return True

    return _fails_closed(check)
