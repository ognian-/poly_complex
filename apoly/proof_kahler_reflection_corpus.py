"""Work 906: anonymous proof-geometry/Kahler corpus and sealed attacks."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from fractions import Fraction
import itertools
import json
import math

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work906-proof-kahler-reflection-corpus/v1"
CORPUS_PATH = "evidence/proof-kahler-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/proof-kahler-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "ad0f254b542c9b61638b8790d59ed38d6828ae246d3d29dcb0b8591f4435faf1"
EXPECTED_ATTACK_SHA256 = "37f560ffaf11810a1423c0ee0c368c6c11173faf1b296afd0b3ad467921fa2fa"
EXPECTED_REPORT_DIGEST = "16fc97fbb991c1652943c0c4caccaf11f46dc2f1aba549ba1ee352c69da728a6"
SOURCE_PINS = (
    ("evidence/balanced-finite-map-cancellation-v1.json", "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
    ("evidence/persistent-proof-forest-v1.json", "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"),
    ("evidence/proof-compression-grammar-v1.json", "1c52c776a2e6115f73a700c3a727e6638a21bf2220df0a94f2f67a9b3a88c192"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/kahler-presentation-metric-descent-v1.json", "7464c2b4a41c1d3533644fb2e303576afd4719fe8bb0289ee7d5d043e1f57d41"),
    ("evidence/rank-one-harmonic-path-bijection-v1.json", "20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"),
    ("evidence/pure-differential-mass-flow-v1.json", "25f436d8b88b8bc02672c537cf2daba69a039e0767b8d87885f633ade7a1d2f2"),
    ("evidence/phase-slicing-obligation-probe-v1.json", "90bd9af8abbce32787c7d783563cdf5da5915df25ecf870853b08a273f17a231"),
)

GRAMMAR = (
    "balanced-two-degree-composition-defect",
    "path-to-endpoint-H1-H0-separation",
    "exact-language-sharing-with-stable-addresses",
    "transparent-macro-expansion",
    "compression-map-defect",
    "Gram-pullback-and-metric-receipt",
    "rectangular-rank-skip-Gram-law",
    "monotone-coordinate-linearization",
    "center-separation-fold",
    "negative-logarithmic-receipt",
    "branch-oriented-gradient-sign",
    "determinant-minor-polynomial",
    "typed-obligation-complement",
    "strict-observer-collision",
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def gram2(frame):
    a, b = frame[0]
    c, d = frame[1]
    return ((a * a + c * c, a * b + c * d),
            (a * b + c * d, b * b + d * d))


def elementary(values):
    result = [1] + [0] * len(values)
    for value in values:
        for index in range(len(values), 0, -1):
            result[index] += value * result[index - 1]
    return tuple(result)


def discovery_rows():
    rows = []
    serial = 0

    def add(family, sort, guard, values):
        nonlocal serial
        serial += 1
        rows.append({"id": f"R{serial:03d}", "family": family,
                     "sort": sort, "guard": guard, "values": values})

    for aq, ap, correction, vq, vp in (
        (2, 3, 0, 1, 2), (3, 4, 1, 2, 3), (5, 2, 2, 1, 2),
        (4, 4, 3, 0, 3), (6, 5, 1, 2, 4), (2, 6, 2, 1, 3),
        (7, 3, 3, 2, 2), (5, 5, 4, 1, 3),
    ):
        add("A", "paired-degree-composition", "finite-linearized-map", {
            "a_left": aq, "a_right": ap, "v_left": vq, "v_right": vp,
            "correction": correction, "a_composite": aq + ap - correction,
            "v_composite": vq + vp - correction,
        })

    for multiplicities in ((1,), (2,), (0,), (2, 0), (3, 1), (0, 0, 2), (1, 1, 1), (3, 0, 2)):
        h1 = sum(max(value - 1, 0) for value in multiplicities)
        h0 = sum(value == 0 for value in multiplicities)
        add("B", "two-term-boundary", "finite-fibres", {
            "multiplicities": multiplicities, "degree_one": h1,
            "degree_zero": h0, "Euler": h1 - h0,
        })

    for depth in range(2, 11):
        add("C", "shared-acyclic-language", "fixed-typed-fibre", {
            "depth": depth, "routes": 2 ** depth, "states": depth + 1,
            "transitions": 2 * depth, "rank_unrank_exact": True,
            "stable_address_count": 2 ** depth,
        })

    for routes, duplicate, missing in ((8, 0, 0), (8, 1, 0), (8, 0, 1), (16, 2, 3), (32, 0, 0), (32, 4, 0), (64, 0, 5), (96, 3, 2)):
        add("D", "reference-to-source-map", "append-only-source", {
            "source_routes": routes, "references": routes + duplicate - missing,
            "degree_one": duplicate, "degree_zero": missing,
            "source_units": routes * 7, "view_units": routes * 5,
        })

    frames = (
        ((1, 0), (0, 1)), ((0, -1), (1, 0)),
        ((Fraction(3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(3, 5))),
        ((1, 1), (0, 1)), ((1, -2), (0, 1)), ((2, 0), (0, 1)),
        ((1, 0), (0, 2)), ((2, 1), (1, 1)), ((1, 1), (1, -1)), ((3, 1), (0, 1)),
    )
    for frame in frames:
        gram = gram2(frame)
        residual = sum(abs(gram[i][j] - int(i == j)) for i in range(2) for j in range(2))
        add("E", "quadratic-frame-packet", "invertible-two-frame", {
            "frame": frame, "gram": gram, "canonical_residual_norm": residual,
            "metric_pullback_restores": True, "is_unitary": gram == ((1, 0), (0, 1)),
        })

    for separation, center in ((-4, -2), (-3, 1), (-2, 0), (-1, 3), (0, -4), (0, 2), (1, -3), (2, 0), (3, 1), (4, -2), (5, 5), (6, 0)):
        add("F", "oriented-endpoint-pair", "monotone-coordinate", {
            "separation": separation, "center": center,
            "lower": Fraction(2 * center - separation, 2),
            "upper": Fraction(2 * center + separation, 2),
            "inverse_exact": True,
        })

    for beta0, time in ((0, 0), (Fraction(1, 10), 0), (Fraction(1, 4), 0), (1, 0), (2, 0), (4, 0),
                        (Fraction(1, 10), Fraction(1, 4)), (Fraction(1, 4), Fraction(1, 2)),
                        (1, Fraction(-1, 4)), (2, Fraction(1, 4)), (4, Fraction(-1, 2)), (8, Fraction(1, 2))):
        beta = float(beta0) * math.exp(math.pi * float(time))
        observable = math.exp(-beta)
        add("G", "positive-flow-packet", "continuous-oriented-branch", {
            "initial_receipt": beta0, "time": time,
            "receipt": round(beta, 14), "observable": round(observable, 14),
            "negative_log_observable": round(-math.log(observable), 14) if observable else "overflow",
            "derivative": round(-math.pi * beta * observable, 14),
        })

    for eigenvalues, epsilon in (
        ((-2,), 1), ((1,), Fraction(1, 2)), ((-2, 1), Fraction(1, 3)),
        ((1, 2), Fraction(1, 5)), ((-1, 0, 2), Fraction(1, 2)),
        ((1, 1, 1), Fraction(1, 4)), ((-2, -1, 1), Fraction(1, 8)),
        ((0, 1, 2), Fraction(1, 3)), ((-2, 0, 1, 2), Fraction(1, 5)),
        ((1, 1, 2, 2), Fraction(1, 13)), ((-1, -1, 1, 1), Fraction(1, 2)),
        ((0, 0, 0, 0), 1),
    ):
        add("H", "minor-polynomial-packet", "symmetric-finite-operator", {
            "eigenvalues": eigenvalues, "scale": epsilon,
            "elementary_coefficients": elementary(eigenvalues),
            "linear_phase_bound": epsilon * sum(abs(value) for value in eigenvalues),
        })

    for total, closed, status in ((7, 4, "partial"), (7, 6, "partial"), (5, 5, "sector-closed"), (7, 1, "partial"), (3, 0, "held")):
        add("I", "typed-obligation-boundary", "source-status-retained", {
            "total": total, "closed": closed, "missing": total - closed,
            "status": status, "global_promotion": False,
        })
    return tuple(rows)


def attack_rows():
    failures = (
        "zero-Euler-called-acyclic", "path-count-called-full-provenance",
        "bounded-samples-called-full-language", "guard-status-fibres-collapsed",
        "same-endpoint-paths-deleted-without-higher-cell", "heuristic-macro-self-certified",
        "shortest-view-deletes-longer-paths", "general-frame-called-canonical-isometry",
        "metric-receipt-dropped", "rectangular-duplication-called-zero-cost",
        "elementary-move-called-global-presentation-theorem", "endpoint-center-forgotten",
        "feasibility-called-path-construction", "floating-panel-called-analytic-proof",
        "logarithm-branch-sign-dropped", "zero-receipt-called-strict-decay",
        "surrogate-observable-called-source-functional", "one-obligation-called-full-slicing",
        "unbounded-operator-given-uniform-phase-bound", "toy-category-transferred-without-adapter",
        "determinant-argument-branch-forgotten", "guarded-reflection-called-arbitrary-presentation",
        "open-source-status-promoted-by-search", "finite-model-removes-completeness-hypothesis",
    )
    return tuple({"id": f"Z{index:03d}", "expected_failure_class": failure,
                  "withheld_from_work907": True} for index, failure in enumerate(failures, 1))


def corpus_payload():
    rows = discovery_rows()
    family_counts = {family: sum(row["family"] == family for row in rows) for family in "ABCDEFGHI"}
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-discovery/v1"),
        "source_pins": source_rows(),
        "blinding": {
            "removed": ("work numbers", "lineage names", "paper terminology", "conjecture names", "intended cross-links"),
            "retained": ("sorts", "guards", "maps", "degrees", "residuals", "statuses", "exact coordinates"),
        },
        "grammar": GRAMMAR,
        "rows": rows, "family_counts": family_counts,
        "promotion_policy": "review requests only; no theorem promotion",
        "path_policy": "all search derivations receive stable addresses and remain in the persistent forest",
        "historical_work_replays": 0,
    }, key="corpus_digest")


def attack_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "rows": attack_rows(), "visible_to_work907": False,
        "release_stage": "Work 908 independent reconstruction",
        "historical_work_replays": 0,
    }, key="attack_digest")


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    source_pins: int
    rows: int
    families: int
    grammar_productions: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    corpus, attacks = corpus_payload(), attack_payload()
    corpus_raw, attack_raw = payload_bytes(corpus), payload_bytes(attacks)
    committed = not check_committed or (
        (root() / CORPUS_PATH).exists() and (root() / CORPUS_PATH).read_bytes() == corpus_raw
        and (root() / ATTACK_PATH).exists() and (root() / ATTACK_PATH).read_bytes() == attack_raw
    )
    checks = (
        len(corpus["source_pins"]) == 9 and all(row["exact"] for row in corpus["source_pins"]),
        len(corpus["rows"]) == 84, len(corpus["family_counts"]) == 9,
        sum(corpus["family_counts"].values()) == 84, len(corpus["grammar"]) == 14,
        len({row["id"] for row in corpus["rows"]}) == 84,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        len(attacks["rows"]) == 24, len({row["id"] for row in attacks["rows"]}) == 24,
        all(row["withheld_from_work907"] for row in attacks["rows"]),
        not attacks["visible_to_work907"], corpus["historical_work_replays"] == attacks["historical_work_replays"] == 0,
        committed,
    )
    return seal_report(Report(
        IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(corpus["source_pins"]), len(corpus["rows"]), len(corpus["family_counts"]),
        len(corpus["grammar"]), len(attacks["rows"]), len(checks), sum(checks), sum(not value for value in checks), 0,
        "an-anonymous-nine-family-corpus-and-sealed-attack-deck-support-typed-cross-lineage-search-without-replay-or-promotion", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.source_pins, report.rows, report.families, report.grammar_productions, report.attacks) == (9, 84, 9, 14, 24),
        report.checks == report.passed == 13, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.corpus_sha256 == EXPECTED_CORPUS_SHA256,
        not freeze_digest or report.attack_sha256 == EXPECTED_ATTACK_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 906 reflection corpus", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(CORPUS_PATH, corpus_payload())
        write_payload(ATTACK_PATH, attack_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
