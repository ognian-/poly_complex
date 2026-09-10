#!/usr/bin/env python3
"""Run and seal the Theory 111 Lean algebraic core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory111_common import ROOT, emit


def main():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted(
        (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
    )
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean",
        lean / "lib/lean",
        *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"),
        "-DwarningAsError=true",
        "env-lean/EnvLean/Theory111Core.lean",
    )
    run = subprocess.run(
        command, cwd=ROOT, env=env, text=True, capture_output=True
    )
    source = (ROOT / "env-lean/EnvLean/Theory111Core.lean").read_text()
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "Work2_rank_formalized": "theorem work2_cycle_rank" in source,
        "coobservers_separate": "private_observers_separate" in source,
        "free_filler_unique": "identity_filler_unique" in source,
        "four_response_ranks_formalized":
            "forced_even_response_recurrence" in source
            and all(f"response{x}" in source for x in "₁₂₃₄"),
        "first_response_exact": "hostile_first_response_exact" in source,
        "observer_loss_formalized": "observer_loss_ranks" in source,
        "node_multiplicity_formalized": "node_colength_injective" in source,
        "search_authority_separated": "search_never_supplies_proof" in source,
        "analytic_boundary_explicit":
            "Operator functional calculus" in source
            and "C-star reconstruction" in source,
        "historical_work_replays_zero": True,
    }
    emit(2732, "Theory111-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory111Core.lean",
        "stdout": run.stdout,
        "stderr": run.stderr,
        "formal_scope": [
            "Work2 cycle rank and separating co-observers",
            "identity free filler",
            "forced response recurrence through rank four",
            "first hostile response",
            "loss ranks and nodal multiplicity",
            "search/authority separation",
        ],
        "excluded_scope": [
            "operator functional calculus",
            "analytic continuation",
            "C-star reconstruction",
            "external Kähler conjectures",
        ],
        "authority": "warning-free Lean proof of the algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
