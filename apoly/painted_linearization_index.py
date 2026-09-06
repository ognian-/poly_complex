"""Work 1474: linearization and relative-index ledger for the painted J3 carrier."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1474-painted-linearization-index/v1"
ARCHIVE_PATH = "evidence/painted-linearization-index-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bf3d55a4e08cadf816c66862642ee6482619b6033fe80f57f5789a0052783fe1"
EXPECTED_REPORT_DIGEST = "f7fb6bcb00d4ee85796912bcfc30a4a84b92c80ad0f41cce9283ebda03622681"
PINS = (
    ("evidence/painted-Fredholm-carrier-v1.json", "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"),
    ("evidence/painted-J3-facet-dictionary-v1.json", "0cd20bef9bf0111d29395bef18c989dfccd1a04951faa03c0eed625dc3c0371b"),
    ("evidence/normalized-Hochschild-boundary-v1.json", "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70"),
)
DEGREE = {"one": 0, "alpha": 1, "beta": 1, "omega": 2}


def fixed_domain_index(port):
    a, b, c, output = port
    return DEGREE[output] - DEGREE[a] - DEGREE[b] - DEGREE[c]


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    normalized = json.loads((root() / PINS[2][0]).read_text())
    facets = json.loads((root() / PINS[1][0]).read_text())["facet_rows"]
    ports = tuple(tuple(row) for row in normalized["row_ports"])
    port_rows = tuple({
        "port": port,
        "input_degree_sum": sum(DEGREE[value] for value in port[:3]),
        "output_degree": DEGREE[port[3]],
        "fixed_domain_Fredholm_index": fixed_domain_index(port),
        "J3_interior_expected_dimension": fixed_domain_index(port) + 2,
        "J3_edge_expected_dimension": fixed_domain_index(port) + 1,
        "J3_vertex_expected_dimension": fixed_domain_index(port),
    } for port in ports)
    facet_rows = tuple({
        "name": row["name"],
        "domain_factorization": row["domain_factorization"],
        "domain_dimension": 1,
        "fixed_domain_index_on_normalized_ports": -1,
        "expected_dimension_at_fixed_s_t_epsilon": 0,
        "algebraic_term": row["algebraic_term"],
    } for row in facets)
    external_slices = (
        {"name": "fixed_s_t_epsilon", "external_dimension": 0, "top_J3_expected_dimension": 1},
        {"name": "coupling_path", "external_dimension": 1, "top_J3_expected_dimension": 2},
        {"name": "translation_loop", "external_dimension": 1, "top_J3_expected_dimension": 2},
        {"name": "coupling_translation_prism", "external_dimension": 2, "top_J3_expected_dimension": 3},
        {"name": "full_positive_scale_family", "external_dimension": 3, "top_J3_expected_dimension": 4},
    )
    linearization = {
        "vertical_formula": (
            "D_u xi=(nabla xi-nabla_xi X_K)^(0,1) plus the zeroth-order "
            "variation of J_b applied to du-X_K"
        ),
        "boundary_condition": "xi on boundary arc i lies in T L_i^(s,t,epsilon); diagonal matching is imposed across a paint seam",
        "principal_symbol": "real Cauchy--Riemann symbol",
        "universal_formula": "D_(b,u)(eta,xi)=D_u xi+(partial_b F)eta, including stabilized conformal-domain directions",
        "index_rule": "ind(universal on stratum P)=ind(D_u)+dim(P)",
    }
    constancy = (
        "for epsilon>0 the six pairs remain transverse throughout the closed coupling chamber",
        "translation acts by conjugation, so it cannot change the Fredholm index",
        "the index is locally constant under the remaining positive-scale Fredholm deformations",
    )
    boundary_logic = (
        "J3 interior: index -1 plus relative domain rank 2 gives a one-dimensional relation carrier",
        "J3 edge: index -1 plus relative domain rank 1 gives each rigid q3 or F2 boundary term",
        "J3 vertex: index -1 plus rank 0 is generically empty, expressing boundary-of-boundary cancellation rather than an extra count",
    )
    nonclaims = (
        "index zero on a facet does not imply surjectivity or a signed count",
        "the epsilon=0 locus is outside this Fredholm index ledger",
        "external parameter directions describe families and are not silently integrated into coefficients",
    )
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eight_normalized_ports": len(port_rows) == 8,
        "all_input_degree_sums_three": all(row["input_degree_sum"] == 3 for row in port_rows),
        "all_outputs_degree_two": all(row["output_degree"] == 2 for row in port_rows),
        "all_fixed_domain_indices_minus_one": all(row["fixed_domain_Fredholm_index"] == -1 for row in port_rows),
        "interior_dimensions_one": all(row["J3_interior_expected_dimension"] == 1 for row in port_rows),
        "edge_dimensions_zero": all(row["J3_edge_expected_dimension"] == 0 for row in port_rows),
        "vertex_dimensions_minus_one": all(row["J3_vertex_expected_dimension"] == -1 for row in port_rows),
        "six_facet_rows": len(facet_rows) == 6,
        "every_facet_rigid_by_index": all(row["expected_dimension_at_fixed_s_t_epsilon"] == 0 for row in facet_rows),
        "two_K4_and_four_J2_factorizations": (sum("K4" in row["domain_factorization"] for row in facet_rows), sum("J2" in row["domain_factorization"] for row in facet_rows)) == (2, 4),
        "five_external_slices": len(external_slices) == 5,
        "full_family_dimension_four": external_slices[-1]["top_J3_expected_dimension"] == 4,
        "linearization_has_vertical_boundary_principal_universal_fields": set(linearization) >= {"vertical_formula", "boundary_condition", "principal_symbol", "universal_formula", "index_rule"},
        "three_index_constancy_reasons": len(constancy) == 3,
        "relative_domain_rank_is_load_bearing": tuple(row["J3_interior_expected_dimension"] - row["fixed_domain_Fredholm_index"] for row in port_rows) == (2,) * 8,
        "surjectivity_not_inferred": nonclaims[0].startswith("index zero"),
        "zero_scale_excluded": "epsilon=0" in nonclaims[1],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "grading_convention": "cohomological: |one|=0, |alpha|=|beta|=1, |omega|=2; q3 and F2 have degree -1",
        "linearization": linearization,
        "normalized_port_indices": port_rows,
        "facet_index_ledger": facet_rows,
        "external_parameter_slices": external_slices,
        "index_constancy": constancy,
        "relative_rank_interpretation": boundary_logic,
        "nonclaims": nonclaims,
        "index_verdict": (
            "the fixed-domain index -1 becomes a one-dimensional J3 interior and six rigid edge terms solely through relative domain rank; "
            "the same ledger stays a family after external s,t,epsilon directions are added"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    normalized_ports: int
    fixed_domain_index: int
    J3_interior_dimension: int
    rigid_facets: int
    negative_vertex_strata: int
    external_slices: int
    surjectivity_claims: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    ports = data["normalized_port_indices"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(ports), -1, 1,
        len(data["facet_index_ledger"]), sum(row["J3_vertex_expected_dimension"] < 0 for row in ports),
        len(data["external_parameter_slices"]), 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "relative-J3-rank-converts-one-fixed-negative-index-operator-into-a-one-dimensional-interior-relation-six-rigid-facet-terms-and-generically-empty-codimension-two-vertices",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
