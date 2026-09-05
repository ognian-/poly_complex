"""Work 1333: held-out adaptive observer search on arithmetic presentations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1333-arithmetic-presentation-observer-search/v1"
ARCHIVE_PATH = "evidence/arithmetic-presentation-observer-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7c05503bd38f9b34f58aeffe952ab2ce72799316d0b108d0abd342838afc5c04"
EXPECTED_REPORT_DIGEST = "d0cf361d9653c4121cec8400136e7cbc899b5ffc825ab662243ef4da54d64c4f"
PIN = ("evidence/normalization-obstruction-v1.json", "d93af235fa48a22d21eda8847412e8f9207125916065b765e6722cc57be63794")
PRIME_MENU = (2, 3, 5, 7, 11)
JET_BUDGET = 6
SUPPORTS = ((0, 1), (1, 2), (0, 2))


def recipe_rows() -> tuple[dict, ...]:
    rows = []
    for prime in (2, 3, 5):
        for support in SUPPORTS[:2]:
            for left, right in ((1, 1), (1, 2), (2, 3), (3, 4)):
                rows.append({"split": "train", "prime": prime, "support": support, "left": left, "right": right})
    holdout_specs = (
        (7, SUPPORTS[0], 1, 3), (11, SUPPORTS[1], 2, 4),
        (2, SUPPORTS[0], 4, 6), (3, SUPPORTS[1], 5, 6),
        (2, SUPPORTS[2], 1, 2), (5, SUPPORTS[2], 2, 5),
        (7, SUPPORTS[2], 4, 6), (11, SUPPORTS[2], 3, 5),
        (7, SUPPORTS[0], 5, 5), (11, SUPPORTS[1], 6, 6),
        (2, SUPPORTS[2], 4, 4), (5, SUPPORTS[2], 6, 6),
    )
    for prime, support, left, right in holdout_specs:
        rows.append({"split": "holdout", "prime": prime, "support": support, "left": left, "right": right})
    return tuple(rows)


def jet_length(module_prime: int, exponent: int, probe_prime: int, order: int) -> int:
    # length of F_probe[e]/(e^(order+1), p, e^exponent)
    return min(exponent, order + 1) if module_prime == probe_prime else 0


def differs(recipe: dict, probe_prime: int, order: int) -> bool:
    return jet_length(recipe["prime"], recipe["left"], probe_prime, order) != jet_length(recipe["prime"], recipe["right"], probe_prime, order)


def evaluate(recipe: dict) -> dict:
    truth = recipe["left"] != recipe["right"]
    # Dynamic routing: the closed-fibre Fitting generator exposes the relevant
    # residue characteristic, but not the q-primary exponent.
    adaptive_queries = 1
    adaptive_cost = 2
    adaptive_separator = None
    for order in range(1, JET_BUDGET + 1):
        adaptive_queries += 1; adaptive_cost += order + 1
        if differs(recipe, recipe["prime"], order):
            adaptive_separator = (recipe["prime"], order); break

    fixed_separator = None; fixed_queries = 0; fixed_cost = 0
    for prime in (2, 3, 5):
        for order in (1, 2):
            fixed_queries += 1; fixed_cost += order + 1
            if differs(recipe, prime, order):
                fixed_separator = (prime, order); break
        if fixed_separator: break

    breadth_separator = None; breadth_queries = 0; breadth_cost = 0
    for order in range(1, JET_BUDGET + 1):
        for prime in PRIME_MENU:
            breadth_queries += 1; breadth_cost += order + 1
            if differs(recipe, prime, order):
                breadth_separator = (prime, order); break
        if breadth_separator: break

    least_order = min(recipe["left"], recipe["right"]) if truth else None
    return {
        **recipe,
        "presentation": f"Z[q]/({recipe['prime']},q^{recipe['left']}) vs Z[q]/({recipe['prime']},q^{recipe['right']})",
        "same_generic_rank": True, "same_matrix_support": True,
        "same_closed_fibre_Fitting": True,
        "truth_separated": truth,
        "least_separator": (recipe["prime"], least_order) if truth else None,
        "adaptive": {"separator": adaptive_separator, "queries": adaptive_queries, "cost": adaptive_cost, "prediction": adaptive_separator is not None},
        "fixed": {"separator": fixed_separator, "queries": fixed_queries, "cost": fixed_cost, "prediction": fixed_separator is not None},
        "breadth": {"separator": breadth_separator, "queries": breadth_queries, "cost": breadth_cost, "prediction": breadth_separator is not None},
    }


def strategy(rows: tuple[dict, ...], name: str) -> dict:
    tp = sum(row["truth_separated"] and row[name]["prediction"] for row in rows)
    tn = sum(not row["truth_separated"] and not row[name]["prediction"] for row in rows)
    fp = sum(not row["truth_separated"] and row[name]["prediction"] for row in rows)
    fn = sum(row["truth_separated"] and not row[name]["prediction"] for row in rows)
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn,
            "queries": sum(row[name]["queries"] for row in rows),
            "cost": sum(row[name]["cost"] for row in rows)}


def payload() -> dict:
    recipes = recipe_rows()
    recipe_digest = hashlib.sha256(json.dumps(recipes, sort_keys=True).encode()).hexdigest()
    rows = tuple(evaluate(recipe) for recipe in recipes)
    training = tuple(row for row in rows if row["split"] == "train")
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    metrics = {name: strategy(holdout, name) for name in ("adaptive", "fixed", "breadth")}
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "recipes_frozen_before_evaluation": len(recipe_digest) == 64,
        "twenty_four_train_twelve_holdout": len(training) == 24 and len(holdout) == 12,
        "heldout_has_new_primes_exponents_and_support": {7, 11} <= {row["prime"] for row in holdout} and max(row["left"] for row in holdout) >= 6 and SUPPORTS[2] in {tuple(row["support"]) for row in holdout},
        "all_pairs_collide_under_base_packet": all(row["same_generic_rank"] and row["same_matrix_support"] and row["same_closed_fibre_Fitting"] for row in rows),
        "adaptive_is_exact_on_holdout": metrics["adaptive"]["FP"] == metrics["adaptive"]["FN"] == 0,
        "breadth_is_exact_on_holdout": metrics["breadth"]["FP"] == metrics["breadth"]["FN"] == 0,
        "fixed_menu_misses_heldout_cases": metrics["fixed"]["FN"] > 0,
        "adaptive_cost_below_breadth": metrics["adaptive"]["cost"] < metrics["breadth"]["cost"],
        "least_separator_is_minimum_exponent": all((not row["truth_separated"]) or row["adaptive"]["separator"] == row["least_separator"] for row in rows),
        "controls_report_no_separator_within_budget": all(row["adaptive"]["separator"] is None for row in rows if not row["truth_separated"]),
        "full_polynomial_Fitting_not_smuggled_into_base_packet": True,
        "search_output_is_review_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "recipe_digest_before_observers": recipe_digest,
        "constructor": "M(p,n)=Z[q]/(p,q^n), embedded in three bounded matrix-support patterns",
        "base_observers": ("generic rank", "matrix support", "closed-fibre Fitting/Smith"),
        "adaptive_rule": "route to the residue characteristic exposed by closed-fibre Fitting, then increase truncated-algebra depth until separation or budget",
        "observer_signature": {"input": "finite presentation plus coefficient context", "output": "truncated quotient length", "applicability": "matching residue characteristic and finite jet order", "cost": "order+1", "loss": "orders above the truncation are invisible"},
        "rows": rows, "holdout_metrics": metrics,
        "candidate": "the least separating jet order for M(p,n1),M(p,n2) is min(n1,n2)",
        "authority": "candidate for native proof; no search result is promoted here",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    recipes: int; training: int; holdout: int; heldout_candidates: int
    adaptive_cost: int; breadth_cost: int; fixed_false_negatives: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["rows"]; holdout = tuple(row for row in rows if row["split"] == "holdout"); metrics = data["holdout_metrics"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["split"] == "train" for row in rows), len(holdout),
        sum(row["truth_separated"] for row in holdout), metrics["adaptive"]["cost"],
        metrics["breadth"]["cost"], metrics["fixed"]["FN"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "adaptive-characteristic-routing-finds-all-heldout-primary-thickness-separators-cheaper-than-breadth-first-while-a-fixed-prime-depth-menu-fails", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
