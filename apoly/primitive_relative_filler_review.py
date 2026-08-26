"""Clean-room review of Work 140's primitive relative attachments.

The independent phase reads Work 123's two integer fixtures as literal source
data, generates the standard four-cube from cubical words, and consumes only
the *clean* Work-139 reviewer when replaying mapping-cone representatives.
It does not import :mod:`apoly.primitive_relative_filler`.  The production
module is imported later, inside :func:`review_public_artifacts`, for an exact
comparison of released records and of the generic attachment constructor.

This reviewer intentionally stays at the integral chain level.  In
particular, a rational rank calculation does not certify primitivity, and a
formal Čech filler is never promoted to a native three-cell.
"""

from __future__ import annotations

import ast
from collections import Counter
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
import re
from typing import Callable, Iterable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "AttachmentReview",
    "GenericCalculationReview", "Work123Review", "CubeFourReview",
    "RejectedAttachmentReview", "AttachmentControlsReview", "ConeCycleReview",
    "Work139ConeReview", "LeanSurfaceReview", "CleanRoomWork140Review",
    "PublicArtifactComparison", "PrimitiveRelativeFillerReview",
    "build_clean_room_review", "review_public_artifacts",
    "build_primitive_relative_filler_review",
    "verify_primitive_relative_filler_review", "focused_attack_check",
    "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
CubeCell = tuple[int, ...]
Simplex = tuple[int, ...]
SparseEntries = tuple[tuple[Simplex, int], ...]
REVIEW_IDENTIFIER = "Coh_poly/work140-primitive-relative-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = (
    "9004d3cc46abb6c9df1c987e867010f2f34064e2a8f227fdfbd465cfe451a9e2"
)
T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    provisional = replace(row, digest="")
    return replace(
        provisional,
        digest=_digest((type(row).__name__, asdict(provisional))),
    )


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _literal_assignment(relative: str, name: str) -> object:
    tree = ast.parse((_root() / relative).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == name
            for target in node.targets
        ):
            return ast.literal_eval(node.value)
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name) and node.target.id == name
        ):
            return ast.literal_eval(node.value)
    raise ValueError(f"literal source fixture {name!r} is absent")


def _tuple_matrix(matrix: object) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _sage_matrix(matrix_data: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix

    if (
        type(matrix_data) is not tuple or len(matrix_data) != rows
        or any(type(row) is not tuple or len(row) != columns
               or any(type(value) is not int for value in row)
               for row in matrix_data)
    ):
        raise ValueError("invalid clean-room integer matrix")
    if rows == 0:
        return matrix(ZZ, 0, columns)
    if columns == 0:
        return matrix(ZZ, rows, 0)
    return matrix(ZZ, matrix_data)


def _smith_nonzero(matrix_: object) -> tuple[int, ...]:
    if matrix_.nrows() == 0 or matrix_.ncols() == 0:
        return ()
    diagonal, _left, _right = matrix_.smith_form()
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )


def _cokernel(matrix_: object) -> tuple[int, tuple[int, ...]]:
    smith = _smith_nonzero(matrix_)
    return (
        matrix_.nrows() - int(matrix_.rank()),
        tuple(value for value in smith if value > 1),
    )


@dataclass(frozen=True, slots=True)
class AttachmentReview:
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
    coordinate_equations_replay: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GenericCalculationReview:
    exact_unit_attachment: AttachmentReview
    nonprimitive_four_boundary: AttachmentReview
    same_rational_boundary_ranks: bool
    nonprimitive_leaves_order_two_h3: bool
    integral_equivalence_distinguishes_them: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work123Review:
    fixture_source_sha256: str
    attachment: AttachmentReview
    d3_generator: tuple[int, ...]
    generator_content_gcd: int
    split_retraction_coordinate: int
    split_retraction_value: int
    relative_generator: tuple[int, ...]
    connecting_generator_image: tuple[int, ...]
    connecting_orientation_positive: bool
    primitive_in_saturated_kernel: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CubeFourReview:
    cell_counts: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    square_zero_checks: tuple[bool, ...]
    attachment: AttachmentReview
    d4_generator: tuple[int, ...]
    connecting_unit_minor_columns: tuple[int, ...]
    connecting_unit_minor_determinant: int
    independently_generated: bool
    partition_forest_identification_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RejectedAttachmentReview:
    identifier: str
    candidate_d3_generator: tuple[int, ...]
    d2_d3_residual_entries: tuple[tuple[int, int], ...]
    rejected_before_relative_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AttachmentControlsReview:
    doubled: AttachmentReview
    zero: AttachmentReview
    sign_mutation: RejectedAttachmentReview
    doubled_rational_ranks_unchanged: bool
    doubled_leaves_order_two_h2: bool
    zero_attachment_creates_h3: bool
    cell_count_alone_implies_killing: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ConeCycleReview:
    basis_index: int
    target_filler_entries: SparseEntries
    negative_source_cycle_entries: tuple[tuple[int, int], ...]
    target_boundary_entries: SparseEntries
    negative_comparison_entries: SparseEntries
    source_boundary_entries: tuple[tuple[int, int], ...]
    source_boundary_zero: bool
    cone_boundary_zero: bool
    connector_returns_positive_source_cycle: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work139ConeReview:
    upstream_clean_review_digest: str
    upstream_review_source_sha256: str
    source_h2_basis_rank: int
    path_fan_chain_image_rank: int
    cone_cycle_count: int
    filler_support_histogram: tuple[tuple[int, int], ...]
    cycles: tuple[ConeCycleReview, ...]
    mapping_cone_required_not_literal_pair: bool
    connector_policy: str
    full_mapping_cone_homology_claimed: bool
    formal_fillers_are_native_cells: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LeanSurfaceReview:
    relative_path: str
    source_sha256: str
    line_count: int
    imports: tuple[str, ...]
    required_declarations: tuple[str, ...]
    required_declarations_present: bool
    proof_placeholders: tuple[str, ...]
    proof_placeholders_absent: bool
    axiom_print_targets: tuple[str, ...]
    generic_connecting_surface_present: bool
    work123_specialization_present: bool
    mapping_cone_sign_surface_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomWork140Review:
    identifier: str
    implementation_boundary: str
    forbidden_modules_imported: tuple[str, ...]
    generic: GenericCalculationReview
    work123: Work123Review
    cube4: CubeFourReview
    controls: AttachmentControlsReview
    work139_cone: Work139ConeReview
    lean_surface: LeanSurfaceReview
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    module_boundary: tuple[str, ...]
    production_identifier: str
    production_report_digest: str
    production_expected_digest: str
    production_source_sha256: str
    lean_source_sha256: str
    production_verifier_passes: bool
    production_attacks_pass: bool
    generic_constructor_exact: bool
    work123_exact: bool
    cube4_exact: bool
    controls_exact: bool
    work139_cone_equations_exact: bool
    work139_public_digest_exact: bool
    lean_surface_complete: bool
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PrimitiveRelativeFillerReview:
    identifier: str
    clean_room: CleanRoomWork140Review
    public_comparison: PublicArtifactComparison
    digest: str


