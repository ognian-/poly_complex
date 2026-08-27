"""Independent Work-172 staircase-chain reconstruction.

The clean phase implements its own sparse-chain arithmetic.  It imports the
released Work-170 Boolean cells and Work-138 occurrence carrier, but never
imports Work-172 production before the public comparison phase.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import product, permutations
from math import factorial
from pathlib import Path
from typing import Callable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanStaircaseReview", "PublicComparison",
    "Work172StaircaseReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work172_staircase_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work172-staircase-route-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "3b5d83eb17c42b394646c539427337ffdaafd774386fa6469de9de42318fb6b2"
EXPECTED_PUBLIC_DIGEST = "6a3136ac0bf901a8ed16adcb7ca8eafe519a49982a12a143039492ac9e1109f9"
EXPECTED_COMBINED_DIGEST = "42056ce6fd9acac7a67d8090ead0335c39f74a2c9105a70778ee13645c762916"

SOURCE_PINS = (
    (
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
    ),
    (
        "apoly/occurrence_fiber.py",
        "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8",
    ),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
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


def _sign(word: tuple[int, ...]) -> int:
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _clean(values):
    return {key: value for key, value in values.items() if value}


def _route_vertices(cell: w170.BooleanRouteCell, permutation):
    corner = {row.active_root_ordinals: row.occurrence_token for row in cell.corners}
    active = list(cell.base_root_ordinals)
    vertices = [corner[tuple(sorted(active))]]
    for local_axis in permutation:
        active.append(cell.axes[local_axis].root_ordinal)
        vertices.append(corner[tuple(sorted(active))])
    return tuple(vertices)


def _tri(cell: w170.BooleanRouteCell, support: str):
    result = defaultdict(int)
    for route in permutations(range(cell.dimension)):
        result[(support, _route_vertices(cell, route))] += _sign(route)
    return _clean(result)


def _boundary(cell, support, target_support):
    if cell.dimension == 0:
        return {}, 0
    result = defaultdict(int)
    raw = 0
    for route in permutations(range(cell.dimension)):
        vertices = _route_vertices(cell, route)
        root_order = tuple(cell.axes[index].root_ordinal for index in route)
        for deleted in range(cell.dimension + 1):
            if deleted == 0:
                face_support = target_support(root_order[0], True)
            elif deleted == cell.dimension:
                face_support = target_support(root_order[-1], False)
            else:
                face_support = support
            result[(face_support, vertices[:deleted] + vertices[deleted + 1:])] += (
                _sign(route) * (-1 if deleted % 2 else 1)
            )
            raw += 1
    return _clean(result), raw


def _scaled_sum(rows):
    result = defaultdict(int)
    for scalar, chain in rows:
        for key, coefficient in chain.items():
            result[key] += scalar * coefficient
    return _clean(result)


@dataclass(frozen=True, slots=True)
class CleanStaircaseReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    local_top_counts: tuple[int, ...]
    local_raw_boundary_counts: tuple[int, ...]
    local_internal_raw_counts: tuple[int, ...]
    local_external_counts: tuple[int, ...]
    local_identity_failures: int
    factor_chain_ranks: tuple[int, ...]
    factor_face_cells: int
    factor_top_simplices: int
    factor_raw_boundary_terms: int
    factor_nonzero_boundary_terms: int
    factor_chain_failures: int
    occurrence_cells: tuple[int, ...]
    occurrence_top_simplices: tuple[int, ...]
    occurrence_display_paths: tuple[int, ...]
    occurrence_collision_excess: tuple[int, ...]
    occurrence_raw_boundary_terms: tuple[int, ...]
    occurrence_nonzero_boundary_terms: tuple[int, ...]
    occurrence_negative_transports: tuple[int, ...]
    occurrence_chain_failures: tuple[int, ...]
    nonunit_coefficient_count: int
    inverse_constructed: bool
    homology_transport_claimed: bool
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
class Work172StaircaseReview:
    identifier: str
    clean: CleanStaircaseReview
    production_identifier: str
    production_digest: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def _generic(q: int):
    return w170.make_root_cell(
        f"work172-review/Q{q}", "review-generic", tuple(range(q)),
        lambda active: active, lambda state: state, "clean generic source",
    )


def _local_reconstruction():
    top = []
    raw = []
    internal = []
    external = []
    failures = nonunit = 0
    for q in range(5):
        cell = _generic(q)
        top_chain = _tri(cell, cell.identifier)
        top.append(len(top_chain))
        if q == 0:
            boundary, raw_count, rhs = {}, 0, {}
        else:
            faces = {
                (cell.axes[index].root_ordinal, bit):
                    w170.restrict_face(cell, index, bit)
                for index in range(q) for bit in (False, True)
            }
            boundary, raw_count = _boundary(
                cell, cell.identifier,
                lambda axis, bit: faces[(axis, bit)].identifier,
            )
            rhs_rows = []
            for local in range(q):
                alternating = -1 if local % 2 else 1
                rhs_rows.extend((
                    (alternating, _tri(faces[(local, True)],
                                       faces[(local, True)].identifier)),
                    (-alternating, _tri(faces[(local, False)],
                                        faces[(local, False)].identifier)),
                ))
            rhs = _scaled_sum(rhs_rows)
        raw.append(raw_count)
        internal.append(0 if q == 0 else (q - 1) * factorial(q))
        external.append(len(boundary))
        failures += boundary != rhs
        nonunit += sum(abs(value) != 1 for value in boundary.values())
    return tuple(top), tuple(raw), tuple(internal), tuple(external), failures, nonunit


def _factor_reconstruction():
    root = w170._factor_fixture().root_cell
    faces = {}
    for statuses in product((-1, 0, 1), repeat=4):
        cell = root
        for root_axis, status in enumerate(statuses):
            if status:
                local = next(index for index, axis in enumerate(cell.axes)
                             if axis.root_ordinal == root_axis)
                cell = w170.restrict_face(cell, local, status == 1)
        word = "".join(map(str, statuses))
        faces[statuses] = (cell, f"review-factor/{word}")
    simplex_count = raw = nonzero = failures = nonunit = 0
    for statuses, (cell, support) in faces.items():
        simplex_count += len(_tri(cell, support))
        if cell.dimension == 0:
            boundary, raw_count, rhs = {}, 0, {}
        else:
            def target(axis, bit):
                changed = list(statuses)
                changed[axis] = 1 if bit else -1
                return faces[tuple(changed)][1]
            boundary, raw_count = _boundary(cell, support, target)
            rows = []
            for local, axis in enumerate(cell.axes):
                alternating = -1 if local % 2 else 1
                for bit, scalar in ((True, alternating), (False, -alternating)):
                    changed = list(statuses)
                    changed[axis.root_ordinal] = 1 if bit else -1
                    target_cell, target_token = faces[tuple(changed)]
                    rows.append((scalar, _tri(target_cell, target_token)))
            rhs = _scaled_sum(rows)
        raw += raw_count
        nonzero += len(boundary)
        nonunit += sum(abs(value) != 1 for value in boundary.values())
        failures += boundary != rhs
    ranks = tuple(sum(cell.dimension == degree for cell, _token in faces.values())
                  for degree in range(5))
    return ranks, len(faces), simplex_count, raw, nonzero, failures, nonunit


def _occ_table(cell):
    return {row.subset: row.state
            for row in occ.quotient_outcome_table(cell.state, cell.proposals)}


def _occ_vertices(cell, route):
    table = _occ_table(cell)
    active = ()
    vertices = [occ._cell(cell.m, table[active], ()).digest]
    for axis in route:
        active = tuple(sorted(active + (axis,)))
        vertices.append(occ._cell(cell.m, table[active], ()).digest)
    return tuple(vertices)


def _occ_tri(cell):
    result = defaultdict(int)
    for route in permutations(range(cell.degree)):
        result[(cell.digest, _occ_vertices(cell, route))] += _sign(route)
    return _clean(result)


def _occ_boundary(cell):
    if cell.degree == 0:
        return {}, 0
    result = defaultdict(int)
    raw = 0
    for route in permutations(range(cell.degree)):
        vertices = _occ_vertices(cell, route)
        for deleted in range(cell.degree + 1):
            if deleted == 0:
                support = occ._execute(cell, route[0])[0].digest
            elif deleted == cell.degree:
                support = occ._delete(cell, route[-1]).digest
            else:
                support = cell.digest
            result[(support, vertices[:deleted] + vertices[deleted + 1:])] += (
                _sign(route) * (-1 if deleted % 2 else 1)
            )
            raw += 1
    return _clean(result), raw


def _occurrence_reconstruction():
    cells_out = []
    simplices_out = []
    displays_out = []
    raw_out = []
    nonzero_out = []
    negative_out = []
    failure_out = []
    nonunit = 0
    for m in range(1, 5):
        complex_ = occ.occurrence_fold_complex(m)
        cells = simplices = raw = nonzero = negative = failures = 0
        displays = set()
        for degree_cells in complex_.cells:
            for cell in degree_cells:
                cells += 1
                top = _occ_tri(cell)
                simplices += len(top)
                table = _occ_table(cell)
                for route in permutations(range(cell.degree)):
                    active = ()
                    path = [table[active]]
                    for axis in route:
                        active = tuple(sorted(active + (axis,)))
                        path.append(table[active])
                    displays.add(tuple(path))
                boundary, raw_count = _occ_boundary(cell)
                rhs = _scaled_sum((coefficient, _occ_tri(target))
                                  for target, coefficient in occ.cell_boundary(cell))
                failures += boundary != rhs
                raw += raw_count
                nonzero += len(boundary)
                nonunit += sum(abs(value) != 1 for value in boundary.values())
                negative += sum(occ._execute(cell, axis)[1] == -1
                                for axis in range(cell.degree))
        cells_out.append(cells)
        simplices_out.append(simplices)
        displays_out.append(len(displays))
        raw_out.append(raw)
        nonzero_out.append(nonzero)
        negative_out.append(negative)
        failure_out.append(failures)
    collisions = tuple(left - right for left, right
                       in zip(simplices_out, displays_out, strict=True))
    return (tuple(cells_out), tuple(simplices_out), tuple(displays_out),
            collisions, tuple(raw_out), tuple(nonzero_out), tuple(negative_out),
            tuple(failure_out), nonunit)


def build_clean_room_review() -> CleanStaircaseReview:
    local = _local_reconstruction()
    factor = _factor_reconstruction()
    occurrence = _occurrence_reconstruction()
    failures = local[4] + factor[5] + sum(occurrence[7])
    return of._seal(CleanStaircaseReview(
        REVIEW_IDENTIFIER, SOURCE_PINS, False, local[0], local[1], local[2],
        local[3], local[4], factor[0], factor[1], factor[2], factor[3],
        factor[4], factor[5], occurrence[0], occurrence[1], occurrence[2],
        occurrence[3], occurrence[4], occurrence[5], occurrence[6],
        occurrence[7], local[5] + factor[6] + occurrence[8], False, False,
        failures, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, CleanStaircaseReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert review.digest == EXPECTED_CLEAN_DIGEST
        assert _pins_valid(review.source_pins)
        assert not review.production_imported
        assert review.local_top_counts == (1, 1, 2, 6, 24)
        assert review.local_raw_boundary_counts == (0, 2, 6, 24, 120)
        assert review.local_internal_raw_counts == (0, 0, 2, 12, 72)
        assert review.local_external_counts == (0, 2, 4, 12, 48)
        assert review.local_identity_failures == 0
        assert review.factor_chain_ranks == (16, 32, 24, 8, 1)
        assert (review.factor_face_cells, review.factor_top_simplices,
                review.factor_raw_boundary_terms,
                review.factor_nonzero_boundary_terms,
                review.factor_chain_failures) == (81, 168, 520, 304, 0)
        assert review.occurrence_cells == (1, 3, 14, 95)
        assert review.occurrence_top_simplices == (1, 3, 17, 208)
        assert review.occurrence_display_paths == (1, 3, 14, 100)
        assert review.occurrence_collision_excess == (0, 0, 3, 108)
        assert review.occurrence_raw_boundary_terms == (0, 2, 30, 644)
        assert review.occurrence_nonzero_boundary_terms == (0, 2, 24, 386)
        assert review.occurrence_negative_transports == (0, 0, 0, 7)
        assert review.occurrence_chain_failures == (0, 0, 0, 0)
        assert review.nonunit_coefficient_count == 0
        assert not review.inverse_constructed
        assert not review.homology_transport_claimed
        assert review.reconstruction_failures == 0
        return True
    return _fails_closed(check)


def review_public_artifacts(
    clean: CleanStaircaseReview | None = None,
) -> Work172StaircaseReview:
    if clean is None:
        clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-172 review")
    from . import staircase_route_chains as work
    report = work.self_check()
    projections = (
        ("local top counts", clean.local_top_counts,
         tuple(row.top_simplex_count for row in report.local)),
        ("local raw boundaries", clean.local_raw_boundary_counts,
         tuple(row.raw_boundary_term_count for row in report.local)),
        ("local internal counts", clean.local_internal_raw_counts,
         tuple(row.internal_raw_face_count for row in report.local)),
        ("local external counts", clean.local_external_counts,
         tuple(row.external_nonzero_term_count for row in report.local)),
        ("local failures", clean.local_identity_failures,
         sum(not row.boundary_identity for row in report.local)),
        ("factor ranks", clean.factor_chain_ranks, report.factor.chain_ranks),
        ("factor faces", clean.factor_face_cells, report.factor.face_cell_count),
        ("factor simplices", clean.factor_top_simplices,
         report.factor.top_simplex_occurrence_count),
        ("factor raw boundary", clean.factor_raw_boundary_terms,
         report.factor.raw_boundary_term_count),
        ("factor nonzero boundary", clean.factor_nonzero_boundary_terms,
         report.factor.nonzero_boundary_term_count),
        ("factor failures", clean.factor_chain_failures,
         report.factor.cell_chain_failures),
        ("occurrence cells", clean.occurrence_cells,
         tuple(row.source_cell_count for row in report.occurrence)),
        ("occurrence simplices", clean.occurrence_top_simplices,
         tuple(row.top_simplex_occurrence_count for row in report.occurrence)),
        ("occurrence displays", clean.occurrence_display_paths,
         tuple(row.displayed_top_simplex_count for row in report.occurrence)),
        ("occurrence collisions", clean.occurrence_collision_excess,
         tuple(row.token_collision_excess for row in report.occurrence)),
        ("occurrence raw boundary", clean.occurrence_raw_boundary_terms,
         tuple(row.raw_boundary_term_count for row in report.occurrence)),
        ("occurrence nonzero boundary", clean.occurrence_nonzero_boundary_terms,
         tuple(row.nonzero_boundary_term_count for row in report.occurrence)),
        ("negative transports", clean.occurrence_negative_transports,
         tuple(row.executed_face_transport_negative_count
               for row in report.occurrence)),
        ("occurrence failures", clean.occurrence_chain_failures,
         tuple(row.cell_chain_failures for row in report.occurrence)),
        ("no homology promotion", clean.homology_transport_claimed,
         bool(report.homology_transport_count)),
    )
    comparisons = tuple(of._seal(PublicComparison(
        name, left, right, left == right, "",
    )) for name, left, right in projections)
    public_digest = of._sha256(tuple(
        (row.name, row.clean_value, row.public_value, row.matches)
        for row in comparisons
    ))
    return of._seal(Work172StaircaseReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest,
        comparisons, len(comparisons), sum(not row.matches for row in comparisons),
        len(work.focused_attacks(report)),
        sum(not row for row in work.focused_attacks(report)), public_digest, "",
    ))


def verify_work172_staircase_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, Work172StaircaseReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert verify_clean_room_review(review.clean)
        assert review.production_identifier == "Coh_poly/work172-staircase-route-chains/v1"
        assert review.production_digest == (
            "659686ae59daded3f18c30590bafae8004376a28985757d66cdb057cf0c27d0a"
        )
        assert review.comparison_count == len(review.comparisons) == 20
        assert all(of._seal_valid(row, PublicComparison) and row.matches
                   and row.clean_value == row.public_value
                   for row in review.comparisons)
        assert review.comparison_failures == 0
        assert review.production_attack_count == 12
        assert review.production_attack_failures == 0
        assert review.public_digest == EXPECTED_PUBLIC_DIGEST
        assert review.digest == EXPECTED_COMBINED_DIGEST
        return True
    return _fails_closed(check)


def focused_attacks(
    review: Work172StaircaseReview,
) -> tuple[tuple[str, bool], ...]:
    mismatch = of._seal(replace(
        review.comparisons[0], public_value=(1,), matches=False,
    ))
    mutations = (
        ("claim clean imported production", replace(
            review, clean=replace(review.clean, production_imported=True))),
        ("erase a comparison", replace(
            review, comparisons=review.comparisons[:-1], comparison_count=19)),
        ("accept a mismatch", replace(
            review, comparisons=(mismatch,) + review.comparisons[1:])),
        ("erase P4 collisions", replace(
            review, clean=replace(review.clean,
                occurrence_collision_excess=(0, 0, 3, 0)))),
        ("erase negative transports", replace(
            review, clean=replace(review.clean,
                occurrence_negative_transports=(0, 0, 0, 0)))),
        ("invent inverse", replace(
            review, clean=replace(review.clean, inverse_constructed=True))),
        ("claim homology transport", replace(
            review, clean=replace(review.clean, homology_transport_claimed=True))),
        ("invent production failure", replace(review, production_attack_failures=1)),
    )
    return tuple((name, not verify_work172_staircase_review(of._seal(row)))
                 for name, row in mutations)


def self_check() -> Work172StaircaseReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-172 review")
    review = review_public_artifacts(clean)
    if not verify_work172_staircase_review(review):
        raise AssertionError("invalid combined Work-172 review")
    if not all(rejected for _name, rejected in focused_attacks(review)):
        raise AssertionError("Work-172 review attack survived")
    return review


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean.digest)
    print("public", result.public_digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
