#!/usr/bin/env python3
"""Work 2594: warning-free Lean gate for the stable campaign core."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from residual_relift_common import emit

ROOT = Path(__file__).resolve().parents[1]
MODULE = "env-lean/EnvLean/ResidualReliftSecondJet.lean"


def build(write=False):
    text = (ROOT / MODULE).read_text()
    synthesis = json.loads(
        (ROOT / "evidence/Residual-relift-second-jet-synthesis-v1.json").read_text()
    )
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted(
        (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
    )
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", MODULE,
    )
    run = subprocess.run(
        command, cwd=ROOT, env=env, text=True, capture_output=True
    )
    output = run.stdout + run.stderr
    names = tuple(re.findall(
        r"^theorem\s+([A-Za-z0-9_]+)", text, re.MULTILINE
    ))
    required = (
        "graded_loss_nested", "fold_relift2", "relift2_symmetric_unique",
        "mean_projector_idempotent", "fold_kernel_projector_zero",
        "occurrence_metric_diagonal", "occurrence_second_response",
        "compose_jet2_associative", "eml_stationary_second_visible",
        "scalar_metric_residual_cocycle", "redundant_moment_residual",
        "scaled_moment_zero_iff", "private_chord_other",
        "mod_two_cone_residual", "visibility_never_supplies_authority",
    )
    checks = {
        "synthesis_receipt_passes": synthesis["failures"] == 0,
        "Lean_compiles_warning_free": run.returncode == 0 and not output.strip(),
        "at_least_twenty_theorems": len(names) >= 20,
        "all_required_theorems_present": all(name in names for name in required),
        "no_unfinished_placeholder": not re.search(
            r"\b(sorry|admit|axiom)\b", text
        ),
        "graded_cocycle_formalized": "graded_loss_nested" in names,
        "relift_and_projectors_formalized": all(
            name in names for name in required[1:5]
        ),
        "second_jet_associativity_formalized": "compose_jet2_associative" in names,
        "occurrence_metric_decomposition_formalized": all(
            name in names for name in required[5:7]
        ),
        "Kahler_residual_and_scaling_formalized": all(
            name in names for name in (
                "redundant_moment_residual", "scaled_moment_zero_iff"
            )
        ),
        "Work2_observer_formalized": "private_chord_self" in names,
        "Tor_control_formalized": "mod_two_cone_residual" in names,
        "authority_separation_formalized": required[-1] in names,
        "scope_comment_excludes_native_claims": "remain outside" in " ".join(text.split()),
    }
    return emit(2594, "Residual-relift-second-jet-formal-gate", {
        "module": MODULE,
        "theorem_names": names,
        "theorem_count": len(names),
        "compiler_output": output,
        "formalized": (
            "graded loss cocycle", "symmetric relift", "mean/kernel projectors",
            "two-occurrence metric decomposition", "second-jet associativity",
            "EML stationary Hessian", "metric residual cocycle",
            "Kahler commutator residual and scaling", "Work2 delta observer",
            "mod-two cone residual", "visibility/authority separation",
        ),
        "excluded": (
            "absolute root-star homotopy", "source-native Work2 provenance",
            "solid/perfectoid descent", "analytic domains",
            "universal C-star completion", "real-atlas probability model",
        ),
        "authority": "warning-free Lean algebraic spine; excluded claims retain native certificates",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
