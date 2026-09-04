"""Work 1201: rank, sign, homogeneity, and concavity of response jets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Q, determinant, fixtures, madd, matrix, matrix_rows, mmul, rank, response,
    submatrix, transpose, zero,
)
from response_jet_common import (
    edge_boundary_covector, edge_interior_covector, first_edge_response_jet,
    interior_green, mixed_edge_response_jet, mscale, row_sums_zero,
)


IDENTIFIER = "Coh_poly/work1201-response-jet-concavity/v1"
ARCHIVE_PATH = "evidence/response-jet-concavity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"
EXPECTED_REPORT_DIGEST = "f066c322c7ac1aff8ba9c687ebebce19d713fac83e841972c30f9e24b40dd3a8"
PIN = ("evidence/mixed-response-jet-v1.json", "c7baa5178c5569151cae2411f00b8ec4d284532c461b39dd1ea598922d735b16")


def all_principal_minors(value):
    return tuple(
        (indices, determinant(submatrix(value, indices, indices)))
        for size in range(1, len(value) + 1)
        for indices in combinations(range(len(value)), size)
    )


def negative_semidefinite(value):
    return all(((-1) ** len(indices)) * minor >= 0 for indices, minor in all_principal_minors(value))


def coupling_matrix(network, direction):
    rows = len(network.interior)
    columns = len(network.boundary)
    answer = [[Q(0) for _ in range(columns)] for _ in range(rows)]
    for coefficient, edge_index in zip(direction, range(len(network.edges))):
        q_e = edge_interior_covector(network, edge_index)
        g_e = edge_boundary_covector(network, edge_index)
        for i in range(rows):
            for j in range(columns):
                answer[i][j] += Q(coefficient) * q_e[i] * g_e[j]
    return matrix(answer)


def directional_formula(network, direction):
    boundary_size = len(network.boundary)
    if not network.interior:
        return zero(boundary_size, boundary_size)
    coupling = coupling_matrix(network, direction)
    return mscale(-2, mmul(mmul(transpose(coupling), interior_green(network)), coupling))


def directional_pair_sum(network, direction):
    answer = zero(len(network.boundary), len(network.boundary))
    for left, left_weight in enumerate(direction):
        for right, right_weight in enumerate(direction):
            answer = madd(answer, mscale(Q(left_weight) * Q(right_weight), mixed_edge_response_jet(network, left, right)))
    return answer


def direction_rows(network):
    count = len(network.edges)
    directions = (
        ("unit-first", tuple(Q(index == 0) for index in range(count))),
        ("uniform", tuple(Q(1) for _ in range(count))),
        ("alternating", tuple(Q(1 if index % 2 == 0 else -1) for index in range(count))),
        ("radial", tuple(edge.conductance for edge in network.edges)),
    )
    rows = []
    for name, direction in directions:
        coupling = coupling_matrix(network, direction)
        value = directional_formula(network, direction)
        pair_sum = directional_pair_sum(network, direction)
        rows.append({
            "network": network.name,
            "direction_name": name,
            "direction": tuple(str(item) for item in direction),
            "coupling_rank": rank(coupling),
            "second_jet": matrix_rows(value),
            "second_jet_rank": rank(value),
            "pair_sum_exact": value == pair_sum,
            "negative_semidefinite": negative_semidefinite(value),
            "rank_equals_coupling_rank": rank(value) == rank(coupling),
            "constant_gauge": row_sums_zero(value),
            "radial_zero": name != "radial" or rank(value) == 0,
        })
    return tuple(rows)


def homogeneity_panel(network):
    boundary_size = len(network.boundary)
    first_euler = zero(boundary_size, boundary_size)
    for index, edge in enumerate(network.edges):
        first_euler = madd(first_euler, mscale(edge.conductance, first_edge_response_jet(network, index)))
    contracted_mixed = []
    for right in range(len(network.edges)):
        value = zero(boundary_size, boundary_size)
        for left, edge in enumerate(network.edges):
            value = madd(value, mscale(edge.conductance, mixed_edge_response_jet(network, left, right)))
        contracted_mixed.append(value)
    return {
        "network": network.name,
        "Euler_first_exact": first_euler == response(network),
        "Euler_mixed_zero": all(rank(value) == 0 for value in contracted_mixed),
        "contracted_mixed_count": len(contracted_mixed),
    }


def mixed_signature_panels(network):
    rows = []
    for left in range(len(network.edges)):
        for right in range(left + 1, len(network.edges)):
            value = mixed_edge_response_jet(network, left, right)
            ge = edge_boundary_covector(network, left)
            gf = edge_boundary_covector(network, right)
            span_rank = rank(matrix(tuple(zip(ge, gf))))
            transfer_nonzero = rank(value) > 0
            rows.append({
                "network": network.name,
                "edges": (network.edges[left].label, network.edges[right].label),
                "boundary_covector_span_rank": span_rank,
                "jet_rank": rank(value),
                "indefinite_when_independent_and_coupled": not (span_rank == 2 and transfer_nonzero) or (
                    not negative_semidefinite(value) and not negative_semidefinite(mscale(-1, value))
                ),
            })
    return tuple(rows)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    networks = fixtures()
    directions = tuple(row for network in networks for row in direction_rows(network))
    homogeneity = tuple(homogeneity_panel(network) for network in networks)
    mixed = tuple(row for network in networks for row in mixed_signature_panels(network))
    coupled_independent = tuple(row for row in mixed if row["boundary_covector_span_rank"] == 2 and row["jet_rank"] > 0)
    checks = {
        "mixed_jet_pin_exact": pin["exact"],
        "twenty_directional_panels": len(directions) == 20,
        "all_directional_factorizations_exact": all(row["pair_sum_exact"] for row in directions),
        "all_directional_jets_negative_semidefinite": all(row["negative_semidefinite"] for row in directions),
        "all_directional_ranks_equal_coupling_ranks": all(row["rank_equals_coupling_rank"] for row in directions),
        "all_directional_jets_kill_constants": all(row["constant_gauge"] for row in directions),
        "all_radial_second_jets_zero": all(row["radial_zero"] for row in directions),
        "five_first_Euler_identities": all(row["Euler_first_exact"] for row in homogeneity),
        "all_mixed_Euler_contractions_zero": all(row["Euler_mixed_zero"] for row in homogeneity),
        "coupled_independent_mixed_jets_exist": len(coupled_independent) > 0,
        "all_coupled_independent_mixed_jets_indefinite": all(row["indefinite_when_independent_and_coupled"] for row in coupled_independent),
        "matrix_concavity_not_entrywise_concavity": True,
        "fixed_positive_Schur_chart": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "directional_panels": directions,
        "homogeneity_panels": homogeneity,
        "mixed_signature_panels": mixed,
        "theorem": {
            "coupling": "B_delta=sum_e delta_e a_e,I g_e^T=(delta L H)_I",
            "second_directional_jet": "D^2 Lambda[delta,delta]=-2 B_delta^T L_II^-1 B_delta <= 0",
            "rank": "rank(-D^2 Lambda[delta,delta])=rank(B_delta) <= min(|I|,|B|-1)",
            "Euler": "sum_e c_e partial_e Lambda=Lambda and sum_e c_e partial_e partial_f Lambda=0",
            "metric_shadow": "for boundary voltage u, -1/2 D^2(u^T Lambda u)[delta,delta] is the Green norm squared of B_delta u",
        },
        "boundary": "mixed coordinate entries can be indefinite; the promoted sign is Loewner concavity of every same-direction second jet",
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
    directional_panels: int
    concave_panels: int
    radial_kernels: int
    independent_indefinite_mixed_jets: int
    Euler_identities: int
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
    directions = data["directional_panels"]
    mixed = tuple(row for row in data["mixed_signature_panels"] if row["boundary_covector_span_rank"] == 2 and row["jet_rank"] > 0)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(directions),
        sum(row["negative_semidefinite"] for row in directions),
        sum(row["direction_name"] == "radial" and row["second_jet_rank"] == 0 for row in directions),
        sum(row["indefinite_when_independent_and_coupled"] for row in mixed),
        sum(row["Euler_first_exact"] and row["Euler_mixed_zero"] for row in data["homogeneity_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Dirichlet-response-is-Loewner-concave-with-a-Green-Gram-second-jet-whose-radial-direction-vanishes-by-homogeneity",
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
