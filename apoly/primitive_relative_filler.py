"""Work 140 integral primitive attachments and relative connecting maps.

For a base two-skeleton ``C2 --d2--> C1`` and a relative completion
``R4 --d4--> R3 --d3--> C2``, the connecting homomorphism

``H3(completion, base) = R3 / im(d4)  -->  H2(base) = ker(d2)``

is induced by ``d3``.  This module computes that map over the integers,
including saturated kernels and Smith data.  It replays Work 123, constructs
the standard four-cube independently, and retains doubled, zero, and broken-
cycle controls.

Work 139's native-to-Cech path-fan map is not an inclusion.  Its relative
object is therefore represented only by explicit mapping-cone cycles
``(filler, -cycle)`` with connector ``-pi2``; no literal-pair or full
mapping-cone homology claim is made here.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations, product
from pathlib import Path
from typing import Callable, Iterable

from . import bounded_globular_three_cell as w123
from . import integral_chain as ic
from . import native_declared_cech as w139
from . import operation_fold as of
from . import polygraph as pg
from . import semantic_cech as cech


__all__ = [
    "WORK140_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "RelativeAttachment",
    "Work123RelativeReplay", "CubeFourRelativeReplay", "RejectedAttachment",
    "IntegralAttachmentControls", "MappingConeCycle", "Work139ConeBridge",
    "Work140PrimitiveRelativeReport", "build_relative_attachment",
    "build_work140_primitive_relative_report",
    "verify_work140_primitive_relative_report", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
CubeCell = tuple[int, ...]

WORK140_IDENTIFIER = "Coh_poly/work140-primitive-relative-filler/v1"
EXPECTED_REPORT_DIGEST = "ccc43ff4ea4a544c55fa717c0152bcd486c942d751ef797bf1aa7791752038e1"

SOURCE_PINS = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
    ("apoly/bounded_globular_three_cell.py", "1db5412b880eecfdd55a010acf17cb5535c411bd8f3b7dce8571e34c0d4d261f"),
    ("env-lean/EnvLean/BoundedGlobularThreeCell.lean", "2ff7b565c87518ac3b20f7a3b69cb17d432093c1d1ce33eba5f81303f7085dcf"),
    ("work-123.md", "f668327cdeb5e657dafafda0b61543462aa6552c1de365a68057fac5d4d5d4fb"),
    ("apoly/semantic_cech.py", "9ff9063e6a9a1485abba4633d984d55f4c48134b32ac4c60fd988ca902eaae23"),
    ("apoly/native_declared_cech.py", "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb"),
    ("apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("work-139.md", "4ece09cddd0e3c12351f1afb8f0269c24d48c6c2ef25474be0c5cd92f4061fff"),
    ("env-lean/EnvLean/PrimitiveRelativeFiller.lean", "2ba5ef9ebcde6a9d930f7e96bc30b49c744136889af3c172d3e395a1743304b8"),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _hash_path(relative: str) -> str:
    return hashlib.sha256(
        (Path(__file__).resolve().parents[1] / relative).read_bytes()
    ).hexdigest()


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(_hash_path(relative) == expected for relative, expected in pins)
    )


def _matrix_valid(matrix: object, rows: int, columns: int) -> bool:
    return (
        type(matrix) is tuple and len(matrix) == rows
        and all(type(row) is tuple and len(row) == columns
                and all(type(value) is int for value in row) for row in matrix)
    )


def _sage_matrix(matrix: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix as sage_matrix

    if not _matrix_valid(matrix, rows, columns):
        raise ValueError("invalid exact integral matrix shape")
    if rows == 0:
        return sage_matrix(ZZ, 0, columns)
    if columns == 0:
        return sage_matrix(ZZ, rows, 0)
    return sage_matrix(ZZ, matrix)


def _tuple_matrix(matrix) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _smith_nonzero(matrix) -> tuple[int, ...]:
    from sage.all import ZZ, identity_matrix, matrix as sage_matrix

    if matrix.nrows() == 0 or matrix.ncols() == 0:
        return ()
    diagonal, _left, _right = matrix.smith_form()
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )


def _cokernel_invariants(matrix) -> tuple[int, tuple[int, ...]]:
    smith = _smith_nonzero(matrix)
    return matrix.nrows() - int(matrix.rank()), tuple(value for value in smith if value > 1)


@dataclass(frozen=True, slots=True)
class RelativeAttachment:
    identifier: str
    c1_rank: int
    c2_rank: int
    relative_c3_rank: int
    relative_c4_rank: int
    d2: Matrix
    d3: Matrix
    d4: Matrix
    boundary_ranks: tuple[int, int, int]
    d2_d3_zero: bool
    d3_d4_zero: bool
    base_h2_free_rank: int
    base_h2_torsion: tuple[int, ...]
    relative_h3_free_rank: int
    relative_h3_torsion: tuple[int, ...]
    completed_h2_free_rank: int
    completed_h2_torsion: tuple[int, ...]
    completed_h3_free_rank: int
    completed_h3_torsion: tuple[int, ...]
    kernel_d2_basis: Matrix
    connecting_coordinates: Matrix
    connecting_rank: int
    connecting_smith: tuple[int, ...]
    kernel_d3_basis: Matrix
    d4_kernel_coordinates: Matrix
    exact_at_new_three_chains: bool
    fills_base_h2: bool
    connecting_is_integral_equivalence: bool
    integral_chain_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work123RelativeReplay:
    attachment: RelativeAttachment
    d3_generator: tuple[int, ...]
    split_retraction_coordinate: int
    split_retraction_value: int
    relative_generator: tuple[int, ...]
    connecting_generator_image: tuple[int, ...]
    connecting_orientation_positive: bool
    work123_shadow_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class CubeFourRelativeReplay:
    cell_counts: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    square_zero_checks: tuple[bool, ...]
    attachment: RelativeAttachment
    d4_generator: tuple[int, ...]
    connecting_unit_minor_columns: tuple[int, ...]
    connecting_unit_minor_determinant: int
    independently_generated: bool
    partition_forest_identification_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RejectedAttachment:
    identifier: str
    candidate_d3_generator: tuple[int, ...]
    d2_d3_residual_entries: tuple[tuple[int, int], ...]
    rejected_before_relative_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class IntegralAttachmentControls:
    doubled: RelativeAttachment
    zero: RelativeAttachment
    sign_mutation: RejectedAttachment
    doubled_rational_ranks_unchanged: bool
    doubled_leaves_order_two_h2: bool
    zero_attachment_creates_h3: bool
    cell_count_alone_implies_killing: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MappingConeCycle:
    basis_index: int
    target_filler_entries: tuple[tuple[cech.Simplex, int], ...]
    negative_source_cycle_entries: tuple[tuple[int, int], ...]
    target_boundary_entries: tuple[tuple[cech.Simplex, int], ...]
    negative_comparison_entries: tuple[tuple[cech.Simplex, int], ...]
    source_boundary_zero: bool
    cone_boundary_zero: bool
    connector_returns_positive_source_cycle: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work139ConeBridge:
    source_h2_basis_rank: int
    path_fan_chain_image_rank: int
    cone_cycle_count: int
    filler_support_histogram: tuple[tuple[int, int], ...]
    cycles: tuple[MappingConeCycle, ...]
    mapping_cone_required_not_literal_pair: bool
    connector_policy: str
    full_mapping_cone_homology_claimed: bool
    formal_fillers_are_native_cells: bool
    work139_report_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work140PrimitiveRelativeReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work123: Work123RelativeReplay
    cube4: CubeFourRelativeReplay
    controls: IntegralAttachmentControls
    work139_cone: Work139ConeBridge
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def build_relative_attachment(
    identifier: str,
    *,
    c1_rank: int,
    c2_rank: int,
    relative_c3_rank: int,
    relative_c4_rank: int,
    d2: Matrix,
    d3: Matrix,
    d4: Matrix,
) -> RelativeAttachment:
    from sage.all import ZZ, matrix, vector

    if type(identifier) is not str or not identifier or any(
        type(rank) is not int or rank < 0 for rank in (
            c1_rank, c2_rank, relative_c3_rank, relative_c4_rank,
        )
    ):
        raise ValueError("invalid relative-attachment type")
    d2m = _sage_matrix(d2, c1_rank, c2_rank)
    d3m = _sage_matrix(d3, c2_rank, relative_c3_rank)
    d4m = _sage_matrix(d4, relative_c3_rank, relative_c4_rank)
    if d2m * d3m != 0 or d3m * d4m != 0:
        raise ValueError("relative attaching maps do not form a chain complex")

    kernel2 = d2m.right_kernel_matrix()
    kernel2_rank = kernel2.nrows()
    if kernel2_rank:
        connecting_q = kernel2.transpose().solve_right(d3m)
        connecting = matrix(ZZ, connecting_q)
        if kernel2.transpose() * connecting != d3m:
            raise AssertionError("d3 is not integral in the saturated cycle basis")
    else:
        connecting = matrix(ZZ, 0, relative_c3_rank)

    kernel3 = d3m.right_kernel_matrix()
    kernel3_rank = kernel3.nrows()
    if kernel3_rank:
        d4_q = kernel3.transpose().solve_right(d4m)
        d4_coordinates = matrix(ZZ, d4_q)
        if kernel3.transpose() * d4_coordinates != d4m:
            raise AssertionError("d4 is not integral in the saturated kernel basis")
    else:
        d4_coordinates = matrix(ZZ, 0, relative_c4_rank)

    completed_h2 = _cokernel_invariants(connecting)
    completed_h3 = _cokernel_invariants(d4_coordinates)
    relative_h3 = _cokernel_invariants(d4m)
    fills = completed_h2 == (0, ())
    exact_three = completed_h3 == (0, ())
    certificate = ic.build_integral_chain_certificate(
        identifier + "/shifted-chain",
        (c1_rank, c2_rank, relative_c3_rank, relative_c4_rank),
        (d2, d3, d4),
    )
    return of._seal(RelativeAttachment(
        identifier, c1_rank, c2_rank, relative_c3_rank, relative_c4_rank,
        d2, d3, d4,
        (int(d2m.rank()), int(d3m.rank()), int(d4m.rank())), True, True,
        kernel2_rank, (), relative_h3[0], relative_h3[1],
        completed_h2[0], completed_h2[1],
        completed_h3[0], completed_h3[1], _tuple_matrix(kernel2),
        _tuple_matrix(connecting), int(connecting.rank()),
        _smith_nonzero(connecting), _tuple_matrix(kernel3),
        _tuple_matrix(d4_coordinates), exact_three, fills,
        exact_three and fills, certificate.digest, "",
    ))


def _work123_replay() -> Work123RelativeReplay:
    shadow = w123.build_bounded_cellular_shadow()
    d3 = tuple((value,) for value in w123.D3_GENERATOR)
    attachment = build_relative_attachment(
        "work140/work123-primitive-shell",
        c1_rank=21, c2_rank=9, relative_c3_rank=1, relative_c4_rank=0,
        d2=w123.D2_MATRIX, d3=d3, d4=((),),
    )
    return of._seal(Work123RelativeReplay(
        attachment, w123.D3_GENERATOR, 0, w123.D3_GENERATOR[0], (1,),
        w123.D3_GENERATOR,
        attachment.connecting_coordinates == ((1,),),
        shadow.shadow_digest, "",
    ))


def _cube_cells(dimension: int) -> tuple[tuple[CubeCell, ...], ...]:
    rows = tuple(product((-1, 0, 1), repeat=dimension))
    return tuple(
        tuple(sorted(cell for cell in rows if cell.count(-1) == degree))
        for degree in range(dimension + 1)
    )


def _cube_boundaries(cells: tuple[tuple[CubeCell, ...], ...]) -> tuple[Matrix, ...]:
    boundaries = []
    for degree in range(1, len(cells)):
        target_index = {cell: index for index, cell in enumerate(cells[degree - 1])}
        matrix = [[0] * len(cells[degree]) for _ in cells[degree - 1]]
        for column, cell in enumerate(cells[degree]):
            star_positions = tuple(index for index, value in enumerate(cell) if value == -1)
            for local, position in enumerate(star_positions):
                sign = -1 if local % 2 else 1
                high = cell[:position] + (1,) + cell[position + 1:]
                low = cell[:position] + (0,) + cell[position + 1:]
                matrix[target_index[high]][column] += sign
                matrix[target_index[low]][column] -= sign
        boundaries.append(tuple(tuple(row) for row in matrix))
    return tuple(boundaries)


def _first_unit_minor(matrix_) -> tuple[tuple[int, ...], int]:
    rank = int(matrix_.rank())
    for columns in combinations(range(matrix_.ncols()), rank):
        determinant = int(matrix_.matrix_from_columns(columns).determinant())
        if abs(determinant) == 1:
            return tuple(columns), determinant
    raise AssertionError("no unit maximal minor exists")


def _cube4_replay() -> CubeFourRelativeReplay:
    from sage.all import ZZ, matrix

    cells = _cube_cells(4)
    boundaries = _cube_boundaries(cells)
    sage_boundaries = tuple(matrix(ZZ, boundary) for boundary in boundaries)
    square = tuple(
        sage_boundaries[index - 1] * sage_boundaries[index] == 0
        for index in range(1, len(sage_boundaries))
    )
    attachment = build_relative_attachment(
        "work140/standard-four-cube-relative-to-two-skeleton",
        c1_rank=len(cells[1]), c2_rank=len(cells[2]),
        relative_c3_rank=len(cells[3]), relative_c4_rank=len(cells[4]),
        d2=boundaries[1], d3=boundaries[2], d4=boundaries[3],
    )
    connecting = matrix(ZZ, attachment.connecting_coordinates)
    columns, determinant = _first_unit_minor(connecting)
    return of._seal(CubeFourRelativeReplay(
        tuple(map(len, cells)), tuple(int(row.rank()) for row in sage_boundaries),
        tuple(bool(value) for value in square), attachment,
        tuple(int(value) for value in sage_boundaries[3].column(0)),
        columns, determinant, True, False, "",
    ))


def _controls(work123: Work123RelativeReplay) -> IntegralAttachmentControls:
    generator = work123.d3_generator
    doubled_d3 = tuple((2 * value,) for value in generator)
    zero_d3 = tuple((0,) for _value in generator)
    doubled = build_relative_attachment(
        "work140/control/doubled-shell", c1_rank=21, c2_rank=9,
        relative_c3_rank=1, relative_c4_rank=0,
        d2=w123.D2_MATRIX, d3=doubled_d3, d4=((),),
    )
    zero = build_relative_attachment(
        "work140/control/zero-shell", c1_rank=21, c2_rank=9,
        relative_c3_rank=1, relative_c4_rank=0,
        d2=w123.D2_MATRIX, d3=zero_d3, d4=((),),
    )
    mutated = (-generator[0],) + generator[1:]
    residual = tuple(
        sum(row[column] * mutated[column] for column in range(9))
        for row in w123.D2_MATRIX
    )
    rejected = False
    try:
        build_relative_attachment(
            "work140/control/broken-shell", c1_rank=21, c2_rank=9,
            relative_c3_rank=1, relative_c4_rank=0,
            d2=w123.D2_MATRIX, d3=tuple((value,) for value in mutated), d4=((),),
        )
    except ValueError:
        rejected = True
    mutation = of._seal(RejectedAttachment(
        "work140/control/one-sign-mutated-shell", mutated,
        tuple((index, value) for index, value in enumerate(residual) if value),
        rejected, "",
    ))
    return of._seal(IntegralAttachmentControls(
        doubled, zero, mutation,
        doubled.boundary_ranks == work123.attachment.boundary_ranks,
        doubled.completed_h2_torsion == (2,)
            and doubled.completed_h2_free_rank == 0,
        zero.completed_h3_free_rank == 1 and zero.completed_h2_free_rank == 1,
        False, "",
    ))


def _work139_cone_bridge() -> Work139ConeBridge:
    from sage.all import ZZ, vector

    report = w139.build_work139_native_cech_report()
    fiber = pg.build_x_fiber()
    native_cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("Work139 source fixture unexpectedly has unresolved cells")
    _d1, native_d2 = pg.chain_matrices(fiber, native_cells)
    cycles = []
    support_histogram: dict[int, int] = {}
    for witness in report.path_fan_map.h2_images:
        filler = cech.sparse_chain(3, 50, witness.formal_filler_entries)
        target = cech.sparse_chain(2, 50, witness.target_cycle_entries)
        target_boundary = cech.chain_boundary(filler)
        negative_comparison = cech.scale_chain(-1, target)
        cone_zero = not cech.add_chains(target_boundary, negative_comparison).entries
        negative_source = tuple(
            (index, -coefficient)
            for index, coefficient in witness.source_cycle_entries
        )
        source_dense = vector(ZZ, len(native_cells), {
            index: coefficient for index, coefficient in witness.source_cycle_entries
        })
        source_boundary_zero = native_d2 * source_dense == 0
        connector_positive = tuple(
            (index, -coefficient) for index, coefficient in negative_source
        ) == witness.source_cycle_entries
        support_histogram[len(filler.entries)] = (
            support_histogram.get(len(filler.entries), 0) + 1
        )
        cycles.append(of._seal(MappingConeCycle(
            witness.basis_index, filler.entries, negative_source,
            target_boundary.entries, negative_comparison.entries,
            bool(source_boundary_zero), cone_zero and bool(source_boundary_zero),
            connector_positive, "",
        )))
    return of._seal(Work139ConeBridge(
        report.path_fan_map.native_h2_basis_rank,
        report.path_fan_map.h2_chain_image_rank, len(cycles),
        tuple(sorted(support_histogram.items())), tuple(cycles), True,
        "Cone(F)_3 uses (w,-z); connecting is minus the source projection",
        False, False, report.digest, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work140PrimitiveRelativeReport:
    work123 = _work123_replay()
    cube4 = _cube4_replay()
    controls = _controls(work123)
    cone = _work139_cone_bridge()
    return of._seal(Work140PrimitiveRelativeReport(
        WORK140_IDENTIFIER, SOURCE_PINS, work123, cube4, controls, cone,
        (
            "For an integral two-skeleton completion, the connecting map is d3 on relative representatives.",
            "The equations ker(d3)=im(d4) on new three-chains and im(d3)=ker(d2) on base cycles make the relative connecting map an integral equivalence.",
            "The Work123 primitive shell realizes the rank-one connecting equivalence with positive orientation.",
            "The standard four-cube realizes a rank-seven integral connecting equivalence relative to its two-skeleton.",
            "Every frozen Work139 H2 basis cycle has an explicit closed mapping-cone representative with the positive connector sign.",
        ),
        (
            "A chain-primitive vector is not automatically a primitive homology class when old higher boundaries exist.",
            "The doubled-shell control preserves rational ranks but leaves integral Z/2 in completed H2.",
            "A relative cell count alone implies neither killing nor acyclicity.",
            "The Work139 path-fan map is not an inclusion and does not define a literal pair (Cech,native).",
            "No full Work139 mapping-cone homology computation is claimed.",
            "Formal Cech fillers are not native three-cells.",
            "The standard four-cube is not identified with the Work138 partition-forest P4.",
            "No unrestricted native three-cell or global coherence schema is claimed.",
        ), "",
    ))


def build_work140_primitive_relative_report() -> Work140PrimitiveRelativeReport:
    report = _assemble()
    if not verify_work140_primitive_relative_report(report, replay_sources=False):
        raise AssertionError("invalid Work140 primitive-relative report")
    return report


def verify_work140_primitive_relative_report(
    report: object, *, replay_sources: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(report, Work140PrimitiveRelativeReport)
            and report == _assemble()
            and report.digest == EXPECTED_REPORT_DIGEST
            and (not replay_sources or _pins_valid(report.source_pins))
            and of._seal_valid(report.work123, Work123RelativeReplay)
            and of._seal_valid(report.cube4, CubeFourRelativeReplay)
            and of._seal_valid(report.controls, IntegralAttachmentControls)
            and of._seal_valid(report.controls.sign_mutation, RejectedAttachment)
            and of._seal_valid(report.work139_cone, Work139ConeBridge)
            and all(of._seal_valid(row, MappingConeCycle)
                    for row in report.work139_cone.cycles)
            and all(of._seal_valid(row, RelativeAttachment) for row in (
                report.work123.attachment, report.cube4.attachment,
                report.controls.doubled, report.controls.zero,
            ))
        ):
            return False
        work = report.work123.attachment
        cube = report.cube4.attachment
        return (
            work.boundary_ranks == (8, 1, 0)
            and work.base_h2_free_rank == work.relative_h3_free_rank == 1
            and work.completed_h2_free_rank == work.completed_h3_free_rank == 0
            and work.connecting_coordinates == ((1,),)
            and work.connecting_is_integral_equivalence
            and report.work123.connecting_orientation_positive
            and report.cube4.cell_counts == (16, 32, 24, 8, 1)
            and report.cube4.boundary_ranks == (15, 17, 7, 1)
            and report.cube4.square_zero_checks == (True, True, True)
            and cube.base_h2_free_rank == cube.relative_h3_free_rank == 7
            and cube.completed_h2_free_rank == cube.completed_h3_free_rank == 0
            and cube.connecting_rank == 7
            and cube.connecting_smith == (1,) * 7
            and cube.connecting_is_integral_equivalence
            and abs(report.cube4.connecting_unit_minor_determinant) == 1
            and report.controls.doubled.completed_h2_torsion == (2,)
            and report.controls.zero.completed_h2_free_rank == 1
            and report.controls.zero.completed_h3_free_rank == 1
            and report.controls.sign_mutation.rejected_before_relative_map
            and bool(report.controls.sign_mutation.d2_d3_residual_entries)
            and report.work139_cone.source_h2_basis_rank == 21
            and report.work139_cone.path_fan_chain_image_rank == 2
            and report.work139_cone.cone_cycle_count == 21
            and report.work139_cone.filler_support_histogram == ((0, 19), (6, 2))
            and all(row.source_boundary_zero and row.cone_boundary_zero
                    and row.connector_returns_positive_source_cycle
                    for row in report.work139_cone.cycles)
            and report.work139_cone.mapping_cone_required_not_literal_pair
            and not report.work139_cone.full_mapping_cone_homology_claimed
            and not report.work139_cone.formal_fillers_are_native_cells
        )
    return _fails_closed(check)


def focused_attacks(
    report: Work140PrimitiveRelativeReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work140_primitive_relative_report()
    candidates = (
        ("doubled shell promoted to equivalence", replace(
            report, controls=of._seal(replace(
                report.controls, doubled=of._seal(replace(
                    report.controls.doubled,
                    connecting_is_integral_equivalence=True, digest="",
                )), digest="",
            )), digest="",
        )),
        ("zero attachment claimed to kill H2", replace(
            report, controls=of._seal(replace(
                report.controls, zero=of._seal(replace(
                    report.controls.zero, completed_h2_free_rank=0, digest="",
                )), digest="",
            )), digest="",
        )),
        ("broken shell accepted", replace(
            report, controls=of._seal(replace(
                report.controls, sign_mutation=of._seal(replace(
                    report.controls.sign_mutation,
                    rejected_before_relative_map=False, digest="",
                )), digest="",
            )), digest="",
        )),
        ("Work139 comparison called an inclusion", replace(
            report, work139_cone=of._seal(replace(
                report.work139_cone,
                mapping_cone_required_not_literal_pair=False, digest="",
            )), digest="",
        )),
        ("formal filler promoted to native", replace(
            report, work139_cone=of._seal(replace(
                report.work139_cone, formal_fillers_are_native_cells=True,
                digest="",
            )), digest="",
        )),
        ("source component of cone cycle suppressed", replace(
            report, work139_cone=of._seal(replace(
                report.work139_cone,
                cycles=(of._seal(replace(
                    report.work139_cone.cycles[0],
                    source_boundary_zero=False, digest="",
                )),) + report.work139_cone.cycles[1:], digest="",
            )), digest="",
        )),
        ("partial cone bridge promoted to full homology", replace(
            report, work139_cone=of._seal(replace(
                report.work139_cone,
                full_mapping_cone_homology_claimed=True, digest="",
            )), digest="",
        )),
        ("Q4 identified with partition P4", replace(
            report, cube4=of._seal(replace(
                report.cube4, partition_forest_identification_claimed=True,
                digest="",
            )), digest="",
        )),
    )
    return tuple((label, not verify_work140_primitive_relative_report(
        of._seal(candidate), replay_sources=False,
    )) for label, candidate in candidates)


def self_check() -> bool:
    report = build_work140_primitive_relative_report()
    return (
        verify_work140_primitive_relative_report(report)
        and all(passed for _label, passed in focused_attacks(report))
    )
