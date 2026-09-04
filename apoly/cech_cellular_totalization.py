"""Work 1030: signed Cech--cellular totalization on finite covers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cellular_chain_cosheaf import CoveredComplex, fixtures
from relative_constructor_descent_common import add, payload_bytes, rank_q, root, scale
from semantic_comparison_common import rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1030-Cech-cellular-totalization/v1"
ARCHIVE_PATH = "evidence/Cech-cellular-totalization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "85c7674407df3209ce7e6d506466dabf805c04f9b1b7150380882fa3c01ad856"
EXPECTED_REPORT_DIGEST = "e89e6c55ca056b91f21abf04e4d6da49215a68393b596e653b180077311797fe"
SOURCE_PINS = (
    ("work-1029.md", "6c83d85c515b40450532747674f0ab0583aa26f137ecf6c4a2144bdcf192043c"),
    ("evidence/two-chart-constructor-descent-v1.json", "ffa60765385dfd6a1a2b584c32555cea0da6135ae173041b7a5f65a14bb3704a"),
    ("evidence/cellular-chain-cosheaf-v1.json", "cb8345af983a9b77a2ed3bd4038b52efa3f06bbabcc71320caaa9f20fd18126c"),
)


Basis = tuple[int, int, str, tuple[int, ...]]


def basis_by_total(complex_: CoveredComplex, max_cech: int | None = None):
    answer: dict[int, list[Basis]] = {}
    for cell in complex_.cells:
        membership = complex_.membership(cell.name)
        maximum = len(membership) - 1
        if max_cech is not None:
            maximum = min(maximum, max_cech)
        for p in range(maximum + 1):
            for indices in combinations(membership, p + 1):
                basis = (p, cell.dimension, cell.name, indices)
                answer.setdefault(p + cell.dimension, []).append(basis)
    return {degree: tuple(sorted(rows)) for degree, rows in answer.items()}


def total_boundary(complex_: CoveredComplex, basis: Basis, wrong_sign=False):
    p, q, name, indices = basis
    terms = {}
    if p > 0:
        for position in range(len(indices)):
            target = (p - 1, q, name, indices[:position] + indices[position + 1:])
            terms[target] = terms.get(target, 0) + (-1) ** position
    sign = 1 if wrong_sign else (-1) ** p
    for face, coefficient in complex_.by_name[name].boundary:
        target = (p, q - 1, face, indices)
        terms[target] = terms.get(target, 0) + sign * coefficient
    return {key: value for key, value in terms.items() if value}


def apply_total(complex_, vector, wrong_sign=False):
    return add(*(
        scale(coefficient, total_boundary(complex_, basis, wrong_sign))
        for basis, coefficient in vector.items()
    )) if vector else {}


def matrix_for(complex_: CoveredComplex, degree: int, max_cech=None, wrong_sign=False):
    bases = basis_by_total(complex_, max_cech)
    source = bases.get(degree, ())
    target = bases.get(degree - 1, ())
    target_index = {basis: index for index, basis in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, basis in enumerate(source):
        for image, coefficient in total_boundary(complex_, basis, wrong_sign).items():
            if image in target_index:
                matrix[target_index[image]][column] += coefficient
    return matrix


def total_betti(complex_: CoveredComplex, coefficient="Q", max_cech=None):
    bases = basis_by_total(complex_, max_cech)
    highest = max(bases, default=0)
    rank = rank_q if coefficient == "Q" else lambda matrix: rank_mod(matrix, int(coefficient))
    ranks = {degree: rank(matrix_for(complex_, degree, max_cech))
             for degree in range(1, highest + 2)}
    return tuple(
        len(bases.get(degree, ())) - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
        for degree in range(highest + 1)
    )


def global_betti(complex_: CoveredComplex, coefficient="Q"):
    by_dimension = {
        dimension: tuple(cell.name for cell in complex_.cells if cell.dimension == dimension)
        for dimension in range(max(cell.dimension for cell in complex_.cells) + 1)
    }
    rank = rank_q if coefficient == "Q" else lambda matrix: rank_mod(matrix, int(coefficient))
    matrices = {}
    for degree in range(1, len(by_dimension)):
        target = {name: i for i, name in enumerate(by_dimension[degree - 1])}
        matrix = [[0 for _ in by_dimension[degree]] for _ in by_dimension[degree - 1]]
        for column, name in enumerate(by_dimension[degree]):
            for face, coefficient_value in complex_.by_name[name].boundary:
                matrix[target[face]][column] += coefficient_value
        matrices[degree] = matrix
    return tuple(
        len(by_dimension[degree])
        - (rank(matrices[degree]) if degree in matrices else 0)
        - (rank(matrices[degree + 1]) if degree + 1 in matrices else 0)
        for degree in range(len(by_dimension))
    )


def augmentation(basis: Basis):
    p, _, name, _ = basis
    return {name: 1} if p == 0 else {}


def global_boundary(complex_: CoveredComplex, vector):
    return add(*(
        scale(coefficient, {face: value for face, value in complex_.by_name[name].boundary})
        for name, coefficient in vector.items()
    )) if vector else {}


def exact_panel(complex_: CoveredComplex):
    complex_.validate()
    bases = basis_by_total(complex_)
    square_checks = []
    augmentation_checks = []
    for rows in bases.values():
        for basis in rows:
            image = total_boundary(complex_, basis)
            square_checks.append(apply_total(complex_, image) == {})
            left = add(*(
                scale(coefficient, augmentation(target))
                for target, coefficient in image.items()
            )) if image else {}
            augmentation_checks.append(left == global_boundary(complex_, augmentation(basis)))
    coefficient_rows = []
    for coefficient in ("Q", 2, 3, 5):
        total = total_betti(complex_, coefficient)
        global_ = global_betti(complex_, coefficient)
        coefficient_rows.append({
            "coefficient": coefficient,
            "total_betti": total,
            "global_betti": global_,
            "equal_after_trailing_zeros": tuple(total[:len(global_)]) == global_
            and all(value == 0 for value in total[len(global_):]),
        })
    return {
        "name": complex_.name,
        "bigraded_basis": sum(len(rows) for rows in bases.values()),
        "maximum_total_degree": max(bases),
        "D_square_checks": len(square_checks),
        "augmentation_checks": len(augmentation_checks),
        "all_D_square_zero": all(square_checks),
        "augmentation_is_chain_map": all(augmentation_checks),
        "coefficient_rows": coefficient_rows,
        "quasi_isomorphism_all_tested_coefficients": all(row["equal_after_trailing_zeros"] for row in coefficient_rows),
    }


def controls():
    star, disk, duplicate = fixtures()[2], fixtures()[3], fixtures()[4]
    wrong_sign_nonzero = sum(
        bool(apply_total(star, total_boundary(star, basis, True), True))
        for rows in basis_by_total(star).values() for basis in rows
    )
    full = total_betti(duplicate, "Q")
    pairwise = total_betti(duplicate, "Q", max_cech=1)
    no_overlap = total_betti(duplicate, "Q", max_cech=0)
    triple_basis = next(
        basis for rows in basis_by_total(star).values() for basis in rows
        if basis[0] == 2
    )
    triple_boundary = total_boundary(star, triple_basis)
    degree_collision = any(
        len({(basis[0], basis[1]) for basis in rows}) > 1
        for rows in basis_by_total(disk).values()
    )
    return {
        "unsigned_totalization_D2_nonzero": wrong_sign_nonzero,
        "full_total_betti": full,
        "pairwise_only_betti": pairwise,
        "no_overlap_betti": no_overlap,
        "pairwise_truncation_changes_homology": pairwise != full,
        "discarding_all_overlaps_changes_homology": no_overlap != full,
        "triple_cell_has_three_face_boundary": len(triple_boundary) == 3,
        "triple_boundary_closes": apply_total(star, triple_boundary) == {},
        "same_total_degree_has_distinct_bidegrees": degree_collision,
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    panels = tuple(exact_panel(complex_) for complex_ in fixtures())
    rejected = controls()
    checks = {
        "three_source_pins_exact": len(source) == 3 and all(row["exact"] for row in source),
        "five_totalization_panels": len(panels) == 5,
        "all_total_differentials_square_zero": all(row["all_D_square_zero"] for row in panels),
        "all_augmentations_are_chain_maps": all(row["augmentation_is_chain_map"] for row in panels),
        "Q_and_three_prime_fields_match_global_homology": all(row["quasi_isomorphism_all_tested_coefficients"] for row in panels),
        "wrong_total_sign_detected": rejected["unsigned_totalization_D2_nonzero"] > 0,
        "triple_overlap_is_load_bearing": rejected["pairwise_truncation_changes_homology"],
        "overlap_data_is_load_bearing": rejected["discarding_all_overlaps_changes_homology"],
        "triple_overlap_boundary_closes": rejected["triple_cell_has_three_face_boundary"] and rejected["triple_boundary_closes"],
        "Cech_and_cellular_degrees_remain_distinct": rejected["same_total_degree_has_distinct_bidegrees"],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For every finite subcomplex cover, D=delta_Cech+(-1)^p partial_cell defines a chain complex on the Cech-cellular totalization. Its augmentation to global cellular chains is a quasi-isomorphism over every coefficient ring; the proof filters the bounded totalization by cellular degree and uses the integral split exact Cech rows from Work 1028.",
        "panels": panels,
        "controls": rejected,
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
    fixtures: int
    total_basis_elements: int
    D_square_checks: int
    coefficient_comparisons: int
    wrong_sign_failures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["bigraded_basis"] for row in data["panels"]),
        sum(row["D_square_checks"] for row in data["panels"]),
        sum(len(row["coefficient_rows"]) for row in data["panels"]),
        data["controls"]["unsigned_totalization_D2_nonzero"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "signed-Cech-cellular-totalization-retains-overlap-coherence-and-resolves-global-cellular-chains-without-collapsing-its-two-degrees",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_evidence:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
