"""Work 696: a rigorous symmetric K5 near-Johnson benchmark.

The exact impossibility certificate is scoped to the D3h-symmetric
base-truncated triangular-bipyramid family.  A numerical search is used only
to expose a good rational candidate for the frozen residual; it is not used
as an impossibility or global-minimum proof.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
from math import sqrt
import hashlib
import json
from pathlib import Path

from sage.all import Graph, Polyhedron, PolynomialRing, QQ, QuadraticField, RealIntervalField
from scipy.optimize import least_squares
import numpy as np

import distortion_cocycle as d688
import gram_rigidity_residual as g692
import associahedral_metric_atlas as a693


IDENTIFIER = "Coh_poly/work696-near-johnson-associahedron/v1"
ARCHIVE_PATH = "evidence/near-johnson-associahedron-v1.json"
EXPECTED_REPORT_DIGEST = "14d66969abaa85e9ac61ace858df7dbf8449991135fdbc4f4f4dc53cf96873b6"
SOURCE_PINS = (
    ("work-695.md", "5c3f951bf87910f288d12cf31e3a3f467fe157534938b44ae41a6e9fb0ae56d2"),
    ("apoly/associahedral_fold_coherence.py", "2e99f9436aed444d9212aa5b8880266e9701c668ee7ab74eaf0b78f64bf7588a"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375"),
    ("work-692.md", "ce073e2f054143fc875592bcbdcfab90d7bb944d37dcfb4b31685e16a7284c76"),
    ("apoly/gram_rigidity_residual.py", "096574d4021a6eccb2fb0e2e1ec5ecd79917d71b40cbf81971942ef026467df4"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def scale(point, value):
    return tuple(value * item for item in point)


def interpolate(left, right, fraction):
    return add(scale(left, 1 - fraction), scale(right, fraction))


def symmetric_points(a, h):
    """Rational affine chart: physical y-coordinate is sqrt(3) times y."""
    a, h = Fraction(a), Fraction(h)
    b = Fraction(3, 2) * a  # exact planarity of each truncation quadrilateral
    bases = (
        (Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(0)),
        (Fraction(-1, 2), Fraction(-1, 2), Fraction(0)),
    )
    upper = (Fraction(0), Fraction(0), h)
    lower = (Fraction(0), Fraction(0), -h)
    points = [upper, lower]
    for i, base in enumerate(bases):
        points.extend((
            interpolate(base, upper, b),
            interpolate(base, lower, b),
            interpolate(base, bases[(i + 1) % 3], a),
            interpolate(base, bases[(i - 1) % 3], a),
        ))
    return tuple(points)


def face_cycles():
    faces = []
    # Truncation quadrilaterals at the three equatorial vertices.
    for i in range(3):
        u, l, nxt, prv = 2 + 4 * i, 3 + 4 * i, 4 + 4 * i, 5 + 4 * i
        faces.append((u, nxt, l, prv))
    # Upper/lower pentagons inherited from the six triangular faces.
    for i in range(3):
        j = (i + 1) % 3
        ui, li, toward_j = 2 + 4 * i, 3 + 4 * i, 4 + 4 * i
        uj, lj, toward_i = 2 + 4 * j, 3 + 4 * j, 5 + 4 * j
        faces.append((0, ui, toward_j, toward_i, uj))
        faces.append((1, li, toward_j, toward_i, lj))
    return tuple(faces)


def skeleton_edges(faces):
    return tuple(sorted({tuple(sorted((face[i], face[(i + 1) % len(face)]))) for face in faces for i in range(len(face))}))


def face_clique_edges(faces):
    return tuple(sorted({tuple(sorted(edge)) for face in faces for edge in combinations(face, 2)}))


def physical_squared_distance(left, right):
    delta = tuple(x - y for x, y in zip(left, right))
    return delta[0] ** 2 + 3 * delta[1] ** 2 + delta[2] ** 2


def regularity_residual_exact(a, h):
    points = symmetric_points(a, h)
    pentagon = face_cycles()[3]
    square = face_cycles()[0]
    K = QuadraticField(5, "s5")
    s5 = K.gen()
    phi2 = (K(3) + s5) / 2
    side_scale = K(physical_squared_distance(points[pentagon[1]], points[pentagon[2]]))
    residuals = []
    # The other two adjacent-edge orbits of the symmetric pentagon.
    for i in (0, 2):
        value = K(physical_squared_distance(points[pentagon[i]], points[pentagon[(i + 1) % 5]]))
        residuals.append(value / side_scale - 1)
    # All five regular-pentagon diagonal constraints are retained literally.
    for i in range(5):
        value = K(physical_squared_distance(points[pentagon[i]], points[pentagon[(i + 2) % 5]]))
        residuals.append(value / (phi2 * side_scale) - 1)
    # The two diagonals of the planar rhombic quadrilateral must be square diagonals.
    for i, j in ((0, 2), (1, 3)):
        value = K(physical_squared_distance(points[square[i]], points[square[j]]))
        residuals.append(value / (2 * side_scale) - 1)
    objective = sum((value * value for value in residuals), K(0))
    return tuple(residuals), objective


def numeric_residual(values):
    a, h = values
    residuals, _ = regularity_residual_float(a, h)
    return np.asarray(residuals, dtype=float)


def regularity_residual_float(a, h):
    points = symmetric_points(Fraction(str(float(a))), Fraction(str(float(h))))
    pentagon = face_cycles()[3]
    square = face_cycles()[0]
    phi2 = (3 + sqrt(5)) / 2
    side_scale = float(physical_squared_distance(points[pentagon[1]], points[pentagon[2]]))
    residuals = []
    for i in (0, 2):
        residuals.append(float(physical_squared_distance(points[pentagon[i]], points[pentagon[(i + 1) % 5]])) / side_scale - 1)
    for i in range(5):
        residuals.append(float(physical_squared_distance(points[pentagon[i]], points[pentagon[(i + 2) % 5]])) / (phi2 * side_scale) - 1)
    for i, j in ((0, 2), (1, 3)):
        residuals.append(float(physical_squared_distance(points[square[i]], points[square[j]])) / (2 * side_scale) - 1)
    return tuple(residuals), sum(value * value for value in residuals)


def numerical_search():
    starts = tuple((0.12 + 0.07 * i, 0.18 + 0.11 * j) for i in range(5) for j in range(5))
    results = []
    for start in starts:
        fit = least_squares(
            numeric_residual, start, bounds=((0.01, 0.01), (0.49, 2.0)),
            xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=20000,
        )
        results.append((float(fit.x[0]), float(fit.x[1]), float(2 * fit.cost), float(fit.optimality)))
    best = min(results, key=lambda row: row[2])
    basin = sum(abs(row[0] - best[0]) < 1e-6 and abs(row[1] - best[1]) < 1e-6 for row in results)
    return {
        "starts": len(starts),
        "common_basin": basin,
        "best_a": best[0],
        "best_h": best[1],
        "best_objective": best[2],
        "best_optimality": best[3],
        "global_minimum_certified": False,
    }


def interval_string(value):
    interval = RealIntervalField(160)(value)
    return str(interval)


def polyhedral_certificate(points, faces):
    polyhedron = Polyhedron(vertices=[[QQ(value.numerator) / QQ(value.denominator) for value in point] for point in points], base_ring=QQ)
    face_sizes = sorted(len(face.vertices()) for face in polyhedron.faces(2))
    declared_planar = []
    for face in faces:
        base = points[face[0]]
        differences = tuple(tuple(points[index][j] - base[j] for j in range(3)) for index in face[1:])
        declared_planar.append(d688.rank(differences) == 2)
    declared_edges = skeleton_edges(faces)
    declared_graph = Graph()
    declared_graph.add_vertices(range(14))
    declared_graph.add_edges(declared_edges)
    clusters = a693.triangulations(6)
    flip_graph = Graph()
    flip_graph.add_vertices(range(14))
    flip_graph.add_edges(a693.flip_edges(clusters))
    return {
        "dimension": int(polyhedron.dim()),
        "vertices": int(polyhedron.n_vertices()),
        "edges": len(polyhedron.faces(1)),
        "facets": int(polyhedron.n_facets()),
        "face_size_histogram": {str(size): face_sizes.count(size) for size in sorted(set(face_sizes))},
        "all_declared_faces_planar": all(declared_planar),
        "declared_edges": len(declared_edges),
        "declared_graph_is_K5_skeleton": bool(declared_graph.is_isomorphic(flip_graph)),
        "convex_hull_graph_matches_declared": bool(polyhedron.vertex_graph().is_isomorphic(declared_graph)),
    }


def rigidity_certificate(points, faces):
    skeleton = skeleton_edges(faces)
    augmented = face_clique_edges(faces)
    skeleton_matrix = g692.rigidity_matrix(points, skeleton)
    augmented_matrix = g692.rigidity_matrix(points, augmented)
    skeleton_rank = d688.rank(skeleton_matrix)
    augmented_rank = d688.rank(augmented_matrix)
    return {
        "skeleton_edges": len(skeleton),
        "skeleton_rank": skeleton_rank,
        "skeleton_stresses": len(g692.nullspace(d688.transpose(skeleton_matrix))),
        "skeleton_flexes_mod_rigid": 3 * len(points) - skeleton_rank - 6,
        "face_clique_edges": len(augmented),
        "face_clique_rank": augmented_rank,
        "face_clique_stresses": len(g692.nullspace(d688.transpose(augmented_matrix))),
        "face_clique_flexes_mod_rigid": 3 * len(points) - augmented_rank - 6,
    }


def exact_incompatibility():
    ring = PolynomialRing(QQ, "r")
    r = ring.gen()
    pentagon = r * r - r - 1
    planar_quad = 2 * r - 3
    resultant = pentagon.resultant(planar_quad)
    return {
        "regular_pentagon_fraction_ratio_polynomial": tuple(int(value) for value in pentagon.list()),
        "planar_quadrilateral_ratio_polynomial": tuple(int(value) for value in planar_quad.list()),
        "substitution_at_three_halves": Fraction(-1, 4),
        "resultant": int(resultant),
        "no_common_root": resultant != 0,
        "scope": "D3h-symmetric-base-truncated-triangular-bipyramid-family",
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
    residual_definition: tuple[str, ...]
    incompatibility: dict
    rational_candidate: tuple[Fraction, Fraction]
    rational_objective_exact: str
    rational_objective_interval: str
    rational_max_residual_interval: str
    polyhedron: dict
    rigidity: dict
    numerical_search: dict
    zero_residual_excluded_in_symmetric_family: bool
    global_Johnson_impossibility_claimed: bool
    numerical_optimum_called_global: bool
    near_threshold_declared_universal: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 696 source pin changed: {path}")
    incompatibility = exact_incompatibility()
    candidate = (Fraction(190033, 500000), Fraction(138081, 250000))
    residuals, objective = regularity_residual_exact(*candidate)
    absolute_intervals = tuple(abs(RealIntervalField(160)(value)) for value in residuals)
    maximum = max(absolute_intervals, key=lambda value: float(value.upper()))
    points = symmetric_points(*candidate)
    faces = face_cycles()
    polyhedron = polyhedral_certificate(points, faces)
    rigidity = rigidity_certificate(points, faces)
    search = numerical_search()
    checks = (
        incompatibility["no_common_root"] and abs(incompatibility["resultant"]) == 1,
        candidate[0] > 0 and candidate[0] < Fraction(1, 2),
        Fraction(3, 2) * candidate[0] < 1 and candidate[1] > 0,
        objective > 0,
        polyhedron["dimension"] == 3,
        polyhedron["vertices"] == 14 and polyhedron["edges"] == 21 and polyhedron["facets"] == 9,
        polyhedron["face_size_histogram"] == {"4": 3, "5": 6},
        polyhedron["all_declared_faces_planar"],
        polyhedron["declared_graph_is_K5_skeleton"],
        polyhedron["convex_hull_graph_matches_declared"],
        rigidity["skeleton_rank"] == 21 and rigidity["skeleton_stresses"] == 0,
        rigidity["skeleton_flexes_mod_rigid"] == 15,
        rigidity["face_clique_rank"] == 36 and rigidity["face_clique_flexes_mod_rigid"] == 0,
        rigidity["face_clique_stresses"] > 0,
        search["common_basin"] == search["starts"],
        not search["global_minimum_certified"],
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        residual_definition=(
            "two-nonreference-pentagon-edge-square-ratios",
            "five-pentagon-diagonal-square-ratios-against-phi-squared",
            "two-planar-quadrilateral-diagonal-square-ratios-against-two",
        ),
        incompatibility=incompatibility,
        rational_candidate=candidate,
        rational_objective_exact=str(objective),
        rational_objective_interval=interval_string(objective),
        rational_max_residual_interval=str(maximum),
        polyhedron=polyhedron,
        rigidity=rigidity,
        numerical_search=search,
        zero_residual_excluded_in_symmetric_family=incompatibility["no_common_root"],
        global_Johnson_impossibility_claimed=False,
        numerical_optimum_called_global=False,
        near_threshold_declared_universal=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "the-K5-near-Johnson-conflict-in-the-symmetric-truncation-family-"
            "is-the-unit-resultant-between-regular-pentagon-and-planar-"
            "quadrilateral-ratios-while-a-declared-nine-component-residual-quantifies-nearby-convex-realizations"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    p, r = report.polyhedron, report.rigidity
    checks = {
        "residual_frozen": len(report.residual_definition) == 3,
        "unit_resultant_certificate": report.incompatibility["no_common_root"] and abs(report.incompatibility["resultant"]) == 1,
        "symmetric_zero_excluded": report.zero_residual_excluded_in_symmetric_family,
        "rational_candidate_exact": bool(report.rational_objective_exact) and bool(report.rational_objective_interval),
        "convex_K5_combinatorics": p["dimension"] == 3 and p["vertices"] == 14 and p["edges"] == 21 and p["facets"] == 9,
        "six_pentagons_three_quads": p["face_size_histogram"] == {"4": 3, "5": 6},
        "all_faces_planar": p["all_declared_faces_planar"],
        "graph_is_associahedral": p["declared_graph_is_K5_skeleton"] and p["convex_hull_graph_matches_declared"],
        "skeleton_is_flexible": r["skeleton_stresses"] == 0 and r["skeleton_flexes_mod_rigid"] == 15,
        "face_constraints_rigidify": r["face_clique_flexes_mod_rigid"] == 0 and r["face_clique_stresses"] > 0,
        "multistart_visibility_only": report.numerical_search["common_basin"] == report.numerical_search["starts"] and not report.numerical_search["global_minimum_certified"],
        "no_global_impossibility_overclaim": not report.global_Johnson_impossibility_claimed,
        "no_numeric_global_overclaim": not report.numerical_optimum_called_global,
        "no_universal_near_threshold": not report.near_threshold_declared_universal,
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
        raise AssertionError("Work 696 near-Johnson associahedron")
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
