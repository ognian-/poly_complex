#!/usr/bin/env python3
"""Experiment 154: Work-139 native/declared/Čech separation gate."""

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
    raise SystemExit("exp154 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP154_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP154_REEXEC"] = "1"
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

from apoly import native_declared_cech as work  # noqa: E402
from apoly import native_declared_cech_review as review  # noqa: E402
from apoly import operation_fold as core  # noqa: E402
from apoly import semantic_cech as cech  # noqa: E402


EXPECTED_HASHES = {
    "apoly/semantic_cech.py": "9ff9063e6a9a1485abba4633d984d55f4c48134b32ac4c60fd988ca902eaae23",
    "apoly/native_declared_cech.py": "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb",
    "apoly/native_declared_cech_review.py": "c193bceeefa9c8544c6842b51ad6944f1d85f3bc9677165956d2e9b2368800b3",
    "env-lean/EnvLean/NativeCechSeparation.lean": "b96d0878f13a55bb4880b879dc9cf502e29ecd4d87f995e4ca790d3fd3edaec8",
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


section("A. Frozen Work-139 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", bool(expected) and actual == expected, actual)

report = work.build_work139_native_cech_report()
check("A production report validates without source replay",
      work.verify_work139_native_cech_report(report, replay_sources=False))
check("A direct dependency pins replay",
      work.verify_work139_native_cech_report(report, replay_sources=True))
check("A production report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
      == "c7c5cb141cd0680b2a9b2c9f31bdba4bfe31e4a38fc3793997678a3a08a3c015",
      report.digest)
check("A five promotions and seven nonclaims remain scoped",
      len(report.promoted_claims) == 5 and len(report.retained_nonclaims) == 7)


section("B. Three different mathematical layers")

native = report.native
declared = report.declared
semantic = report.semantic
check("B native Work44 cellular inventory is exact",
      native.chain_ranks == (50, 111, 83)
      and native.boundary_ranks == (49, 62)
      and native.homology == ((1, ()), (0, ()), (21, ()))
      and native.all_cell_boundaries_distinct
      and native.native_three_cell_count == 0)
check("B every native occurrence and path-pair relation remains literal",
      len(native.vertex_labels) == 50 and len(native.edges) == 111
      and len(native.cells) == 83 and len(declared.declared_relations) == 83
      and all((row.identifier, row.source, row.target,
               row.left_path, row.right_path)
              == declared.declared_relations[row.identifier]
              for row in native.cells))
check("B middle source is the free groupoid, not forward paths",
      declared.source_category == "free-groupoid-on-directed-native-generators"
      and declared.groupoid_completion_required
      and not declared.formal_inverse_letters_are_native_rewrites
      and declared.directed_path_reachable_pair_count == 273)
check("B endpoint equality creates no primitive relation",
      not declared.endpoint_equality_adds_primitive_relations
      and report.native_to_declared.relation_or_inverse_check_count == 83)
check("B categorical quotient is not mislabeled a cellular chain map",
      not report.native_to_declared.cellular_chain_map_claimed
      and not report.declared_to_cech.cellular_chain_map_claimed)


section("C. Bounded declared completeness and Čech nerve")

check("C two independent presentations collapse exactly",
      declared.spanning_tree_edge_counts == (49, 49)
      and declared.presentation_generator_counts == (62, 62)
      and declared.presentation_relator_counts == (83, 83)
      and declared.simplified_generator_counts == (0, 0)
      and declared.simplified_relator_counts == (0, 0)
      and declared.abelian_invariants == ((), ()))
check("C relator census is exact",
      declared.relator_length_census == ((1, 27), (2, 31), (3, 24), (4, 1)))
check("C deterministic sections make the quotient thin",
      declared.connected and declared.normal_vertex == 49
      and len(declared.normal_sections) == 50
      and declared.maximum_normal_section_length == 3
      and declared.naturality_word_counts == (111, 111)
      and declared.naturality_words_all_trivial == (True, True)
      and declared.thinness_inferred_from_connected_trivial_pi1)
check("C declared quotient and semantic kernel pair each have 2500 homs",
      declared.object_count == semantic.point_count == 50
      and declared.hom_class_count == semantic.kernel_pair_arrow_count == 2500
      and report.declared_to_cech.is_isomorphism
      and report.declared_to_cech.reverse_map_present)
check("C normalized Čech ranks and boundaries are symbolic",
      semantic.normalized_chain_ranks == (50, 2450, 120050, 5882450)
      and semantic.boundary_ranks == (49, 2401, 117649)
      and semantic.homology == ((1, ()), (0, ()), (0, ()), (0, ())))
check("C degree three is load-bearing",
      semantic.two_skeleton_h2_free_rank == 117649
      and semantic.degree_three_is_required_to_kill_two_skeleton_h2)


section("D. Literal sparse path-fan chain map")

fan = report.path_fan_map
check("D full shapes, ranks, and nonzeros are frozen",
      fan.matrix_shapes == ((50, 50), (2450, 111), (120050, 83))
      and fan.matrix_ranks == (50, 81, 34)
      and fan.matrix_nonzeros == (50, 111, 91))
check("D all edge and cell equations replay",
      len(fan.edge_images) == fan.chain_map_edge_checks == 111
      and len(fan.cell_images) == fan.chain_map_cell_checks == 83
      and fan.chain_map_checks_pass)
check("D sparse support census is exact",
      fan.used_two_simplex_count == 59
      and fan.cell_support_histogram == ((0, 33), (1, 9), (2, 41)))
check("D basis policy separates invariant ranks from basis census",
      fan.native_h2_basis_rank == 21
      and "Sage integral right-kernel basis" in fan.native_h2_basis_policy
      and fan.h2_chain_image_rank == 2
      and fan.h2_chain_kernel_rank == 19
      and fan.h2_chain_image_smith == (1, 1)
      and (fan.h2_zero_image_count, fan.h2_nonzero_image_count) == (19, 2))
check("D all 21 target cycles have formal three-chain fillers",
      len(fan.h2_images) == 21
      and all(row.target_cycle_closed and row.formal_filler_boundary_replays
              for row in fan.h2_images)
      and fan.induced_h2_map_is_zero
      and not fan.filler_policy_is_native)
check("D exactly two frozen-basis images are nonzero six-term shadows",
      tuple(len(row.target_cycle_entries) for row in fan.h2_images
            if row.target_cycle_entries) == (6, 6)
      and tuple(len(row.formal_filler_entries) for row in fan.h2_images
                if row.target_cycle_entries) == (6, 6))


section("E. Shadows and non-reflection controls")

all_shadow = report.endpoint_all_cells_shadow
dedup_shadow = report.endpoint_boundary_dedup_shadow
check("E endpoint-all-cells shadow is distinct",
      all_shadow.chain_ranks == (50, 81, 83)
      and all_shadow.boundary_ranks == (49, 32)
      and all_shadow.homology == ((1, ()), (0, ()), (51, ()))
      and all_shadow.zero_cell_columns == 33
      and not all_shadow.is_work120_quotient)
check("E signed-boundary-dedup shadow is distinct",
      dedup_shadow.chain_ranks == (50, 81, 36)
      and dedup_shadow.boundary_ranks == (49, 32)
      and dedup_shadow.homology == ((1, ()), (0, ()), (4, ()))
      and not dedup_shadow.is_work120_quotient)
horn = report.formal_inverse_horn
check("E formal inverse horn has no native inverse or filler",
      horn.simplex == (49, 0, 49) and horn.missing_face_index == 1
      and horn.root_native_outdegree == 0
      and not horn.native_rewrite_inverse_present
      and horn.formal_groupoid_inverse_present and horn.formal_filler_present
      and not horn.native_filler_present)
missing = report.missing_native_filler
check("E three native edges do not manufacture the missing 2-cell",
      missing.simplex == (11, 20, 10)
      and (missing.first_edge, missing.second_edge, missing.direct_edge)
          == (27, 46, 29)
      and missing.missing_signed_boundary == (28, 47, -30)
      and missing.all_three_native_edges_present
      and missing.same_boundary_native_filler_count == 0
      and missing.formal_cech_filler_present)
check("E endpoint projection loses concrete lineage",
      missing.comparison_native_cells == (23, 24)
      and missing.comparison_boundaries_distinct
      and missing.comparison_endpoint_images_equal)
deleted = report.deleted_cell_control
check("E deleting one declaration exposes H1 despite semantic equality",
      (deleted.deleted_cell, deleted.remaining_cell_count,
       deleted.boundary_rank, deleted.h1_free_rank, deleted.h2_free_rank)
          == (6, 82, 61, 1, 21)
      and deleted.semantic_cech_h1_free_rank == 0
      and not deleted.semantic_equality_restores_missing_declaration)


section("F. Independent clean-room reconstruction")

reviewed = review.build_native_declared_cech_review()
clean = reviewed.clean_room
comparison = reviewed.public_comparison
check("F independent reviewer validates",
      review.verify_native_declared_cech_review(reviewed))
check("F exact reviewer digest is frozen",
      reviewed.digest == review.EXPECTED_REVIEW_DIGEST
      == "7e33eb9e5c0d4ebee3344d383253fade2726b46c93d4805453b8236512c957ce",
      reviewed.digest)
check("F clean-room phase imports no forbidden production module",
      clean.forbidden_modules_imported == ())
check("F all public artifacts match independently",
      comparison.all_public_artifacts_match
      and comparison.production_report_digest == report.digest
      and comparison.native_inventory_exact
      and comparison.native_integer_data_exact
      and comparison.declared_relations_exact
      and comparison.declared_quotient_evidence_exact
      and comparison.semantic_layer_exact
      and comparison.typed_layer_maps_exact)
check("F map, filler, shadow, and control comparisons are exact",
      comparison.path_fan_equations_exact
      and comparison.path_fan_census_exact
      and comparison.h2_basis_and_image_exact
      and comparison.h2_formal_fillers_exact
      and comparison.endpoint_shadows_exact
      and comparison.horn_and_deletion_controls_exact)
review_attacks = review.focused_attack_check()
check("F eight reviewer mutations reject",
      len(review_attacks) == 8
      and all(passed for _label, passed in review_attacks))


section("G. Fail-closed public boundaries")

production_attacks = work.focused_attacks(report)
for label, passed in production_attacks:
    attack(f"G production: {label}", passed)
for label, passed in review_attacks:
    attack(f"G reviewer: {label}", passed)

valid_chain = cech.sparse_chain(1, 4, (((0, 1), 1),))
forged_chain = replace(valid_chain, digest="0" * 64)
attack("G forged sparse chain rejected",
       not cech.sparse_cech_chain_valid(forged_chain))

try:
    cech.chain_boundary(forged_chain)
    forged_transform_rejected = False
except (TypeError, ValueError):
    forged_transform_rejected = True
attack("G public boundary rejects forged input", forged_transform_rejected)

try:
    cech.semantic_cech_certificate(1, 4, 2, 0)
    semantic_type_rejected = False
except (TypeError, ValueError):
    semantic_type_rejected = True
attack("G semantic identifier/value lookalikes rejected", semantic_type_rejected)

bad_report = core._seal(replace(
    report, endpoint_all_cells_shadow=core._seal(replace(
        all_shadow, is_work120_quotient=True, digest="",
    )), digest="",
))
attack("G endpoint shadow cannot impersonate quotient",
       not work.verify_work139_native_cech_report(
           bad_report, replay_sources=False,
       ))


section("H. Formal generic separation")

lean_path = ROOT / "env-lean/EnvLean/NativeCechSeparation.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source contains no proof escape", not escape.search(lean_source))
check("H exact generic theorem families are named",
      all(name in lean_source for name in (
          "pathQuotientToSemanticKernel_spec",
          "quotient_maps_equal_of_generatedParallelComplete",
          "cechBoundary_squared",
          "cech_cycle_has_formal_filler",
          "formalTwoHorn_without_nativeCell",
      )))
axiom_targets = re.findall(
    r"^#print axioms ([A-Za-z0-9_.]+)$", lean_source, re.MULTILINE,
)
check("H three axiom queries are retained", len(axiom_targets) == 3,
      axiom_targets)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work139-lean-") as temporary:
    output = Path(temporary) / "NativeCechSeparation.olean"
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    compiled_output_present = output.is_file()
check("H focused Lean compilation succeeds",
      compiled.returncode == 0 and compiled_output_present, compiled.stdout[-2000:])
check("H formal footprint has no custom proof axiom",
      "sorryAx" not in compiled.stdout
      and "declaration uses 'sorry'" not in compiled.stdout,
      compiled.stdout[-1500:])


section("I. Gate")

check("I exact negative outcomes remain discoveries",
      native.homology[2] == (21, ())
      and not horn.native_filler_present
      and missing.same_boundary_native_filler_count == 0
      and deleted.h1_free_rank == 1)
check("I ontology remains open beyond bounded evidence",
      any("unrestricted" in item for item in report.retained_nonclaims)
      and any("not canonical" in item for item in report.retained_nonclaims)
      and any("Neither endpoint shadow" in item
              for item in report.retained_nonclaims))
check("I all adversarial attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 4,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
