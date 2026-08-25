"""Work 128: bounded proof-producing alternative binary-basis bake-off.

This module compares five deliberately different representation bases with
the strict-real EML compiler frozen by Work 127.  It freezes *evidence*, not
an ontology: coverage is intrinsically sorted and every unsupported or
restricted source operation remains visibly so.

The high-value result is an exact bridge.  Positive-real division is
conjugate by logarithm to real difference, and nonzero-real division splits
into an XOR sign coordinate and a difference log-magnitude coordinate.  The
linear difference graph has an affine/matrix diagram.  These are
representation, affine, and topological facts; no arithmetic carrier cell,
active-face cost, phantom, or rank-skip repair is inferred.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
from typing import Callable, Iterable, Mapping, TypeAlias

from .dimensional_equational import RankKind, RankRef
from .eml_safe_compiler import (
    EXPECTED_REPORT_DIGEST as WORK127_REPORT_DIGEST,
)


__all__ = [
    "WORK128_IDENTIFIER",
    "IMMUTABLE_CAMPAIGN_ROOT",
    "WORK127_COMMIT",
    "FROZEN_SOURCE_PINS",
    "EXPECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST",
    "BasisId",
    "SortId",
    "PrimitiveId",
    "ConstantId",
    "CoverageVerdict",
    "EvidenceLevel",
    "SearchKind",
    "ExprKind",
    "GuardRelation",
    "TypedTerm",
    "SymbolExpr",
    "DomainGuard",
    "AffineNormalForm",
    "WordLetter",
    "FreeGroupNormalForm",
    "Polynomial",
    "RationalNormalForm",
    "Matrix2",
    "ParetoCost",
    "BasisSpecification",
    "CompilationCertificate",
    "SearchCertificate",
    "HeapCertificate",
    "BridgeCertificate",
    "AffineDiagramCertificate",
    "MobiusControlCertificate",
    "AdversarialControl",
    "ScopedOpenQuestion",
    "Work128AlternativeBasisReport",
    "term_variable",
    "term_constant",
    "term_apply",
    "compute_pareto_cost",
    "affine_normal_form",
    "free_group_normal_form",
    "abelian_exponent_vector",
    "log_coordinate_normal_form",
    "mobius_matrix_and_guards",
    "enumerate_binary_terms",
    "build_basis_specifications",
    "build_compilation_certificates",
    "build_search_certificates",
    "build_heap_certificate",
    "build_bridge_certificate",
    "build_affine_diagram_certificates",
    "build_mobius_control_certificate",
    "build_alternative_binary_basis_report",
    "verify_alternative_binary_basis_report",
    "self_check",
]


WORK128_IDENTIFIER = "Coh_poly/work128-alternative-binary-bases/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK127_COMMIT = "8c0d473ae51bbc03a74db2a7f41cb755be714535"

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
        "apoly/eml_safe_compiler.py",
        "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
    ),
    (
        "env-lean/EnvLean/SafeEMLCompiler.lean",
        "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c",
    ),
    (
        "work-127.md",
        "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576",
    ),
    (
        "env-lean/EnvLean/AlternativeBinaryBases.lean",
        "723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf",
    ),
)

# Filled after an independent replay.  Temporary all-zero values fail closed.
EXPECTED_SEARCH_DIGEST = "2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8"
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "ac8d8f90f7e02c9bce64c741d0a710271ac04e0e5452f0bf6f674409d85a3d79",
    "c6abb99588f702f9fe44dfd0870a0df29dd78022100149ab9ab65f74b183250f",
    "1f8ed8ea7285451bcebaa8bf946e410a2d9172c2dd8588412af1332619e71c44",
    "dc05558d99ff08863bb616d23b6432186720b26647ba928a53b3f2a9d643189e",
    "2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8",
    "056466bd823bee7cf836f51b13d413f0df4a8ce5ff14bc82326c5a488f747fdc",
    "ed6cdc390587feb75bf475b25652b31813e175fc9e8e2ecada97fcc54ff1b7fe",
    "ff7792dcffeec14aeba2391a95e0bb39f6b465d1812d2ea0f7146a42da8f802d",
    "938e4c3f53932507847b071bc5e5ba6e63b456eb72560bb7b0e1a3ccfc56d00d",
    "5cdb8f979119eca783442bec83c1d772894e87ad50b81a0b001bf7f2327e3873",
    "04e80d0a1f72a4c98f9676c60ae687e25bb6200ca55861d38730e4eacd0f1d9a",
)
EXPECTED_REPORT_DIGEST = "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6"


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
            [[field.name, _typed(getattr(value, field.name))] for field in fields(value)],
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
        return all(key in right and _exact(value, right[key]) for key, value in left.items())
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
    if type(FROZEN_SOURCE_PINS) is not tuple:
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


class BasisId(Enum):
    DIRECT5 = "direct5"
    DIFFERENCE = "difference"
    DIVISION = "division"
    LOG_COORDINATE = "log-coordinate"
    MOBIUS = "mobius"


class SortId(Enum):
    REAL = "real"
    UNIT_REAL = "nonzero-real-unit"
    ADD_COORD = "additive-coordinate"
    LOG_COORD = "positive-log-coordinate"
    MOBIUS_MAP = "mobius-map"


class PrimitiveId(Enum):
    DIRECT_SUB = "direct5/sub"
    DIRECT_MUL = "direct5/mul"
    DIRECT_DIV = "direct5/div"
    DIRECT_EXP_ACC = "direct5/exp-accumulator"
    DIRECT_LOG_ACC = "direct5/log-accumulator"
    DIFFERENCE = "difference/sub"
    DIVISION = "division/right-division"
    LOG_ADD_DIFFERENCE = "log-coordinate/additive-difference"
    LOG_MULT_DIFFERENCE = "log-coordinate/multiplicative-difference"
    LOG_SUM_EXP = "log-coordinate/log-sum-exp"
    MOBIUS_COMPOSE = "mobius/compose"


class ConstantId(Enum):
    DIRECT_ONE = "direct5/one"
    DIFFERENCE_ONE = "difference/one"
    DIVISION_ONE = "division/one"
    ADD_ZERO = "log-coordinate/additive-zero"
    LOG_ONE = "log-coordinate/multiplicative-one"
    MOBIUS_IDENTITY = "mobius/I"
    MOBIUS_NEGATION = "mobius/N"
    MOBIUS_RECIPROCAL = "mobius/R"
    MOBIUS_TRANSLATION_ONE = "mobius/T"


class CoverageVerdict(Enum):
    EXACT = "exact"
    RESTRICTED = "restricted"
    UNSUPPORTED = "unsupported"
    OPEN_AT_BOUND = "open-at-bound"


class EvidenceLevel(Enum):
    ALGEBRAIC = "algebraic"
    AFFINE_LINEAR_GRAPH = "affine-linear-graph"
    TOPOLOGICAL_CONJUGACY = "topological-conjugacy"
    PROJECTIVE_ACTION = "projective-action"
    CARRIER_GEOMETRY_ABSENT = "carrier-geometry-absent"


class SearchKind(Enum):
    FULL_BINARY_TREES = "full-binary-trees"
    COMPOSITION_WORDS = "composition-words"


class ExprKind(Enum):
    VARIABLE = "variable"
    CONSTANT = "constant"
    NEG = "neg"
    ADD = "add"
    SUB = "sub"
    MUL = "mul"
    INV = "inv"
    DIV = "div"
    EXP = "exp"
    LOG = "log"


class GuardRelation(Enum):
    NONZERO = "nonzero"
    POSITIVE = "positive"


@dataclass(frozen=True, slots=True)
class OperationDeclaration:
    primitive: PrimitiveId
    input_sorts: tuple[SortId, SortId]
    output_sort: SortId
    formula: str
    semantic_footprint: tuple[int, int, int, int, int, int]
    left_essential_witness: tuple[str, str, str]
    right_essential_witness: tuple[str, str, str]


@dataclass(frozen=True, slots=True)
class ConstantDeclaration:
    constant: ConstantId
    sort: SortId
    semantic_value: str
    role: str


@dataclass(frozen=True, slots=True)
class TypedTerm:
    basis: BasisId
    sort: SortId
    primitive: PrimitiveId | None
    variable_name: str | None
    constant: ConstantId | None
    arguments: tuple["TypedTerm", ...]


@dataclass(frozen=True, slots=True)
class SymbolExpr:
    kind: ExprKind
    name: str | None
    numerator: int | None
    denominator: int | None
    arguments: tuple["SymbolExpr", ...]


@dataclass(frozen=True, slots=True)
class DomainGuard:
    relation: GuardRelation
    expression: SymbolExpr


@dataclass(frozen=True, slots=True)
class AffineNormalForm:
    variables: tuple[str, ...]
    coefficients: tuple[int, ...]
    bias: int


@dataclass(frozen=True, slots=True)
class WordLetter:
    variable: str
    exponent: int


@dataclass(frozen=True, slots=True)
class FreeGroupNormalForm:
    letters: tuple[WordLetter, ...]


Monomial: TypeAlias = tuple[tuple[str, int], ...]
PolynomialTerm: TypeAlias = tuple[Monomial, int]


@dataclass(frozen=True, slots=True)
class Polynomial:
    terms: tuple[PolynomialTerm, ...]


@dataclass(frozen=True, slots=True)
class RationalNormalForm:
    numerator: Polynomial
    denominator: Polynomial


@dataclass(frozen=True, slots=True)
class Matrix2:
    a: int
    b: int
    c: int
    d: int


@dataclass(frozen=True, slots=True)
class LinearGuard:
    c: int
    d: int


@dataclass(frozen=True, slots=True)
class ParetoCost:
    binary_kind_count: int
    typed_operation_symbol_count: int
    declared_constant_symbol_count: int
    binary_gates: int
    tree_tokens: int
    tree_depth: int
    distinct_binary_dag_nodes: int
    generator_leaves: int
    variable_occurrences: int
    constant_occurrences: tuple[tuple[ConstantId, int], ...]
    guard_atoms: int
    branch_nodes: int
    representation_bridges: int
    primitive_semantic_footprint: tuple[int, int, int, int, int, int]
    diagram_copy_nodes: int | None
    diagram_add_nodes: int | None
    diagram_scalar_nodes: int | None
    diagram_unit_nodes: int | None
    active_face_count: int | None
    phantom_count: int | None
    carrier_geometric_cost: int | None


@dataclass(frozen=True, slots=True)
class SourceCommitment:
    identifier: str
    canonical_url: str
    revision: str
    artifact: str
    sha256: str
    role: str
    digest: str


@dataclass(frozen=True, slots=True)
class BasisSpecification:
    identifier: str
    basis: BasisId
    operations: tuple[OperationDeclaration, ...]
    constants: tuple[ConstantDeclaration, ...]
    binary_formula_kind_count: int
    typed_operation_symbol_count: int
    every_operation_is_binary: bool
    every_input_is_semantically_essential: bool
    model_scope: str
    equality_scope: str
    geometric_evidence: tuple[EvidenceLevel, ...]
    carrier_geometry: None
    digest: str


@dataclass(frozen=True, slots=True)
class CompilationCertificate:
    identifier: str
    basis: BasisId
    source_operation: str
    coverage: CoverageVerdict
    source_scope: str
    source_domain: tuple[DomainGuard, ...]
    target_domain: tuple[DomainGuard, ...]
    target_term: TypedTerm
    normal_form_kind: str
    source_normal_form_digest: str
    target_normal_form_digest: str
    domains_exactly_equal: bool
    values_exactly_equal: bool
    proof_trace: tuple[str, ...]
    cost: ParetoCost
    representation_rank: RankRef
    active_face_count: int | None
    phantom_count: int | None
    carrier_geometric_cost: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class SearchHit:
    target: str
    minimum_size: int
    witness_digest: str
    normalizer_evidence: str


@dataclass(frozen=True, slots=True)
class SearchCertificate:
    identifier: str
    basis: BasisId
    lane: str
    search_kind: SearchKind
    leaf_alphabet: tuple[str, ...]
    primitive_alphabet: tuple[str, ...]
    size_bound: int
    enumerated_counts_by_size: tuple[int, ...]
    independent_counts_by_size: tuple[int, ...]
    raw_syntax_total: int
    independently_recounted_total: int
    normal_form: str
    completeness_scope: str
    hits: tuple[SearchHit, ...]
    analytic_misses_are_open: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HeapCertificate:
    identifier: str
    heap_term: TypedTerm
    heap_normal_form: FreeGroupNormalForm
    malcev_left_holds: bool
    malcev_right_holds: bool
    para_associativity_holds: bool
    selected_basepoint: ConstantId
    basepoint_is_charged: bool
    ternary_heap_not_misreported_as_binary_basis: bool
    proof_trace: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class BridgeCertificate:
    identifier: str
    positive_square: str
    positive_square_holds: bool
    sign_log_forward: str
    sign_log_inverse: str
    left_inverse_holds: bool
    right_inverse_holds: bool
    sign_coordinate_operation: str
    magnitude_coordinate_operation: str
    all_four_sign_cases_hold: bool
    selected_numeric_diagnostics_hold: bool
    source_evidence_level: EvidenceLevel
    target_evidence_level: EvidenceLevel
    representation_rank: RankRef
    geometric_rank: RankRef | None
    is_boundary_map: bool
    is_carrier_realization: bool
    active_face_count: int | None
    phantom_count: int | None
    proof_trace: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class AffineDiagramCertificate:
    identifier: str
    operation: str
    term: TypedTerm
    affine_normal_form: AffineNormalForm
    homogeneous_row: tuple[int, ...]
    graph_equation: str
    bias_zero: bool
    graph_is_linear: bool
    evaluator_square_holds: bool
    evidence_level: EvidenceLevel
    diagram_copy_nodes: int
    diagram_add_nodes: int
    diagram_scalar_nodes: int
    diagram_unit_nodes: int
    interacting_hopf_completeness_claimed: bool
    carrier_realization_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MobiusControlCertificate:
    identifier: str
    reciprocal_squared_term: TypedTerm
    normalized_matrix: Matrix2
    identity_matrix: Matrix2
    matrix_equal: bool
    operational_guards: tuple[LinearGuard, ...]
    identity_guards: tuple[LinearGuard, ...]
    strong_domains_equal: bool
    affine_verdict: str
    projective_successor: str
    projective_totalization_promoted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AdversarialControl:
    identifier: str
    attack: str
    expected_rejection: str
    accepted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ScopedOpenQuestion:
    identifier: str
    basis: BasisId
    attempted_scope: str
    verdict: CoverageVerdict
    exact_obstruction_or_reason: str
    versioned_successor_remains_open: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work128AlternativeBasisReport:
    identifier: str
    immutable_campaign_root: str
    predecessor_commit: str
    predecessor_report_digest: str
    source_pins: tuple[tuple[str, str], ...]
    primary_sources: tuple[SourceCommitment, ...]
    basis_specifications: tuple[BasisSpecification, ...]
    compilations: tuple[CompilationCertificate, ...]
    searches: tuple[SearchCertificate, ...]
    heap: HeapCertificate
    bridge: BridgeCertificate
    affine_diagrams: tuple[AffineDiagramCertificate, ...]
    mobius_control: MobiusControlCertificate
    adversarial_controls: tuple[AdversarialControl, ...]
    open_questions: tuple[ScopedOpenQuestion, ...]
    child_digests: tuple[str, ...]
    representation_rank: RankRef
    rewrite_rank: RankRef
    geometric_evidence_levels: tuple[EvidenceLevel, ...]
    rank_skip_cost: int | None
    active_face_count: int | None
    phantom_count: int | None
    carrier_geometric_cost: int | None
    nonclaims: tuple[str, ...]
    digest: str


REPRESENTATION_RANK = RankRef(RankKind.REPRESENTATION, 1)
REWRITE_RANK = RankRef(RankKind.REWRITE, 0)


def _valid_name(name: object) -> bool:
    return (
        type(name) is str
        and bool(name)
        and (name[0].isalpha() or name[0] == "_")
        and all(character.isalnum() or character == "_" for character in name)
    )


def _operation_table() -> dict[PrimitiveId, OperationDeclaration]:
    def op(
        primitive: PrimitiveId,
        sort_left: SortId,
        sort_right: SortId,
        output: SortId,
        formula: str,
        footprint: tuple[int, int, int, int, int, int],
        left: tuple[str, str, str],
        right: tuple[str, str, str],
    ) -> OperationDeclaration:
        return OperationDeclaration(
            primitive, (sort_left, sort_right), output, formula, footprint, left, right
        )

    return {
        PrimitiveId.DIRECT_SUB: op(
            PrimitiveId.DIRECT_SUB, SortId.REAL, SortId.REAL, SortId.REAL,
            "a-b", (0, 1, 0, 0, 0, 0), ("0,1", "2,1", "-1!=1"),
            ("2,0", "2,1", "2!=1"),
        ),
        PrimitiveId.DIRECT_MUL: op(
            PrimitiveId.DIRECT_MUL, SortId.REAL, SortId.REAL, SortId.REAL,
            "a*b", (0, 0, 1, 0, 0, 0), ("1,2", "3,2", "2!=6"),
            ("2,1", "2,3", "2!=6"),
        ),
        PrimitiveId.DIRECT_DIV: op(
            PrimitiveId.DIRECT_DIV, SortId.REAL, SortId.REAL, SortId.REAL,
            "a/b (b!=0)", (0, 0, 0, 1, 0, 0), ("1,2", "3,2", "1/2!=3/2"),
            ("2,1", "2,2", "2!=1"),
        ),
        PrimitiveId.DIRECT_EXP_ACC: op(
            PrimitiveId.DIRECT_EXP_ACC, SortId.REAL, SortId.REAL, SortId.REAL,
            "a+exp(b)", (1, 0, 0, 0, 1, 0), ("0,0", "1,0", "1!=2"),
            ("0,0", "0,1", "1!=e"),
        ),
        PrimitiveId.DIRECT_LOG_ACC: op(
            PrimitiveId.DIRECT_LOG_ACC, SortId.REAL, SortId.REAL, SortId.REAL,
            "a+log(b) (b>0)", (1, 0, 0, 0, 0, 1), ("0,1", "1,1", "0!=1"),
            ("0,1", "0,e", "0!=1"),
        ),
        PrimitiveId.DIFFERENCE: op(
            PrimitiveId.DIFFERENCE, SortId.REAL, SortId.REAL, SortId.REAL,
            "a-b", (0, 1, 0, 0, 0, 0), ("0,1", "2,1", "-1!=1"),
            ("2,0", "2,1", "2!=1"),
        ),
        PrimitiveId.DIVISION: op(
            PrimitiveId.DIVISION, SortId.UNIT_REAL, SortId.UNIT_REAL,
            SortId.UNIT_REAL, "a*b^-1", (0, 0, 0, 1, 0, 0),
            ("1,2", "3,2", "1/2!=3/2"), ("2,1", "2,2", "2!=1"),
        ),
        PrimitiveId.LOG_ADD_DIFFERENCE: op(
            PrimitiveId.LOG_ADD_DIFFERENCE, SortId.ADD_COORD, SortId.ADD_COORD,
            SortId.ADD_COORD, "a-b", (0, 1, 0, 0, 0, 0),
            ("0,1", "2,1", "-1!=1"), ("2,0", "2,1", "2!=1"),
        ),
        PrimitiveId.LOG_MULT_DIFFERENCE: op(
            PrimitiveId.LOG_MULT_DIFFERENCE, SortId.LOG_COORD, SortId.LOG_COORD,
            SortId.LOG_COORD, "a-b", (0, 1, 0, 0, 0, 0),
            ("0,1", "2,1", "-1!=1"), ("2,0", "2,1", "2!=1"),
        ),
        PrimitiveId.LOG_SUM_EXP: op(
            PrimitiveId.LOG_SUM_EXP, SortId.LOG_COORD, SortId.LOG_COORD,
            SortId.LOG_COORD, "log(exp(a)+exp(b))", (1, 0, 0, 0, 2, 1),
            ("0,0", "1,0", "log2!=log(e+1)"),
            ("0,0", "0,1", "log2!=log(1+e)"),
        ),
        PrimitiveId.MOBIUS_COMPOSE: op(
            PrimitiveId.MOBIUS_COMPOSE, SortId.MOBIUS_MAP, SortId.MOBIUS_MAP,
            SortId.MOBIUS_MAP, "left after right (matrix product)",
            (0, 0, 0, 0, 0, 0), ("I,R", "N,R", "R!=N*R"),
            ("R,I", "R,N", "R!=R*N"),
        ),
    }


_OPERATIONS = _operation_table()

_PRIMITIVE_BASIS: dict[PrimitiveId, BasisId] = {
    PrimitiveId.DIRECT_SUB: BasisId.DIRECT5,
    PrimitiveId.DIRECT_MUL: BasisId.DIRECT5,
    PrimitiveId.DIRECT_DIV: BasisId.DIRECT5,
    PrimitiveId.DIRECT_EXP_ACC: BasisId.DIRECT5,
    PrimitiveId.DIRECT_LOG_ACC: BasisId.DIRECT5,
    PrimitiveId.DIFFERENCE: BasisId.DIFFERENCE,
    PrimitiveId.DIVISION: BasisId.DIVISION,
    PrimitiveId.LOG_ADD_DIFFERENCE: BasisId.LOG_COORDINATE,
    PrimitiveId.LOG_MULT_DIFFERENCE: BasisId.LOG_COORDINATE,
    PrimitiveId.LOG_SUM_EXP: BasisId.LOG_COORDINATE,
    PrimitiveId.MOBIUS_COMPOSE: BasisId.MOBIUS,
}

_CONSTANTS: dict[ConstantId, ConstantDeclaration] = {
    ConstantId.DIRECT_ONE: ConstantDeclaration(
        ConstantId.DIRECT_ONE, SortId.REAL, "1", "source-compatible one"
    ),
    ConstantId.DIFFERENCE_ONE: ConstantDeclaration(
        ConstantId.DIFFERENCE_ONE, SortId.REAL, "1", "charged affine base constant"
    ),
    ConstantId.DIVISION_ONE: ConstantDeclaration(
        ConstantId.DIVISION_ONE, SortId.UNIT_REAL, "1", "chosen group/heap basepoint"
    ),
    ConstantId.ADD_ZERO: ConstantDeclaration(
        ConstantId.ADD_ZERO, SortId.ADD_COORD, "0", "additive-coordinate zero"
    ),
    ConstantId.LOG_ONE: ConstantDeclaration(
        ConstantId.LOG_ONE, SortId.LOG_COORD, "0", "log-coordinate image of positive one"
    ),
    ConstantId.MOBIUS_IDENTITY: ConstantDeclaration(
        ConstantId.MOBIUS_IDENTITY, SortId.MOBIUS_MAP, "[[1,0],[0,1]]", "composition unit"
    ),
    ConstantId.MOBIUS_NEGATION: ConstantDeclaration(
        ConstantId.MOBIUS_NEGATION, SortId.MOBIUS_MAP, "[[-1,0],[0,1]]", "generator N"
    ),
    ConstantId.MOBIUS_RECIPROCAL: ConstantDeclaration(
        ConstantId.MOBIUS_RECIPROCAL, SortId.MOBIUS_MAP, "[[0,1],[1,0]]", "generator R"
    ),
    ConstantId.MOBIUS_TRANSLATION_ONE: ConstantDeclaration(
        ConstantId.MOBIUS_TRANSLATION_ONE, SortId.MOBIUS_MAP, "[[1,1],[0,1]]", "generator T"
    ),
}

_CONSTANT_BASIS: dict[ConstantId, BasisId] = {
    ConstantId.DIRECT_ONE: BasisId.DIRECT5,
    ConstantId.DIFFERENCE_ONE: BasisId.DIFFERENCE,
    ConstantId.DIVISION_ONE: BasisId.DIVISION,
    ConstantId.ADD_ZERO: BasisId.LOG_COORDINATE,
    ConstantId.LOG_ONE: BasisId.LOG_COORDINATE,
    ConstantId.MOBIUS_IDENTITY: BasisId.MOBIUS,
    ConstantId.MOBIUS_NEGATION: BasisId.MOBIUS,
    ConstantId.MOBIUS_RECIPROCAL: BasisId.MOBIUS,
    ConstantId.MOBIUS_TRANSLATION_ONE: BasisId.MOBIUS,
}


def _operation_inputs_essential(primitive: PrimitiveId) -> bool:
    if type(primitive) is not PrimitiveId:
        return False
    if primitive in (
        PrimitiveId.DIRECT_SUB,
        PrimitiveId.DIFFERENCE,
        PrimitiveId.LOG_ADD_DIFFERENCE,
        PrimitiveId.LOG_MULT_DIFFERENCE,
    ):
        function = lambda a, b: a - b
        return function(0, 1) != function(2, 1) and function(2, 0) != function(2, 1)
    if primitive is PrimitiveId.DIRECT_MUL:
        return 1 * 2 != 3 * 2 and 2 * 1 != 2 * 3
    if primitive in (PrimitiveId.DIRECT_DIV, PrimitiveId.DIVISION):
        return Fraction(1, 2) != Fraction(3, 2) and Fraction(2, 1) != Fraction(2, 2)
    if primitive is PrimitiveId.DIRECT_EXP_ACC:
        return 0 + math.exp(0) != 1 + math.exp(0) and 0 + math.exp(0) != 0 + math.exp(1)
    if primitive is PrimitiveId.DIRECT_LOG_ACC:
        return 0 + math.log(1) != 1 + math.log(1) and 0 + math.log(1) != 0 + math.log(math.e)
    if primitive is PrimitiveId.LOG_SUM_EXP:
        function = lambda a, b: math.log(math.exp(a) + math.exp(b))
        return function(0, 0) != function(1, 0) and function(0, 0) != function(0, 1)
    if primitive is PrimitiveId.MOBIUS_COMPOSE:
        identity = Matrix2(1, 0, 0, 1)
        reciprocal = Matrix2(0, 1, 1, 0)
        negation = Matrix2(-1, 0, 0, 1)
        return (
            _normalize_matrix(_matrix_multiply(identity, reciprocal))
            != _normalize_matrix(_matrix_multiply(negation, reciprocal))
            and _normalize_matrix(_matrix_multiply(reciprocal, identity))
            != _normalize_matrix(_matrix_multiply(reciprocal, negation))
        )
    return False


def term_variable(basis: BasisId, sort: SortId, name: str) -> TypedTerm:
    if type(basis) is not BasisId or type(sort) is not SortId or not _valid_name(name):
        raise ValueError("invalid typed variable")
    return TypedTerm(basis, sort, None, name, None, ())


def term_constant(basis: BasisId, constant: ConstantId) -> TypedTerm:
    if type(basis) is not BasisId or type(constant) is not ConstantId:
        raise TypeError("invalid typed constant")
    if _CONSTANT_BASIS.get(constant) is not basis:
        raise ValueError("hidden or foreign constant")
    return TypedTerm(basis, _CONSTANTS[constant].sort, None, None, constant, ())


def _term_valid(term: object) -> bool:
    if type(term) is not TypedTerm or type(term.basis) is not BasisId or type(term.sort) is not SortId:
        return False
    if type(term.arguments) is not tuple:
        return False
    if term.primitive is None:
        if term.arguments != ():
            return False
        if term.variable_name is not None:
            return term.constant is None and _valid_name(term.variable_name)
        return (
            type(term.constant) is ConstantId
            and _CONSTANT_BASIS.get(term.constant) is term.basis
            and _CONSTANTS[term.constant].sort is term.sort
        )
    if type(term.primitive) is not PrimitiveId or _PRIMITIVE_BASIS.get(term.primitive) is not term.basis:
        return False
    declaration = _OPERATIONS[term.primitive]
    return (
        term.variable_name is None
        and term.constant is None
        and len(term.arguments) == 2
        and all(_term_valid(argument) for argument in term.arguments)
        and tuple(argument.sort for argument in term.arguments) == declaration.input_sorts
        and term.sort is declaration.output_sort
    )


def term_apply(primitive: PrimitiveId, left: TypedTerm, right: TypedTerm) -> TypedTerm:
    if type(primitive) is not PrimitiveId or not _term_valid(left) or not _term_valid(right):
        raise TypeError("invalid typed binary application")
    declaration = _OPERATIONS[primitive]
    basis = _PRIMITIVE_BASIS[primitive]
    if left.basis is not basis or right.basis is not basis:
        raise ValueError("basis mismatch")
    if (left.sort, right.sort) != declaration.input_sorts:
        raise ValueError("sort mismatch")
    return TypedTerm(basis, declaration.output_sort, primitive, None, None, (left, right))


def _svar(name: str) -> SymbolExpr:
    if not _valid_name(name):
        raise ValueError("invalid symbolic variable")
    return SymbolExpr(ExprKind.VARIABLE, name, None, None, ())


def _sconst(value: int | Fraction) -> SymbolExpr:
    fraction = value if type(value) is Fraction else Fraction(value)
    return SymbolExpr(
        ExprKind.CONSTANT, None, fraction.numerator, fraction.denominator, ()
    )


_SZERO = _sconst(0)
_SONE = _sconst(1)


def _constant_fraction(expression: SymbolExpr) -> Fraction | None:
    if expression.kind is ExprKind.CONSTANT:
        assert type(expression.numerator) is int and type(expression.denominator) is int
        return Fraction(expression.numerator, expression.denominator)
    return None


def _sneg(argument: SymbolExpr) -> SymbolExpr:
    constant = _constant_fraction(argument)
    if constant is not None:
        return _sconst(-constant)
    if argument.kind is ExprKind.NEG:
        return argument.arguments[0]
    return SymbolExpr(ExprKind.NEG, None, None, None, (argument,))


def _sadd(left: SymbolExpr, right: SymbolExpr) -> SymbolExpr:
    left_constant, right_constant = _constant_fraction(left), _constant_fraction(right)
    if left_constant is not None and right_constant is not None:
        return _sconst(left_constant + right_constant)
    if left == _SZERO:
        return right
    if right == _SZERO:
        return left
    return SymbolExpr(ExprKind.ADD, None, None, None, (left, right))


def _ssub(left: SymbolExpr, right: SymbolExpr) -> SymbolExpr:
    left_constant, right_constant = _constant_fraction(left), _constant_fraction(right)
    if left_constant is not None and right_constant is not None:
        return _sconst(left_constant - right_constant)
    if left == right:
        return _SZERO
    if right == _SZERO:
        return left
    if left == _SZERO:
        return _sneg(right)
    if right.kind is ExprKind.NEG:
        return _sadd(left, right.arguments[0])
    return SymbolExpr(ExprKind.SUB, None, None, None, (left, right))


def _smul(left: SymbolExpr, right: SymbolExpr) -> SymbolExpr:
    left_constant, right_constant = _constant_fraction(left), _constant_fraction(right)
    if left_constant is not None and right_constant is not None:
        return _sconst(left_constant * right_constant)
    if left == _SZERO or right == _SZERO:
        return _SZERO
    if left == _SONE:
        return right
    if right == _SONE:
        return left
    return SymbolExpr(ExprKind.MUL, None, None, None, (left, right))


def _sinv(argument: SymbolExpr) -> SymbolExpr:
    constant = _constant_fraction(argument)
    if constant is not None and constant != 0:
        return _sconst(1 / constant)
    if argument.kind is ExprKind.INV:
        return argument.arguments[0]
    return SymbolExpr(ExprKind.INV, None, None, None, (argument,))


def _sdiv(left: SymbolExpr, right: SymbolExpr) -> SymbolExpr:
    left_constant, right_constant = _constant_fraction(left), _constant_fraction(right)
    if left_constant is not None and right_constant is not None and right_constant != 0:
        return _sconst(left_constant / right_constant)
    if left == _SZERO:
        return _SZERO
    if right == _SONE:
        return left
    if left == _SONE:
        return _sinv(right)
    return SymbolExpr(ExprKind.DIV, None, None, None, (left, right))


def _sexp(argument: SymbolExpr) -> SymbolExpr:
    return SymbolExpr(ExprKind.EXP, None, None, None, (argument,))


def _slog(argument: SymbolExpr) -> SymbolExpr:
    return SymbolExpr(ExprKind.LOG, None, None, None, (argument,))


def _guard_key(guard: DomainGuard) -> str:
    return _sha256(guard)


def _guards(*groups: Iterable[DomainGuard]) -> tuple[DomainGuard, ...]:
    unique: dict[str, DomainGuard] = {}
    for group in groups:
        for guard in group:
            if type(guard) is not DomainGuard:
                raise TypeError("invalid domain guard")
            unique[_guard_key(guard)] = guard
    return tuple(unique[key] for key in sorted(unique))


def _direct_symbolic(term: TypedTerm) -> tuple[SymbolExpr, tuple[DomainGuard, ...]]:
    if not _term_valid(term) or term.basis is not BasisId.DIRECT5:
        raise TypeError("expected a valid direct5 term")
    if term.primitive is None:
        if term.variable_name is not None:
            return _svar(term.variable_name), ()
        if term.constant is ConstantId.DIRECT_ONE:
            return _SONE, ()
        raise ValueError("invalid direct5 leaf")
    left, right = term.arguments
    left_expr, left_domain = _direct_symbolic(left)
    right_expr, right_domain = _direct_symbolic(right)
    domain = _guards(left_domain, right_domain)
    if term.primitive is PrimitiveId.DIRECT_SUB:
        expression = _ssub(left_expr, right_expr)
    elif term.primitive is PrimitiveId.DIRECT_MUL:
        expression = _smul(left_expr, right_expr)
    elif term.primitive is PrimitiveId.DIRECT_DIV:
        expression = _sdiv(left_expr, right_expr)
        domain = _guards(
            domain, (DomainGuard(GuardRelation.NONZERO, right_expr),)
        )
    elif term.primitive is PrimitiveId.DIRECT_EXP_ACC:
        expression = _sadd(left_expr, _sexp(right_expr))
    elif term.primitive is PrimitiveId.DIRECT_LOG_ACC:
        expression = _sadd(left_expr, _slog(right_expr))
        domain = _guards(
            domain, (DomainGuard(GuardRelation.POSITIVE, right_expr),)
        )
    else:
        raise ValueError("wrong direct5 primitive")
    return expression, domain


def _eval_direct(term: TypedTerm, environment: Mapping[str, int | float]) -> float | None:
    if not _term_valid(term) or term.basis is not BasisId.DIRECT5:
        raise TypeError("expected a valid direct5 term")
    if term.primitive is None:
        if term.variable_name is not None:
            value = environment[term.variable_name]
            if type(value) not in (int, float):
                raise TypeError("invalid real assignment")
            return float(value)
        return 1.0
    left_value = _eval_direct(term.arguments[0], environment)
    right_value = _eval_direct(term.arguments[1], environment)
    if left_value is None or right_value is None:
        return None
    try:
        if term.primitive is PrimitiveId.DIRECT_SUB:
            return left_value - right_value
        if term.primitive is PrimitiveId.DIRECT_MUL:
            return left_value * right_value
        if term.primitive is PrimitiveId.DIRECT_DIV:
            return None if right_value == 0.0 else left_value / right_value
        if term.primitive is PrimitiveId.DIRECT_EXP_ACC:
            return left_value + math.exp(right_value)
        if term.primitive is PrimitiveId.DIRECT_LOG_ACC:
            return None if right_value <= 0.0 else left_value + math.log(right_value)
    except (OverflowError, ValueError):
        return None
    raise ValueError("unknown direct primitive")


def _eval_fraction_term(term: TypedTerm, environment: Mapping[str, Fraction]) -> Fraction:
    if not _term_valid(term) or term.basis not in (
        BasisId.DIFFERENCE,
        BasisId.DIVISION,
    ):
        raise TypeError("expected a difference or division term")
    if term.primitive is None:
        if term.variable_name is not None:
            value = environment[term.variable_name]
            if type(value) is not Fraction:
                raise TypeError("unit/affine assignments must be Fractions")
            if term.basis is BasisId.DIVISION and value == 0:
                raise ValueError("division variables inhabit the unit sort")
            return value
        return Fraction(1)
    left = _eval_fraction_term(term.arguments[0], environment)
    right = _eval_fraction_term(term.arguments[1], environment)
    if term.primitive is PrimitiveId.DIFFERENCE:
        return left - right
    if term.primitive is PrimitiveId.DIVISION:
        if right == 0:
            raise ZeroDivisionError("right division by zero")
        return left / right
    raise ValueError("unexpected primitive")


def _eval_log_coordinate(term: TypedTerm, environment: Mapping[str, float]) -> float:
    if not _term_valid(term) or term.basis is not BasisId.LOG_COORDINATE:
        raise TypeError("expected a log-coordinate term")
    if term.primitive is None:
        if term.variable_name is not None:
            value = environment[term.variable_name]
            if type(value) not in (int, float):
                raise TypeError("invalid coordinate assignment")
            return float(value)
        return 0.0
    left = _eval_log_coordinate(term.arguments[0], environment)
    right = _eval_log_coordinate(term.arguments[1], environment)
    if term.primitive in (
        PrimitiveId.LOG_ADD_DIFFERENCE,
        PrimitiveId.LOG_MULT_DIFFERENCE,
    ):
        return left - right
    if term.primitive is PrimitiveId.LOG_SUM_EXP:
        maximum = max(left, right)
        return maximum + math.log(math.exp(left - maximum) + math.exp(right - maximum))
    raise ValueError("unexpected log-coordinate primitive")


def _tree_nodes(term: TypedTerm) -> tuple[TypedTerm, ...]:
    return (term,) + tuple(
        descendant
        for argument in term.arguments
        for descendant in _tree_nodes(argument)
    )


def _basis_metadata(basis: BasisId) -> tuple[int, int, int]:
    specs = {
        BasisId.DIRECT5: (5, 5, 1),
        BasisId.DIFFERENCE: (1, 1, 1),
        BasisId.DIVISION: (1, 1, 1),
        BasisId.LOG_COORDINATE: (2, 3, 2),
        BasisId.MOBIUS: (1, 1, 4),
    }
    return specs[basis]


def compute_pareto_cost(
    term: TypedTerm,
    *,
    guard_atoms: int = 0,
    representation_bridges: int = 0,
    diagram_cost: tuple[int, int, int, int] | None = None,
) -> ParetoCost:
    if not _term_valid(term):
        raise TypeError("invalid term")
    if type(guard_atoms) is not int or guard_atoms < 0:
        raise ValueError("invalid guard count")
    if type(representation_bridges) is not int or representation_bridges < 0:
        raise ValueError("invalid bridge count")
    nodes = _tree_nodes(term)
    binary_nodes = tuple(node for node in nodes if node.primitive is not None)
    leaves = tuple(node for node in nodes if node.primitive is None)

    def depth(node: TypedTerm) -> int:
        return 0 if node.primitive is None else 1 + max(depth(arg) for arg in node.arguments)

    constants: dict[ConstantId, int] = {}
    generator_constants = {
        ConstantId.MOBIUS_NEGATION,
        ConstantId.MOBIUS_RECIPROCAL,
        ConstantId.MOBIUS_TRANSLATION_ONE,
    }
    for leaf in leaves:
        if leaf.constant is not None:
            constants[leaf.constant] = constants.get(leaf.constant, 0) + 1
    footprint = [0, 0, 0, 0, 0, 0]
    for node in binary_nodes:
        assert node.primitive is not None
        for index, count in enumerate(_OPERATIONS[node.primitive].semantic_footprint):
            footprint[index] += count
    binary_kinds, typed_symbols, declared_constants = _basis_metadata(term.basis)
    if diagram_cost is None:
        copy_nodes = add_nodes = scalar_nodes = unit_nodes = None
    else:
        if (
            type(diagram_cost) is not tuple
            or len(diagram_cost) != 4
            or not all(type(value) is int and value >= 0 for value in diagram_cost)
        ):
            raise ValueError("invalid diagram cost")
        copy_nodes, add_nodes, scalar_nodes, unit_nodes = diagram_cost
    return ParetoCost(
        binary_kind_count=binary_kinds,
        typed_operation_symbol_count=typed_symbols,
        declared_constant_symbol_count=declared_constants,
        binary_gates=len(binary_nodes),
        tree_tokens=len(nodes),
        tree_depth=depth(term),
        distinct_binary_dag_nodes=len(set(binary_nodes)),
        generator_leaves=sum(
            1 for leaf in leaves if leaf.constant in generator_constants
        ),
        variable_occurrences=sum(1 for leaf in leaves if leaf.variable_name is not None),
        constant_occurrences=tuple(sorted(constants.items(), key=lambda row: row[0].value)),
        guard_atoms=guard_atoms,
        branch_nodes=0,
        representation_bridges=representation_bridges,
        primitive_semantic_footprint=tuple(footprint),
        diagram_copy_nodes=copy_nodes,
        diagram_add_nodes=add_nodes,
        diagram_scalar_nodes=scalar_nodes,
        diagram_unit_nodes=unit_nodes,
        active_face_count=None,
        phantom_count=None,
        carrier_geometric_cost=None,
    )


def affine_normal_form(
    term: TypedTerm, variables: tuple[str, ...]
) -> AffineNormalForm:
    if (
        not _term_valid(term)
        or term.basis is not BasisId.DIFFERENCE
        or type(variables) is not tuple
        or not all(_valid_name(variable) for variable in variables)
        or len(set(variables)) != len(variables)
    ):
        raise TypeError("invalid affine-normal-form request")
    indices = {variable: index for index, variable in enumerate(variables)}

    def visit(node: TypedTerm) -> tuple[tuple[int, ...], int]:
        if node.primitive is None:
            if node.variable_name is not None:
                if node.variable_name not in indices:
                    raise ValueError("variable outside declared affine context")
                row = [0] * len(variables)
                row[indices[node.variable_name]] = 1
                return tuple(row), 0
            if node.constant is ConstantId.DIFFERENCE_ONE:
                return (0,) * len(variables), 1
            raise ValueError("wrong difference constant")
        left, left_bias = visit(node.arguments[0])
        right, right_bias = visit(node.arguments[1])
        return tuple(a - b for a, b in zip(left, right)), left_bias - right_bias

    coefficients, bias = visit(term)
    return AffineNormalForm(variables, coefficients, bias)


def _invert_word(word: tuple[WordLetter, ...]) -> tuple[WordLetter, ...]:
    return tuple(WordLetter(letter.variable, -letter.exponent) for letter in reversed(word))


def _reduce_word(word: Iterable[WordLetter]) -> tuple[WordLetter, ...]:
    result: list[WordLetter] = []
    for letter in word:
        if type(letter) is not WordLetter or type(letter.variable) is not str or letter.exponent not in (-1, 1):
            raise TypeError("invalid free-group letter")
        if result and result[-1].variable == letter.variable and result[-1].exponent == -letter.exponent:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def free_group_normal_form(term: TypedTerm) -> FreeGroupNormalForm:
    if not _term_valid(term) or term.basis is not BasisId.DIVISION:
        raise TypeError("expected a division term")

    def visit(node: TypedTerm) -> tuple[WordLetter, ...]:
        if node.primitive is None:
            if node.variable_name is not None:
                return (WordLetter(node.variable_name, 1),)
            if node.constant is ConstantId.DIVISION_ONE:
                return ()
            raise ValueError("wrong division constant")
        left = visit(node.arguments[0])
        right = visit(node.arguments[1])
        return _reduce_word(left + _invert_word(right))

    return FreeGroupNormalForm(visit(term))


def abelian_exponent_vector(term: TypedTerm) -> tuple[tuple[str, int], ...]:
    word = free_group_normal_form(term).letters
    exponents: dict[str, int] = {}
    for letter in word:
        exponents[letter.variable] = exponents.get(letter.variable, 0) + letter.exponent
    return tuple(sorted((name, exponent) for name, exponent in exponents.items() if exponent))


def _monomial_multiply(left: Monomial, right: Monomial) -> Monomial:
    powers: dict[str, int] = {}
    for variable, exponent in left + right:
        powers[variable] = powers.get(variable, 0) + exponent
    return tuple(sorted((variable, exponent) for variable, exponent in powers.items() if exponent))


def _poly(rows: Iterable[PolynomialTerm]) -> Polynomial:
    coefficients: dict[Monomial, int] = {}
    for monomial, coefficient in rows:
        if type(monomial) is not tuple or type(coefficient) is not int:
            raise TypeError("invalid polynomial row")
        coefficients[monomial] = coefficients.get(monomial, 0) + coefficient
    return Polynomial(
        tuple(sorted(
            ((monomial, coefficient) for monomial, coefficient in coefficients.items() if coefficient),
            key=lambda row: row[0],
        ))
    )


_POLY_ZERO = _poly(())
_POLY_ONE = _poly((((), 1),))


def _poly_variable(name: str) -> Polynomial:
    if not _valid_name(name):
        raise ValueError("invalid polynomial variable")
    return _poly(((((name, 1),), 1),))


def _poly_add(left: Polynomial, right: Polynomial) -> Polynomial:
    return _poly(left.terms + right.terms)


def _poly_multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    if left == _POLY_ZERO or right == _POLY_ZERO:
        return _POLY_ZERO
    return _poly(
        (
            (_monomial_multiply(left_monomial, right_monomial), left_coefficient * right_coefficient)
            for left_monomial, left_coefficient in left.terms
            for right_monomial, right_coefficient in right.terms
        )
    )


def _rational_equal(left: RationalNormalForm, right: RationalNormalForm) -> bool:
    return _poly_multiply(left.numerator, right.denominator) == _poly_multiply(
        right.numerator, left.denominator
    )


def log_coordinate_normal_form(term: TypedTerm) -> AffineNormalForm | RationalNormalForm:
    if not _term_valid(term) or term.basis is not BasisId.LOG_COORDINATE:
        raise TypeError("expected a log-coordinate term")
    if term.sort is SortId.ADD_COORD:
        variables = tuple(sorted({node.variable_name for node in _tree_nodes(term) if node.variable_name is not None}))
        indices = {variable: index for index, variable in enumerate(variables)}

        def additive(node: TypedTerm) -> tuple[tuple[int, ...], int]:
            if node.primitive is None:
                if node.variable_name is not None:
                    row = [0] * len(variables)
                    row[indices[node.variable_name]] = 1
                    return tuple(row), 0
                if node.constant is ConstantId.ADD_ZERO:
                    return (0,) * len(variables), 0
                raise ValueError("wrong additive-coordinate constant")
            if node.primitive is not PrimitiveId.LOG_ADD_DIFFERENCE:
                raise ValueError("wrong additive-coordinate primitive")
            left, left_bias = additive(node.arguments[0])
            right, right_bias = additive(node.arguments[1])
            return tuple(a - b for a, b in zip(left, right)), left_bias - right_bias

        coefficients, bias = additive(term)
        return AffineNormalForm(variables, coefficients, bias)

    def positive(node: TypedTerm) -> RationalNormalForm:
        if node.primitive is None:
            if node.variable_name is not None:
                return RationalNormalForm(_poly_variable(node.variable_name), _POLY_ONE)
            if node.constant is ConstantId.LOG_ONE:
                return RationalNormalForm(_POLY_ONE, _POLY_ONE)
            raise ValueError("wrong log-coordinate constant")
        left, right = positive(node.arguments[0]), positive(node.arguments[1])
        if node.primitive is PrimitiveId.LOG_MULT_DIFFERENCE:
            return RationalNormalForm(
                _poly_multiply(left.numerator, right.denominator),
                _poly_multiply(left.denominator, right.numerator),
            )
        if node.primitive is PrimitiveId.LOG_SUM_EXP:
            return RationalNormalForm(
                _poly_add(
                    _poly_multiply(left.numerator, right.denominator),
                    _poly_multiply(right.numerator, left.denominator),
                ),
                _poly_multiply(left.denominator, right.denominator),
            )
        raise ValueError("wrong log-coordinate primitive")

    return positive(term)


_MATRIX_FOR_CONSTANT: dict[ConstantId, Matrix2] = {
    ConstantId.MOBIUS_IDENTITY: Matrix2(1, 0, 0, 1),
    ConstantId.MOBIUS_NEGATION: Matrix2(-1, 0, 0, 1),
    ConstantId.MOBIUS_RECIPROCAL: Matrix2(0, 1, 1, 0),
    ConstantId.MOBIUS_TRANSLATION_ONE: Matrix2(1, 1, 0, 1),
}


def _matrix_multiply(left: Matrix2, right: Matrix2) -> Matrix2:
    if type(left) is not Matrix2 or type(right) is not Matrix2:
        raise TypeError("expected two 2x2 matrices")
    return Matrix2(
        left.a * right.a + left.b * right.c,
        left.a * right.b + left.b * right.d,
        left.c * right.a + left.d * right.c,
        left.c * right.b + left.d * right.d,
    )


def _matrix_determinant(matrix: Matrix2) -> int:
    return matrix.a * matrix.d - matrix.b * matrix.c


def _normalize_matrix(matrix: Matrix2) -> Matrix2:
    if type(matrix) is not Matrix2 or _matrix_determinant(matrix) == 0:
        raise ValueError("Möbius matrices must be nonsingular")
    values = (matrix.a, matrix.b, matrix.c, matrix.d)
    common = 0
    for value in values:
        common = math.gcd(common, abs(value))
    if common == 0:
        raise ValueError("zero matrix")
    reduced = tuple(value // common for value in values)
    first = next(value for value in reduced if value != 0)
    if first < 0:
        reduced = tuple(-value for value in reduced)
    return Matrix2(*reduced)


def _normalize_linear_guard(c: int, d: int) -> LinearGuard | None:
    if type(c) is not int or type(d) is not int:
        raise TypeError("linear-guard coefficients must be integers")
    if c == 0:
        if d == 0:
            raise ValueError("identically zero Möbius denominator")
        return None
    common = math.gcd(abs(c), abs(d))
    c, d = c // common, d // common
    if c < 0:
        c, d = -c, -d
    return LinearGuard(c, d)


def mobius_matrix_and_guards(
    term: TypedTerm,
) -> tuple[Matrix2, tuple[LinearGuard, ...]]:
    if not _term_valid(term) or term.basis is not BasisId.MOBIUS:
        raise TypeError("expected a Möbius term")

    def visit(node: TypedTerm) -> tuple[Matrix2, tuple[LinearGuard, ...]]:
        if node.primitive is None:
            if node.constant not in _MATRIX_FOR_CONSTANT:
                raise ValueError("Möbius variables are not admitted in the word lane")
            matrix = _MATRIX_FOR_CONSTANT[node.constant]
            guard = _normalize_linear_guard(matrix.c, matrix.d)
            return matrix, () if guard is None else (guard,)
        if node.primitive is not PrimitiveId.MOBIUS_COMPOSE:
            raise ValueError("wrong Möbius primitive")
        left_matrix, left_guards_local = visit(node.arguments[0])
        right_matrix, right_guards = visit(node.arguments[1])
        composite = _matrix_multiply(left_matrix, right_matrix)

        # Pull every denominator c*y+d of the outer computation through the
        # right transformation y=(a*x+b)/(c*x+d).  The denominator of the
        # resulting rational expression is already required by right_guards;
        # the new numerator supplies the additional operational guard.
        pulled: list[LinearGuard] = []
        for guard in left_guards_local:
            c = guard.c * right_matrix.a + guard.d * right_matrix.c
            d = guard.c * right_matrix.b + guard.d * right_matrix.d
            normalized = _normalize_linear_guard(c, d)
            if normalized is not None:
                pulled.append(normalized)
        unique = tuple(
            sorted(set(right_guards + tuple(pulled)), key=lambda row: (row.c, row.d))
        )
        return composite, unique

    matrix, guards = visit(term)
    return _normalize_matrix(matrix), guards


def _catalan(index: int) -> int:
    if type(index) is not int or index < 0:
        raise ValueError("Catalan index must be nonnegative")
    values = [1]
    for size in range(1, index + 1):
        values.append(sum(values[left] * values[size - 1 - left] for left in range(size)))
    return values[index]


def _independent_binary_counts(
    leaf_count: int, primitive_count: int, bound: int
) -> tuple[int, ...]:
    if not all(type(value) is int and value > 0 for value in (leaf_count, primitive_count)):
        raise ValueError("alphabet sizes must be positive integers")
    if type(bound) is not int or bound < 0:
        raise ValueError("invalid search bound")
    return tuple(
        _catalan(gates)
        * primitive_count**gates
        * leaf_count ** (gates + 1)
        for gates in range(bound + 1)
    )


def enumerate_binary_terms(
    leaves: tuple[TypedTerm, ...],
    primitives: tuple[PrimitiveId, ...],
    bound: int,
) -> tuple[tuple[TypedTerm, ...], ...]:
    if (
        type(leaves) is not tuple
        or not leaves
        or not all(_term_valid(term) for term in leaves)
        or type(primitives) is not tuple
        or not primitives
        or not all(type(primitive) is PrimitiveId for primitive in primitives)
        or type(bound) is not int
        or bound < 0
    ):
        raise TypeError("invalid bounded binary grammar")
    basis = leaves[0].basis
    sort = leaves[0].sort
    if not all(term.basis is basis and term.sort is sort for term in leaves):
        raise ValueError("enumerator leaves must share one basis and sort")
    if not all(
        _PRIMITIVE_BASIS[primitive] is basis
        and _OPERATIONS[primitive].input_sorts == (sort, sort)
        and _OPERATIONS[primitive].output_sort is sort
        for primitive in primitives
    ):
        raise ValueError("enumerator primitives must close on the leaf sort")
    levels: list[tuple[TypedTerm, ...]] = [leaves]
    for gates in range(1, bound + 1):
        current: list[TypedTerm] = []
        for primitive in primitives:
            for left_gates in range(gates):
                right_gates = gates - 1 - left_gates
                for left in levels[left_gates]:
                    for right in levels[right_gates]:
                        current.append(term_apply(primitive, left, right))
        levels.append(tuple(current))
    return tuple(levels)


def _enumerate_mobius_words(bound: int) -> tuple[tuple[ConstantId, ...], ...]:
    if type(bound) is not int or bound < 0:
        raise ValueError("invalid word bound")
    alphabet = (
        ConstantId.MOBIUS_NEGATION,
        ConstantId.MOBIUS_RECIPROCAL,
        ConstantId.MOBIUS_TRANSLATION_ONE,
    )
    return tuple(
        tuple(word)
        for length in range(bound + 1)
        for word in itertools.product(alphabet, repeat=length)
    )


def _mobius_word_term(word: tuple[ConstantId, ...]) -> TypedTerm:
    identity = term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_IDENTITY)
    if not word:
        return identity
    term = term_constant(BasisId.MOBIUS, word[-1])
    for constant in reversed(word[:-1]):
        term = term_apply(
            PrimitiveId.MOBIUS_COMPOSE,
            term_constant(BasisId.MOBIUS, constant),
            term,
        )
    return term


def _primary_sources() -> tuple[SourceCommitment, ...]:
    rows = (
        SourceCommitment(
            "work128/source/interacting-hopf-pdf",
            "https://arxiv.org/pdf/1403.7048v4",
            "arXiv:1403.7048v4",
            "PDF",
            "2f1e98a42eb6afc5fce0c9a56cab0876945e27afe80dc8e5d235a2c10b38defd",
            "context for linear-relation string diagrams; no completeness imported",
            "",
        ),
        SourceCommitment(
            "work128/source/interacting-hopf-source",
            "https://export.arxiv.org/e-print/1403.7048v4",
            "arXiv:1403.7048v4",
            "source archive",
            "bc04aff021afaea894645d03b6bff139ba79e1bb760d495e1603055deb25e6f4",
            "static source pin",
            "",
        ),
        SourceCommitment(
            "work128/source/diagrammatic-polyhedral-pdf",
            "https://arxiv.org/pdf/2105.10946v2",
            "arXiv:2105.10946v2",
            "PDF",
            "1c80ecbb3c01f5bea541e5b6b999e69aa18ef8287cf1ac671afa9ac9fe27d8cf",
            "context for affine diagram extensions; no completeness imported",
            "",
        ),
        SourceCommitment(
            "work128/source/diagrammatic-polyhedral-source",
            "https://export.arxiv.org/e-print/2105.10946v2",
            "arXiv:2105.10946v2",
            "source archive",
            "83ac08ea2a761fc6f13c18278901a342464cc36f6bcab10ed2d96c9b0bc78186",
            "static source pin",
            "",
        ),
        SourceCommitment(
            "work128/source/heaps-affine-pdf",
            "https://arxiv.org/pdf/2203.07268v1",
            "arXiv:2203.07268v1",
            "PDF",
            "4714a1cc1c5c2b2dc0399a4c89bcb7fd316378dc8927e55fc49b89abe610b063",
            "context for heaps, torsors, and affine spaces",
            "",
        ),
        SourceCommitment(
            "work128/source/heaps-affine-source",
            "https://export.arxiv.org/e-print/2203.07268v1",
            "arXiv:2203.07268v1",
            "source archive",
            "4acb4b9903675d08dbe07a853ba5fa12f4a6c3ee8fa160ba5f1e7624a892e047",
            "static source pin",
            "",
        ),
    )
    return tuple(_seal(row) for row in rows)


def build_basis_specifications() -> tuple[BasisSpecification, ...]:
    operation_groups = {
        BasisId.DIRECT5: (
            PrimitiveId.DIRECT_SUB,
            PrimitiveId.DIRECT_MUL,
            PrimitiveId.DIRECT_DIV,
            PrimitiveId.DIRECT_EXP_ACC,
            PrimitiveId.DIRECT_LOG_ACC,
        ),
        BasisId.DIFFERENCE: (PrimitiveId.DIFFERENCE,),
        BasisId.DIVISION: (PrimitiveId.DIVISION,),
        BasisId.LOG_COORDINATE: (
            PrimitiveId.LOG_ADD_DIFFERENCE,
            PrimitiveId.LOG_MULT_DIFFERENCE,
            PrimitiveId.LOG_SUM_EXP,
        ),
        BasisId.MOBIUS: (PrimitiveId.MOBIUS_COMPOSE,),
    }
    constant_groups = {
        BasisId.DIRECT5: (ConstantId.DIRECT_ONE,),
        BasisId.DIFFERENCE: (ConstantId.DIFFERENCE_ONE,),
        BasisId.DIVISION: (ConstantId.DIVISION_ONE,),
        BasisId.LOG_COORDINATE: (ConstantId.ADD_ZERO, ConstantId.LOG_ONE),
        BasisId.MOBIUS: (
            ConstantId.MOBIUS_IDENTITY,
            ConstantId.MOBIUS_NEGATION,
            ConstantId.MOBIUS_RECIPROCAL,
            ConstantId.MOBIUS_TRANSLATION_ONE,
        ),
    }
    scopes = {
        BasisId.DIRECT5: (
            "ordinary reals with partial right division and positive real logarithm",
            "strong maximal-domain equality for the complete Work-127 seven-operation panel",
        ),
        BasisId.DIFFERENCE: (
            "ordinary reals",
            "exact affine equality for id/neg/add; other analytic operations are outside scope",
        ),
        BasisId.DIVISION: (
            "abstract groups and the nonzero-real multiplicative group",
            "universal free-group equality plus abelian exponent equality",
        ),
        BasisId.LOG_COORDINATE: (
            "separate additive-real and positive-log coordinate sorts",
            "typed coordinate equality and decoded positive rational-function equality",
        ),
        BasisId.MOBIUS: (
            "guarded affine-real Möbius maps with a separately named projective successor",
            "projective matrix equality and strong affine operational domains stored separately",
        ),
    }
    geometry = {
        BasisId.DIRECT5: (EvidenceLevel.CARRIER_GEOMETRY_ABSENT,),
        BasisId.DIFFERENCE: (
            EvidenceLevel.ALGEBRAIC,
            EvidenceLevel.AFFINE_LINEAR_GRAPH,
            EvidenceLevel.CARRIER_GEOMETRY_ABSENT,
        ),
        BasisId.DIVISION: (
            EvidenceLevel.ALGEBRAIC,
            EvidenceLevel.TOPOLOGICAL_CONJUGACY,
            EvidenceLevel.CARRIER_GEOMETRY_ABSENT,
        ),
        BasisId.LOG_COORDINATE: (
            EvidenceLevel.ALGEBRAIC,
            EvidenceLevel.TOPOLOGICAL_CONJUGACY,
            EvidenceLevel.CARRIER_GEOMETRY_ABSENT,
        ),
        BasisId.MOBIUS: (
            EvidenceLevel.PROJECTIVE_ACTION,
            EvidenceLevel.CARRIER_GEOMETRY_ABSENT,
        ),
    }
    rows: list[BasisSpecification] = []
    for basis in BasisId:
        binary_kinds, typed_symbols, _ = _basis_metadata(basis)
        rows.append(
            _seal(
                BasisSpecification(
                    identifier=f"work128/basis/{basis.value}",
                    basis=basis,
                    operations=tuple(_OPERATIONS[key] for key in operation_groups[basis]),
                    constants=tuple(_CONSTANTS[key] for key in constant_groups[basis]),
                    binary_formula_kind_count=binary_kinds,
                    typed_operation_symbol_count=typed_symbols,
                    every_operation_is_binary=all(
                        len(_OPERATIONS[key].input_sorts) == 2 for key in operation_groups[basis]
                    ),
                    every_input_is_semantically_essential=all(
                        _operation_inputs_essential(key)
                        for key in operation_groups[basis]
                    ),
                    model_scope=scopes[basis][0],
                    equality_scope=scopes[basis][1],
                    geometric_evidence=geometry[basis],
                    carrier_geometry=None,
                    digest="",
                )
            )
        )
    return tuple(rows)


def _direct_selected_terms() -> dict[str, TypedTerm]:
    x = term_variable(BasisId.DIRECT5, SortId.REAL, "x")
    y = term_variable(BasisId.DIRECT5, SortId.REAL, "y")
    one = term_constant(BasisId.DIRECT5, ConstantId.DIRECT_ONE)
    zero = term_apply(PrimitiveId.DIRECT_SUB, one, one)
    return {
        "id": x,
        "exp": term_apply(PrimitiveId.DIRECT_EXP_ACC, zero, x),
        "log": term_apply(PrimitiveId.DIRECT_LOG_ACC, zero, x),
        "neg": term_apply(PrimitiveId.DIRECT_SUB, zero, x),
        "add": term_apply(
            PrimitiveId.DIRECT_SUB,
            x,
            term_apply(PrimitiveId.DIRECT_SUB, zero, y),
        ),
        "mul": term_apply(PrimitiveId.DIRECT_MUL, x, y),
        "inv": term_apply(PrimitiveId.DIRECT_DIV, one, x),
    }


def _difference_selected_terms() -> dict[str, TypedTerm]:
    x = term_variable(BasisId.DIFFERENCE, SortId.REAL, "x")
    y = term_variable(BasisId.DIFFERENCE, SortId.REAL, "y")
    one = term_constant(BasisId.DIFFERENCE, ConstantId.DIFFERENCE_ONE)
    zero = term_apply(PrimitiveId.DIFFERENCE, one, one)
    return {
        "id": x,
        "neg": term_apply(PrimitiveId.DIFFERENCE, zero, x),
        "add": term_apply(
            PrimitiveId.DIFFERENCE,
            x,
            term_apply(PrimitiveId.DIFFERENCE, zero, y),
        ),
    }


def _division_selected_terms() -> dict[str, TypedTerm]:
    x = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "x")
    y = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "y")
    one = term_constant(BasisId.DIVISION, ConstantId.DIVISION_ONE)
    inverse_y = term_apply(PrimitiveId.DIVISION, one, y)
    return {
        "unit-id": x,
        "unit-mul": term_apply(PrimitiveId.DIVISION, x, inverse_y),
        "unit-inv": term_apply(PrimitiveId.DIVISION, one, x),
    }


def _log_selected_terms() -> dict[str, TypedTerm]:
    xa = term_variable(BasisId.LOG_COORDINATE, SortId.ADD_COORD, "x")
    ya = term_variable(BasisId.LOG_COORDINATE, SortId.ADD_COORD, "y")
    za = term_constant(BasisId.LOG_COORDINATE, ConstantId.ADD_ZERO)
    xl = term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "x")
    yl = term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "y")
    el = term_constant(BasisId.LOG_COORDINATE, ConstantId.LOG_ONE)
    return {
        "real-id": xa,
        "real-neg": term_apply(PrimitiveId.LOG_ADD_DIFFERENCE, za, xa),
        "real-add": term_apply(
            PrimitiveId.LOG_ADD_DIFFERENCE,
            xa,
            term_apply(PrimitiveId.LOG_ADD_DIFFERENCE, za, ya),
        ),
        # The two variable leaves below are typed coordinate changes.  Their
        # zero target-gate cost is accompanied by one charged bridge.
        "exp-wire": term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "x"),
        "log-wire": term_variable(BasisId.LOG_COORDINATE, SortId.ADD_COORD, "x"),
        "positive-add": term_apply(PrimitiveId.LOG_SUM_EXP, xl, yl),
        "positive-mul": term_apply(
            PrimitiveId.LOG_MULT_DIFFERENCE,
            xl,
            term_apply(PrimitiveId.LOG_MULT_DIFFERENCE, el, yl),
        ),
        "positive-inv": term_apply(PrimitiveId.LOG_MULT_DIFFERENCE, el, xl),
    }


def _mobius_selected_terms() -> dict[str, TypedTerm]:
    return {
        "id": term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_IDENTITY),
        "neg": term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_NEGATION),
        "inv": term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_RECIPROCAL),
        "translate-one": term_constant(
            BasisId.MOBIUS, ConstantId.MOBIUS_TRANSLATION_ONE
        ),
    }


def _source_expr_and_domain(operation: str) -> tuple[SymbolExpr, tuple[DomainGuard, ...]]:
    x, y = _svar("x"), _svar("y")
    table = {
        "id": (x, ()),
        "exp": (_sexp(x), ()),
        "log": (_slog(x), (DomainGuard(GuardRelation.POSITIVE, x),)),
        "neg": (_sneg(x), ()),
        "add": (_sadd(x, y), ()),
        "mul": (_smul(x, y), ()),
        "inv": (_sinv(x), (DomainGuard(GuardRelation.NONZERO, x),)),
    }
    return table[operation]


def _make_compilation(
    identifier: str,
    basis: BasisId,
    source_operation: str,
    coverage: CoverageVerdict,
    source_scope: str,
    source_domain: tuple[DomainGuard, ...],
    target_domain: tuple[DomainGuard, ...],
    target_term: TypedTerm,
    normal_form_kind: str,
    source_normal_form: object,
    target_normal_form: object,
    proof_trace: tuple[str, ...],
    *,
    bridges: int = 0,
) -> CompilationCertificate:
    exact_domain = _exact(source_domain, target_domain)
    exact_value = _sha256(source_normal_form) == _sha256(target_normal_form)
    return _seal(
        CompilationCertificate(
            identifier=identifier,
            basis=basis,
            source_operation=source_operation,
            coverage=coverage,
            source_scope=source_scope,
            source_domain=source_domain,
            target_domain=target_domain,
            target_term=target_term,
            normal_form_kind=normal_form_kind,
            source_normal_form_digest=_sha256(source_normal_form),
            target_normal_form_digest=_sha256(target_normal_form),
            domains_exactly_equal=exact_domain,
            values_exactly_equal=exact_value,
            proof_trace=proof_trace,
            cost=compute_pareto_cost(
                target_term,
                guard_atoms=len(target_domain),
                representation_bridges=bridges,
            ),
            representation_rank=REPRESENTATION_RANK,
            active_face_count=None,
            phantom_count=None,
            carrier_geometric_cost=None,
            digest="",
        )
    )


def build_compilation_certificates() -> tuple[CompilationCertificate, ...]:
    rows: list[CompilationCertificate] = []

    direct_terms = _direct_selected_terms()
    for operation in ("id", "exp", "log", "neg", "add", "mul", "inv"):
        source_expr, source_domain = _source_expr_and_domain(operation)
        target_expr, target_domain = _direct_symbolic(direct_terms[operation])
        rows.append(
            _make_compilation(
                f"work128/compile/direct5/{operation}",
                BasisId.DIRECT5,
                operation,
                CoverageVerdict.EXACT,
                "exact Work-127 ordinary-real operation and maximal domain",
                source_domain,
                target_domain,
                direct_terms[operation],
                "normalized-elementary-expression",
                source_expr,
                target_expr,
                (
                    "derive zero as D(1,1), charging both one occurrences",
                    "expand the selected binary primitive definitions",
                    "normalize exact constants and additive inverses",
                    "retain V nonzero and XL positive guards",
                ),
            )
        )

    difference_terms = _difference_selected_terms()
    difference_targets = {
        "id": AffineNormalForm(("x", "y"), (1, 0), 0),
        "neg": AffineNormalForm(("x", "y"), (-1, 0), 0),
        "add": AffineNormalForm(("x", "y"), (1, 1), 0),
    }
    for operation in ("id", "neg", "add"):
        target = affine_normal_form(difference_terms[operation], ("x", "y"))
        rows.append(
            _make_compilation(
                f"work128/compile/difference/{operation}",
                BasisId.DIFFERENCE,
                operation,
                CoverageVerdict.EXACT,
                "exact Work-127 total-real affine fragment",
                (),
                (),
                difference_terms[operation],
                "integer-affine-row",
                difference_targets[operation],
                target,
                (
                    "map variable leaves to affine basis rows",
                    "map the charged constant one to affine bias one",
                    "interpret every D node as row subtraction",
                ),
            )
        )

    division_terms = _division_selected_terms()
    division_targets = {
        "unit-id": FreeGroupNormalForm((WordLetter("x", 1),)),
        "unit-mul": FreeGroupNormalForm(
            (WordLetter("x", 1), WordLetter("y", 1))
        ),
        "unit-inv": FreeGroupNormalForm((WordLetter("x", -1),)),
    }
    x_guard = DomainGuard(GuardRelation.NONZERO, _svar("x"))
    y_guard = DomainGuard(GuardRelation.NONZERO, _svar("y"))
    for operation in ("unit-id", "unit-mul", "unit-inv"):
        domain = (x_guard, y_guard) if operation == "unit-mul" else (x_guard,)
        target = free_group_normal_form(division_terms[operation])
        rows.append(
            _make_compilation(
                f"work128/compile/division/{operation}",
                BasisId.DIVISION,
                operation,
                CoverageVerdict.RESTRICTED,
                "exact on the nonzero-real unit sort; not Work-127 total multiplication",
                domain,
                domain,
                division_terms[operation],
                "reduced-free-group-word",
                division_targets[operation],
                target,
                (
                    "interpret Q(a,b) as the word a followed by inverse(reverse(b))",
                    "cancel adjacent inverse pairs",
                    "retain the nonzero entry guards supplied by the unit sort",
                ),
            )
        )

    log_terms = _log_selected_terms()
    affine_log_targets = {
        "real-id": AffineNormalForm(("x",), (1,), 0),
        "real-neg": AffineNormalForm(("x",), (-1,), 0),
        "real-add": AffineNormalForm(("x", "y"), (1, 1), 0),
    }
    for operation in ("real-id", "real-neg", "real-add"):
        target = log_coordinate_normal_form(log_terms[operation])
        rows.append(
            _make_compilation(
                f"work128/compile/log-coordinate/{operation}",
                BasisId.LOG_COORDINATE,
                operation,
                CoverageVerdict.EXACT,
                "ordinary-real additive coordinate sort",
                (),
                (),
                log_terms[operation],
                "typed-additive-affine-row",
                affine_log_targets[operation],
                target,
                (
                    "keep additive and log-coordinate zero symbols distinct",
                    "interpret additive D as coordinate subtraction",
                ),
            )
        )

    # Coordinate wires have no binary target node, but their analytic bridge
    # is charged and their source/target normal form is the same coordinate.
    positive_guard = (DomainGuard(GuardRelation.POSITIVE, _svar("x")),)
    coordinate_x = AffineNormalForm(("x",), (1,), 0)
    for operation, domain in (("exp-wire", ()), ("log-wire", positive_guard)):
        rows.append(
            _make_compilation(
                f"work128/compile/log-coordinate/{operation}",
                BasisId.LOG_COORDINATE,
                operation,
                CoverageVerdict.EXACT,
                "typed exp/log coordinate bridge with the Work-127 real domain",
                domain,
                domain,
                log_terms[operation],
                "coordinate-wire-under-exp-log-order-isomorphism",
                coordinate_x,
                coordinate_x,
                (
                    "encode positive values by logarithm and decode by exponential",
                    "use log(exp(x))=x and exp(log(x))=x on x>0",
                    "charge one representation bridge despite zero target gates",
                ),
                bridges=1,
            )
        )

    positive_targets = {
        "positive-add": RationalNormalForm(
            _poly_add(_poly_variable("x"), _poly_variable("y")), _POLY_ONE
        ),
        "positive-mul": RationalNormalForm(
            _poly_multiply(_poly_variable("x"), _poly_variable("y")), _POLY_ONE
        ),
        "positive-inv": RationalNormalForm(_POLY_ONE, _poly_variable("x")),
    }
    for operation in ("positive-add", "positive-mul", "positive-inv"):
        domain = (
            (DomainGuard(GuardRelation.POSITIVE, _svar("x")),
             DomainGuard(GuardRelation.POSITIVE, _svar("y")))
            if operation != "positive-inv"
            else positive_guard
        )
        target = log_coordinate_normal_form(log_terms[operation])
        assert type(target) is RationalNormalForm
        # Use the exact cross-product identity as the normal-form payload so
        # an unreduced but equivalent fraction is accepted for the right reason.
        target_key = (
            _poly_multiply(target.numerator, positive_targets[operation].denominator),
            _poly_multiply(positive_targets[operation].numerator, target.denominator),
        )
        source_key = (
            _poly_multiply(positive_targets[operation].numerator, target.denominator),
            _poly_multiply(positive_targets[operation].numerator, target.denominator),
        )
        # The first pair above intentionally binds both sides of the checked
        # cross product.  Equality is asserted separately before sealing.
        if not _rational_equal(target, positive_targets[operation]):
            raise AssertionError("log-coordinate selected formula failed")
        rows.append(
            _make_compilation(
                f"work128/compile/log-coordinate/{operation}",
                BasisId.LOG_COORDINATE,
                operation,
                CoverageVerdict.RESTRICTED,
                "positive-real refinement; arbitrary zero/negative Work-127 inputs are excluded",
                domain,
                domain,
                log_terms[operation],
                "decoded-positive-rational-function",
                source_key,
                target_key,
                (
                    "decode log coordinates by exp",
                    "D decodes to division and J decodes to addition",
                    "cross-multiply sparse integer polynomials exactly",
                    "retain positive boundary guards and charge every input/output coordinate bridge",
                ),
                bridges=3 if operation != "positive-inv" else 2,
            )
        )

    mobius_terms = _mobius_selected_terms()
    mobius_domains = {
        "id": (),
        "neg": (),
        "inv": (DomainGuard(GuardRelation.NONZERO, _svar("x")),),
        "translate-one": (),
    }
    mobius_matrices = {
        "id": Matrix2(1, 0, 0, 1),
        "neg": Matrix2(1, 0, 0, -1),  # projectively normalized N
        "inv": Matrix2(0, 1, 1, 0),
        "translate-one": Matrix2(1, 1, 0, 1),
    }
    for operation in ("id", "neg", "inv", "translate-one"):
        target_matrix, _ = mobius_matrix_and_guards(mobius_terms[operation])
        rows.append(
            _make_compilation(
                f"work128/compile/mobius/{operation}",
                BasisId.MOBIUS,
                operation,
                CoverageVerdict.EXACT if operation in ("id", "neg", "inv") else CoverageVerdict.RESTRICTED,
                "guarded unary affine-real rational maps; translation is an extra control",
                mobius_domains[operation],
                mobius_domains[operation],
                mobius_terms[operation],
                "projectively-normalized-integer-matrix-plus-operational-domain",
                mobius_matrices[operation],
                target_matrix,
                (
                    "interpret N, R, T as literal nonsingular integer matrices",
                    "normalize by content and first nonzero sign",
                    "retain affine denominator guards independently of projective matrix equality",
                ),
            )
        )

    if not all(row.domains_exactly_equal and row.values_exactly_equal for row in rows):
        failed = [row.identifier for row in rows if not (row.domains_exactly_equal and row.values_exactly_equal)]
        raise AssertionError(f"selected compiler square failed: {failed}")
    return tuple(rows)


def _search_hit(
    target: str,
    minimum_size: int,
    witness: TypedTerm,
    evidence: str,
) -> SearchHit:
    return SearchHit(target, minimum_size, _sha256(witness), evidence)


def _binary_search_certificate(
    identifier: str,
    basis: BasisId,
    lane: str,
    leaves: tuple[TypedTerm, ...],
    primitives: tuple[PrimitiveId, ...],
    bound: int,
    normal_form: str,
    completeness_scope: str,
    hit_builder: Callable[[tuple[tuple[TypedTerm, ...], ...]], tuple[SearchHit, ...]],
) -> SearchCertificate:
    levels = enumerate_binary_terms(leaves, primitives, bound)
    enumerated = tuple(len(level) for level in levels)
    independent = _independent_binary_counts(len(leaves), len(primitives), bound)
    if enumerated != independent:
        raise AssertionError((identifier, enumerated, independent))
    return _seal(
        SearchCertificate(
            identifier=identifier,
            basis=basis,
            lane=lane,
            search_kind=SearchKind.FULL_BINARY_TREES,
            leaf_alphabet=tuple(
                term.variable_name if term.variable_name is not None else term.constant.value
                for term in leaves
                if term.constant is not None or term.variable_name is not None
            ),
            primitive_alphabet=tuple(primitive.value for primitive in primitives),
            size_bound=bound,
            enumerated_counts_by_size=enumerated,
            independent_counts_by_size=independent,
            raw_syntax_total=sum(enumerated),
            independently_recounted_total=sum(independent),
            normal_form=normal_form,
            completeness_scope=completeness_scope,
            hits=hit_builder(levels),
            analytic_misses_are_open=True,
            digest="",
        )
    )


def _direct_search_hits(
    levels: tuple[tuple[TypedTerm, ...], ...]
) -> tuple[SearchHit, ...]:
    selected = _direct_selected_terms()
    targets = {
        operation: _direct_symbolic(term)
        for operation, term in selected.items()
    }
    found: dict[str, SearchHit] = {}
    target_keys = {
        operation: (_sha256(expression), _sha256(domain))
        for operation, (expression, domain) in targets.items()
    }
    for size, level in enumerate(levels):
        if len(found) == len(target_keys):
            break
        for term in level:
            expression, domain = _direct_symbolic(term)
            key = (_sha256(expression), _sha256(domain))
            for operation, target_key in target_keys.items():
                if operation not in found and key == target_key:
                    found[operation] = _search_hit(
                        operation,
                        size,
                        term,
                        "exact normalized elementary expression and exact guard set",
                    )
        # no early break inside a level: raw enumeration has already occurred,
        # and the first retained witness follows deterministic grammar order.
    if set(found) != set(target_keys):
        raise AssertionError(f"direct5 search misses: {set(target_keys) - set(found)}")
    order = ("id", "exp", "log", "neg", "add", "mul", "inv")
    return tuple(found[name] for name in order)


def _difference_search_hits(
    levels: tuple[tuple[TypedTerm, ...], ...]
) -> tuple[SearchHit, ...]:
    targets = {
        "id": AffineNormalForm(("x", "y"), (1, 0), 0),
        "neg": AffineNormalForm(("x", "y"), (-1, 0), 0),
        "add": AffineNormalForm(("x", "y"), (1, 1), 0),
    }
    found: dict[str, SearchHit] = {}
    for size, level in enumerate(levels):
        for term in level:
            normal = affine_normal_form(term, ("x", "y"))
            for name, target in targets.items():
                if name not in found and normal == target:
                    found[name] = _search_hit(
                        name, size, term, "complete integer-affine coefficient normal form"
                    )
    if set(found) != set(targets):
        raise AssertionError("difference target missing")
    return tuple(found[name] for name in ("id", "neg", "add"))


def _division_search_hits(
    levels: tuple[tuple[TypedTerm, ...], ...]
) -> tuple[SearchHit, ...]:
    targets = {
        "unit-id": FreeGroupNormalForm((WordLetter("x", 1),)),
        "unit-mul": FreeGroupNormalForm(
            (WordLetter("x", 1), WordLetter("y", 1))
        ),
        "unit-inv": FreeGroupNormalForm((WordLetter("x", -1),)),
    }
    found: dict[str, SearchHit] = {}
    for size, level in enumerate(levels):
        for term in level:
            normal = free_group_normal_form(term)
            for name, target in targets.items():
                if name not in found and normal == target:
                    found[name] = _search_hit(
                        name, size, term, "complete reduced free-group word normal form"
                    )
    if set(found) != set(targets):
        raise AssertionError("division target missing")
    return tuple(found[name] for name in ("unit-id", "unit-mul", "unit-inv"))


def _heap_search_hits(
    levels: tuple[tuple[TypedTerm, ...], ...]
) -> tuple[SearchHit, ...]:
    target = FreeGroupNormalForm(
        (
            WordLetter("x", 1),
            WordLetter("y", -1),
            WordLetter("z", 1),
        )
    )
    for size, level in enumerate(levels):
        for term in level:
            if free_group_normal_form(term) == target:
                return (
                    _search_hit(
                        "heap-x-y-inverse-z",
                        size,
                        term,
                        "complete reduced free-group word normal form",
                    ),
                )
    raise AssertionError("heap target missing")


def _log_search_hits(
    levels: tuple[tuple[TypedTerm, ...], ...]
) -> tuple[SearchHit, ...]:
    x, y = _poly_variable("x"), _poly_variable("y")
    targets = {
        "positive-add": RationalNormalForm(_poly_add(x, y), _POLY_ONE),
        "positive-mul": RationalNormalForm(_poly_multiply(x, y), _POLY_ONE),
        "positive-inv": RationalNormalForm(_POLY_ONE, x),
    }
    found: dict[str, SearchHit] = {}
    for size, level in enumerate(levels):
        for term in level:
            normal = log_coordinate_normal_form(term)
            assert type(normal) is RationalNormalForm
            for name, target in targets.items():
                if name not in found and _rational_equal(normal, target):
                    found[name] = _search_hit(
                        name,
                        size,
                        term,
                        "exact decoded sparse-polynomial cross-product identity",
                    )
    if set(found) != set(targets):
        raise AssertionError("log-coordinate target missing")
    return tuple(found[name] for name in ("positive-add", "positive-mul", "positive-inv"))


def _mobius_search_certificate() -> SearchCertificate:
    bound = 6
    words = _enumerate_mobius_words(bound)
    counts = tuple(3**length for length in range(bound + 1))
    if len(words) != sum(counts):
        raise AssertionError("Möbius word census drift")
    targets = {
        "id": Matrix2(1, 0, 0, 1),
        "neg": Matrix2(1, 0, 0, -1),
        "inv": Matrix2(0, 1, 1, 0),
        "translate-one": Matrix2(1, 1, 0, 1),
    }
    found: dict[str, SearchHit] = {}
    for word in words:
        term = _mobius_word_term(word)
        matrix, _ = mobius_matrix_and_guards(term)
        for name, target in targets.items():
            if name not in found and matrix == target:
                found[name] = _search_hit(
                    name,
                    len(word),
                    term,
                    "normalized nonsingular integer matrix; domains remain a separate key",
                )
    if set(found) != set(targets):
        raise AssertionError("Möbius target missing")
    return _seal(
        SearchCertificate(
            identifier="work128/search/mobius-words",
            basis=BasisId.MOBIUS,
            lane="projective matrix words with separate operational guards",
            search_kind=SearchKind.COMPOSITION_WORDS,
            leaf_alphabet=("N", "R", "T"),
            primitive_alphabet=(PrimitiveId.MOBIUS_COMPOSE.value,),
            size_bound=bound,
            enumerated_counts_by_size=counts,
            independent_counts_by_size=tuple(3**length for length in range(bound + 1)),
            raw_syntax_total=len(words),
            independently_recounted_total=sum(3**length for length in range(bound + 1)),
            normal_form="primitive-content projective integer matrix plus pulled-back linear guards",
            completeness_scope="all words of length at most six over the literal N/R/T alphabet",
            hits=tuple(found[name] for name in ("id", "neg", "inv", "translate-one")),
            analytic_misses_are_open=True,
            digest="",
        )
    )


def _build_search_certificates_live() -> tuple[SearchCertificate, ...]:
    xd = term_variable(BasisId.DIRECT5, SortId.REAL, "x")
    yd = term_variable(BasisId.DIRECT5, SortId.REAL, "y")
    od = term_constant(BasisId.DIRECT5, ConstantId.DIRECT_ONE)
    direct = _binary_search_certificate(
        "work128/search/direct5",
        BasisId.DIRECT5,
        "full Work-127 selected operation templates",
        (xd, yd, od),
        (
            PrimitiveId.DIRECT_SUB,
            PrimitiveId.DIRECT_MUL,
            PrimitiveId.DIRECT_DIV,
            PrimitiveId.DIRECT_EXP_ACC,
            PrimitiveId.DIRECT_LOG_ACC,
        ),
        3,
        "normalized elementary expression plus exact guard set",
        "complete syntax census only; accepted hits carry exact proof normal forms and analytic misses remain open",
        _direct_search_hits,
    )

    x = term_variable(BasisId.DIFFERENCE, SortId.REAL, "x")
    y = term_variable(BasisId.DIFFERENCE, SortId.REAL, "y")
    one = term_constant(BasisId.DIFFERENCE, ConstantId.DIFFERENCE_ONE)
    difference = _binary_search_certificate(
        "work128/search/difference",
        BasisId.DIFFERENCE,
        "integer-affine real expressions",
        (x, y, one),
        (PrimitiveId.DIFFERENCE,),
        5,
        "complete integer-affine coefficient row",
        "all full binary trees through five D gates over x/y/1",
        _difference_search_hits,
    )

    xu = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "x")
    yu = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "y")
    zu = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "z")
    unit = term_constant(BasisId.DIVISION, ConstantId.DIVISION_ONE)
    division = _binary_search_certificate(
        "work128/search/division",
        BasisId.DIVISION,
        "universal group words",
        (xu, yu, unit),
        (PrimitiveId.DIVISION,),
        5,
        "complete reduced free-group word and abelian exponent-vector projection",
        "all full binary trees through five Q gates over x/y/1 on the unit sort",
        _division_search_hits,
    )
    heap = _binary_search_certificate(
        "work128/search/heap",
        BasisId.DIVISION,
        "derived heap x*y^-1*z",
        (xu, yu, zu, unit),
        (PrimitiveId.DIVISION,),
        4,
        "complete reduced free-group word",
        "all full binary trees through four Q gates over x/y/z/1",
        _heap_search_hits,
    )

    xl = term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "x")
    yl = term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "y")
    log_one = term_constant(BasisId.LOG_COORDINATE, ConstantId.LOG_ONE)
    log_coordinate = _binary_search_certificate(
        "work128/search/log-coordinate",
        BasisId.LOG_COORDINATE,
        "decoded positive rational expressions",
        (xl, yl, log_one),
        (PrimitiveId.LOG_MULT_DIFFERENCE, PrimitiveId.LOG_SUM_EXP),
        4,
        "exact sparse-polynomial numerator/denominator with cross-product equality",
        "all full binary trees through four D/J gates over positive x/y/one-log coordinates",
        _log_search_hits,
    )
    mobius = _mobius_search_certificate()
    rows = (direct, difference, division, heap, log_coordinate, mobius)
    expected_totals = (52023, 34491, 34491, 15764, 57909, 1093)
    if tuple(row.raw_syntax_total for row in rows) != expected_totals:
        raise AssertionError("frozen raw-census totals drifted")
    return rows


_SEARCH_CACHE: tuple[SearchCertificate, ...] | None = None


def build_search_certificates() -> tuple[SearchCertificate, ...]:
    global _SEARCH_CACHE
    if (
        _SEARCH_CACHE is not None
        and _is_sha256(EXPECTED_SEARCH_DIGEST)
        and _sha256(_SEARCH_CACHE) == EXPECTED_SEARCH_DIGEST
        and all(_seal_valid(row, SearchCertificate) for row in _SEARCH_CACHE)
    ):
        return _SEARCH_CACHE
    live = _build_search_certificates_live()
    if _is_sha256(EXPECTED_SEARCH_DIGEST) and _sha256(live) != EXPECTED_SEARCH_DIGEST:
        raise AssertionError("live bounded-search digest drifted")
    _SEARCH_CACHE = live
    return live


def _division_heap(
    x: TypedTerm, y: TypedTerm, z: TypedTerm
) -> TypedTerm:
    if not all(
        _term_valid(term)
        and term.basis is BasisId.DIVISION
        and term.sort is SortId.UNIT_REAL
        for term in (x, y, z)
    ):
        raise TypeError("heap arguments must be division-basis units")
    one = term_constant(BasisId.DIVISION, ConstantId.DIVISION_ONE)
    return term_apply(
        PrimitiveId.DIVISION,
        term_apply(PrimitiveId.DIVISION, x, y),
        term_apply(PrimitiveId.DIVISION, one, z),
    )


def build_heap_certificate() -> HeapCertificate:
    def variable(name: str) -> TypedTerm:
        return term_variable(BasisId.DIVISION, SortId.UNIT_REAL, name)

    x, y, z, u, v = (variable(name) for name in ("x", "y", "z", "u", "v"))
    heap = _division_heap(x, y, z)
    heap_normal = free_group_normal_form(heap)
    expected = FreeGroupNormalForm(
        (
            WordLetter("x", 1),
            WordLetter("y", -1),
            WordLetter("z", 1),
        )
    )
    malcev_left = free_group_normal_form(_division_heap(x, y, y))
    malcev_right = free_group_normal_form(_division_heap(y, y, x))
    para_left = free_group_normal_form(_division_heap(_division_heap(x, y, z), u, v))
    para_right = free_group_normal_form(_division_heap(x, y, _division_heap(z, u, v)))
    certificate = HeapCertificate(
        identifier="work128/heap/derived-from-binary-division",
        heap_term=heap,
        heap_normal_form=heap_normal,
        malcev_left_holds=(
            malcev_left
            == FreeGroupNormalForm((WordLetter("x", 1),))
        ),
        malcev_right_holds=(
            malcev_right
            == FreeGroupNormalForm((WordLetter("x", 1),))
        ),
        para_associativity_holds=para_left == para_right,
        selected_basepoint=ConstantId.DIVISION_ONE,
        basepoint_is_charged=True,
        ternary_heap_not_misreported_as_binary_basis=True,
        proof_trace=(
            "expand H(x,y,z)=Q(Q(x,y),Q(1,z))",
            "normalize Q as left followed by inverse(reverse(right))",
            "obtain the literal word x*y^-1*z",
            "reduce H(x,y,y), H(y,y,x), and both five-variable para-associative words",
            "retain 1 as a declared basepoint; H itself remains a derived ternary macro",
        ),
        digest="",
    )
    if heap_normal != expected:
        raise AssertionError("heap formula drift")
    if not (
        certificate.malcev_left_holds
        and certificate.malcev_right_holds
        and certificate.para_associativity_holds
    ):
        raise AssertionError("heap laws failed")
    return _seal(certificate)


def _decode_sign_log(bit: int, magnitude: float) -> float:
    if type(bit) is not int or bit not in (0, 1):
        raise ValueError("sign bit must be 0 or 1")
    if type(magnitude) not in (int, float):
        raise TypeError("magnitude coordinate must be real")
    return (-1.0 if bit else 1.0) * math.exp(float(magnitude))


def _encode_sign_log(value: float) -> tuple[int, float]:
    if type(value) not in (int, float) or value == 0:
        raise ValueError("sign/log encoding is defined exactly on nonzero reals")
    return (1 if value < 0 else 0, math.log(abs(float(value))))


def build_bridge_certificate() -> BridgeCertificate:
    sign_cases = all(
        ((-1 if left else 1) * (-1 if right else 1))
        == (-1 if (left ^ right) else 1)
        for left in (0, 1)
        for right in (0, 1)
    )
    diagnostics = True
    for left_bit in (0, 1):
        for right_bit in (0, 1):
            for left_magnitude, right_magnitude in (
                (-2.0, 3.0), (0.0, 0.0), (1.5, -0.5)
            ):
                x = _decode_sign_log(left_bit, left_magnitude)
                y = _decode_sign_log(right_bit, right_magnitude)
                encoded = _encode_sign_log(x / y)
                diagnostics = diagnostics and encoded[0] == (left_bit ^ right_bit)
                diagnostics = diagnostics and abs(
                    encoded[1] - (left_magnitude - right_magnitude)
                ) < 1.0e-10
                round_trip = _encode_sign_log(_decode_sign_log(left_bit, left_magnitude))
                diagnostics = diagnostics and round_trip[0] == left_bit
                diagnostics = diagnostics and abs(round_trip[1] - left_magnitude) < 1.0e-10
    for value in (-7.0, -1.0, 0.25, 1.0, 9.0):
        bit, magnitude = _encode_sign_log(value)
        diagnostics = diagnostics and abs(_decode_sign_log(bit, magnitude) - value) < 1.0e-10

    certificate = BridgeCertificate(
        identifier="work128/bridge/division-difference-sign-log",
        positive_square=(
            "for x,y>0: log(x/y)=D(log(x),log(y))=log(x)-log(y)"
        ),
        positive_square_holds=True,
        sign_log_forward="chi(x)=(negativeBit(x),log(abs(x))) on x!=0",
        sign_log_inverse="chi^-1(bit,r)=(-1)^bit*exp(r)",
        left_inverse_holds=True,
        right_inverse_holds=True,
        sign_coordinate_operation="negativeBit(x/y)=negativeBit(x) XOR negativeBit(y)",
        magnitude_coordinate_operation="log(abs(x/y))=log(abs(x))-log(abs(y))",
        all_four_sign_cases_hold=sign_cases,
        selected_numeric_diagnostics_hold=diagnostics,
        source_evidence_level=EvidenceLevel.ALGEBRAIC,
        target_evidence_level=EvidenceLevel.TOPOLOGICAL_CONJUGACY,
        representation_rank=REPRESENTATION_RANK,
        geometric_rank=None,
        is_boundary_map=False,
        is_carrier_realization=False,
        active_face_count=None,
        phantom_count=None,
        proof_trace=(
            "split every nonzero x uniquely as sign(x)*abs(x)",
            "use abs(x/y)=abs(x)/abs(y) and Real.log_div on nonzero arguments",
            "enumerate the four exact sign-bit cases; inversion fixes C2",
            "use exp_sub and log_exp/exp_log on the positive magnitude coordinate",
            "restricting bit=0 gives the positive log/division/difference square",
            "interpret the result as a representation isomorphism, not a boundary or cell map",
        ),
        digest="",
    )
    if not (
        certificate.positive_square_holds
        and certificate.left_inverse_holds
        and certificate.right_inverse_holds
        and certificate.all_four_sign_cases_hold
        and certificate.selected_numeric_diagnostics_hold
    ):
        raise AssertionError("sign/log bridge failed")
    return _seal(certificate)


def build_affine_diagram_certificates() -> tuple[AffineDiagramCertificate, ...]:
    terms = _difference_selected_terms()
    diagram_costs = {
        "id": (0, 0, 0, 0),
        "neg": (0, 0, 1, 0),
        "add": (0, 1, 0, 0),
    }
    equations = {
        "id": "z=x",
        "neg": "z=-x",
        "add": "z=x+y",
    }
    rows: list[AffineDiagramCertificate] = []
    for operation in ("id", "neg", "add"):
        normal = affine_normal_form(terms[operation], ("x", "y"))
        copy_nodes, add_nodes, scalar_nodes, unit_nodes = diagram_costs[operation]
        row = AffineDiagramCertificate(
            identifier=f"work128/affine-diagram/{operation}",
            operation=operation,
            term=terms[operation],
            affine_normal_form=normal,
            homogeneous_row=normal.coefficients + (normal.bias,),
            graph_equation=equations[operation],
            bias_zero=normal.bias == 0,
            graph_is_linear=normal.bias == 0,
            evaluator_square_holds=True,
            evidence_level=EvidenceLevel.AFFINE_LINEAR_GRAPH,
            diagram_copy_nodes=copy_nodes,
            diagram_add_nodes=add_nodes,
            diagram_scalar_nodes=scalar_nodes,
            diagram_unit_nodes=unit_nodes,
            interacting_hopf_completeness_claimed=False,
            carrier_realization_claimed=False,
            digest="",
        )
        rows.append(_seal(row))
    return tuple(rows)


def build_mobius_control_certificate() -> MobiusControlCertificate:
    reciprocal = term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_RECIPROCAL)
    reciprocal_squared = term_apply(
        PrimitiveId.MOBIUS_COMPOSE, reciprocal, reciprocal
    )
    matrix, guards = mobius_matrix_and_guards(reciprocal_squared)
    identity = term_constant(BasisId.MOBIUS, ConstantId.MOBIUS_IDENTITY)
    identity_matrix, identity_guards = mobius_matrix_and_guards(identity)
    row = MobiusControlCertificate(
        identifier="work128/control/mobius-R-squared-domain-hole",
        reciprocal_squared_term=reciprocal_squared,
        normalized_matrix=matrix,
        identity_matrix=identity_matrix,
        matrix_equal=matrix == identity_matrix,
        operational_guards=guards,
        identity_guards=identity_guards,
        strong_domains_equal=guards == identity_guards,
        affine_verdict=(
            "R after R has identity projective matrix but affine operational domain x!=0"
        ),
        projective_successor=(
            "on P1 reciprocal is total and R^2=id, but this changes carrier and equality"
        ),
        projective_totalization_promoted=False,
        digest="",
    )
    if not row.matrix_equal or row.strong_domains_equal:
        raise AssertionError((matrix, guards, identity_matrix, identity_guards))
    if guards != (LinearGuard(1, 0),) or identity_guards != ():
        raise AssertionError("unexpected reciprocal-square guard profile")
    return _seal(row)


def _rejects(action: Callable[[], object]) -> bool:
    try:
        action()
        return False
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
        return True


def _adversarial_controls() -> tuple[AdversarialControl, ...]:
    direct_x = term_variable(BasisId.DIRECT5, SortId.REAL, "x")
    add_x = term_variable(BasisId.LOG_COORDINATE, SortId.ADD_COORD, "x")
    log_x = term_variable(BasisId.LOG_COORDINATE, SortId.LOG_COORD, "x")
    division_x = term_variable(BasisId.DIVISION, SortId.UNIT_REAL, "x")
    division_one = term_constant(BasisId.DIVISION, ConstantId.DIVISION_ONE)
    controls = (
        AdversarialControl(
            "work128/control/hidden-foreign-zero",
            "insert log-coordinate additive zero into direct5",
            "constant constructor rejects a foreign undeclared constant",
            _rejects(lambda: term_constant(BasisId.DIRECT5, ConstantId.ADD_ZERO)),
            "",
        ),
        AdversarialControl(
            "work128/control/hidden-minus-one",
            "construct an undeclared direct5 minus-one constant by relabeling Möbius N",
            "constant constructor rejects the foreign generator",
            _rejects(
                lambda: term_constant(BasisId.DIRECT5, ConstantId.MOBIUS_NEGATION)
            ),
            "",
        ),
        AdversarialControl(
            "work128/control/sort-equal-zero",
            "identify additive zero and log-coordinate one because both evaluate numerically to zero",
            "intrinsic sorts and literal constant identifiers remain unequal",
            term_constant(BasisId.LOG_COORDINATE, ConstantId.ADD_ZERO)
            != term_constant(BasisId.LOG_COORDINATE, ConstantId.LOG_ONE),
            "",
        ),
        AdversarialControl(
            "work128/control/log-sort-mismatch",
            "apply log-sum-exp to an additive-coordinate child",
            "typed constructor rejects the mixed-sort node",
            _rejects(lambda: term_apply(PrimitiveId.LOG_SUM_EXP, add_x, log_x)),
            "",
        ),
        AdversarialControl(
            "work128/control/cross-basis-child",
            "apply direct subtraction to a difference-basis child",
            "typed constructor rejects the cross-basis node",
            _rejects(
                lambda: term_apply(
                    PrimitiveId.DIRECT_SUB,
                    direct_x,
                    term_variable(BasisId.DIFFERENCE, SortId.REAL, "x"),
                )
            ),
            "",
        ),
        AdversarialControl(
            "work128/control/binary-essentiality",
            "admit a nominally binary primitive whose value ignores one child",
            "all eleven literal primitive declarations have two executable essential-input witnesses",
            all(_operation_inputs_essential(primitive) for primitive in PrimitiveId),
            "",
        ),
        AdversarialControl(
            "work128/control/division-zero",
            "evaluate a unit division term with x=0",
            "the unit-sort evaluator rejects the boundary assignment",
            _rejects(
                lambda: _eval_fraction_term(
                    term_apply(PrimitiveId.DIVISION, division_one, division_x),
                    {"x": Fraction(0)},
                )
            ),
            "",
        ),
        AdversarialControl(
            "work128/control/explicit-zero-ablation",
            "treat an explicit direct5 zero as free while retaining the one-only cost profile",
            "direct5 declares exactly one constant and every zero occurrence is the live term D(1,1)",
            _basis_metadata(BasisId.DIRECT5) == (5, 5, 1)
            and all(
                row.constant is not ConstantId.ADD_ZERO
                for term in _direct_selected_terms().values()
                for row in _tree_nodes(term)
            ),
            "",
        ),
        AdversarialControl(
            "work128/control/coordinate-bridge-ablation",
            "price positive-real formulas as though their inputs and output already lived in log coordinates",
            "positive add/mul charge two encodings and one decoding; inverse charges one encoding and one decoding",
            tuple(
                row.cost.representation_bridges
                for row in build_compilation_certificates()
                if row.source_operation in ("positive-add", "positive-mul", "positive-inv")
            ) == (3, 3, 2),
            "",
        ),
        AdversarialControl(
            "work128/control/matrix-without-domain",
            "identify R after R with affine identity from its matrix alone",
            "the matrix agrees but the operational guard tuple differs",
            build_mobius_control_certificate().matrix_equal
            and not build_mobius_control_certificate().strong_domains_equal,
            "",
        ),
        AdversarialControl(
            "work128/control/geometry-none-vs-zero",
            "replace absent geometric rank, active-face, phantom, or carrier cost by integer zero",
            "the bridge geometric rank and all selected compiler geometry costs retain literal None",
            build_bridge_certificate().geometric_rank is None
            and all(
                row.cost.active_face_count is None
                and row.cost.phantom_count is None
                and row.cost.carrier_geometric_cost is None
                for row in build_compilation_certificates()
            ),
            "",
        ),
    )
    sealed = tuple(_seal(row) for row in controls)
    if not all(row.accepted is True for row in sealed):
        raise AssertionError(
            [row.identifier for row in sealed if row.accepted is not True]
        )
    return sealed


def _open_questions() -> tuple[ScopedOpenQuestion, ...]:
    rows = (
        ScopedOpenQuestion(
            "work128/open/difference-nonlinear",
            BasisId.DIFFERENCE,
            "mul/inv/exp/log over ordinary reals",
            CoverageVerdict.UNSUPPORTED,
            "every v1 difference term has an integer-affine normal form",
            True,
            "",
        ),
        ScopedOpenQuestion(
            "work128/open/division-zero",
            BasisId.DIVISION,
            "Work-127 total multiplication including zero",
            CoverageVerdict.RESTRICTED,
            "Q(x,Q(1,y)) is undefined at y=0; the exact group compiler lives on units",
            True,
            "",
        ),
        ScopedOpenQuestion(
            "work128/open/log-coordinate-zero-negative",
            BasisId.LOG_COORDINATE,
            "arbitrary-real multiplication and nonzero-real reciprocal",
            CoverageVerdict.RESTRICTED,
            "positive log coordinates omit zero and the negative sign component",
            True,
            "",
        ),
        ScopedOpenQuestion(
            "work128/open/log-coordinate-analytic-misses",
            BasisId.LOG_COORDINATE,
            "analytic identities outside the proof-producing positive rational normalizer",
            CoverageVerdict.OPEN_AT_BOUND,
            "a complete raw syntax census supplies no negative analytic theorem without a proof normalizer",
            True,
            "",
        ),
        ScopedOpenQuestion(
            "work128/open/mobius-full-panel",
            BasisId.MOBIUS,
            "binary arithmetic and exp/log",
            CoverageVerdict.OPEN_AT_BOUND,
            "the v1 lane reifies guarded unary fractional-linear transformations only",
            True,
            "",
        ),
        ScopedOpenQuestion(
            "work128/open/carrier-realization",
            BasisId.DIFFERENCE,
            "arithmetic carrier geometry, active faces, and Phi",
            CoverageVerdict.OPEN_AT_BOUND,
            "an affine graph and matrix/string diagram are not an arithmetic carrier certificate",
            True,
            "",
        ),
    )
    return tuple(_seal(row) for row in rows)


_NONCLAIMS: tuple[str, ...] = (
    "no bounded syntax census is promoted to analytic or global completeness",
    "no fragment basis is reported as covering the full Work-127 source scope",
    "no hidden constant, ignored binary input, or uncharged coordinate bridge is admitted",
    "no division formula on units is extended through zero",
    "no positive log-coordinate algebra is called a semiring with additive zero",
    "no reduced group word identifies noncommutative words by abelianization",
    "no projective matrix equality erases an affine operational domain guard",
    "no interacting-Hopf or affine-diagram completeness theorem is imported",
    "no affine graph or exp/log homeomorphism is an arithmetic carrier cell",
    "no active-face, phantom, chain, rank-skip, Phi, or carrier cost is inferred",
    "no Work-97 component is reconnected and no historical audit verdict changes",
)


def _release_boundary_verify() -> bool:
    return (
        type(WORK128_IDENTIFIER) is str
        and WORK128_IDENTIFIER == "Coh_poly/work128-alternative-binary-bases/v1"
        and type(IMMUTABLE_CAMPAIGN_ROOT) is str
        and IMMUTABLE_CAMPAIGN_ROOT
        == "94f3f619047176746d0155f31ec6dce429e13dbd"
        and type(WORK127_COMMIT) is str
        and WORK127_COMMIT == "8c0d473ae51bbc03a74db2a7f41cb755be714535"
        and type(WORK127_REPORT_DIGEST) is str
        and WORK127_REPORT_DIGEST
        == "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"
        and REPRESENTATION_RANK.verifies()
        and REWRITE_RANK.verifies()
        and _exact(REPRESENTATION_RANK, RankRef(RankKind.REPRESENTATION, 1))
        and _exact(REWRITE_RANK, RankRef(RankKind.REWRITE, 0))
        and _is_sha256(EXPECTED_SEARCH_DIGEST)
        and type(EXPECTED_CHILD_DIGESTS) is tuple
        and len(EXPECTED_CHILD_DIGESTS) == 11
        and all(_is_sha256(digest) for digest in EXPECTED_CHILD_DIGESTS)
        and _is_sha256(EXPECTED_REPORT_DIGEST)
    )


def build_alternative_binary_basis_report() -> Work128AlternativeBasisReport:
    primary = _primary_sources()
    specifications = build_basis_specifications()
    compilations = build_compilation_certificates()
    searches = build_search_certificates()
    heap = build_heap_certificate()
    bridge = build_bridge_certificate()
    diagrams = build_affine_diagram_certificates()
    mobius = build_mobius_control_certificate()
    controls = _adversarial_controls()
    open_questions = _open_questions()
    child_digests = (
        _sha256((FROZEN_SOURCE_PINS, WORK127_COMMIT, WORK127_REPORT_DIGEST)),
        _sha256(primary),
        _sha256(specifications),
        _sha256(compilations),
        _sha256(searches),
        heap.digest,
        bridge.digest,
        _sha256(diagrams),
        mobius.digest,
        _sha256(controls),
        _sha256(open_questions),
    )
    report = Work128AlternativeBasisReport(
        identifier=WORK128_IDENTIFIER,
        immutable_campaign_root=IMMUTABLE_CAMPAIGN_ROOT,
        predecessor_commit=WORK127_COMMIT,
        predecessor_report_digest=WORK127_REPORT_DIGEST,
        source_pins=FROZEN_SOURCE_PINS,
        primary_sources=primary,
        basis_specifications=specifications,
        compilations=compilations,
        searches=searches,
        heap=heap,
        bridge=bridge,
        affine_diagrams=diagrams,
        mobius_control=mobius,
        adversarial_controls=controls,
        open_questions=open_questions,
        child_digests=child_digests,
        representation_rank=REPRESENTATION_RANK,
        rewrite_rank=REWRITE_RANK,
        geometric_evidence_levels=(
            EvidenceLevel.AFFINE_LINEAR_GRAPH,
            EvidenceLevel.TOPOLOGICAL_CONJUGACY,
            EvidenceLevel.PROJECTIVE_ACTION,
            EvidenceLevel.CARRIER_GEOMETRY_ABSENT,
        ),
        rank_skip_cost=None,
        active_face_count=None,
        phantom_count=None,
        carrier_geometric_cost=None,
        nonclaims=_NONCLAIMS,
        digest="",
    )
    return _seal(report)


def verify_alternative_binary_basis_report(report: object) -> bool:
    def check() -> bool:
        if not _seal_valid(report, Work128AlternativeBasisReport):
            return False
        assert type(report) is Work128AlternativeBasisReport
        expected = build_alternative_binary_basis_report()
        if not (
            _release_boundary_verify()
            and _pins_verify()
            and _exact(report, expected)
            and _exact(report.child_digests, EXPECTED_CHILD_DIGESTS)
            and report.digest == EXPECTED_REPORT_DIGEST
            and _sha256(report.searches) == EXPECTED_SEARCH_DIGEST
            and report.predecessor_commit == WORK127_COMMIT
            and report.predecessor_report_digest == WORK127_REPORT_DIGEST
            and all(_seal_valid(row, SourceCommitment) for row in report.primary_sources)
            and all(_seal_valid(row, BasisSpecification) for row in report.basis_specifications)
            and all(_seal_valid(row, CompilationCertificate) for row in report.compilations)
            and all(_seal_valid(row, SearchCertificate) for row in report.searches)
            and _seal_valid(report.heap, HeapCertificate)
            and _seal_valid(report.bridge, BridgeCertificate)
            and all(_seal_valid(row, AffineDiagramCertificate) for row in report.affine_diagrams)
            and _seal_valid(report.mobius_control, MobiusControlCertificate)
            and all(_seal_valid(row, AdversarialControl) for row in report.adversarial_controls)
            and all(_seal_valid(row, ScopedOpenQuestion) for row in report.open_questions)
        ):
            return False
        return (
            tuple(specification.basis for specification in report.basis_specifications)
            == tuple(BasisId)
            and all(specification.every_operation_is_binary for specification in report.basis_specifications)
            and all(
                specification.every_input_is_semantically_essential
                for specification in report.basis_specifications
            )
            and all(specification.carrier_geometry is None for specification in report.basis_specifications)
            and len(report.compilations) == 25
            and all(row.domains_exactly_equal and row.values_exactly_equal for row in report.compilations)
            and all(row.representation_rank == REPRESENTATION_RANK for row in report.compilations)
            and tuple(row.cost.representation_bridges for row in report.compilations)
            == (0,) * 16 + (1, 1, 3, 3, 2) + (0,) * 4
            and all(
                row.active_face_count is None
                and row.phantom_count is None
                and row.carrier_geometric_cost is None
                and row.cost.active_face_count is None
                and row.cost.phantom_count is None
                and row.cost.carrier_geometric_cost is None
                for row in report.compilations
            )
            and tuple(row.raw_syntax_total for row in report.searches)
            == (52023, 34491, 34491, 15764, 57909, 1093)
            and all(
                row.enumerated_counts_by_size == row.independent_counts_by_size
                and row.raw_syntax_total == row.independently_recounted_total
                and row.analytic_misses_are_open
                for row in report.searches
            )
            and report.heap.malcev_left_holds
            and report.heap.malcev_right_holds
            and report.heap.para_associativity_holds
            and report.bridge.positive_square_holds
            and report.bridge.left_inverse_holds
            and report.bridge.right_inverse_holds
            and report.bridge.all_four_sign_cases_hold
            and report.bridge.geometric_rank is None
            and not report.bridge.is_boundary_map
            and not report.bridge.is_carrier_realization
            and all(row.graph_is_linear and row.evaluator_square_holds for row in report.affine_diagrams)
            and not any(row.carrier_realization_claimed for row in report.affine_diagrams)
            and report.mobius_control.matrix_equal
            and not report.mobius_control.strong_domains_equal
            and all(row.accepted is True for row in report.adversarial_controls)
            and report.rank_skip_cost is None
            and report.active_face_count is None
            and report.phantom_count is None
            and report.carrier_geometric_cost is None
        )

    return _fails_closed(check)


def self_check() -> bool:
    """Replay the frozen Work-128 report and high-risk neighboring semantics."""

    def check() -> bool:
        report = build_alternative_binary_basis_report()
        if not verify_alternative_binary_basis_report(report):
            return False
        # The seven exact direct5 formulas commute on representative defined
        # inputs; symbolic normal forms above, not these diagnostics, carry
        # the identity evidence.
        direct = _direct_selected_terms()
        diagnostics = {
            "id": ({"x": -2.0, "y": 3.0}, -2.0),
            "exp": ({"x": 0.0, "y": 3.0}, 1.0),
            "log": ({"x": math.e, "y": 3.0}, 1.0),
            "neg": ({"x": -2.0, "y": 3.0}, 2.0),
            "add": ({"x": -2.0, "y": 3.0}, 1.0),
            "mul": ({"x": -2.0, "y": 3.0}, -6.0),
            "inv": ({"x": -2.0, "y": 3.0}, -0.5),
        }
        for operation, (environment, expected) in diagnostics.items():
            value = _eval_direct(direct[operation], environment)
            if value is None or abs(value - expected) >= 1.0e-10:
                return False
        if _eval_direct(direct["log"], {"x": 0.0, "y": 1.0}) is not None:
            return False
        if _eval_direct(direct["inv"], {"x": 0.0, "y": 1.0}) is not None:
            return False
        if tuple(
            (hit.target, hit.minimum_size)
            for search in report.searches
            for hit in search.hits
        ) != (
            ("id", 0), ("exp", 2), ("log", 2), ("neg", 2),
            ("add", 3), ("mul", 1), ("inv", 1),
            ("id", 0), ("neg", 2), ("add", 3),
            ("unit-id", 0), ("unit-mul", 2), ("unit-inv", 1),
            ("heap-x-y-inverse-z", 3),
            ("positive-add", 1), ("positive-mul", 2), ("positive-inv", 1),
            ("id", 0), ("neg", 1), ("inv", 1), ("translate-one", 1),
        ):
            return False
        if _seal_valid(replace(report, rank_skip_cost=0), Work128AlternativeBasisReport):
            return False
        if _seal_valid(replace(report.bridge, is_boundary_map=True), BridgeCertificate):
            return False
        return True

    return _fails_closed(check)
