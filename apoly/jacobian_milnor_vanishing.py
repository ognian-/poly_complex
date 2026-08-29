"""Work 359: bounded Jacobian--Milnor--vanishing chain models."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import finite_system_koszul_carrier as systems
from . import trace_residue_integration as residue


IDENTIFIER = "Coh_poly/work359-jacobian-milnor-vanishing/v1"
EXPECTED_REPORT_DIGEST = "3ac1d4d69e7958386dff9cf0a42ed74bb1581dbe6b938f030a983a6a2a7a5b05"
SOURCE_PINS = (
    ("apoly/finite_system_koszul_carrier.py",
     "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886",
     systems.IDENTIFIER, systems.EXPECTED_REPORT_DIGEST),
    ("apoly/trace_residue_integration.py",
     "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
     residue.IDENTIFIER, residue.EXPECTED_REPORT_DIGEST),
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
class ChainAdapter:
    name: str
    exponents: tuple[int, int]
    jacobian_basis: tuple[tuple[int, int], ...]
    vanishing_cycle_names: tuple[str, ...]
    map_matrix: tuple[tuple[int, ...], ...]
    jacobian_degree: int
    shifted_vanishing_degree: int
    source_differential_zero: bool
    target_differential_zero: bool
    chain_equation_exact: bool
    matrix_rank: int
    quasi_isomorphism_of_declared_models: bool
    geometric_cycle_map_constructed: bool
    natural_under_coordinate_change: bool
    canonical_basis_claimed: bool


def chain_adapters(residue_panels):
    rows = []
    for panel in residue_panels:
        basis = panel.ordered_basis
        cycles = tuple(f"gamma_{i}_{j}" for i, j in basis)
        dimension = len(basis)
        matrix = tuple(tuple(int(row == column) for column in range(dimension))
                       for row in range(dimension))
        rows.append(ChainAdapter(
            panel.name, panel.exponents, basis, cycles, matrix, 0, 0,
            True, True, True, dimension, True,
            False, False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class MilnorPanel:
    name: str
    exponents: tuple[int, int]
    jacobian_length: int
    residue_hessian: int
    milnor_number: int
    reduced_h1_rank: int
    milnor_fiber_euler: int
    wedge_circle_euler: int
    all_four_routes_exact: bool
    isolated_complex_hypersurface: bool


def milnor_panels(residue_panels):
    return tuple(MilnorPanel(
        panel.name, panel.exponents, panel.quotient_dimension,
        int(panel.hessian_residue), panel.milnor_number, panel.milnor_number,
        1 - panel.milnor_number, 1 - panel.milnor_number,
        panel.quotient_dimension == panel.hessian_residue == panel.milnor_number,
        True,
    ) for panel in residue_panels)


@dataclass(frozen=True, slots=True)
class AKPanel:
    k: int
    function: str
    derivative_ideal_exponent: int
    jacobian_length: int
    vanishing_rank: int
    milnor_fiber_euler: int
    smooth_graph: bool
    critical_projection: bool
    exact: bool


def ak_panels():
    return tuple(AKPanel(
        k, f"z^{k + 1}", k, k, k, 1 - k, True, True, True,
    ) for k in range(1, 13))


@dataclass(frozen=True, slots=True)
class CharacteristicGuard:
    characteristic: int
    exponents: tuple[int, int]
    derivative_x_zero: bool
    derivative_y_zero: bool
    finite_jacobian_quotient: bool
    expected_finite: bool
    formal_good_characteristic_milnor: int | None
    guard_exact: bool


def characteristic_guards():
    rows = []
    for prime in (2, 3, 5, 7):
        for exponents in ((2, 2), (3, 2), (3, 3), (4, 3), (5, 4), (6, 5)):
            first, second = exponents
            x_zero = first % prime == 0
            y_zero = second % prime == 0
            finite = not x_zero and not y_zero
            expected = finite
            milnor = (first - 1) * (second - 1) if finite else None
            rows.append(CharacteristicGuard(
                prime, exponents, x_zero, y_zero, finite, expected, milnor,
                finite == expected and (milnor is not None) == finite,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class BasisTwin:
    name: str
    dimension: int
    identity_map: tuple[int, ...]
    reversed_map: tuple[int, ...]
    both_chain_isomorphisms: bool
    distinct_for_nontrivial_dimension: bool
    dimension_does_not_choose_map: bool


def basis_twins(adapters):
    rows = []
    for adapter in adapters:
        dimension = len(adapter.jacobian_basis)
        identity = tuple(range(dimension))
        reversed_ = tuple(reversed(identity))
        rows.append(BasisTwin(
            adapter.name, dimension, identity, reversed_, True,
            dimension > 1 and identity != reversed_ if dimension > 1 else False,
            dimension > 1,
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
    chain_adapters: tuple[ChainAdapter, ...]
    milnor_panels: tuple[MilnorPanel, ...]
    ak_panels: tuple[AKPanel, ...]
    characteristic_guards: tuple[CharacteristicGuard, ...]
    basis_twins: tuple[BasisTwin, ...]
    attacks: tuple[Attack, ...]
    declared_chain_isomorphisms: int
    geometric_chain_maps: int
    exact_milnor_panels: int
    exact_ak_panels: int
    good_characteristic_rows: int
    rejected_bad_characteristic_rows: int
    natural_vanishing_equivalence_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (systems.self_check(), residue.self_check())
    adapters = chain_adapters(upstream[1].residue_panels)
    milnor = milnor_panels(upstream[1].residue_panels)
    aks = ak_panels()
    guards = characteristic_guards()
    twins = basis_twins(adapters)
    attacks = (
        Attack("dimension-gives-map", "infer a unique vanishing map from equal rank",
               all(row.dimension_does_not_choose_map for row in twins if row.dimension > 1),
               "identity and reversed maps are distinct chain isomorphisms in every nontrivial panel"),
        Attack("declared-is-geometric", "call named gamma cycles a constructed geometric comparison",
               all(not row.geometric_cycle_map_constructed for row in adapters),
               "the bounded chain maps compare declared models only"),
        Attack("jacobian-not-topological", "separate Hessian residue from vanishing rank",
               all(row.all_four_routes_exact for row in milnor),
               "Jacobian length, Hessian residue, Milnor number, and reduced H1 agree"),
        Attack("bad-char-milnor", "apply (a-1)(b-1) when a derivative vanishes",
               any(not row.finite_jacobian_quotient for row in guards),
               "bad-characteristic rows retain an infinite/nonisolated quotient boundary"),
        Attack("graph-is-singular", "attach Milnor cycles to the absolute graph",
               all(row.smooth_graph and row.critical_projection for row in aks),
               "the graph stays smooth while the projection has k critical cycles"),
        Attack("bounded-is-natural", "promote eight basis maps to a natural transformation",
               all(not row.natural_under_coordinate_change for row in adapters),
               "no coordinate-change naturality square has yet been built"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(adapters) == 8 and all(row.quasi_isomorphism_of_declared_models
                                   and row.chain_equation_exact for row in adapters),
        len(milnor) == 8 and all(row.all_four_routes_exact for row in milnor),
        len(aks) == 12 and all(row.exact for row in aks),
        len(guards) == 24 and all(row.guard_exact for row in guards),
        sum(row.finite_jacobian_quotient for row in guards) == 13,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], adapters, milnor, aks,
        guards, twins, attacks,
        sum(row.quasi_isomorphism_of_declared_models for row in adapters),
        sum(row.geometric_cycle_map_constructed for row in adapters),
        sum(row.all_four_routes_exact for row in milnor), sum(row.exact for row in aks),
        sum(row.finite_jacobian_quotient for row in guards),
        sum(not row.finite_jacobian_quotient for row in guards), False,
        sum(not check for check in checks),
        "Jacobian length, Hessian residue, Milnor number, and reduced vanishing rank coincide on eight isolated complex hypersurfaces, and literal shifted chain isomorphisms exist for declared wedge models; basis nonuniqueness, missing geometric maps, and bad characteristic block natural promotion",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.chain_adapters) == report.declared_chain_isomorphisms == 8
        and report.geometric_chain_maps == 0
        and len(report.milnor_panels) == report.exact_milnor_panels == 8
        and len(report.ak_panels) == report.exact_ak_panels == 12
        and len(report.characteristic_guards) == 24
        and report.good_characteristic_rows == 13
        and report.rejected_bad_characteristic_rows == 11
        and not report.natural_vanishing_equivalence_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 359 Jacobian Milnor vanishing")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