def _attachment(
    identifier: str, *, c1_rank: int, c2_rank: int,
    relative_c3_rank: int, relative_c4_rank: int,
    d2: Matrix, d3: Matrix, d4: Matrix,
) -> AttachmentReview:
    from sage.all import ZZ, matrix

    if type(identifier) is not str or not identifier or any(
        type(rank) is not int or rank < 0
        for rank in (c1_rank, c2_rank, relative_c3_rank, relative_c4_rank)
    ):
        raise ValueError("invalid clean-room attachment type")
    d2m = _sage_matrix(d2, c1_rank, c2_rank)
    d3m = _sage_matrix(d3, c2_rank, relative_c3_rank)
    d4m = _sage_matrix(d4, relative_c3_rank, relative_c4_rank)
    if d2m * d3m != 0 or d3m * d4m != 0:
        raise ValueError("attachment maps do not form a chain complex")

    kernel2 = d2m.right_kernel_matrix()
    connecting = (
        matrix(ZZ, kernel2.transpose().solve_right(d3m))
        if kernel2.nrows() else matrix(ZZ, 0, relative_c3_rank)
    )
    kernel3 = d3m.right_kernel_matrix()
    d4_coordinates = (
        matrix(ZZ, kernel3.transpose().solve_right(d4m))
        if kernel3.nrows() else matrix(ZZ, 0, relative_c4_rank)
    )
    coordinate_replay = bool(
        kernel2.transpose() * connecting == d3m
        and kernel3.transpose() * d4_coordinates == d4m
    )
    relative_h3 = _cokernel(d4m)
    completed_h2 = _cokernel(connecting)
    completed_h3 = _cokernel(d4_coordinates)
    fills = completed_h2 == (0, ())
    exact = completed_h3 == (0, ())
    return _seal(AttachmentReview(
        identifier, c1_rank, c2_rank, relative_c3_rank, relative_c4_rank,
        d2, d3, d4,
        (int(d2m.rank()), int(d3m.rank()), int(d4m.rank())), True, True,
        kernel2.nrows(), (), relative_h3[0], relative_h3[1],
        completed_h2[0], completed_h2[1], completed_h3[0], completed_h3[1],
        _tuple_matrix(kernel2), _tuple_matrix(connecting),
        int(connecting.rank()), _smith_nonzero(connecting),
        _tuple_matrix(kernel3), _tuple_matrix(d4_coordinates), exact, fills,
        exact and fills, coordinate_replay, "",
    ))


def _generic_review() -> GenericCalculationReview:
    exact = _attachment(
        "review/generic/exact-unit-four-boundary",
        c1_rank=0, c2_rank=1, relative_c3_rank=2, relative_c4_rank=1,
        d2=(), d3=((1, 0),), d4=((0,), (1,)),
    )
    nonprimitive = _attachment(
        "review/generic/doubled-four-boundary",
        c1_rank=0, c2_rank=1, relative_c3_rank=2, relative_c4_rank=1,
        d2=(), d3=((1, 0),), d4=((0,), (2,)),
    )
    return _seal(GenericCalculationReview(
        exact, nonprimitive,
        exact.boundary_ranks == nonprimitive.boundary_ranks,
        nonprimitive.completed_h3_free_rank == 0
            and nonprimitive.completed_h3_torsion == (2,)
            and nonprimitive.relative_h3_free_rank == 1
            and nonprimitive.relative_h3_torsion == (2,),
        exact.connecting_is_integral_equivalence
            and not nonprimitive.connecting_is_integral_equivalence,
        "",
    ))


def _work123_fixture() -> tuple[Matrix, tuple[int, ...]]:
    relative = "apoly/bounded_globular_three_cell.py"
    d2 = _literal_assignment(relative, "D2_MATRIX")
    generator = _literal_assignment(relative, "D3_GENERATOR")
    if type(d2) is not tuple or type(generator) is not tuple:
        raise ValueError("Work123 source fixtures have changed type")
    return d2, generator


