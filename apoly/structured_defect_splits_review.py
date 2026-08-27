"""Independent finite reconstruction of Work 159 structured splits."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "FORMAL_MODULE_SHA256", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_DIGEST", "EXPECTED_COMBINED_DIGEST", "CleanFactor",
    "CleanCoefficient", "CleanWork159Review", "PublicComparison",
    "Work159IndependentReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work159_independent_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work159-structured-defect-splits-clean-review/v1"
PUBLIC_MODULE_SHA256 = "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494"
PUBLIC_REPORT_DIGEST = "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f"
FORMAL_MODULE_SHA256 = "1348055168865bdb167c57da2334e03517608d0f0f26fd06f69685eef22904cf"
EXPECTED_CLEAN_DIGEST = "77538d8d69b25d36ae263c6c7f29a52e806d0ed6c06b75e232b3db2ede6fe70f"
EXPECTED_PUBLIC_DIGEST = "40f80e1cead749368fc06d87869a4d512ae36906e072656f8541d9dd4a0aafcb"
EXPECTED_COMBINED_DIGEST = "68202af90ac778c5fe31c8c003ebadb45558fa258a0ab087886291d148095881"
F3 = (0, 1, 2)
F2 = (0, 1)


@dataclass(frozen=True, slots=True)
class CleanFactor:
    raw_count: int
    named_count: int
    naive_inside: int
    naive_outside: int
    corrected_membership_failures: int
    coordinate_image_size: int
    forward_inverse_failures: int
    inverse_forward_failures: int
    zero_fiber_size: int
    zero_equals_diagonal: bool
    translation_checks: int
    translation_failures: int
    constant_sections: int
    arbitrary_sections: int
    squared_coordinate_image_size: int
    plus_zero_fiber_size: int
    plus_zero_diagonal_points: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanCoefficient:
    dimension: int
    source_count: int
    kernel_size: int
    inverse_failures: int
    addition_checks: int
    addition_failures: int
    linear_sections: int
    shear_checks: int
    shear_failures: int
    section_orbits: int
    fixed_sections: int
    drop_tail_image_size: int
    drop_tail_collision_excess: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork159Review:
    identifier: str
    factor: CleanFactor
    work2: CleanCoefficient
    current: CleanCoefficient
    structured_split_count: int
    additive_split_count: int
    correction_required: bool
    copy_selects_zero_defect: bool
    basis_free_canonical_section_recommended: bool
    defect_types_identified: bool
    production_imported: bool
    nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work159IndependentReview:
    identifier: str
    clean: CleanWork159Review
    public: PublicComparison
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


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _factor() -> CleanFactor:
    rows = tuple(
        (xl, y, xr, z, xl * y % 3, xr * z % 3,
         (xl * y + xr * z) % 3)
        for xl, y, xr, z in product(F3, repeat=4)
    )
    named = tuple((x, y, z, x * (y + z) % 3)
                  for x, y, z in product(F3, repeat=3))
    named_set = set(named)
    naive = tuple((row[0], row[1], row[3], row[6]) for row in rows)

    def forward(row):
        xl, y, xr, z, _left, _right, output = row
        delta = (xr - xl) % 3
        return ((xl, y, z, (output - delta * z) % 3), delta)

    def inverse(coordinate):
        (x, y, z, _output), delta = coordinate
        xr = (x + delta) % 3
        left = x * y % 3
        right = xr * z % 3
        return (x, y, xr, z, left, right, (left + right) % 3)

    coordinates = tuple(product(named, F3))
    translated_failures = 0
    for row, amount in product(rows, F3):
        xl, y, xr, z, left, _right, output = row
        shifted_xr = (xr + amount) % 3
        shifted = (xl, y, shifted_xr, z, left, shifted_xr * z % 3,
                   (output + amount * z) % 3)
        base, delta = forward(row)
        shifted_base, shifted_delta = forward(shifted)
        translated_failures += int(
            base != shifted_base or shifted_delta != (delta + amount) % 3
        )
    plus_zero = tuple(row for row in rows if (row[0] + row[2]) % 3 == 0)
    squared = {(base, delta * delta % 3) for base, delta in map(forward, rows)}
    return _seal(CleanFactor(
        len(rows), len(named), sum(trace in named_set for trace in naive),
        sum(trace not in named_set for trace in naive),
        sum(base not in named_set for base, _delta in map(forward, rows)),
        len(set(map(forward, rows))),
        sum(inverse(forward(row)) != row for row in rows),
        sum(forward(inverse(coordinate)) != coordinate for coordinate in coordinates),
        sum(delta == 0 for _base, delta in map(forward, rows)),
        {row for row in rows if forward(row)[1] == 0}
            == {row for row in rows if row[0] == row[2]},
        len(rows) * 3, translated_failures, 3, 3 ** 27, len(squared),
        len(plus_zero), sum(row[0] == row[2] for row in plus_zero), "",
    ))


def _xor(left, right):
    return tuple(a ^ b for a, b in zip(left, right, strict=True))


def _coefficient(dimension: int) -> CleanCoefficient:
    source = tuple(product(F2, repeat=dimension))
    kernel = tuple(product(F2, repeat=dimension - 1))
    coordinates = tuple(product(F2, kernel))
    forward = lambda row: (row[0], row[1:])
    inverse = lambda pair: (pair[0],) + pair[1]
    inverse_failures = (
        sum(inverse(forward(row)) != row for row in source)
        + sum(forward(inverse(pair)) != pair for pair in coordinates)
    )
    addition_failures = 0
    for left, right in product(source, repeat=2):
        fl, fr = forward(left), forward(right)
        addition_failures += int(
            forward(_xor(left, right)) != (fl[0] ^ fr[0], _xor(fl[1], fr[1])))
    for left, right in product(coordinates, repeat=2):
        addition_failures += int(
            inverse((left[0] ^ right[0], _xor(left[1], right[1])))
            != _xor(inverse(left), inverse(right)))
    sections = tuple((1,) + tail for tail in kernel)
    adjacency = {section: set() for section in sections}
    action_failures = fixed = 0
    for section in sections:
        globally_fixed = True
        for shear in kernel:
            image = (1,) + _xor(section[1:], shear)
            if image not in adjacency:
                action_failures += 1
            else:
                adjacency[section].add(image)
            globally_fixed = globally_fixed and image == section
        fixed += int(globally_fixed)
    remaining = set(sections)
    orbits = 0
    while remaining:
        orbits += 1
        stack = [remaining.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
    drop = {(row[0], row[1:-1]) for row in source}
    return _seal(CleanCoefficient(
        dimension, len(source), len(kernel), inverse_failures,
        2 * len(source) ** 2, addition_failures, len(sections),
        len(sections) * len(kernel), action_failures, orbits, fixed,
        len(drop), len(source) - len(drop), "",
    ))


def build_clean_room_review() -> CleanWork159Review:
    return _seal(CleanWork159Review(
        REVIEW_IDENTIFIER, _factor(), _coefficient(4), _coefficient(3),
        3, 2, True, True, False, False, False,
        (
            "the corrected factor map is new evidence, not a retroactive Work-151 construction",
            "the factor coordinate retains the ordered left occurrence anchor",
            "coefficient coordinates retain their selected bases",
            "no global defect type is inferred",
        ), "",
    ))


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanWork159Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        factor = report.factor
        return (
            (factor.raw_count, factor.named_count, factor.naive_inside,
             factor.naive_outside) == (81, 27, 45, 36)
            and factor.corrected_membership_failures == 0
            and factor.coordinate_image_size == 81
            and factor.forward_inverse_failures == factor.inverse_forward_failures == 0
            and factor.zero_fiber_size == 27 and factor.zero_equals_diagonal
            and (factor.translation_checks, factor.translation_failures) == (243, 0)
            and factor.constant_sections == 3 and factor.arbitrary_sections == 3 ** 27
            and factor.squared_coordinate_image_size == 54
            and (factor.plus_zero_fiber_size,
                 factor.plus_zero_diagonal_points) == (27, 9)
            and _verify_coefficient(report.work2, 4, 16, 8, 8, 64, 8)
            and _verify_coefficient(report.current, 3, 8, 4, 4, 16, 4)
            and report.structured_split_count == 3
            and report.additive_split_count == 2
            and report.correction_required and report.copy_selects_zero_defect
            and not report.basis_free_canonical_section_recommended
            and not report.defect_types_identified and not report.production_imported
            and len(report.nonclaims) == 4
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, TypeError, ValueError):
        return False


def _verify_coefficient(report, dimension, source, kernel, sections, actions, drop):
    return (
        report.dimension == dimension and report.source_count == source
        and report.kernel_size == kernel and report.inverse_failures == 0
        and report.addition_checks == 2 * source ** 2
        and report.addition_failures == 0 and report.linear_sections == sections
        and report.shear_checks == actions and report.shear_failures == 0
        and report.section_orbits == 1 and report.fixed_sections == 0
        and report.drop_tail_image_size == drop
        and report.drop_tail_collision_excess == source - drop
    )


def _load_public():
    return importlib.import_module("apoly.structured_defect_splits")


def review_public_artifacts(
    clean: CleanWork159Review | None = None,
) -> Work159IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work159 review")
    public = _load_public()
    report = public.build_work159_structured_defect_splits_report()
    rows = (
        ("identifier", report.identifier == public.WORK159_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("raw count", report.factor.source_count == clean.factor.raw_count),
        ("base count", report.factor.base_count == clean.factor.named_count),
        ("naive inside", report.correction.naive_rows_in_named_support
         == clean.factor.naive_inside),
        ("naive outside", report.correction.naive_rows_outside_named_support
         == clean.factor.naive_outside),
        ("coordinate image", report.factor.coordinate_image_size
         == clean.factor.coordinate_image_size),
        ("factor inverse", report.factor.forward_inverse_failures
         + report.factor.inverse_forward_failures == 0),
        ("zero fiber", report.factor.zero_defect_size == clean.factor.zero_fiber_size),
        ("zero diagonal", report.factor.zero_defect_equals_diagonal
         == clean.factor.zero_equals_diagonal),
        ("translation", (report.factor.translation_action_checks,
                         report.factor.translation_action_failures)
         == (clean.factor.translation_checks, clean.factor.translation_failures)),
        ("factor sections", report.factor.constant_defect_section_count
         == clean.factor.constant_sections),
        ("arbitrary sections", report.factor.arbitrary_section_count
         == clean.factor.arbitrary_sections),
        ("squared control", report.controls.squared_factor_defect_coordinate_image_size
         == clean.factor.squared_coordinate_image_size),
        ("plus control", (report.controls.alternative_plus_zero_fiber_size,
                          report.controls.alternative_plus_zero_diagonal_points)
         == (clean.factor.plus_zero_fiber_size,
             clean.factor.plus_zero_diagonal_points)),
        ("work2 shape", (report.coefficients.work2.source_count,
                         report.coefficients.work2.kernel_size)
         == (clean.work2.source_count, clean.work2.kernel_size)),
        ("work2 sections", report.coefficients.work2.linear_section_count
         == clean.work2.linear_sections),
        ("work2 shear", (report.coefficients.work2.shear_action_checks,
                         report.coefficients.work2.section_orbit_count,
                         report.coefficients.work2.globally_fixed_section_count)
         == (clean.work2.shear_checks, clean.work2.section_orbits,
             clean.work2.fixed_sections)),
        ("current shape", (report.coefficients.current.source_count,
                           report.coefficients.current.kernel_size)
         == (clean.current.source_count, clean.current.kernel_size)),
        ("current sections", report.coefficients.current.linear_section_count
         == clean.current.linear_sections),
        ("current shear", (report.coefficients.current.shear_action_checks,
                           report.coefficients.current.section_orbit_count,
                           report.coefficients.current.globally_fixed_section_count)
         == (clean.current.shear_checks, clean.current.section_orbits,
             clean.current.fixed_sections)),
        ("split totals", (report.structured_product_split_count,
                          report.additive_product_split_count)
         == (clean.structured_split_count, clean.additive_split_count)),
        ("correction", report.work157_literal_factor_claim_corrected
         == clean.correction_required),
        ("anchors", report.occurrence_order_anchor_retained
         and report.coefficient_bases_retained),
        ("no ontology", not report.factor_and_coefficient_defects_identified
         and not report.global_defect_ontology_claimed),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/structured_defect_splits.py"),
        _file_sha("env-lean/EnvLean/StructuredDefectSplits.lean"),
        report.digest, rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work159IndependentReview(REVIEW_IDENTIFIER, clean, comparison, ""))


def verify_work159_independent_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work159IndependentReview:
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
            and len(public.comparison_rows) == 25
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attacks) == 11
            and all(public.production_attacks)
            and report == review_public_artifacts(report.clean)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work159IndependentReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("erase correction", _seal(replace(clean, correction_required=False, digest=""))),
        ("invent naive support", _seal(replace(clean, factor=_seal(replace(
            clean.factor, naive_outside=0, digest="")), digest=""))),
        ("break inverse", _seal(replace(clean, factor=_seal(replace(
            clean.factor, forward_inverse_failures=1, digest="")), digest=""))),
        ("move copy fiber", _seal(replace(clean, copy_selects_zero_defect=False,
                                          digest=""))),
        ("invent canonical section", _seal(replace(
            clean, basis_free_canonical_section_recommended=True, digest=""))),
        ("identify defects", _seal(replace(clean, defect_types_identified=True,
                                           digest=""))),
        ("break work2 addition", _seal(replace(clean, work2=_seal(replace(
            clean.work2, addition_failures=1, digest="")), digest=""))),
        ("break current shear", _seal(replace(clean, current=_seal(replace(
            clean.current, section_orbits=2, digest="")), digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work159IndependentReview:
    report = review_public_artifacts()
    if not verify_work159_independent_review(report):
        raise AssertionError("Work159 independent review failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work159 review attack accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("focused-attacks", len(focused_attacks(built)))
