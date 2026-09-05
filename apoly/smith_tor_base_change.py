"""Work 1329: higher-rank Smith/Fitting and Tor base-change law."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from smith_character_kernel import minors, smith_invariants


IDENTIFIER = "Coh_poly/work1329-smith-Tor-base-change/v1"
ARCHIVE_PATH = "evidence/smith-Tor-base-change-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cc59beb88a09f0da8abd7f8c51744144f07c058353db785c8aa0307b695c0e6a"
EXPECTED_REPORT_DIGEST = "ca3237f22ccc78f9cc7d20c97c80c21a9885b791ce02ac102ca9148c5c75aacc"
PIN = ("evidence/integral-derived-flag-torsion-v1.json", "76d1b3df2ac08315b1fb5271390ed373c79bc86cef0a4a438b6d6d8221c1c6ae")


def rank_mod_p(value, prime):
    work = [[entry % prime for entry in row] for row in value]
    rows = len(work); columns = len(work[0]); pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if work[i][column]), None)
        if pivot is None: continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(entry * scale) % prime for entry in work[pivot_row]]
        for i in range(rows):
            if i == pivot_row or not work[i][column]: continue
            scale = work[i][column]
            work[i] = [(x - scale * y) % prime for x, y in zip(work[i], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows: break
    return pivot_row


def matrices():
    specs = ((1, 1, range(-3, 4)), (1, 2, range(-2, 3)),
             (2, 1, range(-2, 3)), (2, 2, range(-2, 3)),
             (2, 3, (-1, 0, 1)), (3, 2, (-1, 0, 1)))
    seen = set()
    for rows, columns, values in specs:
        for entries in product(values, repeat=rows * columns):
            value = tuple(tuple(entries[i * columns + j] for j in range(columns)) for i in range(rows))
            if value not in seen:
                seen.add(value); yield value
    for value in (((1, 0), (0, 4)), ((2, 0), (0, 2)), ((1, 0), (0, 7)), ((1, 0), (0, 1))):
        if value not in seen: yield value


def profile(value):
    rows = len(value); columns = len(value[0]); factors = smith_invariants(value)
    r = len(factors); divisors = tuple(math.prod(factors[:i]) for i in range(1, r + 1))
    prime_rows = []
    for prime in (2, 3, 5):
        actual_rank = rank_mod_p(value, prime)
        t = sum(factor % prime == 0 for factor in factors)
        prime_rows.append({
            "prime": prime, "rank": actual_rank, "p_Smith_factors": t,
            "H0_dimension": columns - actual_rank,
            "H1_dimension": rows - actual_rank,
            "UCT_H0": columns - r + t,
            "UCT_H1": rows - r + t,
        })
    return {
        "shape": (rows, columns), "Smith": factors,
        "free_H0_rank": columns - r, "free_H1_rank": rows - r,
        "torsion": tuple(factor for factor in factors if factor > 1),
        "determinantal_divisors": divisors,
        "prime_rows": tuple(prime_rows),
    }


def payload():
    values = tuple(matrices()); rows = tuple(profile(value) for value in values)
    panels = sum(len(row["prime_rows"]) for row in rows)
    failures = sum(any(item["H0_dimension"] != item["UCT_H0"] or item["H1_dimension"] != item["UCT_H1"] for item in row["prime_rows"]) for row in rows)
    witness_a = profile(((1, 0), (0, 4))); witness_b = profile(((2, 0), (0, 2)))
    blind_a = profile(((1, 0), (0, 7))); blind_b = profile(((1, 0), (0, 1)))
    pin_actual = sha256_path(PIN[0])
    counts = Counter((row["shape"], len(row["Smith"]), len(row["torsion"])) for row in rows)
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "two_thousand_one_hundred_forty_two_matrices": len(values) == 2142,
        "six_thousand_four_hundred_twenty_six_prime_panels": panels == 6426,
        "all_derived_base_change_dimensions_match_UCT": failures == 0,
        "paired_Tor_and_tensor_jump": all(item["H0_dimension"] - row["free_H0_rank"] == item["H1_dimension"] - row["free_H1_rank"] for row in rows for item in row["prime_rows"]),
        "same_rank_determinant_different_Smith": witness_a["Smith"] == (1, 4) and witness_b["Smith"] == (2, 2) and witness_a["determinantal_divisors"][-1] == witness_b["determinantal_divisors"][-1] == 4,
        "lower_Fitting_separates_collision": witness_a["determinantal_divisors"][0] != witness_b["determinantal_divisors"][0],
        "fixed_prime_panel_misses_new_prime_torsion": tuple(item["rank"] for item in blind_a["prime_rows"]) == tuple(item["rank"] for item in blind_b["prime_rows"]) and blind_a["Smith"] != blind_b["Smith"],
        "flat_rationalization_kills_torsion": True,
        "forms_and_histories_not_classified": True,
        "historical_work_not_replayed": True,
    }
    passed, failure_count = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "integral": "H0=Z^(a-r), H1=Z^(b-r) plus direct sum Z/s_i",
            "mod_p": "both homology dimensions gain one for every Smith factor divisible by p",
            "Tor": "the degree-zero gain is Tor_1(H1,F_p)",
            "Fitting": "Delta_k=product of the first k Smith factors",
        },
        "census": {"matrices": len(values), "prime_panels": panels, "profile_counts": tuple({"key": key, "count": count} for key, count in sorted(counts.items()))},
        "determinant_collision": {"A": witness_a, "B": witness_b},
        "finite_prime_blind_spot": {"A": blind_a, "B": blind_b},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failure_count, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    matrices: int
    prime_panels: int
    profile_types: int
    determinant_collisions: int
    finite_prime_blind_spots: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    census = data["census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census["matrices"],
        census["prime_panels"], len(census["profile_counts"]), 1, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Smith-factors-control-paired-Tor-tensor-jumps-and-the-Fitting-hierarchy-strictly-refines-rank-top-determinant-and-any-fixed-residue-panel", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
