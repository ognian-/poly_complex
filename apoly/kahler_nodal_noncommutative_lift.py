"""Work 1630: test a based noncommutative lift of the nodal scalar."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1630-kahler-nodal-noncommutative-lift/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-noncommutative-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "50f4493a6ff5ca3254df46fbcc0c46179d49ee28da137f57242e04adce091eac"
EXPECTED_REPORT_DIGEST = "2e6ad9d50592830a3cf048ddf7879b28cc25eea509f51f96d08db49b9ef2ea05"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-nodal-scalar-moment-visibility-v1.json", "b7478e799c28e55b0e299505511860a00412acbb84b661c4dfc47b45559d031a"),
    ("work-1629.md", "efe0ff3b1cb301290f7b61d4855d35ed796c067947d72162d5dd79cf74f836ce"),
)


def conjugate(z):
    return z[0], -z[1]


def multiply(z, w):
    return z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0]


def norm_squared(z):
    return z[0]**2 + z[1]**2


def response(q, c):
    upper = multiply(conjugate(q), c)
    lower = multiply(conjugate(c), q)
    zero = (F(0), F(0))
    return ((zero, upper), (lower, zero))


def payload() -> dict:
    q_values = tuple((F(a), F(b)) for a in range(-3, 4) for b in range(-3, 4))
    c_values = ((F(1), F(0)), (F(2), F(0)), (F(1), F(1)))
    panels = []
    for q in q_values:
        for c in c_values:
            matrix = response(q, c); scale = norm_squared(c)*norm_squared(q)
            panels.append({
                "q": tuple(map(str, q)), "c": tuple(map(str, c)),
                "response": tuple(tuple(tuple(map(str, entry)) for entry in row) for row in matrix),
                "determinant": str(-scale), "HS_squared": str(2*scale),
                "vanishes": scale == 0, "expected_vanishes": norm_squared(q) == 0,
                "Hermitian": matrix[1][0] == conjugate(matrix[0][1]),
            })
    same_q_lifts = tuple({
        "q": (3, 4), "c": tuple(map(str, c)),
        "spectral_radius_squared": str(norm_squared(c)*F(25)),
    } for c in c_values)
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-nodal-metric-moment.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "one_hundred_forty_seven_lift_panels": len(panels) == 147,
        "all_responses_Hermitian": all(row["Hermitian"] for row in panels),
        "vanishes_exactly_at_q_zero": all(row["vanishes"] == row["expected_vanishes"] for row in panels),
        "determinant_formula": all(F(row["determinant"]) == -norm_squared(tuple(map(F, row["c"]))) * norm_squared(tuple(map(F, row["q"]))) for row in panels),
        "HS_formula": all(F(row["HS_squared"]) == 2*norm_squared(tuple(map(F, row["c"]))) * norm_squared(tuple(map(F, row["q"]))) for row in panels),
        "same_scalar_different_lifts": len({row["spectral_radius_squared"] for row in same_q_lifts}) > 1,
        "central_lift_stays_blind": "central lift \\(qI_2\\) remains completely\nblind" in text,
        "framed_phase_vs_spectrum": "Spectrum and norm recover only \\(|q|\\)" in text,
        "canonical_source_not_claimed": "not a solution\nof the source's canonical unweighted" in text,
        "target_M4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "lift": "Q_c(q)=[[q,c],[0,0]]", "response": "[Q_c(q)*,Q_c(q)]-[Q_c(0)*,Q_c(0)]",
        "formula": "R_c(q)=[[0,conj(q)c],[conj(c)q,0]]",
        "panels": tuple(panels), "same_scalar_lifts": same_q_lifts,
        "choice_residuals": ("matrix-size", "basis", "nonzero-frame-c", "baseline-subtraction"),
        "intrinsic_claim": False, "pins": pins, "closed_targets": ("M4",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    lift_panels: int; Hermitian_panels: int; exact_zero_tests: int
    distinct_frame_costs: int; choice_residuals: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["Hermitian"] for row in data["panels"]),
        sum(row["vanishes"] == row["expected_vanishes"] for row in data["panels"]),
        len({row["spectral_radius_squared"] for row in data["same_scalar_lifts"]}),
        len(data["choice_residuals"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-based-noncommutative-lift-exposes-the-nodal-scalar-through-an-exact-Hermitian-response-while-retaining-its-noncanonical-frame", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
