#!/usr/bin/env python3
"""Experiment 151: Work-136 joint-display release gate."""

from __future__ import annotations

from dataclasses import replace
import ast
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp151 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP151_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP151_REEXEC"] = "1"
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

from apoly import joint_display as joint  # noqa: E402
from apoly import joint_display_review as review  # noqa: E402
from apoly import joint_display_work136 as work  # noqa: E402
from apoly import operation_fold as core  # noqa: E402


EXPECTED_HASHES = {
    "apoly/operation_fold.py": "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd",
    "apoly/joint_display.py": "1a49ad572b510303a82b94d0dab18606ff0f2b65ed8ca6befc84a44ad782b722",
    "apoly/joint_display_work136.py": "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
    "apoly/joint_display_review.py": "62672724cb343fca07b697e6372cb9f50d14d462559fc1c6a9bddb24ec2fb9d0",
    "env-lean/EnvLean/JointDisplayNecessity.lean": "57cf9cd2c485cdd319d7cf07ce844f2afc743817cbbc5293adce994b2bd0cb54",
    "apoly/polygraph.py": "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    "operation-fold-geometry.md": "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34",
}
EXPECTED_REPORT_DIGEST = "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c"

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


def file_sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


section("A. Frozen scope and deterministic construction")

for path, expected in EXPECTED_HASHES.items():
    check(f"A hash {path}", file_sha(path) == expected, file_sha(path))

report = work.build_work136_joint_display_report()
check("A report validates in release mode",
      work.verify_work136_joint_display_report(report))
check("A exact report digest", report.digest == EXPECTED_REPORT_DIGEST,
      report.digest)
check("A self-check closes", work.self_check())
check("A no cross-component arrows were promoted",
      report.positive_cross_component_arrows == 0)


section("B. Checkerboard quotient and patch registry")

even, odd = report.even, report.odd
for fixture in (even, odd):
    check(f"B {fixture.parity} fixture validates",
          work.verify_parity_fixture(fixture))
    check(f"B {fixture.parity} exact fold cut",
          len(fixture.fold.histories) == 4
          and len(fixture.fold.unfold.occurrence_refs) == 12
          and len(fixture.fold.classes) == 6
          and len(fixture.fold.unfold.incidence_refs) == 12
          and len(fixture.fold.incidences) == 12)
    check(f"B {fixture.parity} exhaustive base registry",
          fixture.registry.completeness is core.Completeness.EXHAUSTIVE
          and len(fixture.registry.patches) == 26
          and len(fixture.registry.restrictions) == 48
          and len(fixture.registry.lifts) == 28)
    check(f"B {fixture.parity} registry validates structurally",
          joint.patch_registry_valid(fixture.registry, fixture.fold))
    check(f"B {fixture.parity} linked nerve validates",
          joint.lineage_nerve_valid(
              fixture.nerve, fixture.fold, fixture.registry))
    check(f"B {fixture.parity} exact nerve vectors",
          fixture.nerve.f_vector == (12, 12, 4)
          and fixture.nerve.support_f_vector == (6, 12, 4)
          and fixture.nerve.semi_simplicial_identities
          and not fixture.nerve.degeneracy_operators_admitted)
    check(f"B {fixture.parity} nerve is lift-linked",
          fixture.nerve.registry_digest == fixture.registry.digest
          and all(simplex.patch_id and simplex.patch_lift_id
                  and len(simplex.incidence_lifts) in (0, 1, 3)
                  for simplex in fixture.nerve.simplices))
    check(f"B {fixture.parity} four certified lineage phantoms",
          sum(row.lineage_status is work.LineageStatus.CERTIFIED_LINEAGE_PHANTOM
              for row in fixture.triangles) == 4)
    check(f"B {fixture.parity} semantic status remains unknown",
          all(row.semantic_status is work.SemanticStatus.NOT_EVALUATED
              and not row.semantic_phantom for row in fixture.triangles))
    check(f"B {fixture.parity} complete display is referentially checked",
          core.display_snapshot_valid(fixture.complete_display, fixture.fold)
          and fixture.complete_display.completeness is core.Completeness.EXHAUSTIVE
          and len(fixture.complete_display.records) == 4)


section("C. Pairwise indistinguishability and joint separation")

