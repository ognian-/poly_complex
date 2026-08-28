#!/usr/bin/env python3
"""Experiment 218: Work-203 independent promotion release gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 1:
    raise SystemExit("exp218 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import interaction_exact_promotion as production  # noqa: E402
from apoly import interaction_exact_promotion_review as review  # noqa: E402

PARENT = "b432a7a5483112e169eba00558de7da90a941d24"
PRODUCTION_HASH = "21591a3c6ccc5a5b655d513b1865a96b57bc32b816754a47f5155f9c081478b5"
REVIEW_HASH = "c3a0e3687ee511b1d5067996712505d414fcc6cd7dc969104e4b1838a0f99c68"
LEAN_HASH = "f50551be879750a30bbaaca3831dd4d07a8300e9e5d249881a6f6af719e922fb"
SCOPE = {
    "apoly/interaction_exact_promotion.py",
    "apoly/interaction_exact_promotion_review.py",
    "experiments/exp218_interaction_exact_promotion.py",
    "work-203.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(label: str) -> None:
    print("\n" + label + "\n" + "-" * len(label))


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: bool) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args: str) -> str:
    completed = subprocess.run(
        ("git", *args), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return completed.stdout.strip() if completed.returncode == 0 else ""


section("A. Frozen production artifact")
p = production.build_work203_interaction_exact_promotion_report()
check("A production source hash", sha("apoly/interaction_exact_promotion.py")
      == PRODUCTION_HASH, sha("apoly/interaction_exact_promotion.py"))
check("A production identifier", p.identifier == production.WORK203_IDENTIFIER)
check("A production verifies",
      production.verify_work203_interaction_exact_promotion_report(p))
check("A production digest", p.digest == production.EXPECTED_REPORT_DIGEST)
check("A eight evidence pins", len(p.source_pins) == 8)
for path, expected in p.source_pins:
    check("A pin " + path, sha(path) == expected, sha(path))
check("A Work202 anchor", p.work202_identifier
      == "Coh_poly/work202-diagonal-occurrence-fold/v1"
      and p.work202_digest
      == "c5a8d76ebcf9b8d99f2cff13ed3da03225010ac7ca2e17dcc812ec9e0c8a29c9")

section("B. Clean-room reconstruction")
c = review.build_clean_room_review()
check("B review source hash", sha("apoly/interaction_exact_promotion_review.py")
      == REVIEW_HASH, sha("apoly/interaction_exact_promotion_review.py"))
check("B clean verifies", review.verify_clean_room_review(c))
check("B clean digest", c.digest == review.EXPECTED_CLEAN_DIGEST)
check("B no conclusions imported", not c.production_module_imported
      and not c.work202_module_imported)
review_source = (ROOT / "apoly/interaction_exact_promotion_review.py").read_text()
clean_prefix = review_source.split("def review_public_artifacts", 1)[0]
check("B public imports occur after clean builder",
      "from . import diagonal_occurrence_fold" not in clean_prefix
      and "from . import interaction_exact_promotion" not in clean_prefix)
check("B exact count vector", (
    c.factor_value_checks, c.factor_tangent_checks, c.factor_norm_checks,
    c.eml_symbolic_checks, c.contraction_identity_checks,
    c.bounded_reindex_checks, c.total_failures,
) == (125, 15625, 125, 27, 6, 238, 0))
check("B five reconstructed laws", tuple(row.identifier for row in c.laws) == (
    "diagonal-value", "diagonal-tangent", "diagonal-norm",
    "contracted-kernel-fold", "lazy-pointwise-lift"))
check("B two independent sectors per law", all(
    row.exact and row.positive_sector_count == 2
    and row.minimal_falsifier_count == 2 for row in c.laws))

section("C. Exact promotion surface")
check("C seven shared typed hypotheses", len(p.shared_hypotheses) == 7
      and all(row.literally_same_typed_role for row in p.shared_hypotheses))
check("C five laws promoted", p.promoted_law_count == 5
      and all(row.promoted for row in p.promoted_laws))
check("C ten positive instances", p.evidence_instance_count == 10
      and p.positive_instance_failure_count == 0)
check("C every law has positive and falsifying witnesses", all(
    all(item.positive_witness and item.minimal_falsifier for item in row.evidence)
    for row in p.promoted_laws))
check("C carrier identity not required", all(
    not row.generic_carrier_identification_required for row in p.promoted_laws))
check("C eleven formal anchors", p.formal_anchor_count == 11)
check("C production did not preclaim review",
      p.review_status == "awaiting-independent-review")

section("D. Retained boundaries")
expected_boundaries = {
    "totalization-ontology", "branch-erasure", "proof-from-semantics",
    "valuation-completeness", "mapping-cone-conflation",
    "canonical-metric-cost", "ambient-enumeration", "forced-equivalence",
    "cost-law-lift",
}
check("D nine production boundaries", {row.identifier for row in p.retained_boundaries}
      == expected_boundaries)
check("D nine independent rejections", {row.identifier for row in c.boundaries}
      == expected_boundaries and all(row.claim_rejected for row in c.boundaries))
check("D all reopening data retained", all(row.reopening_datum
      for row in (*p.retained_boundaries, *c.boundaries)))
check("D production controls open", not any(asdict(p.controls).values()))

section("E. Independent public comparison")
r = review.review_public_artifacts(c)
check("E combined review verifies", review.verify_work203_independent_review(r))
check("E public digest", r.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("E combined digest", r.digest == review.EXPECTED_COMBINED_DIGEST)
check("E twelve comparison rows", len(r.public.comparison_rows) == 12
      and all(value for _label, value in r.public.comparison_rows))
check("E production attacks independently replayed",
      len(r.public.production_attacks) == 14 and all(r.public.production_attacks))
check("E promotions match clean reconstruction",
      r.public.all_promotions_match_clean_reconstruction)
check("E boundaries match clean audit", r.public.all_boundaries_match_clean_audit)
check("E release recommended", r.independent_reconstruction_passed
      and r.public_comparison_passed and r.release_recommended)

section("F. Formal anchor remains valid")
lean_path = "env-lean/EnvLean/DiagonalOccurrenceFold.lean"
lean_source = (ROOT / lean_path).read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("F Lean source hash", sha(lean_path) == LEAN_HASH, sha(lean_path))
check("F no proof escape", not escape.search(lean_source))
lean_bin = Path("/home/ogi-agent/.local/lean-4.33.0/bin")
lean_root = lean_bin.parent
glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work203-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/DiagonalOccurrenceFold.olean"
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
            str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(ROOT / lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    check("F Lean compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)

section("G. Adversarial controls")
for label, rejected in production.focused_attacks(p):
    attack("G production rejects " + label, rejected)
for label, rejected in review.focused_attacks(r):
    attack("G reviewer rejects " + label, rejected)
check("G attack count", ATTACK_PASS == 22, ATTACK_PASS)

section("H. Lineage and exact scope")
check("H descends Work202", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT,
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("H exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("H report exists", (ROOT / "work-203.md").is_file())
check("H immutable Theory/Ledger10",
      not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("H no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
