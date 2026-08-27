"""Independent Work-148 reconstruction of the two colored ``P4`` adapters.

The clean phase does not import :mod:`apoly.colored_p4_refinements` or reuse
the Work-144 colored-cell builder.  It independently enumerates colored
states and Boolean cells, constructs boundaries and signed forgetting maps,
and recomputes kernel homology and connecting residues.  The public module is
imported only after the clean result has been sealed.
"""

from __future__ import annotations

from collections import deque
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import combinations
import json
import math
from pathlib import Path
from typing import Callable, TypeVar

from . import integral_chain as ic
from . import occurrence_fiber as occ


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanRefinement", "CleanP4Review",
    "PublicComparison", "ColoredP4Review", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_colored_p4_review", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
State = tuple[int, ...]
Cell = tuple[State, tuple[int, ...]]

REVIEW_IDENTIFIER = "Coh_poly/work148-colored-p4-clean-review/v1"
PUBLIC_MODULE_SHA256 = "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205"
PUBLIC_REPORT_DIGEST = "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02"
EXPECTED_CLEAN_DIGEST = "57e6ee884fed000304520c9b82350be65f806f172c540b1f2614eefd3de20845"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "4cad483d8666c87123a8ddbbbf548165c257dd5f33be72067cd31ab2a029be82"
EXPECTED_COMBINED_DIGEST = "e972a3714de178faedc44591a1c243ec4cd1f0db51f2c3c8cac5faa37bed32e8"

TARGET_CYCLE_ENTRIES = ((30, 1), (31, -1), (32, 1))
TARGET_FILLER_ENTRIES = (
    (0, 2), (1, -1), (2, -1), (3, 1), (4, 1), (6, 1), (7, -1),
    (8, -1), (9, -1), (10, -1), (12, -1), (13, -1), (14, 1),
)

