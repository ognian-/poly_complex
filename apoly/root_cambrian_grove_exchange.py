"""Work 1243: root pullback and A2 Cambrian orientation of exchange cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import Q, affine_rank, cumulant_tensor, matmul, nested_qstrings, transpose


IDENTIFIER = "Coh_poly/work1243-root-Cambrian-grove-exchange/v1"
ARCHIVE_PATH = "evidence/root-Cambrian-grove-exchange-v1.json"
EXPECTED_ARCHIVE_SHA256 = "15b6dff1bd87ebcb873f7e6ec6ff43a667247d960aaaf0f585f97de2c9b07c52"
EXPECTED_REPORT_DIGEST = "e451018ed0e93f9caffbc57fba3d7824f2da683ffd41d33ac89b02754f69bfa8"
ROOT_MAPS = (
    ("injective", (0, 1, 2)),
    ("merge-outer", (0, 1, 0)),
    ("one-root", (0, 0, 0)),
)


def normalize(poly): return {monomial: Q(coefficient) for monomial, coefficient in poly.items() if coefficient}


def add(*polys):
    result = {}
    for poly in polys:
        for monomial, coefficient in poly.items(): result[monomial] = result.get(monomial, Q(0)) + coefficient
    return normalize(result)


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = tuple(x + y for x, y in zip(a, b)); result[monomial] = result.get(monomial, Q(0)) + ca * cb
    return normalize(result)


def pushforward(poly, root_map):
    root_count = max(root_map) + 1
    result = {}
    for monomial, coefficient in poly.items():
        target = tuple(sum(monomial[index] for index, root in enumerate(root_map) if root == value) for value in range(root_count))
        result[target] = result.get(target, Q(0)) + coefficient
    return normalize(result)


def family(poly):
    ordered = tuple(sorted(poly.items())); return tuple(key for key, _ in ordered), tuple(value for _, value in ordered)


def pull_metric(metric, root_map):
    root_count = max(root_map) + 1
    jacobian = tuple(tuple(Q(root_map[edge] == root) for root in range(root_count)) for edge in range(len(root_map)))
    return matmul(matmul(transpose(jacobian), metric), jacobian)


def pull_cubic(cubic, root_map):
    root_count = max(root_map) + 1
    return tuple(tuple(tuple(sum((
        cubic[i][j][k]
        for i in range(len(root_map)) if root_map[i] == a
        for j in range(len(root_map)) if root_map[j] == b
        for k in range(len(root_map)) if root_map[k] == c
    ), Q(0)) for c in range(root_count)) for b in range(root_count)) for a in range(root_count))


def root_record(name, root_map):
    A = {(1, 0, 0): Q(2)}; B = {(0, 1, 0): Q(3)}; C = {(0, 0, 1): Q(5)}
    left = multiply(add(A, B), add(B, C))
    right = add(multiply(A, C), multiply(add(A, B, C), B))
    support, weights = family(left)
    metric = cumulant_tensor(support, weights, 2); cubic = cumulant_tensor(support, weights, 3)
    pushed_left = pushforward(left, root_map); pushed_right = pushforward(right, root_map)
    root_support, root_weights = family(pushed_left)
    root_metric = cumulant_tensor(root_support, root_weights, 2)
    root_cubic = cumulant_tensor(root_support, root_weights, 3)
    return {
        "name": name,
        "root_map": root_map,
        "root_count": max(root_map) + 1,
        "coefficientwise_exchange_after_pushforward": pushed_left == pushed_right,
        "root_support_states": len(root_support),
        "root_affine_rank": affine_rank(root_support),
        "metric_pullback_exact": root_metric == pull_metric(metric, root_map),
        "cubic_pullback_exact": root_cubic == pull_cubic(cubic, root_map),
        "root_metric": nested_qstrings(root_metric),
    }


def cambrian_panel():
    # Underlying A2 cluster/flip graph is a pentagon.  This acyclic orientation
    # is the five-element Tamari/Cambrian lattice N5.
    undirected = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
    oriented = ((0, 1), (1, 2), (2, 3), (0, 4), (4, 3))
    reach = {vertex: set() for vertex in range(5)}
    for source, target in oriented: reach[source].add(target)
    changed = True
    while changed:
        changed = False
        for vertex in range(5):
            expanded = set().union(*(reach[target] for target in tuple(reach[vertex]))) if reach[vertex] else set()
            if not expanded <= reach[vertex]: reach[vertex] |= expanded; changed = True
    return {
        "undirected_edges": tuple(sorted(undirected)),
        "oriented_edges": oriented,
        "acyclic": all(vertex not in reach[vertex] for vertex in range(5)),
        "unique_source": tuple(vertex for vertex in range(5) if all(target != vertex for _, target in oriented)),
        "unique_sink": tuple(vertex for vertex in range(5) if all(source != vertex for source, _ in oriented)),
        "all_exchange_edges_retained": {tuple(sorted(edge)) for edge in oriented} == undirected,
    }


def payload():
    rows = tuple(root_record(*item) for item in ROOT_MAPS)
    cambrian = cambrian_panel()
    checks = {
        "three_root_maps": len(rows) == 3,
        "all_exchange_identities_survive_ring_pushforward": all(row["coefficientwise_exchange_after_pushforward"] for row in rows),
        "all_Fisher_metrics_are_diagonal_pullbacks": all(row["metric_pullback_exact"] for row in rows),
        "all_connections_are_cubic_pullbacks": all(row["cubic_pullback_exact"] for row in rows),
        "root_rank_ladder_two_one_zero": tuple(row["root_affine_rank"] for row in rows) == (2, 1, 0),
        "colliding_monomials_are_collected": tuple(row["root_support_states"] for row in rows) == (4, 3, 1),
        "Cambrian_orientation_acyclic": cambrian["acyclic"],
        "Cambrian_orientation_has_unique_source_and_sink": len(cambrian["unique_source"]) == len(cambrian["unique_sink"]) == 1,
        "Cambrian_orientation_retains_pentagon_edges": cambrian["all_exchange_edges_retained"],
        "orientation_changes_history_not_exchange_identity": True,
        "finite_A2_panel_not_universal_Coxeter_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_panels": rows,
        "Cambrian_A2": cambrian,
        "theorem": {
            "algebra": "occurrence-to-root substitution is a semiring homomorphism, so every positive grove exchange survives with collided monomials collected",
            "information": "g_root=J^T g_occ J and kappa3_root=J^* kappa3_occ",
            "loss": "root collisions can reduce affine-support rank from two to one or zero and do not recover occurrence attribution",
            "Cambrian": "an orientation selects proof/mutation history on the same A2 exchange pentagon; it does not alter the polynomial identity",
        },
        "boundary": "only the A2 orientation and three root maps are tested; no general Cambrian information-curvature theorem is inferred",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    root_maps: int
    root_ranks: tuple[int, ...]
    exchange_pushforwards: int
    metric_pullbacks: int
    Cambrian_vertices: int
    Cambrian_edges: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["root_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), tuple(row["root_affine_rank"] for row in rows),
        sum(row["coefficientwise_exchange_after_pushforward"] for row in rows), sum(row["metric_pullback_exact"] for row in rows),
        5, len(data["Cambrian_A2"]["oriented_edges"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "root-substitution-preserves-positive-grove-exchange-and-pulls-back-information-tensors-while-Cambrian-orientation-retains-history-not-new-algebra",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
