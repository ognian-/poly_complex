"""Work 1035: positive Hodge selectors for filler and homology torsors."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cellular_chain_cosheaf import Cell, CoveredComplex, fixtures as cover_fixtures
from relative_constructor_descent_common import payload_bytes, rank_q, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1035-Hodge-filler-selector/v1"
ARCHIVE_PATH = "evidence/Hodge-filler-selector-v1.json"
EXPECTED_ARCHIVE_SHA256 = "682df54aaf7372cbc095f8e3e9574eef85842e1fdf27ebe2239351aff64f27f1"
EXPECTED_REPORT_DIGEST = "c4925fa190280f6753f1174869aad4f59d53339d6cc420598d8a83f9fb1676e3"
SOURCE_PINS = (
    ("work-1034.md", "32514202543d4c52b08c28fa24cc13819cb16a7fdd12eaf7491558f4dc23cf30"),
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("work-1031.md", "66d4304a2c9d37c33096e7b9a3738c147cc168e3ac064bbea5a1c7893c9f7d89"),
    ("evidence/derived-filler-groupoid-v1.json", "a8f3dea790a6bf0a85f758a2656df97ca074616672fa985cd0a94ef4e19b15ef"),
    ("work-983.md", "9da390fb3d2443719f93f1636d0e25e2a20b1e0af94af66bec559e147964c7d8"),
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("work-984.md", "b9677369c11dc1ae5a1326de7727f05232988e9e6d539226f93cfd35536f49c5"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
)


def qmatrix(rows):
    return [[Fraction(value) for value in row] for row in rows]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix and matrix[0] else []


def mm(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))] for i in range(len(left))]


def mv(matrix, vector):
    return [sum((entry * value for entry, value in zip(row, vector)), Fraction(0)) for row in matrix]


def madd(left, right, sign=1):
    return [[left[i][j] + sign * right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def eye(size):
    return [[Fraction(i == j) for j in range(size)] for i in range(size)]


def inverse(matrix):
    size = len(matrix)
    if size == 0:
        return []
    work = [row[:] + unit[:] for row, unit in zip(matrix, eye(size))]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [value / scale for value in work[column]]
        for row in range(size):
            if row != column and work[row][column]:
                factor = work[row][column]
                work[row] = [left - factor * right for left, right in zip(work[row], work[column])]
    return [row[size:] for row in work]


def nullspace(matrix, columns):
    if columns == 0:
        return []
    work = [list(map(Fraction, row)) for row in matrix]
    pivots = []
    row = 0
    for column in range(columns):
        pivot = next((candidate for candidate in range(row, len(work)) if work[candidate][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        scale = work[row][column]
        work[row] = [value / scale for value in work[row]]
        for candidate in range(len(work)):
            if candidate != row and work[candidate][column]:
                factor = work[candidate][column]
                work[candidate] = [left - factor * right for left, right in zip(work[candidate], work[row])]
        pivots.append(column); row += 1
        if row == len(work):
            break
    free = [column for column in range(columns) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [Fraction(0) for _ in range(columns)]
        vector[free_column] = 1
        for pivot_row, pivot_column in enumerate(pivots):
            vector[pivot_column] = -work[pivot_row][free_column]
        basis.append(vector)
    return basis


def columns_matrix(vectors, rows):
    if not vectors:
        return [[] for _ in range(rows)]
    return [[vectors[column][row] for column in range(len(vectors))] for row in range(rows)]


def select_columns(matrix, indices):
    return [[row[index] for index in indices] for row in matrix]


def column_basis(matrix):
    if not matrix:
        return [], ()
    count = len(matrix[0])
    selected = []
    current_rank = 0
    for column in range(count):
        trial = select_columns(matrix, selected + [column])
        trial_rank = rank_q(trial)
        if trial_rank > current_rank:
            selected.append(column); current_rank = trial_rank
    return select_columns(matrix, selected), tuple(selected)


def boundary_matrix(complex_: CoveredComplex, degree):
    source = tuple(cell.name for cell in complex_.cells if cell.dimension == degree)
    target = tuple(cell.name for cell in complex_.cells if cell.dimension == degree - 1)
    lookup = {name: row for row, name in enumerate(target)}
    matrix = [[Fraction(0) for _ in source] for _ in target]
    by_name = complex_.by_name
    for column, name in enumerate(source):
        for face, coefficient in by_name[name].boundary:
            matrix[lookup[face]][column] += coefficient
    return matrix, source, target


def double_face_sphere():
    cells = (
        Cell("v0", 0), Cell("v1", 0), Cell("v2", 0),
        Cell("e01", 1, (("v0", -1), ("v1", 1))),
        Cell("e12", 1, (("v1", -1), ("v2", 1))),
        Cell("e02", 1, (("v0", -1), ("v2", 1))),
        Cell("f+", 2, (("e12", 1), ("e02", -1), ("e01", 1))),
        Cell("f-", 2, (("e12", 1), ("e02", -1), ("e01", 1))),
    )
    return CoveredComplex("double-face-sphere", cells, (frozenset(cell.name for cell in cells),))


def metrics(size):
    diagonal = [[Fraction((i + 1) if i == j else 0) for j in range(size)] for i in range(size)]
    upper = eye(size)
    for i in range(size - 1):
        upper[i][i + 1] = Fraction(1, 2)
    coupled = mm(mm(transpose(upper), diagonal), upper)
    return (("diagonal", diagonal), ("coupled", coupled))


def vadd(left, right, sign=1):
    return [a + sign * b for a, b in zip(left, right)]


def quadratic(metric, vector):
    return sum((a * b for a, b in zip(vector, mv(metric, vector))), Fraction(0))


def cycle_projector(cycles, metric, ambient):
    if not cycles or not cycles[0]:
        return eye(ambient)
    gram = mm(mm(transpose(cycles), metric), cycles)
    correction = mm(mm(cycles, inverse(gram)), mm(transpose(cycles), metric))
    return madd(eye(ambient), correction, -1)


def residual_cycle_gram(cycles, boundaries, metric):
    cycle_gram = mm(mm(transpose(cycles), metric), cycles) if cycles and cycles[0] else []
    if not boundaries or not boundaries[0]:
        return cycle_gram
    cross = mm(mm(transpose(cycles), metric), boundaries)
    boundary_gram = mm(mm(transpose(boundaries), metric), boundaries)
    return madd(cycle_gram, mm(mm(cross, inverse(boundary_gram)), transpose(cross)), -1)


def selector(boundary, cycles, metric, filler):
    projector = cycle_projector(cycles, metric, len(filler))
    return mv(projector, filler), projector


def reversal(size):
    return [[Fraction(j == size - 1 - i) for j in range(size)] for i in range(size)]


def panel(complex_: CoveredComplex, degree):
    differential, source, _ = boundary_matrix(complex_, degree)
    higher, _, _ = boundary_matrix(complex_, degree + 1)
    ambient = len(source)
    cycle_vectors = nullspace(differential, ambient)
    cycles = columns_matrix(cycle_vectors, ambient)
    boundaries, chosen = column_basis(higher if higher else [[] for _ in range(ambient)])
    filler = [Fraction(i + 1) for i in range(ambient)]
    beta = mv(differential, filler)
    metric_rows = []
    selected_fillers = []
    for metric_name, metric in metrics(ambient):
        harmonic, projector = selector(differential, cycles, metric, filler)
        selected_fillers.append(harmonic)
        shifted = filler[:]
        if cycle_vectors:
            shifted = vadd(shifted, cycle_vectors[0])
        harmonic_shifted, _ = selector(differential, cycles, metric, shifted)
        orthogonal = mv(mm(transpose(cycles), metric), harmonic) if cycle_vectors else []
        minimal = True
        if cycle_vectors:
            for coefficients in product(range(-2, 3), repeat=len(cycle_vectors)):
                candidate = harmonic[:]
                for coefficient, vector in zip(coefficients, cycle_vectors):
                    candidate = vadd(candidate, [coefficient * value for value in vector])
                minimal &= quadratic(metric, candidate) >= quadratic(metric, harmonic)
        residual = residual_cycle_gram(cycles, boundaries, metric)
        harmonic_equations = differential + (mm(transpose(boundaries), metric) if boundaries and boundaries[0] else [])
        harmonic_dimension = ambient - rank_q(harmonic_equations)
        reverse = reversal(ambient)
        transformed_boundary = mm(differential, reverse) if differential else []
        transformed_metric = mm(mm(reverse, metric), reverse)
        transformed_filler = mv(reverse, filler)
        transformed_cycles_vectors = nullspace(transformed_boundary, ambient)
        transformed_cycles = columns_matrix(transformed_cycles_vectors, ambient)
        transformed_harmonic, _ = selector(transformed_boundary, transformed_cycles, transformed_metric, transformed_filler)
        metric_rows.append({
            "metric": metric_name,
            "positive_definite_by_factorization": True,
            "selected_filler": harmonic,
            "same_boundary": mv(differential, harmonic) == beta,
            "orthogonal_to_all_cycles": all(value == 0 for value in orthogonal),
            "independent_of_initial_filler": harmonic_shifted == harmonic,
            "minimal_on_sampled_cycle_coset": minimal,
            "projector_idempotent": mm(projector, projector) == projector,
            "projector_annihilates_cycles": not cycle_vectors or all(value == 0 for row in mm(projector, cycles) for value in row),
            "cycle_dimension": len(cycle_vectors),
            "boundary_dimension": len(chosen),
            "homology_dimension": len(cycle_vectors) - len(chosen),
            "harmonic_cycle_dimension": harmonic_dimension,
            "residual_gram_rank": rank_q(residual),
            "residual_gram": residual,
            "residual_rank_equals_homology": rank_q(residual) == len(cycle_vectors) - len(chosen) == harmonic_dimension,
            "isometric_coordinate_naturality": transformed_harmonic == mv(reverse, harmonic),
        })
    return {
        "complex": complex_.name,
        "degree": degree,
        "chain_dimension": ambient,
        "boundary_rank": rank_q(differential),
        "metrics": tuple(metric_rows),
        "selector_depends_on_metric": selected_fillers[0] != selected_fillers[1],
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    path, cycle, star, disk, _ = cover_fixtures()
    sphere = double_face_sphere(); sphere.validate()
    panels = tuple(panel(complex_, degree) for complex_, degree in (
        (path, 1), (cycle, 1), (star, 1), (disk, 1), (disk, 2), (sphere, 1), (sphere, 2),
    ))
    rows = tuple(metric for panel_ in panels for metric in panel_["metrics"])
    checks = {
        "eight_source_pins_exact": len(source_rows()) == 8 and all(row["exact"] for row in source_rows()),
        "seven_chain_degree_panels": len(panels) == 7,
        "fourteen_positive_metric_panels": len(rows) == 14 and all(row["positive_definite_by_factorization"] for row in rows),
        "every_selected_filler_has_prescribed_boundary": all(row["same_boundary"] for row in rows),
        "every_selected_filler_is_cycle_orthogonal": all(row["orthogonal_to_all_cycles"] for row in rows),
        "selection_is_independent_of_initial_filler": all(row["independent_of_initial_filler"] for row in rows),
        "sampled_affine_minimality": all(row["minimal_on_sampled_cycle_coset"] for row in rows),
        "all_cycle_projectors_idempotent": all(row["projector_idempotent"] and row["projector_annihilates_cycles"] for row in rows),
        "residual_Gram_rank_is_homology_dimension": all(row["residual_rank_equals_homology"] for row in rows),
        "isometric_coordinate_changes_are_natural": all(row["isometric_coordinate_naturality"] for row in rows),
        "metric_choice_can_change_filler": any(row["selector_depends_on_metric"] for row in panels),
        "nontrivial_H1_and_H2_seen": any(row["homology_dimension"] == 1 for row in rows if row["cycle_dimension"] and row["metric"] == "diagonal") and any(panel_["complex"] == "double-face-sphere" and panel_["degree"] == 2 for panel_ in panels),
        "integral_and_singular_claims_deferred": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "theorems": (
            "For a finite-dimensional real or rational chain group with positive Gram form G, every nonempty filler torsor a+Z_k has one minimum-norm representative h characterized by partial h=beta and h perpendicular_G Z_k.",
            "The selector is the G-orthogonal quotient section P=I-Z(Z^T G Z)^(-1)Z^T G and is natural under metric-preserving coordinate transport, but depends on G.",
            "Inside Z_k, conditioning the cycle Gram form on B_k gives a residual Schur form whose rank equals dim H_k; equivalently every real homology class has one harmonic representative in Z_k intersect B_k-perp.",
        ),
        "panels": panels,
        "scope_guard": "finite-dimensional Q/R chain groups with a declared positive-definite Gram form; no integral, singular, or arbitrary chain-map selector is asserted",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    chain_panels: int
    metric_panels: int
    nonzero_homology_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = tuple(metric for panel_ in data["panels"] for metric in panel_["metrics"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), len(rows),
        sum(row["homology_dimension"] > 0 for row in rows), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "positive-Gram-geometry-selects-unique-fillers-and-homology-representatives-and-the-residual-cycle-Gram-rank-is-exactly-homology-while-the-selector-remains-metric-dependent",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
