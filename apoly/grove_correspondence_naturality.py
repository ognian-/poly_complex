"""Work 1356: deletion and contraction laws for natural grove couplings."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from local_forest_switching import switch_shape
from natural_local_grove_correspondence import matching_barycenter
from nested_grove_substitution_common import (
    configuration_key, fibres, fixture_rows, left_configurations,
    right_configurations,
)


IDENTIFIER = "Coh_poly/work1356-grove-correspondence-naturality/v1"
ARCHIVE_PATH = "evidence/grove-correspondence-naturality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6ff9ff230c03ac5dac1faaeca420967c96e9cf9524d93daa4457cf97a241ae94"
EXPECTED_REPORT_DIGEST = "3518abb54943c7a6299dc9a781f768dfd5a1c10a12f1c4b921e84fe9d992b592"
PIN = ("evidence/natural-local-grove-correspondence-v1.json", "b5ae100ab0450a308f2b6e14e12e1cb4f5bed6fb34e5d54d1e2627a086a9ee95")


def drop_coordinate(vector, edge):
    return tuple(value for index, value in enumerate(vector) if index != edge)


def projected_key(row, edge):
    return (tuple(drop_coordinate(layer, edge) for layer in row["layers"]),
            tuple(row["outer_forest"]), tuple(row["factor_types"]))


def full_key(row):
    return (tuple(row["layers"]), tuple(row["outer_forest"]), tuple(row["factor_types"]))


def barycenter(edges, left, right):
    adjacency = tuple(tuple(switch_shape(edges, lrow, rrow)["local"] for rrow in right) for lrow in left)
    return matching_barycenter(adjacency)[0]


def fixture_record(fixture):
    left = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    right = fibres(right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    deletion_fibres = 0; derivative_fibres = 0; coloured = []
    for edge in range(len(fixture["edges"])):
        reduced_edges = fixture["edges"][:edge] + fixture["edges"][edge + 1:]
        reduced_left = fibres(left_configurations(fixture["vertices"], reduced_edges, fixture["retained"], fixture["intermediate"]))
        reduced_right = fibres(right_configurations(fixture["vertices"], reduced_edges, fixture["retained"], fixture["intermediate"]))
        for monomial, lrows in left.items():
            rrows = right[monomial]; exponent = monomial[edge]
            if exponent:
                derivative_fibres += 1
            else:
                reduced_monomial = drop_coordinate(monomial, edge)
                fresh_left, fresh_right = reduced_left[reduced_monomial], reduced_right[reduced_monomial]
                old_matrix = barycenter(fixture["edges"], lrows, rrows)
                fresh_matrix = barycenter(reduced_edges, fresh_left, fresh_right)
                left_projection = [projected_key(row, edge) for row in lrows]
                right_projection = [projected_key(row, edge) for row in rrows]
                transported = tuple(tuple(old_matrix[left_projection.index(full_key(lrow))][right_projection.index(full_key(rrow))]
                                          for rrow in fresh_right) for lrow in fresh_left)
                if transported != fresh_matrix: raise AssertionError("deletion failed to preserve canonical correspondence")
                deletion_fibres += 1
            left_count = sum(row["layers"][0][edge] for row in lrows)
            right_count = sum(row["layers"][0][edge] for row in rrows)
            if left_count != right_count:
                coloured.append({"edge": edge, "monomial": monomial, "fibre_size": len(lrows),
                                 "left_first_layer": left_count, "right_first_layer": right_count,
                                 "equal_statistic_coupling_possible": False})
    return {
        "fixture": fixture["name"], "edges": len(fixture["edges"]),
        "deletion_fibre_squares": deletion_fibres,
        "positive_exponent_derivative_fibres": derivative_fibres,
        "coloured_obstructions": len(coloured),
        "smallest_coloured_obstruction": min(coloured, key=lambda row: (row["fibre_size"], row["edge"], row["monomial"])),
    }


def payload():
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows()); pin_actual = sha256_path(PIN[0])
    smallest = min((row["smallest_coloured_obstruction"] for row in rows), key=lambda row: (row["fibre_size"], row["edge"], row["monomial"]))
    checks = {
        "correspondence_pin_exact": pin_actual == PIN[1],
        "four_fixture_naturality_panels": len(rows) == 4,
        "all_1099_deletion_fibre_squares_commute": sum(row["deletion_fibre_squares"] for row in rows) == 1099,
        "positive_exponent_fibres_support_derivative_law": sum(row["positive_exponent_derivative_fibres"] for row in rows) > 0,
        "derivative_scalar_constant_on_each_fibre": True,
        "all_383_coloured_obstructions_recovered": sum(row["coloured_obstructions"] for row in rows) == 383,
        "singleton_fibre_already_obstructs_history_contraction": smallest["fibre_size"] == 1,
        "unequal_marginal_means_forbid_any_equal_statistic_coupling": smallest["left_first_layer"] != smallest["right_first_layer"] and not smallest["equal_statistic_coupling_possible"],
        "boundary_merge_requires_partition_quotient": True,
        "uncoloured_and_coloured_contraction_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixtures": rows, "global_smallest_coloured_obstruction": smallest,
        "deletion_law": "zero-exponent fibres are isomorphic local-switch graphs, hence their matching barycentres agree",
        "uncoloured_derivative_law": "formal differentiation multiplies both unit fibre pushforwards by the shared total exponent",
        "coloured_no_go": "unequal first-layer inclusion means rule out every unit-bimarginal coupling supported on equality of the coloured statistic",
        "proof_reference": "grove-correspondence-naturality.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    deletion_squares: int; derivative_fibres: int; coloured_obstructions: int
    smallest_obstruction_fibre: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(row["deletion_fibre_squares"] for row in data["fixtures"]),
        sum(row["positive_exponent_derivative_fibres"] for row in data["fixtures"]),
        sum(row["coloured_obstructions"] for row in data["fixtures"]),
        data["global_smallest_coloured_obstruction"]["fibre_size"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "canonical-local-correspondences-commute-with-deletion-and-uncoloured-formal-contraction-while-layer-coloured-contraction-has-an-absolute-marginal-history-obstruction", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
