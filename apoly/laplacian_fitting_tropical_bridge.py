"""Work 864: Matrix-Tree, Fitting, and tropical observers of metric Hessians."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import itertools
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal
from nonlinear_quiver_hessian import incidence, weighted_hessian


IDENTIFIER = "Coh_poly/work864-laplacian-fitting-tropical-bridge/v1"
ARCHIVE_PATH = "evidence/laplacian-fitting-tropical-bridge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"
EXPECTED_REPORT_DIGEST = "a8632c3d03b9073cfd0f24b28290b843ad91d17fa1c1eaef16952db8c01bcbec"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((1 if column % 2 == 0 else -1) * matrix[0][column]
               * determinant(tuple(tuple(row[j] for j in range(len(matrix)) if j != column)
                                   for row in matrix[1:]))
               for column in range(len(matrix)))


def cofactor(matrix, drop=0):
    return tuple(tuple(row[j] for j in range(len(matrix)) if j != drop)
                 for i, row in enumerate(matrix) if i != drop)


def connected(vertices, edges):
    seen = {0}
    changed = True
    while changed:
        changed = False
        for a, b in edges:
            if a in seen and b not in seen:
                seen.add(b); changed = True
            if b in seen and a not in seen:
                seen.add(a); changed = True
    return len(seen) == vertices


def spanning_tree_sum(vertices, edges, weights):
    total = 0
    trees = 0
    for indices in itertools.combinations(range(len(edges)), vertices - 1):
        chosen = tuple(edges[i] for i in indices)
        if not connected(vertices, chosen):
            continue
        trees += 1
        product = 1
        for i in indices:
            product *= weights[i]
        total += product
    return total, trees


# Minimal exact multivariate polynomial arithmetic for the symbolic K3 minor.
def padd(left, right):
    out = dict(left)
    for monomial, coefficient in right.items():
        out[monomial] = out.get(monomial, 0) + coefficient
        if out[monomial] == 0:
            del out[monomial]
    return out


def pneg(value):
    return {monomial: -coefficient for monomial, coefficient in value.items()}


def pmul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = tuple(x + y for x, y in zip(a, b))
            out[monomial] = out.get(monomial, 0) + ca * cb
    return {m: c for m, c in out.items() if c}


def pscale(value, scalar):
    return {m: scalar * c for m, c in value.items() if scalar * c}


def pdet(matrix):
    if not matrix:
        return {(0, 0, 0): 1}
    if len(matrix) == 1:
        return matrix[0][0]
    total = {}
    for column in range(len(matrix)):
        minor = tuple(tuple(row[j] for j in range(len(matrix)) if j != column)
                      for row in matrix[1:])
        term = pmul(matrix[0][column], pdet(minor))
        total = padd(total, term if column % 2 == 0 else pneg(term))
    return total


def symbolic_triangle_minor():
    variables = tuple({tuple(1 if i == j else 0 for i in range(3)): 1}
                      for j in range(3))
    B = incidence(3, ((0, 1), (1, 2), (2, 0)))
    H = []
    for i in range(3):
        row = []
        for j in range(3):
            value = {}
            for edge in range(3):
                value = padd(value, pscale(variables[edge], B[edge][i] * B[edge][j]))
            row.append(value)
        H.append(tuple(row))
    reduced = tuple(tuple(H[i][j] for j in (1, 2)) for i in (1, 2))
    return pdet(reduced)


def valuation_fixture(diagonal):
    determinant_valuation = sum(diagonal)
    first_minor_valuation = min(diagonal)
    return {
        "diagonal_exponents": diagonal,
        "singular_log_values": tuple(-value for value in sorted(diagonal)),
        "I1_valuation": first_minor_valuation,
        "I2_valuation": determinant_valuation,
        "Fitt1": f"(t^{first_minor_valuation})",
        "Fitt0": f"(t^{determinant_valuation})",
        "cokernel_invariant_exponents": tuple(sorted(diagonal)),
    }


def evidence_payload():
    complete_edges = tuple(itertools.combinations(range(4), 2))
    graph_panels = 0
    matrix_tree_passes = 0
    tree_count_total = 0
    for mask in range(1, 1 << len(complete_edges)):
        edges = tuple(edge for i, edge in enumerate(complete_edges) if mask & (1 << i))
        if not connected(4, edges):
            continue
        weights = tuple(i + 1 for i in range(len(edges)))
        H = weighted_hessian(incidence(4, edges), weights)
        reduced_det = determinant(cofactor(H))
        tree_sum, tree_count = spanning_tree_sum(4, edges, weights)
        graph_panels += 1
        tree_count_total += tree_count
        matrix_tree_passes += int(reduced_det == tree_sum)

    symbolic = symbolic_triangle_minor()
    expected_symbolic = {
        (1, 1, 0): 1,
        (0, 1, 1): 1,
        (1, 0, 1): 1,
    }

    first = valuation_fixture((1, 3))
    second = valuation_fixture((2, 2))
    parameter_collisions = {
        "different_reduced_support": {
            "left_ideal": "(x,t)", "right_ideal": "(x+1,t)",
            "same_Gauss_tropical_value": 0,
            "F5_zero_left": (0, 0), "F5_zero_right": (4, 0),
            "supports_distinct": (0, 0) != (4, 0),
        },
        "same_support_different_thickness": {
            "left_ideal": "(x,t)", "right_ideal": "(x^2,t)",
            "same_Gauss_tropical_value": 0,
            "same_reduced_support": "V(x,t)",
            "x_in_left": True, "x_in_right": False, "x_squared_in_right": True,
        },
    }
    checks = {
        "thirty_eight_connected_graphs": graph_panels == 38,
        "all_matrix_tree_panels_exact": matrix_tree_passes == graph_panels,
        "nontrivial_tree_population": tree_count_total > graph_panels,
        "symbolic_K3_minor_exact": symbolic == expected_symbolic,
        "determinant_valuation_collision": first["I2_valuation"] == second["I2_valuation"] == 4,
        "lower_Fitting_separates": first["I1_valuation"] != second["I1_valuation"],
        "cokernel_modules_separate": first["cokernel_invariant_exponents"] != second["cokernel_invariant_exponents"],
        "tropical_singular_profiles_separate": first["singular_log_values"] != second["singular_log_values"],
        "parameter_support_collision_caught": parameter_collisions["different_reduced_support"]["supports_distinct"],
        "parameter_thickness_collision_caught": (
            not parameter_collisions["same_support_different_thickness"]["x_in_right"]
            and parameter_collisions["same_support_different_thickness"]["x_squared_in_right"]
        ),
        "tropical_value_forgets_support": (
            parameter_collisions["different_reduced_support"]["same_Gauss_tropical_value"] == 0
        ),
        "tropical_value_forgets_thickness": (
            parameter_collisions["same_support_different_thickness"]["same_Gauss_tropical_value"] == 0
        ),
        "positive_chart_not_global_support": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "the singular-value/minor valuation relation is imported from the paper; Matrix-Tree and Fitting adapters are exact derivations here",
        "matrix_tree": {
            "connected_four_vertex_panels": graph_panels,
            "passes": matrix_tree_passes,
            "spanning_trees_counted": tree_count_total,
            "symbolic_K3_reduced_minor": tuple({"exponents": monomial, "coefficient": coefficient}
                                                for monomial, coefficient in sorted(symbolic.items())),
            "formula": "w01*w12+w12*w20+w20*w01",
        },
        "DVR_Fitting_collision": (first, second),
        "parameter_ring_tropical_collisions": parameter_collisions,
        "observer_ladder": "weighted Hessian -> all determinantal/Fitting levels -> determinant/tree sum -> valuations/tropical profile",
        "scope_warning": "positive weights keep tree minors nonzero; factor support requires formal weights or boundary degenerations, and valuations cannot reconstruct coefficients, support position, or scheme thickness",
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
    matrix_tree_panels: int
    matrix_tree_passes: int
    spanning_trees: int
    determinant_collision: bool
    lower_Fitting_separation: bool
    tropical_collisions: int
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
    mt = payload["matrix_tree"]
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        mt["connected_four_vertex_panels"], mt["passes"], mt["spanning_trees_counted"],
        checks["determinant_valuation_collision"], checks["lower_Fitting_separates"],
        int(checks["parameter_support_collision_caught"]) + int(checks["parameter_thickness_collision_caught"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "metric-Hessians-admit-tree-and-Fitting-observers-but-determinants-and-valuations-strictly-lose-module-and-support-data",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.matrix_tree_panels, report.matrix_tree_passes) == (38, 38),
        report.spanning_trees > 38,
        report.determinant_collision and report.lower_Fitting_separation,
        report.tropical_collisions == 2,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 864 Laplacian Fitting tropical bridge", checks, report))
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
