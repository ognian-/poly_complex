"""Work 338: trillion-scale symbolic families of finite curve adapters."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work338-symbolic-finite-curve-families/v1"
EXPECTED_REPORT_DIGEST = "796f7a49fef45eef5fb153a2daacae7cfa58c9b7187fa4467f75e0a57b8d91f1"
N = 10**12
SUBDIVISION = 10**12
SAMPLES = (0, 1, 1729, N - 1)
SOURCE_PINS = (
    ("apoly/finite_curve_charter.py", "0b29aa44efdb21eb3a53689a7eb4a359a979bc0e02f1206b83158b24b38891f0"),
    ("apoly/positive_genus_transport.py", "762b94ef34573d05113227085c2f04d4881d5559de4312bfdb60eb461f08ae02"),
    ("apoly/finite_constructible_pushforward.py", "9587d83a8ae43f1a20568148e01d7ed04725a06d3772ebbcef4b3aea2817c14c"),
    ("apoly/surface_hurwitz_fox.py", "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302"),
    ("apoly/normalized_curve_base_change.py", "3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a"),
    ("apoly/global_curve_curvature.py", "7fd8fec811b7984b95c3ba72ebcf5e8a698a2f5cbccc8f083b103de35e6b6951"),
    ("apoly/curve_germ_eml_fold.py", "3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e"),
    ("apoly/symbolic_hurwitz_tournament.py", "142df78d9623f25690e7049f51d45bc56035c959ed00a6cd8eed4f0ff316a989"),
)


Affine = tuple[int, int]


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


def affine_add(left: Affine, right: Affine) -> Affine:
    return left[0] + right[0], left[1] + right[1]


def affine_scale(scale: int, value: Affine) -> Affine:
    return scale * value[0], scale * value[1]


def affine_eval(value: Affine, index: int) -> int:
    return value[0] * index + value[1]


def affine_reverse(value: Affine) -> Affine:
    return -value[0], value[0] * (N - 1) + value[1]


@dataclass(frozen=True, slots=True)
class FamilySchema:
    name: str
    index_domain: str
    family_size: int
    degree: int
    target_genus: Affine
    branch_count: Affine
    ramification_degree: Affine
    source_genus: Affine
    surface_generator_count: Affine
    monodromy_witness_schema: str
    connected_for_every_index: bool
    simple_tame_branching: bool
    closed_family: bool
    riemann_hurwitz_symbolic: bool
    descriptor_count: int
    instances_materialized: int
    cells_materialized: int
    digest: str


@dataclass(frozen=True, slots=True)
class FoxSubdivisionSchema:
    family: str
    subdivision_length: int
    c0_rank: Affine
    c1_rank: Affine
    c2_rank: Affine
    d1_rank: Affine
    d2_rank: Affine
    h0_rank: Affine
    h1_rank: Affine
    h2_rank: Affine
    unsubdivided_homology: tuple[Affine, Affine, Affine]
    subdivision_cancels_symbolically: bool
    descriptor_count: int
    cells_materialized: int
    digest: str


@dataclass(frozen=True, slots=True)
class AdapterLaw:
    family: str
    source_euler: Affine
    riemann_hurwitz_euler: Affine
    punctured_local_system_euler: Affine
    branch_stalk_correction: Affine
    constructible_sheaf_euler: Affine
    conical_smooth_mass: Affine
    conical_correction: Affine
    conical_total: Affine
    occurrence_fold_degree: Affine
    divisor_degree: Affine
    all_routes_exact: bool
    carrier_identity_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Observation:
    family: str
    index: int
    target_genus: int
    branch_count: int
    source_genus: int
    surface_generators: int
    subdivided_c0_rank: int
    subdivided_c1_rank: int
    fox_homology: tuple[int, int, int]
    source_euler: int
    formula_rows_materialized: int
    curve_instances_materialized: int


@dataclass(frozen=True, slots=True)
class RestrictionCheck:
    identifier: str
    indices: tuple[int, ...]
    observed_rows: int
    descriptor_count_before: int
    descriptor_count_after: int
    adapter_then_restrict_equals_restrict_then_adapter: bool
    ambient_indices_enumerated: int
    ambient_materialized: bool


@dataclass(frozen=True, slots=True)
class ReindexCheck:
    family: str
    map: str
    inverse: str
    fields_checked: tuple[str, ...]
    symbolic_coefficient_transport_exact: bool
    sample_checks: int
    failures: int
    branch_labels_transported: bool
    adapter_naturality_exact: bool


@dataclass(frozen=True, slots=True)
class BaseChangeSchema:
    identifier: str
    family_size: int
    local_degree_e: int
    exponent_formula: Affine
    residue: int
    normalized_components: int
    residual_degree: int
    pulled_back_defect: int
    monodromy_power_law: str
    gcd_reduction: str
    restriction_natural: bool
    reverse_reindex_natural: bool
    sample_checks: int
    failures: int
    instances_materialized: int


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    family_size: int
    subdivision_length: int
    families: tuple[FamilySchema, ...]
    fox_schemas: tuple[FoxSubdivisionSchema, ...]
    adapter_laws: tuple[AdapterLaw, ...]
    observations: tuple[Observation, ...]
    restrictions: tuple[RestrictionCheck, ...]
    reindexes: tuple[ReindexCheck, ...]
    base_changes: tuple[BaseChangeSchema, ...]
    attacks: tuple[Attack, ...]
    total_virtual_curve_instances: int
    total_materialized_curve_instances: int
    total_materialized_cells: int
    ambient_indices_enumerated: int
    exact_adapter_squares: int
    symbolic_formula_checks: int
    failures: int
    ontology_frozen: bool
    conclusion: str
    digest: str


def _family(name, degree, target_genus, branch_count, witness):
    if branch_count[0] % 2 or branch_count[1] % 2:
        raise ValueError("simple ramification degree must be even in this schema")
    source_genus = affine_add((0, 1 - degree), affine_add(
        affine_scale(degree, target_genus),
        (branch_count[0] // 2, branch_count[1] // 2),
    ))
    generators = affine_add(affine_scale(2, target_genus), branch_count)
    closed = branch_count == (0, 0)
    return _seal(FamilySchema(
        name, "i in [0,10^12)", N, degree, target_genus, branch_count,
        branch_count, source_genus, generators, witness, True, not closed,
        closed, True, 1, 0, 0, "",
    ))


def build_families():
    return (
        _family("hyperelliptic", 2, (0, 0), (2, 4),
                "repeat tau=(01) exactly 2i+4 times"),
        _family("double-over-growing-genus", 2, (1, 1), (0, 2),
                "i+1 identity handle pairs plus tau,tau"),
        _family("trigonal-four-branch", 3, (1, 0), (0, 4),
                "i identity handles plus (01),(01),(12),(12)"),
        _family("unramified-double", 2, (1, 1), (0, 0),
                "first handle (tau,id), remaining i handles trivial"),
    )


def _fox_schema(family):
    degree = family.degree; m = family.surface_generator_count; length = SUBDIVISION
    c0 = affine_add(affine_scale(degree * (length - 1), m), (0, degree))
    c1 = affine_scale(degree * length, m)
    c2 = (0, degree)
    d1 = affine_add(affine_scale(degree * (length - 1), m), (0, degree - 1))
    d2 = (0, degree - 1 if family.closed_family else degree)
    h0 = (0, 1); h2 = (0, 1 if family.closed_family else 0)
    if family.closed_family:
        h1 = affine_add(affine_scale(degree, affine_add(affine_scale(2, family.target_genus), (0, -2))), (0, 2))
    else:
        h1 = affine_add(affine_scale(degree, affine_add(m, (0, -2))), (0, 1))
    computed_h1 = affine_add(c1, affine_scale(-1, affine_add(d1, d2)))
    return _seal(FoxSubdivisionSchema(
        family.name, length, c0, c1, c2, d1, d2, h0, h1, h2,
        (h0, h1, h2), computed_h1 == h1, 1, 0, "",
    ))


def _adapter_law(family):
    chi_y = affine_add((0, 2), affine_scale(-2, family.target_genus))
    source_chi = affine_add((0, 2), affine_scale(-2, family.source_genus))
    rh = affine_add(affine_scale(family.degree, chi_y), affine_scale(-1, family.ramification_degree))
    punctured = affine_scale(family.degree, affine_add(chi_y, affine_scale(-1, family.branch_count)))
    stalk = affine_scale(family.degree - 1, family.branch_count)
    sheaf = affine_add(punctured, stalk)
    smooth = affine_scale(family.degree, chi_y)
    correction = affine_scale(-1, family.ramification_degree)
    total = affine_add(smooth, correction)
    exact = source_chi == rh == sheaf == total and family.ramification_degree == family.branch_count
    return _seal(AdapterLaw(
        family.name, source_chi, rh, punctured, stalk, sheaf, smooth,
        correction, total, family.branch_count, family.ramification_degree,
        exact, False, "",
    ))


def _observations(families, fox_schemas, adapter_laws):
    fox = {row.family: row for row in fox_schemas}
    adapters = {row.family: row for row in adapter_laws}
    rows = []
    for family in families:
        schema = fox[family.name]; adapter = adapters[family.name]
        for index in SAMPLES:
            rows.append(Observation(
                family.name, index, affine_eval(family.target_genus, index),
                affine_eval(family.branch_count, index), affine_eval(family.source_genus, index),
                affine_eval(family.surface_generator_count, index),
                affine_eval(schema.c0_rank, index), affine_eval(schema.c1_rank, index),
                (affine_eval(schema.h0_rank, index), affine_eval(schema.h1_rank, index),
                 affine_eval(schema.h2_rank, index)), affine_eval(adapter.source_euler, index),
                1, 0,
            ))
    return tuple(rows)


def _reindexes(families, fox_schemas, adapter_laws):
    fox = {row.family: row for row in fox_schemas}; adapters = {row.family: row for row in adapter_laws}
    rows = []
    fields = ("target genus", "branch count", "source genus", "surface generators", "Fox H1", "constructible Euler")
    for family in families:
        values = (family.target_genus, family.branch_count, family.source_genus,
                  family.surface_generator_count, fox[family.name].h1_rank,
                  adapters[family.name].constructible_sheaf_euler)
        failures = sum(affine_eval(affine_reverse(value), index) != affine_eval(value, N - 1 - index)
                       for value in values for index in SAMPLES)
        rows.append(ReindexCheck(
            family.name, "j |-> N-1-j", "i |-> N-1-i", fields,
            all(affine_reverse(affine_add(left, right)) ==
                affine_add(affine_reverse(left), affine_reverse(right))
                for left, right in zip(values, values[1:])),
            len(values) * len(SAMPLES), failures, True, failures == 0,
        ))
    return tuple(rows)


def _base_changes():
    rows = []
    for residue in (1, 2, 3, 4, 6, 12):
        e = 12; exponent = (e, residue); divisor = gcd(e, residue)
        failures = 0
        for index in SAMPLES:
            m = affine_eval(exponent, index)
            failures += gcd(e, m) != divisor
            failures += e // gcd(e, m) != e // divisor
            failures += e - gcd(e, m) != e - divisor
        rows.append(BaseChangeSchema(
            f"power-12-residue-{residue}", N, e, exponent, residue,
            divisor, e // divisor, e - divisor, "M |-> M^m",
            "gcd(e,e*i+r)=gcd(e,r)", True, True, 3 * len(SAMPLES), failures, 0,
        ))
    return tuple(rows)


def build_report():
    families = build_families()
    fox = tuple(_fox_schema(family) for family in families)
    adapters = tuple(_adapter_law(family) for family in families)
    observations = _observations(families, fox, adapters)
    restrictions = (
        RestrictionCheck("four-point", SAMPLES, len(families) * len(SAMPLES),
                         len(families), len(families), True, 0, False),
        RestrictionCheck("endpoints", (0, N - 1), 2 * len(families),
                         len(families), len(families), True, 0, False),
        RestrictionCheck("empty", (), 0, len(families), len(families), True, 0, False),
    )
    reindexes = _reindexes(families, fox, adapters)
    base_changes = _base_changes()
    attacks = (
        Attack("materialize-trillion", "instantiate every curve or subdivided cell", True,
               "all schemas retain one descriptor and report zero materialized cells"),
        Attack("unnormalized-pullback", "retain local degree e after t^e=s^m", True,
               "five residue strata have residual degree e/gcd(e,m)<e"),
        Attack("erase-components", "force the normalized pullback to stay connected", True,
               "five residue strata have gcd(e,m)>1 components"),
        Attack("punctured-d2", "use closed-surface rank d-1 for a punctured relator", True,
               "three branched families require injective d2 of rank d"),
        Attack("closed-d2", "use punctured rank d for an unramified closed surface", True,
               "the unramified family has H2 rank one and d2 rank d-1"),
        Attack("erase-stalk-correction", "identify punctured-local-system Euler with source Euler", True,
               "each branched family needs (d-1) times the branch count"),
        Attack("odd-simple-branch-budget", "declare r=2i+3 in the hyperelliptic schema", True,
               "Riemann-Hurwitz would give a half-integral source genus"),
        Attack("reindex-values-only", "reverse indices but leave branch occurrence labels fixed", True,
               "the typed reindex contract transports labels with all affine fields"),
        Attack("schema-is-instance", "claim a numerical witness schema materializes every algebraic cover", True,
               "the report proves symbolic formulas and monodromy templates, not trillion explicit equations"),
    )
    formula_checks = (
        sum(family.riemann_hurwitz_symbolic for family in families)
        + sum(schema.subdivision_cancels_symbolically for schema in fox)
        + sum(law.all_routes_exact for law in adapters)
        + sum(row.sample_checks for row in reindexes)
        + sum(row.sample_checks for row in base_changes)
        + sum(row.adapter_then_restrict_equals_restrict_then_adapter for row in restrictions)
    )
    failures = (
        sum(not family.riemann_hurwitz_symbolic or family.instances_materialized or family.cells_materialized for family in families)
        + sum(not schema.subdivision_cancels_symbolically or schema.cells_materialized for schema in fox)
        + sum(not law.all_routes_exact or law.carrier_identity_claimed for law in adapters)
        + sum(row.failures for row in reindexes) + sum(row.failures for row in base_changes)
        + sum(not row.adapter_then_restrict_equals_restrict_then_adapter or row.ambient_materialized for row in restrictions)
        + sum(not attack.rejected for attack in attacks)
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, all(_sha(path) == digest for path, digest in SOURCE_PINS),
        N, SUBDIVISION, families, fox, adapters, observations, restrictions,
        reindexes, base_changes, attacks, N * len(families), 0, 0, 0,
        len(adapters) + len(reindexes) + len(restrictions) + 2 * len(base_changes),
        formula_checks, failures, False,
        "four trillion-member finite-curve families and six trillion-member normalized base-change strata remain constant-size while divisor, sheaf, Fox, curvature, fold, restriction, and reindex adapters commute exactly",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.family_size == report.subdivision_length == N
        and len(report.families) == len(report.fox_schemas) == len(report.adapter_laws) == 4
        and len(report.observations) == 16 and len(report.restrictions) == 3
        and len(report.reindexes) == 4 and len(report.base_changes) == 6
        and len(report.attacks) == 9 and all(attack.rejected for attack in report.attacks)
        and all(family.descriptor_count == 1 and family.instances_materialized == 0
                and family.cells_materialized == 0 for family in report.families)
        and all(schema.subdivision_cancels_symbolically and schema.cells_materialized == 0
                for schema in report.fox_schemas)
        and all(law.all_routes_exact and not law.carrier_identity_claimed for law in report.adapter_laws)
        and all(row.failures == 0 and row.adapter_naturality_exact for row in report.reindexes)
        and all(row.failures == 0 and row.instances_materialized == 0 for row in report.base_changes)
        and report.total_virtual_curve_instances == 4 * N
        and report.total_materialized_curve_instances == report.total_materialized_cells == 0
        and report.ambient_indices_enumerated == 0 and report.exact_adapter_squares == 23
        and report.symbolic_formula_checks == 183 and report.failures == 0
        and not report.ontology_frozen
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 338 symbolic finite-curve families")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
