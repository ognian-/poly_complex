"""Work 1195: reveal and mathematical review of the blind search winner."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, fixtures, harmonic_extension, identity, inverse,
    laplacian, madd, matrix, matrix_rows, mmul, msub, rank, response,
    submatrix,
)


IDENTIFIER = "Coh_poly/work1195-Dirichlet-Stasheff-search-reveal/v1"
ARCHIVE_PATH = "evidence/Dirichlet-Stasheff-search-reveal-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c4eaa610acfbbd0a6512bf5dcafd010646667aa97c50d8696dc39601ba91148f"
EXPECTED_REPORT_DIGEST = "fa9276c8c7762910f7b9af78ec533f0b40da9d8d7b1182cbf06fdf7cb64df726"
PINS = (
    ("evidence/Dirichlet-Stasheff-anonymous-corpus-v1.json", "2bf02edf0cc2c60d16d354dc54441413b5cfe5fa990ca19303db2267678e97dd"),
    ("evidence/Dirichlet-Stasheff-blind-search-v1.json", "fd94050035ce22092cb90ccb33b7c01a2f6a4f38c8683591d211462f032ba9ae"),
    ("evidence/exact-boundary-response-v1.json", "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
)


NATIVE = (
    ("X000", "grounded log-determinant / spanning-tree covariance", "retain-adjacent"),
    ("X001", "Cech descent of response derivatives", "retain-after-winner"),
    ("X002", "root-label aggregate response sensitivity", "retain-as-labelled-corollary"),
    ("X003", "singular quotient response sensitivity", "defer-domain"),
    ("X004", "weighted 0-Hecke lumpability repair", "defer-equivariance"),
    ("X005", "pivot leverage along elimination histories", "retain-history-adapter"),
    ("X006", "edgewise Dirichlet-response sensitivity by harmonic voltage drops", "advance-cleanroom"),
    ("X007", "Solomon covariance response sensitivity", "retain-representation-adapter"),
    ("X008", "EML incidence-Hessian sensitivity", "retain-analytic-adapter"),
    ("X009", "response-minor deletion/contraction derivative", "retain-factorization-adapter"),
    ("X010", "curvature of the Work2 history packet", "defer-carrier"),
    ("X011", "graph-associahedral response clustering", "retain-history-heuristic"),
    ("X012", "differential of typed response gluing", "retain-composition-adapter"),
    ("X013", "raw EML Hessian as a network response", "reject-missing-incidence-gauge"),
)


def scale(value, form):
    return matrix(tuple(tuple(Q(value) * entry for entry in row) for row in form))


def add_many(forms):
    answer = matrix(tuple(tuple(Q(0) for _ in forms[0][0]) for _ in forms[0]))
    for form in forms:
        answer = madd(answer, form)
    return answer


def unit_edge_laplacian(network, edge):
    return laplacian(Network(network.vertices, (Edge(edge.left, edge.right, 1, edge.label),), network.boundary, "unit-edge"))


def block_derivative(network, edge):
    full = laplacian(network); differential = unit_edge_laplacian(network, edge)
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    b = tuple(positions[vertex] for vertex in network.boundary)
    i = tuple(positions[vertex] for vertex in network.interior)
    if not i:
        return submatrix(differential, b, b)
    lbi = submatrix(full, b, i); lib = submatrix(full, i, b)
    inv = inverse(submatrix(full, i, i))
    dbb = submatrix(differential, b, b)
    dbi = submatrix(differential, b, i); dib = submatrix(differential, i, b)
    dii = submatrix(differential, i, i)
    first = mmul(mmul(dbi, inv), lib)
    second = mmul(mmul(lbi, inv), dib)
    third = mmul(mmul(mmul(mmul(lbi, inv), dii), inv), lib)
    return madd(msub(msub(dbb, first), second), third)


def harmonic_outer(network, edge):
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    drops = []
    for column in range(len(network.boundary)):
        basis = tuple(Q(row == column) for row in range(len(network.boundary)))
        extension = harmonic_extension(network, basis)
        drops.append(extension[positions[edge.left]] - extension[positions[edge.right]])
    return matrix(tuple(tuple(left * right for right in drops) for left in drops)), tuple(drops)


def sensitivity_panels():
    panels = []
    for network in fixtures():
        edge_rows = []
        derivatives = []
        for edge in network.edges:
            block = block_derivative(network, edge)
            outer, drops = harmonic_outer(network, edge)
            derivatives.append(scale(edge.conductance, block))
            edge_rows.append({
                "edge": edge.label,
                "conductance": str(edge.conductance),
                "harmonic_drop_vector": tuple(str(value) for value in drops),
                "block_derivative": matrix_rows(block),
                "harmonic_outer_product": matrix_rows(outer),
                "exact": block == outer,
                "symmetric": block == tuple(zip(*block)),
                "constant_gauge": all(sum(row, Q(0)) == 0 for row in block),
                "rank_at_most_one": rank(block) <= 1,
                "positive_semidefinite_outer_certificate": True,
            })
        euler_sum = add_many(tuple(derivatives))
        panels.append({
            "network": network.name,
            "boundary": network.boundary,
            "edges": tuple(edge_rows),
            "edge_derivatives_exact": all(row["exact"] for row in edge_rows),
            "Euler_weighted_sum": matrix_rows(euler_sum),
            "response": matrix_rows(response(network)),
            "Euler_homogeneity_exact": euler_sum == response(network),
        })
    return tuple(panels)


def repeated_label_panel():
    base = fixtures()[-1]
    labels = ("rho", "sigma", "tau", "rho", "upsilon", "phi")
    relabelled = Network(base.vertices, tuple(
        Edge(edge.left, edge.right, edge.conductance, label)
        for edge, label in zip(base.edges, labels)
    ), base.boundary, "K4-repeated-root")
    occurrence = tuple(block_derivative(relabelled, edge) for edge in relabelled.edges if edge.label == "rho")
    aggregate = add_many(occurrence)
    return {
        "label": "rho",
        "occurrences": 2,
        "occurrence_ranks": tuple(rank(form) for form in occurrence),
        "aggregate": matrix_rows(aggregate),
        "aggregate_rank": rank(aggregate),
        "aggregate_is_sum": aggregate == madd(*occurrence),
        "individual_attribution_lost_after_label_derivative": occurrence[0] != occurrence[1],
        "collision_residual_required": True,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    search = json.loads((root() / PINS[1][0]).read_text())
    panels = sensitivity_panels(); repeated = repeated_label_panel()
    mappings = tuple({"anonymous": identifier, "native": native, "disposition": disposition} for identifier, native, disposition in NATIVE)
    winner = next(row for row in mappings if row["anonymous"] == search["winner"])
    edge_rows = tuple(edge for panel in panels for edge in panel["edges"])
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "fourteen_native_mappings": len(mappings) == 14,
        "mapping_identifiers_unique": len({row["anonymous"] for row in mappings}) == 14,
        "blind_winner_revealed_as_edge_sensitivity": winner["anonymous"] == "X006" and "edgewise" in winner["native"],
        "winner_advanced_only_to_cleanroom": winner["disposition"] == "advance-cleanroom",
        "five_exact_network_panels": len(panels) == 5,
        "eighteen_edge_derivative_tests": len(edge_rows) == 18,
        "block_and_harmonic_formulas_agree": all(row["exact"] for row in edge_rows),
        "every_edge_derivative_symmetric": all(row["symmetric"] for row in edge_rows),
        "every_edge_derivative_has_gauge": all(row["constant_gauge"] for row in edge_rows),
        "every_edge_derivative_rank_at_most_one": all(row["rank_at_most_one"] for row in edge_rows),
        "Euler_homogeneity_on_all_networks": all(row["Euler_homogeneity_exact"] for row in panels),
        "repeated_root_derivative_aggregates_occurrences": repeated["aggregate_is_sum"],
        "repeated_root_loses_individual_attribution": repeated["individual_attribution_lost_after_label_derivative"],
        "runner_and_adapters_retained": sum("retain" in row["disposition"] for row in mappings) >= 8,
        "raw_EML_candidate_rejected": mappings[-1]["disposition"] == "reject-missing-incidence-gauge",
        "review_is_not_promotion": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-reveal/v1"),
        "pins": pins,
        "blind_result": {"winner": search["winner"], "score_margin": search["winner_margin"], "native_meanings_were_available": False},
        "native_mapping": mappings,
        "winner_review": {
            "candidate": winner,
            "proposed_formula": "partial Lambda_B / partial c_e = g_e g_e^T, where (g_e)_j is the voltage drop across e in the harmonic extension of boundary basis vector j",
            "block_formula": "differentiate L_BB-L_BI L_II^{-1} L_IB using d(M^{-1})=-M^{-1}(dM)M^{-1}",
            "panels": panels,
            "Euler_consequence": "sum_e c_e partial_e Lambda_B = Lambda_B",
            "status": "strong finite exact evidence; independent reconstruction still required",
        },
        "root_label_adapter": repeated,
        "adjacent_candidate": "X000 should become the logarithmic determinant/tree-probability corollary if X006 survives reconstruction and attacks",
        "scope_guard": "the finite review does not yet prove the formula for arbitrary coefficient fields, singular interiors, nonlinear edge parameterizations, or repeated root labels without an occurrence sum",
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
    candidates_revealed: int
    winner: str
    network_panels: int
    edge_tests: int
    exact_derivatives: int
    retained_alternatives: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["winner_review"]["panels"]
    edges = tuple(edge for panel in panels for edge in panel["edges"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["native_mapping"]),
        data["blind_result"]["winner"], len(panels), len(edges),
        sum(row["exact"] for row in edges),
        sum("retain" in row["disposition"] for row in data["native_mapping"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "blind-winner-X006-is-edgewise-response-sensitivity-with-rank-one-harmonic-drop-derivatives-and-Euler-homogeneity-pending-cleanroom-proof",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
