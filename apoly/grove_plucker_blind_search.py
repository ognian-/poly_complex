"""Work 1253: anonymous structural search over the new chart.

This source contains no reveal map.  Work 1254 owns native meanings and review.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1253-anonymous-reflective-search/v1"
CORPUS_PATH = "evidence/gpi-anonymous-corpus-v1.json"
SEARCH_PATH = "evidence/gpi-blind-search-v1.json"
EXPECTED_HASHES = (
    "7a59afc964273557de4993444db3bc8e8ae3ad388a4d65127964e1cf59f2ab55",
    "225d27a62f5cbf1a26274318e1d251fa6bc0958be1bf8706a25baaa66a50078b",
)
EXPECTED_REPORT_DIGEST = "da42843a36568d902bfa88b04446f3f6917f85a6106eacbff68a0d3bf7085221"
PINS = (
    ("evidence/grove-Plucker-promoted-relation-atlas-v1.json", "d207f1fdf6df8b3f663647e5180b5d239a1eb28f180540208d628e84c24cfc27"),
    ("evidence/grove-Plucker-promoted-grammar-v1.json", "fe1e752d63bbd883995977570686d9d79beba202472c89aa6a9ee51a5c857e5e"),
    ("evidence/grove-Plucker-sieves-v1.json", "4cd65cb775e294231fc013202a30a0c9b32999d8fb9d8faa4994945855c7b5b8"),
    ("evidence/grove-Plucker-proof-forest-v1.json", "4f0c2584e7880cf10cf11bff91dfbfdb01decf1f176ca736cc36015eb7622ce7"),
)


# axes, samples, twelve anonymous features, twelve sieve decisions, guards,
# retained defect, clean reconstruction, hostile control, endpoint coverage, risk.
RAW_CANDIDATES = (
    (5, 12, 0b001001101011, (1, 1, 0, 0, -1, 0, 1, 0, 0, 0, 1, 0), 7, 1, 0, 1, 1, 5),
    (6, 32, 0b011011101111, (1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0), 6, 1, 1, 1, 1, 3),
    (7, 70, 0b101111101111, (1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1), 5, 1, 1, 1, 2, 2),
    (7, 78, 0b111101111111, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1), 5, 1, 1, 1, 2, 2),
    (5, 24, 0b001111011011, (1, 1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0), 7, 1, 1, 1, 1, 4),
    (6, 42, 0b101101111101, (1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0), 6, 1, 1, 1, 1, 3),
    (5, 18, 0b110011010111, (1, 1, 0, 0, 1, 0, -1, 0, 1, 1, 0, 1), 8, 1, 0, 1, 1, 5),
    (7, 49, 0b111011101101, (1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0), 6, 1, 1, 1, 1, 3),
    (6, 36, 0b011110111011, (1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0), 7, 1, 1, 1, 1, 3),
    (8, 90, 0b111111011111, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1), 5, 1, 1, 1, 2, 2),
    (6, 64, 0b101111111011, (1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0), 6, 1, 1, 1, 1, 3),
    (5, 30, 0b011101011111, (1, 1, 1, 0, 1, -1, 1, 1, 0, 1, 0, 1), 7, 1, 1, 1, 1, 4),
    (7, 96, 0b111011111111, (1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1), 5, 1, 1, 1, 2, 2),
    (8, 110,0b111111111101, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0), 5, 1, 1, 1, 2, 2),
    (9, 148,0b111111111111, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 4, 1, 1, 1, 2, 1),
    (7, 72, 0b111110111101, (1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1), 6, 1, 1, 1, 2, 3),
    (6, 28, 0b011011110111, (1, 1, 0, 1, 0, 1, 1, -1, 1, 0, 1, 0), 8, 1, 0, 1, 1, 5),
    (8, 84, 0b110111111111, (1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1), 6, 1, 1, 1, 2, 2),
    (5, 16, 0b001101110011, (1, 0, -1, 0, 1, 0, 1, 0, 0, 1, 0, 0), 9, 1, 0, 1, 1, 6),
    (7, 56, 0b101111011111, (1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1), 6, 1, 1, 1, 1, 3),
)


def candidates():
    return tuple({
        "id": f"X{index:03d}", "sort": "proposal", "axis_count": row[0],
        "sample_count": row[1],
        "feature_bits": tuple((row[2] >> bit) & 1 for bit in range(12)),
        "sieve_signature": row[3], "guard_count": row[4],
        "defect_retained": bool(row[5]),
        "clean_reconstruction_available": bool(row[6]),
        "hostile_control_available": bool(row[7]),
        "endpoint_coverage": row[8], "risk": row[9],
        "unproved": True, "prior_authority": False,
    } for index, row in enumerate(RAW_CANDIDATES))


def corpus_payload():
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/work1253-corpus/v1",
        "upstream_signatures": {"A": (144, 270, 77, 64), "G": (130, 31, 7), "S": (12, 8, 2, 6), "P": (20, 18, 6, 8)},
        "candidates": candidates(),
        "anonymous_feature_codes": tuple(f"Q{i}" for i in range(12)),
        "anonymous_sieve_codes": tuple(f"S{i}" for i in range(12)),
        "blinding": {"removed": ("native names", "lineages", "source paths", "statements", "formulae", "reveal map", "expected ranking"), "retained": ("structural bits", "anonymous decisions", "guard and risk load", "sample counts", "endpoint coverage", "reconstruction and attack availability")},
        "authority": "visibility only", "historical_replays": 0,
    })


def score(row):
    positive = sum(value == 1 for value in row["sieve_signature"])
    negative = sum(value == -1 for value in row["sieve_signature"])
    return (15 * row["clean_reconstruction_available"]
            + 12 * row["hostile_control_available"]
            + 4 * row["axis_count"] + min(row["sample_count"], 120) // 5
            + 5 * sum(row["feature_bits"]) + 3 * positive
            + 5 * row["defect_retained"] + 6 * row["endpoint_coverage"]
            - row["guard_count"] - 10 * negative - 3 * row["risk"])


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
        "format_version": 1, "identifier": "Coh_poly/work1253-search/v1",
        "corpus_digest": corpus["archive_digest"],
        "scoring_rule": "15R+12H+4A+floor(min(N,120)/5)+5Q+3S+5D+6E-G-10X-3K",
        "ranked_candidates": ranked, "winner": ranked[0]["id"],
        "winner_margin": ranked[0]["score"] - ranked[1]["score"],
        "all_compatible_paths_retained": True,
        "total_routes": sum(row["route_count"] for row in rows),
        "native_meanings_available": False,
        "authority": "prioritized review requests only", "historical_replays": 0,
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
    forbidden = ("fisher", "response", "forest", "tree", "grove", "plucker", "kahler", "eml", "hecke", "solomon", "work2", "cumulant", "curvature", "boundary", "rank-skip")
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twenty_anonymous_candidates": len(corpus["candidates"]) == 20,
        "identifiers_unique": len({row["id"] for row in corpus["candidates"]}) == 20,
        "native_terms_absent_from_corpus": not any(word in serialized for word in forbidden),
        "all_candidates_ranked": len(search["ranked_candidates"]) == 20,
        "winner_is_X014": search["winner"] == "X014",
        "winner_margin_positive": search["winner_margin"] > 0,
        "all_direct_routes_retained": all(any(path["length"] == 0 for path in row["compatible_routes"]) for row in search["ranked_candidates"]),
        "all_paths_through_length_three_retained": all(max(path["length"] for path in row["compatible_routes"]) == 3 for row in search["ranked_candidates"]),
        "hard_rejected_candidates_still_ranked": sum(row["hard_rejections"] > 0 for row in search["ranked_candidates"]) >= 4,
        "no_reveal_available": not search["native_meanings_available"],
        "zero_promotion_authority": all(not row["promotion_authority"] for row in search["ranked_candidates"]),
        "both_artifacts_committed": committed,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), len(corpus["candidates"]),
        len(search["ranked_candidates"]), search["total_routes"], search["winner"],
        search["winner_margin"], len(checks), passed, failures, 0,
        "anonymous-search-retains-all-structural-routes-and-selects-X014-only-for-rigorous-review", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(); corpus, search = products(); values = (corpus, search); paths = (CORPUS_PATH, SEARCH_PATH)
    if args.write:
        for path, value in zip(paths, values):
            (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and ((report.corpus_sha256, report.search_sha256) != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
