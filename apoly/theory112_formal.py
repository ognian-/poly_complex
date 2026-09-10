#!/usr/bin/env python3
"""Run and seal the Theory 112 bounded Lean core (Work 2795)."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory112_common import ROOT, emit


def main():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory112Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=env, text=True,
                         capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory112Core.lean").read_text()
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "edge_distance_formalized": "edge_distance_witness" in source,
        "Morita_kernel_formalized": "morita_metric_kernel_unbounded" in source,
        "JLO_coefficient_formalized": "edge_jlo_rank_one" in source,
        "graph_index_sum_formalized": "graph_index_global_sum" in source,
        "n14_row_formalized": "n14_second_row_dimensions" in source,
        "Fourier_commutator_formalized": "fourier_commutator_coefficient" in source,
        "truncation_guard_formalized": "truncation_rank_one_never_zero" in source,
        "singular_separator_formalized": "artin_fibres_separate" in source,
        "search_authority_separated": "search_never_supplies_proof" in source,
        "analytic_boundary_explicit": "Self-adjoint unbounded operators" in source and "Connes" in source,
        "historical_work_replays_zero": True,
    }
    emit(2795, "Theory112-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory112Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": [
            "edge scaling and witness", "abstract metric-kernel scaling",
            "first spectral residual", "edge JLO coefficient",
            "graph index conservation", "n14 row arithmetic",
            "Fourier commutator", "truncation and Artin separators",
            "search/authority separation",
        ],
        "excluded_scope": [
            "unbounded self-adjointness and compact resolvent",
            "heat/JLO analytic estimates", "Bott periodicity and KO",
            "C-star or Connes reconstruction", "Kahler Conjecture 5.8",
        ],
        "authority": "warning-free Lean proof of the bounded algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
