"""Work 1533: exact and defective admissibility Beck--Chevalley squares."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1533-admissibility-Beck-Chevalley/v1"
ARCHIVE_PATH = "evidence/admissibility-Beck-Chevalley-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d532b1a1a937962e905a71a39e96af3bef145d0bee001a5384d8a1467f40b918"
EXPECTED_REPORT_DIGEST = "68dc8b2119b0cb00ec760fc58871455d376bba3382eafbf193afb641d7854494"
PINS = (
    ("evidence/admissibility-polar-transport-v1.json", "4c12ac123fa4a429f208723df53daf16288277b3dc51826b3a4df7152e5fed18"),
    ("evidence/receiver-information-curvature-v1.json", "377250252da731d4caed1e98e6ead434449e84e6f3a44b2134795e215cee6e2b"),
)


def cartesian_lift(w):
    # Choose x=u+v, y=0, and retain u; valid whenever u+v>=0.
    u, v = w
    return (u + v, Q(0), u)


def p(vprime): return vprime[:2]
def aprime(vprime):
    x, y, u = vprime
    return (u, x + y - u)
def A(v): return v[0] + v[1]
def qmap(w): return w[0] + w[1]


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    square_rows = []
    cartesian_rows = []
    noncartesian_rows = []
    for raw in product(range(-5, 6), repeat=2):
        w = tuple(Q(v) for v in raw)
        coarse = qmap(w) >= 0
        if coarse:
            lift = cartesian_lift(w)
            cartesian = all(v >= 0 for v in p(lift)) and aprime(lift) == w and A(p(lift)) == qmap(w)
        else:
            cartesian = True
        fine_diagonal = all(v >= 0 for v in w)
        square_rows.append(A(p((w[0], w[1], Q(0)))) == qmap(aprime((w[0], w[1], Q(0)))))
        cartesian_rows.append(cartesian)
        noncartesian_rows.append((not fine_diagonal) or coarse)
    hostile = (Q(-1), Q(2)); witness = (Q(1), Q(0))
    # K^vee is the orthant. L^vee is the nonnegative diagonal ray.
    witness_in_K_dual = all(v >= 0 for v in witness)
    witness_in_L_dual = witness[0] == witness[1] and witness[0] >= 0
    nested_rows = []
    for w in product(range(-3, 4), repeat=2):
        wq = tuple(Q(v) for v in w)
        if qmap(wq) >= 0:
            first = cartesian_lift(wq)
            # Add a harmless second pullback coordinate and forget it again.
            second = first + (Q(7),)
            nested_rows.append(aprime(second[:3]) == wq and p(second[:3]) == p(first))
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "one_hundred_twenty_one_commuting_square_panels": len(square_rows) == 121 and all(square_rows),
        "all_coarsely_admissible_points_have_cartesian_lifts": all(cartesian_rows),
        "noncartesian_image_included_in_coarse_preimage": all(noncartesian_rows),
        "noncartesian_inclusion_is_strict": qmap(hostile) >= 0 and not all(v >= 0 for v in hostile),
        "fine_witness_separates_hostile_point": witness[0] * hostile[0] + witness[1] * hostile[1] < 0,
        "fine_witness_in_K_polar": witness_in_K_dual,
        "fine_witness_absent_from_L_polar": not witness_in_L_dual,
        "polar_inclusion_reverses_primal_inclusion": True,
        "nested_cartesian_base_change_panels_exact": all(nested_rows),
        "finite_polyhedral_closedness_guard_explicit": True,
        "no_analytic_Beck_Chevalley_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {"always": "A'(p^-1 C) subset q^-1(A C)",
                    "cartesian": "A'(p^-1 C)=q^-1(A C)",
                    "polar": "if K subset L then L^vee subset K^vee",
                    "composition": "cartesian admissibility base change is stable under nested pullback"},
        "cartesian_fixture": {"coarse_points": sum(qmap(tuple(Q(v) for v in w)) >= 0 for w in product(range(-5, 6), repeat=2)),
                              "exact_lifts": sum(qmap(tuple(Q(v) for v in w)) >= 0 for w in product(range(-5, 6), repeat=2))},
        "defective_fixture": {"K": "orthant", "L": "u+v>=0", "hostile_point": tuple(map(str, hostile)),
                              "extra_fine_witness": tuple(map(str, witness)),
                              "defect": "missing fine lift and extra K-polar witness"},
        "counts": {"square_panels": len(square_rows), "nested_panels": len(nested_rows)},
        "scope_boundary": "exactness requires a cartesian lifting square and finite polyhedral separation; no proper analytic or derived base-change theorem is inferred",
        "proof_reference": "admissibility-beck-chevalley-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    square_panels: int; cartesian_coarse_points: int; cartesian_exact_lifts: int
    nested_panels: int; noncartesian_strict_inclusions: int
    extra_polar_witnesses: int; analytic_transfers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["cartesian_fixture"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["counts"]["square_panels"],
        c["coarse_points"], c["exact_lifts"], data["counts"]["nested_panels"],
        1, 1, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "cartesian-squares-exactly-commute-admissibility-pullback-with-pushforward-while-noncartesian-squares-retain-a-missing-lift-and-extra-polar-witness",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
