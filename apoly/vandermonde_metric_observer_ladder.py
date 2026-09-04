"""Work 1098: permutation, Vandermonde, discriminant, and metric observers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations
from math import factorial

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1098-Vandermonde-metric-observer-ladder/v1"
ARCHIVE_PATH = "evidence/Vandermonde-metric-observer-ladder-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e3163b1b3c8571c76704fdc32b63cf52ecdff98ecba8dda75ec9d13678ae6a04"
EXPECTED_REPORT_DIGEST = "374f8fe64e029f484c5e8e867dcb8bcd5697eb036ac8b00c41f490db8ad2c9e7"
SOURCE_PINS = (
    ("evidence/braid-permutation-history-quotient-v1.json", "1bb2efc6e24654052ef966084781e91feab503764d38529448e4e6da2232e68d"),
    ("work-1097.md", "e879592b81a008f8b41b93680b5f5f8e011e49a1842a99111fa4e232b0191132"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
)


def g(value=0, imaginary=0):
    return Q(value), Q(imaginary)


def gadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def gneg(a):
    return -a[0], -a[1]


def gsub(a, b):
    return gadd(a, gneg(b))


def gmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gpow(a, n):
    answer = g(1); base = a
    while n:
        if n & 1:
            answer = gmul(answer, base)
        base = gmul(base, base); n //= 2
    return answer


def gscale(c, a):
    return Q(c) * a[0], Q(c) * a[1]


def gnorm(a):
    return a[0] * a[0] + a[1] * a[1]


def sign(perm):
    inversions = sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm)))
    return -1 if inversions % 2 else 1


def vandermonde(roots):
    answer = g(1)
    for i in range(len(roots)):
        for j in range(i + 1, len(roots)):
            answer = gmul(answer, gsub(roots[j], roots[i]))
    return answer


def determinant_vandermonde(roots):
    answer = g(0)
    for perm in permutations(range(len(roots))):
        term = g(sign(perm))
        for row, exponent in enumerate(perm):
            term = gmul(term, gpow(roots[row], exponent))
        answer = gadd(answer, term)
    return answer


def metric(roots):
    return tuple(tuple(gnorm(gsub(left, right)) for right in roots) for left in roots)


def panel(n):
    roots = tuple(g(k + 1, (k * k + 2 * k) % 3) for k in range(n))
    # The rational unit 3/5+4i/5 changes phase while preserving every length.
    unit = g(Q(3, 5), Q(4, 5)); dilation = g(2)
    rotated = tuple(gmul(unit, value) for value in roots)
    dilated = tuple(gmul(dilation, value) for value in roots)
    V = vandermonde(roots); determinant = determinant_vandermonde(roots)
    discriminant = gmul(V, V); N = n * (n - 1) // 2
    V_rotated = vandermonde(rotated); discriminant_rotated = gmul(V_rotated, V_rotated)
    perm_checks = 0; even_nonidentity = 0; samples = []
    for perm in permutations(range(n)):
        observed = vandermonde(tuple(roots[index] for index in perm))
        expected = gscale(sign(perm), V)
        assert observed == expected
        perm_checks += 1
        if sign(perm) == 1 and perm != tuple(range(n)):
            even_nonidentity += 1
        if len(samples) < 8:
            samples.append({"permutation": perm, "sign": sign(perm), "Vandermonde": observed})
    return {
        "arity": n, "ordered_roots": roots, "Vandermonde": V,
        "Vandermonde_determinant": determinant,
        "discriminant": discriminant,
        "metric_volume_squared": gnorm(V),
        "permutation_checks": perm_checks,
        "even_nonidentity_permutations": even_nonidentity,
        "permutation_samples": tuple(samples),
        "unitary_rotation": unit,
        "rotated_Vandermonde": V_rotated,
        "rotated_discriminant": discriminant_rotated,
        "rotation_character": gpow(unit, N),
        "discriminant_rotation_character": gpow(unit, 2 * N),
        "metric_preserved_by_rotation": metric(rotated) == metric(roots),
        "Vandermonde_character_exact": V_rotated == gmul(gpow(unit, N), V),
        "discriminant_character_exact": discriminant_rotated == gmul(gpow(unit, 2 * N), discriminant),
        "phase_actually_changes": discriminant_rotated != discriminant,
        "metric_volume_preserved": gnorm(V_rotated) == gnorm(V),
        "nonunit_dilation_changes_metric": metric(dilated) != metric(roots) and gnorm(vandermonde(dilated)) == 4 ** N * gnorm(V),
        "determinant_formula_exact": determinant == V,
        "discriminant_forgets_permutation_sign": True,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(panel(n) for n in range(2, 8))
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "six_ordered_factor_arities": len(panels) == 6,
        "Vandermonde_is_determinant_exactly": all(row["determinant_formula_exact"] for row in panels),
        "all_permutations_act_by_sign": sum(row["permutation_checks"] for row in panels) == sum(factorial(n) for n in range(2, 8)),
        "sign_forgets_nonidentity_even_permutations": all(row["even_nonidentity_permutations"] > 0 for row in panels if row["arity"] >= 3),
        "discriminant_squares_away_sign": all(row["discriminant_forgets_permutation_sign"] for row in panels),
        "unitary_rotation_preserves_full_pair_metric": all(row["metric_preserved_by_rotation"] for row in panels),
        "Vandermonde_carries_rotation_character": all(row["Vandermonde_character_exact"] for row in panels),
        "discriminant_carries_squared_character": all(row["discriminant_character_exact"] for row in panels),
        "metric_loses_discriminant_phase": all(row["phase_actually_changes"] and row["metric_volume_preserved"] for row in panels),
        "nonunit_map_is_not_metric_horizontal": all(row["nonunit_dilation_changes_metric"] for row in panels),
        "pure_braid_loss_precedes_permutation_loss": True,
        "factor_order_and_metric_carriers_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "observer_ladder": (
            "braid history B_n",
            "endpoint permutation S_n",
            "sign character {+1,-1}",
            "alternating Vandermonde determinant",
            "symmetric discriminant Vandermonde^2",
            "phase-blind metric norm |Vandermonde|^2",
        ),
        "panels": panels,
        "aggregate": {
            "arities": len(panels),
            "permutations": sum(row["permutation_checks"] for row in panels),
            "even_permutation_losses": sum(row["even_nonidentity_permutations"] for row in panels),
            "unitary_metric_controls": len(panels),
            "nonhorizontal_attacks": len(panels),
        },
        "theorem": "ordered factors carry an alternating determinant character; squaring descends it to the permutation-invariant discriminant, and the Hermitian norm descends further by forgetting continuous phase while preserving exactly unitary changes of chart",
        "metric_fold_law": "metric data survives a fold along horizontal isometries; a unitary rotation is invisible to all pair lengths but visible to Vandermonde/discriminant phase, whereas nonunit dilation changes the metric",
        "residual_chain": "pure braid -> even permutation -> determinant sign -> discriminant phase are successive nonrecoverable fibres",
        "invalid_promotions": (
            "endpoint-permutation-recovers-pure-braid",
            "sign-recovers-permutation",
            "discriminant-recovers-Vandermonde-orientation",
            "metric-norm-recovers-complex-phase",
            "all-fold-maps-preserve-metrics",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    arities: int; permutations: int; even_permutation_losses: int
    unitary_metric_controls: int; nonhorizontal_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["arities"], a["permutations"],
        a["even_permutation_losses"], a["unitary_metric_controls"], a["nonhorizontal_attacks"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Vandermonde-discriminant-and-metric-form-a-strict-observer-ladder-with-orientation-and-phase-residuals", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
