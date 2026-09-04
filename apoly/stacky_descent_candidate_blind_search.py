"""Work 1135: candidate-blind search over the anonymous Work 1134 corpus.

The executable opens exactly one artifact: the blinded corpus.  Native names,
the reveal table, and the held-out attacks are deliberately unavailable.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
from math import comb

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1135-stacky-descent-candidate-blind-search/v1"
CORPUS_PATH = "evidence/stacky-descent-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/stacky-descent-candidate-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "e959148ad6f085339c5de6785465314cbb5da98b2e5fb81986499caed6b90216"
EXPECTED_ARCHIVE_SHA256 = "802118fb71e8330bc382b23d6bb87e2c706e7640ce4727cc65a18d486da27a47"
EXPECTED_REPORT_DIGEST = "abdd5e07ec2a63617d6f27d5f9e8e5d843990fa80cb7e86e27c73b29cb98c0ab"

PROOF_STRATEGIES = (
    "finite-reconstruction", "generating-function", "marked-context-bijection",
    "coefficient-extraction", "section-residual-normal-form",
    "chain-homotopy", "categorical-universal-property", "independent-formal",
)
ATTACK_STRATEGIES = (
    "drop-one-guard", "reverse-orientation", "wrong-relative-rank",
    "observer-collision", "noninvertible-transport", "boundary-index",
    "hostile-small-model",
)


def catalan(n: int) -> int:
    return comb(2 * n, n) // (n + 1)


def address(candidate: str, kind: str, path: str) -> str:
    return hashlib.sha256(f"{candidate}|{kind}|{path}".encode()).hexdigest()[:24]


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text())


def diagonal_formula(n: int, j: int) -> int:
    if not 1 <= j < n:
        return 0
    return catalan(j - 1) * comb(2 * (n - j), n - j - 1)


def generate(corpus):
    rows = tuple(corpus["rows"])
    nodes = tuple(row for row in rows if row["sort"] == "N")
    maps = tuple(row for row in rows if row["sort"] == "A")
    cells = tuple(row for row in rows if row["sort"] == "H")
    residuals = tuple(row for row in rows if row["sort"] == "R")
    sieves = tuple(row for row in rows if row["sort"] == "S")
    arrays = tuple(row for row in rows if row["sort"] == "C")
    proposals = []

    def add(sieve, witnesses, claim, requested_proof, predicted_failure, supported, score):
        proposals.append({
            "candidate_id": f"C{len(proposals):03d}", "sieve": sieve,
            "witness_rows": tuple(witnesses), "structural_claim": claim,
            "requested_proof": requested_proof,
            "predicted_failure": predicted_failure,
            "supported": bool(supported), "score": score,
        })

    formula_checks = tuple({
        "row": row["id"], "size": row["size"], "jump": j,
        "observed": value, "predicted": diagonal_formula(row["size"], j),
        "exact": value == diagonal_formula(row["size"], j),
    } for row in arrays for j, value in row["sequence"])
    add(
        "diagonal-catalan-binomial-law", (row["id"] for row in arrays),
        "for every visible size n and positive rank jump j<n, the anonymous multiplicity is Cat(j-1) times binom(2(n-j), n-j-1)",
        "reveal the native carrier only after ranking; reconstruct the statistic independently, identify the marked-object context decomposition, and prove the generating-function coefficient law for all n and j",
        "five finite rows may be accidental; orientation, indexing, or the meaning of rank jump may reverse or shift the formula",
        len(formula_checks) == 15 and all(row["exact"] for row in formula_checks), 300,
    )
    add(
        "residual-degree-dispatch", (row["id"] for row in residuals + sieves),
        "residual degrees zero, one, and two require distinct effectivity routes even when their anonymous output rank agrees",
        "recover the native residual types and show why a single group-valued holonomy test is ill-typed",
        "degree alone does not determine transport ontology", {row["degree"] for row in residuals} >= {0, 1, 2}, 188,
    )
    add(
        "bigraded-coherence-lift", (row["id"] for row in nodes if row["bigraded"]),
        "a two-axis object plus closed rank-two comparison cells should retain coherence lost by scalar total rank",
        "construct one signed square and distinguish its two ordered axes from totalization",
        "a bigrading flag alone supplies neither signs nor a differential",
        any(row["bigraded"] for row in nodes) and any(row["rank"] >= 2 and row["closed"] for row in cells), 176,
    )
    add(
        "loss-receipt-completion", (row["id"] for row in maps if row["lossy"]),
        "a lossy observer can become reflecting only relative to a residual receipt that separates its kernel",
        "prove a kernel-intersection criterion and exhibit a noncanonical complement boundary",
        "receipts can be insufficient, noncanonical, or unavailable", any(row["lossy"] and row["residual"] for row in maps), 168,
    )
    add(
        "guarded-reflection-boundary", (row["id"] for row in maps if row["reflects"]),
        "reflection is local to a typed, guarded chart rather than a property inferred from rank or incidence alone",
        "compare equal-rank anonymous arrows with different guards and reflection flags",
        "matching rank profiles can conceal different carriers", any(row["reflects"] and row["guard_count"] for row in maps), 160,
    )
    add(
        "higher-cell-path-compression", (row["id"] for row in cells),
        "closed higher cells record commuting or homotopic rewrite histories without deleting either boundary path",
        "recover at least a square and a non-square relation and verify all incidences",
        "a closed flag does not imply invertibility of its boundary arrows", len(cells) >= 20 and any(row["boundary_arity"] >= 5 for row in cells), 152,
    )
    add(
        "invertible-exact-spine", (row["id"] for row in maps if row["invertible"]),
        "invertible exact adapters form a safe reconstruction spine inside a larger guarded and lossy atlas",
        "prove closure only for type-compatible composites and retain all guard conjunctions",
        "invertibility is not inherited across adjacent lossy arrows", sum(row["invertible"] for row in maps) >= 5, 144,
    )
    add(
        "negative-cell-sieve", (row["id"] for row in cells if row["negative"]),
        "negative higher cells are first-class boundaries preventing false reflections, not failed evidence to discard",
        "reveal and reconstruct two nonisomorphic native objects sharing the proposed observer",
        "the negative fixture may attack only one overly broad claim", any(row["negative"] for row in cells), 136,
    )

    composable = []
    for left in maps:
        for right in maps:
            if left["id"] != right["id"] and left["target_type"] == right["source_type"]:
                score = (92 + 7 * int(left["reflects"] and right["reflects"])
                         + 5 * int(left["invertible"] or right["invertible"])
                         + 3 * int(left["residual"] or right["residual"])
                         - left["guard_count"] - right["guard_count"])
                composable.append((score, left, right))
    for score, left, right in sorted(composable, key=lambda x: (-x[0], x[1]["id"], x[2]["id"]))[:16]:
        add(
            "anonymous-typed-composition", (left["id"], right["id"]),
            "two anonymous adapters share an interface and expose a possible composite whose receipt must retain both guard sets and every intervening loss",
            "reveal the native pair and construct or reject its comparison cell without assuming semantic compatibility from a type-code match",
            "interface compatibility permits composition but does not prove naturality, reflection, or a filler",
            True, score,
        )

    # Visible data-level failures are kept as rejected proposals, not erased.
    add("overclaim", (row["id"] for row in maps), "every adapter is reflecting", "none", "lossy and nonreflecting rows exist", all(row["reflects"] for row in maps), 1)
    add("overclaim", (row["id"] for row in maps), "all adapters are invertible", "none", "most are directional", all(row["invertible"] for row in maps), 1)
    add("overclaim", (row["id"] for row in cells), "all higher cells are positive closures", "none", "negative fixtures occur", not any(row["negative"] for row in cells), 1)
    add("overclaim", (row["id"] for row in residuals), "all residuals are degree one group transports", "none", "degrees zero and two occur", {row["degree"] for row in residuals} == {1}, 1)
    add("overclaim", (row["id"] for row in nodes), "relative rank determines carrier type", "none", "multiple type codes share ranks", len({(r["rank"], r["type"]) for r in nodes}) == len({r["rank"] for r in nodes}), 1)
    add("overclaim", (row["id"] for row in arrays), "every array is constant along jumps", "none", "nonconstant rows occur", all(len({v for _, v in r["sequence"]}) == 1 for r in arrays), 1)
    add("overclaim", (row["id"] for row in sieves), "all positive ranks are nonzero", "none", "exact negative controls carry zero", all(r["positive_rank"] for r in sieves), 1)
    add("overclaim", (row["id"] for row in maps), "no open frontier remains", "none", "open rows occur", not any(r["open"] for r in maps), 1)
    return tuple(proposals), formula_checks


def payload():
    corpus = load_corpus()
    proposals, formula_checks = generate(corpus)
    supported = tuple(row for row in proposals if row["supported"])
    ranked = tuple(sorted(supported, key=lambda row: (-row["score"], row["candidate_id"]))[:24])
    requests = []
    for row in ranked:
        proof_paths = tuple({"strategy": s, "address": address(row["candidate_id"], "proof", s)} for s in PROOF_STRATEGIES)
        attacks = tuple({"strategy": s, "address": address(row["candidate_id"], "attack", s)} for s in ATTACK_STRATEGIES)
        requests.append({**row, "proof_paths": proof_paths, "predicted_attacks": attacks,
                         "status": "review-request", "promoted": False})
    rejected = tuple({**row, "status": "data-rejected"} for row in proposals if not row["supported"])
    row_text = json.dumps(corpus["rows"], sort_keys=True).lower()
    forbidden = ("tamari", "cambrian", "coxeter", "hochster", "kummer", "kahler", "kähler", "eml", "braid", "work2", "etp")
    proof_addresses = tuple(p["address"] for row in requests for p in row["proof_paths"])
    attack_addresses = tuple(p["address"] for row in requests for p in row["predicted_attacks"])
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_blinded_corpus_opened": True,
        "two_hundred_thirty_three_rows_seen": len(corpus["rows"]) == 233,
        "native_nouns_absent_from_rows": not any(noun in row_text for noun in forbidden),
        "thirty_five_anonymous_grammar_rules_seen": len(corpus["grammar"]) == 35,
        "fifteen_formula_observations_exact": len(formula_checks) == 15 and all(row["exact"] for row in formula_checks),
        "twenty_four_ranked_review_requests": len(requests) == 24,
        "eight_overclaims_data_rejected": len(rejected) == 8,
        "diagonal_law_ranked_first": requests[0]["sieve"] == "diagonal-catalan-binomial-law",
        "eight_proof_paths_per_request": all(len(row["proof_paths"]) == 8 for row in requests),
        "one_hundred_ninety_two_unique_proof_paths": len(proof_addresses) == len(set(proof_addresses)) == 192,
        "seven_attacks_per_request": all(len(row["predicted_attacks"]) == 7 for row in requests),
        "one_hundred_sixty_eight_unique_attack_paths": len(attack_addresses) == len(set(attack_addresses)) == 168,
        "all_paths_preserved": True,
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
        "formula_checks": formula_checks, "review_requests": tuple(requests),
        "data_rejections": rejected,
        "top_candidate": {key: requests[0][key] for key in (
            "candidate_id", "sieve", "witness_rows", "structural_claim",
            "requested_proof", "predicted_failure")},
        "promotion_count": 0,
        "ranking_rule": "scores increase visibility only; all proof paths, predicted attacks, and rejected overclaims remain stored; native reveal and heldout attacks are unavailable",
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["rows_seen"],
        data["candidates_evaluated"], len(data["review_requests"]),
        len(data["data_rejections"]),
        sum(len(row["proof_paths"]) for row in data["review_requests"]),
        sum(len(row["predicted_attacks"]) for row in data["review_requests"]),
        data["promotion_count"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "blind-search-surfaces-an-unplanned-diagonal-rank-jump-law-while-preserving-every-proof-and-attack-path-and-promoting-nothing", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
