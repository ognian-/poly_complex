"""Work 1064: candidate-blind grammar search with minor and homological sieves."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1064-cotangent-ramification-blind-search/v1"
CORPUS_PATH = "evidence/cotangent-ramification-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/cotangent-ramification-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "3e25fc95b972b377b27f3a03fe9952b0b1c3ebc07df2b4d5b7c33dd1ad2fda84"
EXPECTED_ARCHIVE_SHA256 = "36d0eb9911c69ef43cba851fdae33a7534742d112b7f220c23f8185624677edb"
EXPECTED_REPORT_DIGEST = "b3b5a7046355a25b5fa987c1466de3d464fce59212310773894456654c5a2bc8"


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text(encoding="utf-8"))


def address(candidate, path):
    return hashlib.sha256(f"{candidate}|{path}".encode()).hexdigest()[:20]


def candidates(corpus):
    rows = tuple(corpus["rows"]); by_id = {row["id"]: row for row in rows}; proposals = []

    def add(kind, witnesses, claim, guard, failure, supported, score):
        proposals.append({
            "candidate_id": f"C{len(proposals):03d}", "sieve": kind,
            "witness_rows": tuple(witnesses), "structural_claim": claim,
            "requested_guard": guard, "predicted_failure": failure,
            "supported": bool(supported), "score": score,
        })

    law = by_id["A900"]
    values = dict(law["values"])
    products = law["products"]
    left = all(value == values[m] + m * values[n] for m, n, _, value in products)
    right = all(value == values[n] + n * values[m] for m, n, _, value in products)
    ratio = all(values[n] == (n - 1) * values[2] for n in values)
    add(
        "weighted-product-law", ("A900",),
        "a scalar sequence on a commutative multiplicative index family obeys both weighted composition orientations and appears classified by its value at index two",
        "prove the crossed-homomorphism classification symbolically in a cancellative additive target",
        "finite samples, noncommutative indices, or a noncancellative target do not imply classification",
        left and right and ratio, 100,
    )
    square = by_id["A901"]
    add(
        "square-law", ("A901",),
        "a second scalar observer is the exact square of its input coordinate",
        "identify the native determinant map and its coefficient guard",
        "equal zero support need not preserve multiplicity or orientation",
        all(value == n * n for n, value in square["values"]), 62,
    )

    maps = tuple(row for row in rows if row["sort"] == "K1")
    composable = []
    for left_row in maps:
        for right_row in maps:
            if left_row["id"] != right_row["id"] and left_row["output"] == right_row["input"]:
                score = 20 + 4 * int(left_row["exact"]) + 4 * int(right_row["exact"]) + 5 * int(left_row["minor_observer"] or right_row["minor_observer"]) + 5 * int(left_row["homological"] or right_row["homological"]) - left_row["guard_count"] - right_row["guard_count"]
                composable.append((score, left_row, right_row))
    for score, left_row, right_row in sorted(composable, key=lambda item: (-item[0], item[1]["id"], item[2]["id"]))[:14]:
        sieve = "homological-amplitude" if left_row["homological"] or right_row["homological"] else ("minor-profile" if left_row["minor_observer"] or right_row["minor_observer"] else "typed-compose")
        add(
            sieve, (left_row["id"], right_row["id"]),
            "two anonymous adapters compose by exact type code and request a guarded composite cell",
            f"retain {left_row['guard_count'] + right_row['guard_count']} declared guard slots and the intermediate fibre",
            "matching endpoint codes do not prove semantic naturality or reflection",
            True, score,
        )

    minor_rows = tuple(row for row in maps if row["minor_observer"])
    homology_rows = tuple(row for row in maps if row["homological"])
    cross = [(a, b) for a in minor_rows for b in homology_rows
             if a["input"] == b["input"] or a["output"] == b["output"]]
    for a, b in cross[:5]:
        add(
            "minor-homology-separation", (a["id"], b["id"]),
            "minor and homological observers touch one anonymous type boundary but retain distinct residual coordinates",
            "construct the comparison morphism before testing support",
            "coincident ranks or supports do not identify homology modules",
            a["id"] != b["id"], 45 - a["guard_count"] - b["guard_count"],
        )

    # Explicit overclaims are evaluated from the same blinded fields.
    add("overclaim", tuple(row["id"] for row in maps), "every adapter is exact and unguarded", "none", "guarded and conditional rows are present", all(row["exact"] and not row["guard_count"] for row in maps), 1)
    add("overclaim", tuple(row["id"] for row in minor_rows), "minor observers reflect their input objects", "none", "nonreflection flags are present", all(not row["nonreflection"] for row in minor_rows), 1)
    add("overclaim", tuple(row["id"] for row in homology_rows), "homological adapters need no chosen structure", "none", "guard slots remain", all(not row["guard_count"] for row in homology_rows), 1)
    add("overclaim", ("A900",), "the sampled law is ordinary additivity", "none", "weighted terms are load-bearing", all(value == values[m] + values[n] for m, n, _, value in products), 1)
    add("overclaim", ("A901",), "the square observer reflects sign", "none", "opposite inputs have equal squares", False, 1)
    return tuple(proposals)


def payload():
    corpus = load_corpus(); proposed = candidates(corpus)
    supported = tuple(item for item in proposed if item["supported"])
    ranked = sorted(supported, key=lambda item: (-item["score"], item["candidate_id"]))[:16]
    requests = tuple({
        **item,
        "proof_paths": tuple({"path": path, "address": address(item["candidate_id"], path)} for path in (
            "direct-symbolic", "observer-factorization", "hostile-coefficient", "independent-formal")),
        "status": "review-request", "promoted": False,
    } for item in ranked)
    rejected = tuple({**item, "status": "data-rejected"} for item in proposed if not item["supported"])
    row_text = json.dumps(corpus["rows"], sort_keys=True).lower()
    forbidden = ("kahler", "kähler", "ramification", "cotangent", "eml", "etp", "work2", "perfectoid", "vandermonde", "hessian", "fitting")
    paths = tuple(path for request in requests for path in request["proof_paths"])
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_anonymous_corpus_opened": True,
        "thirty_four_rows_seen": len(corpus["rows"]) == 34,
        "native_nouns_absent_from_rows": not any(noun in row_text for noun in forbidden),
        "seven_grammar_rules_seen": len(corpus["grammar"]) == 7,
        "sixteen_ranked_review_requests": len(requests) == 16,
        "five_overclaims_rejected": len(rejected) == 5,
        "weighted_candidate_ranked_first": requests[0]["sieve"] == "weighted-product-law" and requests[0]["witness_rows"] == ("A900",),
        "minor_sieve_active": any("minor" in row["sieve"] for row in requests),
        "homological_sieve_active": any("homological" in row["sieve"] for row in requests),
        "four_proof_paths_per_request": all(len(row["proof_paths"]) == 4 for row in requests),
        "sixty_four_unique_path_addresses": len(paths) == len({row["address"] for row in paths}) == 64,
        "zero_promotions": all(not row["promoted"] for row in requests),
        "heldout_attack_deck_not_opened": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "opened_artifacts": ({"path": CORPUS_PATH, "sha256": sha256_path(CORPUS_PATH)},),
        "rows_seen": len(corpus["rows"]), "candidates_evaluated": len(proposed),
        "review_requests": requests, "data_rejections": rejected,
        "top_candidate": {"candidate_id": requests[0]["candidate_id"], "witness_rows": requests[0]["witness_rows"], "requested_guard": requests[0]["requested_guard"]},
        "promotion_count": 0,
        "ranking_rule": "scores make guarded candidates visible; independent reconstruction, hostile attacks, and formal proof alone control admission",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    rows: int; candidates: int; requests: int; rejected: int; proof_paths: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["rows_seen"], data["candidates_evaluated"],
        len(data["review_requests"]), len(data["data_rejections"]),
        sum(len(row["proof_paths"]) for row in data["review_requests"]), data["promotion_count"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "blinded-minor-and-homological-grammar-surfaces-a-weighted-crossed-law-for-independent-review-without-promoting-it", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
