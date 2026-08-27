#!/usr/bin/env python3
"""Experiment 173: Work-158 dependent-fiber/core release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp173 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {relative}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


work = load_module("work158_gate_production", "apoly/dependent_fiber_cores.py")
review = load_module("work158_gate_review", "apoly/dependent_fiber_cores_review.py")

EXPECTED_HASHES = {
    "apoly/dependent_fiber_cores.py":
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
    "apoly/dependent_fiber_cores_review.py":
        "330ac56de5d4c8cc73d4b2ec8059a3b721bcd0527f5d0d76f8c4430704ef9687",
    "env-lean/EnvLean/DependentFiberCores.lean":
        "8993a18c8c1222ddf4c7bce936b9279c8301a646324c49b44827ba2187721812",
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


section("A. Frozen Work-158 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work158_dependent_fiber_cores_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work158-dependent-fiber-cores/v1")
check("A digest is frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48")
check("A two sectors are literal", report.distinct_sector_count == 2)
check("A dependent-fiber theorem is promoted", report.dependent_fiber_theorem_promoted)
check("A section/core theorem is promoted", report.section_core_theorem_promoted)
check("A no canonical section is claimed", not report.canonical_section_claimed)
check("A no product split is claimed", not report.product_split_claimed)


section("B. Frozen source reconstructions")

check("B four source cuts are pinned", len(report.source_pins) == 4)
check("B source works are 150,153,155,157",
      tuple(row.work for row in report.source_pins) == (150, 153, 155, 157))
check("B all source hashes match", all(
      file_sha(row.path) == row.sha256 for row in report.source_pins))
check("B root has eighteen explicit points", len(work.ROOT_POINTS) == 18)
check("B root identifiers are unique", len({row.identifier for row in work.ROOT_POINTS}) == 18)
check("B path has eight explicit points", len(work.PATH_POINTS) == 8)
check("B path identifiers are unique", len({row.identifier for row in work.PATH_POINTS}) == 8)
check("B every root target has three retained coordinates", all(
      len(row.target) == 3 for row in work.ROOT_POINTS))
check("B every path target is its sink", all(
      row.target == (row.coordinates[-1],) for row in work.PATH_POINTS))


section("C. Canonical dependent-fiber checks")

for name, census in (("root", report.root), ("path", report.path)):
    check(f"C {name} dependent sum has source cardinality",
          census.dependent_sum_count == census.source_count)
    check(f"C {name} forward-inverse checks cover source",
          census.dependent_sum_forward_inverse_checks == census.source_count)
    check(f"C {name} inverse-forward checks cover dependent sum",
          census.dependent_sum_inverse_forward_checks == census.dependent_sum_count)
    check(f"C {name} dependent equivalence has no failure",
          census.dependent_sum_failures == 0)
    check(f"C {name} fiber profile accounts for source", sum(
          size * count for size, count in census.fiber_profile) == census.source_count)
    check(f"C {name} fiber profile accounts for interface", sum(
          count for _size, count in census.fiber_profile) == census.target_count)
    check(f"C {name} formula equals enumeration",
          census.section_count_formula == census.section_count_enumerated)
    check(f"C {name} every section is a right inverse",
          census.every_section_is_right_inverse)
    check(f"C {name} every core is faithful",
          census.every_core_restricts_bijectively)
    check(f"C {name} sections and cores correspond",
          census.sections_and_cores_bijective
          and census.section_count_enumerated == census.faithful_core_count)


section("D. Complete root section census")

root = report.root
check("D root source/interface is 18/14",
      (root.source_count, root.target_count) == (18, 14))
check("D root profile is exact", root.fiber_profile == ((1, 10), (2, 4)))
check("D root has sixteen sections", root.section_count_enumerated == 16)
check("D root has sixteen cores", root.faithful_core_count == 16)
check("D every root core has fourteen points", root.core_size == 14
      and all(len(row.core) == 14 for row in root.sections))
check("D root section choices are distinct", len({row.choices for row in root.sections}) == 16)
check("D root core choices are distinct", len({row.core for row in root.sections}) == 16)
check("D root fiber group has order sixteen", root.fiber_automorphism_group_order == 16)
check("D root action checks are 256", root.group_action_checks == 256)
check("D root action has no failure", root.group_action_failures == 0)
check("D root action has one orbit", root.section_orbit_count == 1
      and root.action_transitive)
check("D no root section is globally fixed", root.globally_fixed_section_count == 0)
check("D root section is noncanonical under full symmetry",
      not root.canonical_section_under_full_fiber_symmetry)


section("E. Complete path section census")

path = report.path
check("E path source/interface is 8/4",
      (path.source_count, path.target_count) == (8, 4))
check("E path profile is exact", path.fiber_profile == ((1, 2), (2, 1), (4, 1)))
check("E path has eight sections", path.section_count_enumerated == 8)
check("E path has eight cores", path.faithful_core_count == 8)
check("E every path core has four points", path.core_size == 4
      and all(len(row.core) == 4 for row in path.sections))
check("E path section choices are distinct", len({row.choices for row in path.sections}) == 8)
check("E path core choices are distinct", len({row.core for row in path.sections}) == 8)
check("E path fiber group has order 48", path.fiber_automorphism_group_order == 48)
check("E path action checks are 384", path.group_action_checks == 384)
check("E path action has no failure", path.group_action_failures == 0)
check("E path action has one orbit", path.section_orbit_count == 1
      and path.action_transitive)
check("E no path section is globally fixed", path.globally_fixed_section_count == 0)
check("E path section is noncanonical under full symmetry",
      not path.canonical_section_under_full_fiber_symmetry)


section("F. Arrangement descent")

check("F nine relations are tested", report.total_relations == 9)
check("F four relations descend", report.total_factoring_relations == 4)
check("F five relations fail descent", report.total_nonfactoring_relations == 5)
check("F every relation has complete lift checks", all(
      row.lift_comparison_count == census.source_count ** 2
      for census in (root, path) for row in census.relations))
check("F every descending relation has zero disagreement", all(
      row.lift_disagreement_count == 0 and row.counterexample is None
      for census in (root, path) for row in census.relations
      if row.factors_through_interface))
check("F every failed relation has a witness", all(
      row.lift_disagreement_count > 0 and row.counterexample is not None
      for census in (root, path) for row in census.relations
      if not row.factors_through_interface))
root_relations = {row.name: row for row in root.relations}
path_relations = {row.name: row for row in path.relations}
check("F base sample descends", root_relations["same base sample"].factors_through_interface)
check("F amplitude descends", root_relations["same root amplitude"].factors_through_interface)
check("F erased equality descends", root_relations["equal erased record"].factors_through_interface)
check("F named patch does not descend", not root_relations["same named patch"].factors_through_interface)
check("F chart-local deck relation does not descend",
      not root_relations["deck partners in one chart"].factors_through_interface)
check("F sink equality descends", path_relations["same terminal vertex"].factors_through_interface)
check("F initial vertex does not descend", not path_relations["same initial vertex"].factors_through_interface)
check("F overlap does not descend", not path_relations["vertex overlap"].factors_through_interface)
check("F support comparability does not descend",
      not path_relations["comparable vertex support"].factors_through_interface)


section("G. Aggregate and nonclaim boundary")

check("G total source/interface is 26/18",
      (report.total_source_points, report.total_interface_points) == (26, 18))
check("G total sections/cores is 24/24",
      (report.total_sections, report.total_faithful_cores) == (24, 24))
check("G action checks total 640", report.total_group_action_checks == 640)
check("G theorem has three hypotheses", len(report.theorem_hypotheses) == 3)
check("G theorem has five conclusions", len(report.theorem_conclusions) == 5)
check("G no global ontology is claimed", not report.global_defect_ontology_claimed)
check("G seven nonclaims are retained", len(report.nonclaims) == 7)
check("G chart and path loss are explicit", any("chart" in row for row in report.nonclaims)
      and any("sink" in row for row in report.nonclaims))


section("H. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean review verifies", review.verify_clean_room_review(clean))
check("H clean phase did not import production", not clean.production_imported)
check("H clean digest is frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("H combined review verifies", review.verify_work158_independent_review(combined))
check("H twenty-five comparisons agree", len(combined.public.comparison_rows) == 25
      and all(value for _label, value in combined.public.comparison_rows))
check("H ten production attacks replay", len(combined.public.production_attacks) == 10
      and all(value for _label, value in combined.public.production_attacks))
check("H public digest is frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("H combined digest is frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("I. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/DependentFiberCores.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source has no proof escape", not escape.search(lean_source))
check("I all formal anchors are present", all(
      name.rsplit(".", 1)[-1] in lean_source for name in report.formal_declarations))
check("I section-range inverse theorem is present",
      "faithfulCore_section_range" in lean_source)
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work158-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/DependentFiberCores.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(lean_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              check=False)
    check("I Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("J. Focused mutation rejection")

for label, rejected in work.focused_attacks(report):
    attack(f"J production rejects {label}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"J review rejects {label}", rejected)
attack("J gate rejects corrupted seal", not work.verify_work158_dependent_fiber_cores_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("K. Report surface and release summary")

surface = (ROOT / "work-158.md").read_text()
check("K report states generic theorem", "## 2. Generic theorem" in surface)
check("K report states root census", "## 3. Root chart-label erasure" in surface)
check("K report states path census", "## 4. Path-to-sink summary" in surface)
check("K report states relation criterion", "## 5. Relation descent criterion" in surface)
check("K report retains nonclaims", "## 9. Retained nonclaims" in surface)
check("K all attacks were rejected", ATTACK_PASS == 19, ATTACK_PASS)
check("K no check failed before summary", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
