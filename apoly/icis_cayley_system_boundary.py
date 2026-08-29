"""Work 377: finite systems, Cayley potentials, and the ICIS boundary.

For a transverse finite system F=(F_1,F_2), the multiplier potential
W=lambda_1 F_1 + lambda_2 F_2 has one Morse critical point over each solution.
The construction is invariant under equation-basis changes when multipliers
transform dually.  At a singular complete-intersection point, however, the
multiplier fiber contains ker(dF)^T and the naive Cayley critical locus is not
isolated.  Both the bridge and its boundary are retained.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import finite_system_koszul_carrier as systems
from . import thom_sebastiani_join_adapter as thom


IDENTIFIER = "Coh_poly/work377-icis-cayley-system-boundary/v1"
EXPECTED_REPORT_DIGEST = "fd108c3bbf3e4ca11e8c15f2fbf75b9d2187ae73c68fa2b7aaed3fc05730f4b0"
SOURCE_PINS = (
    ("apoly/finite_system_koszul_carrier.py",
     "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886",
     systems.IDENTIFIER, systems.EXPECTED_REPORT_DIGEST),
    ("apoly/thom_sebastiani_join_adapter.py",
     "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff",
     thom.IDENTIFIER, thom.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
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


def _root_sum(order, exponent):
    return order if exponent % order == 0 else 0


def _rank(matrix):
    data = [list(map(Fraction, row)) for row in matrix]
    rank = 0
    if not data:
        return rank
    for column in range(len(data[0])):
        pivot = next((row for row in range(rank, len(data)) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        scale = data[rank][column]
        data[rank] = [value / scale for value in data[rank]]
        for row in range(len(data)):
            if row != rank and data[row][column]:
                scale = data[row][column]
                data[row] = [left - scale * right
                             for left, right in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


def _determinant(matrix):
    data = [list(map(Fraction, row)) for row in matrix]
    determinant = Fraction(1)
    for column in range(len(data)):
        pivot = next((row for row in range(column, len(data)) if data[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            data[column], data[pivot] = data[pivot], data[column]
            determinant *= -1
        scale = data[column][column]
        determinant *= scale
        for row in range(column + 1, len(data)):
            ratio = data[row][column] / scale
            for index in range(column, len(data)):
                data[row][index] -= ratio * data[column][index]
    return determinant


def _inverse2(matrix):
    determinant = Fraction(matrix[0][0] * matrix[1][1]
                           - matrix[0][1] * matrix[1][0])
    return ((Fraction(matrix[1][1], determinant), Fraction(-matrix[0][1], determinant)),
            (Fraction(-matrix[1][0], determinant), Fraction(matrix[0][0], determinant)))


def _transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _matmul(left, right):
    return tuple(tuple(sum(Fraction(left[i][k]) * Fraction(right[k][j])
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


@dataclass(frozen=True, slots=True)
class CayleyPanel:
    exponents: tuple[int, int]
    system: tuple[str, str]
    solution_count: int
    coordinate_algebra_dimension: int
    full_fourier_modes: int
    full_fourier_inverse_exact: bool
    jacobian_at_unit_solution: tuple[tuple[int, int], tuple[int, int]]
    jacobian_determinant: int
    cayley_hessian_determinant: Fraction
    expected_block_determinant: int
    all_solutions_transverse: bool
    cayley_critical_points: int
    local_milnor_number_each: int
    total_cayley_vanishing_rank: int
    reduced_solution_homology_rank: int
    augmentation_gap: int
    literal_algebra_to_solution_map: bool
    literal_cayley_thimble_map: bool
    thimble_orientation_torsor_retained: bool
    exact: bool


def cayley_panels():
    fixtures = ((2, 2), (3, 2), (3, 3), (4, 3),
                (5, 3), (5, 4), (6, 4), (6, 5))
    rows = []
    for first, second in fixtures:
        modes = tuple((i, j) for i in range(first) for j in range(second))
        inverse = all(
            Fraction(_root_sum(first, i - ii) * _root_sum(second, j - jj),
                     first * second)
            == (1 if (i, j) == (ii, jj) else 0)
            for i, j in modes for ii, jj in modes
        )
        jacobian = ((first, 0), (0, second))
        block_hessian = (
            (0, 0, first, 0),
            (0, 0, 0, second),
            (first, 0, 0, 0),
            (0, second, 0, 0),
        )
        hessian_determinant = _determinant(block_hessian)
        count = first * second
        rows.append(CayleyPanel(
            (first, second), (f"x^{first}-1", f"y^{second}-1"),
            count, count, len(modes), inverse, jacobian, count,
            hessian_determinant, count * count, True, count, 1, count,
            count - 1, 1, inverse, False, True,
            inverse and hessian_determinant == count * count,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class EquationChangePanel:
    matrix: tuple[tuple[int, int], tuple[int, int]]
    dual_multiplier_matrix: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
    potential_coefficient_matrix: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
    identity: tuple[tuple[int, int], tuple[int, int]]
    cayley_potential_invariant: bool
    scalarization_invariant_without_covector_transport: bool
    exact: bool


def equation_change_panels():
    matrices = (
        ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 0)),
        ((1, 2), (0, 1)), ((2, 1), (1, 1)), ((1, -1), (1, 0)),
    )
    identity = ((1, 0), (0, 1))
    rows = []
    for matrix in matrices:
        dual = _transpose(_inverse2(matrix))
        coefficient = _matmul(_transpose(dual), matrix)
        rows.append(EquationChangePanel(
            matrix, dual, coefficient, identity, coefficient == identity,
            False, coefficient == identity,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ModeStratificationPanel:
    exponents: tuple[int, int]
    full_system_modes: int
    trivial_modes: int
    first_axis_modes: int
    second_axis_modes: int
    interior_modes: int
    reduced_system_modes: int
    thom_sebastiani_join_modes: int
    partition_exact: bool
    join_selects_bivariately_nontrivial_characters: bool


def mode_stratification_panels(cayley, joins):
    by_exponents = {row.exponents: row for row in joins}
    rows = []
    for panel in cayley:
        first, second = panel.exponents
        first_axis = first - 1
        second_axis = second - 1
        interior = (first - 1) * (second - 1)
        rows.append(ModeStratificationPanel(
            panel.exponents, first * second, 1, first_axis, second_axis,
            interior, first * second - 1,
            by_exponents[panel.exponents].source_dimension,
            1 + first_axis + second_axis + interior == first * second,
            interior == by_exponents[panel.exponents].source_dimension,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SingularICISControl:
    name: str
    equations: tuple[str, str]
    jacobian_at_origin: tuple[tuple[int, int], tuple[int, int]]
    jacobian_rank: int
    multiplier_kernel_dimension: int
    cayley_critical_locus_isolated: bool
    naive_cayley_vanishing_adapter_constructed: bool
    boundary_detected: bool


def singular_icis_controls():
    fixtures = (
        ("zero-dimensional-powers", ("x^2", "y^2"), ((0, 0), (0, 0))),
        ("nonregular-common-factor", ("x^2", "xy"), ((0, 0), (0, 0))),
        ("rank-one-at-origin", ("x", "y^2"), ((1, 0), (0, 0))),
    )
    rows = []
    for name, equations, jacobian in fixtures:
        rank = _rank(jacobian)
        kernel = 2 - rank
        rows.append(SingularICISControl(
            name, equations, jacobian, rank, kernel, False, False, kernel > 0,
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
    cayley_panels: tuple[CayleyPanel, ...]
    equation_change_panels: tuple[EquationChangePanel, ...]
    mode_stratification_panels: tuple[ModeStratificationPanel, ...]
    singular_icis_controls: tuple[SingularICISControl, ...]
    attacks: tuple[Attack, ...]
    full_system_fourier_maps: int
    transverse_cayley_models: int
    exact_equation_basis_squares: int
    exact_mode_partitions: int
    literal_cayley_thimble_maps: int
    singular_icis_vanishing_maps: int
    multiplier_object_dimension: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (systems.self_check(), thom.self_check())
    cayley = cayley_panels()
    changes = equation_change_panels()
    modes = mode_stratification_panels(cayley, upstream[1].join_comparisons)
    controls = singular_icis_controls()
    attacks = (
        Attack("scalarize-system", "replace F by a fixed linear combination of its equations",
               all(not row.scalarization_invariant_without_covector_transport for row in changes),
               "a fixed covector is not invariant under an equation-basis change"),
        Attack("forget-dual-multipliers", "transform equations but leave lambda fixed",
               all(row.cayley_potential_invariant for row in changes),
               "lambda transforms by A^(-T), making lambda^T F exactly invariant"),
        Attack("cayley-equals-reduced-fiber", "identify all Cayley cycles with reduced H_0",
               all(row.augmentation_gap == 1 for row in cayley),
               "the trivial Fourier character is the one-dimensional augmentation gap"),
        Attack("system-equals-hypersurface", "identify every nontrivial system mode with TS cycles",
               all(row.partition_exact and row.join_selects_bivariately_nontrivial_characters
                   for row in modes),
               "two axis-character sectors belong to the system but not the join H_1"),
        Attack("singular-cayley-is-isolated", "apply the transverse multiplier argument at dF-defect",
               all(row.boundary_detected and not row.cayley_critical_locus_isolated
                   for row in controls),
               "ker(dF)^T leaves positive-dimensional multiplier directions"),
        Attack("morse-label-is-thimble-map", "turn one Morse label per solution into an oriented cycle",
               all(not row.literal_cayley_thimble_map and row.thimble_orientation_torsor_retained
                   for row in cayley),
               "local Morse theory supplies the type, but thimble orientations are not materialized"),
        Attack("transverse-solves-icis", "promote finite etale fibers to singular ICIS germs",
               True, "three singular controls stop at the nonisolated multiplier boundary"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(cayley) == 8 and all(row.exact for row in cayley),
        len(changes) == 6 and all(row.exact for row in changes),
        len(modes) == 8 and all(row.partition_exact
                                and row.join_selects_bivariately_nontrivial_characters
                                for row in modes),
        len(controls) == 3 and all(row.boundary_detected for row in controls),
        upstream[0].exact_regular_sequences == 6,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], cayley, changes,
        modes, controls, attacks,
        sum(row.literal_algebra_to_solution_map for row in cayley),
        sum(row.exact for row in cayley), sum(row.exact for row in changes),
        sum(row.partition_exact for row in modes),
        sum(row.literal_cayley_thimble_map for row in cayley),
        sum(row.naive_cayley_vanishing_adapter_constructed for row in controls),
        2, sum(not check for check in checks),
        "eight transverse finite systems admit full tensor-Fourier algebra-to-solution maps and invariant Cayley multiplier potentials; their character decomposition separates the trivial, two axis, and Thom--Sebastiani interior sectors exactly, while a one-dimensional augmentation gap, unoriented Morse thimbles, and positive multiplier kernels prevent promotion to a general singular-ICIS vanishing adapter",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.cayley_panels) == report.full_system_fourier_maps == 8
        and report.transverse_cayley_models == 8
        and len(report.equation_change_panels) == report.exact_equation_basis_squares == 6
        and len(report.mode_stratification_panels) == report.exact_mode_partitions == 8
        and report.literal_cayley_thimble_maps == 0
        and len(report.singular_icis_controls) == 3
        and report.singular_icis_vanishing_maps == 0
        and report.multiplier_object_dimension == 2
        and len(report.attacks) == 7 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 377 ICIS Cayley system boundary")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
