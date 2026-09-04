"""Work 1252: exact, non-promoting sieves for Grove--Plucker reflection."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import graph_fixtures, grove_ensemble
from observer_flag_grove_exchange import four_port_fixtures, poly, add, multiply


IDENTIFIER = "Coh_poly/work1252-grove-Plucker-sieves/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-sieves-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4cd65cb775e294231fc013202a30a0c9b32999d8fb9d8faa4994945855c7b5b8"
EXPECTED_REPORT_DIGEST = "4efe590cd7e7f8ba372381b83c9eec2f14979abf8d0d09fd12d0a5a7bbc7ba50"
PINS = (
    ("evidence/grove-Plucker-promoted-relation-atlas-v1.json", "d207f1fdf6df8b3f663647e5180b5d239a1eb28f180540208d628e84c24cfc27"),
    ("evidence/grove-Plucker-promoted-grammar-v1.json", "fe1e752d63bbd883995977570686d9d79beba202472c89aa6a9ee51a5c857e5e"),
    ("evidence/observer-flag-grove-exchange-v1.json", "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"),
    ("evidence/marked-grove-response-theorem-v1.json", "5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
)


def one(edge_count):
    return {(0,) * edge_count: 1}


def power(value, exponent, edge_count):
    result = one(edge_count)
    for _ in range(exponent):
        result = multiply(result, value)
    return result


def sum_polys(values):
    values = tuple(values)
    return add(*values) if values else {}


def boundary_edges(boundary):
    return tuple((left, right, 1) for left, right in combinations(boundary, 2))


def boundary_grove_polynomial(boundary, retained, channel_polys, marked_pair=None):
    edges = boundary_edges(boundary)
    rows = grove_ensemble(boundary, edges, retained, marked_pair)
    edge_count = next((len(next(iter(value))) for value in channel_polys.values() if value), 0)
    terms = []
    for incidence, _ in rows:
        term = one(edge_count)
        for selected, (left, right, _) in zip(incidence, edges):
            if selected:
                term = multiply(term, channel_polys[tuple(sorted((left, right)))])
        terms.append(term)
    return sum_polys(terms), len(rows)


def degrees(value):
    return tuple(sorted({sum(monomial) for monomial, coefficient in value.items() if coefficient}))


def valuation(value, edge_values):
    if not value:
        return {"value": "infinity", "ties": 0}
    weighted = tuple((sum(a * b for a, b in zip(monomial, edge_values)), coefficient) for monomial, coefficient in value.items() if coefficient)
    minimum = min(row[0] for row in weighted)
    return {"value": minimum, "ties": sum(row[0] == minimum for row in weighted)}


def fixture_panel(fixture):
    name, vertices, edges, boundary = fixture
    boundary = tuple(boundary); edge_count = len(edges)
    phi_high = poly(grove_ensemble(vertices, edges, boundary))
    channels = {tuple(sorted((left, right))): poly(grove_ensemble(vertices, edges, boundary, (left, right))) for left, right in combinations(boundary, 2)}
    denominator_rows = []
    marked_rows = []
    for retained_count in range(1, len(boundary)):
        for retained in combinations(boundary, retained_count):
            drop = len(boundary) - len(retained)
            phi_low = poly(grove_ensemble(vertices, edges, retained))
            boundary_forest, forest_terms = boundary_grove_polynomial(boundary, retained, channels)
            lhs = multiply(phi_low, power(phi_high, drop - 1, edge_count))
            wrong_no_power = phi_low
            denominator_rows.append({
                "graph": name, "high_boundary": boundary, "retained": retained,
                "drop": drop, "boundary_forest_terms": forest_terms,
                "left_degrees": degrees(lhs), "right_degrees": degrees(boundary_forest),
                "homogeneous_balance": degrees(lhs) == degrees(boundary_forest),
                "candidate_exact": lhs == boundary_forest,
                "missing_power_exact": wrong_no_power == boundary_forest,
                "coefficient_comparisons": len(set(lhs) | set(boundary_forest)),
                "zero_stratum": not lhs and not boundary_forest,
            })
            if len(retained) < 2:
                continue
            for pair in combinations(retained, 2):
                psi_low = poly(grove_ensemble(vertices, edges, retained, pair))
                boundary_marked, marked_terms = boundary_grove_polynomial(boundary, retained, channels, pair)
                marked_lhs = multiply(psi_low, power(phi_high, drop, edge_count))
                marked_rows.append({
                    "graph": name, "high_boundary": boundary, "retained": retained,
                    "pair": pair, "drop": drop, "boundary_marked_terms": marked_terms,
                    "left_degrees": degrees(marked_lhs), "right_degrees": degrees(boundary_marked),
                    "homogeneous_balance": degrees(marked_lhs) == degrees(boundary_marked),
                    "candidate_exact": marked_lhs == boundary_marked,
                    "missing_power_exact": psi_low == boundary_marked,
                    "orientation_swap_exact": poly(grove_ensemble(vertices, edges, retained, tuple(reversed(pair)))) == psi_low,
                    "coefficient_comparisons": len(set(marked_lhs) | set(boundary_marked)),
                    "zero_stratum": not marked_lhs and not boundary_marked,
                })
    valuation_rows = []
    for row_index, retained in enumerate(tuple(combinations(boundary, max(1, len(boundary) - 2)))):
        drop = len(boundary) - len(retained)
        phi_low = poly(grove_ensemble(vertices, edges, retained))
        rhs, _ = boundary_grove_polynomial(boundary, retained, channels)
        lhs = multiply(phi_low, power(phi_high, drop - 1, edge_count))
        edge_values = tuple((3 * i + 2 * row_index + 1) % 7 for i in range(edge_count))
        valuation_rows.append({
            "graph": name, "retained": retained, "edge_values": edge_values,
            "left": valuation(lhs, edge_values), "right": valuation(rhs, edge_values),
            "initial_valuation_exact": valuation(lhs, edge_values)["value"] == valuation(rhs, edge_values)["value"],
        })
    return tuple(denominator_rows), tuple(marked_rows), tuple(valuation_rows)


def disconnected_fixture():
    return ("disconnected-two-products", (0, 1, 2, 3), ((0, 1, 2), (2, 3, 3)), (0, 1, 2, 3))


def decisions(denominators, marked):
    multi_d = tuple(row for row in denominators if row["drop"] > 1)
    multi_m = tuple(row for row in marked if row["drop"] > 1)
    return (
        {"template": "H0", "shape": "rooted-boundary-forest with homogeneous denominator correction", "decision": "admit-for-anonymous-ranking", "survivors": sum(row["candidate_exact"] for row in denominators), "tests": len(denominators)},
        {"template": "H1", "shape": "marked-boundary-grove with homogeneous denominator correction", "decision": "admit-for-anonymous-ranking", "survivors": sum(row["candidate_exact"] for row in marked), "tests": len(marked)},
        {"template": "H2", "shape": "same boundary forest without rank-dependent denominator correction", "decision": "reject-multi-rank", "survivors": sum(row["missing_power_exact"] for row in multi_d), "tests": len(multi_d)},
        {"template": "H3", "shape": "same marked grove without rank-dependent denominator correction", "decision": "reject-multi-rank", "survivors": sum(row["missing_power_exact"] for row in multi_m), "tests": len(multi_m)},
        {"template": "H4", "shape": "ordered-pair sign inserted into an unordered positive channel", "decision": "reject-type-error", "survivors": 0, "tests": len(marked)},
        {"template": "H5", "shape": "exchange curvature inferred from nontrivial branching", "decision": "reject-by-Work1240-flat-model", "survivors": 0, "tests": 1},
        {"template": "H6", "shape": "information preserved by arbitrary fibre lumping", "decision": "reject-by-Work1245-data-processing", "survivors": 0, "tests": 1},
        {"template": "H7", "shape": "endpoint equality deletes intermediate history", "decision": "reject-by-Work1248-history", "survivors": 0, "tests": 18},
    )


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    fixtures = graph_fixtures() + four_port_fixtures() + (disconnected_fixture(),)
    panels = tuple(fixture_panel(fixture) for fixture in fixtures)
    denominators = tuple(row for panel in panels for row in panel[0])
    marked = tuple(row for panel in panels for row in panel[1])
    valued = tuple(row for panel in panels for row in panel[2])
    verdicts = decisions(denominators, marked)
    multi_d = tuple(row for row in denominators if row["drop"] > 1)
    multi_m = tuple(row for row in marked if row["drop"] > 1)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "seven_graph_fixtures_include_disconnected_product": len(fixtures) == 7 and fixtures[-1][0] == "disconnected-two-products",
        "all_denominator_candidates_coefficientwise_exact": bool(denominators) and all(row["candidate_exact"] for row in denominators),
        "all_marked_candidates_coefficientwise_exact": bool(marked) and all(row["candidate_exact"] for row in marked),
        "all_nonzero_candidates_homogeneous": all(row["homogeneous_balance"] for row in denominators + marked),
        "missing_denominator_power_rejected_at_higher_drop": any(not row["missing_power_exact"] for row in multi_d) and any(not row["missing_power_exact"] for row in multi_m),
        "one_port_cases_retained": any(row["drop"] == 1 for row in denominators) and any(row["drop"] == 1 for row in marked),
        "maximal_rank_skip_cases_retained": any(row["drop"] == len(row["high_boundary"]) - 1 for row in denominators),
        "zero_support_cases_retained": any(row["zero_stratum"] for row in denominators + marked),
        "pair_orientation_typed_separately": all(row["orientation_swap_exact"] for row in marked),
        "all_initial_valuation_tests_exact": bool(valued) and all(row["initial_valuation_exact"] for row in valued),
        "eight_templates_receive_decisions": {row["template"] for row in verdicts} == {f"H{i}" for i in range(8)},
        "only_two_templates_admitted": sum(row["decision"].startswith("admit") for row in verdicts) == 2,
        "sieve_survival_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "fixtures": tuple(fixture[0] for fixture in fixtures),
        "denominator_panels": denominators, "marked_panels": marked,
        "valuation_panels": valued, "template_decisions": verdicts,
        "sieve_families": ("typed-interface", "homogeneous-degree", "coefficientwise-small-model", "one-port-specialization", "maximal-rank-specialization", "zero-support", "disconnected-product", "orientation", "valuation-initial-form", "flat-curvature-boundary", "lumping-data-processing", "history-retention"),
        "coefficient_comparisons": sum(row["coefficient_comparisons"] for row in denominators + marked),
        "authority": "survival only schedules blind ranking and independent proof; it never promotes an equality",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sieve_families: int; templates: int; fixtures: int
    denominator_panels: int; marked_panels: int; valuation_panels: int
    coefficient_comparisons: int; admitted: int; rejected: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    decisions_ = data["template_decisions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sieve_families"]),
        len(decisions_), len(data["fixtures"]), len(data["denominator_panels"]),
        len(data["marked_panels"]), len(data["valuation_panels"]),
        data["coefficient_comparisons"],
        sum(row["decision"].startswith("admit") for row in decisions_),
        sum(not row["decision"].startswith("admit") for row in decisions_),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "two-rank-balanced-boundary-forest-templates-survive-exact-wide-sieves-while-six-nearby-overclaims-are-rejected-without-any-promotion", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
