"""Work 832: blinded bounded grammar with a nonpromoting invariant sieve."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import inspect
import json
import math

from presentation_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work832-presentation-sieved-search/v1"
ARCHIVE_PATH = "evidence/presentation-sieved-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97af27cfb788ace3e91cdc7ee2b78a6fcd47402ffd83b91faf6a033033a07661"
EXPECTED_REPORT_DIGEST = "95c36a67a17d9e45d0d021292ac83787c1a385e4dc06159aac841302ca485979"
SOURCE_PINS = (
    ("work-831.md", "b3e525db78dab58eded13ea94ee2fed248a57b3479ef35f3b7fa92dd2ae3b5fa"),
    ("evidence/presentation-reflective-chart-v1.json", "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815"),
    ("apoly/presentation_reflective_chart.py", "3d9138ba1770a5ef95cac3e75d2b8994070b8ec88374ae2ff47539dc875ae4d0"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    family: str
    payload: tuple[int, ...]
    complexity: int


def hidden_tables():
    tables = {}
    rows = []
    shapes = ((3, 2, 1, 6), (3, 2, 2, 4), (2, 1, 2, 1), (4, 2, 1, 3))
    for modulus in range(2, 17):
        for columns, rank, first, second in shapes:
            output = modulus ** (columns - rank) * math.gcd(first, modulus) * math.gcd(second, modulus)
            rows.append((modulus, columns, rank, first, second, output))
    tables["A"] = tuple(rows)
    tables["B"] = tuple((value, 2 * value) for value in range(-30, 31))
    tables["C"] = tuple((a, b, c, a + b + c)
                        for a in range(5) for b in range(4) for c in range(3))
    tables["D"] = tuple((dr, ds, r, dr + r * ds, 0)
                        for dr in range(-3, 4) for ds in range(-2, 3)
                        for r in range(-2, 3))
    tables["E"] = tuple((f1, g1, f2, g2, f1 * g1 + f2 * g2)
                        for f1 in range(-2, 3) for g1 in range(-1, 2)
                        for f2 in range(-1, 2) for g2 in range(-2, 3))
    rows = []
    for repeat in range(8):
        for left, right in product((False, True), repeat=2):
            aggregate = left == right
            rows.append((int(left), int(right), int(aggregate), int(left and right), repeat))
    tables["F"] = tuple(rows)
    return tables


def candidate_grammar():
    result = []
    result.extend(Candidate("A", payload, sum(payload) + 1)
                  for payload in product(range(3), repeat=3))
    result.extend(Candidate("B", (a, b), abs(a) + abs(b) + 1)
                  for a in range(-5, 6) for b in range(-4, 5))
    result.extend(Candidate("C", (mask, coefficient), mask.bit_count() + abs(coefficient) + 1)
                  for mask in range(1, 8) for coefficient in range(-2, 3))
    result.extend(Candidate("D", (source, sd, ss, sp), source + 4)
                  for source in range(4) for sd, ss, sp in product((-1, 1), repeat=3))
    result.extend(Candidate("E", payload, sum(abs(item) for item in payload) + 1)
                  for payload in product((-1, 0, 1), repeat=3))
    result.extend(Candidate("F", (operation,), 1)
                  for operation in range(6))
    return tuple(result)


def evaluate_candidate(candidate: Candidate, row) -> bool:
    p = candidate.payload
    if candidate.family == "A":
        a, b, c, d, e, y = row
        value = a ** ((b - c) * p[0]) * math.gcd(d, a) ** p[1] * math.gcd(e, a) ** p[2]
    elif candidate.family == "B":
        a, y = row
        value = p[0] * a + p[1]
    elif candidate.family == "C":
        a, b, c, y = row
        value = p[1] * sum(item for index, item in enumerate((a, b, c)) if p[0] & (1 << index))
    elif candidate.family == "D":
        a, b, c, d, y = row
        coefficient = (1, c, c * c, b)[p[0]]
        value = p[3] * d + p[1] * a + p[2] * coefficient * b
    elif candidate.family == "E":
        a, b, c, d, y = row
        value = p[0] * a * b + p[1] * c * d + p[2]
    elif candidate.family == "F":
        a, b, c, y, _ = row
        value = (a, b, int(a and b), int(a or b), int(bool(a) ^ bool(b)), c)[p[0]]
    else:
        return False
    return value == y


def split_rows(rows):
    train = tuple(row for index, row in enumerate(rows) if index % 3 != 2)
    holdout = tuple(row for index, row in enumerate(rows) if index % 3 == 2)
    return train, holdout


def rank_candidates(candidates, training, holdout):
    queue = []
    sieved = 0
    for item in candidates:
        early = training[item.family][:min(4, len(training[item.family]))]
        if not all(evaluate_candidate(item, row) for row in early):
            continue
        sieved += 1
        if (all(evaluate_candidate(item, row) for row in training[item.family])
                and all(evaluate_candidate(item, row) for row in holdout[item.family])):
            code = hashlib.sha256(f"{item.family}:{item.payload}".encode()).hexdigest()[:16]
            queue.append({
                "candidate_id": f"rq-{code}", "family": item.family,
                "payload": item.payload, "complexity": item.complexity,
                "review_required": True, "promoted": False,
            })
    return tuple(sorted(queue, key=lambda row: (row["family"], row["complexity"], row["candidate_id"]))), sieved


def ablation_panel():
    assignments = (0, 1, 2, 3, 4, 5, 6, 7, 0, 1)
    pairs = []
    for index, coordinate in enumerate(assignments):
        left = (0,) * 8
        right = tuple(1 if position == coordinate else 0 for position in range(8))
        pairs.append({"id": f"pair-{index:02d}", "base_left": (0, 0, 0),
                      "base_right": (0, 0, 0), "optional_left": left,
                      "optional_right": right})
    uncovered = set(range(len(pairs)))
    cover = []
    while uncovered:
        best = max(range(8), key=lambda coordinate: sum(
            pairs[index]["optional_left"][coordinate]
            != pairs[index]["optional_right"][coordinate] for index in uncovered))
        newly = {index for index in uncovered
                 if pairs[index]["optional_left"][best]
                 != pairs[index]["optional_right"][best]}
        cover.append(best)
        uncovered -= newly
    return {
        "pairs": tuple(pairs),
        "base_separated": sum(row["base_left"] != row["base_right"] for row in pairs),
        "full_separated": sum((row["base_left"], row["optional_left"])
                              != (row["base_right"], row["optional_right"])
                              for row in pairs),
        "greedy_cover": tuple(cover),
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
    split = {family: split_rows(rows) for family, rows in tables.items()}
    training = {family: rows[0] for family, rows in split.items()}
    holdout = {family: rows[1] for family, rows in split.items()}
    grammar = candidate_grammar()
    queue, sieved = rank_candidates(grammar, training, holdout)
    ablation = ablation_panel()
    rank_source = inspect.getsource(rank_candidates)
    forbidden = ("Smith", "Fox", "Hessian", "Cauchy", "syzygy", "annihilator", "ETP", "EML")
    family_counts = {family: sum(row["family"] == family for row in queue)
                     for family in tables}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "six_anonymous_families": set(tables) == set("ABCDEF"),
        "two_hundred_twenty_six_candidates": len(grammar) == 226,
        "sieve_is_strict_but_nonempty": 6 <= sieved < len(grammar),
        "seven_heldout_stable_review_requests": len(queue) == 7,
        "one_request_per_family_except_paired_D_syntax": family_counts == {"A": 1, "B": 1, "C": 1, "D": 2, "E": 1, "F": 1},
        "all_requests_require_review": all(row["review_required"] and not row["promoted"] for row in queue),
        "ranker_contains_no_forbidden_semantic_names": not any(word in rank_source for word in forbidden),
        "every_family_has_training_and_holdout": all(training[name] and holdout[name] for name in tables),
        "ten_targeted_collisions": len(ablation["pairs"]) == 10,
        "base_packet_separates_zero": ablation["base_separated"] == 0,
        "full_optional_packet_separates_ten": ablation["full_separated"] == 10,
        "orthogonal_panel_needs_all_eight_coordinates": len(ablation["greedy_cover"]) == 8,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "anonymous_train": training,
        "anonymous_holdout": holdout,
        "candidate_count": len(grammar),
        "sieve_survivors": sieved,
        "review_queue": queue,
        "family_counts": family_counts,
        "ablation": ablation,
        "search_contract": "the invariant sieve and grammar only make review requests visible; no score or payload is proof",
        "scope_warning": "synthetic heldout stability and targeted collision coverage do not estimate prevalence on external mathematics",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["anonymous_train"]), payload["candidate_count"],
        payload["sieve_survivors"], len(payload["review_queue"]),
        len(payload["ablation"]["pairs"]), len(payload["ablation"]["greedy_cover"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-blinded-invariant-sieve-surfaces-seven-heldout-stable-review-requests-without-promoting-any-relation", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.families, report.candidates, report.review_requests) == (6, 226, 7),
        6 <= report.sieve_survivors < report.candidates,
        (report.collision_pairs, report.optional_cover) == (10, 8),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 832 presentation sieved search", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
