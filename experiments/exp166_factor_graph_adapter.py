#!/usr/bin/env python3
"""Experiment 166: Work-151 factor-graph-adapter release gate."""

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
    raise SystemExit("exp166 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP166_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP166_REEXEC"] = "1"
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

from apoly import factor_graph_adapter as work  # noqa: E402
from apoly import factor_graph_adapter_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/factor_graph_adapter.py":
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
    "apoly/factor_graph_adapter_review.py":
        "90eb81d02decc3350d5ab525a79585520190c589d03adb6ff2c60d3b250addff",
    "env-lean/EnvLean/FactorGraphAdapter.lean":
        "077c17a32b11dc63662680b97b72f68dbec6ec0c4eb6965d780d4ee029ca98ba",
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


section("A. Frozen Work-151 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work151_factor_graph_adapter_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work151-factor-graph-adapter/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83")
check("A proportional pins replay",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))
check("A field is exact", report.field == "F3")
check("A three local relations are declared", len(report.factor_relations) == 3)


section("B. Frozen Work-144 fixture")

from apoly import colored_factorization_fibers as w144  # noqa: E402

previous = w144.build_work144_colored_factorization_report()
fixture = previous.distributivity
check("B Work144 report digest is pinned", previous.digest
      == "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505")
check("B fixture digest is literal", report.work144_fixture_digest == fixture.digest)
check("B four circuit values agree", fixture.all_values_equal)
check("B factored presentation is distinct", fixture.factored_presentation_distinct)
check("B shared and fresh raw graphs differ",
      fixture.shared_and_fresh_raw_graphs_distinct)
check("B explicit copy has one COPY node",
      ("copy", 1) in fixture.explicit_copy.operation_census)
check("B no ETP semantics was supplied",
      not fixture.etp_semantic_interpretation_exists)


section("C. Exact factor-graph contractions")

factored, shared, fresh, diagonal, copy = report.views
check("C five typed views are present", len(report.views) == 5)
check("C boundary entry counts are exact",
      tuple(row.boundary_entry_count for row in report.views)
      == (81, 81, 243, 81, 81))
check("C support sizes are exact",
      tuple(row.boundary_support_size for row in report.views)
      == (27, 27, 81, 27, 27))
check("C solution sizes are exact",
      tuple(row.solution_count for row in report.views)
      == (27, 27, 81, 27, 27))
check("C all tensor entries are binary",
      all(row.tensor_entries_binary for row in report.views))
check("C all external traces have unique witnesses",
      all(row.unique_internal_witness for row in report.views))
check("C factored equals shared tensor",
      factored.boundary_tensor == shared.boundary_tensor)
check("C shared equals explicit-copy tensor",
      shared.boundary_tensor == copy.boundary_tensor)
check("C shared equals fresh diagonal tensor",
      shared.boundary_tensor == diagonal.boundary_tensor)
check("C raw fresh has a five-port interface",
      fresh.boundary_shape == (3, 3, 3, 3, 3)
      and not fresh.common_four_port_interface)
check("C fresh diagonal is declared, not implicit",
      diagonal.diagonal_pullback_applied)
check("C common support has 27 traces",
      len(report.common_boundary_support) == 27)
check("C three positive comparisons check 81 entries",
      all(row.entry_checks == 81 and row.mismatch_count == 0
          and row.exact_equal for row in report.tensor_comparisons[:3]))
check("C raw fresh control is ill-typed for equality",
      not report.tensor_comparisons[3].type_compatible
      and not report.tensor_comparisons[3].exact_equal)
check("C no tensor equality manufactures a higher cell",
      all(not row.comparison_cell_supplied
          for row in report.tensor_comparisons))


section("D. Integral solution-carrier maps")

maps = report.integral_maps
check("D ten maps are declared", len(maps) == 10)
check("D every coefficient map is id_Z",
      all(row.coefficient_map == "id_Z" for row in maps))
check("D all maps are signed basis maps",
      all(row.signed_basis_map for row in maps))
check("D factored-to-shared is an isomorphism",
      maps[0].injective and maps[0].surjective
      and (maps[0].source_rank, maps[0].target_rank,
           maps[0].matrix_rank) == (27, 27, 27))
check("D shared-to-copy is an isomorphism",
      maps[1].injective and maps[1].surjective
      and maps[1].matrix_rank == 27)
check("D direct factored-to-copy is an isomorphism",
      maps[2].injective and maps[2].surjective
      and maps[2].matrix_rank == 27)
check("D shared and diagonal maps are inverse-rank bijections",
      all(row.injective and row.surjective and row.matrix_rank == 27
          for row in maps[3:5]))
check("D diagonal inclusion shape is exact",
      (maps[5].source_rank, maps[5].target_rank,
       maps[5].matrix_rank) == (27, 81, 27))
check("D diagonal inclusion has no kernel and cokernel rank 54",
      (maps[5].kernel_rank, maps[5].cokernel_rank) == (0, 54))
check("D diagonal inclusion Smith factors are primitive",
      maps[5].smith_nonzero == (1,) * 27)
check("D diagonal target fibers are exact",
      maps[5].target_fiber_census == ((0, 54), (1, 27)))
check("D all four boundary projections are bijective",
      all(row.injective and row.surjective for row in maps[6:]))


section("E. Fresh-occurrence defect fibers")

fiber = report.fresh_fiber
check("E raw and diagonal ranks are exact",
      (fiber.raw_fresh_rank, fiber.diagonal_rank) == (81, 27))
check("E all three defect fibers have size 27",
      fiber.defect_fiber_census == ((0, 27), (1, 27), (2, 27)))
