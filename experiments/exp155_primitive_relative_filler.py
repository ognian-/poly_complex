#!/usr/bin/env python3
"""Experiment 155: Work-140 primitive relative filler release gate."""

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
    raise SystemExit("exp155 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP155_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP155_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import operation_fold as core  # noqa: E402
from apoly import primitive_relative_filler as work  # noqa: E402
from apoly import primitive_relative_filler_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/primitive_relative_filler.py":
        "13cb25d0637db5b052fdb5102d41c9f975bd3a26148d8928cbd4da77c4a9b6ef",
    "apoly/primitive_relative_filler_review.py":
        "b9e17b48b536dfbbfb07e6f802650333f801a2973cc3bd8a11a5419fc49ccf14",
    "env-lean/EnvLean/PrimitiveRelativeFiller.lean":
        "2ba5ef9ebcde6a9d930f7e96bc30b49c744136889af3c172d3e395a1743304b8",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        suffix = f" -- {detail}" if detail != "" else ""
        print(f"  [FAIL] {label}{suffix}", flush=True)


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-140 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)

report = work.build_work140_primitive_relative_report()
reviewed = review.build_primitive_relative_filler_review()
check("A production report validates without source replay",
      work.verify_work140_primitive_relative_report(
          report, replay_sources=False,
      ))
check("A direct dependency pins replay",
      work.verify_work140_primitive_relative_report(
          report, replay_sources=True,
      ))
check("A production digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
      == "ccc43ff4ea4a544c55fa717c0152bcd486c942d751ef797bf1aa7791752038e1",
      report.digest)
check("A clean-room review digest is frozen",
      reviewed.digest == review.EXPECTED_REVIEW_DIGEST
      == "9004d3cc46abb6c9df1c987e867010f2f34064e2a8f227fdfbd465cfe451a9e2",
      reviewed.digest)
check("A five promotions and eight nonclaims stay scoped",
      len(report.promoted_claims) == 5
      and len(report.retained_nonclaims) == 8)


section("B. Generic pair calculation and Work 123")

work123 = report.work123
attachment = work123.attachment
check("B chain equations and ranks replay exactly",
      attachment.boundary_ranks == (8, 1, 0)
      and attachment.d2_d3_zero and attachment.d3_d4_zero)
check("B base and relative groups are both rank one",
      (attachment.base_h2_free_rank, attachment.base_h2_torsion) == (1, ())
      and (attachment.relative_h3_free_rank,
           attachment.relative_h3_torsion) == (1, ()))
check("B completion kills absolute H2 and H3",
      (attachment.completed_h2_free_rank,
       attachment.completed_h2_torsion) == (0, ())
      and (attachment.completed_h3_free_rank,
           attachment.completed_h3_torsion) == (0, ()))
check("B the two exactness equations are distinguished",
      attachment.exact_at_new_three_chains
      and attachment.fills_base_h2
      and attachment.relative_h3_free_rank == 1)
check("B primitive connector has positive orientation",
      attachment.connecting_coordinates == ((1,),)
      and attachment.connecting_smith == (1,)
      and attachment.connecting_is_integral_equivalence
      and work123.connecting_orientation_positive
      and work123.connecting_generator_image == work123.d3_generator)
check("B the signed shell is frozen",
      work123.d3_generator == (1, -1, 1, -1, 1, -1, 1, 1, -1)
      and work123.split_retraction_coordinate == 0
      and work123.split_retraction_value == 1)


section("C. Independently generated four-cube")

cube = report.cube4
cube_attachment = cube.attachment
check("C cubical inventory and ranks are exact",
      cube.cell_counts == (16, 32, 24, 8, 1)
      and cube.boundary_ranks == (15, 17, 7, 1)
      and cube.square_zero_checks == (True, True, True))
check("C relative and base groups both have rank seven",
      cube_attachment.base_h2_free_rank == 7
      and cube_attachment.relative_h3_free_rank == 7
      and cube_attachment.base_h2_torsion == ()
      and cube_attachment.relative_h3_torsion == ())
