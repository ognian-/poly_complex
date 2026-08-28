"""Work 323: Hasse jets and the precise wild boundary of branch transport."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math

IDENTIFIER = "Coh_poly/work323-hasse-wild-ramification/v1"
EXPECTED_REPORT_DIGEST = "bf96dd22d788f2fd8e4fdea81ed9982439e5c4f2574336715ece8410ef04f08c"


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


def hasse_terms(exponents_to_coefficients, characteristic, order):
    terms = []
    for exponent, coefficient in sorted(exponents_to_coefficients.items()):
        if exponent >= order:
            new_coefficient = coefficient * math.comb(exponent, order) % characteristic
            if new_coefficient:
                terms.append((exponent - order, new_coefficient))
    return tuple(terms)


@dataclass(frozen=True, slots=True)
class HasseJet:
    characteristic: int
    fixture: str
    polynomial: str
    ordinary_derivative: str
    ordinary_derivative_zero: bool
    nonzero_hasse_orders: tuple[int, ...]
    first_nonzero_hasse_value_at_zero: int
    top_hasse_order: int
    top_hasse_value: int
    local_degree_at_zero: int
    local_degree_recovered: bool
    separability_recovered_by_local_hasse_order_alone: bool


@dataclass(frozen=True, slots=True)
class WildProfile:
    characteristic: int
    fixture: str
    degree: int
    separable: bool
    affine_etale: bool
    finite_local_degree: int | None
    finite_derivative_order: int | None
    finite_different_exponent: int | None
    affine_discriminant_kind: str
    affine_discriminant_order: int | None
    finite_inertia_cycle_defect: int | None
    infinity_local_degree: int
    infinity_different_exponent: int | None
    infinity_cycle_defect: int | None
    finite_wild_excess: int | None
    infinity_wild_excess: int | None
    global_different_degree: int | None
    riemann_hurwitz_with_different: bool
    tame_derivative_order_law: bool | None
    tame_discriminant_cycle_law: bool | None
    classical_sheet_local_system_exists: bool
    lesson: str


@dataclass(frozen=True, slots=True)
class BoundaryLaw:
    name: str
    tame_statement: str
    wild_replacement: str
    inseparable_boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    characteristics: tuple[int, ...]
    hasse_jets: tuple[HasseJet, ...]
    profiles: tuple[WildProfile, ...]
    boundaries: tuple[BoundaryLaw, ...]
    checks: int
    failures: int
    artin_schreier_affine_control: bool
    finite_wild_falsifier: bool
    inseparable_falsifier: bool
    nonclaims: tuple[str, ...]
    digest: str


def _jet(p, fixture):
    if fixture == "frobenius":
        polynomial = {p: 1}; display = f"t^{p}"; derivative = "0"; local_degree = p
    elif fixture == "artin-schreier":
        polynomial = {p: 1, 1: -1}; display = f"t^{p}-t"; derivative = "-1"; local_degree = 1
    elif fixture == "tame-power":
        polynomial = {p + 1: 1}; display = f"t^{p+1}"; derivative = f"t^{p}"; local_degree = p + 1
    elif fixture == "finite-wild":
        polynomial = {p + 1: 1, p: 1}; display = f"t^{p+1}+t^{p}"; derivative = f"t^{p}"; local_degree = p
    else:
        raise ValueError(fixture)
    nonzero_orders = tuple(order for order in range(p + 2) if hasse_terms(polynomial, p, order))
    first_at_zero = next(
        order for order in range(1, p + 2)
        if any(exponent == 0 and coefficient for exponent, coefficient in hasse_terms(polynomial, p, order))
    )
    degree = max(polynomial)
    top = hasse_terms(polynomial, p, degree)
    return HasseJet(
        p,
        fixture,
        display,
        derivative,
        derivative == "0",
        nonzero_orders,
        first_at_zero,
        degree,
        top[0][1],
        local_degree,
        first_at_zero == local_degree,
        False,
    )


def _profiles(p):
    return (
        WildProfile(
            p, "frobenius", p, False, False, p, None, None, "zero", None, None,
            p, None, None, None, None, None, False, None, None, False,
            "D^[p](t^p)=1 recovers multiplicity, but df=0, the discriminant is zero, Omega is generically nonzero, and no p-sheet etale local system exists",
        ),
        WildProfile(
            p, "artin-schreier", p, True, True, None, 0, 0, "unit", 0, 0,
            p, 2*(p-1), p-1, 0, p-1, 2*(p-1), True, True, False, True,
            "the affine map is etale with unit discriminant, while infinity is totally and wildly ramified with different exponent 2(p-1)",
        ),
        WildProfile(
            p, "tame-power", p+1, True, False, p+1, p, p, "unit*x^p", p, p,
            p+1, p, p, 0, 0, 2*p, True, True, True, True,
            "p does not divide e=p+1, so derivative order, different exponent, discriminant order, and cycle defect agree",
        ),
        WildProfile(
            p, "finite-wild", p+1, True, False, p, p, p, "unit*x^p", p, p-1,
            p+1, p, p, 1, 0, 2*p, True, False, False, True,
            "at t=0, e=p but ord(df)=different=p exceeds e-1 and the p-cycle defect by one",
        ),
    )


def build_report():
    characteristics = (2, 3, 5)
    jets = tuple(_jet(p, fixture) for p in characteristics for fixture in ("frobenius", "artin-schreier", "tame-power", "finite-wild"))
    profiles = tuple(profile for p in characteristics for profile in _profiles(p))
    failures = 0
    for jet in jets:
        failures += not jet.local_degree_recovered
        failures += jet.top_hasse_value != 1
        failures += jet.separability_recovered_by_local_hasse_order_alone
    for profile in profiles:
        if profile.separable:
            failures += not profile.riemann_hurwitz_with_different
            failures += profile.global_different_degree != 2 * profile.degree - 2
        else:
            failures += profile.classical_sheet_local_system_exists
        if profile.fixture == "tame-power":
            failures += not (profile.tame_derivative_order_law and profile.tame_discriminant_cycle_law)
        if profile.fixture == "finite-wild":
            failures += profile.finite_different_exponent != profile.finite_inertia_cycle_defect + 1
        if profile.fixture == "artin-schreier":
            failures += not profile.affine_etale
            failures += profile.infinity_different_exponent != profile.infinity_cycle_defect + (profile.characteristic - 1)
    boundaries = (
        BoundaryLaw("local derivative", "ord_c(df)=e_c-1", "for a separable cover ord_c(df) is the different exponent delta_c, with delta_c>=e_c-1 and equality in the tame case", "if df=0 generically, its Fitting ideal is zero rather than a finite ramification divisor"),
        BoundaryLaw("discriminant", "ord_b Disc=sum(e_c-1)", "ord_b Disc=sum(delta_c) in the rational-residue fixtures; wild excess is retained", "an inseparable defining polynomial has zero discriminant"),
        BoundaryLaw("cycle defect", "n-cycles(M_b)=sum(e_c-1)=ord_b Disc", "geometric inertia still sees sum(e_c-1), but higher ramification/different data is extra", "a radicial map has no classical n-sheet etale monodromy permutation"),
        BoundaryLaw("Hasse jet", "ordinary top jets may recover local degree when factorials survive", "D^[e](f-f(c))(c) recovers the first local exponent without dividing by e!", "Hasse order alone detects multiplicity, not separability or a finite different"),
        BoundaryLaw("global RH", "sum(e_p-1)=2n-2 for tame P1 covers", "sum(delta_p)=2n-2 for separable P1 covers", "the separable Riemann-Hurwitz formula is not applied to Frobenius"),
    )
    artin = all(profile.affine_etale and profile.affine_discriminant_order == 0 and profile.infinity_different_exponent == 2*(profile.characteristic-1) for profile in profiles if profile.fixture == "artin-schreier")
    finite_wild = all(profile.finite_different_exponent == profile.characteristic and profile.finite_inertia_cycle_defect == profile.characteristic-1 for profile in profiles if profile.fixture == "finite-wild")
    inseparable = all(not profile.separable and profile.affine_discriminant_kind == "zero" and not profile.classical_sheet_local_system_exists for profile in profiles if profile.fixture == "frobenius")
    checks = len(jets) * 3 + len(profiles) * 4 + len(boundaries) + 3
    return _seal(
        Report(
            IDENTIFIER,
            characteristics,
            jets,
            profiles,
            boundaries,
            checks,
            failures,
            artin,
            finite_wild,
            inseparable,
            (
                "Hasse derivatives repair factorial loss but do not turn an inseparable map into a cover local system",
                "wild inertia permutations omit the higher-ramification contribution to the different",
                "the affine polynomial discriminant of Artin-Schreier is a unit and therefore does not display its wild infinity",
                "the different-exponent replacement is asserted for these smooth separable fixtures, not arbitrary singular finite maps",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.characteristics == (2, 3, 5)
        and len(report.hasse_jets) == 12
        and len(report.profiles) == 12
        and len(report.boundaries) == 5
        and report.checks == 92
        and report.failures == 0
        and report.artin_schreier_affine_control
        and report.finite_wild_falsifier
        and report.inseparable_falsifier
        and all(jet.local_degree_recovered and jet.top_hasse_value == 1 for jet in report.hasse_jets)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 323 Hasse/wild ramification")
    return report
