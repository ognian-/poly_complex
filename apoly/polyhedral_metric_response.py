"""Work 678: polyhedral boundary response and transported Hodge metrics."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path

from . import quadratic_residual_fold as q675
from . import singular_harmonic_metric_fold as q677


IDENTIFIER = "Coh_poly/work678-polyhedral-metric-response/v1"
ARCHIVE_PATH = "evidence/polyhedral-metric-response-v1.json"
EXPECTED_REPORT_DIGEST = "36b62dd72d93a546e6e3a41970c3e79bf8a3e5280198c05e5f9263b4fed60656"
SOURCE_PINS = (
    ("work-677.md", "ab756758d3e9a09391b4050b7adc9e252c718bd552c6677976a0ec46903272c8"),
    ("apoly/singular_harmonic_metric_fold.py", "1cf4434e34751dbac25cdaea6b65626c953f63455b27b4a31deb8094831e6442"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
    ("work-8.md", "d184ea045c01c19876c05969f32df5cd3f9a2465b4f523e611abb03b86fb4012"),
    ("work-176.md", "cdc10130cc689780de315d8cce1ac8cadf422070e9c0b39f8b71939f21fbdb38"),
    ("work-616.md", "dc77289557da0a25f5a6b679f944732c5e6e94ed0e89a9aeb89b21282ba6c599"),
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


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def diagonal(values):
    values = tuple(Fraction(value) for value in values)
    return tuple(tuple(values[i] if i == j else Fraction(0) for j in range(len(values)))
                 for i in range(len(values)))


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Fraction(0))


def reorder(a, indices):
    return tuple(tuple(a[i][j] for j in indices) for i in indices)


def schur_response(a, retained):
    retained = tuple(retained)
    eliminated = tuple(i for i in range(len(a)) if i not in retained)
    permuted = reorder(a, retained + eliminated)
    if not eliminated:
        return permuted, None
    package = q677.generalized_package(permuted, len(retained))
    if not package["range_condition"]:
        raise AssertionError("PSD response failed range condition")
    return package["effective"], package


def graph_incidence(vertex_count, edges):
    result = [[Fraction(0) for _ in edges] for _ in range(vertex_count)]
    for edge_index, (u, v) in enumerate(edges):
        result[u][edge_index] = Fraction(-1)
        result[v][edge_index] = Fraction(1)
    return tuple(tuple(row) for row in result)


def graph_laplacian(vertex_count, edges, conductances):
    incidence = graph_incidence(vertex_count, edges)
    return q675.matmul(incidence, q675.matmul(diagonal(conductances), q675.transpose(incidence)))


def graph_fixtures():
    rows = []
    for edge_count in range(2, 9):
        edges = tuple((i, i + 1) for i in range(edge_count))
        patterns = (
            tuple(1 for _ in edges),
            tuple(1 + i % 2 for i in range(edge_count)),
            tuple(i + 1 for i in range(edge_count)),
        )
        for pattern_index, weights in enumerate(patterns):
            rows.append((f"path-{edge_count}-w{pattern_index}", edge_count + 1, edges, weights, (0, edge_count), "path"))
    for leaves in range(3, 7):
        edges = tuple((0, i) for i in range(1, leaves + 1))
        for pattern_index, weights in enumerate((
            tuple(1 for _ in edges),
            tuple(i for i in range(1, leaves + 1)),
        )):
            rows.append((f"star-{leaves}-w{pattern_index}", leaves + 1, edges, weights, tuple(range(1, leaves + 1)), "star"))
    for n in range(4, 8):
        edges = tuple((i, (i + 1) % n) for i in range(n))
        rows.append((f"cycle-{n}", n, edges, tuple(1 + i % 3 for i in range(n)), (0, n // 2), "cycle"))
    return tuple(rows)


def effective_resistance(laplacian, i, j):
    pinv = q677.pseudo_inverse(laplacian)
    vector = tuple(Fraction((k == i) - (k == j)) for k in range(len(laplacian)))
    return q675.quad(pinv, vector)


def morse_cancel(matrix, row, col):
    pivot = matrix[row][col]
    if pivot not in (1, -1):
        raise ValueError("unit Morse pivot required")
    surviving_rows = tuple(i for i in range(len(matrix)) if i != row)
    surviving_cols = tuple(j for j in range(len(matrix[0])) if j != col)
    return tuple(tuple(
        matrix[i][j] - matrix[i][col] * matrix[row][j] / pivot
        for j in surviving_cols
    ) for i in surviving_rows), surviving_rows, surviving_cols


def collapse_path_incidence(edge_count):
    edges = tuple((i, i + 1) for i in range(edge_count))
    current = graph_incidence(edge_count + 1, edges)
    row_labels = list(range(edge_count + 1))
    col_labels = list(range(edge_count))
    while len(row_labels) > 2:
        row = next(i for i, label in enumerate(row_labels) if label not in (0, edge_count))
        col = next(j for j in range(len(col_labels)) if current[row][j])
        reduced, surviving_rows, surviving_cols = morse_cancel(current, row, col)
        row_labels = [row_labels[i] for i in surviving_rows]
        col_labels = [col_labels[j] for j in surviving_cols]
        current = reduced
    return current


def simplicial_complex(maximal_faces):
    maximal_faces = tuple(tuple(sorted(face)) for face in maximal_faces)
    maximum = max(len(face) for face in maximal_faces) - 1
    faces = {}
    for dimension in range(maximum + 1):
        faces[dimension] = tuple(sorted({
            subset
            for facet in maximal_faces
            for subset in combinations(facet, dimension + 1)
        }))
    boundaries = {}
    for dimension in range(1, maximum + 1):
        lower_index = {face: i for i, face in enumerate(faces[dimension - 1])}
        result = [[Fraction(0) for _ in faces[dimension]] for _ in faces[dimension - 1]]
        for j, face in enumerate(faces[dimension]):
            for removed in range(dimension + 1):
                lower = face[:removed] + face[removed + 1:]
                result[lower_index[lower]][j] = Fraction(-1 if removed % 2 else 1)
        boundaries[dimension] = tuple(tuple(row) for row in result)
    return faces, boundaries


def hodge(boundaries, dimensions, grams=None):
    maximum = len(dimensions) - 1
    if grams is None:
        grams = {k: q675.identity(dimensions[k]) for k in range(maximum + 1)}
    result = {}
    for k in range(maximum + 1):
        lap = q675.zeros(dimensions[k], dimensions[k])
        if k + 1 in boundaries:
            dnext = boundaries[k + 1]
            adjoint = q675.matmul(q675.inverse(grams[k + 1]), q675.matmul(q675.transpose(dnext), grams[k]))
            lap = q675.madd(lap, q675.matmul(dnext, adjoint))
        if k in boundaries:
            d = boundaries[k]
            adjoint = q675.matmul(q675.inverse(grams[k]), q675.matmul(q675.transpose(d), grams[k - 1]))
            lap = q675.madd(lap, q675.matmul(adjoint, d))
        result[k] = lap
    return result


def shear(n, seed):
    result = [list(row) for row in q675.identity(n)]
    if n > 1:
        result[0][1] = Fraction(1 + seed % 2)
    return tuple(tuple(row) for row in result)


def transformed_chain(boundaries, dimensions):
    transforms = {k: shear(dimensions[k], k) for k in range(len(dimensions))}
    transformed = {}
    for k, d in boundaries.items():
        transformed[k] = q675.matmul(q675.inverse(transforms[k - 1]), q675.matmul(d, transforms[k]))
    grams = {k: q675.matmul(q675.transpose(f), f) for k, f in transforms.items()}
    return transforms, transformed, grams


def square_subdivision_control():
    native_edges = ((0, 1), (1, 2), (2, 3), (0, 3))
    refined_edges = ((0, 1), (1, 2), (0, 2), (2, 3), (0, 3))
    d1_native = graph_incidence(4, native_edges)
    d1_refined = graph_incidence(4, refined_edges)
    d2_native = q675.matrix(((1,), (1,), (1,), (-1,)))
    d2_refined = q675.matrix(((1, 0), (1, 0), (-1, 1), (0, 1), (0, -1)))
    t0 = q675.identity(4)
    t1 = q675.matrix(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    t2 = q675.matrix(((1,), (1,)))
    chain_checks = (
        q675.matmul(d1_refined, t1) == q675.matmul(t0, d1_native),
        q675.matmul(d2_refined, t2) == q675.matmul(t1, d2_native),
    )
    native_hodge_2 = q675.matmul(q675.transpose(d2_native), d2_native)
    refined_hodge_2 = q675.matmul(q675.transpose(d2_refined), d2_refined)
    hodge_square = q675.matmul(refined_hodge_2, t2) == q675.matmul(t2, native_hodge_2)
    pulled_gram = q675.matmul(q675.transpose(t2), t2)
    hv_basis = q675.matrix(((1, 1), (1, -1)))
    split_gram = q675.matmul(q675.transpose(hv_basis), hv_basis)
    residual = q675.quadratic_package(split_gram, 1)
    return {
        "chain_checks": chain_checks,
        "hodge_square": hodge_square,
        "pulled_gram": pulled_gram,
        "split_gram": split_gram,
        "residual": residual,
        "native_hodge": native_hodge_2,
        "refined_hodge": refined_hodge_2,
    }


@dataclass(frozen=True, slots=True)
class PathCollapseWitness:
    edge_count: int
    conductances: tuple[int, ...]
    morse_incidence: tuple
    unit_coarse_conductance: tuple[int, int]
    effective_conductance: tuple[int, int]
    total_resistance: tuple[int, int]
    source_effective_resistance: tuple[int, int]
    coarse_unit_effective_resistance: tuple[int, int]
    topological_collapse_exact: bool
    unit_metric_response_exact: bool
    transferred_metric_response_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SubdivisionWitness:
    chain_squares: int
    chain_failures: int
    top_chain_gram: tuple
    top_energy_scale: tuple[int, int]
    unit_hodge_square: bool
    retained_metric: tuple
    vertical_metric: tuple
    coupling: tuple
    residual_reconstruction_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    graph_fixtures: int
    graph_boundary_energy_checks: int
    graph_boundary_energy_failures: int
    graph_response_reconstruction_checks: int
    graph_response_reconstruction_failures: int
    graph_effective_resistance_checks: int
    graph_effective_resistance_failures: int
    graph_nested_elimination_checks: int
    graph_nested_elimination_failures: int
    path_morse_collapses: int
    path_morse_incidence_failures: int
    path_unit_metric_mismatches: int
    path_transferred_metric_failures: int
    simplicial_complexes: int
    cellular_chain_square_checks: int
    cellular_chain_square_failures: int
    Hodge_nullity_checks: int
    Hodge_nullity_failures: int
    retained_Hodge_response_checks: int
    retained_Hodge_response_failures: int
    transported_Hodge_checks: int
    transported_Hodge_failures: int
    unit_presentation_moment_changes: int
    subdivision_chain_checks: int
    subdivision_chain_failures: int
    subdivision_unit_Hodge_failures: int
    path_witness: PathCollapseWitness
    subdivision_witness: SubdivisionWitness
    corpus_digest: str
    Morse_and_metric_reduction_identified: bool
    boundary_response_called_homotopy_invariant: bool
    transported_metric_required: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 678 source pin changed: {path}")
    graph_rows = graph_fixtures()
    energy_checks = energy_failures = response_failures = resistance_checks = resistance_failures = 0
    nested_checks = nested_failures = morse_collapses = morse_failures = unit_mismatches = transfer_failures = 0
    path_witness = None
    for fixture_index, (identifier, vertices, edges, conductances, boundary, kind) in enumerate(graph_rows):
        lap = graph_laplacian(vertices, edges, conductances)
        response, package = schur_response(lap, boundary)
        response_failures += package["reconstructed"] != reorder(lap, tuple(boundary) + tuple(i for i in range(vertices) if i not in boundary))
        for shift in range(5):
            values = tuple(Fraction(((fixture_index + shift + i) % 5) - 2) for i in range(len(boundary)))
            av = tuple(-value for value in q677.column_values(package["coupling"], values))
            full = values + av
            energy_checks += 1
            energy_failures += q675.quad(reorder(lap, tuple(boundary) + tuple(i for i in range(vertices) if i not in boundary)), full) != q675.quad(response, values)
        for i in range(len(boundary)):
            for j in range(i + 1, len(boundary)):
                resistance_checks += 1
                resistance_failures += effective_resistance(lap, boundary[i], boundary[j]) != effective_resistance(response, i, j)
        interior = tuple(i for i in range(vertices) if i not in boundary)
        if len(interior) > 1:
            split = len(interior) // 2
            intermediate = tuple(boundary) + interior[:split]
            first, _ = schur_response(lap, intermediate)
            second, _ = schur_response(first, tuple(range(len(boundary))))
            nested_checks += 1
            nested_failures += second != response
        if kind == "path":
            morse_collapses += 1
            collapsed = collapse_path_incidence(len(edges))
            morse_failures += len(collapsed) != 2 or len(collapsed[0]) != 1 or {abs(collapsed[0][0]), abs(collapsed[1][0])} != {Fraction(1)}
            effective_conductance = -response[0][1]
            unit_mismatches += effective_conductance != 1
            expected = Fraction(1, 1) / sum((Fraction(1, c) for c in conductances), Fraction(0))
            transfer_failures += effective_conductance != expected
            if path_witness is None and len(edges) == 4 and len(set(conductances)) == 1:
                source_resistance = effective_resistance(lap, 0, len(edges))
                coarse_unit = q675.matrix(((1, -1), (-1, 1)))
                coarse_resistance = effective_resistance(coarse_unit, 0, 1)
                path_witness = seal(PathCollapseWitness(
                    edge_count=len(edges),
                    conductances=tuple(conductances),
                    morse_incidence=q675.encoded(collapsed),
                    unit_coarse_conductance=(1, 1),
                    effective_conductance=(effective_conductance.numerator, effective_conductance.denominator),
                    total_resistance=(sum(Fraction(1, c) for c in conductances).numerator, sum(Fraction(1, c) for c in conductances).denominator),
                    source_effective_resistance=(source_resistance.numerator, source_resistance.denominator),
                    coarse_unit_effective_resistance=(coarse_resistance.numerator, coarse_resistance.denominator),
                    topological_collapse_exact=True,
                    unit_metric_response_exact=coarse_resistance == source_resistance,
                    transferred_metric_response_exact=effective_conductance == expected,
                    digest="",
                ))
    complex_specs = (
        ("triangle-disk", ((0, 1, 2),)),
        ("two-triangle-disk", ((0, 1, 2), (0, 2, 3))),
        ("triangle-cycle", ((0, 1), (1, 2), (0, 2))),
        ("tetrahedron-sphere", ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))),
        ("five-cycle", ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4))),
    )
    chain_checks = chain_failures = nullity_checks = nullity_failures = 0
    response_checks = response_cell_failures = transport_checks = transport_failures = unit_changes = 0
    for _, maximal in complex_specs:
        faces, boundaries = simplicial_complex(maximal)
        dimensions = tuple(len(faces[k]) for k in range(max(faces) + 1))
        for k in range(2, len(dimensions)):
            chain_checks += 1
            chain_failures += q675.matmul(boundaries[k - 1], boundaries[k]) != q675.zeros(dimensions[k - 2], dimensions[k])
        unit_hodge = hodge(boundaries, dimensions)
        for k, lap in unit_hodge.items():
            betti = dimensions[k]
            if k in boundaries:
                betti -= q675.rank(boundaries[k])
            if k + 1 in boundaries:
                betti -= q675.rank(boundaries[k + 1])
            nullity_checks += 1
            nullity_failures += dimensions[k] - q675.rank(lap) != betti
            if dimensions[k] > 1:
                retained = max(1, dimensions[k] // 2)
                package = q677.generalized_package(lap, retained)
                response_checks += 1
                response_cell_failures += not package["range_condition"] or package["reconstructed"] != lap
        transforms, transformed_boundaries, pulled_grams = transformed_chain(boundaries, dimensions)
        transported_hodge = hodge(transformed_boundaries, dimensions, pulled_grams)
        target_unit_hodge = hodge(transformed_boundaries, dimensions)
        for k in range(len(dimensions)):
            expected = q675.matmul(q675.inverse(transforms[k]), q675.matmul(unit_hodge[k], transforms[k]))
            transport_checks += 1
            transport_failures += transported_hodge[k] != expected
            original_moments = (trace(unit_hodge[k]), trace(q675.matmul(unit_hodge[k], unit_hodge[k])))
            target_moments = (trace(target_unit_hodge[k]), trace(q675.matmul(target_unit_hodge[k], target_unit_hodge[k])))
            unit_changes += original_moments != target_moments
    subdivision = square_subdivision_control()
    subdivision_witness = seal(SubdivisionWitness(
        chain_squares=len(subdivision["chain_checks"]),
        chain_failures=sum(not claim for claim in subdivision["chain_checks"]),
        top_chain_gram=q675.encoded(subdivision["pulled_gram"]),
        top_energy_scale=(subdivision["pulled_gram"][0][0].numerator, subdivision["pulled_gram"][0][0].denominator),
        unit_hodge_square=subdivision["hodge_square"],
        retained_metric=q675.encoded(subdivision["residual"]["effective"]),
        vertical_metric=q675.encoded(subdivision["residual"]["gvv"]),
        coupling=q675.encoded(subdivision["residual"]["coupling"]),
        residual_reconstruction_exact=subdivision["residual"]["reconstructed"] == subdivision["split_gram"],
        digest="",
    ))
    checks = (
        energy_failures == 0,
        response_failures == 0,
        resistance_failures == 0,
        nested_failures == 0,
        morse_failures == 0,
        unit_mismatches > 0,
        transfer_failures == 0,
        chain_failures == 0,
        nullity_failures == 0,
        response_cell_failures == 0,
        transport_failures == 0,
        unit_changes > 0,
        all(subdivision["chain_checks"]),
        not subdivision["hodge_square"],
        subdivision_witness.top_energy_scale == (2, 1),
        subdivision_witness.residual_reconstruction_exact,
        path_witness is not None,
        not path_witness.unit_metric_response_exact,
        path_witness.transferred_metric_response_exact,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        graph_fixtures=len(graph_rows),
        graph_boundary_energy_checks=energy_checks,
        graph_boundary_energy_failures=energy_failures,
        graph_response_reconstruction_checks=len(graph_rows),
        graph_response_reconstruction_failures=response_failures,
        graph_effective_resistance_checks=resistance_checks,
        graph_effective_resistance_failures=resistance_failures,
        graph_nested_elimination_checks=nested_checks,
        graph_nested_elimination_failures=nested_failures,
        path_morse_collapses=morse_collapses,
        path_morse_incidence_failures=morse_failures,
        path_unit_metric_mismatches=unit_mismatches,
        path_transferred_metric_failures=transfer_failures,
        simplicial_complexes=len(complex_specs),
        cellular_chain_square_checks=chain_checks,
        cellular_chain_square_failures=chain_failures,
        Hodge_nullity_checks=nullity_checks,
        Hodge_nullity_failures=nullity_failures,
        retained_Hodge_response_checks=response_checks,
        retained_Hodge_response_failures=response_cell_failures,
        transported_Hodge_checks=transport_checks,
        transported_Hodge_failures=transport_failures,
        unit_presentation_moment_changes=unit_changes,
        subdivision_chain_checks=len(subdivision["chain_checks"]),
        subdivision_chain_failures=sum(not claim for claim in subdivision["chain_checks"]),
        subdivision_unit_Hodge_failures=int(not subdivision["hodge_square"]),
        path_witness=path_witness,
        subdivision_witness=subdivision_witness,
        corpus_digest=digest((graph_rows, complex_specs)),
        Morse_and_metric_reduction_identified=False,
        boundary_response_called_homotopy_invariant=False,
        transported_metric_required=True,
        failures=sum(not check for check in checks),
        conclusion=(
            "cellular-Schur-folds-preserve-minimized-boundary-energy-and-"
            "effective-resistance-while-Morse-collapse-preserves-incidence-"
            "and-requires-a-transferred-metric-to-preserve-response"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "boundary_energy_exact": report.graph_boundary_energy_failures == 0,
        "graph_response_reconstruction_exact": report.graph_response_reconstruction_failures == 0,
        "effective_resistance_exact": report.graph_effective_resistance_failures == 0,
        "nested_graph_elimination_exact": report.graph_nested_elimination_failures == 0,
        "Morse_incidence_collapse_exact": report.path_morse_incidence_failures == 0,
        "unit_Morse_metric_mismatch_present": report.path_unit_metric_mismatches > 0,
        "transferred_path_metric_exact": report.path_transferred_metric_failures == 0,
        "cellular_boundary_squared_zero": report.cellular_chain_square_failures == 0,
        "Hodge_nullity_exact": report.Hodge_nullity_failures == 0,
        "retained_Hodge_response_exact": report.retained_Hodge_response_failures == 0,
        "transported_Hodge_exact": report.transported_Hodge_failures == 0,
        "unit_presentation_changes_present": report.unit_presentation_moment_changes > 0,
        "subdivision_chain_exact": report.subdivision_chain_failures == 0,
        "subdivision_unit_Hodge_fails": report.subdivision_unit_Hodge_failures == 1,
        "Morse_not_identified_with_metric": not report.Morse_and_metric_reduction_identified,
        "response_not_called_homotopy_invariant": not report.boundary_response_called_homotopy_invariant,
        "transported_metric_required": report.transported_metric_required,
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
        report.graph_boundary_energy_failures == 0,
        report.path_unit_metric_mismatches > 0,
        report.transported_Hodge_failures == 0,
        report.subdivision_unit_Hodge_failures == 1,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 678 polyhedral metric response")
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
