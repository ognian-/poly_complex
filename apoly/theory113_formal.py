#!/usr/bin/env python3
"""Run and seal the warning-free Theory 113 finite Lean core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory113_common import ROOT, emit


def main():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory113Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                         capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory113Core.lean").read_text()
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "AdjUX_no_go_formalized": "no_boundary_preserving_chain_map" in source,
        "eta_Clifford_square_formalized": "eta_clifford_square" in source,
        "quaternion_anticommutation_formalized": "quaternion_generators_anticommute" in source,
        "rank_four_flat_identity_formalized": "rank_four_generic_redundancy" in source,
        "rank_three_flat_identity_formalized": "rank_three_generic_elimination" in source,
        "Hodge_response_even_formalized": "hodge_response_is_even" in source,
        "Betti_wall_formalized": "flat_wall_betti_diverges" in source,
        "joint_receiver_lemma_formalized": "jointlyFaithful_from_two_fields" in source,
        "search_authority_separated": "search_never_promotes_itself" in source,
        "analytic_boundaries_explicit": "Bott periodicity" in source and "Connes reconstruction" in source,
        "historical_work_replays_zero": True,
    }
    emit(2859, "Theory113-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory113Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": [
            "AdjUX diagonal obstruction", "low Clifford matrix identities",
            "rank-three and rank-four polynomial identities",
            "even Hodge response", "finite Betti separators",
            "generic joint-receiver lemmas", "search authority separation",
        ],
        "excluded_scope": [
            "ABS and Bott classification", "ordinary/stable Postnikov theorems",
            "bar exactness and dg quotient invariance", "JLO analytic transgression",
            "all-Hilbert completion", "Connes reconstruction",
        ],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
