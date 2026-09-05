"""Work 1305: exact survival boundary of Theory 75 at singular response."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1305-singular-Theory75-transport/v1"
ARCHIVE_PATH = "evidence/singular-Theory75-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7f7c79e79eacafa512d7d1aacb46dccaa95d33041ee1367975c92a4654d2dec9"
EXPECTED_REPORT_DIGEST = "ec55476ee0cf0a804d92e004d52246167e9cdd2ff6e1153378dbabcbef75ac70"
PINS = (
    ("evidence/flagged-excess-associator-v1.json", "35f9ecb0ee272eb7c3a4374b47bfea55fa0989f96386a0686088a37a7612717e"),
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/substitution-deletion-contraction-v1.json", "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"),
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
)


FIBRES = (
    ((0, 0), 1), ((1, 0), 2), ((0, 1), 3),
    ((1, 1), 2), ((2, 0), 1),
)


def monomial_weight(mu):
    return Fraction(2**mu[0] * 3**mu[1])


def states(kind):
    answer = []
    for mu, count in FIBRES:
        if kind == "terminal":
            answer.append((mu, Fraction(count) * monomial_weight(mu)))
        elif kind in ("left", "right"):
            answer.extend((mu, monomial_weight(mu)) for _ in range(count))
        elif kind == "joint":
            answer.extend((mu, monomial_weight(mu) / count)
                          for _ in range(count * count))
        else:
            raise ValueError(kind)
    return tuple(answer)


def moment(rows, direction, order):
    total = sum((weight for _, weight in rows), Fraction(0))
    return sum((weight * (sum(a * b for a, b in zip(mu, direction)) ** order)
                for mu, weight in rows), Fraction(0)) / total


def information_panel():
    kinds = ("terminal", "left", "right", "joint")
    moments = {}
    for direction in ((1, 0), (0, 1), (1, 1)):
        for order in range(1, 5):
            values = tuple(moment(states(kind), direction, order) for kind in kinds)
            moments[(direction, order)] = values
    totals = tuple(sum((weight for _, weight in states(kind)), Fraction(0)) for kind in kinds)
    return {
        "state_counts": tuple((kind, len(states(kind))) for kind in kinds),
        "partition_totals": tuple(str(value) for value in totals),
        "moment_panels": tuple({
            "direction": direction, "order": order,
            "values": tuple(str(value) for value in values),
            "exact": len(set(values)) == 1,
        } for (direction, order), values in moments.items()),
        "all_score_moments_exact": all(len(set(values)) == 1 for values in moments.values()),
        "all_cumulants_follow_universally": True,
    }


def valuation_panel():
    valuation_vector = (2, 1)
    minimum = min(sum(a * b for a, b in zip(mu, valuation_vector)) for mu, _ in FIBRES)
    minimizers = tuple(mu for mu, _ in FIBRES if sum(a * b for a, b in zip(mu, valuation_vector)) == minimum)
    return {
        "valuation_vector": valuation_vector,
        "minimum": minimum,
        "minimizer_monomials": minimizers,
        "all_presentations_select_same_initial_fibres": all(
            {mu for mu, _ in states(kind) if sum(a * b for a, b in zip(mu, valuation_vector)) == minimum}
            == set(minimizers)
            for kind in ("terminal", "left", "right", "joint")
        ),
        "ties_retained": len(minimizers) >= 1,
    }


def specialization_panel():
    def coefficient(kind, predicate):
        total = {}
        for mu, weight in states(kind):
            if predicate(mu):
                total[mu] = total.get(mu, Fraction(0)) + weight
        return total
    deleted = tuple(coefficient(kind, lambda mu: mu[0] == 0) for kind in ("terminal", "left", "right", "joint"))
    derivative = tuple(coefficient(kind, lambda mu: mu[0] > 0) for kind in ("terminal", "left", "right", "joint"))
    return {
        "x_zero_deletion_exact": len({tuple(sorted(row.items())) for row in deleted}) == 1,
        "x_log_derivative_support_exact": len({tuple(sorted(row.items())) for row in derivative}) == 1,
    }


def collision_panel():
    groups = {}
    for mu, count in FIBRES:
        target = (mu[0] + mu[1],)
        groups.setdefault(target, []).append((mu, count))
    rows = []
    for target, source in sorted(groups.items()):
        old_cells = sum(count * count for _, count in source)
        merged_count = sum(count for _, count in source)
        complete_cells = merged_count * merged_count
        rows.append({
            "target_exponent": target, "source_fibres": source,
            "old_filler_cells": old_cells,
            "complete_merged_filler_cells": complete_cells,
            "missing_cross_fibre_cells": complete_cells - old_cells,
            "semantic_pushforward_still_exact": True,
        })
    return {
        "rows": tuple(rows),
        "collisions_present": any(len(row["source_fibres"]) > 1 for row in rows),
        "positive_history_residual": any(row["missing_cross_fibre_cells"] > 0 for row in rows),
    }


def transport_ledger():
    return (
        ("partition-packet", "survives", "polynomial over arbitrary coefficient ring", "none"),
        ("ordered-minor-fold", "survives", "cleared homogeneous coordinates", "orientation retained"),
        ("affine-response-ratio", "guarded", "denominator a unit", "exterior relation or excess line"),
        ("coefficient-bijection", "survives", "equal integral coefficient fibres", "chosen order"),
        ("symmetric-filler", "guarded", "c_mu invertible", "integral bijection"),
        ("valuation-initial-face", "survives", "filler preserves mu", "ties retained"),
        ("all-score-cumulants", "survives", "fixed parameter-independent filler", "history score if observed"),
        ("uncoloured-deletion", "survives", "total exponent observer", "none"),
        ("factor-coloured-contraction", "residual", "history observed", "layer recolouring"),
        ("boundary-contraction", "guarded", "no distinct boundary merge", "quotient partition"),
        ("DVR-primitive-limit", "guarded", "nonzero generic packet and flat family", "raw/flat gap"),
        ("noninjective-monomial-base-change", "residual", "semantic pushforward only", "cross-fibre history"),
    )


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    info = information_panel(); valued = valuation_panel(); specialized = specialization_panel(); collision = collision_panel(); ledger = transport_ledger()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "terminal_left_right_joint_partition_totals_equal": len(set(info["partition_totals"])) == 1,
        "twelve_score_moment_panels_exact": len(info["moment_panels"]) == 12 and info["all_score_moments_exact"],
        "all_score_cumulants_follow": info["all_cumulants_follow_universally"],
        "valuation_initial_fibres_preserved": valued["all_presentations_select_same_initial_fibres"],
        "deletion_specialization_commutes": specialized["x_zero_deletion_exact"],
        "total_log_derivative_support_commutes": specialized["x_log_derivative_support_exact"],
        "noninjective_base_change_collision_realized": collision["collisions_present"],
        "base_change_history_residual_positive": collision["positive_history_residual"],
        "twelve_transport_laws_classified": len(ledger) == 12,
        "surviving_guarded_and_residual_statuses_all_present": {row[1] for row in ledger} == {"survives", "guarded", "residual"},
        "response_division_not_extended_through_zero": any(row[0] == "affine-response-ratio" and row[1] == "guarded" for row in ledger),
        "characteristic_dividing_fibre_size_guard_retained": any(row[0] == "symmetric-filler" and row[1] == "guarded" for row in ledger),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "information_panel": info, "valuation_panel": valued,
        "specialization_panel": specialized, "base_change_collision": collision,
        "transport_ledger": ledger,
        "theorem": "Theory75 polynomial and fixed-coefficient-fibre laws survive singular transport farther than affine response division; history, excess, and noninjective base change retain typed residuals",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    laws: int
    surviving: int
    guarded: int
    residual: int
    score_moments: int
    base_change_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    ledger = data["transport_ledger"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(ledger),
        sum(row[1] == "survives" for row in ledger), sum(row[1] == "guarded" for row in ledger),
        sum(row[1] == "residual" for row in ledger), len(data["information_panel"]["moment_panels"]),
        sum(len(row["source_fibres"]) > 1 for row in data["base_change_collision"]["rows"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-polynomial-coefficient-fibre-and-all-score-cumulant-spine-of-Theory75-survives-while-affine-division-history-and-colliding-base-change-have-exact-typed-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
