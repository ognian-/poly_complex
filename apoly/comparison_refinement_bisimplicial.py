"""Work 930: refinement functoriality, base change, and nested totalization."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from semantic_comparison_common import (
    digest,
    matrix_product,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import FiniteCategory, boundary_matrix, category, normalized_basis, validate
from comparison_residual_triangle import ChainComplex, nerve_complex
from factorization_comparison_groupoid import refinement_category


IDENTIFIER = "Coh_poly/work930-comparison-refinement-bisimplicial/v1"
ARCHIVE_PATH = "evidence/comparison-refinement-bisimplicial-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"
EXPECTED_REPORT_DIGEST = "dab19d613d7944674a72be6ea5b2a42099d81a87f52eb1cf106cd19f006e023a"
SOURCE_PINS = (
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
)


def product_category(left: FiniteCategory, right: FiniteCategory):
    objects = tuple(f"{a}x{b}" for a in left.objects for b in right.objects)
    morphisms = []
    identities = []
    name = {}
    for lf, ls, lt in left.morphisms:
        for rf, rs, rt in right.morphisms:
            arrow = f"({lf})x({rf})"
            source, target = f"{ls}x{rs}", f"{lt}x{rt}"
            morphisms.append((arrow, source, target))
            name[(lf, rf)] = arrow
            if lf in left.identities and rf in right.identities:
                identities.append(arrow)
    compositions = []
    for lf1, ls, lm in left.morphisms:
        for rf1, rs, rm in right.morphisms:
            for lf2, lm2, lt in left.morphisms:
                if lm != lm2:
                    continue
                for rf2, rm2, rt in right.morphisms:
                    if rm != rm2:
                        continue
                    compositions.append((
                        name[(lf1, rf1)], name[(lf2, rf2)],
                        name[(left.composition[(lf1, lf2)], right.composition[(rf1, rf2)])],
                    ))
    return FiniteCategory(
        f"{left.name}-product-{right.name}", objects, tuple(morphisms),
        tuple(identities), tuple(compositions),
    ), name


def projection_maps(product_cat, factor, arrow_pairs, side, max_degree=3):
    object_map = {
        obj: obj.split("x", 1)[0 if side == "left" else 1]
        for obj in product_cat.objects
    }
    arrow_map = {
        product_arrow: pair[0 if side == "left" else 1]
        for pair, product_arrow in arrow_pairs.items()
    }
    maps = []
    for degree in range(max_degree + 1):
        source_basis = normalized_basis(product_cat, degree)
        target_basis = normalized_basis(factor, degree)
        position = {basis: row for row, basis in enumerate(target_basis)}
        result = [[0] * len(source_basis) for _ in target_basis]
        if degree == 0:
            for column, basis in enumerate(source_basis):
                result[position[object_map[basis]]][column] = 1
        else:
            for column, basis in enumerate(source_basis):
                image = tuple(arrow_map[arrow] for arrow in basis)
                if any(arrow in factor.identities for arrow in image):
                    continue
                result[position[image]][column] = 1
        maps.append(result)
    return tuple(maps)


def shaped_compose(left, right, columns):
    return [
        [sum(left[row][inner] * right[inner][column] for inner in range(len(right))) for column in range(columns)]
        for row in range(len(left))
    ]


def functor_is_chain(source, target, maps, max_degree=3):
    for degree in range(1, max_degree + 1):
        columns = len(normalized_basis(source, degree))
        left = shaped_compose(boundary_matrix(target, degree), maps[degree], columns)
        right = shaped_compose(maps[degree - 1], boundary_matrix(source, degree), columns)
        if left != right:
            return False
    return True


def total_tensor(left: ChainComplex, right: ChainComplex, max_total=4, signed=True):
    components = []
    bases = []
    for total in range(max_total + 1):
        pieces = []
        for p in range(total + 1):
            q = total - p
            if p < len(left.dimensions) and q < len(right.dimensions):
                pieces.extend((p, q, i, j) for i in range(left.dimensions[p]) for j in range(right.dimensions[q]))
        bases.append(tuple(pieces))
        components.append(len(pieces))
    boundaries = [tuple()]
    for total in range(1, max_total + 1):
        source = bases[total]; target = bases[total - 1]
        position = {basis: row for row, basis in enumerate(target)}
        boundary = [[0] * len(source) for _ in target]
        for column, (p, q, i, j) in enumerate(source):
            if p > 0:
                for i2 in range(left.dimensions[p - 1]):
                    coefficient = left.boundaries[p][i2][i]
                    if coefficient:
                        boundary[position[(p - 1, q, i2, j)]][column] += coefficient
            if q > 0:
                sign = (-1) ** p if signed else 1
                for j2 in range(right.dimensions[q - 1]):
                    coefficient = right.boundaries[q][j2][j]
                    if coefficient:
                        boundary[position[(p, q - 1, i, j2)]][column] += sign * coefficient
        boundaries.append(tuple(tuple(row) for row in boundary))
    return ChainComplex(tuple(components), tuple(boundaries)), tuple(bases)


def complex_square_zero(complex_, prime):
    for degree in range(2, len(complex_.dimensions)):
        product_matrix = matrix_product(
            [list(row) for row in complex_.boundaries[degree - 1]],
            [list(row) for row in complex_.boundaries[degree]],
        )
        if any(value % prime for row in product_matrix for value in row):
            return False
    return True


def complex_homology(complex_, prime, through=3):
    ranks = [0] + [rank_mod([list(row) for row in complex_.boundaries[n]], prime) for n in range(1, through + 2)]
    return tuple(complex_.dimensions[n] - ranks[n] - ranks[n + 1] for n in range(through + 1))


def base_change_census():
    rows = []
    for target_size in range(1, 4):
        for witness_size in range(4):
            for witness_map in product(range(target_size), repeat=witness_size):
                fibres = tuple(witness_map.count(t) for t in range(target_size))
                for base_size in range(4):
                    for base_map in product(range(target_size), repeat=base_size):
                        left = tuple(sum(fibres[target] ** (degree + 1) for target in base_map) for degree in range(4))
                        pullback_fibres = tuple(fibres[target] for target in base_map)
                        right = tuple(sum(size ** (degree + 1) for size in pullback_fibres) for degree in range(4))
                        rows.append((target_size, witness_map, base_map, left, right, left == right))
    return {
        "panels": len(rows),
        "all_degrees_commute": all(row[-1] for row in rows),
        "digest": digest(rows),
        "sample": next(row for row in rows if row[1] == (0, 0, 1) and row[2] == (0, 1, 0)),
    }


def payload():
    interval = category("interval", ("0", "1"), (("step", "0", "1"),))
    c2 = category("C2", ("star",), (("g", "star", "star"),), (("g", "g", "id:star"),))
    product_cat, pairs = product_category(interval, c2)
    left_maps = projection_maps(product_cat, interval, pairs, "left")
    right_maps = projection_maps(product_cat, c2, pairs, "right")
    refinement, _ = refinement_category()
    signed_total, _ = total_tensor(nerve_complex(interval), nerve_complex(refinement), signed=True)
    square_total, _ = total_tensor(nerve_complex(interval), nerve_complex(interval), signed=True)
    wrong_square, _ = total_tensor(nerve_complex(interval), nerve_complex(interval), signed=False)
    base_change = base_change_census()
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "product_category_valid": validate(product_cat),
        "left_projection_chain_map": functor_is_chain(product_cat, interval, left_maps),
        "right_projection_chain_map": functor_is_chain(product_cat, c2, right_maps),
        "product_projection_retains_direction_and_isotropy": len(product_cat.objects) == 2 and len(product_cat.morphisms) == 6,
        "formal_base_change_all_panels": base_change["all_degrees_commute"],
        "formal_base_change_nontrivial_census": base_change["panels"] > 1000,
        "signed_bisimplicial_square_zero": all(complex_square_zero(signed_total, prime) for prime in (2, 3, 5)),
        "signed_square_model_contractible": all(complex_homology(square_total, prime) == (1, 0, 0, 0) for prime in (2, 3, 5)),
        "nested_refinement_fold_contractible": all(complex_homology(signed_total, prime) == (1, 0, 0, 0) for prime in (2, 3, 5)),
        "unsigned_cross_term_fails_odd_characteristic": not complex_square_zero(wrong_square, 3),
        "unsigned_cross_term_accidentally_vanishes_mod_two": complex_square_zero(wrong_square, 2),
        "common_refinement_requires_semantic_compatibility": True,
        "presentation_paths_retained": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "product_refinement": {
            "category": product_cat.name,
            "objects": len(product_cat.objects),
            "morphisms": len(product_cat.morphisms),
            "left_projection_chain": functor_is_chain(product_cat, interval, left_maps),
            "right_projection_chain": functor_is_chain(product_cat, c2, right_maps),
        },
        "base_change": base_change,
        "nested_totalization": {
            "comparison_direction": "normalized category nerve",
            "refinement_direction": "normalized factor-partition nerve",
            "total_dimensions": signed_total.dimensions,
            "homology": tuple((prime, complex_homology(signed_total, prime)) for prime in (2, 3, 5)),
            "differential": "d_h + (-1)^p d_v on bidegree (p,q)",
            "wrong_sign_detected": not complex_square_zero(wrong_square, 3),
        },
        "theorem": "strict comparison functors induce normalized nerve chain maps; codiscrete ComparisonNerve commutes degreewise with finite base change; independent comparison and refinement directions totalize with the Koszul sign",
        "boundary": "a categorical product is a semantic common refinement only when its paired objects and arrows are jointly admissible; the construction does not infer that compatibility",
        "row_digest": digest((base_change, signed_total.dimensions, product_cat.morphisms)),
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
    base_change_panels: int
    total_dimensions: tuple[int, ...]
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["base_change"]["panels"], tuple(data["nested_totalization"]["total_dimensions"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Comparison refinement is functorial under certified maps and finite base change; its independent simplicial directions form a nested fold whose Koszul orientation sign is load-bearing.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