def _work123_review() -> Work123Review:
    d2, generator = _work123_fixture()
    attachment = _attachment(
        "work140/work123-primitive-shell",
        c1_rank=21, c2_rank=9, relative_c3_rank=1, relative_c4_rank=0,
        d2=d2, d3=tuple((value,) for value in generator), d4=((),),
    )
    content = 0
    for value in generator:
        content = gcd(content, abs(value))
    return _seal(Work123Review(
        _hash_path("apoly/bounded_globular_three_cell.py"), attachment,
        generator, content, 0, generator[0], (1,), generator,
        attachment.connecting_coordinates == ((1,),),
        content == 1 and attachment.connecting_smith == (1,)
            and attachment.connecting_coordinates == ((1,),),
        "",
    ))


def _cube_cells(dimension: int) -> tuple[tuple[CubeCell, ...], ...]:
    words = tuple(product((-1, 0, 1), repeat=dimension))
    return tuple(
        tuple(sorted(word for word in words if word.count(-1) == degree))
        for degree in range(dimension + 1)
    )


def _cube_boundaries(cells: tuple[tuple[CubeCell, ...], ...]) -> tuple[Matrix, ...]:
    boundaries = []
    for degree in range(1, len(cells)):
        target_index = {cell: index for index, cell in enumerate(cells[degree - 1])}
        rows = [[0] * len(cells[degree]) for _ in cells[degree - 1]]
        for column, cell in enumerate(cells[degree]):
            star_positions = tuple(
                position for position, value in enumerate(cell) if value == -1
            )
            for local_index, position in enumerate(star_positions):
                orientation = -1 if local_index % 2 else 1
                high = cell[:position] + (1,) + cell[position + 1:]
                low = cell[:position] + (0,) + cell[position + 1:]
                rows[target_index[high]][column] += orientation
                rows[target_index[low]][column] -= orientation
        boundaries.append(tuple(tuple(row) for row in rows))
    return tuple(boundaries)


def _first_unit_minor(matrix_: object) -> tuple[tuple[int, ...], int]:
    rank = int(matrix_.rank())
    for columns in combinations(range(matrix_.ncols()), rank):
        determinant = int(matrix_.matrix_from_columns(columns).determinant())
        if abs(determinant) == 1:
            return tuple(columns), determinant
    raise AssertionError("no integral unit maximal minor")


def _cube4_review() -> CubeFourReview:
    from sage.all import ZZ, matrix

    cells = _cube_cells(4)
    boundaries = _cube_boundaries(cells)
    matrices = tuple(matrix(ZZ, boundary) for boundary in boundaries)
    square = tuple(
        matrices[index - 1] * matrices[index] == 0
        for index in range(1, len(matrices))
    )
    attachment = _attachment(
        "work140/standard-four-cube-relative-to-two-skeleton",
        c1_rank=len(cells[1]), c2_rank=len(cells[2]),
        relative_c3_rank=len(cells[3]), relative_c4_rank=len(cells[4]),
        d2=boundaries[1], d3=boundaries[2], d4=boundaries[3],
    )
    connecting = matrix(ZZ, attachment.connecting_coordinates)
    columns, determinant = _first_unit_minor(connecting)
    return _seal(CubeFourReview(
        tuple(map(len, cells)), tuple(int(row.rank()) for row in matrices),
        tuple(bool(value) for value in square), attachment,
        tuple(int(value) for value in matrices[3].column(0)),
        columns, determinant, True, False, "",
    ))


def _controls_review(work123: Work123Review) -> AttachmentControlsReview:
    d2 = work123.attachment.d2
    generator = work123.d3_generator
    doubled = _attachment(
        "work140/control/doubled-shell",
        c1_rank=21, c2_rank=9, relative_c3_rank=1, relative_c4_rank=0,
        d2=d2, d3=tuple((2 * value,) for value in generator), d4=((),),
    )
    zero = _attachment(
        "work140/control/zero-shell",
        c1_rank=21, c2_rank=9, relative_c3_rank=1, relative_c4_rank=0,
        d2=d2, d3=tuple((0,) for _value in generator), d4=((),),
    )
    mutated = (-generator[0],) + generator[1:]
    residual = tuple(
        sum(row[column] * mutated[column] for column in range(9))
        for row in d2
    )
    rejected = False
    try:
        _attachment(
            "work140/control/broken-shell",
            c1_rank=21, c2_rank=9, relative_c3_rank=1, relative_c4_rank=0,
            d2=d2, d3=tuple((value,) for value in mutated), d4=((),),
        )
    except ValueError:
        rejected = True
    sign = _seal(RejectedAttachmentReview(
        "work140/control/one-sign-mutated-shell", mutated,
        tuple((index, value) for index, value in enumerate(residual) if value),
        rejected, "",
    ))
    return _seal(AttachmentControlsReview(
        doubled, zero, sign,
        doubled.boundary_ranks == work123.attachment.boundary_ranks,
        doubled.completed_h2_free_rank == 0
            and doubled.completed_h2_torsion == (2,),
        zero.completed_h2_free_rank == 1
            and zero.completed_h3_free_rank == 1,
        False, "",
    ))


def _sparse_chain(
    degree: int, point_count: int,
    terms: Iterable[tuple[Simplex, int]],
) -> SparseEntries:
    coefficients: Counter[Simplex] = Counter()
    for simplex, coefficient in terms:
        simplex = tuple(simplex)
        if (
            type(coefficient) is not int or len(simplex) != degree + 1
            or any(type(point) is not int or not 0 <= point < point_count
                   for point in simplex)
        ):
            raise ValueError("invalid clean-room Čech term")
        if any(left == right for left, right in zip(simplex, simplex[1:])):
            continue
        coefficients[simplex] += coefficient
    return tuple(sorted(
        (simplex, int(coefficient))
        for simplex, coefficient in coefficients.items() if coefficient
    ))


