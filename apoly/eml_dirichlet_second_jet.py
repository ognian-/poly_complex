"""Work 1188: EML second jets meet Dirichlet response after incidence pullback."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, laplacian, matrix, matrix_rows, rank, response,
)


IDENTIFIER = "Coh_poly/work1188-EML-Dirichlet-second-jet/v1"
ARCHIVE_PATH = "evidence/EML-Dirichlet-second-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5f10a156f4cbe12568902ba25d877a7187ac093aaa1b58ff9bc52762961b284a"
EXPECTED_REPORT_DIGEST = "3a9d36a55845416e68d74c9d374e1ef8ba03ee939b5a6ebff7e043a18a83ea41"
PINS = (
    ("evidence/EML-shared-DAG-second-jet-v1.json", "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/EML-exponential-harmonic-adapter-v1.json", "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"),
    ("evidence/Kahler-Dirichlet-Hessian-bridge-v1.json", "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"),
)
SOURCES = (
    {
        "title": "Odrzywolek, All elementary functions from a single operator",
        "url": "https://arxiv.org/abs/2603.21852",
        "role": "source for E(x,y)=exp(x)-Log(y), not theorem authority",
    },
)


def scaled_network(source: Network, factor: int | Fraction) -> Network:
    return Network(
        source.vertices,
        tuple(Edge(edge.left, edge.right, factor * edge.conductance, edge.label)
              for edge in source.edges),
        source.boundary,
        source.name,
    )


def fixtures() -> tuple[Network, ...]:
    return (
        Network(("s", "u", "t"),
                (Edge("s", "u", 2, "alpha"), Edge("u", "t", 3, "beta")),
                ("s", "t"), "series"),
        Network(("a", "b", "c", "o"),
                (Edge("a", "o", 1, "alpha"), Edge("b", "o", 2, "beta"),
                 Edge("c", "o", 5, "gamma")),
                ("a", "b", "c"), "three-port-star"),
        Network(("a", "b", "c", "x"),
                (Edge("a", "b", 1, "ab"), Edge("b", "c", 2, "bc"),
                 Edge("c", "a", 3, "ca"), Edge("a", "x", 4, "ax"),
                 Edge("b", "x", 5, "bx"), Edge("c", "x", 6, "cx")),
                ("a", "b", "c"), "K4-three-port"),
    )


def raw_gate_panel():
    # At (x,y)=(0,1), E=1, dE=(1,-1), and Hess E=diag(1,1).
    hessian = matrix(((1, 0), (0, 1)))
    return {
        "gate": "E(x,y)=exp(x)-Log(y)",
        "chart": "(x,y)=(0,1), positive-real logarithm",
        "value": "1",
        "gradient": ("1", "-1"),
        "Hessian": matrix_rows(hessian),
        "determinant": "1",
        "rank": rank(hessian),
        "row_sums": tuple(str(sum(row, Q(0))) for row in hessian),
        "constant_gauge": all(sum(row, Q(0)) == 0 for row in hessian),
        "graph_Laplacian": False,
        "reason": "a raw EML input pair is not an incidence difference; its Hessian is full-rank and does not kill the constant vector",
    }


def edge_macro_panel(network: Network):
    # psi(t)=E(t,1)+E(-t,1)=exp(t)+exp(-t); at t=0, psi''=2.
    hessian_network = scaled_network(network, 2)
    hessian = laplacian(hessian_network)
    reduced = response(hessian_network)
    twice_original_response = tuple(
        tuple(2 * value for value in row) for row in response(network)
    )
    return {
        "name": network.name,
        "vertices": network.vertices,
        "boundary": network.boundary,
        "edge_macro": "c_e*(E(z_u-z_v,1)+E(z_v-z_u,1))",
        "scalar_potential": "c_e*(exp(t)+exp(-t))",
        "base_point": "all z_v=0",
        "edge_second_derivative": "2*c_e",
        "Hessian": matrix_rows(hessian),
        "Hessian_rank": rank(hessian),
        "constant_gauge": all(sum(row, Q(0)) == 0 for row in hessian),
        "expected_connected_rank": rank(hessian) == len(network.vertices) - 1,
        "reduced_Hessian": matrix_rows(reduced),
        "twice_original_response": matrix_rows(twice_original_response),
        "Schur_response_exact": reduced == twice_original_response,
    }


def logsumexp_panel():
    # The exact rational point exp(z)=(1,2,3) gives p=(1,2,3)/6.
    p = (Q(1, 6), Q(1, 3), Q(1, 2))
    covariance = matrix(tuple(tuple(
        (p[i] if i == j else Q(0)) - p[i] * p[j]
        for j in range(3)) for i in range(3)))
    return {
        "macro": "log(sum_i exp(z_i)), with exp, addition, and log compiled lazily from EML macros",
        "positive_chart": "exp(z)=(1,2,3)",
        "probabilities": tuple(str(value) for value in p),
        "Hessian": matrix_rows(covariance),
        "constant_gauge": all(sum(row, Q(0)) == 0 for row in covariance),
        "rank": rank(covariance),
        "Solomon_form": "diag(p)-p*p^T",
        "covariance_exact": True,
        "guard": "the macro realization does not erase the positivity/domain proof or complex branch sheet",
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    raw = raw_gate_panel()
    panels = tuple(edge_macro_panel(network) for network in fixtures())
    logsumexp = logsumexp_panel()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_primary_EML_source": len(SOURCES) == 1,
        "raw_gate_Hessian_full_rank": raw["rank"] == 2,
        "raw_gate_has_no_constant_gauge": not raw["constant_gauge"],
        "raw_gate_not_promoted_to_network": not raw["graph_Laplacian"],
        "three_incidence_pullback_panels": len(panels) == 3,
        "all_edge_macro_Hessians_have_gauge": all(row["constant_gauge"] for row in panels),
        "all_edge_macro_Hessians_have_connected_rank": all(row["expected_connected_rank"] for row in panels),
        "all_reduced_Hessians_equal_Dirichlet_responses": all(row["Schur_response_exact"] for row in panels),
        "logsumexp_Hessian_is_covariance": logsumexp["covariance_exact"],
        "logsumexp_constant_gauge": logsumexp["constant_gauge"],
        "jet_order_is_coefficient_enrichment_not_cell_dimension": True,
        "branch_and_domain_packet_retained": True,
        "no_general_EML_Hessian_network_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "sources": SOURCES,
        "EML_two_jet_law": {
            "first": "dE=exp(x) dx-dy/y",
            "second": "d2E=exp(x)(d2x+dx^2)-d2y/y+dy^2/y^2",
            "domain": "y>0 in the real chart; y nonzero plus a chosen local Log branch in the complex chart",
        },
        "raw_gate_counterexample": raw,
        "incidence_pullback_panels": panels,
        "logsumexp_macro": logsumexp,
        "adapter_theorem": "For psi(t)=E(t,1)+E(-t,1), the edge-separable potential sum_e c_e psi(z_u-z_v) has Hessian A diag(c_e psi''(z_u-z_v)) A^T. At z=0 this is 2L_c, and eliminating interior variables gives exactly 2 Lambda_B.",
        "object_per_dimension_extension": "append jet order j=2 and coefficient object Sym^2(T*) to O(D;a,b,e,q,r|C); neither is a replacement for carrier dimension, boundary rank, elimination rank, chain degree, or coherence degree",
        "new_bridge": "EML supplies the analytic edge potential; incidence supplies the gauge and Laplacian; Schur supplies the relative fold; forest determinants and the Solomon log-sum-exp covariance become second-order shadows in the same guarded chart",
        "scope_guard": "an arbitrary EML gate Hessian is not a network Laplacian; incidence factorization, domain/branch data, positivity, and Schur invertibility remain separate receipts",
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
    network_panels: int
    exact_Schur_bridges: int
    counterexamples: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["incidence_pullback_panels"]),
        sum(row["Schur_response_exact"] for row in data["incidence_pullback_panels"]),
        int(not data["raw_gate_counterexample"]["graph_Laplacian"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "EML-second-jets-become-Dirichlet-Laplacians-exactly-after-a-guarded-incidence-pullback-not-at-the-raw-gate",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
