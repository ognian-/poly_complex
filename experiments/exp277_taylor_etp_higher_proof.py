#!/usr/bin/env python3
"""Experiment 277: Work-262 bounded Taylor-ETP higher proof."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp277 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import taylor_etp_higher_proof as work  # noqa: E402


PARENT = "53fe696"
SOURCE_HASH = "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"
SCOPE = {
    "apoly/taylor_etp_higher_proof.py",
    "experiments/exp277_taylor_etp_higher_proof.py",
    "work-262.md",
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


r = work.self_check(); a, v, i, attacks = r.adapter, r.volume, r.inventory, r.attacks
print("\nA. Frozen inventory and adapter\n-------------------------------")
check("source hash", sha("apoly/taylor_etp_higher_proof.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK262_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work262_report(r))
check("four source pins", len(r.source_pins) == 4 and r.source_pins_ok)
check("factor signature retained", a.source_ring == "Z[x0,x1,x2,x3]"
      and a.source_labels_retained and a.source_orientation_retained
      and a.coefficient_weights_retained and a.source_target_incidence_exact)
check("no generic adapter claim", not a.generic_etp_signature_claimed)

print("\nB. Native proof cells\n---------------------")
check("four admitted face cells", len(r.faces) == 4
      and all(x.admitted and x.role == "rewrite:3" for x in r.faces))
check("face witnesses complete", all(x.literal_factor_trace
      and x.declaration_present and x.signature_adapter_present
      and x.polynomial_boundary_exact and not x.inferred_from_equal_endpoints
      for x in r.faces))
check("volume role", v.role == "rewrite:4"
      and v.constructor_kind == "taylor-higher-syzygy")
check("weighted orientation", v.boundary_orientation == (-1, 1, -1, 1)
      and v.boundary_coefficients == ("-x3", "x2", "-x1", "x0"))
check("child boundaries cancel", v.child_boundaries_cancel
      and v.polynomial_residual_zero)
check("volume fully witnessed", v.literal_factor_trace and v.declaration_present
      and v.signature_adapter_present and v.children_exact)
check("volume admitted, not inferred", v.admitted
      and not v.inferred_from_closed_shell and not v.endpoint_factory)

print("\nC. Inventory and attack boundary\n--------------------------------")
check("old roles retained", i.frozen_existing_roles == ("rewrite:2", "rewrite:3")
      and not i.frozen_existing_rewrite4_constructor)
check("old inventory untouched", not i.old_inventory_mutated
      and not i.old_missing_result_erased)
check("bounded, not generic", i.bounded_taylor_etp_extension
      and not i.generic_etp_higher_completeness)
check("endpoint/declaration attacks", attacks.endpoint_only_same_boundary
      and not attacks.endpoint_only_admitted
      and not attacks.missing_declaration_admitted)
check("weight/child attacks", attacks.unweighted_shell_residual_nonzero_count == 6
      and not attacks.unweighted_shell_admitted
      and not attacks.corrupt_child_digest_admitted)
check("exact constructor accepted", attacks.exact_declared_cell_admitted
      and attacks.attack_count == 5 and attacks.attack_failures == 0)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work261", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
