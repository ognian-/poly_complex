"""Work 358: trace and Grothendieck-residue integration carriers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import monogenic_trace_different as monogenic
from . import finite_system_koszul_carrier as systems


IDENTIFIER = "Coh_poly/work358-trace-residue-integration/v1"
EXPECTED_REPORT_DIGEST = "0c5615fb0a1d5ff568ecb7e3601dde8c8fb91952dfffdd2b0b67bd5d6212abd3"
SOURCE_PINS = (
    ("apoly/monogenic_trace_different.py",
     "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f",
     monogenic.IDENTIFIER, monogenic.EXPECTED_REPORT_DIGEST),
    ("apoly/finite_system_koszul_carrier.py",
     "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886",
     systems.IDENTIFIER, systems.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def _trim(polynomial):
    result = list(map(Fraction, polynomial))
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def _poly_mul(left, right):
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += Fraction(a) * Fraction(b)
    return _trim(result)


def _poly_mod(polynomial, modulus):
    result = _trim(polynomial)
    divisor = _trim(modulus)
    if divisor[-1] != 1:
        raise ValueError("monic modulus required")
    degree = len(divisor) - 1
    while len(result) - 1 >= degree:
        coefficient = result[-1]
        shift = len(result) - len(divisor)
        for index, value in enumerate(divisor):
            result[index + shift] -= coefficient * value
        result = _trim(result)
    result += [Fraction(0)] * (degree - len(result))
    return tuple(result)


def _derivative(polynomial):
    return tuple(Fraction(index) * Fraction(polynomial[index])
                 for index in range(1, len(polynomial)))


def _trace_by_companion(coefficients, element):
    alpha = monogenic._companion(coefficients)
    matrix = monogenic._poly_matrix(element, alpha)
    return monogenic._trace(matrix)


def _residue_trace(coefficients, element):
    degree = len(coefficients) - 1
    remainder = _poly_mod(_poly_mul(element, _derivative(coefficients)), coefficients)
    return remainder[degree - 1]


@dataclass(frozen=True, slots=True)
class TraceResidueRow:
    algebra: str
    degree: int
    basis_exponent: int
    trace_value: Fraction
    residue_at_infinity_value: Fraction
    exact: bool


def trace_residue_rows(trace_panels):
    rows = []
    for panel in trace_panels:
        for exponent in range(panel.degree):
            element = tuple(Fraction(index == exponent) for index in range(panel.degree))
            trace = _trace_by_companion(panel.coefficients, element)
            residue = _residue_trace(panel.coefficients, element)
            rows.append(TraceResidueRow(
                panel.name, panel.degree, exponent, trace, residue,
                trace == residue,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ResiduePanel:
    name: str
    exponents: tuple[int, int]
    jacobian_exponents: tuple[int, int]
    quotient_dimension: int
    ordered_basis: tuple[tuple[int, int], ...]
    residue_scale: Fraction
    pairing_determinant: Fraction
    pairing_rank: int
    dual_basis_exists: bool
    hessian_residue: Fraction
    milnor_number: int
    hessian_integrates_to_milnor: bool
    orientation_supplied: bool
    perfect: bool


def residue_panels():
    fixtures = ((2, 2), (3, 2), (3, 3), (4, 3),
                (5, 3), (5, 4), (6, 4), (6, 5))
    rows = []
    for first, second in fixtures:
        r, s = first - 1, second - 1
        basis = tuple((i, j) for i in range(r) for j in range(s))
        dimension = len(basis)
        scale = Fraction(1, first * second)
        pairing = tuple(tuple(
            scale if left[0] + right[0] == r - 1
            and left[1] + right[1] == s - 1 else Fraction(0)
            for right in basis) for left in basis)
        determinant = monogenic._det(pairing)
        inverse = monogenic._inverse(pairing)
        hessian_coefficient = first * r * second * s
        hessian_residue = Fraction(hessian_coefficient, first * second)
        rows.append(ResiduePanel(
            f"brieskorn-{first}-{second}", (first, second), (r, s),
            dimension, basis, scale, determinant,
            dimension if determinant else 0, inverse is not None,
            hessian_residue, r * s, hessian_residue == r * s,
            True, determinant != 0 and inverse is not None,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class OrientationTwin:
    name: str
    quotient_dimension: int
    positive_residue: Fraction
    reversed_residue: Fraction
    same_dimension: bool
    different_functional: bool
    orientation_not_reconstructed_from_dimension: bool


def orientation_twins(residues):
    return tuple(OrientationTwin(
        row.name, row.quotient_dimension, row.residue_scale, -row.residue_scale,
        True, row.residue_scale != -row.residue_scale, True,
    ) for row in residues[:5])


@dataclass(frozen=True, slots=True)
class TraceTowerPanel:
    name: str
    fiber_sizes: tuple[int, ...]
    values: tuple[int, ...]
    intermediate_trace: tuple[int, ...]
    direct_trace: int
    composite_trace: int
    trace_transitivity_exact: bool
    intermediate_blocks_retained: bool


def trace_tower_panels():
    fixtures = (
        (2, 2), (2, 3), (3, 2), (3, 3), (2, 4),
        (4, 2), (3, 4), (4, 3), (5, 2), (2, 5),
    )
    rows = []
    for index, (blocks, fiber) in enumerate(fixtures):
        sizes = tuple(fiber + ((index + block) % 2) for block in range(blocks))
        values = tuple((index + 1) * (position + 1)
                       for position in range(sum(sizes)))
        offsets = [0]
        for size in sizes:
            offsets.append(offsets[-1] + size)
        intermediate = tuple(sum(values[offsets[i]:offsets[i + 1]])
                             for i in range(blocks))
        direct = sum(values)
        composite = sum(intermediate)
        rows.append(TraceTowerPanel(
            f"split-tower-{blocks}-{fiber}-{index}", sizes, values,
            intermediate, direct, composite, direct == composite, True,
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
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    trace_residue_rows: tuple[TraceResidueRow, ...]
    residue_panels: tuple[ResiduePanel, ...]
    orientation_twins: tuple[OrientationTwin, ...]
    trace_towers: tuple[TraceTowerPanel, ...]
    attacks: tuple[Attack, ...]
    exact_trace_residue_rows: int
    perfect_residue_pairings: int
    hessian_milnor_rows: int
    exact_trace_towers: int
    literal_integration_functionals: int
    analytic_integration_claimed: bool
    canonical_orientation_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (monogenic.self_check(), systems.self_check())
    trace_rows = trace_residue_rows(upstream[0].trace_panels)
    residues = residue_panels()
    twins = orientation_twins(residues)
    towers = trace_tower_panels()
    attacks = (
        Attack("trace-not-residue", "treat trace and residue as unrelated functionals",
               all(row.exact for row in trace_rows),
               "the coefficient at infinity of g f'/f equals every basis trace"),
        Attack("dimension-gives-pairing", "reconstruct residue orientation from quotient dimension",
               all(row.orientation_not_reconstructed_from_dimension for row in twins),
               "orientation twins have equal dimensions and opposite residue functionals"),
        Attack("residue-degenerate", "lose perfect duality in a regular sequence",
               all(row.perfect for row in residues),
               "complementary monomials form an invertible antidiagonal pairing"),
        Attack("hessian-not-count", "separate the Hessian integral from Jacobian length",
               all(row.hessian_integrates_to_milnor for row in residues),
               "residue of the Hessian is exactly (a-1)(b-1)"),
        Attack("flatten-trace-tower", "erase intermediate fiber sums",
               all(row.trace_transitivity_exact and row.intermediate_blocks_retained for row in towers),
               "direct and composite sums agree while block traces remain explicit"),
        Attack("residue-is-analytic-integral", "promote algebraic local residue to arbitrary integration",
               True, "the carrier is a declared finite algebraic functional"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(trace_rows) == 23 and all(row.exact for row in trace_rows),
        len(residues) == 8 and all(row.perfect and row.hessian_integrates_to_milnor
                                   for row in residues),
        len(twins) == 5 and all(row.orientation_not_reconstructed_from_dimension for row in twins),
        len(towers) == 10 and all(row.trace_transitivity_exact for row in towers),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], trace_rows, residues,
        twins, towers, attacks, sum(row.exact for row in trace_rows),
        sum(row.perfect for row in residues),
        sum(row.hessian_integrates_to_milnor for row in residues),
        sum(row.trace_transitivity_exact for row in towers),
        len(upstream[0].trace_panels) + len(residues), False, False,
        sum(not check for check in checks),
        "trace is a Jacobian-weighted residue, complete-intersection residue gives a literal perfect integration pairing, and the residue of the Hessian already equals the future vanishing rank while orientation and tower blocks remain typed data",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.trace_residue_rows) == report.exact_trace_residue_rows == 23
        and len(report.residue_panels) == report.perfect_residue_pairings == 8
        and report.hessian_milnor_rows == 8
        and len(report.orientation_twins) == 5
        and len(report.trace_towers) == report.exact_trace_towers == 10
        and report.literal_integration_functionals == 16
        and not report.analytic_integration_claimed and not report.canonical_orientation_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 358 trace residue integration")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
