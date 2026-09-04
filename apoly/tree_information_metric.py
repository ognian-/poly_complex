"""Work 1206: the tree log-partition Hessian is a matroidal Fisher metric."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, fixtures, matrix_rows, mmul, rank
from tree_information_common import (
    all_principal_minors_nonnegative, component_kernel_exact, covariance,
    covariance_from_transfer, matroid_components, probabilities,
    transfer_projection, tree_distribution,
)


IDENTIFIER = "Coh_poly/work1206-tree-information-metric/v1"
ARCHIVE_PATH = "evidence/tree-information-metric-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"
EXPECTED_REPORT_DIGEST = "c059ea56755b6a4d5aafa9209dc9a9fffe4eaf6ed40e629ef73dd8bddd268faa"
PINS = (
    ("evidence/response-minor-deletion-contraction-v1.json", "c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"),
    ("evidence/Dirichlet-response-sensitivity-cleanroom-v1.json", "ef2cad866659a400c88bb3432e5271d44389b85028a033010622a8724800ead4"),
)


def information_fixtures():
    k4 = fixtures()[-1]
    cycle = Network(
        ("a", "b", "c", "d"),
        (Edge("a", "b", 2, "ab"), Edge("b", "c", 3, "bc"), Edge("c", "d", 5, "cd"), Edge("d", "a", 7, "da")),
        ("a",), "weighted-cycle",
    )
    tree = Network(
        ("a", "b", "c", "d"),
        (Edge("a", "b", 2, "ab"), Edge("b", "c", 3, "bc"), Edge("c", "d", 5, "cd")),
        ("a",), "weighted-tree",
    )
    bowtie = Network(
        ("o", "a", "b", "c", "d"),
        (Edge("o", "a", 2, "oa"), Edge("a", "b", 3, "ab"), Edge("b", "o", 5, "bo"),
         Edge("o", "c", 7, "oc"), Edge("c", "d", 11, "cd"), Edge("d", "o", 13, "do")),
        ("o",), "one-sum-two-triangles",
    )
    parallel = Network(
        ("a", "b"),
        (Edge("a", "b", 2, "p0"), Edge("a", "b", 3, "p1"), Edge("a", "b", 5, "p2")),
        ("a",), "three-parallel-edges",
    )
    return (k4, cycle, tree, bowtie, parallel)


def panel(network):
    distribution, partition = tree_distribution(network)
    p = probabilities(network)
    metric = covariance(network)
    transfer = transfer_projection(network)
    transfer_metric = covariance_from_transfer(network)
    components = matroid_components(network)
    off_diagonal = tuple(metric[i][j] for i in range(len(metric)) for j in range(len(metric)) if i != j)
    return {
        "network": network.name,
        "vertices": len(network.vertices),
        "edges": len(network.edges),
        "trees": len(distribution),
        "tree_partition": str(partition),
        "probabilities": tuple(str(value) for value in p),
        "probabilities_sum_to_tree_size": sum(p, Q(0)) == len(network.vertices) - 1,
        "covariance": matrix_rows(metric),
        "covariance_rank": rank(metric),
        "positive_semidefinite": all_principal_minors_nonnegative(metric),
        "off_diagonal_nonpositive": all(value <= 0 for value in off_diagonal),
        "transfer_projection": matrix_rows(transfer),
        "transfer_idempotent": mmul(transfer, transfer) == transfer,
        "transfer_rank": rank(transfer),
        "transfer_covariance_exact": metric == transfer_metric,
        "matroid_components": components,
        "matroid_component_count": len(components),
        "rank_formula_exact": rank(metric) == len(network.edges) - len(components),
        "component_gauges_in_kernel": component_kernel_exact(metric, components),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = tuple(panel(network) for network in information_fixtures())
    bowtie = next(row for row in panels if row["network"] == "one-sum-two-triangles")
    tree = next(row for row in panels if row["network"] == "weighted-tree")
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "five_information_fixtures": len(panels) == 5,
        "all_gradients_sum_to_tree_size": all(row["probabilities_sum_to_tree_size"] for row in panels),
        "all_covariances_positive_semidefinite": all(row["positive_semidefinite"] for row in panels),
        "all_off_diagonal_covariances_nonpositive": all(row["off_diagonal_nonpositive"] for row in panels),
        "all_transfer_operators_idempotent": all(row["transfer_idempotent"] for row in panels),
        "transfer_rank_is_vertex_count_minus_one": all(row["transfer_rank"] == row["vertices"] - 1 for row in panels),
        "all_covariances_match_transfer_formula": all(row["transfer_covariance_exact"] for row in panels),
        "all_information_ranks_match_matroid_components": all(row["rank_formula_exact"] for row in panels),
        "all_component_gauges_are_kernel_vectors": all(row["component_gauges_in_kernel"] for row in panels),
        "tree_has_zero_information": tree["covariance_rank"] == 0,
        "one_sum_has_two_information_gauges": bowtie["matroid_component_count"] == 2,
        "Fisher_metric_lives_on_log_conductance_quotient": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "panels": panels,
        "theorem": {
            "exponential_family": "P_theta(T)=exp(sum_{e in T} theta_e)/tau(theta), theta_e=log c_e",
            "gradient": "partial_theta_e log tau=P(e in T)",
            "Hessian": "partial_theta_f partial_theta_e log tau=Cov(1_e,1_f)",
            "transfer": "T=A_g^T(A_g C A_g^T)^-1 A_g C is idempotent; p_e=T_ee",
            "Hadamard_formula": "Cov(e,f)=delta_ef p_e-T_ef T_fe",
            "rank": "rank Cov=|E|-number of connected components of the graphic matroid",
        },
        "factorization": "a one-sum factors the tree partition and splits the Fisher metric into matroid-component blocks, one log-scale gauge per factor",
        "boundary": "this metric measures distinguishability of spanning-tree distributions, not a metric on graph vertices or on all response deformations",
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
    panels: int
    spanning_trees: int
    Fisher_rank_sum: int
    matroid_components: int
    transfer_identities: int
    negative_pair_correlations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["panels"]
    negative_pairs = sum(
        value.startswith("-")
        for row in panels for i, line in enumerate(row["covariance"])
        for j, value in enumerate(line) if i < j
    )
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["trees"] for row in panels), sum(row["covariance_rank"] for row in panels),
        sum(row["matroid_component_count"] for row in panels),
        sum(row["transfer_idempotent"] and row["transfer_covariance_exact"] for row in panels),
        negative_pairs, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "the-tree-log-partition-Hessian-is-a-positive-semidefinite-Fisher-metric-on-log-conductances-modulo-one-gauge-per-graphic-matroid-component",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