comparison = report.comparison
check("C quotient shapes agree", comparison.quotient_shape_equal)
check("C L0 support and multiplicity agree",
      comparison.l0_support_equal and comparison.l0_multiset_equal)
check("C L1 support and multiplicity agree",
      comparison.l1_support_equal and comparison.l1_multiset_equal)
check("C L2 support and multiplicity differ",
      not comparison.l2_support_equal and not comparison.l2_multiset_equal)
check("C complete display fingerprints differ",
      not comparison.complete_display_equal
      and even.complete_display_fingerprint != odd.complete_display_fingerprint)
check("C complementary four-face supports",
      len(comparison.even_only_triangles) == 4
      and len(comparison.odd_only_triangles) == 4
      and set(comparison.even_only_triangles).isdisjoint(
          comparison.odd_only_triangles))
check("C pairwise policy admits eight while joint policy admits four",
      comparison.pairwise_admitted_each == 8
      and comparison.jointly_admitted_each == 4)
check("C semantic unknown is not collapsed to certified absence",
      comparison.certified_semantic_phantoms_each == 0
      and comparison.unevaluated_lineage_phantoms_each == 4)
check("C family-relative first distinguishing witness arity is three",
      comparison.family_witness_arity == 3)


section("D. Work44 native controls")

w44 = report.work44
check("D deterministic Work44 adapter validates", work.verify_work44_adapter(w44))
check("D source and patch granularities are explicit",
      "two-arm" in w44.source_granularity
      and "one named arm" in w44.patch_granularity
      and "singleton orphan" in w44.patch_granularity)
check("D exact occurrence fold sizes",
      w44.source_histories == 88 and w44.source_occurrences == 262
      and w44.exact_edge_classes == 111
      and (w44.nontrivial_classes, w44.singleton_classes) == (74, 37)
      and (w44.source_incidences, w44.quotient_incidences) == (433, 413))
check("D Work44 exact candidate key and pairwise-only decisions",
      w44.fold.candidate_key_spec.identifier == work.WORK44_EDGE_KEY
      and all(row.checked_pairwise_only for row in w44.fold.merge_decisions)
      and all(not row.newly_combinable_patches
              for row in w44.fold.merge_decisions))
check("D exact-edge pair closure census",
      w44.path_census.quotient_support_by_length
          == ((1, 111), (2, 71), (3, 35), (4, 13), (5, 6))
      and w44.path_census.source_lifted_by_length
          == ((1, 111), (2, 71), (3, 6))
      and w44.path_census.lineage_phantoms_by_length
          == ((3, 29), (4, 13), (5, 6)))
check("D all 48 exact-edge phantoms are native lineage-only paths",
      w44.path_census.lineage_phantoms == 48
      and len(w44.path_census.lineage_phantom_paths) == 48
      and w44.pair_closure_inventory_paths == 48
      and w44.path_census.native_replay_lifted_phantoms == 48
      and w44.path_census.semantic_native_replay_phantoms == 0)
check("D finite arm-window arity is scoped and exact",
      w44.path_census.local_window_mismatch_by_arity
          == ((1, 48), (2, 48), (3, 2), (4, 0), (5, 0))
      and w44.path_census.least_contiguous_window_arity == 4
      and w44.path_census.residual_at_arity_three
          == ((85, 87, 55, 24), (85, 87, 55, 25)))
check("D germ language is explicitly hypothetical",
      w44.germ_census.candidate_key_id == work.WORK44_GERM_KEY
      and "no fold is admitted" in w44.germ_census.disposition)
check("D local-germ exhaustive length-three split",
      (w44.germ_census.germ_classes, w44.germ_census.pair_support,
       w44.germ_census.pairwise_generated_triples,
       w44.germ_census.source_lifted_triples,
       w44.germ_census.lineage_only_native_triples,
       w44.germ_census.native_invalid_triples)
      == (49, 58, 180, 6, 23, 151))
check("D candidate germ graph exposes a false cycle",
      w44.germ_census.largest_strong_component == 11
      and w44.germ_census.unbounded_pair_closure_infinite)
check("D native cells remain separate from boundary words",
      len(w44.native_cells) == 83
      and w44.boundary_control.native_cells == 83
      and (w44.boundary_control.forward_generators,
           w44.boundary_control.one_letter_generator_boundaries_forward,
           w44.boundary_control.missing_one_letter_boundaries_forward)
          == (62, 27, 35)
      and (w44.boundary_control.reverse_generators,
           w44.boundary_control.one_letter_generator_boundaries_reverse,
           w44.boundary_control.missing_one_letter_boundaries_reverse)
          == (62, 27, 35))


