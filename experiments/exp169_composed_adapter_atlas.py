#!/usr/bin/env python3
"""Experiment 169: Work-154 composed-adapter-atlas release gate."""

from __future__ import annotations

from dataclasses import replace
from collections import Counter
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp169 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP169_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP169_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(loader, (str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(scientific_root / "lib"),
    )), str(python), str(Path(__file__).resolve())), environment)

sys.path.insert(0, str(ROOT))

from apoly import composed_adapter_atlas as work  # noqa: E402
from apoly import composed_adapter_atlas_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/composed_adapter_atlas.py":
        "51b332b6a194cf9933411538908c0e29cf496dceabfeb706e7ffda0d216db8eb",
    "apoly/composed_adapter_atlas_review.py":
        "ba79fd0ae7bf73da46f5f922082fb0515137614ebf2cb192cd549d8aa12f864f",
    "env-lean/EnvLean/ComposedAdapterAtlas.lean":
        "b0635fc4187603efa6628637aeed5e76e890035589a83a9ef1bf48d20b9b7391",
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


section("A. Frozen Work-154 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work154_composed_adapter_atlas_report(report, replay_sources=True))
check("A identifier is exact", report.identifier
      == "Coh_poly/work154-composed-adapter-atlas/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36")
check("A all six source pins replay", len(report.source_pins) == 6
      and all(file_sha(row.path) == row.sha256 for row in report.source_pins))
check("A finite typed atlas is constructed", report.finite_typed_atlas_constructed)
check("A no global category is claimed", not report.global_adapter_category_claimed)
check("A no ontology is merged", not report.cross_sector_ontology_merged)


section("B. Objects and arrows")

check("B five sectors are retained", report.sector_count == len(work.Sector) == 5)
check("B nineteen objects are retained", report.object_count == len(report.objects) == 19)
check("B twenty arrows are retained", report.arrow_count == len(report.arrows) == 20)
check("B thirteen arrows are primitive", report.primitive_arrow_count
      == sum(row.primitive for row in report.arrows) == 13)
check("B object identifiers are unique",
      len({row.identifier for row in report.objects}) == len(report.objects))
check("B arrow identifiers are unique",
      len({row.identifier for row in report.arrows}) == len(report.arrows))
object_ids = {row.identifier for row in report.objects}
check("B every arrow source exists", all(row.source in object_ids for row in report.arrows))
check("B every arrow target exists", all(row.target in object_ids for row in report.arrows))
check("B every arrow stays in one sector", all(
      next(obj.sector for obj in report.objects if obj.identifier == row.source)
      == row.sector
      == next(obj.sector for obj in report.objects if obj.identifier == row.target)
      for row in report.arrows))
check("B object distribution is exact", Counter(row.sector for row in report.objects)
      == {work.Sector.P4: 3, work.Sector.ROOT: 6, work.Sector.FACTOR: 4,
          work.Sector.COEFFICIENT: 3, work.Sector.BRANCHING: 3})
check("B arrow distribution is exact", Counter(row.sector for row in report.arrows)
      == {work.Sector.P4: 3, work.Sector.ROOT: 6, work.Sector.FACTOR: 6,
          work.Sector.COEFFICIENT: 2, work.Sector.BRANCHING: 3})
check("B every arrow is exact on its scope", all(row.exact_on_declared_scope
                                                  for row in report.arrows))
check("B every arrow preserves its declared structure", all(
      row.value_or_structure_preserved for row in report.arrows))
check("B every arrow is a nonidentity typed map", all(
      row.nonidentity_typed_map for row in report.arrows))
check("B no arrow supplies a comparison cell", all(
      row.supplied_comparison_cell_count == 0 for row in report.arrows))
check("B root arrows are local", all(not row.global_scope_claimed
      for row in report.arrows if row.sector == work.Sector.ROOT))
check("B additive and integral arrows may be global", all(row.global_scope_claimed
      for row in report.arrows if row.sector in (
          work.Sector.P4, work.Sector.FACTOR, work.Sector.COEFFICIENT)))


section("C. Complete primitive-pair census")

census = report.composition_census
check("C thirteen primitive arrows are counted", census.primitive_arrow_count == 13)
check("C all 169 ordered pairs are enumerated", census.ordered_primitive_pair_count == 169)
check("C exactly six pairs compose", census.composable_primitive_pair_count == 6)
check("C exactly 163 pairs are ill-typed", census.ill_typed_primitive_pair_count == 163)
check("C counts partition the square", census.composable_primitive_pair_count
      + census.ill_typed_primitive_pair_count == census.ordered_primitive_pair_count)
check("C 132 pairs cross sectors", census.cross_sector_pair_count == 132)
check("C no cross-sector pair composes", census.cross_sector_composable_count == 0)
check("C 31 same-sector pairs are still ill-typed",
      census.same_sector_ill_typed_pair_count == 31)
check("C all six pairs have direct witnesses", census.direct_witness_count == 6
      and census.all_composable_pairs_have_direct_witness)
check("C all six composites are exact", census.exact_composition_count == 6)
check("C every ordered pair is classified", census.all_composable_pairs_classified)
check("C report count agrees", report.exact_composition_count == 6)


section("D. Six direct composition witnesses")

compositions = report.composition_witnesses
check("D six witness records exist", len(compositions) == 6)
check("D witness identifiers are unique",
      len({row.identifier for row in compositions}) == 6)
check("D sectors are distributed 1/2/2/0/1", Counter(row.sector for row in compositions)
      == {work.Sector.P4: 1, work.Sector.ROOT: 2,
          work.Sector.FACTOR: 2, work.Sector.BRANCHING: 1})
check("D literal middle interfaces match", all(row.interface_types_match
                                                for row in compositions))
check("D coefficient types match", all(row.coefficient_types_match
                                        for row in compositions))
check("D domains match", all(row.domains_match for row in compositions))
check("D branches match", all(row.branches_match for row in compositions))
check("D composites equal direct maps", all(row.composite_equals_direct
                                             for row in compositions))
check("D scope exactness is retained", all(row.exact_on_declared_scope
                                            for row in compositions))
check("D every composition is nontrivial and typed", all(
      row.nontrivial_typed_composition for row in compositions))
check("D each witness names evidence", all(row.evidence_digest for row in compositions))
check("D no witness invents a comparison cell", all(
      row.supplied_comparison_cell_count == 0 for row in compositions))
check("D P4 composition is present", any(row.sector == work.Sector.P4
                                          for row in compositions))
check("D both root charts compose", sum(row.sector == work.Sector.ROOT
                                        for row in compositions) == 2)
check("D both factor adjacent pairs compose", sum(row.sector == work.Sector.FACTOR
                                                   for row in compositions) == 2)
check("D terminal-hull composition is present", any(
      row.sector == work.Sector.BRANCHING for row in compositions))
check("D coefficient cospan has no false sequential composite", all(
      row.sector != work.Sector.COEFFICIENT for row in compositions))


section("E. Three-arrow factor composition")

long_path = report.long_composition
check("E path is in the factor sector", long_path.sector == work.Sector.FACTOR)
check("E path has three arrows", len(long_path.path) == 3)
check("E direct boundary arrow is named",
      long_path.direct_arrow == "atlas/arrow/factor/factored-boundary")
check("E path starts factored", long_path.source == "atlas/factor/factored")
check("E path ends at boundary", long_path.target == "atlas/factor/boundary")
check("E all 27 basis elements are checked", long_path.basis_checks == 27)
check("E no basis element fails", long_path.basis_failures == 0)
check("E left parenthesization equals direct",
      long_path.left_parenthesization_equals_direct)
check("E right parenthesization equals direct",
      long_path.right_parenthesization_equals_direct)
check("E declared maps associate", long_path.associative_on_declared_maps)
check("E coefficient composition remains id Z",
      long_path.coefficient_composition == "id_Z o id_Z o id_Z = id_Z")
check("E no associator cell is invented", long_path.supplied_associator_cell_count == 0)


section("F. Structural and naturality squares")

squares = report.naturality_squares
check("F seven squares are retained", len(squares) == report.commuting_square_count == 7)
check("F square identifiers are unique", len({row.identifier for row in squares}) == 7)
check("F all seven commute", all(row.commutes for row in squares))
check("F all square checks pass", all(row.failures == 0 for row in squares))
check("F check counts are exact", tuple(row.checks for row in squares)
      == (3, 1, 1, 27, 272, 15750, 8))
check("F six squares are nontrivial", report.nontrivial_commuting_square_count
      == sum(row.nontrivial for row in squares) == 6)
check("F exactly one square transports a connecting class",
      report.connecting_class_square_count
      == sum(row.connecting_class_transport_checked for row in squares) == 1)
connecting = tuple(row for row in squares if row.connecting_class_transport_checked)
check("F connecting-class transport is nonzero",
      len(connecting) == 1 and connecting[0].connecting_class_transport_nonzero)
root_squares = tuple(row for row in squares if row.sector == work.Sector.ROOT)
check("F root overlap shifts are zero and one",
      tuple(row.branch_shift for row in root_squares) == (0, 1))
check("F lower root square is nontrivial", root_squares[1].nontrivial)
check("F all domains are checked", all(row.domain_compatibility_checked
                                        for row in squares))
check("F all branch policies are checked", all(row.branch_compatibility_checked
                                                for row in squares))
check("F all semantic/coefficient types are checked", all(
      row.coefficient_compatibility_checked for row in squares))
check("F no square supplies a semantic comparison cell", all(
      not row.supplied_comparison_cell for row in squares))


section("G. Compatibility lanes and absences")

lanes = report.compatibility_lanes
check("G five lanes are retained", len(lanes) == 5)
check("G every sector has one lane", {row.sector for row in lanes} == set(work.Sector))
check("G all lanes preserve their coefficient/semantic types", all(
      row.coefficient_compatible for row in lanes))
check("G all lanes preserve domains", all(row.domain_compatible for row in lanes))
check("G all lanes preserve branches", all(row.branch_compatible for row in lanes))
check("G all lanes are exact on their scope", all(row.exact_on_declared_scope
                                                   for row in lanes))
check("G only P4 has connecting-class structure", sum(
      row.connecting_class_structure_present for row in lanes) == 1)
check("G the present connecting structure transports successfully", all(
      row.connecting_class_transport_successful for row in lanes
      if row.connecting_class_structure_present))
check("G no lane identifies sectors", all(not row.cross_sector_identification_claimed
                                           for row in lanes))
check("G six absences are retained", len(report.absences) == 6)
check("G no absence is promoted", all(not row.promoted for row in report.absences))
check("G cross-sector absence records 132 pairs", "132" in report.absences[0].proposed_arrow_or_cell)
check("G root global map remains absent", report.absences[1].source_work == 150)
check("G raw fresh map remains diagonal-guarded", "diagonal" in report.absences[2].disposition)
check("G direct coefficient arrow remains impossible", report.absences[3].disposition == "impossible")
check("G arbitrary DAG converse remains absent", report.absences[4].source_work == 153)
check("G no comparison cell is inferred", report.supplied_comparison_cell_count == 0)


section("H. Independent review and attacks")

clean = review.build_clean_room_review()
check("H clean review verifies", review.verify_clean_room_review(clean))
check("H clean phase did not import production", not clean.production_imported)
check("H clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "a536a94947c6061bc3c1c62491538be4d86a62e86684cce9eda068bdaa8cce5d")
check("H clean arrow/pair counts agree", len(clean.arrows) == 20
      and clean.primitive_arrow_count == 13
      and clean.ordered_primitive_pair_count == 169)
check("H clean reviewer finds six exact composites", clean.composable_pair_count == 6
      and clean.every_composite_has_direct_witness and clean.every_composite_exact)
check("H clean reviewer rejects all cross-sector pairs",
      clean.cross_sector_pair_count == 132 and clean.cross_sector_composable_count == 0)
check("H clean long path passes", clean.factor_long_path_basis_checks == 27
      and clean.factor_long_path_failures == 0 and clean.factor_long_path_associative)
check("H clean seven squares pass", len(clean.square_identifiers) == 7
      and clean.square_failures == (0, 0, 0, 0, 0, 0, 0))
combined = review.review_public_artifacts()
check("H combined review verifies", review.verify_composed_adapter_atlas_review(combined))
check("H sixteen public comparisons pass", len(combined.public.comparison_rows) == 16
      and all(value for _name, value in combined.public.comparison_rows))
check("H twelve production attacks are observed", len(combined.public.production_attack_rows) == 12
      and all(value for _name, value in combined.public.production_attack_rows))
check("H public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "1ccc15729c4efc0841b8697f7aa235c9645430a69df2f480201b818b41dad643")
check("H combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "79d6e0fbad2ed595a19cda071ca2190056a7fc2df1bd5c3cdd227318e4a011cb")
for label, result in work.focused_attacks(report):
    attack(f"H production rejects: {label}", result)
for label, result in review.focused_attacks(combined):
    attack(f"H reviewer rejects: {label}", result)
bad = work._seal(replace(report, global_adapter_category_claimed=True, digest=""))
attack("H gate rejects global-category promotion",
       not work.verify_work154_composed_adapter_atlas_report(
           bad, replay_sources=False, require_frozen_digest=False))


section("I. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/ComposedAdapterAtlas.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_source))
check("I typed composition theorems and controls are present", all(name in lean_source for name in (
    "TypedArrow.comp", "composable_sector_agreement", "compose_assoc",
    "composite_eq_direct_of_pointwise", "factor_three_step_left_equals_direct",
    "factor_three_step_right_equals_direct", "connectingClassTransport_nonzero",
    "deckShift_involutive", "p4_root_cross_pair_not_composable",
    "equality_does_not_supply_comparison_cell",
)))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work154-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/ComposedAdapterAtlas.olean"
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


section("J. Scope discipline")

check("J five claims are promoted", len(report.promoted_claims) == 5)
check("J seven nonclaims are retained", len(report.retained_nonclaims) == 7)
check("J local root scope remains explicit", any("patch-local" in row
                                                  for row in report.retained_nonclaims))
check("J raw-fresh diagonal remains explicit", any("raw fresh" in row
                                                     for row in report.retained_nonclaims))
check("J arbitrary DAG boundary remains explicit", any("arbitrary DAG" in row
                                                         for row in report.retained_nonclaims))
check("J equality is not called a cell", any("comparison cell" in row
                                              for row in report.retained_nonclaims))
check("J every focused attack was rejected", ATTACK_PASS == 21, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
