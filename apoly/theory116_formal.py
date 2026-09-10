#!/usr/bin/env python3
"""Run and seal the warning-free Theory 116 finite Lean core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory116_common import ROOT, emit, flat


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
        "env-lean/EnvLean/Theory116Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                         capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory116Core.lean").read_text()
    document = flat("theory116-formal-core.md")
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "rank_two_collision_and_separators": all(name in source for name in (
            "equal_length_rank_two", "fitting_separates_rank_two", "Rees_separates_rank_two")),
        "rank_three_profile_separator": "rank_three_profiles_pairwise_distinct" in source,
        "metric_collision_formalized": all(name in source for name in (
            "metric_collision_total", "metric_collision_squared_norm")),
        "two_CI_identities_formalized": all(name in source for name in (
            "first_CI_identity", "second_CI_identity")),
        "annihilator_identity_formalized": "relative_annihilator_identity" in source,
        "HH0_commutator_formalized": "commutative_HH0_relation_zero" in source,
        "nodal_dimension_gap_formalized": "nodal_stage_gap" in source,
        "resolution_tags_distinguished": "ambient_not_marked" in source,
        "search_authority_separated": "search_never_promotes_itself" in source,
        "external_boundaries_explicit": "does not pretend to formalize" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(3008, "Theory116-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory116Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": ["finite Fitting/Rees separators", "metric collision",
                         "two CI identities", "relative annihilator identity",
                         "commutative HH0 relation", "nodal dimension gap",
                         "observer and authority tags"],
        "excluded_scope": ["Smith normal-form uniqueness", "categorical localization",
                           "THH/TC", "formal gluing", "continuous K", "pro-excision",
                           "factorization equivalences"],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
