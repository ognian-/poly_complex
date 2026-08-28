#!/usr/bin/env python3
"""Experiment 241: Work-226 coherence-aware extraction gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp241 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherence_aware_extraction as work  # noqa: E402


PARENT = "1b0d778"
SOURCE_HASH = "8c5cc077f32e9b5e93e76f06ff490be7b08d29b047bafc003ca58f5a4254e9f9"
SCOPE = {
    "apoly/coherence_aware_extraction.py",
    "experiments/exp241_coherence_aware_extraction.py",
    "work-226.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check()
queries = {row.identifier: row for row in report.queries}
extract = {(row.query, row.cost_algebra): row for row in report.extractions}
graph = report.egraph_baseline

section("A. Frozen semantic family")
check("A source hash", sha("apoly/coherence_aware_extraction.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK226_IDENTIFIER)
check("A verifies", work.verify_work226_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(report.source_pins) == 4 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)
cert = report.semantic_certificate
check("A guarded real domain", cert.domain == "x in RR; exp(x)>0")
check("A exact values and tangents", cert.symbolic_failures == 0
      and cert.sampled_value_failures == cert.sampled_derivative_failures == 0)
check("A correction and coherence", all((cert.branch_composite_Q_exact,
      cert.branch_cone_composition_exact, cert.proof_pasting_exact,
      cert.secondary_H_exact)))

section("B. Typed admissibility")
check("B scalar admits four", len(queries["scalar-output"].admitted_candidates) == 4)
check("B correction excludes scalar term",
      queries["corrected-branch-cone"].admitted_candidates
      == ("direct-macro", "pasted-cells", "coherence-bundle"))
check("B provenance excludes macro",
      queries["pasting-provenance"].admitted_candidates
      == ("pasted-cells", "coherence-bundle"))
check("B secondary admits bundle only",
      queries["secondary-coherence"].admitted_candidates == ("coherence-bundle",))
check("B indexed gap explicit",
      queries["lazy-indexed-correction"].admitted_candidates == ())
check("B type before cost", all(row.typing_precedes_costing for row in report.queries))

section("C. Cost-sensitive extraction")
check("C scalar compact", extract[("scalar-output", "compact-code")].winner
      == "scalar-egraph")
check("C scalar reuse", extract[("scalar-output", "reuse-debug")].winner
      == "scalar-egraph")
check("C corrected compact", extract[("corrected-branch-cone", "compact-code")].winner
      == "direct-macro")
check("C corrected reuse", extract[("corrected-branch-cone", "reuse-debug")].winner
      == "pasted-cells")
check("C opposite corrected winners", report.opposite_corrected_winner_count == 2)
check("C typing changes winners", report.type_changed_winner_count == 2)
check("C provenance winner", extract[("pasting-provenance", "compact-code")].winner
      == "pasted-cells")
check("C secondary winner", extract[("secondary-coherence", "compact-code")].winner
      == "coherence-bundle")
check("C indexed infeasible twice", all(extract[("lazy-indexed-correction", cost)].infeasible
      for cost in ("compact-code", "reuse-debug")))
check("C winner noncanonical", all(not row.winner_intrinsic_to_semantics
      for row in report.extractions))

section("D. Bounded term baseline and falsifiers")
check("D seven-node baseline", (graph.node_count, graph.rule_applications,
      graph.congruence_merges, graph.final_eclass_count) == (7, 2, 1, 4))
check("D scalar normal form", graph.macro_and_normal_form_same_class
      and graph.extracted_term == "exp(exp(x))-x")
check("D no correction data", not graph.corrected_Q_retained
      and not graph.child_cell_digests_retained and not graph.secondary_H_retained)
check("D no decorated data", not graph.branch_sheet_retained
      and not graph.occurrence_kernel_retained and not graph.lazy_indexed_overlap_retained)
check("D branch guard load-bearing", not report.unguarded_control.identity_holds
      and report.unguarded_control.real_guard_required)
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D fourteen attacks", ATTACK_PASS == 14)

section("E. Exact scope")
check("E parent Work225", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E summary", (report.opposite_corrected_winner_count,
      report.type_changed_winner_count, report.infeasible_query_count,
      report.bounded_baseline_count) == (2, 2, 1, 1))
check("E eight nonclaims", len(report.nonclaims) == 8)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
