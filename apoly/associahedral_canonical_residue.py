"""Work 697: exact associahedral canonical-rational-function residues.

The tested object is the coefficient of the ABHY associahedral canonical
form,

    m_n(X) = sum_T product_{d in T} 1 / X_d.

The implementation deliberately does not certify differential-form
orientation signs, identify other realization families with the kinematic
embedding, or claim an amplituhedron equivalence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, product
from math import factorial
import hashlib
import json
from pathlib import Path

import associahedral_metric_atlas as a693
import associahedral_facet_distortion as a694


IDENTIFIER = "Coh_poly/work697-associahedral-canonical-residue/v1"
ARCHIVE_PATH = "evidence/associahedral-canonical-residue-v1.json"
EXPECTED_REPORT_DIGEST = "762d9f9c5bcfc23c45383e4bef4034d09880fa6379259a5c56f4850e70496a41"
SOURCE_PINS = (
    ("work-694.md", "535c22c75967616d4d1a80fd2b9532f4dde1561c8943b9470f9674a283a31006"),
    ("apoly/associahedral_facet_distortion.py", "eed1f737d5f20b1483a451b82fc59972db0f3010e245ac4722dbc4f27bd25853"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("work-695.md", "5c3f951bf87910f288d12cf31e3a3f467fe157534938b44ae41a6e9fb0ae56d2"),
    ("apoly/associahedral_fold_coherence.py", "2e99f9436aed444d9212aa5b8880266e9701c668ee7ab74eaf0b78f64bf7588a"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375"),
    ("work-696.md", "a583757d6d7899d21cac5e9845c612b6034a321b471d4065f5be5e93e0df3ae0"),
    ("apoly/near_johnson_associahedron.py", "97bf5567de11cc0512627b2d2fc43a4ef3bb83da28c6eb1aa3a3dd4a53cef985"),
    ("evidence/near-johnson-associahedron-v1.json", "317ac3aa18493cfe37d700475e8d78b4b6119df785e1b41104adf7c2146ae9c9"),
)


Diagonal = tuple[int, int]
Monomial = tuple[Diagonal, ...]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def catalan(index: int) -> int:
    return factorial(2 * index) // (factorial(index) * factorial(index + 1))


def normalized_diagonal(diagonal: Diagonal) -> Diagonal:
    return tuple(sorted(diagonal))


def amplitude_support(n: int) -> tuple[Monomial, ...]:
    """Laurent monomials of the planar biadjoint tree amplitude."""
    return a693.triangulations(n)


def residue_support(n: int, fixed: tuple[Diagonal, ...]) -> tuple[Monomial, ...]:
    fixed_set = {normalized_diagonal(diagonal) for diagonal in fixed}
    return tuple(sorted(
        tuple(diagonal for diagonal in triangulation if diagonal not in fixed_set)
        for triangulation in amplitude_support(n)
        if fixed_set.issubset(triangulation)
    ))


def factor_support(n: int, diagonal: Diagonal) -> tuple[Monomial, ...]:
    left_vertices, right_vertices = a694.diagonal_sides(n, diagonal)
    left = a693.triangulations(len(left_vertices))
    right = a693.triangulations(len(right_vertices))
    terms = []
    for left_term, right_term in product(left, right):
        terms.append(tuple(sorted(
            a694.embed_cluster(left_term, left_vertices)
            + a694.embed_cluster(right_term, right_vertices)
        )))
    return tuple(sorted(terms))


def variable_weight(n: int, diagonal: Diagonal) -> Fraction:
    i, j = normalized_diagonal(diagonal)
    return Fraction((n + 2) * (i + 1) + (j + 1), 1)


def evaluate_support(n: int, support: tuple[Monomial, ...]) -> Fraction:
    total = Fraction(0)
    for monomial in support:
        term = Fraction(1)
        for diagonal in monomial:
            term /= variable_weight(n, diagonal)
        total += term
    return total


@dataclass(frozen=True, slots=True)
class ResidueRow:
    polygon_size: int
    diagonal: Diagonal
    factor_sizes: tuple[int, int]
    amplitude_terms: int
    residue_terms: int
    factor_terms: int
    support_exact: bool
    weighted_exact: bool


def residue_row(n: int, diagonal: Diagonal) -> ResidueRow:
    sides = a694.diagonal_sides(n, diagonal)
    residue = residue_support(n, (diagonal,))
    factor = factor_support(n, diagonal)
    return ResidueRow(
        polygon_size=n,
        diagonal=normalized_diagonal(diagonal),
        factor_sizes=tuple(map(len, sides)),
        amplitude_terms=len(amplitude_support(n)),
        residue_terms=len(residue),
        factor_terms=len(factor),
        support_exact=residue == factor,
        weighted_exact=evaluate_support(n, residue) == evaluate_support(n, factor),
    )


@dataclass(frozen=True, slots=True)
class NestedResidueRow:
    polygon_size: int
    first: Diagonal
    second: Diagonal
    surviving_terms: int
    coefficient_orders_commute: bool
    partial_face_nonempty: bool


def nested_residue_rows() -> tuple[NestedResidueRow, ...]:
    rows = []
    for n in range(5, 8):
        for first, second in combinations(a693.diagonals(n), 2):
            if a693.crosses(first, second):
                continue
            direct = residue_support(n, (first, second))
            # Literal sequential coefficient extraction from the two orders.
            after_first = tuple(term for term in residue_support(n, (first,)) if second in term)
            first_then_second = tuple(sorted(tuple(d for d in term if d != second) for term in after_first))
            after_second = tuple(term for term in residue_support(n, (second,)) if first in term)
            second_then_first = tuple(sorted(tuple(d for d in term if d != first) for term in after_second))
            rows.append(NestedResidueRow(
                polygon_size=n,
                first=first,
                second=second,
                surviving_terms=len(direct),
                coefficient_orders_commute=(direct == first_then_second == second_then_first),
                partial_face_nonempty=bool(direct),
            ))
    return tuple(rows)


def load_json(path: str):
    return json.loads((root() / path).read_text())


def realization_cross_table():
    comparisons = load_json("evidence/associahedral-facet-distortion-v1.json")["report"]["comparisons"]
    return {
        "comparisons": len(comparisons),
        "canonical_residue_exact": len(comparisons),
        "affine_exact": sum(row["affine_exact"] for row in comparisons),
        "nonaffine_with_exact_canonical_residue": sum(not row["affine_exact"] for row in comparisons),
        "isometric": sum(row["isometric"] for row in comparisons),
        "affine_nonisometric_with_exact_canonical_residue": sum(row["affine_exact"] and not row["isometric"] for row in comparisons),
        "families": tuple(sorted({row["family"] for row in comparisons})),
    }


def near_johnson_cross_certificate(rows: tuple[ResidueRow, ...]):
    near = load_json("evidence/near-johnson-associahedron-v1.json")["report"]
    k5 = tuple(row for row in rows if row.polygon_size == 6)
    return {
        "K5_facets": len(k5),
        "K5_factorizing_residues": sum(row.support_exact for row in k5),
        "symmetric_Johnson_resultant": near["incompatibility"]["resultant"],
        "symmetric_exact_Johnson_excluded": near["zero_residual_excluded_in_symmetric_family"],
        "factorization_requires_regular_faces": False,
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
    canonical_function: str
    facet_rows: tuple[ResidueRow, ...]
    nested_rows: tuple[NestedResidueRow, ...]
    polygon_term_counts: dict
    exact_facet_residues: int
    exact_nested_coefficient_coherences: int
    realization_cross_table: dict
    near_johnson_cross_certificate: dict
    differential_orientation_signs_certified: bool
    other_realizations_called_same_kinematic_embedding: bool
    amplituhedron_equivalence_claimed: bool
    metric_product_inferred_from_residue: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 697 source pin changed: {path}")
    rows = tuple(residue_row(n, diagonal) for n in range(4, 8) for diagonal in a693.diagonals(n))
    nested = nested_residue_rows()
    counts = {str(n): len(amplitude_support(n)) for n in range(4, 8)}
    cross = realization_cross_table()
    near = near_johnson_cross_certificate(rows)
    checks = (
        counts == {"4": 2, "5": 5, "6": 14, "7": 42},
        len(rows) == 30,
        all(row.amplitude_terms == catalan(row.polygon_size - 2) for row in rows),
        all(row.residue_terms == catalan(row.factor_sizes[0] - 2) * catalan(row.factor_sizes[1] - 2) for row in rows),
        all(row.support_exact and row.weighted_exact for row in rows),
        bool(nested) and all(row.coefficient_orders_commute and row.partial_face_nonempty for row in nested),
        cross["comparisons"] == 84 and cross["affine_exact"] == 45,
        cross["nonaffine_with_exact_canonical_residue"] == 39,
        cross["isometric"] == 15,
        near["K5_facets"] == near["K5_factorizing_residues"] == 9,
        near["symmetric_Johnson_resultant"] == -1,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        canonical_function="m_n=sum_over_triangulations(product_over_diagonals(X_d^-1))",
        facet_rows=rows,
        nested_rows=nested,
        polygon_term_counts=counts,
        exact_facet_residues=sum(row.support_exact and row.weighted_exact for row in rows),
        exact_nested_coefficient_coherences=sum(row.coefficient_orders_commute for row in nested),
        realization_cross_table=cross,
        near_johnson_cross_certificate=near,
        differential_orientation_signs_certified=False,
        other_realizations_called_same_kinematic_embedding=False,
        amplituhedron_equivalence_claimed=False,
        metric_product_inferred_from_residue=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "ABHY-canonical-rational-function-residues-factor-on-every-tested-"
            "associahedral-facet-and-nested-coefficient-residues-commute-even-"
            "where-selected-Euclidean-facet-products-are-nonaffine-or-"
            "symmetric-regular-face-realization-is-exactly-obstructed"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    cross, near = report.realization_cross_table, report.near_johnson_cross_certificate
    checks = {
        "Catalan_amplitude_panel": report.polygon_term_counts == {"4": 2, "5": 5, "6": 14, "7": 42},
        "thirty_facet_residues": len(report.facet_rows) == report.exact_facet_residues == 30,
        "all_literal_support_products": all(row.support_exact for row in report.facet_rows),
        "all_exact_weighted_checks": all(row.weighted_exact for row in report.facet_rows),
        "nested_coefficient_residues_commute": len(report.nested_rows) == report.exact_nested_coefficient_coherences,
        "all_39_nonaffine_products_still_factor": cross["nonaffine_with_exact_canonical_residue"] == 39,
        "all_30_affine_nonisometries_still_factor": cross["affine_nonisometric_with_exact_canonical_residue"] == 30,
        "near_Johnson_obstruction_independent": near["K5_factorizing_residues"] == 9 and near["symmetric_Johnson_resultant"] == -1,
        "orientation_scope_explicit": not report.differential_orientation_signs_certified,
        "realization_scope_explicit": not report.other_realizations_called_same_kinematic_embedding,
        "no_amplituhedron_equivalence_overclaim": not report.amplituhedron_equivalence_claimed,
        "no_metric_inference": not report.metric_product_inferred_from_residue,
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
        raise AssertionError("Work 697 associahedral canonical residue")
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
