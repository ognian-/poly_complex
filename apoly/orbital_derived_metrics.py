"""Work 682: orbital compression and metric-derived objects by dimension.

Invariant finite distance kernels compress exactly to diagonal orbitals.  On
a permutation chain complex, invariant positive Gram forms and equivariant
incidence maps similarly make adjoints, Dirac squares, Hodge operators, and
harmonic kernels orbital degreewise objects.  The construction tests both
the compression theorem and the necessity of higher incidence.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
import hashlib
import json
from pathlib import Path

from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work682-orbital-derived-metrics/v1"
ARCHIVE_PATH = "evidence/orbital-derived-metrics-v1.json"
EXPECTED_REPORT_DIGEST = "0ea045fb26b8852c55a4aa38ed9055c49f33f2ee4fe8af15525c061d20f07bc1"
SOURCE_PINS = (
    ("theory-46.md", "2966cf2f018ecf00a9acec07bd5d69a026d8c741e33a3f498beec0f549926e4b"),
    ("work-671.md", "314925debf9e9cbd3077b9983cfdcc1e7abf41f17d3271976f02103c121a1543"),
    ("work-673.md", "48b80726284cdf2eb52a78d6c9dcdda6b0388e5fdea2c26efee2a07cd94987ed"),
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77"),
    ("work-677.md", "ab756758d3e9a09391b4050b7adc9e252c718bd552c6677976a0ec46903272c8"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
    ("work-681.md", "871b1c5088d8603d5e138cfdca1539704e7f451338cf40ec6f168024d25e7733"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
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


def upper(matrix):
    return tuple(matrix[i][j] for i in range(len(matrix))
                 for j in range(i + 1, len(matrix)))


def metric_axioms(matrix):
    failures = 0
    for i in range(len(matrix)):
        failures += matrix[i][i] != 0
        for j in range(len(matrix)):
            failures += matrix[i][j] != matrix[j][i]
            failures += (matrix[i][j] == 0) != (i == j)
            for k in range(len(matrix)):
                failures += matrix[i][k] > matrix[i][j] + matrix[j][k]
    return failures


def cayley_metric(order, generator_weights):
    matrix = [[0] * order for _ in range(order)]
    for left in range(order):
        for right in range(order):
            if left != right:
                difference = (right - left) % order
                distance_class = min(difference, order - difference)
                matrix[left][right] = generator_weights[distance_class - 1]
    for middle in range(order):
        for left in range(order):
            for right in range(order):
                matrix[left][right] = min(
                    matrix[left][right],
                    matrix[left][middle] + matrix[middle][right],
                )
    return tuple(tuple(row) for row in matrix)


def dihedral_orbital_table(matrix):
    return tuple(matrix[0][distance] for distance in range(len(matrix) // 2 + 1))


def reconstruct_dihedral_metric(order, table):
    return tuple(tuple(
        table[min((right - left) % order, (left - right) % order)]
        for right in range(order)
    ) for left in range(order))


def dihedral_orbital_consistent(matrix):
    return reconstruct_dihedral_metric(
        len(matrix), dihedral_orbital_table(matrix),
    ) == matrix


def finite_metric_corpus():
    literals = []
    realized = {}
    for order in range(3, 11):
        for weights in product(range(1, 4), repeat=order // 2):
            matrix = cayley_metric(order, weights)
            literals.append((order, weights, matrix))
            realized.setdefault((order, matrix), weights)
    rows = tuple((order, weights, matrix)
                 for (order, matrix), weights in sorted(realized.items()))
    return tuple(literals), rows


def cycle_laplacian(order):
    return q675.matrix(tuple(tuple(
        2 if i == j else -1 if (i - j) % order in (1, order - 1) else 0
        for j in range(order)
    ) for i in range(order)))


def cycle_metric(order, scale):
    return q675.madd(q675.identity(order), tuple(tuple(
        Fraction(scale) * value for value in row
    ) for row in cycle_laplacian(order)))


def boundary_one(order):
    return q675.matrix(tuple(tuple(
        -1 if vertex == edge else 1 if vertex == (edge + 1) % order else 0
        for edge in range(order)
    ) for vertex in range(order)))


def boundary_two(order, coefficient):
    return q675.matrix(tuple((coefficient,) for _ in range(order)))


def rotation_matrix(order):
    return q675.matrix(tuple(tuple(
        int(row == (column + 1) % order) for column in range(order)
    ) for row in range(order)))


def adjoint(operator, source_metric, target_metric):
    return q675.matmul(
        q675.inverse(source_metric),
        q675.matmul(q675.transpose(operator), target_metric),
    )


def regular_orbital_table(matrix):
    return tuple(matrix[difference][0] for difference in range(len(matrix)))


def reconstruct_regular_kernel(table):
    order = len(table)
    return tuple(tuple(table[(row - column) % order]
                       for column in range(order))
                 for row in range(order))


def regular_orbital_consistent(matrix):
    return reconstruct_regular_kernel(regular_orbital_table(matrix)) == matrix


def equivariant_square(matrix, rotation):
    return q675.matmul(rotation, matrix) == q675.matmul(matrix, rotation)


def self_adjoint(operator, metric):
    return q675.matmul(metric, operator) == q675.matmul(
        q675.transpose(operator), metric,
    )


@dataclass(frozen=True, slots=True)
class MetricProfileCollision:
    order: int
    common_unlabelled_profile: tuple[int, ...]
    left_orbital_table: tuple[int, ...]
    right_orbital_table: tuple[int, ...]
    left_metric: tuple
    right_metric: tuple
    same_unlabelled_profile: bool
    orbital_tables_distinct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NonInvariantControl:
    action: str
    metric: tuple
    conflicting_pairs: tuple[tuple[int, int], tuple[int, int]]
    common_declared_orbital: int
    conflicting_values: tuple[int, int]
    orbital_compression_rejected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class IncidenceWitness:
    polygon_order: int
    vertex_metric_scale: int
    edge_metric_scale: int
    face_metric_scale: int
    left_face_coefficient: int
    right_face_coefficient: int
    same_degreewise_metrics: bool
    same_lower_incidence: bool
    left_Hodge_one: tuple
    right_Hodge_one: tuple
    left_harmonic_dimensions: tuple[int, int, int]
    right_harmonic_dimensions: tuple[int, int, int]
    higher_incidence_changes_harmonic_object: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoefficientWitness:
    polygon_order: int
    left_face_coefficient: int
    right_face_coefficient: int
    same_attachment_support: bool
    same_harmonic_dimensions: bool
    Hodge_operators_distinct: bool
    left_Hodge_two: tuple
    right_Hodge_two: tuple
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    finite_metric_grammar: dict
    raw_Cayley_weight_assignments: int
    realized_invariant_metrics: int
    invariant_metric_axiom_failures: int
    invariant_metric_matrix_entries: int
    invariant_metric_orbital_coordinates: int
    orbital_reconstruction_checks: int
    orbital_reconstruction_failures: int
    diameter_observer_fibres: int
    diameter_collision_fibres: int
    unlabelled_profile_observer_fibres: int
    unlabelled_profile_collision_fibres: int
    orbital_observer_fibres: int
    orbital_collision_fibres: int
    selected_profile_collision: MetricProfileCollision
    noninvariant_control: NonInvariantControl
    chain_grammar: dict
    metric_chain_panels: int
    chain_square_checks: int
    chain_square_failures: int
    positive_degree_metric_checks: int
    positive_degree_metric_failures: int
    equivariance_checks: int
    equivariance_failures: int
    adjoint_involution_checks: int
    adjoint_involution_failures: int
    Hodge_self_adjoint_checks: int
    Hodge_self_adjoint_failures: int
    Dirac_square_checks: int
    Dirac_square_failures: int
    chain_orbital_reconstruction_checks: int
    chain_orbital_reconstruction_failures: int
    chain_literal_matrix_entries: int
    chain_orbital_coordinates: int
    harmonic_dimension_checks: int
    harmonic_dimension_failures: int
    zero_attachment_panels: int
    nonzero_attachment_panels: int
    incidence_witness: IncidenceWitness
    coefficient_witness: CoefficientWitness
    invariant_kernel_without_action_claimed: bool
    degreewise_metrics_called_incidence_complete: bool
    cell_dimension_called_fixed_semantic_type: bool
    face_holonomy_linearized_without_representation: bool
    failures: int
    conclusion: str
    digest: str


def choose_metric_collision(rows):
    groups = defaultdict(set)
    for order, _, matrix in rows:
        groups[(order, tuple(sorted(upper(matrix))))].add(matrix)
    options = []
    for key, matrices in groups.items():
        if len(matrices) > 1:
            left, right = sorted(matrices)[:2]
            options.append((key[0], key[1], left, right))
    order, profile, left, right = min(options, key=lambda row: (row[0], row[1]))
    return seal(MetricProfileCollision(
        order=order,
        common_unlabelled_profile=profile,
        left_orbital_table=dihedral_orbital_table(left),
        right_orbital_table=dihedral_orbital_table(right),
        left_metric=left,
        right_metric=right,
        same_unlabelled_profile=tuple(sorted(upper(left))) == tuple(sorted(upper(right))),
        orbital_tables_distinct=dihedral_orbital_table(left) != dihedral_orbital_table(right),
        digest="",
    ))


def observer_partition(rows, key):
    groups = defaultdict(set)
    for order, _, matrix in rows:
        groups[(order, key(matrix))].add(matrix)
    return len(groups), sum(len(values) > 1 for values in groups.values())


def encoded(matrix):
    return q675.encoded(matrix)


def chain_panel(order, vertex_scale, edge_scale, face_scale, coefficient):
    metric_0 = cycle_metric(order, vertex_scale)
    metric_1 = cycle_metric(order, edge_scale)
    metric_2 = q675.matrix(((face_scale,),))
    d1 = boundary_one(order)
    d2 = boundary_two(order, coefficient)
    d1_adjoint = adjoint(d1, metric_1, metric_0)
    d2_adjoint = adjoint(d2, metric_2, metric_1)
    Hodge_0 = q675.matmul(d1, d1_adjoint)
    Hodge_1 = q675.madd(
        q675.matmul(d1_adjoint, d1),
        q675.matmul(d2, d2_adjoint),
    )
    Hodge_2 = q675.matmul(d2_adjoint, d2)
    return {
        "metrics": (metric_0, metric_1, metric_2),
        "boundaries": (d1, d2),
        "adjoints": (d1_adjoint, d2_adjoint),
        "Hodge": (Hodge_0, Hodge_1, Hodge_2),
        "harmonic": (
            order - q675.rank(Hodge_0),
            order - q675.rank(Hodge_1),
            1 - q675.rank(Hodge_2),
        ),
    }


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 682 source pin changed: {path}")

    literals, metric_rows = finite_metric_corpus()
    metric_axiom_failures = 0
    reconstruction_failures = 0
    metric_entries = orbital_coordinates = 0
    for order, _, matrix in metric_rows:
        metric_axiom_failures += metric_axioms(matrix)
        table = dihedral_orbital_table(matrix)
        reconstruction_failures += reconstruct_dihedral_metric(order, table) != matrix
        metric_entries += order * order
        orbital_coordinates += len(table)
    diameter_fibres, diameter_collisions = observer_partition(
        metric_rows, lambda matrix: max(upper(matrix)),
    )
    profile_fibres, profile_collisions = observer_partition(
        metric_rows, lambda matrix: tuple(sorted(upper(matrix))),
    )
    orbital_fibres, orbital_collisions = observer_partition(
        metric_rows, dihedral_orbital_table,
    )
    profile_witness = choose_metric_collision(metric_rows)
    line_metric = tuple(tuple(abs(i - j) for j in range(4)) for i in range(4))
    noninvariant = seal(NonInvariantControl(
        action="C4 rotation on four labelled points",
        metric=line_metric,
        conflicting_pairs=((0, 1), (0, 3)),
        common_declared_orbital=1,
        conflicting_values=(line_metric[0][1], line_metric[0][3]),
        orbital_compression_rejected=not dihedral_orbital_consistent(line_metric),
        digest="",
    ))

    chain_panels = chain_failures = positive_failures = equivariance_failures = 0
    adjoint_failures = self_adjoint_failures = dirac_failures = 0
    chain_reconstruction_failures = harmonic_failures = 0
    chain_entries = chain_coordinates = zero_panels = nonzero_panels = 0
    incidence_options = {}
    for order in range(3, 9):
        rotation = rotation_matrix(order)
        for vertex_scale, edge_scale, face_scale, coefficient in product(
                range(3), range(3), range(1, 3), range(3)):
            panel = chain_panel(
                order, vertex_scale, edge_scale, face_scale, coefficient,
            )
            chain_panels += 1
            metric_0, metric_1, metric_2 = panel["metrics"]
            d1, d2 = panel["boundaries"]
            d1_adjoint, d2_adjoint = panel["adjoints"]
            Hodge_0, Hodge_1, Hodge_2 = panel["Hodge"]
            chain_failures += q675.matmul(d1, d2) != q675.zeros(order, 1)
            positive_failures += sum(not q675.leading_positive(metric)
                                     for metric in panel["metrics"])
            equivariance = (
                equivariant_square(metric_0, rotation),
                equivariant_square(metric_1, rotation),
                q675.matmul(rotation, d1) == q675.matmul(d1, rotation),
                q675.matmul(rotation, d2) == d2,
                equivariant_square(d1_adjoint, rotation),
                q675.matmul(d2_adjoint, rotation) == d2_adjoint,
                equivariant_square(Hodge_0, rotation),
                equivariant_square(Hodge_1, rotation),
                True,
            )
            equivariance_failures += sum(not value for value in equivariance)
            adjoint_failures += (
                adjoint(d1_adjoint, metric_0, metric_1) != d1
            )
            adjoint_failures += (
                adjoint(d2_adjoint, metric_1, metric_2) != d2
            )
            self_adjoint_failures += not self_adjoint(Hodge_0, metric_0)
            self_adjoint_failures += not self_adjoint(Hodge_1, metric_1)
            self_adjoint_failures += not self_adjoint(Hodge_2, metric_2)
            # (d+d^dagger)^2 has these diagonal blocks; off-diagonal terms
            # vanish exactly by d1*d2=0 and its adjoint.
            dirac_failures += q675.matmul(d1, d2) != q675.zeros(order, 1)
            dirac_failures += q675.matmul(d2_adjoint, d1_adjoint) != q675.zeros(1, order)
            regular_matrices = (
                metric_0, metric_1, d1, d1_adjoint, Hodge_0, Hodge_1,
            )
            chain_reconstruction_failures += sum(
                not regular_orbital_consistent(matrix)
                for matrix in regular_matrices
            )
            chain_reconstruction_failures += len({row[0] for row in d2}) != 1
            chain_reconstruction_failures += len(set(d2_adjoint[0])) != 1
            chain_reconstruction_failures += len(metric_2) != 1 or len(Hodge_2) != 1
            expected_harmonic = (1, 1, 1) if coefficient == 0 else (1, 0, 0)
            harmonic_failures += panel["harmonic"] != expected_harmonic
            zero_panels += coefficient == 0
            nonzero_panels += coefficient != 0
            chain_entries += 6 * order * order + 2 * order + 2
            chain_coordinates += 6 * order + 4
            incidence_options[(order, vertex_scale, edge_scale, face_scale,
                               coefficient)] = panel

    left = incidence_options[(3, 0, 0, 1, 0)]
    right = incidence_options[(3, 0, 0, 1, 1)]
    incidence_witness = seal(IncidenceWitness(
        polygon_order=3,
        vertex_metric_scale=0,
        edge_metric_scale=0,
        face_metric_scale=1,
        left_face_coefficient=0,
        right_face_coefficient=1,
        same_degreewise_metrics=left["metrics"] == right["metrics"],
        same_lower_incidence=left["boundaries"][0] == right["boundaries"][0],
        left_Hodge_one=encoded(left["Hodge"][1]),
        right_Hodge_one=encoded(right["Hodge"][1]),
        left_harmonic_dimensions=left["harmonic"],
        right_harmonic_dimensions=right["harmonic"],
        higher_incidence_changes_harmonic_object=(
            left["harmonic"] != right["harmonic"]
        ),
        digest="",
    ))
    coefficient_left = incidence_options[(3, 0, 0, 1, 1)]
    coefficient_right = incidence_options[(3, 0, 0, 1, 2)]
    coefficient_witness = seal(CoefficientWitness(
        polygon_order=3,
        left_face_coefficient=1,
        right_face_coefficient=2,
        same_attachment_support=True,
        same_harmonic_dimensions=(
            coefficient_left["harmonic"] == coefficient_right["harmonic"]
        ),
        Hodge_operators_distinct=(
            coefficient_left["Hodge"] != coefficient_right["Hodge"]
        ),
        left_Hodge_two=encoded(coefficient_left["Hodge"][2]),
        right_Hodge_two=encoded(coefficient_right["Hodge"][2]),
        digest="",
    ))
    chain_reconstruction_checks = chain_panels * 10
    equivariance_checks = chain_panels * 9
    checks = (
        len(literals) == 480,
        len(metric_rows) == 275,
        metric_axiom_failures == 0,
        reconstruction_failures == 0,
        metric_entries == 21011,
        orbital_coordinates == 1416,
        diameter_collisions > 0,
        profile_collisions > 0,
        orbital_collisions == 0,
        profile_witness.same_unlabelled_profile,
        profile_witness.orbital_tables_distinct,
        noninvariant.orbital_compression_rejected,
        chain_panels == 324,
        chain_failures == 0,
        positive_failures == 0,
        equivariance_failures == 0,
        adjoint_failures == 0,
        self_adjoint_failures == 0,
        dirac_failures == 0,
        chain_reconstruction_failures == 0,
        harmonic_failures == 0,
        zero_panels == 108,
        nonzero_panels == 216,
        incidence_witness.higher_incidence_changes_harmonic_object,
        coefficient_witness.same_harmonic_dimensions,
        coefficient_witness.Hodge_operators_distinct,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        finite_metric_grammar={
            "sets": "C_n for 3 <= n <= 10",
            "action": "dihedral action on each cyclic set",
            "weights": "all values in {1,2,3} on undirected Cayley distance classes",
            "metric": "shortest-path closure of the complete Cayley weight kernel",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        raw_Cayley_weight_assignments=len(literals),
        realized_invariant_metrics=len(metric_rows),
        invariant_metric_axiom_failures=metric_axiom_failures,
        invariant_metric_matrix_entries=metric_entries,
        invariant_metric_orbital_coordinates=orbital_coordinates,
        orbital_reconstruction_checks=len(metric_rows),
        orbital_reconstruction_failures=reconstruction_failures,
        diameter_observer_fibres=diameter_fibres,
        diameter_collision_fibres=diameter_collisions,
        unlabelled_profile_observer_fibres=profile_fibres,
        unlabelled_profile_collision_fibres=profile_collisions,
        orbital_observer_fibres=orbital_fibres,
        orbital_collision_fibres=orbital_collisions,
        selected_profile_collision=profile_witness,
        noninvariant_control=noninvariant,
        chain_grammar={
            "carriers": "rotational n-gons with one declared 2-cell, 3 <= n <= 8",
            "degree_metrics": "G_0=I+aL, G_1=I+bL, G_2=(c)",
            "parameters": "a,b in {0,1,2}; c in {1,2}; face coefficient k in {0,1,2}",
            "incidence": "d_1 is the oriented polygon boundary and d_2=k times its edge cycle",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        metric_chain_panels=chain_panels,
        chain_square_checks=chain_panels,
        chain_square_failures=chain_failures,
        positive_degree_metric_checks=chain_panels * 3,
        positive_degree_metric_failures=positive_failures,
        equivariance_checks=equivariance_checks,
        equivariance_failures=equivariance_failures,
        adjoint_involution_checks=chain_panels * 2,
        adjoint_involution_failures=adjoint_failures,
        Hodge_self_adjoint_checks=chain_panels * 3,
        Hodge_self_adjoint_failures=self_adjoint_failures,
        Dirac_square_checks=chain_panels * 2,
        Dirac_square_failures=dirac_failures,
        chain_orbital_reconstruction_checks=chain_reconstruction_checks,
        chain_orbital_reconstruction_failures=chain_reconstruction_failures,
        chain_literal_matrix_entries=chain_entries,
        chain_orbital_coordinates=chain_coordinates,
        harmonic_dimension_checks=chain_panels,
        harmonic_dimension_failures=harmonic_failures,
        zero_attachment_panels=zero_panels,
        nonzero_attachment_panels=nonzero_panels,
        incidence_witness=incidence_witness,
        coefficient_witness=coefficient_witness,
        invariant_kernel_without_action_claimed=False,
        degreewise_metrics_called_incidence_complete=False,
        cell_dimension_called_fixed_semantic_type=False,
        face_holonomy_linearized_without_representation=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "declared-isometric-symmetry-compresses-distance-and-quadratic-"
            "kernels-exactly-to-orbitals-while-incidence-and-degreewise-"
            "metrics-jointly-derive-adjoints-Hodge-operators-and-harmonic-fibres"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "finite_metric_grammar_candidate_free": report.finite_metric_grammar["candidate"] is None,
        "chain_grammar_candidate_free": report.chain_grammar["candidate"] is None,
        "all_invariant_metrics_valid": report.invariant_metric_axiom_failures == 0,
        "orbital_metric_reconstruction_exact": report.orbital_reconstruction_failures == 0,
        "unlabelled_profile_lossy": report.unlabelled_profile_collision_fibres > 0,
        "orbital_observer_conservative": report.orbital_collision_fibres == 0,
        "noninvariant_control_rejected": report.noninvariant_control.orbital_compression_rejected,
        "chain_complexes_exact": report.chain_square_failures == 0,
        "degree_metrics_positive": report.positive_degree_metric_failures == 0,
        "all_derived_operators_equivariant": report.equivariance_failures == 0,
        "adjoints_involutive": report.adjoint_involution_failures == 0,
        "Hodge_self_adjoint": report.Hodge_self_adjoint_failures == 0,
        "Dirac_squares_to_Hodge": report.Dirac_square_failures == 0,
        "chain_orbital_reconstruction_exact": report.chain_orbital_reconstruction_failures == 0,
        "harmonic_dimensions_exact": report.harmonic_dimension_failures == 0,
        "higher_incidence_matters": report.incidence_witness.higher_incidence_changes_harmonic_object,
        "attachment_coefficient_matters": report.coefficient_witness.Hodge_operators_distinct,
        "no_action_free_orbital_claim": not report.invariant_kernel_without_action_claimed,
        "metrics_not_incidence_complete": not report.degreewise_metrics_called_incidence_complete,
        "no_fixed_dimension_ontology": not report.cell_dimension_called_fixed_semantic_type,
        "no_unrepresented_holonomy_linearization": not report.face_holonomy_linearized_without_representation,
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
        report.orbital_reconstruction_failures == 0,
        report.chain_orbital_reconstruction_failures == 0,
        report.harmonic_dimension_failures == 0,
        report.metric_chain_panels == 324,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 682 orbital derived metrics")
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
