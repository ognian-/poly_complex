"""Work 149: the fine-color -> coarse-color -> neutral ``P4`` tower.

The module constructs the arrow deliberately deferred by Work 148.  The
duplicate ``01b`` lineage is sent to the coarse ``01`` lineage, with the
orientation sign induced by reordering pending axes.  This produces a
degreewise-surjective chain map.  Its composite with coarse color forgetting
is literally the previously frozen direct fine-to-neutral map in every
degree.

The same map restricts to the two Work-148 neutral kernels.  The restriction
fits into a second degreewise short exact sequence and sends the fine
order-two connecting representative exactly to the coarse one.  Equation
evidence remains distinct from a supplied comparison 2-cell.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import colored_factorization_fibers as w144
from . import colored_p4_refinements as w148
from . import integral_chain as ic
from . import operation_fold as of


__all__ = [
    "WORK149_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "LinearDegreeMap", "FineCoarseAdapter", "KernelExtension",
    "ConnectingNaturality", "UnsignedControl", "WrongAxisControl",
    "Work149ColoredP4TowerReport", "SOURCE_PINS",
    "build_work149_colored_p4_tower_report",
    "verify_work149_colored_p4_tower_report", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]

WORK149_IDENTIFIER = "Coh_poly/work149-colored-p4-tower/v1"
EXPECTED_REPORT_DIGEST = "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        148, "apoly/colored_p4_refinements.py",
        "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205",
        "Coh_poly/work148-colored-p4-refinements/v1",
        "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02",
    ),
    ArtifactPin(
        148, "apoly/colored_p4_refinements_review.py",
        "1befb7f05dc61af4afbbe1cd1051772de2043648f340064f6bc6e72096601c9e",
        "Coh_poly/work148-colored-p4-clean-review/v1",
        "e972a3714de178faedc44591a1c243ec4cd1f0db51f2c3c8cac5faa37bed32e8",
    ),
    ArtifactPin(
        146, "env-lean/EnvLean/TypedDefectLadder.lean",
        "d0346b2bc1c633e99915674bf4c665eabcbb92ef826a2d555f9e195748296759",
        "EnvLean.TypedDefectLadder",
        "formal-source-pin",
    ),
)


@dataclass(frozen=True, slots=True)
class LinearDegreeMap:
    degree: int
    matrix: Matrix
    source_rank: int
    target_rank: int
    matrix_rank: int
    surjective: bool
    injective: bool
    matrix_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class FineCoarseAdapter:
    identifier: str
    axis_map: tuple[int, ...]
    degree_maps: tuple[LinearDegreeMap, ...]
    signed_basis_map: bool
    chain_squares: tuple[bool, ...]
    degreewise_surjective: bool
    degreewise_injective: bool
    coefficient_source: str
    coefficient_target: str
    coefficient_map: str
    direct_composite_equalities: tuple[bool, ...]
    direct_composite_residual_nonzeros: tuple[int, ...]
    nonidentity_degrees: tuple[int, ...]
    supplied_comparison_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class KernelExtension:
    identifier: str
    fine_to_coarse_fiber: w148.KernelComplex
    restricted_degree_maps: tuple[LinearDegreeMap, ...]
    restricted_chain_squares: tuple[bool, ...]
    restricted_degreewise_surjective: bool
    fiber_to_fine_kernel_degrees: tuple[LinearDegreeMap, ...]
    inclusion_chain_squares: tuple[bool, ...]
    inclusion_degreewise_injective: bool
    restriction_kills_inclusion: tuple[bool, ...]
    exact_rank_checks: tuple[bool, ...]
    cokernel_chain_ranks: tuple[int, ...]
    short_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ConnectingNaturality:
    identifier: str
    target_cycle: tuple[tuple[int, int], ...]
    fine_lift_maps_to_coarse_lift: bool
    fine_boundary_maps_to_coarse_boundary: bool
    fine_kernel_defect_maps_to_coarse_defect: bool
    target_vertical_map: str
    fine_defect_order: int
    coarse_defect_order: int
    restricted_h1_map_rank: int
    restricted_h1_surjective: bool
    torsion_generator_maps_nontrivially: bool
    connecting_square_commutes: bool
    representative_naturality_checked: bool
    supplied_naturality_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class UnsignedControl:
    identifier: str
    residual_nonzeros_by_positive_degree: tuple[int, ...]
    degree_one_accidentally_commutes: bool
    higher_degrees_fail: bool
    chain_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class WrongAxisControl:
    identifier: str
    axis_map: tuple[int, ...]
    missing_target_cells_by_degree: tuple[int, ...]
    forced_zero_residual_nonzeros_by_positive_degree: tuple[int, ...]
    ill_typed: bool
    chain_map_after_forced_zero: bool
    promoted_as_arrow: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work149ColoredP4TowerReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    work148_report_digest: str
    fine_to_coarse: FineCoarseAdapter
    coarse_to_neutral_identifier: str
    direct_fine_to_neutral_identifier: str
    kernel_extension: KernelExtension
    connecting_naturality: ConnectingNaturality
    unsigned_control: UnsignedControl
    wrong_axis_control: WrongAxisControl
    composition_triangle_commutes: bool
    nontrivial_commuting_square_present: bool
    formal_theorem_names: tuple[str, ...]
    supplied_higher_cell_count: int
    global_adapter_category_claimed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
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


def _tuple_matrix(value) -> Matrix:
    return tuple(tuple(int(entry) for entry in row) for row in value.rows())


def _sage(entries: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix

    if rows == 0:
        return matrix(ZZ, 0, columns)
    if columns == 0:
        return matrix(ZZ, rows, 0)
    return matrix(ZZ, entries)


def _sparse_to_vector(rank: int, entries: tuple[tuple[int, int], ...]):
    from sage.all import ZZ, vector

    result = vector(ZZ, rank)
    for index, coefficient in entries:
        result[index] = coefficient
    return result


def _permutation_sign(sequence: tuple[int, ...]) -> int:
    canonical = tuple(sorted(sequence))
    if len(canonical) != len(set(canonical)):
        raise ValueError("two fine axes collapse inside one admitted cell")
    positions = {value: index for index, value in enumerate(canonical)}
    word = tuple(positions[value] for value in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _axis_map(
    fine: w148.ColoredP4Refinement, coarse: w148.ColoredP4Refinement,
) -> tuple[int, ...]:
    coarse_by_endpoint = {
        endpoints: index for index, (_name, endpoints)
        in enumerate(coarse.edge_lineages)
    }
    return tuple(coarse_by_endpoint[endpoints]
                 for _name, endpoints in fine.edge_lineages)


def _raw_maps(
    fine: w148.ColoredP4Refinement, coarse: w148.ColoredP4Refinement,
    axis_map: tuple[int, ...], *, unsigned: bool = False,
    missing_to_zero: bool = False,
) -> tuple[tuple[Matrix, ...], tuple[int, ...]]:
    matrices = []
    missing_counts = []
    for degree, source_cells in enumerate(fine.colored_complex.cells):
        target_cells = coarse.colored_complex.cells[degree]
        target_index = {
            (cell.state, cell.pending_axis_indices): index
            for index, cell in enumerate(target_cells)
        }
        entries = [[0] * len(source_cells) for _ in target_cells]
        missing = 0
        for column, cell in enumerate(source_cells):
            sequence = tuple(axis_map[index]
                             for index in cell.pending_axis_indices)
            key = (cell.state, tuple(sorted(sequence)))
            if key not in target_index:
                missing += 1
                if missing_to_zero:
                    continue
                raise ValueError("fine cell has no typed coarse image")
            entries[target_index[key]][column] = (
                1 if unsigned else _permutation_sign(sequence)
            )
        matrices.append(tuple(tuple(row) for row in entries))
        missing_counts.append(missing)
    return tuple(matrices), tuple(missing_counts)


def _linear_degree_maps(
    matrices: tuple[Matrix, ...], *,
    source_ranks: tuple[int, ...] | None = None,
    target_ranks: tuple[int, ...] | None = None,
) -> tuple[LinearDegreeMap, ...]:
    result = []
    for degree, entries in enumerate(matrices):
        source_rank = (source_ranks[degree] if source_ranks is not None
                       else len(entries[0]) if entries else 0)
        target_rank = (target_ranks[degree] if target_ranks is not None
                       else len(entries))
        value = _sage(entries, target_rank, source_rank)
        rank = int(value.rank())
        result.append(_seal(LinearDegreeMap(
            degree, entries, source_rank, target_rank, rank,
            rank == target_rank, rank == source_rank, _digest(entries), "",
        )))
    return tuple(result)


def _chain_residuals(
    maps: tuple[Matrix, ...], source_boundaries: tuple[Matrix, ...],
    target_boundaries: tuple[Matrix, ...], *,
    source_ranks: tuple[int, ...] | None = None,
    target_ranks: tuple[int, ...] | None = None,
) -> tuple[tuple[bool, ...], tuple[int, ...]]:
    from sage.all import ZZ, matrix

    source_ranks = source_ranks or tuple(
        len(maps[degree][0]) if maps[degree] else 0
        for degree in range(len(maps))
    )
    target_ranks = target_ranks or tuple(len(maps[degree])
                                         for degree in range(len(maps)))
    values = tuple(_sage(maps[degree], target_ranks[degree], source_ranks[degree])
                   for degree in range(len(maps)))
    booleans = []
    counts = []
    for degree in range(1, len(maps)):
        source_d = _sage(source_boundaries[degree - 1],
                         source_ranks[degree - 1], source_ranks[degree])
        target_d = _sage(target_boundaries[degree - 1],
                         target_ranks[degree - 1], target_ranks[degree])
        residual = target_d * values[degree] - values[degree - 1] * source_d
        booleans.append(residual == 0)
        counts.append(sum(entry != 0 for entry in residual.list()))
    return tuple(booleans), tuple(counts)


def _build_adapter(
    work148: w148.Work148ColoredP4Report,
) -> tuple[FineCoarseAdapter, tuple[w144.ForgetfulDegreeMap, ...]]:
    fine, coarse = work148.fine, work148.coarse
    axis_map = _axis_map(fine, coarse)
    matrices, missing = _raw_maps(fine, coarse, axis_map)
    if any(missing):
        raise AssertionError("canonical fine-to-coarse map became ill-typed")
    degree_maps = _linear_degree_maps(matrices)
    chain_squares, residuals = _chain_residuals(
        matrices, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
    )
    direct_equalities = []
    direct_residuals = []
    for degree, row in enumerate(degree_maps):
        fine_to_coarse = _sage(
            row.matrix, row.target_rank, row.source_rank,
        )
        coarse_to_neutral = _sage(
            coarse.forgetting_degrees[degree].matrix,
            coarse.forgetting_degrees[degree].target_rank,
            coarse.forgetting_degrees[degree].source_rank,
        )
        direct = _sage(
            fine.forgetting_degrees[degree].matrix,
            fine.forgetting_degrees[degree].target_rank,
            fine.forgetting_degrees[degree].source_rank,
        )
        residual = coarse_to_neutral * fine_to_coarse - direct
        direct_equalities.append(residual == 0)
        direct_residuals.append(sum(entry != 0 for entry in residual.list()))
    signed_basis = all(
        sum(entries[row][column] != 0 for row in range(len(entries))) == 1
        and abs(sum(entries[row][column] for row in range(len(entries)))) == 1
        for entries in matrices for column in range(len(entries[0]))
    )
    adapter = _seal(FineCoarseAdapter(
        "work149/fine-to-coarse-colored-p4", axis_map, degree_maps,
        signed_basis, chain_squares,
        all(row.surjective for row in degree_maps),
        all(row.injective for row in degree_maps), "Z", "Z", "id_Z",
        tuple(direct_equalities), tuple(direct_residuals),
        tuple(row.degree for row in degree_maps
              if row.source_rank != row.target_rank), 0, "",
    ))
    work144_maps = tuple(of._seal(w144.ForgetfulDegreeMap(
        row.degree, row.matrix, row.source_rank, row.target_rank,
        row.matrix_rank, signed_basis, "",
    )) for row in degree_maps)
    if not all(chain_squares) or any(residuals):
        raise AssertionError("fine-to-coarse chain squares failed")
    return adapter, work144_maps


def _coordinate_map(source_basis: w148.KernelDegree,
                    target_basis: w148.KernelDegree, ambient_map: LinearDegreeMap):
    from sage.all import ZZ, matrix

    source = _sage(source_basis.basis_matrix, source_basis.source_rank,
                   source_basis.rank)
    target = _sage(target_basis.basis_matrix, target_basis.source_rank,
                   target_basis.rank)
    ambient = _sage(ambient_map.matrix, ambient_map.target_rank,
                    ambient_map.source_rank)
    image = ambient * source
    if target.ncols() == 0 or source.ncols() == 0:
        coordinates = matrix(ZZ, target.ncols(), source.ncols())
    else:
        rational = target.solve_right(image)
        if any(value.denominator() != 1 for value in rational.list()):
            raise AssertionError("restricted kernel map is nonintegral")
        coordinates = matrix(ZZ, rational)
    if target * coordinates != image:
        raise AssertionError("restricted kernel map does not replay")
    return coordinates


def _build_kernel_extension(
    work148: w148.Work148ColoredP4Report, adapter: FineCoarseAdapter,
    work144_maps: tuple[w144.ForgetfulDegreeMap, ...],
) -> tuple[KernelExtension, tuple]:
    from sage.all import ZZ, matrix

    fine, coarse = work148.fine, work148.coarse
    fiber = w148._kernel_complex(
        "work149/fine-to-coarse-colored-p4", fine.colored_complex, work144_maps,
    )
    restricted_values = tuple(_coordinate_map(
        fine.kernel.degrees[degree], coarse.kernel.degrees[degree],
        adapter.degree_maps[degree],
    ) for degree in range(4))
    restricted = _linear_degree_maps(
        tuple(_tuple_matrix(value) for value in restricted_values),
        source_ranks=fine.kernel.chain_ranks,
        target_ranks=coarse.kernel.chain_ranks,
    )
    restricted_squares, restricted_residuals = _chain_residuals(
        tuple(row.matrix for row in restricted), fine.kernel.boundaries,
        coarse.kernel.boundaries, source_ranks=fine.kernel.chain_ranks,
        target_ranks=coarse.kernel.chain_ranks,
    )
    inclusion_values = []
    for degree in range(4):
        fine_basis = _sage(
            fine.kernel.degrees[degree].basis_matrix,
            fine.kernel.degrees[degree].source_rank,
            fine.kernel.degrees[degree].rank,
        )
        fiber_basis = _sage(
            fiber.degrees[degree].basis_matrix,
            fiber.degrees[degree].source_rank,
            fiber.degrees[degree].rank,
        )
        if fine_basis.ncols() == 0 or fiber_basis.ncols() == 0:
            coordinates = matrix(ZZ, fine_basis.ncols(), fiber_basis.ncols())
        else:
            rational = fine_basis.solve_right(fiber_basis)
            if any(value.denominator() != 1 for value in rational.list()):
                raise AssertionError("fiber inclusion is nonintegral")
            coordinates = matrix(ZZ, rational)
        if fine_basis * coordinates != fiber_basis:
            raise AssertionError("fiber inclusion does not replay")
        inclusion_values.append(coordinates)
    inclusions = _linear_degree_maps(
        tuple(_tuple_matrix(value) for value in inclusion_values),
        source_ranks=fiber.chain_ranks, target_ranks=fine.kernel.chain_ranks,
    )
    inclusion_squares, inclusion_residuals = _chain_residuals(
        tuple(row.matrix for row in inclusions), fiber.boundaries,
        fine.kernel.boundaries, source_ranks=fiber.chain_ranks,
        target_ranks=fine.kernel.chain_ranks,
    )
    kills = tuple(restricted_values[degree] * inclusion_values[degree] == 0
                  for degree in range(4))
    exact_ranks = tuple(
        inclusion_values[degree].rank() + restricted_values[degree].rank()
            == restricted_values[degree].ncols()
        and inclusion_values[degree].rank() == inclusion_values[degree].ncols()
        for degree in range(4)
    )
    extension = _seal(KernelExtension(
        "work149/kernel-extension", fiber, restricted, restricted_squares,
        all(row.surjective for row in restricted), inclusions,
        inclusion_squares, all(row.injective for row in inclusions), kills,
        exact_ranks,
        tuple(row.target_rank - row.matrix_rank for row in restricted),
        all(restricted_squares) and not any(restricted_residuals)
            and all(inclusion_squares) and not any(inclusion_residuals)
            and all(kills) and all(exact_ranks)
            and all(row.surjective for row in restricted)
            and all(row.injective for row in inclusions),
        "",
    ))
    return extension, restricted_values


def _naturality(
    work148: w148.Work148ColoredP4Report, adapter: FineCoarseAdapter,
    extension: KernelExtension, restricted_values: tuple,
) -> ConnectingNaturality:
    fine, coarse = work148.fine, work148.coarse
    degree_two = _sage(adapter.degree_maps[2].matrix,
                       adapter.degree_maps[2].target_rank,
                       adapter.degree_maps[2].source_rank)
    degree_one = _sage(adapter.degree_maps[1].matrix,
                       adapter.degree_maps[1].target_rank,
                       adapter.degree_maps[1].source_rank)
    fine_lift = _sparse_to_vector(
        fine.colored_complex.chain_ranks[2],
        fine.lift_defect.chosen_signed_section_lift,
    )
    coarse_lift = _sparse_to_vector(
        coarse.colored_complex.chain_ranks[2],
        coarse.lift_defect.chosen_signed_section_lift,
    )
    fine_boundary = _sparse_to_vector(
        fine.colored_complex.chain_ranks[1], fine.lift_defect.lift_boundary,
    )
    coarse_boundary = _sparse_to_vector(
        coarse.colored_complex.chain_ranks[1], coarse.lift_defect.lift_boundary,
    )
    fine_defect = _sparse_to_vector(
        fine.kernel.chain_ranks[1],
        fine.lift_defect.kernel_defect_coordinates,
    )
    coarse_defect = _sparse_to_vector(
        coarse.kernel.chain_ranks[1],
        coarse.lift_defect.kernel_defect_coordinates,
    )
    lift_natural = degree_two * fine_lift == coarse_lift
    boundary_natural = degree_one * fine_boundary == coarse_boundary
    kernel_natural = restricted_values[1] * fine_defect == coarse_defect
    nontrivial = (
        fine.lift_defect.defect_profile.exact_order == 2
        and coarse.lift_defect.defect_profile.exact_order == 2
        and not fine.lift_defect.defect_profile.zero_class
        and not coarse.lift_defect.defect_profile.zero_class
        and kernel_natural
    )
    return _seal(ConnectingNaturality(
        "work149/connecting-naturality", w148.TARGET_CYCLE_ENTRIES,
        lift_natural, boundary_natural, kernel_natural, "id_on_neutral_P4",
        fine.lift_defect.defect_profile.exact_order or 0,
        coarse.lift_defect.defect_profile.exact_order or 0,
        extension.restricted_degree_maps[1].matrix_rank,
        extension.restricted_degree_maps[1].surjective, nontrivial,
        lift_natural and boundary_natural and kernel_natural and nontrivial,
        lift_natural and boundary_natural and kernel_natural, 0, "",
    ))


def _controls(
    work148: w148.Work148ColoredP4Report, axis_map: tuple[int, ...],
) -> tuple[UnsignedControl, WrongAxisControl]:
    fine, coarse = work148.fine, work148.coarse
    unsigned_maps, unsigned_missing = _raw_maps(
        fine, coarse, axis_map, unsigned=True,
    )
    if any(unsigned_missing):
        raise AssertionError("unsigned control changed the typing")
    unsigned_squares, unsigned_residuals = _chain_residuals(
        unsigned_maps, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
    )
    unsigned = _seal(UnsignedControl(
        "work149/unsigned-axis-control", unsigned_residuals,
        unsigned_squares[0], not unsigned_squares[1] and not unsigned_squares[2],
        all(unsigned_squares), "",
    ))
    wrong_axis_map = axis_map[:-1] + (1,)
    wrong_maps, wrong_missing = _raw_maps(
        fine, coarse, wrong_axis_map, missing_to_zero=True,
    )
    wrong_squares, wrong_residuals = _chain_residuals(
        wrong_maps, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
    )
    wrong = _seal(WrongAxisControl(
        "work149/wrong-duplicate-endpoint-control", wrong_axis_map,
        wrong_missing, wrong_residuals, any(wrong_missing),
        all(wrong_squares), False, "",
    ))
    return unsigned, wrong


@lru_cache(maxsize=1)
def _assemble() -> Work149ColoredP4TowerReport:
    work148 = w148.self_check(replay_sources=True)
    adapter, work144_maps = _build_adapter(work148)
    extension, restricted_values = _build_kernel_extension(
        work148, adapter, work144_maps,
    )
    naturality = _naturality(work148, adapter, extension, restricted_values)
    unsigned, wrong = _controls(work148, adapter.axis_map)
    return _seal(Work149ColoredP4TowerReport(
        WORK149_IDENTIFIER, SOURCE_PINS, work148.digest, adapter,
        work148.coarse.identifier + "/forget-neutral",
        work148.fine.identifier + "/forget-neutral", extension, naturality,
        unsigned, wrong, all(adapter.direct_composite_equalities),
        naturality.connecting_square_commutes,
        (
            "composite_chain_square",
            "kernelOneMap",
            "kernelOneMap_surjective",
            "kernelBoundary_natural",
            "boundaryDefect_natural",
        ), 0, False,
        (
            "the named fine-to-coarse signed basis map is a degreewise-surjective integral chain map",
            "coarse-to-neutral after fine-to-coarse equals the frozen direct fine-to-neutral map in every degree",
            "the induced fine-neutral-kernel to coarse-neutral-kernel map fits the named degreewise short exact kernel extension",
            "the fine order-two connecting representative maps exactly to the coarse representative",
        ),
        (
            "the commuting composition triangle supplies no comparison 2-cell",
            "the finite tower is not promoted to a global adapter category",
            "the unsigned map is not a chain map in degrees two and three",
            "an endpoint-wrong duplicate-lineage map is ill-typed and is not an arrow",
            "the formal theorems are representative-level and do not construct a homology long exact sequence",
        ), "",
    ))


def build_work149_colored_p4_tower_report() -> Work149ColoredP4TowerReport:
    report = _assemble()
    if not verify_work149_colored_p4_tower_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work149 colored P4 tower report")
    return report


def verify_work149_colored_p4_tower_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work149ColoredP4TowerReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK149_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        adapter = report.fine_to_coarse
        if adapter.axis_map != (0, 1, 2, 3, 4, 5, 0):
            return False
        if tuple((row.source_rank, row.target_rank, row.matrix_rank)
                 for row in adapter.degree_maps) != (
            (15, 15, 15), (70, 60, 60), (84, 63, 63), (24, 16, 16),
        ):
            return False
        if not (adapter.signed_basis_map and all(adapter.chain_squares)
                and adapter.degreewise_surjective
                and not adapter.degreewise_injective
                and adapter.coefficient_map == "id_Z"):
            return False
        if not all(adapter.direct_composite_equalities):
            return False
        if adapter.direct_composite_residual_nonzeros != (0, 0, 0, 0):
            return False
        if adapter.supplied_comparison_cell_count != 0:
            return False
        extension = report.kernel_extension
        if extension.fine_to_coarse_fiber.chain_ranks != (0, 10, 21, 8):
            return False
        if extension.fine_to_coarse_fiber.boundary_ranks != (0, 9, 8):
            return False
        if extension.fine_to_coarse_fiber.homology != (
            (0, ()), (1, ()), (4, ()), (0, ()),
        ):
            return False
        if tuple((row.source_rank, row.target_rank, row.matrix_rank)
                 for row in extension.restricted_degree_maps) != (
            (0, 0, 0), (39, 29, 29), (51, 30, 30), (8, 0, 0),
        ):
            return False
        if tuple((row.source_rank, row.target_rank, row.matrix_rank)
                 for row in extension.fiber_to_fine_kernel_degrees) != (
            (0, 0, 0), (10, 39, 10), (21, 51, 21), (8, 8, 8),
        ):
            return False
        if not (extension.short_exact
                and extension.restricted_degreewise_surjective
                and extension.inclusion_degreewise_injective
                and all(extension.restricted_chain_squares)
                and all(extension.inclusion_chain_squares)
                and all(extension.restriction_kills_inclusion)
                and all(extension.exact_rank_checks)
                and extension.cokernel_chain_ranks == (0, 0, 0, 0)):
            return False
        naturality = report.connecting_naturality
        if not (
            naturality.fine_lift_maps_to_coarse_lift
            and naturality.fine_boundary_maps_to_coarse_boundary
            and naturality.fine_kernel_defect_maps_to_coarse_defect
            and naturality.fine_defect_order == naturality.coarse_defect_order == 2
            and naturality.restricted_h1_map_rank == 29
            and naturality.restricted_h1_surjective
            and naturality.torsion_generator_maps_nontrivially
            and naturality.connecting_square_commutes
            and naturality.representative_naturality_checked
            and naturality.supplied_naturality_cell_count == 0
        ):
            return False
        if report.unsigned_control.residual_nonzeros_by_positive_degree != (0, 84, 32):
            return False
        if not (report.unsigned_control.degree_one_accidentally_commutes
                and report.unsigned_control.higher_degrees_fail
                and not report.unsigned_control.chain_map):
            return False
        if report.wrong_axis_control.missing_target_cells_by_degree != (0, 3, 9, 4):
            return False
        if report.wrong_axis_control.forced_zero_residual_nonzeros_by_positive_degree != (14, 34, 15):
            return False
        if not (report.wrong_axis_control.ill_typed
                and not report.wrong_axis_control.chain_map_after_forced_zero
                and not report.wrong_axis_control.promoted_as_arrow):
            return False
        if not (report.composition_triangle_commutes
                and report.nontrivial_commuting_square_present
                and report.supplied_higher_cell_count == 0
                and not report.global_adapter_category_claimed):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work149ColoredP4TowerReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work149_colored_p4_tower_report()
    natural = report.connecting_naturality
    extension = report.kernel_extension
    adapter = report.fine_to_coarse
    candidates = (
        ("erase composition equality", _seal(replace(
            report, composition_triangle_commutes=False, digest=""))),
        ("erase representative naturality", _seal(replace(
            report, connecting_naturality=_seal(replace(
                natural, fine_kernel_defect_maps_to_coarse_defect=False,
                connecting_square_commutes=False, digest="",
            )), digest=""))),
        ("invent comparison 2-cell", _seal(replace(
            report, supplied_higher_cell_count=1, digest=""))),
        ("globalize adapter category", _seal(replace(
            report, global_adapter_category_claimed=True, digest=""))),
        ("declare unsigned control a chain map", _seal(replace(
            report, unsigned_control=_seal(replace(
                report.unsigned_control, chain_map=True, digest="",
            )), digest=""))),
        ("promote wrong-axis control", _seal(replace(
            report, wrong_axis_control=_seal(replace(
                report.wrong_axis_control, promoted_as_arrow=True, digest="",
            )), digest=""))),
        ("erase kernel short exactness", _seal(replace(
            report, kernel_extension=_seal(replace(
                extension, short_exact=False, digest="",
            )), digest=""))),
        ("invent kernel cokernel", _seal(replace(
            report, kernel_extension=_seal(replace(
                extension, cokernel_chain_ranks=(0, 1, 0, 0), digest="",
            )), digest=""))),
        ("change duplicate axis endpoint map", _seal(replace(
            report, fine_to_coarse=_seal(replace(
                adapter, axis_map=(0, 1, 2, 3, 4, 5, 1), digest="",
            )), digest=""))),
        ("erase nontrivial square", _seal(replace(
            report, nontrivial_commuting_square_present=False, digest=""))),
    )
    return tuple((label, not verify_work149_colored_p4_tower_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work149ColoredP4TowerReport:
    report = build_work149_colored_p4_tower_report()
    if not verify_work149_colored_p4_tower_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work149 report verification failed")
    if not all(value for _name, value in focused_attacks(report)):
        raise AssertionError("Work149 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("fiber", built.kernel_extension.fine_to_coarse_fiber.homology)
    print("naturality", built.connecting_naturality.connecting_square_commutes)
    print("focused-attacks", len(focused_attacks(built)))
