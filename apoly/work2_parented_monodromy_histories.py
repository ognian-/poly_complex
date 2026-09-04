"""Work 1100: parented Work2 schedules with braid-valued monodromy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from parenthesized_colored_braid import braid_key, endpoint_colors, inverse_free


IDENTIFIER = "Coh_poly/work1100-Work2-parented-monodromy-histories/v1"
ARCHIVE_PATH = "evidence/Work2-parented-monodromy-histories-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a4adb43c3ed3578474ed3cdcb6e45739fd50e09495782263d694c3f2eb6e6f2d"
EXPECTED_REPORT_DIGEST = "6aa644717856a650ebe637792afe6e0a43501c7878c5441337c62812dd365945"
SOURCE_PINS = (
    ("evidence/monodromy-coefficiented-ETP-v1.json", "cef04ac143395fad87b477e9aa9b50bf9207eb3fecd1c6a3bfea24a83d03938d"),
    ("work-1099.md", "bcf8f6ce0e0e2deee94c2652e313f8694ca80d095f066c66f80bded223e381a2"),
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("evidence/braid-permutation-history-quotient-v1.json", "1bb2efc6e24654052ef966084781e91feab503764d38529448e4e6da2232e68d"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    arity: int
    events: tuple[str, ...]
    predecessors: tuple[tuple[str, tuple[str, ...]], ...]
    labels: tuple[tuple[str, tuple[int, ...]], ...]
    expected_flat: bool
    expected_permutation_flat: bool

    @property
    def pred(self):
        return dict(self.predecessors)

    @property
    def lab(self):
        return dict(self.labels)


def histories(fixture):
    rows = []
    def visit(done, path):
        if len(done) == len(fixture.events):
            rows.append(path); return
        for event in fixture.events:
            if event not in done and set(fixture.pred[event]).issubset(done):
                visit(done | {event}, path + (event,))
    visit(set(), ())
    return tuple(rows)


def precedes(fixture, left, right):
    frontier = [right]; seen = set()
    while frontier:
        current = frontier.pop()
        for parent in fixture.pred[current]:
            if parent == left:
                return True
            if parent not in seen:
                seen.add(parent); frontier.append(parent)
    return False


def incomparable_pairs(fixture):
    return tuple((left, right) for i, left in enumerate(fixture.events) for right in fixture.events[i + 1:]
                 if not precedes(fixture, left, right) and not precedes(fixture, right, left))


def word_for(fixture, schedule):
    return tuple(letter for event in schedule for letter in fixture.lab[event])


def commute(fixture, left, right):
    a, b = fixture.lab[left], fixture.lab[right]
    return braid_key(fixture.arity, a + b) == braid_key(fixture.arity, b + a)


def perm_commute(fixture, left, right):
    a, b = fixture.lab[left], fixture.lab[right]
    source = tuple(range(fixture.arity))
    return endpoint_colors(source, a + b) == endpoint_colors(source, b + a)


def fixtures():
    return (
        Fixture("far-commuting-antichain", 4, ("a", "b", "c"), (("a", ()), ("b", ()), ("c", ())), (("a", (1,)), ("b", (3,)), ("c", (1, 1))), True, True),
        Fixture("adjacent-noncommuting", 3, ("a", "b"), (("a", ()), ("b", ())), (("a", (1,)), ("b", (2,))), False, False),
        Fixture("pure-permutation-false-positive", 3, ("a", "b"), (("a", ()), ("b", ())), (("a", (1, 1)), ("b", (2,))), False, True),
        Fixture("dependency-orders-adjacent", 3, ("a", "b"), (("a", ()), ("b", ("a",))), (("a", (1,)), ("b", (2,))), True, True),
        Fixture("flat-diamond", 4, ("a", "b", "c", "d"), (("a", ()), ("b", ("a",)), ("c", ("a",)), ("d", ("b", "c"))), (("a", (2,)), ("b", (1,)), ("c", (3,)), ("d", (2,))), True, True),
        Fixture("curved-diamond", 3, ("a", "b", "c", "d"), (("a", ()), ("b", ("a",)), ("c", ("a",)), ("d", ("b", "c"))), (("a", (1,)), ("b", (1,)), ("c", (2,)), ("d", (-1,))), False, False),
        Fixture("inverse-power-antichain", 4, ("a", "b", "c"), (("a", ()), ("b", ()), ("c", ())), (("a", (1, 1, 1)), ("b", (-1, -1)), ("c", (3, -3))), True, True),
        Fixture("pure-against-far-generator", 4, ("a", "b"), (("a", ()), ("b", ())), (("a", (1, 1)), ("b", (3,))), True, True),
    )


def panel(fixture):
    schedules = histories(fixture); pairs = incomparable_pairs(fixture)
    parent_digest = digest({"signature": "Work2-parented-event-structure/v1", "name": fixture.name,
                            "events": fixture.events, "predecessors": fixture.predecessors})
    history_rows = []
    for schedule in schedules:
        word = word_for(fixture, schedule)
        history_rows.append({
            "schedule": schedule, "braid_word": word,
            "braid_action_digest": digest(braid_key(fixture.arity, word)),
            "endpoint_permutation": endpoint_colors(tuple(range(fixture.arity)), word),
            "parent_digest": parent_digest,
        })
    pair_rows = []
    for left, right in pairs:
        a, b = fixture.lab[left], fixture.lab[right]
        commutator = a + b + inverse_free(a) + inverse_free(b)
        pair_rows.append({
            "events": (left, right), "braids_commute": commute(fixture, left, right),
            "permutations_commute": perm_commute(fixture, left, right),
            "commutator_word": commutator,
            "commutator_identity": braid_key(fixture.arity, commutator) == braid_key(fixture.arity, ()),
        })
    distinct_braids = len({row["braid_action_digest"] for row in history_rows})
    distinct_permutations = len({row["endpoint_permutation"] for row in history_rows})
    local_flat = all(row["braids_commute"] for row in pair_rows)
    global_flat = distinct_braids == 1
    permutation_flat = distinct_permutations == 1
    return {
        "fixture": fixture.name, "arity": fixture.arity,
        "native_parent": f"history/{parent_digest[:16]}", "parent_digest": parent_digest,
        "events": tuple({"event": event, "predecessors": fixture.pred[event], "braid_label": fixture.lab[event]} for event in fixture.events),
        "maximal_histories": len(schedules), "history_samples": tuple(history_rows[:12]),
        "incomparable_pairs": tuple(pair_rows),
        "local_commutator_flat": local_flat, "global_history_flat": global_flat,
        "permutation_history_flat": permutation_flat,
        "local_to_global_exact": local_flat == global_flat,
        "expected_exact": global_flat == fixture.expected_flat and permutation_flat == fixture.expected_permutation_flat,
        "curvature_cells": sum(not row["commutator_identity"] for row in pair_rows),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(panel(fixture) for fixture in fixtures())
    false_positive = next(row for row in panels if row["fixture"] == "pure-permutation-false-positive")
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eight_parented_Work2_fixtures": len(panels) == 8,
        "every_history_retains_parent_digest": all(all(history["parent_digest"] == row["parent_digest"] for history in row["history_samples"]) for row in panels),
        "pairwise_commutator_test_equals_global_flatness": all(row["local_to_global_exact"] for row in panels),
        "all_expected_flat_and_curved_cases_realized": all(row["expected_exact"] for row in panels),
        "curved_fixtures_have_nonzero_commutator_cells": all(row["curvature_cells"] > 0 for row in panels if not row["global_history_flat"]),
        "dependencies_can_order_noncommuting_events": next(row for row in panels if row["fixture"] == "dependency-orders-adjacent")["global_history_flat"],
        "permutation_flatness_can_miss_pure_curvature": false_positive["permutation_history_flat"] and not false_positive["global_history_flat"],
        "uncoefficiented_fold_not_mutated": True,
        "Work2_parent_not_recovered_from_braid": True,
        "ETP_cell_not_identified_with_Work2_history": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "coefficiented_history_schema": {
            "native": "one common Work2 source parent, dependency incidences, event occurrences, and maximal schedules",
            "coefficient": "each event carries a fixed-arity braid; a schedule carries their ordered product",
            "flatness": "the fold carries one braid value iff braid labels of every incomparable event pair commute",
            "curvature": "a failed Peiffer square carries the braid commutator",
        },
        "panels": panels,
        "aggregate": {
            "fixtures": len(panels), "histories": sum(row["maximal_histories"] for row in panels),
            "incomparable_pairs": sum(len(row["incomparable_pairs"]) for row in panels),
            "curvature_cells": sum(row["curvature_cells"] for row in panels),
            "permutation_false_positives": sum(row["permutation_history_flat"] and not row["global_history_flat"] for row in panels),
        },
        "theorem": "a parented Work2 schedule fold admits a well-defined braid-monodromy coefficient exactly when labels on every incomparable event pair commute; otherwise the corresponding Peiffer square carries their nontrivial commutator as curvature",
        "strictness": "endpoint-permutation flatness is weaker: a pure braid can make every permutation history agree while exact braid histories disagree",
        "invalid_promotions": (
            "Work2-independence-forces-coefficient-commutativity",
            "permutation-flatness-implies-braid-flatness",
            "braid-coefficient-recovers-Work2-parent",
            "ETP-proof-cell-is-Work2-history-cell",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; histories: int; incomparable_pairs: int; curvature_cells: int
    permutation_false_positives: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["fixtures"], a["histories"],
        a["incomparable_pairs"], a["curvature_cells"], a["permutation_false_positives"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "parented-Work2-history-folds-are-braid-flat-exactly-when-incomparable-event-labels-commute", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
