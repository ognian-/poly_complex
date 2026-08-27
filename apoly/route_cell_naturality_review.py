"""Independent reconstruction and public audit for Work 175.

The clean phase never imports :mod:`route_cell_naturality`.  It enumerates
occurrence routes directly from proposal orders, contracts partition forests
with its own union--find, reconstructs factor reindexing and translated-anchor
paths, and checks the native signed matrices.  The public phase is deliberately
small: it compares those independently obtained observables with the released
report and preserves the choice-dependent retraction residuals as public data.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import permutations, product
from math import factorial
from pathlib import Path
from typing import Callable

from . import chain_split_obstructions as w160
from . import colored_p4_tower as w149
from . import occurrence_fiber as occ
from . import occurrence_partition_adapter as opa
from . import operation_fold as of
from . import partition_forest as pf
from . import route_cell_core as w170
from . import structured_defect_splits as w159


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS", "CleanNaturalityReview",
    "PublicComparison", "Work175NaturalityReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work175_naturality_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work175-route-cell-naturality-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "1da6c189e85db06ff1319a0d5725efa37c46695de9ad9733f6bd22cfed49ddec"
EXPECTED_PUBLIC_DIGEST = "7ee9648dd669812572eb3d67ad6823c56dc51c15eb617890bf5aad15ebe02853"
EXPECTED_COMBINED_DIGEST = "20c0a9ced68243528dd6944f05069421e8a84201d46ecc435d641b6a1783d831"

SOURCE_PINS = (
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/occurrence_partition_adapter.py", "16b5192dd20c495534979785d1cd7a53cf10b0fe70959a7f2b2afd7916063cd5"),
    ("apoly/partition_forest.py", "858622165ca4d7e3a3873f90f322b20aa7213e85fbeffdc6fca9ac11c589345e"),
    ("apoly/route_cell_core.py", "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e"),
    ("apoly/structured_defect_splits.py", "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494"),
    ("apoly/colored_p4_tower.py", "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3"),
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
        digest and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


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


def _state_action(state: tuple[int, ...], permutation: tuple[int, ...]
                  ) -> tuple[int, ...]:
    raw = [0] * len(state)
    for old, new in enumerate(permutation):
        raw[new] = state[old]
    return occ.normalize_state(raw)


def _route_paths(cell: occ.OccurrenceFoldCell
                 ) -> tuple[tuple[tuple[int, ...], tuple[tuple[int, ...], ...], int], ...]:
    table = {row.subset: row.state
             for row in occ.quotient_outcome_table(cell.state, cell.proposals)}
    result = []
    for order in permutations(range(cell.degree)):
        active: list[int] = []
        path = [table[()]]
        for axis in order:
            active.append(axis)
            path.append(table[tuple(sorted(active))])
        result.append((order, tuple(path), w170.permutation_sign(order)))
    return tuple(result)


def _forest_terminal(cell: pf.PartitionForestCell) -> pf.Partition:
    parent = {block: block for block in cell.partition}

    def root(block: pf.Block) -> pf.Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in cell.forest:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            raise AssertionError("forest contains a cycle")
        parent[right_root] = left_root
    components: dict[pf.Block, list[int]] = defaultdict(list)
    for block in cell.partition:
        components[root(block)].extend(block)
    return pf.canonical_partition(components.values(), cell.m)


def _occurrence_checks() -> tuple[int, ...]:
    adapter_routes = adapter_endpoint_failures = adapter_witness_failures = 0
    permutation_count = chain_checks = chain_failures = route_checks = 0
    endpoint_failures = witness_failures = orientation_failures = bijection_failures = 0
    unsigned_checks = unsigned_failures = 0
    for m in range(1, 5):
        complex_ = occ.occurrence_fold_complex(m)
        adapter = opa.occurrence_partition_adapter(m)
        partition = pf.partition_forest_complex(m)
        for degree, cells in enumerate(complex_.cells):
            target_index = {(cell.partition, cell.forest): index
                            for index, cell in enumerate(partition.cells[degree])}
            for column_index, cell in enumerate(cells):
                image, sign = opa.cell_image(cell)
                terminal = occ.quotient_outcome_table(
                    cell.state, cell.proposals,
                )[-1].state
                multiplicity = factorial(degree)
                adapter_routes += multiplicity
                adapter_endpoint_failures += multiplicity * int(
                    opa.state_partition(terminal) != _forest_terminal(image)
                )
                column = tuple(row[column_index]
                               for row in adapter.degrees[degree].forward)
                expected = tuple(
                    sign if row == target_index[(image.partition, image.forest)] else 0
                    for row in range(len(partition.cells[degree]))
                )
                adapter_witness_failures += multiplicity * int(column != expected)
        keys = tuple({(cell.state, cell.proposals): cell for cell in cells}
                     for cells in complex_.cells)
        for permutation in permutations(range(m)):
            permutation_count += 1
            signed_maps = tuple(
                occ.permutation_action_matrix(complex_, degree, permutation)
                for degree in range(m)
            )
            unsigned_maps = tuple(
                tuple(tuple(abs(value) for value in row) for row in matrix)
                for matrix in signed_maps
            )
            for degree in range(1, m):
                chain_checks += 1
                chain_failures += (
                    _matmul(complex_.boundaries[degree - 1], signed_maps[degree])
                    != _matmul(signed_maps[degree - 1],
                               complex_.boundaries[degree - 1])
                )
                unsigned_checks += 1
                unsigned_failures += (
                    _matmul(complex_.boundaries[degree - 1], unsigned_maps[degree])
                    != _matmul(unsigned_maps[degree - 1],
                               complex_.boundaries[degree - 1])
                )
            images: set[tuple[str, tuple[int, ...]]] = set()
            for degree, cells in enumerate(complex_.cells):
                for cell in cells:
                    target, cell_sign = occ.relabel_cell(cell, permutation)
                    target_routes = _route_paths(keys[degree][
                        (target.state, target.proposals)
                    ])
                    for _order, path, route_sign in _route_paths(cell):
                        transformed = tuple(_state_action(state, permutation)
                                            for state in path)
                        matches = tuple(row for row in target_routes
                                        if row[1] == transformed)
                        route_checks += 1
                        endpoint_failures += int(
                            len(matches) != 1 or transformed[-1]
                            != _state_action(path[-1], permutation)
                        )
                        witness_failures += int(
                            target.digest not in {row.digest for row in complex_.cells[degree]}
                        )
                        orientation_failures += int(
                            len(matches) != 1
                            or route_sign != cell_sign * matches[0][2]
                        )
                        if matches:
                            images.add((target.digest, matches[0][0]))
            bijection_failures += len(images) != sum(
                len(cells) * factorial(degree)
                for degree, cells in enumerate(complex_.cells)
            )
    return (
        adapter_routes, adapter_endpoint_failures, adapter_witness_failures,
        permutation_count, chain_checks, chain_failures, route_checks,
        endpoint_failures, witness_failures, orientation_failures,
        bijection_failures, unsigned_checks, unsigned_failures,
    )


def _singleton_checks() -> tuple[int, ...]:
    cells_checked = chain_checks = chain_failures = route_checks = route_failures = 0
    witness_failures = 0
    for m in range(1, 4):
        source = occ.occurrence_fold_complex(m)
        target = occ.occurrence_fold_complex(m + 1)
        maps = []
        for degree, cells in enumerate(source.cells):
            target_index = {(cell.state, cell.proposals): index
                            for index, cell in enumerate(target.cells[degree])}
            rows = [[0] * len(cells) for _ in target.cells[degree]]
            for column, cell in enumerate(cells):
                inserted = occ.singleton_insert_cell(cell)
                rows[target_index[(inserted.state, inserted.proposals)]][column] = 1
                cells_checked += 1
                target_paths = {row[1] for row in _route_paths(inserted)}
                for _order, path, _sign in _route_paths(cell):
                    expected = tuple(state + (len(set(state)),) for state in path)
                    route_checks += 1
                    route_failures += expected not in target_paths
                    witness_failures += inserted.digest not in {
                        row.digest for row in target.cells[degree]
                    }
            maps.append(tuple(tuple(row) for row in rows))
        for degree in range(1, m):
            chain_checks += 1
            chain_failures += (
                _matmul(target.boundaries[degree - 1], maps[degree])
                != _matmul(maps[degree - 1], source.boundaries[degree - 1])
            )
    return (cells_checked, chain_checks, chain_failures, route_checks,
            route_failures, witness_failures)


def _coordinate_image(values: tuple[object, ...], permutation: tuple[int, ...]
                      ) -> tuple[object, ...]:
    result: list[object | None] = [None] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    if any(value is None for value in result):
        raise AssertionError("coordinate image is incomplete")
    return tuple(result)


def _translate(row, amount: int):
    base, defect = w159.factor_forward(row)
    return w159.factor_inverse((base, (defect + amount) % 3))


def _factor_checks() -> tuple[int, ...]:
    root = w170._factor_fixture().root_cell
    corners = {corner.active_root_ordinals: corner for corner in root.corners}
    reindex_checks = reindex_failures = witness_failures = 0
    for permutation in permutations(range(4)):
        inverse = [0] * 4
        for old, new in enumerate(permutation):
            inverse[new] = old
        for order in permutations(range(4)):
            active: list[int] = []
            source_path = [corners[()].displayed_state]
            for axis in order:
                active.append(axis)
                source_path.append(corners[tuple(sorted(active))].displayed_state)
            mapped_order = tuple(permutation[axis] for axis in order)
            target_active: list[int] = []
            target_path = []
            for step in range(5):
                old_active = tuple(sorted(inverse[new] for new in target_active))
                target_path.append(_coordinate_image(
                    corners[old_active].displayed_state, permutation,
                ))
                if step < 4:
                    target_active.append(mapped_order[step])
            mapped_path = tuple(_coordinate_image(state, permutation)
                                for state in source_path)
            reindex_checks += 1
            reindex_failures += int(
                mapped_path != tuple(target_path)
                or w170.permutation_sign(order)
                    != w170.permutation_sign(permutation)
                    * w170.permutation_sign(mapped_order)
            )
            witness_failures += int(not root.source_witness)

    seed = corners[()].displayed_state
    normalized = corners[(0, 1, 2, 3)].displayed_state
    vectors = tuple(product(range(3), repeat=4))
    corner_checks = corner_failures = route_checks = route_failures = 0
    release_checks = release_failures = fixed_failures = 0
    for vector in vectors:
        for active, corner in corners.items():
            active_set = set(active)
            translated = tuple(_translate(row, vector[index])
                               for index, row in enumerate(corner.displayed_state))
            expected = tuple(w159.factor_inverse((
                w159.factor_forward(row)[0],
                vector[index] if index in active_set
                else (w159.factor_forward(row)[1] + vector[index]) % 3,
            )) for index, row in enumerate(seed))
            corner_checks += 1
            corner_failures += translated != expected
            release_checks += 1
            release_failures += tuple(w159.factor_forward(row)[0]
                                      for row in translated) != corner.released_value
        for order in permutations(range(4)):
            active: list[int] = []
            expected_path = []
            translated_path = []
            for step in range(5):
                corner = corners[tuple(sorted(active))]
                translated_path.append(tuple(
                    _translate(row, vector[index])
                    for index, row in enumerate(corner.displayed_state)
                ))
                active_set = set(active)
                expected_path.append(tuple(w159.factor_inverse((
                    w159.factor_forward(row)[0],
                    vector[index] if index in active_set
                    else (w159.factor_forward(row)[1] + vector[index]) % 3,
                )) for index, row in enumerate(seed)))
                if step < 4:
                    active.append(order[step])
            route_checks += 1
            route_failures += translated_path != expected_path
        if any(vector):
            fixed_failures += tuple(_translate(row, vector[index])
                                    for index, row in enumerate(normalized)) != normalized
    return (
        reindex_checks, reindex_failures, witness_failures, len(vectors),
        corner_checks, corner_failures, route_checks, route_failures,
        release_checks, release_failures, fixed_failures,
    )


@dataclass(frozen=True, slots=True)
class CleanNaturalityReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    occurrence: tuple[int, ...]
    singleton: tuple[int, ...]
    factor: tuple[int, ...]
    fine_to_coarse_chain_section: bool
    colored_to_neutral_chain_sections: int
    colored_unsigned_failures: int
    colored_wrong_axis_ill_typed: bool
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
class Work175NaturalityReview:
    identifier: str
    clean: CleanNaturalityReview
    production_identifier: str
    production_digest: str
    production_source_hash: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def build_clean_room_review() -> CleanNaturalityReview:
    occurrence = _occurrence_checks()
    singleton = _singleton_checks()
    factor = _factor_checks()
    tower = w149.build_work149_colored_p4_tower_report()
    splits = w160.build_work160_chain_split_obstructions_report()
    return of._seal(CleanNaturalityReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False,
        occurrence, singleton, factor,
        splits.fine_to_coarse_left.chain_section,
        sum(row.chain_section_exists for row in (
            splits.coarse_to_neutral, splits.fine_to_neutral,
        )),
        sum(value > 0 for value in
            tower.unsigned_control.residual_nonzeros_by_positive_degree),
        tower.wrong_axis_control.ill_typed, 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanNaturalityReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.occurrence == (
            229, 0, 0, 33, 86, 0, 5101, 0, 0, 0, 0, 86, 51,
        )
        and review.singleton == (18, 3, 0, 21, 0, 0)
        and review.factor == (
            576, 0, 0, 81, 1296, 0, 1944, 0, 1296, 0, 80,
        )
        and review.fine_to_coarse_chain_section
        and review.colored_to_neutral_chain_sections == 0
        and review.colored_unsigned_failures == 2
        and review.colored_wrong_axis_ill_typed
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(comparisons: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(
        tuple((row.name, row.matches) for row in comparisons)
    ).encode("ascii")).hexdigest()


def review_public_artifacts(clean: CleanNaturalityReview | None = None
                            ) -> Work175NaturalityReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid Work-175 clean review")
    from . import route_cell_naturality as public
    report = public.build_work175_route_cell_naturality_report()
    occurrence, singleton, factor = clean.occurrence, clean.singleton, clean.factor
    comparisons = (
        _comparison("adapter routes", occurrence[0],
                    report.adapter.route_endpoint_partition_checks),
        _comparison("adapter endpoint failures", occurrence[1],
                    report.adapter.route_endpoint_partition_failures),
        _comparison("adapter witness failures", occurrence[2],
                    report.adapter.route_source_witness_failures),
        _comparison("occurrence permutations", occurrence[3],
                    report.symmetry.permutation_count),
        _comparison("occurrence native checks", occurrence[4],
                    report.symmetry.native_chain_square_checks),
        _comparison("occurrence native failures", occurrence[5],
                    report.symmetry.native_chain_square_failures),
        _comparison("occurrence routes", occurrence[6], report.symmetry.route_checks),
        _comparison("occurrence route failures", occurrence[7:11], (
            report.symmetry.route_endpoint_failures,
            report.symmetry.route_source_witness_failures,
            report.symmetry.route_orientation_failures,
            report.symmetry.route_bijection_failures,
        )),
        _comparison("unsigned checks", occurrence[11],
                    report.symmetry.unsigned_chain_square_checks),
        _comparison("unsigned failures", occurrence[12],
                    report.symmetry.unsigned_chain_square_failures),
        _comparison("singleton cells", singleton[0], report.singleton.native_cell_checks),
        _comparison("singleton native", singleton[1:3], (
            report.singleton.native_chain_square_checks,
            report.singleton.native_chain_square_failures,
        )),
        _comparison("singleton routes", singleton[3:], (
            report.singleton.route_checks, report.singleton.route_failures,
            report.singleton.route_source_witness_failures,
        )),
        _comparison("factor reindex", factor[:3], (
            report.factor.route_reindex_checks, report.factor.route_reindex_failures,
            report.factor.route_source_witness_failures,
        )),
        _comparison("factor translations", factor[3:], (
            report.factor.translation_vectors,
            report.factor.translated_corner_checks,
            report.factor.translated_corner_failures,
            report.factor.translated_route_checks,
            report.factor.translated_route_failures,
            report.factor.translated_release_checks,
            report.factor.translated_release_failures,
            report.factor.fixed_zero_anchor_nonzero_translation_failures,
        )),
        _comparison("fine-coarse section", clean.fine_to_coarse_chain_section,
                    report.neighboring.fine_to_coarse_chain_section_exists),
        _comparison("colored-neutral sections", clean.colored_to_neutral_chain_sections,
                    report.neighboring.colored_to_neutral_chain_section_count),
        _comparison("colored unsigned failures", clean.colored_unsigned_failures,
                    report.neighboring.unsigned_native_square_failures),
        _comparison("wrong axis", clean.colored_wrong_axis_ill_typed,
                    report.neighboring.wrong_axis_map_ill_typed),
    )
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/route_cell_naturality.py").read_bytes()
    ).hexdigest()
    public_digest = _comparison_digest(comparisons)
    return of._seal(Work175NaturalityReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, source_hash,
        comparisons, len(comparisons), sum(not row.matches for row in comparisons),
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work175_naturality_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, Work175NaturalityReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier
            == "Coh_poly/work175-route-cell-naturality/v1"
        and len(review.production_source_hash) == 64
        and review.comparison_count == 19 and len(review.comparisons) == 19
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.production_attack_count == 15
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work175NaturalityReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean, occurrence=review.clean.occurrence[:-1])),
        replace(review, clean=replace(review.clean, factor=review.clean.factor[:-1] + (0,))),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
    )
    return tuple(not verify_work175_naturality_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work175NaturalityReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-175 clean review")
    report = review_public_artifacts(clean)
    if not verify_work175_naturality_review(report):
        raise AssertionError("invalid Work-175 public review")
    if not all(focused_attacks(report)):
        raise AssertionError("Work-175 review attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
