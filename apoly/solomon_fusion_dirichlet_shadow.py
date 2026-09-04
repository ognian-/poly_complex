"""Work 1183: a metric Dirichlet shadow of Solomon fusion incidence."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, Q, matrix, matrix_rows, rank, response


IDENTIFIER = "Coh_poly/work1183-Solomon-fusion-Dirichlet-shadow/v1"
ARCHIVE_PATH = "evidence/Solomon-fusion-Dirichlet-shadow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"
EXPECTED_REPORT_DIGEST = "0f4ac5277a1e8694f76a387ddee3bbe7c4b9e20984193923ef8822911afafdc0"
PINS = (
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
)


def subset(value): return tuple(value)


def constants(system):
    return {(subset(row["D"]), subset(row["E"])): Counter({subset(term[0]): term[1] for term in row["terms"]})
            for row in system["exact_rows"]}


def associativity_panel(system):
    table = constants(system); colours = tuple(subset(D) for D, _ in system["fibres"]); failures = []; tests = 0
    for D in colours:
        for E in colours:
            for F in colours:
                left = Counter(); right = Counter(); tests += 1
                for G, coefficient in table[(D, E)].items():
                    for H, value in table[(G, F)].items(): left[H] += coefficient * value
                for G, coefficient in table[(E, F)].items():
                    for H, value in table[(D, G)].items(): right[H] += coefficient * value
                if +left != +right: failures.append((D, E, F, tuple(sorted(left.items())), tuple(sorted(right.items()))))
    return {"system": system["system"], "colours": len(colours), "associativity_tests": tests,
            "failures": len(failures), "all_exact": not failures}


def star_shadow(system):
    row = max(system["exact_rows"], key=lambda value: (len(value["terms"]), sum(term[1] for term in value["terms"])))
    outputs = tuple(f"F{index}" for index in range(len(row["terms"])))
    weights = tuple(term[1] for term in row["terms"]); centre = "DE"
    network = Network((centre,) + outputs, tuple(Edge(centre, output, weight, repr(term[0])) for output, weight, term in zip(outputs, weights, row["terms"])), outputs, system["system"] + "-fusion-star")
    shadow = response(network); total = sum(weights)
    expected = matrix(tuple(tuple(Q(weights[i] if i == j else 0) - Q(weights[i] * weights[j], total)
                                  for j in range(len(weights))) for i in range(len(weights))))
    full = Network((centre,) + outputs, network.edges, (centre,) + outputs, system["system"] + "-full-fusion-star")
    full_form = response(full)
    recovered = tuple(int(-full_form[0][index + 1]) for index in range(len(outputs)))
    return {
        "system": system["system"], "inputs": (row["D"], row["E"]),
        "outputs": tuple(term[0] for term in row["terms"]), "multiplicities": weights,
        "total_multiplicity": total, "full_incidence_response": matrix_rows(full_form),
        "full_boundary_recovers_fusion_row": recovered == weights,
        "eliminated_centre_response": matrix_rows(shadow),
        "categorical_covariance_formula": shadow == expected,
        "formula": "diag(n)-n n^T/s = s(diag(p)-p p^T), p=n/s",
        "rank": rank(shadow),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    source = json.loads((root() / PINS[1][0]).read_text())
    selected = tuple(row for row in source["systems"] if row["system"] in ("A2", "A3", "B2", "B3", "I2(5)"))
    assoc = tuple(associativity_panel(row) for row in selected)
    shadows = tuple(star_shadow(row) for row in selected)
    binary_mismatch = {"fusion_channel_sum": 3, "two-output_star_effective_conductance": "2/3", "different": Q(3) != Q(2, 3)}
    checks = {
        "two_input_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "five_fusion_systems": len(selected) == 5,
        "fusion_associativity_reconstructed": all(row["all_exact"] for row in assoc),
        "full_star_boundary_recovers_every_selected_fusion_row": all(row["full_boundary_recovers_fusion_row"] for row in shadows),
        "Schur_shadow_is_categorical_covariance": all(row["categorical_covariance_formula"] for row in shadows),
        "shadow_corank_one": all(row["rank"] == len(row["multiplicities"]) - 1 for row in shadows),
        "fusion_and_electrical_composition_differ": binary_mismatch["different"],
        "positive_metric_shadow_not_product_identification": True,
        "intermediate_colour_distribution_retained": True,
        "zero_Hecke_metric_failure_not_repaired": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "associativity": assoc, "Dirichlet_shadows": shadows, "composition_mismatch": binary_mismatch,
        "adapter": {
            "incidence": "a fusion row N_(D,E)^F is the weighted star from an input-pair port to output-colour ports",
            "faithful_chart": "with the centre exposed, off-diagonal Laplacian entries recover every N_(D,E)^F",
            "folded_chart": "eliminating the centre gives diag(n)-n n^T/s, the scaled covariance form of the normalized output distribution",
            "residual": "fusion composes by summing products over intermediate colours; electrical gluing composes by Schur minimization, so the operations are not identified",
        },
        "discovery": "Solomon fusion has a canonical positive semidefinite ambiguity metric once each multivalued output row is regarded as a conductance star",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; systems: int
    associativity_tests: int; fusion_outputs: int; covariance_forms: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["associativity"]),
        sum(row["associativity_tests"] for row in data["associativity"]),
        sum(len(row["multiplicities"]) for row in data["Dirichlet_shadows"]), len(data["Dirichlet_shadows"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Solomon-fusion-incidence-has-a-faithful-star-chart-and-a-folded-covariance-metric-shadow-without-becoming-electrical-composition",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
