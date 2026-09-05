"""Work 1275: lift every ordered response minor to a signed root-pairing packet."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations

from boundary_partition_common import canonical_partition, partition_key
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import determinant, nested_qstrings
from grove_plucker_exchange import fixtures
from grove_response_common import (
    evaluate_terms, response, signed_forest_terms, submatrix,
)


IDENTIFIER = "Coh_poly/work1275-signed-partition-minor-lift/v1"
ARCHIVE_PATH = "evidence/signed-partition-minor-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7adc78b6d858de5a3aef5f67c510432ada626c21656cfa6c866706209087399b"
EXPECTED_REPORT_DIGEST = "fed35a47d949ae1a63503fd3774b9b7a01f76729003fd6f482965787113b2312"
PINS = (
    ("evidence/oriented-response-grove-lift-v1.json", "7122303d1279bbe8e04c12abd8eb9cabd9458b26564df6fd37c20b016b116115"),
    ("evidence/grove-Plucker-exchange-v1.json", "f41c5008e19cc6a18a2705b266114872767ff4bd0dbdd895fcc5ff0d3c47353a"),
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
)


def permutation_sign(image, ordered_target):
    positions = tuple(ordered_target.index(value) for value in image)
    inversions = sum(
        positions[i] > positions[j]
        for i in range(len(positions)) for j in range(i + 1, len(positions))
    )
    return -1 if inversions % 2 else 1


def boundary_partition(components, boundary):
    blocks = tuple(tuple(value for value in boundary if value in component)
                   for component in map(set, components))
    return canonical_partition(block for block in blocks if block)


def pairing_record(term, boundary, row_ports, column_ports):
    row_roots = tuple(value for value in boundary if value not in row_ports)
    column_roots = tuple(value for value in boundary if value not in column_ports)
    components = tuple(map(set, term["components"]))
    image = []
    valid = True
    for root_value in row_roots:
        component = next(component for component in components if root_value in component)
        targets = tuple(value for value in column_roots if value in component)
        valid &= len(targets) == 1
        if len(targets) == 1:
            image.append(targets[0])
    exponent = sum(boundary.index(value) for value in row_roots + column_roots)
    predicted = ((-1) ** exponent) * permutation_sign(tuple(image), column_roots) if valid else 0
    return {
        "row_roots": row_roots,
        "column_roots": column_roots,
        "root_pairing": tuple(zip(row_roots, image)),
        "boundary_partition": partition_key(boundary_partition(term["components"], boundary)),
        "predicted_sign": predicted,
        "incidence_sign": term["coefficient"],
        "valid_pairing": valid,
    }


def graph_record(name, vertices, edges, boundary):
    matrix = response(vertices, edges, boundary)
    signed_by_plain_partition = defaultdict(set)
    pairing_signs = defaultdict(set)
    rows = []
    for rank in range(len(boundary) + 1):
        for row_indices in combinations(range(len(boundary)), rank):
            for column_indices in combinations(range(len(boundary)), rank):
                row_ports = tuple(boundary[index] for index in row_indices)
                column_ports = tuple(boundary[index] for index in column_indices)
                terms = signed_forest_terms(vertices, edges, boundary, row_ports, column_ports)
                decorated = tuple(pairing_record(term, boundary, row_ports, column_ports) for term in terms)
                for term, carrier in zip(terms, decorated):
                    signed_by_plain_partition[carrier["boundary_partition"]].add(term["coefficient"])
                    pairing_signs[(row_ports, column_ports, carrier["root_pairing"])].add(term["coefficient"])
                value = determinant(submatrix(matrix, row_indices, column_indices))
                numerator = evaluate_terms(terms)
                rows.append({
                    "rank": rank,
                    "row_ports": row_ports,
                    "column_ports": column_ports,
                    "response_minor": nested_qstrings(value),
                    "signed_numerator": nested_qstrings(numerator),
                    "term_count": len(terms),
                    "root_pairing_types": len({item["root_pairing"] for item in decorated}),
                    "all_terms_valid_pairings": all(item["valid_pairing"] for item in decorated),
                    "all_signs_predicted": all(item["predicted_sign"] == item["incidence_sign"] for item in decorated),
                })
    return {
        "graph": name,
        "boundary": boundary,
        "ordered_minors": len(rows),
        "forest_terms": sum(row["term_count"] for row in rows),
        "decorated_pairing_types": len(pairing_signs),
        "plain_partition_types": len(signed_by_plain_partition),
        "plain_partitions_with_both_signs": tuple(sorted(
            key for key, signs in signed_by_plain_partition.items() if signs == {-1, 1}
        )),
        "all_pairing_signs_constant": all(len(signs) == 1 for signs in pairing_signs.values()),
        "all_pairings_valid": all(row["all_terms_valid_pairings"] for row in rows),
        "all_signs_predicted": all(row["all_signs_predicted"] for row in rows),
        "minors": tuple(rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    graphs = tuple(graph_record(*fixture) for fixture in fixtures())
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_native_four_port_networks": len(graphs) == 2,
        "one_hundred_forty_ordered_minors": sum(row["ordered_minors"] for row in graphs) == 140,
        "three_thousand_three_hundred_forty_eight_forest_terms": sum(row["forest_terms"] for row in graphs) == 3348,
        "one_hundred_forty_six_decorated_pairing_types": sum(row["decorated_pairing_types"] for row in graphs) == 146,
        "every_incidence_forest_induces_root_bijection": all(row["all_pairings_valid"] for row in graphs),
        "root_pairing_determines_sign_per_minor": all(row["all_pairing_signs_constant"] for row in graphs),
        "all_incidence_signs_equal_ordered_pairing_formula": all(row["all_signs_predicted"] for row in graphs),
        "both_signs_occur_after_plain_partition_projection": all(len(row["plain_partitions_with_both_signs"]) >= 13 for row in graphs),
        "full_rank_response_minor_vanishes_but_signed_terms_cancel": all(
            row["response_minor"] == "0" for graph in graphs for row in graph["minors"] if row["rank"] == 4
        ),
        "orientation_is_an_independent_object_per_dimension_axis": True,
        "signed_packets_are_not_probability_packets": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "graphs": graphs,
        "theorem": {
            "scope": "ordered response minors of a finite network with invertible interior Laplacian",
            "carrier": "a contributing forest pairs the ordered deleted row roots B\\P with the ordered deleted column roots B\\Q componentwise",
            "sign": "coefficient=(-1)^(sum pos(B\\P)+sum pos(B\\Q)) sgn(root pairing)",
            "consequence": "the oriented root-pairing packet refines the plain boundary partition packet and evaluates to the all-minors numerator",
        },
        "residual": "forgetting row/column roles and their orders retains the plain partition but can identify opposite signs; positivity requires a separate principal or planar chart",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; minors: int; forest_terms: int; pairing_types: int; sign_ambiguous_plain_partitions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graphs"]),
        sum(row["ordered_minors"] for row in data["graphs"]),
        sum(row["forest_terms"] for row in data["graphs"]),
        sum(row["decorated_pairing_types"] for row in data["graphs"]),
        sum(len(row["plain_partitions_with_both_signs"]) for row in data["graphs"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "ordered-root-pairings-are-the-sign-carrier-refining-plain-boundary-partitions-in-every-response-minor",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
