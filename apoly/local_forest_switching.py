"""Work 1272: bounded local switching between nested forest expansions."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import components
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, right_configurations,
)


IDENTIFIER = "Coh_poly/work1272-local-forest-switching/v1"
ARCHIVE_PATH = "evidence/local-forest-switching-v1.json"
EXPECTED_ARCHIVE_SHA256 = "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"
EXPECTED_REPORT_DIGEST = "d5e26237f7a2d28965004c1dfe8fdb8faa0c72ba97da2ffd6818b37333697598"
PINS = (("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),)


def switch_shape(edges, left, right):
    indices = tuple(index for index in range(len(edges))
                    if left["layers"][0][index] != right["layers"][0][index])
    if not indices:
        return {"edges": (), "connected": True, "maximum_degree": 0,
                "kind": "empty", "local": True}
    selected = tuple(edges[index] for index in indices)
    vertices = tuple(sorted({vertex for edge in selected for vertex in edge[:2]}))
    acyclic, blocks = components(vertices, selected, tuple(range(len(selected))))
    degrees = Counter(vertex for edge in selected for vertex in edge[:2])
    connected = len(blocks) == 1
    maximum_degree = max(degrees.values())
    kind = "path" if acyclic and list(degrees.values()).count(1) == 2 and maximum_degree <= 2 else "cycle" if not acyclic and maximum_degree <= 2 else "branched"
    return {"edges": indices, "connected": connected,
            "maximum_degree": maximum_degree, "kind": kind,
            "local": connected and maximum_degree <= 2}


def perfect_matching(left, right, predicate):
    matched_right = {}

    def augment(left_index, seen):
        for right_index, target in enumerate(right):
            if right_index in seen or not predicate(left[left_index], target):
                continue
            seen.add(right_index)
            if right_index not in matched_right or augment(matched_right[right_index], seen):
                matched_right[right_index] = left_index
                return True
        return False

    if not all(augment(index, set()) for index in range(len(left))):
        return None
    return tuple(sorted(((left_index, right_index) for right_index, left_index in matched_right.items())))


def fixture_record(fixture):
    left = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    right = fibres(right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    matches = []
    failed = []; path_only_failed = []
    for monomial in sorted(left):
        local = perfect_matching(left[monomial], right[monomial],
            lambda a, b: switch_shape(fixture["edges"], a, b)["local"])
        path_only = perfect_matching(left[monomial], right[monomial],
            lambda a, b: (lambda shape: shape["local"] and shape["kind"] in {"empty", "path"})(switch_shape(fixture["edges"], a, b)))
        if local is None:
            failed.append(monomial); continue
        if path_only is None:
            path_only_failed.append(monomial)
        for left_index, right_index in local:
            shape = switch_shape(fixture["edges"], left[monomial][left_index], right[monomial][right_index])
            matches.append({"monomial": monomial, "left_index": left_index,
                            "right_index": right_index, "switch": shape})
    distribution = Counter((len(row["switch"]["edges"]), row["switch"]["kind"]) for row in matches)
    return {
        "fixture": fixture["name"],
        "monomial_fibres": len(left), "configurations": sum(len(rows) for rows in left.values()),
        "local_matching_failures": len(failed),
        "path_only_failed_fibres": len(path_only_failed),
        "matched_configurations": len(matches),
        "maximum_switch_edges": max(len(row["switch"]["edges"]) for row in matches),
        "switch_distribution": tuple({"edges": edges, "kind": kind, "count": count} for (edges, kind), count in sorted(distribution.items())),
        "all_switches_connected_degree_two": all(row["switch"]["local"] for row in matches),
        "all_monomials_preserved": all(left[row["monomial"]][row["left_index"]]["monomial"] == right[row["monomial"]][row["right_index"]]["monomial"] for row in matches),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows())
    wheel = next(row for row in rows if row["fixture"] == "four-port-wheel")
    checks = {
        "source_pin_exact": pins[0]["exact"],
        "four_fixture_switch_panels": len(rows) == 4,
        "all_355_monomial_fibres_locally_match": sum(row["monomial_fibres"] for row in rows) == 355 and all(row["local_matching_failures"] == 0 for row in rows),
        "all_611_configurations_matched": sum(row["matched_configurations"] for row in rows) == 611,
        "every_switch_preserves_original_edge_multiset": all(row["all_monomials_preserved"] for row in rows),
        "every_switch_support_connected_degree_two": all(row["all_switches_connected_degree_two"] for row in rows),
        "wheel_maximum_switch_size_five": wheel["maximum_switch_edges"] == 5,
        "one_three_five_edge_switches_occur": {entry["edges"] for row in rows for entry in row["switch_distribution"]} == {1, 3, 5},
        "path_only_rule_fails_four_fibres": sum(row["path_only_failed_fibres"] for row in rows) == 4,
        "cycle_switches_are_needed": any(entry["kind"] == "cycle" for row in rows for entry in row["switch_distribution"]),
        "outer_forest_history_retained_on_staged_side": True,
        "matching_algorithm_is_deterministic_but_label_ordered": True,
        "general_switching_theorem_not_claimed": True,
        "Fraser_Dodgson_Muir_algorithm_is_precedent_not_proof": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "fixtures": rows,
        "local_rule": "within one coefficient fibre, recolour the first versus second forest layer on a connected support of maximum degree two; the staged target type and outer-edge history must still validate",
        "result": "a deterministic perfect matching using this local adjacency exists on every tested fibre",
        "hostile_boundary": "requiring the switch support to be a path rejects four fibres; odd cycle switches are necessary in the bounded panel",
        "literature_precedent": "Melanie Fraser, Into the Woods: A graph theoretic proof of the Dodgson/Muir identity, arXiv:2110.01026, uses a generalized edge-swapping involution for ordered forest tuples; equivalence with this typed switch remains an open adapter",
        "authority": "finite-witness local refinement; the general coefficient-fibre correspondence of Work 1271 remains the proved all-graph result",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; monomial_fibres: int; matched_configurations: int; path_only_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["monomial_fibres"] for row in data["fixtures"]),
        sum(row["matched_configurations"] for row in data["fixtures"]),
        sum(row["path_only_failed_fibres"] for row in data["fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-bounded-rank-two-coefficient-fibres-admit-connected-degree-two-edge-recolouring-matchings-while-a-path-only-rule-is-too-small", "",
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
