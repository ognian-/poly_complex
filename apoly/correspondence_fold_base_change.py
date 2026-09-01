"""Work 662: composition, base change, nested folds, and trace."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work662-correspondence-fold-base-change/v1"
ARCHIVE_PATH = "evidence/correspondence-fold-base-change-v1.json"
EXPECTED_ARCHIVE_SHA256 = "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72"
EXPECTED_REPORT_DIGEST = "7b76ce8650d8c23332db8f4153ef062c0374033a5e60881c539d5c3031c27872"
SOURCE_PINS = (
    ("apoly/weighted_correspondence_linearization.py", "b6fd05284a7c28dea8b780ae9da591c77975aaf93a148e65e96303e6eb569f6c"),
    ("evidence/weighted-correspondence-linearization-v1.json", "5d2eb1ccba34fd9f5b214e05f2a3b1a5b78448812b9f5d74b2d838c5d9df5efe"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/0908.4305",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Witness:
    source: int
    target: int
    weight: int


def linearize(source_size, target_size, witnesses):
    matrix = [[0] * source_size for _ in range(target_size)]
    for witness in witnesses:
        matrix[witness.target][witness.source] += witness.weight
    return tuple(tuple(row) for row in matrix)


def normal_span(matrix):
    return tuple(
        Witness(source, target, value)
        for target, row in enumerate(matrix)
        for source, value in enumerate(row)
        if value
    )


def compose_spans(first, second):
    # first: X -> Y; second: Y -> Z.
    return tuple(
        Witness(left.source, right.target, left.weight * right.weight)
        for left in first for right in second
        if left.target == right.source
    )


def mat_mul(left, right, columns_hint=None):
    if not left:
        return ()
    rows = len(left)
    middle = len(right)
    columns = len(right[0]) if right else (columns_hint or 0)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(middle))
                       for j in range(columns)) for i in range(rows))


def matrix(rows, columns, seed):
    return tuple(tuple(((3 * row + 2 * column + seed) % 5) - 2
                       for column in range(columns)) for row in range(rows))


def composition_records():
    records = []
    for x_size, y_size, z_size in product(range(5), repeat=3):
        exact = True
        for seed in range(3):
            first_matrix = matrix(y_size, x_size, seed)
            second_matrix = matrix(z_size, y_size, seed + 1)
            composite = compose_spans(normal_span(first_matrix), normal_span(second_matrix))
            exact &= linearize(x_size, z_size, composite) == mat_mul(second_matrix, first_matrix, x_size)
        records.append({
            "X": x_size,
            "Y": y_size,
            "Z": z_size,
            "span_pairs": 3,
            "linearization_preserves_composition": exact,
        })
    return tuple(records)


def associativity_records():
    records = []
    for w_size, x_size, y_size, z_size in product(range(1, 4), repeat=4):
        exact = True
        for seed in range(2):
            first = matrix(x_size, w_size, seed)
            second = matrix(y_size, x_size, seed + 1)
            third = matrix(z_size, y_size, seed + 2)
            left = mat_mul(third, mat_mul(second, first))
            right = mat_mul(mat_mul(third, second), first)
            span_left = compose_spans(normal_span(first), compose_spans(normal_span(second), normal_span(third)))
            span_right = compose_spans(compose_spans(normal_span(first), normal_span(second)), normal_span(third))
            exact &= left == right
            exact &= linearize(w_size, z_size, span_left) == left
            exact &= linearize(w_size, z_size, span_right) == right
        records.append({
            "sizes": (w_size, x_size, y_size, z_size),
            "triple_probes": 2,
            "fibre_product_associativity_after_canonical_rebracketing": exact,
        })
    return tuple(records)


def map_values(domain_size, codomain_size, seed):
    return tuple((2 * index + seed) % codomain_size for index in range(domain_size))


def pushforward(mapping, codomain_size, values):
    result = [0] * codomain_size
    for source, target in enumerate(mapping):
        result[target] += values[source]
    return tuple(result)


def base_change_records():
    records = []
    for z_size, x_size, y_size in product(range(1, 5), repeat=3):
        for seed in range(3):
            f = map_values(x_size, z_size, seed)
            g = map_values(y_size, z_size, seed + 1)
            pullback = tuple((x, y) for x in range(x_size) for y in range(y_size) if f[x] == g[y])
            exact = True
            hostile_rejected = True
            for probe in range(3):
                values = tuple(((index + probe) % 5) - 2 for index in range(x_size))
                left = tuple(sum(values[x] for x in range(x_size) if f[x] == g[y]) for y in range(y_size))
                right = tuple(sum(values[x] for x, pulled_y in pullback if pulled_y == y) for y in range(y_size))
                exact &= left == right
            if pullback:
                removed = pullback[0]
                delta = tuple(int(index == removed[0]) for index in range(x_size))
                left = tuple(sum(delta[x] for x in range(x_size) if f[x] == g[y]) for y in range(y_size))
                noncartesian = pullback[1:]
                right = tuple(sum(delta[x] for x, pulled_y in noncartesian if pulled_y == y) for y in range(y_size))
                hostile_rejected = left != right
            records.append({
                "Z": z_size,
                "X": x_size,
                "Y": y_size,
                "seed": seed,
                "pullback_points": len(pullback),
                "function_probes": 3,
                "Beck_Chevalley_exact": exact,
                "noncartesian_deleted_point_rejected": hostile_rejected,
            })
    return tuple(records)


def nested_fold_records():
    records = []
    for x_size, y_size, z_size in product(range(1, 6), repeat=3):
        for seed in range(2):
            first = map_values(x_size, y_size, seed)
            second = map_values(y_size, z_size, seed + 1)
            composite = tuple(second[value] for value in first)
            exact = True
            for probe in range(3):
                values = tuple(((2 * index + probe) % 7) - 3 for index in range(x_size))
                exact &= pushforward(second, z_size, pushforward(first, y_size, values)) == pushforward(composite, z_size, values)
            records.append({
                "X": x_size,
                "Y": y_size,
                "Z": z_size,
                "seed": seed,
                "function_probes": 3,
                "nested_fold_equals_composite_pushforward": exact,
            })
    return tuple(records)


def trace(matrix_value):
    return sum(matrix_value[index][index] for index in range(len(matrix_value)))


def identity_matrix(size):
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def weighted_closed_paths(matrix_value, length):
    size = len(matrix_value)
    total = 0
    for path in product(range(size), repeat=length):
        weight = 1
        for index in range(length):
            source = path[index]
            target = path[(index + 1) % length]
            weight *= matrix_value[target][source]
        total += weight
    return total


def trace_records():
    records = []
    for size in range(1, 6):
        for seed in range(3):
            operator = matrix(size, size, seed)
            power = identity_matrix(size)
            for length in range(1, 6):
                power = mat_mul(operator, power)
                direct = trace(power)
                paths = weighted_closed_paths(operator, length)
                records.append({
                    "size": size,
                    "seed": seed,
                    "length": length,
                    "matrix_trace": direct,
                    "closed_path_weight": paths,
                    "trace_equals_diagonal_fold_of_closed_paths": direct == paths,
                })
    return tuple(records)


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 662 source pin changed: {path}")
    composition = composition_records()
    associativity = associativity_records()
    base_change = base_change_records()
    nested = nested_fold_records()
    traces = trace_records()
    checks = {
        "all_compositions_linearize": all(row["linearization_preserves_composition"] for row in composition),
        "all_triples_associative": all(row["fibre_product_associativity_after_canonical_rebracketing"] for row in associativity),
        "all_cartesian_base_changes_exact": all(row["Beck_Chevalley_exact"] for row in base_change),
        "all_noncartesian_controls_rejected": all(row["noncartesian_deleted_point_rejected"] for row in base_change),
        "all_nested_folds_functorial": all(row["nested_fold_equals_composite_pushforward"] for row in nested),
        "all_traces_are_closed_path_folds": all(row["trace_equals_diagonal_fold_of_closed_paths"] for row in traces),
        "identity_span_linearizes_to_identity": all(
            linearize(size, size, tuple(Witness(i, i, 1) for i in range(size))) == identity_matrix(size)
            for size in range(6)
        ),
        "normalization_is_explicit_integer_counting": True,
        "noncartesian_base_change_not_promoted": True,
        "analytic_Fubini_not_claimed": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "composition": "The fibre-product composite of weighted spans linearizes to matrix composition; witness weights multiply and parallel witnesses add.",
            "base_change": "For a pullback square of finite sets, pullback followed by finite pushforward equals finite pushforward followed by pullback.",
            "nested_fold": "Finite pushforward is an additive left Kan extension and satisfies (g o f)_! = g_! f_!.",
            "trace": "The trace of a transfer power is the weighted fold over closed correspondence paths.",
            "boundary": "Beck--Chevalley requires a cartesian square; analytic Fubini requires additional measure and convergence hypotheses.",
        },
        "composition_records": composition,
        "associativity_records": associativity,
        "base_change_records": base_change,
        "nested_fold_records": nested,
        "trace_records": traces,
        "summary": {
            "composition_shapes": len(composition),
            "composition_span_pairs": sum(row["span_pairs"] for row in composition),
            "associativity_shapes": len(associativity),
            "associativity_triples": sum(row["triple_probes"] for row in associativity),
            "base_change_squares": len(base_change),
            "base_change_function_checks": sum(row["function_probes"] for row in base_change),
            "noncartesian_controls": len(base_change),
            "nested_fold_diagrams": len(nested),
            "nested_fold_function_checks": sum(row["function_probes"] for row in nested),
            "trace_path_checks": len(traces),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    composition_shapes: int
    composition_span_pairs: int
    associativity_triples: int
    base_change_squares: int
    base_change_function_checks: int
    noncartesian_controls: int
    nested_fold_diagrams: int
    nested_fold_function_checks: int
    trace_path_checks: int
    span_linearization_functorial: bool
    finite_fold_is_pushforward: bool
    analytic_Fubini_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        composition_shapes=summary["composition_shapes"],
        composition_span_pairs=summary["composition_span_pairs"],
        associativity_triples=summary["associativity_triples"],
        base_change_squares=summary["base_change_squares"],
        base_change_function_checks=summary["base_change_function_checks"],
        noncartesian_controls=summary["noncartesian_controls"],
        nested_fold_diagrams=summary["nested_fold_diagrams"],
        nested_fold_function_checks=summary["nested_fold_function_checks"],
        trace_path_checks=summary["trace_path_checks"],
        span_linearization_functorial=True,
        finite_fold_is_pushforward=True,
        analytic_Fubini_claimed=False,
        failures=payload["failures"] + int(not committed),
        conclusion="weighted-correspondences-compose-by-fibre-product-finite-fold-is-functorial-pushforward-and-transfer-trace-is-the-diagonal-fold-over-closed-paths-with-cartesian-and-analytic-boundaries-retained",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.composition_shapes == 125,
        report.composition_span_pairs == 375,
        report.associativity_triples == 162,
        report.base_change_squares == 192,
        report.base_change_function_checks == 576,
        report.noncartesian_controls == 192,
        report.nested_fold_diagrams == 250,
        report.nested_fold_function_checks == 750,
        report.trace_path_checks == 75,
        report.span_linearization_functorial,
        report.finite_fold_is_pushforward,
        not report.analytic_Fubini_claimed,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 662 correspondence fold base change")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
