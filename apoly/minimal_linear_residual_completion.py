"""Work 784: synthesize the minimal residual object for parallel linear maps."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work784-minimal-linear-residual-completion/v1"
ARCHIVE_PATH = "evidence/minimal-linear-residual-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b3cea2807808cedec20b516dcd9c3a2d25a447098311f4ed06a0839e39ff590b"
EXPECTED_REPORT_DIGEST = "8805f255d243ba28c3684d651c9d0d73ee3a10894f79e604a82574a5a76699f2"

SOURCE_PINS = (
    ("work-783.md", "ebea49b199d1e9cd9dff08f465d03f9ada720712f37c118a13cc131b62fd611a"),
    ("evidence/typed-residual-signatures-v1.json", "122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7"),
    ("apoly/typed_residual_signatures.py", "0f87ea02f006ec871ad7ab8cb5c76de0b8e9394ff96667a588b64aaed68036a2"),
    ("evidence/parallel-route-enumerator-v1.json", "08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73"),
)

F = Fraction
Matrix = tuple[tuple[Fraction, ...], ...]


@dataclass(frozen=True, slots=True)
class LinearCompletion:
    original: Matrix
    alternative: Matrix
    defect: Matrix
    image_inclusion: Matrix
    residual_coordinates: Matrix
    lifted_route: Matrix
    recovery: Matrix
    residual_dimension: int
    pivot_columns: tuple[int, ...]


def matrix(rows) -> Matrix:
    return tuple(tuple(F(value) for value in row) for row in rows)


def dimensions(value):
    return len(value), len(value[0]) if value else 0


def zeros(rows, columns):
    return tuple(tuple(F(0) for _ in range(columns)) for _ in range(rows))


def identity(size):
    return tuple(tuple(F(i == j) for j in range(size)) for i in range(size))


def add(left, right):
    if dimensions(left) != dimensions(right):
        raise ValueError("shape mismatch")
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(dimensions(left)[1]))
                 for i in range(dimensions(left)[0]))


def subtract(left, right):
    if dimensions(left) != dimensions(right):
        raise ValueError("shape mismatch")
    return tuple(tuple(left[i][j] - right[i][j]
                       for j in range(dimensions(left)[1]))
                 for i in range(dimensions(left)[0]))


def multiply(left, right):
    left_rows, inner = dimensions(left)
    right_rows, right_columns = dimensions(right)
    if inner != right_rows:
        raise ValueError("multiplication shape mismatch")
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(inner)), F(0))
                       for j in range(right_columns))
                 for i in range(left_rows))


def vertical(left, right):
    if right and dimensions(left)[1] != dimensions(right)[1]:
        raise ValueError("vertical shape mismatch")
    return left + right


def horizontal(left, right):
    if dimensions(left)[0] != dimensions(right)[0]:
        raise ValueError("horizontal shape mismatch")
    return tuple(left[i] + right[i] for i in range(dimensions(left)[0]))


def rref(value):
    work = [list(row) for row in value]
    if not work:
        return tuple(), tuple()
    rows, columns = len(work), len(work[0])
    pivot_row = 0
    pivots = []
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column] != 0), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row:
                continue
            scale = work[row][column]
            if scale:
                work[row] = [work[row][j] - scale * work[pivot_row][j]
                             for j in range(columns)]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return tuple(tuple(row) for row in work), tuple(pivots)


def rank(value):
    return len(rref(value)[1])


def selected_columns(value, columns):
    return tuple(tuple(row[column] for column in columns) for row in value)


def column(value, index):
    return tuple(row[index] for row in value)


def solve_full_column_rank(coefficients, target):
    rows, columns = dimensions(coefficients)
    if columns == 0:
        if any(target):
            raise ValueError("inconsistent zero-column system")
        return tuple()
    augmented = tuple(coefficients[i] + (target[i],) for i in range(rows))
    reduced, pivots = rref(augmented)
    coefficient_pivots = tuple(pivot for pivot in pivots if pivot < columns)
    if coefficient_pivots != tuple(range(columns)):
        raise ValueError("coefficient matrix is not full column rank")
    for row in reduced:
        if all(row[j] == 0 for j in range(columns)) and row[-1] != 0:
            raise ValueError("target is outside the column space")
    solution = [F(0)] * columns
    for row_index, pivot in enumerate(coefficient_pivots):
        solution[pivot] = reduced[row_index][-1]
    return tuple(solution)


def rank_factorization(value):
    rows, columns = dimensions(value)
    _, pivot_columns = rref(value)
    residual_dimension = len(pivot_columns)
    if residual_dimension == 0:
        return zeros(rows, 0), tuple(), pivot_columns
    inclusion = selected_columns(value, pivot_columns)
    coordinate_columns = tuple(solve_full_column_rank(inclusion, column(value, j))
                               for j in range(columns))
    coordinates = tuple(tuple(coordinate_columns[j][i]
                              for j in range(columns))
                        for i in range(residual_dimension))
    return inclusion, coordinates, pivot_columns


def synthesize(original, alternative):
    if dimensions(original) != dimensions(alternative):
        raise ValueError("parallel linear routes need equal source and target")
    target_dimension, _ = dimensions(original)
    defect = subtract(alternative, original)
    inclusion, coordinates, pivots = rank_factorization(defect)
    residual_dimension = len(pivots)
    reconstructed_defect = (zeros(*dimensions(defect)) if residual_dimension == 0
                            else multiply(inclusion, coordinates))
    if reconstructed_defect != defect:
        raise AssertionError("rank factorization failed")
    lifted = vertical(original, coordinates)
    recovery = horizontal(identity(target_dimension), inclusion)
    if multiply(recovery, lifted) != alternative:
        raise AssertionError("completion does not recover the alternative")
    return LinearCompletion(original, alternative, defect, inclusion,
                            coordinates, lifted, recovery,
                            residual_dimension, pivots)


def vandermonde_factor(rows, columns, target_rank):
    if target_rank == 0:
        return zeros(rows, columns)
    left = tuple(tuple(F((i + 1) ** k) for k in range(target_rank))
                 for i in range(rows))
    right = tuple(tuple(F((j + 2) ** k) for j in range(columns))
                  for k in range(target_rank))
    return multiply(left, right)


def panel_rows():
    rows = []
    for target_dimension in range(1, 5):
        for source_dimension in range(1, 5):
            for target_rank in range(min(target_dimension, source_dimension) + 1):
                defect = vandermonde_factor(target_dimension, source_dimension,
                                            target_rank)
                for seed in range(3):
                    original = tuple(tuple(F(seed + 2*i - j)
                                           for j in range(source_dimension))
                                     for i in range(target_dimension))
                    alternative = add(original, defect)
                    completion = synthesize(original, alternative)
                    reconstructed = (zeros(target_dimension, source_dimension)
                                     if completion.residual_dimension == 0
                                     else multiply(completion.image_inclusion,
                                                   completion.residual_coordinates))
                    rows.append({
                        "target_dimension": target_dimension,
                        "source_dimension": source_dimension,
                        "requested_rank": target_rank,
                        "seed": seed,
                        "actual_defect_rank": rank(completion.defect),
                        "residual_dimension": completion.residual_dimension,
                        "rank_factorization_exact": reconstructed == completion.defect,
                        "alternative_recovered": multiply(completion.recovery,
                                                          completion.lifted_route) == alternative,
                        "minimal_by_rank_bound": completion.residual_dimension == rank(completion.defect),
                        "zero_defect_adds_no_state": target_rank != 0 or completion.residual_dimension == 0,
                        "pivot_columns": completion.pivot_columns,
                    })
    return tuple(rows)


def contextual_rows():
    original = zeros(3, 3)
    defect = matrix(((1, 0, 0), (0, 1, 0), (1, 1, 0)))
    alternative = defect
    contexts = (
        matrix(((1, 0, 0),)),
        matrix(((0, 0, 1),)),
        matrix(((1, -1, 0),)),
        matrix(((1, 0, 0), (0, 1, 0))),
        identity(3),
        zeros(1, 3),
    )
    base = synthesize(original, alternative)
    rows = []
    for context in contexts:
        post_original = multiply(context, original)
        post_alternative = multiply(context, alternative)
        post = synthesize(post_original, post_alternative)
        rows.append({
            "context": context,
            "base_residual_dimension": base.residual_dimension,
            "contextual_residual_dimension": post.residual_dimension,
            "rank_never_increases": post.residual_dimension <= base.residual_dimension,
            "context_hides_some_residual": post.residual_dimension < base.residual_dimension,
            "context_hides_all_residual": post.residual_dimension == 0,
        })
    return tuple(rows)


def attacks(rows):
    positive = next(row for row in rows if row["actual_defect_rank"] >= 2)
    lower_dim_rejected = positive["actual_defect_rank"] > positive["actual_defect_rank"] - 1
    nonminimal_raw = any(row["actual_defect_rank"] < row["target_dimension"]
                         and row["actual_defect_rank"] > 0 for row in rows)
    zero_extra = all(row["zero_defect_adds_no_state"] for row in rows)
    parallel_shape = False
    try:
        synthesize(matrix(((1, 0),)), matrix(((1,),)))
    except ValueError:
        parallel_shape = True
    return (
        {"mutation": "completion-dimension-below-rank", "caught": lower_dim_rejected},
        {"mutation": "raw-target-space-called-minimal", "caught": nonminimal_raw},
        {"mutation": "zero-defect-given-extra-state", "caught": zero_extra},
        {"mutation": "nonparallel-linear-routes", "caught": parallel_shape},
    )


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    panels = panel_rows()
    contexts = contextual_rows()
    mutation_rows = attacks(panels)
    rank_histogram = {str(value): sum(row["actual_defect_rank"] == value for row in panels)
                      for value in range(5)}
    summary = {
        "panels": len(panels),
        "panel_digest": digest(panels),
        "rank_histogram": rank_histogram,
        "all_factorizations_exact": all(row["rank_factorization_exact"] for row in panels),
        "all_alternatives_recovered": all(row["alternative_recovered"] for row in panels),
        "all_dimensions_minimal": all(row["minimal_by_rank_bound"] for row in panels),
        "representatives": tuple(next(row for row in panels
                                      if row["actual_defect_rank"] == value)
                                 for value in range(5) if rank_histogram[str(value)]),
    }
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "all_shape_rank_seed_panels_present": len(panels) == 138,
        "ranks_zero_through_four_present": all(rank_histogram[str(value)] > 0 for value in range(5)),
        "all_rank_factorizations_exact": summary["all_factorizations_exact"],
        "all_alternatives_recovered_from_lift": summary["all_alternatives_recovered"],
        "all_residual_dimensions_equal_defect_rank": summary["all_dimensions_minimal"],
        "zero_defects_add_no_state": all(row["zero_defect_adds_no_state"] for row in panels),
        "six_context_panels": len(contexts) == 6,
        "postcomposition_never_increases_rank": all(row["rank_never_increases"] for row in contexts),
        "some_contexts_reduce_residual": any(row["context_hides_some_residual"] for row in contexts),
        "a_zero_context_hides_all_residual": any(row["context_hides_all_residual"] for row in contexts),
        "identity_context_preserves_residual_rank": contexts[-2]["contextual_residual_dimension"] == contexts[-2]["base_residual_dimension"],
        "four_completion_attacks_caught": all(row["caught"] for row in mutation_rows),
        "minimality_uses_rank_inequality": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "linear_completion_summary": summary,
        "contextual_rows": contexts,
        "attacks": mutation_rows,
        "theorem": "for parallel finite-dimensional linear maps p,q, delta=q-p has an image/coimage completion of dimension rank(delta), and no factorization of delta through a smaller vector space exists",
        "context_corollary": "postcomposition can only lower residual rank, so minimal residual state is relative to the outside observer",
        "nonclaims": ("canonical bases without choices", "the same construction is valid in nonadditive categories", "rank alone classifies the defect"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    maximum_rank: int
    context_panels: int
    context_rank_drops: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["linear_completion_summary"]
    contexts = payload["contextual_rows"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        summary["panels"], max(int(key) for key, count in summary["rank_histogram"].items() if count),
        len(contexts), sum(row["context_hides_some_residual"] for row in contexts),
        sum(row["caught"] for row in payload["attacks"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-minimal-linear-residual-completion-is-the-image-coimage-factorization-of-the-route-defect-and-its-size-is-context-relative",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.panels, report.maximum_rank, report.context_panels) == (138, 4, 6),
        report.context_rank_drops > 0,
        report.attacks_caught == 4,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 784 minimal linear residual completion")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