def _cech_boundary(
    degree: int, point_count: int, entries: SparseEntries,
) -> SparseEntries:
    return _sparse_chain(
        degree - 1, point_count,
        (
            (simplex[:index] + simplex[index + 1:],
             coefficient * (-1 if index % 2 else 1))
            for simplex, coefficient in entries
            for index in range(degree + 1)
        ),
    )


def _work139_cone_review() -> Work139ConeReview:
    from sage.all import ZZ, matrix, vector

    # This upstream module's clean builder imports neither Work139 production
    # module nor semantic_cech; it supplies independently reconstructed cycles.
    from . import native_declared_cech_review as upstream

    clean = upstream.build_clean_room_review()
    d2 = matrix(ZZ, 111, len(clean.native.cells))
    for column, cell in enumerate(clean.native.cells):
        for signed in cell[5]:
            d2[abs(signed) - 1, column] += 1 if signed > 0 else -1

    cycles = []
    histogram: Counter[int] = Counter()
    for witness in clean.path_fan.h2_images:
        filler = _sparse_chain(3, 50, witness.formal_filler_entries)
        target = _sparse_chain(2, 50, witness.target_cycle_entries)
        target_boundary = _cech_boundary(3, 50, filler)
        negative_comparison = _sparse_chain(
            2, 50, ((simplex, -coefficient) for simplex, coefficient in target),
        )
        first_component = _sparse_chain(
            2, 50, tuple(target_boundary) + tuple(negative_comparison),
        )
        source = vector(ZZ, len(clean.native.cells), {
            index: coefficient for index, coefficient in witness.source_cycle_entries
        })
        source_boundary = d2 * source
        source_boundary_entries = tuple(
            (index, int(value))
            for index, value in enumerate(source_boundary) if value
        )
        negative_source = tuple(
            (index, -coefficient)
            for index, coefficient in witness.source_cycle_entries
        )
        connector_positive = tuple(
            (index, -coefficient) for index, coefficient in negative_source
        ) == witness.source_cycle_entries
        histogram[len(filler)] += 1
        cycles.append(_seal(ConeCycleReview(
            witness.basis_index, filler, negative_source, target_boundary,
            negative_comparison, source_boundary_entries,
            not source_boundary_entries,
            not first_component and not source_boundary_entries,
            connector_positive, "",
        )))
    return _seal(Work139ConeReview(
        clean.digest, _hash_path("apoly/native_declared_cech_review.py"),
        clean.path_fan.native_h2_basis_rank,
        clean.path_fan.h2_chain_image_rank, len(cycles),
        tuple(sorted(histogram.items())), tuple(cycles), True,
        "Cone(F)_3 uses (w,-z); connecting is minus the source projection",
        False, False, "",
    ))


def _strip_lean_comments(source: str) -> str:
    previous = None
    while source != previous:
        previous = source
        source = re.sub(r"/-.*?-/", "", source, flags=re.DOTALL)
    return re.sub(r"--[^\n]*", "", source)


def _lean_surface_review() -> LeanSurfaceReview:
    relative = "env-lean/EnvLean/PrimitiveRelativeFiller.lean"
    path = _root() / relative
    source = path.read_text(encoding="utf-8")
    code = _strip_lean_comments(source)
    required = (
        "TwoSkeletonCompletion", "TwoSkeletonCompletion.BaseH2",
        "TwoSkeletonCompletion.RelativeH3",
        "TwoSkeletonCompletion.boundaryToCycles",
        "TwoSkeletonCompletion.boundaryToCycles_d₄",
        "TwoSkeletonCompletion.range_d₄_le_ker_boundaryToCycles",
        "TwoSkeletonCompletion.connecting",
        "TwoSkeletonCompletion.connecting_mk",
        "TwoSkeletonCompletion.ker_boundaryToCycles",
        "TwoSkeletonCompletion.ExactAtThree",
        "TwoSkeletonCompletion.FillsBaseH2",
        "TwoSkeletonCompletion.connecting_injective_of_exactAtThree",
        "TwoSkeletonCompletion.connecting_surjective_of_fillsBaseH2",
        "TwoSkeletonCompletion.connectingEquiv", "work123Completion",
        "work123_exactAtThree", "work123_fillsBaseH2",
        "work123RelativeGenerator", "work123PrimitiveCycle",
        "work123_connecting_generator", "work123ConnectingEquiv",
        "mappingConeBoundaryAtThree", "mappingCone_filler_cycle",
        "mappingCone_connecting_sign",
    )

    def declared(name: str) -> bool:
        short = name.split(".")[-1]
        return bool(re.search(
            rf"\b(?:abbrev|def|noncomputable\s+def|structure|theorem)\s+"
            rf"{re.escape(short)}\b", code,
        ))

    placeholders = tuple(sorted(set(re.findall(
        r"\b(?:sorry|admit|axiom)\b", code,
    ))))
    imports = tuple(re.findall(r"^import\s+([^\s]+)", code, flags=re.MULTILINE))
    prints = tuple(re.findall(
        r"#print\s+axioms\s+([^\s]+)", code, flags=re.MULTILINE,
    ))
    return _seal(LeanSurfaceReview(
        relative, hashlib.sha256(path.read_bytes()).hexdigest(),
        len(source.splitlines()), imports, required,
        all(declared(name) for name in required), placeholders, not placeholders,
        prints,
        bool(
            "R₃ ⧸ LinearMap.range completion.d₄" in code
            and "LinearMap.ker completion.d₃ = LinearMap.range completion.d₄"
                in code
            and "completion.connecting" in code
        ),
        bool(
            "work123Completion" in code
            and "work123_connecting_generator" in code
            and "work123ConnectingEquiv" in code
        ),
        bool(
            "(filler, -cycle)" in code
            and "mappingCone_connecting_sign" in code
            and "targetBoundary chain.1 + comparison chain.2" in code
        ), "",
    ))


