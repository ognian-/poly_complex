"""Independent Work-149 review of the composable colored ``P4`` tower.

The clean phase imports frozen Work-148 evidence but never imports the
Work-149 production module.  It reconstructs the duplicate-lineage map,
composition equations, relative kernel, restriction between neutral kernels,
representative naturality, and both negative controls.  Public comparison is
lazy and occurs only after the clean report is sealed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
import json
from pathlib import Path
from typing import Callable, TypeVar

from . import colored_p4_refinements as w148
from . import integral_chain as ic


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanTowerReview", "PublicComparison",
    "ColoredP4TowerReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_colored_p4_tower_review", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work149-colored-p4-tower-clean-review/v1"
PUBLIC_MODULE_SHA256 = "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3"
PUBLIC_REPORT_DIGEST = "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3"
EXPECTED_CLEAN_DIGEST = "4d0034ea4b2542203ba68e176f68bcb32405115fa2ae3daa541ce2867293e587"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "f9c0f4dea28b525912f52e0f35997aaf04dc10f9458304b7b27faede32ea48b6"
EXPECTED_COMBINED_DIGEST = "68d1385789f82710fe7650e32d98a2248ae5417801c44cb485e5ec574e623983"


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


def _seal(value: T) -> T:
    return replace(value, digest=_digest(replace(value, digest="")))


def _sealed(value: object, cls: type[object]) -> bool:
    return type(value) is cls and value == _seal(replace(value, digest=""))


def _fails_closed(check: Callable[[], bool]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class CleanTowerReview:
    identifier: str
    work148_source_sha256: str
    work148_report_digest: str
    axis_map: tuple[int, ...]
    map_shapes: tuple[tuple[int, int], ...]
    map_ranks: tuple[int, ...]
    map_surjective: bool
    signed_chain_square_residuals: tuple[int, ...]
    composite_residuals: tuple[int, ...]
    fiber_chain_ranks: tuple[int, ...]
    fiber_boundary_ranks: tuple[int, ...]
    fiber_homology: tuple[tuple[int, tuple[int, ...]], ...]
    restricted_map_shapes: tuple[tuple[int, int], ...]
    restricted_map_ranks: tuple[int, ...]
    restricted_chain_residuals: tuple[int, ...]
    inclusion_map_shapes: tuple[tuple[int, int], ...]
    inclusion_map_ranks: tuple[int, ...]
    inclusion_chain_residuals: tuple[int, ...]
    restriction_kills_inclusion: tuple[bool, ...]
    exact_rank_checks: tuple[bool, ...]
    lift_natural: bool
    boundary_natural: bool
    kernel_defect_natural: bool
    connecting_order: int
    unsigned_residuals: tuple[int, ...]
    wrong_axis_missing: tuple[int, ...]
    wrong_axis_residuals: tuple[int, ...]
    production_imported: bool
    supplied_higher_cell_count: int
    global_category_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    production_report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attack_rows: tuple[tuple[str, bool], ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredP4TowerReview:
    identifier: str
    clean: CleanTowerReview
    public: PublicComparison
    digest: str


def _sage(entries: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix

    if rows == 0:
        return matrix(ZZ, 0, columns)
    if columns == 0:
        return matrix(ZZ, rows, 0)
    return matrix(ZZ, entries)


def _tuple_matrix(value) -> Matrix:
    return tuple(tuple(int(entry) for entry in row) for row in value.rows())


def _dense(rank: int, entries: tuple[tuple[int, int], ...]):
    from sage.all import ZZ, vector

    result = vector(ZZ, rank)
    for index, coefficient in entries:
        result[index] = coefficient
    return result


def _sign(sequence: tuple[int, ...]) -> int:
    canonical = tuple(sorted(sequence))
    if len(canonical) != len(set(canonical)):
        raise ValueError("duplicate axis survived in one cell")
    positions = {value: index for index, value in enumerate(canonical)}
    word = tuple(positions[value] for value in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _maps(
    fine: w148.ColoredP4Refinement, coarse: w148.ColoredP4Refinement,
    axis_map: tuple[int, ...], *, unsigned: bool = False,
    missing_to_zero: bool = False,
) -> tuple[tuple[Matrix, ...], tuple[int, ...]]:
    matrices = []
    missing_rows = []
    for degree, source_cells in enumerate(fine.colored_complex.cells):
        target_cells = coarse.colored_complex.cells[degree]
        target_index = {(cell.state, cell.pending_axis_indices): index
                        for index, cell in enumerate(target_cells)}
        entries = [[0] * len(source_cells) for _ in target_cells]
        missing = 0
        for column, cell in enumerate(source_cells):
            sequence = tuple(axis_map[axis] for axis in cell.pending_axis_indices)
            key = (cell.state, tuple(sorted(sequence)))
            if key not in target_index:
                missing += 1
                if missing_to_zero:
                    continue
                raise AssertionError("clean map has a missing target cell")
            entries[target_index[key]][column] = 1 if unsigned else _sign(sequence)
        matrices.append(tuple(tuple(row) for row in entries))
        missing_rows.append(missing)
    return tuple(matrices), tuple(missing_rows)


def _residuals(
    maps: tuple[Matrix, ...], source_boundaries: tuple[Matrix, ...],
    target_boundaries: tuple[Matrix, ...], source_ranks: tuple[int, ...],
    target_ranks: tuple[int, ...],
) -> tuple[int, ...]:
    values = tuple(_sage(maps[degree], target_ranks[degree], source_ranks[degree])
                   for degree in range(len(maps)))
    result = []
    for degree in range(1, len(maps)):
        source_d = _sage(source_boundaries[degree - 1],
                         source_ranks[degree - 1], source_ranks[degree])
        target_d = _sage(target_boundaries[degree - 1],
                         target_ranks[degree - 1], target_ranks[degree])
        residual = target_d * values[degree] - values[degree - 1] * source_d
        result.append(sum(entry != 0 for entry in residual.list()))
    return tuple(result)


def _kernel_basis(entries: Matrix, source_rank: int, target_rank: int):
    from sage.all import ZZ, matrix, vector

    mapping = _sage(entries, target_rank, source_rank)
    vectors = []
    for row in range(target_rank):
        columns = [column for column in range(source_rank) if mapping[row, column]]
        if not columns:
            raise AssertionError("clean map is not onto")
        pivot = columns[0]
        for column in columns[1:]:
            item = vector(ZZ, source_rank)
            item[column] = 1
            item[pivot] = -int(mapping[row, column]) * int(mapping[row, pivot])
            vectors.append(item)
    basis = matrix(ZZ, source_rank, len(vectors),
                   lambda row, column: vectors[column][row])
    if mapping * basis != 0:
        raise AssertionError("clean kernel basis escaped")
    return basis


def _kernel_complex(
    identifier: str, maps: tuple[Matrix, ...], source_ranks: tuple[int, ...],
    target_ranks: tuple[int, ...], source_boundaries: tuple[Matrix, ...],
):
    from sage.all import ZZ, matrix

    bases = tuple(_kernel_basis(maps[degree], source_ranks[degree],
                                target_ranks[degree])
                  for degree in range(len(maps)))
    boundaries = []
    for degree in range(1, len(bases)):
        source_d = _sage(source_boundaries[degree - 1],
                         source_ranks[degree - 1], source_ranks[degree])
        image = source_d * bases[degree]
        if bases[degree - 1].ncols() == 0 or bases[degree].ncols() == 0:
            coordinates = matrix(ZZ, bases[degree - 1].ncols(),
                                 bases[degree].ncols())
        else:
            rational = bases[degree - 1].solve_right(image)
            if any(value.denominator() != 1 for value in rational.list()):
                raise AssertionError("clean kernel boundary is nonintegral")
            coordinates = matrix(ZZ, rational)
        if bases[degree - 1] * coordinates != image:
            raise AssertionError("clean kernel boundary failed")
        boundaries.append(_tuple_matrix(coordinates))
    certificate = ic.build_integral_chain_certificate(
        identifier, tuple(value.ncols() for value in bases), tuple(boundaries),
    )
    return bases, certificate


def _coordinate_map(source_basis, target_basis, ambient):
    from sage.all import ZZ, matrix

    image = ambient * source_basis
    if target_basis.ncols() == 0 or source_basis.ncols() == 0:
        result = matrix(ZZ, target_basis.ncols(), source_basis.ncols())
    else:
        rational = target_basis.solve_right(image)
        if any(value.denominator() != 1 for value in rational.list()):
            raise AssertionError("clean coordinate map is nonintegral")
        result = matrix(ZZ, rational)
    if target_basis * result != image:
        raise AssertionError("clean coordinate map failed")
    return result


@lru_cache(maxsize=1)
def _build_clean() -> CleanTowerReview:
    from sage.all import ZZ, identity_matrix, matrix

    previous = w148.self_check(replay_sources=True)
    fine, coarse = previous.fine, previous.coarse
    axis_map = (0, 1, 2, 3, 4, 5, 0)
    maps, missing = _maps(fine, coarse, axis_map)
    if any(missing):
        raise AssertionError("clean canonical map became ill-typed")
    source_ranks = fine.colored_complex.chain_ranks
    target_ranks = coarse.colored_complex.chain_ranks
    values = tuple(_sage(maps[degree], target_ranks[degree], source_ranks[degree])
                   for degree in range(4))
    chain_residuals = _residuals(
        maps, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
        source_ranks, target_ranks,
    )
    composite_residuals = []
    for degree, value in enumerate(values):
        coarse_neutral = _sage(
            coarse.forgetting_degrees[degree].matrix,
            coarse.forgetting_degrees[degree].target_rank,
            coarse.forgetting_degrees[degree].source_rank,
        )
        fine_neutral = _sage(
            fine.forgetting_degrees[degree].matrix,
            fine.forgetting_degrees[degree].target_rank,
            fine.forgetting_degrees[degree].source_rank,
        )
        residual = coarse_neutral * value - fine_neutral
        composite_residuals.append(sum(entry != 0 for entry in residual.list()))
    fiber_bases, fiber = _kernel_complex(
        "work149-clean/fiber", maps, source_ranks, target_ranks,
        fine.colored_complex.chain_certificate.boundaries,
    )
    fine_kernel_bases = tuple(_sage(
        row.basis_matrix, row.source_rank, row.rank,
    ) for row in fine.kernel.degrees)
    coarse_kernel_bases = tuple(_sage(
        row.basis_matrix, row.source_rank, row.rank,
    ) for row in coarse.kernel.degrees)
    restricted = tuple(_coordinate_map(
        fine_kernel_bases[degree], coarse_kernel_bases[degree], values[degree],
    ) for degree in range(4))
    inclusion = tuple(_coordinate_map(
        fiber_bases[degree], fine_kernel_bases[degree],
        identity_matrix(ZZ, source_ranks[degree]),
    ) for degree in range(4))
    restricted_matrices = tuple(_tuple_matrix(value) for value in restricted)
    inclusion_matrices = tuple(_tuple_matrix(value) for value in inclusion)
    restricted_residuals = _residuals(
        restricted_matrices, fine.kernel.boundaries, coarse.kernel.boundaries,
        fine.kernel.chain_ranks, coarse.kernel.chain_ranks,
    )
    inclusion_residuals = _residuals(
        inclusion_matrices, fiber.boundaries, fine.kernel.boundaries,
        fiber.chain_ranks, fine.kernel.chain_ranks,
    )
    fine_lift = _dense(fine.colored_complex.chain_ranks[2],
                       fine.lift_defect.chosen_signed_section_lift)
    coarse_lift = _dense(coarse.colored_complex.chain_ranks[2],
                         coarse.lift_defect.chosen_signed_section_lift)
    fine_boundary = _dense(fine.colored_complex.chain_ranks[1],
                           fine.lift_defect.lift_boundary)
    coarse_boundary = _dense(coarse.colored_complex.chain_ranks[1],
                             coarse.lift_defect.lift_boundary)
    fine_defect = _dense(fine.kernel.chain_ranks[1],
                         fine.lift_defect.kernel_defect_coordinates)
    coarse_defect = _dense(coarse.kernel.chain_ranks[1],
                           coarse.lift_defect.kernel_defect_coordinates)
    unsigned_maps, _ = _maps(fine, coarse, axis_map, unsigned=True)
    unsigned_residuals = _residuals(
        unsigned_maps, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
        source_ranks, target_ranks,
    )
    wrong_map = axis_map[:-1] + (1,)
    wrong_maps, wrong_missing = _maps(
        fine, coarse, wrong_map, missing_to_zero=True,
    )
    wrong_residuals = _residuals(
        wrong_maps, fine.colored_complex.chain_certificate.boundaries,
        coarse.colored_complex.chain_certificate.boundaries,
        source_ranks, target_ranks,
    )
    source_sha = hashlib.sha256(
        (_root() / "apoly/colored_p4_refinements.py").read_bytes()
    ).hexdigest()
    return _seal(CleanTowerReview(
        REVIEW_IDENTIFIER, source_sha, previous.digest, axis_map,
        tuple((source_ranks[degree], target_ranks[degree]) for degree in range(4)),
        tuple(int(value.rank()) for value in values),
        all(value.rank() == value.nrows() for value in values),
        chain_residuals, tuple(composite_residuals), fiber.chain_ranks,
        fiber.boundary_ranks,
        tuple((row.free_rank, row.torsion) for row in fiber.homology),
        tuple((fine.kernel.chain_ranks[degree], coarse.kernel.chain_ranks[degree])
              for degree in range(4)),
        tuple(int(value.rank()) for value in restricted), restricted_residuals,
        tuple((fiber.chain_ranks[degree], fine.kernel.chain_ranks[degree])
              for degree in range(4)),
        tuple(int(value.rank()) for value in inclusion), inclusion_residuals,
        tuple(restricted[degree] * inclusion[degree] == 0 for degree in range(4)),
        tuple(inclusion[degree].rank() + restricted[degree].rank()
              == restricted[degree].ncols() for degree in range(4)),
        values[2] * fine_lift == coarse_lift,
        values[1] * fine_boundary == coarse_boundary,
        restricted[1] * fine_defect == coarse_defect, 2,
        unsigned_residuals, wrong_missing, wrong_residuals,
        False, 0, False, "",
    ))


def verify_clean_room_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanTowerReview)
        and report == _build_clean()
        and (not require_frozen_digest or EXPECTED_CLEAN_DIGEST == "TO_FREEZE"
             or report.digest == EXPECTED_CLEAN_DIGEST)
        and (not replay_sources or report.work148_source_sha256
             == hashlib.sha256((_root() / "apoly/colored_p4_refinements.py").read_bytes()).hexdigest())
        and report.work148_report_digest == w148.EXPECTED_REPORT_DIGEST
        and report.axis_map == (0, 1, 2, 3, 4, 5, 0)
        and report.map_shapes == ((15, 15), (70, 60), (84, 63), (24, 16))
        and report.map_ranks == (15, 60, 63, 16)
        and report.map_surjective
        and report.signed_chain_square_residuals == (0, 0, 0)
        and report.composite_residuals == (0, 0, 0, 0)
        and report.fiber_chain_ranks == (0, 10, 21, 8)
        and report.fiber_boundary_ranks == (0, 9, 8)
        and report.fiber_homology == ((0, ()), (1, ()), (4, ()), (0, ()))
        and report.restricted_map_ranks == (0, 29, 30, 0)
        and report.restricted_chain_residuals == (0, 0, 0)
        and report.inclusion_map_ranks == (0, 10, 21, 8)
        and report.inclusion_chain_residuals == (0, 0, 0)
        and all(report.restriction_kills_inclusion)
        and all(report.exact_rank_checks)
        and report.lift_natural and report.boundary_natural
        and report.kernel_defect_natural and report.connecting_order == 2
        and report.unsigned_residuals == (0, 84, 32)
        and report.wrong_axis_missing == (0, 3, 9, 4)
        and report.wrong_axis_residuals == (14, 34, 15)
        and not report.production_imported
        and report.supplied_higher_cell_count == 0
        and not report.global_category_claimed
    ))


def build_clean_room_review() -> CleanTowerReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work149 clean reconstruction")
    return report


def _comparison_rows(clean: CleanTowerReview, public: object) -> tuple[tuple[str, bool], ...]:
    adapter = public.fine_to_coarse
    extension = public.kernel_extension
    naturality = public.connecting_naturality
    return (
        ("identifier", public.identifier == "Coh_poly/work149-colored-p4-tower/v1"),
        ("work148-digest", public.work148_report_digest == clean.work148_report_digest),
        ("axis-map", adapter.axis_map == clean.axis_map),
        ("map-shapes", tuple((row.source_rank, row.target_rank)
                             for row in adapter.degree_maps) == clean.map_shapes),
        ("map-ranks", tuple(row.matrix_rank for row in adapter.degree_maps)
         == clean.map_ranks),
        ("chain-squares", tuple(0 if value else -1 for value in adapter.chain_squares)
         == clean.signed_chain_square_residuals),
        ("composition", adapter.direct_composite_residual_nonzeros
         == clean.composite_residuals),
        ("fiber-ranks", extension.fine_to_coarse_fiber.chain_ranks
         == clean.fiber_chain_ranks),
        ("fiber-homology", extension.fine_to_coarse_fiber.homology
         == clean.fiber_homology),
        ("restricted-ranks", tuple(row.matrix_rank for row in extension.restricted_degree_maps)
         == clean.restricted_map_ranks),
        ("restricted-squares", tuple(0 if value else -1
                                     for value in extension.restricted_chain_squares)
         == clean.restricted_chain_residuals),
        ("inclusion-ranks", tuple(row.matrix_rank
                                  for row in extension.fiber_to_fine_kernel_degrees)
         == clean.inclusion_map_ranks),
        ("kernel-exact", extension.short_exact
         and all(clean.restriction_kills_inclusion) and all(clean.exact_rank_checks)),
        ("lift-natural", naturality.fine_lift_maps_to_coarse_lift == clean.lift_natural),
        ("boundary-natural", naturality.fine_boundary_maps_to_coarse_boundary
         == clean.boundary_natural),
        ("defect-natural", naturality.fine_kernel_defect_maps_to_coarse_defect
         == clean.kernel_defect_natural and naturality.fine_defect_order == clean.connecting_order),
        ("unsigned-control", public.unsigned_control.residual_nonzeros_by_positive_degree
         == clean.unsigned_residuals),
        ("wrong-control", public.wrong_axis_control.missing_target_cells_by_degree
         == clean.wrong_axis_missing and public.wrong_axis_control.forced_zero_residual_nonzeros_by_positive_degree
         == clean.wrong_axis_residuals),
        ("no-higher-cell", public.supplied_higher_cell_count
         == clean.supplied_higher_cell_count == 0),
        ("no-globalization", not public.global_adapter_category_claimed
         and not clean.global_category_claimed),
    )


def review_public_artifacts(
    clean: CleanTowerReview | None = None,
) -> ColoredP4TowerReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("clean Work149 report is not frozen")
    public_module = importlib.import_module("apoly.colored_p4_tower")
    public = public_module.self_check(replay_sources=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/colored_p4_tower.py").read_bytes()
    ).hexdigest()
    comparison = _seal(PublicComparison(
        production_sha, public.digest, _comparison_rows(clean, public),
        tuple(public_module.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(ColoredP4TowerReview(REVIEW_IDENTIFIER, clean, comparison, ""))


def verify_colored_p4_tower_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, ColoredP4TowerReview)
        and report == review_public_artifacts(report.clean)
        and verify_clean_room_review(
            report.clean, replay_sources=replay_sources,
            require_frozen_digest=require_frozen_digest,
        )
        and _sealed(report.public, PublicComparison)
        and report.public.production_sha256 == PUBLIC_MODULE_SHA256
        and report.public.production_report_digest == PUBLIC_REPORT_DIGEST
        and report.public.clean_digest == report.clean.digest
        and len(report.public.comparison_rows) == 20
        and all(value for _name, value in report.public.comparison_rows)
        and all(value for _name, value in report.public.production_attack_rows)
        and (not require_frozen_digest
             or EXPECTED_PUBLIC_COMPARISON_DIGEST == "TO_FREEZE"
             or report.public.digest == EXPECTED_PUBLIC_COMPARISON_DIGEST)
        and (not require_frozen_digest or EXPECTED_COMBINED_DIGEST == "TO_FREEZE"
             or report.digest == EXPECTED_COMBINED_DIGEST)
    ))


def _mutate(report: CleanTowerReview, **updates: object) -> CleanTowerReview:
    return _seal(replace(report, **updates, digest=""))


def focused_attacks(
    report: CleanTowerReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    base = report or build_clean_room_review()
    attacks = (
        ("erase composition", _mutate(base, composite_residuals=(0, 0, 1, 0))),
        ("erase naturality", _mutate(base, kernel_defect_natural=False)),
        ("invent higher cell", _mutate(base, supplied_higher_cell_count=1)),
        ("globalize category", _mutate(base, global_category_claimed=True)),
        ("accept unsigned map", _mutate(base, unsigned_residuals=(0, 0, 0))),
        ("accept wrong axis", _mutate(base, wrong_axis_missing=(0, 0, 0, 0))),
        ("change fiber homology", _mutate(
            base, fiber_homology=((0, ()), (0, ()), (5, ()), (0, ())))),
        ("claim production import", _mutate(base, production_imported=True)),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in attacks)


def self_check(*, replay_sources: bool = True, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean, replay_sources=replay_sources):
        return False
    if not all(value for _name, value in focused_attacks(clean)):
        return False
    if not compare_public:
        return True
    return verify_colored_p4_tower_review(
        review_public_artifacts(clean), replay_sources=replay_sources,
    )
