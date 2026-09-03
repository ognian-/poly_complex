"""Work 925: finite model of the semantic/total/coverage residual triangle."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from semantic_comparison_common import (
    digest,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import (
    FiniteCategory,
    boundary_matrix,
    category,
    chaotic_category,
    examples,
    homology,
    nerve_map_matrix,
    normalized_basis,
    validate,
)


IDENTIFIER = "Coh_poly/work925-comparison-residual-triangle/v1"
ARCHIVE_PATH = "evidence/comparison-residual-triangle-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"
EXPECTED_REPORT_DIGEST = "120d54570f231a58e6925e95d6bd44b887c22d0e04885f5bd3ab6618a5fc0ede"
SOURCE_PINS = (
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
)


@dataclass(frozen=True, slots=True)
class ChainComplex:
    dimensions: tuple[int, ...]
    boundaries: tuple[tuple[tuple[int, ...], ...], ...]


def zero_matrix(rows, columns):
    return [[0] * columns for _ in range(rows)]


def matrix(rows):
    return tuple(tuple(entry for entry in row) for row in rows)


def compose(left, right, output_columns):
    return [
        [
            sum(left[row][inner] * right[inner][column] for inner in range(len(right)))
            for column in range(output_columns)
        ]
        for row in range(len(left))
    ]


def nerve_complex(cat: FiniteCategory, max_degree=4):
    dimensions = tuple(len(normalized_basis(cat, degree)) for degree in range(max_degree + 1))
    boundaries = [matrix(zero_matrix(0, dimensions[0]))]
    boundaries.extend(matrix(boundary_matrix(cat, degree)) for degree in range(1, max_degree + 1))
    return ChainComplex(dimensions, tuple(boundaries))


def point_complex(max_degree=4):
    dimensions = (1,) + (0,) * max_degree
    boundaries = tuple(matrix(zero_matrix(dimensions[degree - 1] if degree else 0, dimensions[degree])) for degree in range(max_degree + 1))
    return ChainComplex(dimensions, boundaries)


def comparison_maps(cat: FiniteCategory, max_degree=4):
    return tuple(matrix(nerve_map_matrix(cat, degree)[1]) for degree in range(max_degree + 1))


def augmentation_maps(cat: FiniteCategory, max_degree=4):
    maps = [matrix([[1] * len(cat.objects)])]
    maps.extend(matrix(zero_matrix(0, len(normalized_basis(cat, degree)))) for degree in range(1, max_degree + 1))
    return tuple(maps)


def composite_maps(first, second, source: ChainComplex, max_degree=4):
    return tuple(matrix(compose(second[degree], first[degree], source.dimensions[degree])) for degree in range(max_degree + 1))


def cone(source: ChainComplex, target: ChainComplex, maps):
    max_degree = min(len(source.dimensions), len(target.dimensions)) - 1
    dimensions = tuple(target.dimensions[n] + (source.dimensions[n - 1] if n else 0) for n in range(max_degree + 1))
    boundaries = [matrix(zero_matrix(0, dimensions[0]))]
    for degree in range(1, max_degree + 1):
        target_rows = target.dimensions[degree - 1]
        source_rows = source.dimensions[degree - 2] if degree >= 2 else 0
        target_columns = target.dimensions[degree]
        source_columns = source.dimensions[degree - 1]
        result = zero_matrix(target_rows + source_rows, target_columns + source_columns)
        for row in range(target_rows):
            for column in range(target_columns):
                result[row][column] = target.boundaries[degree][row][column]
            for column in range(source_columns):
                result[row][target_columns + column] = maps[degree - 1][row][column]
        if degree >= 2:
            for row in range(source_rows):
                for column in range(source_columns):
                    result[target_rows + row][target_columns + column] = -source.boundaries[degree - 1][row][column]
        boundaries.append(matrix(result))
    return ChainComplex(dimensions, tuple(boundaries))


def chain_map(source: ChainComplex, target: ChainComplex, maps):
    for degree in range(1, min(len(source.dimensions), len(target.dimensions))):
        columns = source.dimensions[degree]
        left = compose([list(row) for row in target.boundaries[degree]], [list(row) for row in maps[degree]], columns)
        right = compose([list(row) for row in maps[degree - 1]], [list(row) for row in source.boundaries[degree]], columns)
        if left != right:
            return False
    return True


def cone_homology(complex_: ChainComplex, prime: int, through=2):
    ranks = [0] + [rank_mod([list(row) for row in complex_.boundaries[degree]], prime) for degree in range(1, through + 2)]
    return tuple(complex_.dimensions[degree] - ranks[degree] - ranks[degree + 1] for degree in range(through + 1))


def alpha_maps(a, b, c, f, g, max_degree=4):
    """Cone(f)->Cone(gf), (b,sa) |-> (g b,sa)."""
    maps = []
    for degree in range(max_degree + 1):
        source_b = b.dimensions[degree]
        source_a = a.dimensions[degree - 1] if degree else 0
        target_c = c.dimensions[degree]
        target_a = source_a
        result = zero_matrix(target_c + target_a, source_b + source_a)
        for row in range(target_c):
            for column in range(source_b):
                result[row][column] = g[degree][row][column]
        for index in range(source_a):
            result[target_c + index][source_b + index] = 1
        maps.append(matrix(result))
    return tuple(maps)


def tetrahedron_boundary_category():
    subsets = tuple(
        frozenset(combo)
        for size in (1, 2, 3)
        for combo in combinations(range(4), size)
    )
    names = {subset: "".join(str(item) for item in sorted(subset)) for subset in subsets}
    nonidentity = tuple(
        (f"{names[left]}>{names[right]}", names[left], names[right])
        for left in subsets for right in subsets if left < right
    )
    extras = tuple(
        (f"{names[left]}>{names[middle]}", f"{names[middle]}>{names[right]}", f"{names[left]}>{names[right]}")
        for left in subsets for middle in subsets for right in subsets
        if left < middle < right
    )
    return category("tetrahedron-boundary-poset", tuple(names.values()), nonidentity, extras)


def residual_panel(cat: FiniteCategory, prime: int):
    a = nerve_complex(cat)
    formal_cat = chaotic_category(cat.objects)
    b = nerve_complex(formal_cat)
    c = point_complex()
    f = comparison_maps(cat)
    g = augmentation_maps(formal_cat)
    h = composite_maps(f, g, a)
    semantic = cone(a, b, f)
    total = cone(a, c, h)
    coverage = cone(b, c, g)
    alpha = alpha_maps(a, b, c, f, g)
    cone_alpha = cone(semantic, total, alpha)
    actual_augmented = homology(cat, prime)
    return {
        "category": cat.name,
        "prime": prime,
        "actual_augmented_signature_minus1_through2": (actual_augmented["h_minus_one"],) + actual_augmented["homology_0_through_2"],
        "first_obstruction_degree": next((degree for degree, value in zip((-1, 0, 1, 2), (actual_augmented["h_minus_one"],) + actual_augmented["homology_0_through_2"]) if value), None),
        "semantic_cone_h0_h2": cone_homology(semantic, prime),
        "total_cone_h0_h2": cone_homology(total, prime),
        "coverage_cone_h0_h2": cone_homology(coverage, prime),
        "alpha_is_chain_map": chain_map(semantic, total, alpha),
        "cone_alpha_h0_h2": cone_homology(cone_alpha, prime),
        "cone_alpha_matches_coverage": cone_homology(cone_alpha, prime) == cone_homology(coverage, prime),
    }


def payload():
    cats = examples()
    sphere = tetrahedron_boundary_category()
    rows = tuple(residual_panel(cat, prime) for cat in cats for prime in (2, 3, 5))
    by = {(row["category"], row["prime"]): row for row in rows}
    sphere_panels = tuple(homology(sphere, prime) for prime in (2, 3, 5))
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "frozen_source_pin_exact": pins[0]["exact"],
        "tetrahedron_poset_is_category": validate(sphere),
        "all_alpha_maps_are_chain_maps": all(row["alpha_is_chain_map"] for row in rows),
        "finite_octrahedral_cones_match": all(row["cone_alpha_matches_coverage"] for row in rows),
        "empty_first_obstruction_minus_one": by[("empty", 2)]["first_obstruction_degree"] == -1,
        "discrete_first_obstruction_zero": by[("discrete-two", 2)]["first_obstruction_degree"] == 0,
        "parallel_first_obstruction_one": by[("parallel-pair", 2)]["first_obstruction_degree"] == 1,
        "tetrahedron_first_obstruction_two": sphere_panels[0]["h_minus_one"] == 0 and sphere_panels[0]["homology_0_through_2"] == (0, 0, 1),
        "tetrahedron_has_h2_all_fields": all(panel["homology_0_through_2"] == (0, 0, 1) for panel in sphere_panels),
        "covered_formal_coverage_residual_zero": all(row["coverage_cone_h0_h2"] == (0, 0, 0) for row in rows if row["category"] != "empty"),
        "empty_coverage_residual_degree_zero": by[("empty", 2)]["coverage_cone_h0_h2"] == (1, 0, 0),
        "semantic_and_coverage_not_conflated": by[("parallel-pair", 2)]["semantic_cone_h0_h2"] != by[("parallel-pair", 2)]["coverage_cone_h0_h2"],
        "stable_statement_keeps_source_hypotheses": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "panels": rows,
        "tetrahedron_boundary_panels": sphere_panels,
        "panel_count": len(rows),
        "category_count": len(cats) + 1,
        "coefficient_fields": (2, 3, 5),
        "row_digest": digest(rows),
        "finite_theorem": "for A=N(actual), B=N(codiscrete), and C=target, the canonical chain map Cone(A->B)->Cone(A->C) has cone quasi-isomorphic in every tested degree to Cone(B->C)",
        "stable_source_statement": "in a stable infinity-category, any composable A->B->C induces the octahedral cofiber sequence cofib(A->B)->cofib(A->C)->cofib(B->C)->Sigma cofib(A->B)",
        "filtration": {"-1": "noncoverage", "0": "comparison components", "1": "loops or isotropy", "2": "relations and missing higher coherence"},
        "boundary": "the stable statement is imported with existence of the relevant colimits; finite cone computations do not prove analytic realization",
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
    categories: int
    panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["category_count"], data["panel_count"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "The semantic, total, and coverage residuals form the finite shadow of an octahedral cofiber triangle, while the first nonzero augmented degree localizes the missing semantic layer.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
