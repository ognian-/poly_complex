#!/usr/bin/env python3
"""Work 2528: warning-free Lean gate for the stable algebraic core."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from relative_presentation_descent_common import emit

ROOT = Path(__file__).resolve().parents[1]
MODULE = "env-lean/EnvLean/RelativePresentationDescent.lean"


def build(write: bool = False):
    text = (ROOT / MODULE).read_text()
    theorem = json.loads((ROOT / "evidence/Relative-presentation-descent-theorem-v1.json").read_text())
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    cmd = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
           f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
           str(lean / "bin/lean"), "-DwarningAsError=true", MODULE)
    run = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    output = run.stdout + run.stderr
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", text, re.MULTILINE))
    required = (
        "block_base_change", "determinant_base_change", "scalar_two_zero_mod_two",
        "three_term_chain_square", "occurrence_difference_kernel",
        "occurrence_fold_commutes_with_scalar", "two_occurrence_variance",
        "metric_residual_cocycle", "eml_nested_cancellation",
        "square_face_boundary", "prism_observer_self",
        "fitting_specializes_at_zero", "zero_fibre_all_cycles",
        "visibility_is_not_proof",
    )
    checks = {
        "aggregate_theorem_passes": theorem["failures"] == 0,
        "Lean_compiles_warning_free": run.returncode == 0 and not output.strip(),
        "at_least_twenty_theorems": len(names) >= 20,
        "all_required_theorems_present": all(name in names for name in required),
        "no_unfinished_placeholder": not re.search(r"\b(sorry|admit|axiom)\b", text),
        "base_change_spine_formalized": all(name in names for name in required[:4]),
        "occurrence_metric_spine_formalized": "two_occurrence_variance" in names,
        "metric_cocycle_formalized": "metric_residual_cocycle" in names,
        "EML_cancellation_formalized": "eml_nested_cancellation" in names,
        "Work2_cycle_observer_formalized": "prism_observer_other" in names,
        "all_partition_scalar_spine_formalized": "fitting_specializes_at_zero" in names,
        "search_authority_separation_formalized": "visibility_is_not_proof" in names,
        "scope_comment_excludes_nonformalized_claims": "remain outside" in text,
    }
    return emit(2528, "Relative-presentation-descent-formal-gate", {
        "module": MODULE, "theorem_names": names, "theorem_count": len(names),
        "compiler_output": output,
        "formalized": ("ring-hom base change", "mod-two amplitude controls",
                       "occurrence fold", "rational variance", "metric cocycle",
                       "EML tangent cancellation", "Work2 cycle observers",
                       "Fitting specialization", "visibility/authority separation"),
        "excluded": ("absolute root-star homotopy", "general GIT", "condensed representability",
                     "analytic logarithm", "probabilistic calibration"),
        "authority": "warning-free Lean algebraic spine; excluded claims retain their native certificates",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
