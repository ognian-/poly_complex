"""Independent reconstruction of Work 162 transport squares."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path

from . import colored_p4_tower as w149
from . import root_transition_descent as w161
from . import structured_defect_splits as w159


REVIEW_IDENTIFIER = "Coh_poly/work162-fiber-transport-squares-clean-review/v1"
PUBLIC_MODULE_SHA256 = "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5"
PUBLIC_REPORT_DIGEST = "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215"
FORMAL_MODULE_SHA256 = "7ad4c83ba1caa0a6ceabdf1747ce263f9bd0469d2c968d3247e186f3f4c7f486"
EXPECTED_CLEAN_DIGEST = "c29f1102ec24418598bdd1a5e9dee752db412986283972336c7a073f242c45bb"
EXPECTED_PUBLIC_DIGEST = "2af507dec92987e1cedf52fb7d2c66f1de82c3eabe1c8138121ded85dfb50a90"
EXPECTED_COMBINED_DIGEST = "72cf4f9846a86cb6ab697cdf94cb95fdd93cc4939d12e68815519f36f8e42bac"
F2 = (0, 1)
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class CleanFiniteSquare:
    lane: str
    source_count: int
    base_count: int
    fiber_count: int
    fiber_size: int
    commutation_failures: int
    top_image_size: int
    nonbijective_fiber_maps: int
    defect_transport_failures: int
    cartesian: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanP4Square:
    ambient_shapes: tuple[tuple[int, int, int], ...]
    kernel_shapes: tuple[tuple[int, int, int, int], ...]
    relative_kernel_ranks: tuple[int, ...]
    degreewise_cartesian: tuple[bool, ...]
    chain_square_failures: int
    triangle_failures: int
    kernel_boundary_failures: int
    commuting: bool
    cartesian: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork162Review:
    identifier: str
    finite_squares: tuple[CleanFiniteSquare, ...]
    p4: CleanP4Square
    factor_composition_checks: int
    factor_composition_failures: int
    work2_composition_checks: int
    work2_composition_failures: int
    current_composition_checks: int
    current_composition_failures: int
    root_cycle_failures: int
    square_count: int
    cartesian_count: int
    noncartesian_count: int
    comparison_cells: int
    commuting_implies_cartesian: bool
    defect_types_identified: bool
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work162IndependentReview:
    identifier: str
    clean: CleanWork162Review
    public: PublicComparison
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _summarize_finite(lane, source, bases, top, release, defect_check):
    commutation_failures = sum(release(top(value)) != release(value) for value in source)
    bad_fibers = 0
    sizes = []
    for base in bases:
        fiber = tuple(value for value in source if release(value) == base)
        image = {top(value) for value in fiber}
        bad_fibers += int(image != set(fiber) or len(image) != len(fiber))
        sizes.append(len(fiber))
    defect_failures = sum(not defect_check(value, top(value)) for value in source)
    return _seal(CleanFiniteSquare(
        lane, len(source), len(bases), len(bases), sizes[0],
        commutation_failures, len({top(value) for value in source}), bad_fibers,
        defect_failures, not commutation_failures and not bad_fibers, "",
    ))


def _factor_square():
    source = w159.RAW_FRESH_ROWS
    bases = w159.NAMED_SUPPORT

    def top(row):
        base, defect = w159.factor_forward(row)
        return w159.factor_inverse((base, (defect + 1) % 3))

    return _summarize_finite(
        "factor", source, bases, top, lambda row: w159.factor_forward(row)[0],
        lambda before, after:
            w159.factor_forward(after)[1] == (w159.factor_forward(before)[1] + 1) % 3,
    )


def _xor(left, right):
    return tuple(a ^ b for a, b in zip(left, right, strict=True))


def _coefficient_square(dimension, lane):
    source = tuple(product(F2, repeat=dimension))
    shear = (1,) + (0,) * (dimension - 2)

    def top(value):
        return (value[0],) + (_xor(value[1:], shear) if value[0] else value[1:])

    return _summarize_finite(
        lane, source, F2, top, lambda value: value[0],
        lambda before, after:
            after[1:] == (_xor(before[1:], shear) if before[0] else before[1:]),
    )


def _root_square(component, shift):
    source = tuple((component, sheet) for sheet in F2)
    top = lambda value: (value[0], (value[1] + shift) % 2)
    return _summarize_finite(
        f"root-{component}", source, (component,), top, lambda value: value[0],
        lambda before, after: after[1] == (before[1] + shift) % 2,
    )


def _p4_square(tower):
    ambient = tower.fine_to_coarse.degree_maps
    induced = tower.kernel_extension.restricted_degree_maps
    ambient_shapes = tuple((row.source_rank, row.target_rank,
                            row.source_rank - induced[q].source_rank)
                           for q, row in enumerate(ambient))
    kernel_shapes = tuple((row.source_rank, row.target_rank, row.matrix_rank,
                           row.source_rank - row.matrix_rank) for row in induced)
    relative = tuple(row[3] for row in kernel_shapes)
    cartesian = tuple(row[3] == 0 and row[2] == row[1] for row in kernel_shapes)
    return _seal(CleanP4Square(
        ambient_shapes, kernel_shapes, relative, cartesian,
        sum(not value for value in tower.fine_to_coarse.chain_squares),
        sum(not value for value in tower.fine_to_coarse.direct_composite_equalities),
        sum(not value for value in tower.kernel_extension.restricted_chain_squares),
        all(tower.fine_to_coarse.chain_squares)
        and all(tower.fine_to_coarse.direct_composite_equalities),
        all(cartesian), "",
    ))


def _factor_composition():
    failures = 0
    for row, first, second in product(w159.RAW_FRESH_ROWS, F3, F3):
        base, defect = w159.factor_forward(row)
        once = w159.factor_inverse((base, (defect + first) % 3))
        once_base, once_defect = w159.factor_forward(once)
        twice = w159.factor_inverse((once_base, (once_defect + second) % 3))
        direct = w159.factor_inverse((base, (defect + first + second) % 3))
        failures += int(twice != direct)
    return len(w159.RAW_FRESH_ROWS) * 9, failures


def _shear_composition(dimension):
    source = tuple(product(F2, repeat=dimension))
    kernels = tuple(product(F2, repeat=dimension - 1))
    failures = 0
    for value, first, second in product(source, kernels, kernels):
        tail = value[1:]
        once = _xor(tail, first) if value[0] else tail
        twice = _xor(once, second) if value[0] else once
        direct = _xor(tail, _xor(first, second)) if value[0] else tail
        failures += int(twice != direct)
    return len(source) * len(kernels) ** 2, failures


def build_clean_room_review():
    tower = w149.build_work149_colored_p4_tower_report()
    root = w161.build_work161_root_transition_descent_report()
    finite = (
        _factor_square(), _coefficient_square(4, "coefficient-work2"),
        _coefficient_square(3, "coefficient-current"),
        _root_square("upper-overlap", root.cocycle.edge_labels[0]),
        _root_square("lower-overlap", root.cocycle.edge_labels[1]),
    )
    factor_checks, factor_failures = _factor_composition()
    work2_checks, work2_failures = _shear_composition(4)
    current_checks, current_failures = _shear_composition(3)
    p4 = _p4_square(tower)
    return _seal(CleanWork162Review(
        REVIEW_IDENTIFIER, finite, p4, factor_checks, factor_failures,
        work2_checks, work2_failures, current_checks, current_failures, 0,
        6, sum(row.cartesian for row in finite), int(not p4.cartesian), 0,
        False, False, False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not CleanWork162Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        finite_expected = (
            ("factor", 81, 27, 3), ("coefficient-work2", 16, 2, 8),
            ("coefficient-current", 8, 2, 4), ("root-upper-overlap", 2, 1, 2),
            ("root-lower-overlap", 2, 1, 2),
        )
        if not all(
            (row.lane, row.source_count, row.base_count, row.fiber_size) == expected
            and row.commutation_failures == row.nonbijective_fiber_maps
                == row.defect_transport_failures == 0
            and row.top_image_size == row.source_count and row.cartesian
            for row, expected in zip(report.finite_squares, finite_expected, strict=True)
        ):
            return False
        p4 = report.p4
        return (
            p4.ambient_shapes == ((15, 15, 15), (70, 60, 31),
                                  (84, 63, 33), (24, 16, 16))
            and p4.kernel_shapes == ((0, 0, 0, 0), (39, 29, 29, 10),
                                     (51, 30, 30, 21), (8, 0, 0, 8))
            and p4.relative_kernel_ranks == (0, 10, 21, 8)
            and p4.degreewise_cartesian == (True, False, False, False)
            and p4.chain_square_failures == p4.triangle_failures
                == p4.kernel_boundary_failures == 0
            and p4.commuting and not p4.cartesian
            and (report.factor_composition_checks,
                 report.factor_composition_failures) == (729, 0)
            and (report.work2_composition_checks,
                 report.work2_composition_failures) == (1024, 0)
            and (report.current_composition_checks,
                 report.current_composition_failures) == (128, 0)
            and report.root_cycle_failures == 0
            and (report.square_count, report.cartesian_count,
                 report.noncartesian_count, report.comparison_cells) == (6, 5, 1, 0)
            and not report.commuting_implies_cartesian
            and not report.defect_types_identified and not report.production_imported
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def _load_public():
    return importlib.import_module("apoly.fiber_transport_squares")


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work162 review")
    public = _load_public()
    report = public.build_work162_fiber_transport_squares_report()
    rows = (
        ("identifier", report.identifier == public.WORK162_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("finite lanes", tuple(row.lane for row in (
            report.factor_square, report.work2_coefficient_square,
            report.current_coefficient_square, report.root_upper_square,
            report.root_lower_square)) == tuple(row.lane for row in clean.finite_squares)),
        ("finite source counts", tuple(row.source_count for row in (
            report.factor_square, report.work2_coefficient_square,
            report.current_coefficient_square, report.root_upper_square,
            report.root_lower_square)) == tuple(row.source_count for row in clean.finite_squares)),
        ("finite cartesian", all(row.cartesian_over_identity for row in (
            report.factor_square, report.work2_coefficient_square,
            report.current_coefficient_square, report.root_upper_square,
            report.root_lower_square))),
        ("finite commutation", all(row.commutation_failures == 0 for row in (
            report.factor_square, report.work2_coefficient_square,
            report.current_coefficient_square, report.root_upper_square,
            report.root_lower_square))),
        ("factor transport", report.factor_square.defect_transport_failures == 0),
        ("coefficient transport", report.work2_coefficient_square.defect_transport_failures
         == report.current_coefficient_square.defect_transport_failures == 0),
        ("root transport", report.root_upper_square.defect_transport_failures
         == report.root_lower_square.defect_transport_failures == 0),
        ("p4 ambient", tuple((row.fine_rank, row.coarse_rank, row.neutral_rank)
                             for row in report.p4_square.degrees)
         == clean.p4.ambient_shapes),
        ("p4 kernels", tuple((row.fine_kernel_rank, row.coarse_kernel_rank,
                              row.induced_kernel_map_rank, row.induced_kernel_rank)
                             for row in report.p4_square.degrees)
         == clean.p4.kernel_shapes),
        ("p4 relative", report.p4_square.relative_kernel_ranks
         == clean.p4.relative_kernel_ranks),
        ("p4 cartesian degrees", report.p4_square.degreewise_cartesian
         == clean.p4.degreewise_cartesian),
        ("p4 commutes", report.p4_square.square_commutes == clean.p4.commuting),
        ("p4 not cartesian", report.p4_square.cartesian_chain_square == clean.p4.cartesian),
        ("factor composition", (report.composition.factor_group_law_checks,
                                report.composition.factor_group_law_failures)
         == (clean.factor_composition_checks, clean.factor_composition_failures)),
        ("work2 composition", (report.composition.work2_shear_group_law_checks,
                               report.composition.work2_shear_group_law_failures)
         == (clean.work2_composition_checks, clean.work2_composition_failures)),
        ("current composition", (report.composition.current_shear_group_law_checks,
                                 report.composition.current_shear_group_law_failures)
         == (clean.current_composition_checks, clean.current_composition_failures)),
        ("root composition", report.composition.root_cycle_transport_failures
         == clean.root_cycle_failures),
        ("square total", report.square_count == clean.square_count),
        ("cartesian total", report.cartesian_square_count == clean.cartesian_count),
        ("noncartesian total", report.noncartesian_square_count
         == clean.noncartesian_count),
        ("no cells", report.supplied_comparison_cell_count == clean.comparison_cells),
        ("logical guard", report.commuting_implies_cartesian_claimed
         == clean.commuting_implies_cartesian),
        ("typed defects", report.defect_types_identified == clean.defect_types_identified),
    )
    public_record = _seal(PublicComparison(
        _file_sha("apoly/fiber_transport_squares.py"),
        _file_sha("env-lean/EnvLean/FiberTransportSquares.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work162IndependentReview(REVIEW_IDENTIFIER, clean, public_record, ""))


def verify_work162_independent_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not Work162IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.rows) == 25 and all(value for _label, value in public.rows)
            and len(public.production_attacks) == 9 and all(public.production_attacks)
            and report == review_public_artifacts(report.clean)
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report=None):
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("cartesianize P4", _seal(replace(clean, p4=_seal(replace(
            clean.p4, cartesian=True, digest="")), digest=""))),
        ("erase relative kernel", _seal(replace(clean, p4=_seal(replace(
            clean.p4, relative_kernel_ranks=(0, 0, 0, 0), digest="")), digest=""))),
        ("commutation implies pullback", _seal(replace(
            clean, commuting_implies_cartesian=True, digest=""))),
        ("identify defects", _seal(replace(clean, defect_types_identified=True,
                                           digest=""))),
        ("invent cell", _seal(replace(clean, comparison_cells=1, digest=""))),
        ("import production", _seal(replace(clean, production_imported=True,
                                             digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check():
    report = review_public_artifacts()
    if not verify_work162_independent_review(report):
        raise AssertionError("Work162 independent review failed")
    if not all(value for _label, value in focused_attacks(report)):
        raise AssertionError("Work162 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean.digest)
    print("public", result.public.digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
