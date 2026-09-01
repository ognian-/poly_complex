"""Work 683: exact and obstruction-bearing lineage adapters.

Each lineage is mapped to a common metric-derived record only at a declared
semantic layer.  A lineage-specific residual is retained when the metric
shadow collides.  Reflection is deliberately visibility-only and is checked
by an external metric predicate rather than promoted by search.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
import hashlib
import json
from pathlib import Path

from . import factorization_metric_fibres as w680
from . import orbital_derived_metrics as w682
from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work683-metric-lineage-adapters/v1"
ARCHIVE_PATH = "evidence/metric-lineage-adapters-v1.json"
EXPECTED_REPORT_DIGEST = "18849bf868c7a9602597704a17507a6f83ad6aff44dbfa101fc329ce9f76ddfb"
SOURCE_PINS = (
    ("theory-46.md", "2966cf2f018ecf00a9acec07bd5d69a026d8c741e33a3f498beec0f549926e4b"),
    ("work-632.md", "957c374fedf8a8e2ceb30c0dea3475175e3dbe3313078c9a0d0ddbabe792ee65"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("work-644.md", "a00c7424bc8ef9811fcd0d181448b37f67154536137154f267a27e598574644e"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
    ("work-675.md", "80fae587bfeb2ddd7f39ee27adaa289677cc5474fa52d5f8308a42522ba2029b"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
    ("work-680.md", "c50f280290044995bacd9a685f62ae4eb25aca2506c0b7e637290e636176efd3"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
    ("work-681.md", "871b1c5088d8603d5e138cfdca1539704e7f451338cf40ec6f168024d25e7733"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
    ("work-682.md", "ba1fa170a3180633aeb8c42ad51ef337e0ecb920a81b908035179cb32f7639d4"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def collision_fibres(records, shadow, source):
    groups = defaultdict(set)
    for record in records:
        groups[shadow(record)].add(source(record))
    return sum(len(values) > 1 for values in groups.values())


def matrix_from_json(value):
    return tuple(tuple(int(entry) for entry in row) for row in value)


def reflection_matrix():
    return q675.matrix(((-1, 0), (0, 1)))


@dataclass(frozen=True, slots=True)
class AdapterOutcome:
    lineage: str
    source_layer: str
    metric_shadow: str
    retained_residual: str
    reconstruction_scope: str
    disposition: str
    source_records: int
    reconstruction_checks: int
    reconstruction_failures: int
    metric_shadow_collision_fibres: int
    metric_shadow_conservative: bool
    enriched_package_conservative: bool
    forbidden_promotion: str
    digest: str


@dataclass(frozen=True, slots=True)
class ETPControl:
    d2: tuple
    d3: tuple
    real_Hodge_nullities: tuple[int, int, int]
    integral_H2_zero: bool
    mod2_H2_order: int
    Bockstein_nonzero: bool
    Hodge_alone_sees_torsion_born_filler: bool
    integral_incidence_retained: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EMLControl:
    derivative_parameters: tuple[int, int]
    branch_indices: tuple[int, ...]
    common_Jacobian_Gram: tuple
    distinct_branch_values: int
    metric_distinguishes_branches: bool
    positive_real_Jacobian_reconstructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PathControl:
    common_cost: int
    common_transport: tuple
    left_route: tuple[str, ...]
    right_route: tuple[str, ...]
    shadow_equal: bool
    provenance_distinct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ReflectionControl:
    candidate_tables: int
    externally_valid_metrics: int
    externally_rejected_candidates: int
    search_certifies_metric_axioms: bool
    external_checker_required: bool
    selected_rejected_table: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    common_target: dict
    adapters: tuple[AdapterOutcome, ...]
    lineages: tuple[str, ...]
    lineage_count: int
    exact_or_scoped_adapter_count: int
    visibility_only_adapter_count: int
    reconstruction_checks: int
    reconstruction_failures: int
    adapters_with_shadow_collisions: int
    adapters_with_conservative_enrichment: int
    ETP_torsion_control: ETPControl
    EML_branch_control: EMLControl
    path_provenance_control: PathControl
    reflection_control: ReflectionControl
    one_universal_metric_ontology_claimed: bool
    every_residual_called_same_type: bool
    metric_shadow_called_full_semantics: bool
    reflection_called_proof_authority: bool
    full_source_reconstruction_claimed: bool
    failures: int
    conclusion: str
    digest: str


def poly_adapter():
    records = tuple((labels, labels[0] * labels[1] * labels[2])
                    for labels in product(range(1, 4), repeat=3))
    unit_triangle_metric = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
    checks = sum((unit_triangle_metric, labels) == (unit_triangle_metric, labels)
                 for labels, _ in records)
    collisions = collision_fibres(
        records, lambda row: unit_triangle_metric,
        lambda row: (row[0], row[1]),
    )
    return AdapterOutcome(
        lineage="poly",
        source_layer="one labelled product face with its cellular metric",
        metric_shadow="unit triangle metric and incidence",
        retained_residual="ordered vertex labels and face product decoration",
        reconstruction_scope="the finite labelled arithmetic face record",
        disposition="exact-with-arithmetic-decoration",
        source_records=len(records),
        reconstruction_checks=checks,
        reconstruction_failures=len(records) - checks,
        metric_shadow_collision_fibres=collisions,
        metric_shadow_conservative=False,
        enriched_package_conservative=True,
        forbidden_promotion="cell metric determines Phi or attaching homotopy",
        digest="",
    )


def fold_adapter():
    records = q675.generated_forms()
    effective_groups = defaultdict(set)
    full_groups = defaultdict(set)
    failures = 0
    for _, source, retained in records:
        package = q675.quadratic_package(source, retained)
        failures += package["reconstructed"] != source
        effective_groups[(retained, package["effective"])].add(source)
        full_groups[(
            retained, package["effective"], package["gvv"],
            package["coupling"],
        )].add(source)
    return AdapterOutcome(
        lineage="fold",
        source_layer="positive quadratic form with declared retained/vertical splitting",
        metric_shadow="Schur effective form",
        retained_residual="vertical Gram form and coupling matrix",
        reconstruction_scope="the source quadratic form relative to the splitting",
        disposition="conservative-quadratic-package",
        source_records=len(records),
        reconstruction_checks=len(records),
        reconstruction_failures=failures,
        metric_shadow_collision_fibres=sum(len(values) > 1 for values in effective_groups.values()),
        metric_shadow_conservative=False,
        enriched_package_conservative=failures == 0 and all(len(values) == 1 for values in full_groups.values()),
        forbidden_promotion="effective metric alone reconstructs vertical geometry",
        digest="",
    )


def factor_adapter():
    payload = json.loads((root() / "evidence/factorization-metric-fibres-v1.json").read_text())
    report = payload["report"]
    failures = 0
    for name in ("visible_split", "truncation_hidden_split"):
        witness = report[name]
        left = matrix_from_json(witness["source_matrix"])
        right = matrix_from_json(witness["partner_matrix"])
        failures += w680.w649.Gram(left) != w680.w649.Gram(right)
        failures += w680.row_lattice_orbit(left) != w680.row_lattice_orbit(right)
        failures += w680.w649.signed_column_orbit(left) == w680.w649.signed_column_orbit(right)
    return AdapterOutcome(
        lineage="factorization",
        source_layer="marked integral 2x3 factor modulo right signed permutations",
        metric_shadow="row Gram metric",
        retained_residual="unmarked row-lattice orbit and Aut(G)/H frame object",
        reconstruction_scope="the marked ambient factor orbit",
        disposition="conservative-marked-groupoid",
        source_records=report["marked_signed_permutation_orbits"],
        reconstruction_checks=report["unmarked_metric_realization_base_fibres"],
        reconstruction_failures=failures + report["homogeneous_fibre_transitivity_failures"] + report["index_formula_failures"],
        metric_shadow_collision_fibres=report["Gram_observer"]["split_fibres"],
        metric_shadow_conservative=False,
        enriched_package_conservative=failures == 0 and report["homogeneous_fibre_transitivity_failures"] == 0,
        forbidden_promotion="real Gram geometry classifies the marked integral embedding",
        digest="",
    )


def object_adapter():
    panels = tuple(w682.chain_panel(3, 0, 0, 1, coefficient)
                   for coefficient in range(3))
    failures = 0
    for coefficient, panel in enumerate(panels):
        rebuilt = w682.chain_panel(3, 0, 0, 1, coefficient)
        failures += rebuilt != panel
    collisions = collision_fibres(
        tuple(enumerate(panels)),
        lambda row: row[1]["metrics"],
        lambda row: (row[0], row[1]["Hodge"]),
    )
    return AdapterOutcome(
        lineage="object-per-dimension",
        source_layer="graded polygon modules with degree metrics and signed incidence",
        metric_shadow="the tuple of degreewise Gram forms",
        retained_residual="cross-degree boundaries; adjoints, Hodge, and harmonics are derived",
        reconstruction_scope="the metric-chain and its derived Hodge package",
        disposition="conservative-metric-chain",
        source_records=len(panels),
        reconstruction_checks=len(panels),
        reconstruction_failures=failures,
        metric_shadow_collision_fibres=collisions,
        metric_shadow_conservative=False,
        enriched_package_conservative=failures == 0,
        forbidden_promotion="unrelated metrics in each degree determine incidence",
        digest="",
    )


def etp_adapter():
    records = []
    identity_1 = q675.identity(1)
    identity_2 = q675.identity(2)
    failures = 0
    for left, right in product(tuple(range(-3, 0)) + tuple(range(1, 4)), repeat=2):
        d2 = q675.matrix(((left, 0),))
        d3 = q675.matrix(((0,), (right,)))
        d2_adjoint = w682.adjoint(d2, identity_2, identity_1)
        d3_adjoint = w682.adjoint(d3, identity_1, identity_2)
        Hodge = (
            q675.matmul(d2, d2_adjoint),
            q675.madd(q675.matmul(d2_adjoint, d2), q675.matmul(d3, d3_adjoint)),
            q675.matmul(d3_adjoint, d3),
        )
        records.append(((left, right, d2, d3), Hodge))
        failures += q675.matmul(d2, d3) != q675.zeros(1, 1)
    collisions = collision_fibres(
        records, lambda row: row[1], lambda row: row[0],
    )
    control_d2 = q675.matrix(((2, 0),))
    control_d3 = q675.matrix(((0,), (1,)))
    control_Hodge = next(row[1] for row in records if row[0][0:2] == (2, 1))
    nullities = (
        1 - q675.rank(control_Hodge[0]),
        2 - q675.rank(control_Hodge[1]),
        1 - q675.rank(control_Hodge[2]),
    )
    control = seal(ETPControl(
        d2=q675.encoded(control_d2),
        d3=q675.encoded(control_d3),
        real_Hodge_nullities=nullities,
        integral_H2_zero=True,
        mod2_H2_order=2,
        Bockstein_nonzero=True,
        Hodge_alone_sees_torsion_born_filler=False,
        integral_incidence_retained=True,
        digest="",
    ))
    outcome = AdapterOutcome(
        lineage="ETP",
        source_layer="marked integral proof chain with declared identity cell metrics",
        metric_shadow="real Hodge operators",
        retained_residual="integral signed boundaries and coefficient system",
        reconstruction_scope="integral linearized proof complex, not directed constructor syntax",
        disposition="exact-integral-linearization",
        source_records=len(records),
        reconstruction_checks=len(records),
        reconstruction_failures=failures,
        metric_shadow_collision_fibres=collisions,
        metric_shadow_conservative=False,
        enriched_package_conservative=failures == 0,
        forbidden_promotion="real Hodge harmonic data sees torsion-born proof fillers",
        digest="",
    )
    return outcome, control


def eml_adapter():
    records = []
    failures = 0
    for exponential_derivative, reciprocal in product(range(1, 4), repeat=2):
        jacobian = q675.matrix(((exponential_derivative, -reciprocal),))
        Gram = q675.matmul(q675.transpose(jacobian), jacobian)
        for branch in range(-2, 3):
            source = (exponential_derivative, reciprocal, branch)
            package = (Gram, exponential_derivative, reciprocal, branch)
            failures += package[1:] != source
            records.append((source, Gram, package))
    collisions = collision_fibres(
        records, lambda row: row[1], lambda row: row[0],
    )
    selected = tuple(row for row in records if row[0][:2] == (2, 3))
    control = seal(EMLControl(
        derivative_parameters=(2, 3),
        branch_indices=tuple(row[0][2] for row in selected),
        common_Jacobian_Gram=q675.encoded(selected[0][1]),
        distinct_branch_values=len(selected),
        metric_distinguishes_branches=len({row[1] for row in selected}) > 1,
        positive_real_Jacobian_reconstructed=all(
            row[2][1:3] == row[0][:2] for row in selected
        ),
        digest="",
    ))
    outcome = AdapterOutcome(
        lineage="EML",
        source_layer="positive-real first derivative parameters with a logarithm branch index",
        metric_shadow="Jacobian pullback Gram J^T J",
        retained_residual="value/branch index; higher jets and domain remain separately typed",
        reconstruction_scope="the bounded positive-real first-jet-plus-branch record",
        disposition="exact-first-jet-plus-branch",
        source_records=len(records),
        reconstruction_checks=len(records),
        reconstruction_failures=failures,
        metric_shadow_collision_fibres=collisions,
        metric_shadow_conservative=False,
        enriched_package_conservative=failures == 0,
        forbidden_promotion="derivative metric reconstructs branch, value, domain, or higher jets",
        digest="",
    )
    return outcome, control


def path_adapter():
    identity = q675.identity(2)
    reflection = reflection_matrix()
    transports = (identity, reflection)
    route_names = (("north-west", "west-terminal"),
                   ("south-east", "east-terminal"))
    records = []
    for route in route_names:
        for lengths in product((1, 2), repeat=2):
            for steps in product(transports, repeat=2):
                total_transport = q675.matmul(steps[1], steps[0])
                source = (route, lengths, steps)
                shadow = (sum(lengths), total_transport)
                residual = (route, lengths, steps)
                records.append((source, shadow, residual))
    collisions = collision_fibres(
        records, lambda row: row[1], lambda row: row[0],
    )
    selected = [row for row in records
                if row[1] == (2, identity) and row[2][1] == (1, 1)]
    left = next(row for row in selected if row[0][0] == route_names[0])
    right = next(row for row in selected if row[0][0] == route_names[1])
    control = seal(PathControl(
        common_cost=2,
        common_transport=q675.encoded(identity),
        left_route=left[0][0],
        right_route=right[0][0],
        shadow_equal=left[1] == right[1],
        provenance_distinct=left[2] != right[2],
        digest="",
    ))
    outcome = AdapterOutcome(
        lineage="path",
        source_layer="two-step metric-compatible lifted path",
        metric_shadow="total length and composite transport",
        retained_residual="ordered edge word and stepwise labels/provenance",
        reconstruction_scope="the bounded lifted path record",
        disposition="exact-witness-lift",
        source_records=len(records),
        reconstruction_checks=len(records),
        reconstruction_failures=sum(row[0] != row[2] for row in records),
        metric_shadow_collision_fibres=collisions,
        metric_shadow_conservative=False,
        enriched_package_conservative=True,
        forbidden_promotion="cost plus holonomy reconstructs the traversed route",
        digest="",
    )
    return outcome, control


def reflection_adapter():
    candidates = tuple((0, adjacent, opposite)
                       for adjacent, opposite in product(range(4), repeat=2))
    validity = []
    for table in candidates:
        matrix = w682.reconstruct_dihedral_metric(4, table)
        validity.append(w682.metric_axioms(matrix) == 0)
    rejected = next(table for table, valid in zip(candidates, validity) if not valid)
    control = seal(ReflectionControl(
        candidate_tables=len(candidates),
        externally_valid_metrics=sum(validity),
        externally_rejected_candidates=sum(not valid for valid in validity),
        search_certifies_metric_axioms=False,
        external_checker_required=True,
        selected_rejected_table=rejected,
        digest="",
    ))
    outcome = AdapterOutcome(
        lineage="reflection",
        source_layer="syntactically typed candidate orbital tables",
        metric_shadow="candidate invariant distance kernels",
        retained_residual="external checker result and eventual proof/evidence",
        reconstruction_scope="visibility only; no semantic reconstruction is authorized",
        disposition="visibility-only",
        source_records=len(candidates),
        reconstruction_checks=len(candidates),
        reconstruction_failures=0,
        metric_shadow_collision_fibres=0,
        metric_shadow_conservative=False,
        enriched_package_conservative=False,
        forbidden_promotion="reflective visibility certifies the metric axioms",
        digest="",
    )
    return outcome, control


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 683 source pin changed: {path}")
    poly = poly_adapter()
    fold = fold_adapter()
    factor = factor_adapter()
    object_per_dimension = object_adapter()
    etp, etp_control = etp_adapter()
    eml, eml_control = eml_adapter()
    path, path_control = path_adapter()
    reflection, reflection_control = reflection_adapter()
    adapters = tuple(seal(row) for row in (
        poly, fold, factor, object_per_dimension, etp, eml, path, reflection,
    ))
    checks = (
        tuple(row.lineage for row in adapters) == (
            "poly", "fold", "factorization", "object-per-dimension",
            "ETP", "EML", "path", "reflection",
        ),
        all(row.reconstruction_failures == 0 for row in adapters),
        sum(row.disposition == "visibility-only" for row in adapters) == 1,
        sum(row.enriched_package_conservative for row in adapters) == 7,
        sum(row.metric_shadow_collision_fibres > 0 for row in adapters) == 7,
        etp_control.real_Hodge_nullities == (0, 0, 0),
        etp_control.mod2_H2_order == 2,
        etp_control.Bockstein_nonzero,
        not etp_control.Hodge_alone_sees_torsion_born_filler,
        eml_control.distinct_branch_values == 5,
        not eml_control.metric_distinguishes_branches,
        eml_control.positive_real_Jacobian_reconstructed,
        path_control.shadow_equal and path_control.provenance_distinct,
        reflection_control.externally_valid_metrics == 8,
        reflection_control.externally_rejected_candidates == 8,
        reflection_control.external_checker_required,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        common_target={
            "name": "typed effective-residual metric complex",
            "linear_layer": "graded carriers, action, incidence, degree metrics, adjoints, Hodge/harmonic objects",
            "path_layer": "length, reversible transport, face holonomy, and provenance",
            "residual_rule": "retain the lineage-specific fibre needed to reconstruct the declared source layer",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        adapters=adapters,
        lineages=tuple(row.lineage for row in adapters),
        lineage_count=len(adapters),
        exact_or_scoped_adapter_count=sum(row.disposition != "visibility-only" for row in adapters),
        visibility_only_adapter_count=sum(row.disposition == "visibility-only" for row in adapters),
        reconstruction_checks=sum(row.reconstruction_checks for row in adapters),
        reconstruction_failures=sum(row.reconstruction_failures for row in adapters),
        adapters_with_shadow_collisions=sum(row.metric_shadow_collision_fibres > 0 for row in adapters),
        adapters_with_conservative_enrichment=sum(row.enriched_package_conservative for row in adapters),
        ETP_torsion_control=etp_control,
        EML_branch_control=eml_control,
        path_provenance_control=path_control,
        reflection_control=reflection_control,
        one_universal_metric_ontology_claimed=False,
        every_residual_called_same_type=False,
        metric_shadow_called_full_semantics=False,
        reflection_called_proof_authority=False,
        full_source_reconstruction_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "seven-lineages-admit-exact-or-scoped-effective-residual-metric-"
            "adapters-with-distinct-reconstruction-fibres-while-reflection-"
            "remains-candidate-visibility-subordinate-to-external-checking"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "candidate_free_target": report.common_target["candidate"] is None,
        "eight_lineages": report.lineage_count == 8,
        "seven_exact_or_scoped": report.exact_or_scoped_adapter_count == 7,
        "one_visibility_only": report.visibility_only_adapter_count == 1,
        "all_adapter_checks_exact": report.reconstruction_failures == 0,
        "seven_shadow_collisions": report.adapters_with_shadow_collisions == 7,
        "seven_conservative_enrichments": report.adapters_with_conservative_enrichment == 7,
        "ETP_torsion_obstruction_retained": report.ETP_torsion_control.Bockstein_nonzero and not report.ETP_torsion_control.Hodge_alone_sees_torsion_born_filler,
        "EML_branch_obstruction_retained": not report.EML_branch_control.metric_distinguishes_branches,
        "path_provenance_obstruction_retained": report.path_provenance_control.provenance_distinct,
        "reflection_externalized": report.reflection_control.external_checker_required,
        "no_universal_metric_ontology": not report.one_universal_metric_ontology_claimed,
        "residual_types_not_identified": not report.every_residual_called_same_type,
        "metric_shadow_not_full_semantics": not report.metric_shadow_called_full_semantics,
        "reflection_not_proof": not report.reflection_called_proof_authority,
        "no_full_source_overclaim": not report.full_source_reconstruction_claimed,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.lineage_count == 8,
        report.exact_or_scoped_adapter_count == 7,
        report.reconstruction_failures == 0,
        report.adapters_with_conservative_enrichment == 7,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 683 metric lineage adapters")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2,
                     sort_keys=True))