T = TypeVar("T")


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
class CleanRefinement:
    kind: str
    lineages: tuple[tuple[int, int], ...]
    state_count: int
    candidate_count: int
    admitted_count: int
    rejected_count: int
    chain_ranks: tuple[int, ...]
    boundary_nonzeros: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    boundary_smith: tuple[tuple[int, ...], ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    forgetting_ranks: tuple[int, ...]
    forgetting_surjective: bool
    forgetting_chain_map: bool
    kernel_ranks: tuple[int, ...]
    kernel_boundary_ranks: tuple[int, ...]
    kernel_homology: tuple[tuple[int, tuple[int, ...]], ...]
    kernel_saturated: bool
    chosen_lift: tuple[tuple[int, int], ...]
    lift_boundary: tuple[tuple[int, int], ...]
    defect_kernel_coordinates: tuple[tuple[int, int], ...]
    defect_smith_residues: tuple[tuple[int, int, int], ...]
    defect_order: int
    double_defect_equation: bool
    source_two_cycles_map_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanP4Review:
    identifier: str
    lower_source_hashes: tuple[tuple[str, str], ...]
    neutral_chain_ranks: tuple[int, ...]
    neutral_boundary_ranks: tuple[int, ...]
    neutral_homology: tuple[tuple[int, tuple[int, ...]], ...]
    neutral_cycle_closed: bool
    neutral_double_boundary: bool
    neutral_class_order: int
    coarse: CleanRefinement
    fine: CleanRefinement
    nonisomorphic: bool
    common_connecting_torsion: bool
    production_imported: bool
    all_color_theorem_claimed: bool
    fine_to_coarse_map_claimed: bool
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
class ColoredP4Review:
    identifier: str
    clean: CleanP4Review
    public: PublicComparison
    digest: str


LOWER_SOURCE_PATHS = (
    "apoly/integral_chain.py",
    "apoly/occurrence_fiber.py",
)


def _source_hashes() -> tuple[tuple[str, str], ...]:
    return tuple((path, hashlib.sha256((_root() / path).read_bytes()).hexdigest())
                 for path in LOWER_SOURCE_PATHS)


def _lineages(kind: str) -> tuple[tuple[int, int], ...]:
    base = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    if kind == "fine":
        return base + ((0, 1),)
    if kind == "coarse":
        return base
    raise ValueError("unknown refinement kind")


def _normalize(values) -> State:
    labels: dict[int, int] = {}
    result = []
    for value in values:
        labels.setdefault(int(value), len(labels))
        result.append(labels[int(value)])
    return tuple(result)


def _execute(
    state: State, lineages: tuple[tuple[int, int], ...], selected: tuple[int, ...],
) -> State:
    parent = list(range(len(state)))

    def root(index: int) -> int:
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    representatives: dict[int, int] = {}
    for position, label in enumerate(state):
        if label in representatives:
            left, right = root(position), root(representatives[label])
            if left != right:
                parent[max(left, right)] = min(left, right)
        else:
            representatives[label] = position
    for axis in selected:
        left, right = lineages[axis]
        left, right = root(left), root(right)
        if left != right:
            parent[max(left, right)] = min(left, right)
    return _normalize(root(index) for index in range(len(state)))


def _outcomes(
    state: State, lineages: tuple[tuple[int, int], ...], pending: tuple[int, ...],
) -> tuple[State, ...]:
    return tuple(
        _execute(state, lineages, subset)
        for size in range(len(pending) + 1)
        for subset in combinations(pending, size)
    )


def _states(lineages: tuple[tuple[int, int], ...]) -> tuple[State, ...]:
    initial = (0, 1, 2, 3)
    seen = {initial}
    queue: deque[State] = deque((initial,))
    while queue:
        state = queue.popleft()
        for axis in range(len(lineages)):
            target = _execute(state, lineages, (axis,))
            if target != state and target not in seen:
                seen.add(target)
                queue.append(target)
    return tuple(sorted(seen))


def _cells(
    lineages: tuple[tuple[int, int], ...], states: tuple[State, ...],
) -> tuple[tuple[tuple[Cell, ...], ...], int]:
    rows: list[list[Cell]] = [[] for _ in range(len(lineages) + 1)]
    candidate_count = 0
    for state in states:
        available = tuple(
            axis for axis, (left, right) in enumerate(lineages)
            if state[left] != state[right]
        )
        for degree in range(len(available) + 1):
            for pending in combinations(available, degree):
                candidate_count += 1
                outcomes = _outcomes(state, lineages, pending)
                if len(set(outcomes)) == 2 ** degree:
                    rows[degree].append((state, pending))
    while rows and not rows[-1]:
        rows.pop()
    return tuple(tuple(sorted(degree)) for degree in rows), candidate_count


def _boundaries(
    lineages: tuple[tuple[int, int], ...], cells: tuple[tuple[Cell, ...], ...],
) -> tuple[Matrix, ...]:
    boundaries = []
    for degree in range(1, len(cells)):
        lower = {cell: index for index, cell in enumerate(cells[degree - 1])}
        value = [[0] * len(cells[degree]) for _ in cells[degree - 1]]
        for column, (state, pending) in enumerate(cells[degree]):
            for position, axis in enumerate(pending):
                remaining = pending[:position] + pending[position + 1:]
                executed = _execute(state, lineages, (axis,))
                sign = -1 if position % 2 else 1
                value[lower[(executed, remaining)]][column] += sign
                value[lower[(state, remaining)]][column] -= sign
        boundaries.append(tuple(tuple(row) for row in value))
    return tuple(boundaries)


def _permutation_sign(sequence: tuple[tuple[int, int], ...]) -> int:
    canonical = tuple(sorted(sequence))
    if len(set(sequence)) != len(sequence):
        raise ValueError("admitted colored cell collapsed under forgetting")
    position = {value: index for index, value in enumerate(canonical)}
    word = tuple(position[value] for value in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _forgetting(
    lineages: tuple[tuple[int, int], ...], cells: tuple[tuple[Cell, ...], ...],
    neutral: occ.OccurrenceFoldComplex,
) -> tuple[Matrix, ...]:
    result = []
    for degree, source_cells in enumerate(cells):
        target_index = {
            (cell.state, cell.proposals): index
            for index, cell in enumerate(neutral.cells[degree])
        }
        value = [[0] * len(source_cells) for _ in neutral.cells[degree]]
        for column, (state, pending) in enumerate(source_cells):
            proposals = tuple(tuple(sorted((state[lineages[axis][0]],
                                            state[lineages[axis][1]])))
                              for axis in pending)
            target = (state, tuple(sorted(proposals)))
            value[target_index[target]][column] = _permutation_sign(proposals)
        result.append(tuple(tuple(row) for row in value))
    return tuple(result)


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


def _sparse(value) -> tuple[tuple[int, int], ...]:
    return tuple((index, int(entry)) for index, entry in enumerate(value) if entry)


def _kernel_data(forgetting: tuple[Matrix, ...]):
    from sage.all import ZZ, matrix, vector

    pivots = []
    frees = []
    bases = []
    saturated = True
    for entries in forgetting:
        target_rank = len(entries)
        source_rank = len(entries[0]) if entries else 0
        value = _sage(entries, target_rank, source_rank)
        degree_pivots = []
        degree_frees = []
        vectors = []
        for row in range(target_rank):
            columns = [column for column in range(source_rank) if value[row, column]]
            if not columns:
                raise AssertionError("clean forgetting map is not onto")
            pivot = columns[0]
            degree_pivots.append(pivot)
            for column in columns[1:]:
                item = vector(ZZ, source_rank)
                item[column] = 1
                item[pivot] = -int(value[row, column]) * int(value[row, pivot])
                vectors.append(item)
                degree_frees.append(column)
        basis = matrix(ZZ, source_rank, len(vectors),
                       lambda row, column: vectors[column][row])
        saturated = saturated and (
            tuple(sorted(degree_pivots + degree_frees)) == tuple(range(source_rank))
            and value * basis == 0
        )
        pivots.append(tuple(degree_pivots))
        frees.append(tuple(degree_frees))
        bases.append(basis)
    return tuple(pivots), tuple(frees), tuple(bases), bool(saturated)


def _kernel_coordinates(basis, frees: tuple[int, ...], vector):
    from sage.all import ZZ, vector as sage_vector

    coordinates = sage_vector(ZZ, [vector[column] for column in frees])
    if basis * coordinates != vector:
        raise AssertionError("clean kernel coordinates do not replay")
    return coordinates


def _class_data(certificate: ic.IntegralChainCertificate, degree: int, chain):
    from sage.all import ZZ, matrix, vector

    homology = certificate.homology[degree]
    boundary = (_sage(certificate.boundaries[degree - 1],
                      certificate.chain_ranks[degree - 1],
                      certificate.chain_ranks[degree])
                if degree else matrix(ZZ, 0, certificate.chain_ranks[0]))
    if boundary * chain != 0:
        return False, (), (), None
    kernel = _sage(homology.kernel_basis_rows, homology.kernel_rank,
                   certificate.chain_ranks[degree]).transpose()
    coordinates = vector(ZZ, kernel.solve_right(chain)) if homology.kernel_rank else vector(ZZ, 0)
    left = _sage(homology.smith_left, homology.kernel_rank,
                 homology.kernel_rank)
    smith = left * coordinates
    residues = tuple((index, int(smith[index] % diagonal), diagonal)
                     for index, diagonal in enumerate(homology.smith_diagonal)
                     if diagonal > 1)
    free = any(smith[index]
               for index in range(len(homology.smith_diagonal), len(smith)))
    zero = not free and all(smith[index] % diagonal == 0
                            for index, diagonal in enumerate(homology.smith_diagonal))
    if free:
        order = None
    elif zero:
        order = 1
    else:
        order = 1
        for index, diagonal in enumerate(homology.smith_diagonal):
            order = math.lcm(order, diagonal // math.gcd(diagonal, int(smith[index])))
    return bool(zero), _sparse(smith), residues, order


def _source_cycles_zero(
    source: ic.IntegralChainCertificate, target: ic.IntegralChainCertificate,
    degree_two_map: Matrix,
) -> bool:
    from sage.all import ZZ, vector

    source_h2 = source.homology[2]
    cycles = _sage(source_h2.kernel_basis_rows, source_h2.kernel_rank,
                   source.chain_ranks[2]).transpose()
    mapping = _sage(degree_two_map, target.chain_ranks[2], source.chain_ranks[2])
    return all(_class_data(target, 2, vector(ZZ, mapping * cycles.column(column)))[0]
               for column in range(cycles.ncols()))


def _build_refinement(kind: str, neutral: occ.OccurrenceFoldComplex) -> CleanRefinement:
    from sage.all import ZZ, matrix

    lineages = _lineages(kind)
    states = _states(lineages)
    cells, candidate_count = _cells(lineages, states)
    boundaries = _boundaries(lineages, cells)
    chain_ranks = tuple(len(degree) for degree in cells)
    source = ic.build_integral_chain_certificate(
        f"work148-clean/{kind}/source", chain_ranks, boundaries,
    )
    forgetting = _forgetting(lineages, cells, neutral)
    maps = tuple(_sage(value, neutral.chain_ranks[degree], chain_ranks[degree])
                 for degree, value in enumerate(forgetting))
    source_boundaries = tuple(matrix(ZZ, value) for value in boundaries)
    target_boundaries = tuple(matrix(ZZ, value) for value in neutral.boundaries)
    chain_map = all(
        target_boundaries[degree - 1] * maps[degree]
            == maps[degree - 1] * source_boundaries[degree - 1]
        for degree in range(1, len(maps))
    )
    pivots, frees, bases, saturated = _kernel_data(forgetting)
    kernel_boundaries = []
    for degree in range(1, len(bases)):
        image = source_boundaries[degree - 1] * bases[degree]
        if bases[degree - 1].ncols() == 0:
            coordinates = matrix(ZZ, 0, bases[degree].ncols())
        elif bases[degree].ncols() == 0:
            coordinates = matrix(ZZ, bases[degree - 1].ncols(), 0)
        else:
            rational = bases[degree - 1].solve_right(image)
            if any(value.denominator() != 1 for value in rational.list()):
                raise AssertionError("clean kernel boundary is nonintegral")
            coordinates = matrix(ZZ, rational)
        if bases[degree - 1] * coordinates != image:
            raise AssertionError("clean kernel boundary square failed")
        kernel_boundaries.append(_tuple_matrix(coordinates))
    kernel = ic.build_integral_chain_certificate(
        f"work148-clean/{kind}/kernel",
        tuple(value.ncols() for value in bases), tuple(kernel_boundaries),
    )
    target_cycle = _dense(neutral.chain_ranks[2], TARGET_CYCLE_ENTRIES)
    target_filler = _dense(neutral.chain_ranks[3], TARGET_FILLER_ENTRIES)
    sections = []
    for degree, mapping in enumerate(maps):
        section = matrix(ZZ, chain_ranks[degree], neutral.chain_ranks[degree])
        for row, column in enumerate(pivots[degree]):
            section[column, row] = mapping[row, column]
        if mapping * section != 1:
            raise AssertionError("clean signed section failed")
        sections.append(section)
    lift = sections[2] * target_cycle
    defect = source_boundaries[1] * lift
    defect_coordinates = _kernel_coordinates(bases[1], frees[1], defect)
    zero, _smith, residues, order = _class_data(kernel, 1, defect_coordinates)
    lifted_filler = sections[3] * target_filler
    double_filler = 2 * lift - source_boundaries[2] * lifted_filler
    double_coordinates = _kernel_coordinates(bases[2], frees[2], double_filler)
    kernel_d2 = _sage(kernel_boundaries[1], kernel.chain_ranks[1],
                      kernel.chain_ranks[2])
    return _seal(CleanRefinement(
        kind, lineages, len(states), candidate_count, sum(chain_ranks),
        candidate_count - sum(chain_ranks), chain_ranks,
        tuple(sum(value != 0 for row in boundary for value in row)
              for boundary in boundaries), source.boundary_ranks,
        tuple(row.smith_diagonal for row in source.homology[:-1]),
        tuple((row.free_rank, row.torsion) for row in source.homology),
        tuple(int(value.rank()) for value in maps),
        all(value.rank() == value.nrows() for value in maps), bool(chain_map),
        kernel.chain_ranks, kernel.boundary_ranks,
        tuple((row.free_rank, row.torsion) for row in kernel.homology),
        saturated, _sparse(lift), _sparse(defect), _sparse(defect_coordinates),
        residues, int(order or 0),
        kernel_d2 * double_coordinates == 2 * defect_coordinates,
        _source_cycles_zero(source, neutral.chain_certificate, forgetting[2]),
        "",
    ))


@lru_cache(maxsize=1)
def _build_clean() -> CleanP4Review:
    from sage.all import ZZ, matrix

    neutral = occ.occurrence_fold_complex(4)
    cycle = _dense(neutral.chain_ranks[2], TARGET_CYCLE_ENTRIES)
    filler = _dense(neutral.chain_ranks[3], TARGET_FILLER_ENTRIES)
    target_profile = _class_data(neutral.chain_certificate, 2, cycle)
    coarse = _build_refinement("coarse", neutral)
    fine = _build_refinement("fine", neutral)
    return _seal(CleanP4Review(
        REVIEW_IDENTIFIER, _source_hashes(), neutral.chain_ranks,
        neutral.chain_certificate.boundary_ranks,
        tuple((row.free_rank, row.torsion)
              for row in neutral.chain_certificate.homology),
        matrix(ZZ, neutral.boundaries[1]) * cycle == 0,
        matrix(ZZ, neutral.boundaries[2]) * filler == 2 * cycle,
        int(target_profile[3] or 0), coarse, fine,
        coarse.chain_ranks != fine.chain_ranks
            and coarse.homology != fine.homology
            and len(coarse.lineages) != len(fine.lineages),
        coarse.defect_order == fine.defect_order == 2
            and coarse.kernel_homology[1][1] == fine.kernel_homology[1][1] == (2,),
        False, False, False, "",
    ))


def verify_clean_room_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanP4Review)
        and report == _build_clean()
        and (not require_frozen_digest or EXPECTED_CLEAN_DIGEST == "TO_FREEZE"
             or report.digest == EXPECTED_CLEAN_DIGEST)
        and (not replay_sources or report.lower_source_hashes == _source_hashes())
        and report.neutral_chain_ranks == (15, 31, 33, 16)
        and report.neutral_homology == ((1, ()), (0, ()), (0, (2,)), (0, ()))
        and report.neutral_cycle_closed and report.neutral_double_boundary
        and report.neutral_class_order == 2
        and report.coarse.chain_ranks == (15, 60, 63, 16)
        and report.fine.chain_ranks == (15, 70, 84, 24)
        and report.coarse.kernel_homology
            == ((0, ()), (5, (2,)), (6, ()), (0, ()))
        and report.fine.kernel_homology
            == ((0, ()), (6, (2,)), (10, ()), (0, ()))
        and report.coarse.forgetting_surjective
        and report.fine.forgetting_surjective
        and report.coarse.forgetting_chain_map and report.fine.forgetting_chain_map
        and report.coarse.kernel_saturated and report.fine.kernel_saturated
        and report.coarse.defect_order == report.fine.defect_order == 2
        and report.coarse.double_defect_equation
        and report.fine.double_defect_equation
        and report.coarse.source_two_cycles_map_zero
        and report.fine.source_two_cycles_map_zero
        and report.nonisomorphic and report.common_connecting_torsion
        and not report.production_imported
        and not report.all_color_theorem_claimed
        and not report.fine_to_coarse_map_claimed
    ))


