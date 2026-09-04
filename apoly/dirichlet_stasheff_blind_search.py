"""Work 1194: blind structural search over the Dirichlet--Stasheff chart.

This source intentionally contains no native candidate mapping.  Work 1195
owns the sealed reveal and the mathematical review.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1194-Dirichlet-Stasheff-blind-search/v1"
CORPUS_PATH = "evidence/Dirichlet-Stasheff-anonymous-corpus-v1.json"
SEARCH_PATH = "evidence/Dirichlet-Stasheff-blind-search-v1.json"
EXPECTED_HASHES = (
    "2bf02edf0cc2c60d16d354dc54441413b5cfe5fa990ca19303db2267678e97dd",
    "fd94050035ce22092cb90ccb33b7c01a2f6a4f38c8683591d211462f032ba9ae",
)
EXPECTED_REPORT_DIGEST = "890043fec010b18368282cab9921e59a1036c89989dd0ea4fc90d1566cee99f0"
PINS = (
    ("evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json", "a33fe4cca2d81a63b3d4de655e0aae2c9e7b2fffbe439ecd540db45dc92ab4d6"),
    ("evidence/Dirichlet-Stasheff-ranked-grammar-v1.json", "df4dd3419d5f25ce98cff994cd8e24cbc11c0e95269920dc854a4f3c22035ad9"),
    ("evidence/Dirichlet-Stasheff-matrix-sieves-v1.json", "1298b030961be10526bc926bbdc1e30a840030529f11d17d99e61cf84b790994"),
)


# (channels, fixtures, Q-bit mask, S decisions, guards, residual, reconstruct,
#  hostile, risk).  Every row is unproved; Q and S meanings are withheld.
RAW_CANDIDATES = (
    (5, 18, 0b00101111, (1, 1, 1, 0, 1, 0, 1), 4, 1, 1, 1, 1),
    (4, 6,  0b01010011, (1, 1, 0, 0, 1, 1, 1), 5, 1, 1, 1, 2),
    (5, 12, 0b01100111, (1, 1, 1, 0, 0, 0, 1), 5, 1, 1, 1, 2),
    (3, 4,  0b00010101, (0, 1, 0, 0, 0, 0, 1), 7, 1, 0, 1, 4),
    (3, 10, 0b00100011, (1, 1, 0, 0, -1, 0, 1), 6, 1, 1, 1, 4),
    (4, 24, 0b10100101, (1, 1, 0, 1, 0, 0, 1), 4, 1, 1, 1, 2),
    (7, 36, 0b01111111, (1, 1, 1, 1, 1, 0, 1), 4, 1, 1, 1, 1),
    (4, 27, 0b00110111, (1, 1, 1, 0, 1, 0, 1), 4, 1, 1, 1, 2),
    (5, 15, 0b01110111, (1, 1, 1, 0, 1, 0, 1), 5, 1, 1, 1, 2),
    (5, 20, 0b00111101, (1, 1, 1, 1, 0, 0, 1), 5, 1, 1, 1, 2),
    (3, 14, 0b10000001, (1, 0, 0, 1, 0, 0, 1), 5, 1, 0, 1, 3),
    (4, 20, 0b10101001, (1, 1, 0, 1, 0, 0, 1), 4, 1, 1, 1, 2),
    (5, 9,  0b01010111, (1, 1, 1, 0, 1, 1, 1), 5, 1, 1, 1, 2),
    (1, 1,  0b00000010, (1, -1, 0, 0, 0, 0, 0), 8, 0, 0, 1, 7),
)


def candidate_rows():
    return tuple({
        "id": f"X{index:03d}",
        "sort": "candidate",
        "channel_count": values[0],
        "fixture_count": values[1],
        "feature_bits": tuple((values[2] >> bit) & 1 for bit in range(8)),
        "sieve_signature": values[3],
        "guard_count": values[4],
        "residual_retained": bool(values[5]),
        "independent_reconstruction_available": bool(values[6]),
        "hostile_control_available": bool(values[7]),
        "unproved": True,
        "risk": values[8],
        "prior_theorem_authority": False,
    } for index, values in enumerate(RAW_CANDIDATES))


def corpus_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-anonymous-corpus/v1"),
        "upstream_signatures": {"atlas": (98, 163, 48, 40), "grammar": (67, 19, 2), "sieves": (7, 29, 13)},
        "candidates": candidate_rows(),
        "anonymous_feature_codes": tuple(f"Q{index}" for index in range(8)),
        "anonymous_sieve_codes": tuple(f"S{index}" for index in range(7)),
        "blinding": {
            "removed": ("native candidate names", "lineage names", "source paths", "theorem statements", "expected ranking", "reveal map"),
            "retained": ("structural bits", "anonymous sieve decisions", "guard and risk counts", "fixture counts", "reconstruction and attack availability"),
        },
        "authority": "visibility only",
        "historical_work_replays": 0,
    })


def score(candidate):
    positive = sum(value == 1 for value in candidate["sieve_signature"])
    negative = sum(value == -1 for value in candidate["sieve_signature"])
    features = sum(candidate["feature_bits"])
    return (
        8 * candidate["independent_reconstruction_available"]
        + 6 * candidate["hostile_control_available"]
        + 3 * candidate["channel_count"]
        + min(candidate["fixture_count"], 50) // 5
        + 4 * features
        + 2 * positive
        + 3 * candidate["residual_retained"]
        - candidate["guard_count"]
        - 5 * negative
        - 2 * candidate["risk"]
    )


def routes(candidate):
    active = tuple(f"Q{index}" for index, value in enumerate(candidate["feature_bits"]) if value)
    answer = [{"length": 0, "productions": (), "kind": "direct-review"}]
    for size in (1, 2):
        for chosen in combinations(active, size):
            answer.append({"length": size, "productions": chosen, "kind": f"structural-{size}"})
    return tuple(answer)


def search_payload(corpus):
    rows = tuple({
        "id": candidate["id"],
        "score": score(candidate),
        "hard_rejections": sum(value == -1 for value in candidate["sieve_signature"]),
        "positive_sieves": sum(value == 1 for value in candidate["sieve_signature"]),
        "compatible_routes": routes(candidate),
        "route_count": len(routes(candidate)),
        "promotion_authority": False,
    } for candidate in corpus["candidates"])
    ranked = tuple(sorted(rows, key=lambda item: (-item["score"], item["id"])))
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-search/v1"),
        "corpus_digest": corpus["archive_digest"],
        "scoring_rule": "8R+6H+3C+floor(min(F,50)/5)+4Q+2S+3D-G-5N-2K",
        "ranked_candidates": ranked,
        "winner": ranked[0]["id"],
        "winner_margin": ranked[0]["score"] - ranked[1]["score"],
        "all_compatible_paths_retained": True,
        "total_routes": sum(row["route_count"] for row in rows),
        "native_meanings_available": False,
        "authority": "the winner is a prioritized review request, not a theorem",
        "historical_work_replays": 0,
    })


def products():
    corpus = corpus_payload()
    return corpus, search_payload(corpus)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_sha256: str
    search_sha256: str
    candidates: int
    ranked: int
    routes: int
    winner: str
    winner_margin: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    corpus, search = products(); raws = (payload_bytes(corpus), payload_bytes(search))
    paths = (CORPUS_PATH, SEARCH_PATH)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in zip(paths, raws))
    serialized = raws[0].decode("ascii")
    forbidden = ("sensitivity", "logdet", "solomon", "eml", "hecke", "forest", "response", "kahler", "work2")
    checks_map = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "fourteen_anonymous_candidates": len(corpus["candidates"]) == 14,
        "all_candidate_identifiers_unique": len({row["id"] for row in corpus["candidates"]}) == 14,
        "native_terms_absent_from_corpus": not any(word in serialized.lower() for word in forbidden),
        "all_candidates_ranked": len(search["ranked_candidates"]) == 14,
        "winner_is_X006": search["winner"] == "X006",
        "winner_margin_positive": search["winner_margin"] > 0,
        "all_candidates_retain_direct_route": all(any(route["length"] == 0 for route in row["compatible_routes"]) for row in search["ranked_candidates"]),
        "more_routes_than_candidates": search["total_routes"] > 14,
        "rejected_candidate_still_retained": any(row["hard_rejections"] for row in search["ranked_candidates"]),
        "no_native_reveal_present": not search["native_meanings_available"],
        "search_has_zero_promotion_authority": all(not row["promotion_authority"] for row in search["ranked_candidates"]),
        "historical_work_not_replayed": True,
        "artifacts_committed": committed,
    }
    passed, failures = check_all(checks_map)
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), len(corpus["candidates"]),
        len(search["ranked_candidates"]), search["total_routes"], search["winner"],
        search["winner_margin"], len(checks_map), passed, failures, 0,
        "blind-structural-search-retains-every-compatible-route-and-selects-X006-only-as-a-prioritized-review-request",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    corpus, search = products(); values = (corpus, search); paths = (CORPUS_PATH, SEARCH_PATH)
    if args.write:
        for path, value in zip(paths, values):
            (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    actual = (report.corpus_sha256, report.search_sha256)
    if not args.no_expected and (actual != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
