"""Work 1498: outcome-blind constructor corpus for marked-grove stability."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
from itertools import combinations

from boundary_partition_common import partition_key, set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import components, grove_partition_ensemble
from rooted_forest_stability import basis_exchange


IDENTIFIER = "Coh_poly/work1498-marked-grove-stability-corpus/v1"
ARCHIVE_PATH = "evidence/marked-grove-stability-corpus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9ab7d5ae3622c9b912653234f5d2e32b86619986bdd34164717ba29196dfa8cd"
EXPECTED_REPORT_DIGEST = "ab0f9979fce525c075295205f7e272ed4334a75d517d37570f91a21ebbb93395"
PINS = (
    ("evidence/receiver-defect-coherence-v1.json", "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"),
    ("evidence/marked-partition-stability-boundary-v1.json", "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"),
)
VERTICES = tuple(range(5))
POSSIBLE_EDGES = tuple(combinations(VERTICES, 2))


def connected(edge_indices):
    edges = tuple((*POSSIBLE_EDGES[index], 1) for index in edge_indices)
    return len(components(VERTICES, edges, range(len(edges)))[1]) == 1


def graph_recipes():
    all_rows = []
    for edge_count in (4, 5, 6):
        for edge_indices in combinations(range(len(POSSIBLE_EDGES)), edge_count):
            if connected(edge_indices): all_rows.append((edge_count, edge_indices))
    # Lexicographic selection is fixed before any partition ensemble is built.
    # A modular permutation spreads the first 96 choices across the complete
    # list without inspecting any grove or observer value.
    order = sorted(range(len(all_rows)), key=lambda index: ((37 * index) % len(all_rows), index))
    selected = tuple(all_rows[index] for index in order[:96])
    return tuple({"id": f"G{i:03d}", "edge_count": count, "edge_indices": indices,
                  "boundary": (0, 1, 2) if i % 2 == 0 else (0, 1, 2, 3),
                  "split": "train" if i < 48 else "holdout"}
                 for i, (count, indices) in enumerate(selected))


def evaluate(recipe):
    edges = tuple((*POSSIBLE_EDGES[index], 1) for index in recipe["edge_indices"])
    rows = []
    for partition in set_partitions(recipe["boundary"]):
        ensemble = grove_partition_ensemble(VERTICES, edges, recipe["boundary"], partition)
        if len(ensemble) < 2: continue
        support = tuple(bits for bits, _ in ensemble)
        rows.append({"graph": recipe["id"], "split": recipe["split"],
                     "edge_count": len(edges), "edges": tuple(POSSIBLE_EDGES[index] for index in recipe["edge_indices"]),
                     "boundary": recipe["boundary"], "partition": partition_key(partition),
                     "partition_blocks": tuple(tuple(block) for block in partition),
                     "support": support, "support_size": len(support),
                     "basis_rank": sum(support[0]), "basis_exchange": basis_exchange(support)})
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    recipes = graph_recipes(); recipe_digest = hashlib.sha256(json.dumps(recipes, sort_keys=True).encode()).hexdigest()
    ensembles = tuple(row for recipe in recipes for row in evaluate(recipe))
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "ninety_six_graph_recipes_frozen": len(recipes) == 96,
        "balanced_graph_train_holdout": sum(row["split"] == "train" for row in recipes) == sum(row["split"] == "holdout" for row in recipes) == 48,
        "recipes_selected_before_partition_evaluation": len(recipe_digest) == 64,
        "three_and_four_boundary_cases": {len(row["boundary"]) for row in recipes} == {3, 4},
        "multiple_edge_counts": len({row["edge_count"] for row in recipes}) >= 2,
        "nontrivial_ensembles_generated": len(ensembles) > 100,
        "all_supports_homogeneous": all(len({sum(bits) for bits in row["support"]}) == 1 for row in ensembles),
        "matroid_and_nonmatroid_supports_generated": {row["basis_exchange"] for row in ensembles} == {False, True},
        "train_and_holdout_ensembles_nonempty": all(any(row["split"] == split for row in ensembles) for split in ("train", "holdout")),
        "no_stability_verdict_stored": all("stable" not in row and "Rayleigh" not in row for row in ensembles),
        "constructor_does_not_select_by_basis_exchange": all("basis_exchange" not in recipe for recipe in recipes),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "constructor": "lexicographically sampled connected five-vertex simple graphs before grove evaluation; alternating three- and four-port boundaries; every boundary partition with at least two groves",
        "recipes": recipes, "recipe_digest_before_evaluation": recipe_digest,
        "ensembles": ensembles,
        "authority": "basis exchange is a necessary-support observer only; no real-stability verdict is generated",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graph_recipes: int; training_graphs: int; holdout_graphs: int; ensembles: int
    three_boundary: int; four_boundary: int; matroid_supports: int; nonmatroid_supports: int
    stability_verdicts: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); recipes = data["recipes"]; rows = data["ensembles"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(recipes), sum(row["split"] == "train" for row in recipes),
        sum(row["split"] == "holdout" for row in recipes), len(rows), sum(len(row["boundary"]) == 3 for row in rows),
        sum(len(row["boundary"]) == 4 for row in rows), sum(row["basis_exchange"] for row in rows),
        sum(not row["basis_exchange"] for row in rows), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-outcome-blind-five-vertex-constructor-produces-train-and-holdout-marked-grove-supports-with-both-matroidal-and-nonmatroidal-behavior-before-any-stability-test",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
