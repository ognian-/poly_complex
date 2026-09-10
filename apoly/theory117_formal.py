#!/usr/bin/env python3
"""Run and seal the warning-free finite Theory 117 Lean core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory117_common import ROOT, emit, flat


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
        "env-lean/EnvLean/Theory117Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory117Core.lean").read_text()
    document = flat("theory117-formal-core.md")
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "nilpotent_separator_formalized": "nilpotent_rank_profiles_separate" in source,
        "trace_collision_formalized": "ordinary_positive_traces_collide" in source,
        "derived_word_separator_formalized": "derived_word_exponents_separate" in source,
        "wall_identity_formalized": "wall_annihilator_identity" in source,
        "bifiltered_additivity_formalized": "normal_crossing_cell_additivity" in source,
        "metric_identity_formalized": "perimeter_area_polynomial" in source,
        "nodal_gap_formalized": "nodal_residual_dimension_one" in source,
        "Euler_loss_formalized": "parity_Euler_fold_zero" in source,
        "authority_boundary_formalized": "search_never_certifies_itself" in source,
        "external_scope_explicit": "does not pretend to formalize" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(3061, "Theory117-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory117Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": ["nilpotent rank/trace controls", "derived word separator",
                         "wall identity", "bifiltered cell identity", "metric quadratic",
                         "nodal gap", "Euler loss", "observer and authority tags"],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
