"""Work 132: scalar constraints, domains, and directional first jets.

The module implements the TV1 pilot over a named safe-real chart.  EML and
direct-five are compiled independently from one charged source term and meet
only at value/domain/directional-JVP semantics.  Constraint, elimination,
branch, dual-number, and representation-size controls remain separately
typed; none is promoted to carrier geometry or transcendental completeness.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
import math
from typing import Callable, Mapping

import sympy as sp

from . import alternative_binary_bases as direct
from . import eml_safe_compiler as eml


__all__ = [
    "WORK132_IDENTIFIER", "EXPECTED_CHILD_DIGESTS", "EXPECTED_REPORT_DIGEST",
    "ScalarKind", "GuardRelation", "RelationKind", "ScalarTerm", "DomainGuard",
    "RelationCell", "JetSquareCertificate", "CospanCertificate",
    "ReciprocalControl", "EliminationControl", "TangentControl",
    "BranchControl", "DualProbeCertificate", "SizeCertificate",
    "Work132ScalarJetReport", "scalar_variable", "scalar_constant",
    "scalar_apply", "build_named_pilot", "compile_eml", "compile_direct5",
    "build_relation_cells", "build_jet_square", "build_cospan_certificate",
    "build_reciprocal_control", "build_elimination_control",
    "build_tangent_control", "build_branch_control", "build_dual_probe",
    "build_size_certificate", "build_scalar_jet_report",
    "verify_scalar_jet_report", "self_check",
]


WORK132_IDENTIFIER = "Coh_poly/work132-scalar-jet-kernel/v1"

# Frozen after independent symbolic, finite, and upstream replay.
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "2d4979890f25031308fa744f534931451875ea6d72a91a88f88fd19ff14e9361",
    "282517edff647a5409209528fa45d6692d0bd3785951a8e3b1b419391fa8f707",
    "5567c04c95cf379d0cffbcedaa7e762cd3081a56f52acc7dfea8e86ee747febe",
    "480032fd1a28997a2a505017292ac3a144f44a048e80fb2d3396cbff16568acd",
    "a6cef924915cb8056d9e2a18d8bc1d51e9173a9fb85032caa97f86acd76bf718",
    "7333ab8be71edb5a2ae1fe000754a78de5a09a095407e82480f1f72a0e794a2b",
    "4414419c3d7356b465b3dd2a316921ce165812e14c1fb93091e462c93bba46c8",
    "fb315f84101460d23cb7ec87bcfdf434bba62f4d692e64b9d772239e3775c529",
    "04ab487a7322c8e710ac92ad3e1b0f5d027af5e9869fa86fc49d5dcc47ab9e13",
    "eeaf3a5bbdd6a95ed798013f53e5299937b49ecac3cf9949c8292f94ecbabd65",
    "5f0e495184ce165da5b4d1c7a0c2f1a0e2ac1d529a9137a1b66c0ded9d430bca",
    "61ca2ae737753f0edcbfcdc8fa8bec7fe75798092bf863fdcb041f40d775e78d",
    "63952f3b43d67e24d83e79e5f98f01b7af9145b19349fd428c33f8e4e4c7b363",
)
EXPECTED_REPORT_DIGEST = "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08"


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
        return ["enum", f"{type(value).__module__}.{type(value).__qualname__}",
                _typed(value.value)]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        TypeError, ValueError,
    ):
        return False


class ScalarKind(str, Enum):
    VARIABLE = "variable"
    CONSTANT = "charged-integer-constant"
    ADD = "add"
    MUL = "mul"
    EXP = "exp"
    LOG = "log"
    INV = "inverse"


class GuardRelation(str, Enum):
    POSITIVE = "positive"
    NONZERO = "nonzero"


class RelationKind(str, Enum):
    ADD = "add-relation"
    MUL = "mul-relation"
    EXP = "exp-relation"
    LOG = "log-relation"
    INV = "inverse-relation"


_ARITY = {
    ScalarKind.VARIABLE: 0,
    ScalarKind.CONSTANT: 0,
    ScalarKind.ADD: 2,
    ScalarKind.MUL: 2,
    ScalarKind.EXP: 1,
    ScalarKind.LOG: 1,
    ScalarKind.INV: 1,
}


@dataclass(frozen=True, slots=True)
class ScalarTerm:
    kind: ScalarKind
    name: str | None
    constant: int | None
    arguments: tuple["ScalarTerm", ...]


@dataclass(frozen=True, slots=True)
class DomainGuard:
    relation: GuardRelation
    expression: str


@dataclass(frozen=True, slots=True)
class RelationCell:
    kind: RelationKind
    inputs: tuple[str, ...]
    output: str
    equation: str
    guards: tuple[str, ...]
    local_substitution_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class JetSquareCertificate:
    identifier: str
    source_term: str
    chart: tuple[str, ...]
    source_value: str
    source_tangent: str
    eml_value: str
    eml_tangent: str
    direct5_value: str
    direct5_tangent: str
    eml_value_difference: str
    eml_tangent_difference: str
    direct5_value_difference: str
    direct5_tangent_difference: str
    source_domain: tuple[DomainGuard, ...]
    eml_simplified_domain: tuple[DomainGuard, ...]
    direct5_domain: tuple[DomainGuard, ...]
    eml_domain_exact: bool
    direct5_domain_exact: bool
    work127_square_digest: str
    eml_gate_count: int
    eml_hash_consed_roots: int
    direct5_gate_count: int
    universal_direction_symbols: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CospanCertificate:
    source: str
    eml_target: str
    direct5_target: str
    semantic_target: str
    value_domain_jvp_agree: bool
    target_syntax_arrow: None
    target_representation_arrow: None
    geometric_carrier: None
    digest: str


@dataclass(frozen=True, slots=True)
class ReciprocalControl:
    coefficient_system: str
    element: int
    nonzero: bool
    unit_relation_has_solution: bool
    witness_zero_divisor: int
    witness_product_modulus: int
    conclusion: str
    digest: str


@dataclass(frozen=True, slots=True)
class EliminationControl:
    relation: str
    groebner_basis: tuple[str, ...]
    eliminated_x_only_generators: tuple[str, ...]
    actual_projection_domain: str
    zariski_closure: str
    closure_adds_zero: bool
    conclusion: str
    digest: str


@dataclass(frozen=True, slots=True)
class TangentControl:
    basepoint: tuple[tuple[str, int], ...]
    direction: tuple[tuple[str, int], ...]
    left_term: str
    right_term: str
    sampled_values_equal: bool
    left_tangent: int
    right_tangent: int
    tangents_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BranchControl:
    log_zero_status: str
    log_negative_one_status: str
    principal_upper_limit: str
    principal_lower_limit: str
    principal_jump: str
    safe_real_crossing_admitted: bool
    global_log_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DualProbeCertificate:
    face_word_polynomial: str
    specialization: tuple[tuple[str, str], ...]
    constant_part: int
    epsilon_part: int
    frozen_scalar_specialization: int
    first_order_nonzero_over_z: bool
    characteristic_two_kills_probe: bool
    carrier_invariant_claimed: bool
    interpretation: str
    digest: str


@dataclass(frozen=True, slots=True)
class SizeCertificate:
    shared_source_tree_nodes: int
    shared_source_dag_nodes: int
    explicit_copy_cells: int
    pilot_macro_cells: int
    pilot_eml_gates: int
    pilot_direct5_gates: int
    multiplication_macro_cells: int
    multiplication_eml_gates: int
    reciprocal_macro_cells: int
    reciprocal_eml_gates: int
    lazy_macro_avoids_materialization: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work132ScalarJetReport:
    identifier: str
    source_operations: tuple[ScalarKind, ...]
    charged_constant_examples: tuple[tuple[int, int], ...]
    relation_cells: tuple[RelationCell, ...]
    square: JetSquareCertificate
    cospan: CospanCertificate
    reciprocal_control: ReciprocalControl
    elimination_control: EliminationControl
    tangent_control: TangentControl
    branch_control: BranchControl
    dual_probe: DualProbeCertificate
    size: SizeCertificate
    upstream_report_digests: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _valid_name(name: object) -> bool:
    return (
        type(name) is str and bool(name)
        and (name[0].isalpha() or name[0] == "_")
        and all(character.isalnum() or character == "_" for character in name)
    )


def scalar_variable(name: str) -> ScalarTerm:
    if not _valid_name(name):
        raise ValueError("invalid scalar variable")
    return ScalarTerm(ScalarKind.VARIABLE, name, None, ())


def scalar_constant(value: int) -> ScalarTerm:
    if type(value) is not int:
        raise TypeError("charged constants are exact integers")
    return ScalarTerm(ScalarKind.CONSTANT, None, value, ())


def scalar_apply(kind: ScalarKind, *arguments: ScalarTerm) -> ScalarTerm:
    if type(kind) is not ScalarKind or kind in (
        ScalarKind.VARIABLE, ScalarKind.CONSTANT,
    ):
        raise ValueError("expected a scalar operation")
    if len(arguments) != _ARITY[kind] or not all(_term_valid(arg) for arg in arguments):
        raise TypeError("invalid scalar application")
    return ScalarTerm(kind, None, None, arguments)


def _term_valid(term: object) -> bool:
    if type(term) is not ScalarTerm or type(term.kind) is not ScalarKind:
        return False
    if type(term.arguments) is not tuple or len(term.arguments) != _ARITY[term.kind]:
        return False
    if term.kind is ScalarKind.VARIABLE:
        return _valid_name(term.name) and term.constant is None
    if term.kind is ScalarKind.CONSTANT:
        return term.name is None and type(term.constant) is int
    return (
        term.name is None and term.constant is None
        and all(_term_valid(argument) for argument in term.arguments)
    )


def _render(term: ScalarTerm) -> str:
    if term.kind is ScalarKind.VARIABLE:
        assert term.name is not None
        return term.name
    if term.kind is ScalarKind.CONSTANT:
        return str(term.constant)
    values = tuple(_render(argument) for argument in term.arguments)
    if term.kind is ScalarKind.ADD:
        return f"({values[0]}+{values[1]})"
    if term.kind is ScalarKind.MUL:
        return f"({values[0]}*{values[1]})"
    if term.kind is ScalarKind.EXP:
        return f"exp({values[0]})"
    if term.kind is ScalarKind.LOG:
        return f"log({values[0]})"
    if term.kind is ScalarKind.INV:
        return f"inv({values[0]})"
    raise AssertionError("unreachable scalar kind")


def _source_integer(value: int) -> eml.SourceTerm:
    one = eml.source_one()
    zero = eml.source_apply(
        eml.SourceKind.ADD, one,
        eml.source_apply(eml.SourceKind.NEG, one),
    )
    if value == 0:
        return zero
    magnitude = abs(value)
    result = one
    for _ in range(magnitude - 1):
        result = eml.source_apply(eml.SourceKind.ADD, result, one)
    return result if value > 0 else eml.source_apply(eml.SourceKind.NEG, result)


def _to_work127(term: ScalarTerm) -> eml.SourceTerm:
    if not _term_valid(term):
        raise TypeError("invalid scalar term")
    if term.kind is ScalarKind.VARIABLE:
        assert term.name is not None
        return eml.source_variable(term.name)
    if term.kind is ScalarKind.CONSTANT:
        assert term.constant is not None
        return _source_integer(term.constant)
    arguments = tuple(_to_work127(argument) for argument in term.arguments)
    source_kind = {
        ScalarKind.ADD: eml.SourceKind.ADD,
        ScalarKind.MUL: eml.SourceKind.MUL,
        ScalarKind.EXP: eml.SourceKind.EXP,
        ScalarKind.LOG: eml.SourceKind.LOG,
        ScalarKind.INV: eml.SourceKind.INV,
    }[term.kind]
    return eml.source_apply(source_kind, *arguments)


def compile_eml(term: ScalarTerm) -> eml.EmlTerm:
    return eml.compile_source_direct(_to_work127(term))


def _direct_one() -> direct.TypedTerm:
    return direct.term_constant(direct.BasisId.DIRECT5, direct.ConstantId.DIRECT_ONE)


def _direct_zero() -> direct.TypedTerm:
    one = _direct_one()
    return direct.term_apply(direct.PrimitiveId.DIRECT_SUB, one, one)


def _direct_integer(value: int) -> direct.TypedTerm:
    one = _direct_one()
    zero = _direct_zero()
    if value == 0:
        return zero
    magnitude = abs(value)
    result = one
    for _ in range(magnitude - 1):
        result = direct.term_apply(
            direct.PrimitiveId.DIRECT_SUB, result,
            direct.term_apply(direct.PrimitiveId.DIRECT_SUB, zero, one),
        )
    if value < 0:
        return direct.term_apply(direct.PrimitiveId.DIRECT_SUB, zero, result)
    return result


def compile_direct5(term: ScalarTerm) -> direct.TypedTerm:
    if not _term_valid(term):
        raise TypeError("invalid scalar term")
    if term.kind is ScalarKind.VARIABLE:
        assert term.name is not None
        return direct.term_variable(direct.BasisId.DIRECT5, direct.SortId.REAL, term.name)
    if term.kind is ScalarKind.CONSTANT:
        assert term.constant is not None
        return _direct_integer(term.constant)
    args = tuple(compile_direct5(argument) for argument in term.arguments)
    zero = _direct_zero()
    if term.kind is ScalarKind.ADD:
        return direct.term_apply(
            direct.PrimitiveId.DIRECT_SUB, args[0],
            direct.term_apply(direct.PrimitiveId.DIRECT_SUB, zero, args[1]),
        )
    if term.kind is ScalarKind.MUL:
        return direct.term_apply(direct.PrimitiveId.DIRECT_MUL, args[0], args[1])
    if term.kind is ScalarKind.EXP:
        return direct.term_apply(direct.PrimitiveId.DIRECT_EXP_ACC, zero, args[0])
    if term.kind is ScalarKind.LOG:
        return direct.term_apply(direct.PrimitiveId.DIRECT_LOG_ACC, zero, args[0])
    if term.kind is ScalarKind.INV:
        return direct.term_apply(direct.PrimitiveId.DIRECT_DIV, _direct_one(), args[0])
    raise AssertionError("unreachable scalar compiler branch")


def build_named_pilot() -> ScalarTerm:
    x = scalar_variable("x")
    y = scalar_variable("y")
    return scalar_apply(
        ScalarKind.EXP,
        scalar_apply(ScalarKind.ADD, scalar_apply(ScalarKind.LOG, x), y),
    )


def _canonical(expression: sp.Expr) -> str:
    return sp.sstr(sp.factor(sp.simplify(expression)))


def _jet_source(
    term: ScalarTerm,
    values: Mapping[str, sp.Expr],
    tangents: Mapping[str, sp.Expr],
) -> tuple[sp.Expr, sp.Expr]:
    if term.kind is ScalarKind.VARIABLE:
        assert term.name is not None
        return values[term.name], tangents[term.name]
    if term.kind is ScalarKind.CONSTANT:
        assert term.constant is not None
        return sp.Integer(term.constant), sp.Integer(0)
    children = tuple(_jet_source(arg, values, tangents) for arg in term.arguments)
    if term.kind is ScalarKind.ADD:
        return children[0][0] + children[1][0], children[0][1] + children[1][1]
    if term.kind is ScalarKind.MUL:
        return (
            children[0][0] * children[1][0],
            children[0][1] * children[1][0] + children[0][0] * children[1][1],
        )
    if term.kind is ScalarKind.EXP:
        return sp.exp(children[0][0]), sp.exp(children[0][0]) * children[0][1]
    if term.kind is ScalarKind.LOG:
        return sp.log(children[0][0]), children[0][1] / children[0][0]
    if term.kind is ScalarKind.INV:
        return 1 / children[0][0], -children[0][1] / children[0][0] ** 2
    raise AssertionError("unreachable source jet branch")


def _jet_eml(
    term: eml.EmlTerm,
    values: Mapping[str, sp.Expr],
    tangents: Mapping[str, sp.Expr],
) -> tuple[sp.Expr, sp.Expr]:
    memo: dict[int, tuple[sp.Expr, sp.Expr]] = {}

    def visit(node: eml.EmlTerm) -> tuple[sp.Expr, sp.Expr]:
        identity = id(node)
        if identity in memo:
            return memo[identity]
        if type(node) is eml.EmlOne:
            result = (sp.Integer(1), sp.Integer(0))
        elif type(node) is eml.EmlVariable:
            result = (values[node.name], tangents[node.name])
        elif type(node) is eml.EmlNode:
            left = visit(node.left)
            right = visit(node.right)
            result = (
                sp.exp(left[0]) - sp.log(right[0]),
                sp.exp(left[0]) * left[1] - right[1] / right[0],
            )
        else:
            raise TypeError("invalid EML term")
        memo[identity] = result
        return result

    return visit(term)


def _jet_direct(
    term: direct.TypedTerm,
    values: Mapping[str, sp.Expr],
    tangents: Mapping[str, sp.Expr],
) -> tuple[sp.Expr, sp.Expr]:
    if term.primitive is None:
        if term.variable_name is not None:
            return values[term.variable_name], tangents[term.variable_name]
        return sp.Integer(1), sp.Integer(0)
    left = _jet_direct(term.arguments[0], values, tangents)
    right = _jet_direct(term.arguments[1], values, tangents)
    if term.primitive is direct.PrimitiveId.DIRECT_SUB:
        return left[0] - right[0], left[1] - right[1]
    if term.primitive is direct.PrimitiveId.DIRECT_MUL:
        return left[0] * right[0], left[1] * right[0] + left[0] * right[1]
    if term.primitive is direct.PrimitiveId.DIRECT_DIV:
        return (
            left[0] / right[0],
            (left[1] * right[0] - left[0] * right[1]) / right[0] ** 2,
        )
    if term.primitive is direct.PrimitiveId.DIRECT_EXP_ACC:
        return left[0] + sp.exp(right[0]), left[1] + sp.exp(right[0]) * right[1]
    if term.primitive is direct.PrimitiveId.DIRECT_LOG_ACC:
        return left[0] + sp.log(right[0]), left[1] + right[1] / right[0]
    raise ValueError("unknown direct-five primitive")


def _source_guards(term: ScalarTerm) -> tuple[DomainGuard, ...]:
    generic = {
        name: sp.Symbol(name, real=True)
        for name in ("x", "y", "z", "u", "v")
    }
    zero_tangent = {name: sp.Integer(0) for name in generic}
    rows: list[DomainGuard] = []

    def visit(node: ScalarTerm) -> None:
        for argument in node.arguments:
            visit(argument)
        if node.kind in (ScalarKind.LOG, ScalarKind.INV):
            value, _ = _jet_source(node.arguments[0], generic, zero_tangent)
            rows.append(DomainGuard(
                GuardRelation.POSITIVE if node.kind is ScalarKind.LOG
                else GuardRelation.NONZERO,
                _canonical(value),
            ))

    visit(term)
    return tuple(dict.fromkeys(rows))


def _direct_guards(term: direct.TypedTerm) -> tuple[DomainGuard, ...]:
    generic = {
        name: sp.Symbol(name, real=True)
        for name in ("x", "y", "z", "u", "v")
    }
    zero_tangent = {name: sp.Integer(0) for name in generic}
    rows: list[DomainGuard] = []

    def visit(node: direct.TypedTerm) -> None:
        if node.primitive is None:
            return
        visit(node.arguments[0])
        visit(node.arguments[1])
        if node.primitive in (
            direct.PrimitiveId.DIRECT_DIV,
            direct.PrimitiveId.DIRECT_LOG_ACC,
        ):
            value, _ = _jet_direct(node.arguments[1], generic, zero_tangent)
            rows.append(DomainGuard(
                GuardRelation.NONZERO
                if node.primitive is direct.PrimitiveId.DIRECT_DIV
                else GuardRelation.POSITIVE,
                _canonical(value),
            ))

    visit(term)
    return tuple(dict.fromkeys(rows))


@lru_cache(maxsize=1)
def build_relation_cells() -> tuple[RelationCell, ...]:
    rows = (
        (RelationKind.ADD, ("x", "y"), "z", "z-x-y", (), True),
        (RelationKind.MUL, ("x", "y"), "z", "z-x*y", (), True),
        (RelationKind.EXP, ("x",), "z", "z-exp(x)", (), True),
        (RelationKind.LOG, ("x",), "z", "z-log(x)", ("x>0",), True),
        (RelationKind.INV, ("x",), "z", "x*z-1", ("x!=0",), True),
    )
    return tuple(_seal(RelationCell(*row, "")) for row in rows)


@lru_cache(maxsize=1)
def build_jet_square() -> JetSquareCertificate:
    term = build_named_pilot()
    work127 = eml.compile_with_certificate(_to_work127(term))
    eml_term = compile_eml(term)
    direct_term = compile_direct5(term)
    x = sp.Symbol("x", positive=True)
    y = sp.Symbol("y", real=True)
    dx = sp.Symbol("dx", real=True)
    dy = sp.Symbol("dy", real=True)
    values = {"x": x, "y": y}
    tangents = {"x": dx, "y": dy}
    source_value, source_tangent = _jet_source(term, values, tangents)
    eml_value, eml_tangent = _jet_eml(eml_term, values, tangents)
    direct_value, direct_tangent = _jet_direct(direct_term, values, tangents)
    source_domain = _source_guards(term)
    direct_domain = _direct_guards(direct_term)
    direct_cost = direct.compute_pareto_cost(
        direct_term, guard_atoms=len(direct_domain), diagram_cost=(0, 0, 0, 0),
    )
    square = work127.evaluator_square
    return _seal(JetSquareCertificate(
        WORK132_IDENTIFIER + "/pilot-square",
        _render(term), ("x>0", "x,y,dx,dy real"),
        _canonical(source_value), _canonical(source_tangent),
        _canonical(eml_value), _canonical(eml_tangent),
        _canonical(direct_value), _canonical(direct_tangent),
        _canonical(eml_value - source_value),
        _canonical(eml_tangent - source_tangent),
        _canonical(direct_value - source_value),
        _canonical(direct_tangent - source_tangent),
        source_domain, source_domain, direct_domain,
        square.domains_exactly_equal,
        direct_domain == source_domain,
        square.digest,
        work127.cost.eml_gates,
        work127.cost.hash_consed_eml_roots,
        direct_cost.binary_gates,
        ("dx", "dy"),
        "",
    ))


@lru_cache(maxsize=1)
def build_cospan_certificate() -> CospanCertificate:
    square = build_jet_square()
    return _seal(CospanCertificate(
        "source.scalar-safe-real", "target.EML", "target.direct5",
        "semantic.safe-real-value-domain-directional-JVP",
        all((
            square.eml_domain_exact, square.direct5_domain_exact,
            square.eml_value_difference == "0",
            square.eml_tangent_difference == "0",
            square.direct5_value_difference == "0",
            square.direct5_tangent_difference == "0",
        )),
        None, None, None, "",
    ))


@lru_cache(maxsize=1)
def build_reciprocal_control() -> ReciprocalControl:
    modulus = 6
    element = 2
    solutions = tuple(value for value in range(modulus)
                      if element * value % modulus == 1)
    return _seal(ReciprocalControl(
        "Z/6Z", element, element % modulus != 0, bool(solutions), 3,
        element * 3 % modulus,
        "nonzero is not the unit/existence domain over a general ring",
        "",
    ))


@lru_cache(maxsize=1)
def build_elimination_control() -> EliminationControl:
    x, internal = sp.symbols("x internal")
    basis = sp.groebner([x * internal - 1], internal, x, order="lex")
    basis_rows = tuple(str(poly.as_expr()) for poly in basis.polys)
    x_only = tuple(str(poly.as_expr()) for poly in basis.polys
                   if not poly.as_expr().has(internal))
    return _seal(EliminationControl(
        "x*internal-1=0", basis_rows, x_only, "x!=0", "all affine x",
        x_only == (),
        "elimination gives the closure; the constructible domain must remain typed",
        "",
    ))


@lru_cache(maxsize=1)
def build_tangent_control() -> TangentControl:
    return _seal(TangentControl(
        (("x", 0),), (("dx", 1),), "x", "0", True, 1, 0, False, "",
    ))


@lru_cache(maxsize=1)
def build_branch_control() -> BranchControl:
    log_term = compile_eml(scalar_apply(ScalarKind.LOG, scalar_variable("x")))
    zero_status = eml.evaluate_eml(log_term, {"x": 0}).status.value
    negative_status = eml.evaluate_eml(log_term, {"x": -1}).status.value
    return _seal(BranchControl(
        zero_status, negative_status, "+pi*i", "-pi*i", "2*pi*i",
        False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class _Dual:
    constant: int
    epsilon: int

    def __add__(self, other: "_Dual") -> "_Dual":
        return _Dual(self.constant + other.constant, self.epsilon + other.epsilon)

    def __neg__(self) -> "_Dual":
        return _Dual(-self.constant, -self.epsilon)

    def __sub__(self, other: "_Dual") -> "_Dual":
        return self + (-other)

    def __mul__(self, other: "_Dual") -> "_Dual":
        return _Dual(
            self.constant * other.constant,
            self.constant * other.epsilon + self.epsilon * other.constant,
        )

    def scale(self, coefficient: int) -> "_Dual":
        return _Dual(coefficient * self.constant, coefficient * self.epsilon)


@lru_cache(maxsize=1)
def build_dual_probe() -> DualProbeCertificate:
    z = _Dual(0, 1)
    one = _Dual(1, 0)
    value = (z * z * z).scale(4) - (z * one * one).scale(2) - (z * z * one).scale(2)
    return _seal(DualProbeCertificate(
        "4*z^3-2*z*o^2-2*z^2*o",
        (("z", "epsilon"), ("o", "1"), ("epsilon^2", "0")),
        value.constant, value.epsilon, 0, value.epsilon != 0,
        value.epsilon % 2 == 0, False,
        "deformation/conormal diagnostic, not a frozen-carrier invariant",
        "",
    ))


def _tree_nodes(term: ScalarTerm) -> int:
    return 1 + sum(_tree_nodes(argument) for argument in term.arguments)


def _dag_nodes(term: ScalarTerm) -> int:
    seen: set[int] = set()

    def visit(node: ScalarTerm) -> None:
        if id(node) in seen:
            return
        seen.add(id(node))
        for argument in node.arguments:
            visit(argument)

    visit(term)
    return len(seen)


@lru_cache(maxsize=1)
def build_size_certificate() -> SizeCertificate:
    x = scalar_variable("x")
    y = scalar_variable("y")
    shared = scalar_apply(ScalarKind.ADD, scalar_apply(ScalarKind.LOG, x), y)
    shared_square = ScalarTerm(ScalarKind.MUL, None, None, (shared, shared))
    square = build_jet_square()
    wx = eml.source_variable("x")
    wy = eml.source_variable("y")
    multiplication = eml.compile_with_certificate(
        eml.source_apply(eml.SourceKind.MUL, wx, wy)
    )
    reciprocal = eml.compile_with_certificate(
        eml.source_apply(eml.SourceKind.INV, wx)
    )
    return _seal(SizeCertificate(
        _tree_nodes(shared_square), _dag_nodes(shared_square), 1,
        1, square.eml_gate_count, square.direct5_gate_count,
        1, multiplication.cost.eml_gates,
        1, reciprocal.cost.eml_gates,
        True, "",
    ))


def _relation_valid(row: RelationCell) -> bool:
    return (
        _seal_valid(row, RelationCell)
        and type(row.kind) is RelationKind
        and type(row.inputs) is tuple and bool(row.inputs)
        and type(row.output) is str and bool(row.output)
        and type(row.equation) is str and bool(row.equation)
        and type(row.guards) is tuple
        and row.local_substitution_zero is True
    )


@lru_cache(maxsize=1)
def build_scalar_jet_report() -> Work132ScalarJetReport:
    result = _seal(Work132ScalarJetReport(
        WORK132_IDENTIFIER,
        tuple(ScalarKind),
        ((-2, 2), (-1, 1), (0, 2), (1, 1), (2, 2)),
        build_relation_cells(), build_jet_square(), build_cospan_certificate(),
        build_reciprocal_control(), build_elimination_control(),
        build_tangent_control(), build_branch_control(), build_dual_probe(),
        build_size_certificate(),
        (eml.EXPECTED_REPORT_DIGEST, direct.EXPECTED_REPORT_DIGEST),
        (
            "no transcendental identity decision procedure",
            "no complex branch or monodromy semantics",
            "no full multivariate jet",
            "no EML-to-direct5 target syntax arrow",
            "no carrier realization or geometric cost",
            "no elimination-domain identification",
        ),
        "",
    ))
    return result


def verify_scalar_jet_report(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        type(report) is Work132ScalarJetReport
        and _seal_valid(report, Work132ScalarJetReport)
        and report == build_scalar_jet_report()
        and report.identifier == WORK132_IDENTIFIER
        and report.source_operations == tuple(ScalarKind)
        and all(_relation_valid(row) for row in report.relation_cells)
        and len(report.relation_cells) == 5
        and _seal_valid(report.square, JetSquareCertificate)
        and report.square.eml_value_difference == "0"
        and report.square.eml_tangent_difference == "0"
        and report.square.direct5_value_difference == "0"
        and report.square.direct5_tangent_difference == "0"
        and report.square.eml_domain_exact is True
        and report.square.direct5_domain_exact is True
        and _seal_valid(report.cospan, CospanCertificate)
        and report.cospan.value_domain_jvp_agree is True
        and report.cospan.target_syntax_arrow is None
        and report.cospan.target_representation_arrow is None
        and report.cospan.geometric_carrier is None
        and _seal_valid(report.reciprocal_control, ReciprocalControl)
        and report.reciprocal_control.nonzero is True
        and report.reciprocal_control.unit_relation_has_solution is False
        and _seal_valid(report.elimination_control, EliminationControl)
        and report.elimination_control.eliminated_x_only_generators == ()
        and report.elimination_control.closure_adds_zero is True
        and _seal_valid(report.tangent_control, TangentControl)
        and report.tangent_control.sampled_values_equal is True
        and report.tangent_control.tangents_equal is False
        and _seal_valid(report.branch_control, BranchControl)
        and report.branch_control.log_zero_status == "domain-undefined"
        and report.branch_control.log_negative_one_status == "domain-undefined"
        and report.branch_control.safe_real_crossing_admitted is False
        and report.branch_control.global_log_claimed is False
        and _seal_valid(report.dual_probe, DualProbeCertificate)
        and report.dual_probe.constant_part == 0
        and report.dual_probe.epsilon_part == -2
        and report.dual_probe.first_order_nonzero_over_z is True
        and report.dual_probe.carrier_invariant_claimed is False
        and _seal_valid(report.size, SizeCertificate)
        and report.size.shared_source_tree_nodes > report.size.shared_source_dag_nodes
        and report.size.pilot_macro_cells == 1
        and report.size.multiplication_eml_gates == 361
        and report.size.reciprocal_eml_gates == 2296
        and report.upstream_report_digests
            == (eml.EXPECTED_REPORT_DIGEST, direct.EXPECTED_REPORT_DIGEST)
        and eml.self_check() and direct.self_check()
        and (
            not enforce_release_digest
            or (
                EXPECTED_CHILD_DIGESTS == (
                    *(row.digest for row in report.relation_cells),
                    report.square.digest, report.cospan.digest,
                    report.reciprocal_control.digest,
                    report.elimination_control.digest,
                    report.tangent_control.digest,
                    report.branch_control.digest,
                    report.dual_probe.digest, report.size.digest,
                )
                and report.digest == EXPECTED_REPORT_DIGEST
            )
        )
    ))


def self_check() -> bool:
    return verify_scalar_jet_report(build_scalar_jet_report())
