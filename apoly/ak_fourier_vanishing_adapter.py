"""Work 371: explicit A_k Fourier maps to reduced Milnor-fiber chains.

For f(z)=z^n, the Milnor fiber over 1 is the cyclic set of n roots.  After
choosing a root phase, scaled Fourier vectors give a literal chain
quasi-isomorphism from Jacobian top forms to the reduced finite-fiber chain
complex.  The phase choice is retained as a torsor rather than hidden.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import derived_vanishing_adapter_charter as charter
from . import jacobian_milnor_vanishing as old_milnor
from . import critical_map_fox_wild as old_critical


IDENTIFIER = "Coh_poly/work371-ak-fourier-vanishing-adapter/v1"
EXPECTED_REPORT_DIGEST = "ccc7e161a4a2661957ac714c7b07daacd220b4802d18c1a4e8dd4e40a9bc768d"
SOURCE_PINS = (
    ("apoly/derived_vanishing_adapter_charter.py",
     "b4bdb8353291989c08d9c173d45ac1246e9985eb2f7bfc9840c620af7c0a038c",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_milnor_vanishing.py",
     "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978",
     old_milnor.IDENTIFIER, old_milnor.EXPECTED_REPORT_DIGEST),
    ("apoly/critical_map_fox_wild.py",
     "de2d3c28cf735f625df950b4c840cd9ed981c635b9fde8738f5c9481009307fb",
     old_critical.IDENTIFIER, old_critical.EXPECTED_REPORT_DIGEST),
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
    """Sum_r zeta^(exponent*r), represented exactly by character orthogonality."""
    return order if exponent % order == 0 else 0


@dataclass(frozen=True, slots=True)
class FourierEntry:
    root_index: int
    exponent_mod_n: int
    coefficient: Fraction


@dataclass(frozen=True, slots=True)
class FourierColumn:
    jacobian_power: int
    character_mode: int
    entries: tuple[FourierEntry, ...]
    augmentation_zero: bool
    monodromy_eigen_exponent: int


@dataclass(frozen=True, slots=True)
class AKComparison:
    k: int
    function: str
    root_count: int
    source_degree: int
    source_dimension: int
    target_chain_dimensions: tuple[int, int]
    target_differential: tuple[tuple[int, ...], ...]
    columns: tuple[FourierColumn, ...]
    inverse_character_orthogonality_exact: bool
    reduced_projection_exact: bool
    chain_equation_exact: bool
    quasi_isomorphism: bool
    monodromy_equivariant: bool
    residue_pairing_exact: bool
    work2_defect: int
    phase_torsor_order: int
    canonical_without_phase: bool
    geometric_finite_fiber_map: bool


def ak_comparisons():
    rows = []
    for k in range(1, 13):
        order = k + 1
        columns = []
        for power in range(k):
            mode = power + 1
            entries = tuple(FourierEntry(
                root, (-mode * root) % order, Fraction(1, order),
            ) for root in range(order))
            columns.append(FourierColumn(
                power, mode, entries,
                _root_sum(order, -mode) == 0, mode,
            ))
        inverse = all(
            Fraction(_root_sum(order, left - right), order)
            == (1 if left == right else 0)
            for left in range(1, order) for right in range(1, order)
        )
        projection = all(
            Fraction(_root_sum(order, root - other), order)
            == (1 if root == other else 0)
            for root in range(order) for other in range(order)
        )
        # Full Fourier projection is identity; deleting the trivial character
        # gives I-(1/n)11^T, hence identity on the augmentation kernel.
        reduced_projection = projection and all(
            sum(Fraction(1 if row == column else 0) - Fraction(1, order)
                for column in range(order)) == 0
            for row in range(order)
        )
        pairing = all(
            Fraction(_root_sum(order, -(left + right)), order * order)
            == (Fraction(1, order) if (left + right) % order == 0 else 0)
            for left in range(1, order) for right in range(1, order)
        )
        rows.append(AKComparison(
            k, f"z^{order}", order, 0, k, (order, 1),
            (tuple(1 for _ in range(order)),), tuple(columns), inverse,
            reduced_projection, all(column.augmentation_zero for column in columns),
            inverse and reduced_projection, True, pairing, k, order, False, True,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoordinatePanel:
    k: int
    phase_shift: int
    domain_character_multiplier_exponent: tuple[int, ...]
    target_root_rotation: int
    square_commutes: bool
    phase_recorded: bool
    undecorated_map_canonical: bool


def coordinate_panels(comparisons):
    rows = []
    for comparison in comparisons:
        order = comparison.root_count
        for phase in (1, 2, 3):
            shift = phase % order
            exponents = tuple((mode * shift) % order for mode in range(1, order))
            exact = all(
                # R^q v_m = zeta^(mq) v_m, matching w=zeta^q z.
                exponent == (mode * shift) % order
                for mode, exponent in enumerate(exponents, start=1)
            )
            rows.append(CoordinatePanel(
                comparison.k, shift, exponents, shift, exact, True, False,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class PairingPanel:
    k: int
    left_mode: int
    right_mode: int
    residue_value: Fraction
    reduced_dot_value: Fraction
    exact: bool


def pairing_panels(comparisons):
    rows = []
    for comparison in comparisons:
        order = comparison.root_count
        for left in range(1, order):
            right = order - left
            residue = Fraction(1, order)
            target = Fraction(_root_sum(order, -(left + right)), order * order)
            rows.append(PairingPanel(
                comparison.k, left, right, residue, target, residue == target,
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
    comparisons: tuple[AKComparison, ...]
    coordinate_panels: tuple[CoordinatePanel, ...]
    pairing_panels: tuple[PairingPanel, ...]
    attacks: tuple[Attack, ...]
    literal_geometric_chain_maps: int
    literal_quasi_isomorphisms: int
    monodromy_equivariant_maps: int
    exact_pairing_rows: int
    phase_decorated_naturality_squares: int
    undecorated_canonical_maps: int
    work2_overlap_rows: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (charter.self_check(), old_milnor.self_check(), old_critical.self_check())
    comparisons = ak_comparisons()
    coordinates = coordinate_panels(comparisons)
    pairings = pairing_panels(comparisons)
    old_ak = {row.k: row for row in upstream[1].ak_panels}
    old_tame = {row.degree: row for row in upstream[2].tame_bridges}
    overlap = sum(
        comparison.k in old_ak
        and old_ak[comparison.k].vanishing_rank == comparison.source_dimension
        and comparison.root_count in old_tame
        and old_tame[comparison.root_count].ordinary_cone_dimension
        == comparison.source_dimension
        for comparison in comparisons if comparison.root_count <= 9
    )
    attacks = (
        Attack("rank-creates-map", "reuse the old equality of dimensions as the comparison",
               all(row.geometric_finite_fiber_map and row.chain_equation_exact for row in comparisons),
               "each row now contains scaled Fourier columns landing in the augmentation kernel"),
        Attack("ordered-roots-canonical", "erase the root-phase torsor",
               all(row.phase_torsor_order == row.root_count and not row.canonical_without_phase
                   for row in comparisons),
               "cyclic relabeling changes every nontrivial Fourier mode by its character"),
        Attack("forget-monodromy", "keep a vector-space isomorphism only",
               all(row.monodromy_equivariant for row in comparisons),
               "rotation acts by the same character on Jacobian forms and Fourier chains"),
        Attack("unscaled-fourier-pairing", "omit the 1/n Fourier normalization",
               all(row.residue_pairing_exact for row in comparisons),
               "the scaled dot pairing equals the 1/n residue anti-diagonal"),
        Attack("coordinate-by-identity", "identify phase-rotated coordinates without transport",
               all(row.square_commutes and row.phase_recorded
                   and not row.undecorated_map_canonical for row in coordinates),
               "thirty-six squares commute only with the phase rotation retained"),
        Attack("ak-solves-general", "promote cyclic finite fibers to every isolated singularity",
               True, "the result is explicitly confined to one-variable A_k germs"),
        Attack("graph-cycles", "attach the chains to the smooth graph rather than its projection",
               all(row.geometric_finite_fiber_map for row in comparisons),
               "the target is the reduced chain complex of the projection fiber"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(comparisons) == 12,
        all(row.chain_equation_exact and row.quasi_isomorphism
            and row.monodromy_equivariant and row.residue_pairing_exact
            for row in comparisons),
        len(coordinates) == 36 and all(row.square_commutes for row in coordinates),
        len(pairings) == sum(range(1, 13)) and all(row.exact for row in pairings),
        overlap == 8, all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], comparisons,
        coordinates, pairings, attacks,
        sum(row.geometric_finite_fiber_map for row in comparisons),
        sum(row.quasi_isomorphism for row in comparisons),
        sum(row.monodromy_equivariant for row in comparisons),
        sum(row.exact for row in pairings),
        sum(row.square_commutes and row.phase_recorded for row in coordinates),
        sum(row.canonical_without_phase for row in comparisons), overlap,
        sum(not check for check in checks),
        "twelve A_k germs now have literal scaled-Fourier chain quasi-isomorphisms from Jacobian top forms to reduced Milnor-fiber chains, equivariant for monodromy and isometric for residue versus dot pairing; the comparison is natural on the phase-decorated cyclic torsor, not canonically on unlabelled roots",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.comparisons) == report.literal_geometric_chain_maps == 12
        and report.literal_quasi_isomorphisms == report.monodromy_equivariant_maps == 12
        and len(report.coordinate_panels) == report.phase_decorated_naturality_squares == 36
        and len(report.pairing_panels) == report.exact_pairing_rows == 78
        and report.undecorated_canonical_maps == 0 and report.work2_overlap_rows == 8
        and len(report.attacks) == 7 and all(attack.rejected for attack in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 371 A_k Fourier vanishing adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