def build_clean_room_review() -> CleanP4Review:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work148 clean reconstruction")
    return report


def _comparison_rows(clean: CleanP4Review, public: object) -> tuple[tuple[str, bool], ...]:
    return (
        ("identifier", public.identifier == "Coh_poly/work148-colored-p4-refinements/v1"),
        ("neutral-ranks", public.neutral_chain_ranks == clean.neutral_chain_ranks),
        ("neutral-homology", public.neutral_homology == clean.neutral_homology),
        ("coarse-census", (
            public.coarse.colored_complex.candidate_family_count,
            public.coarse.colored_complex.admitted_cell_count,
            public.coarse.colored_complex.rejected_family_count,
        ) == (clean.coarse.candidate_count, clean.coarse.admitted_count,
              clean.coarse.rejected_count)),
        ("fine-census", (
            public.fine.colored_complex.candidate_family_count,
            public.fine.colored_complex.admitted_cell_count,
            public.fine.colored_complex.rejected_family_count,
        ) == (clean.fine.candidate_count, clean.fine.admitted_count,
              clean.fine.rejected_count)),
        ("coarse-chain", public.coarse.colored_complex.chain_ranks
         == clean.coarse.chain_ranks),
        ("fine-chain", public.fine.colored_complex.chain_ranks
         == clean.fine.chain_ranks),
        ("coarse-boundary", public.coarse.colored_complex.boundary_ranks
         == clean.coarse.boundary_ranks),
        ("fine-boundary", public.fine.colored_complex.boundary_ranks
         == clean.fine.boundary_ranks),
        ("coarse-map", tuple(row.matrix_rank for row in public.coarse.forgetting_degrees)
         == clean.coarse.forgetting_ranks and public.coarse.forgetting_chain_map_checked),
        ("fine-map", tuple(row.matrix_rank for row in public.fine.forgetting_degrees)
         == clean.fine.forgetting_ranks and public.fine.forgetting_chain_map_checked),
        ("coarse-kernel", public.coarse.kernel.chain_ranks == clean.coarse.kernel_ranks
         and public.coarse.kernel.homology == clean.coarse.kernel_homology),
        ("fine-kernel", public.fine.kernel.chain_ranks == clean.fine.kernel_ranks
         and public.fine.kernel.homology == clean.fine.kernel_homology),
        ("coarse-defect", public.coarse.lift_defect.defect_profile.exact_order
         == clean.coarse.defect_order and public.coarse.lift_defect.lift_boundary
         == clean.coarse.lift_boundary),
        ("fine-defect", public.fine.lift_defect.defect_profile.exact_order
         == clean.fine.defect_order and public.fine.lift_defect.lift_boundary
         == clean.fine.lift_boundary),
        ("source-h2-maps", public.coarse.homology_map_in_degree_two_is_zero
         and public.fine.homology_map_in_degree_two_is_zero),
        ("nonisomorphic", public.comparison.nonisomorphic_chain_ranks
         and clean.nonisomorphic),
        ("common-connecting", public.comparison.common_connecting_order == 2
         and clean.common_connecting_torsion),
        ("tower-deferred", not public.comparison.fine_to_coarse_map_constructed
         and not clean.fine_to_coarse_map_claimed),
        ("no-globalization", not public.comparison.global_colored_theorem_claimed
         and not clean.all_color_theorem_claimed),
    )


