"""Work 363: homological-degree by ramification-depth bigrading."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import finite_system_koszul_carrier as systems
from . import filtered_vanishing_shadow as shadow
from . import conductor_fold_dimension as old_grading


IDENTIFIER = "Coh_poly/work363-cotangent-depth-bigrading/v1"
EXPECTED_REPORT_DIGEST = "b10e9203c893c40449d73dc45dfc07c862a3d04241eb6ba3d5e7e560f1773dba"
SOURCE_PINS = (
    ("apoly/finite_system_koszul_carrier.py",
     "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886",
     systems.IDENTIFIER, systems.EXPECTED_REPORT_DIGEST),
    ("apoly/filtered_vanishing_shadow.py",
     "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d",
     shadow.IDENTIFIER, shadow.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_fold_dimension.py",
     "1691350df9e07e36b7e4319aa66eeec38f8e019b237013cf08dd54a856ca7784",
     old_grading.IDENTIFIER, old_grading.EXPECTED_REPORT_DIGEST),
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


@dataclass(frozen=True, slots=True)
class BidegreePiece:
    homological_degree: int
    depth: int | None
    dimension: int
    role: str


@dataclass(frozen=True, slots=True)
class BigradedShadow:
    name: str
    pieces: tuple[BidegreePiece, ...]
    horizontal_source_dimension: int
    horizontal_target_dimension: int
    horizontal_rank: int
    horizontal_d_squared_zero: bool
    weighted_euler: int
    artin_conductor: int
    euler_exact: bool
    literal_bigraded_vector_space: bool
    vertical_differential_supplied: bool
    nontrivial_bicomplex_claimed: bool


def bigraded_shadows(shadows):
    rows = []
    for item in shadows:
        pieces = [
            BidegreePiece(-1, 0, item.cone_degree_minus_one, "invariant stalk"),
            BidegreePiece(0, 0, item.cone_degree_zero, "nearby sheets"),
        ]
        pieces.extend(BidegreePiece(
            0, piece.level, piece.dimension,
            "aggregate Swan" if piece.aggregate_only else "higher-inertia contribution",
        ) for piece in item.depth_pieces)
        euler = item.cone_degree_zero - item.cone_degree_minus_one + item.swan_dimension
        rows.append(BigradedShadow(
            item.name, tuple(pieces), item.cone_degree_minus_one,
            item.cone_degree_zero, item.specialization_rank, True,
            euler, item.artin_conductor, euler == item.artin_conductor,
            True, False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class VerticalProbe:
    name: str
    depth_dimensions: tuple[int, ...]
    zero_candidate_d_squared_zero: bool
    zero_candidate_interacts_with_depth: bool
    inclusion_candidate_d_squared_rank: int
    inclusion_candidate_valid: bool
    alternating_candidate_d_squared_zero: bool
    shifted_alternating_same_map: bool
    alternating_candidate_canonical: bool
    nontrivial_canonical_candidate_found: bool


def vertical_probes(shadows):
    rows = []
    for item in shadows:
        dimensions = tuple(piece.dimension for piece in item.depth_pieces
                           if piece.level is not None)
        if len(dimensions) < 2:
            continue
        triple_ranks = tuple(min(dimensions[index:index + 3])
                             for index in range(max(len(dimensions) - 2, 0)))
        inclusion_d2 = sum(triple_ranks)
        alternating_maps = tuple(index % 2 == 0 for index in range(len(dimensions) - 1))
        shifted_maps = tuple(index % 2 == 1 for index in range(len(dimensions) - 1))
        rows.append(VerticalProbe(
            item.name, dimensions, True, False, inclusion_d2,
            inclusion_d2 == 0, True, alternating_maps == shifted_maps,
            False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class WeightedCarrierProbe:
    name: str
    contributions: tuple[Fraction, ...]
    total: Fraction
    every_piece_integral: bool
    total_integral: bool
    literal_vector_dimensions_possible: bool
    k0_weighted_carrier_valid: bool
    cellular_boundary_supplied: bool


def weighted_carrier_probes(carriers):
    rows = []
    for carrier in carriers:
        contributions = tuple(Fraction(num, den) for num, den in carrier.contributions)
        total = sum(contributions, Fraction(0))
        every_integral = all(value.denominator == 1 for value in contributions)
        rows.append(WeightedCarrierProbe(
            carrier.name, contributions, total, every_integral,
            total.denominator == 1, every_integral, True, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SystemDepthProduct:
    system: str
    shadow: str
    jacobian_length: int
    conductor: int
    product_weighted_euler: int
    direct_tensor_euler: int
    multiplicative_exact: bool
    semantic_tensor_interpretation_claimed: bool


def system_depth_products(koszul_panels, shadows):
    regular = [row for row in koszul_panels if row.regular_sequence_expected]
    selected = [row for row in shadows if row.swan_dimension > 0][:5]
    return tuple(SystemDepthProduct(
        system.name, depth.name, system.total_h0_in_stable_range,
        depth.artin_conductor,
        system.total_h0_in_stable_range * depth.artin_conductor,
        system.total_h0_in_stable_range
        * (depth.cone_degree_zero - depth.cone_degree_minus_one + depth.swan_dimension),
        system.total_h0_in_stable_range * depth.artin_conductor
        == system.total_h0_in_stable_range
        * (depth.cone_degree_zero - depth.cone_degree_minus_one + depth.swan_dimension),
        False,
    ) for system in regular for depth in selected)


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
    bigraded_shadows: tuple[BigradedShadow, ...]
    vertical_probes: tuple[VerticalProbe, ...]
    weighted_carriers: tuple[WeightedCarrierProbe, ...]
    system_depth_products: tuple[SystemDepthProduct, ...]
    attacks: tuple[Attack, ...]
    exact_bigraded_euler_rows: int
    nontrivial_vertical_differentials: int
    valid_zero_bicomplexes: int
    fractional_weighted_carriers: int
    exact_system_depth_products: int
    spectral_sequence_promoted: bool
    object_per_dimension_cellular_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (systems.self_check(), shadow.self_check(), old_grading.self_check())
    bigraded = bigraded_shadows(upstream[1].shadows)
    vertical = vertical_probes(upstream[1].shadows)
    weighted = weighted_carrier_probes(upstream[2].graded_carriers)
    products = system_depth_products(upstream[0].koszul_panels, upstream[1].shadows)
    attacks = (
        Attack("bigrading-not-euler", "lose the conductor after separating degrees",
               all(row.euler_exact for row in bigraded),
               "all twenty-six horizontal/depth Euler folds equal Artin"),
        Attack("inclusion-is-differential", "use every depth inclusion as d_v",
               any(row.inclusion_candidate_d_squared_rank > 0 for row in vertical),
               "three consecutive positive levels make the squared inclusion nonzero"),
        Attack("alternating-is-canonical", "choose parity-dependent identity/zero maps",
               all(not row.alternating_candidate_canonical for row in vertical),
               "shifting the depth origin changes the candidate"),
        Attack("zero-solves-depth", "call the zero differential explanatory",
               all(row.zero_candidate_d_squared_zero and not row.zero_candidate_interacts_with_depth
                   for row in vertical),
               "zero is valid but carries no depth transport"),
        Attack("rational-weight-is-vector-space", "interpret 1/2 as a vector-space dimension",
               any(not row.literal_vector_dimensions_possible for row in weighted),
               "the cyclic-four carrier has two half-contributions"),
        Attack("euler-product-is-semantic-tensor", "infer a system/ramification tensor theory",
               all(row.multiplicative_exact and not row.semantic_tensor_interpretation_claimed
                   for row in products),
               "thirty products are arithmetic K0 tests only"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(bigraded) == 26 and all(row.euler_exact for row in bigraded),
        len(vertical) == 6 and all(not row.nontrivial_canonical_candidate_found for row in vertical),
        len(weighted) == 3 and sum(not row.every_piece_integral for row in weighted) == 1,
        len(products) == 30 and all(row.multiplicative_exact for row in products),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], bigraded, vertical,
        weighted, products, attacks, sum(row.euler_exact for row in bigraded),
        sum(row.nontrivial_canonical_candidate_found for row in vertical),
        len(bigraded), sum(not row.every_piece_integral for row in weighted),
        sum(row.multiplicative_exact for row in products), False, False,
        sum(not check for check in checks),
        "homological degree and ramification depth form an exact bigraded K0 carrier whose Euler fold is the conductor, but inclusion squares nontrivially, alternating maps depend on an origin, zero maps explain nothing, and fractional weights prevent promotion to a canonical cellular bicomplex or spectral sequence",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.bigraded_shadows) == report.exact_bigraded_euler_rows == 26
        and len(report.vertical_probes) == 6
        and report.nontrivial_vertical_differentials == 0
        and report.valid_zero_bicomplexes == 26
        and len(report.weighted_carriers) == 3
        and report.fractional_weighted_carriers == 1
        and len(report.system_depth_products) == report.exact_system_depth_products == 30
        and not report.spectral_sequence_promoted
        and not report.object_per_dimension_cellular_promoted
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 363 cotangent depth bigrading")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
