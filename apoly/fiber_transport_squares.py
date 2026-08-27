"""Work 162: defect transport through commuting and Cartesian squares.

Five finite squares (factor translation, two coefficient shears, and two
root overlap transitions) commute over identity base maps and induce
bijections on every fiber.  The fine/coarse colored-P4 square also commutes,
but its induced neutral-kernel map has relative kernel ranks (0,10,21,8), so
only degree zero is Cartesian.  Commutation transports a defect; it does not
by itself make that transport invertible.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import colored_p4_tower as w149
from . import root_transition_descent as w161
from . import structured_defect_splits as w159


__all__ = [
    "WORK162_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "FiberMap", "FiniteTransportSquare", "P4DegreeTransport",
    "P4KernelTransportSquare", "TransportComposition",
    "Work162FiberTransportSquaresReport", "SOURCE_PINS",
    "build_work162_fiber_transport_squares_report",
    "verify_work162_fiber_transport_squares_report", "focused_attacks",
    "self_check",
]


WORK162_IDENTIFIER = "Coh_poly/work162-fiber-transport-squares/v1"
EXPECTED_REPORT_DIGEST = "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215"
F2 = (0, 1)
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        149, "apoly/colored_p4_tower.py",
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
        "Coh_poly/work149-colored-p4-tower/v1",
        "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3",
    ),
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
    ),
    ArtifactPin(
        160, "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1",
    ),
    ArtifactPin(
        161, "apoly/root_transition_descent.py",
        "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b",
        "Coh_poly/work161-root-transition-descent/v1",
        "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9",
    ),
)


@dataclass(frozen=True, slots=True)
class FiberMap:
    base_identifier: str
    source_fiber_size: int
    target_fiber_size: int
    image_size: int
    injective: bool
    surjective: bool
    bijective: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteTransportSquare:
    identifier: str
    lane: str
    source_type: str
    target_type: str
    source_base_type: str
    target_base_type: str
    top_map_formula: str
    left_release_formula: str
    right_release_formula: str
    base_map_formula: str
    source_count: int
    target_count: int
    source_base_count: int
    target_base_count: int
    commutation_checks: int
    commutation_failures: int
    square_commutes: bool
    top_map_image_size: int
    top_map_bijective: bool
    fiber_maps: tuple[FiberMap, ...]
    fiber_map_count: int
    every_fiber_map_bijective: bool
    cartesian_over_identity: bool
    defect_source_type: str
    defect_target_type: str
    defect_transport_formula: str
    defect_transport_checks: int
    defect_transport_failures: int
    supplied_comparison_cell: bool
    digest: str


@dataclass(frozen=True, slots=True)
class P4DegreeTransport:
    degree: int
    fine_rank: int
    coarse_rank: int
    neutral_rank: int
    fine_kernel_rank: int
    coarse_kernel_rank: int
    induced_kernel_map_rank: int
    induced_kernel_rank: int
    induced_kernel_surjective: bool
    induced_kernel_injective: bool
    fiberwise_surjective: bool
    fiberwise_injective: bool
    cartesian: bool
    digest: str


@dataclass(frozen=True, slots=True)
class P4KernelTransportSquare:
    identifier: str
    source_type: str
    target_type: str
    common_base_type: str
    top_map: str
    vertical_maps: tuple[str, str]
    base_map: str
    degrees: tuple[P4DegreeTransport, ...]
    chain_square_checks: tuple[bool, ...]
    composition_triangle_checks: tuple[bool, ...]
    square_commutes: bool
    induced_kernel_chain_map: bool
    induced_kernel_degreewise_surjective: bool
    induced_kernel_degreewise_injective: bool
    relative_kernel_ranks: tuple[int, ...]
    degreewise_cartesian: tuple[bool, ...]
    cartesian_chain_square: bool
    commuting_but_noncartesian: bool
    defect_transport_formula: str
    supplied_comparison_cell: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TransportComposition:
    identifier: str
    factor_group_law_checks: int
    factor_group_law_failures: int
    work2_shear_group_law_checks: int
    work2_shear_group_law_failures: int
    current_shear_group_law_checks: int
    current_shear_group_law_failures: int
    root_cycle_transport_checks: int
    root_cycle_transport_failures: int
    root_one_cycle_is_deck: bool
    root_two_cycles_close: bool
    p4_kernel_boundary_checks: int
    p4_kernel_boundary_failures: int
    all_neighboring_transport_compositions_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work162FiberTransportSquaresReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    factor_square: FiniteTransportSquare
    work2_coefficient_square: FiniteTransportSquare
    current_coefficient_square: FiniteTransportSquare
    root_upper_square: FiniteTransportSquare
    root_lower_square: FiniteTransportSquare
    p4_square: P4KernelTransportSquare
    composition: TransportComposition
    square_count: int
    commuting_square_count: int
    cartesian_square_count: int
    noncartesian_square_count: int
    fiberwise_bijection_square_count: int
    supplied_comparison_cell_count: int
    commuting_implies_cartesian_claimed: bool
    defect_types_identified: bool
    global_fibration_ontology_claimed: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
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


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _finite_square(
    identifier, lane, source, target, source_base, target_base,
    top, left_release, right_release, base_map, *, formulas,
    defect_source_type, defect_target_type, defect_before, defect_after,
    defect_formula,
):
    commutation_failures = sum(
        right_release(top(value)) != base_map(left_release(value))
        for value in source
    )
    fiber_maps = []
    for base in source_base:
        source_fiber = tuple(value for value in source if left_release(value) == base)
        target_base_value = base_map(base)
        target_fiber = tuple(value for value in target
                             if right_release(value) == target_base_value)
        image = tuple(top(value) for value in source_fiber)
        image_set = set(image)
        fiber_maps.append(_seal(FiberMap(
            str(base), len(source_fiber), len(target_fiber), len(image_set),
            len(image_set) == len(source_fiber), image_set == set(target_fiber),
            len(image_set) == len(source_fiber) and image_set == set(target_fiber),
            "",
        )))
    defect_failures = sum(defect_after(top(value)) != defect_formula(defect_before(value), value)
                          for value in source)
    every_bijective = all(row.bijective for row in fiber_maps)
    image = {top(value) for value in source}
    return _seal(FiniteTransportSquare(
        identifier, lane, formulas[0], formulas[1], formulas[2], formulas[3],
        formulas[4], formulas[5], formulas[6], formulas[7], len(source),
        len(target), len(source_base), len(target_base), len(source),
        commutation_failures, commutation_failures == 0, len(image),
        len(image) == len(source) == len(target), tuple(fiber_maps),
        len(fiber_maps), every_bijective,
        commutation_failures == 0 and every_bijective and base_map == (lambda x: x),
        defect_source_type, defect_target_type, formulas[8], len(source),
        defect_failures, False, "",
    ))


# Python lambdas do not compare extensionally, so the helper above cannot use
# equality of functions for its identity-base check.  All callers below use
# literal identity base maps; repair that evidence field after construction.
def _identity_cartesian(square: FiniteTransportSquare) -> FiniteTransportSquare:
    return _seal(replace(
        square, cartesian_over_identity=(
            square.square_commutes and square.every_fiber_map_bijective
            and square.source_base_count == square.target_base_count), digest="",
    ))


def _factor_square(source: w159.Work159StructuredDefectSplitsReport):
    rows = w159.RAW_FRESH_ROWS
    bases = w159.NAMED_SUPPORT

    def top(row):
        base, defect = w159.factor_forward(row)
        return w159.factor_inverse((base, (defect + 1) % 3))

    return _identity_cartesian(_finite_square(
        "work162/factor/translate-one", "factor", rows, rows, bases, bases,
        top, lambda row: w159.factor_forward(row)[0],
        lambda row: w159.factor_forward(row)[0], lambda base: base,
        formulas=(
            "raw fresh assignments", "raw fresh assignments",
            "named boundary support", "named boundary support",
            "T_1(base,delta)=(base,delta+1)", "corrected factor release q",
            "corrected factor release q", "identity",
            "delta |-> delta+1",
        ), defect_source_type="F3 occurrence defect",
        defect_target_type="F3 occurrence defect",
        defect_before=lambda row: w159.factor_forward(row)[1],
        defect_after=lambda row: w159.factor_forward(row)[1],
        defect_formula=lambda defect, _row: (defect + 1) % 3,
    ))


def _xor(left, right):
    return tuple(a ^ b for a, b in zip(left, right, strict=True))


def _coefficient_square(dimension, name):
    values = tuple(product(F2, repeat=dimension))
    bases = F2
    shear = (1,) + (0,) * (dimension - 2)

    def top(value):
        head, tail = value[0], value[1:]
        shifted = _xor(tail, shear) if head else tail
        return (head,) + shifted

    return _identity_cartesian(_finite_square(
        f"work162/coefficient/{name}-shear", f"coefficient-{name}",
        values, values, bases, bases, top, lambda value: value[0],
        lambda value: value[0], lambda base: base,
        formulas=(
            f"F2^{dimension}", f"F2^{dimension}", "F2", "F2",
            "H_t(b,k)=(b,k+b*t)", "first-coordinate quotient",
            "first-coordinate quotient", "identity", "(b,k) |-> (b,k+b*t)",
        ), defect_source_type=f"F2^{dimension - 1} tail kernel",
        defect_target_type=f"F2^{dimension - 1} tail kernel",
        defect_before=lambda value: value[1:], defect_after=lambda value: value[1:],
        defect_formula=lambda tail, value: _xor(tail, shear) if value[0] else tail,
    ))


def _root_square(component, shift):
    base = (component,)
    carrier = tuple((component, sheet) for sheet in F2)

    def top(value):
        return (value[0], (value[1] + shift) % 2)

    return _identity_cartesian(_finite_square(
        f"work162/root/{component}", f"root-{component}", carrier, carrier,
        base, base, top, lambda value: value[0], lambda value: value[0],
        lambda value: value,
        formulas=(
            "U-minus overlap fiber", "U-plus overlap fiber", "overlap component",
            "overlap component", f"(x,s) |-> (x,s+{shift})",
            "cover projection", "cover projection", "identity",
            f"sheet s |-> s+{shift}",
        ), defect_source_type="F2 sheet", defect_target_type="F2 sheet",
        defect_before=lambda value: value[1], defect_after=lambda value: value[1],
        defect_formula=lambda sheet, _value: (sheet + shift) % 2,
    ))


def _p4_square(tower: w149.Work149ColoredP4TowerReport):
    fine_kernel = tower.kernel_extension.restricted_degree_maps
    degrees = []
    relative = tower.kernel_extension.fine_to_coarse_fiber.chain_ranks
    for degree, (ambient, induced) in enumerate(zip(
        tower.fine_to_coarse.degree_maps, fine_kernel, strict=True,
    )):
        induced_kernel_rank = induced.source_rank - induced.matrix_rank
        degrees.append(_seal(P4DegreeTransport(
            degree, ambient.source_rank, ambient.target_rank,
            # The common neutral ranks are ambient ranks minus neutral kernels.
            ambient.source_rank - induced.source_rank,
            induced.source_rank, induced.target_rank, induced.matrix_rank,
            induced_kernel_rank, induced.surjective, induced.injective,
            induced.surjective, induced.injective,
            induced.surjective and induced.injective, "",
        )))
    degreewise = tuple(row.cartesian for row in degrees)
    return _seal(P4KernelTransportSquare(
        "work162/p4/fine-coarse-over-neutral", "fine colored P4 chain complex",
        "coarse colored P4 chain complex", "neutral P4 chain complex",
        tower.fine_to_coarse.identifier,
        (tower.direct_fine_to_neutral_identifier,
         tower.coarse_to_neutral_identifier), "identity on neutral P4",
        tuple(degrees), tower.fine_to_coarse.chain_squares,
        tower.fine_to_coarse.direct_composite_equalities,
        all(tower.fine_to_coarse.chain_squares)
        and all(tower.fine_to_coarse.direct_composite_equalities),
        all(tower.kernel_extension.restricted_chain_squares),
        tower.kernel_extension.restricted_degreewise_surjective,
        all(row.injective for row in tower.kernel_extension.restricted_degree_maps),
        relative, degreewise, all(degreewise),
        all(tower.fine_to_coarse.chain_squares) and not all(degreewise),
        "K_fine -> K_coarse with kernel J=ker(fine->coarse)", False, "",
    ))


def _composition(tower, factor_square, work2, current, upper, lower):
    factor_failures = 0
    for row, first, second in product(w159.RAW_FRESH_ROWS, F3, F3):
        base, defect = w159.factor_forward(row)
        once = w159.factor_inverse((base, (defect + first) % 3))
        twice_base, twice_defect = w159.factor_forward(once)
        twice = w159.factor_inverse((twice_base, (twice_defect + second) % 3))
        direct = w159.factor_inverse((base, (defect + first + second) % 3))
        factor_failures += int(twice != direct)

    def shear_checks(dimension):
        values = tuple(product(F2, repeat=dimension))
        kernels = tuple(product(F2, repeat=dimension - 1))
        failures = 0
        for value, first, second in product(values, kernels, kernels):
            head, tail = value[0], value[1:]
            once = _xor(tail, first) if head else tail
            twice = _xor(once, second) if head else once
            direct_parameter = _xor(first, second)
            direct = _xor(tail, direct_parameter) if head else tail
            failures += int(twice != direct)
        return len(values) * len(kernels) ** 2, failures

    work2_checks, work2_failures = shear_checks(4)
    current_checks, current_failures = shear_checks(3)
    upper_shift = int(upper.defect_transport_formula.endswith("+1"))
    lower_shift = int(lower.defect_transport_formula.endswith("+1"))
    root_failures = 0
    for sheet in F2:
        after_cycle = (sheet + upper_shift + lower_shift) % 2
        root_failures += int(after_cycle != sheet ^ 1)
    two_cycles_close = all(
        (sheet + 2 * (upper_shift + lower_shift)) % 2 == sheet for sheet in F2
    )
    p4_checks = len(tower.kernel_extension.restricted_chain_squares)
    p4_failures = sum(not value for value in tower.kernel_extension.restricted_chain_squares)
    return _seal(TransportComposition(
        "work162/transport-composition", len(w159.RAW_FRESH_ROWS) * 9,
        factor_failures, work2_checks, work2_failures, current_checks,
        current_failures, 2, root_failures, root_failures == 0, two_cycles_close,
        p4_checks, p4_failures,
        not any((factor_failures, work2_failures, current_failures,
                 root_failures, p4_failures)), "",
    ))


@lru_cache(maxsize=1)
def _assemble():
    tower = w149.build_work149_colored_p4_tower_report()
    factor_source = w159.build_work159_structured_defect_splits_report()
    root_source = w161.build_work161_root_transition_descent_report()
    factor = _factor_square(factor_source)
    work2 = _coefficient_square(4, "work2")
    current = _coefficient_square(3, "current")
    upper = _root_square("upper-overlap", root_source.cocycle.edge_labels[0])
    lower = _root_square("lower-overlap", root_source.cocycle.edge_labels[1])
    p4 = _p4_square(tower)
    composition = _composition(tower, factor, work2, current, upper, lower)
    finite = (factor, work2, current, upper, lower)
    return _seal(Work162FiberTransportSquaresReport(
        WORK162_IDENTIFIER, SOURCE_PINS,
        (tower.digest, factor_source.digest, SOURCE_PINS[2].report_digest,
         root_source.digest), factor, work2, current, upper, lower, p4,
        composition, 6, 6, sum(row.cartesian_over_identity for row in finite),
        int(not p4.cartesian_chain_square),
        sum(row.every_fiber_map_bijective for row in finite), 0, False, False,
        False,
        (
            "EnvLean.FiberTransportSquares.fiberMap",
            "EnvLean.FiberTransportSquares.fiberMap_injective",
            "EnvLean.FiberTransportSquares.fiberMap_surjective_of_lift",
            "EnvLean.FiberTransportSquares.fiberwiseEquiv_of_uniqueLift",
            "EnvLean.FiberTransportSquares.fiberMap_comp",
        ),
        (
            "factor translations, both coefficient shears, and both root overlap transitions are Cartesian over identity bases",
            "each Cartesian square carries an explicit typed defect transport law",
            "the fine/coarse P4 square commutes and transports neutral kernels surjectively in every degree",
            "the P4 square is non-Cartesian in degrees one through three because the induced fiber maps retain relative kernel ranks 10,21,8",
            "all neighboring transport composition laws are checked in their declared coefficient types",
        ),
        (
            "commutation alone is not identified with a pullback property",
            "the five finite defect types and P4 kernel complexes are not identified",
            "a fiberwise equation does not supply a comparison cell",
            "the P4 degreewise result is not a pullback theorem in an unspecified model category",
            "no arbitrary-square classification or global fibration ontology is claimed",
        ), "",
    ))


def build_work162_fiber_transport_squares_report():
    report = _assemble()
    if not verify_work162_fiber_transport_squares_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work162 fiber-transport report")
    return report


def verify_work162_fiber_transport_squares_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work162FiberTransportSquaresReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK162_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        finite = (
            (report.factor_square, (81, 27, 27, 3, 81)),
            (report.work2_coefficient_square, (16, 2, 2, 8, 16)),
            (report.current_coefficient_square, (8, 2, 2, 4, 8)),
            (report.root_upper_square, (2, 1, 1, 2, 2)),
            (report.root_lower_square, (2, 1, 1, 2, 2)),
        )
        for square, expected in finite:
            source_count, base_count, fiber_count, fiber_size, defect_checks = expected
            if not (
                square.source_count == square.target_count == source_count
                and square.source_base_count == square.target_base_count == base_count
                and (square.commutation_checks, square.commutation_failures)
                    == (source_count, 0)
                and square.square_commutes and square.top_map_image_size == source_count
                and square.top_map_bijective
                and square.fiber_map_count == len(square.fiber_maps) == fiber_count
                and all(row.source_fiber_size == row.target_fiber_size == fiber_size
                        and row.image_size == fiber_size and row.bijective
                        for row in square.fiber_maps)
                and square.every_fiber_map_bijective and square.cartesian_over_identity
                and (square.defect_transport_checks, square.defect_transport_failures)
                    == (defect_checks, 0)
                and not square.supplied_comparison_cell
            ):
                return False
        if report.factor_square.defect_transport_formula != "delta |-> delta+1":
            return False
        if report.root_upper_square.defect_transport_formula != "sheet s |-> s+0":
            return False
        if report.root_lower_square.defect_transport_formula != "sheet s |-> s+1":
            return False
        p4 = report.p4_square
        if not (
            tuple((row.fine_rank, row.coarse_rank, row.neutral_rank)
                  for row in p4.degrees)
                == ((15, 15, 15), (70, 60, 31), (84, 63, 33), (24, 16, 16))
            and tuple((row.fine_kernel_rank, row.coarse_kernel_rank,
                       row.induced_kernel_map_rank, row.induced_kernel_rank)
                      for row in p4.degrees)
                == ((0, 0, 0, 0), (39, 29, 29, 10),
                    (51, 30, 30, 21), (8, 0, 0, 8))
            and all(row.induced_kernel_surjective and row.fiberwise_surjective
                    for row in p4.degrees)
            and tuple(row.induced_kernel_injective for row in p4.degrees)
                == (True, False, False, False)
            and p4.degreewise_cartesian == (True, False, False, False)
            and all(p4.chain_square_checks) and all(p4.composition_triangle_checks)
            and p4.square_commutes and p4.induced_kernel_chain_map
            and p4.induced_kernel_degreewise_surjective
            and not p4.induced_kernel_degreewise_injective
            and p4.relative_kernel_ranks == (0, 10, 21, 8)
            and not p4.cartesian_chain_square and p4.commuting_but_noncartesian
            and not p4.supplied_comparison_cell
        ):
            return False
        composition = report.composition
        if not (
            (composition.factor_group_law_checks,
             composition.factor_group_law_failures) == (729, 0)
            and (composition.work2_shear_group_law_checks,
                 composition.work2_shear_group_law_failures) == (1024, 0)
            and (composition.current_shear_group_law_checks,
                 composition.current_shear_group_law_failures) == (128, 0)
            and (composition.root_cycle_transport_checks,
                 composition.root_cycle_transport_failures) == (2, 0)
            and composition.root_one_cycle_is_deck
            and composition.root_two_cycles_close
            and (composition.p4_kernel_boundary_checks,
                 composition.p4_kernel_boundary_failures) == (3, 0)
            and composition.all_neighboring_transport_compositions_checked
        ):
            return False
        return (
            (report.square_count, report.commuting_square_count,
             report.cartesian_square_count, report.noncartesian_square_count,
             report.fiberwise_bijection_square_count,
             report.supplied_comparison_cell_count) == (6, 6, 5, 1, 5, 0)
            and not report.commuting_implies_cartesian_claimed
            and not report.defect_types_identified
            and not report.global_fibration_ontology_claimed
            and len(report.formal_declarations) == 5
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 5
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, commuting_implies_cartesian_claimed=True),
        replace(report, cartesian_square_count=6),
        replace(report, factor_square=replace(
            report.factor_square, defect_transport_failures=1)),
        replace(report, root_lower_square=replace(
            report.root_lower_square, defect_transport_formula="sheet s |-> s")),
        replace(report, p4_square=replace(report.p4_square, cartesian_chain_square=True)),
        replace(report, p4_square=replace(
            report.p4_square, relative_kernel_ranks=(0, 0, 0, 0))),
        replace(report, supplied_comparison_cell_count=1),
        replace(report, defect_types_identified=True),
        replace(report, global_fibration_ontology_claimed=True),
    )
    return tuple(not verify_work162_fiber_transport_squares_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work162_fiber_transport_squares_report()
    if not verify_work162_fiber_transport_squares_report(report):
        raise AssertionError("Work162 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work162 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
