#!/usr/bin/env python3
"""Work 2255: compile and audit the stable Lean spine."""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2255-valuation-coset-formal-gate/v1"
ARCHIVE = "evidence/Valuation-coset-formal-gate-v1.json"
MODULE = "env-lean/EnvLean/ValuationCosetResidual.lean"
REVIEW = "evidence/Valuation-coset-independent-reconstruction-v1.json"
REVIEW_SHA = "9c50d58cfc8f032a6b181e991407001d2e53d9d606f09412ee36d8682f34b954"


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    text = (ROOT / MODULE).read_text()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        (ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean", *packages)
    ))
    prefix = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    run = subprocess.run(
        prefix + ("-DwarningAsError=true", MODULE),
        cwd=ROOT, env=environment, text=True, capture_output=True,
    )
    output = run.stdout + run.stderr
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_₂₁]+)", text, re.MULTILINE))
    checks = {
        "review_content_pin_exact": sha(REVIEW) == REVIEW_SHA,
        "Lean_compiles_warning_free": run.returncode == 0 and not output.strip(),
        "at_least_thirty_theorems": len(theorem_names) >= 30,
        "no_sorry_admit_or_axiom": not re.search(r"\b(sorry|admit|axiom)\b", text),
        "clip_excess_reconstruction_formalized": "clip_add_excess" in theorem_names and "split_injective" in theorem_names,
        "metric_path_split_formalized": "scalar_path_split" in theorem_names,
        "curvature_divergence_formalized": "fan_divergence_sum_zero" in theorem_names,
        "factorization_and_relation_loop_formalized": "polynomial_factor_P" in theorem_names and "relation_loop_identity" in theorem_names,
        "dynamics_and_Coxeter_formalized": "henon_step_preserves_doubling" in theorem_names and "A2_braid" in theorem_names,
        "scope_comment_excludes_global_claims": "remain outside" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "module": MODULE, "theorem_names": theorem_names,
        "theorem_count": len(theorem_names), "compiler_output": output,
        "authority": "warning-free Lean finite spine",
        "excluded": ("global CAT(0)", "hyperbolicity", "wildness", "analytic branches", "canonical global residual"),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
