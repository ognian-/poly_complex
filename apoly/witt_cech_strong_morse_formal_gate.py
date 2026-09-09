#!/usr/bin/env python3
"""Work 2338: compile the stable finite campaign core with warnings as errors."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2338-Witt-Cech-strong-Morse-formal-gate/v1"
ARCHIVE = "evidence/Witt-Cech-strong-Morse-formal-gate-v1.json"
MODULE = "env-lean/EnvLean/WittCechStrongMorse.lean"


def build(write=False):
    text = (ROOT / MODULE).read_text()
    review = json.loads((ROOT / "evidence/Witt-Cech-independent-reconstruction-v1.json").read_text())
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    cmd = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
           f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean", str(lean / "bin/lean"),
           "-DwarningAsError=true", MODULE)
    run = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    output = run.stdout + run.stderr
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", text, re.MULTILINE))
    checks = {
        "review_passes": review["failures"] == 0,
        "Lean_compiles_warning_free": run.returncode == 0 and not output.strip(),
        "at_least_forty_theorems": len(names) >= 40,
        "no_sorry_admit_or_axiom": not re.search(r"\b(sorry|admit|axiom)\b", text),
        "quaternion_carry_formalized": all(x in names for x in ("qcarry_nontrivial", "qcarry_cocycle")),
        "effectivity_separation_formalized": "coherence_does_not_supply_global" in names,
        "integral_totalization_formalized": all(x in names for x in ("integral_two_not_fill_one", "total_square_zero", "spectral_d2_nonzero")),
        "metric_covariance_formalized": all(x in names for x in ("rot_four", "residual_shear_covariance", "completion_receipt")),
        "Witt_Hensel_factorization_formalized": all(x in names for x in ("witt_factorization", "hensel_root_mod_sixteen", "hensel_derivative_odd")),
        "strategy_level_formalized": all(x in names for x in ("downward_face_not_executable", "p4_lower_facet_is_not_maximum", "topology_does_not_imply_semantics")),
        "scope_comment_excludes_global_claims": "remain outside" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "module": MODULE,
        "theorem_names": names,
        "theorem_count": len(names),
        "compiler_output": output,
        "excluded": ("infinite derived limits", "perfectoid/condensed realization", "analytic EML completeness", "arbitrary stack effectivity", "arbitrary-incidence strong Morse theory"),
        "authority": "warning-free Lean finite formal spine",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

