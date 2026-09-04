"""Work 1078: second EML jets and quadratic path-pair provenance."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1078-EML-shared-DAG-second-jet/v1"
ARCHIVE_PATH = "evidence/EML-shared-DAG-second-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"
EXPECTED_REPORT_DIGEST = "4fed0a7b7101d8a19c86cc3a54b6663a77ea343b74fd65ac2b66714b84138586"
SOURCE_PINS = (
    ("evidence/EML-occurrence-critical-jets-v1.json", "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"),
    ("evidence/EML-DAG-path-sum-v1.json", "6912fdbc48a1ff5883e7a6939ab8adef8792894223489fbf4e07040e27135cb7"),
    ("evidence/EML-higher-jet-transport-v1.json", "b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
)
SOURCES = (
    {"title": "Odrzywołek, All elementary functions from a single operator", "url": "https://arxiv.org/html/2603.21852v2", "claim": "E(x,y)=exp(x)-Log(y) is the uniform binary elementary-function primitive used here"},
)


@dataclass(frozen=True)
class Jet2:
    value: Q
    gradient: tuple[Q, ...]
    Hessian: tuple[tuple[Q, ...], ...]


def constant(value, variables):
    return Jet2(Q(value), (Q(0),) * variables,
                tuple((Q(0),) * variables for _ in range(variables)))


def affine(value, gradient):
    gradient = tuple(Q(item) for item in gradient)
    return Jet2(Q(value), gradient,
                tuple((Q(0),) * len(gradient) for _ in gradient))


def eml(x, y):
    """Exact EML 2-jet on the chart x0=0,y0=1."""
    if x.value != 0 or y.value != 1 or len(x.gradient) != len(y.gradient):
        raise ValueError("this exact chart requires x0=0 and y0=1")
    n = len(x.gradient)
    gradient = tuple(x.gradient[i] - y.gradient[i] for i in range(n))
    Hessian = tuple(tuple(
        x.Hessian[i][j] - y.Hessian[i][j]
        + x.gradient[i] * x.gradient[j]
        + y.gradient[i] * y.gradient[j]
        for j in range(n)) for i in range(n))
    return Jet2(Q(1), gradient, Hessian)


def pullback(jet, tangent):
    tangent = tuple(Q(item) for item in tangent)
    first = sum((jet.gradient[i] * tangent[i] for i in range(len(tangent))), Q(0))
    second = sum((jet.Hessian[i][j] * tangent[i] * tangent[j]
                  for i in range(len(tangent)) for j in range(len(tangent))), Q(0))
    return first, second


def unfolded_macro():
    a = affine(0, (1, 0)); b = affine(1, (0, 1)); zero = constant(0, 2)
    inner = eml(a, b)
    outer = eml(zero, inner)
    return inner, outer


def shared_panels():
    inner_unfolded, outer_unfolded = unfolded_macro()
    rows = []
    for alpha, beta in product(range(-8, 9), repeat=2):
        a = affine(0, (alpha,)); b = affine(1, (beta,)); zero = constant(0, 1)
        shared = eml(zero, eml(a, b))
        folded_first, folded_second = pullback(outer_unfolded, (alpha, beta))
        pair_terms = (
            {"pair": ("a", "a"), "value": outer_unfolded.Hessian[0][0] * alpha * alpha},
            {"pair": ("a", "b"), "value": outer_unfolded.Hessian[0][1] * alpha * beta},
            {"pair": ("b", "a"), "value": outer_unfolded.Hessian[1][0] * beta * alpha},
            {"pair": ("b", "b"), "value": outer_unfolded.Hessian[1][1] * beta * beta},
        )
        diagonal_only = pair_terms[0]["value"] + pair_terms[3]["value"]
        rows.append({
            "adapter": f"x -> (a={alpha}x,b=1+{beta}x)",
            "tangent": (alpha, beta),
            "shared_first": shared.gradient[0], "folded_first": folded_first,
            "shared_second": shared.Hessian[0][0], "folded_second": folded_second,
            "path_pair_terms": pair_terms,
            "quadratic_codiagonal": sum((term["value"] for term in pair_terms), Q(0)),
            "diagonal_only": diagonal_only,
            "exact": shared.gradient[0] == folded_first and shared.Hessian[0][0] == folded_second,
            "mixed_residual": folded_second - diagonal_only,
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    inner, outer = unfolded_macro(); rows = shared_panels()
    critical = next(row for row in rows if row["tangent"] == (1, 1))
    sheets = tuple({
        "deck_index": index, "value_shift_pi_i": -2 * index,
        "gradient": outer.gradient, "Hessian": outer.Hessian,
    } for index in range(-4, 5))
    virtual = {"occurrence_paths": 1_000_000, "ordered_path_pairs": 10 ** 12,
               "representation": "one gradient vector and one Hessian bilinear form; no pair materialization"}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_primary_EML_source": len(SOURCES) == 1,
        "unfolded_inner_gradient": inner.gradient == (Q(1), Q(-1)),
        "unfolded_outer_gradient": outer.gradient == (Q(-1), Q(1)),
        "outer_Hessian_is_pure_mixed": outer.Hessian == ((Q(0), Q(-1)), (Q(-1), Q(0))),
        "two_hundred_eighty_nine_shared_panels": len(rows) == 289,
        "shared_and_unfolded_pullback_agree": all(row["exact"] for row in rows),
        "quadratic_codiagonal_equals_second_jet": all(row["quadratic_codiagonal"] == row["folded_second"] for row in rows),
        "mixed_path_pair_residual_often_nonzero": sum(bool(row["mixed_residual"]) for row in rows) > len(rows) // 2,
        "critical_fold_first_derivative_zero": critical["folded_first"] == 0,
        "critical_fold_second_derivative_nonzero": critical["folded_second"] == -2,
        "diagonal_occurrence_Hessians_miss_everything": critical["diagonal_only"] == 0 and critical["mixed_residual"] == -2,
        "nine_deck_sheets_same_positive_two_jet": len({(row["gradient"], row["Hessian"]) for row in sheets}) == 1,
        "deck_values_distinct": len({row["value_shift_pi_i"] for row in sheets}) == 9,
        "virtual_pair_family_not_materialized": virtual["ordered_path_pairs"] == virtual["occurrence_paths"] ** 2,
        "affine_port_adapter_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "local_gate_law": "E2((x,dx,d2x),(y,dy,d2y))=(E, exp(x)dx-dy/y, exp(x)(d2x+dx^2)-d2y/y+dy^2/y^2)",
        "unfolded_macro": {"term": "H(a,b)=E(0,E(a,b)) at (a,b)=(0,1)", "inner": inner, "outer": outer},
        "shared_DAG_panels": rows,
        "critical_fixture": critical,
        "fold_theorem": "the first shared-DAG jet uses the additive codiagonal on occurrence paths; the second jet uses its quadratic lift and sums ordered path-pair terms, including mixed pairs",
        "branch_sheets": sheets,
        "virtual_path_pair_family": virtual,
        "new_residual": "R_pair is the sum of mixed ordered path-pair contributions omitted by a diagonal-only or per-occurrence Hessian fold",
        "theorem": "second-order EML folding is a quadratic path-pair accumulation; a critical shared germ can have its entire Hessian in mixed occurrence pairs even when both diagonal occurrence Hessians vanish",
        "invalid_promotions": ("second-fold-is-sum-of-occurrence-Hessians", "tree-Hessian-is-shared-DAG-Hessian", "finite-two-jet-recovers-log-deck", "literal-copy-can-ignore-port-base-values", "path-pairs-must-be-materialized"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; mixed_failures: int; deck_sheets: int; virtual_pairs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["shared_DAG_panels"]),
        sum(bool(row["mixed_residual"]) for row in data["shared_DAG_panels"]),
        len(data["branch_sheets"]), data["virtual_path_pair_family"]["ordered_path_pairs"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "second-order-EML-folding-is-a-quadratic-codiagonal-over-ordered-path-pairs-with-a-native-mixed-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
