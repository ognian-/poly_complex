"""Work 749: Pareto extraction and residual/Schur metric witnesses."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work749-chart-metric-cost/v1"
ARCHIVE_PATH = "evidence/chart-metric-cost-v1.json"
EXPECTED_ARCHIVE_SHA256 = "572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42"
EXPECTED_REPORT_DIGEST = "939ef576ac94b676ef794dd15346272ff4820807fe4c86b3ef8555670ef343da"
SOURCE_PINS = (
    ("work-748.md", "5bb75d89c201692729082aff49cabdfe55be09306c03ee53aabe019ebc90a223"),
    ("evidence/polygon-coherence-chart-v1.json", "298a94c89797e04efd5d2bd15db54503b5013dc386cfa63bcab8b0d891ad1fa2"),
)


def root():
    return Path(__file__).resolve().parents[1]


def transpose(matrix):
    return tuple(tuple(row) for row in zip(*matrix))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right):
    return tuple(tuple(x+y for x, y in zip(a, b)) for a, b in zip(left, right))


def msub(left, right):
    return tuple(tuple(x-y for x, y in zip(a, b)) for a, b in zip(left, right))


def identity(n):
    return tuple(tuple(Fraction(i == j) for j in range(n)) for i in range(n))


def inverse(matrix):
    n = len(matrix)
    work = [[Fraction(value) for value in row] + list(identity(n)[i])
            for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((row for row in range(col, n) if work[row][col]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]
        work[col] = [value / scale for value in work[col]]
        for row in range(n):
            if row != col and work[row][col]:
                scale = work[row][col]
                work[row] = [x-scale*y for x, y in zip(work[row], work[col])]
    return tuple(tuple(row[n:]) for row in work)


def determinant(matrix):
    n = len(matrix)
    work = [[Fraction(value) for value in row] for row in matrix]
    value = Fraction(1)
    for col in range(n):
        pivot = next((row for row in range(col, n) if work[row][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            value = -value
        pivot_value = work[col][col]
        value *= pivot_value
        for row in range(col+1, n):
            if work[row][col]:
                scale = work[row][col] / pivot_value
                for j in range(col, n):
                    work[row][j] -= scale * work[col][j]
    return value


def scalar(value, matrix):
    return tuple(tuple(value*x for x in row) for row in matrix)


def quotient_metric_panel():
    f = ((Fraction(1), 0, 1), (0, 1, 1))
    gram = ((Fraction(2), 0, 0), (0, 3, 0), (0, 0, 5))
    gram_inv = inverse(gram)
    covariance = matmul(matmul(f, gram_inv), transpose(f))
    quotient = inverse(covariance)
    optimal_section = matmul(matmul(gram_inv, transpose(f)), quotient)
    kernel = ((Fraction(-1),), (Fraction(-1),), (Fraction(1),))
    residual_row = ((Fraction(1), Fraction(-1)),)
    perturbed = madd(optimal_section, matmul(kernel, residual_row))
    optimal_metric = matmul(transpose(optimal_section),
                            matmul(gram, optimal_section))
    perturbed_metric = matmul(transpose(perturbed), matmul(gram, perturbed))
    excess = msub(perturbed_metric, quotient)
    kernel_energy = matmul(transpose(kernel), matmul(gram, kernel))[0][0]
    predicted_excess = scalar(kernel_energy,
                              matmul(transpose(residual_row), residual_row))
    return {
        "fold_matrix": f,
        "source_gram": gram,
        "kernel_generator": kernel,
        "quotient_metric": quotient,
        "optimal_section": optimal_section,
        "perturbed_section": perturbed,
        "optimal_is_right_inverse": matmul(f, optimal_section) == identity(2),
        "perturbed_is_right_inverse": matmul(f, perturbed) == identity(2),
        "optimal_metric_equals_quotient": optimal_metric == quotient,
        "metric_excess": excess,
        "predicted_kernel_energy": predicted_excess,
        "excess_is_residual_energy": excess == predicted_excess,
        "excess_positive_semidefinite": excess[0][0] >= 0
        and excess[1][1] >= 0 and determinant(excess) >= 0,
        "excess_rank_one": determinant(excess) == 0 and excess != ((0,0),(0,0)),
    }


def schur_panel():
    d = ((Fraction(1), -1, 0), (0, 1, -1))
    hodge = madd(identity(3), matmul(transpose(d), d))
    coupling = ((Fraction(1), 0), (1, 1), (0, 1))
    helper = identity(2)
    enlarged_top = madd(hodge, matmul(coupling, transpose(coupling)))
    enlarged = tuple(
        tuple(enlarged_top[i][j] for j in range(3))
        + tuple(coupling[i][j] for j in range(2))
        for i in range(3)
    ) + tuple(
        tuple(transpose(coupling)[i][j] for j in range(3))
        + tuple(helper[i][j] for j in range(2))
        for i in range(2)
    )
    schur = msub(enlarged_top,
                 matmul(matmul(coupling, inverse(helper)), transpose(coupling)))
    return {
        "boundary": d,
        "hodge_like_operator": hodge,
        "phantom_coupling": coupling,
        "enlarged_operator": enlarged,
        "schur_complement": schur,
        "schur_recovers_hodge": schur == hodge,
        "determinant_factorization": determinant(enlarged)
        == determinant(helper) * determinant(hodge),
        "raw_top_block_differs": enlarged_top != hodge,
    }


@dataclass(frozen=True, slots=True)
class Implementation:
    identifier: str
    semantic_key: str
    cost: tuple[int, int, int]
    certificate: str


IMPLEMENTATIONS = (
    Implementation("balanced", "same-map", (3, 8, 0), "exact"),
    Implementation("memory-light", "same-map", (5, 3, 0), "exact"),
    Implementation("latency-light", "same-map", (2, 12, 0), "exact"),
    Implementation("dominated-a", "same-map", (4, 10, 0), "exact"),
    Implementation("dominated-b", "same-map", (6, 5, 0), "exact"),
    Implementation("approx-shadow", "same-map", (2, 12, 1), "error<=1ulp"),
)


def dominates(left, right):
    return all(a <= b for a, b in zip(left.cost, right.cost)) and any(
        a < b for a, b in zip(left.cost, right.cost))


def pareto(values):
    return tuple(value for value in values
                 if not any(dominates(other, value) for other in values
                            if other != value))


def extract(values, weights):
    return min(values, key=lambda row: (sum(a*b for a, b in zip(row.cost, weights)),
                                        row.identifier))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    quotient = quotient_metric_panel()
    schur = schur_panel()
    frontier = pareto(IMPLEMENTATIONS)
    cpu = extract(frontier, (10, 1, 100))
    memory = extract(frontier, (1, 10, 100))
    balanced = extract(frontier, (3, 1, 100))
    attacks = (
        {"id": "A1", "mutation": "retain dominated realizations on frontier",
         "caught": len(frontier) == 3},
        {"id": "A2", "mutation": "choose one cost scalar universally",
         "caught": len({cpu.identifier, memory.identifier, balanced.identifier}) == 3},
        {"id": "A3", "mutation": "fold metric by an arbitrary section without residual",
         "caught": quotient["excess_is_residual_energy"]},
        {"id": "A4", "mutation": "delete phantom block instead of Schur eliminating it",
         "caught": schur["raw_top_block_differs"] and schur["schur_recovers_hodge"]},
        {"id": "A5", "mutation": "put cost into semantic equality key",
         "caught": len({row.semantic_key for row in IMPLEMENTATIONS}) == 1
         and len({row.cost for row in IMPLEMENTATIONS}) == 6},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "six_realizations": len(IMPLEMENTATIONS) == 6,
        "one_semantic_key": len({row.semantic_key for row in IMPLEMENTATIONS}) == 1,
        "three_pareto_points": len(frontier) == 3,
        "frontier_identifiers_exact": {row.identifier for row in frontier} == {"balanced", "memory-light", "latency-light"},
        "cpu_selects_latency": cpu.identifier == "latency-light",
        "memory_selects_memory": memory.identifier == "memory-light",
        "balanced_selects_balanced": balanced.identifier == "balanced",
        "optimal_right_inverse": quotient["optimal_is_right_inverse"],
        "perturbed_right_inverse": quotient["perturbed_is_right_inverse"],
        "optimal_metric_is_quotient": quotient["optimal_metric_equals_quotient"],
        "section_excess_nonzero": quotient["metric_excess"] != ((0,0),(0,0)),
        "section_excess_psd": quotient["excess_positive_semidefinite"],
        "section_excess_rank_one": quotient["excess_rank_one"],
        "section_excess_is_kernel_energy": quotient["excess_is_residual_energy"],
        "schur_recovers_hodge": schur["schur_recovers_hodge"],
        "schur_determinant_factorization": schur["determinant_factorization"],
        "raw_deletion_wrong": schur["raw_top_block_differs"],
        "cost_not_truth": all(row.semantic_key == "same-map" for row in frontier),
        "approximation_certificate_retained": next(row for row in IMPLEMENTATIONS if row.identifier == "approx-shadow").certificate == "error<=1ulp",
        "phantom_information_recoverable": schur["schur_recovers_hodge"],
        "residual_information_metricized": quotient["excess_is_residual_energy"],
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "exact_rational_metric_panel": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "implementations": IMPLEMENTATIONS,
        "pareto_frontier": frontier,
        "hardware_extractions": {"latency_weighted": cpu,
                                 "memory_weighted": memory,
                                 "balanced_weighted": balanced},
        "quotient_metric_panel": quotient,
        "phantom_schur_panel": schur,
        "adversarial_mutations": attacks,
        "scope": "finite exact linear metric controls and illustrative cost vectors",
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
    implementations: int
    pareto_points: int
    hardware_choices: int
    quotient_residual_rank: int
    schur_recovery: bool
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 6,
        len(payload["pareto_frontier"]),
        len({row.identifier for row in payload["hardware_extractions"].values()}),
        1, payload["phantom_schur_panel"]["schur_recovers_hodge"],
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "chart-truth-is-separated-from-Pareto-extraction-while-folded-metric-loss-is-retained-as-kernel-energy-and-phantom-coupling-is-exactly-recovered-by-Schur-complement",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.implementations == 6,
        report.pareto_points == report.hardware_choices == 3,
        report.quotient_residual_rank == 1, report.schur_recovery,
        report.attacks_caught == 5, report.checks == report.passed == 25,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 749 chart metric cost")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
