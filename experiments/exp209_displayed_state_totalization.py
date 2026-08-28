#!/usr/bin/env python3
"""Experiment 209: Work-194 displayed-totalization release gate."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp209 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import displayed_state_totalization as work  # noqa: E402


PARENT_COMMIT = "29d692a9fe68bda07f1793b23fd422b54238aa63"
EXPECTED_SOURCE_HASH = "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"
EXPECTED_SCOPE = {
    "apoly/displayed_state_totalization.py",
    "experiments/exp209_displayed_state_totalization.py",
    "work-194.md",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print("\n" + title + "\n" + "-" * len(title))


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def git(*arguments: str) -> str:
    result = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work194_displayed_totalization_report()

section("A. Frozen constructive cut")
source_hash = hashlib.sha256(
    (ROOT / "apoly/displayed_state_totalization.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A identifier", report.identifier == work.WORK194_IDENTIFIER)
check("A report verifies", work.verify_work194_displayed_totalization_report(report))
check("A report digest", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A four source pins", len(report.source_pins) == 4)
for path, expected in report.source_pins:
    actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    check("A source pin " + path, actual == expected, actual)

section("B. Literal total spaces")
factor = report.factor
expanded = report.eml_expanded
shared = report.eml_shared
check("B presentations exact", tuple(row.presentation for row in (
    factor, expanded, shared,
)) == ("factor-zero-section", "eml-expanded", "eml-shared"))
check("B factor base", (factor.base_object_count, factor.base_arrow_count) == (16, 81))
check("B factor total objects", factor.displayed_object_count == 256)
check("B factor total arrows", factor.displayed_arrow_count == 2401)
check("B factor cover lifts", factor.displayed_cover_count == 768)
check("B factor route lifts", (
    factor.complete_base_route_count, factor.complete_route_lift_count,
) == (24, 1944))
check("B factor diamond lifts", (
    factor.base_diamond_count, factor.lifted_diamond_count,
) == (24, 864))
check("B factor connected by normalization", factor.undirected_component_sizes == (256,))
check("B EML expanded census", (
    expanded.base_object_count, expanded.displayed_object_count,
    expanded.displayed_arrow_count, expanded.displayed_cover_count,
    expanded.complete_route_lift_count, expanded.lifted_diamond_count,
) == (5, 35, 98, 35, 14, 7))
check("B EML shared census", (
    shared.base_object_count, shared.displayed_object_count,
    shared.displayed_arrow_count, shared.displayed_cover_count,
    shared.complete_route_lift_count, shared.lifted_diamond_count,
) == (3, 21, 42, 14, 7, 0))
check("B EML expanded input components", expanded.undirected_component_sizes == (5,) * 7)
check("B EML shared input components", shared.undirected_component_sizes == (3,) * 7)

section("C. Projection and lifted comparisons")
for row in (factor, expanded, shared):
    check("C opfibration " + row.presentation,
          row.projection_discrete_opfibration_on_fixture)
    check("C unique covers " + row.presentation,
          row.unique_cover_lift_failures == 0)
    check("C unique intervals " + row.presentation,
          row.unique_interval_lift_failures == 0)
    check("C route agreement " + row.presentation,
          row.route_endpoint_disagreements == 0)
    check("C diamond agreement " + row.presentation,
          row.lifted_diamond_failures == 0)

section("D. Isomorphic factor transports")
for row in (report.factor_translation, report.factor_reindexing):
    check("D natural " + row.identifier, row.naturality_failures == 0)
    check("D base bijective " + row.identifier,
          row.base_injective and row.base_surjective)
    check("D object bijective " + row.identifier,
          row.object_injective and row.object_surjective)
    check("D arrow bijective " + row.identifier,
          row.arrow_injective and row.arrow_surjective)
    check("D full and faithful " + row.identifier, row.full and row.faithful)
    check("D route fibers singleton " + row.identifier, row.maximum_route_fiber == 1)
    check("D all factor diamonds survive " + row.identifier,
          (row.nondegenerate_diamond_images, row.collapsed_diamond_images) == (864, 0))
    check("D totalization isomorphism " + row.identifier, row.totalization_isomorphism)

section("E. Lossy EML sharing map")
fold = report.eml_sharing
check("E base surjective noninjective", fold.base_surjective and not fold.base_injective)
check("E natural", fold.naturality_failures == 0)
check("E object surjective noninjective", fold.object_surjective and not fold.object_injective)
check("E object max fiber three", fold.maximum_object_fiber == 3)
check("E arrow image complete", (
    fold.source_arrows, fold.target_arrows, fold.arrow_image_count,
) == (98, 42, 42))
check("E arrow max fiber five", fold.maximum_arrow_fiber == 5)
check("E faithful but non-full", fold.faithful and not fold.full)
check("E route pair contraction", (
    fold.source_route_lifts, fold.target_route_lifts,
    fold.route_image_count, fold.maximum_route_fiber,
) == (14, 7, 7, 2))
check("E all lifted squares collapse", (
    fold.source_lifted_diamonds, fold.nondegenerate_diamond_images,
    fold.collapsed_diamond_images,
) == (7, 0, 7))
check("E not isomorphism", not fold.totalization_isomorphism)

section("F. Admission boundaries and attacks")
controls = report.controls
check("F partial cover rejected", controls.partial_cover_rejected)
check("F point retains base", not controls.state_code_without_base_is_point)
check("F sharing not promoted", not controls.eml_fold_is_totalization_isomorphism)
check("F no native inference", not controls.native_cells_inferred)
check("F no proof inference", not controls.proof_cells_inferred)
check("F no branch inference", not controls.branch_cells_inferred)
check("F no ontology", not controls.universal_ontology_claimed)
check("F four earned instances", len(report.theorem_instances) == 4)
check("F seven nonclaims", len(report.nonclaims) == 7)
for label, rejected in work.focused_attacks(report):
    attack("F rejects " + label, rejected)

section("G. Lineage and exact scope")
ancestor = subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0
check("G descends from Work 193", ancestor)
changed = set(filter(None, git("diff", "--name-only", PARENT_COMMIT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact Work-194 scope", changed == EXPECTED_SCOPE, sorted(changed ^ EXPECTED_SCOPE))
check("G report present", (ROOT / "work-194.md").is_file())
check("G immutable predecessors absent", not {
    "theory-10.md", "theorem-ledger-10.json", "work-193.md",
} & changed)
check("G eleven attacks rejected", ATTACK_PASS == 11, ATTACK_PASS)
check("G no failures", FAIL == 0, FAIL)

print("\nResult: " + str(PASS) + " passed, " + str(FAIL)
      + " failed; " + str(ATTACK_PASS) + " attacks rejected")
if FAIL:
    raise SystemExit(1)
