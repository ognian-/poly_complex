#!/usr/bin/env python3
"""Experiment 164: Work-149 colored-P4-tower release gate."""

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
    raise SystemExit("exp164 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP164_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP164_REEXEC"] = "1"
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

from apoly import colored_p4_tower as work  # noqa: E402
from apoly import colored_p4_tower_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/colored_p4_tower.py":
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
    "apoly/colored_p4_tower_review.py":
        "516879961f6e364c54cfe7851af6e84d5ef508553869134286d2d802d21d68bf",
    "env-lean/EnvLean/ColoredP4Tower.lean":
        "ac3424742b7ff005afb5cd6448c7e18c19ea0b89a609e8dbbbd3eda72974d797",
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


section("A. Frozen Work-149 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies", work.verify_work149_colored_p4_tower_report(report))
check("A identifier is exact",
      report.identifier == "Coh_poly/work149-colored-p4-tower/v1")
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
          == "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3")
check("A all proportional pins replay",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))


section("B. Fine-to-coarse signed map")

adapter = report.fine_to_coarse
check("B duplicate 01 maps to coarse 01", adapter.axis_map == (0, 1, 2, 3, 4, 5, 0))
check("B degree shapes are exact",
      tuple((row.source_rank, row.target_rank) for row in adapter.degree_maps)
      == ((15, 15), (70, 60), (84, 63), (24, 16)))
check("B degree ranks are exact",
      tuple(row.matrix_rank for row in adapter.degree_maps) == (15, 60, 63, 16))
check("B every source cell has one signed image", adapter.signed_basis_map)
check("B all three chain squares commute", adapter.chain_squares == (True, True, True))
check("B map is degreewise surjective", adapter.degreewise_surjective)
check("B map is not degreewise injective", not adapter.degreewise_injective)
check("B coefficient map is literal id_Z",
      (adapter.coefficient_source, adapter.coefficient_target, adapter.coefficient_map)
      == ("Z", "Z", "id_Z"))


section("C. Composition triangle")

check("C four composite equations hold",
      adapter.direct_composite_equalities == (True, True, True, True))
check("C all composite residuals vanish",
      adapter.direct_composite_residual_nonzeros == (0, 0, 0, 0))
check("C triangle is registered commuting", report.composition_triangle_commutes)
check("C positive-dimensional map is nonidentity",
      adapter.nonidentity_degrees == (1, 2, 3))
check("C no comparison cell is inferred",
      adapter.supplied_comparison_cell_count == report.supplied_higher_cell_count == 0)


section("D. Relative duplicate-lineage kernel")

extension = report.kernel_extension
fiber = extension.fine_to_coarse_fiber
check("D relative kernel ranks are exact", fiber.chain_ranks == (0, 10, 21, 8))
check("D relative boundary ranks are exact", fiber.boundary_ranks == (0, 9, 8))
check("D relative homology is free",
      fiber.homology == ((0, ()), (1, ()), (4, ()), (0, ())))
check("D relative kernel bases are saturated", all(row.saturated for row in fiber.degrees))
check("D fine-to-coarse chain cokernel vanishes",
      fiber.cokernel_chain_ranks == (0, 0, 0, 0))


section("E. Short exact extension of neutral kernels")

check("E restricted map shapes are exact",
      tuple((row.source_rank, row.target_rank)
            for row in extension.restricted_degree_maps)
      == ((0, 0), (39, 29), (51, 30), (8, 0)))
check("E restricted ranks are exact",
      tuple(row.matrix_rank for row in extension.restricted_degree_maps)
      == (0, 29, 30, 0))
check("E restricted map is degreewise onto",
      extension.restricted_degreewise_surjective)
check("E restricted chain squares commute",
      extension.restricted_chain_squares == (True, True, True))
check("E inclusion shapes are exact",
      tuple((row.source_rank, row.target_rank)
            for row in extension.fiber_to_fine_kernel_degrees)
      == ((0, 0), (10, 39), (21, 51), (8, 8)))
check("E inclusion ranks are exact",
      tuple(row.matrix_rank for row in extension.fiber_to_fine_kernel_degrees)
      == (0, 10, 21, 8))
check("E inclusion is degreewise injective", extension.inclusion_degreewise_injective)
check("E inclusion chain squares commute",
      extension.inclusion_chain_squares == (True, True, True))
check("E restriction kills inclusion", all(extension.restriction_kills_inclusion))
check("E exact ranks fill every restriction kernel", all(extension.exact_rank_checks))
check("E restricted chain cokernel vanishes",
      extension.cokernel_chain_ranks == (0, 0, 0, 0))
check("E full kernel extension is short exact", extension.short_exact)


section("F. Nontrivial connecting naturality")

naturality = report.connecting_naturality
check("F target generator is frozen", naturality.target_cycle == ((30, 1), (31, -1), (32, 1)))
check("F fine lift maps to coarse lift", naturality.fine_lift_maps_to_coarse_lift)
check("F fine boundary maps to coarse boundary",
      naturality.fine_boundary_maps_to_coarse_boundary)
check("F fine defect maps to coarse defect",
      naturality.fine_kernel_defect_maps_to_coarse_defect)
check("F neutral vertical map is identity", naturality.target_vertical_map == "id_on_neutral_P4")
check("F both connecting representatives have order two",
      naturality.fine_defect_order == naturality.coarse_defect_order == 2)
check("F restricted H1 map is onto of rank 29",
      naturality.restricted_h1_map_rank == 29
      and naturality.restricted_h1_surjective)
check("F torsion generator maps nontrivially",
      naturality.torsion_generator_maps_nontrivially)
check("F representative square commutes",
      naturality.connecting_square_commutes
      and naturality.representative_naturality_checked)
