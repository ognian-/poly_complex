#!/usr/bin/env python3
"""Experiment 230: Work-215 independent reconstruction release gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp230 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import typed_resolution_base_change_review as work  # noqa: E402


PARENT = "cc1325e2c57549d302e2d537ffa372db2441b112"
SOURCE_HASH = "ab46996dbc9e84b2f6492dcc4ae61ecdfa825ebdd307b2d8d8100abfb121c266"
PUBLIC_NAME = "apoly.typed_resolution_base_change_theorem"
SCOPE = {
    "apoly/typed_resolution_base_change_review.py",
    "experiments/exp230_typed_resolution_base_change_review.py",
    "work-215.md",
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


section("A. Clean phase before public import")
check("A public initially absent", PUBLIC_NAME not in sys.modules)
clean = work.build_clean_review()
check("A public remains absent", PUBLIC_NAME not in sys.modules)
check("A source hash", sha("apoly/typed_resolution_base_change_review.py") == SOURCE_HASH)
check("A clean identifier", clean.identifier == work.REVIEW_IDENTIFIER + "/clean")
check("A clean verifies", work.verify_clean_review(clean))
check("A clean digest", clean.digest == work.EXPECTED_CLEAN_DIGEST)
check("A clean flag", not clean.production_imported and not clean.ontology_promoted)

section("B. Generic derivation")
g = clean.generic
check("B derivation exact", g.derivation_checks == 6 and not g.derivation_failures)
check("B three strict cone blocks", g.strict_cone_block_obligations
      == ("d_shared S=S d_shared", "G R=S F", "d_rich R=R d_rich"))
check("B kernel needs I/P/H", len(g.retract_kernel_reductions) == 4)
check("B off-diagonal obstruction", g.retract_cone_off_diagonal
      == "H_shared G-G H_rich")
check("B forced shifted sign", g.shifted_source_sign == -1
      and g.retract_cone_diagonal == "diag(H_shared,-H_rich)")
check("B hypotheses separate", len(g.hypothesis_classes_kept_separate) == 6)

section("C. Independent strict reconstruction")
s = clean.strict
check("C all hypotheses", s.hypothesis_checks > 0 and not s.hypothesis_failures)
check("C kernel ranks", s.kernel_ranks_displayed == s.kernel_ranks_split == (2, 3, 1))
check("C kernel isomorphism", not s.kernel_chain_failures
      and not s.kernel_inverse_failures)
check("C cone ranks", s.cone_ranks_displayed == s.cone_ranks_split == (3, 7, 5, 1))
check("C cone isomorphism", not s.cone_chain_failures and not s.cone_inverse_failures)
check("C independent bad automorphism", s.noncommuting_automorphism_is_chain_iso)
check("C exact defect", s.noncommuting_defect_ranks == (1, 1, 0)
      and s.weakened_square_rejected)

section("D. Independent retract reconstruction")
r = clean.retract
check("D all hypotheses", r.metrics.hypothesis_checks > 0
      and not r.metrics.hypothesis_failures)
check("D kernel ranks", (r.metrics.kernel_ranks_coarse,
      r.metrics.kernel_ranks_refined) == ((2, 2), (4, 4)))
check("D kernel retract", r.metrics.kernel_checks > 0 and not r.metrics.kernel_failures)
check("D cone ranks", (r.metrics.cone_ranks_coarse,
      r.metrics.cone_ranks_refined) == ((2, 5, 3), (3, 9, 6)))
check("D cone retract", r.metrics.cone_checks > 0 and not r.metrics.cone_failures)
check("D minus sign succeeds", r.minus_sign_works)
check("D plus sign fails twice", r.plus_sign_fails
      and r.metrics.plus_sign_homotopy_failures == 2)

section("E. Independent indexed sample")
i = clean.indexed
check("E two observations", (i.observation_count, i.theorem_applications,
      i.theorem_failures) == (2, 2, 0))
check("E adjacent and trillion", i.ambient_sizes == (8, 10**12))
check("E closure", i.boundary_closed_observations == 2)
check("E actual shared rows", (i.adjacent_source_shared_rows,
      i.adjacent_target_shared_rows) == (2, 2))
check("E interaction changes H0", (i.interacting_source_h0, i.copied_source_h0,
      i.interacting_target_h0, i.copied_target_h0) == (1, 2, 1, 2))
check("E missing halo rejected", i.missing_halo_state == 4
      and not i.naive_observation_is_subcomplex)
check("E lazy", i.maximum_materialized_cells == 76 and not i.ambient_iterations)

section("F. Public comparison only after clean seal")
public = work.review_public_artifacts(clean)
check("F public now imported", PUBLIC_NAME in sys.modules)
check("F comparison verifies", work.verify_public_comparison(public))
check("F public digest", public.digest == work.EXPECTED_PUBLIC_DIGEST)
check("F production source/report", public.production_sha256 == work.PUBLIC_MODULE_SHA256
      and public.production_report_digest == work.PUBLIC_REPORT_DIGEST)
check("F ten literal matches", len(public.comparison_rows) == 10
      and all(value for _label, value in public.comparison_rows))
check("F public fifteen attacks", len(public.public_attack_rows) == 15
      and all(value for _label, value in public.public_attack_rows))

section("G. Bounded promotion")
report = work.build_work215_review()
check("G combined verifies", work.verify_work215_review(report))
check("G combined digest", report.digest == work.EXPECTED_COMBINED_DIGEST)
p = report.promotion
check("G promote bounded theorem", p.disposition == "promote-bounded-theorem")
check("G two witnesses", len(p.independent_witnesses) == 2)
check("G six mandatory hypotheses", len(p.mandatory_hypotheses) == 6)
check("G eight exclusions", len(p.excluded_claims) == 8)
check("G evidence not ontology", "ontolog" in p.freeze_rule)
for label, rejected in work.focused_attacks(report):
    attack("G rejects " + label, rejected)
check("G thirteen attacks", ATTACK_PASS == 13)

section("H. Descent and exact scope")
check("H descends Work214", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("H exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
for path, expected in IMMUTABLE.items():
    check("H immutable " + path, sha(path) == expected)
check("H no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
