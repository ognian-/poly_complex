"""Work 342: lower-ramification filtrations and Artin/Swan conductors.

The finite profiles are exact arithmetic models.  Complete filtration rows use
the lower-numbering formula

    a(V) = sum_r |I_r|/|I_0| * codim(V**I_r).

The finite-wild coordinate rows retain their known different and excess but
are deliberately marked as not supplying a Galois-closure filtration.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work342-ramification-filtration-conductor/v1"
EXPECTED_REPORT_DIGEST = "e3fe0dfd0a96bb3dabff5239c8da99a5538e43f632ba8ce21e9c3b72d97129a2"
CHARTER_PIN = (
    "apoly/wild_conductor_charter.py",
    "83aef5a908f337c947804b5ede2857a2f54dbc5077ef00a845dab555295fdb05",
    "Coh_poly/work341-wild-conductor-coherence-charter/v1",
    "6edbbdb49b84414d2aa1e777eb7a7dc8537e15ad83a3f4b72b2b4fd56d59897c",
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FiltrationStep:
    level: int
    group_order: int
    invariant_dimension: int
    codimension: int
    weight_numerator: int
    weight_denominator: int
    contribution_numerator: int
    contribution_denominator: int


@dataclass(frozen=True, slots=True)
class LocalProfile:
    name: str
    family: str
    characteristic: int
    degree: int
    separable: bool
    tame: bool | None
    break_index: int | None
    lower_group_orders: tuple[int, ...]
    invariant_dimensions: tuple[int, ...]
    steps: tuple[FiltrationStep, ...]
    inertia_orbit_count: int | None
    tame_defect: int | None
    swan_conductor: int | None
    artin_conductor: int | None
    different_exponent: int | None
    filtration_complete: bool
    artin_equals_different: bool | None
    first_hasse_order: int
    note: str


def _steps(degree, orders, invariants):
    if not orders:
        return ()
    inertia_order = orders[0]
    rows = []
    for level, (order, invariant) in enumerate(zip(orders, invariants, strict=True)):
        weight = Fraction(order, inertia_order)
        contribution = weight * (degree - invariant)
        rows.append(FiltrationStep(
            level, order, invariant, degree - invariant,
            weight.numerator, weight.denominator,
            contribution.numerator, contribution.denominator,
        ))
    return tuple(rows)


def _complete(name, family, characteristic, degree, orders, invariants,
              different, break_index, note):
    steps = _steps(degree, orders, invariants)
    artin_fraction = sum((Fraction(row.contribution_numerator, row.contribution_denominator)
                          for row in steps), Fraction(0))
    if artin_fraction.denominator != 1:
        raise ValueError(f"nonintegral Artin conductor for {name}: {artin_fraction}")
    artin = artin_fraction.numerator
    orbit_count = invariants[0]
    tame_defect = degree - orbit_count
    swan = artin - tame_defect
    tame = swan == 0
    return LocalProfile(
        name, family, characteristic, degree, True, tame, break_index,
        tuple(orders), tuple(invariants), steps, orbit_count, tame_defect,
        swan, artin, different, True, artin == different, degree, note,
    )


def unramified_profile(name, characteristic, degree):
    return _complete(name, "unramified", characteristic, degree, (1,),
                     (degree,), 0, None, "trivial inertia")


def tame_regular_profile(name, characteristic, degree):
    return _complete(name, "tame-kummer", characteristic, degree, (degree,),
                     (1,), degree - 1, 0,
                     "regular tame inertia; I_1 is trivial")


def artin_schreier_profile(characteristic, break_index):
    if characteristic <= 0 or break_index <= 0 or break_index % characteristic == 0:
        raise ValueError("Artin-Schreier break must be positive and prime to p")
    degree = characteristic
    different = (break_index + 1) * (degree - 1)
    orders = (degree,) * (break_index + 1)
    invariants = (1,) * (break_index + 1)
    return _complete(
        f"AS-p{characteristic}-m{break_index}", "artin-schreier",
        characteristic, degree, orders, invariants, different, break_index,
        "regular C_p permutation representation with I_0=...=I_m=C_p",
    )


def finite_wild_profile(characteristic):
    degree = characteristic
    different = degree
    return LocalProfile(
        f"finite-wild-p{characteristic}", "finite-wild-coordinate",
        characteristic, degree, True, False, None, (), (), (), 1,
        degree - 1, 1, different, different, False, True, degree,
        "u=s^p(1+s); conductor-different equality is supplied, but no lower filtration is reconstructed",
    )


def frobenius_profile(characteristic):
    return LocalProfile(
        f"frobenius-p{characteristic}", "frobenius", characteristic,
        characteristic, False, None, None, (), (), (), None, None, None,
        None, None, False, None, characteristic,
        "radicial control: Hasse multiplicity exists but no separable permutation conductor",
    )


def profiles():
    unramified = tuple(unramified_profile(f"unramified-{p}-{d}", p, d)
                       for p, d in ((0, 2), (3, 4), (5, 3)))
    tame_zero = tuple(tame_regular_profile(f"tame-char0-e{e}", 0, e)
                      for e in range(2, 7))
    tame_positive = tuple(tame_regular_profile(f"tame-p{p}-e{e}", p, e)
                          for p, es in ((3, (2, 4, 5)), (5, (2, 3, 4)))
                          for e in es)
    wild_as = tuple(artin_schreier_profile(p, m)
                    for p, breaks in ((2, (1, 3)), (3, (1, 2, 4)),
                                      (5, (1, 2, 3, 4)))
                    for m in breaks)
    finite_wild = tuple(finite_wild_profile(p) for p in (2, 3, 5))
    inseparable = tuple(frobenius_profile(p) for p in (2, 3, 5))
    return unramified + tame_zero + tame_positive + wild_as + finite_wild + inseparable


@dataclass(frozen=True, slots=True)
class TwinComparison:
    name: str
    left: str
    right: str
    same_degree: bool
    same_inertia_orbits: bool
    same_tame_defect: bool
    different_swan: bool
    different_artin: bool


def _twins(by_name):
    pairs = (("p3-break-twins", "AS-p3-m1", "AS-p3-m2"),
             ("p5-break-twins", "AS-p5-m1", "AS-p5-m4"),
             ("p2-break-twins", "AS-p2-m1", "AS-p2-m3"))
    rows = []
    for name, left_name, right_name in pairs:
        left, right = by_name[left_name], by_name[right_name]
        rows.append(TwinComparison(
            name, left_name, right_name, left.degree == right.degree,
            left.inertia_orbit_count == right.inertia_orbit_count,
            left.tame_defect == right.tame_defect,
            left.swan_conductor != right.swan_conductor,
            left.artin_conductor != right.artin_conductor,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    profiles: tuple[LocalProfile, ...]
    twins: tuple[TwinComparison, ...]
    attacks: tuple[Attack, ...]
    complete_filtration_count: int
    tame_count: int
    wild_separable_count: int
    inseparable_count: int
    fractional_step_count: int
    exact_conductor_different_count: int
    all_complete_conductors_integral: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    rows = profiles()
    by_name = {row.name: row for row in rows}
    twins = _twins(by_name)
    complete = tuple(row for row in rows if row.filtration_complete)
    tame = tuple(row for row in rows if row.separable and row.tame)
    wild = tuple(row for row in rows if row.separable and row.tame is False)
    inseparable = tuple(row for row in rows if not row.separable)
    attacks = (
        Attack("cycle-defect-is-artin", "replace a(V) by d-dim(V^I)",
               all(row.artin_conductor > row.tame_defect for row in wild),
               "every charged wild row has positive Swan excess"),
        Attack("break-is-orbit-count", "recover the ramification break from sheet orbits",
               all(row.same_degree and row.same_inertia_orbits and row.different_swan for row in twins),
               "three twin pairs retain degree and orbit count but change Swan"),
        Attack("hasse-is-conductor", "identify the first Hasse order with Artin conductor",
               any(row.first_hasse_order != row.artin_conductor for row in wild),
               "Artin-Schreier conductor varies with break at fixed Hasse/local degree"),
        Attack("frobenius-permutation", "assign a regular p-sheet Artin conductor to Frobenius",
               all(row.artin_conductor is None for row in inseparable),
               "radicial rows have no separable permutation representation"),
        Attack("all-wild-filtrations-reconstructed", "invent lower groups for u=s^p(1+s)",
               all(not row.filtration_complete for row in wild if row.family == "finite-wild-coordinate"),
               "coordinate fixtures retain only their proved different and excess"),
    )
    integral = all(
        sum(Fraction(step.contribution_numerator, step.contribution_denominator)
            for step in row.steps).denominator == 1
        for row in complete
    )
    checks = (
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1], len(rows) == 29,
        len(complete) == 23, len(tame) == 14, len(wild) == 12,
        len(inseparable) == 3, len(twins) == 3,
        all(row.artin_equals_different for row in rows if row.separable),
        all(row.swan_conductor == 0 for row in tame),
        all(row.swan_conductor > 0 for row in wild), integral,
        all(all((twin.same_degree, twin.same_inertia_orbits,
                 twin.same_tame_defect, twin.different_swan, twin.different_artin))
            for twin in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN, checks[0], rows, twins, attacks, len(complete),
        len(tame), len(wild), len(inseparable),
        sum(step.contribution_denominator > 1 for row in complete for step in row.steps),
        sum(row.artin_equals_different is True for row in rows), integral,
        sum(not check for check in checks),
        "the Artin conductor is the tame inertia-orbit defect plus a positive Swan filtration fold; it equals the different on every separable profile and rejects inseparable Frobenius",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.charter_pin_ok
        and len(report.profiles) == 29 and report.complete_filtration_count == 23
        and (report.tame_count, report.wild_separable_count, report.inseparable_count) == (14, 12, 3)
        and len(report.twins) == 3 and len(report.attacks) == 5
        and report.exact_conductor_different_count == 26
        and report.all_complete_conductors_integral and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 342 ramification filtration conductor")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
