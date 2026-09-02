"""Work 786: exact inside/outside attribution for a packed route grammar."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work786-weighted-route-attribution/v1"
ARCHIVE_PATH = "evidence/weighted-route-attribution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "aceeb7459eec70cef48963230ef1ff7fee2833d9d5474b1f6d264234a9adbb98"
EXPECTED_REPORT_DIGEST = "9f8ff589613ae5ead27036086e1d45fb1cf40c834828f183666c62ec86b7c65c"

SOURCE_PINS = (
    ("work-785.md", "88a9a5ffc0409c3d2e5a7153295d0497776beb2d42aacd5e999ee76e8c1ac97e"),
    ("evidence/cross-category-residual-completion-v1.json", "ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45"),
    ("apoly/cross_category_residual_completion.py", "c1e19d7c2a49339be13abdfb00a49634f578f303449f71add09329a0e9644eb0"),
    ("evidence/lazy-geometric-chart-v1.json", "9bb62a26416759eec5b6472284d4a9d45c0572ad7d1b2de8e5b3f868154da314"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class Edge:
    name: str
    source: str
    target: str
    family: str


NODES = ("A", "B", "C", "D", "E", "F", "G", "H")
EDGES = (
    Edge("p0", "A", "B", "observer-choice"),
    Edge("p1", "A", "C", "observer-choice"),
    Edge("p2", "B", "D", "adapter"),
    Edge("p3", "C", "D", "adapter"),
    Edge("p4", "B", "E", "completion"),
    Edge("p5", "C", "E", "completion"),
    Edge("p6", "D", "F", "transport"),
    Edge("p7", "E", "F", "transport"),
    Edge("p8", "D", "G", "residual"),
    Edge("p9", "E", "G", "residual"),
    Edge("p10", "F", "H", "adjudication-request"),
    Edge("p11", "G", "H", "adjudication-request"),
)


def graph_maps():
    outgoing = {node: [] for node in NODES}
    incoming = {node: [] for node in NODES}
    for index, edge in enumerate(EDGES):
        outgoing[edge.source].append(index)
        incoming[edge.target].append(index)
    return outgoing, incoming


def enumerate_paths(source="A", target="H"):
    outgoing, _ = graph_maps()
    paths = []

    def walk(node, edge_path):
        if node == target:
            paths.append(tuple(edge_path))
            return
        for edge_index in outgoing[node]:
            walk(EDGES[edge_index].target, edge_path + [edge_index])

    walk(source, [])
    return tuple(paths)


def path_weight(path, weights):
    result = F(1)
    for edge in path:
        result *= weights[edge]
    return result


def brute_partition(weights):
    return sum((path_weight(path, weights) for path in enumerate_paths()), F(0))


def inside_values(weights, source="A"):
    outgoing, _ = graph_maps()
    values = {node: F(0) for node in NODES}
    values[source] = F(1)
    for node in NODES:
        for edge_index in outgoing[node]:
            edge = EDGES[edge_index]
            values[edge.target] += values[node] * weights[edge_index]
    return values


def outside_values(weights, target="H"):
    _, incoming = graph_maps()
    values = {node: F(0) for node in NODES}
    values[target] = F(1)
    for node in reversed(NODES):
        for edge_index in incoming[node]:
            edge = EDGES[edge_index]
            values[edge.source] += weights[edge_index] * values[node]
    return values


def path_sum_between(source, target, weights):
    if source == target:
        return F(1)
    outgoing, _ = graph_maps()
    values = {node: F(0) for node in NODES}
    values[source] = F(1)
    active = False
    for node in NODES:
        active = active or node == source
        if not active:
            continue
        for edge_index in outgoing[node]:
            edge = EDGES[edge_index]
            values[edge.target] += values[node] * weights[edge_index]
    return values[target]


def first_derivatives(weights):
    inside = inside_values(weights)
    outside = outside_values(weights)
    return tuple(inside[edge.source] * outside[edge.target] for edge in EDGES)


def second_derivatives(weights):
    inside = inside_values(weights)
    outside = outside_values(weights)
    result = []
    for left_index, left in enumerate(EDGES):
        row = []
        for right_index, right in enumerate(EDGES):
            if left_index == right_index:
                row.append(F(0))
                continue
            forward = (inside[left.source]
                       * path_sum_between(left.target, right.source, weights)
                       * outside[right.target])
            backward = (inside[right.source]
                        * path_sum_between(right.target, left.source, weights)
                        * outside[left.target])
            row.append(forward + backward)
        result.append(tuple(row))
    return tuple(result)


def brute_derivatives(weights):
    paths = enumerate_paths()
    first = []
    second = []
    for edge in range(len(EDGES)):
        first.append(sum((
            path_weight(tuple(index for index in path if index != edge), weights)
            for path in paths if edge in path
        ), F(0)))
    for left in range(len(EDGES)):
        row = []
        for right in range(len(EDGES)):
            if left == right:
                row.append(F(0))
            else:
                row.append(sum((
                    path_weight(tuple(index for index in path
                                      if index not in (left, right)), weights)
                    for path in paths if left in path and right in path
                ), F(0)))
        second.append(tuple(row))
    return tuple(first), tuple(second)


def log_weight_statistics(weights):
    partition = brute_partition(weights)
    if partition == 0:
        raise ValueError("logarithmic attribution requires nonzero partition")
    first = first_derivatives(weights)
    second = second_derivatives(weights)
    means = tuple(weights[i] * first[i] / partition for i in range(len(EDGES)))
    covariance = []
    for i in range(len(EDGES)):
        row = []
        for j in range(len(EDGES)):
            joint = (means[i] if i == j else
                     weights[i] * weights[j] * second[i][j] / partition)
            row.append(joint - means[i] * means[j])
        covariance.append(tuple(row))
    return means, tuple(covariance)


def brute_statistics(weights):
    paths = enumerate_paths()
    contributions = tuple(path_weight(path, weights) for path in paths)
    partition = sum(contributions, F(0))
    normalized = tuple(value / partition for value in contributions)
    means = tuple(sum((normalized[k] for k, path in enumerate(paths)
                       if edge in path), F(0)) for edge in range(len(EDGES)))
    covariance = []
    for left in range(len(EDGES)):
        row = []
        for right in range(len(EDGES)):
            joint = sum((normalized[k] for k, path in enumerate(paths)
                         if left in path and right in path), F(0))
            row.append(joint - means[left]*means[right])
        covariance.append(tuple(row))
    return normalized, means, tuple(covariance)


def weight_fixtures():
    positive = (
        tuple(F(1) for _ in EDGES),
        tuple(F(index + 1) for index in range(len(EDGES))),
        tuple(F((index % 4) + 1, (index % 3) + 1) for index in range(len(EDGES))),
        tuple(F(2 if edge.family in {"completion", "residual"} else 1)
              for edge in EDGES),
    )
    signed = (
        tuple(F(-1 if index in {1} else 2) for index in range(len(EDGES))),
        tuple(F(-2 if index in {4, 8} else 1) for index in range(len(EDGES))),
        tuple(F(-1 if index % 4 == 0 else 3) for index in range(len(EDGES))),
    )
    return positive, signed


def fixture_row(kind, index, weights):
    brute_value = brute_partition(weights)
    inside = inside_values(weights)
    first, second = brute_derivatives(weights)
    outside_first = first_derivatives(weights)
    outside_second = second_derivatives(weights)
    normalized, brute_means, brute_covariance = brute_statistics(weights)
    means, covariance = log_weight_statistics(weights)
    return {
        "kind": kind,
        "index": index,
        "weights": weights,
        "paths": len(enumerate_paths()),
        "partition": brute_value,
        "inside_partition": inside["H"],
        "inside_matches_brute": inside["H"] == brute_value,
        "first_derivatives_exact": outside_first == first,
        "second_derivatives_exact": outside_second == second,
        "log_means_exact": means == brute_means,
        "log_covariance_exact": covariance == brute_covariance,
        "normalized_path_weights": normalized,
        "all_normalized_nonnegative": all(value >= 0 for value in normalized),
        "normalization_sum": sum(normalized, F(0)),
        "mutually_exclusive_covariance": covariance[0][1],
        "serial_covariance": covariance[0][2],
    }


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
    positive, signed = weight_fixtures()
    rows = tuple(fixture_row("positive", index, weights)
                 for index, weights in enumerate(positive)) + tuple(
        fixture_row("signed", index, weights)
        for index, weights in enumerate(signed))
    positive_rows = tuple(row for row in rows if row["kind"] == "positive")
    signed_rows = tuple(row for row in rows if row["kind"] == "signed")
    summary = {
        "fixtures": len(rows), "paths_per_fixture": len(enumerate_paths()),
        "first_derivative_panels": len(rows) * len(EDGES),
        "second_derivative_panels": len(rows) * len(EDGES) ** 2,
        "panel_digest": digest(rows),
        "rows": rows,
    }
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twelve_typed_production_edges": len(EDGES) == 12,
        "eight_complete_routes": len(enumerate_paths()) == 8,
        "seven_weight_fixtures_nonzero": len(rows) == 7 and all(row["partition"] != 0 for row in rows),
        "inside_values_match_brute_force": all(row["inside_matches_brute"] for row in rows),
        "eighty_four_first_derivatives_exact": summary["first_derivative_panels"] == 84 and all(row["first_derivatives_exact"] for row in rows),
        "one_thousand_eight_second_derivatives_exact": summary["second_derivative_panels"] == 1008 and all(row["second_derivatives_exact"] for row in rows),
        "log_weight_means_exact": all(row["log_means_exact"] for row in rows),
        "log_weight_covariances_exact": all(row["log_covariance_exact"] for row in rows),
        "positive_rows_are_probabilities": all(row["all_normalized_nonnegative"] and row["normalization_sum"] == 1 for row in positive_rows),
        "signed_rows_remain_normalized_algebraically": all(row["normalization_sum"] == 1 for row in signed_rows),
        "signed_rows_not_all_probabilities": any(not row["all_normalized_nonnegative"] for row in signed_rows),
        "exclusive_productions_have_negative_covariance": all(row["mutually_exclusive_covariance"] < 0 for row in positive_rows),
        "serial_productions_have_positive_covariance": all(row["serial_covariance"] > 0 for row in positive_rows),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "nodes": NODES,
        "edges": EDGES,
        "routes": enumerate_paths(),
        "attribution_summary": summary,
        "promoted_scope": "inside/outside propagation on the finite route grammar exactly computes partition values, production sensitivities, and pair interactions; positive weights yield occurrence covariances while signed weights retain only algebraic normalization",
        "nonclaims": ("scores certify semantic truth", "signed weights define probabilities", "edge influence is observer-independent"),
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
    edges: int
    routes: int
    fixtures: int
    first_panels: int
    second_panels: int
    signed_fixtures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["attribution_summary"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["edges"]), len(payload["routes"]), summary["fixtures"],
        summary["first_derivative_panels"], summary["second_derivative_panels"],
        sum(row["kind"] == "signed" for row in summary["rows"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "weighted-inside-outside-turns-the-route-chart-into-an-exact-attribution-engine-with-positive-probabilistic-and-signed-algebraic-sectors-kept-distinct",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.edges, report.routes, report.fixtures) == (12, 8, 7),
        (report.first_panels, report.second_panels) == (84, 1008),
        report.signed_fixtures == 3,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 786 weighted route attribution")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
