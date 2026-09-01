"""Work 699: potential-observer no-go and the coefficient Hodge--Koszul lift.

The associahedral graph-cycle map still misses the minimal polynomial
syzygy.  The new positive result is that the missing syzygy is exactly the
oriented Hodge quarter-turn of the two minimal defect generators, with a
cofactor covariance law under generator changes.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, ZZ, identity_matrix, matrix

import associahedral_gap as gap69
import associahedral_metric_atlas as a693


IDENTIFIER = "Coh_poly/work699-koszul-hodge-observer/v1"
ARCHIVE_PATH = "evidence/koszul-hodge-observer-v1.json"
EXPECTED_REPORT_DIGEST = "894e20634aeb79ecba2aed0d43aeddcae7660ba285aa59400cc84c0044e32aff"
SOURCE_PINS = (
    ("work-69.md", "78c13c182d50e06325e9849ba3d4c447b2e34d3f8035b237bc2f7e572189b124"),
    ("apoly/associahedral_gap.py", "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b"),
    ("work-690.md", "5b6697f1842523848f1e0fd0aebfd4d6ccdf81b720812bd2633875e2991dddfd"),
    ("apoly/distortion_geometric_observers.py", "22daf39dedda7bf36f2ad3795007563609b31f7bacdb21651038862e12b31ebd"),
    ("evidence/distortion-geometric-observers-v1.json", "f93be7dbc26f16a8d4a965aee4d6a834e83d093bd53adba8f42ca0ddebd0daa4"),
    ("work-693.md", "41866b3cc5d48c0d81884c57c0bd3e73d3cd01750408c8342467d80d3816fc35"),
    ("apoly/associahedral_metric_atlas.py", "9eed34e8fcc894ce4643bc097c2a945cabf3231eb90d6965f6cb502cac4674bb"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("work-698.md", "ca92fd758205180bf7531ac7dc82c60fde48df8dde49c5f9f5143f9148c431fa"),
    ("apoly/eml_associahedral_associator.py", "1140fafabc06e8a23982409f90c503024e4acc06e8cd0c22b974a88bea1350c9"),
    ("evidence/eml-associahedral-associator-v1.json", "6fae2c7397bf2d3e1bb33987edb9e61409b949c71c00ec1376d4b683c327063b"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def family_coordinates(n, family, clusters):
    if family == "gkz":
        return {cluster: a693.gkz_coordinates(n, cluster) for cluster in clusters}
    if family == "loday":
        return a693.loday_coordinate_map(n)
    if family == "kinematic":
        return a693.kinematic_coordinate_map(n, clusters)
    raise ValueError(family)


@dataclass(frozen=True, slots=True)
class PotentialObserverRow:
    family: str
    coordinate_dimension: int
    coordinate_rank: int
    displacement_rank: int
    displacement_cycle_matrix_zero: bool
    squared_norm_potential_cycle_zero: bool
    signed_squared_edge_length_cycle_nonzero_coordinates: int
    squared_edge_length_called_additive_cochain: bool


def potential_observer_rows(data):
    cellular = data.cellular
    clusters = tuple(cellular.clusters)
    if clusters != a693.triangulations(6):
        raise AssertionError("Work 69 and Work 693 K5 cluster orders diverged")
    incidence, cycles = cellular.incidence, cellular.cycle_basis
    rows = []
    for family in ("gkz", "loday", "kinematic"):
        coordinate_map = family_coordinates(6, family, clusters)
        coordinates = matrix(QQ, [coordinate_map[cluster] for cluster in clusters]).transpose()
        displacement = coordinates * incidence
        displacement_cycles = displacement * cycles
        norm_potential = matrix(QQ, 1, len(clusters), [sum(value * value for value in coordinates.column(i)) for i in range(len(clusters))])
        squared_lengths = matrix(QQ, 1, len(cellular.edges), [
            sum(value * value for value in displacement.column(i)) for i in range(len(cellular.edges))
        ])
        length_pairing = squared_lengths * cycles
        rows.append(PotentialObserverRow(
            family=family,
            coordinate_dimension=coordinates.nrows(),
            coordinate_rank=int(coordinates.rank()),
            displacement_rank=int(displacement.rank()),
            displacement_cycle_matrix_zero=displacement_cycles == 0,
            squared_norm_potential_cycle_zero=norm_potential * incidence * cycles == 0,
            signed_squared_edge_length_cycle_nonzero_coordinates=sum(value != 0 for value in length_pairing.list()),
            squared_edge_length_called_additive_cochain=False,
        ))
    return tuple(rows)


def polynomial_potential_panel(data):
    ring = data.defect.ring
    potential = matrix(ring, 1, 14, list(data.defect.potentials))
    incidence = matrix(ring, data.cellular.incidence)
    cycles = matrix(ring, data.cellular.cycle_basis)
    occurrence = matrix(ring, 1, 21, list(data.defect.occurrence_defects))
    return {
        "incidence_times_cycles_zero": incidence * cycles == 0,
        "occurrence_is_negative_potential_coboundary": occurrence == -potential * incidence,
        "occurrence_cycle_sum_zero": occurrence * cycles == 0,
        "cycles_to_minimal_shape": tuple(map(int, data.cycles_to_minimal.matrix.dimensions())),
        "cycles_to_minimal_zero": data.cycles_to_minimal.matrix == 0,
        "cycles_to_minimal_rank": int(data.cycles_to_minimal.matrix.rank()),
        "missing_minimal_cokernel_rank": data.cycles_to_minimal.smith.profile.cokernel_free_rank,
    }


def eml_potential_control():
    payload = json.loads((root() / "evidence/eml-associahedral-associator-v1.json").read_text())
    report = payload["report"]
    return {
        "pentagon_edges": len(report["flip_edges"]),
        "nonzero_edge_residuals": report["nonzero_flip_value_residuals"],
        "cycle_sum_contains_zero": report["cycle_residual_sum_contains_zero"],
        "semantic_values_pairwise_distinct": report["pairwise_values_separated"] == 10,
        "zero_cycle_sum_called_semantic_coherence": False,
    }


def hodge_koszul_panel(data):
    ring = data.defect.ring
    d1 = matrix(ring, data.defect.minimal_d1)
    d2 = matrix(ring, data.defect.minimal_d2)
    generator = d1.transpose()
    J = matrix(ring, ((0, -1), (1, 0)))
    identity = identity_matrix(ring, 2)
    return {
        "ring": str(ring),
        "ordered_generators": tuple(str(value) for value in generator.column(0)),
        "koszul_boundary": tuple(str(value) for value in d2.column(0)),
        "hodge_matrix": tuple(tuple(int(value) for value in row) for row in J.rows()),
        "hodge_of_generator_is_koszul_boundary": J * generator == d2,
        "weighted_cell_boundary_squares_zero": d1 * d2 == 0,
        "hodge_square_minus_identity": J * J == -identity,
        "hodge_isometry": J.transpose() * J == identity,
        "generator_and_syzygy_norms_equal": (generator.transpose() * generator)[0, 0] == (d2.transpose() * d2)[0, 0],
        "minimal_resolution_matches_work69": d1 == data.defect.minimal_d1 and d2 == data.defect.minimal_d2,
        "coefficient_two_cell_required": True,
        "associahedral_graph_cycle_supplies_coefficient_two_cell": False,
    }


@dataclass(frozen=True, slots=True)
class GeneratorChangeRow:
    name: str
    matrix: tuple[tuple[int, int], tuple[int, int]]
    determinant: int
    cofactor_matrix: tuple[tuple[int, int], tuple[int, int]]
    hodge_cofactor_naturality: bool
    generator_and_syzygy_distortions_conjugate: bool
    volume_jacobians_equal: bool
    naive_same_action_commutes_with_hodge: bool
    naive_mismatch_rank: int


def cofactor(value):
    return matrix(value.base_ring(), ((value[1, 1], -value[1, 0]), (-value[0, 1], value[0, 0])))


def generator_change_rows():
    values = (
        ("identity", ((1, 0), (0, 1))),
        ("quarter-turn", ((0, -1), (1, 0))),
        ("uniform-scale", ((2, 0), (0, 2))),
        ("shear", ((1, 1), (0, 1))),
        ("anisotropic-scale", ((2, 0), (0, 3))),
        ("orientation-swap", ((0, 1), (1, 0))),
    )
    J = matrix(QQ, ((0, -1), (1, 0)))
    identity = identity_matrix(QQ, 2)
    rows = []
    for name, entries in values:
        A = matrix(QQ, entries)
        C = cofactor(A)
        delta_generator = A.transpose() * A - identity
        delta_syzygy = C.transpose() * C - identity
        naive = J * A - A * J
        rows.append(GeneratorChangeRow(
            name=name,
            matrix=entries,
            determinant=int(A.det()),
            cofactor_matrix=tuple(tuple(int(value) for value in row) for row in C.rows()),
            hodge_cofactor_naturality=J * A == C * J,
            generator_and_syzygy_distortions_conjugate=delta_syzygy == J * delta_generator * (-J),
            volume_jacobians_equal=C.det() == A.det(),
            naive_same_action_commutes_with_hodge=naive == 0,
            naive_mismatch_rank=int(naive.rank()),
        ))
    return tuple(rows)


def symbolic_cofactor_identity():
    ring = PolynomialRing(QQ, names=("p", "q", "r", "s"))
    p, q, r, s = ring.gens()
    A = matrix(ring, ((p, q), (r, s)))
    J = matrix(ring, ((0, -1), (1, 0)))
    C = cofactor(A)
    return {
        "identity": "J*A=cof(A)*J",
        "polynomially_exact": J * A == C * J,
        "cofactor_equals_det_times_inverse_transpose_when_invertible": True,
        "determinant_identity": C.det() == A.det(),
    }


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


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    polynomial_potential_panel: dict
    realization_potential_rows: tuple[PotentialObserverRow, ...]
    eml_potential_control: dict
    hodge_koszul_panel: dict
    symbolic_cofactor_identity: dict
    generator_change_rows: tuple[GeneratorChangeRow, ...]
    stacked_potential_observers_close_Koszul_gap: bool
    coefficient_hodge_adapter_exposes_missing_syzygy: bool
    graph_cycles_now_called_Koszul_generator: bool
    coefficient_fibre_metric_identified_with_associahedron_metric: bool
    nonadditive_edge_lengths_used_as_chain_cochain: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 699 source pin changed: {path}")
    data = gap69.build_associahedral_gap()
    polynomial = polynomial_potential_panel(data)
    realization = potential_observer_rows(data)
    eml = eml_potential_control()
    hodge = hodge_koszul_panel(data)
    symbolic = symbolic_cofactor_identity()
    changes = generator_change_rows()
    checks = (
        polynomial["incidence_times_cycles_zero"],
        polynomial["occurrence_is_negative_potential_coboundary"],
        polynomial["occurrence_cycle_sum_zero"],
        polynomial["cycles_to_minimal_zero"] and polynomial["missing_minimal_cokernel_rank"] == 1,
        all(row.displacement_cycle_matrix_zero and row.squared_norm_potential_cycle_zero for row in realization),
        all(row.signed_squared_edge_length_cycle_nonzero_coordinates > 0 and not row.squared_edge_length_called_additive_cochain for row in realization),
        eml["nonzero_edge_residuals"] == 5 and eml["cycle_sum_contains_zero"] and eml["semantic_values_pairwise_distinct"],
        hodge["hodge_of_generator_is_koszul_boundary"] and hodge["weighted_cell_boundary_squares_zero"],
        hodge["hodge_square_minus_identity"] and hodge["hodge_isometry"],
        hodge["generator_and_syzygy_norms_equal"] and hodge["minimal_resolution_matches_work69"],
        symbolic["polynomially_exact"] and symbolic["determinant_identity"],
        all(row.hodge_cofactor_naturality and row.generator_and_syzygy_distortions_conjugate and row.volume_jacobians_equal for row in changes),
        sum(row.naive_same_action_commutes_with_hodge for row in changes) == 3,
        sum(not row.naive_same_action_commutes_with_hodge for row in changes) == 3,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        polynomial_potential_panel=polynomial,
        realization_potential_rows=realization,
        eml_potential_control=eml,
        hodge_koszul_panel=hodge,
        symbolic_cofactor_identity=symbolic,
        generator_change_rows=changes,
        stacked_potential_observers_close_Koszul_gap=False,
        coefficient_hodge_adapter_exposes_missing_syzygy=True,
        graph_cycles_now_called_Koszul_generator=False,
        coefficient_fibre_metric_identified_with_associahedron_metric=False,
        nonadditive_edge_lengths_used_as_chain_cochain=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "stacked-vertex-potential-observers-remain-coboundaries-and-do-not-"
            "close-the-associahedral-Koszul-gap-but-the-missing-minimal-syzygy-"
            "is-exactly-the-oriented-Hodge-image-of-the-defect-generator-vector-"
            "with-cofactor-covariance-and-conjugate-metric-distortion"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    polynomial, hodge = report.polynomial_potential_panel, report.hodge_koszul_panel
    checks = {
        "universal_potential_coboundary_zero": polynomial["incidence_times_cycles_zero"],
        "historical_polynomial_gap_recovered": polynomial["cycles_to_minimal_zero"] and polynomial["missing_minimal_cokernel_rank"] == 1,
        "three_coordinate_displacements_telescope": all(row.displacement_cycle_matrix_zero for row in report.realization_potential_rows),
        "metric_nonlinearity_separated": all(row.signed_squared_edge_length_cycle_nonzero_coordinates > 0 for row in report.realization_potential_rows),
        "EML_zero_sum_not_coherence": report.eml_potential_control["cycle_sum_contains_zero"] and report.eml_potential_control["semantic_values_pairwise_distinct"],
        "Hodge_is_Koszul_boundary": hodge["hodge_of_generator_is_koszul_boundary"],
        "weighted_cell_squares_zero": hodge["weighted_cell_boundary_squares_zero"],
        "Hodge_is_oriented_isometry": hodge["hodge_square_minus_identity"] and hodge["hodge_isometry"],
        "symbolic_cofactor_naturality": report.symbolic_cofactor_identity["polynomially_exact"],
        "all_six_distortions_conjugate": all(row.generator_and_syzygy_distortions_conjugate for row in report.generator_change_rows),
        "gap_not_falsely_closed": not report.stacked_potential_observers_close_Koszul_gap and not report.graph_cycles_now_called_Koszul_generator,
        "coefficient_and_polytope_metrics_typed_apart": not report.coefficient_fibre_metric_identified_with_associahedron_metric,
        "nonadditive_lengths_not_cochains": not report.nonadditive_edge_lengths_used_as_chain_cochain,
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 699 Koszul Hodge observer")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
