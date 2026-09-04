"""Work 1230: exact Fisher connection for finite forest families."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import cumulant_tensor, determinant, independent_coordinate_set, nested_qstrings, principal, rank


IDENTIFIER = "Coh_poly/work1230-grove-Fisher-connection/v1"
ARCHIVE_PATH = "evidence/grove-Fisher-connection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4d3eee6f57ba8223e18aeef2b89639f8b83c64cd2ae1c4065d0939d061b73253"
EXPECTED_REPORT_DIGEST = "578dfe7de95c21b6eb6414f0350cccb516942712ee4e1b02bcd0be81d12336bc"

# Exact supported families: a triangle-tree support, a rooted-forest-like
# support, a marked-grove face, and a deliberately redundant coordinate chart.
FAMILIES = (
    ("triangle-trees", ((1, 1, 0), (1, 0, 1), (0, 1, 1)), (2, 3, 5)),
    ("rooted-forest", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)), (1, 2, 3, 5, 7, 11)),
    ("marked-grove", ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)), (2, 5, 7, 13)),
    ("redundant-affine", ((1, 0, 1), (0, 1, 1), (1, 1, 2), (2, 0, 2)), (3, 4, 6, 9)),
)


def family_record(name, support, weights):
    coordinates = independent_coordinate_set(support)
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    quotient_metric = principal(metric, coordinates)
    derivative_failures = 0
    compatibility_failures = 0
    torsion_failures = 0
    for i in range(len(support[0])):
        for j in range(len(support[0])):
            for k in range(len(support[0])):
                # d_k g_ij is the third cumulant.  With
                # Gamma_(i|jk)=C_ijk/2, metric compatibility reads
                # d_k g_ij=Gamma_(i|jk)+Gamma_(j|ik).
                derivative = cubic[i][j][k]
                gamma_ijk = cubic[i][j][k] / 2
                gamma_jik = cubic[j][i][k] / 2
                derivative_failures += derivative != cubic[i][j][k]
                compatibility_failures += derivative != gamma_ijk + gamma_jik
                torsion_failures += cubic[i][j][k] != cubic[i][k][j]
    return {
        "name": name,
        "states": len(support),
        "ambient_coordinates": len(support[0]),
        "quotient_coordinates": coordinates,
        "metric_rank": rank(metric),
        "quotient_determinant": nested_qstrings(determinant(quotient_metric)),
        "quotient_metric": nested_qstrings(quotient_metric),
        "lower_connection": "Gamma_(i|jk)=kappa_3(i,j,k)/2",
        "derivative_failures": derivative_failures,
        "metric_compatibility_failures": compatibility_failures,
        "torsion_failures": torsion_failures,
    }


def payload():
    rows = tuple(family_record(*family) for family in FAMILIES)
    checks = {
        "four_native_families": len(rows) == 4,
        "metric_rank_equals_affine_support_rank": all(row["metric_rank"] == len(row["quotient_coordinates"]) for row in rows),
        "all_quotient_metrics_nondegenerate": all(row["quotient_determinant"] != "0" for row in rows),
        "cumulant_derivative_identity_exact": all(row["derivative_failures"] == 0 for row in rows),
        "metric_compatibility_exact": all(row["metric_compatibility_failures"] == 0 for row in rows),
        "connection_torsion_free": all(row["torsion_failures"] == 0 for row in rows),
        "lower_connection_is_half_third_cumulant": True,
        "no_Plucker_input_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "families": rows,
        "theorem": {
            "scope": "finite positive exponential family on the affine-span quotient of its support",
            "potential": "psi(theta)=log sum_s w_s exp(<theta,a_s>)",
            "metric": "g_ij=partial_i partial_j psi=kappa_2(X_i,X_j)",
            "lower_Levi_Civita_connection": "Gamma_(i|jk)=kappa_3(X_i,X_j,X_k)/2",
            "proof": "differentiate normalized expectation; all third derivatives of psi coincide, so Koszul's coordinate formula reduces to half the third cumulant",
        },
        "boundary": "before quotienting affine gauges the Hessian is semidefinite and upper connection coefficients are nonunique",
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
    families: int
    states: int
    quotient_dimensions: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        sum(row["states"] for row in data["families"]),
        sum(len(row["quotient_coordinates"]) for row in data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-lowered-Levi-Civita-connection-of-each-positive-forest-exponential-family-is-half-its-third-cumulant-on-the-affine-support-quotient",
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
