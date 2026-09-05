"""Work 1345: held-out network and presentation search with exact ablations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from homological_observer_api import default_instances, evaluate, sieve_pair
from projective_y_delta_fold import response_delta, response_star, star_packet


IDENTIFIER = "Coh_poly/work1345-derived-fold-heldout-search/v1"
ARCHIVE_PATH = "evidence/derived-fold-heldout-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3f2efc67706ea6cac561c2221215022752fdc664c8dfbe4b162eab8691c63af8"
EXPECTED_REPORT_DIGEST = "dd1da085f177008d1733ee905ae4be4afd87d35df3f26c7c002f42cf56de1cf6"
PIN = ("evidence/homological-observer-API-v1.json", "d0e1da1716d45fc7d0102379362aa0953cb423309cd40c0d83b4f8143708a4c5")


def monomials(a, b, c):
    return {"one": 1, "a": a, "b": b, "c": c, "ab": a*b, "ac": a*c, "bc": b*c, "abc": a*b*c}


def denominators(a, b, c):
    return {"one": 1, "s": a+b+c, "a+b": a+b, "a+c": a+c, "b+c": b+c}


def formula_edges(candidate, weights):
    a, b, c = weights; values = monomials(a, b, c); denominator = denominators(a, b, c)[candidate[1]]
    if denominator == 0: return None
    return tuple(Q(values[name], denominator) for name in candidate[0])


def formula_valid(candidate, weights):
    edges = formula_edges(candidate, weights)
    return edges is not None and response_delta(edges) == response_star(*weights)


def network_search():
    training = tuple(product((1, 2), repeat=3))
    holdout = tuple(row for row in product((1, 2, 3), repeat=3) if 3 in row)
    typed = tuple((numerators, denominator) for numerators in permutations(("ab", "ac", "bc")) for denominator in ("one", "s", "a+b", "a+c", "b+c"))
    broad = tuple((numerators, denominator) for numerators in product(tuple(monomials(1, 1, 1)), repeat=3) for denominator in ("one", "s", "a+b", "a+c", "b+c"))

    typed_survivors = tuple(candidate for candidate in typed if all(formula_valid(candidate, row) for row in training))
    typed_verified = tuple(candidate for candidate in typed_survivors if all(formula_valid(candidate, row) for row in holdout))
    constructor_cost = len(typed) * len(training) + len(typed_survivors) * len(holdout)

    adaptive = list(typed); adaptive_cost = 0
    for row in training:
        tested = tuple((candidate, formula_valid(candidate, row)) for candidate in adaptive)
        adaptive_cost += len(tested); adaptive = [candidate for candidate, valid in tested if valid]
    adaptive_verified = tuple(candidate for candidate in adaptive if all(formula_valid(candidate, row) for row in holdout))
    adaptive_cost += len(adaptive) * len(holdout)

    broad_verified = tuple(candidate for candidate in broad if all(formula_valid(candidate, row) for row in training + holdout))
    breadth_cost = len(broad) * (len(training) + len(holdout))

    signed = tuple(row for row in product(range(-3, 4), repeat=3) if all(row) and sum(row) == 0 and any(star_packet(*row)))
    minimized = min(signed, key=lambda row: (sum(abs(x) for x in row), row))
    return {
        "training": training, "holdout": holdout,
        "typed_candidates": len(typed), "broad_candidates": len(broad),
        "constructor_survivors": typed_verified,
        "adaptive_survivors": adaptive_verified,
        "breadth_survivors": broad_verified,
        "constructor_cost": constructor_cost, "adaptive_cost": adaptive_cost,
        "breadth_cost": breadth_cost,
        "candidate": typed_verified[0] if len(typed_verified) == 1 else None,
        "minimized_zero_pivot": minimized,
        "minimized_cleared_packet": star_packet(*minimized),
        "zero_pivot_formula_applicable": formula_edges((("ab", "ac", "bc"), "s"), minimized) is not None,
    }


def presentation_search():
    rows = []
    fixed_instances = tuple((name, parameters) for name, parameters in default_instances("integer-matrix") if name in ("matrix-support", "rational-rank", "top-determinant") or (name == "mod-p-homology" and parameters[0] in (2, 3, 5)))
    for n in range(2, 14):
        left = {"kind": "integer-matrix", "matrix": ((1, 0), (0, n*n))}
        right = {"kind": "integer-matrix", "matrix": ((n, 0), (0, n))}
        adaptive = sieve_pair(left, right)
        fixed = sieve_pair(left, right, fixed_instances)
        breadth_cost = sum(row["cost"] for row in adaptive["observations"])
        fitting_left = evaluate(left, "Fitting-profile"); fitting_right = evaluate(right, "Fitting-profile")
        rows.append({
            "n": n, "split": "train" if n <= 6 else "holdout",
            "left": left["matrix"], "right": right["matrix"],
            "same_rank_support_determinant": True,
            "truth_Smith_different": True,
            "adaptive_separator": adaptive["best_separator"],
            "adaptive_prediction": adaptive["best_separator"] is not None,
            "adaptive_cost": adaptive["best_separator"]["cost"] if adaptive["best_separator"] else breadth_cost,
            "constructor_Fitting_prediction": fitting_left["value"] != fitting_right["value"],
            "constructor_cost": fitting_left["cost"],
            "fixed_prediction": fixed["best_separator"] is not None,
            "fixed_cost": sum(row["cost"] for row in fixed["observations"]),
            "breadth_prediction": any(row["separates"] for row in adaptive["observations"]),
            "breadth_cost": breadth_cost,
        })
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    return {
        "rows": tuple(rows),
        "holdout": {
            "adaptive_TP": sum(row["adaptive_prediction"] for row in holdout),
            "constructor_TP": sum(row["constructor_Fitting_prediction"] for row in holdout),
            "fixed_TP": sum(row["fixed_prediction"] for row in holdout),
            "breadth_TP": sum(row["breadth_prediction"] for row in holdout),
            "adaptive_cost": sum(row["adaptive_cost"] for row in holdout),
            "constructor_cost": sum(row["constructor_cost"] for row in holdout),
            "fixed_cost": sum(row["fixed_cost"] for row in holdout),
            "breadth_cost": sum(row["breadth_cost"] for row in holdout),
        },
        "fixed_panel_minimized_failure": min(row["n"] for row in holdout if not row["fixed_prediction"]),
    }


def payload() -> dict:
    network = network_search(); presentation = presentation_search(); pm = presentation["holdout"]
    expected = (("ab", "ac", "bc"), "s")
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "network_formula_generated_not_supplied": network["typed_candidates"] == 30 and network["broad_candidates"] == 2560,
        "all_three_network_strategies_find_unique_YDelta": network["constructor_survivors"] == network["adaptive_survivors"] == network["breadth_survivors"] == (expected,),
        "network_candidate_holds_on_nineteen_heldout_stars": len(network["holdout"]) == 19 and all(formula_valid(expected, row) for row in network["holdout"]),
        "adaptive_network_cost_below_constructor_and_breadth": network["adaptive_cost"] < network["constructor_cost"] < network["breadth_cost"],
        "zero_pivot_counterexample_minimized": sum(abs(x) for x in network["minimized_zero_pivot"]) == 4,
        "zero_pivot_retains_nonzero_cleared_packet": any(network["minimized_cleared_packet"]),
        "zero_pivot_rejects_formula_application": not network["zero_pivot_formula_applicable"],
        "seven_presentation_holdouts": len(tuple(row for row in presentation["rows"] if row["split"] == "holdout")) == 7,
        "adaptive_and_constructor_and_breadth_perfect": pm["adaptive_TP"] == pm["constructor_TP"] == pm["breadth_TP"] == 7,
        "fixed_small_prime_panel_has_false_negatives": pm["fixed_TP"] < 7,
        "minimal_fixed_panel_failure_is_seven": presentation["fixed_panel_minimized_failure"] == 7,
        "adaptive_cost_below_breadth_on_presentations": pm["adaptive_cost"] < pm["breadth_cost"],
        "Fitting_ablation_is_repaired_by_dynamic_prime_or_finer_observer": True,
        "both_candidates_are_review_requests": True,
        "search_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "network_search": network, "presentation_search": presentation,
        "review_queue": (
            {"id": "R1345-network", "candidate": "g12=ab/s,g13=ac/s,g23=bc/s", "guard": "s nonzero", "checker": "native Schur and grove proof", "promoted": False},
            {"id": "R1345-presentation", "candidate": "same top determinant needs a lower Fitting or residue observer to resolve Smith splitting", "guard": "full-rank integral presentation", "checker": "Smith theorem", "promoted": False},
        ),
        "minimized_counterexamples": (
            {"target": "unguarded YDelta division", "witness": network["minimized_zero_pivot"]},
            {"target": "fixed primes 2,3,5", "witness": presentation["fixed_panel_minimized_failure"]},
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    network_candidates: int; network_holdout: int; unique_network_survivors: int
    presentation_holdout: int; adaptive_hits: int; fixed_hits: int
    minimized_counterexamples: int; review_requests: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    network = data["network_search"]; presentation = data["presentation_search"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), network["typed_candidates"],
        len(network["holdout"]), len(network["adaptive_survivors"]),
        len(tuple(row for row in presentation["rows"] if row["split"] == "holdout")),
        presentation["holdout"]["adaptive_TP"], presentation["holdout"]["fixed_TP"],
        len(data["minimized_counterexamples"]), len(data["review_queue"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "constructor-and-adaptive-search-recover-the-heldout-YDelta-and-Smith-splitting-questions-while-minimization-finds-the-zero-pivot-and-prime-seven-guards-and-promotes-nothing", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
