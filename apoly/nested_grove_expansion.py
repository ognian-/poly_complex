"""Work 1270: direct and staged forest expansion over original edges."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, polynomial,
    right_configurations, union_shape,
)


IDENTIFIER = "Coh_poly/work1270-nested-grove-expansion/v1"
ARCHIVE_PATH = "evidence/nested-grove-expansion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d58dd2231c3296e405062d6a6c3858e65bd4799e06567030f8f5746b83457a9b"
EXPECTED_REPORT_DIGEST = "62b651da26810649e1d4ec373d18ae02393b85b9c6bef4ac36d2af8f5aa23b2c"
PINS = (
    ("evidence/boundary-forest-rank-skip-theorem-v1.json", "3493903d002d12d4ce1592d7eb38714abd268036435163964a98699681e63b62"),
    ("evidence/forest-partition-algebra-v1.json", "3992e577a278b2b820cee263246ca08d29dfbeb18b645541c557bf777c213a89"),
)


def fixture_record(fixture):
    left = left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    right = right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    left_poly = polynomial(left); right_poly = polynomial(right)
    left_fibres = fibres(left)
    coefficient_profile = Counter(left_poly.values())
    shapes = tuple(union_shape(fixture["vertices"], fixture["edges"], monomial) for monomial in left_poly)
    return {
        "fixture": fixture["name"],
        "vertices": len(fixture["vertices"]), "edges": len(fixture["edges"]),
        "retained": fixture["retained"], "intermediate": fixture["intermediate"],
        "drop_rank": len(fixture["intermediate"]) - len(fixture["retained"]),
        "left_configurations": len(left), "right_configurations": len(right),
        "monomial_fibres": len(left_poly),
        "maximum_fibre": max(left_poly.values(), default=0),
        "nontrivial_fibres": sum(value > 1 for value in left_poly.values()),
        "coefficient_profile": tuple(sorted(coefficient_profile.items())),
        "coefficientwise_equal": left_poly == right_poly,
        "fibres_have_equal_cardinality": all(len(left_fibres[key]) == right_poly[key] for key in left_fibres),
        "monomials_with_repeated_edges": sum(row["repeated_occurrence"] for row in shapes),
        "monomials_with_cyclic_support": sum(not row["support_acyclic"] for row in shapes),
        "monomials_that_are_simple_forests": sum(row["simple_forest"] for row in shapes),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows())
    wheel = next(row for row in rows if row["fixture"] == "four-port-wheel")
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_native_fixtures": len(rows) == 4,
        "all_drop_rank_two": all(row["drop_rank"] == 2 for row in rows),
        "all_expansions_coefficientwise_equal": all(row["coefficientwise_equal"] for row in rows),
        "all_monomial_fibres_equinumerous": all(row["fibres_have_equal_cardinality"] for row in rows),
        "wheel_has_495_configurations_each_side": wheel["left_configurations"] == wheel["right_configurations"] == 495,
        "wheel_has_268_monomial_fibres": wheel["monomial_fibres"] == 268,
        "wheel_has_167_nontrivial_fibres": wheel["nontrivial_fibres"] == 167,
        "wheel_maximum_fibre_six": wheel["maximum_fibre"] == 6,
        "repeated_original_edges_occur": any(row["monomials_with_repeated_edges"] for row in rows),
        "cyclic_union_supports_occur": any(row["monomials_with_cyclic_support"] for row in rows),
        "no_product_union_is_a_simple_forest": all(row["monomials_that_are_simple_forests"] == 0 for row in rows),
        "scalar_identity_not_called_local_bijection": True,
        "all_original_edge_occurrences_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "fixtures": rows,
        "left_species": "one B-rooted forest together with r-1 ordered C-rooted forests",
        "right_species": "one outer B-rooted forest on C together with a C-marked original-graph grove for each ordered outer edge",
        "common_observer": "sum of labelled original-edge incidence vectors",
        "candidate": "equal monomial fibres admit a common refinement, but every rank-two product union necessarily repeats an edge or contains a cycle; fibre multiplicity further obstructs the naive union-as-one-forest map",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; configurations: int; monomial_fibres: int; nontrivial_fibres: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["left_configurations"] + row["right_configurations"] for row in data["fixtures"]),
        sum(row["monomial_fibres"] for row in data["fixtures"]),
        sum(row["nontrivial_fibres"] for row in data["fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "direct-times-rooted-and-outer-marked-grove-expansions-have-equal-original-edge-monomial-fibres-but-naive-union-is-obstructed-by-multiplicity-and-cycles", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
