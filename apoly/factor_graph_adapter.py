"""Work 151: an integral tensor/factor-graph adapter for distributivity.

The frozen Work-144 circuit fixture has four presentations of
``x * (y + z)``: factored, distributed with structural sharing, distributed
with fresh occurrences, and distributed with an explicit copy node.  This
module interprets their local ADD, MUL, and COPY gates as exact ``0/1``
relations over ``F_3`` and contracts internal wires.

Factored, shared, and explicit-copy views have the same four-port boundary
tensor.  The fresh-occurrence view has five boundary ports and agrees only
after the diagonal pullback ``x_left=x_right``.  Integral basis maps record
the solution-carrier adapters and the exact rank-54 complement of that
diagonal.  No raw fresh-to-shared map, ETP interpretation, or global
factorization ontology is inferred.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path
from typing import Callable

from . import colored_factorization_fibers as w144


__all__ = [
    "WORK151_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "FactorGraphView", "IntegralBasisMap", "TensorComparison",
    "FreshOccurrenceFiber", "CompositionRecord", "TypedFactorizationRole",
    "Work151FactorGraphAdapterReport", "SOURCE_PINS",
    "build_work151_factor_graph_adapter_report",
    "verify_work151_factor_graph_adapter_report", "focused_attacks",
    "self_check",
]


WORK151_IDENTIFIER = "Coh_poly/work151-factor-graph-adapter/v1"
EXPECTED_REPORT_DIGEST = "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83"
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
    ),
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
)


@dataclass(frozen=True, slots=True)
class FactorGraphView:
    identifier: str
    view_kind: str
    boundary_ports: tuple[str, ...]
    internal_ports: tuple[str, ...]
    local_factors: tuple[tuple[str, tuple[str, ...]], ...]
    assignment_fields: tuple[str, ...]
    solution_assignments: tuple[tuple[int, ...], ...]
    boundary_shape: tuple[int, ...]
    boundary_tensor: tuple[int, ...]
    boundary_support: tuple[tuple[int, ...], ...]
    boundary_entry_count: int
    boundary_support_size: int
    solution_count: int
    tensor_entries_binary: bool
    unique_internal_witness: bool
    external_trace_fiber_census: tuple[tuple[int, int], ...]
    polynomial_normal_form: str
    common_four_port_interface: bool
    diagonal_pullback_applied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class IntegralBasisMap:
    identifier: str
    source: str
    target: str
    formula: str
    coefficient_source: str
    coefficient_target: str
    coefficient_map: str
    source_rank: int
    target_rank: int
    basis_rows: tuple[int, ...]
    matrix_nonzeros: int
    matrix_rank: int
    kernel_rank: int
    cokernel_rank: int
    smith_nonzero: tuple[int, ...]
    target_fiber_census: tuple[tuple[int, int], ...]
    injective: bool
    surjective: bool
    signed_basis_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TensorComparison:
    identifier: str
    source_view: str
    target_view: str
    interface_equation: str
    type_compatible: bool
    diagonal_restriction_required: bool
    entry_checks: int
    mismatch_count: int
    exact_equal: bool
    comparison_cell_supplied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FreshOccurrenceFiber:
    identifier: str
    raw_fresh_rank: int
    diagonal_rank: int
    defect_formula: str
    defect_fiber_census: tuple[tuple[int, int], ...]
    zero_fiber_size: int
    zero_fiber_equals_diagonal: bool
    diagonal_equals_shared_image: bool
    diagonal_inclusion_cokernel_rank: int
    left_projection_checks: int
    left_projection_failures: int
    right_projection_checks: int
    right_projection_failures: int
    diagonal_projection_failures: int
    named_variable_semantics_requires_diagonal: bool
    raw_fresh_to_common_total_adapter_declared: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CompositionRecord:
    identifier: str
    first_map: str
    second_map: str
    direct_map: str
    composite_basis_rows: tuple[int, ...]
    direct_basis_rows: tuple[int, ...]
    composite_equals_direct: bool
    projection_triangle_commutes: bool
    coefficient_composition: str
    nonidentity_typed_composition: bool
    supplied_higher_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class TypedFactorizationRole:
    identifier: str
    factorization_type: str
    source_artifact: str
    participates_in_adapter: bool
    interpretation_required: bool
    interpretation_supplied: bool
    registered_arrow: str | None
    evidence_or_absence: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work151FactorGraphAdapterReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    work144_fixture_digest: str
    field: str
    factor_relations: tuple[str, ...]
    common_boundary_support: tuple[tuple[int, ...], ...]
    views: tuple[FactorGraphView, ...]
    integral_maps: tuple[IntegralBasisMap, ...]
    tensor_comparisons: tuple[TensorComparison, ...]
    fresh_fiber: FreshOccurrenceFiber
    composition: CompositionRecord
    typed_roles: tuple[TypedFactorizationRole, ...]
    common_boundary_tensor_constructed: bool
    integral_solution_adapter_constructed: bool
    exact_diagonal_fiber_constructed: bool
    etp_interpretation_supplied: bool
    global_factorization_ontology_claimed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _add(left: int, right: int, output: int) -> int:
    return int((left + right) % 3 == output)


def _mul(left: int, right: int, output: int) -> int:
    return int((left * right) % 3 == output)


def _copy(source: int, left: int, right: int) -> int:
    return int(source == left == right)


def _tensor(shape: tuple[int, ...], evaluator: Callable[..., int]) -> tuple[int, ...]:
    return tuple(evaluator(*indices) for indices in product(F3, repeat=len(shape)))


def _view(
    identifier: str, view_kind: str, boundary_ports: tuple[str, ...],
    internal_ports: tuple[str, ...],
    local_factors: tuple[tuple[str, tuple[str, ...]], ...],
    assignment_fields: tuple[str, ...],
    assignments: tuple[tuple[int, ...], ...],
    tensor: tuple[int, ...], polynomial: str, *, common: bool,
    diagonal: bool,
) -> FactorGraphView:
    shape = (3,) * len(boundary_ports)
    boundary_points = tuple(product(F3, repeat=len(boundary_ports)))
    support = tuple(point for point, value in zip(boundary_points, tensor, strict=True)
                    if value)
    field_indices = {name: index for index, name in enumerate(assignment_fields)}
    trace_counts = Counter(tuple(row[field_indices[name]] for name in boundary_ports)
                           for row in assignments)
    return _seal(FactorGraphView(
        identifier, view_kind, boundary_ports, internal_ports, local_factors,
        assignment_fields, assignments, shape, tensor, support, len(tensor),
        len(support), len(assignments), all(value in (0, 1) for value in tensor),
        all(count == 1 for count in trace_counts.values()),
        tuple(sorted(Counter(trace_counts.values()).items())), polynomial,
        common, diagonal, "",
    ))


def _build_views() -> tuple[FactorGraphView, ...]:
    factored_assignments = tuple(
        (x, y, z, (y + z) % 3, x * ((y + z) % 3) % 3)
        for x, y, z in product(F3, repeat=3)
    )
    shared_assignments = tuple(
        (x, y, z, x * y % 3, x * z % 3,
         (x * y + x * z) % 3)
        for x, y, z in product(F3, repeat=3)
    )
    fresh_assignments = tuple(
        (x_left, y, x_right, z, x_left * y % 3, x_right * z % 3,
         (x_left * y + x_right * z) % 3)
        for x_left, y, x_right, z in product(F3, repeat=4)
    )
    fresh_diagonal_assignments = tuple(
        row for row in fresh_assignments if row[0] == row[2]
    )
    copy_assignments = tuple(
        (x, y, z, x, x, x * y % 3, x * z % 3,
         (x * y + x * z) % 3)
        for x, y, z in product(F3, repeat=3)
    )

    factored_tensor = _tensor((3,) * 4, lambda x, y, z, output: sum(
        _add(y, z, intermediate) * _mul(x, intermediate, output)
        for intermediate in F3
    ))
    shared_tensor = _tensor((3,) * 4, lambda x, y, z, output: sum(
        _mul(x, y, left) * _mul(x, z, right) * _add(left, right, output)
        for left, right in product(F3, repeat=2)
    ))
    fresh_tensor = _tensor((3,) * 5,
        lambda x_left, y, x_right, z, output: sum(
            _mul(x_left, y, left) * _mul(x_right, z, right)
            * _add(left, right, output)
            for left, right in product(F3, repeat=2)
        ))
    diagonal_tensor = _tensor((3,) * 4, lambda x, y, z, output: sum(
        _mul(x, y, left) * _mul(x, z, right) * _add(left, right, output)
        for left, right in product(F3, repeat=2)
    ))
    copy_tensor = _tensor((3,) * 4, lambda x, y, z, output: sum(
        _copy(x, x_left, x_right)
        * _mul(x_left, y, left) * _mul(x_right, z, right)
        * _add(left, right, output)
        for x_left, x_right, left, right in product(F3, repeat=4)
    ))

    return (
        _view(
            "work151/view/factored", "factored-circuit-relation",
            ("x", "y", "z", "output"), ("sum",),
            (("ADD", ("y", "z", "sum")),
             ("MUL", ("x", "sum", "output"))),
            ("x", "y", "z", "sum", "output"), factored_assignments,
            factored_tensor, "x*(y+z)", common=True, diagonal=False,
        ),
        _view(
            "work151/view/distributed-shared", "shared-dag-relation",
            ("x", "y", "z", "output"), ("left", "right"),
            (("MUL", ("x", "y", "left")),
             ("MUL", ("x", "z", "right")),
             ("ADD", ("left", "right", "output"))),
            ("x", "y", "z", "left", "right", "output"),
            shared_assignments, shared_tensor, "x*y+x*z",
            common=True, diagonal=False,
        ),
        _view(
            "work151/view/distributed-fresh-raw", "fresh-occurrence-relation",
            ("x_left", "y", "x_right", "z", "output"),
            ("left", "right"),
            (("MUL", ("x_left", "y", "left")),
             ("MUL", ("x_right", "z", "right")),
             ("ADD", ("left", "right", "output"))),
            ("x_left", "y", "x_right", "z", "left", "right", "output"),
            fresh_assignments, fresh_tensor, "x_left*y+x_right*z",
            common=False, diagonal=False,
        ),
        _view(
            "work151/view/distributed-fresh-diagonal",
            "fresh-occurrence-diagonal-pullback",
            ("x_left", "y", "z", "output"), ("x_right", "left", "right"),
            (("DIAGONAL", ("x_left", "x_right")),
             ("MUL", ("x_left", "y", "left")),
             ("MUL", ("x_right", "z", "right")),
             ("ADD", ("left", "right", "output"))),
            ("x_left", "y", "x_right", "z", "left", "right", "output"),
            fresh_diagonal_assignments, diagonal_tensor, "x*y+x*z",
            common=True, diagonal=True,
        ),
        _view(
            "work151/view/explicit-copy", "explicit-copy-factor-relation",
            ("x", "y", "z", "output"),
            ("x_left", "x_right", "left", "right"),
            (("COPY", ("x", "x_left", "x_right")),
             ("MUL", ("x_left", "y", "left")),
             ("MUL", ("x_right", "z", "right")),
             ("ADD", ("left", "right", "output"))),
            ("x", "y", "z", "x_left", "x_right", "left", "right", "output"),
            copy_assignments, copy_tensor, "x*y+x*z",
            common=True, diagonal=False,
        ),
    )


def _basis_map(
    identifier: str, source: str, target: str, formula: str,
    source_rows: tuple[tuple[int, ...], ...],
    target_rows: tuple[tuple[int, ...], ...],
    transform: Callable[[tuple[int, ...]], tuple[int, ...]],
) -> IntegralBasisMap:
    target_index = {row: index for index, row in enumerate(target_rows)}
    if len(target_index) != len(target_rows):
        raise AssertionError("target basis is not unique")
    basis_rows = tuple(target_index[transform(row)] for row in source_rows)
    rank = len(set(basis_rows))
    fibers = Counter(Counter(basis_rows).get(index, 0)
                     for index in range(len(target_rows)))
    return _seal(IntegralBasisMap(
        identifier, source, target, formula, "Z", "Z", "id_Z",
        len(source_rows), len(target_rows), basis_rows, len(source_rows), rank,
        len(source_rows) - rank, len(target_rows) - rank, (1,) * rank,
        tuple(sorted(fibers.items())), rank == len(source_rows),
        rank == len(target_rows), True, "",
    ))


def _build_maps(
    views: tuple[FactorGraphView, ...],
) -> tuple[IntegralBasisMap, ...]:
    factored, shared, fresh, diagonal, copy = views
    common = factored.boundary_support

    factored_to_shared = _basis_map(
        "work151/map/factored-to-shared", factored.identifier, shared.identifier,
        "(x,y,z,s,o) |-> (x,y,z,xy,xz,o)",
        factored.solution_assignments, shared.solution_assignments,
        lambda row: (row[0], row[1], row[2], row[0] * row[1] % 3,
                     row[0] * row[2] % 3, row[4]),
    )
    shared_to_copy = _basis_map(
        "work151/map/shared-to-explicit-copy", shared.identifier, copy.identifier,
        "(x,y,z,p,q,o) |-> (x,y,z,x,x,p,q,o)",
        shared.solution_assignments, copy.solution_assignments,
        lambda row: (row[0], row[1], row[2], row[0], row[0],
                     row[3], row[4], row[5]),
    )
    factored_to_copy = _basis_map(
        "work151/map/factored-to-explicit-copy", factored.identifier, copy.identifier,
        "shared-to-copy o factored-to-shared",
        factored.solution_assignments, copy.solution_assignments,
        lambda row: (row[0], row[1], row[2], row[0], row[0],
                     row[0] * row[1] % 3, row[0] * row[2] % 3, row[4]),
    )
    shared_to_diagonal = _basis_map(
        "work151/map/shared-to-fresh-diagonal", shared.identifier,
        diagonal.identifier,
        "(x,y,z,p,q,o) |-> (x,y,x,z,p,q,o)",
        shared.solution_assignments, diagonal.solution_assignments,
        lambda row: (row[0], row[1], row[0], row[2], row[3], row[4], row[5]),
    )
    diagonal_to_shared = _basis_map(
        "work151/map/fresh-diagonal-to-shared", diagonal.identifier,
        shared.identifier,
        "(x,y,x,z,p,q,o) |-> (x,y,z,p,q,o)",
        diagonal.solution_assignments, shared.solution_assignments,
        lambda row: (row[0], row[1], row[3], row[4], row[5], row[6]),
    )
    diagonal_to_fresh = _basis_map(
        "work151/map/fresh-diagonal-inclusion", diagonal.identifier,
        fresh.identifier, "zero-defect diagonal inclusion",
        diagonal.solution_assignments, fresh.solution_assignments, lambda row: row,
    )

    def projection(
        identifier: str, view: FactorGraphView,
        trace: Callable[[tuple[int, ...]], tuple[int, ...]],
    ) -> IntegralBasisMap:
        return _basis_map(
            identifier, view.identifier, "work151/common-boundary-support",
            "forget internal witnesses", view.solution_assignments, common, trace,
        )

    return (
        factored_to_shared, shared_to_copy, factored_to_copy,
        shared_to_diagonal, diagonal_to_shared, diagonal_to_fresh,
        projection("work151/map/factored-to-boundary", factored,
                   lambda row: (row[0], row[1], row[2], row[4])),
        projection("work151/map/shared-to-boundary", shared,
                   lambda row: (row[0], row[1], row[2], row[5])),
        projection("work151/map/diagonal-to-boundary", diagonal,
                   lambda row: (row[0], row[1], row[3], row[6])),
        projection("work151/map/copy-to-boundary", copy,
                   lambda row: (row[0], row[1], row[2], row[7])),
    )


def _comparison(
    identifier: str, source: FactorGraphView, target: FactorGraphView,
    equation: str, *, diagonal: bool = False,
) -> TensorComparison:
    compatible = source.boundary_shape == target.boundary_shape
    checks = len(source.boundary_tensor) if compatible else 0
    mismatches = (sum(left != right for left, right in zip(
        source.boundary_tensor, target.boundary_tensor, strict=True,
    )) if compatible else 0)
    return _seal(TensorComparison(
        identifier, source.identifier, target.identifier, equation,
        compatible, diagonal, checks, mismatches,
        compatible and mismatches == 0, False, "",
    ))


def _fresh_fiber(
    views: tuple[FactorGraphView, ...], maps: tuple[IntegralBasisMap, ...],
) -> FreshOccurrenceFiber:
    _factored, shared, fresh, diagonal, _copy_view = views
    defects = Counter((row[2] - row[0]) % 3 for row in fresh.solution_assignments)
    zero_fiber = tuple(row for row in fresh.solution_assignments
                       if (row[2] - row[0]) % 3 == 0)
    shared_image = tuple(
        (row[0], row[1], row[0], row[2], row[3], row[4], row[5])
        for row in shared.solution_assignments
    )
    left_failures = sum(
        row[6] != row[0] * ((row[1] + row[3]) % 3) % 3
        for row in fresh.solution_assignments
    )
    right_failures = sum(
        row[6] != row[2] * ((row[1] + row[3]) % 3) % 3
        for row in fresh.solution_assignments
    )
    diagonal_failures = sum(
        row[6] != row[0] * ((row[1] + row[3]) % 3) % 3
        for row in zero_fiber
    )
    inclusion = maps[5]
    return _seal(FreshOccurrenceFiber(
        "work151/fiber/fresh-occurrence-defect", fresh.solution_count,
        diagonal.solution_count, "delta=x_right-x_left in F3",
        tuple(sorted(defects.items())), len(zero_fiber),
        zero_fiber == diagonal.solution_assignments,
        zero_fiber == shared_image, inclusion.cokernel_rank,
        len(fresh.solution_assignments), left_failures,
        len(fresh.solution_assignments), right_failures, diagonal_failures,
        True, False, "",
    ))


def _composition(maps: tuple[IntegralBasisMap, ...]) -> CompositionRecord:
    first, second, direct = maps[:3]
    composite = tuple(second.basis_rows[row] for row in first.basis_rows)
    factored_boundary, shared_boundary, _diagonal_boundary, copy_boundary = maps[6:]
    projection_commutes = (
        tuple(shared_boundary.basis_rows[row] for row in first.basis_rows)
            == factored_boundary.basis_rows
        and tuple(copy_boundary.basis_rows[row] for row in second.basis_rows)
            == shared_boundary.basis_rows
    )
    return _seal(CompositionRecord(
        "work151/composition/factored-shared-copy", first.identifier,
        second.identifier, direct.identifier, composite, direct.basis_rows,
        composite == direct.basis_rows, projection_commutes,
        "id_Z o id_Z = id_Z", True, 0, "",
    ))


def _typed_roles() -> tuple[TypedFactorizationRole, ...]:
    rows = (
        (
            "polynomial-distributivity", "polynomial-expression equality",
            "Work144 factored/distributed canonical polynomial keys", True,
            True, True, "evaluate-over-F3",
            "the shared boundary tensor is the finite semantic image of x(y+z)=xy+xz",
        ),
        (
            "circuit-rewrite", "circuit/DAG factorization",
            "Work144 one-step distribution and copy instrumentation", True,
            True, True, "solution-carrier integral maps",
            "raw graphs remain distinct while declared carrier maps are bijective",
        ),
        (
            "tensor-factor-graph", "tensor contraction factorization",
            "Work151 ADD/MUL/COPY 0/1 factors over F3", True,
            True, True, "boundary-tensor equality",
            "internal witnesses are contracted and every boundary entry is exact",
        ),
        (
            "factor-relation", "existential relation factorization",
            "Work151 local gate relations", True,
            True, True, "relation witnesses and projections",
            "factored/shared/copy relations agree on a common boundary",
        ),
        (
            "ac-bracketing", "one-operation AC rewrite factorization",
            "Work144 12-vertex AC graph", False, True, False, None,
            "no declared map from AC paths to this two-operation tensor adapter",
        ),
        (
            "compiler-representation", "R0-R1-R2 representation factorization",
            "Work144 frozen Work127 compiler row", False, True, False, None,
            "representation staging is not a factor-graph solution carrier",
        ),
        (
            "quadratic-relation", "ordered quadratic root relation",
            "Work144 F3 coefficient/root relation", False, True, False, None,
            "its relation fibers are not the distributive circuit fibers",
        ),
        (
            "etp-one-operation", "ETP magma representation",
            "Work144 collapsed-addition control", False, True, False, None,
            "18 of 27 collapsed distributivity valuations fail; no operation interpretation is supplied",
        ),
    )
    return tuple(_seal(TypedFactorizationRole(*row, "")) for row in rows)


@lru_cache(maxsize=1)
def _assemble() -> Work151FactorGraphAdapterReport:
    previous = w144.build_work144_colored_factorization_report()
    fixture = previous.distributivity
    views = _build_views()
    maps = _build_maps(views)
    comparisons = (
        _comparison(
            "work151/tensor/factored-equals-shared", views[0], views[1],
            "sum_s ADD(y,z,s)MUL(x,s,o) = sum_pq MUL(x,y,p)MUL(x,z,q)ADD(p,q,o)",
        ),
        _comparison(
            "work151/tensor/shared-equals-copy", views[1], views[4],
            "shared tensor = contraction of COPY with fresh factors",
        ),
        _comparison(
            "work151/tensor/shared-equals-fresh-diagonal", views[1], views[3],
            "shared tensor = diagonal pullback of raw fresh tensor",
            diagonal=True,
        ),
        _comparison(
            "work151/tensor/raw-fresh-interface-control", views[1], views[2],
            "four-port shared interface is not the five-port raw fresh interface",
        ),
    )
    return _seal(Work151FactorGraphAdapterReport(
        WORK151_IDENTIFIER, SOURCE_PINS, fixture.digest, "F3",
        (
            "ADD(a,b,c)=1 iff c=a+b mod 3",
            "MUL(a,b,c)=1 iff c=a*b mod 3",
            "COPY(x,l,r)=1 iff x=l=r",
        ),
        views[0].boundary_support, views, maps, comparisons,
        _fresh_fiber(views, maps), _composition(maps), _typed_roles(),
        True, True, True, False, False,
        (
            "the factored, distributed-shared, and explicit-copy F3 factor graphs contract to one exact four-port boundary tensor",
            "the raw fresh-occurrence tensor meets the shared tensor exactly on the declared x_left=x_right diagonal pullback",
            "solution-carrier maps over Z compose from factored through shared to explicit copy and commute with boundary projection",
            "the diagonal inclusion has rank 27 and free cokernel rank 54, exactly separating the three occurrence-defect fibers",
        ),
        (
            "no total raw-fresh-to-common adapter is declared",
            "no equality of raw circuit graphs follows from tensor equality",
            "no AC, compiler, or quadratic-relation factorization is identified with this adapter",
            "no ETP arrow exists without a supplied two-operation interpretation",
            "no comparison higher cell or global factorization ontology is inferred",
            "the finite F3 tensor census is not a completeness theorem for arbitrary semirings or circuits",
        ), "",
    ))


def build_work151_factor_graph_adapter_report() -> Work151FactorGraphAdapterReport:
    report = _assemble()
    if not verify_work151_factor_graph_adapter_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work151 factor-graph adapter report")
    return report


def verify_work151_factor_graph_adapter_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work151FactorGraphAdapterReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK151_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        previous = w144.build_work144_colored_factorization_report()
        if not (
            previous.digest == SOURCE_PINS[0].report_digest
            and report.work144_fixture_digest == previous.distributivity.digest
            and previous.distributivity.all_values_equal
            and previous.distributivity.factored_presentation_distinct
            and previous.distributivity.shared_and_fresh_raw_graphs_distinct
            and not previous.distributivity.etp_semantic_interpretation_exists
        ):
            return False
        if report.field != "F3" or len(report.factor_relations) != 3:
            return False
        factored, shared, fresh, diagonal, copy = report.views
        if tuple(row.view_kind for row in report.views) != (
            "factored-circuit-relation", "shared-dag-relation",
            "fresh-occurrence-relation", "fresh-occurrence-diagonal-pullback",
            "explicit-copy-factor-relation",
        ):
            return False
        if tuple((row.boundary_entry_count, row.boundary_support_size,
                  row.solution_count) for row in report.views) != (
            (81, 27, 27), (81, 27, 27), (243, 81, 81),
            (81, 27, 27), (81, 27, 27),
        ):
            return False
        if not all(row.tensor_entries_binary and row.unique_internal_witness
                   for row in report.views):
            return False
        if not (
            factored.boundary_tensor == shared.boundary_tensor
                == diagonal.boundary_tensor == copy.boundary_tensor
            and report.common_boundary_support == factored.boundary_support
            and fresh.boundary_shape == (3, 3, 3, 3, 3)
            and not fresh.common_four_port_interface
            and diagonal.diagonal_pullback_applied
        ):
            return False
        maps = report.integral_maps
        if len(maps) != 10:
            return False
        if not all(row.coefficient_map == "id_Z" and row.signed_basis_map
                   and row.matrix_nonzeros == row.source_rank
                   and all(value == 1 for value in row.smith_nonzero)
                   for row in maps):
            return False
        if tuple((row.source_rank, row.target_rank, row.matrix_rank,
                  row.kernel_rank, row.cokernel_rank)
                 for row in maps[:6]) != (
            (27, 27, 27, 0, 0), (27, 27, 27, 0, 0),
            (27, 27, 27, 0, 0), (27, 27, 27, 0, 0),
            (27, 27, 27, 0, 0), (27, 81, 27, 0, 54),
        ):
            return False
        if not all(row.injective and row.surjective for row in maps[:5]):
            return False
        if not maps[5].injective or maps[5].surjective:
            return False
        if maps[5].target_fiber_census != ((0, 54), (1, 27)):
            return False
        if not all(row.injective and row.surjective for row in maps[6:]):
            return False
        comparisons = report.tensor_comparisons
        if not (
            len(comparisons) == 4
            and all(row.type_compatible and row.entry_checks == 81
                    and row.mismatch_count == 0 and row.exact_equal
                    for row in comparisons[:3])
            and comparisons[2].diagonal_restriction_required
            and not comparisons[3].type_compatible
            and not comparisons[3].exact_equal
            and all(not row.comparison_cell_supplied for row in comparisons)
        ):
            return False
        fiber = report.fresh_fiber
        if not (
            (fiber.raw_fresh_rank, fiber.diagonal_rank)
                == (81, 27)
            and fiber.defect_fiber_census == ((0, 27), (1, 27), (2, 27))
            and fiber.zero_fiber_size == 27
            and fiber.zero_fiber_equals_diagonal
            and fiber.diagonal_equals_shared_image
            and fiber.diagonal_inclusion_cokernel_rank == 54
            and (fiber.left_projection_checks, fiber.left_projection_failures)
                == (81, 36)
            and (fiber.right_projection_checks, fiber.right_projection_failures)
                == (81, 36)
            and fiber.diagonal_projection_failures == 0
            and fiber.named_variable_semantics_requires_diagonal
            and not fiber.raw_fresh_to_common_total_adapter_declared
        ):
            return False
        composition = report.composition
        if not (
            composition.composite_equals_direct
            and composition.projection_triangle_commutes
            and composition.coefficient_composition == "id_Z o id_Z = id_Z"
            and composition.nonidentity_typed_composition
            and composition.supplied_higher_cell_count == 0
        ):
            return False
        roles = {row.identifier: row for row in report.typed_roles}
        if set(roles) != {
            "polynomial-distributivity", "circuit-rewrite",
            "tensor-factor-graph", "factor-relation", "ac-bracketing",
            "compiler-representation", "quadratic-relation",
            "etp-one-operation",
        }:
            return False
        if not all(roles[key].participates_in_adapter
                   and roles[key].interpretation_supplied
                   and roles[key].registered_arrow is not None
                   for key in (
                       "polynomial-distributivity", "circuit-rewrite",
                       "tensor-factor-graph", "factor-relation",
                   )):
            return False
        if any(roles[key].participates_in_adapter
               or roles[key].interpretation_supplied
               or roles[key].registered_arrow is not None
               for key in (
                   "ac-bracketing", "compiler-representation",
                   "quadratic-relation", "etp-one-operation",
               )):
            return False
        if not (
            report.common_boundary_tensor_constructed
            and report.integral_solution_adapter_constructed
            and report.exact_diagonal_fiber_constructed
            and not report.etp_interpretation_supplied
            and not report.global_factorization_ontology_claimed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work151FactorGraphAdapterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work151_factor_graph_adapter_report()
    bad_comparison = _seal(replace(
        report.tensor_comparisons[2], diagonal_restriction_required=False,
        digest="",
    ))
    bad_map = _seal(replace(
        report.integral_maps[5], cokernel_rank=0, surjective=True,
        target_fiber_census=((1, 81),), digest="",
    ))
    candidates = (
        ("erase fresh diagonal requirement", _seal(replace(
            report, tensor_comparisons=report.tensor_comparisons[:2]
                + (bad_comparison,) + report.tensor_comparisons[3:], digest=""))),
        ("make diagonal inclusion onto", _seal(replace(
            report, integral_maps=report.integral_maps[:5] + (bad_map,)
                + report.integral_maps[6:], digest=""))),
        ("hide left projection failures", _seal(replace(
            report, fresh_fiber=_seal(replace(
                report.fresh_fiber, left_projection_failures=0, digest="",
            )), digest=""))),
        ("hide right projection failures", _seal(replace(
            report, fresh_fiber=_seal(replace(
                report.fresh_fiber, right_projection_failures=0, digest="",
            )), digest=""))),
        ("declare raw fresh adapter", _seal(replace(
            report, fresh_fiber=_seal(replace(
                report.fresh_fiber,
                raw_fresh_to_common_total_adapter_declared=True, digest="",
            )), digest=""))),
        ("break composition", _seal(replace(
            report, composition=_seal(replace(
                report.composition, composite_equals_direct=False, digest="",
            )), digest=""))),
        ("invent comparison cell", _seal(replace(
            report, composition=_seal(replace(
                report.composition, supplied_higher_cell_count=1, digest="",
            )), digest=""))),
        ("promote ETP interpretation", _seal(replace(
            report, etp_interpretation_supplied=True, digest=""))),
        ("collapse typed roles", _seal(replace(
            report, global_factorization_ontology_claimed=True, digest=""))),
        ("attach quadratic relation", _seal(replace(
            report, typed_roles=tuple(
                _seal(replace(row, participates_in_adapter=True,
                              interpretation_supplied=True,
                              registered_arrow="invented", digest=""))
                if row.identifier == "quadratic-relation" else row
                for row in report.typed_roles
            ), digest=""))),
    )
    return tuple((label, not verify_work151_factor_graph_adapter_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work151FactorGraphAdapterReport:
    report = build_work151_factor_graph_adapter_report()
    if not verify_work151_factor_graph_adapter_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work151 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work151 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("view-sizes", tuple((row.boundary_support_size, row.solution_count)
                              for row in built.views))
    print("fresh-defects", built.fresh_fiber.defect_fiber_census)
    print("focused-attacks", len(focused_attacks(built)))
