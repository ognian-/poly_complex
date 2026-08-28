"""Work 314: exact tame branch profiles for charged polynomial covers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

IDENTIFIER = "Coh_poly/work314-polynomial-branch-profiles/v1"
EXPECTED_REPORT_DIGEST = "e7ec8512c7122fd190da8bcb01d4f9fa73edc24e4ac1b348b7b161eb7d923dcc"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CriticalPoint:
    label: str
    branch_value: str
    local_degree: int
    derivative_order: int
    local_leading_coefficient: str
    derivative_leading_coefficient: str


@dataclass(frozen=True, slots=True)
class BranchValue:
    value: str
    critical_labels: tuple[str, ...]
    discriminant_order: int
    cycle_defect: int


@dataclass(frozen=True, slots=True)
class CoverProfile:
    name: str
    polynomial: str
    degree: int
    derivative: str
    discriminant: str
    critical_points: tuple[CriticalPoint, ...]
    branch_values: tuple[BranchValue, ...]
    finite_defect: int
    infinity_local_degree: int
    infinity_defect: int
    projective_defect: int
    monodromy_determined_by_divisor: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    characteristic: int
    profiles: tuple[CoverProfile, ...]
    local_multiplier_law: str
    discriminant_divisor_law: str
    cycle_defect_law: str
    infinity_law: str
    local_checks: int
    branch_checks: int
    projective_checks: int
    failures: int
    negative_controls: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _cp(label, value, degree, coefficient, derivative_coefficient):
    return CriticalPoint(
        label,
        value,
        degree,
        degree - 1,
        coefficient,
        derivative_coefficient,
    )


PROFILES = (
    CoverProfile("identity", "t", 1, "1", "1", (), (), 0, 1, 0, 0, True),
    CoverProfile(
        "power-four",
        "t^4",
        4,
        "4*t^3",
        "-256*x^3",
        (_cp("0", "0", 4, "1", "4"),),
        (BranchValue("0", ("0",), 3, 3),),
        3,
        4,
        3,
        6,
        True,
    ),
    CoverProfile(
        "two-branch-cubic",
        "t^3-3*t",
        3,
        "3*(t-1)*(t+1)",
        "-27*(x-2)*(x+2)",
        (_cp("-1", "2", 2, "-3", "-6"), _cp("1", "-2", 2, "3", "6")),
        (BranchValue("-2", ("1",), 1, 1), BranchValue("2", ("-1",), 1, 1)),
        2,
        3,
        2,
        4,
        False,
    ),
    CoverProfile(
        "colliding-chebyshev",
        "8*t^4-8*t^2+1",
        4,
        "16*t*(2*t^2-1)",
        "-131072*(x-1)*(x+1)^2",
        (
            _cp("-1/sqrt(2)", "-1", 2, "16", "32"),
            _cp("0", "1", 2, "-8", "-16"),
            _cp("1/sqrt(2)", "-1", 2, "16", "32"),
        ),
        (
            BranchValue("-1", ("-1/sqrt(2)", "1/sqrt(2)"), 2, 2),
            BranchValue("1", ("0",), 1, 1),
        ),
        3,
        4,
        3,
        6,
        False,
    ),
    CoverProfile(
        "decomposable-quartic",
        "(t^2-1)^2",
        4,
        "4*t*(t-1)*(t+1)",
        "-256*(x-1)*x^2",
        (_cp("-1", "0", 2, "4", "8"), _cp("0", "1", 2, "-2", "-4"), _cp("1", "0", 2, "4", "8")),
        (BranchValue("0", ("-1", "1"), 2, 2), BranchValue("1", ("0",), 1, 1)),
        3,
        4,
        3,
        6,
        False,
    ),
    CoverProfile(
        "mixed-ramification",
        "t^4+t^3",
        4,
        "t^2*(4*t+3)",
        "-(256*x+27)*x^2",
        (_cp("0", "0", 3, "1", "3"), _cp("-3/4", "-27/256", 2, "9/8", "9/4")),
        (
            BranchValue("-27/256", ("-3/4",), 1, 1),
            BranchValue("0", ("0",), 2, 2),
        ),
        3,
        4,
        3,
        6,
        False,
    ),
)


def build_report():
    local_checks = sum(len(profile.critical_points) for profile in PROFILES)
    branch_checks = sum(len(profile.branch_values) for profile in PROFILES)
    projective_checks = len(PROFILES)
    failures = 0
    for profile in PROFILES:
        failures += sum(point.derivative_order != point.local_degree - 1 for point in profile.critical_points)
        lookup = {point.label: point for point in profile.critical_points}
        for branch in profile.branch_values:
            expected = sum(lookup[label].local_degree - 1 for label in branch.critical_labels)
            failures += branch.discriminant_order != expected
            failures += branch.cycle_defect != expected
        failures += profile.finite_defect != sum(branch.discriminant_order for branch in profile.branch_values)
        failures += profile.infinity_defect != profile.degree - 1
        failures += profile.projective_defect != 2 * profile.degree - 2
        failures += profile.projective_defect != profile.finite_defect + profile.infinity_defect
    return _seal(
        Report(
            IDENTIFIER,
            0,
            PROFILES,
            "for f(c+s)-f(c)=a*s^e+..., f'(c+s)=e*a*s^(e-1)+... and ord_c(f')=e-1",
            "ord_b Disc_t(f(t)-x)=sum_(f(c)=b)(e_c-1), with its nonzero scalar retained separately",
            "the local permutation has defect n-number_of_cycles=sum_(f(c)=b)(e_c-1)",
            "a degree-n polynomial has e_infinity=n and finite+(n-1)=2n-2 on P1",
            local_checks,
            branch_checks,
            projective_checks,
            failures,
            (
                "two simple branch values need not generate a cyclic group",
                "two critical points may collide over one branch value",
                "the same branch divisor can support different ordered tuples",
                "the finite branch sum alone omits ramification at infinity",
            ),
            (
                "a discriminant divisor does not reconstruct an ordered monodromy tuple",
                "cycle defect does not identify a specific permutation",
                "these characteristic-zero fixtures do not establish the wild formula",
                "relative cotangent, divisor, and permutation carriers are not identified",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    mixed = next(profile for profile in report.profiles if profile.name == "mixed-ramification")
    cheb = next(profile for profile in report.profiles if profile.name == "colliding-chebyshev")
    return (
        report.identifier == IDENTIFIER
        and report.characteristic == 0
        and len(report.profiles) == 6
        and report.local_checks == 11
        and report.branch_checks == 9
        and report.projective_checks == 6
        and report.failures == 0
        and mixed.branch_values[-1].discriminant_order == 2
        and len(cheb.branch_values[0].critical_labels) == 2
        and not cheb.monodromy_determined_by_divisor
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 314 branch profiles")
    return report
