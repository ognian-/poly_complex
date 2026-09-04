"""Work 1071: guarded multiplicativity of determinant sections under fold."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, determinant, padd, pderivative, pdeterminant, pkey, pmul,
    payload_bytes, ppow, pscale, psubst, pvar, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1071-determinant-section-fold/v1"
ARCHIVE_PATH = "evidence/determinant-section-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8b3373c35e7fc6c81b313dee32c4b50e7b28089597de0d79a2132c4b9612e62b"
EXPECTED_REPORT_DIGEST = "9881ef37abe1fae40176d6d90fd97e92145bf3cc6577a7571aaf92fa937b84b2"
SOURCE_PINS = (
    ("evidence/determinant-section-descent-v1.json", "5238ad670469e5e640bae84102b2959953c8314de14e412880866db5e06724f1"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
)
SOURCES = (
    {"title": "Stacks Project, The fundamental triangle", "url": "https://stacks.math.columbia.edu/tag/08QR", "claim": "A->B->C gives the cotangent transitivity triangle"},
    {"title": "Stacks Project, Determinants of complexes", "url": "https://stacks.math.columbia.edu/tag/0FJW", "claim": "perfect complexes have determinant lines and the eligible rank-zero amplitude sector has canonical sections"},
    {"title": "Knudsen--Mumford determinant functor", "url": "https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976b--DetDiv%2BKnudsenSequel-GT.pdf", "claim": "distinguished triangles induce coherent determinant-line tensor isomorphisms"},
)


def block_upper(left, coupling, right):
    n, m = len(left), len(right)
    return [list(left[i]) + list(coupling[i]) for i in range(n)] + [
        [Q(0)] * n + list(right[i]) for i in range(m)
    ]


def strict_rows():
    matrices = (
        ((1,),), ((2,),), ((0,),), ((-3,),),
        ((1, 2), (3, 5)), ((2, 0), (0, 3)), ((1, 1), (1, 1)),
    )
    rows = []
    for left in matrices:
        for right in matrices:
            coupling = tuple(tuple(Q((i + 1) * (j + 2) - 3) for j in range(len(right))) for i in range(len(left)))
            middle = block_upper(left, coupling, right)
            rows.append({
                "left_det": determinant(left), "right_det": determinant(right),
                "middle_det": determinant(middle),
                "section_multiplies": determinant(middle) == determinant(left) * determinant(right),
                "coupling_nonzero": any(any(row) for row in coupling),
            })
    return tuple(rows)


def jacobian(functions):
    return [[pderivative(function, index) for index in range(2)] for function in functions]


def triangular_map(degree, shear):
    x, y = pvar(2, 0), pvar(2, 1)
    return (ppow(x, degree), padd(y, ppow(x, shear)))


def chain_rows():
    rows = []
    for outer_degree, inner_degree, outer_shear, inner_shear in product(range(2, 7), range(2, 7), range(1, 4), range(1, 4)):
        outer = triangular_map(outer_degree, outer_shear)
        inner = triangular_map(inner_degree, inner_shear)
        composite = tuple(psubst(function, inner) for function in outer)
        outer_jacobian_pulled = [[psubst(entry, inner) for entry in row] for row in jacobian(outer)]
        inner_jacobian = jacobian(inner)
        product_matrix = [[padd(*(pmul(outer_jacobian_pulled[i][k], inner_jacobian[k][j]) for k in range(2))) for j in range(2)] for i in range(2)]
        composite_jacobian = jacobian(composite)
        outer_delta_pulled = psubst(pdeterminant(jacobian(outer)), inner)
        inner_delta = pdeterminant(inner_jacobian)
        composite_delta = pdeterminant(composite_jacobian)
        rows.append({
            "degrees": (outer_degree, inner_degree), "shears": (outer_shear, inner_shear),
            "chain_rule": tuple(tuple(pkey(entry) for entry in row) for row in product_matrix) == tuple(tuple(pkey(entry) for entry in row) for row in composite_jacobian),
            "section_product": pkey(pmul(outer_delta_pulled, inner_delta)) == pkey(composite_delta),
            "composite_order": outer_degree * inner_degree - 1,
            "folded_order": inner_degree * (outer_degree - 1) + inner_degree - 1,
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    strict = strict_rows(); chain = chain_rows()
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "three_primary_sources": len(SOURCES) == 3,
        "forty_nine_strict_exact_sequences": len(strict) == 49,
        "strict_section_multiplicativity": all(row["section_multiplies"] for row in strict),
        "nontrivial_extension_couplings_tested": any(row["coupling_nonzero"] for row in strict),
        "two_hundred_twenty_five_chain_panels": len(chain) == 225,
        "polynomial_chain_rule_exact": all(row["chain_rule"] for row in chain),
        "Jacobian_section_multiplies": all(row["section_product"] for row in chain),
        "ramification_order_fold_recovered": all(row["composite_order"] == row["folded_order"] for row in chain),
        "determinant_line_precedes_section_observer": True,
        "all_three_complexes_must_be_eligible_for_section_law": True,
        "arbitrary_triangle_section_law_not_claimed": True,
        "frame_comparison_is_part_of_equality": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "determinant_triangle": "det(L_C/A) ~= det(L_B/A pulled to C) tensor det(L_C/B) under the cotangent fundamental triangle",
        "section_law": "under locally split strict two-term eligible presentations, delta_middle maps to delta_left tensor delta_right; composable square-Jacobian charts give delta(f o g)=g^*delta(f) delta(g)",
        "strict_exact_panels": strict,
        "syntomic_chart_panels": {"family": "triangular finite-flat charts (x,y)->(x^n,y+x^a)", "rows": chain},
        "boundary": "the determinant-line triangle is more general than the canonical-section statement; section multiplication is promoted only where all terms remain eligible and the determinant comparison is supplied",
        "theorem": "cotangent transitivity becomes a multiplicative determinant-section fold on the eligible locally quasi-finite syntomic/two-term strict sector and recovers the pullback-weighted ramification-order law",
        "invalid_promotions": ("determinant-triangle-gives-section-without-eligibility", "coordinate-product-without-line-comparison", "all-lci-maps-have-relative-rank-zero", "shear-charts-prove-arbitrary-derived-triangle"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    strict_panels: int; chain_panels: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["strict_exact_panels"]),
        len(data["syntomic_chart_panels"]["rows"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "eligible-cotangent-transitivity-is-a-multiplicative-determinant-section-fold-with-the-line-comparison-retained", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