check("C the representative connecting lift is unimodular onto cycles",
      cube_attachment.connecting_rank == 7
      and cube_attachment.connecting_smith == (1,) * 7
      and len(cube.connecting_unit_minor_columns) == 7
      and cube.connecting_unit_minor_determinant == -1)
check("C the four-cell accounts for the lift kernel",
      cube_attachment.exact_at_new_three_chains
      and cube_attachment.fills_base_h2
      and cube_attachment.completed_h2_free_rank == 0
      and cube_attachment.completed_h3_free_rank == 0
      and cube_attachment.connecting_is_integral_equivalence)
check("C Q4 stays independent of the partition-forest fixture",
      cube.independently_generated
      and not cube.partition_forest_identification_claimed)


section("D. Integral and malformed controls")

controls = report.controls
check("D doubling preserves rational ranks but not primitivity",
      controls.doubled_rational_ranks_unchanged
      and controls.doubled.connecting_coordinates == ((2,),)
      and controls.doubled.completed_h2_torsion == (2,)
      and not controls.doubled.fills_base_h2
      and not controls.doubled.connecting_is_integral_equivalence)
check("D zero attachment leaves both absolute classes",
      controls.zero_attachment_creates_h3
      and controls.zero.completed_h2_free_rank == 1
      and controls.zero.completed_h3_free_rank == 1
      and not controls.zero.exact_at_new_three_chains
      and not controls.zero.fills_base_h2)
check("D sign mutation is rejected before relative semantics",
      controls.sign_mutation.rejected_before_relative_map
      and len(controls.sign_mutation.d2_d3_residual_entries) == 5)
check("D cell count alone implies no killing theorem",
      not controls.cell_count_alone_implies_killing)


section("E. Work-139 mapping-cone bridge")

cone = report.work139_cone
check("E comparison is a mapping cone rather than a literal pair",
      cone.mapping_cone_required_not_literal_pair
      and cone.connector_policy
          == "Cone(F)_3 uses (w,-z); connecting is minus the source projection")
check("E every frozen basis cycle closes in both cone components",
      cone.source_h2_basis_rank == cone.cone_cycle_count == 21
      and all(row.source_boundary_zero and row.cone_boundary_zero
              for row in cone.cycles))
check("E connector returns every positive native source cycle",
      all(row.connector_returns_positive_source_cycle for row in cone.cycles))
check("E support census retains the rank-two chain shadow",
      cone.path_fan_chain_image_rank == 2
      and cone.filler_support_histogram == ((0, 19), (6, 2)))
check("E degree-local evidence is not promoted globally or natively",
      not cone.full_mapping_cone_homology_claimed
      and not cone.formal_fillers_are_native_cells)


section("F. Independent reconstruction")

clean = reviewed.clean_room
comparison = reviewed.public_comparison
check("F clean phase excludes all named production implementations",
      clean.forbidden_modules_imported == ())
check("F clean calculation independently separates relative and absolute H3",
      clean.work123.attachment.relative_h3_free_rank == 1
      and clean.work123.attachment.completed_h3_free_rank == 0
      and clean.cube4.attachment.relative_h3_free_rank == 7
      and clean.cube4.attachment.completed_h3_free_rank == 0)
check("F clean controls and all cone equations replay",
      clean.controls.doubled_leaves_order_two_h2
      and clean.controls.zero_attachment_creates_h3
      and all(row.source_boundary_zero and row.cone_boundary_zero
              and row.connector_returns_positive_source_cycle
              for row in clean.work139_cone.cycles))
check("F public comparison is exact at every layer",
      comparison.production_verifier_passes
      and comparison.production_attacks_pass
      and comparison.generic_constructor_exact
      and comparison.work123_exact and comparison.cube4_exact
      and comparison.controls_exact
      and comparison.work139_cone_equations_exact
      and comparison.work139_public_digest_exact
      and comparison.lean_surface_complete
      and comparison.all_public_artifacts_match)
check("F reviewer validates with its release pin",
      review.verify_primitive_relative_filler_review(reviewed))


section("G. Adversarial mutations")

