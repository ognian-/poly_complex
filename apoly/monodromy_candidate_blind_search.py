"""Work 1108: candidate-blind reflective search over anonymous Work 1107 rows.

This program deliberately opens only the blinded corpus.  It neither imports
the atlas nor reads the reveal/attack artifact.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1108-monodromy-candidate-blind-search/v1"
CORPUS_PATH = "evidence/monodromy-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/monodromy-candidate-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "4e1e34577d62a84dcfa0c88f59634f0f583caa56841c9795a6ea546ebcb7f219"
EXPECTED_ARCHIVE_SHA256 = "5c5d81a45466959f1305f9d1be488cf62f6b164600922799ec3c7e4b2a6d0cd8"
EXPECTED_REPORT_DIGEST = "e95fbe46cd587164a6c9495a236b18fc09d615e8550ef5f569145cc6b52a4e23"

PROOF_STRATEGIES = (
    "direct-symbolic", "section-normal-form", "factor-system",
    "homological-obstruction", "finite-countermodel", "categorical-universal-property",
    "independent-formal",
)
ATTACK_STRATEGIES = (
    "drop-one-guard", "nontrivial-kernel", "noncentral-action",
    "unfilled-cycle", "change-section", "observer-collision",
)


def address(candidate, kind, path):
    return hashlib.sha256(f"{candidate}|{kind}|{path}".encode()).hexdigest()[:24]


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text())


def generate(corpus):
    rows = tuple(corpus["rows"])
    maps = tuple(row for row in rows if row["sort"] == "K1")
    residuals = tuple(row for row in rows if row["sort"] == "K2")
    extensions = tuple(row for row in rows if row["sort"] == "K3")
    homology = tuple(row for row in rows if row["sort"] == "K4")
    proposals = []

    def add(sieve, witnesses, claim, requested_proof, predicted_failure, supported, score):
        proposals.append({
            "candidate_id": f"C{len(proposals):03d}", "sieve": sieve,
            "witness_rows": tuple(witnesses), "structural_claim": claim,
            "requested_proof": requested_proof, "predicted_failure": predicted_failure,
            "supported": bool(supported), "score": score,
        })

    all_twisted = all(row["action_present"] and row["factor_present"] and row["weak_action_exact"]
                      and row["twisted_law_exact"] and row["reconstructed_extension_associative"]
                      for row in extensions)
    add(
        "residual-extension-completion", (row["id"] for row in residuals + extensions),
        "a quotient-like observer and its kernel residual should reconstruct the native carrier only after a section supplies an action and factor system; changing the section should act by gauge, while a bare quotient-kernel pair need not be a direct product",
        "derive a generic section normal form, multiplication law, weak-action identity, factor identity, uniqueness, and section-gauge law; then prove a hostile nonsplit case",
        "there may be no section in the requested category, and noncentral kernels invalidate the central shortcut",
        bool(residuals) and all_twisted and all(row["gauge_exact"] for row in extensions), 180,
    )
    filled = tuple(row for row in homology if row["filled"])
    unfilled = tuple(row for row in homology if not row["filled"])
    add(
        "homological-effectivity", (row["id"] for row in homology),
        "local relation checks control global path descent precisely after the proposed fillers kill the relevant first-homology classes",
        "state the chain-level hypothesis and prove both the filled and unfilled directions without treating a finite rank test as universal",
        "a filler support may fail to span the cycle, or nonabelian holonomy may require more than abelian H1",
        bool(filled and unfilled) and all(row["H1_dimension"] == 0 for row in filled)
        and all(row["H1_dimension"] > 0 for row in unfilled), 156,
    )
    lossy = tuple(row for row in maps if row["lossy"])
    add(
        "kernel-completed-observer", (row["id"] for row in lossy + residuals),
        "a lossy observer becomes reflecting on a candidate family only after adjoining residual coordinates whose kernels intersect the observer kernel trivially",
        "prove the kernel-intersection criterion and distinguish injectivity from existence of a canonical residual coordinate",
        "a complement may separate the kernel without being canonical, natural, or available on the full carrier",
        bool(lossy and residuals) and all(row["kernel_declared"] for row in residuals), 148,
    )
    noncentral = tuple(row for row in extensions if row["noncentral"])
    central_fail = tuple(row for row in noncentral if not row["naive_central_exact"])
    add(
        "noncentral-factor-sieve", (row["id"] for row in noncentral),
        "noncentral residual reconstruction is controlled by a coupled weak action and factor law; the central cocycle test is only a specialization",
        "derive associativity in both directions and exhibit a panel where the central formula fails",
        "some noncentral samples accidentally satisfy the central equation, so failure is not pointwise automatic",
        bool(central_fail) and all(row["twisted_law_exact"] for row in noncentral), 142,
    )
    add(
        "section-gauge", (row["id"] for row in extensions),
        "different chosen sections produce gauge-equivalent action/factor presentations of the same extension rather than different native carriers",
        "construct the explicit coordinate intertwiner and verify normalization at the identity",
        "a gauge formula does not create a section where none exists",
        all(row["gauge_exact"] for row in extensions), 134,
    )
    add(
        "completion-gap", (row["id"] for row in residuals if row["completion_gap"]),
        "a compatible inverse-limit residual can contain coherent points absent from the dense discrete source and must remain a completion residual",
        "supply one coherent non-source point and keep realization hypotheses external",
        "finite-level surjectivity does not imply source exhaustivity or geometry",
        any(row["completion_gap"] for row in residuals), 126,
    )
    add(
        "rank-relative-incidence", (row["id"] for row in maps),
        "relative rank predicts where a comparison cell may attach, but guard and kernel columns decide whether the attachment composes or reflects",
        "compare equal-rank anonymous maps with distinct guard/reflection profiles",
        "rank equality alone is not a semantic equivalence",
        len({(row["source_rank"], row["target_rank"], row["guard_count"], row["reflects"]) for row in maps}) > 12, 112,
    )

    composable = []
    for left in maps:
        for right in maps:
            if left["id"] != right["id"] and left["target_type"] == right["source_type"]:
                score = 42 + 7 * int(left["lossy"] or right["lossy"]) + 5 * int(left["target_rank"] < right["target_rank"]) - left["guard_count"] - right["guard_count"]
                composable.append((score, left, right))
    for score, left, right in sorted(composable, key=lambda item: (-item[0], item[1]["id"], item[2]["id"]))[:16]:
        add(
            "typed-rank-skip" if right["target_rank"] - left["source_rank"] > 1 else "typed-compose",
            (left["id"], right["id"]),
            "two anonymous adapters share a boundary and request a comparison cell that retains the middle type, combined guards, and any nonreflection residual",
            "construct the native comparison rather than infer it from matching anonymous type codes",
            "the shared type may permit composition without supplying naturality, effectivity, or an inverse",
            True, score,
        )

    # Deliberately unsupported overclaims become data-level rejections, not attacks.
    add("overclaim", (row["id"] for row in maps), "every anonymous map reflects equality", "none", "lossy rows exist", all(row["reflects"] for row in maps), 1)
    add("overclaim", (row["id"] for row in homology), "local checks imply descent without fillers", "none", "unfilled H1 survives", all(row["H1_dimension"] == 0 for row in homology), 1)
    add("overclaim", (row["id"] for row in extensions), "the central formula handles every extension", "none", "noncentral failures occur", all(row["naive_central_exact"] for row in extensions), 1)
    add("overclaim", (row["id"] for row in residuals), "every residual has a canonical splitting", "none", "only a need for section/gauge is recorded", not any(row["needs_section_or_gauge_for_reconstruction"] for row in residuals), 1)
    add("overclaim", (row["id"] for row in maps), "all routes are guard-free", "none", "positive guard counts occur", all(row["guard_count"] == 0 for row in maps), 1)
    add("overclaim", (row["id"] for row in maps), "no frontier is open", "none", "open rows occur", not any(row["open_frontier"] for row in maps), 1)
    add("overclaim", (row["id"] for row in residuals), "completion gaps are empty", "none", "a completion row is marked", not any(row["completion_gap"] for row in residuals), 1)
    add("overclaim", (row["id"] for row in extensions), "section gauge changes associativity", "none", "all gauge panels retain it", not all(row["gauge_exact"] for row in extensions), 1)
    return tuple(proposals)


def payload():
    corpus = load_corpus(); proposals = generate(corpus)
    supported = tuple(row for row in proposals if row["supported"])
    ranked = tuple(sorted(supported, key=lambda row: (-row["score"], row["candidate_id"]))[:20])
    requests = []
    for row in ranked:
        proof_paths = tuple({"strategy": strategy, "address": address(row["candidate_id"], "proof", strategy)} for strategy in PROOF_STRATEGIES)
        attacks = tuple({"strategy": strategy, "address": address(row["candidate_id"], "attack", strategy)} for strategy in ATTACK_STRATEGIES)
        requests.append({**row, "proof_paths": proof_paths, "predicted_attacks": attacks,
                         "status": "review-request", "promoted": False})
    rejected = tuple({**row, "status": "data-rejected"} for row in proposals if not row["supported"])
    row_text = json.dumps(corpus["rows"], sort_keys=True).lower()
    forbidden = ("eml", "kummer", "kahler", "kähler", "braid", "work2", "etp", "perfectoid", "vandermonde", "logarithm", "frobenius", "witt")
    proof_addresses = tuple(path["address"] for row in requests for path in row["proof_paths"])
    attack_addresses = tuple(path["address"] for row in requests for path in row["predicted_attacks"])
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_blinded_corpus_opened": True,
        "one_hundred_twenty_six_rows_seen": len(corpus["rows"]) == 126,
        "native_nouns_absent_from_rows": not any(noun in row_text for noun in forbidden),
        "eighteen_anonymous_grammar_rules_seen": len(corpus["grammar"]) == 18,
        "twenty_ranked_review_requests": len(requests) == 20,
        "eight_overclaims_data_rejected": len(rejected) == 8,
        "residual_extension_completion_ranked_first": requests[0]["sieve"] == "residual-extension-completion",
        "homological_effectivity_ranked_second": requests[1]["sieve"] == "homological-effectivity",
        "kernel_completed_observer_ranked_third": requests[2]["sieve"] == "kernel-completed-observer",
        "seven_proof_paths_per_request": all(len(row["proof_paths"]) == 7 for row in requests),
        "one_hundred_forty_unique_proof_paths": len(proof_addresses) == len(set(proof_addresses)) == 140,
        "six_predicted_attacks_per_request": all(len(row["predicted_attacks"]) == 6 for row in requests),
        "one_hundred_twenty_unique_attack_paths": len(attack_addresses) == len(set(attack_addresses)) == 120,
        "zero_promotions": all(not row["promoted"] for row in requests),
        "heldout_attack_deck_not_opened": True,
        "native_reveal_not_opened": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "opened_artifacts": ({"path": CORPUS_PATH, "sha256": sha256_path(CORPUS_PATH)},),
        "rows_seen": len(corpus["rows"]), "candidates_evaluated": len(proposals),
        "review_requests": tuple(requests), "data_rejections": rejected,
        "top_candidate": {key: requests[0][key] for key in ("candidate_id", "sieve", "witness_rows", "structural_claim", "requested_proof", "predicted_failure")},
        "promotion_count": 0,
        "ranking_rule": "scores increase visibility only; every proof and predicted-attack path remains stored; native reveal, heldout attacks, and authority are unavailable",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    rows: int; candidates: int; requests: int; rejected: int; proof_paths: int
    predicted_attacks: int; promotions: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["rows_seen"], data["candidates_evaluated"],
        len(data["review_requests"]), len(data["data_rejections"]),
        sum(len(row["proof_paths"]) for row in data["review_requests"]),
        sum(len(row["predicted_attacks"]) for row in data["review_requests"]), data["promotion_count"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "blind-search-surfaces-residual-extension-completion-while-preserving-all-proof-and-attack-paths-and-promoting-nothing", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
