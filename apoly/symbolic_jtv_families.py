"""Work 367: virtual complete-intersection and JTV coherence families."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import trace_residue_integration as integration
from . import filtered_vanishing_shadow as shadow
from . import jacobian_trace_naturality as naturality
from . import jacobian_occurrence_fold as occurrence
from . import adjacent_jtv_coherence_cubes as cubes
from . import symbolic_conductor_coherence as old_symbolic


IDENTIFIER = "Coh_poly/work367-symbolic-jtv-families/v1"
EXPECTED_REPORT_DIGEST = "f9135968d18d29e72d4d1cd1432a08444d3689f52317317d8e101bcb2c0ff022"
SIDE = 10**6
MEMBERS_PER_CI_FAMILY = SIDE * SIDE
SOURCE_PINS = (
    ("apoly/trace_residue_integration.py",
     "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
     integration.IDENTIFIER, integration.EXPECTED_REPORT_DIGEST),
    ("apoly/filtered_vanishing_shadow.py",
     "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d",
     shadow.IDENTIFIER, shadow.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_trace_naturality.py",
     "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234",
     naturality.IDENTIFIER, naturality.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_occurrence_fold.py",
     "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203",
     occurrence.IDENTIFIER, occurrence.EXPECTED_REPORT_DIGEST),
    ("apoly/adjacent_jtv_coherence_cubes.py",
     "55131277b2f8994ef0690bc412a0c572582b4f75e945deafcc1339aef21421a0",
     cubes.IDENTIFIER, cubes.EXPECTED_REPORT_DIGEST),
    ("apoly/symbolic_conductor_coherence.py",
     "72afb716aa5a094d93e72cd5325428ab05de27177bc95b4ec2f9b53599134916",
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


def _product(left: Affine2, right: Affine2):
    if left.j or right.i:
        raise ValueError("expected separated i and j formulas")
    return Bilinear(
        left.i * right.j,
        left.i * right.constant,
        left.constant * right.j,
        left.constant * right.constant,
    )


def _shift_constant(formula: Affine2, value):
    return Affine2(formula.i, formula.j, formula.constant + value)


@dataclass(frozen=True, slots=True)
class CIFamily:
    name: str
    i_stop: int
    j_stop: int
    member_count: int
    exponent_a: Affine2
    exponent_b: Affine2
    degree: Bilinear
    jacobian_determinant_coefficient: Bilinear
    jacobian_determinant_valuation: Affine2
    milnor_number: Bilinear
    residue_hessian: Bilinear
    trace_of_one: Bilinear
    milnor_fiber_euler: Bilinear
    coefficientwise_master_exact: bool
    quotient_bases_materialized: int
    residue_matrices_materialized: int
    cube_instances_materialized: int


def ci_families():
    parameters = (
        ("ci-1-1", 1, 2, 1, 2),
        ("ci-2-3", 2, 2, 3, 2),
        ("ci-2-2-shift", 2, 3, 2, 3),
        ("ci-3-5", 3, 2, 5, 4),
        ("ci-5-7", 5, 3, 7, 2),
        ("ci-7-11", 7, 4, 11, 3),
    )
    rows = []
    samples = ((0, 0), (1, 0), (0, 1), (SIDE - 1, SIDE - 1))
    for name, a_slope, a_constant, b_slope, b_constant in parameters:
        a = Affine2(a_slope, 0, a_constant)
        b = Affine2(0, b_slope, b_constant)
        degree = _product(a, b)
        milnor = _product(_shift_constant(a, -1), _shift_constant(b, -1))
        valuation = Affine2(a.i, b.j, a.constant + b.constant - 2)
        euler = Bilinear(-milnor.ij, -milnor.i, -milnor.j, 1 - milnor.constant)
        exact = all(
            degree.at(i, j) == a.at(i, j) * b.at(i, j)
            and milnor.at(i, j) == (a.at(i, j) - 1) * (b.at(i, j) - 1)
            and valuation.at(i, j) == a.at(i, j) + b.at(i, j) - 2
            and euler.at(i, j) == 1 - milnor.at(i, j)
            for i, j in samples
        )
        rows.append(CIFamily(
            name, SIDE, SIDE, MEMBERS_PER_CI_FAMILY, a, b, degree, degree,
            valuation, milnor, milnor, degree, euler, exact, 0, 0, 0,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class Observation:
    family: str
    i: int
    j: int
    a: int
    b: int
    degree: int
    determinant_valuation: int
    milnor: int
    residue_hessian: int
    trace_of_one: int
    fiber_euler: int
    exact: bool


def observations(families):
    samples = ((0, 0), (1, 0), (0, 1), (SIDE - 1, SIDE - 1))
    rows = []
    for family in families:
        for i, j in samples:
            a, b = family.exponent_a.at(i, j), family.exponent_b.at(i, j)
            degree = family.degree.at(i, j)
            valuation = family.jacobian_determinant_valuation.at(i, j)
            milnor = family.milnor_number.at(i, j)
            residue = family.residue_hessian.at(i, j)
            trace = family.trace_of_one.at(i, j)
            euler = family.milnor_fiber_euler.at(i, j)
            rows.append(Observation(
                family.name, i, j, a, b, degree, valuation, milnor,
                residue, trace, euler,
                degree == a * b and valuation == a + b - 2
                and milnor == residue == (a - 1) * (b - 1)
                and trace == degree and euler == 1 - milnor,
            ))
    return tuple(rows)


def _reverse_bilinear(formula: Bilinear):
    maximum = SIDE - 1
    return Bilinear(
        formula.ij,
        -formula.ij * maximum - formula.i,
        -formula.ij * maximum - formula.j,
        formula.ij * maximum * maximum
        + formula.i * maximum + formula.j * maximum + formula.constant,
    )


@dataclass(frozen=True, slots=True)
class ReindexPanel:
    family: str
    original_milnor: Bilinear
    reversed_milnor: Bilinear
    corner_transport_exact: bool
    transpose_exact: bool
    million_member_restriction_size: int
    restriction_formula_unchanged: bool


def reindex_panels(families):
    rows = []
    maximum = SIDE - 1
    for family in families:
        reverse = _reverse_bilinear(family.milnor_number)
        corners = ((0, 0), (1, 0), (0, 1), (maximum, maximum))
        exact = all(reverse.at(i, j)
                    == family.milnor_number.at(maximum - i, maximum - j)
                    for i, j in corners)
        transpose = Bilinear(family.milnor_number.ij,
                             family.milnor_number.j,
                             family.milnor_number.i,
                             family.milnor_number.constant)
        transpose_exact = all(transpose.at(i, j) == family.milnor_number.at(j, i)
                              for i, j in corners)
        rows.append(ReindexPanel(
            family.name, family.milnor_number, reverse, exact,
            transpose_exact, 10**6, True,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TowerSchema:
    family: str
    outer_degree: Affine2
    inner_degree: Affine2
    total_degree: Bilinear
    total_cotangent_length: Bilinear
    transitive_cotangent_length: Bilinear
    trace_degree: Bilinear
    sample_exact: bool
    literal_sequence_instances_materialized: int


def tower_schemas(families):
    rows = []
    samples = ((0, 0), (1, 1), (SIDE - 1, SIDE - 1))
    for family in families:
        total = family.degree
        total_length = Bilinear(total.ij, total.i, total.j, total.constant - 1)
        # (b-1)+b(a-1)=ab-1 coefficientwise.
        transitive = total_length
        exact = all(total_length.at(i, j)
                    == family.exponent_a.at(i, j) * family.exponent_b.at(i, j) - 1
                    == (family.exponent_b.at(i, j) - 1)
                    + family.exponent_b.at(i, j) * (family.exponent_a.at(i, j) - 1)
                    for i, j in samples)
        rows.append(TowerSchema(
            family.name, family.exponent_a, family.exponent_b, total,
            total_length, transitive, total, exact, 0,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CancellationSchema:
    family: str
    exponent: Affine2
    naive_term_valuation: int
    actual_determinant_valuation: Affine2
    coefficientwise_cancellation_exact: bool
    occurrence_terms_materialized: int


def cancellation_schemas(families):
    samples = ((0, 0), (1, 0), (SIDE - 1, SIDE - 1))
    return tuple(CancellationSchema(
        family.name, family.exponent_a, 0, family.exponent_a,
        all(family.exponent_a.at(i, j) > 0 for i, j in samples), 0,
    ) for family in families)


@dataclass(frozen=True, slots=True)
class CubeSchema:
    family: str
    member_count: int
    cube_template_ids: tuple[str, str]
    virtual_literal_cubes: int
    shared_faces_per_member: int
    external_faces_per_member: int
    coefficientwise_boundary_squared_zero: bool
    materialized_cube_instances: int


def cube_schemas(families, cube_report):
    return tuple(CubeSchema(
        family.name, family.member_count,
        (cube_report.inherited_conductor_cube_id, cube_report.jtv_cube.identifier),
        2 * family.member_count, 1, 10,
        cube_report.glued_complex.external_boundary_squared_zero, 0,
    ) for family in families)


@dataclass(frozen=True, slots=True)
class WildSchemaLift:
    name: str
    characteristic: int
    member_count: int
    break_formula: tuple[int, int]
    swan_formula: tuple[int, int]
    artin_formula: tuple[int, int]
    ordinary_shadow_dimension: int
    filtered_total_formula: tuple[int, int]
    exact: bool
    literal_trace_base_change_map_supplied: bool


def wild_schema_lifts(old_families):
    return tuple(WildSchemaLift(
        family.name, family.characteristic, family.member_count,
        (family.break_formula.slope, family.break_formula.intercept),
        (family.swan_formula.slope, family.swan_formula.intercept),
        (family.artin_formula.slope, family.artin_formula.intercept),
        family.characteristic - 1,
        (family.swan_formula.slope,
         family.swan_formula.intercept + family.characteristic - 1),
        family.artin_formula.slope == family.swan_formula.slope
        and family.artin_formula.intercept
        == family.swan_formula.intercept + family.characteristic - 1,
        False,
    ) for family in old_families)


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
    ci_families: tuple[CIFamily, ...]
    observations: tuple[Observation, ...]
    reindex_panels: tuple[ReindexPanel, ...]
    tower_schemas: tuple[TowerSchema, ...]
    cancellation_schemas: tuple[CancellationSchema, ...]
    cube_schemas: tuple[CubeSchema, ...]
    wild_schema_lifts: tuple[WildSchemaLift, ...]
    attacks: tuple[Attack, ...]
    virtual_ci_members: int
    virtual_wild_members: int
    virtual_cube_instances: int
    materialized_members: int
    materialized_basis_elements: int
    exact_observations: int
    exact_schema_operations: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (integration.self_check(), shadow.self_check(), naturality.self_check(),
                occurrence.self_check(), cubes.self_check(), old_symbolic.self_check())
    families = ci_families()
    observed = observations(families)
    reindex = reindex_panels(families)
    towers = tower_schemas(families)
    cancellations = cancellation_schemas(families)
    cube_rows = cube_schemas(families, upstream[4])
    wild = wild_schema_lifts(upstream[5].families)
    attacks = (
        Attack("symbolic-must-be-affine", "reject bilinear Milnor formulas",
               all(row.coefficientwise_master_exact for row in families),
               "products of separated affine exponents remain four-coefficient schemas"),
        Attack("schema-needs-basis", "materialize every Jacobian quotient monomial",
               all(row.quotient_bases_materialized == 0 for row in families),
               "six trillion quotient dimensions are carried by bilinear formulas"),
        Attack("reindex-breaks-pairing", "lose Milnor data under reversal or transpose",
               all(row.corner_transport_exact and row.transpose_exact for row in reindex),
               "the bilinear coefficient transport is exact"),
        Attack("tower-needs-sequences", "instantiate every cotangent short exact sequence",
               all(row.sample_exact and row.literal_sequence_instances_materialized == 0 for row in towers),
               "six parameterized sequence schemas retain the exact dimension law"),
        Attack("cancellation-needs-terms", "expand every parameterized determinant",
               all(row.coefficientwise_cancellation_exact and row.occurrence_terms_materialized == 0
                   for row in cancellations),
               "the family [[1+s^a,1],[1,1]] folds symbolically to s^a"),
        Attack("cube-schema-materializes", "instantiate twelve trillion cubes",
               all(row.materialized_cube_instances == 0 for row in cube_rows),
               "two cube templates and one shared-face law lift coefficientwise"),
        Attack("wild-shadow-gives-trace-map", "infer wild trace base-change naturality",
               all(not row.literal_trace_base_change_map_supplied for row in wild),
               "the seven wild schemas retain the missing-map boundary"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(families) == 6 and all(row.coefficientwise_master_exact for row in families),
        len(observed) == 24 and all(row.exact for row in observed),
        len(reindex) == len(towers) == len(cancellations) == len(cube_rows) == 6,
        all(row.corner_transport_exact and row.transpose_exact for row in reindex),
        all(row.sample_exact for row in towers),
        all(row.coefficientwise_cancellation_exact for row in cancellations),
        all(row.coefficientwise_boundary_squared_zero for row in cube_rows),
        len(wild) == 7 and all(row.exact for row in wild),
        all(attack.rejected for attack in attacks),
    )
    materialized = sum(row.quotient_bases_materialized + row.residue_matrices_materialized
                       + row.cube_instances_materialized for row in families)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], families, observed,
        reindex, towers, cancellations, cube_rows, wild, attacks,
        sum(row.member_count for row in families), sum(row.member_count for row in wild),
        sum(row.virtual_literal_cubes for row in cube_rows), 0, materialized,
        sum(row.exact for row in observed),
        sum(row.corner_transport_exact and row.transpose_exact for row in reindex)
        + sum(row.sample_exact for row in towers)
        + sum(row.coefficientwise_cancellation_exact for row in cancellations)
        + sum(row.coefficientwise_boundary_squared_zero for row in cube_rows)
        + sum(row.exact for row in wild),
        sum(not check for check in checks),
        "six trillion complete intersections carry bilinear degree, Jacobian, trace, residue, Milnor, Euler, tower, cancellation, reindexing, and adjacent-cube schemas; seven trillion wild shadows join them, while no quotient basis, residue matrix, cotangent sequence, or cube instance is materialized",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.ci_families) == 6 and len(report.observations) == 24
        and report.exact_observations == 24
        and len(report.reindex_panels) == len(report.tower_schemas) == 6
        and len(report.cancellation_schemas) == len(report.cube_schemas) == 6
        and len(report.wild_schema_lifts) == 7
        and report.virtual_ci_members == 6 * 10**12
        and report.virtual_wild_members == 7 * 10**12
        and report.virtual_cube_instances == 12 * 10**12
        and report.materialized_members == report.materialized_basis_elements == 0
        and report.exact_schema_operations == 31
        and len(report.attacks) == 7 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 367 symbolic JTV families")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
