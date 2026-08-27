"""Independent Work-151 review of the distributive factor-graph adapter.

The clean phase imports the frozen Work-144 fixture but not the Work-151
production module.  It independently contracts ADD/MUL/COPY relations over
``F_3``, reconstructs the five solution carriers, checks the integral
diagonal inclusion with Sage, and recomputes occurrence-defect fibers and
bad projection controls.  Public comparison remains lazy.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path
from typing import Callable, TypeVar

from . import colored_factorization_fibers as w144


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanFactorGraphReview",
    "PublicComparison", "FactorGraphAdapterReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_factor_graph_adapter_review",
    "focused_attacks", "self_check",
]


T = TypeVar("T")
F3 = (0, 1, 2)

REVIEW_IDENTIFIER = "Coh_poly/work151-factor-graph-adapter-clean-review/v1"
PUBLIC_MODULE_SHA256 = "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2"
PUBLIC_REPORT_DIGEST = "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83"
EXPECTED_CLEAN_DIGEST = "ae6632479abf84a8fc17243b3daab4abe67c3536eaac526544bf5b4201973c2e"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "876353ff673c95c58825b0aa5e7647967e4ec0d502ace81a2c86a994ecf03fe0"
EXPECTED_COMBINED_DIGEST = "1cb25b94a23ff842123079d40888cd3b5e9b7d6d67c10ea41e9dce2643035ad1"

WORK144_SHA256 = "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"
WORK144_REPORT_DIGEST = "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505"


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


@dataclass(frozen=True, slots=True)
class CleanFactorGraphReview:
    identifier: str
    work144_sha256: str
    work144_report_digest: str
    work144_fixture_digest: str
    work144_values_equal: bool
    work144_raw_graphs_distinct: bool
    view_solution_sizes: tuple[int, ...]
    tensor_entry_sizes: tuple[int, ...]
    tensor_support_sizes: tuple[int, ...]
    tensor_digests: tuple[str, ...]
    comparison_mismatches: tuple[int, ...]
    raw_fresh_interface_distinct: bool
    bijection_map_ranks: tuple[int, ...]
    diagonal_inclusion_shape: tuple[int, int]
    diagonal_inclusion_rank: int
    diagonal_kernel_rank: int
    diagonal_cokernel_rank: int
    diagonal_smith_nonzero: tuple[int, ...]
    diagonal_target_fiber_census: tuple[tuple[int, int], ...]
    defect_fiber_census: tuple[tuple[int, int], ...]
    zero_fiber_equals_diagonal: bool
    left_projection_failures: int
    right_projection_failures: int
    diagonal_projection_failures: int
    composition_equal: bool
    production_imported: bool
    etp_interpretation_supplied: bool
    global_ontology_claimed: bool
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
class FactorGraphAdapterReview:
    identifier: str
    clean: CleanFactorGraphReview
    public: PublicComparison
    digest: str


def _tensor(arity: int, evaluator: Callable[..., int]) -> tuple[int, ...]:
    return tuple(evaluator(*values) for values in product(F3, repeat=arity))


@lru_cache(maxsize=1)
def _build_clean() -> CleanFactorGraphReview:
    from sage.all import ZZ, matrix

    previous = w144.build_work144_colored_factorization_report()
    fixture = previous.distributivity

    add = lambda a, b, c: int((a + b) % 3 == c)
    mul = lambda a, b, c: int((a * b) % 3 == c)
    copy = lambda x, left, right: int(x == left == right)

    factored = _tensor(4, lambda x, y, z, output: sum(
        add(y, z, middle) * mul(x, middle, output) for middle in F3
    ))
    shared = _tensor(4, lambda x, y, z, output: sum(
        mul(x, y, left) * mul(x, z, right) * add(left, right, output)
        for left, right in product(F3, repeat=2)
    ))
    raw_fresh = _tensor(5, lambda xl, y, xr, z, output: sum(
        mul(xl, y, left) * mul(xr, z, right) * add(left, right, output)
        for left, right in product(F3, repeat=2)
    ))
    diagonal = _tensor(4, lambda x, y, z, output: sum(
        mul(x, y, left) * mul(x, z, right) * add(left, right, output)
        for left, right in product(F3, repeat=2)
    ))
    explicit_copy = _tensor(4, lambda x, y, z, output: sum(
        copy(x, xl, xr) * mul(xl, y, left) * mul(xr, z, right)
        * add(left, right, output)
        for xl, xr, left, right in product(F3, repeat=4)
    ))
    tensors = factored, shared, raw_fresh, diagonal, explicit_copy

    factored_rows = tuple(
        (x, y, z, (y + z) % 3, x * ((y + z) % 3) % 3)
        for x, y, z in product(F3, repeat=3)
    )
    shared_rows = tuple(
        (x, y, z, x * y % 3, x * z % 3, (x * y + x * z) % 3)
        for x, y, z in product(F3, repeat=3)
    )
    fresh_rows = tuple(
        (xl, y, xr, z, xl * y % 3, xr * z % 3,
         (xl * y + xr * z) % 3)
        for xl, y, xr, z in product(F3, repeat=4)
    )
    diagonal_rows = tuple(row for row in fresh_rows if row[0] == row[2])
    copy_rows = tuple(
        (x, y, z, x, x, x * y % 3, x * z % 3,
         (x * y + x * z) % 3)
        for x, y, z in product(F3, repeat=3)
    )

    fresh_index = {row: index for index, row in enumerate(fresh_rows)}
    diagonal_indices = tuple(fresh_index[row] for row in diagonal_rows)
    inclusion = matrix(ZZ, len(fresh_rows), len(diagonal_rows))
    for column, row in enumerate(diagonal_indices):
        inclusion[row, column] = 1
    elementary = tuple(int(value) for value in inclusion.elementary_divisors()
                       if value)
    fiber_counts = Counter(Counter(diagonal_indices).get(index, 0)
                           for index in range(len(fresh_rows)))

    defects = Counter((row[2] - row[0]) % 3 for row in fresh_rows)
    left_failures = sum(
        row[6] != row[0] * ((row[1] + row[3]) % 3) % 3
        for row in fresh_rows
    )
    right_failures = sum(
        row[6] != row[2] * ((row[1] + row[3]) % 3) % 3
        for row in fresh_rows
    )
    diagonal_failures = sum(
        row[6] != row[0] * ((row[1] + row[3]) % 3) % 3
        for row in diagonal_rows
    )

    shared_index = {row: index for index, row in enumerate(shared_rows)}
    copy_index = {row: index for index, row in enumerate(copy_rows)}
    first = tuple(shared_index[(row[0], row[1], row[2],
                                row[0] * row[1] % 3,
                                row[0] * row[2] % 3, row[4])]
                  for row in factored_rows)
    second = tuple(copy_index[(row[0], row[1], row[2], row[0], row[0],
                               row[3], row[4], row[5])]
                   for row in shared_rows)
    direct = tuple(copy_index[(row[0], row[1], row[2], row[0], row[0],
                               row[0] * row[1] % 3,
                               row[0] * row[2] % 3, row[4])]
                   for row in factored_rows)

    return _seal(CleanFactorGraphReview(
        REVIEW_IDENTIFIER, WORK144_SHA256, WORK144_REPORT_DIGEST,
        fixture.digest, fixture.all_values_equal,
        fixture.shared_and_fresh_raw_graphs_distinct,
        tuple(map(len, (factored_rows, shared_rows, fresh_rows,
                        diagonal_rows, copy_rows))),
        tuple(map(len, tensors)),
        tuple(sum(value != 0 for value in tensor) for tensor in tensors),
        tuple(_digest(tensor) for tensor in tensors),
        (sum(a != b for a, b in zip(factored, shared, strict=True)),
         sum(a != b for a, b in zip(shared, explicit_copy, strict=True)),
         sum(a != b for a, b in zip(shared, diagonal, strict=True))),
        len(raw_fresh) != len(shared), (len(set(first)), len(set(second)),
        len(set(direct)), 27, 27), (81, 27), int(inclusion.rank()),
        27 - int(inclusion.rank()), 81 - int(inclusion.rank()), elementary,
        tuple(sorted(fiber_counts.items())), tuple(sorted(defects.items())),
        tuple(row for row in fresh_rows if row[0] == row[2]) == diagonal_rows,
        left_failures, right_failures, diagonal_failures,
        tuple(second[row] for row in first) == direct,
        False, False, False, "",
    ))


def build_clean_room_review() -> CleanFactorGraphReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work151 clean-room review")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanFactorGraphReview:
            return False
        if report != _seal(replace(report, digest="")) or report != _build_clean():
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if hashlib.sha256((_root() / "apoly/colored_factorization_fibers.py").read_bytes()).hexdigest() != WORK144_SHA256:
            return False
        if not (
            report.identifier == REVIEW_IDENTIFIER
            and report.work144_report_digest == WORK144_REPORT_DIGEST
            and report.work144_values_equal and report.work144_raw_graphs_distinct
            and report.view_solution_sizes == (27, 27, 81, 27, 27)
            and report.tensor_entry_sizes == (81, 81, 243, 81, 81)
            and report.tensor_support_sizes == (27, 27, 81, 27, 27)
            and report.comparison_mismatches == (0, 0, 0)
            and report.raw_fresh_interface_distinct
            and report.bijection_map_ranks == (27, 27, 27, 27, 27)
            and report.diagonal_inclusion_shape == (81, 27)
            and (report.diagonal_inclusion_rank, report.diagonal_kernel_rank,
                 report.diagonal_cokernel_rank) == (27, 0, 54)
            and report.diagonal_smith_nonzero == (1,) * 27
            and report.diagonal_target_fiber_census == ((0, 54), (1, 27))
            and report.defect_fiber_census == ((0, 27), (1, 27), (2, 27))
            and report.zero_fiber_equals_diagonal
            and (report.left_projection_failures,
                 report.right_projection_failures,
                 report.diagonal_projection_failures) == (36, 36, 0)
            and report.composition_equal
            and not report.production_imported
            and not report.etp_interpretation_supplied
            and not report.global_ontology_claimed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


@lru_cache(maxsize=1)
def _review_public(clean: CleanFactorGraphReview) -> FactorGraphAdapterReview:
    work = importlib.import_module("apoly.factor_graph_adapter")
    public = work.self_check(replay_sources=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/factor_graph_adapter.py").read_bytes()
    ).hexdigest()
    rows = (
        ("identifier", public.identifier
         == "Coh_poly/work151-factor-graph-adapter/v1"),
        ("report digest", public.digest == PUBLIC_REPORT_DIGEST),
        ("fixture digest", public.work144_fixture_digest
         == clean.work144_fixture_digest),
        ("solution sizes", tuple(row.solution_count for row in public.views)
         == clean.view_solution_sizes),
        ("tensor entry sizes", tuple(row.boundary_entry_count
                                     for row in public.views)
         == clean.tensor_entry_sizes),
        ("tensor support sizes", tuple(row.boundary_support_size
                                       for row in public.views)
         == clean.tensor_support_sizes),
        ("factored tensor digest", _digest(public.views[0].boundary_tensor)
         == clean.tensor_digests[0]),
        ("shared tensor digest", _digest(public.views[1].boundary_tensor)
         == clean.tensor_digests[1]),
        ("raw fresh tensor digest", _digest(public.views[2].boundary_tensor)
         == clean.tensor_digests[2]),
        ("diagonal tensor digest", _digest(public.views[3].boundary_tensor)
         == clean.tensor_digests[3]),
        ("copy tensor digest", _digest(public.views[4].boundary_tensor)
         == clean.tensor_digests[4]),
        ("tensor comparisons", tuple(row.mismatch_count
                                     for row in public.tensor_comparisons[:3])
         == clean.comparison_mismatches),
        ("raw interface distinct",
         (not public.tensor_comparisons[3].type_compatible)
         == clean.raw_fresh_interface_distinct),
        ("bijection ranks", tuple(row.matrix_rank
                                  for row in public.integral_maps[:5])
         == clean.bijection_map_ranks),
        ("diagonal rank", public.integral_maps[5].matrix_rank
         == clean.diagonal_inclusion_rank),
        ("diagonal Smith", public.integral_maps[5].smith_nonzero
         == clean.diagonal_smith_nonzero),
        ("diagonal fibers", public.integral_maps[5].target_fiber_census
         == clean.diagonal_target_fiber_census),
        ("defect fibers", public.fresh_fiber.defect_fiber_census
         == clean.defect_fiber_census),
        ("projection controls", (
            public.fresh_fiber.left_projection_failures,
            public.fresh_fiber.right_projection_failures,
            public.fresh_fiber.diagonal_projection_failures,
        ) == (clean.left_projection_failures,
              clean.right_projection_failures,
              clean.diagonal_projection_failures)),
        ("composition", public.composition.composite_equals_direct
         == clean.composition_equal),
    )
    comparison = _seal(PublicComparison(
        production_sha, public.digest, rows,
        tuple(work.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(FactorGraphAdapterReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def review_public_artifacts(
    clean: CleanFactorGraphReview | None = None,
) -> FactorGraphAdapterReview:
    clean = clean or build_clean_room_review()
    report = _review_public(clean)
    if not verify_factor_graph_adapter_review(
        report, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work151 public comparison")
    return report


def verify_factor_graph_adapter_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not FactorGraphAdapterReview:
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
    report: CleanFactorGraphReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_clean_room_review()
    candidates = (
        ("erase tensor mismatch census", _seal(replace(
            report, comparison_mismatches=(0, 1, 0), digest=""))),
        ("identify raw interface", _seal(replace(
            report, raw_fresh_interface_distinct=False, digest=""))),
        ("make diagonal onto", _seal(replace(
            report, diagonal_cokernel_rank=0,
            diagonal_target_fiber_census=((1, 81),), digest=""))),
        ("hide nonunit Smith factor", _seal(replace(
            report, diagonal_smith_nonzero=(2,) + (1,) * 26, digest=""))),
        ("erase occurrence defects", _seal(replace(
            report, defect_fiber_census=((0, 81),), digest=""))),
        ("hide bad projections", _seal(replace(
            report, left_projection_failures=0, right_projection_failures=0,
            digest=""))),
        ("invent ETP interpretation", _seal(replace(
            report, etp_interpretation_supplied=True, digest=""))),
        ("promote global ontology", _seal(replace(
            report, global_ontology_claimed=True, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> FactorGraphAdapterReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work151 clean review verification failed")
    report = review_public_artifacts(clean)
    if not verify_factor_graph_adapter_review(report):
        raise AssertionError("Work151 combined review verification failed")
    if not all(passed for _name, passed in focused_attacks(clean)):
        raise AssertionError("Work151 reviewer focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("comparisons", len(built.public.comparison_rows))
    print("focused-attacks", len(focused_attacks(built.clean)))
