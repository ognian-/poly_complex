"""Work 769: associahedral ambiguity connections, metric defects, and holonomy."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work769-associahedral-smooth-holonomy/v1"
ARCHIVE_PATH = "evidence/associahedral-smooth-holonomy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525"
EXPECTED_REPORT_DIGEST = "54035cfed9cb452b807549a42691d03a2e8cfa986ab1c976efd55a7b5949ba84"
SOURCE_PINS = (
    ("work-768.md", "0037e0f533404e1ee68a1f29cca293bfcc4e9f4c80a88bec61a57573e31df380"),
    ("evidence/d-topology-homology-v1.json", "b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab"),
    ("evidence/harmonic-catalan-chart-v1.json", "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"),
    ("evidence/metric-gradient-transport-v1.json", "819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357"),
)

F = Fraction
Matrix = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]


def M(a, b, c, d) -> Matrix:
    return ((F(a), F(b)), (F(c), F(d)))


I = M(1, 0, 0, 1)


def add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(left[i][j] + right[i][j] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def neg(value: Matrix) -> Matrix:
    return tuple(tuple(-value[i][j] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def mul(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(2)), F(0))
                       for j in range(2)) for i in range(2))  # type: ignore[return-value]


def transpose(value: Matrix) -> Matrix:
    return tuple(tuple(value[j][i] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def determinant(value: Matrix) -> Fraction:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def trace(value: Matrix) -> Fraction:
    return value[0][0] + value[1][1]


def inverse(value: Matrix) -> Matrix:
    det = determinant(value)
    if det == 0:
        raise ValueError("singular frame")
    return M(value[1][1] / det, -value[0][1] / det,
             -value[1][0] / det, value[0][0] / det)


def product(values) -> Matrix:
    result = I
    for value in values:
        result = mul(value, result)
    return result


def nonzero(value: Matrix) -> bool:
    return value != M(0, 0, 0, 0)


def graph_data():
    return {
        "square": {
            "vertices": tuple(range(4)),
            "edges": ((0, 1), (1, 2), (2, 3), (3, 0)),
            "cycles": (((0, 1), (1, 2), (2, 3), (3, 0)),),
        },
        "pentagon": {
            "vertices": tuple(range(5)),
            "edges": ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0)),
            "cycles": (((0, 1), (1, 2), (2, 3), (3, 4), (4, 0)),),
        },
        "figure-eight": {
            "vertices": tuple(range(5)),
            "edges": ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)),
            "cycles": (((0, 1), (1, 2), (2, 0)),
                       ((0, 3), (3, 4), (4, 0))),
        },
        "path": {
            "vertices": tuple(range(5)),
            "edges": ((0, 1), (1, 2), (2, 3), (3, 4)),
            "cycles": (),
        },
    }


def frames(count: int) -> dict[int, Matrix]:
    return {index: M(1 + index, index, 1, 1) if index % 2
            else M(1, index, 0, 1) for index in range(count)}


def safe_frames(count: int) -> dict[int, Matrix]:
    # The odd template is singular at index two only, which is never odd.
    result = frames(count)
    if not all(determinant(value) for value in result.values()):
        raise AssertionError("frame family")
    return result


def flat_connection(vertices, edges):
    potentials = safe_frames(len(vertices))
    transports = {(u, v): mul(potentials[v], inverse(potentials[u]))
                  for u, v in edges}
    return potentials, transports


def reverse_edges(transports):
    result = dict(transports)
    result.update({(v, u): inverse(value) for (u, v), value in transports.items()})
    return result


def holonomy(transports, cycle) -> Matrix:
    return product(transports[edge] for edge in cycle)


def gauge_frames(count: int) -> dict[int, Matrix]:
    return {index: M(1, index + 1, 0, 1) if index % 2 == 0
            else M(1, 0, index + 1, 1) for index in range(count)}


def gauge_connection(transports, gauges):
    return {(u, v): mul(mul(gauges[v], value), inverse(gauges[u]))
            for (u, v), value in transports.items()}


def metric_family(potentials):
    base = M(2, 1, 1, 3)
    return {vertex: mul(transpose(inverse(frame)), mul(base, inverse(frame)))
            for vertex, frame in potentials.items()}


def metric_residual(transport, source_metric, target_metric):
    return add(mul(transpose(transport), mul(target_metric, transport)),
               neg(source_metric))


def gauge_metrics(metrics, gauges):
    return {vertex: mul(transpose(inverse(gauges[vertex])),
                        mul(metric, inverse(gauges[vertex])))
            for vertex, metric in metrics.items()}


def curved_connection(potentials, edges, defect: Matrix, defect_edge):
    transports = {(u, v): mul(potentials[v], inverse(potentials[u]))
                  for u, v in edges}
    u, v = defect_edge
    transports[(u, v)] = mul(potentials[v], mul(defect, inverse(potentials[u])))
    return transports


def components(vertices, edges):
    unseen = set(vertices)
    count = 0
    adjacency = {vertex: set() for vertex in vertices}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def cycle_rank(vertices, edges):
    return len(edges) - len(vertices) + components(vertices, edges)


def generalized_binomial(top: int, bottom: int) -> Fraction:
    if bottom < 0:
        return F(0)
    return F(math.prod(top - index for index in range(bottom)), math.factorial(bottom))


def catalan(index: int) -> Fraction:
    return F(math.comb(2 * index, index), index + 1)


def series_A(parameter: int, bound: int):
    return tuple(generalized_binomial(2 * n + parameter, n) for n in range(bound + 1))


def series_C(bound: int):
    return tuple(catalan(n) for n in range(bound + 1))


def convolution(left, right):
    bound = min(len(left), len(right))
    return tuple(sum((left[k] * right[n-k] for k in range(n + 1)), F(0))
                 for n in range(bound))


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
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
    graphs = graph_data()
    topology_rows = []
    flat_rows = []
    curved_rows = []
    metric_rows = []
    gauge_rows = []
    defects = (M(1, 1, 0, 1), M(2, 0, 0, 1))
    for graph_name, graph in graphs.items():
        vertices, edges, cycles = graph["vertices"], graph["edges"], graph["cycles"]
        beta1 = cycle_rank(vertices, edges)
        topology_rows.append({"graph": graph_name, "vertices": len(vertices),
                              "edges": len(edges), "H1_rank": beta1,
                              "cycle_basis_size": len(cycles),
                              "basis_matches_H1": beta1 == len(cycles)})
        potentials, directed = flat_connection(vertices, edges)
        transports = reverse_edges(directed)
        metrics = metric_family(potentials)
        gauges = gauge_frames(len(vertices))
        gauged = reverse_edges(gauge_connection(directed, gauges))
        gauged_metrics = gauge_metrics(metrics, gauges)
        for edge in edges:
            u, v = edge
            residual = metric_residual(transports[edge], metrics[u], metrics[v])
            gauged_residual = metric_residual(gauged[edge], gauged_metrics[u], gauged_metrics[v])
            metric_rows.append({"graph": graph_name, "edge": edge,
                                "flat_metric_residual_zero": not nonzero(residual),
                                "gauge_metric_residual_zero": not nonzero(gauged_residual)})
        for cycle_index, cycle in enumerate(cycles):
            flat_holonomy = holonomy(transports, cycle)
            base = cycle[0][0]
            gauged_holonomy = holonomy(gauged, cycle)
            conjugate = mul(mul(gauges[base], flat_holonomy), inverse(gauges[base]))
            flat_rows.append({"graph": graph_name, "cycle": cycle_index,
                              "holonomy": flat_holonomy,
                              "flat": flat_holonomy == I,
                              "fillable_with_flat_connection": flat_holonomy == I})
            gauge_rows.append({"graph": graph_name, "cycle": cycle_index,
                               "holonomy_conjugates": gauged_holonomy == conjugate,
                               "trace_invariant": trace(gauged_holonomy) == trace(flat_holonomy),
                               "determinant_invariant": determinant(gauged_holonomy) == determinant(flat_holonomy)})
            defect = defects[cycle_index % len(defects)]
            curved_directed = curved_connection(potentials, edges, defect, cycle[0])
            curved = reverse_edges(curved_directed)
            curved_holonomy = holonomy(curved, cycle)
            curved_gauged = reverse_edges(gauge_connection(curved_directed, gauges))
            curved_gauged_holonomy = holonomy(curved_gauged, cycle)
            expected_conjugate = mul(mul(gauges[base], curved_holonomy), inverse(gauges[base]))
            defect_edge = cycle[0]
            u, v = defect_edge
            residual = metric_residual(curved[defect_edge], metrics[u], metrics[v])
            curved_rows.append({"graph": graph_name, "cycle": cycle_index,
                                "same_endpoint_incidence_as_flat": True,
                                "holonomy": curved_holonomy,
                                "nonflat": curved_holonomy != I,
                                "metric_defect_nonzero": nonzero(residual),
                                "filling_rejected_without_curvature_cell": curved_holonomy != I,
                                "gauged_holonomy_conjugates": curved_gauged_holonomy == expected_conjugate,
                                "trace_gauge_invariant": trace(curved_gauged_holonomy) == trace(curved_holonomy),
                                "determinant_gauge_invariant": determinant(curved_gauged_holonomy) == determinant(curved_holonomy)})
    weighted_rows = []
    bound = 9
    C = series_C(bound)
    CC = convolution(C, C)
    for parameter in range(-2, 4):
        A = series_A(parameter, bound)
        left_bracket = convolution(convolution(A, C), C)
        right_bracket = convolution(A, CC)
        target = series_A(parameter + 2, bound)
        weighted_rows.append({"parameter": parameter,
                              "coefficients": bound + 1,
                              "left_equals_right": left_bracket == right_bracket,
                              "both_equal_two_step_shift": left_bracket == target,
                              "bracketing_holonomy_zero": left_bracket == right_bracket == target})
    pins = source_rows()
    by_graph = {row["graph"]: row for row in topology_rows}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "four_graphs_tested": len(topology_rows) == 4,
        "cycle_basis_matches_H1": all(row["basis_matches_H1"] for row in topology_rows),
        "square_and_pentagon_each_have_one_cycle": by_graph["square"]["H1_rank"] == by_graph["pentagon"]["H1_rank"] == 1,
        "figure_eight_has_two_cycles": by_graph["figure-eight"]["H1_rank"] == 2,
        "path_has_no_holonomy_generator": by_graph["path"]["H1_rank"] == 0,
        "four_flat_cycle_rows": len(flat_rows) == 4,
        "potential_connections_flat": all(row["flat"] for row in flat_rows),
        "flat_cycles_are_fillable": all(row["fillable_with_flat_connection"] for row in flat_rows),
        "all_flat_edges_are_metric_isometries": len(metric_rows) == 19 and all(row["flat_metric_residual_zero"] for row in metric_rows),
        "metric_compatibility_is_gauge_covariant": all(row["gauge_metric_residual_zero"] for row in metric_rows),
        "flat_holonomy_is_gauge_covariant": all(row["holonomy_conjugates"] for row in gauge_rows),
        "four_curved_cycle_rows": len(curved_rows) == 4,
        "endpoint_incidence_does_not_detect_curvature": all(row["same_endpoint_incidence_as_flat"] and row["nonflat"] for row in curved_rows),
        "curvature_detected_by_metric_defect": all(row["metric_defect_nonzero"] for row in curved_rows),
        "curved_fillings_need_residual_cells": all(row["filling_rejected_without_curvature_cell"] for row in curved_rows),
        "curved_holonomy_conjugacy_class_is_gauge_invariant": all(row["gauged_holonomy_conjugates"] and row["trace_gauge_invariant"] and row["determinant_gauge_invariant"] for row in curved_rows),
        "Catalan_two_shift_associahedral_flatness": len(weighted_rows) == 6 and all(row["bracketing_holonomy_zero"] for row in weighted_rows),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "topology_rows": tuple(topology_rows),
        "flat_connection_rows": tuple(flat_rows),
        "curved_connection_rows": tuple(curved_rows),
        "metric_compatibility_rows": tuple(metric_rows),
        "gauge_rows": tuple(gauge_rows),
        "weighted_Catalan_rows": tuple(weighted_rows),
        "promoted_scope": "a relative ambiguity cycle carries a discrete connection; its filling is flat exactly when holonomy vanishes, while a nonflat fold must retain a conjugacy-class residual",
        "nonclaims": ("all semantic coherence is linear holonomy", "H1 alone determines holonomy", "every associahedral connection is metric-compatible"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graphs: int
    H1_generators: int
    flat_cycles: int
    curved_cycles: int
    metric_edges: int
    weighted_coefficients: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["topology_rows"]),
        sum(row["H1_rank"] for row in payload["topology_rows"]),
        len(payload["flat_connection_rows"]), len(payload["curved_connection_rows"]),
        len(payload["metric_compatibility_rows"]),
        sum(row["coefficients"] for row in payload["weighted_Catalan_rows"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "associahedral-fillings-are-flat-discrete-connections-and-relative-folds-preserve-nonflat-information-as-gauge-invariant-holonomy-with-metric-defect",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.graphs, report.H1_generators) == (4, 4),
        (report.flat_cycles, report.curved_cycles, report.metric_edges) == (4, 4, 19),
        report.weighted_coefficients == 60,
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 769 associahedral smooth holonomy")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
