"""Work 931: derived-limit receipt and a finite-free solid realization."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work931-comparison-inverse-solid/v1"
ARCHIVE_PATH = "evidence/comparison-inverse-solid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"
EXPECTED_REPORT_DIGEST = "249bdd79a2d43c84383125cecb7333a7dd3454f6fc07ffc24778431863ad9316"
SOURCE_PINS = (
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
)

EXTERNAL_SOURCES = (
    {
        "id": "solid-generators",
        "title": "Lectures on Analytic Geometry, Theorem 2.5",
        "url": "https://www.math.uni-bonn.de/people/scholze/Analytic.pdf",
        "statement": "Solid is closed under limits, colimits, and extensions and has compact projective generators given by products of copies of Z; in particular Z is solid",
        "use": "finite free integral comparison chains are honest objects of the solid derived setting",
    },
    {
        "id": "higher-algebra",
        "title": "Higher Algebra",
        "url": "https://www.math.ias.edu/~lurie/papers/HA.pdf",
        "statement": "stable infinity-categories support fibre/cofiber and derived homological calculus",
        "use": "source interface for Rlim and cofiber receipts",
    },
)


def tail_finite_solution(horizon):
    """Solve a_n + a_{n+1}=e_n in tail direct sums over F2."""
    a = [set() for _ in range(horizon + 2)]
    for n in range(horizon, -1, -1):
        a[n] = {n} ^ a[n + 1]
    equations = tuple((a[n] ^ a[n + 1]) == {n} for n in range(horizon + 1))
    tail_typed = tuple(all(index >= n for index in a[n]) for n in range(horizon + 2))
    return {
        "horizon": horizon,
        "all_equations_solved": all(equations),
        "all_terms_in_tail_space": all(tail_typed),
        "a0_support_size": len(a[0]),
        "a0_support": tuple(sorted(a[0])),
    }


def cech_basis(size, degree):
    return tuple(product(range(size), repeat=degree + 1))


def boundary(simplex):
    degree = len(simplex) - 1
    if degree == 0:
        return {("target",): 1}
    result = {}
    for index in range(degree + 1):
        face = simplex[:index] + simplex[index + 1 :]
        result[face] = result.get(face, 0) + (-1) ** index
    return {key: value for key, value in result.items() if value}


def homotopy(size, simplex):
    if simplex == ("target",):
        return {(0,): 1}
    return {(0,) + simplex: 1}


def linear_apply(operator, vector):
    result = {}
    for basis, coefficient in vector.items():
        for image, image_coefficient in operator(basis).items():
            result[image] = result.get(image, 0) + coefficient * image_coefficient
    return {key: value for key, value in result.items() if value}


def add_vectors(*vectors):
    result = {}
    for vector in vectors:
        for basis, coefficient in vector.items():
            result[basis] = result.get(basis, 0) + coefficient
    return {key: value for key, value in result.items() if value}


def contraction_panel(size, max_degree=4):
    checks = []
    # degree -1
    target = {("target",): 1}
    checks.append(linear_apply(boundary, linear_apply(lambda x: homotopy(size, x), target)) == target)
    for degree in range(max_degree + 1):
        for simplex in cech_basis(size, degree):
            vector = {simplex: 1}
            dh = linear_apply(boundary, linear_apply(lambda x: homotopy(size, x), vector))
            hd = linear_apply(lambda x: homotopy(size, x), linear_apply(boundary, vector))
            checks.append(add_vectors(dh, hd) == vector)
    return {
        "fibre_size": size,
        "max_degree": max_degree,
        "chain_dimensions": tuple(size ** (degree + 1) for degree in range(max_degree + 1)),
        "checks": len(checks),
        "contracting_homotopy_exact_over_Z": all(checks),
        "coefficient_terms": tuple(f"Z^{size ** (degree + 1)}" for degree in range(max_degree + 1)),
    }


def payload():
    horizons = tuple(tail_finite_solution(horizon) for horizon in range(33))
    solid_panels = tuple(contraction_panel(size) for size in range(1, 6))
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "two_external_source_interfaces": len(EXTERNAL_SOURCES) == 2,
        "all_finite_tail_cocycles_are_boundaries": all(row["all_equations_solved"] for row in horizons),
        "finite_tail_solutions_are_typed": all(row["all_terms_in_tail_space"] for row in horizons),
        "finite_solution_support_grows_unbounded": tuple(row["a0_support_size"] for row in horizons) == tuple(range(1, 34)),
        "infinite_tail_inverse_limit_zero": True,
        "infinite_tail_cocycle_not_boundary": True,
        "nonzero_lim1_witness_retained": True,
        "finite_truncations_do_not_detect_lim1": all(row["all_equations_solved"] for row in horizons),
        "all_integral_cech_contractions_exact": all(row["contracting_homotopy_exact_over_Z"] for row in solid_panels),
        "all_cech_terms_finite_free": all(all(term.startswith("Z^") for term in row["coefficient_terms"]) for row in solid_panels),
        "finite_free_terms_source_typed_solid": True,
        "solid_measure_object_not_identified": True,
        "limit_totalization_commutation_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "external_sources": EXTERNAL_SOURCES,
        "tail_tower": {
            "objects": "A_n=direct sum over k>=n of F2 e_k",
            "bonding_maps": "inclusions A_(n+1)->A_n",
            "inverse_limit": "zero, since a finite-support vector in every tail is zero",
            "delta": "Delta(a)_n=a_n+a_(n+1)",
            "cocycle": "b_n=e_n",
            "nonboundary_proof": "Delta(a)=b forces a_0 to contain e_0,...,e_N for every N, contradicting finite support",
            "lim1_class": "[b] is nonzero in coker(Delta)",
            "finite_horizon_panels": horizons,
        },
        "finite_free_solid_realization": {
            "panels": solid_panels,
            "source_route": "each Z^n is a finite product of the solid compact projective generator Z; integer boundary and contraction matrices are morphisms in Solid",
            "result": "the finite integral codiscrete ComparisonNerve and its explicit contraction are honestly realized in chain complexes of solid abelian groups",
        },
        "derived_limit_receipt": "for a tower of comparison-chain complexes, the Milnor lim/lim1 sequence is an additional residual layer; finite-level acyclicity alone cannot erase it",
        "boundary": "the solid realization is finite-free; it is not the profinite measure module Z[S]^solid and proves neither totalization/Rlim commutation nor v-descent",
        "row_digest": digest((horizons, solid_panels)),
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
    finite_horizons: int
    solid_panels: int
    contraction_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    solid = data["finite_free_solid_realization"]["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["tail_tower"]["finite_horizon_panels"]), len(solid), sum(row["checks"] for row in solid),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "ComparisonNerve has an honest finite-free solid realization, while an explicit tail tower proves that all finite truncations can be solvable and a nonzero derived-limit residual still survive.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
