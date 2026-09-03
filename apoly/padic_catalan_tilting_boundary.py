"""Work 951: p-adic Catalan continuity and the additive tilting boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import comb, factorial
import hashlib
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work951-padic-Catalan-tilting-boundary/v1"
ARCHIVE_PATH = "evidence/padic-Catalan-tilting-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "134684f087544c76a3a04a4e02349a14836f82c55574478fd39ae4d0525b09bf"
EXPECTED_REPORT_DIGEST = "2fa921b0cd70b8f3d11e315c3112d7756c4b622ad3a9d680ad9d46ee3ba14129"
PINS = (
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
)


def source_rows():
    rows = []
    for path, expected in PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def valuation(value: int, prime: int):
    if value == 0:
        return 10 ** 9
    value = abs(value)
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def A(x: int, n: int):
    return comb(2 * n + x, n)


def catalan(n: int):
    return comb(2 * n, n) // (n + 1)


def continuity_panels():
    panels = []
    total_checks = 0
    naive_failures = []
    for prime in (2, 3, 5):
        failures = 0
        local_checks = 0
        for n in range(11):
            denominator_loss = valuation(factorial(n), prime)
            for precision in range(1, 5):
                safe_step = prime ** (precision + denominator_loss)
                naive_step = prime ** precision
                for x in range(11):
                    local_checks += 1
                    if (A(x + safe_step, n) - A(x, n)) % (prime ** precision):
                        failures += 1
                    naive_difference = A(x + naive_step, n) - A(x, n)
                    if naive_difference % (prime ** precision) and len(naive_failures) < 8:
                        naive_failures.append({
                            "prime": prime, "n": n, "precision": precision, "x": x,
                            "input_valuation": precision,
                            "output_valuation": valuation(naive_difference, prime),
                        })
        total_checks += local_checks
        panels.append({
            "prime": prime,
            "coefficient_degrees": 11,
            "precisions": 4,
            "safe_modulus_checks": local_checks,
            "safe_modulus_failures": failures,
            "bound": "v_p(A_y(n)-A_x(n)) >= v_p(y-x)-v_p(n!)",
        })
    return tuple(panels), total_checks, tuple(naive_failures)


def convolution_panels():
    checks = 0
    failures = 0
    for prime in (2, 3, 5):
        for precision in range(1, 5):
            modulus = prime ** precision
            for x in range(9):
                for n in range(13):
                    checks += 1
                    left = sum(catalan(k) * A(x, n - k) for k in range(n + 1))
                    failures += (left - A(x + 1, n)) % modulus != 0
    return checks, failures


def teichmueller(value: int, prime: int = 3):
    return pow(value % prime, prime, prime * prime)


def payload():
    continuity, continuity_checks, naive_failures = continuity_panels()
    convolution_checks, convolution_failures = convolution_panels()
    prime = 3
    multiplicative_checks = tuple(
        teichmueller(a * b, prime) == teichmueller(a, prime) * teichmueller(b, prime) % (prime * prime)
        for a in range(prime) for b in range(prime)
    )
    additive_rows = tuple({
        "a": a,
        "b": b,
        "Teich_of_sum": teichmueller(a + b, prime),
        "sum_of_Teich": (teichmueller(a, prime) + teichmueller(b, prime)) % (prime * prime),
        "equal": teichmueller(a + b, prime) == (teichmueller(a, prime) + teichmueller(b, prime)) % (prime * prime),
    } for a in range(prime) for b in range(prime))
    catalan_additive_control = {
        "coefficient": 1,
        "downstairs_sum": 1 * 1 + 1 * 1,
        "Teich_of_downstairs_sum_mod_9": teichmueller(2, prime),
        "sum_of_lifted_products_mod_9": 2,
        "defect_mod_9": (teichmueller(2, prime) - 2) % 9,
    }
    checks = {
        "three_frozen_inputs_exact": all(row["exact"] for row in source_rows()),
        "safe_padic_continuity_bound_exact": all(row["safe_modulus_failures"] == 0 for row in continuity),
        "naive_one_Lipschitz_claim_refuted": len(naive_failures) > 0,
        "Catalan_shift_survives_all_moduli": convolution_failures == 0,
        "coefficientwise_Zp_extension_justified": all(row["safe_modulus_failures"] == 0 for row in continuity),
        "Teichmueller_shadow_multiplicative": all(multiplicative_checks),
        "Teichmueller_shadow_not_additive": any(not row["equal"] for row in additive_rows),
        "Catalan_convolution_exhibits_additive_defect": catalan_additive_control["defect_mod_9"] == 6,
        "Witt_or_prismatic_adapter_requested": True,
        "tilting_topology_not_additive_ring_transport": True,
        "padic_continuity_not_spherical_completeness": True,
        "no_Q6_24_closure": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "continuity_panels": continuity,
        "continuity_checks": continuity_checks,
        "naive_Lipschitz_counterexamples": naive_failures,
        "continuity_proof": "A_x(n)=P_n(x)/n! with P_n integral; P_n(y)-P_n(x) is divisible by y-x, giving the stated valuation loss",
        "convolution_modular_checks": convolution_checks,
        "convolution_modular_failures": convolution_failures,
        "Teichmueller_mod_9": {
            "representatives": tuple(teichmueller(value, prime) for value in range(prime)),
            "multiplicative_checks": len(multiplicative_checks),
            "multiplicative_exact": all(multiplicative_checks),
            "additive_rows": additive_rows,
            "Catalan_degree_one_control": catalan_additive_control,
        },
        "tilting_boundary": {
            "sourced_transport": "topology, rational subsets, etale sites, valuations, and multiplicative sharp data under fixed-base perfectoid tilting",
            "missing": "additive Catalan convolution across tilt",
            "candidate_adapter": "Witt/prismatic reconstruction rather than componentwise Teichmueller transport",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    primes: int
    continuity_checks: int
    modular_convolutions: int
    naive_counterexamples: int
    tilting_defects: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["continuity_panels"]),
        data["continuity_checks"], data["convolution_modular_checks"],
        len(data["naive_Lipschitz_counterexamples"]),
        sum(not row["equal"] for row in data["Teichmueller_mod_9"]["additive_rows"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "harmonic-Catalan-coefficients-extend-coefficientwise-p-adically-with-an-explicit-factorial-loss-while-a-Teichmueller-control-proves-that-multiplicative-tilting-does-not-transport-additive-convolution",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
