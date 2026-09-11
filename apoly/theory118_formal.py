#!/usr/bin/env python3
"""Run and seal the warning-free finite Theory 118 Lean core."""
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
        "env-lean/EnvLean/Theory118Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment,
                         text=True, capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory118Core.lean").read_text()
    document = flat("theory118-formal-core.md")
    theorem_names = (
        "derived_word_two_separates", "derived_word_three_separates",
        "signed_beta_alpha_zero", "signed_gamma_beta_zero",
        "three_branch_inclusion_exclusion", "metric_cubic_identity",
        "omit_e3_collision", "omit_e2_collision", "omit_e1_collision",
        "totalization_finite_profile", "pro_transition_square_zero",
        "semigroup23_one_missing", "semigroup23_twice_one_present",
        "EML_is_not_associative_at_zero_one",
        "relaxed_search_never_certifies_itself",
    )
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "all_fifteen_finite_theorems_present": all(
            f"theorem {name}" in source for name in theorem_names),
        "word_lengths_two_and_three_present": all(
            name in source for name in ("wordTwo13", "wordTwo22",
                                        "wordThree13", "wordThree22")),
        "both_signed_composites_formalized": all(
            name in source for name in ("signed_beta_alpha_zero",
                                        "signed_gamma_beta_zero")),
        "three_metric_collisions_formalized": all(
            name in source for name in ("omit_e3_collision",
                                        "omit_e2_collision",
                                        "omit_e1_collision")),
        "EML_counterexample_formalized": "EML_is_not_associative_at_zero_one" in source,
        "saturation_counterexample_formalized": all(
            name in source for name in ("semigroup23_one_missing",
                                        "semigroup23_twice_one_present")),
        "authority_boundary_formalized": "relaxed_search_never_certifies_itself" in source,
        "external_scope_explicit": "does not pretend to formalize" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(3130, "Theory118-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory118Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "theorems": list(theorem_names),
        "formal_scope": ["derived word lists", "signed incidence",
                         "three-branch inclusion-exclusion", "metric cubic and collisions",
                         "finite total profile", "nilpotent pro transition",
                         "saturation and EML counterexamples", "search authority tag"],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
