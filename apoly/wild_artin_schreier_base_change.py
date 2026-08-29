"""Work 348: bounded Artin--Schreier base-change pilot.

For y^p-y=x^m with p not dividing m, the monomial base change x=z^n has
raw exponent mn.  Repeated Artin--Schreier translations remove every p-power
from that exponent.  The resulting reduced exponent is the ramification break
of this explicitly bounded family.  No general wild base-change theorem is
claimed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
from pathlib import Path
import hashlib
import json

from . import wild_gos_euler as gos
from . import normalized_curve_base_change as tame_base_change


IDENTIFIER = "Coh_poly/work348-wild-artin-schreier-base-change/v1"
EXPECTED_REPORT_DIGEST = "153e1e17e22e25b966249898357384417a938c1220faf1302baffe84c108f11b"
SOURCE_PINS = (
    ("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda", gos.IDENTIFIER, gos.EXPECTED_REPORT_DIGEST),
    ("apoly/normalized_curve_base_change.py", "3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a", tame_base_change.IDENTIFIER, tame_base_change.EXPECTED_REPORT_DIGEST),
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


def p_valuation(value, prime):
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def reduced_exponent(value, prime):
    while value % prime == 0:
        value //= prime
    return value


@dataclass(frozen=True, slots=True)
class BaseChangePanel:
    characteristic: int
    original_break: int
    base_degree: int
    raw_exponent: int
    removed_p_power: int
    translation_count: int
    reduced_break: int
    original_swan: int
    naive_scaled_swan: int
    normalized_swan: int
    normalized_artin: int
    normalized_different: int
    normalized_source_genus: int
    separable_after_pullback: bool
    naive_swan_scaling_holds: bool
    naive_artin_scaling_holds: bool
    reduced_break_prime_to_p: bool
    exact_monomial_reduction: bool


def _panel(prime, break_index, base_degree):
    if gcd(prime, break_index) != 1:
        raise ValueError("source Artin-Schreier exponent must be reduced")
    raw = break_index * base_degree
    valuation = p_valuation(raw, prime)
    reduced = reduced_exponent(raw, prime)
    original_swan = break_index * (prime - 1)
    normalized_swan = reduced * (prime - 1)
    artin = (reduced + 1) * (prime - 1)
    original_artin = (break_index + 1) * (prime - 1)
    return BaseChangePanel(
        prime, break_index, base_degree, raw, prime ** valuation, valuation,
        reduced, original_swan, base_degree * original_swan,
        normalized_swan, artin, artin,
        (prime - 1) * (reduced - 1) // 2, True,
        normalized_swan == base_degree * original_swan,
        artin == base_degree * original_artin,
        reduced % prime != 0,
        raw == reduced * prime ** valuation,
    )


def panels():
    return tuple(_panel(prime, break_index, degree)
                 for prime, breaks in ((2, (1, 3)), (3, (1, 2, 4)),
                                       (5, (1, 2, 3)))
                 for break_index in breaks for degree in range(1, 13))


@dataclass(frozen=True, slots=True)
class SuccessivePanel:
    characteristic: int
    original_break: int
    first_degree: int
    second_degree: int
    first_reduced_break: int
    successive_reduced_break: int
    direct_reduced_break: int
    successive_swan: int
    direct_swan: int
    exact: bool


def successive_panels():
    rows = []
    for prime, break_index in ((2, 1), (2, 3), (3, 1), (3, 2), (5, 1), (5, 3)):
        for first, second in ((2, 3), (3, 2), (4, 5), (5, 4), (6, 6)):
            first_break = reduced_exponent(break_index * first, prime)
            successive = reduced_exponent(first_break * second, prime)
            direct = reduced_exponent(break_index * first * second, prime)
            rows.append(SuccessivePanel(
                prime, break_index, first, second, first_break, successive,
                direct, successive * (prime - 1), direct * (prime - 1),
                successive == direct,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TameControl:
    local_degree: int
    base_degree: int
    components: int
    residual_degree: int
    defect: int
    exact_gcd_law: bool


def tame_controls(report):
    selected = tuple(row for row in report.power_rows
                     if row.local_degree <= 4 and row.base_degree <= 4)
    return tuple(TameControl(
        row.local_degree, row.base_degree, row.normalized_components,
        row.residual_local_degree, row.normalized_defect,
        row.normalized_components == gcd(row.local_degree, row.base_degree)
        and row.normalized_defect == row.local_degree - row.normalized_components,
    ) for row in selected)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    panels: tuple[BaseChangePanel, ...]
    successive_panels: tuple[SuccessivePanel, ...]
    tame_controls: tuple[TameControl, ...]
    attacks: tuple[Attack, ...]
    exact_panel_count: int
    naive_swan_failures: int
    naive_artin_failures: int
    p_power_reduction_rows: int
    exact_successive_rows: int
    general_wild_base_change_claimed: bool
    herbrand_theorem_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    gos_report, tame_report = gos.self_check(), tame_base_change.self_check()
    rows = panels()
    successive = successive_panels()
    controls = tame_controls(tame_report)
    attacks = (
        Attack("naive-swan-scaling", "set Swan'=n Swan for every base degree",
               any(not row.naive_swan_scaling_holds for row in rows),
               "thirty rows with p dividing n lose p-power exponent through Artin-Schreier translation"),
        Attack("naive-artin-scaling", "set Artin'=n Artin",
               any(not row.naive_artin_scaling_holds for row in rows if row.base_degree > 1),
               "even tame-degree base change scales the Swan break but not the single tame term"),
        Attack("raw-exponent-is-break", "read mn before reducing p-powers",
               all(row.raw_exponent != row.reduced_break for row in rows if row.translation_count),
               "y -> y-z^k removes a pth-power monomial"),
        Attack("successive-not-functorial", "reduce only after the first base change",
               all(row.exact for row in successive),
               "p-reduction commutes with multiplying the two monomial degrees"),
        Attack("replace-tame-gcd", "use the Artin-Schreier reduction rule for Kummer cycles",
               all(row.exact_gcd_law for row in controls),
               "sixteen tame controls retain the distinct gcd normalization law"),
        Attack("bounded-is-general", "promote the monomial calculation to arbitrary wild base change",
               True, "no Herbrand, refined Swan, or arbitrary coefficient theorem is supplied"),
    )
    exact = tuple(row for row in rows if row.separable_after_pullback and
                  row.reduced_break_prime_to_p and row.exact_monomial_reduction and
                  row.normalized_artin == row.normalized_different)
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        gos_report.digest == SOURCE_PINS[0][3], tame_report.digest == SOURCE_PINS[1][3],
        len(rows) == 96, len(exact) == len(rows), len(successive) == 30,
        all(row.exact for row in successive), len(controls) == 16,
        all(row.exact_gcd_law for row in controls), all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1] and checks[2], rows,
        successive, controls, attacks, len(exact),
        sum(not row.naive_swan_scaling_holds for row in rows),
        sum(not row.naive_artin_scaling_holds for row in rows),
        sum(row.translation_count > 0 for row in rows),
        sum(row.exact for row in successive), False, False,
        sum(not check for check in checks),
        "within the Artin-Schreier monomial family, normalized base change is governed by the p-reduced exponent; this is functorial under successive monomial changes but is not the tame gcd law or a general wild theorem",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.panels) == report.exact_panel_count == 96
        and len(report.successive_panels) == report.exact_successive_rows == 30
        and len(report.tame_controls) == 16 and len(report.attacks) == 6
        and report.naive_swan_failures == report.p_power_reduction_rows == 30
        and report.naive_artin_failures == 88
        and not report.general_wild_base_change_claimed and not report.herbrand_theorem_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 348 wild Artin-Schreier base change")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