@lru_cache(maxsize=1)
def _assemble_clean_room() -> CleanRoomWork140Review:
    generic = _generic_review()
    work123 = _work123_review()
    cube4 = _cube4_review()
    controls = _controls_review(work123)
    cone = _work139_cone_review()
    return _seal(CleanRoomWork140Review(
        REVIEW_IDENTIFIER + "/independent",
        "stdlib literal Work123 fixtures, independently generated cubical "
        "words, Sage exact integer linear algebra, and the clean Work139 reviewer",
        (), generic, work123, cube4, controls, cone, _lean_surface_review(),
        (
            "RelativeH3 = R3/im(d4) is distinct from ker(d3)/im(d4).",
            "Equal rational ranks do not imply an integral connecting equivalence.",
            "A cell count alone does not imply killing or exactness.",
            "The Work139 comparison is a mapping cone, not a literal pair inclusion.",
            "Formal Čech fillers are not native three-cells.",
            "The standard four-cube is not identified with partition-forest P4.",
        ), "",
    ))


def _attachment_sealed(row: object) -> bool:
    return _sealed(row, AttachmentReview) and row.coordinate_equations_replay


def _clean_room_valid(review: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(review, CleanRoomWork140Review)
        and review == _assemble_clean_room()
        and review.identifier == REVIEW_IDENTIFIER + "/independent"
        and review.forbidden_modules_imported == ()
        and _sealed(review.generic, GenericCalculationReview)
        and _attachment_sealed(review.generic.exact_unit_attachment)
        and _attachment_sealed(review.generic.nonprimitive_four_boundary)
        and review.generic.exact_unit_attachment.relative_h3_free_rank == 1
        and review.generic.exact_unit_attachment.relative_h3_torsion == ()
        and review.generic.exact_unit_attachment.completed_h3_free_rank == 0
        and review.generic.exact_unit_attachment.completed_h3_torsion == ()
        and review.generic.exact_unit_attachment.exact_at_new_three_chains
        and review.generic.exact_unit_attachment.fills_base_h2
        and review.generic.exact_unit_attachment.connecting_is_integral_equivalence
        and review.generic.nonprimitive_four_boundary.relative_h3_free_rank == 1
        and review.generic.nonprimitive_four_boundary.relative_h3_torsion == (2,)
        and review.generic.nonprimitive_four_boundary.completed_h3_torsion == (2,)
        and not review.generic.nonprimitive_four_boundary.exact_at_new_three_chains
        and not review.generic.nonprimitive_four_boundary.connecting_is_integral_equivalence
        and review.generic.same_rational_boundary_ranks
        and review.generic.nonprimitive_leaves_order_two_h3
        and review.generic.integral_equivalence_distinguishes_them
        and _sealed(review.work123, Work123Review)
        and review.work123.fixture_source_sha256
            == _hash_path("apoly/bounded_globular_three_cell.py")
        and _attachment_sealed(review.work123.attachment)
        and (review.work123.attachment.c1_rank,
             review.work123.attachment.c2_rank) == (21, 9)
        and review.work123.attachment.boundary_ranks == (8, 1, 0)
        and review.work123.attachment.base_h2_free_rank == 1
        and review.work123.attachment.relative_h3_free_rank == 1
        and review.work123.attachment.relative_h3_torsion == ()
        and review.work123.attachment.completed_h2_free_rank == 0
        and review.work123.attachment.completed_h3_free_rank == 0
        and review.work123.attachment.exact_at_new_three_chains
        and review.work123.attachment.fills_base_h2
        and review.work123.attachment.connecting_coordinates == ((1,),)
        and review.work123.attachment.connecting_smith == (1,)
        and review.work123.attachment.connecting_is_integral_equivalence
        and review.work123.generator_content_gcd == 1
        and review.work123.connecting_orientation_positive
        and review.work123.primitive_in_saturated_kernel
        and _sealed(review.cube4, CubeFourReview)
        and _attachment_sealed(review.cube4.attachment)
        and review.cube4.cell_counts == (16, 32, 24, 8, 1)
        and review.cube4.boundary_ranks == (15, 17, 7, 1)
        and review.cube4.square_zero_checks == (True, True, True)
        and review.cube4.attachment.base_h2_free_rank == 7
        and review.cube4.attachment.relative_h3_free_rank == 7
        and review.cube4.attachment.relative_h3_torsion == ()
        and review.cube4.attachment.completed_h2_free_rank == 0
        and review.cube4.attachment.completed_h3_free_rank == 0
        and review.cube4.attachment.exact_at_new_three_chains
        and review.cube4.attachment.fills_base_h2
        and review.cube4.attachment.connecting_rank == 7
        and review.cube4.attachment.connecting_smith == (1,) * 7
        and review.cube4.attachment.connecting_is_integral_equivalence
        and abs(review.cube4.connecting_unit_minor_determinant) == 1
        and review.cube4.independently_generated
        and not review.cube4.partition_forest_identification_claimed
        and _sealed(review.controls, AttachmentControlsReview)
        and _attachment_sealed(review.controls.doubled)
        and _attachment_sealed(review.controls.zero)
        and _sealed(review.controls.sign_mutation, RejectedAttachmentReview)
        and review.controls.doubled_rational_ranks_unchanged
        and review.controls.doubled.completed_h2_free_rank == 0
        and review.controls.doubled.completed_h2_torsion == (2,)
        and not review.controls.doubled.connecting_is_integral_equivalence
        and review.controls.doubled_leaves_order_two_h2
        and review.controls.zero.completed_h2_free_rank == 1
        and review.controls.zero.completed_h3_free_rank == 1
        and review.controls.zero.relative_h3_free_rank == 1
        and review.controls.zero_attachment_creates_h3
        and review.controls.sign_mutation.rejected_before_relative_map
        and bool(review.controls.sign_mutation.d2_d3_residual_entries)
        and not review.controls.cell_count_alone_implies_killing
        and _sealed(review.work139_cone, Work139ConeReview)
        and all(_sealed(row, ConeCycleReview)
                for row in review.work139_cone.cycles)
        and review.work139_cone.upstream_review_source_sha256
            == _hash_path("apoly/native_declared_cech_review.py")
        and review.work139_cone.source_h2_basis_rank == 21
        and review.work139_cone.path_fan_chain_image_rank == 2
        and review.work139_cone.cone_cycle_count == 21
        and review.work139_cone.filler_support_histogram == ((0, 19), (6, 2))
        and all(row.source_boundary_zero and not row.source_boundary_entries
                and row.cone_boundary_zero
                and row.connector_returns_positive_source_cycle
                for row in review.work139_cone.cycles)
        and review.work139_cone.mapping_cone_required_not_literal_pair
        and not review.work139_cone.full_mapping_cone_homology_claimed
        and not review.work139_cone.formal_fillers_are_native_cells
        and _sealed(review.lean_surface, LeanSurfaceReview)
        and review.lean_surface.source_sha256
            == _hash_path(review.lean_surface.relative_path)
        and review.lean_surface.required_declarations_present
        and review.lean_surface.proof_placeholders_absent
        and review.lean_surface.generic_connecting_surface_present
        and review.lean_surface.work123_specialization_present
        and review.lean_surface.mapping_cone_sign_surface_present
        and len(review.retained_nonclaims) == 6
    ))


