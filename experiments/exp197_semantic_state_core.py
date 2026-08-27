#!/usr/bin/env python3
"""Experiment 197: Work-182 semantic-state core release gate."""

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
    raise SystemExit("exp197 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import semantic_state_core as work  # noqa: E402


ROOT_COMMIT = "2ce3e31"
EXPECTED_SOURCE_HASH = "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a"
EXPECTED_FORMAL_HASH = "fd6e70ff3ceab51f9dc52e5ea14bc3e74047e38bc3d08cb3085689de59268f0c"
EXPECTED_SCOPE = {
    "apoly/semantic_state_core.py",
    "env-lean/EnvLean/SemanticStateCore.lean",
    "experiments/exp197_semantic_state_core.py",
    "work-182.md",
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


report = work.build_work182_semantic_state_core_report()

section("A. Frozen theorem surface")
source_hash = hashlib.sha256((ROOT / "apoly/semantic_state_core.py").read_bytes()).hexdigest()
formal_hash = hashlib.sha256((ROOT / report.formal.path).read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A formal hash", formal_hash == EXPECTED_FORMAL_HASH, formal_hash)
check("A report verifies", work.verify_work182_semantic_state_core_report(report))
check("A identifier exact", report.identifier == work.WORK182_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A two narrow pins", len(report.source_pins) == 2)

section("B. Poset route screen")
check("B dimensions zero through five", tuple(row.size for row in report.poset_census)
      == (0, 1, 2, 3, 4, 5))
check("B natural relation counts", tuple(row.natural_relation_count
      for row in report.poset_census) == (1, 1, 2, 7, 40, 357))
check("B ideal totals", tuple(row.ideal_count_total for row in report.poset_census)
      == (1, 2, 7, 40, 357, 4824))
check("B interval totals", tuple(row.interval_count for row in report.poset_census)
      == (1, 3, 15, 119, 1447, 26286))
check("B route totals", tuple(row.route_occurrence_count for row in report.poset_census)
      == (1, 3, 16, 146, 2229, 56140))
check("B swap-edge totals", tuple(row.adjacent_swap_edge_count
      for row in report.poset_census) == (0, 0, 1, 28, 876, 37418))
check("B every interval connected", all(
    row.disconnected_interval_count == 0 for row in report.poset_census
))
check("B isomorphism-class-complete screen", report.isomorphism_class_complete_through_bound)

section("C. Semantic extension examples")
check("C Boolean ideal counts", tuple(row.ideal_count for row in report.positive_diagrams)
      == (1, 2, 4, 8, 16, 32))
check("C factorial route counts", tuple(row.route_count for row in report.positive_diagrams)
      == (1, 1, 2, 6, 24, 120))
check("C all local diamonds", all(
    row.local_failure_count == 0 for row in report.positive_diagrams
))
check("C endpoint extension", all(
    row.extension_failure_count == 0 for row in report.positive_diagrams
))
check("C identity and composition", all(
    row.functor_failure_count == 0 for row in report.positive_diagrams
))
check("C nontrivial diamond counts", tuple(row.local_diamond_count
      for row in report.positive_diagrams) == (0, 0, 1, 6, 24, 80))

section("D. Minimal counterexamples")
counter = report.counterexamples
check("D broken diagram remains typed", counter.broken_diagram_valid)
check("D one broken local diamond", counter.broken_local_failures == 1)
check("D one broken extension interval", counter.broken_extension_failures == 1)
check("D guard diagram remains typed", counter.guard_diagram_valid)
check("D guard mismatch detected locally", counter.guard_local_failures == 1)
check("D guard mismatch blocks extension", counter.guard_extension_failures == 1)
check("D common-domain values agree", counter.guard_common_domain_agrees)
check("D exact domains differ", counter.guard_exact_domains_differ)
check("D ill-typed arrow rejected", counter.ill_typed_diagram_rejected)

section("E. Generic theorem boundary")
check("E theorem statement exact", "extend uniquely" in report.theorem_statement)
check("E converse statement exact", "restricts" in report.converse_statement)
check("E no universal target", report.universal_target_claimed is False)
check("E no proof cell inferred", report.proof_cell_inferred is False)
check("E seven retained nonclaims", len(report.nonclaims) == 7)

section("F. Formal compilation")
formal_source = (ROOT / report.formal.path).read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("F no proof escape", not escape.search(formal_source))
check("F theorem anchors", all(
    name in formal_source for name in report.formal.theorem_names
))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work182-lean-") as temporary:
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
    output = temporary_path / "EnvLean/SemanticStateCore.olean"
    compiled = subprocess.run([
        str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )), str(lean_bin / "lean"), "-DwarningAsError=true", "-o",
        str(output), str(ROOT / report.formal.path),
    ], cwd=ROOT, env=environment, text=True,
       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("F Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)
    check("F compiled output has no sorryAx", "sorryAx" not in compiled.stdout,
          compiled.stdout)

section("G. Mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"G rejects {label}", rejected)
attack("G corrupt seal rejected", not work.verify_work182_semantic_state_core_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("H. Lineage and scope")
check("H rooted at Work 181", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("H exact Work-182 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("H Work report present", (ROOT / "work-182.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
