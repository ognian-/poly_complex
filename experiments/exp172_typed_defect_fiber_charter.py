#!/usr/bin/env python3
"""Experiment 172: Work-157 typed defect-fiber charter release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import importlib.util
from pathlib import Path
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp172 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {relative}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


work = load_module("work157_gate_production", "apoly/typed_defect_fiber_charter.py")
review = load_module(
    "work157_gate_review", "apoly/typed_defect_fiber_charter_review.py",
)

EXPECTED_HASHES = {
    "apoly/typed_defect_fiber_charter.py":
        "d8c6c018b35b3263b73a30fb668ac85f6ce536906729197fb2ad09f6a8420ce6",
    "apoly/typed_defect_fiber_charter_review.py":
        "b588ee05b1dffea0c592868d9d45eee6bbba15a08b75a5c7bba145a05e15b499",
    "faithful-core-defect-fiber.md":
        "892390ca3e82d850ebccbf8f16dec507cd5236b6db6fa3957943d2e3ae3c2bf8",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-157 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production report verifies",
      work.verify_work157_typed_defect_fiber_charter_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work157-typed-defect-fiber-charter/v1")
check("A digest is frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2")
check("A five probes are retained", report.probe_count == 5)
check("A six literal release legs are retained", report.release_leg_count == 6)
check("A governing rule is exact", report.governing_rule
      == "freeze evidence, not ontology")


section("B. Proportional predecessor evidence")

check("B seven source cuts are pinned", len(report.source_pins) == 7)
check("B source works are exact", tuple(row.work for row in report.source_pins)
      == (149, 150, 151, 152, 153, 155, 156))
check("B source paths are unique", len({row.path for row in report.source_pins}) == 7)
check("B all source hashes match", all(
      file_sha(row.path) == row.sha256 for row in report.source_pins))
check("B all source report identifiers are unique", len({
      row.report_identifier for row in report.source_pins}) == 7)
check("B all report digests are SHA-256", all(
      len(row.report_digest) == 64 for row in report.source_pins))
check("B Work 156 is the immediate synthesis pin",
      report.source_pins[-1].report_identifier
      == "Coh_poly/work156-composable-adapter-synthesis/v1")


section("C. Typed finite fixture boundary")

probes = {row.lane: row for row in report.probes}
check("C every lane occurs once", Counter(row.lane for row in report.probes)
      == Counter({lane: 1 for lane in work.Lane}))
check("C root has one finite leg", len(probes[work.Lane.ROOT].release_legs) == 1
      and probes[work.Lane.ROOT].release_legs[0].finite_set_map)
check("C path has one finite leg", len(probes[work.Lane.PATH].release_legs) == 1
      and probes[work.Lane.PATH].release_legs[0].finite_set_map)
check("C factor has one finite leg", len(probes[work.Lane.FACTOR].release_legs) == 1
      and probes[work.Lane.FACTOR].release_legs[0].finite_set_map)
check("C coefficient cospan has two legs",
      len(probes[work.Lane.COEFFICIENT].release_legs) == 2)
check("C P4 uses rank rather than a finite-set profile",
      not probes[work.Lane.P4].release_legs[0].finite_set_map
      and probes[work.Lane.P4].release_legs[0].measure_scope == "free rank")
legs = tuple(leg for row in report.probes for leg in row.release_legs)
check("C every release is surjective", all(leg.surjective for leg in legs))
check("C every release is noninjective", all(not leg.injective for leg in legs))
check("C all six defects are measured", report.measured_defect_count == 6
      and all(leg.kernel_measure > 0 for leg in legs))
check("C five finite profiles are retained", report.finite_fiber_profile_count == 5)
check("C finite profiles account for sources", all(
      not leg.finite_set_map or sum(size * count for size, count in leg.fiber_profile)
      == leg.source_measure for leg in legs))
check("C finite profiles account for targets", all(
      not leg.finite_set_map or sum(count for _size, count in leg.fiber_profile)
      == leg.target_measure for leg in legs))


section("D. Exact defect profiles")

root = probes[work.Lane.ROOT].release_legs[0]
path = probes[work.Lane.PATH].release_legs[0]
factor = probes[work.Lane.FACTOR].release_legs[0]
coefficient = probes[work.Lane.COEFFICIENT].release_legs
p4 = probes[work.Lane.P4].release_legs[0]
check("D root measures are 18 to 14", (root.source_measure, root.target_measure)
      == (18, 14))
check("D root profile is 10 singles and 4 doubles",
      root.fiber_profile == ((1, 10), (2, 4)))
check("D path measures are 8 to 4", (path.source_measure, path.target_measure)
      == (8, 4))
check("D path profile is variable",
      path.fiber_profile == ((1, 2), (2, 1), (4, 1)))
check("D factor measures are 81 to 27", (factor.source_measure, factor.target_measure)
      == (81, 27))
check("D factor profile has 27 tripletons", factor.fiber_profile == ((3, 27),))
check("D Work2 profile has two octets", coefficient[0].fiber_profile == ((8, 2),))
check("D current profile has two quartets", coefficient[1].fiber_profile == ((4, 2),))
check("D coefficient source types remain distinct",
      coefficient[0].source_type == "F2^4" and coefficient[1].source_type == "F2^3")
check("D P4 degree-one ranks are 70 to 60",
      (p4.source_measure, p4.target_measure) == (70, 60))
check("D P4 kernel rank is ten", p4.kernel_measure == 10)
check("D defect kinds remain typed", {row.defect_kind for row in report.probes}
      == {work.DefectKind.FINITE_FIBER, work.DefectKind.ADDITIVE_KERNEL,
          work.DefectKind.CHAIN_KERNEL})


section("E. Untested construction boundary")

check("E every dependent fiber/kernel is present", all(
      row.dependent_fiber_state is work.EvidenceState.PRESENT
      for row in report.probes))
check("E no section census is complete", report.completed_section_census_count == 0
      and all(row.section_core_state is work.EvidenceState.UNTESTED
              for row in report.probes))
check("E no product split is proved", report.proved_product_split_count == 0)
check("E no nonsplitting theorem is preclaimed", report.proved_nonsplit_count == 0)
check("E no descent is complete", report.completed_descent_count == 0)
check("E no transport is complete", report.completed_transport_count == 0)
check("E no metric result is complete", report.completed_metric_count == 0)
check("E no comparison cell is supplied", report.supplied_comparison_cell_count == 0
      and all(row.supplied_comparison_cell_count == 0 for row in report.probes))
check("E every probe names missing obligations", all(row.missing_obligations
                                                       for row in report.probes))
check("E priority routes to Works 158, 159, and 160",
      {row.next_work for row in report.probes} == {158, 159, 160})


section("F. Nonpromotion boundary")

check("F corpus is not claimed complete", not report.candidate_corpus_complete)
check("F no factorization system is claimed",
      not report.global_factorization_system_claimed)
check("F no defect ontology is claimed", not report.global_defect_ontology_claimed)
check("F ten nonclaims are explicit", len(report.nonclaims) == 10)
check("F section and product split remain distinct",
      any("section" in row and "product split" in row for row in report.nonclaims))
check("F degreewise and chain splitting remain distinct",
      any("degreewise" in row and "chain" in row for row in report.nonclaims))
check("F equations do not supply cells",
      any("equation" in row and "cell" in row for row in report.nonclaims))


section("G. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST
      == "d872768c1f9ca41a81583c5ac5e7d85571bc574c9efd0c35da11e2ae5e63f388")
check("G combined review verifies", review.verify_work157_independent_review(combined))
check("G all twenty public comparisons agree", len(combined.public.comparison_rows) == 20
      and all(value for _label, value in combined.public.comparison_rows))
check("G all production attacks replay", len(combined.public.production_attack_rows) == 10
      and all(value for _label, value in combined.public.production_attack_rows))
check("G public digest is frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest is frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Charter anchors")

charter = (ROOT / "faithful-core-defect-fiber.md").read_text()
check("H charter names the five constructions", "## 1. Research question" in charter)
check("H charter states the governing rule", "Freeze evidence, not ontology" in charter)
check("H charter records all five fixtures", all(text in charter for text in (
      "Root chart-label erasure", "Path-to-sink summary", "Raw-fresh factorization",
      "Work2/current coefficient cospan", "Colored (P_4) tower")))
check("H charter retains initial zero boundary", "completed section censuses" in charter)
check("H charter routes through Work 168", "**Work 168:**" in charter)
check("H charter has positive and negative gates", "## 8. Success and failure paths" in charter)
check("H charter retains nonclaims", "## 9. Retained nonclaims" in charter)
check("H Work-157 report exists", (ROOT / "work-157.md").is_file())


section("I. Focused mutation rejection")

for label, rejected in work.focused_attacks(report):
    attack(f"I production rejects {label}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I gate rejects corrupted report seal",
       not work.verify_work157_typed_defect_fiber_charter_report(
           replace(report, digest="0" * 64), replay_sources=False))


section("J. Release summary")

check("J all focused attacks were rejected", ATTACK_PASS == 18, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
