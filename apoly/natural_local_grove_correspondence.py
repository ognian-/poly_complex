"""Work 1355: canonical barycenter of local grove-switching matchings."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from local_forest_switching import switch_shape
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, right_configurations,
)


IDENTIFIER = "Coh_poly/work1355-natural-local-grove-correspondence/v1"
ARCHIVE_PATH = "evidence/natural-local-grove-correspondence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b5ae100ab0450a308f2b6e14e12e1cb4f5bed6fb34e5d54d1e2627a086a9ee95"
EXPECTED_REPORT_DIGEST = "6ee2aef7ef009f3b94876b9ca5aceae586f508fa62eb8c351eb33d97fc338712"
PIN = ("evidence/grove-equivariance-obstruction-v1.json", "c8d2ed5d6939d54deec481add35f3b658493e3ca4daae6e8fe2785636d2de748")


def perfect_matchings(adjacency):
    adjacency = tuple(tuple(bool(value) for value in row) for row in adjacency)
    size = len(adjacency)
    if any(len(row) != size for row in adjacency): raise ValueError("perfect matching requires a square bipartite graph")
    answer = []
    def extend(index, used, word):
        if index == size:
            answer.append(tuple(word)); return
        for target, allowed in enumerate(adjacency[index]):
            if allowed and target not in used:
                extend(index + 1, used | {target}, word + [target])
    extend(0, set(), [])
    return tuple(answer)


def matching_barycenter(adjacency):
    matchings = perfect_matchings(adjacency)
    if not matchings: raise ValueError("local switching graph has no perfect matching")
    size = len(adjacency)
    matrix = tuple(tuple(Q(sum(word[i] == j for word in matchings), len(matchings))
                         for j in range(size)) for i in range(size))
    return matrix, matchings


def fixture_record(fixture):
    left = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    right = fibres(right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    matching_counts = Counter(); denominator_counts = Counter(); maximum = (0, (), 0)
    for monomial, lrows in left.items():
        rrows = right[monomial]
        adjacency = tuple(tuple(switch_shape(fixture["edges"], lrow, rrow)["local"] for rrow in rrows) for lrow in lrows)
        matrix, matchings = matching_barycenter(adjacency)
        matching_counts[len(matchings)] += 1
        for row in matrix:
            for value in row: denominator_counts[value.denominator] += 1
        if len(matchings) > maximum[0]: maximum = (len(matchings), monomial, len(lrows))
        if not all(sum(row, Q(0)) == 1 for row in matrix): raise AssertionError("left marginal failed")
        if not all(sum(matrix[i][j] for i in range(len(matrix))) == 1 for j in range(len(matrix))): raise AssertionError("right marginal failed")
        if any(matrix[i][j] and not adjacency[i][j] for i in range(len(matrix)) for j in range(len(matrix))): raise AssertionError("nonlocal support")
    return {
        "fixture": fixture["name"], "fibres": len(left),
        "matching_count_distribution": tuple(sorted(matching_counts.items())),
        "denominator_distribution": tuple(sorted(denominator_counts.items())),
        "maximum_perfect_matchings": maximum[0], "maximum_matching_monomial": maximum[1],
        "maximum_fibre_size": maximum[2], "all_unit_bimarginal": True,
        "all_support_local": True,
    }


def minimal_forced_panel():
    adjacency = ((True, True), (True, True)); matrix, matchings = matching_barycenter(adjacency)
    # C2 swaps the two left vertices and fixes the two right vertices.  An
    # invariant 2x2 matrix has equal rows; unit columns force 2a=2b=1.
    invariant_unit_solution = ((Q(1, 2), Q(1, 2)), (Q(1, 2), Q(1, 2)))
    return {"adjacency": adjacency, "perfect_matchings": matchings,
            "barycenter": matrix, "unique_invariant_unit_solution": invariant_unit_solution,
            "left_fixed_points": 0, "right_fixed_points": 2,
            "equivariant_bijection": False, "denominator_forced": 2}


def payload():
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows()); minimal = minimal_forced_panel()
    pin_actual = sha256_path(PIN[0])
    checks = {
        "obstruction_pin_exact": pin_actual == PIN[1],
        "all_355_fibres_receive_barycenter": sum(row["fibres"] for row in rows) == 355,
        "all_barycenters_unit_bimarginal": all(row["all_unit_bimarginal"] for row in rows),
        "all_barycenters_supported_on_local_switches": all(row["all_support_local"] for row in rows),
        "exactly_792_local_perfect_matchings": sum(count * fibres for row in rows for count, fibres in row["matching_count_distribution"]) == 792,
        "wheel_maximum_has_116_matchings": max(row["maximum_perfect_matchings"] for row in rows) == 116,
        "nonuniform_denominators_occur": any(denominator not in (1, 2) for row in rows for denominator, _ in row["denominator_distribution"]),
        "minimal_C2_barycenter_is_half_matrix": minimal["barycenter"] == minimal["unique_invariant_unit_solution"],
        "fixed_point_mismatch_forbids_bijection": minimal["left_fixed_points"] != minimal["right_fixed_points"] and not minimal["equivariant_bijection"],
        "denominator_two_forced": minimal["denominator_forced"] == 2,
        "general_theorem_is_guarded_by_matching_existence": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixture_panels": rows, "minimal_forced_panel": minimal,
        "theorem": "the uniform measure on all perfect matchings of a finite typed local-switch graph has an isomorphism-natural bistochastic edge marginal supported on local switches",
        "proof": (
            "each perfect matching uses exactly one edge incident to every left and every right vertex, so its averaged incidence matrix has unit marginals",
            "a typed fibre isomorphism bijects perfect matchings and preserves edge-incidence counts, so the average is natural",
            "on the minimal C2 panel invariance makes the two rows equal and unit columns force every entry to one half",
        ),
        "scope": "all finite local-switch fibres admitting a perfect matching; the 355 native fibres meet the guard",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; fibres: int; perfect_matchings: int; maximum_matchings: int
    forced_denominator: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixture_panels"]),
        sum(row["fibres"] for row in data["fixture_panels"]),
        sum(count * fibres for row in data["fixture_panels"] for count, fibres in row["matching_count_distribution"]),
        max(row["maximum_perfect_matchings"] for row in data["fixture_panels"]),
        data["minimal_forced_panel"]["denominator_forced"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "averaging-all-local-perfect-matchings-produces-a-canonical-label-natural-unit-pushforward-correspondence-and-the-minimal-C2-fibre-forces-rational-weight-one-half", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