section("E. Independent clean-room reconstruction")

clean = review.build_clean_room_review()
check("E clean-room report validates", review.clean_room_review_valid(clean))
check("E reviewer imports no Work136 production module",
      clean.production_modules_imported == ())
check("E parity reconstruction agrees",
      clean.parity.quotient_vertices == 6
      and clean.parity.quotient_edges == 12
      and clean.parity.quotient_triangles == 8
      and clean.parity.patch_faces == 48
      and clean.parity.lifts_per_fixture == 28
      and clean.parity.pair_table_equal
      and clean.parity.l2_disjoint)
check("E Work44 reconstruction agrees",
      clean.work44.source_occurrences == w44.source_occurrences
      and clean.work44.source_incidences == w44.source_incidences
      and clean.work44.quotient_incidence_count == w44.quotient_incidences
      and clean.work44.lineage_path_counts
          == w44.path_census.lineage_phantoms_by_length
      and clean.work44.native_invalid_germ_triples
          == w44.germ_census.native_invalid_triples)
review_tree = ast.parse((ROOT / "apoly/joint_display_review.py").read_text())
explicit_imports = {
    alias.name for node in ast.walk(review_tree)
    if isinstance(node, ast.Import) for alias in node.names
} | {
    node.module or "" for node in ast.walk(review_tree)
    if isinstance(node, ast.ImportFrom)
}
check("E static import boundary excludes production adapters",
      not any("joint_display" in name for name in explicit_imports))


section("F. Adversarial sealed mutations")

patch = next(row for row in even.registry.patches
             if tuple(slot.class_id for slot in row.slots) == ("A0", "B0"))
seam = patch.seams[0]
reversed_seam = joint.PatchSeam(
    seam.position, seam.target_slot, seam.target_port_id,
    seam.source_slot, seam.source_port_id, seam.quotient_incidence_id,
)
bad_patch = core._seal(replace(patch, seams=(reversed_seam,), digest=""))
attack("F reversed typed seam rejected",
       not joint.patch_record_valid(bad_patch, even.fold))

lift = next(row for row in even.registry.lifts if row.patch_id == patch.identifier)
bad_lift = core._seal(replace(
    lift, normalized_encoding=("forged", "lift"), digest="",
))
attack("F forged lift encoding rejected",
       not joint.patch_lift_valid(bad_lift, patch, even.fold))

restriction = even.registry.restrictions[0]
duplicate = core._seal(replace(
    restriction, identifier="restriction/forged-duplicate", digest="",
))
bad_registry = core._seal(replace(
    even.registry,
    restrictions=even.registry.restrictions + (duplicate,), digest="",
))
attack("F duplicate structural face rejected",
       not joint.patch_registry_valid(bad_registry, even.fold))

bad_registry = core._seal(replace(
    even.registry, completeness=core.Completeness.INCOMPLETE, digest="",
))
bad_fixture = core._seal(replace(even, registry=bad_registry, digest=""))
attack("F certified absence requires the frozen exhaustive registry",
       not work.verify_parity_fixture(bad_fixture))

maximal = even.nerve.simplices[-1]
bad_nerve = core._seal(replace(
    even.nerve,
    simplices=tuple(row for row in even.nerve.simplices
                    if row.identifier != maximal.identifier),
    faces=tuple(row for row in even.nerve.faces
                if row.parent_simplex_id != maximal.identifier),
    f_vector=(12, 12, 3), digest="",
))
attack("F proper face-closed sub-nerve is not called exhaustive",
       not joint.lineage_nerve_valid(bad_nerve, even.fold, even.registry))

spoof_table = tuple(((f"X{index}", f"Y{index}"), int(index < 12))
                    for index in range(15))
bad_fixture = core._seal(replace(even, pair_table=spoof_table, digest=""))
attack("F pair-table count spoof rejected",
       not work.verify_parity_fixture(bad_fixture))

lifted_index = next(index for index, row in enumerate(even.triangles)
                    if row.joint_lift_count == 1)
phantom_index = next(index for index, row in enumerate(even.triangles)
                     if row.joint_lift_count == 0)
