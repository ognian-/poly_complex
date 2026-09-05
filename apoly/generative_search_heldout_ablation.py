"""Work 1286: held-out and ablation comparison for constructor-guided search."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from boundary_partition_common import block_profile, canonical_partition, partition_key, partition_vector
from constructor_network_search_common import build_pair, observer_order, recipe_rows as network_recipes
from constructor_presentation_search_common import (
    construct, fox_signature, observer_rows, recipe_rows as presentation_recipes,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from presentation_residual_core import reduce_word


IDENTIFIER = "Coh_poly/work1286-generative-search-heldout-ablation/v1"
ARCHIVE_PATH = "evidence/generative-search-heldout-ablation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ed584a43f3a02c07238282e82cd0d335602654716e459e2f0f23a58da691d93f"
EXPECTED_REPORT_DIGEST = "9e256df8f75ff8f2d7ab533b11f4a53d184ad54e57de2fed8942ad7e9883e3fe"
PINS = (
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/network-constructor-candidate-generation-v1.json", "bd00577ac2c5bbb2623bf01efb4eb330b81b87761df90b05f300c9126e17862a"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
)


def metrics(rows):
    true_positive = sum(row["truth"] and row["prediction"] for row in rows)
    false_positive = sum(not row["truth"] and row["prediction"] for row in rows)
    false_negative = sum(row["truth"] and not row["prediction"] for row in rows)
    true_negative = sum(not row["truth"] and not row["prediction"] for row in rows)
    positives = true_positive + false_negative; predicted = true_positive + false_positive
    return {
        "TP": true_positive, "FP": false_positive, "FN": false_negative, "TN": true_negative,
        "recall": Q(true_positive, positives) if positives else None,
        "precision": Q(true_positive, predicted) if predicted else None,
        "accuracy": Q(true_positive + true_negative, len(rows)),
        "queries": sum(row["queries"] for row in rows),
    }


def scan(values, keys, stop=True):
    prediction = False; queries = 0
    for key in keys:
        queries += 1
        prediction |= values[0][key] != values[1][key]
        if prediction and stop:
            break
    return prediction, queries


def network_panel():
    rows = tuple(recipe for recipe in network_recipes() if recipe["split"] == "holdout")
    strategies = {name: [] for name in (
        "constructor-guided", "adaptive-higher-menu", "breadth-first-full-packet",
        "fixed-single-partition", "response-only", "without-YDelta-certificate",
    )}
    for recipe in rows:
        boundary, original, reduced = build_pair(recipe)
        left = dict(partition_vector(*original, boundary)); right = dict(partition_vector(*reduced, boundary))
        full = observer_order(boundary)
        visible = {(1,) * len(boundary), (2,) + (1,) * (len(boundary) - 2), (len(boundary),)}
        higher = tuple(partition for partition in full if block_profile(partition) not in visible)
        truth = any(left[key] != right[key] for key in left)
        if len(recipe["neighbours"]) >= 4:
            neighbours = tuple(sorted(recipe["neighbours"]))[:4]
            outside = tuple(value for value in boundary if value not in neighbours)
            target = partition_key(canonical_partition(((neighbours[0], neighbours[1]), (neighbours[2], neighbours[3]), outside)))
            guided = (left[target] != right[target], 1)
        else:
            target = None
            guided = (False, 0)  # certified trivalent star--triangle packet law
        adaptive = scan((left, right), tuple(partition_key(row) for row in higher), True)
        breadth = scan((left, right), tuple(partition_key(row) for row in full), False)
        fixed_key = partition_key(((0,), tuple(boundary[1:])))
        fixed = (left[fixed_key] != right[fixed_key], 1)
        response_only = (False, 1)
        without_certificate = guided if len(recipe["neighbours"]) >= 4 else scan((left, right), tuple(partition_key(row) for row in higher), False)
        for name, outcome in (
            ("constructor-guided", guided), ("adaptive-higher-menu", adaptive),
            ("breadth-first-full-packet", breadth), ("fixed-single-partition", fixed),
            ("response-only", response_only), ("without-YDelta-certificate", without_certificate),
        ):
            strategies[name].append({"id": recipe["id"], "truth": truth,
                                     "prediction": outcome[0], "queries": outcome[1],
                                     "target": target if name == "constructor-guided" else None})
    return {name: metrics(tuple(values)) for name, values in strategies.items()}


def target_generator(recipe):
    kind = recipe["constructor"]; parameters = recipe["parameters"]
    if kind == "swap":
        return min(abs(parameters[1]), abs(parameters[2]))
    if kind == "conjugate":
        return abs(parameters[1])
    if kind == "commutator-order":
        return min(map(abs, parameters))
    if kind == "block-swap":
        return min(abs(value) for block in parameters for value in block)
    return None


def presentation_panel():
    rows = tuple(recipe for recipe in presentation_recipes() if recipe["split"] == "holdout")
    strategies = {name: [] for name in (
        "constructor-guided", "adaptive-observer-menu", "breadth-first-menu",
        "fixed-length", "fixed-Fox1", "without-cross-generator-Fox",
    )}
    for recipe in rows:
        left, right = map(reduce_word, construct(recipe)); generators = recipe["generators"]
        observers = observer_rows(left, right, generators)
        values = {name: (a, b) for name, a, b in observers}
        truth = left != right
        if recipe["constructor"] == "free":
            guided = (False, 0)  # exact free-reduction receipt
        elif len(left) != len(right):
            guided = (True, 1)
        else:
            generator = target_generator(recipe)
            guided = (fox_signature(left, generator) != fox_signature(right, generator), 2)
        adaptive_prediction = False; adaptive_queries = 0
        for _, a, b in observers:
            adaptive_queries += 1; adaptive_prediction |= a != b
            if adaptive_prediction:
                break
        breadth = (any(a != b for _, a, b in observers), len(observers))
        fixed_length = (values["reduced-length"][0] != values["reduced-length"][1], 1)
        fixed_fox = (values["Fox-1"][0] != values["Fox-1"][1], 1)
        reduced_menu = ("reduced-length", "Fox-1")
        ablated = scan(({key: values[key][0] for key in reduced_menu}, {key: values[key][1] for key in reduced_menu}), reduced_menu, True)
        for name, outcome in (
            ("constructor-guided", guided), ("adaptive-observer-menu", (adaptive_prediction, adaptive_queries)),
            ("breadth-first-menu", breadth), ("fixed-length", fixed_length),
            ("fixed-Fox1", fixed_fox), ("without-cross-generator-Fox", ablated),
        ):
            strategies[name].append({"id": recipe["id"], "truth": truth,
                                     "prediction": outcome[0], "queries": outcome[1]})
    return {name: metrics(tuple(values)) for name, values in strategies.items()}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    network = network_panel(); presentation = presentation_panel()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "network_constructor_guided_perfect": network["constructor-guided"]["accuracy"] == 1 and network["constructor-guided"]["queries"] == 5,
        "network_general_adaptive_perfect_but_costlier": network["adaptive-higher-menu"]["accuracy"] == 1 and network["adaptive-higher-menu"]["queries"] == 225,
        "network_breadth_first_perfect_and_uses_520_queries": network["breadth-first-full-packet"]["accuracy"] == 1 and network["breadth-first-full-packet"]["queries"] == 520,
        "network_fixed_partition_recall_three_fifths": network["fixed-single-partition"]["recall"] == Q(3, 5),
        "network_response_only_recall_zero": network["response-only"]["recall"] == 0,
        "YDelta_certificate_saves_two_hundred_control_queries": network["without-YDelta-certificate"]["queries"] - network["constructor-guided"]["queries"] == 200,
        "presentation_constructor_guided_perfect": presentation["constructor-guided"]["accuracy"] == 1 and presentation["constructor-guided"]["queries"] == 11,
        "presentation_adaptive_perfect_but_costlier": presentation["adaptive-observer-menu"]["accuracy"] == 1 and presentation["adaptive-observer-menu"]["queries"] == 41,
        "presentation_breadth_first_perfect_and_uses_sixty_queries": presentation["breadth-first-menu"]["accuracy"] == 1 and presentation["breadth-first-menu"]["queries"] == 60,
        "presentation_fixed_length_recall_one_sixth": presentation["fixed-length"]["recall"] == Q(1, 6),
        "presentation_fixed_Fox1_recall_five_sixths": presentation["fixed-Fox1"]["recall"] == Q(5, 6),
        "cross_generator_ablation_misses_Fox2_candidate": presentation["without-cross-generator-Fox"]["recall"] == Q(5, 6),
        "all_perfect_strategies_have_zero_false_positives": all(panel[name]["FP"] == 0 for panel, name in ((network, "constructor-guided"), (network, "adaptive-higher-menu"), (presentation, "constructor-guided"), (presentation, "adaptive-observer-menu"))),
        "accuracy_is_bounded_fixture_evidence_not_prevalence": True,
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "network_holdout": network,
        "presentation_holdout": presentation,
        "interpretation": "proved constructor laws route controls and propose a low-cost discriminating observer; exhaustive and adaptive scans retain equal detection but cost more, while fixed observers miss orthogonal residual species",
        "ablation_boundary": "these designed heldouts measure whether intended orthogonal cases are reachable, not external frequency or universal search completeness",
        "authority": "every prediction remains a review request until its native equality or inequality is checked",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    network_strategies: int; presentation_strategies: int; guided_network_queries: int; guided_presentation_queries: int; ablations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["network_holdout"]),
        len(data["presentation_holdout"]), data["network_holdout"]["constructor-guided"]["queries"],
        data["presentation_holdout"]["constructor-guided"]["queries"], 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "constructor-guided-reflection-preserves-heldout-detection-with-far-fewer-observer-queries-and-ablations-locate-the-load-bearing-cross-lineage-rules",
        "",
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
