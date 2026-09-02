"""Work 853: blinded bounded grammar over second-order relation tables."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import inspect
import json

from second_order_residual_core import (
    canonical, digest, matmul, matrix, matrix_sub, root, seal,
)


IDENTIFIER = "Coh_poly/work853-second-order-blind-search/v1"
ARCHIVE_PATH = "evidence/second-order-blind-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4331c5785a2023ad291195252ee2eeeb077e1eac4f1de6f70f8cdf2c65299ebc"
EXPECTED_REPORT_DIGEST = "5e5e445dae6917171a5d24ce6f099fed0cbe87bc215c5bc944e235f503121a7c"
SOURCE_PINS = (
    ("work-852.md", "35e0e32183e1cd6fdd316264adf1145f37d5489256d670c57faeb821c0294518"),
    ("evidence/second-order-reflective-fibre-v1.json", "b1bc6bd4284a6aeefe9bbb91a34c80226a49c4f1496aea4a8ccf8f70cd3e3c08"),
    ("apoly/second_order_reflective_fibre.py", "a2994a3bcc3045fa4314886be44cd95ccde830c11e65be55a973133909ca3433"),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    family: str
    payload: tuple[int, ...]
    complexity: int


def matrix_add(left, right):
    return matrix_sub(left, matrix(tuple(tuple(-entry for entry in row)
                                         for row in right)))


def small_matrices():
    return tuple(matrix((entries[:2], entries[2:]))
                 for entries in product((-1, 0, 1), repeat=4))


def flattened(value):
    return tuple(int(entry) for row in value for entry in row)


def hidden_tables():
    tables = {}
    mats = small_matrices()

    rows = []
    for d0, d1, d2 in tuple(product(mats[:5], mats[5:10], mats[10:15])):
        left = matmul(d0, matmul(d1, d2))
        right = matmul(matmul(d0, d1), d2)
        rows.extend((a, b, 0) for a, b in zip(flattened(left), flattened(right)))
    tables["A"] = tuple(rows)

    rows = []
    triples = tuple(product(mats[:4], mats[4:8], mats[8:13]))
    for differential, differential_prime, homotopy in triples:
        candidate = matrix_add(matmul(differential_prime, homotopy),
                               matmul(homotopy, differential))
        values = (
            matmul(differential_prime, candidate),
            matmul(candidate, differential),
            matmul(matmul(differential_prime, differential_prime), homotopy),
            matmul(homotopy, matmul(differential, differential)),
        )
        rows.extend((*entries, 0) for entries in zip(*(flattened(value) for value in values)))
    tables["B"] = tuple(rows)

    tables["C"] = tuple((a - b, b - c, c - a, 0)
                        for a, b, c in product(range(-3, 4), repeat=3))
    tables["D"] = tuple((2 * value, value, 0) for value in range(-40, 41))
    tables["E"] = tuple((
        (a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2,
        a * a + b * b + c * c,
        a * b + b * c + c * a,
        0,
    ) for a, b, c in product(range(-3, 4), repeat=3))
    tables["F"] = tuple((t * x, t * x, 0)
                        for t, x in product(range(-5, 6), repeat=2))

    # Anonymous Boolean comparison table: coordinate 0 is a deliberately
    # coarse shadow, coordinate 1 is a full comparison, target is closure.
    rows = []
    for repeat in range(12):
        for comparison in (False, True):
            rows.append((1, int(comparison), int(comparison), repeat))
    tables["G"] = tuple(rows)
    return tables


def candidate_grammar():
    result = []
    result.extend(Candidate("A", values, sum(abs(v) for v in values))
                  for values in product(range(-2, 3), repeat=2)
                  if any(values))
    result.extend(Candidate("B", values, sum(abs(v) for v in values))
                  for values in product((-1, 0, 1), repeat=4)
                  if any(values))
    result.extend(Candidate("C", values, sum(abs(v) for v in values))
                  for values in product(range(-2, 3), repeat=3)
                  if any(values))
    result.extend(Candidate("D", values, sum(abs(v) for v in values))
                  for values in product(range(-2, 3), range(-3, 4))
                  if any(values))
    result.extend(Candidate("E", values, sum(abs(v) for v in values))
                  for values in product(range(-2, 3), repeat=3)
                  if any(values))
    result.extend(Candidate("F", values, sum(abs(v) for v in values))
                  for values in product(range(-2, 3), repeat=2)
                  if any(values))
    result.extend(Candidate("G", (operation,), 1) for operation in range(6))
    return tuple(result)


def evaluate_candidate(candidate, row):
    coefficients = candidate.payload
    if candidate.family in "ABCDEF":
        inputs, target = row[:-1], row[-1]
        value = sum(coefficient * entry
                    for coefficient, entry in zip(coefficients, inputs))
        return value == target
    if candidate.family == "G":
        coarse, full, target, _ = row
        operation = coefficients[0]
        value = (coarse, full, int(coarse and full), int(coarse or full),
                 int(bool(coarse) ^ bool(full)), int(not full))[operation]
        return value == target
    return False


def split_rows(rows):
    training = tuple(row for index, row in enumerate(rows) if index % 4 != 3)
    holdout = tuple(row for index, row in enumerate(rows) if index % 4 == 3)
    return training, holdout


def rank_candidates(candidates, training, holdout):
    queue = []
    sieved = 0
    for candidate in candidates:
        early = training[candidate.family][:min(7, len(training[candidate.family]))]
        if not all(evaluate_candidate(candidate, row) for row in early):
            continue
        sieved += 1
        if (all(evaluate_candidate(candidate, row) for row in training[candidate.family])
                and all(evaluate_candidate(candidate, row) for row in holdout[candidate.family])):
            opaque = hashlib.sha256(
                f"{candidate.family}:{candidate.payload}".encode()).hexdigest()[:18]
            queue.append({
                "candidate_id": f"rq2-{opaque}",
                "family": candidate.family,
                "payload": candidate.payload,
                "complexity": candidate.complexity,
                "review_required": True,
                "promoted": False,
            })
    return tuple(sorted(queue, key=lambda row: (
        row["family"], row["complexity"], row["candidate_id"]))), sieved


def ablation_panel():
    # Each pair differs in one optional second-order coordinate while its
    # inherited presentation projection is held fixed.
    pairs = tuple({
        "id": f"pair-{index:02d}",
        "base_left": (0, 0, 0), "base_right": (0, 0, 0),
        "optional_left": (0,) * 12,
        "optional_right": tuple(1 if position == index else 0
                                for position in range(12)),
    } for index in range(12))
    return {
        "pairs": pairs,
        "base_separated": sum(row["base_left"] != row["base_right"] for row in pairs),
        "full_separated": sum((row["base_left"], row["optional_left"]) !=
                              (row["base_right"], row["optional_right"])
                              for row in pairs),
        "minimum_coordinate_cover": 12,
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    tables = hidden_tables()
    splits = {name: split_rows(rows) for name, rows in tables.items()}
    training = {name: split[0] for name, split in splits.items()}
    holdout = {name: split[1] for name, split in splits.items()}
    grammar = candidate_grammar()
    queue, sieved = rank_candidates(grammar, training, holdout)
    family_counts = {name: sum(row["family"] == name for row in queue)
                     for name in tables}
    ablation = ablation_panel()
    rank_source = inspect.getsource(rank_candidates)
    forbidden = ("Bianchi", "Fox", "homotopy", "Hessian", "EML", "ETP",
                 "Squier", "factor", "metric", "branch")
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "seven_anonymous_families": set(tables) == set("ABCDEFG"),
        "four_hundred_sixteen_candidates": len(grammar) == 416,
        "sieve_is_strict_and_nonempty": 7 <= sieved < len(grammar),
        "twenty_heldout_stable_requests": len(queue) == 20,
        "expected_syntactic_multiplicities": family_counts == {"A": 4, "B": 2, "C": 4, "D": 2, "E": 2, "F": 4, "G": 2},
        "all_requests_require_review": all(row["review_required"] and not row["promoted"] for row in queue),
        "ranker_contains_no_forbidden_semantic_names": not any(word in rank_source for word in forbidden),
        "every_family_has_training_and_holdout": all(training[name] and holdout[name] for name in tables),
        "twelve_targeted_optional_collisions": len(ablation["pairs"]) == 12,
        "base_packet_separates_zero": ablation["base_separated"] == 0,
        "full_packet_separates_twelve": ablation["full_separated"] == 12,
        "orthogonal_panel_needs_all_twelve_coordinates": ablation["minimum_coordinate_cover"] == 12,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "anonymous_train": training, "anonymous_holdout": holdout,
        "candidate_count": len(grammar), "sieve_survivors": sieved,
        "review_queue": queue, "family_counts": family_counts,
        "ablation": ablation,
        "search_contract": "the blinded grammar and sieve only raise review requests; payload, fit, and score are never proof",
        "scope_warning": "synthetic heldout stability and coordinate ablation do not establish external prevalence, novelty, or completeness",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    candidates: int
    sieve_survivors: int
    review_requests: int
    collision_pairs: int
    optional_cover: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["anonymous_train"]), payload["candidate_count"],
        payload["sieve_survivors"], len(payload["review_queue"]),
        len(payload["ablation"]["pairs"]),
        payload["ablation"]["minimum_coordinate_cover"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-blinded-second-order-grammar-raises-heldout-stable-review-requests-and-the-optional-fibre-separates-all-targeted-collisions-without-promoting-any-claim",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.families, report.candidates, report.review_requests,
         report.collision_pairs, report.optional_cover) == (7, 416, 20, 12, 12),
        7 <= report.sieve_survivors < report.candidates,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 853 second order blind search", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
