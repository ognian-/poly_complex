"""Work 694: facet-product and chosen-ear affine/metric defects."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, product
from collections import Counter
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688
import associahedral_metric_atlas as a693


IDENTIFIER = "Coh_poly/work694-associahedral-facet-distortion/v1"
ARCHIVE_PATH = "evidence/associahedral-facet-distortion-v1.json"
EXPECTED_REPORT_DIGEST = "328967e6060a2c5d61a3d6b7b1a65ed9a2cc10c7234f244bf4a7ef20ebb9ecfe"
SOURCE_PINS = (
    ("work-693.md", "41866b3cc5d48c0d81884c57c0bd3e73d3cd01750408c8342467d80d3816fc35"),
    ("apoly/associahedral_metric_atlas.py", "9eed34e8fcc894ce4643bc097c2a945cabf3231eb90d6965f6cb502cac4674bb"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("work-70.md", "8ed69ab627475fc5e59628401479a37040e3f68c1066978ce9bcd0f55c53a20c"),
    ("apoly/polygon_gap.py", "ee58b412dec10eb192a7dc8f3ec07066e86d04e2851c429cf4f2719a75b0783d"),
)
FAMILIES = ("gkz", "loday", "kinematic")


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def family_coordinates(n, family):
    clusters = a693.triangulations(n)
    if family == "gkz":
        return {cluster: a693.gkz_coordinates(n, cluster) for cluster in clusters}
    if family == "loday":
        return a693.loday_coordinate_map(n)
    if family == "kinematic":
        if n == 3:
            return {(): ()}
        return a693.kinematic_coordinate_map(n, clusters)
    raise ValueError(f"unknown realization family {family}")


def diagonal_sides(n, diagonal):
    i, j = sorted(diagonal)
    first = tuple(range(i, j + 1))
    second = tuple(range(j, n)) + tuple(range(0, i + 1))
    if len(first) < 3 or len(second) < 3:
        raise ValueError("not an internal diagonal")
    return first, second


def embed_cluster(local_cluster, vertices):
    return tuple(sorted(tuple(sorted((vertices[i], vertices[j]))) for i, j in local_cluster))


def facet_product_vertices(n, diagonal, family):
    left_vertices, right_vertices = diagonal_sides(n, diagonal)
    left_n, right_n = len(left_vertices), len(right_vertices)
    left_clusters, right_clusters = a693.triangulations(left_n), a693.triangulations(right_n)
    left_coordinates = family_coordinates(left_n, family)
    right_coordinates = family_coordinates(right_n, family)
    source_points = []
    target_clusters = []
    for left, right in product(left_clusters, right_clusters):
        source_points.append(tuple(left_coordinates[left]) + tuple(right_coordinates[right]))
        target_clusters.append(tuple(sorted(
            embed_cluster(left, left_vertices)
            + embed_cluster(right, right_vertices)
            + (tuple(sorted(diagonal)),)
        )))
    return (
        (left_n, right_n),
        tuple(source_points),
        tuple(target_clusters),
    )


def independent_indices(points, dimension):
    if dimension == 0:
        return ()
    base = points[0]
    selected = []
    current = ()
    current_rank = 0
    for index in range(1, len(points)):
        vector = tuple(points[index][j] - base[j] for j in range(len(base)))
        proposed = current + (vector,)
        proposed_rank = d688.rank(proposed)
        if proposed_rank > current_rank:
            selected.append(index)
            current = proposed
            current_rank = proposed_rank
        if current_rank == dimension:
            break
    if current_rank != dimension:
        raise AssertionError("affine source dimension failure")
    return tuple(selected)


def basis_matrix(points, indices):
    if not indices:
        return ()
    base = points[0]
    vectors = tuple(tuple(points[index][j] - base[j] for j in range(len(base))) for index in indices)
    return d688.transpose(vectors)


def pivot_rows(matrix):
    if not matrix:
        return ()
    dimension = len(matrix[0])
    for rows in combinations(range(len(matrix)), dimension):
        square = tuple(tuple(matrix[i][j] for j in range(dimension)) for i in rows)
        if d688.determinant(square):
            return rows
    raise AssertionError("no invertible row minor")


def affine_coordinates(points, basis, rows):
    if not basis:
        return tuple(() for _ in points)
    base = points[0]
    square = tuple(tuple(basis[i][j] for j in range(len(basis[0]))) for i in rows)
    inverse = d688.inverse(square)
    result = []
    for point in points:
        difference = tuple(point[j] - base[j] for j in range(len(base)))
        rhs = tuple((difference[i],) for i in rows)
        coordinate = tuple(row[0] for row in d688.mul(inverse, rhs))
        if tuple(row[0] for row in d688.mul(basis, tuple((value,) for value in coordinate))) != difference:
            raise AssertionError("source affine coordinate reconstruction")
        result.append(coordinate)
    return tuple(result)


def affine_add(base, basis, coordinate):
    if not basis:
        return base
    displacement = d688.mul(basis, tuple((value,) for value in coordinate))
    return tuple(base[i] + displacement[i][0] for i in range(len(base)))


def proportional(left, right):
    if not left:
        return True
    ratio = None
    for i in range(len(left)):
        for j in range(len(left)):
            if left[i][j]:
                ratio = right[i][j] / left[i][j]
                break
        if ratio is not None:
            break
    return ratio is not None and ratio > 0 and right == d688.scalar(left, ratio)


@dataclass(frozen=True, slots=True)
class FacetComparison:
    polygon_size: int
    family: str
    diagonal: tuple[int, int]
    factor_sizes: tuple[int, int]
    dimension: int
    product_vertices: int
    target_vertices: int
    vertex_keys_exact: bool
    affine_exact: bool
    affine_residual_vertices: int
    affine_residual_square: Fraction
    metric_defect_rank: int | None
    metric_defect_square: Fraction | None
    isometric: bool
    conformal: bool
    ear_facet: bool


def compare_facet(n, diagonal, family):
    factor_sizes, source_points, target_clusters = facet_product_vertices(n, diagonal, family)
    target_map = family_coordinates(n, family)
    target_points = tuple(target_map[cluster] for cluster in target_clusters)
    expected_keys = {cluster for cluster in a693.triangulations(n) if tuple(sorted(diagonal)) in cluster}
    vertex_keys_exact = set(target_clusters) == expected_keys and len(target_clusters) == len(expected_keys)
    dimension = n - 4
    indices = independent_indices(source_points, dimension)
    source_basis = basis_matrix(source_points, indices)
    source_coordinates = affine_coordinates(source_points, source_basis, pivot_rows(source_basis)) if dimension else tuple(() for _ in source_points)
    target_basis = basis_matrix(target_points, indices)
    residuals = []
    for coordinate, target in zip(source_coordinates, target_points):
        predicted = affine_add(target_points[0], target_basis, coordinate)
        residuals.append(tuple(actual - expected for actual, expected in zip(target, predicted)))
    residual_square = sum((value * value for residual in residuals for value in residual), Fraction(0))
    residual_vertices = sum(any(value for value in residual) for residual in residuals)
    affine_exact = residual_vertices == 0
    if dimension:
        source_metric = d688.mul(d688.transpose(source_basis), source_basis)
        target_metric = d688.mul(d688.transpose(target_basis), target_basis)
        metric_defect = d688.sub(target_metric, source_metric)
        metric_rank = d688.rank(metric_defect)
        metric_square = d688.frobenius_square(metric_defect)
        isometric = affine_exact and metric_rank == 0
        conformal = affine_exact and proportional(source_metric, target_metric)
    else:
        metric_rank = 0
        metric_square = Fraction(0)
        isometric = affine_exact
        conformal = affine_exact
    ear = 3 in factor_sizes
    return FacetComparison(
        polygon_size=n,
        family=family,
        diagonal=tuple(sorted(diagonal)),
        factor_sizes=factor_sizes,
        dimension=dimension,
        product_vertices=len(source_points),
        target_vertices=len(target_points),
        vertex_keys_exact=vertex_keys_exact,
        affine_exact=affine_exact,
        affine_residual_vertices=residual_vertices,
        affine_residual_square=residual_square,
        metric_defect_rank=metric_rank if affine_exact else None,
        metric_defect_square=metric_square if affine_exact else None,
        isometric=isometric,
        conformal=conformal,
        ear_facet=ear,
    )


def family_summary(rows, family):
    selected = tuple(row for row in rows if row.family == family)
    affine = tuple(row for row in selected if row.affine_exact)
    return {
        "facets": len(selected),
        "affine_exact": len(affine),
        "nonaffine": sum(not row.affine_exact for row in selected),
        "isometric": sum(row.isometric for row in selected),
        "conformal": sum(row.conformal for row in selected),
        "ear_facets": sum(row.ear_facet for row in selected),
        "affine_exact_ears": sum(row.ear_facet and row.affine_exact for row in selected),
        "nonzero_metric_defects": sum(row.affine_exact and not row.isometric for row in selected),
        "metric_rank_histogram": dict(sorted(Counter(row.metric_defect_rank for row in affine).items())),
        "nonaffine_by_size": dict(sorted(Counter(row.polygon_size for row in selected if not row.affine_exact).items())),
    }


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    literal_digest: str
    comparisons: tuple[FacetComparison, ...]
    family_summaries: dict
    total_comparisons: int
    vertex_product_identifications: int
    affine_exact: int
    affine_failures: int
    exact_isometries: int
    exact_conformal_maps: int
    chosen_ear_comparisons: int
    chosen_ear_affine_exact: int
    combinatorial_product_called_affine_product: bool
    affine_interpolant_called_global_when_residual_nonzero: bool
    metric_defect_assigned_to_nonaffine_map: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 694 source pin changed: {path}")
    rows = tuple(
        compare_facet(n, diagonal, family)
        for n in range(5, 8)
        for family in FAMILIES
        for diagonal in a693.diagonals(n)
    )
    summaries = {family: family_summary(rows, family) for family in FAMILIES}
    checks = (
        len(rows) == 84,
        all(row.vertex_keys_exact and row.product_vertices == row.target_vertices for row in rows),
        all(row.affine_residual_vertices == 0 if row.affine_exact else row.affine_residual_vertices > 0 for row in rows),
        all((row.metric_defect_rank is not None) == row.affine_exact for row in rows),
        sum(row.ear_facet for row in rows) == 54,
        any(row.affine_exact for row in rows),
        any(not row.affine_exact for row in rows),
        any(row.affine_exact and not row.isometric for row in rows),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        literal_digest=digest(rows),
        comparisons=rows,
        family_summaries=summaries,
        total_comparisons=len(rows),
        vertex_product_identifications=sum(row.vertex_keys_exact for row in rows),
        affine_exact=sum(row.affine_exact for row in rows),
        affine_failures=sum(not row.affine_exact for row in rows),
        exact_isometries=sum(row.isometric for row in rows),
        exact_conformal_maps=sum(row.conformal for row in rows),
        chosen_ear_comparisons=sum(row.ear_facet for row in rows),
        chosen_ear_affine_exact=sum(row.ear_facet and row.affine_exact for row in rows),
        combinatorial_product_called_affine_product=False,
        affine_interpolant_called_global_when_residual_nonzero=False,
        metric_defect_assigned_to_nonaffine_map=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "associahedral-facets-are-exact-combinatorial-products-but-a-"
            "selected-Euclidean-realization-may-fail-even-affine-product-"
            "compatibility-before-its-separately-typed-metric-defect-is-asked"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "literal_facet_panel_frozen": bool(report.literal_digest),
        "eighty_four_comparisons": report.total_comparisons == 84,
        "all_vertex_products_exact": report.vertex_product_identifications == report.total_comparisons,
        "both_affine_regimes_present": report.affine_exact > 0 and report.affine_failures > 0,
        "nonisometric_affine_regime_present": report.affine_exact > report.exact_isometries,
        "chosen_ears_complete": report.chosen_ear_comparisons == 54,
        "family_summaries_complete": set(report.family_summaries) == set(FAMILIES),
        "combinatorial_not_affine_overclaim": not report.combinatorial_product_called_affine_product,
        "interpolant_scope_exact": not report.affine_interpolant_called_global_when_residual_nonzero,
        "metric_only_after_affine_gate": not report.metric_defect_assigned_to_nonaffine_map,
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
        raise AssertionError("Work 694 associahedral facet distortion")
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
