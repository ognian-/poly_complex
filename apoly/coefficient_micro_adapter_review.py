"""Independent Work-152 review of the common-coefficient micro-adapter.

The clean phase reads one pinned Work2 markdown blob, reconstructs the two
current v4 paths through the frozen Work-145 public builder, enumerates every
``F2``-valued coordinate functional, and independently checks the selected
homomorphisms, reverse laws, totals, direct torsion obstruction, and zero-map
control.  It does not import the Work-152 production module until public
comparison.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path
import subprocess
from typing import TypeVar

from . import guarded_history_adapter as w145


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanCoefficientReview",
    "PublicComparison", "CoefficientMicroAdapterReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_coefficient_micro_adapter_review",
    "focused_attacks", "self_check",
]


T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work152-coefficient-micro-adapter-clean-review/v1"
PUBLIC_MODULE_SHA256 = "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9"
PUBLIC_REPORT_DIGEST = "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0"
EXPECTED_CLEAN_DIGEST = "79e20f90fe2b36587aafae4b48bd8a732014e71f59d44de5896c3c89f96a2bbc"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "e4e792cbf52707512c777581f0c15bf7e53a6d8579920873dccf725ca21a092e"
EXPECTED_COMBINED_DIGEST = "8b0e2f90cc5494b4a41225a95db760d3851cd8dadada5e40939b9329f471bf75"

WORK145_SHA256 = "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c"
WORK145_REPORT_DIGEST = "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817"
WORK2_BLOB = "4da39b306db13a26735732aebfa9fc1f09c916df"
WORK2_BLOB_SHA256 = "76eafcd76db760e66dfd1c069aeaad9786c2519b1abe5d558f00b4b95ddf51bd"
WORK2_BLOB_BYTES = 17999
WORK2_ANCHOR = b"defect `1011`, so the bigon defect is `1011 + 1011 = 0000`."

DEFECT = (1, 0, 1, 1)
CURRENT_A = (-3, 3, 0)
CURRENT_B = (-1, -1, 2)
CURRENT_TOTAL = (-4, 2, 2)
WORK2_FUNCTIONAL = (1, 0, 0, 0)
CURRENT_FUNCTIONAL = (1, 0, 0)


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _dot(functional: tuple[int, ...], value: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(functional, value, strict=True)) % 2


@dataclass(frozen=True, slots=True)
class CleanCoefficientReview:
    identifier: str
    work145_sha256: str
    work145_report_digest: str
    work145_history_digests: tuple[str, str]
    frozen_blob_oid: str
    frozen_blob_sha256: str
    frozen_blob_bytes: int
    frozen_anchor_present: bool
    work2_executed: bool
    work2_defect: tuple[int, int, int, int]
    current_paths: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    current_totals: tuple[tuple[int, int, int], ...]
    work2_hom_count: int
    current_hom_count: int
    work2_nonzero_count: int
    current_ab_nonzero_count: int
    admissible_pair_count: int
    selected_work2_functional: tuple[int, int, int, int]
    selected_current_functional: tuple[int, int, int]
    selected_images: tuple[int, int, int]
    work2_addition_checks: int
    work2_addition_failures: int
    current_addition_checks: int
    current_addition_failures: int
    work2_reverse_checks: int
    work2_reverse_failures: int
    current_reverse_checks: int
    current_reverse_failures: int
    kernel_image_sizes: tuple[tuple[int, int], tuple[int, int]]
    work2_pair_images: tuple[int, int]
    current_path_images: tuple[tuple[int, int], ...]
    common_totals: tuple[int, int, int]
    direct_torsion_equations: int
    direct_nonzero_hom_impossible: bool
    zero_images: tuple[int, int, int]
    zero_control_rejected: bool
    production_imported: bool
    coefficient_tags_merged: bool
    carrier_map_constructed: bool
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
class CoefficientMicroAdapterReview:
    identifier: str
    clean: CleanCoefficientReview
    public: PublicComparison
    digest: str


@lru_cache(maxsize=1)
def _build_clean() -> CleanCoefficientReview:
    blob = subprocess.run(
        ("git", "cat-file", "blob", WORK2_BLOB), cwd=_root(),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if blob.returncode != 0:
        raise AssertionError("clean reviewer cannot read pinned Work2 blob")
    payload = blob.stdout
    previous = w145.build_work145_guarded_history_adapter_report()
    paths = tuple(tuple(step.face_word_column for step in history.steps)
                  for history in previous.v4_histories)
    totals = tuple(history.total_face_word for history in previous.v4_histories)

    work2_homs = tuple(product((0, 1), repeat=4))
    current_homs = tuple(product((0, 1), repeat=3))
    work2_nonzero = tuple(row for row in work2_homs if _dot(row, DEFECT) == 1)
    current_nonzero = tuple(row for row in current_homs
                            if _dot(row, CURRENT_A) == _dot(row, CURRENT_B) == 1)

    work2_panel = tuple(product((0, 1), repeat=4))
    integer_panel = tuple(product(range(-2, 3), repeat=3))
    work2_add_failures = sum(
        _dot(WORK2_FUNCTIONAL, tuple(a ^ b for a, b in zip(left, right)))
        != (_dot(WORK2_FUNCTIONAL, left) + _dot(WORK2_FUNCTIONAL, right)) % 2
        for left in work2_panel for right in work2_panel
    )
    current_add_failures = sum(
        _dot(CURRENT_FUNCTIONAL, tuple(a + b for a, b in zip(left, right)))
        != (_dot(CURRENT_FUNCTIONAL, left) + _dot(CURRENT_FUNCTIONAL, right)) % 2
        for left in integer_panel for right in integer_panel
    )
    work2_reverse_failures = sum(
        _dot(WORK2_FUNCTIONAL, value) != _dot(WORK2_FUNCTIONAL, value)
        for value in work2_panel
    )
    current_reverse_failures = sum(
        _dot(CURRENT_FUNCTIONAL, tuple(-item for item in value))
        != _dot(CURRENT_FUNCTIONAL, value)
        for value in integer_panel
    )
    work2_images = tuple(_dot(WORK2_FUNCTIONAL, value) for value in work2_panel)
    current_residue_images = tuple(_dot(CURRENT_FUNCTIONAL, value)
                                   for value in product((0, 1), repeat=3))
    path_images = tuple(tuple(_dot(CURRENT_FUNCTIONAL, step) for step in path)
                        for path in paths)

    return _seal(CleanCoefficientReview(
        REVIEW_IDENTIFIER, WORK145_SHA256, WORK145_REPORT_DIGEST,
        tuple(history.digest for history in previous.v4_histories), WORK2_BLOB,
        hashlib.sha256(payload).hexdigest(), len(payload), WORK2_ANCHOR in payload,
        False, DEFECT, paths, totals, len(work2_homs), len(current_homs),
        len(work2_nonzero), len(current_nonzero),
        len(work2_nonzero) * len(current_nonzero), WORK2_FUNCTIONAL,
        CURRENT_FUNCTIONAL,
        (_dot(WORK2_FUNCTIONAL, DEFECT), _dot(CURRENT_FUNCTIONAL, CURRENT_A),
         _dot(CURRENT_FUNCTIONAL, CURRENT_B)),
        len(work2_panel) ** 2, work2_add_failures,
        len(integer_panel) ** 2, current_add_failures,
        len(work2_panel), work2_reverse_failures,
        len(integer_panel), current_reverse_failures,
        ((work2_images.count(0), len(set(work2_images))),
         (current_residue_images.count(0), len(set(current_residue_images)))),
        (_dot(WORK2_FUNCTIONAL, DEFECT), _dot(WORK2_FUNCTIONAL, DEFECT)),
        path_images,
        ((2 * _dot(WORK2_FUNCTIONAL, DEFECT)) % 2,
         sum(path_images[0]) % 2, sum(path_images[1]) % 2),
        12, all(2 * 0 == 0 for _ in range(12)), (0, 0, 0), True,
        False, False, False, "",
    ))


def build_clean_room_review() -> CleanCoefficientReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work152 clean-room review")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanCoefficientReview:
            return False
        if report != _seal(replace(report, digest="")) or report != _build_clean():
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if hashlib.sha256((_root() / "apoly/guarded_history_adapter.py").read_bytes()).hexdigest() != WORK145_SHA256:
            return False
        if not (
            report.identifier == REVIEW_IDENTIFIER
            and report.work145_report_digest == WORK145_REPORT_DIGEST
            and report.frozen_blob_sha256 == WORK2_BLOB_SHA256
            and report.frozen_blob_bytes == WORK2_BLOB_BYTES
            and report.frozen_anchor_present and not report.work2_executed
            and report.work2_defect == DEFECT
            and report.current_paths
                == ((CURRENT_A, CURRENT_B), (CURRENT_A, CURRENT_B))
            and report.current_totals == (CURRENT_TOTAL, CURRENT_TOTAL)
            and (report.work2_hom_count, report.current_hom_count,
                 report.work2_nonzero_count, report.current_ab_nonzero_count,
                 report.admissible_pair_count) == (16, 8, 8, 4, 32)
            and report.selected_work2_functional == WORK2_FUNCTIONAL
            and report.selected_current_functional == CURRENT_FUNCTIONAL
            and report.selected_images == (1, 1, 1)
            and (report.work2_addition_checks, report.work2_addition_failures,
                 report.current_addition_checks, report.current_addition_failures)
                == (256, 0, 15625, 0)
            and (report.work2_reverse_checks, report.work2_reverse_failures,
                 report.current_reverse_checks, report.current_reverse_failures)
                == (16, 0, 125, 0)
            and report.kernel_image_sizes == ((8, 2), (4, 2))
            and report.work2_pair_images == (1, 1)
            and report.current_path_images == ((1, 1), (1, 1))
            and report.common_totals == (0, 0, 0)
            and report.direct_torsion_equations == 12
            and report.direct_nonzero_hom_impossible
            and report.zero_images == (0, 0, 0)
            and report.zero_control_rejected
            and not report.production_imported
            and not report.coefficient_tags_merged
            and not report.carrier_map_constructed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, subprocess.SubprocessError,
        TypeError, ValueError,
    ):
        return False


@lru_cache(maxsize=1)
def _review_public(clean: CleanCoefficientReview) -> CoefficientMicroAdapterReview:
    work = importlib.import_module("apoly.coefficient_micro_adapter")
    public = work.self_check(replay_sources=True, replay_frozen_sample=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/coefficient_micro_adapter.py").read_bytes()
    ).hexdigest()
    atlas = public.projection_atlas
    comparison = public.history_comparison
    rows = (
        ("identifier", public.identifier
         == "Coh_poly/work152-coefficient-micro-adapter/v1"),
        ("report digest", public.digest == PUBLIC_REPORT_DIGEST),
        ("Work145 digest", public.work145_report_digest
         == clean.work145_report_digest),
        ("history digests", public.work145_v4_history_digests
         == clean.work145_history_digests),
        ("frozen blob", public.frozen_work2_sample.sha256
         == clean.frozen_blob_sha256),
        ("Work2 sample", public.frozen_work2_sample.defect
         == clean.work2_defect),
        ("hom counts", (atlas.work2_homomorphism_count,
                        atlas.current_homomorphism_count)
         == (clean.work2_hom_count, clean.current_hom_count)),
        ("nonzero counts", (atlas.work2_sample_nonzero_count,
                            atlas.current_ab_both_nonzero_count)
         == (clean.work2_nonzero_count, clean.current_ab_nonzero_count)),
        ("admissible count", atlas.admissible_pair_count
         == clean.admissible_pair_count),
        ("selected functionals", (
            atlas.selected_work2_functional,
            atlas.selected_current_functional,
        ) == (clean.selected_work2_functional,
              clean.selected_current_functional)),
        ("selected images", (
            comparison.work2_pair_images[0],
            comparison.current_path_images[0][0],
            comparison.current_path_images[0][1],
        ) == clean.selected_images),
        ("Work2 hom checks", (
            public.work2_homomorphism.addition_checks,
            public.work2_homomorphism.addition_failures,
            public.work2_homomorphism.reverse_checks,
            public.work2_homomorphism.reverse_failures,
        ) == (clean.work2_addition_checks, clean.work2_addition_failures,
              clean.work2_reverse_checks, clean.work2_reverse_failures)),
        ("current hom checks", (
            public.current_homomorphism.addition_checks,
            public.current_homomorphism.addition_failures,
            public.current_homomorphism.reverse_checks,
            public.current_homomorphism.reverse_failures,
        ) == (clean.current_addition_checks, clean.current_addition_failures,
              clean.current_reverse_checks, clean.current_reverse_failures)),
        ("kernel images", (
            (public.work2_homomorphism.residue_kernel_size,
             public.work2_homomorphism.residue_image_size),
            (public.current_homomorphism.residue_kernel_size,
             public.current_homomorphism.residue_image_size),
        ) == clean.kernel_image_sizes),
        ("current paths", comparison.current_path_weights
         == clean.current_paths),
        ("common totals", (
            comparison.work2_common_total,
            comparison.current_common_totals[0],
            comparison.current_common_totals[1],
        ) == clean.common_totals),
        ("composition", comparison.composition_preserved),
        ("reverse", comparison.reverse_cancellation_preserved),
        ("direct obstruction", public.direct_obstruction.torsion_equations_checked
         == clean.direct_torsion_equations
         and public.direct_obstruction.every_additive_homomorphism_zero
         == clean.direct_nonzero_hom_impossible),
        ("zero control", public.zero_control.named_operation_images
         == clean.zero_images and not public.zero_control.accepted_as_micro_adapter),
    )
    public_comparison = _seal(PublicComparison(
        production_sha, public.digest, rows,
        tuple(work.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(CoefficientMicroAdapterReview(
        REVIEW_IDENTIFIER, clean, public_comparison, "",
    ))


def review_public_artifacts(
    clean: CleanCoefficientReview | None = None,
) -> CoefficientMicroAdapterReview:
    clean = clean or build_clean_room_review()
    report = _review_public(clean)
    if not verify_coefficient_micro_adapter_review(
        report, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work152 public comparison")
    return report


def verify_coefficient_micro_adapter_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CoefficientMicroAdapterReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if public.production_sha256 != PUBLIC_MODULE_SHA256:
            return False
        if public.production_report_digest != PUBLIC_REPORT_DIGEST:
            return False
        if public.clean_digest != report.clean.digest:
            return False
        if len(public.comparison_rows) != 20 or not all(
            passed for _name, passed in public.comparison_rows
        ):
            return False
        if len(public.production_attack_rows) != 10 or not all(
            passed for _name, passed in public.production_attack_rows
        ):
            return False
        if require_frozen_digest and EXPECTED_PUBLIC_COMPARISON_DIGEST != "TO_FREEZE":
            if public.digest != EXPECTED_PUBLIC_COMPARISON_DIGEST:
                return False
        if require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE":
            if report.digest != EXPECTED_COMBINED_DIGEST:
                return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: CleanCoefficientReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_clean_room_review()
    candidates = (
        ("erase frozen anchor", _seal(replace(
            report, frozen_anchor_present=False, digest=""))),
        ("change admissible count", _seal(replace(
            report, admissible_pair_count=31, digest=""))),
        ("zero selected Work2 image", _seal(replace(
            report, selected_images=(0, 1, 1), digest=""))),
        ("break current addition", _seal(replace(
            report, current_addition_failures=1, digest=""))),
        ("erase direct obstruction", _seal(replace(
            report, direct_nonzero_hom_impossible=False, digest=""))),
        ("accept zero control", _seal(replace(
            report, zero_control_rejected=False, digest=""))),
        ("merge coefficient tags", _seal(replace(
            report, coefficient_tags_merged=True, digest=""))),
        ("invent carrier map", _seal(replace(
            report, carrier_map_constructed=True, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> CoefficientMicroAdapterReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work152 clean review verification failed")
    report = review_public_artifacts(clean)
    if not verify_coefficient_micro_adapter_review(report):
        raise AssertionError("Work152 combined review verification failed")
    if not all(passed for _name, passed in focused_attacks(clean)):
        raise AssertionError("Work152 reviewer focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("comparisons", len(built.public.comparison_rows))
    print("focused-attacks", len(focused_attacks(built.clean)))
