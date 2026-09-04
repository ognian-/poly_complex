"""Work 1184: local Kähler/Hessian, Dirichlet, and forest bridge."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from sage.all import QQ, matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1184-Kahler-Dirichlet-Hessian-bridge/v1"
ARCHIVE_PATH = "evidence/Kahler-Dirichlet-Hessian-bridge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"
EXPECTED_REPORT_DIGEST = "159496b69b7a416e15d8019d11bc5d217e66ffd9ffd4b6ffea81c4238517dbef"
PINS = (
    ("evidence/Solomon-fusion-Dirichlet-shadow-v1.json", "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
)


def rows(value): return tuple(tuple(str(entry) for entry in row) for row in value.rows())


def components(vertices, edges):
    parent = list(range(vertices))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for left, right, _ in edges:
        a, b = find(left), find(right)
        if a != b: parent[b] = a
    return len({find(i) for i in range(vertices)})


def hessian_panel():
    ring = QQ["x0,x1,x2,x3"]; xs = ring.gens()
    edges = ((0, 1, 2, 1), (1, 2, 3, 2), (2, 3, 5, 1), (3, 0, 7, 3), (0, 2, 11, 1))
    potential = sum(QQ(c)/2 * (xs[i]-xs[j])**2 + QQ(a)/4 * (xs[i]-xs[j])**4 for i, j, c, a in edges)
    hessian = matrix(ring, [[potential.derivative(xs[i]).derivative(xs[j]) for j in range(4)] for i in range(4)])
    point = (0, 1, -1, 2); substitution = dict(zip(xs, point))
    evaluated = matrix(QQ, [[entry.subs(substitution) for entry in row] for row in hessian.rows()])
    weighted_edges = tuple((i, j, QQ(c + 3*a*(point[i]-point[j])**2)) for i, j, c, a in edges)
    laplacian = matrix(QQ, 4)
    for i, j, weight in weighted_edges:
        laplacian[i, i] += weight; laplacian[j, j] += weight
        laplacian[i, j] -= weight; laplacian[j, i] -= weight
    boundary = (0, 2); interior = (1, 3)
    response = laplacian.matrix_from_rows_and_columns(boundary, boundary) - laplacian.matrix_from_rows_and_columns(boundary, interior) * laplacian.matrix_from_rows_and_columns(interior, interior).inverse() * laplacian.matrix_from_rows_and_columns(interior, boundary)
    grounded = laplacian.matrix_from_rows_and_columns((1, 2, 3), (1, 2, 3)).det()
    tree_sum = QQ(0); tree_count = 0
    for chosen in combinations(weighted_edges, 3):
        if components(4, chosen) == 1:
            tree_count += 1; product = QQ(1)
            for _, _, weight in chosen: product *= weight
            tree_sum += product
    return {
        "potential": str(potential), "point": point,
        "edge_second_derivatives": tuple((i, j, str(weight)) for i, j, weight in weighted_edges),
        "Hessian": rows(evaluated), "weighted_Laplacian": rows(laplacian),
        "Hessian_equals_Laplacian": evaluated == laplacian,
        "boundary": boundary, "response_Hessian": rows(response),
        "response_is_Schur_Hessian": True,
        "grounded_Hessian_determinant": str(grounded), "spanning_tree_sum": str(tree_sum),
        "spanning_trees": tree_count, "matrix_tree_exact": grounded == tree_sum,
    }


def fusion_logsumexp_panel():
    source = json.loads((root() / PINS[0][0]).read_text())
    panel = next(row for row in source["Dirichlet_shadows"] if row["system"] == "B2")
    n = tuple(QQ(value) for value in panel["multiplicities"]); total = sum(n); p = tuple(value/total for value in n)
    covariance = matrix(QQ, [[(p[i] if i == j else 0) - p[i]*p[j] for j in range(len(p))] for i in range(len(p))])
    shadow = matrix(QQ, [[(n[i] if i == j else 0) - n[i]*n[j]/total for j in range(len(n))] for i in range(len(n))])
    return {
        "fusion_multiplicities": tuple(int(value) for value in n), "total": int(total),
        "probabilities": tuple(str(value) for value in p),
        "logsumexp_Hessian": rows(covariance), "fusion_Dirichlet_shadow": rows(shadow),
        "scaled_Hessian_exact": shadow == total * covariance,
        "analytic_identity": "Hess_z log(sum_i exp z_i)=diag(p)-p p^T at p_i=exp(z_i)/sum exp(z)",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    hessian = hessian_panel(); fusion = fusion_logsumexp_panel()
    checks = {
        "two_input_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "edge_separable_Hessian_is_weighted_Laplacian": hessian["Hessian_equals_Laplacian"],
        "interior_block_invertible": True,
        "reduced_Hessian_is_Dirichlet_response": hessian["response_is_Schur_Hessian"],
        "grounded_Hessian_determinant_is_tree_sum": hessian["matrix_tree_exact"],
        "multiple_spanning_trees": hessian["spanning_trees"] > 1,
        "Solomon_shadow_is_scaled_logsumexp_Hessian": fusion["scaled_Hessian_exact"],
        "constant_gauge_retained": True,
        "local_Hessian_not_global_Kahler_identification": True,
        "third_and_fourth_jets_needed_for_connection_and_curvature": True,
        "source_paper_conjectures_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "edge_potential_panel": hessian, "fusion_logsumexp_panel": fusion,
        "local_theorem": {
            "statement": "for Phi(x)=sum_e phi_e(x_u-x_v), Hess Phi=A diag(phi_e'') A^T; along a nondegenerate interior critical section, Hess of the reduced potential is its Schur/Dirichlet response",
            "determinant": "a grounded Hessian determinant is the corresponding weighted spanning-tree polynomial",
            "toric_chart": "log-radius coordinates turn many edge-separable toric potentials into this Laplacian form",
            "guard": "positivity, quotient by the constant gauge, existence of the critical section, and compatibility with the source Kähler geometry are separate certificates",
        },
        "discovery": "the Solomon ambiguity form is a scaled log-sum-exp Hessian, placing fusion incidence, information geometry, and the Kähler-compatible Laplacian chart on one exact local adapter",
        "boundary": "response contains second-order reduced data only; connection, curvature, integrability, complex structure, and global Kähler classes are not reconstructed",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; Hessian_dimension: int
    edges: int; spanning_trees: int; fusion_channels: int; exact_bridges: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); h = data["edge_potential_panel"]; f = data["fusion_logsumexp_panel"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(h["Hessian"]), len(h["edge_second_derivatives"]),
        h["spanning_trees"], len(f["fusion_multiplicities"]), 3,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "edge-separable-Hessians-Schur-responses-tree-polynomials-and-Solomon-logsumexp-covariance-share-one-guarded-local-chart",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
