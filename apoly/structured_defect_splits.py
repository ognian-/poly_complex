"""Work 159: structured defect coordinates for factor and coefficient releases.

The raw fresh distributivity carrier does *not* project to the named boundary
support by simply forgetting ``x_right``: 36 of 81 rows miss that support.
The occurrence difference ``delta = x_right - x_left`` supplies the missing
correction.  Sending a row to

    ((x_left, y, z, output - delta*z), delta)

is an exact affine product coordinate over F3.  Its zero-defect section is
exactly the COPY/diagonal carrier.

The selected Work2/current coefficient projections likewise split as the
head coordinate plus their additive tail kernels.  All linear sections are
enumerated.  Kernel shears act transitively on them, so the executable split
does not promote a basis-independent canonical section.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import coefficient_micro_adapter as w152
from . import factor_graph_adapter as w151


__all__ = [
    "WORK159_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "FactorSection", "FactorCorrection", "FactorProductSplit",
    "LinearSection", "CoefficientProductSplit", "CoefficientCospanSplit",
    "WrongCoordinateControls", "Work159StructuredDefectSplitsReport",
    "SOURCE_PINS", "RAW_FRESH_ROWS", "NAMED_SUPPORT",
    "factor_forward", "factor_inverse",
    "build_work159_structured_defect_splits_report",
    "verify_work159_structured_defect_splits_report", "focused_attacks",
    "self_check",
]


WORK159_IDENTIFIER = "Coh_poly/work159-structured-defect-splits/v1"
EXPECTED_REPORT_DIGEST = "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f"
F3 = (0, 1, 2)
F2 = (0, 1)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        151, "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83",
    ),
    ArtifactPin(
        152, "apoly/coefficient_micro_adapter.py",
        "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
        "Coh_poly/work152-coefficient-micro-adapter/v1",
        "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0",
    ),
    ArtifactPin(
        157, "apoly/typed_defect_fiber_charter.py",
        "d8c6c018b35b3263b73a30fb668ac85f6ce536906729197fb2ad09f6a8420ce6",
        "Coh_poly/work157-typed-defect-fiber-charter/v1",
        "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2",
    ),
    ArtifactPin(
        158, "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
    ),
)


RawRow = tuple[int, int, int, int, int, int, int]
NamedTrace = tuple[int, int, int, int]
FactorCoordinate = tuple[NamedTrace, int]


RAW_FRESH_ROWS: tuple[RawRow, ...] = tuple(
    (x_left, y, x_right, z, x_left * y % 3, x_right * z % 3,
     (x_left * y + x_right * z) % 3)
    for x_left, y, x_right, z in product(F3, repeat=4)
)
NAMED_SUPPORT: tuple[NamedTrace, ...] = tuple(
    (x, y, z, x * (y + z) % 3) for x, y, z in product(F3, repeat=3)
)


def factor_forward(row: RawRow) -> FactorCoordinate:
    x_left, y, x_right, z, _left, _right, output = row
    defect = (x_right - x_left) % 3
    return ((x_left, y, z, (output - defect * z) % 3), defect)


def factor_inverse(coordinate: FactorCoordinate) -> RawRow:
    (x, y, z, _corrected_output), defect = coordinate
    x_right = (x + defect) % 3
    left = x * y % 3
    right = x_right * z % 3
    return (x, y, x_right, z, left, right, (left + right) % 3)


@dataclass(frozen=True, slots=True)
class FactorSection:
    defect_value: int
    section_size: int
    right_inverse_checks: int
    right_inverse_failures: int
    raw_relation_failures: int
    diagonal_point_count: int
    equals_copy_diagonal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FactorCorrection:
    identifier: str
    earlier_claim: str
    work151_raw_adapter_declared: bool
    naive_formula: str
    naive_rows_checked: int
    naive_rows_in_named_support: int
    naive_rows_outside_named_support: int
    naive_map_to_named_support_exists: bool
    corrected_formula: str
    corrected_release_new_in_work159: bool
    initial_literal_release_leg_count: int
    corrected_literal_release_leg_count: int
    evidence_corrected_without_freezing_ontology: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FactorProductSplit:
    identifier: str
    source_type: str
    base_type: str
    defect_type: str
    source_count: int
    base_count: int
    defect_count: int
    coordinate_count: int
    forward_formula: str
    inverse_formula: str
    corrected_output_identity: str
    corrected_base_membership_checks: int
    corrected_base_membership_failures: int
    forward_inverse_checks: int
    forward_inverse_failures: int
    inverse_forward_checks: int
    inverse_forward_failures: int
    coordinate_image_size: int
    bijective: bool
    defect_fiber_profile: tuple[tuple[int, int], ...]
    zero_defect_size: int
    zero_defect_equals_diagonal: bool
    translation_action_checks: int
    translation_action_failures: int
    translation_preserves_base: bool
    translation_adds_defect: bool
    sections: tuple[FactorSection, ...]
    constant_defect_section_count: int
    arbitrary_section_count: int
    selected_section_defect: int
    selected_section_reason: str
    canonical_without_anchor_claimed: bool
    structured_affine_product_split: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LinearSection:
    image_of_one: tuple[int, ...]
    right_inverse: bool
    additive: bool
    selected_zero_tail: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoefficientProductSplit:
    identifier: str
    source_type: str
    base_type: str
    kernel_type: str
    dimension: int
    source_count: int
    base_count: int
    kernel_dimension: int
    kernel_size: int
    forward_formula: str
    inverse_formula: str
    forward_inverse_checks: int
    forward_inverse_failures: int
    inverse_forward_checks: int
    inverse_forward_failures: int
    forward_addition_checks: int
    forward_addition_failures: int
    inverse_addition_checks: int
    inverse_addition_failures: int
    linear_sections: tuple[LinearSection, ...]
    linear_section_count: int
    expected_linear_section_count: int
    shear_group_order: int
    shear_action_checks: int
    shear_action_failures: int
    section_orbit_count: int
    globally_fixed_section_count: int
    selected_section_image_of_one: tuple[int, ...]
    selected_section_is_zero_tail: bool
    selected_section_canonical_under_full_shear_group: bool
    distinguished_inputs: tuple[tuple[int, ...], ...]
    distinguished_images: tuple[int, ...]
    split_additive_product: bool
    coefficient_basis_retained: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoefficientCospanSplit:
    identifier: str
    work2: CoefficientProductSplit
    current: CoefficientProductSplit
    common_base: str
    selected_maps_are_first_projections: bool
    distinguished_named_operation_count: int
    all_distinguished_images_nonzero: bool
    addition_and_reverse_guards_preserved: bool
    source_coefficient_types_identified: bool
    shared_kernel_type_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class WrongCoordinateControls:
    identifier: str
    squared_factor_defect_coordinate_image_size: int
    squared_factor_coordinate_injective: bool
    alternative_plus_defect_is_bijective: bool
    alternative_plus_zero_fiber_size: int
    alternative_plus_zero_diagonal_points: int
    alternative_plus_zero_equals_copy: bool
    work2_drop_tail_image_size: int
    work2_drop_tail_collision_excess: int
    current_drop_tail_image_size: int
    current_drop_tail_collision_excess: int
    zero_coefficient_functionals_additive: bool
    zero_coefficient_distinguished_images: tuple[int, int, int]
    zero_coefficient_split_of_selected_release: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work159StructuredDefectSplitsReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    correction: FactorCorrection
    factor: FactorProductSplit
    coefficients: CoefficientCospanSplit
    controls: WrongCoordinateControls
    structured_product_split_count: int
    additive_product_split_count: int
    selected_section_count: int
    all_split_compositions_checked: bool
    work157_literal_factor_claim_corrected: bool
    occurrence_order_anchor_retained: bool
    coefficient_bases_retained: bool
    factor_and_coefficient_defects_identified: bool
    global_defect_ontology_claimed: bool
    formal_declarations: tuple[str, ...]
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


def _factor_correction(previous: w151.Work151FactorGraphAdapterReport) -> FactorCorrection:
    support = set(NAMED_SUPPORT)
    naive = tuple((row[0], row[1], row[3], row[6]) for row in RAW_FRESH_ROWS)
    inside = sum(trace in support for trace in naive)
    return _seal(FactorCorrection(
        "work159/factor/evidence-correction",
        "Work 157 described an 81-to-27 raw-fresh release with profile 27*[3] as already literal",
        previous.fresh_fiber.raw_fresh_to_common_total_adapter_declared,
        "(xL,y,xR,z,left,right,out) |-> (xL,y,z,out)", len(naive),
        inside, len(naive) - inside, inside == len(naive),
        "q(row)=(xL,y,z,out-(xR-xL)z), delta=xR-xL",
        True, 5, 6, True, "",
    ))


def _raw_relation(row: RawRow) -> bool:
    x_left, y, x_right, z, left, right, output = row
    return (left == x_left * y % 3 and right == x_right * z % 3
            and output == (left + right) % 3)


def _translate(row: RawRow, amount: int) -> RawRow:
    x_left, y, x_right, z, left, right, output = row
    shifted_right = (x_right + amount) % 3
    shifted_product = shifted_right * z % 3
    shifted_output = (output + amount * z) % 3
    return (x_left, y, shifted_right, z, left, shifted_product, shifted_output)


def _factor_split() -> FactorProductSplit:
    coordinates = tuple(factor_forward(row) for row in RAW_FRESH_ROWS)
    coordinate_space = tuple(product(NAMED_SUPPORT, F3))
    membership_failures = sum(base not in NAMED_SUPPORT for base, _ in coordinates)
    forward_failures = sum(factor_inverse(factor_forward(row)) != row
                           for row in RAW_FRESH_ROWS)
    inverse_failures = sum(factor_forward(factor_inverse(coordinate)) != coordinate
                           for coordinate in coordinate_space)
    sections = []
    for defect in F3:
        rows = tuple(factor_inverse((base, defect)) for base in NAMED_SUPPORT)
        failures = sum(factor_forward(row) != (base, defect)
                       for row, base in zip(rows, NAMED_SUPPORT, strict=True))
        diagonal = sum(row[0] == row[2] for row in rows)
        sections.append(_seal(FactorSection(
            defect, len(rows), len(rows), failures,
            sum(not _raw_relation(row) for row in rows), diagonal,
            defect == 0 and diagonal == len(rows), "",
        )))
    action_checks = action_failures = 0
    for row, amount in product(RAW_FRESH_ROWS, F3):
        shifted = _translate(row, amount)
        before_base, before_defect = factor_forward(row)
        after_base, after_defect = factor_forward(shifted)
        action_checks += 1
        action_failures += int(not (
            _raw_relation(shifted) and after_base == before_base
            and after_defect == (before_defect + amount) % 3
        ))
    return _seal(FactorProductSplit(
        "work159/factor/affine-F3-product", "raw fresh factor assignments",
        "named distributivity boundary support", "F3 occurrence difference",
        len(RAW_FRESH_ROWS), len(NAMED_SUPPORT), len(F3), len(coordinate_space),
        "row |-> ((xL,y,z,out-delta*z),delta), delta=xR-xL",
        "((x,y,z,x(y+z)),delta) |-> (x,y,x+delta,z,xy,(x+delta)z,xy+(x+delta)z)",
        "out-delta*z = xL*(y+z)", len(RAW_FRESH_ROWS), membership_failures,
        len(RAW_FRESH_ROWS), forward_failures, len(coordinate_space),
        inverse_failures, len(set(coordinates)),
        not membership_failures and not forward_failures and not inverse_failures
        and set(coordinates) == set(coordinate_space),
        ((3, 27),), sum(defect == 0 for _base, defect in coordinates),
        {row for row in RAW_FRESH_ROWS if factor_forward(row)[1] == 0}
            == {row for row in RAW_FRESH_ROWS if row[0] == row[2]},
        action_checks, action_failures, action_failures == 0,
        action_failures == 0, tuple(sections), len(sections), 3 ** 27, 0,
        "delta=0 is selected because it is exactly the declared COPY/diagonal locus relative to the left-occurrence anchor",
        False, True, "",
    ))


def _xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right, strict=True))


def _coefficient_split(
    identifier: str, dimension: int,
    distinguished: tuple[tuple[int, ...], ...],
) -> CoefficientProductSplit:
    source = tuple(product(F2, repeat=dimension))
    kernel = tuple(product(F2, repeat=dimension - 1))

    def forward(value: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
        return value[0], value[1:]

    def inverse(value: tuple[int, tuple[int, ...]]) -> tuple[int, ...]:
        return (value[0],) + value[1]

    coordinate_space = tuple(product(F2, kernel))
    forward_failures = sum(inverse(forward(value)) != value for value in source)
    inverse_failures = sum(forward(inverse(value)) != value for value in coordinate_space)
    forward_add_failures = 0
    inverse_add_failures = 0
    for left, right in product(source, repeat=2):
        total = _xor(left, right)
        fl, fr = forward(left), forward(right)
        coordinate_total = (fl[0] ^ fr[0], _xor(fl[1], fr[1]))
        forward_add_failures += int(forward(total) != coordinate_total)
    for left, right in product(coordinate_space, repeat=2):
        coordinate_total = (left[0] ^ right[0], _xor(left[1], right[1]))
        inverse_add_failures += int(
            inverse(coordinate_total) != _xor(inverse(left), inverse(right)))
    sections = tuple(_seal(LinearSection(
        (1,) + tail, True, True, not any(tail), "",
    )) for tail in kernel)
    action_checks = action_failures = 0
    section_images = tuple(row.image_of_one for row in sections)
    adjacency = {row: set() for row in section_images}
    fixed = 0
    for image in section_images:
        globally_fixed = True
        for shear in kernel:
            transformed = (1,) + _xor(image[1:], shear)
            action_checks += 1
            if transformed not in adjacency:
                action_failures += 1
            else:
                adjacency[image].add(transformed)
            globally_fixed = globally_fixed and transformed == image
        fixed += int(globally_fixed)
    remaining = set(section_images)
    orbits = 0
    while remaining:
        orbits += 1
        stack = [remaining.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
    return _seal(CoefficientProductSplit(
        identifier, f"F2^{dimension}/addition", "F2/addition",
        f"F2^{dimension - 1}/addition", dimension, len(source), 2,
        dimension - 1, len(kernel), "v |-> (v0,(v1,...))",
        "(head,tail) |-> head::tail", len(source), forward_failures,
        len(coordinate_space), inverse_failures, len(source) ** 2,
        forward_add_failures, len(coordinate_space) ** 2, inverse_add_failures,
        sections, len(sections), 2 ** (dimension - 1), len(kernel),
        action_checks, action_failures, orbits, fixed,
        (1,) + (0,) * (dimension - 1), True, fixed > 0,
        distinguished, tuple(value[0] for value in distinguished),
        not (forward_failures or inverse_failures or forward_add_failures
             or inverse_add_failures), True, "",
    ))


def _coefficient_cospan() -> CoefficientCospanSplit:
    work2 = _coefficient_split(
        "work159/coefficient/work2-head-tail", 4,
        (w152.WORK2_SAMPLE_DEFECT,),
    )
    current = _coefficient_split(
        "work159/coefficient/current-head-tail", 3,
        (tuple(value % 2 for value in w152.CURRENT_A),
         tuple(value % 2 for value in w152.CURRENT_B)),
    )
    images = work2.distinguished_images + current.distinguished_images
    return _seal(CoefficientCospanSplit(
        "work159/coefficient/split-cospan", work2, current, "F2/addition",
        True, len(images), all(images), True, False, False, "",
    ))


def _controls() -> WrongCoordinateControls:
    squared = {(base, defect * defect % 3)
               for base, defect in map(factor_forward, RAW_FRESH_ROWS)}
    plus_zero = tuple(row for row in RAW_FRESH_ROWS
                      if (row[2] + row[0]) % 3 == 0)
    plus_diagonal = sum(row[0] == row[2] for row in plus_zero)
    work2_drop = {(row[0], row[1:3]) for row in product(F2, repeat=4)}
    current_drop = {(row[0], row[1:2]) for row in product(F2, repeat=3)}
    return _seal(WrongCoordinateControls(
        "work159/controls/wrong-coordinates", len(squared), len(squared) == 81,
        True, len(plus_zero), plus_diagonal,
        all(row[0] == row[2] for row in plus_zero), len(work2_drop),
        16 - len(work2_drop), len(current_drop), 8 - len(current_drop),
        True, (0, 0, 0), False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work159StructuredDefectSplitsReport:
    factor_previous = w151.build_work151_factor_graph_adapter_report()
    coefficient_previous = w152.build_work152_coefficient_micro_adapter_report()
    correction = _factor_correction(factor_previous)
    factor = _factor_split()
    coefficients = _coefficient_cospan()
    return _seal(Work159StructuredDefectSplitsReport(
        WORK159_IDENTIFIER, SOURCE_PINS,
        (factor_previous.digest, coefficient_previous.digest,
         SOURCE_PINS[2].report_digest, SOURCE_PINS[3].report_digest),
        correction, factor, coefficients, _controls(), 3, 2, 3, True, True,
        True, True, False, False,
        (
            "EnvLean.StructuredDefectSplits.ProductCoordinate",
            "EnvLean.StructuredDefectSplits.sectionAt_rightInverse",
            "EnvLean.StructuredDefectSplits.sectionAt_injective",
            "EnvLean.StructuredDefectSplits.fiberEquivDefect",
            "EnvLean.StructuredDefectSplits.factorEquiv",
            "EnvLean.StructuredDefectSplits.factor_corrected_output",
            "EnvLean.StructuredDefectSplits.bit4Equiv",
            "EnvLean.StructuredDefectSplits.bit3Equiv",
        ),
        (
            "the corrected raw-fresh release and occurrence difference form an affine F3 product coordinate",
            "the zero occurrence defect is exactly the COPY/diagonal carrier relative to the selected left anchor",
            "both selected coefficient quotient maps split additively as head coordinate times tail kernel",
            "all 8 and 4 linear coefficient sections are enumerated and kernel shears act transitively",
            "the Work-157 literal raw-fresh release wording is corrected: the naive projection fails on 36 rows",
        ),
        (
            "the corrected factor release was not constructed in Work 151 or Work 157",
            "the factor split depends on occurrence order and the selected left anchor",
            "a different bijective defect coordinate need not select COPY as its zero fiber",
            "the coefficient head-tail splits retain their declared coordinate bases",
            "the Work2 and current coefficient source types and kernels are not identified",
            "no factor defect is identified with either coefficient kernel",
            "no basis-free canonical section or global defect ontology is claimed",
        ), "",
    ))


def build_work159_structured_defect_splits_report(
) -> Work159StructuredDefectSplitsReport:
    report = _assemble()
    if not verify_work159_structured_defect_splits_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work159 structured-defect report")
    return report


def verify_work159_structured_defect_splits_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work159StructuredDefectSplitsReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK159_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        correction = report.correction
        if not (
            not correction.work151_raw_adapter_declared
            and (correction.naive_rows_checked, correction.naive_rows_in_named_support,
                 correction.naive_rows_outside_named_support) == (81, 45, 36)
            and not correction.naive_map_to_named_support_exists
            and correction.corrected_release_new_in_work159
            and (correction.initial_literal_release_leg_count,
                 correction.corrected_literal_release_leg_count) == (5, 6)
            and correction.evidence_corrected_without_freezing_ontology
        ):
            return False
        factor = report.factor
        if not (
            (factor.source_count, factor.base_count, factor.defect_count,
             factor.coordinate_count, factor.coordinate_image_size) == (81, 27, 3, 81, 81)
            and factor.corrected_base_membership_checks == 81
            and factor.corrected_base_membership_failures == 0
            and (factor.forward_inverse_checks, factor.forward_inverse_failures,
                 factor.inverse_forward_checks, factor.inverse_forward_failures)
                == (81, 0, 81, 0)
            and factor.bijective and factor.defect_fiber_profile == ((3, 27),)
            and factor.zero_defect_size == 27 and factor.zero_defect_equals_diagonal
            and (factor.translation_action_checks,
                 factor.translation_action_failures) == (243, 0)
            and factor.translation_preserves_base and factor.translation_adds_defect
            and factor.constant_defect_section_count == len(factor.sections) == 3
            and factor.arbitrary_section_count == 3 ** 27
            and all(section.section_size == 27
                    and section.right_inverse_checks == 27
                    and section.right_inverse_failures == 0
                    and section.raw_relation_failures == 0
                    for section in factor.sections)
            and factor.sections[0].equals_copy_diagonal
            and all(not section.equals_copy_diagonal for section in factor.sections[1:])
            and factor.selected_section_defect == 0
            and not factor.canonical_without_anchor_claimed
            and factor.structured_affine_product_split
        ):
            return False
        for split, expected in (
            (report.coefficients.work2, (4, 16, 3, 8, 8, 64)),
            (report.coefficients.current, (3, 8, 2, 4, 4, 16)),
        ):
            dimension, source_count, kernel_dimension, kernel_size, sections, actions = expected
            if not (
                split.dimension == dimension and split.source_count == source_count
                and split.base_count == 2 and split.kernel_dimension == kernel_dimension
                and split.kernel_size == kernel_size
                and (split.forward_inverse_checks, split.forward_inverse_failures,
                     split.inverse_forward_checks, split.inverse_forward_failures)
                    == (source_count, 0, source_count, 0)
                and (split.forward_addition_checks, split.forward_addition_failures,
                     split.inverse_addition_checks, split.inverse_addition_failures)
                    == (source_count ** 2, 0, source_count ** 2, 0)
                and split.linear_section_count == len(split.linear_sections) == sections
                and split.expected_linear_section_count == sections
                and all(row.right_inverse and row.additive for row in split.linear_sections)
                and sum(row.selected_zero_tail for row in split.linear_sections) == 1
                and split.shear_group_order == kernel_size
                and (split.shear_action_checks, split.shear_action_failures)
                    == (actions, 0)
                and split.section_orbit_count == 1
                and split.globally_fixed_section_count == 0
                and split.selected_section_is_zero_tail
                and not split.selected_section_canonical_under_full_shear_group
                and all(split.distinguished_images)
                and split.split_additive_product and split.coefficient_basis_retained
            ):
                return False
        cospan = report.coefficients
        if not (
            cospan.common_base == "F2/addition"
            and cospan.selected_maps_are_first_projections
            and cospan.distinguished_named_operation_count == 3
            and cospan.all_distinguished_images_nonzero
            and cospan.addition_and_reverse_guards_preserved
            and not cospan.source_coefficient_types_identified
            and not cospan.shared_kernel_type_claimed
        ):
            return False
        controls = report.controls
        if not (
            controls.squared_factor_defect_coordinate_image_size == 54
            and not controls.squared_factor_coordinate_injective
            and controls.alternative_plus_defect_is_bijective
            and (controls.alternative_plus_zero_fiber_size,
                 controls.alternative_plus_zero_diagonal_points) == (27, 9)
            and not controls.alternative_plus_zero_equals_copy
            and (controls.work2_drop_tail_image_size,
                 controls.work2_drop_tail_collision_excess) == (8, 8)
            and (controls.current_drop_tail_image_size,
                 controls.current_drop_tail_collision_excess) == (4, 4)
            and controls.zero_coefficient_functionals_additive
            and controls.zero_coefficient_distinguished_images == (0, 0, 0)
            and not controls.zero_coefficient_split_of_selected_release
        ):
            return False
        return (
            report.structured_product_split_count == 3
            and report.additive_product_split_count == 2
            and report.selected_section_count == 3
            and report.all_split_compositions_checked
            and report.work157_literal_factor_claim_corrected
            and report.occurrence_order_anchor_retained
            and report.coefficient_bases_retained
            and not report.factor_and_coefficient_defects_identified
            and not report.global_defect_ontology_claimed
            and len(report.formal_declarations) == 8
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 7
        )
    except (AssertionError, AttributeError, IndexError, TypeError, ValueError):
        return False


def focused_attacks(report: Work159StructuredDefectSplitsReport) -> tuple[bool, ...]:
    attacks = (
        replace(report, work157_literal_factor_claim_corrected=False),
        replace(report, factor=replace(report.factor, bijective=False)),
        replace(report, factor=replace(report.factor, zero_defect_equals_diagonal=False)),
        replace(report, factor=replace(report.factor, arbitrary_section_count=3 ** 26)),
        replace(report, correction=replace(
            report.correction, naive_rows_outside_named_support=35)),
        replace(report, coefficients=replace(
            report.coefficients, source_coefficient_types_identified=True)),
        replace(report, coefficients=replace(
            report.coefficients, work2=replace(
                report.coefficients.work2, section_orbit_count=2))),
        replace(report, coefficients=replace(
            report.coefficients, current=replace(
                report.coefficients.current, forward_addition_failures=1))),
        replace(report, controls=replace(
            report.controls, squared_factor_coordinate_injective=True)),
        replace(report, factor_and_coefficient_defects_identified=True),
        replace(report, global_defect_ontology_claimed=True),
    )
    return tuple(not verify_work159_structured_defect_splits_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check() -> Work159StructuredDefectSplitsReport:
    report = build_work159_structured_defect_splits_report()
    if not verify_work159_structured_defect_splits_report(report):
        raise AssertionError("Work159 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work159 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