production_attacks = work.focused_attacks(report)
for label, rejected in production_attacks:
    attack(f"G production rejects: {label}", rejected)

review_attacks = review.focused_attack_check()
for label, rejected in review_attacks:
    attack(f"G reviewer rejects: {label}", rejected)

try:
    work.build_relative_attachment(
        "work140/attack/bad-shape", c1_rank=1, c2_rank=1,
        relative_c3_rank=1, relative_c4_rank=0,
        d2=((0,),), d3=((1, 0),), d4=((),),
    )
    bad_shape_rejected = False
except (TypeError, ValueError):
    bad_shape_rejected = True
attack("G malformed matrix shape is rejected", bad_shape_rejected)

forged = core._seal(replace(
    report, work139_cone=core._seal(replace(
        cone, full_mapping_cone_homology_claimed=True, digest="",
    )), digest="",
))
attack("G full cone homology cannot be forged",
       not work.verify_work140_primitive_relative_report(
           forged, replay_sources=False,
       ))


section("H. Focused formal compilation")

lean_relative = "env-lean/EnvLean/PrimitiveRelativeFiller.lean"
bounded_relative = "env-lean/EnvLean/BoundedGlobularThreeCell.lean"
lean_path = ROOT / lean_relative
bounded_path = ROOT / bounded_relative
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source contains no proof escape", not escape.search(lean_source))
check("H generic, Work123, and cone declarations are present",
      all(name in lean_source for name in (
          "connecting_mk", "connectingEquiv", "work123_exactAtThree",
          "work123_fillsBaseH2", "work123_connecting_generator",
          "work123ConnectingEquiv", "mappingCone_filler_cycle",
      )))
axiom_targets = re.findall(
    r"^#print axioms\s+([A-Za-z0-9_.]+)", lean_source, re.MULTILINE,
)
check("H five axiom queries are retained", len(axiom_targets) == 5,
      axiom_targets)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work140-lean-") as temporary:
    temporary_root = Path(temporary)
    local_module_root = temporary_root / "lib/lean"
    local_namespace = local_module_root / "EnvLean"
    local_namespace.mkdir(parents=True)
    bounded_output = local_namespace / "BoundedGlobularThreeCell.olean"
    target_output = local_namespace / "PrimitiveRelativeFiller.olean"
    for existing in (ROOT / "env-lean/.lake/build/lib/lean/EnvLean").glob(
        "*.olean"
    ):
        if existing.name not in {
            bounded_output.name, target_output.name,
        }:
            (local_namespace / existing.name).symlink_to(existing)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            local_module_root,
            ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    prefix = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true",
    ]
    bounded_compile = subprocess.run(
        prefix + ["-o", str(bounded_output), str(bounded_path)],
        cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    target_compile = subprocess.run(
        prefix + ["-o", str(target_output), str(lean_path)],
        cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    ) if bounded_compile.returncode == 0 else None
    compile_succeeded = (
        bounded_compile.returncode == 0 and bounded_output.is_file()
        and target_compile is not None and target_compile.returncode == 0
        and target_output.is_file()
    )

compiled_output = (
    bounded_compile.stdout
    + (target_compile.stdout if target_compile is not None else "")
)
check("H dependency and focused Lean compilation succeed",
      compile_succeeded, compiled_output[-2500:])
check("H formal footprint has no custom proof axiom",
      "sorryAx" not in compiled_output
      and "declaration uses 'sorry'" not in compiled_output,
      compiled_output[-1500:])


section("I. Gate")

check("I exact negative outcomes remain discoveries",
      controls.doubled.completed_h2_torsion == (2,)
      and controls.zero.completed_h3_free_rank == 1
      and controls.sign_mutation.rejected_before_relative_map)
check("I ontology remains open at every comparison boundary",
      any("not an inclusion" in item for item in report.retained_nonclaims)
      and any("No full Work139 mapping-cone" in item
              for item in report.retained_nonclaims)
      and any("not identified" in item for item in report.retained_nonclaims)
      and any("No unrestricted" in item
              for item in report.retained_nonclaims))
check("I all named adversarial attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 2,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
