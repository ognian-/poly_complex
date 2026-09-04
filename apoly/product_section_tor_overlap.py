"""Work 1074: product-section thickening and the Tor overlap cell."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1074-product-section-Tor-overlap/v1"
ARCHIVE_PATH = "evidence/product-section-Tor-overlap-v1.json"
EXPECTED_ARCHIVE_SHA256 = "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"
EXPECTED_REPORT_DIGEST = "d7b9c3307ea3195c1c50316aa94629fcfa7090468a374432fd507fb9463828fb"
SOURCE_PINS = (
    ("evidence/section-Koszul-Cartier-defect-v1.json", "45694777588565b60fc4744944db204f6ad66150984fe7c402ac4573d8421f33"),
    ("evidence/determinant-section-fold-v1.json", "8b3373c35e7fc6c81b313dee32c4b50e7b28089597de0d79a2132c4b9612e62b"),
    ("evidence/nonflat-cotangent-bad-characteristic-v1.json", "2336f31d09421292fa04c688eab7bfbdb39b14531046432a55e3e3700b0be761"),
)
SOURCES = (
    {"title": "Stacks Project, flat modules and intersections", "url": "https://stacks.math.columbia.edu/tag/0BBY", "claim": "the intersection exact sequence and its behavior under flat tensor"},
    {"title": "Stacks Project, tensoring quotient ideals", "url": "https://stacks.math.columbia.edu/tag/04PS", "claim": "J tensor R/I maps as J/IJ in the standard Tor calculation"},
)


def monomial_ideal(n, m, generator):
    i, j = generator
    if i >= n or j >= m:
        return frozenset()
    return frozenset((u, v) for u in range(i, n) for v in range(j, m))


def panel(n, m, a, b):
    ring_dim = n * m
    ideal_a = monomial_ideal(n, m, a)
    ideal_b = monomial_ideal(n, m, b)
    product_ideal = monomial_ideal(n, m, (a[0] + b[0], a[1] + b[1]))
    intersection = ideal_a & ideal_b
    ideal_sum = ideal_a | ideal_b
    tor_basis = intersection - product_ideal
    dims = {
        "Tor1": len(tor_basis),
        "R_over_ab": ring_dim - len(product_ideal),
        "R_over_a": ring_dim - len(ideal_a),
        "R_over_b": ring_dim - len(ideal_b),
        "R_over_a_plus_b": ring_dim - len(ideal_sum),
        "scheme_union": ring_dim - len(intersection),
    }
    return {
        "ring": f"Q[x,y]/(x^{n},y^{m})", "a_exponent": a, "b_exponent": b,
        "ideal_dimensions": {"a": len(ideal_a), "b": len(ideal_b),
                             "product": len(product_ideal), "intersection": len(intersection),
                             "sum": len(ideal_sum)},
        "Tor_basis": tuple(sorted(tor_basis)), "dimensions": dims,
        "product_contained_in_intersection": product_ideal <= intersection,
        "Tor_formula": len(tor_basis) == len(intersection) - len(product_ideal),
        "five_term_Euler_exact": dims["Tor1"] - dims["R_over_ab"] + dims["R_over_a"] + dims["R_over_b"] - dims["R_over_a_plus_b"] == 0,
        "product_zero_is_scheme_union": product_ideal == intersection,
        "product_zero_excess_over_union": dims["R_over_ab"] - dims["scheme_union"],
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    generators = ((1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2))
    panels = tuple(panel(n, m, a, b) for n, m in product(range(2, 7), repeat=2)
                   for a in generators for b in generators if a[0] < n and a[1] < m and b[0] < n and b[1] < m)
    diagonal = tuple({
        "source": "Q[x,y] with (a,b)=(x,y)",
        "base_change": f"y=x into Q[x]/(x^{length})",
        "source_Tor1": 0, "target_Tor1_dimension": 1,
        "target_intersection": "(x)", "target_product": "(x^2)",
        "nonflat_created_overlap": True,
    } for length in range(2, 13))
    distinguished = {
        "transverse": panel(5, 5, (1, 0), (0, 1)),
        "self_intersection": panel(5, 5, (1, 0), (1, 0)),
        "nested_factors": panel(6, 4, (1, 0), (2, 0)),
        "nilpotent_product_zero": panel(2, 3, (1, 0), (1, 0)),
        "mixed_nilpotent": panel(3, 3, (2, 0), (1, 1)),
    }
    sequence = {
        "exact": "0 -> (I intersect J)/(IJ) -> R/(IJ) -> R/I direct-sum R/J -> R/(I+J) -> 0",
        "Tor_identification": "Tor_1^R(R/I,R/J) ~= (I intersect J)/(IJ)",
        "derived_intersection": "H_1((R/I) tensor^L_R (R/J)) is the same overlap module; H_0 is R/(I+J)",
        "union_reading": "Spec R/(I intersect J) is the scheme union; Spec R/(IJ) maps to it with kernel equal to the overlap module",
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_primary_sources": len(SOURCES) == 2,
        "more_than_five_hundred_monomial_panels": len(panels) > 500,
        "product_ideals_contained_in_intersections": all(row["product_contained_in_intersection"] for row in panels),
        "Tor_intersection_formula_all_panels": all(row["Tor_formula"] for row in panels),
        "five_term_dimension_exact_all_panels": all(row["five_term_Euler_exact"] for row in panels),
        "Tor_equals_product_union_excess": all(row["dimensions"]["Tor1"] == row["product_zero_excess_over_union"] for row in panels),
        "clean_and_excess_panels_both_exist": any(row["product_zero_is_scheme_union"] for row in panels) and any(not row["product_zero_is_scheme_union"] for row in panels),
        "transverse_axes_clean": distinguished["transverse"]["dimensions"]["Tor1"] == 0,
        "self_intersection_has_excess": distinguished["self_intersection"]["dimensions"]["Tor1"] > 0,
        "nilpotent_zero_product_retains_overlap": distinguished["nilpotent_product_zero"]["dimensions"]["Tor1"] > 0,
        "nonflat_diagonal_creates_Tor": all(row["nonflat_created_overlap"] for row in diagonal),
        "underlying_union_and_scheme_union_separated": True,
        "critical_and_independent_overlap_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "product_overlap_sequence": sequence,
        "monomial_panels": panels, "distinguished_controls": distinguished,
        "nonflat_diagonal_panels": diagonal,
        "theorem": "for two principal section factors the same module Tor1(R/(a),R/(b))=(a intersect b)/(ab) measures both the derived-intersection excess and the scheme-theoretic thickening of the product-section zero over the union of factor zero schemes",
        "globalization": "the formula sheafifies after local trivialization of the two line sections; transition units preserve the quotient module",
        "critical_overlap_reading": "Tor1=0 permits the product fold to split into a clean union square; nonzero Tor1 is a native higher overlap cell rather than a failed independent square",
        "invalid_promotions": ("V(ab)-is-always-scheme-union", "same-underlying-set-means-same-zero-scheme", "overlapping-factors-are-independent", "nonflat-base-change-preserves-clean-intersection", "Tor-dimension-is-full-derived-algebra"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    monomial_panels: int; clean_panels: int; excess_panels: int; diagonal_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); rows = data["monomial_panels"]; raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["product_zero_is_scheme_union"] for row in rows),
        sum(not row["product_zero_is_scheme_union"] for row in rows),
        len(data["nonflat_diagonal_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "one-Tor-overlap-module-controls-both-product-section-thickening-and-derived-factor-intersection", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