def build_clean_room_review() -> CleanRoomWork140Review:
    result = _assemble_clean_room()
    if not _clean_room_valid(result):
        raise AssertionError("invalid clean-room Work140 reconstruction")
    return result


def _attachment_payload(row: object) -> tuple[object, ...]:
    return (
        row.identifier, row.c1_rank, row.c2_rank, row.relative_c3_rank,
        row.relative_c4_rank, row.d2, row.d3, row.d4, row.boundary_ranks,
        row.d2_d3_zero, row.d3_d4_zero, row.base_h2_free_rank,
        row.base_h2_torsion, row.relative_h3_free_rank,
        row.relative_h3_torsion, row.completed_h2_free_rank,
        row.completed_h2_torsion, row.completed_h3_free_rank,
        row.completed_h3_torsion, row.kernel_d2_basis,
        row.connecting_coordinates, row.connecting_rank, row.connecting_smith,
        row.kernel_d3_basis, row.d4_kernel_coordinates,
        row.exact_at_new_three_chains, row.fills_base_h2,
        row.connecting_is_integral_equivalence,
    )


def _clean_attachment_payload(row: AttachmentReview) -> tuple[object, ...]:
    return _attachment_payload(row)


@lru_cache(maxsize=1)
def review_public_artifacts() -> PrimitiveRelativeFillerReview:
    """Import Work140 only after completing the independent reconstruction."""

    from . import bounded_globular_three_cell as work123_public
    from . import native_declared_cech as work139_public
    from . import primitive_relative_filler as production

    clean = build_clean_room_review()
    report = production.build_work140_primitive_relative_report()

    generic_rows = []
    for expected in (
        clean.generic.exact_unit_attachment,
        clean.generic.nonprimitive_four_boundary,
    ):
        public = production.build_relative_attachment(
            expected.identifier, c1_rank=expected.c1_rank,
            c2_rank=expected.c2_rank,
            relative_c3_rank=expected.relative_c3_rank,
            relative_c4_rank=expected.relative_c4_rank,
            d2=expected.d2, d3=expected.d3, d4=expected.d4,
        )
        generic_rows.append(_attachment_payload(public)
                            == _clean_attachment_payload(expected))
    generic_exact = all(generic_rows)

    work123 = report.work123
    independent_work123 = clean.work123
    work123_exact = (
        _attachment_payload(work123.attachment)
            == _clean_attachment_payload(independent_work123.attachment)
        and work123.d3_generator == independent_work123.d3_generator
        and work123.split_retraction_coordinate
            == independent_work123.split_retraction_coordinate
        and work123.split_retraction_value
            == independent_work123.split_retraction_value
        and work123.relative_generator == independent_work123.relative_generator
        and work123.connecting_generator_image
            == independent_work123.connecting_generator_image
        and work123.connecting_orientation_positive
            == independent_work123.connecting_orientation_positive
        and work123.work123_shadow_digest
            == work123_public.build_bounded_cellular_shadow().shadow_digest
    )

    cube = report.cube4
    independent_cube = clean.cube4
    cube_exact = (
        cube.cell_counts == independent_cube.cell_counts
        and cube.boundary_ranks == independent_cube.boundary_ranks
        and cube.square_zero_checks == independent_cube.square_zero_checks
        and _attachment_payload(cube.attachment)
            == _clean_attachment_payload(independent_cube.attachment)
        and cube.d4_generator == independent_cube.d4_generator
        and cube.connecting_unit_minor_columns
            == independent_cube.connecting_unit_minor_columns
        and cube.connecting_unit_minor_determinant
            == independent_cube.connecting_unit_minor_determinant
        and cube.independently_generated == independent_cube.independently_generated
        and cube.partition_forest_identification_claimed
            == independent_cube.partition_forest_identification_claimed
    )

    controls = report.controls
    independent_controls = clean.controls
    controls_exact = (
        _attachment_payload(controls.doubled)
            == _clean_attachment_payload(independent_controls.doubled)
        and _attachment_payload(controls.zero)
            == _clean_attachment_payload(independent_controls.zero)
        and (
            controls.sign_mutation.identifier,
            controls.sign_mutation.candidate_d3_generator,
            controls.sign_mutation.d2_d3_residual_entries,
            controls.sign_mutation.rejected_before_relative_map,
        ) == (
            independent_controls.sign_mutation.identifier,
            independent_controls.sign_mutation.candidate_d3_generator,
            independent_controls.sign_mutation.d2_d3_residual_entries,
            independent_controls.sign_mutation.rejected_before_relative_map,
        )
        and controls.doubled_rational_ranks_unchanged
            == independent_controls.doubled_rational_ranks_unchanged
        and controls.doubled_leaves_order_two_h2
            == independent_controls.doubled_leaves_order_two_h2
        and controls.zero_attachment_creates_h3
            == independent_controls.zero_attachment_creates_h3
        and controls.cell_count_alone_implies_killing
            == independent_controls.cell_count_alone_implies_killing
    )

    public_cone = report.work139_cone
    independent_cone = clean.work139_cone
    public_cycles = tuple((
        row.basis_index, row.target_filler_entries,
        row.negative_source_cycle_entries, row.target_boundary_entries,
        row.negative_comparison_entries, row.source_boundary_zero,
        row.cone_boundary_zero, row.connector_returns_positive_source_cycle,
    ) for row in public_cone.cycles)
    clean_cycles = tuple((
        row.basis_index, row.target_filler_entries,
        row.negative_source_cycle_entries, row.target_boundary_entries,
        row.negative_comparison_entries, row.source_boundary_zero,
        row.cone_boundary_zero, row.connector_returns_positive_source_cycle,
    ) for row in independent_cone.cycles)
    cone_exact = (
        public_cone.source_h2_basis_rank == independent_cone.source_h2_basis_rank
        and public_cone.path_fan_chain_image_rank
            == independent_cone.path_fan_chain_image_rank
        and public_cone.cone_cycle_count == independent_cone.cone_cycle_count
        and public_cone.filler_support_histogram
            == independent_cone.filler_support_histogram
        and public_cycles == clean_cycles
        and public_cone.mapping_cone_required_not_literal_pair
            == independent_cone.mapping_cone_required_not_literal_pair
        and public_cone.connector_policy == independent_cone.connector_policy
        and public_cone.full_mapping_cone_homology_claimed
            == independent_cone.full_mapping_cone_homology_claimed
        and public_cone.formal_fillers_are_native_cells
            == independent_cone.formal_fillers_are_native_cells
    )
    work139_report = work139_public.build_work139_native_cech_report()
    work139_digest_exact = public_cone.work139_report_digest == work139_report.digest

    production_valid = production.verify_work140_primitive_relative_report(
        report, replay_sources=True,
    )
    production_attacks = all(
        passed for _label, passed in production.focused_attacks(report)
    )
    lean_complete = bool(
        clean.lean_surface.required_declarations_present
        and clean.lean_surface.proof_placeholders_absent
        and clean.lean_surface.generic_connecting_surface_present
        and clean.lean_surface.work123_specialization_present
        and clean.lean_surface.mapping_cone_sign_surface_present
    )
    all_match = all((
        production_valid, production_attacks, generic_exact, work123_exact, cube_exact,
        controls_exact, cone_exact, work139_digest_exact, lean_complete,
        report.digest == production.EXPECTED_REPORT_DIGEST,
    ))
    comparison = _seal(PublicArtifactComparison(
        ("apoly.primitive_relative_filler",
         "EnvLean.PrimitiveRelativeFiller"),
        report.identifier, report.digest, production.EXPECTED_REPORT_DIGEST,
        _hash_path("apoly/primitive_relative_filler.py"),
        _hash_path("env-lean/EnvLean/PrimitiveRelativeFiller.lean"),
        bool(production_valid), bool(production_attacks),
        bool(generic_exact), bool(work123_exact),
        bool(cube_exact), bool(controls_exact), bool(cone_exact),
        bool(work139_digest_exact), lean_complete, bool(all_match), "",
    ))
    return _seal(PrimitiveRelativeFillerReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def build_primitive_relative_filler_review() -> PrimitiveRelativeFillerReview:
    return review_public_artifacts()


def verify_primitive_relative_filler_review(
    review: object, *, enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        expected = review_public_artifacts()
        comparison = review.public_comparison
        return (
            _sealed(review, PrimitiveRelativeFillerReview)
            and review == expected
            and review.identifier == REVIEW_IDENTIFIER
            and _clean_room_valid(review.clean_room)
            and _sealed(comparison, PublicArtifactComparison)
            and comparison.production_report_digest
                == comparison.production_expected_digest
            and comparison.production_source_sha256
                == _hash_path("apoly/primitive_relative_filler.py")
            and comparison.lean_source_sha256
                == _hash_path("env-lean/EnvLean/PrimitiveRelativeFiller.lean")
            and comparison.production_verifier_passes
            and comparison.production_attacks_pass
            and comparison.generic_constructor_exact
            and comparison.work123_exact
            and comparison.cube4_exact
            and comparison.controls_exact
            and comparison.work139_cone_equations_exact
            and comparison.work139_public_digest_exact
            and comparison.lean_surface_complete
            and comparison.all_public_artifacts_match
            and (not enforce_release_digest or (
                bool(EXPECTED_REVIEW_DIGEST)
                and review.digest == EXPECTED_REVIEW_DIGEST
            ))
        )

    return _fails_closed(check)


def _with_clean(
    report: PrimitiveRelativeFillerReview, clean: CleanRoomWork140Review,
) -> PrimitiveRelativeFillerReview:
    return _seal(replace(report, clean_room=clean, digest=""))


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    report = review_public_artifacts()
    clean = report.clean_room

    bad_generic_attachment = _seal(replace(
        clean.generic.nonprimitive_four_boundary,
        completed_h3_torsion=(), exact_at_new_three_chains=True,
        connecting_is_integral_equivalence=True, digest="",
    ))
    bad_generic = _seal(replace(
        clean.generic, nonprimitive_four_boundary=bad_generic_attachment,
        digest="",
    ))
    generic_report = _with_clean(report, _seal(replace(
        clean, generic=bad_generic, digest="",
    )))

    bad_work_attachment = _seal(replace(
        clean.work123.attachment, connecting_coordinates=((-1,),), digest="",
    ))
    bad_work = _seal(replace(
        clean.work123, attachment=bad_work_attachment,
        connecting_orientation_positive=False, digest="",
    ))
    work_report = _with_clean(report, _seal(replace(
        clean, work123=bad_work, digest="",
    )))

    bad_cube = _seal(replace(
        clean.cube4, connecting_unit_minor_determinant=2, digest="",
    ))
    cube_report = _with_clean(report, _seal(replace(
        clean, cube4=bad_cube, digest="",
    )))

    bad_doubled_attachment = _seal(replace(
        clean.controls.doubled, completed_h2_torsion=(),
        connecting_is_integral_equivalence=True, digest="",
    ))
    bad_doubled_controls = _seal(replace(
        clean.controls, doubled=bad_doubled_attachment, digest="",
    ))
    doubled_report = _with_clean(report, _seal(replace(
        clean, controls=bad_doubled_controls, digest="",
    )))

    bad_zero_attachment = _seal(replace(
        clean.controls.zero, completed_h3_free_rank=0, digest="",
    ))
    bad_zero_controls = _seal(replace(
        clean.controls, zero=bad_zero_attachment, digest="",
    ))
    zero_report = _with_clean(report, _seal(replace(
        clean, controls=bad_zero_controls, digest="",
    )))

    bad_sign = _seal(replace(
        clean.controls.sign_mutation, rejected_before_relative_map=False,
        digest="",
    ))
    bad_sign_controls = _seal(replace(
        clean.controls, sign_mutation=bad_sign, digest="",
    ))
    sign_report = _with_clean(report, _seal(replace(
        clean, controls=bad_sign_controls, digest="",
    )))

    first_cycle = _seal(replace(
        clean.work139_cone.cycles[0], source_boundary_zero=False,
        cone_boundary_zero=False, digest="",
    ))
    cycle_rows = (first_cycle,) + clean.work139_cone.cycles[1:]
    bad_source_cone = _seal(replace(
        clean.work139_cone, cycles=cycle_rows, digest="",
    ))
    source_report = _with_clean(report, _seal(replace(
        clean, work139_cone=bad_source_cone, digest="",
    )))

    suppressed_cycle = _seal(replace(
        clean.work139_cone.cycles[0], negative_source_cycle_entries=(),
        connector_returns_positive_source_cycle=False, digest="",
    ))
    suppressed_rows = (suppressed_cycle,) + clean.work139_cone.cycles[1:]
    suppressed_cone = _seal(replace(
        clean.work139_cone, cycles=suppressed_rows, digest="",
    ))
    suppressed_report = _with_clean(report, _seal(replace(
        clean, work139_cone=suppressed_cone, digest="",
    )))

    sign_cycle = _seal(replace(
        clean.work139_cone.cycles[0],
        connector_returns_positive_source_cycle=False, digest="",
    ))
    sign_rows = (sign_cycle,) + clean.work139_cone.cycles[1:]
    bad_cone_sign = _seal(replace(
        clean.work139_cone, cycles=sign_rows,
        mapping_cone_required_not_literal_pair=False, digest="",
    ))
    cone_sign_report = _with_clean(report, _seal(replace(
        clean, work139_cone=bad_cone_sign, digest="",
    )))

    full_homology_cone = _seal(replace(
        clean.work139_cone, full_mapping_cone_homology_claimed=True,
        digest="",
    ))
    full_homology_report = _with_clean(report, _seal(replace(
        clean, work139_cone=full_homology_cone, digest="",
    )))

    bad_public = _seal(replace(
        report.public_comparison, all_public_artifacts_match=False, digest="",
    ))
    public_report = _seal(replace(
        report, public_comparison=bad_public, digest="",
    ))

    candidates = (
        ("nonprimitive d4 torsion erased", generic_report),
        ("Work123 connector orientation reversed", work_report),
        ("Q4 unit minor changed to nonunit", cube_report),
        ("doubled shell promoted to equivalence", doubled_report),
        ("zero attachment claimed exact", zero_report),
        ("broken sign shell accepted", sign_report),
        ("native source-cycle closure removed", source_report),
        ("cone source component suppressed", suppressed_report),
        ("mapping-cone connector sign/literal-pair mutation", cone_sign_report),
        ("full mapping-cone homology illicitly promoted", full_homology_report),
        ("public comparison mutation", public_report),
    )
    return tuple((label, not verify_primitive_relative_filler_review(
        candidate, enforce_release_digest=False,
    )) for label, candidate in candidates)


def self_check() -> bool:
    report = review_public_artifacts()
    return (
        verify_primitive_relative_filler_review(
            report, enforce_release_digest=bool(EXPECTED_REVIEW_DIGEST),
        )
        and all(passed for _label, passed in focused_attack_check())
    )


if __name__ == "__main__":
    result = review_public_artifacts()
    print("work140-clean-review", result.digest, self_check())
    print("Work123", result.clean_room.work123.attachment.connecting_coordinates)
    print("Q4", result.clean_room.cube4.attachment.connecting_smith)
    print("cone", result.clean_room.work139_cone.filler_support_histogram)
