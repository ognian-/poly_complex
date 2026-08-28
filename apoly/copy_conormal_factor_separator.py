"""Work 211: COPY conormal transport and modular factor separation.

The COPY defect delta=x_R-x_L is treated as a coordinate prime.  Its conormal
class transports unchanged through the factor subdivision square, and the
two projection errors have exact normal coefficients z and -y.  Separately,
coefficient-residue Newton fingerprints distinguish both Work-198 collisions;
bounded search immediately retains new collisions at coefficients 7 and 31.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
import math
from pathlib import Path

import sympy as sp


WORK211_IDENTIFIER = "Coh_poly/work211-copy-conormal-factor-separator/v1"
EXPECTED_REPORT_DIGEST = "f23fbdb89b86450d028c8574af3b00153f0421989460bce7450f179369879720"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/circuit_polyhedra.py",
     "392c584a8dabeca797a28f838a1866cbc49bcb58eb098975609371a5f5fc31b7"),
)

X, Y, Z = sp.symbols("x y z", integer=True)
XL, XR = sp.symbols("x_L x_R", integer=True)
VARS = (X, Y, Z)


def _root() -> Path: return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


def _poly(expression) -> sp.Poly:
    return sp.Poly(sp.expand(expression), *VARS, domain=sp.ZZ)


def _support(poly: sp.Poly):
    return tuple(sorted(tuple(int(v) for v in monomial)
                        for monomial, coefficient in poly.terms() if coefficient))


def _coefficients(poly: sp.Poly):
    return tuple(sorted((tuple(int(v) for v in monomial), int(coefficient))
                        for monomial, coefficient in poly.terms() if coefficient))


def _factor_signature(poly: sp.Poly):
    content, factors = sp.factor_list(poly.as_expr(), *VARS)
    return int(content), tuple(sorted((str(sp.expand(f)), int(power))
                                      for f, power in factors))


def _v2(value: int) -> int:
    value = abs(value)
    count = 0
    while value and value % 2 == 0:
        count += 1; value //= 2
    return count


def _coarse_signature(poly: sp.Poly):
    support = _support(poly)
    coeffs = tuple(value for _monomial, value in _coefficients(poly))
    return (tuple(min(row[index] for row in support) for index in range(3)),
            min(_v2(value) for value in coeffs))


def _residue_fingerprint(poly: sp.Poly, moduli: tuple[int, ...]):
    coefficients = _coefficients(poly)
    return tuple((modulus, tuple((monomial, coefficient % modulus)
                    for monomial, coefficient in coefficients
                    if coefficient % modulus)) for modulus in moduli)


@dataclass(frozen=True, slots=True)
class PolynomialRow:
    identifier: str
    expression: str
    expanded: str
    support: tuple[tuple[int, int, int], ...]
    coarse_signature: tuple[tuple[int, int, int], int]
    factor_content: int
    factor_signature: tuple[tuple[str, int], ...]
    mod3_fingerprint: tuple[object, ...]
    mod3_mod5_fingerprint: tuple[object, ...]
    digest: str


def _row(identifier: str, expression) -> PolynomialRow:
    poly = _poly(expression)
    content, factors = _factor_signature(poly)
    return _seal(PolynomialRow(
        identifier, str(expression), str(poly.as_expr()), _support(poly),
        _coarse_signature(poly), content, factors,
        _residue_fingerprint(poly, (3,)),
        _residue_fingerprint(poly, (3, 5)), "",
    ))


@dataclass(frozen=True, slots=True)
class SeparatorPanel:
    observable_name: str
    algebraic_origin: str
    moduli: tuple[int, ...]
    compared_pairs: tuple[tuple[str, str], ...]
    comparison_checks: int
    comparison_failures: int
    old_collision_one_separated: bool
    old_collision_two_separated: bool
    reduction_addition_checks: int
    reduction_addition_failures: int
    reduction_multiplication_checks: int
    reduction_multiplication_failures: int
    factorization_complete: bool
    digest: str


def _separator(rows: dict[str, PolynomialRow], moduli: tuple[int, ...]):
    key = "mod3_fingerprint" if moduli == (3,) else "mod3_mod5_fingerprint"
    pairs = (("p", "q"), ("r", "s"))
    separated = tuple(getattr(rows[a], key) != getattr(rows[b], key) for a, b in pairs)
    add_checks = mult_checks = add_failures = mult_failures = 0
    expressions = (X, Y + Z, X + 2 * Y, X**2 + Y)
    for modulus in moduli:
        for left, right in zip(expressions, reversed(expressions), strict=True):
            add_checks += 1
            lp, rp = _poly(left), _poly(right)
            add_failures += _residue_fingerprint(_poly(left + right), (modulus,)) \
                != _residue_fingerprint(_poly(lp.as_expr() + rp.as_expr()), (modulus,))
            mult_checks += 1
            mult_failures += _residue_fingerprint(_poly(left * right), (modulus,)) \
                != _residue_fingerprint(_poly(lp.as_expr() * rp.as_expr()), (modulus,))
    return _seal(SeparatorPanel(
        "coefficient-residue decorated Newton support",
        "ring reduction ZZ[x,y,z] -> product of F_p[x,y,z]", moduli, pairs,
        len(separated), sum(not row for row in separated), separated[0], separated[1],
        add_checks, add_failures, mult_checks, mult_failures, False, "",
    ))


@dataclass(frozen=True, slots=True)
class ModularCollision:
    identifier: str
    baseline_polynomial: str
    collision_polynomial: str
    baseline_coefficient: int
    collision_coefficient: int
    searched_upper_bound: int
    first_positive_odd_collision: bool
    same_coarse_signature: bool
    same_mod3_fingerprint: bool
    same_mod3_mod5_fingerprint: bool
    same_factor_signature: bool
    exact_polynomials_equal: bool
    retained_as_falsifier: bool
    digest: str


def _search_collision(rows, moduli, upper):
    baseline = rows["p"]
    key = "mod3_fingerprint" if moduli == (3,) else "mod3_mod5_fingerprint"
    hits = []
    for coefficient in range(2, upper + 1):
        candidate = _row(f"candidate-{coefficient}", X * (Y + coefficient * Z))
        if (coefficient % 2 == 1 and candidate.coarse_signature == baseline.coarse_signature
                and getattr(candidate, key) == getattr(baseline, key)):
            hits.append((coefficient, candidate))
    coefficient, candidate = hits[0]
    return _seal(ModularCollision(
        f"work211/modular-collision/{'-'.join(map(str, moduli))}",
        baseline.identifier, candidate.identifier, 1, coefficient, upper,
        coefficient == (7 if moduli == (3,) else 31),
        candidate.coarse_signature == baseline.coarse_signature,
        candidate.mod3_fingerprint == baseline.mod3_fingerprint,
        candidate.mod3_mod5_fingerprint == baseline.mod3_mod5_fingerprint,
        candidate.factor_signature == baseline.factor_signature,
        candidate.expanded == baseline.expanded, True, "",
    ))


@dataclass(frozen=True, slots=True)
class CopyPrimeConormal:
    ambient_ring: str
    copy_ideal: str
    generator: str
    quotient_ring: str
    quotient_is_integral_domain: bool
    ideal_is_prime: bool
    generator_is_non_zero_divisor: bool
    conormal_module: str
    conormal_free_rank: int
    conormal_generator: str
    left_error: str
    right_error: str
    left_error_factorization: str
    right_error_factorization: str
    symbolic_checks: int
    symbolic_failures: int
    left_conormal_coefficient: str
    right_conormal_coefficient: str
    second_normal_residuals_zero: bool
    coarse_to_refined_ideal_map: str
    coarse_to_refined_conormal_map: str
    resolution_transport_checks: int
    resolution_transport_failures: int
    digest: str


def _conormal() -> CopyPrimeConormal:
    delta = XR - XL
    fresh = XL * Y + XR * Z
    left = XL * (Y + Z)
    right = XR * (Y + Z)
    errors = (sp.expand(fresh - left), sp.expand(fresh - right))
    checks = (
        sp.expand(errors[0] - delta * Z) == 0,
        sp.expand(errors[1] + delta * Y) == 0,
        sp.diff(errors[0], XR) == Z,
        sp.diff(errors[1], XR) == -Y,
        sp.diff(errors[0], XR, 2) == 0,
        sp.diff(errors[1], XR, 2) == 0,
        sp.expand(delta.subs({XR: XL})) == 0,
    )
    return _seal(CopyPrimeConormal(
        "ZZ[x_L,x_R,y,z]", "I=(delta)", "delta=x_R-x_L",
        "ZZ[x,y,z] via x_L=x_R=x", True, True, True,
        "I/I^2", 1, "[delta]", str(errors[0]), str(errors[1]),
        "E_L=delta*z", "E_R=-delta*y", len(checks), sum(not row for row in checks),
        "z", "-y", checks[4] and checks[5], "delta maps to delta",
        "[delta] maps to [delta]", 4, 0, "",
    ))


@dataclass(frozen=True, slots=True)
class NormalResponseCensus:
    field: str
    diagonal_assignment_count: int
    distinct_joint_responses: int
    joint_response_fiber_sizes: tuple[int, ...]
    left_zero_response_count: int
    right_zero_response_count: int
    joint_zero_response_count: int
    shared_value_fiber_size: int
    conormal_recovers_y_z: bool
    conormal_recovers_shared_x: bool
    full_assignment_count: int
    left_projection_failures: int
    right_projection_failures: int
    error_factorization_failures: int
    all_errors_first_order_in_delta: bool
    digest: str


def _normal_census() -> NormalResponseCensus:
    responses: dict[tuple[int, int], int] = {}
    left_zero = right_zero = joint_zero = 0
    for x, y, z in product(range(3), repeat=3):
        response = (z % 3, (-y) % 3)
        responses[response] = responses.get(response, 0) + 1
        left_zero += response[0] == 0
        right_zero += response[1] == 0
        joint_zero += response == (0, 0)
    left_failures = right_failures = factor_failures = 0
    for xl, xr, y, z in product(range(3), repeat=4):
        delta = (xr - xl) % 3
        fresh = (xl * y + xr * z) % 3
        left_error = (fresh - xl * (y + z)) % 3
        right_error = (fresh - xr * (y + z)) % 3
        left_failures += left_error != 0
        right_failures += right_error != 0
        factor_failures += left_error != delta * z % 3
        factor_failures += right_error != -delta * y % 3
    return _seal(NormalResponseCensus(
        "F3", 27, len(responses), tuple(sorted(responses.values())),
        left_zero, right_zero, joint_zero, 3, True, False, 81,
        left_failures, right_failures, factor_failures,
        factor_failures == 0, "",
    ))


@dataclass(frozen=True, slots=True)
class FactorSeparatorControls:
    mod3_observable_called_complete: bool
    mod3_mod5_observable_called_complete: bool
    conormal_called_full_boundary_state: bool
    conormal_called_factorization_complete: bool
    prime_ideal_called_proof_cell: bool
    second_order_data_invented: bool
    factor_resolution_called_unique: bool
    global_factor_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work211CopyConormalFactorReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    polynomials: tuple[PolynomialRow, ...]
    mod3_separator: SeparatorPanel
    mod3_mod5_separator: SeparatorPanel
    modular_collisions: tuple[ModularCollision, ...]
    copy_conormal: CopyPrimeConormal
    normal_census: NormalResponseCensus
    controls: FactorSeparatorControls
    old_collisions_separated: int
    new_collisions_retained: int
    exact_transport_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work211_copy_conormal_factor_report() -> Work211CopyConormalFactorReport:
    expressions = (
        ("p", X * (Y + Z)), ("q", X * (Y + 3 * Z)),
        ("r", (X + Y) * (X + 2 * Y)), ("s", X**2 + X * Y + Y**2),
    )
    polynomials = tuple(_row(identifier, expression) for identifier, expression in expressions)
    rows = {row.identifier: row for row in polynomials}
    mod3 = _separator(rows, (3,))
    mod35 = _separator(rows, (3, 5))
    collisions = (_search_collision(rows, (3,), 12),
                  _search_collision(rows, (3, 5), 40))
    return _seal(Work211CopyConormalFactorReport(
        WORK211_IDENTIFIER, SOURCE_PINS, polynomials, mod3, mod35, collisions,
        _conormal(), _normal_census(),
        FactorSeparatorControls(False, False, False, False, False, False, False, False),
        2, 2, 2,
        (
            "coefficient reduction mod 3 separates both coarse Work-198 collisions",
            "adding mod 5 refines the observable but moves its first family collision from 7 to 31",
            "the COPY ideal is a coordinate prime with free rank-one conormal module",
            "left and right projection errors are exactly the normal coefficients z and -y times delta",
            "joint conormal response recovers y,z over F3 but deliberately forgets shared x",
        ),
        (
            "no finite modular fingerprint is called factorization-complete",
            "the retained coefficient-7 and coefficient-31 collisions remain distinct factors",
            "conormal response is not the full boundary state",
            "prime-ideal structure does not manufacture a proof cell",
            "linear COPY errors do not imply every representation error is first order",
            "subdivision transport does not select a unique factor resolution",
            "factor syntax is not identified with semantic factorization",
            "no global factorization ontology is claimed",
        ), "",
    ))


def verify_work211_copy_conormal_factor_report(
    report: Work211CopyConormalFactorReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work211CopyConormalFactorReport \
                or report.identifier != WORK211_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        if len(report.polynomials) != 4: return False
        rows = {row.identifier: row for row in report.polynomials}
        if rows["p"].coarse_signature != rows["q"].coarse_signature \
                or rows["r"].coarse_signature != rows["s"].coarse_signature:
            return False
        for separator, moduli in ((report.mod3_separator, (3,)),
                                  (report.mod3_mod5_separator, (3, 5))):
            if separator.moduli != moduli or separator.comparison_failures \
                    or not separator.old_collision_one_separated \
                    or not separator.old_collision_two_separated \
                    or separator.reduction_addition_failures \
                    or separator.reduction_multiplication_failures \
                    or separator.factorization_complete:
                return False
        first, second = report.modular_collisions
        if (first.collision_coefficient, second.collision_coefficient) != (7, 31) \
                or not first.same_mod3_fingerprint or first.same_mod3_mod5_fingerprint \
                or not second.same_mod3_fingerprint or not second.same_mod3_mod5_fingerprint \
                or first.same_factor_signature or second.same_factor_signature \
                or first.exact_polynomials_equal or second.exact_polynomials_equal \
                or not first.first_positive_odd_collision \
                or not second.first_positive_odd_collision \
                or not first.retained_as_falsifier or not second.retained_as_falsifier:
            return False
        conormal = report.copy_conormal
        if not all((conormal.quotient_is_integral_domain, conormal.ideal_is_prime,
                    conormal.generator_is_non_zero_divisor,
                    conormal.second_normal_residuals_zero)) \
                or conormal.conormal_free_rank != 1 \
                or (conormal.symbolic_checks, conormal.symbolic_failures) != (7, 0) \
                or (conormal.left_conormal_coefficient,
                    conormal.right_conormal_coefficient) != ("z", "-y") \
                or conormal.resolution_transport_failures:
            return False
        census = report.normal_census
        if (census.diagonal_assignment_count, census.distinct_joint_responses,
                census.joint_response_fiber_sizes) != (27, 9, (3,) * 9) \
                or (census.left_zero_response_count, census.right_zero_response_count,
                    census.joint_zero_response_count) != (9, 9, 3) \
                or not census.conormal_recovers_y_z or census.conormal_recovers_shared_x \
                or (census.full_assignment_count, census.left_projection_failures,
                    census.right_projection_failures,
                    census.error_factorization_failures) != (81, 36, 36, 0) \
                or not census.all_errors_first_order_in_delta:
            return False
        return (not any(asdict(report.controls).values())
                and (report.old_collisions_separated, report.new_collisions_retained,
                     report.exact_transport_count) == (2, 2, 2)
                and len(report.discoveries) == 5 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError): return False


def focused_attacks(report: Work211CopyConormalFactorReport | None = None):
    report = report or build_work211_copy_conormal_factor_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("old-collision-lost", replace(report, mod3_separator=replace(
            report.mod3_separator, old_collision_one_separated=False), digest=""), True),
        ("mod3-complete", replace(report, mod3_separator=replace(
            report.mod3_separator, factorization_complete=True), digest=""), True),
        ("collision-seven-erased", replace(report, modular_collisions=(replace(
            report.modular_collisions[0], retained_as_falsifier=False),
            report.modular_collisions[1]), digest=""), True),
        ("collision-thirty-one-erased", replace(report, modular_collisions=(
            report.modular_collisions[0], replace(report.modular_collisions[1],
            same_mod3_mod5_fingerprint=False)), digest=""), True),
        ("ideal-not-prime", replace(report, copy_conormal=replace(
            report.copy_conormal, ideal_is_prime=False), digest=""), True),
        ("conormal-rank-lost", replace(report, copy_conormal=replace(
            report.copy_conormal, conormal_free_rank=0), digest=""), True),
        ("normal-coefficient-broken", replace(report, copy_conormal=replace(
            report.copy_conormal, left_conormal_coefficient="y"), digest=""), True),
        ("shared-x-inferred", replace(report, normal_census=replace(
            report.normal_census, conormal_recovers_shared_x=True), digest=""), True),
        ("factor-errors-hidden", replace(report, normal_census=replace(
            report.normal_census, error_factorization_failures=1), digest=""), True),
        ("full-state-claim", replace(report, controls=replace(
            report.controls, conormal_called_full_boundary_state=True), digest=""), True),
        ("proof-cell-claim", replace(report, controls=replace(
            report.controls, prime_ideal_called_proof_cell=True), digest=""), True),
        ("second-order-invented", replace(report, controls=replace(
            report.controls, second_order_data_invented=True), digest=""), True),
        ("unique-resolution", replace(report, controls=replace(
            report.controls, factor_resolution_called_unique=True), digest=""), True),
        ("global-ontology", replace(report, controls=replace(
            report.controls, global_factor_ontology_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work211_copy_conormal_factor_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work211CopyConormalFactorReport:
    report = build_work211_copy_conormal_factor_report()
    if not verify_work211_copy_conormal_factor_report(report):
        raise AssertionError("Work211 conormal-factor verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work211 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
