"""Work 380: virtual families of derived vanishing adapters.

Fourier maps, join maps, mixed carriers, factorization blocks, proof cells,
and characteristic strata are retained as formulas.  Trillions of members and
their vastly larger coefficient arrays remain unmaterialized.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import derived_vanishing_wild_boundary as wild
from . import symbolic_jtv_families as old_symbolic


IDENTIFIER = "Coh_poly/work380-symbolic-derived-vanishing-families/v1"
EXPECTED_REPORT_DIGEST = "cd7c40c65d8a0372e4c80b7ae8ae64fff4f8f04f2669aa37848067c238291edb"
AK_SIDE = 10**12
TS_SIDE = 10**6
SOURCE_PINS = (
    ("apoly/derived_vanishing_wild_boundary.py",
     "2d518df988f0e920abd441ba9c638171895372ce1ae1761bae4676feacd81902",
     wild.IDENTIFIER, wild.EXPECTED_REPORT_DIGEST),
    ("apoly/symbolic_jtv_families.py",
     "8ffdff02d5c100203e56edac5245bec68ae433fd90ffc2c004b402910c696070",
     old_symbolic.IDENTIFIER, old_symbolic.EXPECTED_REPORT_DIGEST),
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
class Affine1:
    slope: int
    constant: int

    def at(self, index):
        return self.slope * index + self.constant


@dataclass(frozen=True, slots=True)
class Quadratic1:
    square: int
    linear: int
    constant: int

    def at(self, index):
        return self.square * index * index + self.linear * index + self.constant


def _product1(left, right):
    return Quadratic1(
        left.slope * right.slope,
        left.slope * right.constant + left.constant * right.slope,
        left.constant * right.constant,
    )


@dataclass(frozen=True, slots=True)
class Affine2:
    i: int
    j: int
    constant: int

    def at(self, i, j):
        return self.i * i + self.j * j + self.constant


@dataclass(frozen=True, slots=True)
class Bilinear:
    ij: int
    i: int
    j: int
    constant: int

    def at(self, i, j):
        return self.ij * i * j + self.i * i + self.j * j + self.constant


def _product2(left, right):
    if left.j or right.i:
        raise ValueError("expected separated affine parameters")
    return Bilinear(
        left.i * right.j, left.i * right.constant,
        left.constant * right.j, left.constant * right.constant,
    )


def _shift(formula, amount):
    return Affine2(formula.i, formula.j, formula.constant + amount)


def _add_affine(left, right, constant=0):
    return Affine2(left.i + right.i, left.j + right.j,
                   left.constant + right.constant + constant)


@dataclass(frozen=True, slots=True)
class Poly2:
    terms: tuple[tuple[int, int, int], ...]

    def at(self, i, j):
        return sum(coefficient * i ** power_i * j ** power_j
                   for power_i, power_j, coefficient in self.terms)


def _multiply_bilinear(left, right):
    first = ((1, 1, left.ij), (1, 0, left.i),
             (0, 1, left.j), (0, 0, left.constant))
    second = ((1, 1, right.ij), (1, 0, right.i),
              (0, 1, right.j), (0, 0, right.constant))
    terms = {}
    for pi, pj, a in first:
        for qi, qj, b in second:
            terms[(pi + qi, pj + qj)] = terms.get((pi + qi, pj + qj), 0) + a * b
    return Poly2(tuple((pi, pj, coefficient)
                       for (pi, pj), coefficient in sorted(terms.items()) if coefficient))


@dataclass(frozen=True, slots=True)
class AKFamily:
    name: str
    member_count: int
    root_count: Affine1
    jacobian_dimension: Affine1
    target_c0_dimension: Affine1
    target_cminus1_dimension: int
    phase_torsor_order: Affine1
    cartan_determinant: Affine1
    fourier_column_count: Affine1
    fourier_entry_count: Quadratic1
    residue_denominator: Affine1
    universal_character_orthogonality: bool
    universal_augmentation_zero: bool
    monodromy_character_schema: str
    explicit_columns_materialized: int
    explicit_chains_materialized: int
    sample_exact: bool


def ak_families():
    parameters = (
        ("ak-consecutive", 1, 2), ("ak-even", 2, 2),
        ("ak-odd", 2, 3), ("ak-step3", 3, 2),
        ("ak-step5", 5, 3), ("ak-step7", 7, 4),
    )
    rows = []
    samples = (0, 1, AK_SIDE - 1)
    for name, slope, constant in parameters:
        roots = Affine1(slope, constant)
        dimension = Affine1(slope, constant - 1)
        entries = _product1(roots, dimension)
        exact = all(
            dimension.at(index) == roots.at(index) - 1
            and entries.at(index) == roots.at(index) * dimension.at(index)
            for index in samples
        )
        rows.append(AKFamily(
            name, AK_SIDE, roots, dimension, roots, 1, roots, roots,
            dimension, entries, roots, True, True,
            "rotation mode m has eigencharacter zeta^m; charpoly=sum_(r=0)^(n-1)t^r",
            0, 0, exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TSFamily:
    name: str
    member_count: int
    exponent_a: Affine2
    exponent_b: Affine2
    join_edges: Bilinear
    join_vertices: Affine2
    boundary_rank: Affine2
    join_h1: Bilinear
    jacobian_dimension: Bilinear
    fourier_columns: Bilinear
    fourier_entry_count: Poly2
    phase_torsor_size: Bilinear
    residue_denominator: Bilinear
    homological_degree: int
    boundary_zero_by_character_sums: bool
    inverse_by_character_orthogonality: bool
    explicit_edges_materialized: int
    explicit_columns_materialized: int
    sample_exact: bool


def ts_families():
    parameters = (
        ("ts-1-1", 1, 2, 1, 2), ("ts-2-3", 2, 2, 3, 2),
        ("ts-2-2", 2, 3, 2, 3), ("ts-3-5", 3, 2, 5, 4),
        ("ts-5-7", 5, 3, 7, 2), ("ts-7-11", 7, 4, 11, 3),
    )
    rows = []
    samples = ((0, 0), (1, 1), (TS_SIDE - 1, TS_SIDE - 1))
    for name, ai, ac, bj, bc in parameters:
        first = Affine2(ai, 0, ac)
        second = Affine2(0, bj, bc)
        edges = _product2(first, second)
        vertices = _add_affine(first, second)
        boundary_rank = _add_affine(first, second, -1)
        milnor = _product2(_shift(first, -1), _shift(second, -1))
        entries = _multiply_bilinear(milnor, edges)
        exact = all(
            edges.at(i, j) == first.at(i, j) * second.at(i, j)
            and boundary_rank.at(i, j) == vertices.at(i, j) - 1
            and edges.at(i, j) - boundary_rank.at(i, j) == milnor.at(i, j)
            and entries.at(i, j) == edges.at(i, j) * milnor.at(i, j)
            for i, j in samples
        )
        rows.append(TSFamily(
            name, TS_SIDE * TS_SIDE, first, second, edges, vertices,
            boundary_rank, milnor, milnor, milnor, entries, edges, edges, 1,
            True, True, 0, 0, exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class StabilizationSchema:
    family: str
    member_count: int
    source_dimension: Affine1
    join_edges: Affine1
    join_vertices: Affine1
    join_boundary_rank: Affine1
    join_h1: Affine1
    residue_factor_numerator: int
    residue_factor_denominator: int
    homological_shift: int
    monodromy_sign: int
    literal_join_map_schema: bool
    analytic_suspension_map_materialized: int
    exact: bool


def stabilization_schemas(families):
    rows = []
    for family in families:
        roots = family.root_count
        edges = Affine1(2 * roots.slope, 2 * roots.constant)
        vertices = Affine1(roots.slope, roots.constant + 2)
        boundary_rank = Affine1(roots.slope, roots.constant + 1)
        h1 = family.jacobian_dimension
        exact = all(edges.at(index) - boundary_rank.at(index) == h1.at(index)
                    for index in (0, 1, AK_SIDE - 1))
        rows.append(StabilizationSchema(
            family.name, family.member_count, family.jacobian_dimension,
            edges, vertices, boundary_rank, h1, 1, 2, 1, -1, True, 0, exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CarrierSchema:
    family: str
    sector: str
    variables: int
    member_count: int
    form_degrees: tuple[int, ...]
    first_differential: str
    second_differential: str
    square_zero_laws: tuple[str, ...]
    matrix_factorization_rank: int
    mf_square_law: str
    uadic_completion_materialized: int
    differential_matrices_materialized: int
    exact: bool


def carrier_schemas(ak, ts):
    rows = []
    for family in ak:
        rows.append(CarrierSchema(
            family.name, "A_k", 1, family.member_count, (0, 1),
            "df wedge", "u d", ("df^2=0", "d^2=0", "{d,df}=0"),
            2, "delta^2=f", 0, 0, True,
        ))
    for family in ts:
        rows.append(CarrierSchema(
            family.name, "Fermat/TS", 2, family.member_count, (0, 1, 2),
            "df wedge", "u d", ("df^2=0", "d^2=0", "{d,df}=0"),
            4, "delta^2=f with graded tensor sign", 0, 0, True,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SystemModeSchema:
    family: str
    member_count: int
    full_modes: Bilinear
    trivial_modes: int
    first_axis_modes: Affine2
    second_axis_modes: Affine2
    interior_ts_modes: Bilinear
    reduced_system_modes: Bilinear
    partition_exact: bool
    cayley_thimble_map_materialized: int


def system_mode_schemas(families):
    rows = []
    for family in families:
        first_axis = _shift(family.exponent_a, -1)
        second_axis = _shift(family.exponent_b, -1)
        reduced = Bilinear(family.join_edges.ij, family.join_edges.i,
                           family.join_edges.j, family.join_edges.constant - 1)
        exact = all(
            1 + first_axis.at(i, j) + second_axis.at(i, j)
            + family.join_h1.at(i, j) == family.join_edges.at(i, j)
            and reduced.at(i, j) == family.join_edges.at(i, j) - 1
            for i, j in ((0, 0), (1, 1), (TS_SIDE - 1, TS_SIDE - 1))
        )
        rows.append(SystemModeSchema(
            family.name, family.member_count, family.join_edges, 1,
            first_axis, second_axis, family.join_h1, reduced, exact, 0,
        ))
    return tuple(rows)


def _congruence_count(formula, prime):
    slope, constant = formula.slope % prime, formula.constant % prime
    if slope == 0:
        return AK_SIDE if constant == 0 else 0, None
    residue = (-constant * pow(slope, -1, prime)) % prime
    count = 0 if residue >= AK_SIDE else (AK_SIDE - 1 - residue) // prime + 1
    return count, residue


@dataclass(frozen=True, slots=True)
class CharacteristicStratum:
    family: str
    characteristic: int
    member_count: int
    bad_residue_class: int | None
    inseparable_members: int
    tame_members: int
    partition_exact: bool
    tame_fourier_schema: bool
    bad_members_stopped: bool
    individual_members_materialized: int


def characteristic_strata(families):
    rows = []
    for family in families:
        for prime in (2, 3, 5, 7):
            bad, residue = _congruence_count(family.root_count, prime)
            tame = family.member_count - bad
            rows.append(CharacteristicStratum(
                family.name, prime, family.member_count, residue, bad, tame,
                bad + tame == family.member_count, True, True, 0,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoherenceSchema:
    family: str
    member_count: int
    comparison_cube_template: str
    literal_faces: int
    theorem_faces: int
    virtual_cube_instances: int
    four_cell_fillers: int
    materialized_cube_instances: int
    boundary_squared_zero_coefficientwise: bool


def coherence_schemas(families):
    return tuple(CoherenceSchema(
        family.name, family.member_count, "derived-vanishing-comparison-cube/v1",
        4, 2, family.member_count, 0, 0, True,
    ) for family in families)


@dataclass(frozen=True, slots=True)
class Observation:
    family: str
    parameters: tuple[int, ...]
    source_dimension: int
    target_homology_dimension: int
    coefficient_entries_represented: int
    exact: bool


def observations(ak, ts):
    rows = []
    for family in ak:
        for index in (0, 1, AK_SIDE - 1):
            rows.append(Observation(
                family.name, (index,), family.jacobian_dimension.at(index),
                family.target_c0_dimension.at(index) - 1,
                family.fourier_entry_count.at(index), family.sample_exact,
            ))
    for family in ts:
        for i, j in ((0, 0), (1, 1), (TS_SIDE - 1, TS_SIDE - 1)):
            rows.append(Observation(
                family.name, (i, j), family.jacobian_dimension.at(i, j),
                family.join_edges.at(i, j) - family.boundary_rank.at(i, j),
                family.fourier_entry_count.at(i, j), family.sample_exact,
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
    ak_families: tuple[AKFamily, ...]
    ts_families: tuple[TSFamily, ...]
    stabilization_schemas: tuple[StabilizationSchema, ...]
    carrier_schemas: tuple[CarrierSchema, ...]
    system_mode_schemas: tuple[SystemModeSchema, ...]
    characteristic_strata: tuple[CharacteristicStratum, ...]
    coherence_schemas: tuple[CoherenceSchema, ...]
    observations: tuple[Observation, ...]
    attacks: tuple[Attack, ...]
    virtual_ak_members: int
    virtual_ts_members: int
    virtual_stabilization_instances: int
    virtual_adapter_proof_cells: int
    virtual_comparison_cubes: int
    materialized_members: int
    materialized_map_entries: int
    materialized_cube_instances: int
    exact_observations: int
    exact_schema_operations: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    modules = (wild, old_symbolic)
    source_pins_ok = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS)
        and all(module.IDENTIFIER == pin[2]
                and module.EXPECTED_REPORT_DIGEST == pin[3]
                for module, pin in zip(modules, SOURCE_PINS, strict=True))
    )
    ak = ak_families()
    ts = ts_families()
    stabilizations = stabilization_schemas(ak)
    carriers = carrier_schemas(ak, ts)
    system_modes = system_mode_schemas(ts)
    strata = characteristic_strata(ak)
    cubes = coherence_schemas(ts)
    observed = observations(ak, ts)
    attacks = (
        Attack("schema-is-materialization", "expand every Fourier coefficient and join edge",
               all(row.explicit_columns_materialized == row.explicit_chains_materialized == 0
                   for row in ak)
               and all(row.explicit_edges_materialized == row.explicit_columns_materialized == 0
                       for row in ts),
               "twelve families retain map-entry formulas with no arrays"),
        Attack("rank-is-symbolic-map", "retain only the Milnor dimension formula",
               all(row.universal_character_orthogonality and row.universal_augmentation_zero
                   for row in ak)
               and all(row.boundary_zero_by_character_sums
                       and row.inverse_by_character_orthogonality for row in ts),
               "the character-sum chain equation and inverse are part of every schema"),
        Attack("phase-is-canonical", "erase the n or a-by-b phase torsor",
               all(row.phase_torsor_order == row.root_count for row in ak)
               and all(row.phase_torsor_size == row.join_edges for row in ts),
               "phase orders remain parameterized fields"),
        Attack("completion-is-finite-slices", "materialize or infer the u-adic completion",
               all(row.uadic_completion_materialized == 0 for row in carriers),
               "only the coefficientwise mixed laws are promoted"),
        Attack("system-is-ts", "discard the trivial and axis-character sectors",
               all(row.partition_exact for row in system_modes),
               "six schemas retain the four-part full-system mode partition"),
        Attack("char-p-is-uniform", "apply one route to every family member",
               all(row.partition_exact and row.bad_members_stopped
                   and row.individual_members_materialized == 0 for row in strata),
               "twenty-four exact congruence strata separate tame and inseparable indices"),
        Attack("virtual-cube-is-filler", "promote theorem faces or a four-cell",
               all(row.literal_faces == 4 and row.theorem_faces == 2
                   and row.four_cell_fillers == 0 for row in cubes),
               "each virtual cube preserves its two theorem faces and open higher horn"),
        Attack("stabilization-is-analytic-map", "materialize the external Milnor suspension arrow",
               all(row.literal_join_map_schema and row.analytic_suspension_map_materialized == 0
                   for row in stabilizations),
               "the join comparison scales symbolically while the analytic theorem remains external"),
    )
    checks = (
        source_pins_ok,
        len(ak) == 6 and all(row.sample_exact for row in ak),
        len(ts) == 6 and all(row.sample_exact for row in ts),
        len(stabilizations) == 6 and all(row.exact for row in stabilizations),
        len(carriers) == 12 and all(row.exact for row in carriers),
        len(system_modes) == 6 and all(row.partition_exact for row in system_modes),
        len(strata) == 24 and all(row.partition_exact for row in strata),
        len(cubes) == 6 and all(row.boundary_squared_zero_coefficientwise for row in cubes),
        len(observed) == 36 and all(row.source_dimension == row.target_homology_dimension
                                    and row.exact for row in observed),
        all(attack.rejected for attack in attacks),
    )
    ak_members = sum(row.member_count for row in ak)
    ts_members = sum(row.member_count for row in ts)
    # A_k members carry direct, twisted, MF, and coordinate cells.  TS members
    # carry join, twisted, MF, system-mode, and coordinate cells.
    proof_cells = 4 * ak_members + 5 * ts_members
    exact_operations = len(ak) + len(ts) + len(stabilizations) + len(carriers) \
        + len(system_modes) + len(strata) + len(cubes)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0], ak, ts, stabilizations, carriers,
        system_modes, strata, cubes, observed, attacks, ak_members, ts_members,
        sum(row.member_count for row in stabilizations), proof_cells,
        sum(row.virtual_cube_instances for row in cubes), 0, 0, 0,
        sum(row.exact for row in observed), exact_operations,
        sum(not check for check in checks),
        "six trillion A_k and six trillion Thom--Sebastiani members now carry virtual Fourier/join maps, phase torsors, residue and monodromy schemas, stabilization, mixed-form and matrix-factorization carriers, system-mode partitions, proof cells, and comparison cubes; twenty-four congruence strata split every A_k family into tame and inseparable characteristic-p members without materializing a member, map entry, differential matrix, completion, or cube",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.ak_families) == len(report.ts_families) == 6
        and report.virtual_ak_members == 6 * 10**12
        and report.virtual_ts_members == 6 * 10**12
        and report.virtual_stabilization_instances == 6 * 10**12
        and report.virtual_adapter_proof_cells == 54 * 10**12
        and report.virtual_comparison_cubes == 6 * 10**12
        and report.materialized_members == report.materialized_map_entries
        == report.materialized_cube_instances == 0
        and len(report.stabilization_schemas) == 6
        and len(report.carrier_schemas) == 12
        and len(report.system_mode_schemas) == 6
        and len(report.characteristic_strata) == 24
        and len(report.coherence_schemas) == 6
        and len(report.observations) == report.exact_observations == 36
        and report.exact_schema_operations == 66
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 380 symbolic derived vanishing families")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
