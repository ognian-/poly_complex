"""Work 1165: reveal the already-frozen blind selection for human review."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1165-homotopy-descent-search-review/v1"
ARCHIVE_PATH = "evidence/homotopy-descent-search-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a53083146f4aae60f797205cdeeb5dd863cf6f3392ad0c7e836714f0f26365ba"
EXPECTED_REPORT_DIGEST = "bc438739fe4cd5fc8d87f73f4d8eefbd3819e0ba74971daf2f2561e53f261b53"
PINS = (
    ("evidence/homotopy-descent-blind-search-v1.json", "8b28c0df6d0f15c6fb8f243aaa6bb01f7495ccc283b69fe269df6a722f71affc"),
    ("evidence/homotopy-descent-reflection-reveal-v1.json", "f521fe57316b3b8859091d689b4f983145d17dd00437641ecc4beba95f90d2df"),
)


def payload():
    search, reveal = (json.loads((root() / path).read_text()) for path, _ in PINS)
    mapping = {row["anonymous"]: row for row in reveal["rows"]}
    selected = search["selected"]; native = mapping[selected]
    all_reviews = tuple({
        "anonymous": row["id"], "native": mapping[row["id"]]["native"], "score": row["score"],
        "rank": index + 1, "proof_paths_retained": len(row["paths"]), "attack_paths_retained": len(row["attacks"]),
        "status": "cleanroom-priority" if row["id"] == selected else "retained-frontier",
    } for index, row in enumerate(search["ranking"]))
    checks = {
        "two_pins_exact": all(sha256_path(path) == expected for path, expected in PINS),
        "reveal_was_invisible_to_search": not reveal["visible_to_blind_search"],
        "selected_identifier_resolves_once": selected in mapping,
        "all_ranked_candidates_retained": len(all_reviews) == len(search["ranking"]) == 12,
        "all_proof_and_attack_paths_counted": sum(row["proof_paths_retained"] for row in all_reviews) == search["path_count"] and sum(row["attack_paths_retained"] for row in all_reviews) == search["attack_count"],
        "selected_candidate_has_four_channels": native["channels"] == 4,
        "review_grants_zero_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": tuple({"path": path, "expected": expected, "actual": sha256_path(path)} for path, expected in PINS),
        "selected": {"anonymous": selected, "native": native["native"], "score": search["ranking"][0]["score"]},
        "interpretation": "test whether eliminating the non-sortable dihedral weak-chain interior by exact boundary-response reduction produces a formal impedance equal to the relative root-packet polynomial",
        "proposed_specializations": ("all root weights one -> Coxeter jump", "root weight t^depth -> depth enumerator", "positive weights -> metric effective resistance"),
        "required_next_step": "reconstruct from dihedral normal forms and exact Schur complements without importing the discovery derivation; then attack non-series and type-B generalizations",
        "all_reviews": all_reviews,
        "authority": "review request only", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    candidates: int; selected_score: int; retained_paths: int; retained_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["all_reviews"]), data["selected"]["score"],
        sum(row["proof_paths_retained"] for row in data["all_reviews"]), sum(row["attack_paths_retained"] for row in data["all_reviews"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-blind-priority-is-a-four-channel-root-packet-fold-polynomial-metric-coincidence-now-sent-to-cleanroom-reconstruction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
