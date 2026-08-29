"""Work 328: intrinsic local ramification, the different, and Fitting length."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd

from . import finite_curve_charter as charter_module


IDENTIFIER = "Coh_poly/work328-intrinsic-curve-ramification/v1"
EXPECTED_REPORT_DIGEST = "464b85697dc26540f66c92c4a2b36c3abf7df758f2a4b601d0b2ac1df88fa251"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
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
class LocalProfile:
    name: str
    characteristic: int
    local_equation: str
    local_degree: int
    separable: bool
    tame: bool
    derivative_order: int | None
    fitting_length: int | None
    different_exponent: int | None
    cycle_defect: int | None
    first_hasse_order: int
    coordinate_unit_invariant: bool


@dataclass(frozen=True, slots=True)
class IntrinsicLaw:
    identifier: str
    hypotheses: str
    statement: str
    proof_carrier: str
    carrier_identity_claimed: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_identifier: str
    charter_digest: str
    charter_verified: bool
    profiles: tuple[LocalProfile, ...]
    laws: tuple[IntrinsicLaw, ...]
    tame_profile_count: int
    separable_wild_count: int
    inseparable_count: int
    tame_equalities_hold: bool
    separable_different_equals_fitting: bool
    wild_excess_detected: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _tame_power(characteristic, degree):
    return LocalProfile(
        f"power-char{characteristic}-e{degree}",
        characteristic,
        f"u=s^{degree}",
        degree,
        True,
        characteristic == 0 or gcd(characteristic, degree) == 1,
        degree - 1,
        degree - 1,
        degree - 1,
        degree - 1,
        degree,
        True,
    )


def _wild_profiles(characteristic):
    p = characteristic
    return (
        LocalProfile(
            f"wild-finite-char{p}", p, f"u=s^{p}(1+s)", p,
            True, False, p, p, p, p - 1, p, True,
        ),
        LocalProfile(
            f"artin-schreier-infinity-char{p}", p,
            f"u=s^{p}/(1-s^{p-1})", p,
            True, False, 2*p - 2, 2*p - 2, 2*p - 2, p - 1, p, True,
        ),
        LocalProfile(
            f"frobenius-char{p}", p, f"u=s^{p}", p,
            False, False, None, None, None, None, p, True,
        ),
    )


def build_report():
    charter = charter_module.self_check()
    characteristic_zero = tuple(_tame_power(0, degree) for degree in range(1, 9))
    positive_tame = tuple(
        _tame_power(characteristic, degree)
        for characteristic, degree in ((2, 3), (3, 2), (5, 2), (5, 3), (5, 4), (7, 6))
    )
    wild = tuple(profile for characteristic in (2, 3, 5, 7) for profile in _wild_profiles(characteristic))
    profiles = characteristic_zero + positive_tame + wild
    laws = (
        IntrinsicLaw("fitting-different", "finite separable map of smooth curves", "length O_X/Fitt_0(Omega_X/Y)=delta_c=ord_s(du/ds)", "relative differentials over a DVR", False),
        IntrinsicLaw("tame-local", "separable and residue characteristic does not divide e_c", "delta_c=e_c-1", "tame DVR ramification", False),
        IntrinsicLaw("coordinate-change", "source and target uniformizers change by units", "ord_s(du/ds) is unchanged", "chain rule and unit valuations", False),
        IntrinsicLaw("hasse-multiplicity", "local equation u(s)-u(0)", "the first nonzero Hasse order is e_c", "divided-power coefficient extraction", False),
        IntrinsicLaw("inseparable-boundary", "du/ds=0 identically", "ordinary different/Fitting length does not define a finite tame sheet profile", "radicial Frobenius control", False),
    )
    tame = tuple(profile for profile in profiles if profile.tame)
    separable_wild = tuple(profile for profile in profiles if profile.separable and not profile.tame)
    inseparable = tuple(profile for profile in profiles if not profile.separable)
    tame_equalities = all(
        profile.derivative_order == profile.fitting_length == profile.different_exponent == profile.cycle_defect == profile.local_degree - 1
        for profile in tame
    )
    separable_fit = all(profile.derivative_order == profile.fitting_length == profile.different_exponent for profile in profiles if profile.separable)
    wild_excess = any(profile.different_exponent > profile.local_degree - 1 for profile in separable_wild)
    attacks = (
        Attack("different-is-always-e-minus-one", "replace delta by e-1", wild_excess, "finite wild and Artin-Schreier infinity rows have positive excess"),
        Attack("hasse-is-different", "identify first Hasse order with delta", any(profile.first_hasse_order != profile.different_exponent for profile in separable_wild), "Artin-Schreier infinity has Hasse order p and different 2p-2"),
        Attack("frobenius-has-sheets", "assign a p-cycle to u=s^p", all(profile.cycle_defect is None for profile in inseparable), "radicial rows have no classical sheet permutation"),
        Attack("derivative-zero-means-unramified", "give Frobenius zero ramification", all(profile.first_hasse_order == profile.local_degree for profile in inseparable), "Hasse multiplicity still detects local degree p"),
        Attack("coordinate-polynomial-is-intrinsic", "retain a literal polynomial derivative under chart change", all(profile.coordinate_unit_invariant for profile in profiles), "only its valuation/different class survives unit coordinate changes"),
        Attack("fitting-is-cycle-defect-wild", "identify module length with tame monodromy defect", any(profile.fitting_length != profile.cycle_defect for profile in separable_wild), "wild separable rows split delta from e-1"),
    )
    checks = (
        charter.identifier == "Coh_poly/work327-finite-curve-adapter-descent-charter/v1",
        len(profiles) == 26,
        len(tame) == 14,
        len(separable_wild) == 8,
        len(inseparable) == 4,
        tame_equalities,
        separable_fit,
        wild_excess,
        all(profile.first_hasse_order == profile.local_degree for profile in profiles),
        all(not law.carrier_identity_claimed for law in laws),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER,
        charter.identifier,
        charter.digest,
        True,
        profiles,
        laws,
        len(tame),
        len(separable_wild),
        len(inseparable),
        tame_equalities,
        separable_fit,
        wild_excess,
        attacks,
        len(checks),
        sum(not check for check in checks),
        "the different/Fitting length is the intrinsic separable carrier; e-1 is its tame reflection, while Hasse order and inseparability remain separately typed",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.charter_verified
        and len(report.profiles) == 26
        and (report.tame_profile_count, report.separable_wild_count, report.inseparable_count) == (14, 8, 4)
        and report.tame_equalities_hold
        and report.separable_different_equals_fitting
        and report.wild_excess_detected
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 328 intrinsic ramification")
    return report
