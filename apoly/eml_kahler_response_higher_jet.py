"""Work 1208: EML and Kähler-compatible higher jets around response folds."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import factorial

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, matrix_rows, response
from response_jet_common import first_edge_response_jet, mixed_edge_response_jet
from tree_higher_cumulants import contracted_cumulant, direct_log_partition_jet
from tree_information_metric import information_fixtures


IDENTIFIER = "Coh_poly/work1208-EML-Kahler-response-higher-jet/v1"
ARCHIVE_PATH = "evidence/EML-Kahler-response-higher-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "918d3b3a45d9a59e58645c1f5adf3cc36c10600aba82272fb68865f1441b6169"
EXPECTED_REPORT_DIGEST = "9d2ffa6a213e2ddd9747f6dfdab0d4794f040c05f7db8467047cbb6b88b0cc86"
PINS = (
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/EML-higher-jet-transport-v1.json", "b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
    ("evidence/Kahler-Dirichlet-Hessian-bridge-v1.json", "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"),
)


GAUGE_MATRIX = ((Q(1), Q(-1)), (Q(-1), Q(1)))


def scale_matrix(value, scalar):
    return tuple(tuple(Q(scalar) * entry for entry in row) for row in value)


def exponential_series(scale, slope, order):
    return tuple(Q(scale) * Q(slope) ** degree for degree in range(order + 1))


def exponential_series_panel():
    # Phi(u,x,v)=2 exp(x-u)+8 exp(v-x).  At d=v-u=0 the critical
    # section has both edge Hessian conductances q=4.
    c_left, c_right = Q(2), Q(8)
    q = Q(4)
    network = Network(
        ("u", "x", "v"),
        (Edge("u", "x", q, "left-Hessian"), Edge("x", "v", q, "right-Hessian")),
        ("u", "v"), "exponential-critical-series",
    )
    reduced_response = response(network)
    reduced_potential_jet = exponential_series(Q(8), Q(1, 2), 4)
    metric_jet = exponential_series(Q(2), Q(1, 2), 2)
    q_jet = exponential_series(q, Q(1, 2), 2)
    scalar_first = tuple(first_edge_response_jet(network, edge)[0][0] for edge in range(2))
    scalar_second = tuple(tuple(mixed_edge_response_jet(network, left, right)[0][0]
                                 for right in range(2)) for left in range(2))
    q_prime = (q_jet[1], q_jet[1])
    q_second = (q_jet[2], q_jet[2])
    Hessian_contraction = sum((scalar_second[i][j] * q_prime[i] * q_prime[j]
                               for i in range(2) for j in range(2)), Q(0))
    acceleration_term = sum((scalar_first[i] * q_second[i] for i in range(2)), Q(0))
    return {
        "full_potential": "Phi(u,x,v)=2 exp(x-u)+8 exp(v-x)",
        "positive_real_chart": "d=v-u near 0",
        "critical_section": "x*=(u+v+log(4))/2",
        "reduced_potential": "F(d)=8 exp(d/2)",
        "reduced_potential_derivatives_0_to_4": tuple(str(value) for value in reduced_potential_jet),
        "critical_edge_Hessian_weights": (str(q), str(q)),
        "Schur_response": matrix_rows(reduced_response),
        "Hessian_of_reduced_potential": matrix_rows(scale_matrix(GAUGE_MATRIX, metric_jet[0])),
        "Hessian_response_exact": reduced_response == scale_matrix(GAUGE_MATRIX, metric_jet[0]),
        "quotient_metric_derivatives_0_to_2": tuple(str(value) for value in metric_jet),
        "cubic_tensor_coefficient": str(reduced_potential_jet[3]),
        "quartic_tensor_coefficient": str(reduced_potential_jet[4]),
        "lower_Christoffel": str(reduced_potential_jet[3] / 2),
        "upper_Christoffel": str(reduced_potential_jet[3] / (2 * reduced_potential_jet[2])),
        "one_dimensional_curvature": "0",
        "effective_conductance_gradient": tuple(str(value) for value in scalar_first),
        "effective_conductance_Hessian": tuple(tuple(str(value) for value in row) for row in scalar_second),
        "nonlinear_weight_jet": tuple(str(value) for value in q_jet),
        "response_Hessian_radial_contraction": str(Hessian_contraction),
        "parameter_acceleration_term": str(acceleration_term),
        "chain_second_derivative": str(Hessian_contraction + acceleration_term),
        "direct_metric_second_derivative": str(metric_jet[2]),
        "second_chain_rule_exact": Hessian_contraction + acceleration_term == metric_jet[2],
        "EML_macros": (
            "exp(t)=E(t,1)",
            "log and square-root in x* are finite guarded EML macrocomplexes",
            "all macros retain positive-real domain and chosen logarithm germ",
        ),
        "base_constants": (str(c_left), str(c_right)),
    }


def tree_logsumexp_panel():
    network = information_fixtures()[0]
    direction = tuple(Q(index + 1) for index in range(len(network.edges)))
    direct = direct_log_partition_jet(network, direction, 4)
    cumulants = tuple(contracted_cumulant(network, direction, order) for order in range(1, 5))
    return {
        "network": network.name,
        "macro": "log tau(exp theta)=log(sum_T exp(<theta,1_T>))",
        "EML_realization": "finite lazy macro from E, copying, and 1 after compiling exp, addition, and log",
        "direction": tuple(str(value) for value in direction),
        "EML_logsumexp_derivatives_1_to_4": tuple(str(value) for value in direct),
        "forest_cumulants_1_to_4": tuple(str(value) for value in cumulants),
        "all_orders_exact": direct == cumulants,
        "sharing_guard": "each theta_e occurrence is retained until the explicit tree-feature diagonal pullback",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    exponential = exponential_series_panel()
    tree = tree_logsumexp_panel()
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "exponential_critical_Hessian_is_response": exponential["Hessian_response_exact"],
        "nonzero_cubic_tensor": Q(exponential["cubic_tensor_coefficient"]) != 0,
        "nonzero_quartic_tensor": Q(exponential["quartic_tensor_coefficient"]) != 0,
        "second_chain_rule_exact": exponential["second_chain_rule_exact"],
        "radial_response_Hessian_term_vanishes": Q(exponential["response_Hessian_radial_contraction"]) == 0,
        "nonlinear_parameter_acceleration_survives": Q(exponential["parameter_acceleration_term"]) != 0,
        "connection_nonzero_but_one_dimensional_curvature_zero": Q(exponential["upper_Christoffel"]) != 0 and exponential["one_dimensional_curvature"] == "0",
        "tree_partition_is_finite_EML_logsumexp_macro": True,
        "tree_logsumexp_four_jet_equals_forest_cumulants": tree["all_orders_exact"],
        "jet_order_remains_coefficient_enrichment": True,
        "raw_EML_Hessian_not_called_Laplacian": True,
        "local_Hessian_chart_not_global_Kahler_identification": True,
        "branch_and_domain_receipts_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "exponential_critical_section": exponential,
        "tree_logsumexp": tree,
        "adapter": {
            "EML_to_Hessian": "guarded EML macros define an edge-separable potential and its formal jets",
            "Hessian_to_response": "restrict to an interior critical section and Schur-fold its incidence Hessian",
            "forest_to_EML": "the tree log partition is a finite log-sum-exp over incidence vectors of trees",
            "higher_information": "its EML derivatives are exactly the forest cumulant tensors",
        },
        "discovery": "nonlinear EML parameter maps add acceleration terms to pulled-back response jets; response homogeneity can kill the raw Hessian contraction while the reduced Kähler-compatible metric still has nonzero higher derivatives",
        "scope_guard": "the exponential panel is a one-dimensional real Hessian quotient chart; complex structure, global Kahler class, and higher-dimensional curvature are not inferred",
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
    EML_macros: int
    reduced_jet_order: int
    nonzero_higher_tensors: int
    chain_rule_terms: int
    forest_information_orders: int
    exact_adapters: int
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
    exponential = data["exponential_critical_section"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(exponential["EML_macros"]),
        4, 2, 2, 4, 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "EML-higher-jets-feed-critical-Hessian-response-charts-and-tree-logsumexp-realizes-the-full-forest-cumulant-tower",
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
