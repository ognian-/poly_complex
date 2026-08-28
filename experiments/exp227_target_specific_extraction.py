#!/usr/bin/env python3
"""Experiment 227: Work-212 target-specific extraction release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp227 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import target_specific_extraction as work  # noqa: E402

PARENT = "0b447de101e9efc842e04b6a3bff53862b30003d"
SOURCE_HASH = "25ba3d6f5b2546b6bd1c472cb4a8e8b9526be2c5e295c0c362325554cc2e4e3d"
SCOPE = {"apoly/target_specific_extraction.py",
         "experiments/exp227_target_specific_extraction.py", "work-212.md"}
PASS = FAIL = ATTACK_PASS = 0


def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""


r = work.build_work212_target_specific_extraction_report()
section("A. Frozen exact certificate")
check("A source hash", sha("apoly/target_specific_extraction.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK212_IDENTIFIER)
check("A verifies", work.verify_work212_target_specific_extraction_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(r.source_pins) == 4)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
c = r.semantic_certificate
check("A guarded domain", c.domain == "x in RR; u=exp(x)>0")
check("A normalized value", c.normalized_formula == "exp(exp(x))-x")
check("A normalized derivative", c.normalized_derivative
      == "exp(exp(x))*exp(x)-1")
check("A four symbolic checks", (c.symbolic_checks, c.symbolic_failures) == (4, 0))
check("A fifty samples", (c.sampled_value_checks, c.sampled_value_failures,
      c.sampled_derivative_checks, c.sampled_derivative_failures) == (25, 0, 25, 0))
check("A chain square anchored", c.displayed_chain_ranks == c.split_chain_ranks
      == (5, 5, 1) and c.target_chain_ranks == (3, 2, 0)
      and c.fold_square_failures == 0)
check("A no state equivalence", not c.occurrence_state_equivalence_claimed)

section("B. Candidate resources")
d, s = r.candidates
check("B candidate order", (d.identifier, s.identifier)
      == ("eml-displayed", "eml-shared"))
check("B primitive tradeoff", (d.primitive_cells, s.primitive_cells) == (3, 2))
check("B fanout tradeoff", (d.fanout_materializations,
      s.fanout_materializations) == (0, 1))
check("B equal depth", d.critical_path == s.critical_path == 2)
check("B displayed retains occurrences", d.occurrence_difference_retained
      and d.diamond_token_retained)
check("B shared loses occurrences", not s.occurrence_difference_retained
      and not s.diamond_token_retained)
check("B same exact certificate", d.output_certificate == s.output_certificate
      == c.identifier and d.tangent_certificate == s.tangent_certificate == c.identifier)

section("C. Opposite extractions")
check("C two declared algebras", tuple(row.identifier for row in r.cost_algebras)
      == ("compute-dominant", "fanout-dominant"))
check("C costs noncanonical", all(not row.canonical_from_semantics
      for row in r.cost_algebras))
check("C compute scores", r.extractions[0].candidate_scores
      == (("eml-displayed", 30), ("eml-shared", 21)))
check("C compute winner", r.extractions[0].winner == "eml-shared")
check("C fanout scores", r.extractions[1].candidate_scores
      == (("eml-displayed", 3), ("eml-shared", 6)))
check("C fanout winner", r.extractions[1].winner == "eml-displayed")
check("C winners not semantic", all(not row.winner_intrinsic_to_semantics
      for row in r.extractions))
p = r.pareto
check("C Pareto vectors", p.displayed_vector == (3, 0)
      and p.shared_vector == (2, 1))
check("C neither dominates", not p.displayed_dominates_shared
      and not p.shared_dominates_displayed)
check("C both frontier", p.frontier == ("eml-displayed", "eml-shared")
      and p.opposite_scalar_winners and not p.one_global_winner)

section("D. Type-directed observer")
output, audit = r.observer_queries
check("D output admits both", output.admitted_candidates
      == ("eml-displayed", "eml-shared"))
check("D audit admits displayed", audit.admitted_candidates == ("eml-displayed",))
check("D audit rejects shared", audit.rejected_candidates == ("eml-shared",)
      and "uL-uR" in audit.rejection_reasons[0][1])
check("D typing before cost", audit.cost_extraction_applied_after_typing)

section("E. Honest e-graph baseline")
g = r.egraph_baseline
check("E seven nodes", g.node_count == 7 and len(g.node_names) == 7)
check("E two rules/one guard", len(g.rewrite_rules) == 2
      and g.guarded_rule_count == 1)
check("E saturation census", (g.explicit_rule_applications,
      g.congruence_merges, g.final_eclass_count) == (2, 1, 4))
check("E scalar normal form reached", g.macro_and_normal_form_same_class
      and g.extracted_scalar_term == "exp(exp(x))-x")
check("E identical subterm shared", g.identical_subterm_class_shared)
check("E no invented kernel", not g.occurrence_kernel_token_retained
      and not g.chain_resolution_retained)
check("E no superiority", not g.baseline_claimed_superior)
u = r.unguarded_complex_control
check("E complex counterexample", u.input == "x=2*pi*i"
      and not u.identity_holds and u.guarded_real_rule_required)

section("F. Controls, attacks, and scope")
check("F campaign counts", (r.exact_certificate_count,
      r.opposite_winner_count, r.bounded_baseline_count) == (1, 2, 1))
check("F discoveries/nonclaims", len(r.discoveries) == 5 and len(r.nonclaims) == 8)
check("F controls open", not any(asdict(r.controls).values()))
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)
check("F fifteen attacks", ATTACK_PASS == 15)
check("F descends Work211", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("F immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("F no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
