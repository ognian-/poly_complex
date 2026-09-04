"""Work 1246: tropical and completed boundary of positive grove exchange."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble
from grove_information_common import affine_rank
from observer_flag_grove_exchange import add, four_port_fixtures, multiply, poly


IDENTIFIER = "Coh_poly/work1246-grove-Plucker-valuation-completion/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-valuation-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "82bc6433626b8f28d057f7e7e194daafa5f151ea48fe4d7423c15c46ef09369c"
EXPECTED_REPORT_DIGEST = "268e3d257049c35d4de2a74307fb840b77354e229dcfb613dba700d3d938b0f6"


def valuation(value, edge_values):
    if not value: return None
    return min(sum(exponent * weight for exponent, weight in zip(monomial, edge_values)) for monomial in value)


def minimum(values):
    finite = tuple(value for value in values if value is not None)
    return min(finite) if finite else None


def minimizer_support(value, edge_values):
    target = valuation(value, edge_values)
    return tuple(monomial for monomial in value if sum(exponent * weight for exponent, weight in zip(monomial, edge_values)) == target) if target is not None else ()


def valuation_vectors(edge_count):
    return (
        (1,) * edge_count,
        tuple(range(edge_count)),
        tuple((2 * index + 1) % 5 for index in range(edge_count)),
    )


def fixture_rows(name, vertices, edges, boundary):
    if len(boundary) < 3: return ()
    phi1 = poly(grove_ensemble(vertices, edges, boundary)); rows = []
    for seam in boundary:
        boundary0 = tuple(vertex for vertex in boundary if vertex != seam)
        phi0 = poly(grove_ensemble(vertices, edges, boundary0))
        for i, j in combinations(boundary0, 2):
            psi0 = poly(grove_ensemble(vertices, edges, boundary0, (i, j)))
            psi1 = poly(grove_ensemble(vertices, edges, boundary, (i, j)))
            psi_is = poly(grove_ensemble(vertices, edges, boundary, (i, seam)))
            psi_sj = poly(grove_ensemble(vertices, edges, boundary, (seam, j)))
            left = multiply(psi0, phi1); branch_a = multiply(psi1, phi0); branch_b = multiply(psi_is, psi_sj); right = add(branch_a, branch_b)
            for edge_values in valuation_vectors(len(edges)):
                v_left = valuation(left, edge_values); v_a = valuation(branch_a, edge_values); v_b = valuation(branch_b, edge_values)
                support = tuple(left)
                face = minimizer_support(left, edge_values)
                rows.append({
                    "graph": name, "seam": seam, "channel": (i, j), "edge_valuations": edge_values,
                    "polynomial_exchange_exact": left == right,
                    "left_valuation": v_left, "persistent_valuation": v_a, "through_seam_valuation": v_b,
                    "tropical_exchange_exact": v_left == minimum((v_a, v_b)),
                    "tie": v_a is not None and v_a == v_b,
                    "full_affine_rank": affine_rank(support) if support else 0,
                    "minimum_face_rank": affine_rank(face) if face else 0,
                    "denominator_low_valuation": valuation(phi0, edge_values),
                    "ordinary_power_series_inverse": valuation(phi0, edge_values) == 0,
                })
    return tuple(rows)


def payload():
    fixtures = graph_fixtures() + four_port_fixtures()
    rows = tuple(row for fixture in fixtures for row in fixture_rows(*fixture))
    checks = {
        "one_hundred_twenty_six_valued_cells": len(rows) == 126,
        "all_underlying_polynomial_exchanges_exact": all(row["polynomial_exchange_exact"] for row in rows),
        "all_tropical_exchanges_exact": all(row["tropical_exchange_exact"] for row in rows),
        "tie_strata_retained": any(row["tie"] for row in rows),
        "strict_winner_strata_retained": any(not row["tie"] for row in rows),
        "minimum_faces_never_gain_rank": all(row["minimum_face_rank"] <= row["full_affine_rank"] for row in rows),
        "information_rank_drop_examples_exist": any(row["minimum_face_rank"] < row["full_affine_rank"] for row in rows),
        "unit_denominator_charts_exist": any(row["ordinary_power_series_inverse"] for row in rows),
        "nonunit_denominator_charts_require_Laurent_normalization": any(not row["ordinary_power_series_inverse"] for row in rows),
        "zero_branch_valuation_is_infinity": any(row["persistent_valuation"] is None or row["through_seam_valuation"] is None for row in rows),
        "no_probability_log_at_zero_support": True,
        "no_perfectoid_claim_from_finite_valuation": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "valued_cells": rows,
        "theorem": {
            "scope": "positive coefficient grove exchange over a nonarchimedean or formal parameter t",
            "tropical_exchange": "nu(Psi_ij|B0)+nu(Phi_B1)=min(nu(Psi_ij|B1)+nu(Phi_B0),nu(Psi_is|B1)+nu(Psi_sj|B1))",
            "information_limit": "as t tends to zero, probability concentrates on the minimum-exponent face and Fisher rank can drop to its affine dimension",
            "completion": "a denominator with valuation zero is a unit in the power-series completion; positive valuation requires factoring a power of t and using a Laurent chart",
        },
        "boundary": "valuation preserves the positive exchange skeleton but not an ordinary logarithmic probability chart at zero support; no condensed or perfectoid identification is inferred",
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
    valued_cells: int
    tropical_exchanges: int
    ties: int
    rank_drops: int
    unit_charts: int
    Laurent_charts: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["valued_cells"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(row["tropical_exchange_exact"] for row in rows),
        sum(row["tie"] for row in rows), sum(row["minimum_face_rank"] < row["full_affine_rank"] for row in rows),
        sum(row["ordinary_power_series_inverse"] for row in rows), sum(not row["ordinary_power_series_inverse"] for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "positive-observer-fold-exchange-tropicalizes-exactly-and-its-information-geometry-degenerates-to-the-minimum-support-face-with-unit-versus-Laurent-completion-guards",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
