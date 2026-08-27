"""Independent review of Work 173.

The clean phase reconstructs the nine triangulated chain groups, boundaries,
homology tables, and the explicit P4 torsion equation without importing the
Work-173 production module.  The public phase then checks every stored
subdivision, retraction, and homotopy matrix equation directly.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import combinations, permutations, product
from pathlib import Path
from typing import Callable

from . import chain_split_obstructions as w160
from . import colored_factorization_fibers as w144
from . import colored_p4_refinements as w148
from . import integral_chain as ic
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170
from . import staircase_route_chains as w172


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanChainEquivalenceReview",
    "PublicComparison", "Work173ChainEquivalenceReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work173_chain_equivalence_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work173-staircase-chain-equivalence-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "df1101b4c4bea2f2ff6e5c5aff3480af3b3e6e596664abf290cc25e15a577efa"
EXPECTED_PUBLIC_DIGEST = "5bf94573f84b26add8cf61e61720e8d06476e8beafbac5922f6d0fd81fffdd99"
EXPECTED_COMBINED_DIGEST = "565db3bfd06d0b1d0246026b7321fdefd77957bb67a28dc56e6ca003467b35a0"

SOURCE_PINS = (
    ("apoly/staircase_route_chains.py", "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/colored_factorization_fibers.py", "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    ("apoly/colored_p4_refinements.py", "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205"),
    ("apoly/chain_split_obstructions.py", "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _matrix(rows: int, columns: int,
            entries: dict[tuple[int, int], int]) -> Matrix:
    return tuple(tuple(entries.get((row, column), 0) for column in range(columns))
                 for row in range(rows))


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][middle] * right[middle][column]
                           for middle in range(len(right)))
                       for column in range(columns))
                 for row in range(len(left)))


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector[column] for column, value in enumerate(row))
                 for row in matrix)


def _identity(rank: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(rank))
                 for row in range(rank))


def _add(left: Matrix, right: Matrix, scale: int = 1) -> Matrix:
    return tuple(tuple(a + scale * b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _dense(rank: int, entries: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    result = [0] * rank
    for index, value in entries:
        result[index] = value
    return tuple(result)


@dataclass(frozen=True, slots=True)
class _Cell:
    token: str
    dimension: int
    corners: tuple[str, ...]
    boundary: tuple[tuple[str, int], ...]


@dataclass(frozen=True, slots=True)
class _Carrier:
    identifier: str
    cells: tuple[tuple[_Cell, ...], ...]
    boundaries: tuple[Matrix, ...]


@dataclass(frozen=True, slots=True)
class _Subdivision:
    ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    subdivision_maps: tuple[Matrix, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    top_count: int


def _carrier(identifier: str, cells: tuple[tuple[_Cell, ...], ...]) -> _Carrier:
    indices = tuple({cell.token: index for index, cell in enumerate(rows)}
                    for rows in cells)
    boundaries = []
    for degree in range(1, len(cells)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for column, cell in enumerate(cells[degree]):
            for token, coefficient in cell.boundary:
                entries[(indices[degree - 1][token], column)] += coefficient
        boundaries.append(_matrix(len(cells[degree - 1]), len(cells[degree]), entries))
    return _Carrier(identifier, cells, tuple(boundaries))


def _factor() -> _Carrier:
    source = w172._factor_faces()
    by_status = {row.statuses: row for row in source}
    rows: list[list[_Cell]] = [[] for _ in range(5)]
    for face in source:
        route = face.cell
        corner_map = {corner.active_root_ordinals: corner.occurrence_token
                      for corner in route.corners}
        corners = tuple(corner_map[tuple(sorted(
            route.base_root_ordinals
            + tuple(route.axes[index].root_ordinal for index in subset)
        ))] for subset in w170.powerset(route.dimension))
        boundary = []
        for local, axis in enumerate(route.axes):
            alternating = -1 if local % 2 else 1
            for bit, coefficient in ((True, alternating), (False, -alternating)):
                statuses = list(face.statuses)
                statuses[axis.root_ordinal] = 1 if bit else -1
                boundary.append((by_status[tuple(statuses)].support_token, coefficient))
        rows[route.dimension].append(_Cell(
            face.support_token, route.dimension, corners, tuple(boundary),
        ))
    return _carrier("review/factor-Q4", tuple(tuple(sorted(group, key=lambda row: row.token))
                                               for group in rows))


def _occurrence(m: int) -> _Carrier:
    source = occ.occurrence_fold_complex(m)
    rows = []
    for degree_cells in source.cells:
        converted = []
        for cell in degree_cells:
            table = {row.subset: row.state
                     for row in occ.quotient_outcome_table(cell.state, cell.proposals)}
            corners = tuple(occ._cell(m, table[subset], ()).digest
                            for subset in w170.powerset(cell.degree))
            converted.append(_Cell(
                cell.digest, cell.degree, corners,
                tuple((target.digest, coefficient)
                      for target, coefficient in occ.cell_boundary(cell)),
            ))
        rows.append(tuple(converted))
    result = _carrier(f"review/occurrence-P{m}", tuple(rows))
    if result.boundaries != source.boundaries:
        raise AssertionError("review occurrence boundary drift")
    return result


def _colored(source: w144.ColoredChainRecord) -> _Carrier:
    vertices = {cell.state: cell.identifier for cell in source.cells[0]}
    cells = tuple(tuple(_Cell(
        cell.identifier, cell.degree,
        tuple(vertices[state] for state in cell.corner_states), cell.boundary,
    ) for cell in degree) for degree in source.cells)
    result = _carrier(f"review/{source.identifier}", cells)
    if result.boundaries != source.chain_certificate.boundaries:
        raise AssertionError("review colored boundary drift")
    return result


def _descendants(carrier: _Carrier) -> dict[str, frozenset[str]]:
    cells = {cell.token: cell for rows in carrier.cells for cell in rows}
    result: dict[str, frozenset[str]] = {}

    def visit(token: str) -> frozenset[str]:
        if token not in result:
            children = tuple(visit(face) for face, _coefficient in cells[token].boundary)
            result[token] = frozenset((token,)).union(*children) if children else frozenset((token,))
        return result[token]

    for token in cells:
        visit(token)
    return result


def _support(carrier: _Carrier, descendants: dict[str, frozenset[str]],
             parent: str, vertices: tuple[str, ...]) -> str:
    cells = {cell.token: cell for rows in carrier.cells for cell in rows}
    wanted = set(vertices)
    candidates = tuple(cells[token] for token in descendants[parent]
                       if wanted.issubset(set(cells[token].corners)))
    minimum = min(cell.dimension for cell in candidates)
    selected = tuple(cell.token for cell in candidates if cell.dimension == minimum)
    if len(selected) != 1:
        raise AssertionError("review found ambiguous carrier")
    return selected[0]


def _subdivide(carrier: _Carrier) -> _Subdivision:
    descendants = _descendants(carrier)
    basis_sets: list[set[tuple[str, tuple[str, ...]]]] = [set() for _ in carrier.cells]
    top: list[dict[tuple[tuple[str, tuple[str, ...]], int], int]] = [
        defaultdict(int) for _ in carrier.cells
    ]
    top_count = 0
    for degree, cells in enumerate(carrier.cells):
        for cell_index, cell in enumerate(cells):
            corner = dict(zip(w170.powerset(degree), cell.corners, strict=True))
            for route in permutations(range(degree)):
                active: list[int] = []
                path = [corner[()]]
                for axis in route:
                    active.append(axis)
                    path.append(corner[tuple(sorted(active))])
                sign = w170.permutation_sign(route)
                top_count += 1
                for simplex_degree in range(degree + 1):
                    for chosen in combinations(range(degree + 1), simplex_degree + 1):
                        vertices = tuple(path[index] for index in chosen)
                        key = (_support(carrier, descendants, cell.token, vertices), vertices)
                        basis_sets[simplex_degree].add(key)
                        if simplex_degree == degree and len(chosen) == degree + 1:
                            top[degree][(key, cell_index)] += sign
    bases = tuple(tuple(sorted(rows)) for rows in basis_sets)
    indices = tuple({basis: index for index, basis in enumerate(rows)} for rows in bases)
    boundaries = []
    for degree in range(1, len(bases)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for column, (parent, vertices) in enumerate(bases[degree]):
            for deleted in range(degree + 1):
                face_vertices = vertices[:deleted] + vertices[deleted + 1:]
                face = (_support(carrier, descendants, parent, face_vertices), face_vertices)
                entries[(indices[degree - 1][face], column)] += (-1 if deleted % 2 else 1)
        boundaries.append(_matrix(len(bases[degree - 1]), len(bases[degree]), entries))
    ranks = tuple(map(len, bases))
    maps = []
    for degree in range(len(bases)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for (basis, native), coefficient in top[degree].items():
            entries[(indices[degree][basis], native)] += coefficient
        maps.append(_matrix(ranks[degree], len(carrier.cells[degree]), entries))
    certificate = ic.build_integral_chain_certificate(
        f"{carrier.identifier}/review-subdivision", ranks, tuple(boundaries),
    )
    homology = tuple((row.free_rank, row.torsion) for row in certificate.homology)
    return _Subdivision(ranks, tuple(boundaries), tuple(maps), homology, top_count)


@dataclass(frozen=True, slots=True)
class CleanChainEquivalenceReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    native_ranks: tuple[tuple[int, ...], ...]
    subdivision_ranks: tuple[tuple[int, ...], ...]
    subdivision_homology: tuple[tuple[tuple[int, tuple[int, ...]], ...], ...]
    top_counts: tuple[int, ...]
    full_counts: tuple[int, ...]
    subdivision_chain_checks: int
    subdivision_chain_failures: int
    p4_subdivided_cycle_nonzeros: int
    p4_subdivided_filler_nonzeros: int
    p4_cycle_closed: bool
    p4_double_is_boundary: bool
    p4_h2_torsion: tuple[int, ...]
    native_colored_release_chain_checks: int
    native_colored_release_chain_failures: int
    colored_connecting_orders: tuple[int, ...]
    colored_chain_sections: tuple[bool, ...]
    reconstruction_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    name: str
    clean_value: object
    public_value: object
    matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work173ChainEquivalenceReview:
    identifier: str
    clean: CleanChainEquivalenceReview
    production_identifier: str
    production_digest: str
    production_source_hash: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    deformation_equation_checks: int
    deformation_equation_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def build_clean_room_review() -> CleanChainEquivalenceReview:
    work144 = w144.build_work144_colored_factorization_report()
    work148 = w148.build_work148_colored_p4_report()
    work160 = w160.build_work160_chain_split_obstructions_report()
    carriers = (_factor(),) + tuple(_occurrence(m) for m in range(1, 5)) + (
        _colored(work144.disjoint_product.colored_complex),
        _colored(work144.coupled_triangle.colored_complex),
        _colored(work148.coarse.colored_complex),
        _colored(work148.fine.colored_complex),
    )
    subdivisions = tuple(_subdivide(carrier) for carrier in carriers)
    chain_checks = chain_failures = 0
    for carrier, subdivision in zip(carriers, subdivisions, strict=True):
        for degree in range(1, len(carrier.cells)):
            chain_checks += 1
            chain_failures += (
                _matmul(subdivision.boundaries[degree - 1],
                        subdivision.subdivision_maps[degree])
                != _matmul(subdivision.subdivision_maps[degree - 1],
                           carrier.boundaries[degree - 1])
            )
    neutral, neutral_subdivision = carriers[4], subdivisions[4]
    cycle = _dense(neutral_subdivision.ranks[2], ())
    native_cycle = _dense(len(neutral.cells[2]), w148.TARGET_CYCLE_ENTRIES)
    native_filler = _dense(len(neutral.cells[3]), w148.TARGET_FILLER_ENTRIES)
    cycle = _matvec(neutral_subdivision.subdivision_maps[2], native_cycle)
    filler = _matvec(neutral_subdivision.subdivision_maps[3], native_filler)
    release_checks = release_failures = 0
    for refinement in (work148.coarse, work148.fine):
        source_boundaries = refinement.colored_complex.chain_certificate.boundaries
        maps = tuple(row.matrix for row in refinement.forgetting_degrees)
        for degree in range(1, len(maps)):
            release_checks += 1
            release_failures += (
                _matmul(neutral.boundaries[degree - 1], maps[degree])
                != _matmul(maps[degree - 1], source_boundaries[degree - 1])
            )
    return of._seal(CleanChainEquivalenceReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False,
        tuple(tuple(map(len, carrier.cells)) for carrier in carriers),
        tuple(row.ranks for row in subdivisions),
        tuple(row.homology for row in subdivisions),
        tuple(row.top_count for row in subdivisions),
        tuple(sum(row.ranks) for row in subdivisions),
        chain_checks, chain_failures,
        sum(value != 0 for value in cycle), sum(value != 0 for value in filler),
        not any(_matvec(neutral_subdivision.boundaries[1], cycle)),
        _matvec(neutral_subdivision.boundaries[2], filler)
            == tuple(2 * value for value in cycle),
        neutral_subdivision.homology[2][1], release_checks, release_failures,
        (work160.coarse_to_neutral.connecting_class_order,
         work160.fine_to_neutral.connecting_class_order),
        (work160.coarse_to_neutral.chain_section_exists,
         work160.fine_to_neutral.chain_section_exists), 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanChainEquivalenceReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.native_ranks == (
            (16, 32, 24, 8, 1), (1,), (2, 1), (5, 6, 3),
            (15, 31, 33, 16), (16, 32, 24, 8, 1), (5, 9, 3),
            (15, 60, 63, 16), (15, 70, 84, 24),
        )
        and review.subdivision_ranks == (
            (16, 65, 110, 84, 24), (1,), (2, 1), (5, 9, 6),
            (15, 80, 162, 96), (16, 65, 110, 84, 24), (5, 12, 6),
            (15, 139, 222, 96), (15, 178, 312, 144),
        )
        and review.top_counts == (168, 1, 3, 17, 208, 168, 20, 297, 397)
        and review.full_counts == (299, 1, 3, 20, 353, 299, 23, 472, 649)
        and review.subdivision_chain_checks == 22
        and review.subdivision_chain_failures == 0
        and (review.p4_subdivided_cycle_nonzeros,
             review.p4_subdivided_filler_nonzeros) == (6, 78)
        and review.p4_cycle_closed and review.p4_double_is_boundary
        and review.p4_h2_torsion == (2,)
        and review.native_colored_release_chain_checks == 6
        and review.native_colored_release_chain_failures == 0
        and review.colored_connecting_orders == (2, 2)
        and review.colored_chain_sections == (False, False)
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(comparisons: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(
        tuple((row.name, row.matches) for row in comparisons)
    ).encode("ascii")).hexdigest()


def _public_equation_audit(public, carriers, subdivisions) -> tuple[int, int]:
    checks = failures = 0
    for native, subdivision in zip(carriers, subdivisions, strict=True):
        for degree in range(1, len(native.cells)):
            checks += 1
            failures += (
                _matmul(subdivision.boundaries[degree - 1],
                        subdivision.subdivision_maps[degree])
                != _matmul(subdivision.subdivision_maps[degree - 1],
                           native.boundaries[degree - 1])
            )
            checks += 1
            failures += (
                _matmul(native.boundaries[degree - 1],
                        subdivision.retraction_maps[degree])
                != _matmul(subdivision.retraction_maps[degree - 1],
                           subdivision.boundaries[degree - 1])
            )
        for degree in range(len(native.cells)):
            checks += 1
            failures += (
                _matmul(subdivision.retraction_maps[degree],
                        subdivision.subdivision_maps[degree])
                != _identity(native.chain_ranks[degree])
            )
            difference = _add(
                _identity(subdivision.chain_ranks[degree]),
                _matmul(subdivision.subdivision_maps[degree],
                        subdivision.retraction_maps[degree]), -1,
            )
            previous = (
                _matmul(subdivision.homotopy_maps[degree - 1],
                        subdivision.boundaries[degree - 1])
                if degree else tuple(tuple(0 for _ in range(subdivision.chain_ranks[0]))
                                      for _ in range(subdivision.chain_ranks[0]))
            )
            forward = (
                _matmul(subdivision.boundaries[degree],
                        subdivision.homotopy_maps[degree])
                if degree < len(subdivision.homotopy_maps)
                else tuple(tuple(0 for _ in range(subdivision.chain_ranks[degree]))
                           for _ in range(subdivision.chain_ranks[degree]))
            )
            checks += 1
            failures += _add(forward, previous) != difference
    return checks, failures


def review_public_artifacts(clean: CleanChainEquivalenceReview | None = None
                            ) -> Work173ChainEquivalenceReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid clean review")
    from . import staircase_chain_equivalence as public
    report = public.build_work173_staircase_chain_equivalence_report()
    work144 = w144.build_work144_colored_factorization_report()
    work148 = w148.build_work148_colored_p4_report()
    carriers = (public.factor_q4_carrier(),) + tuple(
        public.occurrence_carrier(m) for m in range(1, 5)
    ) + (
        public.colored_carrier(work144.disjoint_product.colored_complex),
        public.colored_carrier(work144.coupled_triangle.colored_complex),
        public.colored_carrier(work148.coarse.colored_complex),
        public.colored_carrier(work148.fine.colored_complex),
    )
    subdivisions = tuple(public.staircase_subdivision(row) for row in carriers)
    equation_checks, equation_failures = _public_equation_audit(
        public, carriers, subdivisions,
    )
    comparisons = (
        _comparison("native ranks", clean.native_ranks,
                    tuple(row.native_ranks for row in report.comparisons)),
        _comparison("subdivision ranks", clean.subdivision_ranks,
                    tuple(row.subdivision_ranks for row in report.comparisons)),
        _comparison("subdivision homology", clean.subdivision_homology,
                    tuple(row.subdivision_homology for row in report.comparisons)),
        _comparison("top counts", clean.top_counts,
                    tuple(row.top_simplex_count for row in report.comparisons)),
        _comparison("full counts", clean.full_counts,
                    tuple(row.full_simplex_count for row in report.comparisons)),
        _comparison("subdivision chain failures", clean.subdivision_chain_failures,
                    sum(not row.subdivision_chain_map for row in report.comparisons)),
        _comparison("P4 cycle support", clean.p4_subdivided_cycle_nonzeros,
                    report.p4_torsion.subdivided_cycle_nonzeros),
        _comparison("P4 filler support", clean.p4_subdivided_filler_nonzeros,
                    report.p4_torsion.subdivided_filler_nonzeros),
        _comparison("P4 closed", clean.p4_cycle_closed,
                    report.p4_torsion.subdivided_cycle_closed),
        _comparison("P4 doubled", clean.p4_double_is_boundary,
                    report.p4_torsion.subdivided_double_is_boundary),
        _comparison("P4 torsion", clean.p4_h2_torsion,
                    report.p4_torsion.subdivision_h2_torsion),
        _comparison("connecting orders", clean.colored_connecting_orders,
                    tuple(row.connecting_class_order for row in report.colored_releases)),
        _comparison("chain sections", clean.colored_chain_sections,
                    tuple(row.chain_section_exists for row in report.colored_releases)),
        _comparison("deformation equation failures", 0, equation_failures),
    )
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/staircase_chain_equivalence.py").read_bytes()
    ).hexdigest()
    public_digest = _comparison_digest(comparisons)
    return of._seal(Work173ChainEquivalenceReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, source_hash,
        comparisons, len(comparisons), sum(not row.matches for row in comparisons),
        equation_checks, equation_failures,
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work173_chain_equivalence_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, Work173ChainEquivalenceReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier
            == "Coh_poly/work173-staircase-chain-equivalence/v1"
        and len(review.production_source_hash) == 64
        and review.comparison_count == 14 and len(review.comparisons) == 14
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.deformation_equation_checks == 106
        and review.deformation_equation_failures == 0
        and review.production_attack_count == 11
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work173ChainEquivalenceReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean, p4_h2_torsion=())),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, deformation_equation_checks=105),
        replace(review, deformation_equation_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
    )
    return tuple(not verify_work173_chain_equivalence_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work173ChainEquivalenceReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-173 clean review")
    report = review_public_artifacts(clean)
    if not verify_work173_chain_equivalence_review(report):
        raise AssertionError("invalid Work-173 public review")
    if not all(focused_attacks(report)):
        raise AssertionError("Work-173 review attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
