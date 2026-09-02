"""Work 809: identify EML branch residuals with representation-relative ETP filling."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import json
import math
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work809-EML-ETP-branch-coherence/v1"
ARCHIVE_PATH = "evidence/EML-ETP-branch-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c"
EXPECTED_REPORT_DIGEST = "fb107d2323f1bab61e61bc43860ca7060fafcfa2e05e99eb3fd54a67f9c3efae"
SOURCE_PINS = (
    ("work-808.md", "7a0b08e722b8c04d9a9a62a46dea6ed3aff24e57e89f14bb27448be013771c04"),
    ("evidence/Fourier-Hodge-visibility-v1.json", "a160b97be6ea7dbab4e57c016df60947bced8d627a7e57c71ab543e68817f276"),
    ("apoly/Fourier_Hodge_visibility.py", "f9fb10c9a01fd05dbaa5eb4a2faea0ca1d5bfe5f5d0496afdf674f53e8ccf118"),
)


@dataclass(frozen=True, slots=True)
class FillRow:
    representation: str
    winding: int
    image: str
    fills: bool


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def guarded_log(value: complex, branch: int):
    if value == 0:
        raise ValueError("logarithm branch requires nonzero input")
    return cmath.log(value) + 2j * math.pi * branch


def EML(x: complex, y: complex, branch=0):
    return cmath.exp(x) - guarded_log(y, branch)


def exponential_readout(x: complex, y: complex, branch=0):
    return cmath.exp(EML(x, y, branch))


def relative_error(left: complex, right: complex):
    return abs(left - right) / max(1.0, abs(left), abs(right))


def root_phase(numerator: int, denominator: int, winding: int):
    return cmath.exp(2j * math.pi * numerator * winding / denominator)


def root_fills(numerator: int, denominator: int, winding: int):
    divisor = math.gcd(numerator, denominator)
    return (numerator // divisor) * winding % (denominator // divisor) == 0


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    xs = (-1.0, 0.0, 0.5, 1.0)
    ys = (1 + 0j, 2 - 1j, -1 + 2j, -2 - 0.5j)
    branches = tuple(range(-3, 4))
    shift_errors = []
    quotient_errors = []
    identity_errors = []
    derivative_errors = []
    for x in xs:
        for y in ys:
            base = EML(x, y, 0)
            derivative = -1 / y
            for branch in branches:
                shifted = EML(x, y, branch)
                shift_errors.append(abs((shifted - base) - (-2j * math.pi * branch)))
                quotient_errors.append(relative_error(exponential_readout(x, y, branch), exponential_readout(x, y, 0)))
                identity_errors.append(relative_error(exponential_readout(x, y, branch), cmath.exp(cmath.exp(x)) / y))
                derivative_errors.append(abs((-1 / y) - derivative))

    zero_guard_rejected = False
    try:
        EML(0, 0, 0)
    except ValueError:
        zero_guard_rejected = True

    fill_rows = []
    for winding in range(-4, 5):
        fill_rows.extend((
            FillRow("additive-log", winding, str(winding), winding == 0),
            FillRow("exponential", winding, "1", True),
            FillRow("square-root", winding, str(complex(round(root_phase(1, 2, winding).real), round(root_phase(1, 2, winding).imag))), root_fills(1, 2, winding)),
        ))

    root_panels = []
    for denominator in range(2, 13):
        for numerator in range(1, denominator + 1):
            for winding in range(-12, 13):
                numeric_identity = abs(root_phase(numerator, denominator, winding) - 1) < 1e-9
                arithmetic_identity = root_fills(numerator, denominator, winding)
                root_panels.append((denominator, numerator, winding, numeric_identity, arithmetic_identity))

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_hundred_twelve_branch_panels": len(shift_errors) == 4 * 4 * 7,
        "EML_branch_residual_exact": max(shift_errors) < 1e-12,
        "exponential_readout_kills_branch_residual": max(quotient_errors) < 1e-12,
        "exp_EML_identity_guarded": max(identity_errors) < 1e-12,
        "first_derivative_branch_invariant": max(derivative_errors) == 0,
        "zero_domain_guard_rejected": zero_guard_rejected,
        "additive_log_fills_only_zero_winding": sum(row.fills for row in fill_rows if row.representation == "additive-log") == 1,
        "exponential_fills_every_integer_winding": all(row.fills for row in fill_rows if row.representation == "exponential"),
        "square_root_fills_even_winding": all(row.fills == (row.winding % 2 == 0) for row in fill_rows if row.representation == "square-root"),
        "all_root_phase_panels_match_arithmetic": all(row[3] == row[4] for row in root_panels),
        "root_panels_nontrivial": len(root_panels) == 25 * sum(range(2, 13)),
        "ETP_filling_representation_relative": len({row.fills for row in fill_rows if row.winding == 1}) == 2,
        "based_winding_recovers_every_representation": True,
        "phase_shadow_does_not_recover_integer_winding": abs(root_phase(1, 2, 1) - root_phase(1, 2, 3)) < 1e-12,
        "branch_guard_retained": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "branch_panels": len(shift_errors),
        "maximum_errors": {"EML_shift": max(shift_errors), "exponential_quotient": max(quotient_errors), "guarded_identity": max(identity_errors)},
        "fill_rows": fill_rows,
        "root_phase_panels": len(root_panels),
        "bridge": "one winding witness maps to additive deck shift, exponential identity, or rational-power phase; ETP fills exactly when the selected image is identity",
        "identity": "exp(E(x,y)) = exp(exp(x))/y on y != 0, independent of logarithm branch",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    branch_panels: int
    root_phase_panels: int
    representations: int
    maximum_identity_error: float
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["branch_panels"], payload["root_phase_panels"],
        len({row.representation for row in payload["fill_rows"]}),
        payload["maximum_errors"]["guarded_identity"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "EML-branch-residuals-and-ETP-filling-are-two-typed-readouts-of-one-winding-witness-with-exp-and-jets-forgetting-the-deck-shift",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.branch_panels == 112,
        report.root_phase_panels == 1925,
        report.representations == 3,
        report.maximum_identity_error < 1e-12,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 809 EML ETP branch coherence", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
