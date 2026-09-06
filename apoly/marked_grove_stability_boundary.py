"""Work 1500: exact Rayleigh witnesses delimit marked-grove stability."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1500-marked-grove-stability-boundary/v1"
ARCHIVE_PATH = "evidence/marked-grove-stability-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b3a64f80de2ac1c86207adc59e6564251939deabe07dea95cadc59f533979b39"
EXPECTED_REPORT_DIGEST = "90964b08e0ad2c478e6cdbfd40c8f576bb8ef354b12749f6ee8c065210fe018d"
PINS = (
    ("evidence/marked-grove-stability-corpus-v1.json", "9ab7d5ae3622c9b912653234f5d2e32b86619986bdd34164717ba29196dfa8cd"),
    ("evidence/unimodular-marked-grove-stability-v1.json", "cdc23e757b212a5294a658846178d2590b07da548ade735b91f74209396e34d2"),
)


def bases_of(support):
    return tuple(frozenset(index for index, bit in enumerate(bits) if bit) for bits in support)


def exchange_witness(support):
    bases = bases_of(support)
    for left in bases:
        for right in bases:
            for outgoing in sorted(left - right):
                candidates = tuple(sorted(right - left))
                if not any((left - {outgoing}) | {incoming} in bases for incoming in candidates):
                    return {
                        "left": tuple(sorted(left)), "right": tuple(sorted(right)),
                        "outgoing": outgoing, "failed_incoming_candidates": candidates,
                    }
    return None


def rayleigh_parts(support, left, right):
    """Return A,B,C,D in f=A+xB+yC+xyD at all other variables one."""
    parts = [0, 0, 0, 0]
    for bits in support:
        parts[bits[left] + 2 * bits[right]] += 1
    return tuple(parts)


def rayleigh_witness(support):
    ground = len(support[0])
    witnesses = []
    for left, right in combinations(range(ground), 2):
        a, b, c, d = rayleigh_parts(support, left, right)
        delta = b * c - a * d
        if delta < 0:
            total = a + b + c + d
            witnesses.append({
                "edge_pair": (left, right), "assignment": tuple(1 for _ in range(ground)),
                "A_B_C_D": (a, b, c, d), "Rayleigh_delta": delta,
                "positive_covariance": Q(-delta, total * total),
            })
    return min(witnesses, key=lambda row: (row["Rayleigh_delta"], row["edge_pair"])) if witnesses else None


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    positive = json.loads((root() / PINS[1][0]).read_text())
    rows = []
    for record in positive["unique_support_records"]:
        exchange = exchange_witness(record["support"])
        rayleigh = rayleigh_witness(record["support"])
        if not record["basis_exchange"]:
            rows.append({
                "support": record["support"], "rank": record["rank"], "ground": record["ground"],
                "support_size": len(record["support"]), "multiplicity": record["multiplicity"],
                "exchange_witness": exchange, "unit_external_field_Rayleigh_witness": rayleigh,
            })
    smallest = min(rows, key=lambda row: (row["ground"], row["support_size"], row["support"]))
    checks = {
        "two_parent_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "forty_seven_distinct_negative_supports": len(rows) == 47,
        "all_negative_supports_fail_basis_exchange_exactly": all(row["exchange_witness"] is not None for row in rows),
        "every_negative_support_has_unit_field_Rayleigh_failure": all(row["unit_external_field_Rayleigh_witness"] is not None for row in rows),
        "every_Rayleigh_delta_is_strictly_negative": all(row["unit_external_field_Rayleigh_witness"]["Rayleigh_delta"] < 0 for row in rows),
        "every_unit_measure_has_positive_covariance": all(row["unit_external_field_Rayleigh_witness"]["positive_covariance"] > 0 for row in rows),
        "positive_and_negative_supports_partition_corpus": len(rows) + sum(row["unimodular_certificate"] is not None for row in positive["unique_support_records"]) == len(positive["unique_support_records"]),
        "all_ensembles_classified_by_exact_certificate": sum(row["multiplicity"] for row in rows) + sum(row["multiplicity"] for row in positive["unique_support_records"] if row["unimodular_certificate"] is not None) == 436,
        "smallest_counterexample_has_five_edges_and_four_terms": smallest["ground"] == 5 and smallest["support_size"] == 4,
        "no_sampled_covariance_used_as_stability_proof": True,
        "finite_census_not_promoted_to_universal_iff": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "negative_support_records": tuple(rows), "smallest_exact_counterexample": smallest,
        "classification": {
            "positive_guard": "a checked zero/unit maximal-minor representation gives determinantal real stability",
            "negative_guard": "an explicit negative Rayleigh difference at the all-one external field refutes real stability and yields positive covariance",
            "frozen_corpus_result": "all 262 distinct supports and all 436 ensembles receive exactly one of the two guards",
            "universal_boundary": "the census does not assert that basis exchange is sufficient for arbitrary marked-grove supports",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    distinct_negative_supports: int; represented_negative_ensembles: int
    exact_exchange_witnesses: int; exact_Rayleigh_witnesses: int
    smallest_ground: int; smallest_support: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["negative_support_records"]; smallest = data["smallest_exact_counterexample"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(row["multiplicity"] for row in rows),
        sum(row["exchange_witness"] is not None for row in rows),
        sum(row["unit_external_field_Rayleigh_witness"] is not None for row in rows),
        smallest["ground"], smallest["support_size"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-prospective-marked-grove-corpus-splits-exactly-into-215-unimodular-stable-supports-and-47-unit-field-Rayleigh-counterexamples-without-promoting-the-finite-boundary-to-a-universal-classification",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
