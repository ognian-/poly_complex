#!/usr/bin/env python3
"""Experiment 163: Work-148 colored-P4-refinements release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp163 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP163_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP163_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import colored_p4_refinements as work  # noqa: E402
from apoly import colored_p4_refinements_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/colored_p4_refinements.py":
        "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205",
    "apoly/colored_p4_refinements_review.py":
        "1befb7f05dc61af4afbbe1cd1051772de2043648f340064f6bc6e72096601c9e",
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


section("A. Frozen Work-148 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies", work.verify_work148_colored_p4_report(report))
check("A identifier is exact",
      report.identifier == "Coh_poly/work148-colored-p4-refinements/v1")
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
          == "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02")
check("A proportional source pins replay",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))


section("B. Neutral target and transparent torsion")

check("B neutral P4 ranks are exact", report.neutral_chain_ranks == (15, 31, 33, 16))
check("B neutral boundary ranks are exact", report.neutral_boundary_ranks == (14, 17, 16))
check("B neutral homology has only H2=Z/2",
      report.neutral_homology == ((1, ()), (0, ()), (0, (2,)), (0, ())))
for name, item in (("coarse", report.coarse), ("fine", report.fine)):
    defect = item.lift_defect
    check(f"B {name} uses Work138 transparent z", defect.target_cycle == work.TARGET_CYCLE_ENTRIES)
    check(f"B {name} target z is closed", defect.target_cycle_closed)
    check(f"B {name} target y fills twice z", defect.target_double_is_boundary)
    check(f"B {name} target class has exact order two", defect.target_class_exact_order == 2)


section("C. Two nonisomorphic colored sources")

coarse = report.coarse
fine = report.fine
check("C coarse has six edge lineages", len(coarse.edge_lineages) == 6)
check("C fine has seven lineages with duplicate 01",
      len(fine.edge_lineages) == 7
      and sum(endpoints == (0, 1) for _name, endpoints in fine.edge_lineages) == 2)
check("C both sources retain all fifteen states",
      len(coarse.colored_complex.states) == len(fine.colored_complex.states) == 15)
check("C coarse finite census is exact",
      (coarse.colored_complex.candidate_family_count,
       coarse.colored_complex.admitted_cell_count,
       coarse.colored_complex.rejected_family_count) == (337, 154, 183))
check("C fine finite census is exact",
      (fine.colored_complex.candidate_family_count,
       fine.colored_complex.admitted_cell_count,
       fine.colored_complex.rejected_family_count) == (609, 193, 416))
check("C coarse chain ranks are exact", coarse.colored_complex.chain_ranks == (15, 60, 63, 16))
check("C fine chain ranks are exact", fine.colored_complex.chain_ranks == (15, 70, 84, 24))
check("C coarse homology is torsion-free",
      coarse.source_homology == ((1, ()), (5, ()), (6, ()), (0, ())))
check("C fine homology is torsion-free",
      fine.source_homology == ((1, ()), (6, ()), (10, ()), (0, ())))
check("C sources are nonisomorphic on three exact invariants",
      report.comparison.nonisomorphic_axis_count
      and report.comparison.nonisomorphic_chain_ranks
      and report.comparison.nonisomorphic_homology)


section("D. Literal signed forgetting maps")

check("D coarse map ranks hit every neutral group",
      tuple(row.matrix_rank for row in coarse.forgetting_degrees) == (15, 31, 33, 16))
check("D fine map ranks hit every neutral group",
      tuple(row.matrix_rank for row in fine.forgetting_degrees) == (15, 31, 33, 16))
check("D every source cell has one signed image",
      all(row.signed_basis_map for item in (coarse, fine)
          for row in item.forgetting_degrees))
check("D both chain maps commute with every boundary",
      coarse.forgetting_chain_map_checked and fine.forgetting_chain_map_checked)
check("D both maps are degreewise surjective",
      coarse.degreewise_surjective and fine.degreewise_surjective)
check("D neither map is degreewise injective",
      not coarse.degreewise_injective and not fine.degreewise_injective)


section("E. Saturated kernels and zero cokernels")

check("E coarse kernel ranks are exact", coarse.kernel.chain_ranks == (0, 29, 30, 0))
check("E fine kernel ranks are exact", fine.kernel.chain_ranks == (0, 39, 51, 8))
check("E coarse kernel boundary ranks are exact", coarse.kernel.boundary_ranks == (0, 24, 0))
check("E fine kernel boundary ranks are exact", fine.kernel.boundary_ranks == (0, 33, 8))
check("E coarse kernel homology contains one Z/2",
      coarse.kernel.homology == ((0, ()), (5, (2,)), (6, ()), (0, ())))
check("E fine kernel homology contains one Z/2",
      fine.kernel.homology == ((0, ()), (6, (2,)), (10, ()), (0, ())))
check("E every kernel basis is saturated",
      all(degree.saturated for item in (coarse, fine) for degree in item.kernel.degrees))
check("E kernel inclusions are killed literally",
      all(degree.inclusion_killed_by_forgetting
          for item in (coarse, fine) for degree in item.kernel.degrees))
check("E kernel inclusion squares commute",
      coarse.kernel.inclusion_chain_squares_checked
      and fine.kernel.inclusion_chain_squares_checked)
check("E all degree rows are short exact",
      all(coarse.kernel.short_exact_degree_checks)
      and all(fine.kernel.short_exact_degree_checks))
check("E both chain cokernels vanish",
      coarse.kernel.cokernel_chain_ranks == fine.kernel.cokernel_chain_ranks == (0, 0, 0, 0))


section("F. Connecting defects")

for name, item, residue_index in (("coarse", coarse, 23), ("fine", fine, 32)):
    defect = item.lift_defect
    check(f"F {name} signed lift maps exactly to z", defect.lift_maps_to_target_cycle)
    check(f"F {name} lift is not a cycle", bool(defect.lift_boundary))
    check(f"F {name} lift boundary forgets to zero", defect.forgotten_lift_boundary == ())
    check(f"F {name} defect is a closed kernel class", defect.defect_profile.closed)
    check(f"F {name} defect is nonzero", not defect.defect_profile.zero_class)
    check(f"F {name} defect has exact order two", defect.defect_profile.exact_order == 2)
    check(f"F {name} odd Smith residue is exact",
          defect.defect_profile.torsion_residues == ((residue_index, 1, 2),))
    check(f"F {name} doubled defect has a literal kernel filler",
          defect.double_defect_equation_checked)
    check(f"F {name} connecting map is injective", defect.connecting_injective)
    check(f"F {name} connecting hits all kernel torsion",
          defect.connecting_hits_entire_kernel_torsion)
    check(f"F {name} all source two-cycles map trivially",
          defect.all_source_two_cycles_map_to_zero_homology)
    check(f"F {name} target class has no colored lift",
          not defect.neutral_class_has_colored_homology_lift)


section("G. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
          == "57e6ee884fed000304520c9b82350be65f806f172c540b1f2614eefd3de20845")
check("G clean enumerator reproduces both candidate censuses",
      (clean.coarse.candidate_count, clean.fine.candidate_count) == (337, 609))
check("G clean enumerator reproduces both defects",
      clean.coarse.defect_order == clean.fine.defect_order == 2)
check("G public review verifies", review.verify_colored_p4_review(combined))
check("G all twenty public comparisons pass",
      len(combined.public.comparison_rows) == 20
      and all(value for _name, value in combined.public.comparison_rows))
check("G public digest is frozen",
      combined.public.digest == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
          == "4cad483d8666c87123a8ddbbbf548165c257dd5f33be72067cd31ab2a029be82")
check("G combined digest is frozen",
      combined.digest == review.EXPECTED_COMBINED_DIGEST
          == "e972a3714de178faedc44591a1c243ec4cd1f0db51f2c3c8cac5faa37bed32e8")
check("G independent full self-check succeeds", review.self_check())


section("H. Focused attacks")

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"H production rejects: {label}", result)
review_attacks = review.focused_attacks(clean)
for label, result in review_attacks:
    attack(f"H reviewer rejects: {label}", result)

bad_comparison = work._seal(replace(
    report.comparison, fine_to_coarse_map_constructed=True, digest="",
))
bad_report = work._seal(replace(
    report, comparison=bad_comparison, digest="",
))
attack("H gate cannot invent the Work149 tower by resealing",
       not work.verify_work148_colored_p4_report(
           bad_report, replay_sources=False, require_frozen_digest=False,
       ))


section("I. Report and release boundary")

text = (ROOT / "work-148.md").read_text()
check("I report names the connecting obstruction",
      "connecting obstruction" in text.lower())
check("I report distinguishes obstruction from lift",
      "not lifted" in text.lower() and "zero maps" in text)
check("I report retains tower as next question",
      "fine-to-coarse map yet" in text and "Work 149" in text)
check("I report retains global nonclaims",
      "no all-color or all-arity statement" in text
      and "no supplied higher comparison cell" in text)
check("I no theorem is formalized ahead of the tower",
      not (ROOT / "env-lean/EnvLean/ColoredP4Tower.lean").exists())


section("J. Gate")

check("J this is a distinct second bridge",
      report.comparison.both_connecting_classes_nonzero
      and report.comparison.both_connecting_classes_exhaust_kernel_torsion)
check("J two fixtures agree without being identified",
      report.comparison.common_neutral_target
      and report.comparison.common_connecting_order == 2
      and report.comparison.nonisomorphic_chain_ranks)
check("J tower and global ontology remain unclaimed",
      not report.comparison.fine_to_coarse_map_constructed
      and not report.comparison.global_colored_theorem_claimed)
check("J all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
