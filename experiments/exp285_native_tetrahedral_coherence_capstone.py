#!/usr/bin/env python3
"""Experiment 285: Work-270 independent review and read-only capstone."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp285 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import native_tetrahedral_coherence_capstone as capstone  # noqa: E402
from apoly import native_tetrahedral_coherence_review as review  # noqa: E402


PARENT = "f59c825"
REVIEW_HASH = "7f4d74c860b94b8bc763090fef28e36b4d9b7d778c6bdc547a69fc0c828074ca"
CAPSTONE_HASH = "53bf6a4cd63889b21dfc50c2df09023891eaaab7186d1b93ec1297eae2ecbe79"
PUBLICATION_HASHES = {
    "theory-16.md": "77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c",
    "theorem-ledger-16.json": "ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde",
    "tetrahedral-coherence-atlas.md": "84bd216223596fea4a1110152d55d08847f3e19c9e220277095fc2c903268dd8",
}
SCOPE = {
    "apoly/native_tetrahedral_coherence_review.py",
    "apoly/native_tetrahedral_coherence_capstone.py",
    "theory-16.md",
    "theorem-ledger-16.json",
    "tetrahedral-coherence-atlas.md",
    "experiments/exp285_native_tetrahedral_coherence_capstone.py",
    "work-270.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


rr = review.self_check(); cr = capstone.self_check()
c, o, t, s, comparison = (rr.graded_cellular, rr.obstruction_coefficient,
                            rr.taylor, rr.semantic_operational, rr.comparison)
p = cr.publication
print("\nA. Independent review identity\n------------------------------")
check("review source hash", sha("apoly/native_tetrahedral_coherence_review.py") == REVIEW_HASH)
check("review identifier", rr.identifier == review.WORK270_REVIEW_IDENTIFIER)
check("review digest", rr.digest == review.EXPECTED_REPORT_DIGEST)
check("review verifies", review.verify_work270_review_report(rr))
check("theorem pin", rr.theorem_pin == review.THEOREM_PIN)
check("independent sealed first", comparison.theorem_absent_before_independent_seal
      and comparison.theorem_imported_after_independent_seal)
check("43 fresh checks", rr.reconstruction_check_count == 43
      and rr.reconstruction_failure_count == 0)
check("24 comparisons", rr.comparison_check_count == 24
      and rr.comparison_failure_count == 0)
check("theorem comparison verifies", comparison.theorem_identifier_matches
      and comparison.theorem_digest_matches and comparison.theorem_verifies)

print("\nB. Fresh graded cellular reconstruction\n----------------------------------------")
check("chain ranks", c.ranks == (4, 6, 4, 1))
check("boundary ranks", c.boundary_ranks == (3, 3, 1))
check("boundary squared", c.boundary_squared_zero)
check("six endpoints", c.endpoint_checks == 6 and c.endpoint_failures == 0)
check("four faces", c.face_checks == 4 and c.face_failures == 0)
check("graded formulas", c.formulas
      == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd"))
check("delta squared fixtures", c.delta_squared_checks == 3
      and c.delta_squared_failures == 0)
check("wrong parity attacks", c.wrong_parities_rejected
      and all(any(row) for row in c.wrong_parity_residual_ranks))
check("H shell", c.h_shell == (1, -1, 1, -1))
check("native K", c.k_coordinate == -1 and c.d_k == c.h_shell)
check("wrong K", c.wrong_k_residual == (2, -2, 2, -2))
check("shell H2", c.shell_h2_rank == 1)
check("filled homology", c.filled_homology == (1, 0, 0, 0))
check("Stokes", c.stokes_value == -4)

print("\nC. Fresh obstruction and coefficients\n-------------------------------------")
check("multiplicity set", o.attachment_multiplicities == (0, 1, 2, 3, 5))
check("Z/m groups", o.h2_groups == ("Z", "0", "Z/2", "Z/3", "Z/5"))
check("primitive shell", o.primitive_shell == (-1, 1, -1, 1))
check("mod2", o.mod2_h2_h3 == (1, 1))
check("mod3", o.mod3_h2_h3 == (0, 0))
check("six naturality checks", o.naturality_checks == 6 and o.naturality_failures == 0)
check("kernel witness", o.kernel_vector == (0, 1))
check("projection kills class", o.source_class_nonzero and o.target_class_zero)
check("reflection rejected", not o.arbitrary_reflection)

print("\nD. Fresh Taylor reconstruction\n------------------------------")
check("Taylor ring/ranks", t.ring == "Z[x0,x1,x2,x3]"
      and t.ranks == (1, 4, 6, 4, 1))
check("Taylor square zero", t.square_zero_checks == 3 and t.square_zero_failures == 0)
check("Taylor volume", t.volume_boundary == ("-x3", "x2", "-x1", "x0"))
check("unweighted attack", t.unweighted_residual_nonzero_count > 0)
check("specialization", t.specialization_checks == 3 and t.specialization_failures == 0)
check("killed polynomial", t.killed_polynomial == "x0 - x1")
check("nonreflection", not t.specialization_reflects)

print("\nE. Fresh semantic and operational reconstruction\n------------------------------------------------")
check("branch potentials", s.branch_potentials == (0, 1, -1, 2))
check("branch transitions", s.branch_transitions == (1, -1, 2, -2, 1, 3))
check("strict branch faces", s.branch_face_defects == (0, 0, 0, 0))
check("strict branch volume", s.branch_volume_defect == 0)
check("no ordinary EML H/K", not s.nonzero_native_eml_h and not s.nonzero_native_eml_k)
check("monodromy face", s.monodromy_face_defect == (1, 1, 0, 0))
check("monodromy closed", s.monodromy_volume_defect == 0)
check("winding obstructs", s.winding_obstructs_face_lift)
check("history boundary", s.history_boundary == (-1, 1, -1, 1))
check("history boundary squared", s.history_boundary_squared_zero)
check("history admission", s.history_native_when_supplied
      and not s.formal_k_reflects_history)
check("virtual scale", s.virtual_family_size == 15 * 10**12
      and s.schema_count == 4 and s.ambient_iterations == 0)
check("boundary-isometric", s.shell_fill_boundary_geometry_equal)
check("shell/fill H2", (s.shell_h2_rank, s.fill_h2_rank) == (1, 0))
check("no metric classifier", not s.metric_classifies_k)
check("schedule legality", s.schedule_interchange_legal and not s.phase_reversal_legal)
check("rewrite cube", s.rewrite_cube_counts == (8, 12, 6, 1)
      and s.rewrite_orderings == 6 and s.rewrite_unique_endpoints == 1)
check("typed extraction", s.admitted_k_eligible == ("admitted-k",)
      and s.typing_before_cost)
check("review controls", not any(getattr(rr.controls, name)
      for name in rr.controls.__dataclass_fields__ if name != "digest"))

print("\nF. Read-only capstone\n--------------------")
check("capstone source hash", sha("apoly/native_tetrahedral_coherence_capstone.py")
      == CAPSTONE_HASH)
check("capstone identifier", cr.identifier == capstone.WORK270_IDENTIFIER)
check("capstone digest", cr.digest == capstone.EXPECTED_REPORT_DIGEST)
check("capstone verifies", capstone.verify_work270_capstone_report(cr))
check("thirteen frozen works", cr.frozen_work_count == 13
      and tuple(x.work for x in cr.frozen_works) == tuple(range(257, 270)))
check("source pins", cr.source_pins_ok)
check("narrative pins", cr.narrative_pins_ok)
check("report identifiers", cr.report_identifier_count == 13)
check("linear commit lineage", cr.commit_lineage_exact)
check("review/theorem pins", cr.review_source_pin_ok and cr.theorem_source_pin_ok)
check("zero imports/replays", cr.campaign_module_import_count == 0
      and cr.predecessor_replay_count == 0)
attacks = capstone.focused_attacks(cr)
for label, ok in attacks:
    check("attack: " + label, ok)
check("capstone controls", not any(getattr(cr.controls, name)
      for name in cr.controls.__dataclass_fields__ if name != "digest"))

print("\nG. Publications\n---------------")
for path, expected in PUBLICATION_HASHES.items():
    check(path + " hash", sha(path) == expected)
check("immutable predecessor", p.immutable_pins_ok)
check("publication pins", p.publication_pins_ok)
check("theory title/anchors", p.theory_title_ok and p.theory_anchor_checks == 10
      and p.theory_anchor_failures == 0)
check("atlas title/anchors", p.atlas_title_ok and p.atlas_anchor_checks == 13
      and p.atlas_anchor_failures == 0)
check("ledger schema/count", p.ledger_schema == 16 and p.ledger_record_count == 26)
check("ledger unique/dependencies", p.ledger_unique_ids and p.ledger_dependencies_resolve)
check("ledger artifacts", p.ledger_artifacts_exist)
check("ledger profile", p.ledger_status_profile
      == (("computed", 5), ("definition", 2), ("proved", 11), ("refuted", 8)))
ledger = json.loads((ROOT / "theorem-ledger-16.json").read_text())
check("ledger governing rule", ledger["governing_rule"] == "freeze evidence, not ontology")
check("theory additive", sha("theory-15.md")
      == "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847")
check("ledger additive", sha("theorem-ledger-15.json")
      == "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e")

print("\nH. Commit scope\n---------------")
check("parent Work269", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
