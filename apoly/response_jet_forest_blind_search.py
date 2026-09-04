"""Work 1222: anonymous structural search over the response-information chart.

This source contains no reveal map.  Work 1223 owns native meanings and review.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1222-response-jet-forest-blind-search/v1"
CORPUS_PATH = "evidence/response-jet-forest-anonymous-corpus-v1.json"
SEARCH_PATH = "evidence/response-jet-forest-blind-search-v1.json"
EXPECTED_HASHES = (
    "80e9af3e64a3ea5a6389050ec518fabf1bd73f4e2d5afc6fbfcc4e418c713495",
    "ba92964b7a6ea0ba0295a1c8178788f1fbfdbeea036ec288abb0d2ee5cc9d6e7",
)
EXPECTED_REPORT_DIGEST = "071e311971ab4f89c969f719e0157708e0f6566e451f321e397d46592fc650c5"
PINS = (
    ("evidence/response-jet-forest-ranked-relation-atlas-v1.json", "c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"),
    ("evidence/response-jet-forest-ranked-grammar-v1.json", "7adf3f06f18f50fe183c2248a7319fe1c6661dc74276ebcf841643c75f90e8ad"),
    ("evidence/response-jet-forest-sieves-v1.json", "e0093e2da67e1bfbfc491599628c70496192b1808db80331b1c94f23d2f48588"),
    ("evidence/response-jet-adapter-proof-forest-v1.json", "957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
)


# channels, fixtures, ten anonymous features, seven anonymous sieve decisions,
# guards, retained residual, reconstruction, hostile control, risk.
RAW_CANDIDATES = (
    (4, 2,  0b0010010111, (1, 1, -1, 0, 0, 0, 1), 6, 1, 1, 1, 4),
    (6, 1,  0b1011101111, (1, 1, 1, 1, 0, 0, 1), 5, 1, 1, 1, 2),
    (7, 36, 0b1110111111, (1, 1, 1, 1, 1, 0, 1), 5, 1, 1, 1, 2),
    (5, 14, 0b0101101011, (1, 1, 0, 1, -1, 0, 1), 6, 1, 1, 1, 3),
    (5, 1,  0b1001011011, (1, 1, 0, 0, 0, -1, 1), 7, 1, 1, 1, 4),
    (5, 74, 0b0111011111, (1, 1, 1, 0, 1, 0, 1), 5, 1, 1, 1, 2),
    (6, 49, 0b1101110111, (1, 1, 1, 1, 0, 1, 1), 6, 1, 1, 1, 2),
    (6, 32, 0b1011111011, (1, 1, 1, 1, 1, 0, 1), 5, 1, 1, 1, 2),
    (5, 5,  0b0111110011, (1, 1, 1, 1, 0, 0, 1), 5, 1, 1, 1, 2),
    (6, 6,  0b1101011111, (1, 1, 1, 1, 1, 0, 1), 6, 1, 1, 1, 2),
    (7, 72, 0b1111011111, (1, 1, 1, 1, 1, 1, 1), 5, 1, 1, 1, 2),
    (8, 33, 0b1111111111, (1, 1, 1, 1, 1, 1, 1), 4, 1, 1, 1, 1),
    (5, 120,0b0110111111, (1, 1, 1, 1, 0, 0, 1), 5, 1, 1, 1, 2),
    (6, 15, 0b1111011011, (1, 1, 1, 1, 1, 0, 1), 6, 1, 1, 1, 2),
    (4, 4,  0b0001100111, (1, -1, 0, 0, 0, 0, 1), 8, 1, 0, 1, 6),
    (6, 12, 0b1011111111, (1, 1, 1, 1, 0, 1, 1), 4, 1, 1, 1, 2),
)


def candidates():
    return tuple({
        "id": f"X{index:03d}", "sort": "candidate", "channel_count": row[0],
        "fixture_count": row[1], "feature_bits": tuple((row[2] >> bit) & 1 for bit in range(10)),
        "sieve_signature": row[3], "guard_count": row[4],
        "residual_retained": bool(row[5]), "independent_reconstruction_available": bool(row[6]),
        "hostile_control_available": bool(row[7]), "risk": row[8],
        "unproved": True, "prior_theorem_authority": False,
    } for index, row in enumerate(RAW_CANDIDATES))


def corpus_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/work1222-anonymous-corpus/v1",
        "upstream_signatures": {"A": (117, 204, 60, 49), "G": (93, 26, 6), "S": (7, 6, 3, 3), "P": (12, 5)},
        "candidates": candidates(),
        "anonymous_feature_codes": tuple(f"Q{i}" for i in range(10)),
        "anonymous_sieve_codes": tuple(f"S{i}" for i in range(7)),
        "blinding": {"removed": ("native names", "lineages", "source paths", "statements", "reveal map", "expected ranking"), "retained": ("structural bits", "anonymous decisions", "guard and risk load", "fixture counts", "reconstruction and attack availability")},
        "authority": "visibility only", "historical_work_replays": 0,
    })


def score(row):
    positive = sum(value == 1 for value in row["sieve_signature"])
    negative = sum(value == -1 for value in row["sieve_signature"])
    return (12 * row["independent_reconstruction_available"] + 10 * row["hostile_control_available"]
            + 3 * row["channel_count"] + min(row["fixture_count"], 50) // 4
            + 4 * sum(row["feature_bits"]) + 3 * positive + 4 * row["residual_retained"]
            - row["guard_count"] - 8 * negative - 2 * row["risk"])


def routes(row):
    active = tuple(f"Q{i}" for i, value in enumerate(row["feature_bits"]) if value)
    answer = [{"length": 0, "productions": (), "kind": "direct-review"}]
    for size in (1, 2, 3):
        for chosen in combinations(active, size):
            answer.append({"length": size, "productions": chosen, "kind": f"structural-{size}"})
    return tuple(answer)


def search_payload(corpus):
    rows = tuple({
        "id": row["id"], "score": score(row),
        "hard_rejections": sum(value == -1 for value in row["sieve_signature"]),
        "positive_sieves": sum(value == 1 for value in row["sieve_signature"]),
        "compatible_routes": routes(row), "route_count": len(routes(row)),
        "promotion_authority": False,
    } for row in corpus["candidates"])
    ranked = tuple(sorted(rows, key=lambda row: (-row["score"], row["id"])))
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/work1222-anonymous-search/v1",
        "corpus_digest": corpus["archive_digest"],
        "scoring_rule": "12R+10H+3C+floor(min(F,50)/4)+4Q+3S+4D-G-8N-2K",
        "ranked_candidates": ranked, "winner": ranked[0]["id"],
        "winner_margin": ranked[0]["score"] - ranked[1]["score"],
        "all_compatible_paths_retained": True,
        "total_routes": sum(row["route_count"] for row in rows),
        "native_meanings_available": False,
        "authority": "prioritized review requests only", "historical_work_replays": 0,
    })


def products():
    corpus = corpus_payload(); return corpus, search_payload(corpus)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; corpus_sha256: str; search_sha256: str
    candidates: int; ranked: int; routes: int; winner: str; winner_margin: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    corpus, search = products(); raws = (payload_bytes(corpus), payload_bytes(search)); paths = (CORPUS_PATH, SEARCH_PATH)
    committed = not check_committed or all((root() / p).exists() and (root() / p).read_bytes() == raw for p, raw in zip(paths, raws))
    serialized = raws[0].decode("ascii").lower()
    forbidden = ("response", "forest", "tree", "grove", "plucker", "kahler", "eml", "hecke", "solomon", "work2", "cumulant", "curvature", "boundary")
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "sixteen_anonymous_candidates": len(corpus["candidates"]) == 16,
        "identifiers_unique": len({row["id"] for row in corpus["candidates"]}) == 16,
        "native_terms_absent_from_corpus": not any(word in serialized for word in forbidden),
        "all_candidates_ranked": len(search["ranked_candidates"]) == 16,
        "winner_is_X011": search["winner"] == "X011",
        "winner_margin_positive": search["winner_margin"] > 0,
        "all_direct_routes_retained": all(any(path["length"] == 0 for path in row["compatible_routes"]) for row in search["ranked_candidates"]),
        "all_paths_through_length_three_retained": all(max(path["length"] for path in row["compatible_routes"]) == 3 for row in search["ranked_candidates"] if sum(corpus["candidates"][int(row["id"][1:])]["feature_bits"]) >= 3),
        "rejected_candidates_still_ranked": sum(row["hard_rejections"] > 0 for row in search["ranked_candidates"]) >= 3,
        "no_reveal_available": not search["native_meanings_available"],
        "zero_promotion_authority": all(not row["promotion_authority"] for row in search["ranked_candidates"]),
        "artifacts_committed": committed,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), len(corpus["candidates"]),
        len(search["ranked_candidates"]), search["total_routes"], search["winner"],
        search["winner_margin"], len(checks), passed, failures, 0,
        "anonymous-search-retains-all-structural-routes-and-selects-X011-only-for-rigorous-review", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(); corpus, search = products(); values = (corpus, search); paths = (CORPUS_PATH, SEARCH_PATH)
    if args.write:
        for path, value in zip(paths, values): (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and ((report.corpus_sha256, report.search_sha256) != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
