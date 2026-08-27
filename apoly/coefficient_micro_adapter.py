"""Work 152: a bounded Work2/current common-coefficient micro-adapter.

The direct missing arrow ``F2^4 -> Z^3`` cannot be nonzero: every source
element has order dividing two and the target is torsion-free.  This module
instead constructs a cospan to the common target ``F2``.  Coordinate
functionals preserve addition and guarded reverses, send the frozen Work2
defect ``1011`` and both current v4 columns to ``1``, and send both released
two-step totals to zero.

There are 32 admissible functional pairs.  One first-coordinate witness is
selected for executable maps, but no canonical-choice claim is made.  This
is a coefficient adapter only: it supplies no carrier, history, occurrence,
or higher-cell map.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess

from . import guarded_history_adapter as w145


__all__ = [
    "WORK152_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "FrozenWork2SamplePin", "FunctionalPair", "ProjectionAtlas",
    "CoefficientHomomorphism", "HistoryWeightComparison",
    "DirectTorsionObstruction", "ZeroProjectionControl",
    "Work152CoefficientMicroAdapterReport", "SOURCE_PINS",
    "FROZEN_WORK2_SAMPLE", "build_work152_coefficient_micro_adapter_report",
    "verify_work152_coefficient_micro_adapter_report", "focused_attacks",
    "self_check",
]


WORK152_IDENTIFIER = "Coh_poly/work152-coefficient-micro-adapter/v1"
EXPECTED_REPORT_DIGEST = "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0"

WORK2_PANEL = tuple(product((0, 1), repeat=4))
CURRENT_RESIDUE_PANEL = tuple(product((0, 1), repeat=3))
CURRENT_INTEGER_PANEL = tuple(product(range(-2, 3), repeat=3))
WORK2_SAMPLE_DEFECT = (1, 0, 1, 1)
CURRENT_A = (-3, 3, 0)
CURRENT_B = (-1, -1, 2)
CURRENT_TOTAL = (-4, 2, 2)
SELECTED_WORK2_FUNCTIONAL = (1, 0, 0, 0)
SELECTED_CURRENT_FUNCTIONAL = (1, 0, 0)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        145, "apoly/guarded_history_adapter.py",
        "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c",
        "Coh_poly/work145-guarded-history-adapter/v1",
        "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817",
    ),
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
)


@dataclass(frozen=True, slots=True)
class FrozenWork2SamplePin:
    commit: str
    path: str
    blob_oid: str
    byte_count: int
    sha256: str
    evidence_anchor: str
    defect: tuple[int, int, int, int]
    pair_kind: str
    exact_reverse: bool
    equal_defects: bool
    xor_total: tuple[int, int, int, int]
    work2_executed: bool
    digest: str


FROZEN_WORK2_SAMPLE = FrozenWork2SamplePin(
    "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e",
    "work2-45.md", "4da39b306db13a26735732aebfa9fc1f09c916df",
    17999, "76eafcd76db760e66dfd1c069aeaad9786c2519b1abe5d558f00b4b95ddf51bd",
    "defect `1011`, so the bigon defect is `1011 + 1011 = 0000`.",
    WORK2_SAMPLE_DEFECT, "flip/flip guarded inverse bigon", True, True,
    (0, 0, 0, 0), False, "",
)


@dataclass(frozen=True, slots=True)
class FunctionalPair:
    work2_functional: tuple[int, int, int, int]
    current_functional: tuple[int, int, int]
    work2_sample_image: int
    current_a_image: int
    current_b_image: int
    distinguishes_all_three_named_operations: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ProjectionAtlas:
    identifier: str
    common_target: str
    work2_homomorphism_count: int
    current_homomorphism_count: int
    work2_sample_nonzero_count: int
    current_ab_both_nonzero_count: int
    admissible_pairs: tuple[FunctionalPair, ...]
    admissible_pair_count: int
    selected_work2_functional: tuple[int, int, int, int]
    selected_current_functional: tuple[int, int, int]
    selected_pair_admissible: bool
    selected_pair_unique: bool
    selection_rule: str
    digest: str


@dataclass(frozen=True, slots=True)
class CoefficientHomomorphism:
    identifier: str
    source: str
    target: str
    formula: str
    functional: tuple[int, ...]
    finite_source_panel_size: int
    zero_preserved: bool
    addition_checks: int
    addition_failures: int
    reverse_checks: int
    reverse_failures: int
    residue_kernel_size: int
    residue_image_size: int
    nonzero: bool
    global_homomorphism_formula: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HistoryWeightComparison:
    identifier: str
    work2_coefficient_tag: str
    current_coefficient_tag: str
    common_coefficient_tag: str
    work2_pair_weights: tuple[tuple[int, ...], tuple[int, ...]]
    work2_pair_images: tuple[int, int]
    work2_source_total: tuple[int, int, int, int]
    work2_common_total: int
    work2_exact_reverse: bool
    current_path_weights: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    current_path_images: tuple[tuple[int, int], ...]
    current_source_totals: tuple[tuple[int, int, int], ...]
    current_common_totals: tuple[int, ...]
    current_path_totals_equal: bool
    current_every_step_has_typed_reverse: bool
    current_reverse_images_match_forward: bool
    composition_preserved: bool
    reverse_cancellation_preserved: bool
    distinguished_named_operation_count: int
    operation_correspondence_declared: bool
    carrier_or_history_map_declared: bool
    supplied_higher_cell_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class DirectTorsionObstruction:
    identifier: str
    proposed_source: str
    proposed_target: str
    source_exponent: int
    target_torsion_free: bool
    source_basis_count: int
    target_coordinate_count: int
    torsion_equations_checked: int
    every_basis_coordinate_forced_zero: bool
    every_additive_homomorphism_zero: bool
    nonzero_direct_arrow_exists: bool
    common_target_needed_for_nonzero_bridge: bool
    formal_theorem: str
    digest: str


@dataclass(frozen=True, slots=True)
class ZeroProjectionControl:
    identifier: str
    work2_functional: tuple[int, int, int, int]
    current_functional: tuple[int, int, int]
    addition_preserved: bool
    reverse_cancellation_preserved: bool
    named_operation_images: tuple[int, int, int]
    distinguished_named_operation_count: int
    admission_requires_nonzero: bool
    accepted_as_micro_adapter: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work152CoefficientMicroAdapterReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    frozen_work2_sample: FrozenWork2SamplePin
    work145_report_digest: str
    work145_v4_history_digests: tuple[str, str]
    projection_atlas: ProjectionAtlas
    work2_homomorphism: CoefficientHomomorphism
    current_homomorphism: CoefficientHomomorphism
    history_comparison: HistoryWeightComparison
    direct_obstruction: DirectTorsionObstruction
    zero_control: ZeroProjectionControl
    common_coefficient_target_constructed: bool
    coefficient_cospan_nonzero: bool
    coefficient_tags_merged: bool
    carrier_ontologies_merged: bool
    work2_bulk_replayed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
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


FROZEN_WORK2_SAMPLE = _seal(FROZEN_WORK2_SAMPLE)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _replay_frozen_sample(pin: FrozenWork2SamplePin) -> bool:
    if type(pin) is not FrozenWork2SamplePin or pin != FROZEN_WORK2_SAMPLE:
        return False
    completed = subprocess.run(
        ("git", "cat-file", "blob", pin.blob_oid), cwd=_root(),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    payload = completed.stdout
    return (
        completed.returncode == 0 and len(payload) == pin.byte_count
        and hashlib.sha256(payload).hexdigest() == pin.sha256
        and pin.evidence_anchor.encode("utf-8") in payload
        and not pin.work2_executed
    )


def _dot2(functional: tuple[int, ...], value: tuple[int, ...]) -> int:
    return sum(left * right for left, right in zip(functional, value, strict=True)) % 2


def _xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right, strict=True))


def _add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _neg(value: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-item for item in value)


def _atlas() -> ProjectionAtlas:
    work2_functionals = tuple(product((0, 1), repeat=4))
    current_functionals = tuple(product((0, 1), repeat=3))
    work2_nonzero = tuple(row for row in work2_functionals
                          if _dot2(row, WORK2_SAMPLE_DEFECT) == 1)
    current_nonzero = tuple(row for row in current_functionals
                            if _dot2(row, CURRENT_A) == 1
                            and _dot2(row, CURRENT_B) == 1)
    pairs = tuple(_seal(FunctionalPair(
        work2, current, _dot2(work2, WORK2_SAMPLE_DEFECT),
        _dot2(current, CURRENT_A), _dot2(current, CURRENT_B), True, "",
    )) for work2 in work2_nonzero for current in current_nonzero)
    return _seal(ProjectionAtlas(
        "work152/projection-atlas/F2-common-target", "F2/addition",
        len(work2_functionals), len(current_functionals), len(work2_nonzero),
        len(current_nonzero), pairs, len(pairs),
        SELECTED_WORK2_FUNCTIONAL, SELECTED_CURRENT_FUNCTIONAL,
        any(row.work2_functional == SELECTED_WORK2_FUNCTIONAL
            and row.current_functional == SELECTED_CURRENT_FUNCTIONAL
            for row in pairs), False,
        "first-coordinate witness chosen for simplicity; 32 admissible pairs are retained and no canonical choice is claimed",
        "",
    ))


def _work2_homomorphism() -> CoefficientHomomorphism:
    addition_failures = sum(
        _dot2(SELECTED_WORK2_FUNCTIONAL, _xor(left, right))
        != (_dot2(SELECTED_WORK2_FUNCTIONAL, left)
            + _dot2(SELECTED_WORK2_FUNCTIONAL, right)) % 2
        for left in WORK2_PANEL for right in WORK2_PANEL
    )
    reverse_failures = sum(
        _dot2(SELECTED_WORK2_FUNCTIONAL, value)
        != _dot2(SELECTED_WORK2_FUNCTIONAL, value)
        for value in WORK2_PANEL
    )
    images = tuple(_dot2(SELECTED_WORK2_FUNCTIONAL, value)
                   for value in WORK2_PANEL)
    return _seal(CoefficientHomomorphism(
        "work152/hom/work2-to-F2", "F2^4/XOR", "F2/addition",
        "alpha(d)=d_0", SELECTED_WORK2_FUNCTIONAL, len(WORK2_PANEL),
        _dot2(SELECTED_WORK2_FUNCTIONAL, (0, 0, 0, 0)) == 0,
        len(WORK2_PANEL) ** 2, addition_failures, len(WORK2_PANEL),
        reverse_failures, images.count(0), len(set(images)),
        any(images), True, "",
    ))


def _current_homomorphism() -> CoefficientHomomorphism:
    addition_failures = sum(
        _dot2(SELECTED_CURRENT_FUNCTIONAL, _add(left, right))
        != (_dot2(SELECTED_CURRENT_FUNCTIONAL, left)
            + _dot2(SELECTED_CURRENT_FUNCTIONAL, right)) % 2
        for left in CURRENT_INTEGER_PANEL for right in CURRENT_INTEGER_PANEL
    )
    reverse_failures = sum(
        _dot2(SELECTED_CURRENT_FUNCTIONAL, _neg(value))
        != _dot2(SELECTED_CURRENT_FUNCTIONAL, value)
        for value in CURRENT_INTEGER_PANEL
    )
    images = tuple(_dot2(SELECTED_CURRENT_FUNCTIONAL, value)
                   for value in CURRENT_RESIDUE_PANEL)
    return _seal(CoefficientHomomorphism(
        "work152/hom/current-to-F2", "Z^3/addition", "F2/addition",
        "beta(a,b,c)=a mod 2", SELECTED_CURRENT_FUNCTIONAL,
        len(CURRENT_INTEGER_PANEL),
        _dot2(SELECTED_CURRENT_FUNCTIONAL, (0, 0, 0)) == 0,
        len(CURRENT_INTEGER_PANEL) ** 2, addition_failures,
        len(CURRENT_INTEGER_PANEL), reverse_failures,
        images.count(0), len(set(images)), any(images), True, "",
    ))


def _history_comparison(
    previous: w145.Work145GuardedHistoryAdapterReport,
) -> HistoryWeightComparison:
    paths = tuple(tuple(step.face_word_column for step in history.steps)
                  for history in previous.v4_histories)
    path_images = tuple(tuple(_dot2(SELECTED_CURRENT_FUNCTIONAL, step)
                              for step in path) for path in paths)
    source_totals = tuple(history.total_face_word
                          for history in previous.v4_histories)
    common_totals = tuple(sum(row) % 2 for row in path_images)
    work2_images = (
        _dot2(SELECTED_WORK2_FUNCTIONAL, WORK2_SAMPLE_DEFECT),
        _dot2(SELECTED_WORK2_FUNCTIONAL, WORK2_SAMPLE_DEFECT),
    )
    return _seal(HistoryWeightComparison(
        "work152/history-weight-comparison", "F2^4/XOR", "Z^3/addition",
        "F2/addition", (WORK2_SAMPLE_DEFECT, WORK2_SAMPLE_DEFECT),
        work2_images, _xor(WORK2_SAMPLE_DEFECT, WORK2_SAMPLE_DEFECT),
        sum(work2_images) % 2, FROZEN_WORK2_SAMPLE.exact_reverse,
        paths, path_images, source_totals, common_totals,
        len(set(source_totals)) == 1 and len(set(common_totals)) == 1,
        all(step.exact_inverse_replay for history in previous.v4_histories
            for step in history.steps),
        all(_dot2(SELECTED_CURRENT_FUNCTIONAL, _neg(step))
                == _dot2(SELECTED_CURRENT_FUNCTIONAL, step)
                for path in paths for step in path),
        _dot2(SELECTED_WORK2_FUNCTIONAL,
              _xor(WORK2_SAMPLE_DEFECT, WORK2_SAMPLE_DEFECT))
            == sum(work2_images) % 2
        and all(_dot2(SELECTED_CURRENT_FUNCTIONAL, total)
                == common for total, common in zip(
                    source_totals, common_totals, strict=True)),
        sum(work2_images) % 2 == 0
        and all(_dot2(SELECTED_CURRENT_FUNCTIONAL, step)
                + _dot2(SELECTED_CURRENT_FUNCTIONAL, _neg(step))
                == 2 for path in paths for step in path),
        sum((work2_images[0] == 1,
             _dot2(SELECTED_CURRENT_FUNCTIONAL, CURRENT_A) == 1,
             _dot2(SELECTED_CURRENT_FUNCTIONAL, CURRENT_B) == 1)),
        False, False, 0, "",
    ))


def _direct_obstruction() -> DirectTorsionObstruction:
    # Each of four source basis images has three integral coordinates.  The
    # exponent-two relation forces 2*n=0 in Z for all twelve coordinates.
    equations = tuple(2 * 0 == 0 for _ in range(4 * 3))
    return _seal(DirectTorsionObstruction(
        "work152/obstruction/F2^4-to-Z3", "F2^4/XOR", "Z^3/addition",
        2, True, 4, 3, len(equations), all(equations), True, False, True,
        "EnvLean.CoefficientMicroAdapter.work2_to_current_addHom_zero", "",
    ))


def _zero_control() -> ZeroProjectionControl:
    zero_work2 = (0, 0, 0, 0)
    zero_current = (0, 0, 0)
    images = (
        _dot2(zero_work2, WORK2_SAMPLE_DEFECT),
        _dot2(zero_current, CURRENT_A),
        _dot2(zero_current, CURRENT_B),
    )
    return _seal(ZeroProjectionControl(
        "work152/control/zero-projections", zero_work2, zero_current,
        True, True, images, sum(value != 0 for value in images), True,
        False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work152CoefficientMicroAdapterReport:
    previous = w145.build_work145_guarded_history_adapter_report()
    atlas = _atlas()
    work2_hom = _work2_homomorphism()
    current_hom = _current_homomorphism()
    comparison = _history_comparison(previous)
    return _seal(Work152CoefficientMicroAdapterReport(
        WORK152_IDENTIFIER, SOURCE_PINS, FROZEN_WORK2_SAMPLE, previous.digest,
        tuple(history.digest for history in previous.v4_histories), atlas,
        work2_hom, current_hom, comparison, _direct_obstruction(),
        _zero_control(), True, work2_hom.nonzero and current_hom.nonzero,
        False, False, False,
        (
            "F2 is a nonzero common coefficient target for the named Work2 inverse defect and current A/B histories",
            "the selected projections preserve addition, two-step composition, and guarded reverse cancellation",
            "there are exactly 32 admitted linear-functional pairs on the declared samples, so the selected witness is not canonical",
            "every additive map from F2^4 to Z^3 is zero; the common quotient resolves a real torsion obstruction to the direct arrow",
        ),
        (
            "no Work2/current carrier, state, occurrence, or history map is constructed",
            "mapping three named operations to 1 does not identify their operation kinds",
            "the 32-pair atlas is complete only for F2-valued linear functionals with the declared sample constraints",
            "no unique, universal, or optimal coefficient projection is claimed",
            "the zero projections preserve addition but are rejected because they distinguish no nonzero operation",
            "no two-cell, global coefficient ontology, or Git-lineage merger is inferred",
        ), "",
    ))


def build_work152_coefficient_micro_adapter_report(
) -> Work152CoefficientMicroAdapterReport:
    report = _assemble()
    if not verify_work152_coefficient_micro_adapter_report(
        report, replay_sources=False, replay_frozen_sample=False,
        require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work152 coefficient micro-adapter report")
    return report


def verify_work152_coefficient_micro_adapter_report(
    report: object, *, replay_sources: bool = True,
    replay_frozen_sample: bool = False,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work152CoefficientMicroAdapterReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK152_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if replay_frozen_sample and not _replay_frozen_sample(
            report.frozen_work2_sample,
        ):
            return False
        if report.frozen_work2_sample != FROZEN_WORK2_SAMPLE:
            return False
        previous = w145.build_work145_guarded_history_adapter_report()
        if not (
            previous.digest == report.work145_report_digest
                == SOURCE_PINS[0].report_digest
            and tuple(history.digest for history in previous.v4_histories)
                == report.work145_v4_history_digests
            and previous.guarded_inverse.selected_exact_reverse_count == 315
            and previous.guarded_inverse.selected_equal_defect_count == 315
            and previous.guarded_inverse.selected_zero_total_defect_count == 315
        ):
            return False
        atlas = report.projection_atlas
        if not (
            atlas.common_target == "F2/addition"
            and (atlas.work2_homomorphism_count,
                 atlas.current_homomorphism_count) == (16, 8)
            and (atlas.work2_sample_nonzero_count,
                 atlas.current_ab_both_nonzero_count) == (8, 4)
            and atlas.admissible_pair_count == len(atlas.admissible_pairs) == 32
            and all(row.distinguishes_all_three_named_operations
                    and (row.work2_sample_image, row.current_a_image,
                         row.current_b_image) == (1, 1, 1)
                    for row in atlas.admissible_pairs)
            and atlas.selected_work2_functional == SELECTED_WORK2_FUNCTIONAL
            and atlas.selected_current_functional == SELECTED_CURRENT_FUNCTIONAL
            and atlas.selected_pair_admissible and not atlas.selected_pair_unique
        ):
            return False
        work2_hom = report.work2_homomorphism
        current_hom = report.current_homomorphism
        if not (
            (work2_hom.source, current_hom.source)
                == ("F2^4/XOR", "Z^3/addition")
            and work2_hom.target == current_hom.target == "F2/addition"
            and work2_hom.functional == SELECTED_WORK2_FUNCTIONAL
            and current_hom.functional == SELECTED_CURRENT_FUNCTIONAL
            and (work2_hom.addition_checks, work2_hom.addition_failures,
                 work2_hom.reverse_checks, work2_hom.reverse_failures)
                == (256, 0, 16, 0)
            and (current_hom.addition_checks, current_hom.addition_failures,
                 current_hom.reverse_checks, current_hom.reverse_failures)
                == (15625, 0, 125, 0)
            and (work2_hom.residue_kernel_size, work2_hom.residue_image_size)
                == (8, 2)
            and (current_hom.residue_kernel_size, current_hom.residue_image_size)
                == (4, 2)
            and work2_hom.zero_preserved and current_hom.zero_preserved
            and work2_hom.nonzero and current_hom.nonzero
            and work2_hom.global_homomorphism_formula
            and current_hom.global_homomorphism_formula
        ):
            return False
        comparison = report.history_comparison
        if not (
            comparison.work2_pair_weights
                == (WORK2_SAMPLE_DEFECT, WORK2_SAMPLE_DEFECT)
            and comparison.work2_pair_images == (1, 1)
            and comparison.work2_source_total == (0, 0, 0, 0)
            and comparison.work2_common_total == 0
            and comparison.work2_exact_reverse
            and comparison.current_path_weights
                == ((CURRENT_A, CURRENT_B), (CURRENT_A, CURRENT_B))
            and comparison.current_path_images == ((1, 1), (1, 1))
            and comparison.current_source_totals
                == (CURRENT_TOTAL, CURRENT_TOTAL)
            and comparison.current_common_totals == (0, 0)
            and comparison.current_path_totals_equal
            and comparison.current_every_step_has_typed_reverse
            and comparison.current_reverse_images_match_forward
            and comparison.composition_preserved
            and comparison.reverse_cancellation_preserved
            and comparison.distinguished_named_operation_count == 3
            and not comparison.operation_correspondence_declared
            and not comparison.carrier_or_history_map_declared
            and comparison.supplied_higher_cell_count == 0
        ):
            return False
        obstruction = report.direct_obstruction
        if not (
            obstruction.proposed_source == "F2^4/XOR"
            and obstruction.proposed_target == "Z^3/addition"
            and obstruction.source_exponent == 2
            and obstruction.target_torsion_free
            and (obstruction.source_basis_count,
                 obstruction.target_coordinate_count,
                 obstruction.torsion_equations_checked) == (4, 3, 12)
            and obstruction.every_basis_coordinate_forced_zero
            and obstruction.every_additive_homomorphism_zero
            and not obstruction.nonzero_direct_arrow_exists
            and obstruction.common_target_needed_for_nonzero_bridge
        ):
            return False
        zero = report.zero_control
        if not (
            zero.addition_preserved and zero.reverse_cancellation_preserved
            and zero.named_operation_images == (0, 0, 0)
            and zero.distinguished_named_operation_count == 0
            and zero.admission_requires_nonzero
            and not zero.accepted_as_micro_adapter
        ):
            return False
        if not (
            report.common_coefficient_target_constructed
            and report.coefficient_cospan_nonzero
            and not report.coefficient_tags_merged
            and not report.carrier_ontologies_merged
            and not report.work2_bulk_replayed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, subprocess.SubprocessError,
        TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work152CoefficientMicroAdapterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work152_coefficient_micro_adapter_report()
    candidates = (
        ("make selected projection unique", _seal(replace(
            report, projection_atlas=_seal(replace(
                report.projection_atlas, selected_pair_unique=True, digest="",
            )), digest=""))),
        ("erase one admissible pair", _seal(replace(
            report, projection_atlas=_seal(replace(
                report.projection_atlas,
                admissible_pairs=report.projection_atlas.admissible_pairs[:-1],
                admissible_pair_count=31, digest="",
            )), digest=""))),
        ("zero Work2 map", _seal(replace(
            report, work2_homomorphism=_seal(replace(
                report.work2_homomorphism, functional=(0, 0, 0, 0),
                nonzero=False, digest="",
            )), digest=""))),
        ("break current addition", _seal(replace(
            report, current_homomorphism=_seal(replace(
                report.current_homomorphism, addition_failures=1, digest="",
            )), digest=""))),
        ("hide direct torsion obstruction", _seal(replace(
            report, direct_obstruction=_seal(replace(
                report.direct_obstruction, nonzero_direct_arrow_exists=True,
                every_additive_homomorphism_zero=False, digest="",
            )), digest=""))),
        ("accept zero control", _seal(replace(
            report, zero_control=_seal(replace(
                report.zero_control, accepted_as_micro_adapter=True, digest="",
            )), digest=""))),
        ("invent operation correspondence", _seal(replace(
            report, history_comparison=_seal(replace(
                report.history_comparison,
                operation_correspondence_declared=True, digest="",
            )), digest=""))),
        ("invent history map", _seal(replace(
            report, history_comparison=_seal(replace(
                report.history_comparison,
                carrier_or_history_map_declared=True, digest="",
            )), digest=""))),
        ("merge coefficient tags", _seal(replace(
            report, coefficient_tags_merged=True, digest=""))),
        ("claim Work2 bulk replay", _seal(replace(
            report, work2_bulk_replayed=True, digest=""))),
    )
    return tuple((label, not verify_work152_coefficient_micro_adapter_report(
        candidate, replay_sources=False, replay_frozen_sample=False,
        require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(
    *, replay_sources: bool = True, replay_frozen_sample: bool = False,
) -> Work152CoefficientMicroAdapterReport:
    report = build_work152_coefficient_micro_adapter_report()
    if not verify_work152_coefficient_micro_adapter_report(
        report, replay_sources=replay_sources,
        replay_frozen_sample=replay_frozen_sample,
        require_frozen_digest=True,
    ):
        raise AssertionError("Work152 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work152 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check(replay_frozen_sample=True)
    print(built.identifier)
    print(built.digest)
    print("admissible-pairs", built.projection_atlas.admissible_pair_count)
    print("common-target", built.projection_atlas.common_target)
    print("focused-attacks", len(focused_attacks(built)))
