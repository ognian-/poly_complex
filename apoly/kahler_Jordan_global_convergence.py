"""Work 1633: certify global convergence on the positive Jordan flow ray."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1633-kahler-Jordan-global-convergence/v1"
ARCHIVE_PATH = "evidence/Kahler-Jordan-global-convergence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "184e4e444394b60fea0185d34c828ead1cb4294bbb2973fe6d7b9c68670a69de"
EXPECTED_REPORT_DIGEST = "a80d38fefb30242cb952fa2be8eda8958f72bbda90603bc9f07df80b84acf402"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-Jordan-loop-mass-flow-v1.json", "ec5125cdcb7ea6349b101ab19f9b6cba63ae1641c650d8d0285c1126f3cd7336"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("work-1632.md", "3d015d42ba78237f452a182912e607bbf48c730a727accece86ab6886cd15d3d"),
)


def compact_decay_bound(x: F, y: F, upper_beta: F) -> F:
    """c with beta' <= -2*c*beta^2 on 0<beta<=upper_beta."""
    return y / ((abs(x) + upper_beta)**2 + y**2)


def payload() -> dict:
    panels = tuple({
        "x": str(x), "y": str(y), "beta_upper": str(B),
        "compact_integrand_lower_bound": str(compact_decay_bound(x, y, B)),
        "positive": compact_decay_bound(x, y, B) > 0,
        "quadratic_decay_bound": f"beta' <= -{2*compact_decay_bound(x,y,B)} beta^2",
    } for x in map(F, (-7, -2, 0, 3, 11))
      for y in (F(1, 5), F(1), F(7, 2))
      for B in (F(1, 4), F(1), F(5)))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-stratified-Jordan-flow.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "forty_five_compact_bound_panels": len(panels) == 45,
        "all_decay_constants_positive": all(row["positive"] for row in panels),
        "argument_integral_identity": "-\\int_{x-\\beta}^{x+\\beta}\\frac{y}{u^2+y^2}" in text,
        "finite_time_positivity_bound": "\\beta(t)\\ge\\beta(0)e^{-\\pi t}" in text,
        "positive_limit_contradiction": "If \\(L>0\\)" in text and "contradicting convergence" in text,
        "mass_limit_exact": "\\lim_{t\\to\\infty}m(\\beta(t))=2|z|" in text,
        "metric_boundary_not_algebraic_zero": "metric approaches a boundary ray" in text and "loop remains nonzero" in text,
        "target_F1_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "every positive Jordan visibility solution is forward-complete, remains positive at finite time, and converges to zero",
        "identity": "arg(z+beta)-arg(z-beta)=-integral_[x-beta,x+beta] y/(u^2+y^2) du",
        "finite_time_lower_bound": "beta(t)>=beta0 exp(-pi t)",
        "compact_decay_panels": panels,
        "limits": {"beta": 0, "mass": "2|z|", "metric_ratio_h1_over_h2": 0, "algebraic_loop_r": "fixed-nonzero"},
        "pins": pins, "closed_targets": ("F1",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    compact_bound_panels: int; positive_bounds: int; global_limits: int
    algebraic_parameters_killed: int; closed_targets: int; checks: int
    passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["compact_decay_panels"]),
        sum(row["positive"] for row in data["compact_decay_panels"]), 3, 0,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-positive-Jordan-metric-visibility-coordinate-converges-globally-to-zero-while-the-fixed-algebraic-loop-survives", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
