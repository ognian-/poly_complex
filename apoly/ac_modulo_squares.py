"""Boundary-first square atlas for the Work-92 AC-modulo presentation.

Work 92 supplies raw ``R``, ``E`` and ``S`` edges and proof-producing endpoint
joins.  It deliberately supplies no coherence cells.  This module keeps that
type boundary literal: critical branchings and closed path boundaries are
constructed independently of :class:`CoherenceFiller` records.

The four forward equation schemas are not terminating.  Consequently the
finite raw-generator overlap cuts below are never advertised as a complete
critical basis for arbitrary ``E^top ; R ; E^top`` prefixes, and the internal
equation boundaries are not called a coherent extension ``S(E)``.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
import itertools
import math
from pathlib import Path

import sympy as sp

from . import ac_equation_proofs as pac
from . import ac_rewrite as raw
from . import coherence_modulo as work72


FROZEN_WORK92_SOURCE_SHA256 = (
    "adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1"
)
FROZEN_WORK72_SOURCE_SHA256 = (
    "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5"
)


def _digest(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _module_digest(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("a frozen module needs a source file")
    return hashlib.sha256(Path(source).read_bytes()).hexdigest()


def _term_variables(term: raw.Term) -> frozenset[str]:
    if isinstance(term, raw.Var):
        return frozenset((term.name,))
    if isinstance(term, (raw.Zero, raw.One)):
        return frozenset()
    return _term_variables(term.left) | _term_variables(term.right)


def _rename(term: raw.Term, prefix: str) -> raw.Term:
    return pac.raw_substitute(
        term, {name: raw.Var(prefix + name) for name in _term_variables(term)}
    )


def _restricted(
    unifier: pac.FirstOrderUnifier,
    prefix: str,
    variables: tuple[str, ...],
) -> pac.RawSubstitution:
    mapping = unifier.substitution.mapping
    return pac.RawSubstitution.from_mapping({
        name: mapping.get(prefix + name, raw.Var(prefix + name))
        for name in variables
    })


class BoundaryFamily(str, Enum):
    STRICT_S = "strict-S-critical"
    MIXED_S_E = "mixed-S/E-critical"
    INTERNAL_E = "internal-E-critical"
    PEIFFER = "Peiffer/interchange"
    EQUATION_ACTION = "E-semidirect-Gamma"
    WORK72 = "Work72-bounded-rewrite/equation"


class CompletenessDisposition(str, Enum):
    EXACT_LITERAL_GENERATOR_CUT = "exact-literal-generator-cut"
    EXACT_SIBLING_SCHEMA = "exact-symbolic-sibling-schema"
    EXACT_BOUNDED_FIXTURE = "exact-bounded-fixture"
    NOT_ESTABLISHED = "not-established"


class FillDisposition(str, Enum):
    ADJOINED_BOUNDED = "adjoined-bounded-filler"
    UNFILLED = "typed-boundary-unfilled"
    PREREQUISITE_UNAVAILABLE = "prerequisite-unavailable"


class SiblingConstructor(str, Enum):
    ADD = "ADD"
    MUL = "MUL"


class PeifferResidualKind(str, Enum):
    OUTER_CONTEXT = "arbitrary-outer-context-whiskering"
    ETOP_CONJUGATION = "Etop-conjugated-Peiffer"
    RESOURCE_NATURALITY = "resource-management/naturality"


@dataclass(frozen=True, slots=True)
class StoredOrbit:
    """An orbit record retained before any quotient is taken."""

    identifier: str
    raw_members: tuple[str, ...]
    action: str
    stabilizer_words: tuple[str, ...]
    quotient_taken: bool

    def verifies(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and type(self.raw_members) is tuple and bool(self.raw_members)
            and len(set(self.raw_members)) == len(self.raw_members)
            and type(self.action) is str and bool(self.action)
            and type(self.stabilizer_words) is tuple
            and bool(self.stabilizer_words)
            and self.stabilizer_words[0] == "identity"
            and self.quotient_taken is False
        )


@dataclass(frozen=True, slots=True)
class CriticalSquareBoundary:
    """A strict or mixed critical peak closed by two normalization routes."""

    identifier: str
    family: BoundaryFamily
    index: int
    branching_digest: str
    source: raw.Term
    left_corner: raw.Term
    right_corner: raw.Term
    target: raw.Term
    left_initial_kind: str
    right_initial_kind: str
    left_initial_digest: str
    right_initial_digest: str
    left_completion: pac.RawNormalizationCertificate
    right_completion: pac.RawNormalizationCertificate
    orbit: StoredOrbit
    filler: None
    boundary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-critical-square-boundary-v1", self.identifier,
            self.family.value, self.index, self.branching_digest,
            raw.term_key(self.source), raw.term_key(self.left_corner),
            raw.term_key(self.right_corner), raw.term_key(self.target),
            self.left_initial_kind, self.right_initial_kind,
            self.left_initial_digest, self.right_initial_digest,
            self.left_completion.normalization_digest,
            self.right_completion.normalization_digest,
            self.orbit, self.filler,
        )

    def verifies(self) -> bool:
        if (
            type(self.index) is not int or self.index < 0
            or self.family not in (BoundaryFamily.STRICT_S, BoundaryFamily.MIXED_S_E)
            or not self.left_completion.verifies()
            or not self.right_completion.verifies()
            or not self.orbit.verifies()
            or self.filler is not None
            or self.boundary_digest != _digest(self.canonical_payload)
        ):
            return False
        expected = (
            strict_square_boundaries()[self.index]
            if self.family is BoundaryFamily.STRICT_S
            else mixed_square_boundaries()[self.index]
        )
        return self == expected


def _critical_boundary(
    family: BoundaryFamily,
    index: int,
) -> CriticalSquareBoundary:
    if family is BoundaryFamily.STRICT_S:
        branching = pac.raw_strict_branchings()[index]
        left_kind = right_kind = "S"
        left_digest = branching.outer_branch.step_digest
        right_digest = branching.inner_branch.step_digest
        left_corner = branching.outer_branch.target
        right_corner = branching.inner_branch.target
    elif family is BoundaryFamily.MIXED_S_E:
        branching = pac.raw_mixed_branchings()[index]
        left_kind, right_kind = "S", "E-forward"
        left_digest = branching.s_branch.step_digest
        right_digest = branching.e_branch.step_digest
        left_corner = branching.s_branch.target
        right_corner = branching.e_branch.target
    else:
        raise TypeError("critical boundaries are strict or mixed")
    left = pac.normalize_raw(left_corner)
    right = pac.normalize_raw(right_corner)
    if left.normal_form != right.normal_form:
        raise ArithmeticError("critical branches do not have one checked endpoint join")
    raw_member = branching.branching_digest
    orbit = StoredOrbit(
        f"prequotient.{family.value}.{index}", (raw_member,),
        "identity on the literal indexed raw occurrence", ("identity",), False,
    )
    provisional = CriticalSquareBoundary(
        f"{family.value}.{index}", family, index, raw_member,
        branching.source, left_corner, right_corner, left.normal_form,
        left_kind, right_kind, left_digest, right_digest,
        left, right, orbit, None, "",
    )
    return CriticalSquareBoundary(
        provisional.identifier, provisional.family, provisional.index,
        provisional.branching_digest, provisional.source,
        provisional.left_corner, provisional.right_corner, provisional.target,
        provisional.left_initial_kind, provisional.right_initial_kind,
        provisional.left_initial_digest, provisional.right_initial_digest,
        provisional.left_completion, provisional.right_completion,
        provisional.orbit, provisional.filler,
        _digest(provisional.canonical_payload),
    )


@lru_cache(maxsize=1)
def strict_square_boundaries() -> tuple[CriticalSquareBoundary, ...]:
    return tuple(
        _critical_boundary(BoundaryFamily.STRICT_S, index)
        for index in range(len(pac.raw_strict_branchings()))
    )


@lru_cache(maxsize=1)
def mixed_square_boundaries() -> tuple[CriticalSquareBoundary, ...]:
    return tuple(
        _critical_boundary(BoundaryFamily.MIXED_S_E, index)
        for index in range(len(pac.raw_mixed_branchings()))
    )


@dataclass(frozen=True, slots=True)
class EquationCriticalBoundary:
    """One forward-E/forward-E overlap in the literal generator cut."""

    index: int
    outer_generator: pac.EquationGenerator
    inner_generator: pac.EquationGenerator
    address: pac.OccurrenceAddress
    unifier: pac.FirstOrderUnifier
    source: raw.Term
    outer_branch: pac.RawEStep
    inner_branch: pac.RawEStep
    outer_completion: pac.ETopPath
    inner_completion: pac.ETopPath
    target: raw.Term
    orbit: StoredOrbit
    filler: None
    boundary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-internal-E-boundary-v1", self.index,
            self.outer_generator.value, self.inner_generator.value,
            self.address, self.unifier.unifier_digest,
            raw.term_key(self.source), self.outer_branch.step_digest,
            self.inner_branch.step_digest, self.outer_completion.path_digest,
            self.inner_completion.path_digest, raw.term_key(self.target),
            self.orbit, self.filler,
        )

    def verifies(self) -> bool:
        return (
            type(self.index) is int and self.index >= 0
            and self.unifier.verifies()
            and self.outer_branch.verifies() and self.inner_branch.verifies()
            and self.outer_completion.verifies()
            and self.inner_completion.verifies()
            and self.outer_branch.source == self.source == self.inner_branch.source
            and self.outer_completion.source == self.outer_branch.target
            and self.inner_completion.source == self.inner_branch.target
            and self.outer_completion.target == self.target
            and self.inner_completion.target == self.target
            and self.orbit.verifies() and self.filler is None
            and self.boundary_digest == _digest(self.canonical_payload)
            and self == equation_critical_boundaries()[self.index]
        )


def _equation_critical_candidates() -> tuple[tuple[int, int, pac.OccurrenceAddress, pac.FirstOrderUnifier], ...]:
    result = []
    for outer_index, outer in enumerate(pac.E_SCHEMAS):
        outer_lhs = _rename(outer.lhs, f"ee_o{outer_index}_")
        for inner_index, inner in enumerate(pac.E_SCHEMAS):
            inner_lhs = _rename(inner.lhs, f"ee_i{inner_index}_")
            for address in pac.nonvariable_addresses(outer_lhs):
                unifier = pac.first_order_unifier(
                    pac.subterm_at(outer_lhs, address), inner_lhs
                )
                if unifier is not None:
                    result.append((outer_index, inner_index, address, unifier))
    return tuple(result)


def _equation_critical_boundary(
    index: int,
    row: tuple[int, int, pac.OccurrenceAddress, pac.FirstOrderUnifier],
) -> EquationCriticalBoundary:
    outer_index, inner_index, address, unifier = row
    outer, inner = pac.E_SCHEMAS[outer_index], pac.E_SCHEMAS[inner_index]
    outer_substitution = _restricted(unifier, f"ee_o{outer_index}_", outer.variables)
    inner_substitution = _restricted(unifier, f"ee_i{inner_index}_", inner.variables)
    source = outer_substitution.apply(outer.lhs)
    outer_branch = pac.raw_e_step(
        outer, pac.EquationDirection.FORWARD, outer_substitution
    )
    inner_branch = pac.raw_e_step(
        inner, pac.EquationDirection.FORWARD, inner_substitution,
        pac.context_at(source, address),
    )
    target = raw.ac_normalize(source)
    outer_completion = pac.compile_equality(outer_branch.target, target)
    inner_completion = pac.compile_equality(inner_branch.target, target)
    member = _digest((
        outer_branch.step_digest, inner_branch.step_digest,
        unifier.unifier_digest, address,
    ))
    orbit = StoredOrbit(
        f"prequotient.internal-E.{index}", (member,),
        "identity on the literal indexed forward-E occurrence",
        ("identity",), False,
    )
    provisional = EquationCriticalBoundary(
        index, outer.generator, inner.generator, address, unifier, source,
        outer_branch, inner_branch, outer_completion, inner_completion,
        target, orbit, None, "",
    )
    return EquationCriticalBoundary(
        provisional.index, provisional.outer_generator,
        provisional.inner_generator, provisional.address,
        provisional.unifier, provisional.source, provisional.outer_branch,
        provisional.inner_branch, provisional.outer_completion,
        provisional.inner_completion, provisional.target, provisional.orbit,
        provisional.filler, _digest(provisional.canonical_payload),
    )


@lru_cache(maxsize=1)
def equation_critical_boundaries() -> tuple[EquationCriticalBoundary, ...]:
    return tuple(
        _equation_critical_boundary(index, row)
        for index, row in enumerate(_equation_critical_candidates())
    )


@dataclass(frozen=True, slots=True)
class PeifferBoundary:
    """Universal sibling-occurrence interchange for two primary schemas."""

    index: int
    constructor: SiblingConstructor
    left_rule: pac.PrimaryRule
    right_rule: pac.PrimaryRule
    source: raw.Term
    left_then_right: pac.HorizontalSPath
    right_then_left: pac.HorizontalSPath
    target: raw.Term
    symbolic_context: str
    filler: None
    boundary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-symbolic-Peiffer-boundary-v2", self.index,
            self.constructor.value, self.left_rule.value, self.right_rule.value,
            raw.term_key(self.source), self.left_then_right.path_digest,
            self.right_then_left.path_digest, raw.term_key(self.target),
            self.symbolic_context, self.filler,
        )

    def verifies(self) -> bool:
        return (
            self.left_then_right.verifies() and self.right_then_left.verifies()
            and self.left_then_right.source == self.source
            and self.right_then_left.source == self.source
            and self.left_then_right.target == self.target
            and self.right_then_left.target == self.target
            and len(self.left_then_right.steps) == 2
            and len(self.right_then_left.steps) == 2
            and self.symbolic_context == (
                "two arbitrary primary instances in the left and right children "
                f"of one {self.constructor.value} context"
            )
            and self.filler is None
            and self.boundary_digest == _digest(self.canonical_payload)
            and self == peiffer_boundaries()[self.index]
        )


def _generic_substitution(
    schema: pac.RawRuleSchema,
    constructor: SiblingConstructor,
    side: str,
) -> pac.RawSubstitution:
    return pac.RawSubstitution.from_mapping({
        name: raw.Var(
            f"peiffer_{constructor.value.lower()}_{side}_{schema.rule.value}_{name}"
        )
        for name in schema.variables
    })


def _peiffer_boundary(
    index: int,
    constructor: SiblingConstructor,
    left_index: int,
    right_index: int,
) -> PeifferBoundary:
    left_schema, right_schema = pac.R_SCHEMAS[left_index], pac.R_SCHEMAS[right_index]
    left_sub = _generic_substitution(left_schema, constructor, "left")
    right_sub = _generic_substitution(right_schema, constructor, "right")
    left_source, left_target = left_sub.apply(left_schema.lhs), left_sub.apply(left_schema.rhs)
    right_source, right_target = right_sub.apply(right_schema.lhs), right_sub.apply(right_schema.rhs)
    term_constructor, left_frame, right_frame = (
        (raw.Add, pac.ContextFrameKind.ADD_LEFT, pac.ContextFrameKind.ADD_RIGHT)
        if constructor is SiblingConstructor.ADD else
        (raw.Mul, pac.ContextFrameKind.MUL_LEFT, pac.ContextFrameKind.MUL_RIGHT)
    )
    source = term_constructor(left_source, right_source)
    l1 = pac.primary_in_s(pac.raw_r_step(
        left_schema, left_sub,
        pac.RawContext((pac.ContextFrame(left_frame, right_source),)),
    ))
    l2 = pac.primary_in_s(pac.raw_r_step(
        right_schema, right_sub,
        pac.RawContext((pac.ContextFrame(right_frame, left_target),)),
    ))
    r1 = pac.primary_in_s(pac.raw_r_step(
        right_schema, right_sub,
        pac.RawContext((pac.ContextFrame(right_frame, left_source),)),
    ))
    r2 = pac.primary_in_s(pac.raw_r_step(
        left_schema, left_sub,
        pac.RawContext((pac.ContextFrame(left_frame, right_target),)),
    ))
    left_path = pac.horizontal_s_path(source, (l1, l2))
    right_path = pac.horizontal_s_path(source, (r1, r2))
    if left_path.target != right_path.target:
        raise AssertionError("symbolic sibling reductions failed literal interchange")
    provisional = PeifferBoundary(
        index, constructor, left_schema.rule, right_schema.rule, source,
        left_path, right_path, left_path.target,
        "two arbitrary primary instances in the left and right children "
        f"of one {constructor.value} context",
        None, "",
    )
    return PeifferBoundary(
        provisional.index, provisional.constructor,
        provisional.left_rule, provisional.right_rule,
        provisional.source, provisional.left_then_right,
        provisional.right_then_left, provisional.target,
        provisional.symbolic_context, provisional.filler,
        _digest(provisional.canonical_payload),
    )


@lru_cache(maxsize=1)
def peiffer_boundaries() -> tuple[PeifferBoundary, ...]:
    return tuple(
        _peiffer_boundary(index, constructor, left, right)
        for index, (constructor, left, right) in enumerate(
            itertools.product(
                tuple(SiblingConstructor),
                range(len(pac.R_SCHEMAS)),
                range(len(pac.R_SCHEMAS)),
            )
        )
    )


@dataclass(frozen=True, slots=True)
class PeifferResidual:
    """One explicitly unconstructed Peiffer/naturality family."""

    index: int
    kind: PeifferResidualKind
    required_typed_data: tuple[str, ...]
    constructed_boundary_digests: tuple[str, ...]
    completeness: CompletenessDisposition
    occurrence_complete: bool
    filler: None
    residual_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-Peiffer-residual-v1", self.index, self.kind.value,
            self.required_typed_data, self.constructed_boundary_digests,
            self.completeness.value, self.occurrence_complete, self.filler,
        )

    def verifies(self) -> bool:
        return (
            type(self.index) is int and self.index >= 0
            and type(self.kind) is PeifferResidualKind
            and type(self.required_typed_data) is tuple
            and bool(self.required_typed_data)
            and all(type(value) is str and bool(value)
                    for value in self.required_typed_data)
            and self.constructed_boundary_digests == ()
            and self.completeness is CompletenessDisposition.NOT_ESTABLISHED
            and self.occurrence_complete is False
            and self.filler is None
            and self.residual_digest == _digest(self.canonical_payload)
            and self == peiffer_residuals()[self.index]
        )


@lru_cache(maxsize=1)
def peiffer_residuals() -> tuple[PeifferResidual, ...]:
    specs = (
        (
            PeifferResidualKind.OUTER_CONTEXT,
            (
                "a typed whiskering action on complete two-route boundaries",
                "an occurrence-completeness proof over arbitrary finite outer contexts",
            ),
        ),
        (
            PeifferResidualKind.ETOP_CONJUGATION,
            (
                "explicit E^top prefixes and suffixes on all four boundary sides",
                "a completeness proof modulo the nonnormalizing equation action",
            ),
        ),
        (
            PeifferResidualKind.RESOURCE_NATURALITY,
            (
                "typed copy/erase/swap paths inside the common proof-path object",
                "naturality cells relating resource plans to contextual R and E actions",
            ),
        ),
    )
    rows = []
    for index, (kind, required) in enumerate(specs):
        provisional = PeifferResidual(
            index, kind, required, (), CompletenessDisposition.NOT_ESTABLISHED,
            False, None, "",
        )
        rows.append(PeifferResidual(
            provisional.index, provisional.kind, provisional.required_typed_data,
            provisional.constructed_boundary_digests,
            provisional.completeness, provisional.occurrence_complete,
            provisional.filler, _digest(provisional.canonical_payload),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class EquationActionShell:
    """A typed higher shell whose Gamma faces are not yet available."""

    index: int
    strict_boundary_digest: str
    equation_generator: pac.EquationGenerator
    required_faces: tuple[str, ...]
    gamma_filler_available: bool
    shell_closed: bool
    filler: None
    shell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-equation-action-shell-v1", self.index,
            self.strict_boundary_digest, self.equation_generator.value,
            self.required_faces, self.gamma_filler_available,
            self.shell_closed, self.filler,
        )

    def verifies(self) -> bool:
        strict_digests = {row.boundary_digest for row in strict_square_boundaries()}
        return (
            self.strict_boundary_digest in strict_digests
            and self.required_faces == (
                "source-whiskered-Gamma", "target-whiskered-Gamma",
                "Peiffer-face-for-each-boundary-edge",
            )
            and self.gamma_filler_available is False
            and self.shell_closed is False and self.filler is None
            and self.shell_digest == _digest(self.canonical_payload)
            and self == equation_action_shells()[self.index]
        )


@lru_cache(maxsize=1)
def equation_action_shells() -> tuple[EquationActionShell, ...]:
    rows = []
    for index, (boundary, equation) in enumerate(itertools.product(
        strict_square_boundaries(), tuple(pac.EquationGenerator)
    )):
        provisional = EquationActionShell(
            index, boundary.boundary_digest, equation,
            ("source-whiskered-Gamma", "target-whiskered-Gamma",
             "Peiffer-face-for-each-boundary-edge"),
            False, False, None, "",
        )
        rows.append(EquationActionShell(
            provisional.index, provisional.strict_boundary_digest,
            provisional.equation_generator, provisional.required_faces,
            provisional.gamma_filler_available, provisional.shell_closed,
            provisional.filler, _digest(provisional.canonical_payload),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoherenceFiller:
    identifier: str
    family: BoundaryFamily
    boundary_digest: str
    witness: str
    scope: str
    filler_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-separate-filler-v1", self.identifier, self.family.value,
            self.boundary_digest, self.witness, self.scope,
        )

    def verifies(self) -> bool:
        return (
            all(type(value) is str and bool(value) for value in (
                self.identifier, self.boundary_digest, self.witness, self.scope
            ))
            and self.filler_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True, slots=True)
class SquareCollapseMap:
    """Collapse the identity side of the raw four-sided Work-72 square."""

    raw_sides: tuple[str, ...]
    chain_images: tuple[tuple[tuple[str, int], ...], ...]
    collapsed_side: str
    target_boundary: tuple[int, ...]

    def verifies(self) -> bool:
        edge_order = ("az-source", "add-comm", "az-after-comm")
        summed = {edge: 0 for edge in edge_order}
        for image in self.chain_images:
            for edge, coefficient in image:
                if edge not in summed:
                    return False
                summed[edge] += coefficient
        return (
            self.raw_sides == (
                "az-source", "identity-at-x", "inverse-az-after-comm",
                "inverse-add-comm",
            )
            and self.chain_images == (
                (("az-source", 1),), (), (("az-after-comm", -1),),
                (("add-comm", -1),),
            )
            and self.collapsed_side == "identity-at-x"
            and self.target_boundary == tuple(summed[edge] for edge in edge_order)
            and self.target_boundary == (1, -1, -1)
        )


def _doubled_work72_fixture() -> work72.ProofComplex:
    """Rebuild the Work-72 fixture with the nonprimitive column ``2z``."""

    current = work72.candidate_fixture(attach_missing_cell=False)
    doubled_cell = work72.ProofCell(
        "gamma-az-addcomm-doubled",
        work72.CellKind.REWRITE_EQUATION,
        (("az-source", 2), ("add-comm", -2),
         ("az-after-comm", -2)),
        "integral nonprimitive control with boundary 2(1,-1,-1)",
    )
    return work72.ProofComplex(
        current.vertices, current.edges, (doubled_cell,),
        current.cycle_basis, current.spanning_tree_edges,
    )


@dataclass(frozen=True, slots=True)
class Work72InclusionComparison:
    vertex_inclusion: tuple[tuple[str, str], ...]
    edge_inclusion: tuple[tuple[str, str], ...]
    cell_inclusion: tuple[tuple[str, str], ...]
    collapse: SquareCollapseMap
    d1: tuple[tuple[int, ...], ...]
    d2_before: tuple[tuple[int, ...], ...]
    d2_after: tuple[tuple[int, ...], ...]
    primitive_class: tuple[int, ...]
    primitive: bool
    survives_inclusion: bool
    current_h1: tuple[int, tuple[int, ...]]
    repaired_h1: tuple[int, tuple[int, ...]]
    doubled_control_h1: tuple[int, tuple[int, ...]]
    current_pi1: str
    repaired_pi1: str
    comparison_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-Work72-inclusion-collapse-v1", self.vertex_inclusion,
            self.edge_inclusion, self.cell_inclusion, self.collapse,
            self.d1, self.d2_before, self.d2_after, self.primitive_class,
            self.primitive, self.survives_inclusion, self.current_h1,
            self.repaired_h1, self.doubled_control_h1,
            self.current_pi1, self.repaired_pi1,
        )

    def verifies(self) -> bool:
        current = work72.candidate_fixture(attach_missing_cell=False)
        repaired = work72.candidate_fixture(attach_missing_cell=True)
        doubled = _doubled_work72_fixture()
        d1, d2_before = work72.boundary_matrices(current)
        _, d2_after = work72.boundary_matrices(repaired)
        _, d2_doubled = work72.boundary_matrices(doubled)
        h_before, h_after = work72.integral_homology(current), work72.integral_homology(repaired)
        h_doubled = work72.integral_homology(doubled)
        pi_before = work72.fundamental_group_presentation(current)
        pi_after = work72.fundamental_group_presentation(repaired)
        return (
            self.vertex_inclusion
            == tuple((row.identifier, row.identifier) for row in current.vertices)
            and self.edge_inclusion
            == tuple((row.identifier, row.identifier) for row in current.edges)
            and self.cell_inclusion == ()
            and self.collapse.verifies()
            and self.d1 == tuple(tuple(int(value) for value in row) for row in d1.tolist())
            and self.d2_before == tuple(tuple(int(value) for value in row) for row in d2_before.tolist())
            and self.d2_after == tuple(tuple(int(value) for value in row) for row in d2_after.tolist())
            and self.primitive_class == (1, -1, -1)
            and self.primitive is True and math.gcd(*map(abs, self.primitive_class)) == 1
            and self.survives_inclusion is False
            and tuple(int(value) for value in d2_after[:, 0]) == self.primitive_class
            and self.current_h1 == (h_before.h1_rank, h_before.h1_torsion) == (1, ())
            and self.repaired_h1 == (h_after.h1_rank, h_after.h1_torsion) == (0, ())
            and tuple(int(value) for value in d2_doubled[:, 0]) == (2, -2, -2)
            and self.doubled_control_h1
            == (h_doubled.h1_rank, h_doubled.h1_torsion) == (0, (2,))
            and self.current_pi1 == pi_before.simplified_group == "infinite cyclic group Z"
            and self.repaired_pi1 == pi_after.simplified_group == "trivial group"
            and self.comparison_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def work72_inclusion_comparison() -> Work72InclusionComparison:
    current = work72.candidate_fixture(attach_missing_cell=False)
    repaired = work72.candidate_fixture(attach_missing_cell=True)
    doubled = _doubled_work72_fixture()
    d1, d2_before = work72.boundary_matrices(current)
    _, d2_after = work72.boundary_matrices(repaired)
    h_before, h_after = work72.integral_homology(current), work72.integral_homology(repaired)
    h_doubled = work72.integral_homology(doubled)
    pi_before = work72.fundamental_group_presentation(current)
    pi_after = work72.fundamental_group_presentation(repaired)
    collapse = SquareCollapseMap(
        ("az-source", "identity-at-x", "inverse-az-after-comm", "inverse-add-comm"),
        ((('az-source', 1),), (), (("az-after-comm", -1),), (("add-comm", -1),)),
        "identity-at-x", (1, -1, -1),
    )
    provisional = Work72InclusionComparison(
        tuple((row.identifier, row.identifier) for row in current.vertices),
        tuple((row.identifier, row.identifier) for row in current.edges),
        (), collapse,
        tuple(tuple(int(value) for value in row) for row in d1.tolist()),
        tuple(tuple(int(value) for value in row) for row in d2_before.tolist()),
        tuple(tuple(int(value) for value in row) for row in d2_after.tolist()),
        (1, -1, -1), True, False,
        (h_before.h1_rank, h_before.h1_torsion),
        (h_after.h1_rank, h_after.h1_torsion),
        (h_doubled.h1_rank, h_doubled.h1_torsion),
        pi_before.simplified_group, pi_after.simplified_group, "",
    )
    result = Work72InclusionComparison(
        provisional.vertex_inclusion, provisional.edge_inclusion,
        provisional.cell_inclusion, provisional.collapse, provisional.d1,
        provisional.d2_before, provisional.d2_after,
        provisional.primitive_class, provisional.primitive,
        provisional.survives_inclusion, provisional.current_h1,
        provisional.repaired_h1, provisional.doubled_control_h1,
        provisional.current_pi1, provisional.repaired_pi1,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-72 inclusion/collapse comparison failed replay")
    return result


@lru_cache(maxsize=1)
def bounded_work72_filler() -> CoherenceFiller:
    comparison = work72_inclusion_comparison()
    provisional = CoherenceFiller(
        "Gamma_AZ,comm.bounded", BoundaryFamily.WORK72,
        _digest(("Work72-boundary", comparison.primitive_class)),
        "the literal primitive d2 column (1,-1,-1)",
        "only the selected three-vertex ground fixture", "",
    )
    result = CoherenceFiller(
        provisional.identifier, provisional.family,
        provisional.boundary_digest, provisional.witness, provisional.scope,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("bounded Work-72 filler failed replay")
    return result


@dataclass(frozen=True, slots=True)
class PrerequisiteDisposition:
    identifier: str
    status: pac.HypothesisStatus
    consumed_by: tuple[str, ...]
    reason: str

    def verifies(self) -> bool:
        return (
            all(type(value) is str and bool(value) for value in (
                self.identifier, self.reason
            ))
            and type(self.status) is pac.HypothesisStatus
            and type(self.consumed_by) is tuple and bool(self.consumed_by)
            and all(type(value) is str and bool(value) for value in self.consumed_by)
        )


def prerequisite_dispositions() -> tuple[PrerequisiteDisposition, ...]:
    return (
        PrerequisiteDisposition(
            "oriented-E-termination", pac.HypothesisStatus.FAILED,
            ("E-normalization", "diconvergence", "finite critical reduction"),
            "the exact Work-92 forward commutativity two-cycle",
        ),
        PrerequisiteDisposition(
            "oriented-E-convergence", pac.HypothesisStatus.FAILED,
            ("diconvergence",),
            "the same directed two-cycle prevents convergence of this orientation",
        ),
        PrerequisiteDisposition(
            "E-normalizing-P_AC", pac.HypothesisStatus.NOT_ESTABLISHED,
            ("coherent-confluence-modulo theorem",),
            "groupoidal E^top canonicalization is not oriented-E normalization",
        ),
        PrerequisiteDisposition(
            "diconvergence", pac.HypothesisStatus.NOT_ESTABLISHED,
            ("unrestricted coherent completion",),
            "the required normalizing/convergence hypotheses are unavailable",
        ),
        PrerequisiteDisposition(
            "coherent-extension-S(E)", pac.HypothesisStatus.NOT_CONSTRUCTED,
            ("equation-action shells", "unrestricted coherence"),
            "twelve internal-E boundaries carry no fillers",
        ),
    )


@dataclass(frozen=True, slots=True)
class FamilyCensus:
    family: BoundaryFamily
    boundary_count: int
    filler_count: int
    completeness: CompletenessDisposition
    exact_scope: str
    residual: str
    fill_disposition: FillDisposition

    def verifies(self) -> bool:
        return (
            type(self.boundary_count) is int and self.boundary_count >= 0
            and type(self.filler_count) is int and self.filler_count >= 0
            and type(self.completeness) is CompletenessDisposition
            and type(self.fill_disposition) is FillDisposition
            and bool(self.exact_scope) and bool(self.residual)
        )


def family_census() -> tuple[FamilyCensus, ...]:
    return (
        FamilyCensus(
            BoundaryFamily.STRICT_S, len(strict_square_boundaries()), 0,
            CompletenessDisposition.EXACT_LITERAL_GENERATOR_CUT,
            "all literal nonvariable overlaps of the four raw R generators",
            "not complete for arbitrary E^top prefixes in S", FillDisposition.UNFILLED,
        ),
        FamilyCensus(
            BoundaryFamily.MIXED_S_E, len(mixed_square_boundaries()), 0,
            CompletenessDisposition.EXACT_LITERAL_GENERATOR_CUT,
            "all literal nonvariable overlaps of four R and four forward-E generators in both orders",
            "not complete for arbitrary E^top-prefix action", FillDisposition.UNFILLED,
        ),
        FamilyCensus(
            BoundaryFamily.INTERNAL_E, len(equation_critical_boundaries()), 0,
            CompletenessDisposition.EXACT_LITERAL_GENERATOR_CUT,
            "all literal nonvariable overlaps of the four forward-E generators",
            "boundaries are not fillers and do not form S(E)", FillDisposition.UNFILLED,
        ),
        FamilyCensus(
            BoundaryFamily.PEIFFER, len(peiffer_boundaries()), 0,
            CompletenessDisposition.EXACT_SIBLING_SCHEMA,
            "all 2x4x4 constructor/ordered-primary pairs at sibling children of symbolic ADD and MUL contexts",
            "three typed residuals retain arbitrary outer contexts, E^top conjugation, and resource naturality",
            FillDisposition.UNFILLED,
        ),
        FamilyCensus(
            BoundaryFamily.EQUATION_ACTION, len(equation_action_shells()), 0,
            CompletenessDisposition.NOT_ESTABLISHED,
            "the 5x4 strict-boundary/equation generator dependency table",
            "Gamma fillers are absent, so these are open shells rather than closed higher boundaries",
            FillDisposition.PREREQUISITE_UNAVAILABLE,
        ),
        FamilyCensus(
            BoundaryFamily.WORK72, 1, 1,
            CompletenessDisposition.EXACT_BOUNDED_FIXTURE,
            "the selected three-vertex ground fixture only",
            "no unrestricted consequence", FillDisposition.ADJOINED_BOUNDED,
        ),
    )


@dataclass(frozen=True, slots=True)
class ACSquareAtlas:
    pac_digest: str
    work92_source_sha256: str
    work72_source_sha256: str
    strict: tuple[CriticalSquareBoundary, ...]
    mixed: tuple[CriticalSquareBoundary, ...]
    internal_e: tuple[EquationCriticalBoundary, ...]
    peiffer: tuple[PeifferBoundary, ...]
    peiffer_residuals: tuple[PeifferResidual, ...]
    equation_action: tuple[EquationActionShell, ...]
    bounded_fillers: tuple[CoherenceFiller, ...]
    work72_comparison: Work72InclusionComparison
    prerequisites: tuple[PrerequisiteDisposition, ...]
    census: tuple[FamilyCensus, ...]
    coherence_claim: bool
    fdt_claim: bool
    atlas_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-AC-square-atlas-v1", self.pac_digest,
            self.work92_source_sha256, self.work72_source_sha256,
            tuple(row.boundary_digest for row in self.strict),
            tuple(row.boundary_digest for row in self.mixed),
            tuple(row.boundary_digest for row in self.internal_e),
            tuple(row.boundary_digest for row in self.peiffer),
            tuple(row.residual_digest for row in self.peiffer_residuals),
            tuple(row.shell_digest for row in self.equation_action),
            tuple(row.filler_digest for row in self.bounded_fillers),
            self.work72_comparison.comparison_digest,
            self.prerequisites, self.census,
            self.coherence_claim, self.fdt_claim,
        )

    def verifies(self) -> bool:
        presentation = pac.build_pac_presentation()
        return (
            presentation.verifies() and self.pac_digest == presentation.presentation_digest
            and self.work92_source_sha256 == FROZEN_WORK92_SOURCE_SHA256
            and self.work72_source_sha256 == FROZEN_WORK72_SOURCE_SHA256
            and _module_digest(pac) == self.work92_source_sha256
            and _module_digest(work72) == self.work72_source_sha256
            and self.strict == strict_square_boundaries() and len(self.strict) == 5
            and self.mixed == mixed_square_boundaries() and len(self.mixed) == 22
            and self.internal_e == equation_critical_boundaries() and len(self.internal_e) == 12
            and self.peiffer == peiffer_boundaries() and len(self.peiffer) == 32
            and self.peiffer_residuals == peiffer_residuals()
            and len(self.peiffer_residuals) == 3
            and self.equation_action == equation_action_shells() and len(self.equation_action) == 20
            and self.bounded_fillers == (bounded_work72_filler(),)
            and self.work72_comparison == work72_inclusion_comparison()
            and self.work72_comparison.verifies()
            and self.prerequisites == prerequisite_dispositions()
            and all(row.verifies() for row in self.prerequisites)
            and self.census == family_census() and all(row.verifies() for row in self.census)
            and all(row.verifies() for row in self.strict + self.mixed)
            and all(row.verifies() for row in self.internal_e)
            and all(row.verifies() for row in self.peiffer)
            and all(row.verifies() for row in self.peiffer_residuals)
            and all(row.verifies() for row in self.equation_action)
            and all(row.verifies() for row in self.bounded_fillers)
            and self.coherence_claim is False and self.fdt_claim is False
            and self.atlas_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_ac_square_atlas() -> ACSquareAtlas:
    presentation = pac.build_pac_presentation()
    provisional = ACSquareAtlas(
        presentation.presentation_digest,
        _module_digest(pac), _module_digest(work72),
        strict_square_boundaries(), mixed_square_boundaries(),
        equation_critical_boundaries(), peiffer_boundaries(),
        peiffer_residuals(), equation_action_shells(),
        (bounded_work72_filler(),),
        work72_inclusion_comparison(), prerequisite_dispositions(),
        family_census(), False, False, "",
    )
    result = ACSquareAtlas(
        provisional.pac_digest, provisional.work92_source_sha256,
        provisional.work72_source_sha256, provisional.strict,
        provisional.mixed, provisional.internal_e, provisional.peiffer,
        provisional.peiffer_residuals, provisional.equation_action,
        provisional.bounded_fillers,
        provisional.work72_comparison, provisional.prerequisites,
        provisional.census, provisional.coherence_claim,
        provisional.fdt_claim, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-93 AC square atlas failed exact replay")
    return result


__all__ = [
    "FROZEN_WORK92_SOURCE_SHA256", "FROZEN_WORK72_SOURCE_SHA256",
    "BoundaryFamily", "CompletenessDisposition", "FillDisposition",
    "StoredOrbit", "CriticalSquareBoundary", "EquationCriticalBoundary",
    "SiblingConstructor", "PeifferResidualKind", "PeifferBoundary",
    "PeifferResidual", "EquationActionShell", "CoherenceFiller",
    "SquareCollapseMap", "Work72InclusionComparison",
    "PrerequisiteDisposition", "FamilyCensus", "ACSquareAtlas",
    "strict_square_boundaries", "mixed_square_boundaries",
    "equation_critical_boundaries", "peiffer_boundaries", "peiffer_residuals",
    "equation_action_shells", "work72_inclusion_comparison",
    "bounded_work72_filler", "prerequisite_dispositions", "family_census",
    "build_ac_square_atlas",
]
