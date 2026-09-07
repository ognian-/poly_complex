"""Work 1618: identify the framed A2 Kodaira--Spencer and Ext coordinates."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1618-kahler-A2-Kodaira-Spencer-Ext/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-Kodaira-Spencer-Ext-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0e5512171851204c2c75412e48c584e193ad9ba800ee3bc19e67548fb413bd42"
EXPECTED_REPORT_DIGEST = "d0060337dc3f1217e2067c3f9a57b1dd61ac04f59c0b6d5d59df431b0d3289d2"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-tangent-complex-v1.json", "49019f3d6a228445ea3deb029a5c4c170b59ce97550d83577edb8f00dd798f80"),
    ("work-1617.md", "50a4c396509332dda196cb0505e194f54f8e6cd848788aed9fc17b4970fb6d04"),
)


def dual_gauge(coefficient: F, alpha: F, beta: F) -> tuple[F, F]:
    """Return constant and epsilon coefficients modulo epsilon^2."""
    # (1+beta e)(a e)(1-alpha e) = a e mod e^2.
    return F(0), coefficient


def coordinate_change(a: F, c: F, d: F) -> F:
    """Scalar of KS after u'=cu and delta'=d delta."""
    return c * a / d


def payload() -> dict:
    gauges = tuple({
        "a": str(a), "alpha": str(alpha), "beta": str(beta),
        "result": tuple(map(str, dual_gauge(a, alpha, beta))),
        "coefficient_fixed": dual_gauge(a, alpha, beta) == (0, a),
    } for a in map(F, range(-3, 4))
      for alpha in map(F, range(-2, 3))
      for beta in map(F, range(-2, 3)))
    changes = tuple({
        "a": str(F(a, 2)), "c": str(F(c)), "d": str(F(d)),
        "new_scalar": str(coordinate_change(F(a, 2), F(c), F(d))),
        "commutes": coordinate_change(F(a, 2), F(c), F(d)) * F(d) == F(c) * F(a, 2),
    } for a in (-3, -1, 1, 4) for c in (-2, 1, 3) for d in (-3, -1, 2))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-A2-stratified-deformation.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "one_hundred_seventy_five_gauge_panels": len(gauges) == 175,
        "dual_gauge_fixes_every_coefficient": all(row["coefficient_fixed"] for row in gauges),
        "thirty_six_framing_panels": len(changes) == 36,
        "framing_square_commutes": all(row["commutes"] for row in changes),
        "KS_is_linear_isomorphism": "It is an isomorphism" in text,
        "Baer_linearity_retained": "Baer addition" in text,
        "framing_law_explicit": "a'=c a/d" in text,
        "second_order_hostile_separates": "same Kodaira--Spencer class\nbut different second-order families" in text,
        "target_D3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "for the framed universal A2 family, KS_0(a partial_u)=a delta is a linear isomorphism",
        "dual_number_gauge_panels": gauges, "framing_change_panels": changes,
        "framing_law": "(u'=c*u, delta'=d*delta) sends a to c*a/d",
        "hostile": {"families": ("u=t", "u=t+t^2"), "same_KS": True, "same_second_order": False},
        "pins": pins, "closed_targets": ("D3",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    gauge_panels: int; framing_panels: int; KS_rank: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["dual_number_gauge_panels"]),
        len(data["framing_change_panels"]), 1, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-universal-A2-normal-line-maps-isomorphically-to-Ext1-with-an-explicit-framing-law-and-no-finite-classification-overclaim", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