mutated = list(even.triangles)
mutated[lifted_index] = core._seal(replace(
    mutated[lifted_index],
    lineage_status=work.LineageStatus.CERTIFIED_LINEAGE_PHANTOM, digest="",
))
mutated[phantom_index] = core._seal(replace(
    mutated[phantom_index],
    lineage_status=work.LineageStatus.JOINTLY_LIFTED, digest="",
))
bad_fixture = core._seal(replace(even, triangles=tuple(mutated), digest=""))
attack("F lineage status cannot contradict lift count",
       not work.verify_parity_fixture(bad_fixture))

mutated = list(even.triangles)
mutated[phantom_index] = core._seal(replace(
    mutated[phantom_index], semantic_status=work.SemanticStatus.UNDEFINED,
    digest="",
))
bad_fixture = core._seal(replace(even, triangles=tuple(mutated), digest=""))
attack("F unevaluated semantic status cannot be silently promoted",
       not work.verify_parity_fixture(bad_fixture))

display_record = even.complete_display.records[0]
fake_record = core._seal(replace(
    display_record, source_lift_ids=("not/a/registered/lift",), digest="",
))
fake_display = core.make_display_snapshot(
    even.fold, even.complete_display.policy, even.complete_display.completeness,
    (fake_record,) + even.complete_display.records[1:],
)
bad_fixture = core._seal(replace(
    even, complete_display=fake_display,
    complete_display_fingerprint=fake_display.support_fingerprint.sha256,
    digest="",
))
attack("F display lift identifier is checked against exact reconstruction",
       not work.verify_parity_fixture(bad_fixture))

bad_work44 = core._seal(replace(w44, fold=even.fold, digest=""))
attack("F foreign valid fold cannot replace Work44 source",
       not work.verify_work44_adapter(bad_work44))

fake_cell = core._seal(replace(
    w44.native_cells[0], cell_id=999, left_edge_ids=(999,), digest="",
))
bad_work44 = core._seal(replace(
    w44, native_cells=(fake_cell,) + w44.native_cells[1:], digest="",
))
attack("F fabricated native cell rejected",
       not work.verify_work44_adapter(bad_work44))

bad_census = replace(w44.path_census, digest="not-a-seal")
bad_work44 = core._seal(replace(w44, path_census=bad_census, digest=""))
attack("F corrupt nested census seal rejected",
       not work.verify_work44_adapter(bad_work44))

bad_germ = core._seal(replace(
    w44.germ_census, native_invalid_examples=(("fabricated",),), digest="",
))
bad_work44 = core._seal(replace(w44, germ_census=bad_germ, digest=""))
attack("F fabricated germ evidence rejected",
       not work.verify_work44_adapter(bad_work44))

bad_report = core._seal(replace(
    report, positive_cross_component_arrows=1, digest="",
))
attack("F cross-component promotion rejected",
       not work.verify_work136_joint_display_report(
           bad_report, check_expected=False))


section("G. Formal theorem and proof hygiene")

lean_path = ROOT / "env-lean/EnvLean/JointDisplayNecessity.lean"
lean_text = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G Lean source contains no proof escape", not escape.search(lean_text))
check("G exact finite obstruction theorem is named",
      all(name in lean_text for name in (
          "pair_shadow_equal", "zero_triple_separates",
          "pairShadow_not_injective",
      )))
check("G one axiom query retained",
      re.findall(r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)
          == ["pairShadow_not_injective"])

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work136-lean-") as temporary:
    isolated_root = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true", str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
check("G isolated Lean compilation succeeds", compiled.returncode == 0,
      compiled.stdout[-2000:])
check("G theorem has no project-local axioms",
      ("does not depend on any axioms" in compiled.stdout
       or "depends on axioms:" in compiled.stdout)
      and "sorryAx" not in compiled.stdout,
      compiled.stdout[-1000:])


section("H. Gate")

check("H exact negative outcomes remain counted",
      comparison.certified_lineage_phantoms_each == 4
      and comparison.unevaluated_lineage_phantoms_each == 4
      and w44.path_census.lineage_phantoms == 48
      and w44.germ_census.native_invalid_triples == 151)
check("H retained nonclaims remain explicit",
      len(report.retained_nonclaims) >= 6
      and any("no global finite witness arity" in row
              for row in report.retained_nonclaims))
check("H all adversarial mutations rejected", ATTACK_PASS == 14,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
