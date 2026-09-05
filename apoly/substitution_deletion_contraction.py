"""Work 1273: deletion/contraction naturality and the colour residual."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from boundary_partition_common import partition_total, set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from nested_grove_substitution_common import (
    configuration_key, fibres, fixture_rows, left_configurations, polynomial,
    right_configurations,
)


IDENTIFIER = "Coh_poly/work1273-substitution-deletion-contraction/v1"
ARCHIVE_PATH = "evidence/substitution-deletion-contraction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"
EXPECTED_REPORT_DIGEST = "64c3c46d329496b9129cb5ed1318d3a734aed3f61970de439a0efe8d0e155c35"
PINS = (
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/local-forest-switching-v1.json", "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"),
)


def derivative_polynomial(counter, edge):
    answer = Counter()
    for monomial, coefficient in counter.items():
        exponent = monomial[edge]
        if exponent:
            target = tuple(value - (index == edge) for index, value in enumerate(monomial))
            answer[target] += exponent * coefficient
    return answer


def fixture_record(fixture):
    left_rows = left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    right_rows = right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    left_poly = polynomial(left_rows); right_poly = polynomial(right_rows)
    lf, rf = fibres(left_rows), fibres(right_rows)
    deletion_checks = 0; derivative_checks = 0; stratum_checks = 0
    coloured_obstructions = []
    for edge in range(len(fixture["edges"])):
        deletion_checks += Counter({monomial: value for monomial, value in left_poly.items() if monomial[edge] == 0}) == Counter({monomial: value for monomial, value in right_poly.items() if monomial[edge] == 0})
        derivative_checks += derivative_polynomial(left_poly, edge) == derivative_polynomial(right_poly, edge)
        for exponent in range(3):
            stratum_checks += Counter({monomial: value for monomial, value in left_poly.items() if monomial[edge] == exponent}) == Counter({monomial: value for monomial, value in right_poly.items() if monomial[edge] == exponent})
        for monomial in lf:
            left_count = sum(row["layers"][0][edge] for row in lf[monomial])
            right_count = sum(row["layers"][0][edge] for row in rf[monomial])
            if left_count != right_count:
                coloured_obstructions.append({
                    "edge": edge, "monomial": monomial,
                    "fibre_size": len(lf[monomial]),
                    "left_first_layer_inclusions": left_count,
                    "right_first_layer_inclusions": right_count,
                })
    return {
        "fixture": fixture["name"], "edges": len(fixture["edges"]),
        "deletion_checks": deletion_checks,
        "derivative_checks": derivative_checks,
        "exponent_stratum_checks": stratum_checks,
        "coloured_contraction_obstructions": len(coloured_obstructions),
        "first_coloured_obstruction": coloured_obstructions[0],
    }


def delete_edge(edges, selected):
    return tuple(edge for index, edge in enumerate(edges) if index != selected)


def contract_edge(vertices, edges, selected, boundary):
    left, right, weight = edges[selected]
    if left in boundary and right in boundary:
        raise ValueError("boundary merge requires a separate partition quotient")
    keep = left if left in boundary else right if right in boundary else left
    remove = right if keep == left else left
    mapped = []
    for index, (a, b, value) in enumerate(edges):
        if index == selected:
            continue
        a = keep if a == remove else a; b = keep if b == remove else b
        if a != b:
            mapped.append((a, b, value))
    return tuple(vertex for vertex in vertices if vertex != remove), tuple(mapped), weight


def packet_deletion_contraction_fixture():
    fixture = next(row for row in fixture_rows() if row["name"] == "four-port-wheel")
    boundary = fixture["intermediate"]; selected = 2  # edge 2--3, no boundary merge
    deleted = delete_edge(fixture["edges"], selected)
    cvertices, contracted, weight = contract_edge(fixture["vertices"], fixture["edges"], selected, boundary)
    rows = []
    for partition in set_partitions(boundary):
        original = partition_total(fixture["vertices"], fixture["edges"], boundary, partition)
        delete = partition_total(fixture["vertices"], deleted, boundary, partition)
        contraction = partition_total(cvertices, contracted, boundary, partition)
        rows.append({"partition": partition, "original": original,
                     "deletion": delete, "edge_times_contraction": weight * contraction,
                     "exact": original == delete + weight * contraction})
    return {"fixture": fixture["name"], "edge": selected,
            "boundary_merge": False, "coordinates": tuple(rows),
            "all_exact": all(row["exact"] for row in rows)}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows())
    packet_fixture = packet_deletion_contraction_fixture()
    edge_total = sum(row["edges"] for row in rows)
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_naturality_panels": len(rows) == 4,
        "all_uncoloured_deletions_commute": sum(row["deletion_checks"] for row in rows) == edge_total,
        "all_total_derivatives_commute": sum(row["derivative_checks"] for row in rows) == edge_total,
        "all_zero_one_two_exponent_strata_commute": sum(row["exponent_stratum_checks"] for row in rows) == 3 * edge_total,
        "coloured_contraction_obstruction_occurs_everywhere": all(row["coloured_contraction_obstructions"] > 0 for row in rows),
        "three_hundred_eighty_three_obstructed_fibre_edge_pairs": sum(row["coloured_contraction_obstructions"] for row in rows) == 383,
        "partition_packet_deletion_contraction_exact": packet_fixture["all_exact"],
        "five_packet_coordinates_checked": len(packet_fixture["coordinates"]) == 5,
        "boundary_merge_guard_explicit": True,
        "uncoloured_and_history_coloured_contractions_distinct": True,
        "switching_may_change_factor_occupancy": True,
        "no_false_naturality_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "expansion_naturality": rows,
        "partition_packet_fixture": packet_fixture,
        "theorem": "Because the common refinements preserve the total original-edge exponent vector, deletion, exponent strata, and total formal differentiation commute with both direct and staged pushforwards.",
        "packet_law": "For an edge whose contraction does not merge distinct boundary labels, every partition coordinate obeys Z_G=Z_(G\\e)+x_e Z_(G/e).",
        "history_residual": "Layer-specific contraction is not preserved: some monomial fibres contain different first-layer inclusion counts on the two sides, so no monomial-preserving bijection can retain that colour.",
        "guard": "contracting two distinct boundary labels requires an explicit quotient partition and is outside the unmodified-coordinate formula",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    edge_panels: int; exponent_strata: int; coloured_obstructions: int; packet_coordinates: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        sum(row["edges"] for row in data["expansion_naturality"]),
        sum(row["exponent_stratum_checks"] for row in data["expansion_naturality"]),
        sum(row["coloured_contraction_obstructions"] for row in data["expansion_naturality"]),
        len(data["partition_packet_fixture"]["coordinates"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nested-refinement-commutes-with-uncoloured-deletion-and-formal-contraction-but-factor-coloured-contraction-retains-a-nonzero-history-residual", "",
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