check("F naturality supplies no 2-cell", naturality.supplied_naturality_cell_count == 0)
check("F report registers a nontrivial square", report.nontrivial_commuting_square_present)


section("G. Failing and ill-typed controls")

unsigned = report.unsigned_control
wrong = report.wrong_axis_control
check("G unsigned residual census is exact",
      unsigned.residual_nonzeros_by_positive_degree == (0, 84, 32))
check("G unsigned degree-one square passes accidentally",
      unsigned.degree_one_accidentally_commutes)
check("G unsigned higher squares fail", unsigned.higher_degrees_fail)
check("G unsigned control is not a chain map", not unsigned.chain_map)
check("G wrong duplicate maps to 02", wrong.axis_map == (0, 1, 2, 3, 4, 5, 1))
check("G wrong map misses typed cells", wrong.missing_target_cells_by_degree == (0, 3, 9, 4))
check("G forced-zero residual census is exact",
      wrong.forced_zero_residual_nonzeros_by_positive_degree == (14, 34, 15))
check("G wrong map is ill-typed", wrong.ill_typed)
check("G forced-zero control is not a chain map", not wrong.chain_map_after_forced_zero)
check("G wrong map is not promoted", not wrong.promoted_as_arrow)


section("H. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean reconstruction verifies", review.verify_clean_room_review(clean))
check("H clean phase did not import production", not clean.production_imported)
check("H clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
          == "4d0034ea4b2542203ba68e176f68bcb32405115fa2ae3daa541ce2867293e587")
check("H clean map and composition residuals vanish",
      clean.signed_chain_square_residuals == (0, 0, 0)
      and clean.composite_residuals == (0, 0, 0, 0))
check("H clean kernel extension is exact",
      all(clean.restriction_kills_inclusion) and all(clean.exact_rank_checks))
check("H clean naturality is nontrivial",
      clean.lift_natural and clean.boundary_natural
      and clean.kernel_defect_natural and clean.connecting_order == 2)
check("H public review verifies", review.verify_colored_p4_tower_review(combined))
check("H all twenty public comparisons pass",
      len(combined.public.comparison_rows) == 20
      and all(value for _name, value in combined.public.comparison_rows))
check("H public digest is frozen",
      combined.public.digest == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
          == "f9c0f4dea28b525912f52e0f35997aaf04dc10f9458304b7b27faede32ea48b6")
check("H combined digest is frozen",
      combined.digest == review.EXPECTED_COMBINED_DIGEST
          == "68d1385789f82710fe7650e32d98a2248ae5417801c44cb485e5ec574e623983")
check("H independent full self-check succeeds", review.self_check())


section("I. Focused attacks")

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"I production rejects: {label}", result)
review_attacks = review.focused_attacks(clean)
for label, result in review_attacks:
    attack(f"I reviewer rejects: {label}", result)

bad_naturality = work._seal(replace(
    naturality, supplied_naturality_cell_count=1, digest="",
))
bad_report = work._seal(replace(
    report, connecting_naturality=bad_naturality,
    supplied_higher_cell_count=1, digest="",
))
attack("I gate cannot turn naturality equality into a 2-cell",
       not work.verify_work149_colored_p4_tower_report(
           bad_report, replay_sources=False, require_frozen_digest=False,
       ))


section("J. Formal changed cone")

formal_rows = (
    ("ColoredFactorizationFibers",
     ROOT / "env-lean/EnvLean/ColoredFactorizationFibers.lean"),
    ("TypedDefectLadder", ROOT / "env-lean/EnvLean/TypedDefectLadder.lean"),
    ("ColoredP4Tower", ROOT / "env-lean/EnvLean/ColoredP4Tower.lean"),
)
lean_source = formal_rows[-1][1].read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("J Lean source contains no proof escape", not escape.search(lean_source))
check("J formal surface contains all promoted theorem names",
      all(name in lean_source for name in report.formal_theorem_names))
check("J formal comments retain the no-higher-cell boundary",
      "does not manufacture a square cell" in lean_source
      and "No homology long exact sequence" in lean_source)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work149-lean-") as temporary:
    temporary_path = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    outputs = []
    logs = []
    for name, source in formal_rows:
        output = temporary_path / "EnvLean" / f"{name}.olean"
        output.parent.mkdir(parents=True, exist_ok=True)
        command = [
            str(loader), "--library-path", ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )), str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(output), str(source),
        ]
        compiled = subprocess.run(
            command, cwd=ROOT, env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        outputs.append(compiled.returncode == 0 and output.is_file())
        logs.append(compiled.stdout)
compile_log = "\n".join(logs)
check("J focused formal changed cone compiles", all(outputs), compile_log[-3000:])
check("J formal footprint has no custom proof axiom",
      "sorryAx" not in compile_log and "declaration uses 'sorry'" not in compile_log,
      compile_log[-1500:])


section("K. Report and release boundary")

text = (ROOT / "work-149.md").read_text()
check("K report records literal composition", "G_qA_q=F_q" in text)
check("K report records kernel short exactness", "degreewise short" in text)
check("K report records connecting naturality", "connecting representative maps literally" in text)
check("K report keeps equation and cell evidence distinct",
      "equation evidence, not a comparison" in text)
check("K report retains unsigned and wrong-axis controls",
      "Unsigned map" in text and "Wrong endpoint" in text)


section("L. Gate")

check("L required composition or obstruction gate is met positively",
      report.composition_triangle_commutes
      and report.nontrivial_commuting_square_present)
check("L naturality transports a nonzero class",
      naturality.connecting_square_commutes
      and naturality.torsion_generator_maps_nontrivially)
check("L higher cells and global category remain unclaimed",
      report.supplied_higher_cell_count == 0
      and not report.global_adapter_category_claimed)
check("L all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