def review_public_artifacts(
    clean: CleanP4Review | None = None,
) -> ColoredP4Review:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("clean review is not frozen")
    public_module = importlib.import_module("apoly.colored_p4_refinements")
    public = public_module.self_check(replay_sources=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/colored_p4_refinements.py").read_bytes()
    ).hexdigest()
    comparison = _seal(PublicComparison(
        production_sha, public.digest, _comparison_rows(clean, public),
        tuple(public_module.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(ColoredP4Review(REVIEW_IDENTIFIER, clean, comparison, ""))


def verify_colored_p4_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, ColoredP4Review)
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


def _mutate(report: CleanP4Review, **updates: object) -> CleanP4Review:
    return _seal(replace(report, **updates, digest=""))


def focused_attacks(
    report: CleanP4Review | None = None,
) -> tuple[tuple[str, bool], ...]:
    base = report or build_clean_room_review()
    bad_coarse = _seal(replace(base.coarse, defect_order=1, digest=""))
    bad_fine = _seal(replace(base.fine, source_two_cycles_map_zero=False, digest=""))
    attacks = (
        ("erase coarse torsion defect", _mutate(base, coarse=bad_coarse)),
        ("make fine source hit target torsion", _mutate(base, fine=bad_fine)),
        ("identify the refinements", _mutate(base, nonisomorphic=False)),
        ("invent fine-to-coarse arrow", _mutate(base, fine_to_coarse_map_claimed=True)),
        ("globalize colored theorem", _mutate(base, all_color_theorem_claimed=True)),
        ("change neutral order", _mutate(base, neutral_class_order=3)),
        ("claim production import in clean phase", _mutate(base, production_imported=True)),
        ("erase common connecting torsion", _mutate(base, common_connecting_torsion=False)),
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
    return verify_colored_p4_review(
        review_public_artifacts(clean), replay_sources=replay_sources,
    )
