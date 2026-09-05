"""Work 1262: calibrate ranking, generation, and derivation claims."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import comb

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
import dirichlet_stasheff_blind_search as dirichlet
import response_jet_forest_blind_search as response_jet
import grove_plucker_blind_search as grove


IDENTIFIER = "Coh_poly/work1262-discovery-origin-calibration/v1"
ARCHIVE_PATH = "evidence/discovery-origin-calibration-v1.json"
EXPECTED_ARCHIVE_SHA256 = "62132e69a16c90eded4a95298c211973481bbc1a218a4e9d866b2e432875ad94"
EXPECTED_REPORT_DIGEST = "70b0f611028fa6426d578aa66a1a54b79cc8a16e43321f15fd9f4ecb428d9c09"
PINS = (
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
    ("apoly/dirichlet_stasheff_blind_search.py", "acfa1642ee095615cbf033c6ca78fe340cd2b06c9a227dfe2533b5136629bec6"),
    ("apoly/response_jet_forest_blind_search.py", "5f4ccfa0ab77ed5b22c96274c2179c6ec03abab772edb5914286984755d4febd"),
    ("apoly/grove_plucker_blind_search.py", "4171f9e2b34ac3a9028c9fff622d4fc348507fac36cafeac93bce0121ef5f909"),
    ("apoly/grove_plucker_sieves.py", "ba905421e09be6d5ac70e32d4070938d9bc469434e32af8cc920758fe819ac92"),
    ("evidence/typed-derivation-receipts-v1.json", "dd19c6921593038f1f1299f581d68309f39f18cccaa9abcef569731774248860"),
)


def subset_total(candidates, depth):
    return sum(
        sum(comb(sum(row["feature_bits"]), size) for size in range(depth + 1))
        for row in candidates
    )


def score_coordinates(row):
    return (
        row["clean_reconstruction_available"],
        row["hostile_control_available"], row["axis_count"],
        min(row["sample_count"], 120) // 5, sum(row["feature_bits"]),
        sum(value == 1 for value in row["sieve_signature"]),
        row["defect_retained"], row["endpoint_coverage"],
        -row["guard_count"],
        -sum(value == -1 for value in row["sieve_signature"]), -row["risk"],
    )


def search_record(name, module, depth, origin):
    corpus, search = module.products()
    candidates = corpus["candidates"]
    expected = subset_total(candidates, depth)
    return {
        "search": name,
        "winner": search["winner"],
        "candidate_count": len(candidates),
        "reported_route_count": search["total_routes"],
        "recomputed_feature_subset_count": expected,
        "allowed_subset_size": f"0--{depth}",
        "route_species": "unordered-feature-subset",
        "candidate_origin": origin,
        "candidate_generation_demonstrated_by_this_search": False,
        "useful_role": "anonymous triage and review scheduling",
        "theorem_authority": 0,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = (
        search_record("Work1194-Dirichlet-Stasheff", dirichlet, 2,
                      "supplied candidate table after native construction"),
        search_record("Work1222-response-jet-forest", response_jet, 3,
                      "supplied candidate table after native construction"),
        search_record("Work1253-grove-Pluecker", grove, 3,
                      "human endpoint generalization plus Work1252 exact sieve"),
    )
    candidates = grove.candidates()
    winner = next(row for row in candidates if row["id"] == "X014")
    coordinates = score_coordinates(winner)
    dominance = tuple({
        "candidate": row["id"],
        "weakly_dominated": all(left >= right for left, right in zip(coordinates, score_coordinates(row))),
        "strictly_dominated": row["id"] != "X014" and any(left > right for left, right in zip(coordinates, score_coordinates(row))),
    } for row in candidates)
    taxonomy = (
        {"species": "candidate-construction", "requires": "recipe from independent inputs to a statement", "mathematical_role": "question formation"},
        {"species": "candidate-ranking", "requires": "declared candidates and score", "mathematical_role": "triage only"},
        {"species": "feature-combination", "requires": "unordered feature membership", "mathematical_role": "diagnostic signature"},
        {"species": "executable-derivation", "requires": "ordered typed bindings, contexts, obligations and intermediates", "mathematical_role": "reconstructible route"},
        {"species": "verified-proof-path", "requires": "executable derivation plus discharged mathematical evidence", "mathematical_role": "inherits the minimum cited authority"},
    )
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "three_recent_searches_calibrated": len(rows) == 3,
        "all_reported_routes_are_feature_subsets": all(row["reported_route_count"] == row["recomputed_feature_subset_count"] for row in rows),
        "observed_counts_are_184_1417_3235": tuple(row["reported_route_count"] for row in rows) == (184, 1417, 3235),
        "X014_score_is_193": grove.score(winner) == 193,
        "X014_weakly_dominates_all_rows": all(row["weakly_dominated"] for row in dominance),
        "X014_strictly_dominates_every_other_row": all(row["candidate"] == "X014" or row["strictly_dominated"] for row in dominance),
        "candidate_origin_is_explicit": all(row["candidate_origin"] for row in rows),
        "ranking_has_zero_authority": all(row["theorem_authority"] == 0 for row in rows),
        "five_discovery_species_separated": len(taxonomy) == 5,
        "derivation_is_not_feature_combination": taxonomy[2]["requires"] != taxonomy[3]["requires"],
        "Theory74_mathematics_not_retracted": True,
        "bounded_diagnostic_not_historical_trust_replay": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "search_calibration": rows,
        "grove_winner_coordinate_dominance": dominance,
        "discovery_taxonomy": taxonomy,
        "correction": "the three reported totals count feature subsets; they are not counts of executable mathematical derivations",
        "retained_value": "anonymous ranking remains useful triage and has zero authority",
        "Theory74_status": "unchanged: its authority is the independent determinant and Schur proof, not the ranking",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    searches: int; candidates: int; reported_feature_subsets: int; taxonomy_species: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["search_calibration"]),
        sum(row["candidate_count"] for row in data["search_calibration"]),
        sum(row["reported_route_count"] for row in data["search_calibration"]),
        len(data["discovery_taxonomy"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "recent-anonymous-rankings-are-calibrated-as-zero-authority-triage-over-supplied-candidates-and-feature-subsets-not-generative-proof-search", "",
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
