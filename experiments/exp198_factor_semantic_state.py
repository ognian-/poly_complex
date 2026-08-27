#!/usr/bin/env python3
"""Experiment 198: Work-183 factor semantic-state release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp198 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import factor_semantic_state as work  # noqa: E402
from apoly import semantic_state_core as core  # noqa: E402


ROOT_COMMIT = "2e57cf4"
EXPECTED_SOURCE_HASH = "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7"
EXPECTED_SCOPE = {
    "apoly/factor_semantic_state.py",
    "experiments/exp198_factor_semantic_state.py",
    "work-183.md",
}
PASS = FAIL = ATTACK_PASS = 0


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
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(
        ("git", *args), cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.strip()


report = work.build_work183_factor_semantic_state_report()

section("A. Frozen factor surface")
source_hash = hashlib.sha256((ROOT / "apoly/factor_semantic_state.py").read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work183_factor_semantic_state_report(report))
check("A identifier exact", report.identifier == work.WORK183_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A four narrow pins", len(report.source_pins) == 4)

section("B. Literal semantic state functor")
functor = report.functor
check("B 16 ideal objects", functor.object_count == 16)
check("B 256 state occurrences", functor.object_value_occurrences == 256)
check("B 32 cover updates", functor.cover_update_count == 32)
check("B 24 local diamonds", functor.local_diamond_count == 24)
check("B local diamonds commute", functor.local_failure_count == 0)
check("B all 81 interval maps", functor.interval_count == 81
      and functor.extension_failure_count == 0)
check("B all 256 composition triples", functor.composable_triple_count == 256
      and functor.functor_failure_count == 0)
check("B affine coordinate roundtrips", (functor.coordinate_roundtrip_checks,
      functor.coordinate_roundtrip_failures) == (162, 0))
check("B release is natural", (functor.release_checks,
      functor.release_failures) == (256, 0))

section("C. Work-170 seed and faces")
seed = report.seed_routes
check("C seed exact", seed.seed_defects == (1, 2, 1, 2))
check("C 24 occurrence routes", seed.route_count == 24)
check("C one zero-section endpoint", seed.route_endpoint_failures == 0
      and seed.endpoint_code == 0)
check("C 96 intermediate corners", (seed.intermediate_corner_checks,
      seed.intermediate_corner_failures) == (96, 0))
check("C one endpoint release", seed.endpoint_release_count == 1)
faces = report.faces
check("C eight faces", faces.face_count == 8)
check("C 64 face objects", (faces.object_checks, faces.object_failures) == (64, 0))
check("C 96 face covers", (faces.cover_checks, faces.cover_failures) == (96, 0))
check("C face releases", faces.released_face_checks == 512
      and faces.released_face_failures == 0)

section("D. Reindexing")
reindex = report.reindexing
check("D 24 permutations", reindex.permutation_count == 24)
check("D 384 bijective components", reindex.object_components == 384
      and reindex.object_bijection_failures == 0)
check("D 768 naturality squares", reindex.naturality_squares == 768
      and reindex.naturality_failures == 0)
check("D 6144 release checks", reindex.release_checks == 6144
      and reindex.release_failures == 0)

section("E. Translated sections")
translation = report.translation
check("E all 81 anchors", translation.vector_count == 81)
check("E 1296 bijective components", translation.object_components == 1296
      and translation.component_bijection_failures == 0)
check("E 2592 naturality squares", translation.naturality_squares == 2592
      and translation.naturality_failures == 0)
check("E 20736 release checks", translation.release_checks == 20736
      and translation.release_failures == 0)
check("E fixed-zero control exact", translation.fixed_anchor_bad_vectors == 80
      and translation.fixed_anchor_failed_squares == 2336)

section("F. Controls and theorem boundary")
controls = report.controls
check("F coordinate merge not injective", not controls.nonbijective_coordinate_map_injective)
check("F merge not admitted", not controls.nonbijective_reindex_admitted)
check("F bare translation not natural", not controls.bare_translation_natural)
check("F release independent of defect", not controls.polynomial_release_changed_by_defect)
check("F four theorem instances", len(report.theorem_instances) == 4)
check("F no universal target", report.universal_target_claimed is False)
check("F no factorization uniqueness", report.factorization_uniqueness_claimed is False)
check("F seven nonclaims", len(report.nonclaims) == 7)

section("G. Fresh constructive checks")
diagram = work.build_factor_diagram()
check("G diagram valid", core.diagram_valid(diagram))
check("G no local failure", core.local_diamond_failures(diagram) == ())
check("G no extension failure", core.extension_failures(diagram) == ())
check("G no functor failure", core.functor_law_failures(diagram) == ())
check("G encode/decode bijective", all(
    work.encode_defects(work.decode_defects(code)) == code for code in range(81)
))

section("H. Mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"H rejects {label}", rejected)
attack("H corrupt seal rejected", not work.verify_work183_factor_semantic_state_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("I. Lineage and scope")
check("I rooted at Work 182", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("I exact Work-183 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("I Work report present", (ROOT / "work-183.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
