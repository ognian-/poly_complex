#!/usr/bin/env python3
"""Experiment 177: Work-162 fiber-transport square release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 1:
    raise SystemExit("exp177 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import fiber_transport_squares as work
from apoly import fiber_transport_squares_review as review


EXPECTED_HASHES = {
    "apoly/fiber_transport_squares.py":
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
    "apoly/fiber_transport_squares_review.py":
        "a84e96e45e12dc7629a2b833781eb40733950a34e949682fb2cfadca55746798",
    "env-lean/EnvLean/FiberTransportSquares.lean":
        "7ad4c83ba1caa0a6ceabdf1747ce263f9bd0469d2c968d3247e186f3f4c7f486",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title):
    print(f"\n{title}\n{'-' * len(title)}")


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += int(condition is True)


def file_sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


section("A. Frozen Work-162 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work162_fiber_transport_squares_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work162-fiber-transport-squares/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215")
check("A six squares", report.square_count == 6)
check("A all six commute", report.commuting_square_count == 6)
check("A five Cartesian", report.cartesian_square_count == 5)
check("A one non-Cartesian", report.noncartesian_square_count == 1)
check("A no comparison cells", report.supplied_comparison_cell_count == 0)


section("B. Five finite Cartesian squares")
finite = (
    ("factor", report.factor_square, (81, 27, 27, 3)),
    ("work2", report.work2_coefficient_square, (16, 2, 2, 8)),
    ("current", report.current_coefficient_square, (8, 2, 2, 4)),
    ("root upper", report.root_upper_square, (2, 1, 1, 2)),
    ("root lower", report.root_lower_square, (2, 1, 1, 2)),
)
for name, square, expected in finite:
    source, bases, fiber_count, fiber_size = expected
    check(f"B {name} source/target size", square.source_count == square.target_count == source)
    check(f"B {name} base size", square.source_base_count == square.target_base_count == bases)
    check(f"B {name} all commutation checks", square.commutation_checks == source)
    check(f"B {name} no commutation failure", square.commutation_failures == 0)
    check(f"B {name} square commutes", square.square_commutes)
    check(f"B {name} top bijective", square.top_map_bijective
          and square.top_map_image_size == source)
    check(f"B {name} fiber map count", square.fiber_map_count == fiber_count)
    check(f"B {name} fibers sized", all(row.source_fiber_size
          == row.target_fiber_size == fiber_size for row in square.fiber_maps))
    check(f"B {name} fiber maps full", all(row.image_size == fiber_size
                                            for row in square.fiber_maps))
    check(f"B {name} every fiber map bijective", square.every_fiber_map_bijective
          and all(row.bijective for row in square.fiber_maps))
    check(f"B {name} Cartesian over identity", square.cartesian_over_identity)
    check(f"B {name} defect checks", square.defect_transport_checks == source)
    check(f"B {name} no defect failure", square.defect_transport_failures == 0)
    check(f"B {name} no supplied cell", not square.supplied_comparison_cell)


section("C. Typed defect laws")
check("C factor translates delta", report.factor_square.defect_transport_formula
      == "delta |-> delta+1")
check("C Work2 shear formula", "k+b*t" in report.work2_coefficient_square.defect_transport_formula)
check("C current shear formula", "k+b*t" in report.current_coefficient_square.defect_transport_formula)
check("C upper root identity", report.root_upper_square.defect_transport_formula
      == "sheet s |-> s+0")
check("C lower root deck", report.root_lower_square.defect_transport_formula
      == "sheet s |-> s+1")
check("C five fiberwise bijection squares", report.fiberwise_bijection_square_count == 5)
check("C defect types not identified", not report.defect_types_identified)


section("D. P4 commuting non-Cartesian square")
p4 = report.p4_square
check("D ambient shapes", tuple((row.fine_rank, row.coarse_rank, row.neutral_rank)
      for row in p4.degrees) == ((15, 15, 15), (70, 60, 31),
                                 (84, 63, 33), (24, 16, 16)))
check("D kernel shapes", tuple((row.fine_kernel_rank, row.coarse_kernel_rank,
      row.induced_kernel_map_rank, row.induced_kernel_rank) for row in p4.degrees)
      == ((0, 0, 0, 0), (39, 29, 29, 10),
          (51, 30, 30, 21), (8, 0, 0, 8)))
check("D induced maps all surjective", all(row.induced_kernel_surjective
                                            for row in p4.degrees))
check("D injectivity only degree zero", tuple(row.induced_kernel_injective
      for row in p4.degrees) == (True, False, False, False))
check("D fiberwise surjectivity all degrees", all(row.fiberwise_surjective
                                                   for row in p4.degrees))
check("D degreewise Cartesian exact", p4.degreewise_cartesian
      == (True, False, False, False))
check("D chain squares commute", all(p4.chain_square_checks))
check("D composition triangle commutes", all(p4.composition_triangle_checks))
check("D square commutes", p4.square_commutes)
check("D induced kernel map is chain map", p4.induced_kernel_chain_map)
check("D induced kernel map onto", p4.induced_kernel_degreewise_surjective)
check("D induced kernel map not injective", not p4.induced_kernel_degreewise_injective)
check("D relative kernel exact", p4.relative_kernel_ranks == (0, 10, 21, 8))
check("D not Cartesian", not p4.cartesian_chain_square)
check("D commuting but non-Cartesian", p4.commuting_but_noncartesian)
check("D no P4 cell", not p4.supplied_comparison_cell)


section("E. Composition laws")
composition = report.composition
check("E factor 729 checks", (composition.factor_group_law_checks,
      composition.factor_group_law_failures) == (729, 0))
check("E Work2 1024 checks", (composition.work2_shear_group_law_checks,
      composition.work2_shear_group_law_failures) == (1024, 0))
check("E current 128 checks", (composition.current_shear_group_law_checks,
      composition.current_shear_group_law_failures) == (128, 0))
check("E root cycle checks", (composition.root_cycle_transport_checks,
      composition.root_cycle_transport_failures) == (2, 0))
check("E one root cycle is deck", composition.root_one_cycle_is_deck)
check("E two root cycles close", composition.root_two_cycles_close)
check("E P4 boundary transport", (composition.p4_kernel_boundary_checks,
      composition.p4_kernel_boundary_failures) == (3, 0))
check("E all neighboring compositions checked",
      composition.all_neighboring_transport_compositions_checked)


section("F. Promotion boundary")
check("F commutation not promoted to Cartesian",
      not report.commuting_implies_cartesian_claimed)
check("F no global fibration ontology", not report.global_fibration_ontology_claimed)
check("F five promoted claims", len(report.promoted_claims) == 5)
check("F five nonclaims", len(report.retained_nonclaims) == 5)
check("F five formal anchors", len(report.formal_declarations) == 5)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G no production import", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work162_independent_review(combined))
check("G 25 public comparisons", len(combined.public.rows) == 25
      and all(value for _label, value in combined.public.rows))
check("G 9 production attacks", len(combined.public.production_attacks) == 9
      and all(combined.public.production_attacks))
check("G public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/FiberTransportSquares.lean"
source = lean_path.read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("H no proof escape", not escape.search(source))
check("H all anchors present", all(name.rsplit(".", 1)[-1] in source
                                     for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work162-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/FiberTransportSquares.olean"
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
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("H Lean compiles", compiled.returncode == 0 and output.is_file(), compiled.stdout)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work162_fiber_transport_squares_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("J. Surface and summary")
surface = (ROOT / "work-162.md").read_text()
check("J finite squares present", "## 2. Five Cartesian finite squares" in surface)
check("J P4 control present", "## 3. The commuting non-Cartesian P4 square" in surface)
check("J composition present", "## 4. Transport composition" in surface)
check("J nonclaims retained", "## 8. Retained nonclaims" in surface)
check("J 16 attacks rejected", ATTACK_PASS == 16, ATTACK_PASS)
check("J no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
