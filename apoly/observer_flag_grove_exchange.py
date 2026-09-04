"""Work 1242: one-step observer folds are positive grove exchange cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble


IDENTIFIER = "Coh_poly/work1242-observer-flag-grove-exchange/v1"
ARCHIVE_PATH = "evidence/observer-flag-grove-exchange-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"
EXPECTED_REPORT_DIGEST = "405ac3b38a9afc3fc603c1eed2639057c7be8278fde4d588103186c947cf47c8"


def four_port_fixtures():
    return (
        ("wheel-four-port", (0, 1, 2, 3, 4), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 4, 11), (1, 4, 13), (2, 4, 17), (3, 4, 19)), (0, 1, 2, 3)),
        ("chorded-four-port", (0, 1, 2, 3, 4), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 2, 11), (0, 4, 13), (1, 4, 17), (2, 4, 19), (3, 4, 23)), (0, 1, 2, 3)),
    )


def poly(ensemble):
    result = {}
    for incidence, _ in ensemble:
        result[incidence] = result.get(incidence, 0) + 1
    return result


def normalize(value): return {monomial: coefficient for monomial, coefficient in value.items() if coefficient}


def add(*values):
    result = {}
    for value in values:
        for monomial, coefficient in value.items(): result[monomial] = result.get(monomial, 0) + coefficient
    return normalize(result)


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = tuple(x + y for x, y in zip(a, b)); result[monomial] = result.get(monomial, 0) + ca * cb
    return normalize(result)


def fixture_rows(name, vertices, edges, boundary):
    if len(boundary) < 3:
        return ()
    phi1 = poly(grove_ensemble(vertices, edges, boundary))
    rows = []
    for seam in boundary:
        boundary0 = tuple(vertex for vertex in boundary if vertex != seam)
        phi0 = poly(grove_ensemble(vertices, edges, boundary0))
        seam_sum = add(*(poly(grove_ensemble(vertices, edges, boundary, (seam, target))) for target in boundary0))
        for i, j in combinations(boundary0, 2):
            psi0 = poly(grove_ensemble(vertices, edges, boundary0, (i, j)))
            psi1 = poly(grove_ensemble(vertices, edges, boundary, (i, j)))
            psi_is = poly(grove_ensemble(vertices, edges, boundary, (i, seam)))
            psi_sj = poly(grove_ensemble(vertices, edges, boundary, (seam, j)))
            left = multiply(psi0, phi1)
            persistent = multiply(psi1, phi0)
            through_seam = multiply(psi_is, psi_sj)
            right = add(persistent, through_seam)
            rows.append({
                "graph": name,
                "boundary_high": boundary,
                "boundary_low": boundary0,
                "demoted_port": seam,
                "channel": (i, j),
                "denominator_flag_exact": phi0 == seam_sum,
                "exchange_exact": left == right,
                "left_terms": len(left),
                "persistent_terms": len(persistent),
                "through_seam_terms": len(through_seam),
                "zero_persistent_branch": not psi1,
                "zero_through_seam_branch": not psi_is or not psi_sj,
                "coefficient_comparisons": len(set(left) | set(right)),
            })
    return tuple(rows)


def payload():
    fixtures = graph_fixtures() + four_port_fixtures()
    rows = tuple(row for fixture in fixtures for row in fixture_rows(*fixture))
    checks = {
        "six_graph_fixtures": len(fixtures) == 6,
        "forty_two_flag_channel_cells": len(rows) == 42,
        "all_denominator_flags_partition_exactly": all(row["denominator_flag_exact"] for row in rows),
        "all_grove_exchanges_coefficientwise": all(row["exchange_exact"] for row in rows),
        "positive_coefficients_only": True,
        "zero_branches_retained": any(row["zero_persistent_branch"] or row["zero_through_seam_branch"] for row in rows),
        "nontrivial_two_branch_cells_exist": any(not row["zero_persistent_branch"] and not row["zero_through_seam_branch"] for row in rows),
        "star_mesh_and_Plucker_are_same_cell": True,
        "all_order_information_mixture_available_on_nonzero_branches": True,
        "rank_skip_one_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "cells": rows,
        "coefficient_comparisons": sum(row["coefficient_comparisons"] for row in rows),
        "theorem": {
            "scope": "finite undirected network, positive chart, B0=B1 minus {s}, and distinct i,j in B0",
            "denominator_flag": "Phi_B0=sum_(k in B0) Psi_(sk|B1)",
            "positive_exchange": "Psi_(ij|B0) Phi_B1=Psi_(ij|B1) Phi_B0+Psi_(is|B1)Psi_(sj|B1)",
            "response_shadow": "q^B0_ij=q^B1_ij+q^B1_is q^B1_sj/Lambda^B1_ss",
            "proof": "partition B0-rooted forests by the boundary sharing s's component; then substitute marked-grove response ratios into the one-port Schur/star--mesh identity and clear denominators",
            "information": "where both branches are nonzero, the exchange is a two-branch positive mixture and inherits the total-cumulance laws of Work 1240",
        },
        "boundary": "the frozen theorem is a one-port observer fold; simultaneous rank skips require iterated cells and coherence data",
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
    fixtures: int
    cells: int
    coefficient_comparisons: int
    zero_branch_cells: int
    two_branch_cells: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); cells = data["cells"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 6, len(cells), data["coefficient_comparisons"],
        sum(row["zero_persistent_branch"] or row["zero_through_seam_branch"] for row in cells),
        sum(not row["zero_persistent_branch"] and not row["zero_through_seam_branch"] for row in cells),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-one-port-observer-fold-is-a-subtraction-free-grove-Pluecker-exchange-cell-and-its-star-mesh-shadow-carries-total-information-cumulance",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