check("E zero fiber has size 27", fiber.zero_fiber_size == 27)
check("E zero fiber is exactly the diagonal", fiber.zero_fiber_equals_diagonal)
check("E diagonal is exactly the shared image",
      fiber.diagonal_equals_shared_image)
check("E left projection fails 36 of 81", (
      fiber.left_projection_checks, fiber.left_projection_failures,
      ) == (81, 36))
check("E right projection fails 36 of 81", (
      fiber.right_projection_checks, fiber.right_projection_failures,
      ) == (81, 36))
check("E diagonal projection has no failures",
      fiber.diagonal_projection_failures == 0)
check("E named-variable semantics requires diagonal",
      fiber.named_variable_semantics_requires_diagonal)
check("E no raw fresh total adapter is declared",
      not fiber.raw_fresh_to_common_total_adapter_declared)


section("F. Composition and typed boundaries")

composition = report.composition
check("F factored-shared-copy composite is literal",
      composition.composite_equals_direct
      and composition.composite_basis_rows == composition.direct_basis_rows)
check("F boundary projection triangle commutes",
      composition.projection_triangle_commutes)
check("F coefficient maps compose", composition.coefficient_composition
      == "id_Z o id_Z = id_Z")
check("F composition is typed and nonidentity",
      composition.nonidentity_typed_composition)
check("F no comparison cell is inferred",
      composition.supplied_higher_cell_count == 0)
roles = {row.identifier: row for row in report.typed_roles}
check("F four roles participate", sum(row.participates_in_adapter
                                       for row in roles.values()) == 4)
check("F polynomial role has F3 interpretation",
      roles["polynomial-distributivity"].interpretation_supplied)
check("F circuit role has a registered map",
      roles["circuit-rewrite"].registered_arrow is not None)
check("F tensor and relation roles remain separately named",
      roles["tensor-factor-graph"].factorization_type
      != roles["factor-relation"].factorization_type)
check("F AC role remains outside this adapter",
      not roles["ac-bracketing"].participates_in_adapter)
check("F compiler role remains outside this adapter",
      not roles["compiler-representation"].participates_in_adapter)
check("F quadratic role remains outside this adapter",
      not roles["quadratic-relation"].participates_in_adapter)
check("F ETP needs but lacks an interpretation",
      roles["etp-one-operation"].interpretation_required
      and not roles["etp-one-operation"].interpretation_supplied
      and not report.etp_interpretation_supplied)
check("F no global factorization ontology is claimed",
      not report.global_factorization_ontology_claimed)


section("G. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "ae6632479abf84a8fc17243b3daab4abe67c3536eaac526544bf5b4201973c2e")
check("G clean tensor supports match",
      clean.tensor_support_sizes == (27, 27, 81, 27, 27))
check("G clean tensor comparisons match",
      clean.comparison_mismatches == (0, 0, 0))
check("G clean Sage rank and Smith data match",
      (clean.diagonal_inclusion_rank, clean.diagonal_kernel_rank,
       clean.diagonal_cokernel_rank) == (27, 0, 54)
      and clean.diagonal_smith_nonzero == (1,) * 27)
check("G clean defect and projection controls match",
      clean.defect_fiber_census == ((0, 27), (1, 27), (2, 27))
      and (clean.left_projection_failures,
           clean.right_projection_failures) == (36, 36))
check("G clean composition is exact", clean.composition_equal)
check("G combined review verifies",
      review.verify_factor_graph_adapter_review(combined))
check("G all twenty public comparisons pass",
      len(combined.public.comparison_rows) == 20
      and all(value for _name, value in combined.public.comparison_rows))
check("G public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "876353ff673c95c58825b0aa5e7647967e4ec0d502ace81a2c86a994ecf03fe0")
check("G combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "1cb25b94a23ff842123079d40888cd3b5e9b7d6d67c10ea41e9dce2643035ad1")
check("G independent full self-check succeeds", bool(review.self_check()))


section("H. Focused attacks")

for label, result in work.focused_attacks(report):
    attack(f"H production rejects: {label}", result)
for label, result in review.focused_attacks(clean):
    attack(f"H reviewer rejects: {label}", result)

bad_role = work._seal(replace(
    roles["etp-one-operation"], participates_in_adapter=True,
    interpretation_supplied=True, registered_arrow="invented", digest="",
))
bad_report = work._seal(replace(
    report, typed_roles=tuple(
        bad_role if row.identifier == "etp-one-operation" else row
        for row in report.typed_roles
    ), digest="",
))
attack("H gate rejects interpretation-free ETP arrow",
       not work.verify_work151_factor_graph_adapter_report(
           bad_report, replay_sources=False, require_frozen_digest=False,
       ))


section("I. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/FactorGraphAdapter.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_source))
check("I all five formal claims are present", all(name in lean_source for name in (
    "factored_iff_distributedShared",
    "distributedShared_iff_freshDiagonal",
    "distributedShared_iff_explicitCopy",
    "fresh_leftProjection_counterexample",
    "fresh_rightProjection_counterexample",
)))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work151-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/FactorGraphAdapter.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )), str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    check("I Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("J. Scope discipline")

check("J common tensor is constructed", report.common_boundary_tensor_constructed)
check("J integral adapter is constructed", report.integral_solution_adapter_constructed)
check("J exact diagonal fiber is constructed",
      report.exact_diagonal_fiber_constructed)
check("J four claims are promoted", len(report.promoted_claims) == 4)
check("J six nonclaims are retained", len(report.retained_nonclaims) == 6)
check("J every focused attack was rejected", ATTACK_PASS == 19, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
