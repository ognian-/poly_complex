#!/usr/bin/env python3
"""Experiment 229: Work-214 typed resolution base-change theorem gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp229 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import typed_resolution_base_change_theorem as work  # noqa: E402


PARENT = "2d627726cf16ba1ba8f539f77ecc1337c79a167b"
SOURCE_HASH = "eaa4070985d2a32561dca53106140b404de520f7262b834236d2c0714d732674"
SCOPE = {
    "apoly/typed_resolution_base_change_theorem.py",
    "experiments/exp229_typed_resolution_base_change_theorem.py",
    "work-214.md",
}
IMMUTABLE = {
    "theory-11.md": "6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d",
    "theorem-ledger-11.json": "19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd",
}
PASS = FAIL = ATTACK_PASS = 0


def section(label):
    print("\n" + label + "\n" + "-" * len(label))


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work214_base_change_theorem_report()

section("A. Frozen theorem report")
check("A source hash", sha("apoly/typed_resolution_base_change_theorem.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK214_IDENTIFIER)
check("A verifies", work.verify_work214_base_change_theorem_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A five pins", len(report.source_pins) == 5)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Generic typed statements")
strict, retract = report.strict_theorem, report.retract_theorem
check("B two constructors", report.generic_constructor_count == 2)
check("B strict generic", strict.generic_over_all_finite_free_z_chain_complexes)
check("B retract generic", retract.generic_over_all_finite_free_z_chain_complexes)
check("B strict hypotheses/conclusions", (len(strict.hypotheses), len(strict.conclusions))
      == (4, 2))
check("B retract hypotheses/conclusions", (len(retract.hypotheses), len(retract.conclusions))
      == (5, 2))
check("B no semantic inference", not strict.semantic_fields_inferred
      and not retract.semantic_fields_inferred)
check("B kernel and cone named", all("kernel" in item or "mapping cone" in item
      for item in strict.conclusions + retract.conclusions))

section("C. Independent witnesses")
s = report.strict_eml_instance
check("C strict EML admitted", s.admitted)
check("C strict hypotheses exact", not any((s.chain_complex_failures,
      s.chain_map_failures, s.inverse_failures, s.square_failures)))
check("C strict kernel isomorphism", s.kernel_ranks_top == s.kernel_ranks_bottom
      == (2, 3, 1) and not s.kernel_map_failures and not s.kernel_inverse_failures)
check("C strict cone isomorphism", s.cone_ranks_top == s.cone_ranks_bottom
      == (3, 7, 5, 1) and not s.cone_map_failures and not s.cone_inverse_failures)
r = report.retract_factor_instance
check("C factor retract admitted", r.admitted and not r.hypothesis_failures)
check("C factor kernel retract", (r.kernel_ranks_coarse, r.kernel_ranks_refined)
      == ((2, 2), (4, 4)) and not any((r.kernel_restriction_failures,
      r.kernel_left_inverse_failures, r.kernel_homotopy_failures)))
check("C factor cone retract", (r.cone_ranks_coarse, r.cone_ranks_refined)
      == ((2, 5, 3), (3, 9, 6)) and not any((r.cone_restriction_failures,
      r.cone_left_inverse_failures, r.cone_homotopy_failures)))
check("C independent sectors", report.independent_sector_count == 2)

section("D. Lazy interacting corollary")
i = report.indexed_corollary
check("D ten observations/applications", (i.observation_count,
      i.theorem_applications, i.theorem_failures) == (10, 10, 0))
check("D every observation closed", i.boundary_closed_observations == 10)
check("D bounded materialization", i.maximum_materialized_cells == 164)
check("D no ambient enumeration", i.ambient_iterations == 0 and 10**12 in i.ambient_sizes)
check("D translation naturality", i.translation_naturality_checks > 0
      and i.translation_naturality_failures == 0)
check("D empty unit case", i.empty_observation_is_unit_case)
check("D application census", report.indexed_application_count == 10)

section("E. Falsification and restraint")
check("E four falsifiers", len(report.falsifiers) == 4)
for row in report.falsifiers:
    check("E constructor rejects " + row.identifier, row.theorem_constructor_rejects)
    check("E reopening datum " + row.identifier, bool(row.reopening_datum))
check("E controls open", not any(asdict(report.controls).values()))
check("E four discoveries/eight nonclaims", (len(report.discoveries),
      len(report.nonclaims)) == (4, 8))
for label, rejected in work.focused_attacks(report):
    attack("E rejects " + label, rejected)
check("E fifteen attacks", ATTACK_PASS == 15)

section("F. Descent and exact scope")
check("F descends Work213", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
for path, expected in IMMUTABLE.items():
    check("F immutable " + path, sha(path) == expected)
check("F no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
