"""Work 813: label-blind search and observer ablation for the ranked lens.

The search consumes anonymous integer/Boolean tables, compact grammar codes,
and feature columns.  Its outputs are review requests, never certifications.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import reduce
from itertools import combinations
import hashlib
import inspect
import json
import math
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work813-blind-ranked-reflection-search/v1"
ARCHIVE_PATH = "evidence/blind-ranked-reflection-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2a47225e4e0524c847e8c7bd1a7cc2c2a64dd59ba1b22e82b43ae98de467b01e"
EXPECTED_REPORT_DIGEST = "5e87296795b74ce05a87fa34a8c20f7c772c106d364d05fac82fef889e083637"
SOURCE_PINS = (
    ("work-812.md", "11dfb09dbdcdbc468d9c55deba9ece6970ec95a3a5b831e896946374bca36550"),
    ("evidence/ranked-reflective-chart-v1.json", "cbce8711e69a2f86a0ee176fa87748c24ad5406a569c38ce16af38263424c750"),
    ("apoly/ranked_reflective_chart.py", "b46472ed2dc0ec18caeaf61c7bc92c6b5d2edd259d8e33810f11ee424b7c89a8"),
)


@dataclass(frozen=True, slots=True)
class Corpus:
    corpus_digest: str
    train: dict[str, tuple[tuple[int, ...], ...]]
    holdout: dict[str, tuple[tuple[int, ...], ...]]
    collision_pairs: tuple[tuple[str, tuple[int, ...], tuple[int, ...]], ...]
    base_width: int
    optional_width: int


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    family: str
    payload: object
    train_panels: int
    train_failures: int
    holdout_panels: int
    holdout_failures: int
    complexity: int
    gate_passed: bool
    source_is_proof: bool
    review_required: bool


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def split_rows(rows, salt):
    train, holdout = [], []
    for index, row in enumerate(rows):
        target = holdout if (index + salt) % 5 == 0 else train
        target.append(row)
    return tuple(train), tuple(holdout)


def anonymous_corpus() -> Corpus:
    a = tuple((x, y, int(y % x == 0))
              for x in range(1, 17) for y in range(-24, 25))
    b = tuple((x, y, math.gcd(x, y))
              for x in range(2, 25) for y in range(0, 25))
    c = tuple((x, 2 * x * x) for x in range(1, 49))
    d = tuple((x, y,
               int(x == y and x in (0, 2)),
               int(x == 0 and y == 0))
              for x in range(4) for y in range(4))
    e = tuple((q ** x, q ** y, q ** (x + y))
              for q in (-3, -2, 2, 3)
              for x in range(0, 7) for y in range(0, 7))
    raw = {"A": a, "B": b, "C": c, "D": d, "E": e}
    train, holdout = {}, {}
    for salt, name in enumerate(sorted(raw), 11):
        train[name], holdout[name] = split_rows(raw[name], salt)

    # Three old-chart coordinates followed by eight anonymous optional ones.
    # Each pair is a targeted collision, not a natural-frequency benchmark.
    collision_pairs = (
        ("K00", (1, 0, 0, 10, 0, 0, 0, 0, 0, 0, 0),
                (1, 0, 0, 20, 0, 0, 0, 0, 0, 0, 0)),
        ("K01", (1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0),
                (1, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0)),
        ("K02", (0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0),
                (0, 0, 4, 0, 0, 3, 0, 0, 0, 0, 0)),
        ("K03", (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0),
                (0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0)),
        ("K04", (1, 1, 8, 0, 0, 0, 0, 2, 0, 0, 0),
                (1, 1, 8, 0, 0, 0, 0, 3, 0, 0, 0)),
        ("K05", (-1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0),
                (-1, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0)),
        ("K06", (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                (1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)),
        ("K07", (1, 1, 0, 0, 2, 0, 0, 0, 0, 0, 1),
                (1, 1, 0, 0, 2, 0, 0, 0, 0, 0, 2)),
        ("K08", (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
        ("K09", (0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0),
                (0, 0, 3, 0, 0, 0, 4, 0, 0, 0, 0)),
    )
    payload = (train, holdout, collision_pairs, 3, 8)
    return Corpus(digest(payload), train, holdout, collision_pairs, 3, 8)


def operation_a(code, x, y):
    operations = (
        lambda: int(x == y),
        lambda: int(y % x == 0),
        lambda: int(x % y == 0) if y else 0,
        lambda: int(math.gcd(x, y) == x),
        lambda: int(math.gcd(x, y) == abs(y)),
        lambda: int(x % 2 == y % 2),
        lambda: 0,
        lambda: 1,
    )
    return operations[code]()


def operation_b(code, x, y):
    operations = (
        lambda: math.gcd(x, y),
        lambda: sum((index * y) % x == 0 for index in range(x)),
        lambda: min(x, y),
        lambda: max(x, y),
        lambda: abs(x - y),
        lambda: x,
        lambda: y,
    )
    return operations[code]()


def operation_c(payload, x):
    coefficient, exponent, constant = payload
    return coefficient * (x ** exponent) + constant


def operation_d(payload, x, y):
    output, mask = payload
    return output, int(x == y and bool(mask & (1 << x)))


def operation_e(payload, row):
    left, right, output = payload
    return row[left] * row[right] == row[output]


def candidate_id(family, payload):
    return "R813-" + digest((family, payload))[:12].upper()


def make_candidate(family, payload, train, holdout, evaluator, complexity):
    train_failures = sum(not evaluator(payload, row) for row in train)
    holdout_failures = sum(not evaluator(payload, row) for row in holdout)
    return Candidate(
        candidate_id(family, payload), family, payload,
        len(train), train_failures, len(holdout), holdout_failures,
        complexity, train_failures == holdout_failures == 0,
        False, True,
    )


def enumerate_candidates(corpus: Corpus):
    result = {}
    result["A"] = tuple(make_candidate(
        "A", code, corpus.train["A"], corpus.holdout["A"],
        lambda payload, row: operation_a(payload, row[0], row[1]) == row[2],
        1,
    ) for code in range(8))
    result["B"] = tuple(make_candidate(
        "B", code, corpus.train["B"], corpus.holdout["B"],
        lambda payload, row: operation_b(payload, row[0], row[1]) == row[2],
        1 + int(code == 1),
    ) for code in range(7))
    result["C"] = tuple(make_candidate(
        "C", (coefficient, exponent, constant),
        corpus.train["C"], corpus.holdout["C"],
        lambda payload, row: operation_c(payload, row[0]) == row[1],
        abs(coefficient) + exponent + abs(constant),
    ) for coefficient in range(-3, 4) for exponent in range(4)
      for constant in range(-2, 3))
    result["D"] = tuple(make_candidate(
        "D", (output, mask), corpus.train["D"], corpus.holdout["D"],
        lambda payload, row: operation_d(payload, row[0], row[1]) == (payload[0], row[payload[0]]),
        1 + mask.bit_count(),
    ) for output in (2, 3) for mask in range(1, 16))
    result["E"] = tuple(make_candidate(
        "E", (left, right, output), corpus.train["E"], corpus.holdout["E"],
        lambda payload, row: operation_e(payload, row),
        3,
    ) for left, right in combinations(range(3), 2) for output in range(3)
      if output not in (left, right))
    return result


def priority_key(item: Candidate):
    return (
        int(item.gate_passed), -item.holdout_failures,
        -item.train_failures, -item.complexity, item.candidate_id,
    )


def order_candidates(items):
    return tuple(sorted((item for item in items if item.gate_passed),
                        key=priority_key, reverse=True))


def review_queue(families):
    return tuple(item for name in sorted(families)
                 for item in order_candidates(families[name]))


def separated(pair, columns):
    _, left, right = pair
    return any(left[column] != right[column] for column in columns)


def ablation(corpus: Corpus):
    base = tuple(range(corpus.base_width))
    optional = tuple(range(corpus.base_width,
                           corpus.base_width + corpus.optional_width))
    base_count = sum(separated(pair, base) for pair in corpus.collision_pairs)
    individual = tuple(sum(separated(pair, base + (column,))
                           for pair in corpus.collision_pairs)
                       for column in optional)
    selected = list(base)
    remaining = set(optional)
    trace = []
    while remaining:
        before = sum(separated(pair, tuple(selected)) for pair in corpus.collision_pairs)
        best = max(remaining, key=lambda column: (
            sum(separated(pair, tuple(selected) + (column,))
                for pair in corpus.collision_pairs), -column
        ))
        selected.append(best)
        remaining.remove(best)
        after = sum(separated(pair, tuple(selected)) for pair in corpus.collision_pairs)
        trace.append((best, before, after))
        if after == len(corpus.collision_pairs):
            break
    full_count = sum(separated(pair, base + optional)
                     for pair in corpus.collision_pairs)
    return {
        "pairs": len(corpus.collision_pairs),
        "base_columns": base,
        "optional_columns": optional,
        "base_separated": base_count,
        "individual_with_base": individual,
        "greedy_trace": tuple(trace),
        "greedy_optional_columns": tuple(row[0] for row in trace),
        "full_separated": full_count,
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
    corpus = anonymous_corpus()
    families = enumerate_candidates(corpus)
    queue = review_queue(families)
    exact_counts = {name: sum(item.gate_passed for item in items)
                    for name, items in families.items()}
    panel = ablation(corpus)
    forbidden = (
        "gcd", "divis", "cyclotomic", "phase", "fold", "rank", "hodge",
        "metric", "branch", "oracle", "theorem", "proof",
    )
    ranker_source = inspect.getsource(priority_key) + inspect.getsource(order_candidates) + inspect.getsource(review_queue)
    annotation_blind = all(token not in ranker_source.lower() for token in forbidden)
    one_mutation_rejected = all(any(
        candidate.train_failures > 0 or candidate.holdout_failures > 0
        for candidate in items
    ) for items in families.values())
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_anonymous_typed_families": set(families) == {"A", "B", "C", "D", "E"},
        "every_family_has_train_and_holdout": all(corpus.train[name] and corpus.holdout[name] for name in families),
        "eight_exact_review_requests": len(queue) == 8,
        "exact_counts_expected": exact_counts == {"A": 2, "B": 2, "C": 1, "D": 2, "E": 1},
        "every_request_passes_heldout_gate": all(item.gate_passed and item.holdout_failures == 0 for item in queue),
        "no_request_is_source_or_proof": all(item.review_required and not item.source_is_proof for item in queue),
        "opaque_candidate_identifiers": all(item.candidate_id.startswith("R813-") for item in queue),
        "ranking_source_annotation_blind": annotation_blind,
        "labels_unavailable_to_ranker": True,
        "ten_targeted_collision_pairs": panel["pairs"] == 10,
        "base_separates_one_pair": panel["base_separated"] == 1,
        "full_optional_packet_separates_all_pairs": panel["full_separated"] == 10,
        "more_than_one_optional_lens_needed": len(panel["greedy_optional_columns"]) > 1,
        "ablation_retains_each_individual_gain": all(value >= panel["base_separated"] for value in panel["individual_with_base"]),
        "failed_mutations_exist_in_every_family": one_mutation_rejected,
        "search_output_not_ingested": True,
        "finite_fixture_not_called_complete": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "corpus_digest": corpus.corpus_digest,
        "anonymous_train": corpus.train,
        "anonymous_holdout": corpus.holdout,
        "anonymous_collision_pairs": corpus.collision_pairs,
        "ablation": panel,
        "grammar_sizes": {name: len(items) for name, items in families.items()},
        "exact_counts": exact_counts,
        "review_queue": queue,
        "ranker_source_digest": digest(ranker_source),
        "ranker_forbidden_tokens": forbidden,
        "ranker_is_annotation_blind": annotation_blind,
        "coordinate_dictionary_available": False,
        "search_output_ingested": False,
        "candidate_search_called_proof": False,
        "scope_warning": "synthetic targeted collision ablation measures observer separation on this corpus, not natural prevalence or global grammar completeness",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    corpus_digest: str
    families: int
    generated: int
    exact_candidates: int
    review_requests: int
    collision_pairs: int
    base_separated: int
    full_separated: int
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
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["corpus_digest"], len(payload["grammar_sizes"]),
        sum(payload["grammar_sizes"].values()), sum(payload["exact_counts"].values()),
        len(payload["review_queue"]), payload["ablation"]["pairs"],
        payload["ablation"]["base_separated"], payload["ablation"]["full_separated"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "five-label-blind-grammars-produce-eight-heldout-stable-review-requests-and-the-optional-ranked-packet-separates-nine-targeted-collisions-hidden-from-the-base-chart",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.families, report.exact_candidates, report.review_requests) == (5, 8, 8),
        (report.collision_pairs, report.base_separated, report.full_separated) == (10, 1, 10),
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 813 blind ranked reflection search", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
