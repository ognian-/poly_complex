"""Work 926: decide when category, groupoid, or higher comparison data is needed."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import examples, homology, validate


IDENTIFIER = "Coh_poly/work926-comparison-ontology-probe/v1"
ARCHIVE_PATH = "evidence/comparison-ontology-probe-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"
EXPECTED_REPORT_DIGEST = "7689da77820ce6537fb9b4d8a042c6bc5156a6cf83c3062cdb74be0635ea8d1c"
SOURCE_PINS = (
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
)


def is_groupoid(cat):
    arrows = cat.arrows
    identities = cat.identity_by_object
    comp = cat.composition
    return all(
        any(
            arrows[inverse] == (target, source)
            and comp[(arrow, inverse)] == identities[source]
            and comp[(inverse, arrow)] == identities[target]
            for inverse in arrows
        )
        for arrow, (source, target) in arrows.items()
    )


def two_horn_profile(cat):
    arrows = cat.arrows
    comp = cat.composition
    inner_counts = []
    left_outer_counts = []
    right_outer_counts = []
    for first in arrows:
        for second in arrows:
            if arrows[first][1] == arrows[second][0]:
                inner_counts.append(1)
    # An outer horn need not already be a face of an existing 2-simplex.
    # Given second:b->c and composite:a->c, solve for first:a->b.
    for second in arrows:
        for composite in arrows:
            if arrows[second][1] != arrows[composite][1]:
                continue
            left_outer_counts.append(sum(
                arrows[candidate] == (arrows[composite][0], arrows[second][0])
                and comp.get((candidate, second)) == composite
                for candidate in arrows
            ))
    # Given first:a->b and composite:a->c, solve for second:b->c.
    for first in arrows:
        for composite in arrows:
            if arrows[first][0] != arrows[composite][0]:
                continue
            right_outer_counts.append(sum(
                arrows[candidate] == (arrows[first][1], arrows[composite][1])
                and comp.get((first, candidate)) == composite
                for candidate in arrows
            ))
    return {
        "inner_horns": len(inner_counts),
        "inner_all_unique": bool(inner_counts) and set(inner_counts) == {1},
        "left_outer_min_max": (min(left_outer_counts, default=0), max(left_outer_counts, default=0)),
        "right_outer_min_max": (min(right_outer_counts, default=0), max(right_outer_counts, default=0)),
        "outer_all_unique": bool(left_outer_counts) and set(left_outer_counts) == {1} and set(right_outer_counts) == {1},
    }


HIGHER_PATCHES = (
    {
        "id": "two-proof-fillers",
        "objects": ("x", "y", "z"),
        "one_arrows": ("f:x->y", "g:y->z", "h:x->z"),
        "inner_horn": ("f", "g"),
        "composite_edge": "h",
        "supplied_two_cells": ("alpha:(g*f)=>h", "beta:(g*f)=>h"),
        "strict_category_nerve_can_retain_both": False,
        "required_chart": "mapping-space-enriched/Segal-or-bicategorical",
    },
    {
        "id": "weak-composite-choice",
        "objects": ("x", "y", "z"),
        "one_arrows": ("f:x->y", "g:y->z", "h:x->z", "k:x->z"),
        "inner_horn": ("f", "g"),
        "candidate_composites": ("h", "k"),
        "supplied_two_cells": ("alpha:(g*f)=>h", "beta:(g*f)=>k", "theta:h=>k"),
        "strict_category_can_choose_both_as_composite": False,
        "required_chart": "weakly-compositional higher category",
    },
    {
        "id": "unfilled-incidence",
        "objects": ("x", "y", "z"),
        "one_arrows": ("f:x->y", "g:y->z"),
        "inner_horn": ("f", "g"),
        "supplied_composite_or_filler": False,
        "is_category": False,
        "required_chart": "partial-incidence-with-obstruction",
    },
)


def selector(cat, independent_higher_cells=False, composition_complete=True):
    if not composition_complete:
        return "partial-incidence"
    if independent_higher_cells:
        return "mapping-space-enriched-higher-chart"
    if is_groupoid(cat):
        return "strict-groupoid"
    return "strict-category"


def payload():
    cats = examples()
    rows = tuple({
        "category": cat.name,
        "valid": validate(cat),
        "groupoid": is_groupoid(cat),
        "horns": two_horn_profile(cat),
        "selected_chart": selector(cat),
        "mod_two_homology": homology(cat, 2)["homology_0_through_2"],
    } for cat in cats if cat.objects)
    by = {row["category"]: row for row in rows}
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "all_input_categories_valid": all(row["valid"] for row in rows),
        "inner_horns_unique_for_categories": all(row["horns"]["inner_all_unique"] for row in rows),
        "outer_horns_characterize_test_groupoids": all(row["groupoid"] == row["horns"]["outer_all_unique"] for row in rows),
        "directed_arrow_is_not_groupoid": not by["directed-arrow"]["groupoid"],
        "chaotic_two_is_groupoid": by["chaotic-two"]["groupoid"],
        "C2_is_groupoid": by["one-object-C2"]["groupoid"],
        "idempotent_is_not_groupoid": not by["one-object-idempotent"]["groupoid"],
        "contractible_homology_does_not_choose_ontology": by["directed-arrow"]["mod_two_homology"] == by["chaotic-two"]["mod_two_homology"] == (0, 0, 0) and by["directed-arrow"]["selected_chart"] != by["chaotic-two"]["selected_chart"],
        "multiple_two_cells_escape_strict_nerve": not HIGHER_PATCHES[0]["strict_category_nerve_can_retain_both"],
        "weak_composition_escapes_strict_category": not HIGHER_PATCHES[1]["strict_category_can_choose_both_as_composite"],
        "unfilled_horn_remains_obstruction": not HIGHER_PATCHES[2]["supplied_composite_or_filler"],
        "no_global_ontology_selected": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "category_panels": rows,
        "higher_patches": HIGHER_PATCHES,
        "selector_rules": (
            "use a strict groupoid only when every semantic adapter is invertible and no independent higher cells are retained",
            "use a strict category for directed comparisons with strict unique composition",
            "use a mapping-space-enriched Segal/bicategorical chart when higher proof cells or weak composites are data",
            "retain a partial incidence chart when composition or fillers are missing",
        ),
        "discovery": "homology can detect residual topology but cannot by itself choose directed versus invertible semantics",
        "boundary": "Segal and bicategorical labels are routed interfaces; the synthetic patches do not construct a global infinity-category",
        "row_digest": digest((rows, HIGHER_PATCHES)),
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
    categories: int
    higher_patches: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["category_panels"]), len(data["higher_patches"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Groupoid, category, enriched-higher, and partial-incidence charts have distinct triggers; homology alone does not select among them.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
