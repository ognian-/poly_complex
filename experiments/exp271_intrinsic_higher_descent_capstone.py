#!/usr/bin/env python3
"""Experiment 271: Work-256 independent review and publication capstone."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp271 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_cellular_higher_descent_review as review  # noqa: E402
from apoly import intrinsic_higher_descent_capstone as capstone  # noqa: E402


PARENT = "7978022"
REVIEW_HASH = "3b1a6d1fc3b418d0ddff0e931f98458832f1dd1f572a0b598e4af2c5b29a8710"
CAPSTONE_HASH = "4aa59260bcb1e3e414a012e9462463aa8c3133f1f14b9b7ee26abb4f2be07722"
THEORY14 = "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"
LEDGER14 = "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"
THEORY15 = "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"
LEDGER15 = "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"
ATLAS = "67383310f22b217ae5002a5cd55d3e939c958e30ee4f306b82db05317e9f562b"
SCOPE = {
    "apoly/intrinsic_cellular_higher_descent_review.py",
    "apoly/intrinsic_higher_descent_capstone.py",
    "experiments/exp271_intrinsic_higher_descent_capstone.py",
    "theory-15.md", "theorem-ledger-15.json",
    "intrinsic-higher-descent-atlas.md", "work-256.md",
}
PASS = FAIL = REVIEW_ATTACKS = CAPSTONE_ATTACKS = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def review_attack(label, condition):
    global REVIEW_ATTACKS
    check(label, condition); REVIEW_ATTACKS += condition is True


def capstone_attack(label, condition):
    global CAPSTONE_ATTACKS
    check(label, condition); CAPSTONE_ATTACKS += condition is True


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


print("\nA. Fresh intrinsic reconstruction\n---------------------------------")
check("A review source hash", sha(
    "apoly/intrinsic_cellular_higher_descent_review.py") == REVIEW_HASH)
review_source = (ROOT / "apoly/intrinsic_cellular_higher_descent_review.py").read_text()
check("A no campaign relative imports", "from . import" not in review_source)
check("A theorem import is dynamic and delayed", "importlib.import_module" in review_source
      and review_source.index("def _fresh_algebra")
      < review_source.index("def _comparison"))
r = review.self_check()
check("A review identifier/digest", r.identifier == review.WORK256_REVIEW_IDENTIFIER
      and r.digest == review.EXPECTED_REPORT_DIGEST)
check("A review verifies", review.verify_work256_review_report(r))
check("A 28 fresh checks", r.reconstruction_check_count == 28
      and r.reconstruction_failure_count == 0)
check("A 14 theorem comparisons", r.comparison_check_count == 14
      and r.comparison_failure_count == 0)
a, o, l = r.algebra, r.obstruction_coefficient, r.lazy_semantic
check("A oriented chain", a.boundary_squared_zero and a.edge_endpoint_failures == 0)
check("A direct-paste boundary", a.direct_minus_pasted == a.d_h == (-1, -1, 1)
      and a.h_coefficient == -1)
check("A cone/fiber maps", a.cone_chain_failures == a.cone_comparison_failures == 0
      and a.fiber_chain_failures == a.fiber_comparison_failures == 0)
check("A forced H homotopies", a.cone_homotopy_exact
      and a.fiber_homotopy_exact and a.fiber_composition_exact)
review_attack("A rejects wrong H sign", a.wrong_sign_rejected
              and a.wrong_sign_residual == (-2, -2, 2))
check("A obstruction groups", (o.missing_h1, o.primitive_h1, o.doubled_h1)
      == ("Z", "0", "Z/2"))
review_attack("A rejects automatic missing filler", not o.missing_fill)
review_attack("A rejects doubled primitive filler", not o.doubled_single_fill
              and o.doubled_double_fill)
check("A coefficient preservation", o.kronecker_failures == 0
      and o.coefficient_composition_exact)
review_attack("A rejects arbitrary reflection", o.projection_source_class_nonzero
              and o.projection_target_class_zero and not o.arbitrary_reflection)
check("A virtual family", l.ambient_size == 10**12
      and l.virtual_cell_count == 7 * 10**12 and l.ambient_iterations == 0)
check("A lazy closure", l.nested_restriction_exact and l.compatible_union_exact
      and l.intersection_region == ((20, 30),) and l.union_region == ((10, 45),))
review_attack("A rejects conflicting overlap", l.conflict_rejected)
review_attack("A rejects formal history reflection", l.joint_history_admitted_when_supplied
              and not l.formal_face_reflects_history)
review_attack("A rejects metric classification", l.filled_unfilled_skeleton_isometric
              and not l.filled_unfilled_h1_equal)
review_attack("A rejects cheapest incoherent extraction", l.cheapest_incoherent_rejected_by_triple_type)
check("A eight attacks", REVIEW_ATTACKS == 8, REVIEW_ATTACKS)

print("\nB. Read-only no-replay capstone\n-------------------------------")
check("B capstone source hash", sha(
    "apoly/intrinsic_higher_descent_capstone.py") == CAPSTONE_HASH)
capstone_source = (ROOT / "apoly/intrinsic_higher_descent_capstone.py").read_text()
check("B no campaign relative imports", "from . import" not in capstone_source)
check("B no dynamic imports", "importlib" not in capstone_source)
c = capstone.self_check()
check("B capstone identifier/digest", c.identifier == capstone.WORK256_IDENTIFIER
      and c.digest == capstone.EXPECTED_REPORT_DIGEST)
check("B capstone verifies", capstone.verify_work256_capstone_report(c))
check("B thirteen frozen works", c.frozen_work_count == 13)
check("B thirteen sources/narratives/reports", c.frozen_source_count
      == c.frozen_narrative_count == c.report_identifier_count == 13)
check("B exact commit lineage", c.commit_lineage_exact)
check("B zero imports/replays", c.campaign_module_import_count == 0
      and c.predecessor_replay_count == 0)
check("B review frozen", c.review_digest == r.digest)
check("B theorem frozen", c.promoted_theorem_digest == r.theorem_pin[3])
for label, rejected in capstone.focused_attacks(c):
    capstone_attack("B rejects " + label, rejected)
check("B twenty attacks", CAPSTONE_ATTACKS == 20, CAPSTONE_ATTACKS)

print("\nC. Successor publication\n------------------------")
check("C Theory14 immutable", sha("theory-14.md") == THEORY14)
check("C Ledger14 immutable", sha("theorem-ledger-14.json") == LEDGER14)
check("C Theory15 frozen", sha("theory-15.md") == THEORY15)
check("C Ledger15 frozen", sha("theorem-ledger-15.json") == LEDGER15)
check("C atlas frozen", sha("intrinsic-higher-descent-atlas.md") == ATLAS)
p = c.publication
check("C publication pins", p.publication_pins_ok)
check("C theory anchors", p.theory_title_ok and p.theory_anchor_failures == 0)
check("C atlas anchors", p.atlas_title_ok and p.atlas_anchor_failures == 0)
check("C ledger shape", p.ledger_schema == 15 and p.ledger_record_count == 22)
ledger = json.loads((ROOT / "theorem-ledger-15.json").read_text())
ids = {row["id"] for row in ledger["records"]}
predecessor_ids = set()
for path in ROOT.glob("theorem-ledger-*.json"):
    if path.name == "theorem-ledger-15.json":
        continue
    predecessor_ids.update(row["id"]
                           for row in json.loads(path.read_text())["records"])
check("C unique record ids", len(ids) == len(ledger["records"]))
check("C dependencies resolve", all(dep in ids | predecessor_ids
      for row in ledger["records"] for dep in row["dependencies"]))
check("C statuses typed", {row["status"] for row in ledger["records"]}
      <= set(ledger["status_vocabulary"]))
check("C artifacts exist", all((ROOT / path).exists()
      for row in ledger["records"] for path in row["artifacts"]))
check("C status profile", p.ledger_status_profile
      == (("computed", 5), ("definition", 2), ("proved", 8), ("refuted", 7)))

print("\nD. Scope and final discipline\n-----------------------------")
check("D parent Work255", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("D exact seven-file scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("D eight synthesis points", len(c.synthesis) == 8)
check("D eight frontier probes", len(c.next_frontier) == 8)
check("D ten nonclaims", len(c.nonclaims) == 10)
check("D no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; "
      f"{REVIEW_ATTACKS} review and {CAPSTONE_ATTACKS} capstone attacks rejected")
if FAIL:
    raise SystemExit(1)
