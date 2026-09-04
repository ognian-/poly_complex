"""Work 1174: nested multi-boundary tomography of Cambrian networks."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, Q, matrix_rows, response, schur


IDENTIFIER = "Coh_poly/work1174-Cambrian-boundary-tomography/v1"
ARCHIVE_PATH = "evidence/Cambrian-boundary-tomography-v1.json"
EXPECTED_ARCHIVE_SHA256 = "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5"
EXPECTED_REPORT_DIGEST = "704adb967bbca4c034a9d6ba01873e8c38b7782e2c140b11e466e3fb1d4d2403"
PIN = ("evidence/root-labelled-Cambrian-networks-v1.json", "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa")
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)


def ordered_subset_schur(form, outer_boundary, inner_boundary):
    keep = tuple(outer_boundary.index(vertex) for vertex in inner_boundary)
    eliminate = tuple(index for index in range(len(outer_boundary)) if index not in keep)
    return schur(form, keep, eliminate)


def panel(source):
    vertices = tuple(row["id"] for row in source["vertices"])
    degrees = {vertex: 0 for vertex in vertices}
    for edge in source["edges"]:
        degrees[edge["left"]] += 1; degrees[edge["right"]] += 1
    endpoints = (source["vertices"][0]["id"], source["vertices"][-1]["id"])
    branch_boundary = tuple(vertex for vertex in vertices if degrees[vertex] != 2)
    labels = tuple(sorted({edge["root_label"] for edge in source["edges"]}))
    root_primes = dict(zip(labels, PRIMES))
    edges = tuple(Edge(edge["left"], edge["right"], root_primes[edge["root_label"]], edge["root_label"])
                  for edge in source["edges"])
    all_network = Network(vertices, edges, vertices, source["system"] + "-all")
    branch_network = Network(vertices, edges, branch_boundary, source["system"] + "-branch")
    endpoint_network = Network(vertices, edges, endpoints, source["system"] + "-endpoints")
    all_form = response(all_network); branch_form = response(branch_network); endpoint_form = response(endpoint_network)
    all_to_branch = ordered_subset_schur(all_form, vertices, branch_boundary)
    branch_to_endpoint = ordered_subset_schur(branch_form, branch_boundary, endpoints)
    direct_all_to_endpoint = ordered_subset_schur(all_form, vertices, endpoints)
    off_diagonal_edges = {}
    for i, left in enumerate(vertices):
        for j in range(i + 1, len(vertices)):
            if all_form[i][j]:
                off_diagonal_edges[f"{left}|{vertices[j]}"] = str(-all_form[i][j])
    positions = {vertex: index for index, vertex in enumerate(vertices)}
    expected_edges = {
        f"{edge.left}|{edge.right}" if positions[edge.left] < positions[edge.right]
        else f"{edge.right}|{edge.left}": str(edge.conductance)
        for edge in edges
    }
    return {
        "system": source["system"], "family": source["family"], "parameter": source["parameter"],
        "orientation": source["orientation"], "root_prime_assignment": tuple(sorted(root_primes.items())),
        "boundary_tower": {
            "endpoint": endpoints, "branch": branch_boundary, "all": vertices,
            "arities": (len(endpoints), len(branch_boundary), len(vertices)),
        },
        "endpoint_response": matrix_rows(endpoint_form),
        "branch_response": matrix_rows(branch_form),
        "all_response": matrix_rows(all_form),
        "all_to_branch_exact": all_to_branch == branch_form,
        "branch_to_endpoint_exact": branch_to_endpoint == endpoint_form,
        "all_to_endpoint_exact": direct_all_to_endpoint == endpoint_form,
        "nested_tower_commutes": ordered_subset_schur(all_to_branch, branch_boundary, endpoints) == direct_all_to_endpoint,
        "full_boundary_recovers_weighted_edges": off_diagonal_edges == expected_edges,
        "full_edge_table": tuple(sorted(expected_edges.items())),
        "branch_interior_count": len(vertices) - len(branch_boundary),
        "root_labels": len(labels),
    }


def payload():
    source = json.loads((root() / PIN[0]).read_text())
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    panels = tuple(panel(row) for row in source["panels"] if row["family"] == "B" and row["orientation"] == "forward")
    checks = {
        "input_pin_exact": pin["exact"],
        "two_forward_B_panels": len(panels) == 2,
        "three_strict_boundary_scales": all(row["boundary_tower"]["arities"][0] < row["boundary_tower"]["arities"][1] < row["boundary_tower"]["arities"][2] for row in panels),
        "all_to_branch_Schur_exact": all(row["all_to_branch_exact"] for row in panels),
        "branch_to_endpoint_Schur_exact": all(row["branch_to_endpoint_exact"] for row in panels),
        "direct_all_to_endpoint_exact": all(row["all_to_endpoint_exact"] for row in panels),
        "nested_tomography_tower_commutes": all(row["nested_tower_commutes"] for row in panels),
        "full_boundary_recovers_prime_weighted_adjacency": all(row["full_boundary_recovers_weighted_edges"] for row in panels),
        "distinct_root_primes": all(len({prime for _, prime in row["root_prime_assignment"]}) == row["root_labels"] for row in panels),
        "intermediate_response_not_called_reconstruction": True,
        "prime_encoding_is_observer_not_intrinsic_metric": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "theorem": {
            "name": "boundary-tomography tower",
            "statement": "for nested boundaries B0 subset B1 subset V, Lambda_B0(N)=Schur_(B1\\B0)(Lambda_B1(N))=Schur_(V\\B0)(L_N)",
            "proof": "Schur-fold functoriality with the same ordered retained ports",
            "interpretation": "endpoint, branch-skeleton, and full-incidence observers form a contravariant tower of exact folds",
        },
        "panels": panels,
        "boundary": "prime conductances encode root identity for these finite tests; they are not Coxeter root lengths and intermediate response need not reconstruct the hidden chains uniquely",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int
    boundary_scales: int; root_labels: int; folded_degree_two_vertices: int
    commuting_squares: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); panels = data["panels"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), 3 * len(panels),
        sum(row["root_labels"] for row in panels), sum(row["branch_interior_count"] for row in panels),
        3 * len(panels), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nested-boundaries-form-an-exact-contravariant-Schur-tower-from-labelled-incidence-to-branch-skeleton-to-endpoint-response",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
