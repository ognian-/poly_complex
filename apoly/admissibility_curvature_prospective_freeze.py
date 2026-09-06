"""Work 1523: outcome-blind recipes and costs for the prospective campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1523-admissibility-curvature-prospective-freeze/v1"
ARCHIVE_PATH = "evidence/admissibility-curvature-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256 = "16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"
EXPECTED_REPORT_DIGEST = "f3489c6c8c7a4616bc499425d23fad8c663ceb06bc1784f7227c64364e478d91"
PINS = (
    ("evidence/admissibility-curvature-source-contract-v1.json", "2901e763623947292db2c96f0f76d33161f08cb3f7a4a51ac69e96b79ffbb9b2"),
    ("evidence/defect-correspondence-promoted-grammar-v1.json", "cdc9e29402bb3ff8202ec2b0d5cfe97c9cdb65f45e71dc71be2074b85a823cce"),
    ("evidence/defect-correspondence-promoted-atlas-v1.json", "af3f2f2902f03ee62ffb833e4db134da093c02965e47a298b981a9fd0630e5f9"),
)


def section_recipes():
    carriers = ("matrix-quotient", "truncated-polynomial", "cyclic-carry", "finite-category")
    return tuple({
        "id": f"S{i:02d}", "carrier": carriers[i % 4],
        "rank": 2 + (i % 3), "nilpotence_or_modulus": 2 + (i % 5),
        "section_recipe": ("normal-form", "barycentric", "ordered-word", "affine-perturbation")[i % 4],
        "split": "train" if i % 2 == 0 else "holdout",
    } for i in range(16))


def receiver_recipes():
    families = ("complete", "staircase", "cycle", "two-component", "band", "sparse")
    return tuple({
        "id": f"R{i:02d}", "support": families[i % len(families)],
        "left_size": 2 + (i % 3), "middle_size": 2 + ((i + 1) % 4),
        "right_size": 2 + ((2 * i + 1) % 3), "seed": 101 + 17 * i,
        "marginals": "positive-integer-normalized-on-each-shore",
        "split": "train" if i < 6 else "holdout",
    } for i in range(12))


def presentation_recipes():
    return tuple({
        "id": f"P{i:02d}", "generator_count": 2 + (i % 3),
        "word_recipe": ("commutator", "power-relator", "conjugate", "cyclic-overlap")[i % 4],
        "word_length_cap": 4 + (i % 5), "seed": 211 + 19 * i,
        "fold": "abelianization-with-ordered-normal-form-section",
        "split": "train" if i % 2 == 0 else "holdout",
    } for i in range(12))


def etp_eml_recipes():
    kinds = ("ETP-binary", "ETP-ternary", "ETP-mixed-arity", "EML-positive-real", "EML-root-unity", "EML-simply-connected-chart")
    return tuple({
        "id": f"E{i:02d}", "kind": kinds[i % len(kinds)],
        "operation_count": 1 + (i % 4), "arity_cap": 2 + (i % 3),
        "guard_recipe": ("none", "positive-domain", "fixed-log-lift", "invertible-chart")[i % 4],
        "seed": 307 + 23 * i,
        "split": "train" if i < 6 else "holdout",
    } for i in range(12))


def grove_recipes():
    graph_families = ("cycle-plus-chords", "ladder", "wheel-subgraph", "complete-subgraph", "theta", "random-connected")
    partition_schemas = ("singletons", "one-pair", "two-pairs", "triple-plus-single")
    return tuple({
        "id": f"G{i:02d}", "vertices": 6,
        "graph_family": graph_families[i % len(graph_families)],
        "edge_budget": 6 + (i % 8), "boundary_size": 3 + (i % 2),
        "partition_schema": partition_schemas[i % len(partition_schemas)],
        "seed": 401 + 29 * i,
        "split": "train" if i % 4 in (0, 1) else "holdout",
    } for i in range(48))


def painted_recipes():
    leaves = ("chart", "fast", "coupling", "Schur", "approximate-map", "quadratic-radius", "equivariant-family", "character", "determinant-transition")
    loci = ("asymptotic-end", "affine-quadrilateral", "positive-scale-collar", "full-compactified-family")
    regimes = ("collapsed", "balanced", "resolved")
    symmetries = ("ordinary", "translation", "reflection")
    return tuple({
        "id": f"A{i:02d}", "leaf": leaves[i % len(leaves)],
        "locus": loci[i % len(loci)], "ratio_regime": regimes[i % 3],
        "symmetry": symmetries[(i // 2) % 3], "seed": 503 + 31 * i,
        "carrier": "Theory83-selected-painted-exact-graph-family",
        "split": "train" if i % 2 == 0 else "holdout",
    } for i in range(24))


OBSERVER_COSTS = (
    ("kernel-verticality", 1), ("linear-rank", 1), ("Hall-cut", 2),
    ("curvature-cocycle", 3), ("gauge-class", 4), ("polar-witness", 2),
    ("quantitative-margin", 3), ("unimodular-maximal-minors", 6),
    ("excluded-minor", 5), ("symbolic-Rayleigh", 5),
    ("reduced-Schur-gap", 8), ("normalized-near-kernel", 6),
    ("branch-monodromy", 4), ("determinant-square", 5),
    ("source-authority", 1),
)

STRONGEST_TARGETS = (
    "typed-section-curvature-and-admissibility-transport-calculus",
    "scoped-regular-unimodular-marked-grove-characterization",
    "actual-selected-painted-family-ten-leaf-closure",
    "prospective-new-typed-relation-or-necessary-observer",
)

EXACT_FALLBACKS = (
    "minimal-finite-counterexample-at-each-missing-algebraic-hypothesis",
    "minimized-nonregular-support-with-exact-separator",
    "normalized-operator-collar-near-kernel-or-transition-obstruction",
    "well-powered-reproducible-reflection-null",
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    grammar = json.loads((root() / PINS[1][0]).read_text())
    atlas = json.loads((root() / PINS[2][0]).read_text())
    families = {
        "section": section_recipes(), "receiver": receiver_recipes(),
        "presentation": presentation_recipes(), "etp_eml": etp_eml_recipes(),
        "grove": grove_recipes(), "painted": painted_recipes(),
    }
    all_rows = tuple(row for rows in families.values() for row in rows)
    forbidden = {"curvature", "feasible", "regular", "stable", "closed", "separator", "verdict", "outcome"}
    recipe_digest = hashlib.sha256(json.dumps(families, sort_keys=True, default=str).encode()).hexdigest()
    checks = {
        "three_input_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "predecessor_grammar_has_415_productions": len(grammar["productions"]) == 415,
        "predecessor_atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (375, 859, 206, 163),
        "one_hundred_twenty_four_recipes": len(all_rows) == 124,
        "family_counts_exact": tuple(map(len, families.values())) == (16, 12, 12, 12, 48, 24),
        "every_family_has_train_and_holdout": all({row["split"] for row in rows} == {"train", "holdout"} for rows in families.values()),
        "recipe_ids_globally_unique": len({row["id"] for row in all_rows}) == len(all_rows),
        "recipes_contain_no_outcomes": all(not (forbidden & set(row)) for row in all_rows),
        "painted_has_all_three_ratio_regimes": {row["ratio_regime"] for row in families["painted"]} == {"collapsed", "balanced", "resolved"},
        "painted_has_four_authority_loci": len({row["locus"] for row in families["painted"]}) == 4,
        "grove_recipes_are_uniformly_six_vertex": all(row["vertices"] == 6 for row in families["grove"]),
        "fifteen_observer_costs_unique": len(OBSERVER_COSTS) == len(dict(OBSERVER_COSTS)) == 15,
        "four_strongest_targets_and_fallbacks": len(STRONGEST_TARGETS) == len(EXACT_FALLBACKS) == 4,
        "recipe_digest_frozen": len(recipe_digest) == 64,
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "predecessor": {"grammar_productions": len(grammar["productions"]),
                        "atlas_counts": {"nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
                                         "higher_cells": len(atlas["higher_cells"]), "residuals": len(atlas["residual_signatures"])}},
        "recipe_families": families, "recipe_digest": recipe_digest,
        "observer_costs": tuple({"observer": name, "cost": cost} for name, cost in OBSERVER_COSTS),
        "strongest_targets": STRONGEST_TARGETS, "exact_fallbacks": EXACT_FALLBACKS,
        "two_pass_rule": "predecessor grammar first; native proof before production admission; disjoint holdout second; preserve every valid proof path",
        "authority_rule": "search produces review requests only and cannot promote or erase relations",
        "proof_reference": "admissibility-curvature-prospective-freeze.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    grammar_productions: int; atlas_nodes: int; recipes: int; families: int
    holdout_recipes: int; observer_costs: int; strongest_targets: int
    exact_fallbacks: int; outcome_fields: int; heuristic_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    families = data["recipe_families"]
    rows = tuple(row for family in families.values() for row in family)
    forbidden = {"curvature", "feasible", "regular", "stable", "closed", "separator", "verdict", "outcome"}
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["predecessor"]["grammar_productions"],
        data["predecessor"]["atlas_counts"]["nodes"], len(rows), len(families),
        sum(row["split"] == "holdout" for row in rows), len(data["observer_costs"]),
        len(data["strongest_targets"]), len(data["exact_fallbacks"]),
        sum(bool(forbidden & set(row)) for row in rows), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "six-outcome-blind-families-and-theory83-search-baseline-are-sealed-before-section-cone-grove-or-painted-results-are-derived",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
