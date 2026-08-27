#!/usr/bin/env python3
"""Experiment 194: Work-179 witnessed-route promotion release gate."""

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
    raise SystemExit("exp194 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import witnessed_route_promotion as work
from apoly import witnessed_route_promotion_review as review


EXPECTED_HASHES = {
    "apoly/witnessed_route_promotion.py":
        "d0bb1284b02a2226f2192491698752cccb593fd396594348b4dce5cf274f72fa",
    "apoly/witnessed_route_promotion_review.py":
        "5bd20b7c1dac8d19620079bc4ce343de07567da1d2ffb630dea9a6fddc804b09",
    "env-lean/EnvLean/WitnessedRoutePromotion.lean":
        "00118f7c6b3e805d1b18aec85ac428a9145f2910633f8b9c92290fb9c3a87766",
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


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> int:
    return subprocess.run(
        ("git", *arguments), cwd=ROOT, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, check=False,
    ).returncode


section("A. Frozen Work-179 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies",
      work.verify_work179_witnessed_route_promotion_report(report))
check("A identifier exact", report.identifier == work.WORK179_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A ten predecessor pins", len(report.source_pins) == 10)
check("A source reports frozen", len(set(report.source_report_digests)) == 10)
check("A HEAD descends from Work 178", git(
    "merge-base", "--is-ancestor", "594a0be", "HEAD",
) == 0)
check("A no predecessor experiment replay",
      report.predecessor_experiment_replay_count == 0)


section("B. Exact-first promotion rule")
check("B ten promoted schemas", report.promotion_count == 10)
check("B eight theorems and two boundaries",
      (report.theorem_promotion_count,
       report.negative_boundary_promotion_count) == (8, 2))
check("B 27 evidence instances", report.evidence_instance_count == 27)
check("B fourteen named sectors", report.distinct_sector_mentions == 14)
check("B zero hypothesis mismatch", report.promotion_hypothesis_mismatches == 0)
check("B zero sector shortfall", report.promotion_sector_shortfalls == 0)
for row in report.promotions:
    check(f"B {row.name} identical signature",
          row.identical_hypotheses_across_evidence)
    check(f"B {row.name} at least two sectors",
          row.minimum_two_sectors_met and row.distinct_sector_count >= 2)
    check(f"B {row.name} evidence sealed", all(
        item.hypothesis_signature == row.hypothesis_signature
        and item.failure_count == 0 and item.observed_conclusion
        for item in row.evidence))
    check(f"B {row.name} typed boundary", bool(row.retained_boundary))


section("C. Fresh constructive probes")
expected_probes = (
    ("boolean-route", 376, 0), ("staircase-dual", 297, 0),
    ("signed-chain", 73, 3), ("integral-equivalence", 53, 1),
    ("typed-naturality", 1236, 0), ("indexed-lift", 230, 1),
    ("dependency-ideal", 79, 1), ("poset-transport", 28, 2),
    ("no-inferred-filler", 6, 2), ("typed-layer-separation", 9, 3),
)
for row, (name, checks, controls) in zip(
        report.probes, expected_probes, strict=True):
    check(f"C {name} identity", row.promotion == name)
    check(f"C {name} checks", row.check_count == checks)
    check(f"C {name} zero failures", row.failure_count == 0)
    check(f"C {name} controls", row.negative_control_count == controls)
    check(f"C {name} no predecessor import", not row.predecessor_report_imported)
check("C 2387 fresh checks", report.constructive_check_count == 2387)
check("C zero fresh failures", report.constructive_failure_count == 0)


section("D. Nine scoped counterexamples")
expected_attacks = (
    "token-collapse", "inferred-cube", "cech-state-conflation",
    "false-torsion-transfer", "sign-errors", "illegal-schedules",
    "branch-erasure", "metric-overclaim", "forced-lineage-identifications",
)
check("D exact attack classes",
      tuple(row.attack_class for row in report.attacks) == expected_attacks)
for row in report.attacks:
    attack(f"D rejects {row.attack_class}", row.rejected)
    check(f"D {row.attack_class} has literal fixture", bool(row.exact_fixture))
    check(f"D {row.attack_class} has repair", bool(row.required_repair))
check("D all nine rejected",
      report.attack_count == report.attack_rejection_count == 9)


section("E. Layer and ontology guards")
check("E no global route ontology", not report.global_route_ontology_claimed)
check("E no semantic inference from geometry",
      not report.semantic_equivalence_inferred_from_poset_geometry)
check("E no inferred proof filler", not report.proof_fillers_inferred_from_boundaries)
check("E branch semantics retained", not report.branch_semantics_erased)
check("E metric remains declared data", not report.metric_declared_intrinsic)
check("E state/dual/Cech separate", not report.state_route_cech_layers_identified)
check("E ten promoted claims", len(report.promoted_claims) == 10)
check("E twelve retained nonclaims", len(report.retained_nonclaims) == 12)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F production not imported during reconstruction", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F clean route rows", clean.route_rows[-1] == (4, 16, 24, 36, 0))
check("F clean sign controls", clean.chain_rows == (
    (2, 0, 1), (3, 0, 6), (4, 0, 36)))
check("F clean dependency rows", clean.dependency_rows == (
    ("antichain3", 8, 6, 4), ("V", 5, 2, 1),
    ("forkjoin", 6, 2, 1), ("chain4", 5, 1, 0)))
check("F clean nine counterexamples", all(clean.attack_rejections))
check("F combined verifies", review.verify_work179_independent_review(combined))
check("F eighteen public comparisons", combined.public.comparison_count == 18
      and combined.public.comparison_failures == 0)
check("F public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("G. Formal compilation")
formal_paths = (
    ROOT / "env-lean/EnvLean/RouteCellCore.lean",
    ROOT / "env-lean/EnvLean/ExactFirstPromotion.lean",
    ROOT / report.formal_surface.source_path,
)
formal_source = "\n".join(path.read_text() for path in formal_paths)
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G no proof escape", not escape.search(formal_source))
check("G nineteen declaration anchors", all(
    name.rsplit(".", 1)[-1] in formal_source
    for name in report.formal_surface.declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work179-lean-") as temporary:
    temporary_path = Path(temporary)
    (temporary_path / "EnvLean").mkdir(parents=True, exist_ok=True)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean",
            ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean",
            *package_paths,
        )),
    }
    library_path = ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"),
    ))
    outputs = []
    for source_path in formal_paths:
        output = temporary_path / "EnvLean" / (source_path.stem + ".olean")
        command = [
            str(loader), "--library-path", library_path,
            str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(output), str(source_path),
        ]
        compiled = subprocess.run(
            command, cwd=ROOT, env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        outputs.append((compiled.returncode, output.is_file(), compiled.stdout))
        if compiled.returncode:
            break
    detail = "\n".join(row[2] for row in outputs)
    check("G three Lean modules compile", len(outputs) == 3
          and all(code == 0 and exists for code, exists, _text in outputs), detail)
    check("G compiled proofs contain no sorryAx", "sorryAx" not in detail, detail)


section("H. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"H production rejects mutation {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"H review rejects {label}", rejected)
attack("H corrupt production seal rejected",
       not work.verify_work179_witnessed_route_promotion_report(
           replace(report, digest="0" * 64)))


section("I. Surface and summary")
surface = (ROOT / "work-179.md").read_text()
check("I promotion rule present", "## 2. Exact-first rule" in surface)
check("I eight theorems present", "## 3. Eight promoted theorems" in surface)
check("I two boundaries present", "## 4. Two promoted negative boundaries" in surface)
check("I nine counterexamples present", "## 6. Nine adversarial reconstructions" in surface)
check("I formalization present", "## 8. Formal surface" in surface)
check("I retained nonclaims present", "## 10. Retained nonclaims" in surface)
check("I 33 attacks rejected", ATTACK_PASS == 33, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)


print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
