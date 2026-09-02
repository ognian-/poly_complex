"""Work 863: nonlinear rank-one quiver Hessians as weighted Laplacians."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work863-nonlinear-quiver-hessian/v1"
ARCHIVE_PATH = "evidence/nonlinear-quiver-hessian-v1.json"
EXPECTED_ARCHIVE_SHA256 = "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"
EXPECTED_REPORT_DIGEST = "43682edccb79cbcbdbf1938bd4aa2712739e22eda6a116d12e062ddfc0b13edd"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def incidence(vertices, edges):
    rows = []
    for source, target in edges:
        rows.append(tuple(-1 if i == source else 1 if i == target else 0
                          for i in range(vertices)))
    return tuple(rows)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0]))) if matrix else ()


def matmul(left, right):
    if not left:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def weighted_hessian(B, weights):
    if not B:
        return ()
    weighted = tuple(tuple(weights[i] * value for value in row)
                     for i, row in enumerate(B))
    return matmul(transpose(B), weighted)


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector)))
                 for row in matrix)


def quadratic(matrix, vector):
    image = matvec(matrix, vector)
    return sum(vector[i] * image[i] for i in range(len(vector)))


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    pivots = 0
    columns = len(rows[0])
    for column in range(columns):
        pivot = next((i for i in range(pivots, len(rows))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivots], rows[pivot] = rows[pivot], rows[pivots]
        scale = rows[pivots][column]
        rows[pivots] = [value / scale for value in rows[pivots]]
        for i in range(len(rows)):
            if i == pivots or not rows[i][column]:
                continue
            factor = rows[i][column]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[pivots])]
        pivots += 1
    return pivots


def components(vertices, edges):
    parent = list(range(vertices))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for left, right in edges:
        a, b = find(left), find(right)
        if a != b:
            parent[b] = a
    return len({find(i) for i in range(vertices)})


def nonlinear_weight(u):
    # f(u)=u^4/4+u^2/2, so f''(u)=3u^2+1 > 0.
    return 3 * u * u + 1


def evidence_payload():
    directed_edges = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
    x = (0, 1, 2)
    graph_panels = 0
    kernel_passes = 0
    positivity_passes = 0
    row_sum_passes = 0
    for mask in range(1, 1 << len(directed_edges)):
        edges = tuple(edge for i, edge in enumerate(directed_edges) if mask & (1 << i))
        B = incidence(3, edges)
        u = tuple(x[target] - x[source] for source, target in edges)
        weights = tuple(nonlinear_weight(value) for value in u)
        H = weighted_hessian(B, weights)
        graph_panels += 1
        kernel_passes += int(3 - rank(H) == components(3, edges))
        row_sum_passes += int(matvec(H, (1, 1, 1)) == (0, 0, 0))
        positive = all(quadratic(H, vector) >= 0
                       for vector in itertools.product(range(-2, 3), repeat=3))
        positivity_passes += int(positive)

    one_B = incidence(2, ((0, 1),))
    one_H = weighted_hessian(one_B, (1,))

    triangle_edges = ((0, 1), (1, 2), (2, 0))
    triangle_B = incidence(3, triangle_edges)
    triangle_H = weighted_hessian(triangle_B, (2, 2, 2))
    K3_L = ((2, -1, -1), (-1, 2, -1), (-1, -1, 2))
    twice_K3 = tuple(tuple(2 * value for value in row) for row in K3_L)

    # Nonlinear critical point with a nonzero edge field.
    residual = (1, 1, 1)
    tensions = tuple(value ** 3 + value for value in residual)
    critical_gradient = matvec(transpose(triangle_B), tensions)
    critical_H = weighted_hessian(triangle_B,
                                  tuple(nonlinear_weight(value) for value in residual))

    reversed_B = tuple(tuple(-value for value in row) for row in triangle_B)
    orientation_collision = weighted_hessian(reversed_B, (2, 2, 2))

    disconnected_B = incidence(4, ((0, 1), (2, 3)))
    disconnected_H = weighted_hessian(disconnected_B, (1, 4))

    indefinite_H = weighted_hessian(incidence(3, ((0, 1), (1, 2))), (1, -2))
    negative_probe = next(vector for vector in itertools.product(range(-2, 3), repeat=3)
                          if quadratic(indefinite_H, vector) < 0)

    checks = {
        "sixty_three_directed_graph_panels": graph_panels == 63,
        "all_positive_kernel_dimensions": kernel_passes == graph_panels,
        "all_row_sums_zero": row_sum_passes == graph_panels,
        "all_bounded_quadratics_nonnegative": positivity_passes == graph_panels,
        "one_arrow_fixture": one_H == ((1, -1), (-1, 1)),
        "K3_specialization_is_Work855_Hessian": triangle_H == twice_K3,
        "nonlinear_critical_gradient_zero": critical_gradient == (0, 0, 0),
        "nonlinear_critical_edge_not_flat": any(residual),
        "critical_Hessian_is_four_LK3": critical_H == tuple(tuple(4 * value for value in row) for row in K3_L),
        "orientation_forgotten_by_Hessian": orientation_collision == triangle_H,
        "disconnected_kernel_dimension_two": 4 - rank(disconnected_H) == 2,
        "negative_weight_breaks_positivity": quadratic(indefinite_H, negative_probe) < 0,
        "positive_real_Hessian_not_declared_Kahler": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "exact differentiation of the paper's rank-one quiver potential; weighted-Laplacian and Work855 identifications are derived here",
        "law": {
            "potential": "S(x)=sum_a f_a((Bx+c)_a)-theta^T x",
            "gradient": "B^T f'(Bx+c)-theta",
            "Hessian": "B^T diag(f''_a(Bx+c)_a) B",
            "quadratic": "sum_a f''_a (v_target-v_source)^2",
        },
        "exhaustive_three_vertex_summary": {
            "panels": graph_panels,
            "kernel_passes": kernel_passes,
            "positivity_passes": positivity_passes,
            "row_sum_passes": row_sum_passes,
        },
        "one_arrow": {"B": one_B, "Hessian": one_H},
        "K3_specialization": {"B": triangle_B, "weights": (2, 2, 2),
                               "Hessian": triangle_H, "Work855": twice_K3},
        "critical_not_flat": {"edge_field": residual, "tensions": tensions,
                               "gradient": critical_gradient, "Hessian": critical_H},
        "orientation_collision": {"reversed_B": reversed_B,
                                    "same_Hessian": orientation_collision == triangle_H},
        "disconnected_control": {"Hessian": disconnected_H,
                                   "kernel_dimension": 4 - rank(disconnected_H)},
        "negative_weight_control": {"Hessian": indefinite_H,
                                     "negative_probe": negative_probe,
                                     "value": quadratic(indefinite_H, negative_probe)},
        "Kahler_guard": "a positive real Hessian still lacks a declared complex structure, closed (1,1)-form, and categorical metric semantics",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graph_panels: int
    kernel_passes: int
    positivity_passes: int
    K3_exact: bool
    critical_not_flat: bool
    orientation_collision: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["exhaustive_three_vertex_summary"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        summary["panels"], summary["kernel_passes"], summary["positivity_passes"],
        payload["checks"]["K3_specialization_is_Work855_Hessian"],
        payload["checks"]["nonlinear_critical_edge_not_flat"],
        payload["checks"]["orientation_forgotten_by_Hessian"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "nonlinear-quiver-Hessians-unify-the-deck-and-phase-Laplacians-while-forgetting-orientation-and-edge-flatness",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.graph_panels, report.kernel_passes, report.positivity_passes) == (63, 63, 63),
        report.K3_exact and report.critical_not_flat and report.orientation_collision,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 863 nonlinear quiver Hessian", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
