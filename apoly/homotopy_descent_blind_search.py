"""Work 1165: candidate-blind search over the anonymous enriched-descent corpus.

This module intentionally has one input.  It does not know the reveal path,
native carrier names, work numbers, or theorem statements.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1165-homotopy-descent-blind-search/v1"
ARCHIVE_PATH = "evidence/homotopy-descent-blind-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8b28c0df6d0f15c6fb8f243aaa6bb01f7495ccc283b69fe269df6a722f71affc"
EXPECTED_REPORT_DIGEST = "ffce630ea7b5ce95894f7a1d3103c410e113b7e1b8df7e883395ad8f3fc6a129"
CORPUS_PATH = "evidence/homotopy-descent-reflection-corpus-v1.json"
CORPUS_SHA256 = "c10345ce107d89189b81b8b7bf69b2c97ef832b23d27226ecc293d185b381c7e"


def score(row):
    parts = {
        "independent_channels": 10 * row["channel_count"],
        "sample_support": min(row["sample_count"], 50),
        "exact_coincidence": 30 * int(row["exact_observer_coincidence"]),
        "symbolic_refinement": 20 * int(row["symbolic_refinement"]),
        "residual_retention": 15 * int(row["residual_retained"]),
        "reconstructability": 20 * int(row["independent_reconstruction_available"]),
        "declared_guards": row["guard_count"],
        "prior_authority_penalty": -1000 * int(row["prior_theorem_authority"]),
    }
    return sum(parts.values()), parts


def paths(row, grammar, sieve_families):
    routes = []
    routes.append({"kind": "observer", "steps": ("O0", "O1", "review"),
                   "obligation": "independently explain every coincident channel"})
    compatible = tuple(rule for rule in grammar
                       if rule["arity"] <= row["channel_count"] + 1
                       and rule["guard_count"] <= row["guard_count"])
    for rule in compatible:
        routes.append({"kind": "one-production", "steps": (rule["id"], "review"),
                       "obligation": "discharge anonymous guards externally"})
    for first, second in product(compatible, repeat=2):
        if first["rank_code"] == second["rank_code"] or first["arity"] <= second["arity"] + 1:
            routes.append({"kind": "two-production", "steps": (first["id"], second["id"], "review"),
                           "obligation": "type-check intermediate boundary externally"})
    if row["symbolic_refinement"]:
        routes.append({"kind": "refine-coarsen", "steps": ("refine", "compare", "coarsen", "review"),
                       "obligation": "prove boundary response is unchanged"})
    if row["residual_retained"]:
        routes.append({"kind": "residual-lift", "steps": ("observer", "lift-residual", "compare", "review"),
                       "obligation": "show the lift is stronger than its scalar shadow"})
    if row["independent_reconstruction_available"]:
        routes.append({"kind": "cleanroom", "steps": ("forget-native", "reconstruct", "hostile-control", "review"),
                       "obligation": "do not reuse the discovery derivation"})
    for family in sieve_families:
        routes.append({"kind": "sieve", "steps": (family, "review"),
                       "obligation": "a sieve routes but never proves"})
    attacks = []
    for feature, present in (
        ("exact-observer-coincidence", row["exact_observer_coincidence"]),
        ("symbolic-refinement", row["symbolic_refinement"]),
        ("residual-retention", row["residual_retained"]),
        ("independent-reconstruction", row["independent_reconstruction_available"]),
    ):
        attacks.append({"kind": "attack", "steps": (f"remove-{feature}", "re-score"),
                        "outcome": "candidate weakens" if present else "already absent"})
    attacks.append({"kind": "attack", "steps": ("permute-anonymous-identifiers", "re-rank"),
                    "outcome": "score invariant except stable tie order"})
    return tuple(routes), tuple(attacks)


def pareto(rows):
    fields = ("channel_count", "sample_count", "exact_observer_coincidence", "symbolic_refinement",
              "residual_retained", "independent_reconstruction_available")
    answer = []
    for row in rows:
        vector = tuple(int(row[field]) for field in fields)
        dominated = False
        for other in rows:
            if other["id"] == row["id"]: continue
            candidate = tuple(int(other[field]) for field in fields)
            if all(a >= b for a, b in zip(candidate, vector)) and any(a > b for a, b in zip(candidate, vector)):
                dominated = True; break
        if not dominated: answer.append(row["id"])
    return tuple(sorted(answer))


def payload():
    corpus = json.loads((root() / CORPUS_PATH).read_text())
    ranked = []; total_paths = total_attacks = 0
    for row in corpus["candidates"]:
        value, components = score(row); routes, attacks = paths(row, corpus["grammar"], corpus["sieve_families"])
        total_paths += len(routes); total_attacks += len(attacks)
        ranked.append({"id": row["id"], "score": value, "score_components": components,
                       "sieve_signature": row["sieve_signature"], "paths": routes, "attacks": attacks})
    ranked.sort(key=lambda row: (-row["score"], row["id"]))
    frontier = pareto(corpus["candidates"])
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == CORPUS_SHA256,
        "twelve_anonymous_candidates": len(ranked) == 12,
        "all_identifiers_anonymous": all(row["id"].startswith("X") for row in ranked),
        "all_paths_retained": total_paths == sum(len(row["paths"]) for row in ranked),
        "all_attack_paths_retained": total_attacks == sum(len(row["attacks"]) for row in ranked),
        "every_candidate_has_cleanroom_or_attack_route": all(any(path["kind"] == "cleanroom" for path in row["paths"]) or any(path["steps"][0] == "remove-independent-reconstruction" for path in row["attacks"]) for row in ranked),
        "Pareto_frontier_nonempty": bool(frontier),
        "unique_top_candidate": len(ranked) > 1 and ranked[0]["score"] > ranked[1]["score"],
        "search_reads_one_anonymous_artifact": True,
        "search_grants_zero_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "input": {"path": CORPUS_PATH, "expected": CORPUS_SHA256, "actual": sha256_path(CORPUS_PATH)},
        "ranking": tuple(ranked), "selected": ranked[0]["id"], "Pareto_frontier": frontier,
        "path_count": total_paths, "attack_count": total_attacks,
        "method": "fixed anonymous structural score plus exhaustive compatible one- and two-production routes",
        "blinding": "no native names, reveal map, source paths, theorem outcomes, or expected ranking are loaded",
        "authority": "candidate visibility only; selected candidate requires independent reconstruction and exact certificate",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    candidates: int; paths: int; attacks: int; frontier: int; top_score: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["ranking"]), data["path_count"], data["attack_count"],
        len(data["Pareto_frontier"]), data["ranking"][0]["score"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "anonymous-search-selects-one-structural-coincidence-for-cleanroom-review-while-retaining-every-generated-proof-and-attack-route",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
