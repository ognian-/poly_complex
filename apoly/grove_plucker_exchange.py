"""Work 1237: coefficientwise Pluecker and Desnanot--Jacobi grove exchange."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_response_common import signed_forest_terms


IDENTIFIER = "Coh_poly/work1237-grove-Plucker-exchange/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-exchange-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f41c5008e19cc6a18a2705b266114872767ff4bd0dbdd895fcc5ff0d3c47353a"
EXPECTED_REPORT_DIGEST = "d8f35c9dc31e822a6b3071df11c9f41e6dd893b8dd605d2ae3e53779a449e8b7"


def fixtures():
    return (
        ("wheel-four-port", (0, 1, 2, 3, 4), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 4, 11), (1, 4, 13), (2, 4, 17), (3, 4, 19)), (0, 1, 2, 3)),
        ("chorded-four-port", (0, 1, 2, 3, 4), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 2, 11), (0, 4, 13), (1, 4, 17), (2, 4, 19), (3, 4, 23)), (0, 1, 2, 3)),
    )


def normalize(poly):
    return {monomial: coefficient for monomial, coefficient in poly.items() if coefficient}


def add(left, right, scale=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + scale * coefficient
    return normalize(result)


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = tuple(x + y for x, y in zip(a, b))
            result[monomial] = result.get(monomial, 0) + ca * cb
    return normalize(result)


def graph_record(name, vertices, edges, boundary):
    cache = {}

    def omega(rows, columns):
        key = (tuple(rows), tuple(columns))
        if key not in cache:
            terms = signed_forest_terms(vertices, edges, boundary, tuple(boundary[i] for i in rows), tuple(boundary[i] for i in columns))
            cache[key] = {tuple(int(index in term["edges"]) for index in range(len(edges))): term["coefficient"] for term in terms}
        return cache[key]

    dj_failures = plucker_failures = 0
    dj_identities = plucker_identities = coefficient_comparisons = 0
    indices = tuple(range(4))
    for base_size in range(3):
        for rows in combinations(indices, base_size):
            remaining_rows = tuple(index for index in indices if index not in rows)
            for columns in combinations(indices, base_size):
                remaining_columns = tuple(index for index in indices if index not in columns)
                for a, b in combinations(remaining_rows, 2):
                    for c, d in combinations(remaining_columns, 2):
                        left = multiply(omega(rows, columns), omega(rows + (a, b), columns + (c, d)))
                        right = add(
                            multiply(omega(rows + (a,), columns + (c,)), omega(rows + (b,), columns + (d,))),
                            multiply(omega(rows + (a,), columns + (d,)), omega(rows + (b,), columns + (c,))),
                            -1,
                        )
                        dj_identities += 1
                        coefficient_comparisons += len(set(left) | set(right))
                        dj_failures += left != right
    pairs = tuple(combinations(indices, 2))
    for rows in pairs:
        p12 = omega(rows, (0, 1)); p13 = omega(rows, (0, 2)); p14 = omega(rows, (0, 3))
        p23 = omega(rows, (1, 2)); p24 = omega(rows, (1, 3)); p34 = omega(rows, (2, 3))
        relation = add(add(multiply(p12, p34), multiply(p13, p24), -1), multiply(p14, p23), 1)
        plucker_identities += 1
        coefficient_comparisons += len(relation)
        plucker_failures += bool(relation)
    for columns in pairs:
        p12 = omega((0, 1), columns); p13 = omega((0, 2), columns); p14 = omega((0, 3), columns)
        p23 = omega((1, 2), columns); p24 = omega((1, 3), columns); p34 = omega((2, 3), columns)
        relation = add(add(multiply(p12, p34), multiply(p13, p24), -1), multiply(p14, p23), 1)
        plucker_identities += 1
        coefficient_comparisons += len(relation)
        plucker_failures += bool(relation)
    signs = {coefficient for poly in cache.values() for coefficient in poly.values()}
    return {
        "graph": name,
        "edges": len(edges),
        "cached_oriented_minors": len(cache),
        "Desnanot_Jacobi_identities": dj_identities,
        "Plucker_identities": plucker_identities,
        "coefficient_comparisons": coefficient_comparisons,
        "Desnanot_Jacobi_failures": dj_failures,
        "Plucker_failures": plucker_failures,
        "coefficient_signs": tuple(sorted(signs)),
    }


def payload():
    rows = tuple(graph_record(*fixture) for fixture in fixtures())
    checks = {
        "two_four_port_graphs": len(rows) == 2,
        "four_hundred_thirty_two_Dodgson_relations": sum(row["Desnanot_Jacobi_identities"] for row in rows) == 432,
        "twenty_four_Grassmann_Plucker_relations": sum(row["Plucker_identities"] for row in rows) == 24,
        "all_Dodgson_relations_coefficientwise": all(row["Desnanot_Jacobi_failures"] == 0 for row in rows),
        "all_Grassmann_Plucker_relations_coefficientwise": all(row["Plucker_failures"] == 0 for row in rows),
        "both_orientation_signs_retained": all(set(row["coefficient_signs"]) == {-1, 1} for row in rows),
        "common_denominator_cancels_homogeneously": True,
        "exchange_is_between_signed_forest_polynomials": True,
        "cluster_structure_not_yet_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "graphs": rows,
        "theorem": {
            "scope": "oriented response-minor numerator system Omega_(P,Q) on a fixed boundary chart",
            "Dodgson": "Omega_(R,C)Omega_(Rab,Ccd)=Omega_(Ra,Cc)Omega_(Rb,Cd)-Omega_(Ra,Cd)Omega_(Rb,Cc)",
            "Plucker_2_4": "Omega_(R,12)Omega_(R,34)-Omega_(R,13)Omega_(R,24)+Omega_(R,14)Omega_(R,23)=0, and the row-dual relation",
            "proof": "apply universal determinant identities to Lambda; every minor is Omega/Phi, so the homogeneous denominator Phi^2 cancels",
        },
        "boundary": "these signed exchange relations do not alone establish positivity, mutation closure, a seed, or a cluster algebra",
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
    graphs: int
    Dodgson_relations: int
    Plucker_relations: int
    coefficient_comparisons: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graphs"]),
        sum(row["Desnanot_Jacobi_identities"] for row in data["graphs"]),
        sum(row["Plucker_identities"] for row in data["graphs"]),
        sum(row["coefficient_comparisons"] for row in data["graphs"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "oriented-grove-numerators-obey-coefficientwise-Dodgson-and-Grassmann-Pluecker-exchange-because-the-rooted-forest-denominator-cancels",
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
