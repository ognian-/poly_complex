#!/usr/bin/env python3
"""Experiment 217: Work-202 diagonal-fold theorem release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 1: raise SystemExit("exp217 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import diagonal_occurrence_fold as work  # noqa: E402

PARENT = "a3b43db43d19e1f7d936ac5bf40641036da391a5"
SOURCE_HASH = "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"
SCOPE = {"apoly/diagonal_occurrence_fold.py",
         "experiments/exp217_diagonal_occurrence_fold.py", "work-202.md",
         "env-lean/EnvLean/DiagonalOccurrenceFold.lean", "env-lean/EnvLean.lean"}
PASS = FAIL = ATTACK_PASS = 0

def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""

r = work.build_work202_diagonal_occurrence_fold_report()
section("A. Frozen theorem cut")
h = hashlib.sha256((ROOT / "apoly/diagonal_occurrence_fold.py").read_bytes()).hexdigest()
check("A source hash", h == SOURCE_HASH, h)
check("A identifier", r.identifier == work.WORK202_IDENTIFIER)
check("A report verifies", work.verify_work202_diagonal_occurrence_fold_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A five source pins", len(r.source_pins) == 5)
check("A two formal pins", len(r.formal_pins) == 2)
for path, expected in (*r.source_pins, *r.formal_pins):
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)
check("A tournament lineage", r.tournament_identifier
      == "Coh_poly/work201-interaction-evidence-tournament/v1"
      and r.tournament_digest == "4887a755c69898924387317027b8bd3993213ec43f1f535a55ac944cbd6d6338")

section("B. Discovery iteration")
check("B two formulations", len(r.attempts) == 2)
check("B overstrong first rejected", r.attempts[0].status == "rejected-by-exact-control"
      and "H1=Z^34" in r.attempts[0].exact_falsifier)
check("B repair names separate hypothesis", "separate hypothesis"
      in r.attempts[0].retained_change)
check("B second exact", r.attempts[1].status == "exact-on-two-independent-sectors")

section("C. Factor COPY instance")
factor, eml = r.instances
check("C domain/formulas", factor.semantic_domain == "ZZ^3"
      and "xL*y+xR*z" in factor.occurrence_formula
      and "(x,y,x,z)" in factor.diagonal_formula)
check("C value and tangent", factor.value_diagonal_exact
      and factor.tangent_diagonal_exact and factor.check_failures == 0)
check("C exhaustive bounded checks", factor.exact_or_falsifier_checks == 15875)
check("C local fold ranks", factor.fold.source.chain_ranks == (4, 3)
      and factor.fold.target.chain_ranks == (2, 1)
      and factor.fold.kernel.chain_ranks == (2, 2)
      and factor.fold.cone.chain_ranks == (2, 5, 3))
check("C explicit contraction", factor.contraction.kernel_boundaries
      == (((-1, 0), (0, -1)),)
      and factor.contraction.homotopies == (((-1, 0), (0, -1)),)
      and factor.contraction.contraction_identity_failures == 0)
check("C strict cancellation", "independent 2 and diagonal 0"
      in factor.strict_cancellation_witness)
check("C Work199 compatibility", factor.work199_aggregate_rank_failures == 0
      and factor.work199_component_multiplicity == 1)
check("C all hypotheses", factor.all_hypotheses_met)

section("D. EML sharing instance")
check("D guarded domain", eml.semantic_domain == "u>0")
check("D formulas", "exp(uL)-log(uR)" in eml.occurrence_formula
      and "Delta_E(u)=(u,u)" == eml.diagonal_formula)
check("D value and tangent", eml.value_diagonal_exact
      and eml.tangent_diagonal_exact and eml.check_failures == 0)
check("D local fold ranks", eml.fold.source.chain_ranks == (5, 5, 1)
      and eml.fold.target.chain_ranks == (3, 2, 0)
      and eml.fold.kernel.chain_ranks == (2, 3, 1)
      and eml.fold.cone.chain_ranks == (3, 7, 5, 1))
check("D explicit boundaries", eml.contraction.kernel_boundaries
      == (((1, 0, -1), (0, 1, 1)), ((1,), (-1,), (1,))))
check("D explicit homotopy", eml.contraction.homotopies
      == (((1, 0), (0, 1), (0, 0)), ((0, 0, 1),)))
check("D four contraction identities", eml.contraction.contraction_identity_checks == 4
      and eml.contraction.contraction_identity_failures == 0)
check("D strict gap", "gap 2" in eml.strict_cancellation_witness)
check("D seven Work199 components", eml.work199_component_multiplicity == 7
      and eml.work199_aggregate_rank_failures == 0)
check("D all hypotheses", eml.all_hypotheses_met)

section("E. Cross-layer theorem")
t = r.theorem
check("E exact theorem count", r.exact_cross_layer_theorem_count == 1)
check("E exact two instances", (t.exact_instance_count, t.failed_instance_count) == (2, 0))
check("E six hypotheses/five conclusions", len(t.hypotheses) == 6
      and len(t.conclusions) == 5)
check("E instances bound", t.instance_identifiers
      == tuple(row.identifier for row in r.instances))
check("E chain separate", not t.semantic_diagonal_does_not_imply_chain_contraction
      and t.chain_contraction_is_separate_hypothesis)
check("E norm declared", t.error_norm_is_declared)
check("E twelve formal declarations", len(t.formal_declarations) == 12)

section("F. Lazy indexed lift")
s = r.map_n_schema
check("F one shared schema", r.lazy_symbolic_family_count == 1
      and s.identifier == "work202/schema/map-n-typed-diagonal-fold")
check("F four surviving laws", len(s.lifted_laws) == 4)
check("F seven excluded lifts", len(s.excluded_lifts) == 7)
check("F direct-sum contraction", "direct sum" in s.chain_lift_mechanism)
check("F no global materialization", not s.global_family_materialized)
check("F no cross-index cells", not s.cross_index_incidence_added)
check("F two typed sector schemas", len(r.indexed_sectors) == 2)
check("F four observations", tuple(row.observed_count for row in r.observations)
      == (3, 3, 2, 3))
check("F trillion-scale observations", r.observations[0].ambient_size
      == r.observations[1].ambient_size == 10 ** 12)
check("F only local tokens", all(len(row.indexed_event_tokens) == 5 * row.observed_count
      for row in r.observations))
check("F observed ranks", r.observations[0].observed_source_chain_ranks == (12, 9)
      and r.observations[1].observed_source_chain_ranks == (15, 15, 3))
check("F block contractions exact", all(row.block_contraction_failures == 0
      and row.observed_kernel_contractible for row in r.observations))
check("F ambient untouched", all(row.ambient_positions_enumerated == 0
      and not row.global_family_materialized
      and not row.result_depends_on_unobserved_indices
      and not row.cross_index_incidence_present for row in r.observations))

section("G. Reindex and formal proof")
q = r.reindexing
check("G bounded permutations", q.bounded_permutation_count == 34
      and q.bounded_pointwise_checks == 238 and q.bounded_pointwise_failures == 0)
check("G large observation reindex", q.large_observation_checks == 11
      and q.large_observation_failures == 0)
check("G typed data reindexed", q.occurrence_tokens_reindexed
      and q.guards_reindexed and q.chain_blocks_reindexed
      and not q.reindexing_changes_local_semantics)
formal = r.formal
source = (ROOT / formal.source_path).read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("G formal hashes", formal.source_sha256 == r.formal_pins[0][1]
      and formal.root_import_sha256 == r.formal_pins[1][1])
check("G no proof escape", not escape.search(source) and formal.proof_escape_count == 0)
check("G all anchors", formal.missing_anchor_count == 0
      and all(name.rsplit(".", 1)[-1] in source for name in formal.declarations))
lean_bin = Path("/home/ogi-agent/.local/lean-4.33.0/bin")
lean_root = lean_bin.parent
glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work202-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/DiagonalOccurrenceFold.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(ROOT / formal.source_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("G Lean compiles", compiled.returncode == 0 and output.is_file(), compiled.stdout)

section("H. Controls and attacks")
check("H one failed formulation retained", r.retained_failed_formulation_count == 1)
check("H controls remain open", not any(asdict(r.controls).values()))
check("H eight nonclaims", len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("H rejects " + label, rejected)

section("I. Lineage and scope")
check("I descends Work201", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("I exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("I report", (ROOT / "work-202.md").is_file())
check("I immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("I attacks", ATTACK_PASS == 15)
check("I no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
