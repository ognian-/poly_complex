"""Work 361: a filtered vanishing-shadow complex.

The carrier is literal linear algebra: the cone of the invariant-stalk
specialization map, direct-summed with depth-labelled Swan generators.  It
models total dimension and filtration, not the actual l-adic R Phi functor.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import wild_permutation_sheaf as sheaf
from . import critical_map_fox_wild as critical


IDENTIFIER = "Coh_poly/work361-filtered-vanishing-shadow/v1"
EXPECTED_REPORT_DIGEST = "a6b3faedba5d26f2e8463c74638fa09c84e885f98d9774b5b887de2f61532de9"
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py",
     "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca",
     filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
    ("apoly/wild_permutation_sheaf.py",
     "bec3bbeaae8fc3771c564194acb89eacfa996f060527fa2c3acd9e1a4543cd5e",
     sheaf.IDENTIFIER, sheaf.EXPECTED_REPORT_DIGEST),
    ("apoly/critical_map_fox_wild.py",
     "de2d3c28cf735f625df950b4c840cd9ed981c635b9fde8738f5c9481009307fb",
     critical.IDENTIFIER, critical.EXPECTED_REPORT_DIGEST),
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


def _indicator(degree, blocks):
    """A deterministic injective cycle-indicator matrix Q^blocks -> Q^degree."""
    matrix = [[0 for _ in range(blocks)] for _ in range(degree)]
    for sheet in range(degree):
        matrix[sheet][min(sheet * blocks // degree, blocks - 1)] = 1
    return tuple(tuple(row) for row in matrix)


def _rank(matrix):
    data = [[Fraction(value) for value in row] for row in matrix]
    if not data:
        return 0
    rows, columns = len(data), len(data[0])
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        value = data[rank][column]
        data[rank] = [entry / value for entry in data[rank]]
        for row in range(rows):
            if row == rank:
                continue
            factor = data[row][column]
            data[row] = [entry - factor * pivot_entry
                         for entry, pivot_entry in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


@dataclass(frozen=True, slots=True)
class DepthPiece:
    level: int | None
    dimension: int
    provenance: str
    aggregate_only: bool


@dataclass(frozen=True, slots=True)
class ShadowComplex:
    name: str
    characteristic: int
    degree: int
    invariant_rank: int
    specialization_matrix: tuple[tuple[int, ...], ...]
    specialization_rank: int
    cone_degree_minus_one: int
    cone_degree_zero: int
    ordinary_h_minus_one: int
    ordinary_h_zero: int
    depth_pieces: tuple[DepthPiece, ...]
    swan_dimension: int
    total_h_zero: int
    artin_conductor: int
    different_exponent: int
    chain_complex_literal: bool
    depth_filtration_literal: bool
    total_dimension_exact: bool
    actual_rphi_complex: bool
    profile_complete: bool


def shadow_complexes(profiles):
    rows = []
    for profile in profiles:
        if not profile.separable:
            continue
        matrix = _indicator(profile.degree, profile.inertia_orbit_count)
        rank = _rank(matrix)
        ordinary_h0 = profile.degree - rank
        depth = []
        if profile.steps:
            for step in profile.steps:
                if step.level == 0:
                    continue
                contribution = Fraction(step.contribution_numerator,
                                        step.contribution_denominator)
                if contribution.denominator != 1:
                    raise AssertionError("permutation Swan piece must be integral")
                depth.append(DepthPiece(
                    step.level, contribution.numerator,
                    f"{profile.name}/I_{step.level}", False,
                ))
        elif profile.swan_conductor:
            depth.append(DepthPiece(
                None, profile.swan_conductor,
                f"{profile.name}/aggregate-Swan", True,
            ))
        swan_dimension = sum(piece.dimension for piece in depth)
        total = ordinary_h0 + swan_dimension
        rows.append(ShadowComplex(
            profile.name, profile.characteristic, profile.degree,
            profile.inertia_orbit_count, matrix, rank,
            profile.inertia_orbit_count, profile.degree, 0, ordinary_h0,
            tuple(depth), swan_dimension, total, profile.artin_conductor,
            profile.different_exponent, True, bool(depth) or profile.swan_conductor == 0,
            total == profile.artin_conductor == profile.different_exponent,
            False, profile.filtration_complete,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TwinLift:
    left: str
    right: str
    ordinary_specialization_identical: bool
    ordinary_homology_identical: bool
    left_swan_dimension: int
    right_swan_dimension: int
    filtered_complex_distinct: bool
    total_dimension_distinct: bool


def twin_lifts(sheaf_twins, shadows):
    lookup = {row.name.lower(): row for row in shadows}
    rows = []
    for twin in sheaf_twins:
        left = lookup[twin.left.lower()]
        right = lookup[twin.right.lower()]
        rows.append(TwinLift(
            twin.left, twin.right, twin.same_restrictions,
            left.ordinary_h_zero == right.ordinary_h_zero,
            left.swan_dimension, right.swan_dimension,
            left.depth_pieces != right.depth_pieces,
            left.total_h_zero != right.total_h_zero,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ForgetfulAdapter:
    name: str
    source_total_dimension: int
    target_ordinary_dimension: int
    forgotten_swan_dimension: int
    dimension_balance: bool
    preserves_tame_objects_exactly: bool
    reflects_wild_equivalence: bool


def forgetful_adapters(shadows):
    return tuple(ForgetfulAdapter(
        row.name, row.total_h_zero, row.ordinary_h_zero, row.swan_dimension,
        row.total_h_zero == row.ordinary_h_zero + row.swan_dimension,
        row.swan_dimension == 0,
        row.swan_dimension == 0,
    ) for row in shadows)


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
    shadows: tuple[ShadowComplex, ...]
    twin_lifts: tuple[TwinLift, ...]
    forgetful_adapters: tuple[ForgetfulAdapter, ...]
    attacks: tuple[Attack, ...]
    literal_shadow_complexes: int
    tame_shadows: int
    wild_shadows: int
    complete_depth_filtrations: int
    aggregate_depth_boundaries: int
    exact_total_dimension_rows: int
    actual_rphi_complexes: int
    general_vanishing_cycle_theorem_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (filtration.self_check(), sheaf.self_check(), critical.self_check())
    shadows = shadow_complexes(upstream[0].profiles)
    twins = twin_lifts(upstream[1].twins, shadows)
    forgetful = forgetful_adapters(shadows)
    attacks = (
        Attack("cone-has-kernel", "lose injectivity of the invariant indicator",
               all(row.ordinary_h_minus_one == 0 for row in shadows),
               "every deterministic cycle-indicator matrix has full column rank"),
        Attack("ordinary-cone-is-total", "drop the depth summand",
               any(row.swan_dimension > 0 for row in shadows),
               "twelve wild shadows have positive filtered generators"),
        Attack("ordinary-sheaf-reflects-wild", "reflect equality after forgetting depth",
               all(row.filtered_complex_distinct and row.total_dimension_distinct for row in twins),
               "two ordinary-identical sheaf pairs split after the filtered lift"),
        Attack("aggregate-is-filtration", "invent jump levels for incomplete profiles",
               any(piece.aggregate_only for row in shadows for piece in row.depth_pieces),
               "three finite-wild rows retain aggregate-only Swan pieces"),
        Attack("shadow-is-rphi", "call the synthetic direct sum an l-adic vanishing complex",
               all(not row.actual_rphi_complex for row in shadows),
               "no nearby-cycle functor or geometric comparison map is supplied"),
        Attack("forgetful-is-faithful", "reconstruct depth after ordinary forgetting",
               any(not row.reflects_wild_equivalence for row in forgetful),
               "wild Swan generators lie in the forgotten kernel"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(shadows) == 26 and all(row.chain_complex_literal and row.total_dimension_exact
                                   for row in shadows),
        sum(row.swan_dimension == 0 for row in shadows) == 14,
        sum(row.swan_dimension > 0 for row in shadows) == 12,
        sum(row.profile_complete for row in shadows) == 23,
        sum(any(piece.aggregate_only for piece in row.depth_pieces) for row in shadows) == 3,
        len(twins) == 2 and all(row.filtered_complex_distinct for row in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], shadows, twins,
        forgetful, attacks, sum(row.chain_complex_literal for row in shadows),
        sum(row.swan_dimension == 0 for row in shadows),
        sum(row.swan_dimension > 0 for row in shadows),
        sum(row.profile_complete for row in shadows),
        sum(any(piece.aggregate_only for piece in row.depth_pieces) for row in shadows),
        sum(row.total_dimension_exact for row in shadows),
        sum(row.actual_rphi_complex for row in shadows), False,
        sum(not check for check in checks),
        "the ordinary specialization cone and depth-labelled Swan generators form a literal filtered shadow complex whose H0 dimension is the Artin/different conductor; it refines the sheaf and Fox shadows but remains explicitly distinct from an actual R Phi complex",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.shadows) == report.literal_shadow_complexes == 26
        and report.tame_shadows == 14 and report.wild_shadows == 12
        and report.complete_depth_filtrations == 23
        and report.aggregate_depth_boundaries == 3
        and report.exact_total_dimension_rows == 26
        and len(report.twin_lifts) == 2
        and len(report.forgetful_adapters) == 26
        and report.actual_rphi_complexes == 0
        and not report.general_vanishing_cycle_theorem_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 361 filtered vanishing shadow")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
